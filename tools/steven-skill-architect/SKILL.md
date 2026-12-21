---
name: steven-skill-architect
description: >-
  Arquitecto y compilador de skills de élite para el ecosistema AI Skills / stvn_created_skills
  (Google Antigravity, Claude Code, Codex y Cursor). Convierte dossiers forenses aprobados (de
  video_edit_forensic_analyzer), repositorios, runbooks o flujos complejos en skills autocontenidas
  con "carnita" operativa real, validación automática (validate_skill.py) e integración limpia al
  repositorio. Actívalo cuando el usuario diga "crea la skill", "compila la skill", "arma una skill
  nueva", "convierte este análisis en skill", "revisa/mejora esta skill" o invoque /steven-skill-architect.
---

# `steven-skill-architect` — Fábrica de Skills con Estándar de Producción

Skill de **Fase 2 (Diseño, Compilación, Validación e Integración)**. Toma investigación ya digerida (por ejemplo un `forensic_dossier.md` revisado con `video_edit_forensic_analyzer`, un repositorio de código o un procedimiento técnico) y construye una skill modular, portable y densa en valor real.

## Principios No Negociables ("Carnita Obligatoria")

1. **Cero paja genérica:** prohíbe frases vacías como *"usa colores armónicos"*, *"haz animaciones fluidas"*, *"escribe código limpio"*, *"optimiza según el caso"*. Sustitúyelas por **valores y reglas medibles** (`#07120D`, `16 f / 533 ms`, `cubic-bezier(0.16, 1, 0.3, 1)`, `-16 LUFS`, flags exactos, rutas reales).
2. **Siempre incluye "Qué NO hacer" (Anti-patrones y Trampas):** las mejores skills evitan errores caros nombrando explícitamente trampas reales (ej. `pip install earshot` vs GitHub, filtros faltantes en `ffmpeg`, CORS/headers, z-index o timings que rompen el layout).
3. **Progressive Disclosure (Economía de Contexto):**
   - `SKILL.md`: mapa ejecutivo, reglas críticas, flujo paso a paso y punteros claros (ideal **120–350 líneas**; nunca un muro monolítico de 1,200 líneas si puede modularizarse).
   - `references/`: tablas forenses completas, recetas multi-stack, esquemas JSON, checklists largos.
   - `scripts/`: automatización ejecutable real (Python 3 stdlib o Node) en lugar de pedirle al agente que reescriba el mismo script de cero cada vez.
   - `assets/` y `examples/`: capturas de referencia (`ref_01..`, `style-board.jpg`) y proyectos demo reproducibles cuando la skill es visual/motion.
4. **Portabilidad y Privacidad:** jamás dejes rutas absolutas de tu máquina (`/Users/<tu_usuario>/...` o `C:\Users\<tu_usuario>\...`), API keys, tokens ni nombres de clientes privados dentro de una skill compartible. Usa `<SKILL_DIR>`, `$HOME` o variables de entorno.
5. **Validación antes de entregar:** ninguna skill nueva se considera terminada hasta aprobar `scripts/validate_skill.py` sin errores.

---

## Flujo de Construcción en 5 Fases

### Fase 1 — Definir Contrato, Categoría y Blueprint
Antes de crear archivos, fija estas 5 piezas (si ya vienen de un dossier aprobado, extráelas de ahí; si faltan, pregúntalas en 1 turno):

1. **Ubicación en `AI Skills/skills/`:**
   | Categoría (`skills/<cat>/`) | Cuándo va aquí |
   |---|---|
   | `crm-and-saas/` | Arquitectura SaaS, CRM, RBAC, integraciones de negocio, docs BRD |
   | `cloud-deploy-and-security/` | Firebase/GCP, CI/CD, DNS/OAuth, SEO, seguridad HTTP, performance |
   | `ui-ux-and-design/` | Sistemas de diseño, frontend, microinteracciones CSS/React, UX |
   | `tools/` | CLIs, MCP runbooks, utilidades de sistema/dispositivos, meta-skills |
   | `creative-agency-video/` | Producción de video en código, HyperFrames, Brandkit, narrativa |
   | `video-editing/` | Edición local FFmpeg, análisis forense, audio/SFX, B-roll, SAM 2, 3D |
   | `motion-graphics-styles/` | Estilos visuales completos (`/motion-gra-*`) con galería + tabla por frame + demo |
   | `affinity-photo/` | Flujos y recetas de fotografía/color/iluminación en Affinity MCP |
2. **Nombre exacto:**
   - Si sigue la convención de un grupo (`motion-gra-*`, `steven-*`, `video_edit_*`, `affinity-*`), respétala.
   - Si planeas publicarla luego en Agensi o compartirla ampliamente, prefiere `kebab-case`.
