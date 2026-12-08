# Streaming 60fps, Fast-Paths Pre-LLM y Orquestación Full-Stack

Referencia técnica de `steven-agentic-ai-interface-ux` para lograr respuestas instantáneas, trazabilidad NDJSON en vivo, suavizado `requestAnimationFrame` a 60fps, voz en 1 turno, circuit breaker multi-modelo y persistencia acotada.

---

## 1. Contratos Compartidos NDJSON

```ts
export type AgentStageStatus = "active" | "done" | "blocked" | "error";
export type QueryMode = "concise" | "broad" | "detailed";

export interface QuickOption {
  label: string;
  prompt: string;
}

export interface AgentStage {
  id: string;
  iconKind: "context" | "voice" | "rbac" | "retrieval" | "tools" | "compose";
  label: string;
  detail?: string;
  status: AgentStageStatus;
}

export interface AgentChatMessage {
  id: string;
  role: "user" | "assistant";
  content: string;
  createdAt: number;
  viaVoice?: boolean;
  quickOptions?: QuickOption[];
  trace?: { scopeLabel: string; modelUsed: string; elapsedMs: number; stages: AgentStage[]; toolsCount?: number };
}

export type AgentStreamEvent =
  | { type: "stage"; stage: AgentStage }
  | { type: "meta"; chatId?: string; transcript?: string | null; scopeLabel?: string }
  | { type: "delta"; text: string }
  | { type: "done"; message: AgentChatMessage; chatId: string }
  | { type: "error"; error: string };
```

> **Cabeceras HTTP del Route Handler:** `Content-Type: application/x-ndjson; charset=utf-8`, `Cache-Control: no-store, no-transform` y `X-Accel-Buffering: no`.

---

## 2. Filtro de Stream con Hold-Buffer (`[TRANSCRIPCIÓN: ...]` y `<<OPCIONES>>`)

Intercepta marcadores en tiempo real sin mostrarlos en UI ni tragarse signos `<` legítimos.

