# 🚀 Ecosistema Externo Compartible (Packs Grandes + Plugins de Antigravity)

Además de mis skills propias en `stvn_created_skills`, este es mi stack externo completo (el que uso en producción con **EGM**, **Taste Skill**, **Emil Kowalski**, **HyperFrames**, **gstack**, **Unslop** y **Audio Stack Pro**) listo para que alguien más lo instale en una compu nueva.

---

## 1. Packs Externos CLI (`npx skills add` / `git clone` / Python)

### Taste Skill (Leonxlnx/taste-skill)
- **Categoría:** Diseño UI/UX & Frontend
- **Qué incluye:** 13 skills de diseño frontend anti-slop y generación visual.
- **Repo:** https://github.com/Leonxlnx/taste-skill
- **Comando:**
  ```bash
  npx -y skills add Leonxlnx/taste-skill -y
  ```

### Emil Kowalski Animations (emilkowalski/skills)
- **Categoría:** Diseño UI/UX & Animación
- **Qué incluye:** 13 skills de motion engineering, Apple craft, Sonner y micro-interacciones.
- **Repo:** https://github.com/emilkowalski/skills
- **Comando:**
  ```bash
  npx -y skills add emilkowalski/skills -y
  ```

### Unslop (heydamir/unslop)
- **Categoría:** Diseño UI/UX & Auditoría
- **Qué incluye:** Auditoría y rediseño anti-slop para interfaces.
- **Repo:** https://github.com/heydamir/unslop
- **Comando:**
  ```bash
  git clone --depth 1 https://github.com/heydamir/unslop.git /tmp/unslop && cp -R /tmp/unslop ~/.gemini/config/skills/unslop && rm -rf ~/.gemini/config/skills/unslop/.git /tmp/unslop
  ```

### HyperFrames Oficial (heygen-com/hyperframes)
- **Categoría:** Video & Motion Graphics en Código
- **Qué incluye:** Suite oficial de render HTML/GSAP a video, reverse-any-video y style-sampling.
- **Repo:** https://github.com/heygen-com/hyperframes
- **Comando:**
  ```bash
  npx -y hyperframes skills update
  ```

### gstack (garrytan/gstack)
- **Categoría:** Ingeniería, QA, Browser, Plan & iOS
- **Qué incluye:** Suite completa de planificación, revisión, QA, browser headless, seguridad (cso) e iOS QA.
- **Repo:** https://github.com/garrytan/gstack
- **Comando:**
  ```bash
  git clone --single-branch --depth 1 https://github.com/garrytan/gstack.git ~/.gemini/config/skills/gstack && cd ~/.gemini/config/skills/gstack && ./setup
  ```

### Audio Stack Pro (Openverse + Real SFX + earshot MCP)
- **Categoría:** Ingeniería de Sonido para Video
- **Qué incluye:** Openverse CC0 + Clipwing real-sfx (78 UI CC0) + earshot (oídos locales CPU CLAP/AST + MCP).
- **Repo:** https://github.com/Leonxlnx/earshot
- **Comando:**
  ```bash
  python3 ~/.gemini/config/skills/video_edit_sound_effects/scripts/install_audio_stack.py --all
  ```

### Remotion Agent Skills (remotion-dev/skills)
- **Categoría:** Video en React / Remotion
- **Qué incluye:** Opcional para proyectos React/Remotion.
- **Repo:** https://github.com/remotion-dev/skills
- **Comando:**
  ```bash
  npx -y skills add remotion-dev/skills -y
  ```

> **Nota para Google Antigravity (`~/.gemini/config/skills/`):** si `npx skills add` instala en `~/.agents/skills/`, enlaza o copia hacia `~/.gemini/config/skills/` si tu versión no lee `~/.agents/skills/` directo.

---

## 2. Plugins de Antigravity Recomendados (incluye EGM & Affinity)

| Plugin | Categoría | Skills / Agentes activos | Cómo instalarlo / Origen |
| :--- | :--- | :---: | :--- |
| ⭐ **EGM (Elephant-Goldfish Model)** (`egm`) | Arquitectura, Diseño & Revisión Crítica | 7 skills / 10 agentes | https://github.com/google/elephant-goldfish-model |
| ⭐ **Affinity by Canva MCP Plugin (stevensb2003-afk)** (`affinity`) | Fotografía, Color & Retoque MCP | 2 skills / 0 agentes | https://github.com/stevensb2003-afk/affinity-antigravity-plugin |
| ⭐ **DaVinci Resolve & Fusion MCP** (`davinci-resolve`) | Video & Motion Graphics | 1 skills / 0 agentes | Plugin MCP de DaVinci Resolve & Fusion (.setting / scripts) |
| ⭐ **Blender 3D & Motion Studio** (`blender`) | 3D, Motion Graphics & Storytelling (MCP) | 27 skills / 0 agentes | Plugin MCP de Blender 5.3 (localhost:9876 + 33 herramientas headless en 27 skills) |
| ⭐ **UI/UX Pro Max** (`ui-ux-pro-max`) | Diseño UI/UX & Slides | 6 skills / 0 agentes | Antigravity Plugins Manager (ui-ux-pro-max) |
| **Canva** (`canva`) | Diseño & Social Media | 15 skills / 0 agentes | https://github.com/canva-sdks/canva-skills |
| **Chrome DevTools MCP** (`chrome-devtools-plugin`) | Debug Web, LCP, A11y & Memoria | 7 skills / 0 agentes | https://github.com/ChromeDevTools/chrome-devtools-mcp |
| **Firebase** (`firebase`) | Cloud, Auth, Firestore & App Hosting | 13 skills / 1 agentes | https://github.com/firebase/agent-skills |
| **Dart & Flutter** (`flutter`) | Mobile & Multiplataforma | 25 skills / 1 agentes | https://github.com/flutter/agent-plugins |
| **Gemini API** (`gemini-api`) | AI / Multimodal / Live API | 5 skills / 0 agentes | https://github.com/google-gemini/gemini-skills |
| **Modern Web Guidance** (`modern-web-guidance-plugin`) | Web & Chrome Extensions | 2 skills / 0 agentes | https://github.com/GoogleChrome/modern-web-guidance |
