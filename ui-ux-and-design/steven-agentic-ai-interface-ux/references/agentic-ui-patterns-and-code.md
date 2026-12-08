# Componentes UI React/TypeScript para Interfaces Agénticas (Traza, Click-Pap y Renderizado)

Implementaciones modulares y listas para copiar correspondientes a `steven-agentic-ai-interface-ux`. Diseñadas para trazabilidad en vivo colapsable, recomendación rápida Click-Pap y renderizado semántico seguro sin `dangerouslySetInnerHTML`. Para reportes visuales progresivos, HITL con `Undo`, errores sanitizados y citas, revisa [`./visual-reports-hitl-and-citations.md`](./visual-reports-hitl-and-citations.md).

---

## 1. `<LiveStageTrace />` & `<TraceSummaryCard />` (Traza en Vivo → Resumen Colapsable)

```tsx
"use client";

import React, { useState } from "react";
import { Check, ChevronDown, Database, Loader2, Lock, Mic, ShieldCheck, Sparkles, X } from "lucide-react";

export type AgentStageIconKind = "context" | "voice" | "rbac" | "retrieval" | "tools" | "compose";
export type AgentStageStatus = "active" | "done" | "blocked" | "error";

export interface AgentStage {
  id: string;
  iconKind: AgentStageIconKind;
  label: string;
  detail?: string;
  status: AgentStageStatus;
}

export interface AgentTraceSummary {
  scopeLabel: string;
  modelUsed: string;
  elapsedMs: number;
  stages: AgentStage[];
  toolsCount?: number;
  blockedCount?: number;
}

const STAGE_ICONS: Record<AgentStageIconKind, typeof ShieldCheck> = {
  context: ShieldCheck,
  voice: Mic,
  rbac: Lock,
  retrieval: Database,
  tools: Database,
  compose: Sparkles,
};

function StageRow({ stage, index }: { stage: AgentStage; index: number }) {
  const Icon = STAGE_ICONS[stage.iconKind] || Database;
  const active = stage.status === "active";
  const tone = active
    ? "border-emerald-500/35 bg-emerald-500/10 text-emerald-600"
    : stage.status === "done"
      ? "border-emerald-500/25 bg-emerald-500/10 text-emerald-600"
      : stage.status === "blocked"
        ? "border-amber-500/30 bg-amber-500/10 text-amber-600"
        : "border-rose-500/30 bg-rose-500/10 text-rose-600";

  return (
    <li
      className="flex items-start gap-2 animate-in fade-in-0 slide-in-from-left-1 duration-200 fill-mode-both motion-reduce:animate-none"
      style={{ animationDelay: `${index * 35}ms` }}
    >
      <span className={`relative mt-px flex h-5 w-5 shrink-0 items-center justify-center rounded-md border ${tone}`}>
        {stage.status === "done" ? <Check className="h-3 w-3" strokeWidth={2.25} />
          : stage.status === "blocked" ? <Lock className="h-3 w-3" strokeWidth={2} />
          : stage.status === "error" ? <X className="h-3 w-3" strokeWidth={2.25} />
          : <Icon className="h-3 w-3" strokeWidth={2} />}
        {active && <span aria-hidden className="absolute inset-0 rounded-md ring-2 ring-emerald-500/25 animate-ping motion-reduce:animate-none" />}
      </span>
      <div className="min-w-0 leading-tight">
        <p className={`text-xs font-medium ${active ? "text-neutral-950" : "text-neutral-700"}`}>{stage.label}</p>
        {stage.detail && <p className="mt-0.5 truncate text-[11px] text-neutral-500">{stage.detail}</p>}
      </div>
    </li>
  );
}

export function LiveStageTrace({ stages }: { stages: AgentStage[] }) {
  const current = [...stages].reverse().find((s) => s.status === "active") || stages[stages.length - 1];
  return (
    <div className="w-full rounded-2xl border border-emerald-500/25 bg-white p-3 shadow-xs" role="status" aria-live="polite">
      <div className="mb-2 flex items-center gap-2 text-xs font-semibold text-neutral-900">
        <Loader2 className="h-3.5 w-3.5 shrink-0 animate-spin text-emerald-600 motion-reduce:animate-none" />
        <span className="truncate">{current ? `${current.label}…` : "Procesando consulta…"}</span>
      </div>
      <ol className="space-y-1.5">
        {stages.map((s, i) => <StageRow key={s.id} stage={s} index={i} />)}
      </ol>
    </div>
  );
}

export function TraceSummaryCard({ trace }: { trace: AgentTraceSummary }) {
  const [expanded, setExpanded] = useState(false);
  const secs = (trace.elapsedMs / 1000).toFixed(1);
  const tools = trace.toolsCount ?? 0;

  return (
    <div className="w-full rounded-xl border border-neutral-200/80 bg-neutral-50/70">
      <button
        type="button"
        onClick={() => setExpanded((v) => !v)}
        aria-expanded={expanded}
        className="flex min-h-[36px] w-full items-center gap-2 rounded-xl px-2.5 py-1.5 text-left text-[11px] text-neutral-600 transition-colors hover:bg-neutral-100"
      >
        <span className="flex h-4 w-4 shrink-0 items-center justify-center rounded-full bg-emerald-500/15 text-emerald-600">
          <Check className="h-2.5 w-2.5" strokeWidth={2.75} />
        </span>
        <span className="min-w-0 flex-1 truncate">
          <strong className="font-semibold text-neutral-900">
            {tools > 0 ? `Consultó ${tools} ${tools === 1 ? "herramienta" : "herramientas"}` : "Análisis completado"}
          </strong>
          {` · ${trace.scopeLabel} · `}
          <span className="tabular-nums">{secs}s</span>
          {Boolean(trace.blockedCount) && ` · ${trace.blockedCount} restringidas`}
        </span>
        <ChevronDown className={`h-3.5 w-3.5 shrink-0 transition-transform duration-200 ${expanded ? "rotate-180" : ""}`} />
      </button>
      <div className={`grid transition-[grid-template-rows] duration-200 motion-reduce:transition-none ${expanded ? "grid-rows-[1fr]" : "grid-rows-[0fr]"}`}>
        <div className="overflow-hidden">
          <div className="space-y-2 border-t border-neutral-200/70 px-2.5 pb-2.5 pt-2">
            <ol className="space-y-1.5">{trace.stages.map((s, i) => <StageRow key={s.id} stage={s} index={i} />)}</ol>
            <p className="font-mono text-[10px] text-neutral-500">Modelo: {trace.modelUsed}</p>
          </div>
        </div>
      </div>
    </div>
  );
}
```

