# `affinity-photo-retouching-workflow`

Flujo sistemático de retoque fotográfico no destructivo en **Affinity by Canva** vía MCP (`execute_script` + `render_spread`) para retrato, belleza, producto y fotografía comercial.

* **Stack no destructivo:** archivo maestro `.af` en capas, **Separación de Frecuencias** (`Bilateral` + `High-Pass`), **Dodge & Burn** paramétrico y con capa `Overlay` 50% gris, refinamiento tonal/color, limpieza de distracciones y enfoque de salida.

## 🚀 Instalación

```bash
./install.sh --skill affinity-photo-retouching-workflow
```

Consulta la arquitectura de capas y scripts SDK en [`SKILL.md`](./SKILL.md).
