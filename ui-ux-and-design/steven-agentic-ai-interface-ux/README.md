# `steven-agentic-ai-interface-ux`

Arquitectura full-stack de **UX e ingeniería de alta velocidad para interfaces de chat, copilotos e IA agéntica**, combinando baja latencia real, streaming fluido a 60fps, transparencia operativa y renderizado verificable sin saltos visuales.

---

## 🧩 Los 4 Pilares

1. **Velocidad, Fast-Paths e Inmediatez de Inferencia:** fast-paths Pre-LLM en `0ms`, calibración adaptativa de `ThinkingLevel`/tokens y estrategia *0-Tool First Turn*.
2. **Streaming NDJSON, Suavizador `rAF` 60fps y Revelación Progresiva:** streaming Zero-CLS (`CLS < 0.05`) y Smart Auto-Scroll que respeta al usuario cuando sube a leer.
3. **Visibilidad de Procesamiento en Vivo & Recomendaciones Click-Pap:** *Labor Illusion* con tiempos reales en `tabular-nums`, traza de herramientas y sugerencias accionables `Click-Pap` (`<<OPCIONES>>`).
4. **Renderizado Semántico, HITL, Resiliencia y Persistencia Acotada:** citas verificables *origin-aware*, *Brushing & Linking* texto ↔ gráficos, aprobación *Human-in-the-Loop* con `Undo` optimista y persistencia controlada.

---

## 📂 Contenido de esta Carpeta

* [`SKILL.md`](./SKILL.md) — Especificación completa de los 4 pilares y **Checklist de Auditoría AI / Chat UX (14 puntos)**.
* [`references/agentic-ui-patterns-and-code.md`](./references/agentic-ui-patterns-and-code.md) — Componentes React + TypeScript listos para producción (traza, Click-Pap y renderizado).
* [`references/streaming-fastpaths-and-orchestration.md`](./references/streaming-fastpaths-and-orchestration.md) — Patrones de fast-paths Pre-LLM, orquestación, NDJSON y suavizador `rAF` 60fps.
* [`references/visual-reports-hitl-and-citations.md`](./references/visual-reports-hitl-and-citations.md) — Reportes visuales, citas *origin-aware*, *Brushing & Linking* y flujos HITL.

## 🚀 Instalación y Triggers

```bash
./install.sh --skill steven-agentic-ai-interface-ux
```

**Triggers:** `/steven-agentic-ai-interface-ux`, `/ai-ux`, `/chat-ux`.
