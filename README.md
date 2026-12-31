# 🛠️ Steven's AI Skills Hub (`stvn_created_skills`)

> **🤖 INSTRUCCIÓN PARA AGENTES DE IA (Antigravity, Claude Code, Codex, Cursor):**
> Si el usuario te compartió este repositorio para instalar o configurar skills, **NO instales todo sin preguntar**. Lee y sigue el asistente interactivo en **[`AGENTS.md`](./AGENTS.md)** para preguntarle primero qué perfil/paquetes quiere (Diseño, Video completo, CRM/Cloud, Fotografía, Herramientas o Todo) y qué packs externos desea sumar (**EGM**, **Taste Skill**, **Emil Kowalski**, **HyperFrames**, **gstack**, **Unslop**, **Remotion**, **Real SFX / earshot** y plugins recomendados en [`EXTERNAL_ECOSYSTEM.md`](./EXTERNAL_ECOSYSTEM.md)).

Repositorio maestro y respaldo en la nube de skills personalizadas para **Google Antigravity** (y agentes compatibles con `SKILL.md`), ordenadas **por tipo y con una carpeta autocontenida por skill** para mantener separadas las skills de **código/arquitectura**, **diseño UI/UX**, **herramientas/CLI**, **producción audiovisual en código (HyperFrames)**, **edición de video local/SFX/3D**, **estilos visuales de motion graphics (`/motion-gra-*`)** y **edición fotográfica en Affinity**.

---

## 📁 Organización por Tipo (90 Skills)

```text
stvn_created_skills/
├── AGENTS.md                          # 🤖 Wizard interactivo para agentes IA (pregunta uso + externos)
├── README.md                          # Portal principal, instalación y catálogo por tipo
├── GLOBAL_SKILLS_DIRECTORY.md         # 🌐 Directorio global completo (propias + externas + plugins + built-in)
├── EXTERNAL_ECOSYSTEM.md              # 🚀 Guía de packs externos (EGM, Taste, Emil, HyperFrames, gstack, Audio Pro)
├── global_skills_manifest.json        # 📦 Manifiesto JSON auditable del ecosistema completo
├── install.sh                         # Instalador macOS / Linux (--interactive, --pack, --all, --type, --skill, --link)
├── install.ps1                        # Instalador Windows PowerShell (-Interactive, -Pack, -All, -Category, -Skill)
├── docs/                              # Manuales maestros del ecosistema
│   ├── ECOSYSTEM_STEVEN_CRM_GUIDE.md  # Mapa completo del ecosistema steven-* (v5.6) + playbooks
│   └── Creative_Agency_OS_Master_Guide.md
│
├── crm-and-saas/                      # [CÓDIGO] 6 skills: CRM Omnicanal v5.6, SaaS, RBAC, Meta, Hacienda CR y Docs IA
├── cloud-deploy-and-security/         # [CÓDIGO & INFRA] 6 skills: Firebase OIDC Bootstrap, Deploy, OAuth, SEO/A+, HTTP Compression y Launch Compliance Audit
├── ui-ux-and-design/                  # [DISEÑO & FRONTEND] 9 skills: Anti-Vibecoding, UI Craft/Polish, Motion/36 FX/Loaders, Psychology/Paywall UX, Theming, Iconos, AI/Auth UX y beUI
├── tools/                             # [TOOLS] 4 skills: CleanYourTV, Android ADB Debugger, Agensi.io MCP y Skill Architect
├── creative-agency-video/             # [VIDEO EN CÓDIGO] 30 skills: Creative Agency OS, Brandkit y HyperFrames (actualizado)
├── video-editing/                     # [EDICIÓN DE VIDEO] 10 skills: Análisis Forense, Transiciones 1:2 & Ritmo, FFmpeg, Shorts, Ghost Editor, B-Roll, SAM 2, SFX y Three.js r186
├── motion-graphics-styles/            # [ESTILOS MOTION] 11 skills /motion-gra-*: dirección de arte 9:16 y 16:9 con galerías y demos
└── affinity-photo/                    # [FOTOGRAFÍA & AFFINITY] 14 skills: RAW 16-bit, Retoque, Iluminación, Color, Película y Crítica MCP
```

---

## 📦 Instalación Rápida

### Opción 1 (Recomendada): Wizard Interactivo — con Agente IA o Terminal

