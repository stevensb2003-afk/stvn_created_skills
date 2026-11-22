# 📸 Edición Fotográfica, Color e Iluminación en Affinity (`affinity-photo/`)

Suite especializada de **14 skills** integradas con **Affinity by Canva 3.3.x vía MCP** (`execute_script` + `render_spread`) para revelar archivos RAW en 16-bit, realizar retoque no destructivo, analizar histogramas y calidad de luz, construir iluminación cinematográfica/chiaroscuro, emular película analógica, armonizar paletas de color y hacer crítica o descarte técnico/estético de fotografías.

---

## ⚙️ Prerrequisitos

* **Affinity by Canva (v3.3.x+)** abierto con el servidor MCP habilitado (`Settings > Model Context Protocol > Enable Affinity MCP`, corriendo en `http://localhost:6767/sse`).
* Plugin **Affinity** activo en Google Antigravity para exponer `execute_script`, `render_spread`, `read_sdk_documentation_topic` y `search_sdk_hints`.
* Algunas skills incluyen scripts CLI opcionales en Python / RawTherapee / MobileCLIP2 cuando Affinity está cerrado (`affinity-color-batch-grader`, `affinity-photo-aesthetic-screener`).

## 📦 Instalación de esta Categoría

```bash
# Instalar las 14 skills de fotografía en Affinity:
./install.sh --type affinity-photo

# O en Windows (PowerShell):
.\install.ps1 -Category affinity-photo
```

---

## 🗂️ Catálogo de Skills (14 Skills)

### Flujos Maestros, RAW & Retoque (3)

| Carpeta / Skill | Enfoque Principal | Archivos Extra |
| :--- | :--- | :--- |
| [`affinity-photo-mastery`](./affinity-photo-mastery/) | Sistema completo de fotografía y post-procesado en Affinity MCP: exposición, composición, iluminación, 6 flujos por género, recetas de color, equipo y portafolio. | `SKILL.md`, `README.md` |
| [`affinity-photo-raw-workflow`](./affinity-photo-raw-workflow/) | Revelado sistemático RAW en **16-bit** (`DevelopNode` -> `RGBA16` -> Live Adjustments), calibración de lente/AC, balance de blancos, CoreML denoise, AI upscale y exportación `.af` + JPEG. | `SKILL.md` |
| [`affinity-photo-retouching-workflow`](./affinity-photo-retouching-workflow/) | Stack no destructivo para retrato, belleza, producto y comercial: Separación de Frecuencias (`Bilateral` + `High-Pass`), Dodge & Burn (`Overlay` 50% gris), refinamiento tonal y enfoque de salida. | `SKILL.md` |

### Crítica, Composición & Selección / Culling (2)

| Carpeta / Skill | Enfoque Principal | Archivos Extra |
| :--- | :--- | :--- |
| [`affinity-photo-aesthetic-screener`](./affinity-photo-aesthetic-screener/) | Cribado técnico/estético y deduplicación de ráfagas dentro de Affinity MCP (nitidez Sobel, clipping, rango dinámico, OKLCH, similitud coseno) + pipeline Python `MobileCLIP2-S0` para lotes de 50–1000+ fotos. | `SKILL.md`, `scripts/screen.py`, `scripts/setup_deps.sh`, `requirements.txt`, `config.example.toml` |
| [`affinity-photo-composition-critic`](./affinity-photo-composition-critic/) | Crítica compositiva y estética (Arnheim, Gestalt, Hambidge, AVA/NIMA): centroide de peso visual, guías de Tercios / Proporción Áurea, bordes, armonía de color y comparación de recortes. | `SKILL.md`, 4 `references/`, `CHANGELOG.md` |

### Iluminación & Exposición (4)

| Carpeta / Skill | Enfoque Principal | Archivos Extra |
| :--- | :--- | :--- |
| [`affinity-light-exposure-histogram`](./affinity-light-exposure-histogram/) | Análisis real de histogramas RGB y Luminancia desde buffers de 8/16-bit, detección de clipping por canal, evaluación ETTR y recuperación automática en `DevelopNode` o capas de ajuste. | `SKILL.md` |
| [`affinity-light-quality-review`](./affinity-light-quality-review/) | Auditoría de dirección, dureza/suavidad, temperatura Kelvin, iluminación mixta y rango dinámico con remediación nativa (`doc.mixedLightCorrection`, suavizado o escultura de luz plana). | `SKILL.md` |
| [`affinity-light-cinematic`](./affinity-light-cinematic/) | Ratios y claves cinematográficas, separación cromática volumétrica en 3 geles (`Amber Key + Blue Fill + Violet Rim`), looks HDR/Night Mode y autenticidad en tonos de piel. | `SKILL.md`, 2 `references/` |
| [`affinity-light-chiaroscuro`](./affinity-light-chiaroscuro/) | Construcción de chiaroscuro de alto contraste, tenebrismo, Rembrandt 8:1, Caravaggio 16:1+ y Film Noir mediante aislamiento de sujeto por IA, aplastado de fondo y medición de ratio. | `SKILL.md` |

### Color Grading, Emulación de Película & Ciencia del Color (5)

| Carpeta / Skill | Enfoque Principal | Archivos Extra |
| :--- | :--- | :--- |
| [`affinity-color-grading`](./affinity-color-grading/) | Gradación no destructiva por look, mood o marca: Balance de Blancos, Curvas, HSL 6 canales, Ruedas 3-way (`Colour Balance`), Split Toning, Selective Colour y Vibrance. | `SKILL.md` |
| [`affinity-color-film-emulation`](./affinity-color-film-emulation/) | Emulación de stocks analógicos (`Kodak Vision3 500T/250D`, `Fujifilm Eterna 500`, `Ektachrome 100`, `Ilford Delta 3200`, `CineStill 800T`) y looks (`Teal & Orange`, `Bleach Bypass`, `Kodak Gold`). | `SKILL.md` |
| [`affinity-color-batch-grader`](./affinity-color-batch-grader/) | Color grading por lotes sobre RAW/JPG/HEIC/`.af` vía Affinity MCP (`scripts/affinity_grade.js`) produciendo masters `.af` + JPEG 5K, con motor fallback CLI `RawTherapee` (`scripts/grade.py`). | `SKILL.md`, `scripts/`, `requirements.txt`, `config.example.toml` |
| [`affinity-color-palette-harmony`](./affinity-color-palette-harmony/) | Armonía cromática y matching multi-foto en Affinity MCP: optimización *Earth-Mover Distance* (Wasserstein), alternancia cálido/frío, espacios perceptuales `LAB`/`OKLCH` y secuenciación por tono. | `SKILL.md`, 6 `references/`, `CHANGELOG.md` |
| [`affinity-color-science`](./affinity-color-science/) | Base enciclopédica de ciencia del color (`OKLCH`, `OKLAB`, `CIELAB`, `P3`, `CMYK`), muestreo real de píxeles en Affinity, regla 60-30-10, prevención de Color Collapse (`PBRNeutral`/`Filmic`) y `APCA`/`WCAG`. | `SKILL.md`, `README.md`, 180+ `references/`, `evals/`, `scripts/stats.sh` |
