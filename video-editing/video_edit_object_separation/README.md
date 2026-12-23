# `video_edit_object_separation` (Meta SAM 3 + SAM 2.1 Local)

Separa y rastrea personas, manos, productos o múltiples objetos **fotograma por fotograma de forma 100% local** en macOS (Apple Silicon MPS), NVIDIA CUDA o CPU usando **Meta SAM 3** (prompts de texto abierto + multi-objeto) y **Meta SAM 2.1** (puntos de clic offline sin cuenta).

## Contenido
- **`SKILL.md`:** Flujo dual SAM 3 / SAM 2.1, tabla de decisión vs HyperFrames, QA visual y anti-patrones.
- **`scripts/separate_video.py`:** CLI ejecutable (`--doctor`, `--preview`, `--engine auto|sam3|sam2`, `--text`, `--points`/`--labels`, salida de máscaras PNG + MP4 highlight + greenscreen).
- **`references/sam3-and-sam2-setup.md`:** Instalación limpia con `uv` + Python 3.12 (`~/.local/venvs/video-vision`), hardware y habilitación de `facebook/sam3` en Hugging Face.

## Uso Rápido
```bash
# 1. Diagnóstico del entorno
~/.local/venvs/video-vision/bin/python scripts/separate_video.py --doctor

# 2. Separación por texto abierto (SAM 3 — requiere login HF)
~/.local/venvs/video-vision/bin/python scripts/separate_video.py \
  --video clip.mp4 --engine sam3 --text "person" --render-mode both --out work/sep

# 3. Separación offline por puntos (SAM 2.1 — sin login)
~/.local/venvs/video-vision/bin/python scripts/separate_video.py \
  --video clip.mp4 --start 0 --preview --out work/sep
~/.local/venvs/video-vision/bin/python scripts/separate_video.py \
  --video clip.mp4 --engine sam2 --points "480,320;120,80" --labels "1,0" --render-mode both --out work/sep
```