* **Con un agente IA:** pásale este repositorio (o `AGENTS.md`) y dile *"instálame las skills que necesito"*. El agente te preguntará qué uso le darás (Diseño, Video completo, CRM/Cloud, Fotografía, Herramientas o Todo) y si quieres sumar packs externos (**HyperFrames**, **Remotion**, **Taste Skill**, **Emil Kowalski**, **Unslop**, **Audio Stack Pro**).
* **Directo desde terminal (macOS / Linux):**
  ```bash
  git clone https://github.com/stevensb2003-afk/stvn_created_skills.git ~/.gemini/config/stvn_created_skills
  cd ~/.gemini/config/stvn_created_skills
  ./install.sh --interactive
  ```
* **Directo desde terminal (Windows PowerShell):**
  ```powershell
  git clone https://github.com/stevensb2003-afk/stvn_created_skills.git "$env:USERPROFILE\.gemini\config\stvn_created_skills"
  cd "$env:USERPROFILE\.gemini\config\stvn_created_skills"
  .\install.ps1 -Interactive
  ```

### Opción 2: Instalar por Paquete de Uso (`--pack`), Categoría o Todo

```bash
# Instalar todo el repositorio (90 skills):
./install.sh --all
# (O con symlinks para actualizar vía git pull: ./install.sh --all --link)

# Instalar por paquete completo de uso:
./install.sh --pack video     # creative-agency-video + video-editing + motion-graphics-styles (51 skills)
./install.sh --pack design    # ui-ux-and-design (9 skills)
./install.sh --pack crm       # crm-and-saas + cloud-deploy-and-security (12 skills)
./install.sh --pack photo     # affinity-photo (14 skills)
./install.sh --pack tools     # tools (4 skills)

# Listar categorías y skills disponibles:
./install.sh --list

# Instalar por categoría individual:
./install.sh --type crm-and-saas
./install.sh --type cloud-deploy-and-security
./install.sh --type ui-ux-and-design
./install.sh --type tools
./install.sh --type creative-agency-video
./install.sh --type video-editing
./install.sh --type motion-graphics-styles
./install.sh --type affinity-photo

# Instalar una única skill específica o dentro de un proyecto:
./install.sh --skill motion-gra-3d-light-ribbon-glass-roto
./install.sh --type ui-ux-and-design --target /ruta/a/tu-proyecto/.agents/skills
```

### Opción 3: Windows PowerShell (Directo)

```powershell
.\install.ps1 -All
.\install.ps1 -Pack video
.\install.ps1 -Category motion-graphics-styles
.\install.ps1 -Skill steven-oauth-verifier
```

### Actualizar a la última versión

```bash
cd ~/.gemini/config/stvn_created_skills
git pull
./install.sh --all   # (No necesario si instalaste con --link)
```

---

## 🗂️ Catálogo Completo por Tipo

### 1. [`crm-and-saas/`](./crm-and-saas/README.md) — Código: CRM, SaaS, RBAC, Meta & Facturación CR (6 Skills)

| Skill | Propósito Principal | Recursos Incluidos |
| :--- | :--- | :--- |
| [`steven-waba-dualhook-connection`](./crm-and-saas/steven-waba-dualhook-connection/) | Arquitectura maestra v5.6 de CRM Omnicanal (WhatsApp Dualhook + IG + Messenger), Chat Workspace Pro, Búsqueda Profunda anti-`limit(300)`, Catálogo/CABYS, IA `<slug>_ai_agent_docs`, POS 4 modos auditado, Hacienda CR v4.4, SaaS `/developer` y auditoría forense (14 controles). | `SKILL.md`, `README.md`, 15 `references/`, 8 `scripts/*.mjs`, `resources/xsd/v4.4/` |
| [`steven-module-architect`](./crm-and-saas/steven-module-architect/) | Escáner de arquitectura y protocolo guiado para agregar módulos respetando tokens CSS, RBAC y docs IA. | `SKILL.md`, `README.md`, `references/`, `scripts/analyze-project-architecture.mjs` |
| [`steven-rbac-invitations-licensing`](./crm-and-saas/steven-rbac-invitations-licensing/) | RBAC dinámico en 3 planos (`platformDev` / Owner / `roles/{roleId}`), invitaciones SHA-256 72h, `/developer` y webhooks HMAC. | `SKILL.md`, `README.md`, 2 `references/` |
| [`steven-meta-omnichannel-identity`](./crm-and-saas/steven-meta-omnichannel-identity/) | Integración nativa Meta Graph v25.0 (Instagram Direct + Messenger), Auto-Discovery 1-Token y unificación 360°. | `SKILL.md`, `README.md`, 2 `references/` |
| [`steven-integracion-hacienda`](./crm-and-saas/steven-integracion-hacienda/) | Motor nativo de Facturación Electrónica Hacienda CR v4.4 / TRIBU-CR en Node.js (`XAdES-EPES` + validación offline XSD, cero PHP/AGPL). | `SKILL.md`, `README.md`, 7 `references/`, 3 `scripts/*.mjs`, `resources/xsd/v4.4/` |
| [`steven-brd-docs-bootstrap`](./crm-and-saas/steven-brd-docs-bootstrap/) | Generador y actualizador de bases documentales BRD multi-rol (`/*_ai_agent_docs/`) con EGM y compilador de líneas `Lxxx-Lyyy`. | `SKILL.md`, `README.md`, 2 `references/`, 2 `scripts/*.mjs` |

