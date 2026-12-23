# 🎞️ Edición de Video Local, Shorts, B-Roll, SFX & 3D (`video-editing/`)

Suite de **10 skills especializadas de edición y postproducción audiovisual local** (análisis forense multi-video, transiciones maestras & ritmo `1:2`, FFmpeg, Reels/Shorts, B-Roll en motion graphics, separación de sujetos con SAM 2, diseño sonoro con Openverse/Real SFX/earshot y 3D con Three.js r186). Combina skills creadas desde cero por Steven y adaptaciones curadas de repositorios open-source.

## 📦 Instalación de esta Categoría

```bash
# Desde la raíz del repositorio stvn_created_skills:
./install.sh --category video-editing
```

## 🗂️ Skills Incluidas (10 Skills)

| Carpeta / Skill | Origen / Base | Propósito Principal |
| :--- | :--- | :--- |
| [`video_edit_forensic_analyzer`](./video_edit_forensic_analyzer/) | **Propia (100% creada por Steven)** | Analizador forense multi-video frame por frame desde links de YouTube, Instagram, Facebook o archivos locales (`yt-dlp` + `ffmpeg` + `hyperframes` + `earshot`), extrayendo contexto de coding/UI/motion/audio en un Dossier Forense para revisión humana previa a crear una skill. |
| [`video_edit_transitions_and_pacing`](./video_edit_transitions_and_pacing/) | **Propia (100% creada por Steven)** | Playbook multi-motor (HyperFrames, DaVinci Fusion, AE/Premiere, FFmpeg) para las 5 Transiciones Maestras (Barrido, Masking, Morph, Glitch gratis `Difference` irregular, Match Cut Ratio `1:2` `5f→10f`), 3 transiciones anti-bloqueo, Ley de Cero Cuadros Estáticos y calculadora CLI `match_cut_calc.py`. |
| [`video_edit_sound_effects`](./video_edit_sound_effects/) | **Propia (100% creada por Steven)** | Stack universal de ingeniería de sonido **Openverse-First** (+5.25M sonidos CC reales) + integración con **Clipwing Real SFX** + **earshot** (oídos locales en CPU con CLAP/AST), con scripts portables de instalación y verificación. |
| [`video_edit_ffmpeg`](./video_edit_ffmpeg/) | Adaptada de `kajisho5/ffmpeg-skill` | Edición de video y audio con FFmpeg local: corte, unión, reframe, velocidad, subtítulos, overlays, eliminación de silencios, sync multicam, loudness y estabilización. |
| [`video_edit_claude_shorts`](./video_edit_claude_shorts/) | Adaptada de `AgriciDaniel/claude-shorts` | Conversor interactivo *longform → shortform* (YouTube Shorts, TikTok, Reels): transcripción con `faster-whisper`, selección de clips virales, captions animados en Remotion y exportación FFmpeg. |
| [`video_edit_ghost_editor`](./video_edit_ghost_editor/) | Adaptada de `kurbaitaev/ghost-editor` | Editor IA de videos *talking-head* y reels desde grabaciones crudas (retakes, pausas, cortes, zooms, B-roll, captions, SFX y QA visual). |
| [`video_edit_motion_broll`](./video_edit_motion_broll/) | Adaptada de `motion-broll` | Genera clips B-roll de motion graphics sincronizados palabra por palabra con el transcript del hablante (motor HTML/JS + preview comparativo). |
| [`video_edit_object_separation`](./video_edit_object_separation/) | Adaptada y potenciada (SAM 3 + SAM 2.1) | Separa personas, productos o manos fotograma por fotograma de forma 100% local usando **Meta SAM 3** (prompts de texto abierto + multi-objeto) y **SAM 2.1** (offline por puntos) vía `scripts/separate_video.py` sobre Apple Silicon MPS / CUDA. |
| [`video_edit_sfx`](./video_edit_sfx/) | Adaptada de `sound-effects` (enfoque Vox) | Pase de diseño sonoro medido para motion graphics: detección de beats con `librosa`, colocación de SFX sobre una librería CC0 de 109 `.ogg`, mezcla a `-16 LUFS` y reporte HTML audible. |
| [`video_edit_threejs`](./video_edit_threejs/) | Consolidada de `CloudAI-X/threejs-skills` | Hub de referencia actualizado a **Three.js r186** (`WebGLRenderer` y `WebGPURenderer` + TSL): escenas 3D, iluminación física, cámaras, animación, materiales, shaders, post-processing y React Three Fiber para video. |

---

## 🎧 Nota sobre `real-sfx` y `earshot` (Instalación Bajo Demanda)

Para mantener este repositorio ligero y sin rutas locales ni binarios/paquetes de máquina, la skill compañera `real-sfx` (Clipwing) y el binario/modelos de `earshot` se instalan automáticamente en cualquier computadora ejecutando el instalador incluido en `video_edit_sound_effects`:

```bash
python3 ~/.gemini/config/skills/video_edit_sound_effects/scripts/install_audio_stack.py --all
```