---

## 2. `<QuickOptionsClickPapBar />` (Recomendaciones Interactivas `<<OPCIONES>>`)

```tsx
"use client";

import React from "react";
import { Sparkles } from "lucide-react";

export interface QuickOption {
  label: string;
  prompt: string;
}

export function resolveQuickOptions(msg: { quickOptions?: QuickOption[]; suggestions?: string[] }): QuickOption[] {
  if (Array.isArray(msg.quickOptions) && msg.quickOptions.length > 0) {
    return msg.quickOptions
      .map((o) => ({ label: String(o?.label || "").trim(), prompt: String(o?.prompt || "").trim() }))
      .filter((o) => o.label && o.prompt)
      .slice(0, 4);
  }
  if (Array.isArray(msg.suggestions) && msg.suggestions.length > 0) {
    return msg.suggestions.map((s) => String(s || "").trim()).filter(Boolean).slice(0, 4).map((s) => ({ label: s, prompt: s }));
  }
  return [];
}

export function QuickOptionsClickPapBar({
  options,
  disabled = false,
  onSelect,
}: {
  options: QuickOption[];
  disabled?: boolean;
  onSelect: (prompt: string) => void;
}) {
  if (!options.length) return null;
  return (
    <div className="w-full space-y-1.5 pt-1" role="group" aria-label="Opciones rápidas de seguimiento">
      <div className="flex items-center gap-1 px-0.5 text-[10.5px] font-medium text-emerald-700">
        <Sparkles className="h-3 w-3 shrink-0" />
        <span>Continúa con un toque:</span>
      </div>
      <div className="flex flex-wrap gap-1.5">
        {options.map((opt, idx) => (
          <button
            key={`${idx}-${opt.label}`}
            type="button"
            disabled={disabled}
            onClick={() => onSelect(opt.prompt)}
            className="min-h-[36px] rounded-xl border border-emerald-500/30 bg-emerald-500/[0.06] px-3 py-1.5 text-left text-xs font-medium text-neutral-900 transition-all hover:border-emerald-500/60 hover:bg-emerald-500/15 active:scale-[0.98] disabled:cursor-not-allowed disabled:opacity-50"
          >
            {opt.label}
          </button>
        ))}
      </div>
    </div>
  );
}
```