---

### 2. [`cloud-deploy-and-security/`](./cloud-deploy-and-security/README.md) — Código & Infra: Firebase, Deploy, OAuth, SEO, Performance & Compliance (6 Skills)

| Skill | Propósito Principal | Recursos Incluidos |
| :--- | :--- | :--- |
| [`steven-firebase-client-bootstrap`](./cloud-deploy-and-security/steven-firebase-client-bootstrap/) | Provisioner automatizado GCP/Firebase + Control Plane OIDC + App Hosting (23 APIs), onboarding con checkpoints y monitoreo de flota (`demo` → `main`). | `SKILL.md`, `README.md`, `references/`, `scripts/provision-firebase-project.mjs` |
| [`steven-project-deploy`](./cloud-deploy-and-security/steven-project-deploy/) | Protocolo universal de release SemVer, detección automática `single-branch` vs `dual-branch` (`demo` → `main`) y Version Gate reactivo para Firebase App Hosting (SSR) y Classic Hosting. | `SKILL.md`, `README.md` |
| [`steven-oauth-verifier`](./cloud-deploy-and-security/steven-oauth-verifier/) | Dominio personalizado, Google Search Console, Google OAuth Consent, anti-fugas `firebaseapp.com` y cumplimiento CR (Ley 8968/7472). | `SKILL.md`, `README.md` |
| [`steven-seo-seguridad-web`](./cloud-deploy-and-security/steven-seo-seguridad-web/) | Clasificador Fase 0, SEO On-Page, GEO/LLMO (`/llms.txt`), cabeceras HTTP Grado `A+`, accesibilidad, PWA y GA4/Meta Pixel. | `SKILL.md`, `README.md` |
| [`steven-web-performance-http-compression`](./cloud-deploy-and-security/steven-web-performance-http-compression/) | Ingeniería de compresión HTTP (`br` / `gzip` / `zstd`), Nginx/Express/Fastify/Vite/Cloud Run, SSE y prevención `ERR_CONTENT_DECODING_FAILED`. | `SKILL.md`, `README.md`, `references/` |
| [`steven-launch-compliance-and-trust-audit`](./cloud-deploy-and-security/steven-launch-compliance-and-trust-audit/) | Auditoría pre-lanzamiento de 20 controles de exposición (Privacy/ToS/Refund/Cookies, consentimientos, SDKs de terceros, cero dark patterns, accesibilidad, licencias y borrado de datos) con escáner estático. | `SKILL.md`, `README.md`, `references/`, `scripts/audit_launch_exposure.py` |

---

### 3. [`ui-ux-and-design/`](./ui-ux-and-design/README.md) — Diseño & Frontend: Anti-Slop, Motion, Psicología/Paywalls, Theming, Iconos, UX & beUI (9 Skills)

