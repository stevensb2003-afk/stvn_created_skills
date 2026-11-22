# `affinity-photo-aesthetic-screener` (v2.0.0)

Cribado estético y técnico computacional de fotografías, *culling* y deduplicación de ráfagas.

* **Motor In-App (Affinity MCP):** evaluación rápida sin descargas desde `execute_script` (nitidez Sobel, penalización de clipping, rango dinámico, dispersión OKLCH y similitud coseno de 64 dimensiones entre documentos abiertos o lotes locales).
* **Motor CLI para Lotes Grandes:** pipeline Python con `MobileCLIP2-S0` (`scripts/screen.py`) para carpetas de 50 a 1000+ miniaturas.

## 📂 Contenido

| Elemento | Descripción |
| :--- | :--- |
| [`SKILL.md`](./SKILL.md) | Flujos de cribado en Affinity MCP y por CLI. |
| [`scripts/screen.py`](./scripts/screen.py) | Script CLI Python de scoring estético con MobileCLIP2-S0. |
| [`scripts/setup_deps.sh`](./scripts/setup_deps.sh) | Instalador de dependencias Python (`requirements.txt`). |
| [`config.example.toml`](./config.example.toml) | Plantilla de configuración de umbrales y rutas. |

## 🚀 Instalación

```bash
./install.sh --skill affinity-photo-aesthetic-screener
```