---

## 3. `<SemanticAiMessageRenderer />` (Sin `dangerouslySetInnerHTML`)

Soporta teclas táctiles `[[Botón]]`, pasos numerados con riel vertical, callouts `> Regla:` / `> Automático:` / `> Importante:` / `> Sin acceso:`, tablas Markdown con `tabular-nums` y cursor de streaming anclado al último bloque.

```tsx
"use client";

import React, { Fragment } from "react";
import { AlertTriangle, Lock, Ruler, Workflow } from "lucide-react";

type Block =
  | { kind: "heading"; text: string }
  | { kind: "steps"; items: string[]; start: number }
  | { kind: "bullets"; items: string[] }
  | { kind: "callout"; variant: "regla" | "auto" | "importante" | "acceso"; text: string }
  | { kind: "table"; headers: string[]; rows: string[][] }
  | { kind: "para"; text: string };

const CALLOUT_STYLES = {
  regla: { label: "Regla", Icon: Ruler, cls: "border-amber-500/25 bg-amber-500/[0.06] text-amber-900" },
  auto: { label: "Automático", Icon: Workflow, cls: "border-emerald-500/25 bg-emerald-500/[0.05] text-neutral-900" },
  importante: { label: "Importante", Icon: AlertTriangle, cls: "border-rose-500/25 bg-rose-500/[0.06] text-rose-900" },
  acceso: { label: "Sin acceso", Icon: Lock, cls: "border-neutral-300 bg-neutral-100 text-neutral-700" },
};

export function stripOptionMarkers(raw: string): string {
  const cut = raw.search(/<<(?:OPCIONES|SIGUIENTES)>>/i);
  return (cut >= 0 ? raw.slice(0, cut) : raw).trimEnd();
}

function renderInline(text: string) {
  return text.split(/(\[\[[^\]]+\]\]|\*\*[^*]+\*\*|`[^`]+`)/g).filter(Boolean).map((p, i) => {
    if (p.startsWith("[[")) {
      return (
        <kbd key={i} className="mx-0.5 inline-flex items-center rounded-md border border-neutral-300 bg-white px-1.5 py-px text-[12px] font-medium text-neutral-900 shadow-[inset_0_-1.5px_0_rgba(0,0,0,0.12)]">
          {p.slice(2, -2)}
        </kbd>
      );
    }
    if (p.startsWith("**")) return <strong key={i} className="font-semibold text-neutral-950">{p.slice(2, -2)}</strong>;
    if (p.startsWith("`")) return <code key={i} className="rounded bg-neutral-100 px-1 py-px font-mono text-[11.5px]">{p.slice(1, -1)}</code>;
    return <Fragment key={i}>{p}</Fragment>;
  });
}

