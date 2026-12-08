---
name: video_edit_sound_effects
description: >-
  Skill universal y portable (Antigravity, Claude Code, Codex, Cursor y cualquier agente IA) para
  ingeniería de sonido profesional y diseño de efectos de sonido (SFX) en videos, motion graphics,
  reels, promos, explainers, screencasts y proyectos HyperFrames/Remotion/FFmpeg con prioridad estricta
  OPENVERSE-FIRST sobre el stack de 3 pilares:
  (1) PRIORIDAD #1 — Openverse Audio API (+5.25M sonidos reales Creative Commons sin registro ni API key:
  buscar SIEMPRE primero múltiples candidatos por escena en Openverse para elegir el que mejor se adapta),
  (2) Real SFX de Clipwing (detección de momentos por cuadro/cues, colocación exacta en el frame usando la
  librería de Openverse, 78 UI CC0 solo como apoyo, reemplazo de síntesis sin duplicar, mezcla con
  música/voz, MP4 + pista WAV separada y autocrítica), y
  (3) earshot (+6,600 estrellas en GitHub: da oídos reales en CPU local con CLAP/AST para rankear y
  recortar los mejores candidatos de Openverse, medir realness, revisar timeline/sync y solo generar
  sonidos como último recurso). Actívala siempre que el usuario pida ingeniería de sonido, sound design,
  efectos de sonido (SFX), sound effects, instalar o configurar Openverse/Real SFX/earshot, sonorizar
  un video, reemplazar sonidos sintéticos por grabaciones reales o verificar la mezcla de audio.
---

# Ingeniería de Sonido para Video (`video_edit_sound_effects`)

Skill **100% portable y agnóstica al agente** (funciona en **Antigravity**, **Claude Code**, **OpenAI Codex CLI**, **Cursor** o cualquier asistente con terminal). En las instrucciones abajo, `<SKILL_DIR>` es la carpeta donde vive este `SKILL.md` (por ejemplo `~/.gemini/config/skills/video_edit_sound_effects`, `~/.claude/skills/video_edit_sound_effects`, `~/.codex/skills/video_edit_sound_effects` o `<proyecto>/.agents/skills/video_edit_sound_effects`), y `<REAL_SFX>` es la carpeta hermana `real-sfx` detectada automáticamente por `check_audio_stack.py`.

## Regla #1 (No Negociable): OPENVERSE SIEMPRE PRIMERO

> [!IMPORTANT]
> **Prioridad absoluta en cualquier video o petición de SFX:** antes de conformarte con sonidos genéricos locales, antes de recurrir a los 78 sonidos UI de Real SFX y antes de sintetizar o renderizar nada con `earshot make`, **ve SIEMPRE primero a buscar en Openverse (+5.25 millones de grabaciones reales)** para cada necesidad sonora específica del video.
>
> 1. **Busca por escena en Openverse:** para cada acción u objeto que ocurra en pantalla (ej. transición de aire, teclado mecánico, hoja de papel, puerta de madera, gota de agua, moneda, notificación cristalina, ambiente específico), descarga **3 a 6 candidatos reales** de Openverse usando `scripts/openverse_fetch.py` con consultas cortas (1–2 palabras en inglés).
> 2. **Audita y elige el ganador con `earshot`:** usa `earshot rank`, `earshot find`, `earshot describe` y `earshot realness` sobre los candidatos descargados de Openverse para escoger **el que mejor se adapta** (timbre, duración, ataque y realismo) y recortar el golpe limpio.
> 3. **Re-indexa y coloca en el frame exacto con Real SFX:** corre `build_index.py` y deja que Real SFX coloque esas grabaciones ganadoras de Openverse en el milisegundo exacto del video.

### Jerarquía estricta de fuentes (de mayor a menor prioridad)

