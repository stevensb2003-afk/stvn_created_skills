---
name: video_edit_object_separation
description: >-
  Separa y rastrea personas, productos, manos o múltiples objetos fotograma por fotograma de forma
  100% local usando Meta SAM 3 (prompts de texto abierto + multi-objeto) y Meta SAM 2.1 (puntos de
  clic offline sin login), acelerado por Apple Silicon MPS o NVIDIA CUDA. Genera máscaras PNG por
  fotograma, video de QA resaltado en verde y/o salida chroma greenscreen lista para HyperFrames,
  DaVinci Resolve y After Effects. Actívalo cuando el usuario pida rotoscopia local, recortar un
  objeto o persona de un video, usar SAM 2 / SAM 3, crear máscaras por cuadro o construir capas
  Z-Sandwich. Para talking-head simple de 1 persona en HyperFrames, prefiere primero
  `npx hyperframes remove-background`.
---

# `video_edit_object_separation` — Rotoscopia y Segmentación Local con Meta SAM 3 + SAM 2.1

Separa uno o múltiples sujetos del fondo **fotograma por fotograma en tu propia computadora** (nada se sube a la nube). Soporta dos motores de Meta dentro de un solo CLI reutilizable (`scripts/separate_video.py`):

- **Meta SAM 3 (`facebook/sam3`):** selección por **texto abierto** (`--text "person" "microphone"`) + rastreo simultáneo multi-objeto (ideal para agentes IA; requiere login único en Hugging Face por ser repo *gated*).
- **Meta SAM 2.1 (`facebook/sam2.1-hiera-base-plus` / `large` / `tiny`):** selección por **puntos de clic `[x, y]`**, 100% abierto sin cuenta ni token.

---

## Paso 0 — Diagnóstico del Entorno (`--doctor`)

Usa siempre un entorno virtual aislado con **`uv` + Python 3.12** (`$HOME/.local/venvs/video-vision`) en lugar de instalar PyTorch globalmente. Verifica hardware, MPS/CUDA, `transformers`, auth HF y `ffmpeg`:

```bash
VISION_PY="$HOME/.local/venvs/video-vision/bin/python"
"$VISION_PY" "<SKILL_DIR>/scripts/separate_video.py" --doctor
```

Si falta el entorno virtual o quieres habilitar `facebook/sam3` en Hugging Face, sigue **[`./references/sam3-and-sam2-setup.md`](./references/sam3-and-sam2-setup.md)**.

---

## Jerarquía de Decisión (Qué Motor Usar)

| Escenario | Herramienta Recomendada | Por Qué |
| :--- | :--- | :--- |
| **Talking-head 1 persona para HyperFrames** | `npx hyperframes remove-background --quality best --background-output plate.webm` | Más rápido y genera `subject-cutout.webm` + `clean-plate.webm` directo. |
| **Objetos específicos o múltiples sujetos por nombre** (`"taza"`, `"teléfono"`, `"manos"`) | **`SAM 3`** (`--engine sam3 --text "..."`) | El agente no adivina píxeles `[x, y]`; segmenta y rastrea múltiples IDs en una pasada. |
| **Sin login Hugging Face / 100% offline / máquina liviana** | **`SAM 2.1`** (`--engine sam2 --points ... --labels ...`) | Cero cuenta/token, pesos livianos (`323 MB` en Apple Silicon `mps`, `156 MB` en CPU). |

---

## Flujo Operativo Paso a Paso

### 1. Normalizar a Framerate Constante (si viene de iPhone / VFR)
Si `ffprobe` muestra VFR, convierte primero a CFR para que las máscaras nunca se desfasen:
```bash
ffmpeg -y -i clip.mp4 -fps_mode cfr -r 30 -c:v libx264 -crf 16 -c:a copy clip_cfr.mp4
```

### 2A. Ruta Rápida con Meta SAM 3 (Prompt de Texto — Multi-Objeto)
Prueba primero un tramo corto (`--start 0 --end 30`), inspecciona el resultado y luego procesa todo el clip (`--end -1`):
```bash
"$HOME/.local/venvs/video-vision/bin/python" "<SKILL_DIR>/scripts/separate_video.py" \
  --video clip_cfr.mp4 \
  --engine sam3 \
  --text "person" \
  --start 0 --end 30 \
  --render-mode both \
  --out work/separation
```
*(Para varios objetos a la vez: `--text "person" "coffee cup"` — guarda máscaras combinadas en `masks/subject/` e individuales en `masks/obj_01/`, `masks/obj_02/`, etc.).*

### 2B. Ruta Offline con Meta SAM 2.1 (Puntos de Clic `[x, y]`)
1. Genera primero el frame inicial con grilla de coordenadas y ábrelo con `read_file`:
   ```bash
   "$HOME/.local/venvs/video-vision/bin/python" "<SKILL_DIR>/scripts/separate_video.py" \
     --video clip_cfr.mp4 --start 0 --preview --out work/separation
   ```
2. Elige 1–3 puntos dentro del sujeto (`label=1`) y 1–2 puntos de exclusión (`label=0`) sobre manos/fondo/objetos que no quieras incluir, y ejecuta un tramo de prueba:
   ```bash
   "$HOME/.local/venvs/video-vision/bin/python" "<SKILL_DIR>/scripts/separate_video.py" \
     --video clip_cfr.mp4 \
     --engine sam2 \
     --points "480,320;120,80" \
     --labels "1,0" \
     --start 0 --end 30 \
     --render-mode both \
     --out work/separation
   ```

### 3. QA Visual Obligatorio Antes de Entregar
1. Extrae 3 fotogramas de `work/separation/separated_highlight.mp4` (inicio, mitad y momento de mayor movimiento/oclusión) e inspecciónalos con `read_file`.
2. Si el verde invade el fondo → agrega un punto `label=0` (SAM 2.1) o afina el texto (SAM 3). Si falta parte del sujeto → agrega un punto `label=1`.
3. Entrega las rutas reales de:
   - `work/separation/masks/subject/` (máscara PNG binaria por fotograma)
   - `work/separation/separated_highlight.mp4` (preview con borde verde + audio original)
   - `work/separation/separated_greenscreen.mp4` (listo para chroma key / Z-Sandwich en DaVinci o HyperFrames)
   - `work/separation/separation_manifest.json`

---

## Anti-Patrones y Trampas Conocidas

- **Nunca instalar `torch` / `transformers` en el Python global del sistema:** usa siempre `$HOME/.local/venvs/video-vision` gestionado con `uv`.
- **Nunca correr un clip largo (`> 10 s`) sin validar antes `20–30` frames:** detecta derrames de máscara o VFR en segundos en vez de desperdiciar minutos.
- **No depender de SAM 3 sin verificar auth HF:** si `--doctor` reporta `HF Auth: NOT LOGGED IN`, usa `--engine sam2` o guía al usuario a aceptar `https://huggingface.co/facebook/sam3` y correr `hf auth login`.
- **Cabello suelto fino:** SAM genera bordes duros muy limpios en personas, manos y productos; para cabello muy fino sobre fondo complejo usa `--feather 5` o `npx hyperframes remove-background`.