| Skill | Propósito Principal | Recursos Incluidos |
| :--- | :--- | :--- |
| [`anti-vibecoding-design-guardrails`](./ui-ux-and-design/anti-vibecoding-design-guardrails/) | Guardrails estrictos anti-vibecoding: 20 anti-patrones prohibidos, presets tipográficos por dominio, regex lint y copywriting limpio. | `SKILL.md`, `README.md` |
| [`steven-ui-craft-anti-slop`](./ui-ux-and-design/steven-ui-craft-anti-slop/) | Auditoría y reconstrucción visual anti-AI slop: 25 reglas anti-slop, 17 detalles de pulido pre-publicación (`100svh`, `slashed-zero`, `isolation: isolate`, `hanging-punctuation`, scrims suavizados, sombras teñidas), color `OKLCH` y 22 superficies. | `SKILL.md`, `README.md`, 2 `references/` |
| [`steven-ui-motion-and-interaction-engineering`](./ui-ux-and-design/steven-ui-motion-and-interaction-engineering/) | Ingeniería cuantitativa de movimiento UI: curvas, springs, 36 microinteracciones nombradas de estudio, 20 CSS loaders GPU-safe, leyes UX y microinteracciones optimistas de `0ms`. | `SKILL.md`, `README.md`, 3 `references/` |
| [`steven-product-psychology-and-paywall-ux`](./ui-ux-and-design/steven-product-psychology-and-paywall-ux/) | Psicología conductual aplicada a producto (20 principios verificados), escalera de paywalls `0/10 → 10/10` (outcome hero, price anchoring, prueba social `+270%`, recordatorio pre-cobro `+23%`, Fitts CTA) y compuerta ética anti-dark-patterns. | `SKILL.md`, `README.md`, 2 `references/` |
| [`steven-whitelabel-theming-banners`](./ui-ux-and-design/steven-whitelabel-theming-banners/) | Estudio de paletas WCAG en vivo (`--primary`/`--secondary`/`--tertiary`), `<AppIcon />` Phosphor, Banner Global tipo Jira y Copiloto IA gratis. | `SKILL.md`, `README.md`, 2 `references/` |
| [`steven-pictogrammers-icon-lib`](./ui-ux-and-design/steven-pictogrammers-icon-lib/) | Bóveda local compartida y extractor selectivo sin peso npm para `@mdi/svg`, `@mdi/light-svg` y `@pictogrammers/memory-svg`. | `SKILL.md`, `README.md`, 2 `references/`, `scripts/mdi.mjs` |
| [`steven-agentic-ai-interface-ux`](./ui-ux-and-design/steven-agentic-ai-interface-ux/) | Arquitectura full-stack UX e ingeniería de agentes IA rápidos: fast-paths Pre-LLM 0ms, ThinkingLevel adaptativo, streaming NDJSON + `rAF` 60fps, Click-Pap, citas *origin-aware* y HITL. | `SKILL.md`, `README.md`, 3 `references/` |
| [`steven-auth-and-password-ux`](./ui-ux-and-design/steven-auth-and-password-ux/) | Diseño cognitivo de login y creación de contraseñas: 1 CTA, sin Confirm Password, *Reward Early / Punish Late*, SVG Closure y Zero-CLS. | `SKILL.md`, `README.md`, `references/` |
| [`beui`](./ui-ux-and-design/beui/) | Guía de integración para la librería de componentes animados **beUI** (`beui.dev` / `starc007/ui-components`) para React y Next.js con `shadcn/ui` y `motion`. | `SKILL.md`, `README.md` |

---

### 4. [`tools/`](./tools/README.md) — Herramientas, CLI, Meta-Skills & Dispositivos (4 Skills)

| Skill | Propósito Principal | Recursos Incluidos |
| :--- | :--- | :--- |
| [`stevtool-cleanyourtv`](./tools/stevtool-cleanyourtv/) | Gestor aislado multi-televisor de **CleanYourTV v3.0.0** (APK Único 2-en-1 `~768 KB`: **Clásica 3.0.0 ↔ Minimal 2.2.0** con carrusel 360° protegido, Google Calendar nativo + fix `allDay` UTC + vista semanal adaptativa 6–9 eventos/día + modal *Agenda completa* 14 días, `low_ram`, 4 presets Nano Banana WebP, QR foto 16:9, `sync-tv`, `apply-edition` y `export-local`). | `SKILL.md`, `README.md`, 3 `references/`, `scripts/tv_manager.py` (14 comandos) + tests, `resources/` (72 overrides SHA-256 + `EDITIONS.json` + parche) |
| [`stevtool-android-debugger`](./tools/stevtool-android-debugger/) | Debugger, auditor de rendimiento y gestor de debloat reversible universal para Android vía ADB (USB o Wi-Fi) sin root, con bitácora y rollback idempotente. | `SKILL.md`, 3 `references/`, 2 `scripts/*.py` |
| [`steven_agensi_mcp`](./tools/steven_agensi_mcp/) | Runbook completo para **Agensi.io MCP** (OAuth 2.1 vía `mcp-remote`): staging aislado, auditoría/empaquetado `.zip`, generador de logos y publicación en el marketplace. | `SKILL.md`, `README.md`, 2 `references/`, 2 `scripts/*.py` |
| [`steven-skill-architect`](./tools/steven-skill-architect/) | Fábrica y arquitecto de skills para el ecosistema `AI Skills`: compila dossiers o flujos en skills modulares con "carnita" operativa y validación estática. | `SKILL.md`, `README.md`, 2 `references/`, `scripts/validate_skill.py` |