| Prioridad | Fuente | Cuándo usarla |
|---|---|---|
| **1. OBLIGATORIA (Default)** | **Openverse Audio API (+5.25M sonidos)** | **Siempre primero.** Buscar candidatos a medida para cada momento del video, compararlos con `earshot` y quedarte con la grabación real que mejor encaja. El starter pack inicial (`~/Sounds/openverse-sfx`) es solo base; **siempre amplíalo desde Openverse para cada nuevo proyecto**. |
| **2. Complemento puntual** | **Real SFX `uisfx` (78 sonidos UI CC0)** | Solo para micro-interacciones genéricas de interfaz cuando el usuario no haya pedido grabaciones reales puras (si pide 100% real, usa `--ui library`). |
| **3. Último recurso** | **`earshot make` / `earshot build`** | **Únicamente** si tras probar 2–3 búsquedas en Openverse no existe una grabación real adecuada (o si el usuario pide explícitamente un sonido fantástico/procedimental/8-bit). |

## El Stack de 3 Pilares (y por qué va en este orden)

| Pilar | Herramienta | Rol en el pipeline | Por qué en este orden |
|---|---|---|---|
| **1. Banco masivo sin registro** | **Openverse Audio API** (`api.openverse.org/v1/audio/`) | Más de **5.25 millones de audios** Creative Commons (Freesound `~592k`, Wikimedia `~4.02M`, Jamendo `~645k`). Búsqueda y descarga autónoma **sin registro ni API key**. | **Va primero** porque Real SFX solo trae 78 sonidos UI; Openverse nutre tu librería local de whooshes, impactos, risers, foley, teclados y ambientes reales (CC0/CC-BY). |
| **2. Colocación exacta y mezcla** | **Real SFX** (`github.com/Clipwing/skills` → `skills/real-sfx`) | Skill gratuita de edición sonora que **encuentra cada momento del video que necesita sonido** (desde `cues.json`, HyperFrames, screencast o análisis de cuadros), coloca grabaciones reales en el frame exacto, preserva música/voz, elimina síntesis horneada (`unbake`) y entrega MP4 + track WAV separado + scoreboard de crítica. | Un banco de 5M sonidos no sirve si el agente no sabe **en qué milisegundo exacto** va cada efecto ni cómo nivelarlo con la música y la voz. |
| **3. Oídos del agente (y banco procedimental)** | **earshot** (`github.com/Leonxlnx/earshot`) | Proyecto open source (+6,600 estrellas en GitHub) que **le da oídos locales en CPU** al agente (CLAP + AudioSet AST + DSP): describe, compara, rankea candidatos de Openverse, recorta el mejor golpe (`find`), mide realismo (`realness`), revisa sync de toda la película (`timeline`, `sheet`, `critique`) y genera SFX por código/recetas si no existe grabación. | Sin oídos, el agente adivina por el nombre del archivo (y los nombres en librerías mienten). `earshot` escucha, audita y verifica antes de entregar. |

---

## Fase 0: Diagnóstico e Instalación Automática (Cualquier IA / Cualquier OS)

### 0.1 Diagnóstico instantáneo
Antes de instalar o mezclar en cualquier máquina, ejecuta el doctor incluido:

```bash
python3 "<SKILL_DIR>/scripts/check_audio_stack.py" --check-network
```

### 0.2 Instalación automática en 1 comando (Recomendado para cualquier agente)
Si falta cualquiera de los 3 pilares (pack CC0 de Openverse, Real SFX, `earshot`, modelos CLAP/AST o registro MCP), ejecuta directamente el instalador universal incluido en la skill:

```bash
# Simular primero si quieres ver qué hará:
python3 "<SKILL_DIR>/scripts/install_audio_stack.py" --all --dry-run

# Instalar TODO automáticamente (Openverse starter pack + Real SFX + earshot + modelos + MCP):
python3 "<SKILL_DIR>/scripts/install_audio_stack.py" --all
```

