# Blueprints de Skills por Tipo (`AI Skills`)

Elige el blueprint que mejor encaja con el material de origen antes de redactar `SKILL.md`.

---

## Blueprint 1 — Skill Visual / Motion / UI Forense (desde `video_edit_forensic_analyzer`)
**Ideal para:** replicar estilos de reels, comerciales SaaS, animaciones de UI, sistemas visuales de coding demos.
- **Carpeta:** `skills/motion-graphics-styles/motion-gra-<slug>/` (o `ui-ux-and-design/<slug>/` si es solo UI web).
- **Estructura recomendada:**
  - `SKILL.md`:
    1. Galería de referencia (`./assets/style-board.jpg`, `./assets/ref_01..`)
    2. Paleta cromática (tabla con token semántico, `#HEX`, rol exacto) y tipografía (familias, pesos, tracking, `tabular-nums`)
    3. Cuándo usarla y stack técnico compatible
    4. Tabla resumen de física/tiempos (beat, duración en `f / ms`, stagger, curva `cubic-bezier`/GSAP, efectos, `z-index`)
    5. Reglas de oro y anti-patrones del estilo
    6. Verificación visual final
  - `references/forensic-breakdown-and-recipes.md`: tabla frame por frame completa (`F:0000 → F:XXXX`), cue sheet de SFX y recetas de código copiables.
  - `assets/`: `ref_01..` y `style-board.jpg`.
  - `examples/`: composición mínima reproducible si aplica.

---

## Blueprint 2 — Skill de Flujo Técnico / Coding / Arquitectura
**Ideal para:** tutoriales de coding analizados, playbooks de deploy, arquitecturas de módulos, integraciones API.
- **Carpeta:** `skills/<crm-and-saas|cloud-deploy-and-security|ui-ux-and-design>/<slug>/`
- **Estructura recomendada:**
  - `SKILL.md`:
    1. Paso 0: pre-checks / detección de proyecto
    2. Reglas inquebrantables (límites de seguridad, qué no romper)
    3. Flujo numerado fase por fase con comandos exactos
    4. Trampas conocidas (gotchas) y troubleshooting rápido
    5. Checklist de verificación post-cambio
  - `references/`: contratos de datos, payloads JSON, casos borde por framework.
  - `scripts/`: scripts de scaffolding, análisis AST/config o lint.

---

## Blueprint 3 — Wrapper de CLI / MCP / Tooling
**Ideal para:** dominar herramientas externas (`yt-dlp`, `earshot`, `ffmpeg`, `agensi`, `davinci`).
- **Carpeta:** `skills/<tools|video-editing|affinity-photo>/<slug>/`
- **Estructura recomendada:**
  - `SKILL.md`:
    1. Diagnóstico e instalación (1 comando o doctor script)
    2. Jerarquía de uso (cuándo usar MCP vs CLI vs fallback)
    3. Comandos del día a día con flags verificados (solo flags probados)
    4. Trampas de versión / OS (macOS vs Windows vs Linux)
  - `scripts/`: `check_*.py` / `install_*.py` en stdlib pura.

---

## Blueprint 4 — Auditoría / Guardrails
**Ideal para:** checklists de QA, seguridad, diseño anti-slop, revisión pre-deploy.
- **Estructura recomendada:**
  - `SKILL.md`: tabla de severidad (`BLOCKER` / `WARN` / `INFO`), lista exacta de controles numerados, formato del reporte final y regla de no aprobar sin evidencia ejecutada.
