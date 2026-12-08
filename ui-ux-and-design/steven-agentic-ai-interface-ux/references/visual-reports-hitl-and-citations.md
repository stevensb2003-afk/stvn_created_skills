# Reportes Progresivos, HITL, Errores Sanitizados y Citas

Componentes React/TypeScript complementarios de `steven-agentic-ai-interface-ux` para revelación progresiva de reportes visuales, control humano (*Human-in-the-Loop*) con `Undo` optimista, tarjetas de error con reintento 1-clic, citas *origin-aware* y *brushing & linking*.

---

## 1. `<ProgressiveVisualReportCard />` (Cascada Post-Stream de KPIs, Barras y Tablas)

```tsx
"use client";

import React, { useEffect, useRef, useState } from "react";

export interface VisualReportData {
  title: string;
  subtitle: string;
  periodLabel: string;
  kpis: Array<{ label: string; value: string; sublabel?: string }>;
  breakdownRows?: Array<{ label: string; formattedAmount: string; percentage: number }>;
  tableColumns?: string[];
  tableRows?: Array<Record<string, string | number>>;
}

export function ProgressiveVisualReportCard({
  report,
  animateProgressive = false,
  onProgressiveTick,
}: {
  report: VisualReportData;
  animateProgressive?: boolean;
  onProgressiveTick?: () => void;
}) {
  const totalRows = report.tableRows?.length ?? 0;
  const [barsExpanded, setBarsExpanded] = useState(!animateProgressive);
  const [visibleRows, setVisibleRows] = useState(animateProgressive ? 0 : totalRows);
  const tickRef = useRef(onProgressiveTick);
  tickRef.current = onProgressiveTick;

  useEffect(() => {
    const reduced = typeof window !== "undefined" && window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;
    if (!animateProgressive || reduced) {
      setBarsExpanded(true);
      setVisibleRows(totalRows);
      return;
    }
    setBarsExpanded(false);
    setVisibleRows(0);
    const barTimer = setTimeout(() => { setBarsExpanded(true); tickRef.current?.(); }, 90);
    if (totalRows === 0) return () => clearTimeout(barTimer);

    let intervalId: ReturnType<typeof setInterval> | null = null;
    const step = Math.max(1, Math.ceil(totalRows / 26));
    const startTimer = setTimeout(() => {
      setVisibleRows((prev) => Math.max(prev, Math.min(totalRows, step)));
      tickRef.current?.();
      intervalId = setInterval(() => {
        setVisibleRows((prev) => {
          const next = Math.min(totalRows, prev + step);
          if (next >= totalRows && intervalId) { clearInterval(intervalId); intervalId = null; }
          tickRef.current?.();
          return next;
        });
      }, 38);
    }, 150);

    return () => { clearTimeout(barTimer); clearTimeout(startTimer); if (intervalId) clearInterval(intervalId); };
  }, [animateProgressive, totalRows, report.title]);

  const rows = report.tableRows ? report.tableRows.slice(0, visibleRows) : [];
  return (
    <div className="space-y-3 rounded-2xl border border-neutral-200 bg-white p-3.5 text-xs shadow-xs">
      <div className="flex items-start justify-between gap-2 border-b border-neutral-200 pb-2">
        <div>
          <h4 className="text-sm font-bold text-neutral-950">{report.title}</h4>
          <p className="text-[11px] text-neutral-500">{report.subtitle}</p>
        </div>
        <span className="rounded-lg bg-neutral-100 px-2 py-1 font-mono text-[10px] text-neutral-600">{report.periodLabel}</span>
      </div>
      <div className="grid grid-cols-2 gap-2 sm:grid-cols-4">
        {report.kpis.map((k, idx) => (
          <div key={idx} style={animateProgressive ? { animationDelay: `${idx * 55}ms` } : undefined} className="rounded-xl border border-neutral-200/80 bg-neutral-50/60 p-2.5 animate-in fade-in-0 slide-in-from-top-1 duration-200 fill-mode-both">
            <span className="block truncate text-[10px] font-bold uppercase text-neutral-500">{k.label}</span>
            <span className="mt-0.5 block font-mono text-sm font-bold tabular-nums text-neutral-950">{k.value}</span>
          </div>
        ))}
      </div>
      {report.breakdownRows && report.breakdownRows.length > 0 && (
        <div className="space-y-1.5">
          {report.breakdownRows.map((row, idx) => (
            <div key={idx} className="space-y-1">
              <div className="flex justify-between text-[11px]">
                <span className="font-semibold">{row.label}</span>
                <span className="font-mono font-bold tabular-nums">{row.formattedAmount} ({row.percentage}%)</span>
              </div>
              <div className="h-1.5 w-full overflow-hidden rounded-full bg-neutral-100">
                <div className="h-full rounded-full bg-emerald-600 transition-[width] duration-500 ease-out" style={{ width: barsExpanded ? `${Math.max(4, row.percentage)}%` : "0%" }} />
              </div>
            </div>
          ))}
        </div>
      )}
      {report.tableColumns && rows.length > 0 && (
        <div className="overflow-x-auto rounded-xl border border-neutral-200">
          <table className="w-full border-collapse text-left text-[11px]">
            <thead className="border-b border-neutral-200 bg-neutral-50 text-[10px] font-bold uppercase text-neutral-500">
              <tr>{report.tableColumns.map((c) => <th key={c} className="whitespace-nowrap px-2.5 py-1.5">{c}</th>)}</tr>
            </thead>
            <tbody className="divide-y divide-neutral-100">
              {rows.map((r, ri) => (
                <tr key={ri}>{report.tableColumns!.map((c) => <td key={c} className="whitespace-nowrap px-2.5 py-1.5 font-mono tabular-nums">{r[c] ?? "—"}</td>)}</tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
```

