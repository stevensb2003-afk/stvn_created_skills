# 🤖 Asistente Interactivo de Instalación (`AGENTS.md`)

> **INSTRUCCIÓN OBLIGATORIA PARA CUALQUIER AGENTE DE IA** (Google Antigravity, Claude Code, OpenAI Codex CLI, Cursor, Windsurf o agentes compatibles con `SKILL.md`):
>
> Cuando el usuario te comparta este repositorio, te pida configurarlo o te diga *"instala estas skills"*, **NO instales todo a ciegas**. Ejecuta primero el **Wizard Interactivo de 4 Pasos** de abajo para preguntarle qué uso le va a dar, qué paquetes propios quiere y qué **ecosistemas externos** (HyperFrames, Remotion, Taste Skill, Emil Kowalski, Unslop, Real SFX / earshot) desea sumar.

---

## Paso 1 — Detectar Entorno y Carpeta Destino

Antes de preguntar al usuario, detecta silenciosamente (o pregunta si hay ambigüedad):

1. **Sistema operativo:** `macOS` / `Linux` (usa `./install.sh`) o `Windows` (usa `.\install.ps1`).
2. **Ruta de instalación del agente activo (`TARGET_DIR`):**
   | Agente | Ruta global recomendada (`TARGET_DIR`) |
   | :--- | :--- |
   | **Google Antigravity** | `~/.gemini/config/skills` *(Windows: `%USERPROFILE%\.gemini\config\skills`)* |
   | **Claude Code** | `~/.claude/skills` *(Windows: `%USERPROFILE%\.claude\skills`)* |
   | **Estándar universal / Codex / Multi-agente** | `~/.agents/skills` |
   | **Solo proyecto actual** | `./.agents/skills` o `./.claude/skills` |
3. **Si el repo aún no está clonado localmente:** clónalo primero (por ejemplo en `~/.gemini/config/stvn_created_skills` o una carpeta temporal limpia).

---

## Paso 2 — Entrevista Interactiva al Usuario (Obligatoria)

Usa tu herramienta nativa de selección múltiple (`ask_question` / `AskUserQuestion`) o presenta una lista numerada en chat y **espera la respuesta del usuario**.

### Pregunta 1 — ¿Para qué vas a usar el agente? (Selección múltiple)

Ofrece exactamente estos **6 paquetes por caso de uso** (el usuario puede elegir uno, varios o todo):

1. **🎨 Pack Completo de Diseño UI/UX & Frontend**
   * **Del repo:** `ui-ux-and-design/` (**9 skills**: Anti-Vibecoding, UI Craft/Polish OKLCH, Motion/36 Microinteracciones/20 CSS Loaders, Psicología de Producto & Paywalls 0→10, Whitelabel Theming, Iconos MDI sin peso npm, Agentic AI Chat UX, Auth/Password UX, beUI).
   * **Externos disponibles:** *Taste Skill* (`Leonxlnx/taste-skill`, 13 skills), *Emil Kowalski Animations* (`emilkowalski/skills`, 13 skills) y *Unslop* (`heydamir/unslop`).
2. **🎬 Pack Completo de Video, Motion Graphics & Audio**
   * **Del repo (51 skills en 3 categorías):**
     * `creative-agency-video/` (**30 skills**: Creative Agency OS, Brandkit y suite HyperFrames con `figma`, `reverse-any-video`, `style-sampling`).
     * `video-editing/` (**10 skills**: Análisis Forense Multi-Video, Transiciones Maestras `1:2` & Ritmo Continuo, FFmpeg local, Claude Shorts, Ghost Editor, Motion B-Roll, Meta SAM 3 + SAM 2.1 Object Separation, SFX CC0, Sound Effects Openverse-First y Three.js r186).
     * `motion-graphics-styles/` (**11 skills `/motion-gra-*`**: estilos visuales listos para producción 9:16 / 16:9 con galerías y demos HyperFrames, incluyendo Editorial Map Creator Story, Cobalt 2.5D Node Explainer y Pack Viral + 20+1 FX v2).
   * **Externos y dependencias disponibles:** *HyperFrames CLI/Skills oficiales*, *Remotion Agent Skills* (`remotion-dev/skills`) y *Audio Stack Pro* (Openverse CC0 starter + Clipwing `real-sfx` + `earshot` MCP).