```ts
const STREAM_MARKERS = ["<<opciones>>", "<<siguientes>>"] as const;
const MAX_MARKER_LEN = Math.max(...STREAM_MARKERS.map((m) => m.length));

export function parseQuickOptions(raw: string): QuickOption[] {
  const cleaned = String(raw || "").replace(/\r\n/g, "\n").replace(/```/g, "").trim();
  if (!cleaned) return [];
  const parts = cleaned.includes("|") ? cleaned.split(/\s*\|\s*/) : cleaned.split(/\n+/);
  const out: QuickOption[] = [];
  const seen = new Set<string>();

  for (const part of parts) {
    const line = part.replace(/^[\s•*\-\d.)]+/, "").replace(/\s+/g, " ").trim();
    if (!line) continue;
    const sep = line.indexOf("::");
    const label = (sep >= 0 ? line.slice(0, sep) : line).replace(/[*`"]/g, "").trim().slice(0, 48);
    const prompt = (sep >= 0 ? line.slice(sep + 2) : label).trim().slice(0, 240);
    if (label.length < 3 || prompt.length < 3 || seen.has(prompt.toLowerCase())) continue;
    seen.add(prompt.toLowerCase());
    out.push({ label, prompt });
    if (out.length >= 4) break;
  }
  return out;
}

export function createAgentStreamFilter(
  hasAudio: boolean,
  onTranscript: (transcript: string) => void,
  onDelta: (text: string) => void
) {
  let holdingPrefix = hasAudio;
  let prefixBuffer = "";
  let tailBuffer = "";
  let capturingOptions = false;
  let optionsRaw = "";
  let cleanText = "";
  let transcript: string | null = null;

  const emitBody = (text: string) => {
    if (!text) return;
    cleanText += text;
    onDelta(text);
  };

  const feedBody = (text: string) => {
    if (!text) return;
    if (capturingOptions) { optionsRaw += text; return; }
    tailBuffer += text;
    const lower = tailBuffer.toLowerCase();
    let best: { idx: number; len: number } | null = null;
    for (const m of STREAM_MARKERS) {
      const idx = lower.indexOf(m);
      if (idx >= 0 && (!best || idx < best.idx)) best = { idx, len: m.length };
    }
    if (best) {
      const before = tailBuffer.slice(0, best.idx);
      const after = tailBuffer.slice(best.idx + best.len);
      tailBuffer = "";
      capturingOptions = true;
      optionsRaw += after;
      emitBody(before);
      cleanText = cleanText.replace(/\s+$/, "");
      return;
    }
    let holdLen = 0;
    for (let k = Math.min(tailBuffer.length, MAX_MARKER_LEN - 1); k >= 1; k--) {
      if (STREAM_MARKERS.some((m) => m.startsWith(lower.slice(-k)))) { holdLen = k; break; }
    }
    const safeLen = tailBuffer.length - holdLen;
    if (safeLen > 0) {
      emitBody(tailBuffer.slice(0, safeLen));
      tailBuffer = tailBuffer.slice(safeLen);
    }
  };

  const resolvePrefix = (force: boolean) => {
    const match = prefixBuffer.match(/^\s*\[TRANSCRIPCI[ÓO]N:\s*([^\]]+)\]\s*/i);
    if (match) {
      transcript = match[1].trim();
      if (transcript) onTranscript(transcript);
      const rest = prefixBuffer.slice(match[0].length);
      prefixBuffer = "";
      holdingPrefix = false;
      feedBody(rest);
      return;
    }
    const trimmed = prefixBuffer.trimStart();
    if (force || (trimmed.length >= 16 && !/^\[TRANSCRIPCI/i.test(trimmed)) || prefixBuffer.length > 320) {
      const rest = prefixBuffer;
      prefixBuffer = "";
      holdingPrefix = false;
      feedBody(rest);
    }
  };

  return {
    push(chunk: string) {
      if (!chunk) return;
      if (holdingPrefix) { prefixBuffer += chunk; resolvePrefix(false); return; }
      feedBody(chunk);
    },
    flush() {
      if (holdingPrefix && prefixBuffer) resolvePrefix(true);
      if (!capturingOptions && tailBuffer) { emitBody(tailBuffer); tailBuffer = ""; }
      cleanText = cleanText.replace(/\s+$/, "");
    },
    getCleanText: () => cleanText,
    getTranscript: () => transcript,
    getQuickOptions: () => parseQuickOptions(optionsRaw),
  };
}
```

---

## 3. Router de Complejidad, Guardrails `0ms` & Normalización Difusa

```ts
export const MODE_EXECUTION: Record<QueryMode, { maxOutputTokens: number; thinkingLevel: "MINIMAL" | "LOW"; timeoutMs: number }> = {
  concise: { maxOutputTokens: 560, thinkingLevel: "MINIMAL", timeoutMs: 16_000 },
  broad: { maxOutputTokens: 480, thinkingLevel: "MINIMAL", timeoutMs: 16_000 },
  detailed: { maxOutputTokens: 1050, thinkingLevel: "LOW", timeoutMs: 22_000 },
};

export function classifyQueryMode(question: string): QueryMode {
  const norm = question.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  if (/\b(detallad[oa]|a fondo|complet[oa]|todas las reglas|paso a paso completo|tabla)\b/.test(norm)) return "detailed";
  if (/^(como funciona|explicame|resumen de|que puedo hacer en)\b/.test(norm)) return "broad";
  return "concise";
}

export function damerauLevenshteinDistance(a: string, b: string): number {
  const n = a.length, m = b.length;
  if (!n) return m;
  if (!m) return n;
  const dp = Array.from({ length: n + 1 }, () => new Array<number>(m + 1).fill(0));
  for (let i = 0; i <= n; i++) dp[i][0] = i;
  for (let j = 0; j <= m; j++) dp[0][j] = j;
  for (let i = 1; i <= n; i++) {
    for (let j = 1; j <= m; j++) {
      const cost = a[i - 1] === b[j - 1] ? 0 : 1;
      let val = Math.min(dp[i - 1][j] + 1, dp[i][j - 1] + 1, dp[i - 1][j - 1] + cost);
      if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) val = Math.min(val, dp[i - 2][j - 2] + 1);
      dp[i][j] = val;
    }
  }
  return dp[n][m];
}
```

---

## 4. Circuit Breaker Multi-Modelo & Sanitizador de Errores RPC

```ts
const congestedByScope = new Map<string, number>();

export function isRetryableAiError(err: unknown): boolean {
  const msg = String((err as Error)?.message || err || "");
  return /(429|RESOURCE_EXHAUSTED|503|UNAVAILABLE|overloaded|404|NOT_FOUND|AbortError|TimeoutError|timed out)/i.test(msg);
}

export function markModelHealthy(scope: string, model: string) {
  congestedByScope.delete(`${scope}:${model}`);
}

export function markModelCongested(scope: string, model: string, err?: unknown) {
  const msg = String((err as Error)?.message || err || "");
  const ttl = /(404|NOT_FOUND)/i.test(msg) ? 3_600_000 : /(PerDay|per day)/i.test(msg) ? 1_800_000 : 300_000;
  congestedByScope.set(`${scope}:${model}`, Date.now() + ttl);
}

export function buildHealthyCandidateModels(scope: string, preferred: string, fallbacks: string[]): string[] {
  const now = Date.now();
  const unique = Array.from(new Set([preferred, ...fallbacks].filter(Boolean)));
  return [
    ...unique.filter((m) => (congestedByScope.get(`${scope}:${m}`) || 0) <= now),
    ...unique.filter((m) => (congestedByScope.get(`${scope}:${m}`) || 0) > now),
  ];
}

export function formatAiErrorForUser(error: unknown, agentLabel = "Asistente IA"): string {
  const raw = String((error as Error)?.message || error || "").trim();
  if (raw && !raw.includes("{") && !raw.includes("RESOURCE_EXHAUSTED") && raw.length < 220) return raw;
  if (/API_KEY_INVALID|401|403/.test(raw)) return `La API Key de ${agentLabel} es inválida o expiró.`;
  if (/429|RESOURCE_EXHAUSTED|quota/i.test(raw)) return `Alta demanda temporal en ${agentLabel}. Toca "Reintentar consulta" en unos segundos.`;
  if (/AbortError|TimeoutError|timed out/i.test(raw)) return `La consulta tardó más de lo esperado. Toca "Reintentar consulta".`;
  return `No se pudo completar la consulta en ${agentLabel}. Toca "Reintentar consulta".`;
}
```

> **Regla Multi-Tool:** En bucles de herramientas (`round < 3`), preserva `thought` y `thoughtSignature` en `modelParts`. Si al cerrar las rondas `toolsUsed.length > 0 && !filter.getCleanText().trim()`, dispara un turno de síntesis final con `includeTools: false`.

---

## 5. Hook Cliente `useAgentStreamChat()` (Suavizador 60fps + Smart Scroll)

```tsx
"use client";

import { useCallback, useEffect, useRef, useState } from "react";

interface ActiveStreamSmoother {
  assistantId: string;
  targetText: string;
  displayedLen: number;
  lastTs: number;
  rafId: number | null;
  donePayload: { message: AgentChatMessage; chatId: string } | null;
  completed: boolean;
  reducedMotion: boolean;
}

export function useSmartStreamScroll(dependency: unknown) {
  const scrollRef = useRef<HTMLDivElement>(null);
  const [isPinned, setIsPinned] = useState(true);

  const handleScroll = useCallback(() => {
    const el = scrollRef.current;
    if (!el) return;
    setIsPinned(el.scrollHeight - el.scrollTop - el.clientHeight <= 80);
  }, []);

  useEffect(() => {
    if (!isPinned || !scrollRef.current) return;
    scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
  }, [dependency, isPinned]);

  const jumpToLatest = useCallback(() => {
    const el = scrollRef.current;
    if (!el) return;
    setIsPinned(true);
    el.scrollTo({ top: el.scrollHeight, behavior: "smooth" });
  }, []);

  return { scrollRef, handleScroll, showJumpButton: !isPinned, jumpToLatest };
}

export function useAgentStreamChat(endpoint: string, userId: string | null) {
  const [messages, setMessages] = useState<Array<AgentChatMessage & { pending?: boolean; isStreamingText?: boolean; liveStages?: AgentStage[]; isError?: boolean; retryPrompt?: string }>>([]);
  const [chatId, setChatId] = useState<string | null>(null);
  const [isSending, setIsSending] = useState(false);

  const inFlightRef = useRef(false);
  const abortRef = useRef<AbortController | null>(null);
  const streamRef = useRef<ActiveStreamSmoother | null>(null);
  const lastUidRef = useRef<string | null>(userId);
  const stateRef = useRef({ messages, chatId });
  stateRef.current = { messages, chatId };

  const stopRaf = useCallback(() => {
    if (streamRef.current?.rafId != null) cancelAnimationFrame(streamRef.current.rafId);
    streamRef.current = null;
  }, []);

  const abortTurn = useCallback(() => {
    abortRef.current?.abort();
    abortRef.current = null;
    stopRaf();
    inFlightRef.current = false;
    setIsSending(false);
  }, [stopRaf]);

  useEffect(() => () => abortTurn(), [abortTurn]);

  useEffect(() => {
    if (lastUidRef.current !== userId) {
      abortTurn();
      setMessages([]);
      setChatId(null);
      lastUidRef.current = userId;
    }
  }, [userId, abortTurn]);

  const patchAssistant = useCallback((id: string, fn: (m: any) => any) => {
    setMessages((prev) => prev.map((m) => (m.id === id ? fn(m) : m)));
  }, []);

  const commitDone = useCallback((st: ActiveStreamSmoother) => {
    if (!st.donePayload || st.completed) return;
    st.completed = true;
    st.rafId = null;
    const done = st.donePayload;
    patchAssistant(st.assistantId, () => ({ ...done.message, id: st.assistantId, pending: false, isStreamingText: false }));
    if (done.chatId) setChatId(done.chatId);
    inFlightRef.current = false;
    setIsSending(false);
    if (streamRef.current === st) streamRef.current = null;
  }, [patchAssistant]);

  const ensureRaf = useCallback(() => {
    const st = streamRef.current;
    if (!st || st.completed || st.rafId != null) return;
    const tick = (now: number) => {
      const cur = streamRef.current;
      if (!cur || cur.completed) return;
      const dt = Math.min(0.06, Math.max(0.008, (now - cur.lastTs) / 1000));
      cur.lastTs = now;
      if (cur.reducedMotion || (typeof document !== "undefined" && document.hidden)) {
        if (cur.donePayload) { commitDone(cur); return; }
        cur.displayedLen = cur.targetText.length;
        patchAssistant(cur.assistantId, (m) => ({ ...m, content: cur.targetText, isStreamingText: true }));
        cur.rafId = null;
        return;
      }
      const backlog = Math.max(0, cur.targetText.length - cur.displayedLen);
      if (backlog > 0) {
        const speed = Math.min(950, (cur.donePayload ? 240 : 135) + backlog * 4.8);
        let nextLen = Math.min(cur.targetText.length, cur.displayedLen + Math.max(1, Math.round(speed * dt)));
        if (nextLen < cur.targetText.length) {
          const code = cur.targetText.charCodeAt(nextLen - 1);
          if (code >= 0xd800 && code <= 0xdbff) nextLen += 1; // Protege pares subrogados UTF-16
        }
        cur.displayedLen = nextLen;
        patchAssistant(cur.assistantId, (m) => ({ ...m, content: cur.targetText.slice(0, cur.displayedLen), isStreamingText: true }));
      }
      if (cur.donePayload && cur.displayedLen >= cur.targetText.length) { commitDone(cur); return; }
      cur.rafId = cur.displayedLen < cur.targetText.length || cur.donePayload ? requestAnimationFrame(tick) : null;
    };
    st.lastTs = performance.now();
    st.rafId = requestAnimationFrame(tick);
  }, [commitDone, patchAssistant]);

  const send = useCallback(async (prompt: string, audio?: { base64: string; mimeType: string }) => {
    const clean = prompt.trim();
    if ((!clean && !audio) || inFlightRef.current) return;
    inFlightRef.current = true;
    setIsSending(true);
    stopRaf();

    const userIdMsg = `u_${Date.now()}`;
    const assistantId = `a_${Date.now()}`;
    const history = stateRef.current.messages
      .filter((m) => !m.pending && !m.isError && m.content)
      .slice(-4)
      .map((m) => ({ role: m.role, content: m.content.replace(/<<OPCIONES>>[\s\S]*$/i, "").slice(0, 480) }));

    setMessages((prev) => [
      ...prev,
      { id: userIdMsg, role: "user", content: clean || "Nota de voz", createdAt: Date.now(), viaVoice: Boolean(audio) },
      { id: assistantId, role: "assistant", content: "", createdAt: Date.now(), pending: true, liveStages: [] },
    ]);

    const reducedMotion = Boolean(typeof window !== "undefined" && window.matchMedia?.("(prefers-reduced-motion: reduce)").matches);
    streamRef.current = { assistantId, targetText: "", displayedLen: 0, lastTs: performance.now(), rafId: null, donePayload: null, completed: false, reducedMotion };
    const controller = new AbortController();
    abortRef.current = controller;

    try {
      const res = await fetch(endpoint, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        signal: controller.signal,
        body: JSON.stringify({ chatId: stateRef.current.chatId, message: clean, audioBase64: audio?.base64, audioMimeType: audio?.mimeType, history }),
      });
      if (!res.ok || !res.body) throw new Error("No se pudo conectar con el asistente.");
      const reader = res.body.getReader();
      const decoder = new TextDecoder();
      let buffer = "";

      for (;;) {
        const { value, done } = await reader.read();
        if (done) break;
        buffer += decoder.decode(value, { stream: true });
        const lines = buffer.split("\n");
        buffer = lines.pop() || "";
        for (const line of lines) {
          if (!line.trim()) continue;
          const ev = JSON.parse(line) as AgentStreamEvent;
          if (ev.type === "stage") {
            patchAssistant(assistantId, (m) => {
              const stages = [...(m.liveStages || [])];
              const idx = stages.findIndex((s) => s.id === ev.stage.id);
              if (idx >= 0) stages[idx] = ev.stage; else stages.push(ev.stage);
              return { ...m, liveStages: stages };
            });
          } else if (ev.type === "meta" && ev.transcript) {
            setMessages((prev) => prev.map((m) => (m.id === userIdMsg ? { ...m, content: ev.transcript as string } : m)));
          } else if (ev.type === "delta" && streamRef.current?.assistantId === assistantId) {
            streamRef.current.targetText += ev.text;
            ensureRaf();
          } else if (ev.type === "done" && streamRef.current?.assistantId === assistantId) {
            streamRef.current.targetText = ev.message.content || streamRef.current.targetText;
            streamRef.current.donePayload = { message: ev.message, chatId: ev.chatId };
            if (streamRef.current.displayedLen >= streamRef.current.targetText.length) commitDone(streamRef.current);
            else ensureRaf();
          } else if (ev.type === "error") {
            throw new Error(ev.error);
          }
        }
      }
    } catch (err) {
      if ((err as Error)?.name === "AbortError" || controller.signal.aborted) return;
      stopRaf();
      inFlightRef.current = false;
      setIsSending(false);
      patchAssistant(assistantId, (m) => ({ ...m, pending: false, isStreamingText: false, isError: true, retryPrompt: clean, content: formatAiErrorForUser(err) }));
    }
  }, [commitDone, endpoint, ensureRaf, patchAssistant, stopRaf]);

  return { messages, isSending, send, abortTurn };
}
```

---

## 6. Reglas de Captura Híbrida de Voz y Persistencia FIFO `10 × 24`

- **Voz en 1 Turno (`useVoiceCapture`):** Inicia `MediaRecorder` en paralelo con `SpeechRecognition` (`lang = 'es-CR'`, `interimResults = true`). Al detener, retorna `{ base64, mimeType, preview }`. En servidor: si `preview.length >= 6`, inyecta el audio junto al prompt y extrae `[TRANSCRIPCIÓN: ...]` del stream principal ahorrando 1 llamada previa.
- **Persistencia Transaccional FIFO (`10 × 24`):**
  1. Sanitiza con `stripUndefined()` antes de persistir, eliminando `audioDataUrl` y acotando tablas guardadas a `50` filas.
  2. Dentro de `db.runTransaction(async (tx) => ...)`, lee el doc objetivo y (si es nuevo) consulta la subcolección ordenada únicamente por `orderBy('updatedAt', 'desc')` (índice simple automático).
  3. Recorta `messages.slice(-24)` al guardar y elimina cualquier chat excedente `others.slice(9)` en la misma transacción.
