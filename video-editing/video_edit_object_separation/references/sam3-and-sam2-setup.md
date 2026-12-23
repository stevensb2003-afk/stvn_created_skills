# SAM 3 & SAM 2.1 — Instalación, Hardware, Apple Silicon MPS y Acceso Hugging Face

Guía técnica de referencia para `video_edit_object_separation`.

---

## 1. Comparativa de Motores (Cuándo Usar Cada Uno)

| Motor | Selección | Pesos (Disco / RAM) | Requiere Cuenta HF | Cuándo Elegirlo |
| :--- | :--- | :--- | :---: | :--- |
| **`hyperframes remove-background`** | Automático (persona principal) | Integrado en CLI | No | **Default para talking-head 1 persona** cuando necesitas sujeto con alfa + `clean-plate.webm` rápido. |
| **Meta SAM 3 (`facebook/sam3`)** | **Texto abierto** (`--text "person"`, `"coffee cup"`, `"hands"`) + puntos/cajas + multi-objeto | `~1.7–3.5 GB` (`bfloat16` / `fp32`) | **Sí** (repo gated) | **Ideal para agentes IA y escenas multi-objeto:** no necesitas adivinar coordenadas `[x, y]`, rastrea varios objetos simultáneos y entiende conceptos por nombre. |
| **Meta SAM 2.1 (`facebook/sam2.1-hiera-*`)** | Puntos de clic `[x, y]` (`label 1` = sujeto, `0` = excluir) | `156 MB` (`tiny`) / `323 MB` (`base-plus`) / `898 MB` (`large`) | **No** (100% abierto) | **Fallback offline sin login:** ultra liviano, rápido en Apple Silicon (`mps`) y CUDA, excelente para 1 objeto/mano/producto. |

---

## 2. Entorno Recomendado: Un Único Venv Reutilizable con `uv` (Python 3.12)

Nunca instales `torch` o `transformers` en el Python global del sistema operativo. Crea **un único entorno virtual aislado reutilizable** (`~/.local/venvs/video-vision`) con `uv`:

### macOS (Apple Silicon M1–M5 — PyTorch MPS) & Linux
```bash
mkdir -p "$HOME/.local/venvs"
uv venv --python 3.12 "$HOME/.local/venvs/video-vision"
uv pip install --python "$HOME/.local/venvs/video-vision/bin/python" --upgrade \
  torch torchvision transformers accelerate huggingface_hub opencv-python-headless pillow numpy safetensors einops
```

### Windows (NVIDIA CUDA)
```powershell
mkdir "$env:USERPROFILE\.local\venvs" -Force
uv venv --python 3.12 "$env:USERPROFILE\.local\venvs\video-vision"
uv pip install --python "$env:USERPROFILE\.local\venvs\video-vision\Scripts\python.exe" --index-url https://download.pytorch.org/whl/cu124 torch torchvision
uv pip install --python "$env:USERPROFILE\.local\venvs\video-vision\Scripts\python.exe" transformers accelerate huggingface_hub opencv-python-headless pillow numpy safetensors einops
```

---

## 3. Habilitar Meta SAM 3 (Acceso Gated en Hugging Face — 1 Sola Vez)

Los checkpoints oficiales de Meta (`facebook/sam3`) son repositorios *gated* (requieren aceptar la licencia de Meta en Hugging Face):

1. Abre `https://huggingface.co/facebook/sam3` con tu cuenta de Hugging Face y haz clic en **Agree and access repository** (suele aprobarse al instante o en pocos minutos).
2. Genera un token de lectura (*Read*) en `https://huggingface.co/settings/tokens`.
3. Inicia sesión una sola vez usando el entorno `video-vision`:
   ```bash
   ~/.local/venvs/video-vision/bin/hf auth login
   # (O exporta temporalmente: export HF_TOKEN="hf_...")
   ```
4. Verifica que todo quedó activo con el doctor de la skill:
   ```bash
   ~/.local/venvs/video-vision/bin/python "<SKILL_DIR>/scripts/separate_video.py" --doctor
   ```

---

## 4. Selección Automática de Dispositivo y Modelo

| Hardware Detectado | Dispositivo PyTorch | Modelo SAM 2.1 Default | Modelo SAM 3 Default |
| :--- | :---: | :--- | :--- |
| NVIDIA CUDA `>= 12 GB VRAM` | `cuda` | `facebook/sam2.1-hiera-large` (`898 MB`) | `facebook/sam3` (`bfloat16`) |
| Apple Silicon (`M1–M5`) `>= 16 GB RAM` | `mps` | `facebook/sam2.1-hiera-base-plus` (`323 MB`) | `facebook/sam3` (`bfloat16` / `fp32`) |
| NVIDIA `< 12 GB` / Apple Silicon `8 GB` | `cuda` / `mps` | `facebook/sam2.1-hiera-base-plus` (`323 MB`) | `facebook/sam3` (chunks cortos `<= 30f`) |
| Solo CPU | `cpu` | `facebook/sam2.1-hiera-tiny` (`156 MB`) | No recomendado en CPU (usar SAM 2.1 tiny) |

---

## 5. Trampas Comunes y Soluciones

- **Video con Framerate Variable (VFR — típico de iPhone):** causa desincronización de máscaras. Normaliza primero a CFR:
  ```bash
  ffmpeg -y -i input.mp4 -fps_mode cfr -r 30 -c:v libx264 -crf 16 -c:a copy input_cfr.mp4
  ```
- **Error `401 / 403 GatedRepoError` en SAM 3:** falta aceptar la licencia en `https://huggingface.co/facebook/sam3` o correr `hf auth login`. Mientras se aprueba, ejecuta `--engine sam2` (funciona 100% sin login).
- **Cabello suelto o desenfoque fuerte de movimiento:** SAM 2/3 genera máscaras de borde nítido; añade `feather` (`--feather 5`) o combina con `hyperframes remove-background` para retratos talking-head con cabello complejo.
- **Memoria en clips largos (`> 10 s`):** `separate_video.py` procesa SAM 2.1 en bloques de `60` frames (propagando la última máscara como semilla del bloque siguiente) para mantener el uso de RAM acotado en 24 GB UMA.