Opciones útiles del instalador:
- `--sfx-dir ~/Sounds/openverse-sfx` — carpeta destino de tu librería Openverse.
- `--real-sfx-dir <RUTA>` — dónde instalar Real SFX (por defecto se instala como carpeta hermana `real-sfx` junto a `<SKILL_DIR>`).
- `--configure-mcp auto|antigravity|claude|codex|cursor|none` — registra `earshot` como servidor MCP en el cliente detectado (sin borrar otros servidores existentes).
- `--skip-models` — omite la descarga de 1.1 GB de modelos CLAP/AST si solo quieres generar SFX sin los oídos.
- Flags individuales si solo falta una parte: `--openverse-starter`, `--real-sfx`, `--earshot`.

### 0.3 Instalación manual paso a paso (si prefieres ejecutar cada bloque aparte)
Consulta los detalles completos por sistema operativo en las guías técnicas de `references/`:
- Openverse API y reglas de licencias → [references/openverse-api.md](./references/openverse-api.md)
- Instalación y pipeline completo de Real SFX → [references/real-sfx-guide.md](./references/real-sfx-guide.md)
- Instalación, MCP multi-agente y loops de escucha de earshot → [references/earshot-guide.md](./references/earshot-guide.md)

**Resumen de prerrequisitos:**
- **Python 3.9+** para Real SFX y scripts de esta skill; **Python 3.10+** (o **`uv`**, que instala Python 3.12 aislado automáticamente) para `earshot`.
- **FFmpeg + ffprobe** en `PATH` con `ebur128`, `drawtext` y (opcional para pitch-shift tonal avanzado en Real SFX) `rubberband`. En macOS con Homebrew: `brew install ffmpeg-full`; en Windows: `winget install Gyan.FFmpeg`.
- **Git** (para clonar `Clipwing/skills` e instalar `earshot` desde GitHub). **Node.js 18+** opcional solo si reinstalas el paquete `uisfx`.

**Advertencia crítica para `earshot`:**
> [!CAUTION]
> **NUNCA ejecutes `pip install earshot` desde PyPI** (ese nombre en PyPI pertenece a otro proyecto). Instala SIEMPRE desde GitHub:
> ```bash
> uv tool install --python 3.12 "earshot[listen,mcp,images] @ git+https://github.com/Leonxlnx/earshot"
> earshot doctor --fetch
> ```

### 0.4 Configurar `earshot` como MCP en tu agente de IA
Conectar `earshot` por MCP mantiene los modelos CLAP/AST cargados en RAM (evitando los 20–40 s de arranque de cada llamada por CLI). El instalador lo configura automáticamente con `--configure-mcp auto`, o puedes hacerlo manualmente:

- **Antigravity** (`~/.gemini/config/mcp_config.json`):
  ```json
  {
    "mcpServers": {
      "earshot": {
        "command": "/RUTA/A/earshot",
        "args": ["mcp"],
        "env": { "EARSHOT_THREADS": "3" }
      }
    }
  }
  ```
- **Claude Code** (CLI oficial):
  ```bash
  claude mcp add earshot --scope user -e EARSHOT_THREADS=3 -- "$(which earshot)" mcp
  ```
- **OpenAI Codex CLI** (`~/.codex/config.toml`):
  ```toml
  [mcp_servers.earshot]
  command = "/RUTA/A/earshot"
  args = ["mcp"]
  env = { EARSHOT_THREADS = "3" }
  ```
- **Cursor / Clientes genéricos** (`~/.cursor/mcp.json` o `.mcp.json` del proyecto): mismo formato JSON `mcpServers` que Antigravity.

*(Tras registrar el MCP, recarga/reinicia tu cliente para activar las 20 herramientas de `earshot`. Mientras tanto, el CLI `earshot ...` funciona inmediatamente desde terminal.)*

---

## Arquitectura del Flujo de Ingeniería de Sonido (4 Fases)

