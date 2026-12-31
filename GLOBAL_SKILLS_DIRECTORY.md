# 🌐 Directorio Global Completo de Skills y Plugins

> **Generado automáticamente:** `2026-12-30T16:08:59-08:00` mediante [`scripts/catalog_global_skills.py`](./scripts/catalog_global_skills.py).
> Cubre **todo tu ecosistema en este Mac**: skills propias del repo (`90`), packs externos instalables (`50` + `gstack`), plugins de Antigravity (`21` plugins / `121` skills / `12` subagentes), skills built-in (`21`) y skills locales privadas (`1`).

---

## 📊 Resumen del Ecosistema

| Capa / Origen | Cantidad | Ruta / Instalación | ¿Se comparte en pack? |
| :--- | ---: | :--- | :--- |
| **1. Mis Skills Propias (`AI Skills/skills/`)** | **90** | 8 categorías en `stvn_created_skills` | Sí (núcleo del repo) |
| **2. Globales en esta compu (`~/.gemini/config/skills/`)** | **180** (+55 `gstack`) | Instancia global Antigravity | Propias + Packs externos |
| **3. Plugins de Antigravity (`~/.gemini/config/plugins/`)** | **21 plugins** (121 skills, 12 agentes) | Marketplace / GitHub (ej. EGM, Affinity) | Guía + comandos en `EXTERNAL_ECOSYSTEM.md` |
| **4. Built-in Antigravity** | **21** | `~/.gemini/antigravity/builtin/skills/` | Nativas del IDE (no requiere instalar) |
| **5. Privadas Locales** | **1** | Solo máquina local | **NO** (datos personales) |

---

## 1. Mis Skills Propias del Repositorio (`AI Skills/skills/`)

### `crm-and-saas/` — Código: CRM, SaaS, RBAC, Meta & Hacienda CR (6)