3. **Blueprint aplicable:** elige en [references/skill-blueprints.md](./references/skill-blueprints.md) (Forense Motion/UI, Flujo/Runbook Dev, Wrapper CLI/MCP o Guardrails/Auditoría).
4. **Triggers de activación (`description`):** redacta en tercera persona indicando **qué hace**, **cuándo activarse** (frases reales en español e inglés, incluyendo el `/nombre-skill`) y **cuándo NO activarse** si puede chocar con otra skill vecina.
5. **Verificación final:** cómo comprueba el agente que su trabajo quedó bien (tests, screenshots, `ffprobe`, `earshot measure`, `check`, etc.).

### Fase 2 — Preparar Estructura de Carpetas
Crea la carpeta dentro del repositorio maestro (y si vas a probarla en vivo en Antigravity, instálala también en `~/.gemini/config/skills/<nombre>`):

```text
skills/<categoria>/<nombre-skill>/
├── SKILL.md                  # Obligatorio: frontmatter + reglas + flujo + punteros
├── README.md                 # Recomendado: resumen humano, requisitos e instalación
├── references/               # Guías técnicas, tablas forenses, recetas, troubleshooting
├── scripts/                  # Scripts ejecutables reutilizables (--help, stdlib cuando sea posible)
├── assets/                   # Imágenes de referencia / diagramas (si aplica)
└── examples/                 # Demo reproducible (si aplica)
```

### Fase 3 — Redactar con la Rúbrica Anti-Slop
Antes y después de escribir `SKILL.md` y `references/`, aplica [references/quality-rubric.md](./references/quality-rubric.md):
- Si la skill nació de `video_edit_forensic_analyzer`:
  - Copia/selecciona las capturas limpias (`ref_01..`, `overview_contact_sheet` o `style-board`) hacia `assets/` y enlázalas por ruta relativa (`./assets/...`).
  - Lleva la tabla forense completa (`F:In → F:Out`, `ms`, capas, curvas, cues) a `references/forensic-breakdown-and-recipes.md`, dejando en `SKILL.md` la tabla resumen de física/tiempos, paleta hex, tipografía y reglas de ejecución.
- Si es skill de **coding / UI / DevOps**:
  - Incluye el comando exacto de diagnóstico inicial (Paso 0), el orden estricto de ejecución, snippets completos (sin `// ... resto del código`), manejo de errores conocidos y comando de verificación final.
- Si incluye **scripts en `scripts/`**:
  - Hazlos portables (macOS/Linux/Windows), que resuelvan rutas relativas al propio script (`Path(__file__).resolve().parent.parent`), documenta sus flags en `SKILL.md` y pruébalos con `--help` o un caso real.

### Fase 4 — Auditoría Automática (`scripts/validate_skill.py`)
Ejecuta el validador incluido sobre la carpeta recién creada:

```bash
python3 "<SKILL_DIR>/scripts/validate_skill.py" "<RUTA_A_LA_SKILL>"
```

Opcionalmente, si la skill está pensada para publicarse como plugin/paquete estándar estrictamente `kebab-case`:
```bash
python3 "<SKILL_DIR>/scripts/validate_skill.py" "<RUTA_A_LA_SKILL>" --strict-kebab
```

Corrige cualquier `[FAIL]` (frontmatter faltante, enlaces relativos rotos, rutas `/Users/<usuario>` hardcodeadas, errores de sintaxis en `.py`/`.js`/`.mjs`, marcadores de plantilla sin resolver).

### Fase 5 — Integración al Repositorio `AI Skills` y Activación Local
Al pasar la validación:
1. **Actualiza el catálogo de la categoría:** agrega la fila de la nueva skill en `skills/<categoria>/README.md` (y ajusta el conteo en el título si lo muestra).
2. **Actualiza inventarios raíz si aplica:** si cambió el total de skills o se creó un paquete nuevo, actualiza `AI Skills/README.md` y `stvn_created_skills/README.md` / `AGENTS.md` según corresponda.
3. **Instala localmente para probarla ya:** copia (o enlaza) la skill hacia `~/.gemini/config/skills/<nombre-skill>` (o donde viva tu agente activo).
4. **Entrega al usuario:**
   - Lista de archivos creados/editados con enlaces clickables.
   - Resultado literal de `validate_skill.py` (y de pruebas de scripts si existen).
   - Recordatorio de sincronizar a GitHub cuando lo desee con:
     ```bash
     bash "<AI_SKILLS_REPO>/scripts/sync_skills.sh"
     ```
     *(Nota: nunca hagas `git push` sin confirmación explícita del usuario).*