```text
[1. SOURCING: Openverse]              [2. VERIFICACIÓN: earshot]
  Buscar CC0/CC-BY sin registro   ──▶   rank / find / describe / realness
  openverse_fetch.py                    (filtrar falsos positivos y recortar golpes limpios)
          │                                         │
          ▼                                         ▼
  ~/Sounds/openverse-sfx/ + catalog.csv ──▶ [3. COLOCACIÓN Y MEZCLA: Real SFX]
                                              look.py → from_cues / find_moments / ui_events
                                              beats.py → suggest_cues / texture / bed
                                              mix.py (preserva música/voz, elimina síntesis)
                                                        │
                                                        ▼
                                            [4. AUDITORÍA CON OÍDOS: earshot + Real SFX]
                                              earshot timeline / sheet / critique / measure
                                              real-sfx critique.py + levels.py + listen_page.py
                                                        │
                                                        ▼
                                              ENTREGABLES:
                                              *_sfx.mp4 + *_sfx_track.wav + CREDITS.md + 5 timestamps
```

---

## Fase 1: Sourcing Obligatorio en Openverse (Prioridad #1)

**Nunca saltes esta fase.** Para cada video nuevo, identifica primero qué sonidos concretos necesita cada escena (ej. qué tipo de whoosh, qué superficie de golpe, qué teclado, qué ambiente) y **ve a buscar a Openverse** varios candidatos con `<SKILL_DIR>/scripts/openverse_fetch.py` para elegir el que mejor se adapta.

### Reglas críticas verificadas contra la API real de Openverse
1. **Consultas cortas en inglés (1–2 palabras):** Openverse aplica coincidencia AND estricta (`whoosh`, `wooden knock`, `camera shutter`, `water drop`, `paper flip`). Si una búsqueda devuelve pocos resultados, prueba sinónimos cortos antes de rendirte.
2. **Baja varios candidatos por escena (`--limit 5` o `6`):** nunca te quedes ciegamente con el resultado #1; baja varios y deja que `earshot rank` elija cuál encaja mejor con la escena.
3. **Usa `--source freesound` para SFX:** Freesound concentra los efectos reales (~592k); Wikimedia (~4.02M) tiene mucha voz hablada y Jamendo (~645k) es música.
4. **NO envíes `category=sound_effect` junto a `source=freesound`:** en Openverse los registros de Freesound tienen `category: null` y devolverían `0` resultados. Nuestro script ya evita esa trampa.
5. **Licencias seguras por defecto:** usa `--license cc0` primero (comercial sin atribución obligatoria). Si buscas algo muy específico que no aparece en CC0, amplía a `--license cc0,by`, entrega siempre `CREDITS.md` y exige acreditar CC-BY en la descripción. **Nunca uses NC ni ND en videos comerciales.**
6. **Post-filtra por duración exacta:** usa `--max-sec` / `--min-sec` (Openverse solo ofrece cubetas gruesas en `length=shortest|short|medium|long`, donde `shortest` puede llegar a ~30 s).

### Comandos de uso diario
```bash
# 1. Previsualizar candidatos sin descargar
python3 "<SKILL_DIR>/scripts/openverse_fetch.py" \
  --query "deep cinematic whoosh" --role whoosh --max-sec 4 --limit 8 --search-only

# 2. Descargar y catalogar en formato nativo de Real SFX (actualiza catalog.csv + CREDITS.md)
python3 "<SKILL_DIR>/scripts/openverse_fetch.py" \
  --query "soft wooden click" --role click --max-sec 2 --limit 5 --out ~/Sounds/openverse-sfx

# 3. Re-indexar en Real SFX para que los reconozca de inmediato
python3 "<REAL_SFX>/scripts/build_index.py"
```

---

## Fase 2: Filtrado y Recorte con los Oídos de `earshot`

Los títulos en bancos gratuitos mienten con frecuencia o traen varias tomas con silencios largos. **Antes de aprobar candidatos nuevos**, escúchalos con `earshot` (vía MCP o CLI):

