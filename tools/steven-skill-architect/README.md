# `steven-skill-architect`

Skill de **Fase 2 (Fábrica de Skills)** para el ecosistema `AI Skills` / `stvn_created_skills`. Convierte dossiers forenses aprobados (de `video_edit_forensic_analyzer`), repositorios o flujos técnicos en skills autocontenidas con densidad operativa real ("carnita"), validación automática y compatibilidad multi-agente.

## Validar cualquier skill

```bash
python3 scripts/validate_skill.py /ruta/a/skills/<categoria>/<mi-skill>
```

## Estructura
- `SKILL.md` — Proceso de arquitectura y compilación en 5 fases.
- `scripts/validate_skill.py` — Validador estático (frontmatter YAML, links relativos, rutas personales/secretos, sintaxis `.py`/`.js`/`.mjs`, placeholders).
- `references/quality-rubric.md` — Rúbrica anti-slop ("carnita" vs "paja") e ingeniería de `description`.
- `references/skill-blueprints.md` — Blueprints listos por tipo de skill (Motion/UI Forense, Flujo Dev, Wrapper CLI/MCP, Guardrails).
