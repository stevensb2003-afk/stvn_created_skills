# Guía Técnica: earshot (`Leonxlnx/earshot`) — Oídos y Banco de Audio en CPU

**earshot** ([github.com/Leonxlnx/earshot](https://github.com/Leonxlnx/earshot), +6,600 estrellas en GitHub, licencia MIT) nació para resolver el mayor punto ciego de los agentes de IA: **darle oídos locales en CPU** sin GPU ni nube, además de ofrecer un catálogo de **922 diseños sonoros** (309 aprendidos de grabaciones de dominio público) y un constructor por recetas (`earshot build`).

---

## 1. Instalación Exacta (¡Atención al Paquete de PyPI!)

> [!CAUTION]
> **NO ejecutes `pip install earshot`.** En PyPI el nombre `earshot` pertenece a un proyecto distinto. Instala SIEMPRE desde el repositorio de GitHub `Leonxlnx/earshot`.

### Prerrequisitos
- **Python 3.10+** (solo CPU, no requiere GPU).
- **FFmpeg** en `PATH` (necesario para escribir `ogg/mp3/m4a/webm` y leer el audio de archivos `.mp4`; `wav` y `flac` funcionan incluso sin FFmpeg).

### Extras disponibles
| Extra | Qué instala | Para qué sirve |
|---|---|---|
| *(base)* | `numpy`, `scipy`, `soundfile`, `soxr`, `numba` (~350 MB) | `make`, `make --set`, `sounds`, `recipe`, `sfx`, `kit`, `pack` (sin descargar modelos). |
| `listen` | `torch`, `transformers`, `librosa` + 2 modelos (~1.1 GB descarga / ~2.2 GB disco) | **Los oídos del agente:** `describe`, `match`, `rank`, `find`, `compare`, `ab`, `realness`, `timeline`, `sheet`, `critique`, `profile`, `make --listen`, y el ajuste automático de `build`. |
| `mcp` | MCP SDK | Servidor MCP (`earshot mcp`) con **20 herramientas** y modelos residentes en RAM. |
| `images` | `matplotlib`, `pillow` | `sheet`, `gallery`, gráficos de espectrograma/sync y extracción de cuadros. |
| `measure` | `librosa` | `measure` y `find` sin descargar modelos neuronales. |
| `llm` | `requests` | Crítica opcional con Gemini (`earshot llm --yes-upload`, usa tu propia `GEMINI_API_KEY`). |
| `all` | Todos los anteriores | Instalación completa. |

### Instalación recomendada con `uv` (macOS / Linux / Windows)
`uv` descarga automáticamente Python 3.12 y la compilación CPU de PyTorch (evitando gigabytes de CUDA y conflictos con el Python 3.9 del sistema en macOS):
```bash
uv tool install --python 3.12 "earshot[listen,mcp,images] @ git+https://github.com/Leonxlnx/earshot"
earshot doctor --fetch   # Descarga los modelos fijados una sola vez en ~/.cache/earshot/hf
earshot doctor --load    # Verifica que ambos modelos carguen correctamente en CPU
```
Para actualizar más adelante: `uv tool upgrade earshot`.

### Instalación alternativa con `venv` + `pip`
```bash
python3 -m venv ~/.local/share/earshot-venv
~/.local/share/earshot-venv/bin/pip install torch --index-url https://download.pytorch.org/whl/cpu
~/.local/share/earshot-venv/bin/pip install "earshot[listen,mcp,images] @ git+https://github.com/Leonxlnx/earshot"
~/.local/share/earshot-venv/bin/earshot doctor --fetch
```

### Modelos locales que descargan los oídos (100% offline tras el fetch)
- **CLAP** (`laion/larger_clap_general`, Apache-2.0): embeddings texto-audio (`50 Hz – 14 kHz`).
- **AudioSet AST** (`MIT/ast-finetuned-audioset-10-10-0.4593`, BSD-3-Clause): etiquetador de eventos acústicos (`hasta 8 kHz`).
- Una vez en caché (`~/.cache/earshot/hf` o `$EARSHOT_HOME`), nunca vuelve a tocar internet. Puedes forzar modo offline estricto con `EARSHOT_OFFLINE=1`.

---

## 2. Configurar earshot como MCP en Cualquier Agente (Muy Recomendado)

Cada ejecución del CLI `earshot` para comandos de escucha inicia un proceso nuevo y tarda **20–40 s** cargando los modelos. Como **servidor MCP**, los modelos se cargan una sola vez y las siguientes consultas responden en pocos segundos.

Puedes configurarlo automáticamente con:
```bash
python3 "<SKILL_DIR>/scripts/install_audio_stack.py" --earshot --configure-mcp auto
```

O manualmente según tu cliente (sustituye `/RUTA/A/earshot` por la salida de `which earshot` o `~/.local/bin/earshot`):

### Antigravity (`~/.gemini/config/mcp_config.json`)
```json
{
  "mcpServers": {
    "earshot": {
      "command": "/RUTA/A/earshot",
      "args": ["mcp"],
      "env": {
        "EARSHOT_THREADS": "3"
      }
    }
  }
}
```

### Claude Code (CLI o `~/.claude.json`)
```bash
claude mcp add earshot --scope user -e EARSHOT_THREADS=3 -- "$(which earshot)" mcp
```

### OpenAI Codex CLI (`~/.codex/config.toml`)
```toml
[mcp_servers.earshot]
command = "/RUTA/A/earshot"
args = ["mcp"]
env = { EARSHOT_THREADS = "3" }
```

### Cursor / Windsurf / Genérico (`~/.cursor/mcp.json` o `.mcp.json`)
Usa el mismo bloque JSON `mcpServers` de Antigravity.

*(Si instalaste en `venv`, usa `"command": ".../earshot-venv/bin/python"` y `"args": ["-m", "earshot", "mcp"]`. Agrega `"--warm"` en `args` si quieres que precargue los modelos al arrancar. Pasa siempre rutas absolutas a las herramientas MCP.)*

### Las 20 herramientas MCP que expone `earshot`
- **Escucha y auditoría (requieren `listen`):** `describe`, `match`, `rank`, `find`, `compare`, `ab`, `realness`, `timeline`, `sheet`, `critique`, `llm_critique`.
- **Medición y diagnóstico (sin modelos):** `measure`, `doctor`.
- **Creación y kits (sin modelos salvo `build` con oídos):** `make`, `make_set`, `sounds`, `build`, `sfx_list`, `sfx_render`, `kit_render`.

---

## 3. Cómo Usar los Oídos de earshot en Edición de Video

### Loop 1 — Elegir, recortar y validar candidatos de Openverse / librería
```bash
# 1. Ordenar varios candidatos descargados por similitud acústica
earshot rank "a crisp fast air whoosh" ~/Sounds/openverse-sfx/whoosh/ --top 5

# 2. Encontrar el golpe exacto dentro de un archivo largo o con múltiples tomas
earshot find ~/Sounds/openverse-sfx/click/mouse_pack.mp3 "a single mechanical mouse click" --top 4
# Nota: descarta cualquier recorte marcado como 'head cut' o 'tail cut' (corta dentro del sonido)

# 3. Describir exactamente qué suena en el segmento elegido
earshot describe ~/Sounds/openverse-sfx/click/mouse_pack.mp3 --start 3.94 --end 4.19

# 4. Verificar que suene a grabación real (no a síntesis barata) sobre el recorte exacto
earshot realness ~/Sounds/openverse-sfx/click/mouse_pack.mp3 --start 3.94 --end 4.19

# 5. Comparar dos candidatos cara a cara o probar contra confusiones comunes
earshot ab a.mp3 b.mp3 --query "a deep woody thump"
earshot match a.mp3 "a soft cork pop" --alts "a balloon burst" "a gunshot"
```

### Loop 2 — Auditar el video completo ya mezclado
```bash
# 1. Transcripción temporal: eventos, niveles, etiquetas, secciones, beat grid y sync vs cortes
earshot timeline result/video_sfx.mp4 --cues work/cues.json

# 2. Hoja visual anotada (frames + espectrograma + loudness + marcadores de sync)
#    Verde = en el frame | Ámbar = <=100 ms | Rojo = sin sonido. Ábrela con read_file.
earshot sheet result/video_sfx.mp4 -o work/earshot_sheet.png --cues work/cues.json
# Zoom a una sección específica:
earshot sheet result/video_sfx.mp4 -o work/zoom.png --from 10 --to 25

# 3. Scorecard contra 7 películas profesionales de lanzamiento (veredicto + fixes con timestamp)
earshot critique result/video_sfx.mp4

# 4. Medición pura de ingeniería (sin modelos, instantánea): LUFS, True Peak, LRA, espectro, tempo, tonalidad
earshot measure result/video_sfx.mp4 --music
```

### Loop 3 — Comparar A/B antes y después de una corrección de mezcla
```bash
earshot ab result/v1_sfx.mp4 result/v2_sfx.mp4 --query "clean balanced launch video soundtrack"
```

---

## 4. Cómo Redactar Consultas e Interpretar las Métricas

### Escribir buenas consultas (¡clave!)
- **Describe el sonido físico (fuente + material + acción + carácter), NO su función en el video.**
  - Malo: `"a sound for the pricing card logo"`
  - Bueno: `"a soft low wooden thump in a small dry room"`
- Usa **inglés** para todas las consultas (`earshot` solo entiende inglés y una tabla básica de alemán).
- Pasa `--alts` con confusiones realistas (ej. `"a clicky blue switch"` vs `"a typewriter key"`).

### Leer métricas sin alucinar
| Métrica | Cómo interpretarla |
|---|---|
| `z` (CLAP calibrado) | `strong` / `plausible` / `weak` / `no match`. Un `z >= +3.0` suele ser una coincidencia fuerte; nunca reportes similitud coseno cruda como si fuera confianza. |
| `p_real` / veredicto `realness` | Evidencia de grabación real vs código sintético. Los umbrales cambian entre clips `<= 6 s` (`0.17 / 0.77`) y archivos largos (`0.40 / 0.77`): compara el **veredicto**, no el número bruto entre duraciones distintas. |
| `offset_ms` y `chance` | `sonido - imagen` (negativo = sonido adelantado). Solo confía en el sync si supera claramente el `chance` aleatorio. |
| `measure` (LUFS / dBTP / `bandwidth_hz`) | Como CLAP solo oye hasta 14 kHz y AST hasta 8 kHz, **usa siempre `measure` para revisar aire/agudos y problemas de filtro pasa-bajos**. |

---

## 5. Cuando Falta un Sonido: `make`, `build`, `recipes` y `kit`

Todo lo que renderiza `earshot` es libre para uso comercial sin atribución obligatoria:

```bash
# Un sonido rápido desde el catálogo de 922 diseños (sin cargar modelos)
earshot make "three variations of a footstep on gravel" -o step.wav

# Kit completo para video motion-design (17 roles nivelados entre sí + manifest.json)
earshot make --set film -o ./film-sfx --format wav

# Kit de película de lanzamiento con presets profesionales (calm | crisp | minimal | launch)
earshot kit init --preset launch -o audio/kit.json
earshot kit render audio/kit.json --out audio/kit
earshot kit check audio/kit.json --out audio/kit

# Construir un sonido que no existe en el catálogo combinando partes reales + afinado por oído
earshot build "heavy iron gate opening in rain" -o gate.wav \
  --part "a heavy rusty metallic creak, slow" \
  --part "steady rain on concrete, soft, under everything"
```

### Cómo colocar un archivo de `earshot` en el frame exacto
`earshot` reporta `peak at X.XX s` (y `peak_s` en `--json`). Para que el impacto caiga en el segundo `t` del video, inicia el clip en `t - peak_s` (por ejemplo, si un whoosh tiene `peak at 0.30 s` y el corte es en `12.00 s`, colócalo en `11.70 s`).

---

## 6. Límites Honestos (Reportar Siempre al Usuario)
- **No mide gusto ni emoción:** `earshot` mide física, coincidencia acústica, realismo y sincronía; el criterio estético final siempre es del humano.
- **No transcribe voz ni letras:** detecta presencia de habla, pero no entiende palabras ni idioma.
- **Mezclas muy densas difuminan etiquetas:** describe pistas/stems o recortes aislados cuando necesites precisión.
- **No audita licencias:** las licencias se verifican siempre en Openverse (`CREDITS.md`) y en el origen de cada librería.
