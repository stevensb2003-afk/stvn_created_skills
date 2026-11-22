# `affinity-photo-composition-critic`

Crítica compositiva y estética en **Affinity by Canva** vía MCP (`execute_script` + `render_spread`), fundamentada en teoría visual clásica (Arnheim, Gestalt, Simetría Dinámica de Hambidge, Albers/Itten) e investigación de estética computacional (AVA, NIMA, LAION-Aesthetics, VisualQuality-R1).

* **Capacidades:** cálculo de centroide de peso visual, superposición de guías de Tercios y Proporción Áurea, auditoría de distracciones en bordes, detección de armonía cromática y comparación de recortes (*crop*).

## 📂 Contenido

| Elemento | Descripción |
| :--- | :--- |
| [`SKILL.md`](./SKILL.md) | Rúbrica de crítica compositiva y comandos SDK en Affinity. |
| [`references/`](./references/) | **4 guías de referencia:** `composition-theory.md`, `color-theory.md`, `analysis-scripts.md`, `ml-models.md`. |
| [`CHANGELOG.md`](./CHANGELOG.md) | Historial de versiones. |

## 🚀 Instalación

```bash
./install.sh --skill affinity-photo-composition-critic
```
