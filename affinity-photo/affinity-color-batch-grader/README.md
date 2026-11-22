# `affinity-color-batch-grader` (v2.0.0)

Gradación de color por lotes estilo Lightroom (`basic`, `tone_curve`, `hsl`, `color_grading`, `detail`, `effects`, `raw`) sobre fotografías **RAW, JPG, HEIC o `.af`**.

* **Motor Principal:** Affinity by Canva MCP (`execute_script` vía `scripts/affinity_grade.js`), generando archivos `.af` en capas no destructivas + JPEGs en resolución 5K.
* **Motor Fallback CLI:** RawTherapee CLI (`scripts/grade.py`) para procesar carpetas cuando Affinity está cerrado.

## 📂 Contenido

| Elemento | Descripción |
| :--- | :--- |
| [`SKILL.md`](./SKILL.md) | Esquema de parámetros JSON y flujo de ejecución por lotes en Affinity / CLI. |
| [`scripts/affinity_grade.js`](./scripts/affinity_grade.js) | Script SDK para aplicar gradación no destructiva dentro de Affinity MCP. |
| [`scripts/grade.py`](./scripts/grade.py) | Procesador fallback por línea de comandos usando RawTherapee. |
| [`scripts/setup_deps.sh`](./scripts/setup_deps.sh) | Instalador de dependencias Python opcionales (`requirements.txt`). |
| [`config.example.toml`](./config.example.toml) | Plantilla de configuración para rutas y presets por lotes. |

## 🚀 Instalación

```bash
./install.sh --skill affinity-color-batch-grader
```