3. **🧩 Pack Desarrollo CRM Omnicanal, SaaS, Facturación CR & Cloud**
   * **Del repo (12 skills en 2 categorías):**
     * `crm-and-saas/` (**6 skills**: CRM Omnicanal v5.6, Module Architect, RBAC/Licencing, Meta Graph v25, Hacienda CR v4.4, BRD Docs).
     * `cloud-deploy-and-security/` (**6 skills**: Firebase Control Plane OIDC Bootstrap, Project Deploy SemVer, OAuth Verifier, SEO/Seguridad Grado A+, Compresión HTTP y Auditoría Pre-Lanzamiento de 20 Controles de Cumplimiento/Privacidad).
4. **📸 Pack Fotografía, Color e Iluminación (Affinity MCP)**
   * **Del repo:** `affinity-photo/` (**14 skills**: RAW 16-bit, retoque no destructivo, histograma, chiaroscuro, iluminación cinematográfica, emulación de película, armonía de color y crítica compositiva).
5. **🧰 Pack Herramientas, CLI, Meta-Skills & Dispositivos**
   * **Del repo:** `tools/` (**4 skills**: `stevtool-cleanyourtv` v3.0.0 2-en-1 Multi-TV Manager, `stevtool-android-debugger` ADB Debugger, `steven_agensi_mcp` runbook de Agensi.io y `steven-skill-architect` Fábrica de Skills).
6. **🔥 Todo el Ecosistema Completo (90 skills del repo)**
   * Instala todas las 8 categorías del repositorio (`--all`).
   * **Externos transversales de Ingeniería & Revisión (si elige Todo o los pide):** *gstack* (`garrytan/gstack` — 55 skills de `plan`, `review`, `qa`, `browse`, `cso`, `ship`) y plugins recomendados de Antigravity como **EGM** (`google/elephant-goldfish-model`), **Affinity** (`stevensb2003-afk/affinity-antigravity-plugin`), **Blender 3D & Motion Studio**, **UI/UX Pro Max**, **Canva**, **Firebase**, **Flutter** y **Chrome DevTools** (ver `EXTERNAL_ECOSYSTEM.md`).

### Pregunta 2 — Skills Externas Complementarias (Mostrar según lo elegido en la Pregunta 1)

Pregunta al usuario cuáles packs externos quiere agregar además de las skills de este repositorio:

* **Si eligió Diseño (o Todo):**
  * [ ] **Taste Skill (`Leonxlnx/taste-skill`)** — 13 skills de diseño frontend premium (`design-taste-frontend`, `gpt-taste`, `brandkit`, `minimalist-ui`, `industrial-brutalist-ui`, `redesign-existing-projects`, `stitch-design-taste`, etc.).
  * [ ] **Emil Kowalski (`emilkowalski/skills`)** — 13 skills de ingeniería de animaciones y craft UI (`emil-design-eng`, `animate`, `animate-expo`, `apple-design`, `choreograph`, `gestures`, `review-animations`, etc.).
  * [ ] **Unslop (`heydamir/unslop`)** — Auditoría y rediseño anti-slop para interfaces *vibecoded*.
* **Si eligió Video (o Todo):**
  * [ ] **HyperFrames oficial (actualizar CLI y skills core):** `npx hyperframes skills update` (mantiene sincronizada la última versión oficial de `heygen-com/hyperframes`).
  * [ ] **Remotion Agent Skills (`remotion-dev/skills`):** skills oficiales para crear, animar y renderizar video en React/Remotion.
  * [ ] **Audio Stack Pro (Openverse + Clipwing `real-sfx` + `earshot` MCP):** descarga el starter pack CC0 de Openverse, instala `real-sfx` y configura `earshot` con oídos locales en CPU.