```bash
# 1. Rankear candidatos descargados por descripción acústica (describe el SONIDO físico, NO su uso)
earshot rank "a fast crisp air whoosh transition" ~/Sounds/openverse-sfx/whoosh/ --top 5

# 2. Encontrar el golpe más limpio dentro de una grabación larga (descarta 'head cut' / 'tail cut')
earshot find ~/Sounds/openverse-sfx/typing/keyboard_1234.mp3 "a single mechanical key press" --top 6

# 3. Confirmar exactamente qué suena en el recorte
earshot describe ~/Sounds/openverse-sfx/typing/keyboard_1234.mp3 --start 1.12 --end 1.38

# 4. Verificar que suena a grabación real y NO a síntesis barata (meta: "real or pro-produced")
earshot realness ~/Sounds/openverse-sfx/whoosh/
```

### Respaldo cuando no existe grabación en Openverse ni en tu librería
`earshot` genera audio 100% libre de regalías y comercial en CPU:
- **Catálogo de 922 diseños** (309 aprendidos de grabaciones de dominio público):
  ```bash
  earshot make "a heavy wooden drawer closing" -o drawer.wav
  earshot make --set film -o ./film-kit --format wav
  ```
- **Construir sonidos compuestos desde partes grabadas** (cuando `make` reporta `earshot makes no X`):
  ```bash
  earshot build "a stampede of horses" -o stampede.wav \
    --part "hundreds of hoofbeats, for 6 s, getting louder" \
    --part "a low rumble under everything, soft"
  ```
- **Honestidad obligatoria:** reporta siempre el origen de cada archivo (**Openverse + licencia**, **uisfx CC0** o **`earshot make`/`build`**).

---

## Fase 3: Detección de Momentos, Colocación y Mezcla con Real SFX

Trabaja siempre en carpetas locales del proyecto (`work/`, `result/`) **sin modificar** la carpeta de la skill ni sobrescribir el video original.

### 3.1 Ver el video y analizar qué audio ya contiene
```bash
python3 "<REAL_SFX>/scripts/setup.py" check
python3 "<REAL_SFX>/scripts/look.py" video.mp4 --out work/look
```
Inspecciona visualmente las imágenes generadas en `work/look`:
- **Con voz (voiceover):** agrega `--voice-safe` en `mix.py` (jerarquía: Voz > SFX > Música; SFX 6–10 dB bajo la voz).
- **Con música:** ejecuta `beats.py video.mp4 --out work/beats.json --plot work/beats.png`, valida que el grid caiga sobre los kicks (`<125 Hz`) y usa `--duck --snap-beats`.
- **Con síntesis horneada (`BAKED:`):** `from_cues.py` la detecta y resta automáticamente (`unbake`) para **no duplicar** efectos.
- **100% SFX (sin música ni voz):** aplica `texture.py` (micro-gestos en huecos) y `bed.py` (ambiente sutil continuo ~`-54 dBFS` para evitar silencio digital muerto).

### 3.2 Extraer momentos exactos (en orden de precisión)
1. **Proyecto con `docs/cues.json` o script sintetizador (`audio.cjs`):**
   ```bash
   python3 "<REAL_SFX>/scripts/from_cues.py" ./mi-proyecto --video render.mp4 --out work/cues.json
   ```
   *(Usa `--ui library` si el usuario exige 0% síntesis incluso en UI; `--ui auto` habilita los 78 sonidos `uisfx` solo en momentos UI.)*
2. **Proyecto HyperFrames con `data-start`:**
   ```bash
   python3 "<REAL_SFX>/scripts/from_hyperframes.py" ./mi-proyecto --out work/moments.json
   ```
3. **Grabación de pantalla (screencast):** usa `ui_events.py` → ver [references/real-sfx-guide.md](./references/real-sfx-guide.md).
4. **Solo video (sin cues):**
   ```bash
   python3 "<REAL_SFX>/scripts/find_moments.py" video.mp4 --out work/moments --fine
   python3 "<REAL_SFX>/scripts/suggest_cues.py" work/moments/moments.json --out work/cues.json
   ```
   *(En animaciones suaves/pasteles revisa ventanas cercanas con `look.py video.mp4 --at T --span 2.4 --step 0.1` y afina los tiempos exactos.)*