---

## 2. `<AgentActionConfirmationCard />` (HITL) & `<SanitizedAiErrorCard />` (Retry 1-Clic)

```tsx
"use client";

import React, { useEffect, useRef, useState } from "react";
import { AlertTriangle, RotateCcw } from "lucide-react";

export function AgentActionConfirmationCard({
  title,
  summary,
  endpointLabel,
  reversibleWithUndo = false,
  onCommit,
  onUndoServer,
  onDismiss,
}: {
  title: string;
  summary: string;
  endpointLabel?: string;
  reversibleWithUndo?: boolean;
  onCommit: () => Promise<void>;
  onUndoServer?: () => Promise<void>;
  onDismiss?: () => void;
}) {
  const [state, setState] = useState<"pending" | "executing" | "applied" | "dismissed" | "error">("pending");
  const timerRef = useRef<number | null>(null);

  useEffect(() => () => { if (timerRef.current) window.clearTimeout(timerRef.current); }, []);

  const handleConfirm = async () => {
    if (reversibleWithUndo) {
      setState("applied"); // 0ms Optimistic UI con ventana de gracia 4s
      timerRef.current = window.setTimeout(async () => {
        try { await onCommit(); } catch { setState("error"); }
      }, 4000);
      return;
    }
    setState("executing");
    try { await onCommit(); setState("applied"); } catch { setState("error"); }
  };

  const handleUndo = async () => {
    if (timerRef.current) { window.clearTimeout(timerRef.current); timerRef.current = null; setState("pending"); return; }
    setState("pending");
    await onUndoServer?.();
  };

  if (state === "dismissed") return null;

  return (
    <div className="rounded-2xl border border-neutral-200 bg-white p-3.5 text-xs shadow-xs">
      <div className="flex items-start justify-between gap-2">
        <div>
          <p className="font-bold text-neutral-950">{title}</p>
          <p className="mt-0.5 leading-relaxed text-neutral-600">{summary}</p>
        </div>
        {endpointLabel && <code className="shrink-0 font-mono text-[10px] text-neutral-400">{endpointLabel}</code>}
      </div>
      <div className="mt-3 flex flex-wrap items-center justify-end gap-2">
        {state === "pending" && (
          <>
            <button type="button" onClick={() => { setState("dismissed"); onDismiss?.(); }} className="min-h-[36px] rounded-xl border border-neutral-200 px-3 font-medium text-neutral-700 hover:bg-neutral-50">
              Descartar
            </button>
            <button type="button" onClick={() => void handleConfirm()} className="min-h-[36px] rounded-xl bg-neutral-950 px-3.5 font-semibold text-white hover:bg-neutral-800">
              Confirmar acción
            </button>
          </>
        )}
        {state === "executing" && <span className="text-neutral-500">Ejecutando operación…</span>}
        {state === "applied" && (
          <div className="flex w-full items-center justify-between rounded-xl bg-emerald-50 px-3 py-2 text-emerald-900">
            <span className="font-medium">Operación aplicada ✓</span>
            {reversibleWithUndo && <button type="button" onClick={() => void handleUndo()} className="font-semibold underline">Deshacer</button>}
          </div>
        )}
        {state === "error" && (
          <div className="flex w-full items-center justify-between rounded-xl bg-rose-50 px-3 py-2 text-rose-900">
            <span>No se pudo completar la acción.</span>
            <button type="button" onClick={() => setState("pending")} className="font-semibold underline">Reintentar</button>
          </div>
        )}
      </div>
    </div>
  );
}

export function SanitizedAiErrorCard({
  message,
  onRetry,
  disabled,
}: {
  message: string;
  onRetry?: () => void;
  disabled?: boolean;
}) {
  return (
    <div className="flex w-full flex-col gap-2 rounded-2xl border border-amber-500/40 bg-amber-500/10 px-3.5 py-2.5 text-xs text-amber-950">
      <div className="flex items-start gap-2">
        <AlertTriangle className="mt-0.5 h-4 w-4 shrink-0 text-amber-600" />
        <p className="flex-1 font-medium leading-relaxed">{message}</p>
      </div>
      {onRetry && (
        <div className="flex justify-end">
          <button
            type="button"
            disabled={disabled}
            onClick={onRetry}
            className="inline-flex min-h-[32px] items-center gap-1.5 rounded-lg border border-amber-500/40 bg-white px-2.5 py-1 text-[11px] font-bold text-amber-900 hover:bg-amber-500/15 disabled:opacity-50"
          >
            <RotateCcw className="h-3 w-3" />
            Reintentar consulta
          </button>
        </div>
      )}
    </div>
  );
}
```