* **Si eligió Todo (o quiere suite completa de Ingeniería/QA/Revisión):**
  * [ ] **gstack (`garrytan/gstack`):** 55 skills de flujo de ingeniería (`browse`, `qa`, `ship`, `review`, `cso`, `plan-ceo-review`, `ios-qa`).
  * [ ] **Plugins recomendados de Antigravity (vía Plugins Manager / GitHub — ver `EXTERNAL_ECOSYSTEM.md`):** **EGM** (`google/elephant-goldfish-model`), **Affinity** (`stevensb2003-afk/affinity-antigravity-plugin`), **DaVinci Resolve**, **Blender 3D & Motion Studio**, **UI/UX Pro Max**, **Canva**, **Firebase**, **Flutter**, **Chrome DevTools** y **Gemini API**.
* **Sub-selección granular (opcional):** si eligió **Video**, pregúntale si quiere las **3 categorías completas** (`creative-agency-video` + `video-editing` + `motion-graphics-styles`) o solo alguna de ellas.

### Pregunta 3 — Modo de Instalación (Solo si el usuario no especificó)
* **Copia estándar** *(Recomendado para la mayoría)*: copia cada skill autocontenida en `TARGET_DIR`.
* **Enlaces simbólicos (`--link`)** *(macOS/Linux)*: enlaza directo al clon local para que `git pull` actualice automáticamente.

---

## Paso 3 — Resumen y Ejecución

Antes de correr comandos, muestra un resumen breve con:
* Ruta destino (`TARGET_DIR`) y modo (`copy` o `link`).
* Categorías del repo a instalar.
* Repositorios externos a instalar.

Una vez confirmado por el usuario, ejecuta los bloques que correspondan:

### A. Instalar Categorías de este Repositorio

**macOS / Linux:**
```bash
# Todo el repositorio (90 skills):
./install.sh --all --target "<TARGET_DIR>"

# O por categoría individual (repetir por cada categoría elegida):
./install.sh --type ui-ux-and-design --target "<TARGET_DIR>"
./install.sh --type creative-agency-video --target "<TARGET_DIR>"
./install.sh --type video-editing --target "<TARGET_DIR>"
./install.sh --type motion-graphics-styles --target "<TARGET_DIR>"
./install.sh --type crm-and-saas --target "<TARGET_DIR>"
./install.sh --type cloud-deploy-and-security --target "<TARGET_DIR>"
./install.sh --type affinity-photo --target "<TARGET_DIR>"
./install.sh --type tools --target "<TARGET_DIR>"
# (Añadir --link si el usuario eligió symlinks)
```

**Windows (PowerShell):**
```powershell
# Todo el repositorio:
.\install.ps1 -All -Target "<TARGET_DIR>"

# O por categoría:
.\install.ps1 -Category motion-graphics-styles -Target "<TARGET_DIR>"
```

*(También existe un menú interactivo directo para humanos sin agente: `./install.sh --interactive` en macOS/Linux o `.\install.ps1 -Interactive` en Windows).*

---

### B. Instalar Packs Externos Seleccionados

> **Nota crítica de rutas para Google Antigravity (`~/.gemini/config/skills`):**
> El CLI `npx skills add <owner/repo>` suele instalar en `~/.agents/skills/` (o `~/.claude/skills/`). Después de correr `npx skills add`, verifica si las skills quedaron visibles en `<TARGET_DIR>`; si tu agente solo lee `<TARGET_DIR>` y no `~/.agents/skills/`, crea symlinks o copia las carpetas instaladas hacia `<TARGET_DIR>`.