### 3.3 Planificar, mezclar y congelar selecciones
```bash
# 1. Plan en seco (revisa qué archivo cae en cada frame y su peak_after_db)
python3 "<REAL_SFX>/scripts/mix.py" work/cues.json --out result/video_sfx.mp4 --plan

# 2. Mezcla completa (genera result/video_sfx.mp4 + result/video_sfx_sfx_track.wav)
python3 "<REAL_SFX>/scripts/mix.py" work/cues.json --out result/video_sfx.mp4 --voice-safe --duck

# 3. Congelar archivos elegidos antes de ajustar volúmenes en rondas posteriores
python3 "<REAL_SFX>/scripts/sheet.py" freeze work/cues.json result/video_sfx_resolved_cues.json
```

---

## Fase 4: Auditoría Sonora, Niveles y Entrega (Doble Verificación)

**Regla de oro:** Nunca digas "suena bien" sin mediciones. Audita SIEMPRE el **MP4 exportado final** (nunca solo el WAV intermedio, porque AAC puede introducir sobrepicos):

### 4.1 Crítica y ajuste de niveles en Real SFX
```bash
python3 "<REAL_SFX>/scripts/critique.py" result/video_sfx_resolved_cues.json result/video_sfx_sfx_track.wav --listen-out result/check_5_moments.wav
python3 "<REAL_SFX>/scripts/levels.py" result/video_sfx_resolved_cues.json result/video_sfx_sfx_track.wav --json work/edits.json
python3 "<REAL_SFX>/scripts/sheet.py" apply work/cues.json work/edits.json
```

### 4.2 Auditoría con los oídos de `earshot` + Medición EBU R128
```bash
# 1. Transcripción segundo a segundo + sync contra cortes visuales
earshot timeline result/video_sfx.mp4 --cues work/cues.json

# 2. Hoja visual anotada (frames + espectrograma + loudness + marcadores verde/ámbar/rojo)
#    OBLIGATORIO: abre work/earshot_sheet.png con tu lector de imágenes para inspeccionar visualmente
earshot sheet result/video_sfx.mp4 -o work/earshot_sheet.png --cues work/cues.json

# 3. Scorecard contra 7 películas profesionales de lanzamiento (veredicto + fixes con timecode)
earshot critique result/video_sfx.mp4

# 4. Loudness en estéreo y compatibilidad MONO (teléfonos)
earshot measure result/video_sfx.mp4
ffmpeg -nostats -i result/video_sfx.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -12
ffmpeg -nostats -i result/video_sfx.mp4 -ac 1 -af ebur128=peak=true -f null - 2>&1 | tail -12
```

### Estándares de calidad y entregables obligatorios
- **Loudness objetivo:** ~`-14` a `-16 LUFS` integrados (web/redes) y **True Peak ≤ `-1.0 dBTP`** (ideal `-1.5` a `-4.0 dBFS` para margen post-AAC).
- **Mono-check obligatorio:** ningún SFX puede desaparecer por cancelación de fase al sumar a mono.
- **Buen gusto sonoro:** gancho en los primeros `2 s`, sin huecos muertos `> 4–5 s`, máximo `3` capas por momento hero (`hit + pop + aire`), variar tomas dentro de una categoría y alinear cada efecto por su `arrival` o `peak` (nunca por silencio inicial).
- **Entrega final al usuario:**
  1. Video final: `result/<nombre>_sfx.mp4`
  2. Pista SFX aislada (para Premiere / DaVinci / After Effects): `result/<nombre>_sfx_track.wav`
  3. Métricas medidas (LUFS, True Peak, puntaje de crítica, desglose de fuentes: Openverse / librería / uisfx / earshot).
  4. `CREDITS.md` con atribuciones y licencias exactas.
  5. **Los 5 timestamps más riesgosos** para revisión humana rápida con audífonos (y `result/check_5_moments.wav` o `listen_page.py serve`).