---

## 3. `<OriginAwareCitation />` & `<BrushingLinkReport />`

```tsx
"use client";

import React, { useEffect, useRef, useState } from "react";

export function OriginAwareCitation({
  source,
}: {
  source: { index: number; title: string; snippet: string; url: string };
}) {
  const [open, setOpen] = useState(false);
  const ref = useRef<HTMLSpanElement>(null);

  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => e.key === "Escape" && setOpen(false);
    const onClick = (e: MouseEvent) => ref.current && !ref.current.contains(e.target as Node) && setOpen(false);
    document.addEventListener("keydown", onKey);
    document.addEventListener("mousedown", onClick);
    return () => { document.removeEventListener("keydown", onKey); document.removeEventListener("mousedown", onClick); };
  }, [open]);

  return (
    <span ref={ref} className="relative inline-block align-baseline">
      <button
        type="button"
        onClick={() => setOpen((v) => !v)}
        aria-expanded={open}
        className="mx-0.5 inline-flex h-5 min-w-[20px] items-center justify-center rounded-md bg-neutral-200/80 px-1 text-[11px] font-semibold tabular-nums hover:bg-neutral-900 hover:text-white"
      >
        {source.index}
      </button>
      {open && (
        <div role="dialog" style={{ transformOrigin: "bottom left" }} className="absolute bottom-full left-0 z-30 mb-2 w-72 rounded-xl border border-neutral-200 bg-white p-3 text-left shadow-lg">
          <p className="text-xs font-semibold text-neutral-900">{source.title}</p>
          <p className="mt-1 line-clamp-3 text-xs text-neutral-600">“{source.snippet}”</p>
          <a href={source.url} target="_blank" rel="noreferrer" className="mt-2 inline-block text-xs font-medium underline">Abrir fuente →</a>
        </div>
      )}
    </span>
  );
}

export function BrushingLinkReport({ items }: { items: Array<{ id: string; label: string; value: number; summaryText: string }> }) {
  const [activeId, setActiveId] = useState<string | null>(null);
  const maxVal = Math.max(1, ...items.map((i) => i.value));

  return (
    <div className="grid gap-4 rounded-2xl border border-neutral-200 bg-white p-4 md:grid-cols-2">
      <div className="space-y-2 text-sm text-neutral-700">
        {items.map((it) => {
          const hl = activeId === it.id;
          return (
            <p key={it.id} onMouseEnter={() => setActiveId(it.id)} onMouseLeave={() => setActiveId(null)} className={`cursor-pointer rounded-lg px-2 py-1 transition-opacity ${hl ? "bg-amber-50 text-neutral-950" : activeId ? "opacity-45" : "opacity-100"}`}>
              <strong>{it.label}:</strong> {it.summaryText}
            </p>
          );
        })}
      </div>
      <div className="flex flex-col justify-center gap-2.5">
        {items.map((it) => {
          const pct = Math.round((it.value / maxVal) * 100);
          return (
            <div key={it.id} onMouseEnter={() => setActiveId(it.id)} onMouseLeave={() => setActiveId(null)} className={`cursor-pointer space-y-1 transition-opacity ${activeId && activeId !== it.id ? "opacity-40" : "opacity-100"}`}>
              <div className="flex justify-between text-xs font-medium"><span>{it.label}</span><span className="tabular-nums">{it.value}</span></div>
              <div className="h-2.5 w-full overflow-hidden rounded-full bg-neutral-100">
                <div className="h-full rounded-full transition-colors" style={{ width: `${pct}%`, backgroundColor: activeId === it.id ? "oklch(0.62 0.19 35)" : "oklch(0.28 0.02 250)" }} />
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
```