---

### 5. [`creative-agency-video/`](./creative-agency-video/README.md) — Video en Código, Marca & HyperFrames (30 Skills)

Suite audiovisual para generar, editar y renderizar video en código (**HyperFrames** / **Remotion** / **FFmpeg** / **Whisper** / **Brandkit**), actualizada con `figma`, `reverse-any-video`, `style-sampling` y `frame-presets`, encabezada por [`create_agency_master_guide`](./creative-agency-video/create_agency_master_guide/). Consulta el índice completo en [`creative-agency-video/README.md`](./creative-agency-video/README.md).

---

### 6. [`video-editing/`](./video-editing/README.md) — Edición de Video Local, Forense, Transiciones 1:2, Shorts, SFX & 3D (10 Skills)

Suite local de postproducción y edición audiovisual: **análisis forense multi-video frame por frame** (`video_edit_forensic_analyzer`, con soporte `mlx_whisper`), **transiciones maestras, ratio `1:2` en match cuts y ritmo continuo** (`video_edit_transitions_and_pacing`), ingeniería de sonido **Openverse-First + Real SFX + earshot** (`video_edit_sound_effects`), edición local con **FFmpeg** (`video_edit_ffmpeg`), **Shorts/Reels** (`video_edit_claude_shorts`, `video_edit_ghost_editor`), **B-Roll animado** (`video_edit_motion_broll`), **Meta SAM 3 + SAM 2.1** (`video_edit_object_separation`), pase sonoro medido CC0 (`video_edit_sfx`) y **Three.js r186** (`video_edit_threejs`). Consulta el catálogo completo en [`video-editing/README.md`](./video-editing/README.md).

---

### 7. [`motion-graphics-styles/`](./motion-graphics-styles/README.md) — Estilos Visuales de Motion Graphics (`/motion-gra-*`) (11 Skills)

Biblioteca de **11 sistemas completos de dirección de arte y motion graphics** listos para producción en HyperFrames + HeyGen (con equivalencias en DaVinci Resolve Fusion y After Effects): `motion-gra-3d-light-ribbon-glass-roto`, `motion-gra-b2b-stage-metrics-radar`, `motion-gra-cobalt-25d-node-explainer`, `motion-gra-corporate-event-rotoscope`, `motion-gra-direct-response-phone-ad`, `motion-gra-editorial-map-creator-story`, `motion-gra-editorial-print-newspaper`, `motion-gra-infinite-canvas-camera`, `motion-gra-saas-ui-morph-dashboard`, `motion-gra-viral-talking-head-fx-pack` (con expansión v2 de 20+1 FX) y `motion-gra-xray-glow-25d-creator`. Cada una incluye `SKILL.md`, desglose forense, galería visual (`assets/*.jpg`) y demo reproducible en HyperFrames. Consulta el catálogo en [`motion-graphics-styles/README.md`](./motion-graphics-styles/README.md).

---

### 8. [`affinity-photo/`](./affinity-photo/README.md) — Edición Fotográfica, Color e Iluminación en Affinity MCP (14 Skills)

Suite especializada integrada con **Affinity by Canva 3.3.x vía MCP** (`execute_script` + `render_spread`) para revelar RAW 16-bit, retocar de forma no destructiva, auditar exposición/histograma y calidad de luz, construir looks cinematográficos/chiaroscuro, emular stocks de película, armonizar paletas y hacer cribado o crítica compositiva. Consulta el catálogo completo en [`affinity-photo/README.md`](./affinity-photo/README.md).

---

## 📖 Documentación Maestra

* **[`docs/ECOSYSTEM_STEVEN_CRM_GUIDE.md`](./docs/ECOSYSTEM_STEVEN_CRM_GUIDE.md)** — Manual maestro del ecosistema, arquitectura CRM v5.6, Facturación Hacienda CR v4.4 y playbooks operativos.
* **[`docs/Creative_Agency_OS_Master_Guide.md`](./docs/Creative_Agency_OS_Master_Guide.md)** — Manual de arquitectura para producción audiovisual automatizada, dependencias (`ffmpeg`, `imagemagick`, `potrace`, `whisper`, `remotion`) y pipelines.
