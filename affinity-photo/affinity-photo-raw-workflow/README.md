# `affinity-photo-raw-workflow`

Revelado RAW sistemático en **16 bits** directamente en **Affinity by Canva** vía MCP (`execute_script`): aplica el flujo de 7 pasos de Jeff Schewe (`DevelopNode` calibración y corrección de lente/AC → balance de blancos → exposición y tono → conversión a `RasterFormat.RGBA16` → reducción de ruido CoreML en Apple Silicon → AI upscale → capas de ajuste no destructivas y exportación `.af` + JPEG).

* **Formatos RAW soportados:** `.CR2`, `.CR3`, `.NEF`, `.ARW`, `.RAF`, `.DNG`.

## 🚀 Instalación

```bash
./install.sh --skill affinity-photo-raw-workflow
```

Consulta la secuencia completa paso a paso en [`SKILL.md`](./SKILL.md).
