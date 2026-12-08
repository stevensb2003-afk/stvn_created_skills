# `video_edit_sound_effects` — Skill Universal de Ingeniería de Sonido para Video

Una skill **portable, autocontenida y compatible con cualquier agente de IA** (**Antigravity**, **Claude Code**, **OpenAI Codex CLI**, **Cursor**, **Windsurf**, **Gemini CLI**) construida bajo la política **Openverse-First** sobre el stack de ingeniería de sonido de 3 pilares:

1. **PRIORIDAD #1 — Openverse Audio API** (`api.openverse.org/v1/audio/`) — Banco de **+5.25 millones de sonidos reales** Creative Commons sin registro ni API key. **La IA siempre busca primero múltiples candidatos en Openverse para cada escena del video** (`scripts/openverse_fetch.py`, generando automáticamente `catalog.csv` y `CREDITS.md` compatibles con Real SFX).
2. **Real SFX** ([Clipwing/skills](https://github.com/Clipwing/skills)) — Skill gratuita que encuentra el frame exacto que necesita sonido, coloca las grabaciones ganadoras de Openverse en el milisegundo exacto, incluye **78 sonidos UI CC0** como apoyo, preserva música y voz, elimina síntesis horneada (`unbake`) y entrega `*_sfx.mp4` + `*_sfx_track.wav`.
3. **earshot** ([Leonxlnx/earshot](https://github.com/Leonxlnx/earshot), +6,600 estrellas en GitHub) — Le da **oídos locales en CPU** al agente (CLAP + AudioSet AST + DSP + servidor MCP de 20 herramientas) para **rankear, auditar realismo y recortar cuál candidato de Openverse se adapta mejor**, revisar sync en toda la película y generar sonidos por código/recetas únicamente como último recurso si Openverse no tiene la grabación.

---

## Instalación rápida de la skill (según tu agente)

Copia la carpeta completa `video_edit_sound_effects/` en la carpeta de skills de tu herramienta:

| Agente de IA | Ruta de instalación global (macOS / Linux) | Ruta en Windows (PowerShell) |
|---|---|---|
| **Antigravity** | `~/.gemini/config/skills/video_edit_sound_effects/` | `%USERPROFILE%\.gemini\config\skills\video_edit_sound_effects\` |
| **Claude Code** | `~/.claude/skills/video_edit_sound_effects/` | `%USERPROFILE%\.claude\skills\video_edit_sound_effects\` |
| **OpenAI Codex CLI** | `~/.codex/skills/video_edit_sound_effects/` *(o `.agents/skills/`)* | `%USERPROFILE%\.codex\skills\video_edit_sound_effects\` |
| **Proyecto específico (multi-agente)** | `<tu-repo>/.agents/skills/video_edit_sound_effects/` | `<tu-repo>\.agents\skills\video_edit_sound_effects\` |

---

## Instalar todo el stack en 1 comando (o pedirle a tu IA que lo haga)

Una vez copiada la skill, ejecuta (o pídele a tu agente que ejecute):

```bash
python3 scripts/install_audio_stack.py --all
```

Esto ejecuta automáticamente en macOS, Linux o Windows:
1. Descarga un **pack inicial CC0 de Openverse** (8 categorías: `whoosh`, `impact`, `riser`, `pop`, `click`, `typing`, `foley`, `ambience`) en `~/Sounds/openverse-sfx/` con `catalog.csv` y `CREDITS.md`.
2. Clona e instala **Real SFX** (`Clipwing/skills`) junto a esta skill, conecta la librería de Openverse + los 78 sonidos `uisfx` y construye el índice (`library_index.json`).
3. Instala **earshot** desde GitHub (`uv tool install --python 3.12 ...` o `venv` con PyTorch CPU) y descarga una sola vez los modelos de escucha locales (`CLAP` + `AudioSet AST`, ~1.1 GB).
4. Registra **earshot** automáticamente como servidor **MCP** en tu cliente detectado (`~/.gemini/config/mcp_config.json`, Claude Code, `~/.codex/config.toml` o `~/.cursor/mcp.json`).

### Prompt listo para compartir con cualquiera
Quien reciba esta carpeta solo tiene que copiarla en sus skills y escribirle a Antigravity, Claude o Codex:

> *"Usa la skill `video_edit_sound_effects`: verifica mi entorno con `check_audio_stack.py`, instala lo que falte con `install_audio_stack.py --all`, y luego sonoriza `mi_video.mp4` usando Openverse + Real SFX + earshot."*

---

## Estructura de la skill

```text
video_edit_sound_effects/
├── SKILL.md                      # Instrucciones maestras del agente (fases 0–4, reglas, entrega)
├── README.md                     # Guía rápida para compartir en equipos o GitHub
├── scripts/
│   ├── check_audio_stack.py      # Doctor multi-agente del stack completo (stdlib Python)
│   ├── install_audio_stack.py    # Instalador automático 1-comando multi-OS / multi-agente
│   └── openverse_fetch.py        # Buscador y descargador CC0/CC-BY + catalog.csv para Real SFX
└── references/
    ├── openverse-api.md          # Endpoints, parámetros verificados, trampas y licencias
    ├── real-sfx-guide.md         # Instalación, pipeline completo de scripts y mezcla
    └── earshot-guide.md          # Instalación desde GitHub, MCP, loops de escucha y recetas
```

## Verificar instalación en cualquier momento

```bash
python3 scripts/check_audio_stack.py --check-network
```
