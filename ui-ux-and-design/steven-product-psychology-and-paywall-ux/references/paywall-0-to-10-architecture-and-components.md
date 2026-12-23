# Paywall 0/10 → 10/10 — Arquitectura y Componentes React/Tailwind

Implementación completa lista para producción correspondiente a `steven-product-psychology-and-paywall-ux`. Cubre los 5 saltos de conversión (`2/10` Outcome → `4/10` Price Anchor → `6/10` Social Proof → `8/10` Objection FAQ + Trial Reminder → `10/10` Fitts's Law CTA) respetando contraste WCAG AA y transparencia total de facturación.

---

```tsx
"use client";

import React, { useState } from "react";

export interface PaywallPlan {
  id: string;
  name: string;
  badge?: string;
  dailyLabel: string;
  billingSummary: string;
  trialLabel?: string;
  recommended?: boolean;
}

export interface ComparisonRow {
  label: string;
  productValue: string;
  altOneValue: string;
  altTwoValue: string;
}

export interface VerifiedReview {
  id: string;
  author: string;
  role: string;
  rating: number;
  quote: string;
}

export interface PaywallFaq {
  question: string;
  answer: string;
}

export interface PaywallProps {
  outcomeHeadline: string;
  outcomeSubcopy: string;
  targetDateLabel: string;
  plans: PaywallPlan[];
  comparisonColumns: [string, string, string];
  comparisonRows: ComparisonRow[];
  reviews: VerifiedReview[];
  faqs: PaywallFaq[];
  reminderPromise: string;
  ctaLabel: string;
  onStartPlan: (planId: string) => void;
}

export function HighCraftPaywall({
  outcomeHeadline,
  outcomeSubcopy,
  targetDateLabel,
  plans,
  comparisonColumns,
  comparisonRows,
  reviews,
  faqs,
  reminderPromise,
  ctaLabel,
  onStartPlan,
}: PaywallProps) {
  const defaultPlan = plans.find((p) => p.recommended)?.id ?? plans[0]?.id ?? "";
  const [selectedPlanId, setSelectedPlanId] = useState<string>(defaultPlan);
  const [openFaqIndex, setOpenFaqIndex] = useState<number | null>(0);

  const activePlan = plans.find((p) => p.id === selectedPlanId) ?? plans[0];

  return (
    <div className="min-h-[100svh] bg-neutral-950 text-neutral-50 pb-32">
      <div className="mx-auto max-w-md px-5 pt-8 space-y-8">
        {/* 2/10: Outcome-Oriented Messaging + Target Date */}
        <header className="space-y-3">
          <h1 className="text-3xl font-semibold tracking-tight text-balance">
            {outcomeHeadline}
          </h1>
          <p className="text-sm leading-relaxed text-neutral-300 text-pretty">
            {outcomeSubcopy}
          </p>
          <div className="inline-flex items-center gap-2 rounded-lg border border-emerald-500/30 bg-emerald-950/60 px-3 py-2 text-xs font-medium text-emerald-200">
            <span>Target milestone:</span>
            <strong className="font-semibold text-white">{targetDateLabel}</strong>
          </div>
        </header>

        {/* 4/10: Transparent Plan Selection + Price Framing */}
        <section aria-label="Subscription plans" className="space-y-3">
          {plans.map((plan) => {
            const isSelected = plan.id === selectedPlanId;
            return (
              <button
                key={plan.id}
                type="button"
                onClick={() => setSelectedPlanId(plan.id)}
                aria-pressed={isSelected}
                className={[
                  "w-full rounded-2xl border p-4 text-left transition-all duration-150 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-emerald-400",
                  isSelected
                    ? "border-emerald-400 bg-neutral-900 shadow-[0_8px_28px_-8px_rgba(16,185,129,0.35)]"
                    : "border-neutral-800 bg-neutral-900/50 hover:border-neutral-700",
                ].join(" ")}
              >
                <div className="flex items-start justify-between gap-3">
                  <div>
                    <div className="flex items-center gap-2">
                      <span className="text-base font-semibold text-white">{plan.name}</span>
                      {plan.badge && (
                        <span className="rounded-md bg-emerald-500/20 px-2 py-0.5 text-xs font-medium text-emerald-300">
                          {plan.badge}
                        </span>
                      )}
                    </div>
                    <p className="mt-1 text-xs text-neutral-300">{plan.billingSummary}</p>
                  </div>
                  <div className="text-right tabular-nums">
                    <div className="text-lg font-semibold text-white">{plan.dailyLabel}</div>
                    {plan.trialLabel && (
                      <div className="text-xs text-emerald-300">{plan.trialLabel}</div>
                    )}
                  </div>
                </div>
              </button>
            );
          })}
        </section>

        {/* 4/10: Price Anchoring Comparison Matrix */}
        <section aria-label="Cost comparison" className="space-y-3">
          <h2 className="text-sm font-semibold text-neutral-200">What it costs</h2>
          <div className="overflow-hidden rounded-2xl border border-neutral-800 bg-neutral-900/70">
            <table className="w-full text-left text-xs tabular-nums">
              <thead className="border-b border-neutral-800 bg-neutral-900 text-neutral-300">
                <tr>
                  <th className="px-3 py-2.5 font-medium">Compare</th>
                  <th className="px-3 py-2.5 font-semibold text-emerald-300">
                    {comparisonColumns[0]}
                  </th>
                  <th className="px-3 py-2.5 font-medium">{comparisonColumns[1]}</th>
                  <th className="px-3 py-2.5 font-medium">{comparisonColumns[2]}</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-neutral-800/80">
                {comparisonRows.map((row) => (
                  <tr key={row.label}>
                    <td className="px-3 py-2.5 text-neutral-200">{row.label}</td>
                    <td className="px-3 py-2.5 font-semibold text-emerald-300">
                      {row.productValue}
                    </td>
                    <td className="px-3 py-2.5 text-neutral-400">{row.altOneValue}</td>
                    <td className="px-3 py-2.5 text-neutral-400">{row.altTwoValue}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>

        {/* 6/10: Verified Social Proof (>= 5 real reviews recommended) */}
        {reviews.length > 0 && (
          <section aria-label="Verified customer reviews" className="space-y-3">
            <h2 className="text-sm font-semibold text-neutral-200">What members say</h2>
            <div className="space-y-2.5">
              {reviews.map((rev) => (
                <article
                  key={rev.id}
                  className="rounded-2xl border border-neutral-800 bg-neutral-900/70 p-4 space-y-2"
                >
                  <div className="flex items-center justify-between text-xs">
                    <span className="font-semibold text-white">
                      {rev.author} · <span className="font-normal text-neutral-400">{rev.role}</span>
                    </span>
                    <span aria-label={`${rev.rating} out of 5 stars`} className="text-amber-400">
                      {"★".repeat(Math.max(1, Math.min(5, Math.round(rev.rating))))}
                    </span>
                  </div>
                  <p className="text-xs leading-relaxed text-neutral-300">{rev.quote}</p>
                </article>
              ))}
            </div>
          </section>
        )}

        {/* 8/10: Objection-Handling FAQ + Trial Reminder Promise */}
        <section aria-label="Common questions" className="space-y-3">
          <h2 className="text-sm font-semibold text-neutral-200">Questions</h2>
          <div className="divide-y divide-neutral-800 rounded-2xl border border-neutral-800 bg-neutral-900/70">
            {faqs.map((faq, idx) => {
              const isOpen = openFaqIndex === idx;
              return (
                <div key={faq.question}>
                  <button
                    type="button"
                    aria-expanded={isOpen}
                    onClick={() => setOpenFaqIndex(isOpen ? null : idx)}
                    className="flex w-full items-center justify-between gap-4 px-4 py-3.5 text-left text-sm font-medium text-neutral-100 focus-visible:outline-2 focus-visible:outline-emerald-400"
                  >
                    <span>{faq.question}</span>
                    <span
                      aria-hidden="true"
                      className={`inline-block transition-transform duration-200 ${
                        isOpen ? "rotate-45" : "rotate-0"
                      }`}
                    >
                      +
                    </span>
                  </button>
                  {isOpen && (
                    <p className="px-4 pb-4 text-xs leading-relaxed text-neutral-300">
                      {faq.answer}
                    </p>
                  )}
                </div>
              );
            })}
          </div>
        </section>
      </div>

      {/* 10/10: Sticky Fitts's Law Accent CTA + Transparent Reminder Promise */}
      <div className="fixed inset-x-0 bottom-0 border-t border-neutral-800 bg-neutral-950/95 px-5 pt-3 pb-[max(1rem,env(safe-area-inset-bottom))] backdrop-blur-md">
        <div className="mx-auto max-w-md space-y-2">
          <p className="text-center text-xs text-neutral-300">{reminderPromise}</p>
          <button
            type="button"
            onClick={() => activePlan && onStartPlan(activePlan.id)}
            className="w-full min-h-[54px] rounded-xl bg-emerald-500 px-6 py-3.5 text-base font-semibold text-neutral-950 transition-transform duration-150 ease-out hover:bg-emerald-400 active:scale-[0.98] whitespace-nowrap focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-emerald-300"
          >
            {ctaLabel}
          </button>
          {activePlan && (
            <p className="text-center text-[11px] text-neutral-400">
              {activePlan.billingSummary} · Cancel anytime in 1 tap.
            </p>
          )}
        </div>
      </div>
    </div>
  );
}
```
