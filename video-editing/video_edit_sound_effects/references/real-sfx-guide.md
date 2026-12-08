# Guía Técnica: Real SFX (`Clipwing/skills`)

**Real SFX** (creada por Alexander Korbanov / Clipwing — [github.com/Clipwing/skills](https://github.com/Clipwing/skills), [clipwing.pro/skills/real-sfx](https://clipwing.pro/skills/real-sfx/)) es una skill gratuita open source (scripts bajo MIT; sonidos `uisfx` bajo CC0) especializada en **encontrar el frame exacto que necesita sonido y colocar grabaciones reales** sin destruir la música ni la voz del video.

> **¿Por qué Openverse va primero?**
> Real SFX solo incluye **78 sonidos UI CC0** (el paquete `uisfx` con 13 estilos de interfaz: `arcade`, `cinematic`, `dreamy`, `glass`, `mechanical`, `minimal`, `organic`, `rubber`, `scifi`, `soft`, `studio`, `zen`). Para whooshes, impactos, risers, teclados reales, foley, papel, vidrio y ambientes necesita apuntar a tu librería local — que construyes en segundos con Openverse (`scripts/openverse_fetch.py`).

---

## 1. Prerrequisitos e Instalación Completa

### Prerrequisitos
- **Python 3.9+**
- **FFmpeg + ffprobe** con filtros **`drawtext`** y **`rubberband`** (indispensables para hojas de cuadros y pitch-shift tonal):
  - **macOS:**
    ```bash
    brew install ffmpeg-full
    # Agrega esta línea a tu ~/.zshrc para que ffmpeg-full tenga prioridad:
    export PATH="$(brew --prefix ffmpeg-full)/bin:$PATH"
    ffmpeg -filters 2>/dev/null | grep -E "drawtext|rubberband"
    ```
    *(La fórmula estándar `brew install ffmpeg` suele omitir `drawtext` y `rubberband`.)*
  - **Windows (PowerShell):**
    ```powershell
    winget install Python.Python.3.12
    winget install Gyan.FFmpeg
    ```
- **Node.js 18+** (opcional; solo necesario si reinstalas `uisfx` vía `setup.py init --uisfx`).

### Instalar la skill en tu agente de IA (Antigravity, Claude Code, Codex o `.agents`)
Puedes instalarla y conectarla a Openverse en un solo comando usando el instalador universal de esta skill:

```bash
python3 "<SKILL_DIR>/scripts/install_audio_stack.py" --openverse-starter --real-sfx
```

O manualmente, clonando el repo y copiando la carpeta **completa** `skills/real-sfx/` (incluye `scripts/`, `references/`, `vendor/` y `tests/`) en la carpeta de skills de tu cliente (`~/.gemini/config/skills/` para Antigravity, `~/.claude/skills/` para Claude Code, `~/.codex/skills/` para Codex o `.agents/skills/`):

```bash
SKILLS_ROOT="$HOME/.gemini/config/skills"   # Cambia a ~/.claude/skills o ~/.codex/skills si usas otro cliente
git clone --depth 1 https://github.com/Clipwing/skills.git /tmp/clipwing-skills
mkdir -p "$SKILLS_ROOT"
cp -R /tmp/clipwing-skills/skills/real-sfx "$SKILLS_ROOT/real-sfx"
rm -rf /tmp/clipwing-skills
```

En Windows PowerShell:
```powershell
$SkillsRoot = "$HOME\.gemini\config\skills" # o $HOME\.claude\skills / $HOME\.codex\skills
git clone --depth 1 https://github.com/Clipwing/skills.git "$env:TEMP\clipwing-skills"
New-Item -ItemType Directory -Force $SkillsRoot | Out-Null
Copy-Item -Recurse "$env:TEMP\clipwing-skills\skills\real-sfx" "$SkillsRoot\"
```

---

## 2. Configurar Librerías y Conectar Openverse

Real SFX organiza tus carpetas de audio en dos niveles (`tier`):
- **`main` (principal):** se consulta primero (ideal para tu librería curada de Openverse con `catalog.csv` o packs ordenados).
- **`extra` (respaldo / fallback):** solo se usa cuando `main` tiene menos de 3 candidatos válidos para un rol.

### Inicialización estándar (Openverse + 78 sonidos UI CC0)
```bash
cd "<REAL_SFX>"

# 1. Inicializar config.json + instalar/activar uisfx + indexar librería de Openverse
python3 scripts/setup.py init \
  --library openverse="$HOME/Sounds/openverse-sfx" \
  --uisfx \
  --index

# 2. Verificar que todo esté en verde
python3 scripts/setup.py check
```

### Agregar librerías adicionales o re-indexar
```bash
cd "<REAL_SFX>"
python3 scripts/setup.py scan "$HOME/Sounds"                                   # detecta carpetas con audio
python3 scripts/setup.py add-library freesound_pro "$HOME/Sounds/Pro" --tier main --index
python3 scripts/setup.py add-library viejos "$HOME/Sounds/OldPacks" --tier extra --index

# Re-indexar siempre que descargues nuevos sonidos con openverse_fetch.py:
python3 scripts/build_index.py
```

### Etiquetado semántico opcional (YAMNet + Masking Model)
Real SFX incluye un entorno virtual opcional para etiquetar el contenido acústico de cada archivo y medir enmascaramiento auditivo (`--masking`):
```bash
cd "<REAL_SFX>"
python3 scripts/listen.py install --yes
python3 scripts/listen.py tag-index
```

### Roles nativos de `catalog.csv` en Real SFX
Cuando `openverse_fetch.py` genera `catalog.csv`, utiliza los tipos oficiales de `PACK_TYPE_ROLES`:
- Principales para edición: `whoosh`, `impact` (mapea a rol `hit`), `riser`, `pop`, `chime`, `ui`, `click`, `typing`, `error`, `camera`, `paper`, `glass`, `cartoon`, `foley`, `water`, `ambience`, `glitch`.
- Especiales (solo bajo petición explícita `--role`): `atmosphere`, `granular`, `music_transition`, `power`, `scifi`, `voice`.

---

## 3. Mapa Completo del Pipeline de Scripts

Ejecuta los scripts desde `<REAL_SFX>` o usando `REAL_SFX="<RUTA_A_REAL_SFX>"`, guardando todos los archivos temporales del proyecto en `./work/` y finales en `./result/`.

```text
look.py (ver video + espectrograma)
   │
   ├─► from_cues.py         (proyecto con docs/cues.json o script sintetizador audio.cjs)
   ├─► from_hyperframes.py  (composición HyperFrames con data-start)
   ├─► ui_events.py         (screencast: zonas de tecleo, clics, toasts, scrolls)
   └─► find_moments.py      (solo video: cambios de luma/chroma con --fine)
            │
            ▼
       beats.py (si hay música: verificar beat grid vs kick con --plot)
       suggest_cues.py / edición con sheet.py
       texture.py + bed.py (solo en videos 100% SFX sin música ni voz)
            │
            ▼
       mix.py --plan  ──►  mix.py (MP4 + *_sfx_track.wav)
            │
            ▼
       sheet.py freeze  ──►  verify.py / review.py / critique.py / levels.py
       listen_page.py (verificación humana rápida en 1 clic) + taste.py (ban/love)
```

---

## 4. Recetas de Comandos por Tipo de Video

### Caso A: Video con lista de eventos o síntesis horneada (`cues.json` / `audio.cjs`)
```bash
python3 "$REAL_SFX/scripts/look.py" render.mp4 --out work/look
python3 "$REAL_SFX/scripts/from_cues.py" ./proyecto --video render.mp4 --out work/cues.json
# Si exige 0% síntesis incluso en UI: añade --ui library
# Si detecta BAKED:, from_cues.py resta automáticamente la síntesis (unbake) para no duplicar.
python3 "$REAL_SFX/scripts/mix.py" work/cues.json --out result/render_sfx.mp4 --plan
python3 "$REAL_SFX/scripts/mix.py" work/cues.json --out result/render_sfx.mp4 --voice-safe --duck
```

### Caso B: Solo video (motion graphics, animaciones suaves o reels sin `cues.json`)
```bash
python3 "$REAL_SFX/scripts/look.py" clip.mp4 --out work/look
python3 "$REAL_SFX/scripts/find_moments.py" clip.mp4 --out work/moments --fine
python3 "$REAL_SFX/scripts/suggest_cues.py" work/moments/moments.json --out work/cues.json

# Inspección cercana (24 cuadros cada 0.1 s) en animaciones pastel/suaves:
python3 "$REAL_SFX/scripts/look.py" clip.mp4 --at 4.0 --span 2.4 --step 0.1 --out work/at_4s.png
```
*(Si escribes tu propia lista JSON de momentos a partir de los cuadros, pásala a `from_cues.py my_events.json --video clip.mp4 --out work/cues.json --ui library --moments work/moments/moments.json`.)*

### Caso C: Video con música de fondo
```bash
# Detectar beat grid y verificar que las líneas rojas caigan en los kicks verdes (<125 Hz)
python3 "$REAL_SFX/scripts/beats.py" clip.mp4 --out work/beats.json --plot work/beats.png
# Mezclar haciendo snap a los beats (±50 ms) y ducking suave + afinación tonal automática a la música
python3 "$REAL_SFX/scripts/mix.py" work/cues.json --out result/clip_sfx.mp4 --duck --snap-beats
```

### Caso D: Video 100% SFX (sin música ni voiceover)
Los videos sin música suenan vacíos si hay silencio digital absoluto entre efectos:
```bash
# 1. Rellenar micro-movimientos en huecos largos con texturas cortas reales
python3 "$REAL_SFX/scripts/texture.py" work/cues.json --moments work/moments/moments.json
# 2. Colocar un bed de ambiente oscuro y estable al borde de la audición (~ -54 dBFS)
python3 "$REAL_SFX/scripts/bed.py" work/cues.json --list
python3 "$REAL_SFX/scripts/bed.py" work/cues.json
# 3. Volver a mezclar y comparar contra 9 reels profesionales de referencia
python3 "$REAL_SFX/scripts/mix.py" work/cues.json --out result/clip_sfx.mp4
python3 "$REAL_SFX/scripts/critique.py" result/clip_sfx_resolved_cues.json result/clip_sfx_sfx_track.wav --style clean-sfx-refs
```

---

## 5. Edición Precisa, Búsqueda Visual y Control de Gustos

### Buscar sonidos específicos en tu librería indexada
```bash
python3 "$REAL_SFX/scripts/search.py" --role hit --says "thunk|thump" --max-dur 1.3 --sheet work/hits.png --paths
python3 "$REAL_SFX/scripts/search.py" --role whoosh --like 412 --target-dur 0.7 --sheet work/whoosh.png
python3 "$REAL_SFX/scripts/listen.py" onsets 800   # ver los golpes individuales limpios de una grabación
```

### Editar `cues.json` sin editor manual (`sheet.py`)
```bash
python3 "$REAL_SFX/scripts/sheet.py" show work/cues.json
python3 "$REAL_SFX/scripts/sheet.py" set work/cues.json --at 2.0 --label hit id=412 gain_db=-3
python3 "$REAL_SFX/scripts/sheet.py" add work/cues.json --event key@8.40 --event whoosh@12.10:0.6
python3 "$REAL_SFX/scripts/sheet.py" freeze work/cues.json result/clip_sfx_resolved_cues.json
```
> **Regla importante:** Ejecuta `sheet.py freeze` después de la primera ronda aprobada para fijar los archivos exactos antes de afinar ganancias.

### Verificación, crítica y memoria de gusto (`taste.py`)
```bash
# 1. Crítica automática + corte de los 5 momentos clave en un solo WAV para audición rápida
python3 "$REAL_SFX/scripts/critique.py" result/clip_sfx_resolved_cues.json result/clip_sfx_sfx_track.wav --listen-out result/check_5_moments.wav

# 2. Ajustar niveles evento por evento contra el balance original
python3 "$REAL_SFX/scripts/levels.py" result/clip_sfx_resolved_cues.json result/clip_sfx_sfx_track.wav --json work/edits.json
python3 "$REAL_SFX/scripts/sheet.py" apply work/cues.json work/edits.json

# 3. Página web local de veredicto A/B en 1 clic (accesible incluso desde el teléfono con --lan)
python3 "$REAL_SFX/scripts/listen_page.py" build work/listen --moments result/clip_sfx.mp4 --critique result/clip_sfx_resolved_cues.json result/clip_sfx_sfx_track.wav
python3 "$REAL_SFX/scripts/listen_page.py" serve work/listen --lan

# 4. Guardar preferencias permanentes entre proyectos
python3 "$REAL_SFX/scripts/taste.py" ban 412 --why "demasiado metálico"
python3 "$REAL_SFX/scripts/taste.py" love 805
```

---

## 6. Trampas y Detalles de Ingeniería en Real SFX
1. **Niveles por rol y trampa del nivelador:** Los roles ya tienen techos propios (`hit` −4 dBFS, `whoosh` −9, `riser` −12, `click/ui/pop` −14, `ambience` −24). `gain_db` es un desplazamiento relativo; no pongas `-7` a un `pop` creyendo que quedará suave (terminará en `-21`). Revisa siempre `peak_after_db` con `mix.py --plan`.
2. **Alineación por `arrival` vs `peak`:** Un impacto o clic con cuerpo se alinea por su llegada rápida (`arrival`), mientras que un riser o swell se alinea por su pico (`peak`). `mix.py` lo detecta automáticamente.
3. **Protección MONO automática:** Aproximadamente el 2% de las librerías estéreo tienen canales en antifase que desaparecen en parlantes de teléfono. `mix.py` detecta antifase y toma el canal más fuerte en mono salvo que pases `--no-mono-fix`.
4. **Sobrepicos AAC:** El códec AAC puede empujar 1 frame transitorio 2–4 dB arriba del limitador. `mix.py` re-mide el MP4 exportado y aplica dips locales automáticos (~0.1 s) para proteger el techo `-1.0 dBTP`.
5. **No volver a correr `from_cues.py` después de editar:** Sobrescribe tus ediciones manuales, `texture.py` y `bed.py`.