| Skill | Estado Audit | Recursos | Propósito |
| :--- | :---: | :--- | :--- |
| `steven-brd-docs-bootstrap` | `PASS` | references/ (2), scripts/ (2) | Generador y actualizador universal de bases de conocimiento funcionales (estilo BRD paso a paso en texto plano) para Agentes de IA multi-rol y Centros de Ayuda internos. Crea siempre una carpeta dedicada exclusiva (`/... |
| `steven-integracion-hacienda` | `PASS` | references/ (7), scripts/ (3), resources/ (11) | Arquitecto e Integrador Maestro de Facturación Electrónica del Ministerio de Hacienda de Costa Rica (v4.4 / TRIBU-CR / MH-DGT-RES-0027-2024). Úsalo siempre que el usuario pida integrar Hacienda CR, emitir Factura Elec... |
| `steven-meta-omnichannel-identity` | `PASS` | references/ (2) | Integrador maestro de Meta Graph API v25.0 (Facebook Messenger + Instagram Direct) y Unificación de Identidad Omnicanal (WhatsApp + Instagram + Messenger) para cualquier CRM. Incluye guía externa paso a paso para clie... |
| `steven-module-architect` | `PASS` | references/ (1), scripts/ (1) | Arquitecto universal e independiente del proyecto para diseñar e implementar nuevos módulos o features completos en cualquier aplicación web. Analiza automáticamente las dependencias de package.json, router, design to... |
| `steven-rbac-invitations-licensing` | `PASS` | references/ (2) | Sistema universal de Roles Dinámicos RBAC (3 planos: Platform Developer, Client Owner/Admin y Custom Roles), Invitaciones corporativas por correo electrónico con subdominio propio/agencia y Panel /developer de Licenci... |
| `steven-waba-dualhook-connection` | `WARN` | references/ (15), scripts/ (8), resources/ (11) | Arquitectura maestra universal v5.6 (autocontenida y lista para venta/expansión multi-cliente), guía ejecutable paso a paso desde Paso Cero con Wizard Interactivo de 5 Rondas (Ronda 0 + Rondas 1..4) y provisioner CLI... |

### `cloud-deploy-and-security/` — Código & Infra: Firebase, Deploy, OAuth, SEO & Performance (6)

| Skill | Estado Audit | Recursos | Propósito |
| :--- | :---: | :--- | :--- |
| `steven-firebase-client-bootstrap` | `PASS` | references/ (1), scripts/ (1) | Provisionador automatizado de proyectos Google Cloud + Firebase + Control Plane OIDC + App Hosting para arquitecturas multi-cliente de 1 solo código base (ramas demo y main). Configura el Control Plane (WIF OIDC, CRM_... |
| `steven-launch-compliance-and-trust-audit` | `PASS` | references/ (1), scripts/ (1) | Auditoría pre-lanzamiento de 20 controles de exposición legal, privacidad, consentimiento, SDKs de terceros, eliminación de dark patterns, veracidad comercial, accesibilidad (alt, contraste, teclado), licencias de sto... |
| `steven-oauth-verifier` | `PASS` | Solo `SKILL.md` | Protocolo universal de ingeniería para conexión, verificación de dominios, auditoría y blindaje de OAuth 2.0 en aplicaciones web sobre Google Cloud y Firebase (App Hosting o Classic Hosting). Cubre el ciclo de vida co... |
| `steven-project-deploy` | `PASS` | Solo `SKILL.md` | Protocolo universal de despliegue y control de versiones a producción para aplicaciones web (Next.js, Vite, React, Angular) sobre Firebase (App Hosting o Classic Hosting) con Version Gate reactivo. Detecta automáticam... |
| `steven-seo-seguridad-web` | `PASS` | Solo `SKILL.md` | Estándar maestro universal y agnóstico para Auditar, Construir desde Cero, Sanitizar y Posicionar cualquier proyecto web moderno (Next.js, React, Vite, Angular, Firebase) en Motores de Búsqueda (Google/Bing), Motores... |
| `steven-web-performance-http-compression` | `PASS` | references/ (1) | Ingeniería de compresión HTTP y transferencia web (Brotli, Gzip, Zstd): handshake Accept-Encoding / Content-Encoding / Vary, prevención de net::ERR_CONTENT_DECODING_FAILED, trampa MIME de Nginx, pre-compresión estátic... |

### `ui-ux-and-design/` — Diseño UI/UX & Frontend (9)

| Skill | Estado Audit | Recursos | Propósito |
| :--- | :---: | :--- | :--- |
| `anti-vibecoding-design-guardrails` | `PASS` | Solo `SKILL.md` | Enforces production-grade, bespoke, and distinct UI/UX design. Prevents generic AI "vibecoded" aesthetic clichés and mandates concrete replacements across layout, styling, typography, and copywriting. Use when designi... |
| `beui` | `PASS` | Solo `SKILL.md` | Motion component library for React and Next.js (beui.dev / starc007/ui-components). Provides animated primitives, agent UI components, interactive charts, and blocks built with React, Tailwind CSS, and Motion (Framer... |
| `steven-agentic-ai-interface-ux` | `PASS` | references/ (3) | Arquitectura full-stack UX y de ingeniería para agentes de chat IA rápidos, confiables y verificables: fast-paths Pre-LLM en 0ms, calibración adaptativa de ThinkingLevel/tokens, estrategia 0-Tool First Turn, normaliza... |
| `steven-auth-and-password-ux` | `PASS` | references/ (1) | Diseño e ingeniería UX de flujos de autenticación, login y creación de contraseñas sin fricción: jerarquía 1 CTA, eliminación de Confirm Password, estrategia Reward Early / Punish Late, chunking, medidor SVG perimetra... |
| `steven-pictogrammers-icon-lib` | `PASS` | references/ (2), scripts/ (1) | Gestor local multiplataforma y extractor selectivo sin dependencias npm para la galería oficial de Pictogrammers (MDI estándar '@mdi/svg', MDI Light '@mdi/light-svg' y Memory Icons '@pictogrammers/memory-svg'). Instal... |
| `steven-product-psychology-and-paywall-ux` | `PASS` | references/ (2) | Arquitectura de psicología conductual aplicada a producto (20 principios verificados), diseño de paywalls y páginas de pricing de 0/10 a 10/10 (mensajería orientada a resultados, price anchoring y tabla comparativa, p... |
| `steven-ui-craft-anti-slop` | `PASS` | references/ (2) | Auditoría y reconstrucción visual para eliminar clichés de "AI slop" (30 reglas anti-slop + 17 reglas de pulido pre-publicación), calibrar microtipografía (hanging-punctuation, slashed-zero, sin pesos <400 en texto pe... |
| `steven-ui-motion-and-interaction-engineering` | `PASS` | references/ (3) | Ingeniería cuantitativa de animaciones UI, curvas físicas, duraciones exactas, principios Disney, leyes psicológicas de UX, microinteracciones optimistas de 0ms, catálogo de 36 microinteracciones nombradas de alto cra... |
| `steven-whitelabel-theming-banners` | `PASS` | references/ (2) | Sistema universal de Personalización Visual en Vivo desde el Frontend (8 paletas WCAG AA/AAA con colores primary, secondary y tertiary + Zero-FOUC), Librería de Íconos Anti-IA (@phosphor-icons/react Duotone con adapta... |

### `tools/` — Herramientas, CLI, Dispositivos & Meta-Skills (4)

| Skill | Estado Audit | Recursos | Propósito |
| :--- | :---: | :--- | :--- |
| `steven-skill-architect` | `PASS` | references/ (2), scripts/ (1) | Arquitecto y compilador de skills de élite para el ecosistema AI Skills / stvn_created_skills (Google Antigravity, Claude Code, Codex y Cursor). Convierte dossiers forenses aprobados (de video_edit_forensic_analyzer),... |
| `steven_agensi_mcp` | `PASS` | references/ (2), scripts/ (2) | Guía maestra y runbook operativo para mantener conectada la integración MCP de Agensi.io (OAuth 2.1 vía mcp-remote), convertir o despersonalizar skills locales (steven-* o plugins) en paquetes estándar SKILL.md multi-... |
| `stevtool-android-debugger` | `PASS` | references/ (3), scripts/ (2) | Debugger, auditor de rendimiento/telemetría y gestor de debloat reversible universal para cualquier dispositivo Android (Samsung, Xiaomi/Redmi/POCO, Motorola, Google Pixel, OnePlus/OPPO/Realme, Honor, AOSP) vía ADB (U... |
| `stevtool-cleanyourtv` | `PASS` | references/ (3), scripts/ (2), resources/ (76) | Gestor profesional multi-televisor de CleanYourTV v3.0.0 (Edición Personal 2-en-1: Clásica 3.0.0 + Minimal 2.2.0 en un único APK de ~768 KB) para Android TV y Google TV. Mantiene una arquitectura aislada de 3 niveles... |

### `creative-agency-video/` — Video en Código, Marca & Suite HyperFrames (30)

| Skill | Estado Audit | Recursos | Propósito |
| :--- | :---: | :--- | :--- |
| `brandkit` | `WARN` | Solo `SKILL.md` | Premium brand-kit image generation skill for creating high-end brand-guidelines boards, logo systems, identity decks, and visual-world presentations. Trained for minimalist, cinematic, editorial, dark-tech, luxury, cu... |
| `captions-overlay` | `PASS` | Solo `SKILL.md` | Overlay doctrine for the embedded-captions workflow — the caption MODEL (drop / rail / embed) and the rule that captions are an OVERLAY composited on top of the film, never a reserved bottom band you shift content up... |
| `changelog-video` | `PASS` | references/ (4), scripts/ (1), assets/ (7), examples/ (2) | Turn a weekly changelog .md into a finished branded changelog video (square 1080, ~45-60s, Annie VO, animated brand background, mock-UI visualizations, lowkey captions). Use when the user provides a changelog/digest m... |
| `create_agency_master_guide` | `PASS` | Solo `SKILL.md` | Instalador Inteligente del Creative Agency OS. Autodetecta el OS, instala dependencias (FFmpeg, Remotion, Whisper), clona el repositorio maestro de skills (HyperFrames, Brandkit) y crea la arquitectura. |
| `cut-the-curve` | `PASS` | examples/ (1) | The technique catalog: five velocity-matched SEAMS (zoom-through, INVERSE zoom-through, cut-the-curve, waterfall cut, rack-focus blur-cut) plus the two in-scene techniques — waterfall ENTRY (staggered arrival cascades... |
| `embedded-captions` | `PASS` | references/ (16), scripts/ (21), assets/ (3) | Add captions or subtitles to an existing single-subject talking-head video without editing the footage. Use for plain verbatim captions, cinematic captions embedded behind the subject, VFX captions, “炸/特效/酷炫字幕,” or a... |
| `faceless-explainer` | `PASS` | references/ (4), scripts/ (18) | Turn arbitrary text — an article, notes, a topic, a brief — into a faceless explainer video: there is no site or footage to capture, so the visuals are invented per scene (typography, abstract graphics, diagrams, data... |
| `figma` | `PASS` | scripts/ (2) | Bring Figma into a HyperFrames video - rendered assets, brand tokens, components, storyboard frames as reconstructed motion (frames read as states, not slides), shaders and connector-assisted motion. Use when the pers... |
| `general-video` | `PASS` | scripts/ (2) | Author or edit a custom HyperFrames composition when no specialized workflow fits, or when BRIEF.md sets flow: companion. Use for longer or multi-scene pieces, brand and sizzle reels, montages, static loops, static ti... |
| `hyperframes` | `PASS` | references/ (23), scripts/ (15), assets/ (48) | Read first to make, edit, animate or render any video with HyperFrames (HTML rendered to video), including launch films, explainers, music videos, charts, maps, vertical clips, title cards, captions and overlays. Hold... |
| `hyperframes-animation` | `PASS` | scripts/ (6), examples/ (13) | All animation knowledge for HyperFrames — atomic motion rules, multi-phase scene blueprints, scene transitions, broader motion-design techniques, AND the seven runtime adapters (GSAP default, plus Lottie, Three.js, An... |
| `hyperframes-audio` | `PASS` | references/ (4), scripts/ (2) | Use when audio already placed in a HyperFrames composition needs to be mixed: fade-in/fade-out, crossfade, track gain or volume, volume automation, ducking, a music bed that fights a voiceover (voiceover carve), effec... |
| `hyperframes-cli` | `PASS` | references/ (13) | HyperFrames CLI - scaffold, check frames, edit timelines, preview, render, share and project history; read JSON and recover from failures. |
| `hyperframes-core` | `PASS` | references/ (18), scripts/ (1) | The HyperFrames composition contract — build one renderable project. Use for composition structure, the `data-*` timing attributes, `class="clip"`, tracks, sub-compositions, variables, framework-owned media playback,... |
| `hyperframes-creative` | `PASS` | references/ (15), scripts/ (4) | Non-animation creative direction for HyperFrames videos. Use for design spec (frame.md / design.md) handling, palettes, typography, narration, beat planning, audio-reactive visuals, composition patterns, and brand / s... |
| `hyperframes-keyframes` | `PASS` | references/ (1) | Use when a HyperFrames composition needs a punch-in, punch-out, zoom, reframe, Ken Burns treatment, camera move, visual match/whip handoff, or other seek-safe 2D/3D keyframes; also for GSAP, CSS keyframes, Anime.js, W... |
| `hyperframes-registry` | `PASS` | references/ (10), examples/ (2) | About 450 ready-made HyperFrames blocks and components installed as editable source - transitions, overlays, titles, kinetic type, captions, charts, map overlays, 3D, camera moves. Use it before hand-building any name... |
| `media-use` | `PASS` | references/ (13), scripts/ (38) | Get or make any media for a HyperFrames video - music, sound effects, images, icons, logos, voiceover, avatar and generated video, transcripts, cutouts, colour grades and looks - with HeyGen or free local tools, and m... |
| `motion-doctrine` | `PASS` | references/ (1), scripts/ (2) | GATEWAY — load FIRST before composing any HyperFrames animation or video. The high-level motion law that makes a multi-scene video feel like ONE continuous camera move instead of a stack of independently-animated slid... |
| `motion-graphics` | `PASS` | references/ (3) | A short, design-led motion graphic where motion is the message — kinetic typography, stat count-up, chart/data-viz hit, logo sting / brand lockup, lower-third / callout / social overlay, animated map (highlight region... |
| `music-to-video` | `PASS` | references/ (125), scripts/ (5) | Turn a music track (an audio file, a video to pull audio from, or a track generated from a mood brief) into a beat-synced video — lyric video, slideshow, or kinetic promo. The music drives all pacing; any user-supplie... |
| `oversized-cursor` | `PASS` | Solo `SKILL.md` | House-style oversized macOS cursor technique for HyperFrames launch videos. Load whenever a scene involves cursors or a pointer-led action, when kicking off a UI scene, when igniting a morph/transition/typing run with... |
| `pr-to-video` | `PASS` | references/ (5), scripts/ (23) | Turn a GitHub pull request (a PR URL, owner/repo#N, or 'this PR' in a checked-out repo) into a code-change explainer video — changelog, feature reveal, fix, or refactor walkthrough built from the diff, commits, and fi... |
| `product-launch-video` | `PASS` | references/ (4), scripts/ (23) | Turn a product or marketing URL, pasted script, or brief into a product launch / promo video — SaaS promos, feature reveals, product demos, app and company launches. Use when the user wants to market, launch, promote,... |
| `remotion-to-hyperframes` | `PASS` | references/ (11), scripts/ (6), assets/ (58) | Bring existing video code or footage into HyperFrames and verify it frame by frame against the original - Remotion first, also Motion Canvas, Lottie, Three.js, p5.js, canvas or plain HTML/CSS animation, or renders fro... |
| `reverse-any-video` | `PASS` | references/ (4) | Rebuild any video file as an editable HyperFrames project - motion graphics, talking heads, live action or AI-generated footage - checked against the original frame by frame. Use to reverse, recreate, remake, replicat... |
| `seam-craft` | `PASS` | Solo `SKILL.md` | Render-correctness doctrine for scene-to-scene seams in HyperFrames launch videos — the prerequisites that make transitions composite correctly on the master timeline. Load when assembling the master timeline / index.... |
| `slideshow` | `PASS` | references/ (1) | Build a HyperFrames slideshow to present live - slides, fragment reveals, branching hotspots and presenter mode with speaker notes, served by `hyperframes present` - or turn an existing page into one. Use when the per... |
| `style-sampling` | `PASS` | references/ (1) | Make a new episode in a proven video style - Collage Explainer, Finance Explainer, Animated Science Explainer, 3D Brand Explainer, 3D True Crime - on the person's topic. Use for "an episode of", "in the style of", "sa... |
| `talking-head-recut` | `WARN` | references/ (18), assets/ (7) | Package an existing talking-head / interview / podcast video with timed, designed GRAPHIC OVERLAY cards — kinetic titles, lower-thirds, data callouts, quotes, side panels, picture-in-picture — synced to the transcript... |

### `video-editing/` — Edición de Video Local, Forense, Shorts, SFX & 3D (10)

| Skill | Estado Audit | Recursos | Propósito |
| :--- | :---: | :--- | :--- |
| `video_edit_claude_shorts` | `PASS` | references/ (4), scripts/ (8) | Interactive longform-to-shortform video creator. Extracts viral-ready short clips from long videos using Claude as the orchestrator. Transcribes with faster-whisper (GPU), Claude scores and presents candidate segments... |
| `video_edit_ffmpeg` | `PASS` | references/ (12), scripts/ (68), assets/ (3), examples/ (5) | Edit video and audio with local FFmpeg: cut, join, reframe, speed, captions, overlays, silence removal, sync, loudness, HDR to SDR, platform exports and checks. Use whenever the user mentions a video or audio file (mp... |
| `video_edit_forensic_analyzer` | `PASS` | references/ (2), scripts/ (1) | Analizador forense multi-video frame por frame para extraer contexto completo (coding, UI/SaaS, motion graphics, efectos, animaciones, transiciones, paleta, tipografía, audio/SFX y transcripción) desde links de YouTub... |
| `video_edit_ghost_editor` | `WARN` | references/ (8), scripts/ (99), examples/ (10) | Open-source AI video editor for Claude Code. Turns a raw talking-head phone recording (retakes, pauses, false starts) into a finished vertical 1080x1920 reel for Instagram, TikTok or Shorts: the best take of each sent... |
| `video_edit_motion_broll` | `PASS` | scripts/ (5), examples/ (7) | Turn a talking-head video and its transcript into motion-graphic B-roll timed to the speaker's words, in a continuous one-shape style (one element that morphs and never cuts, driven by a cursor, spring motion). Use wh... |
| `video_edit_object_separation` | `PASS` | references/ (1), scripts/ (1) | Separa y rastrea personas, productos, manos o múltiples objetos fotograma por fotograma de forma 100% local usando Meta SAM 3 (prompts de texto abierto + multi-objeto) y Meta SAM 2.1 (puntos de clic offline sin login)... |
| `video_edit_sfx` | `PASS` | scripts/ (2), sfx/ (110) | Add a measured sound pass to a motion-graphics video made with Claude Code (HyperFrames, Remotion, GSAP, Claude Motion or the motion-broll skill). Builds a cue list, checks the music's beat grid against the kick drums... |
| `video_edit_sound_effects` | `PASS` | references/ (3), scripts/ (3) | Skill universal y portable (Antigravity, Claude Code, Codex, Cursor y cualquier agente IA) para ingeniería de sonido profesional y diseño de efectos de sonido (SFX) en videos, motion graphics, reels, promos, explainer... |
| `video_edit_threejs` | `PASS` | references/ (13) | Up-to-date Three.js r186 knowledge (WebGL & WebGPU/TSL) for 3D scenes, lighting, camera moves, animation, geometry, materials, shaders, textures, post-processing, asset loading/optimization, interaction, React Three F... |
| `video_edit_transitions_and_pacing` | `PASS` | references/ (2), scripts/ (1), assets/ (5) | Playbook universal multi-motor (HyperFrames GSAP, DaVinci Resolve Fusion, After Effects, Premiere Pro y FFmpeg) para dominar las 5 Transiciones Maestras (Barrido/Wipe, Masking/Portal, Shape Morphing, Glitch gratis con... |

### `motion-graphics-styles/` — Estilos Visuales de Motion Graphics (/motion-gra-*) (11)

| Skill | Estado Audit | Recursos | Propósito |
| :--- | :---: | :--- | :--- |
| `motion-gra-3d-light-ribbon-glass-roto` | `PASS` | references/ (1), assets/ (8), examples/ (3) | Aplica el estilo visual de "Lujo Editorial: Cinta de Luz 3D Envolvente, Anillos Orbitales y UI Glassmórfica con Rotoscopia" (3D light ribbon, orbital rings, glassmorphism UI, Z-depth rotoscopy) para videos verticales... |
| `motion-gra-b2b-stage-metrics-radar` | `PASS` | references/ (1), assets/ (8), examples/ (3) | Estilo visual y sistema de motion graphics para videos verticales 9:16 de Talking-Head B2B en paleta negro-ámbar dorado ("Talking-Head B2B Dark-Ámbar: Escenario 2.5D, Tarjeta SaaS de Ingresos y Radar de Leads"). Produ... |
| `motion-gra-cobalt-25d-node-explainer` | `PASS` | references/ (1), assets/ (8), examples/ (3) | Aplica el estilo visual "Explicador 2.5D Azul Cobalto Atmosférico: Árbol de Nodos Luminosos, Tipografía Tras Cabeza, HUD de Escala Continua y Pantallas Flotantes 2.5D" para videos 16:9 (1920x1080) y 9:16 (1080x1920) @... |
| `motion-gra-corporate-event-rotoscope` | `PASS` | references/ (1), assets/ (8), examples/ (3) | Aplica el estilo visual de "Corporativo y Eventos con Rotoscopia de Fondo, Paneles Azules y Light Leaks" para videos verticales 9:16 de presentadores, anuncios institucionales, ferias, universidades y cumbres. Produce... |
| `motion-gra-direct-response-phone-ad` | `PASS` | references/ (1), assets/ (8), examples/ (3) | Reproduce el estilo visual de "Anuncio Direct-Response sobre B-Roll: Titulares 3D, Cronómetro HUD y Flujos de iPhone 2.5D" (direct-response vertical video ad, 9:16 1080x1920 @ 30fps) sobre metraje real de obra o servi... |
| `motion-gra-editorial-map-creator-story` | `PASS` | references/ (1), assets/ (8), examples/ (3) | Aplica el estilo visual "Storytelling Editorial: Mapa Vintage, Tipografía Dual Serif-Ámbar Luminosa y Carpeta macOS Finder" para reels verticales (9:16, 1080x1920 @ 30fps) de creadores, re-introducciones, documentales... |
| `motion-gra-editorial-print-newspaper` | `PASS` | references/ (1), assets/ (8), examples/ (3) | Diseño y dirección de motion graphics en estilo Editorial Impreso, Periódico Halftone, Guion de Cine y Collage Táctil (editorial print, halftone broadsheet newspaper, film intertitle, screenplay highlight, 3D layer ex... |
| `motion-gra-infinite-canvas-camera` | `PASS` | references/ (1), assets/ (8), examples/ (3) | Estilo de motion graphics en Gran Lienzo Infinito sin cortes (Infinite Canvas / Spatial Camera Rig 2D y 2.5D) donde todas las tarjetas, métricas, diagramas, títulos y rutas vectoriales viven en un único universo conti... |
| `motion-gra-saas-ui-morph-dashboard` | `PASS` | references/ (1), assets/ (8), examples/ (3) | Estilo comercial SaaS de alto impacto en verde esmeralda neón y modo claro con morphs continuos de interfaz (badge numérico a hero, Z-squeeze a píldora tipográfica), blur-reveal cinético, cascadas de notificaciones gl... |
| `motion-gra-viral-talking-head-fx-pack` | `PASS` | references/ (2), assets/ (13), examples/ (3) | Aplica el estilo visual final del "Pack Viral Talking-Head: Paper Cutout Stop-Motion, Revista, Polaroid Escape, Claude 20 FX & VFX" para videos verticales (9:16) y cuadrados (1:1) de alto ritmo y retención en HyperFra... |
| `motion-gra-xray-glow-25d-creator` | `PASS` | references/ (1), assets/ (8), examples/ (3) | Aplica la estética visual final "Creador Dark-Neón: Rayos X, Texto Curvo tras Cabeza, Bloom Neón y UI 2.5D" para videos verticales y reels de alta retención en HyperFrames + HeyGen (con equivalencias para DaVinci Reso... |

### `affinity-photo/` — Fotografía, Color e Iluminación (Affinity MCP) (14)

| Skill | Estado Audit | Recursos | Propósito |
| :--- | :---: | :--- | :--- |
| `affinity-color-batch-grader` | `PASS` | scripts/ (3) | Apply professional-grade batch color grading to camera RAW/JPG/HEIC/.af photos. Primary Engine: Affinity by Canva MCP (`execute_script` via `scripts/affinity_grade.js`), producing non-destructive layered `.af` files +... |
| `affinity-color-film-emulation` | `PASS` | Solo `SKILL.md` | Grade photographs toward analog film stocks (Kodak Vision3 500T/250D, Fujifilm Eterna 500, Kodak Ektachrome 100, Ilford Delta 3200, CineStill 800T) and cinematic looks (Teal & Orange, Bleach Bypass, Kodak Gold, Docume... |
| `affinity-color-grading` | `PASS` | Solo `SKILL.md` | Use when color grading photographs in Affinity by Canva (or planning a color grade) to achieve a consistent look, mood, or brand aesthetic using White Balance, Tone Curves, 6-channel/custom-range HSL, Colour Balance (... |
| `affinity-color-palette-harmony` | `PASS` | references/ (6) | Expert in color theory, palette harmony, and perceptual color science for computational photo composition and Affinity by Canva multi-photo harmonization. Specializes in earth-mover distance optimization, warm/cool al... |
| `affinity-color-science` | `PASS` | references/ (191), scripts/ (1) | Use when working with color naming, color theory, color spaces (OKLCH, OKLAB, CIELAB, sRGB, Display P3, CMYK), color definitions, or any task involving color knowledge and Affinity by Canva execution - sampling real p... |
| `affinity-light-chiaroscuro` | `PASS` | Solo `SKILL.md` | Build high-contrast chiaroscuro, tenebrism, Rembrandt 8:1, Caravaggio 16:1+, and Film Noir lighting & falloff directly in Affinity by Canva via MCP (AI subject isolation, background shadow crushing, grazing texture re... |
| `affinity-light-cinematic` | `PASS` | references/ (2) | Pick cinematic keys, ratios, volumetric 3-gel chromatic separation (Amber Key + Blue Fill + Violet Rim), Apple 'Shot on iPhone' computational HDR/Night Mode looks, and skin-tone authenticity grading directly in Affini... |
| `affinity-light-exposure-histogram` | `PASS` | Solo `SKILL.md` | Use when evaluating a shot's exposure in Affinity by Canva (or in-camera/post-processing) — computes real RGB & Luminance histograms from 8-bit/16-bit Affinity pixel buffers via MCP, detects per-channel highlight/shad... |
| `affinity-light-quality-review` | `PASS` | Solo `SKILL.md` | Use when assessing the lighting conditions of a photograph in Affinity by Canva (or planning a shoot) — evaluates light direction, hardness/softness, Kelvin color temperature, mixed-lighting casts, and dynamic range v... |
| `affinity-photo-aesthetic-screener` | `PASS` | scripts/ (2) | AI & Computational photo pre-screening, aesthetic/technical culling, and burst deduplication. Primary In-App Engine: Affinity by Canva MCP (`execute_script`) — zero-download fast technical/aesthetic scorer (Sobel focu... |
| `affinity-photo-composition-critic` | `PASS` | references/ (4) | Expert photography composition critic grounded in graduate-level visual aesthetics education (Arnheim, Gestalt, Hambidge Dynamic Symmetry, Arabesque, Albers/Itten), computational aesthetics research (AVA, NIMA, LAION-... |
| `affinity-photo-mastery` | `WARN` | Solo `SKILL.md` | Complete photography system merged with Affinity by Canva MCP — exposure, composition, lighting, 6 genre-specific workflows (Portrait, Landscape, Street, Product, Real Estate, Event), non-destructive Affinity post-pro... |
| `affinity-photo-raw-workflow` | `PASS` | Solo `SKILL.md` | Use when processing camera RAW image files (`.CR2`, `.CR3`, `.NEF`, `.ARW`, `.RAF`, `.DNG`) in Affinity by Canva — applying Jeff Schewe's systematic 7-step 16-bit RAW workflow (`DevelopNode` calibration, lens/CA corre... |
| `affinity-photo-retouching-workflow` | `PASS` | Solo `SKILL.md` | Use when establishing or executing a systematic, non-destructive photo retouching workflow in Affinity by Canva for portrait, beauty, product, or commercial image post-production (layered `.af` master, Bilateral + Hig... |

---

## 2. Packs Externos Principales (Instalables para Compartir)

Consulta los comandos listos para copiar en [`EXTERNAL_ECOSYSTEM.md`](./EXTERNAL_ECOSYSTEM.md).

### Audio Stack Pro (Openverse + Real SFX + earshot MCP) (1)
- **Instalación:** `python3 ~/.gemini/config/skills/video_edit_sound_effects/scripts/install_audio_stack.py --all`
- **Skills:** `real-sfx`

### Emil Kowalski Animations (emilkowalski/skills) (18)
- **Instalación:** `npx -y skills add emilkowalski/skills -y`
- **Skills:** `animate`, `animate-expo`, `animation-performance`, `animation-vocabulary`, `apple-design`, `ask-sonner`, `break-ui`, `choreograph`, `emil-design-eng`, `find-animation-opportunities`, `gestures`, `improve-animations`, `mobile-native`, `pick-ui-library`, `prototype`, `remove-animations`, `review-animations`, `write-swift`

### gstack (garrytan/gstack) (56)
- **Instalación:** `git clone --single-branch --depth 1 https://github.com/garrytan/gstack.git ~/.gemini/config/skills/gstack && cd ~/.gemini/config/skills/gstack && ./setup`
- **Skills:** `autoplan`, `benchmark`, `benchmark-models`, `browse`, `canary`, `careful`, `codex`, `connect-chrome`, `context-restore`, `context-save`, `cso`, `design-consultation`, `design-html`, `design-review`, `design-shotgun`, `deslop-shared-libs`, `devex-review`, `diagram`, `document-generate`, `document-release`, `freeze`, `gstack`, `gstack-upgrade`, `guard`, `health`, `investigate`, `ios-clean`, `ios-design-review`, `ios-fix`, `ios-qa`, `ios-sync`, `land-and-deploy`, `landing-report`, `learn`, `make-pdf`, `office-hours`, `open-gstack-browser`, `pair-agent`, `plan-ceo-review`, `plan-design-review`, `plan-devex-review`, `plan-eng-review`, `plan-tune`, `qa`, `qa-only`, `retro`, `review`, `scrape`, `setup-browser-cookies`, `setup-deploy`, `setup-gbrain`, `ship`, `skillify`, `spec`, `sync-gbrain`, `unfreeze`

### HyperFrames Oficial (heygen-com/hyperframes) (6)
- **Instalación:** `npx -y hyperframes skills update`
- **Skills:** `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`, `reverse-any-video`, `style-sampling`

### Taste Skill (Leonxlnx/taste-skill) (23)
- **Instalación:** `npx -y skills add Leonxlnx/taste-skill -y`
- **Skills:** `brandkit`, `brutalist-skill`, `design-taste-frontend`, `design-taste-frontend-v1`, `full-output-enforcement`, `gpt-taste`, `gpt-tasteskill`, `high-end-visual-design`, `image-to-code`, `image-to-code-skill`, `imagegen-frontend-mobile`, `imagegen-frontend-web`, `industrial-brutalist-ui`, `minimalist-skill`, `minimalist-ui`, `output-skill`, `redesign-existing-projects`, `redesign-skill`, `soft-skill`, `stitch-design-taste`, `stitch-skill`, `taste-skill`, `taste-skill-v1`

### Unslop (heydamir/unslop) (1)
- **Instalación:** `git clone --depth 1 https://github.com/heydamir/unslop.git /tmp/unslop && cp -R /tmp/unslop ~/.gemini/config/skills/unslop && rm -rf ~/.gemini/config/skills/unslop/.git /tmp/unslop`
- **Skills:** `unslop`

### Otras Externas Standalone
- `security-audit` — Skill externa standalone (~/.agents/skills/security-audit)

---

## 3. Plugins Instalados en Antigravity (`~/.gemini/config/plugins/`)

| Plugin | Nombre | Skills | Agentes | Repositorio / Notas |
| :--- | :--- | ---: | ---: | :--- |
| `affinity` | Affinity by Canva | 2 | 0 | https://github.com/stevensb2003-afk/affinity-antigravity-plugin (`affinity`, `affinity-setup`) |
| `android-cli-plugin` | Android CLI | 2 | 0 | Marketplace / Local (`compose-preview`, `device-hub`) |
| `blender` | Blender 3D & Motion Studio | 27 | 0 | Marketplace / Local (`blender-3d-emojis-icons`, `blender-animation`, `blender-asset-qa`, `blender-camera-framing`, `blender-compositing`, `blender-core`, `blender-environment-kits`, `blender-facial-shapekeys` _(+19 más)_) |
| `canva` | Canva | 15 | 0 | https://github.com/canva-sdks/canva-skills (`canva-agent-guide`, `canva-autofill`, `canva-brand-check`, `canva-bulk-create`, `canva-cli`, `canva-create-flyer`, `canva-design-feedback`, `canva-edit-design` _(+7 más)_) |
| `chrome-devtools-plugin` | Chrome DevTools | 7 | 0 | https://github.com/ChromeDevTools/chrome-devtools-mcp (`a11y-debugging`, `chrome-devtools`, `cookie-debugging`, `debug-optimize-lcp`, `inspect-in-devtools`, `memory-leak-debugging`, `troubleshooting`) |
| `davinci-resolve` | DaVinci Resolve & Fusion | 1 | 0 | Marketplace / Local (`davinci-resolve`) |
| `egm` | Elephant-Goldfish Model | 7 | 10 | https://github.com/google/elephant-goldfish-model (`egm-bootstrap`, `egm-brainstorm`, `egm-draft`, `egm-drift-report`, `egm-resolve`, `egm-review`, `egm-review-loop`) |
| `firebase` | Firebase | 13 | 1 | https://github.com/firebase/agent-skills (`extension_to_functions_codebase`, `firebase_ai_logic_basics`, `firebase_app_hosting_basics`, `firebase_auth_basics`, `firebase_basics`, `firebase_crashlytics`, `firebase_data_connect_basics`, `firebase_firestore` _(+5 más)_) |
| `flutter` | Dart and Flutter | 25 | 1 | https://github.com/flutter/agent-plugins (`dart-add-unit-test`, `dart-build-cli-app`, `dart-collect-coverage`, `dart-fix-runtime-errors`, `dart-generate-test-mocks`, `dart-migrate-to-checks-package`, `dart-resolve-package-conflicts`, `dart-run-static-analysis` _(+17 más)_) |
| `gcalendar` | Google Calendar | 1 | 0 | Marketplace / Local (`gcalendar`) |
| `gdocs` | Google Docs | 1 | 0 | Marketplace / Local (`gdocs`) |
| `gdrive` | Google Drive | 1 | 0 | Marketplace / Local (`gdrive`) |
| `gemini-api` | Gemini API | 6 | 0 | https://github.com/google-gemini/gemini-skills (`gemini-api-cli`, `gemini-api-dev`, `gemini-embeddings-rag`, `gemini-live-api-dev`, `gemini-omni-flash-api`, `genie-4-live-world`) |
| `gmail` | Gmail | 1 | 0 | Marketplace / Local (`gmail`) |
| `google-antigravity-sdk` | Google Antigravity SDK | 1 | 0 | Marketplace / Local (`google-antigravity-sdk`) |
| `google_maps_platform` | google_maps_platform | 0 | 0 | Marketplace / Local  |
| `gsheets` | Google Sheets | 1 | 0 | Marketplace / Local (`gsheets`) |
| `gslides` | Google Slides | 1 | 0 | Marketplace / Local (`gslides`) |
| `modern-web-guidance-plugin` | Modern Web Guidance | 2 | 0 | https://github.com/GoogleChrome/modern-web-guidance (`chrome-extensions`, `modern-web-guidance`) |
| `ui-styling` | ui-styling | 1 | 0 | Marketplace / Local (`ui-styling`) |
| `ui-ux-pro-max` | ui-ux-pro-max | 6 | 0 | Marketplace / Local (`banner-design`, `brand`, `design`, `design-system`, `slides`, `ui-ux-pro-max`) |

---

## 4. Skills Privadas (Solo Local — Excluidas de GitHub) y Pendientes

- 🔒 **`steven-firmar`** *(Privada)* — Contiene firma manuscrita y datos personales (cédula); nunca sincronizar al repo público.
- ✅ No hay skills locales sin clasificar fuera del catálogo.

---

## 5. Skills Built-in de Antigravity (21)

`agy-customizations`, `antigravity_guide`, `automation`, `conversations`, `document_deliverables`, `generative_ui`, `mcp-app-development`, `memory`, `migrate-agent-settings`, `migrate-workflows`, `native_swarm`, `native_swarm_coordination`, `native_swarm_sizing`, `permissioned-github`, `plugin`, `run-workflow`, `swarm_monitor`, `swarm_narrator`, `swarm_pane`, `theme`, `ui-plugin-navigation`