#### 1. Externos de Diseño UI/UX
* **Taste Skill (`Leonxlnx/taste-skill`):**
  ```bash
  npx -y skills add Leonxlnx/taste-skill -y
  ```
* **Emil Kowalski Animations (`emilkowalski/skills`):**
  ```bash
  npx -y skills add emilkowalski/skills -y
  ```
* **Unslop (`heydamir/unslop`):**
  ```bash
  # Opción universal (cualquier agente):
  git clone --depth 1 https://github.com/heydamir/unslop.git /tmp/unslop-install
  cp -R /tmp/unslop-install "<TARGET_DIR>/unslop"
  rm -rf "<TARGET_DIR>/unslop/.git" /tmp/unslop-install
  # En Claude Code también puedes usar:
  # claude plugin marketplace add heydamir/unslop && claude plugin install unslop@heydamir
  ```

#### 2. Externos de Video, Motion & Audio
* **HyperFrames oficial (CLI + actualización de skills):**
  ```bash
  npx -y hyperframes skills update
  # O vía Skills CLI:
  # npx -y skills add heygen-com/hyperframes -y
  ```
* **Remotion Agent Skills (`remotion-dev/skills`):**
  ```bash
  npx -y skills add remotion-dev/skills -y
  # (Dentro de un proyecto Remotion existente también sirve: npx remotion skills add)
  ```
* **Audio Stack Pro (Openverse starter + Clipwing `real-sfx` + `earshot` MCP):**
  *(Requiere haber instalado `video-editing` primero)*
  ```bash
  python3 "<TARGET_DIR>/video_edit_sound_effects/scripts/install_audio_stack.py" --all
  ```
#### 3. Externo Transversal de Ingeniería & QA (`gstack`) y Plugins Recomendados (`EGM`, `Affinity`, etc.)
* **gstack (`garrytan/gstack`):**
  ```bash
  git clone --single-branch --depth 1 https://github.com/garrytan/gstack.git "<TARGET_DIR>/gstack" && cd "<TARGET_DIR>/gstack" && ./setup
  ```
* **Plugins de Antigravity (incluyendo EGM y Affinity):** muestra al usuario la tabla de [`EXTERNAL_ECOSYSTEM.md`](./EXTERNAL_ECOSYSTEM.md) para que habilite **EGM** (`google/elephant-goldfish-model`), **Affinity** (`stevensb2003-afk/affinity-antigravity-plugin`), **UI/UX Pro Max**, **Canva**, **DaVinci Resolve**, **Firebase**, **Flutter** o **Chrome DevTools** desde el Plugins Manager de Antigravity.

* **Verificación rápida de dependencias multimedia del sistema (informar al usuario si falta alguna):**
  ```bash
  for bin in ffmpeg ffprobe node npx python3; do
    command -v "$bin" >/dev/null 2>&1 && echo "OK: $bin" || echo "FALTA: $bin"
  done
  ```
  *(En macOS para filtros avanzados como `drawtext`/`rubberband`: `brew install ffmpeg-full`).*

---

## Paso 4 — Verificación Final y Entrega al Usuario

Al terminar la instalación:
1. Cuenta cuántas skills (carpetas con `SKILL.md`) quedaron listas en `<TARGET_DIR>`.
2. Si se instaló el **Audio Stack Pro**, ejecuta:
   ```bash
   python3 "<TARGET_DIR>/video_edit_sound_effects/scripts/check_audio_stack.py" --check-network
   ```
3. Presenta al usuario un resumen claro con:
   * Total de skills instaladas (propias + externas).
   * Los **triggers / comandos principales** que ya puede usar según lo que eligió (por ejemplo: `/motion-gra-3d-light-ribbon-glass-roto`, `/hyperframes`, `/video_edit_sound_effects`, `/steven-ui-craft-anti-slop`, `/steven-waba-dualhook-connection`, `/affinity-photo-mastery`, etc.).
   * Recuérdale reiniciar o recargar su agente si es necesario para que indexe las skills nuevas.