function parseBlocks(raw: string): Block[] {
  const lines = stripOptionMarkers(raw).split("\n");
  const blocks: Block[] = [];
  let para: string[] = [];
  const flush = () => { if (para.length) { blocks.push({ kind: "para", text: para.join(" ") }); para = []; } };

  for (let i = 0; i < lines.length; i++) {
    const line = lines[i].trim();
    if (!line) { flush(); continue; }
    if (line.startsWith("|") && line.includes("|", 1)) {
      flush();
      const tbl: string[] = [];
      while (i < lines.length && lines[i].trim().startsWith("|")) { tbl.push(lines[i].trim()); i++; }
      i--;
      const rows = tbl.filter((r) => !/^\|?[\s:-]+(\|[\s:-]+)+\|?$/.test(r))
        .map((r) => r.replace(/^\|/, "").replace(/\|$/, "").split("|").map((c) => c.trim()));
      if (rows.length) blocks.push({ kind: "table", headers: rows[0], rows: rows.slice(1) });
      continue;
    }
    const step = line.match(/^(\d+)[.)]\s+(.*)$/);
    const bullet = line.match(/^[-*•]\s+(.*)$/);
    const last = blocks[blocks.length - 1];
    if (step) {
      flush();
      if (last?.kind === "steps") last.items.push(step[2]);
      else blocks.push({ kind: "steps", items: [step[2]], start: Number(step[1]) || 1 });
    } else if (bullet) {
      flush();
      if (last?.kind === "bullets") last.items.push(bullet[1]);
      else blocks.push({ kind: "bullets", items: [bullet[1]] });
    } else if (line.startsWith(">")) {
      flush();
      const clean = line.replace(/^>\s*/, "");
      const m = clean.match(/^(regla|autom[aá]tico|importante|sin acceso)\s*:\s*/i);
      const k = (m?.[1] || "").toLowerCase();
      const variant = k.startsWith("regla") ? "regla" : k.startsWith("imp") ? "importante" : k.startsWith("sin") ? "acceso" : "auto";
      blocks.push({ kind: "callout", variant, text: m ? clean.slice(m[0].length) : clean });
    } else if (/^#{1,4}\s+/.test(line)) {
      flush();
      blocks.push({ kind: "heading", text: line.replace(/^#{1,4}\s+/, "") });
    } else {
      para.push(line);
    }
  }
  flush();
  return blocks;
}

export function SemanticAiMessageRenderer({ content, streaming = false }: { content: string; streaming?: boolean }) {
  const blocks = parseBlocks(content);
  const cursor = streaming ? <span aria-hidden className="ml-0.5 inline-block h-3.5 w-[2px] translate-y-0.5 animate-pulse bg-emerald-600" /> : null;

  return (
    <div className="space-y-2.5 text-[13.5px] leading-relaxed text-neutral-800">
      {blocks.map((b, idx) => {
        const isLast = idx === blocks.length - 1;
        if (b.kind === "heading") return <h4 key={idx} className="pt-1 font-semibold text-neutral-950">{renderInline(b.text)}{isLast && cursor}</h4>;
        if (b.kind === "steps") {
          return (
            <ol key={idx} className="relative space-y-0">
              {b.items.map((item, j) => (
                <li key={j} className="relative flex gap-3 pb-3 last:pb-0">
                  {j < b.items.length - 1 && <span aria-hidden className="absolute bottom-0 left-[11px] top-7 w-px bg-neutral-200" />}
                  <span className="relative z-[1] mt-0.5 flex h-[23px] w-[23px] shrink-0 items-center justify-center rounded-full border border-emerald-500/30 bg-emerald-500/10 text-[11px] font-semibold tabular-nums text-emerald-700">
                    {b.start + j}
                  </span>
                  <span className="min-w-0 pt-px">{renderInline(item)}{isLast && j === b.items.length - 1 && cursor}</span>
                </li>
              ))}
            </ol>
          );
        }
        if (b.kind === "bullets") {
          return (
            <ul key={idx} className="space-y-1.5">
              {b.items.map((item, j) => (
                <li key={j} className="flex gap-2">
                  <span aria-hidden className="mt-2 h-1.5 w-1.5 shrink-0 rounded-full bg-emerald-500" />
                  <span className="min-w-0">{renderInline(item)}{isLast && j === b.items.length - 1 && cursor}</span>
                </li>
              ))}
            </ul>
          );
        }
        if (b.kind === "callout") {
          const { label, Icon, cls } = CALLOUT_STYLES[b.variant];
          return (
            <div key={idx} className={`flex gap-2.5 rounded-xl border px-3 py-2 text-xs leading-snug ${cls}`}>
              <Icon className="mt-px h-4 w-4 shrink-0" />
              <p className="min-w-0"><strong>{label}: </strong>{renderInline(b.text)}{isLast && cursor}</p>
            </div>
          );
        }
        if (b.kind === "table") {
          return (
            <div key={idx} className="overflow-x-auto rounded-xl border border-neutral-200 bg-white">
              <table className="w-full border-collapse text-left text-[11px]">
                <thead className="border-b border-neutral-200 bg-neutral-50 text-[10px] font-bold uppercase text-neutral-500">
                  <tr>{b.headers.map((h, hi) => <th key={hi} className="whitespace-nowrap px-2.5 py-1.5">{renderInline(h)}</th>)}</tr>
                </thead>
                <tbody className="divide-y divide-neutral-100">
                  {b.rows.map((r, ri) => (
                    <tr key={ri}>{b.headers.map((_, ci) => <td key={ci} className="whitespace-nowrap px-2.5 py-1.5 font-mono tabular-nums">{r[ci] ? renderInline(r[ci]) : "—"}</td>)}</tr>
                  ))}
                </tbody>
              </table>
            </div>
          );
        }
        return <p key={idx}>{renderInline(b.text)}{isLast && cursor}</p>;
      })}
      {blocks.length === 0 && cursor}
    </div>
  );
}
```
