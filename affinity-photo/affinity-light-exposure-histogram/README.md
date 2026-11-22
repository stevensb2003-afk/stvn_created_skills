# `affinity-light-exposure-histogram`

Evaluación técnica de exposición directamente en **Affinity by Canva** vía MCP (`execute_script`): calcula histogramas reales RGB y de Luminancia desde buffers de 8/16 bits, detecta recorte (*clipping*) por canal en altas luces y sombras, evalúa *ETTR* (*Exposing to the Right*) y ejecuta recuperación automática sobre `DevelopNode` RAW o Live Adjustments.

## 🚀 Instalación

```bash
./install.sh --skill affinity-light-exposure-histogram
```

Consulta las métricas, umbrales y scripts SDK en [`SKILL.md`](./SKILL.md).
