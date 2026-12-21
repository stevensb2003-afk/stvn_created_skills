# `video_edit_forensic_analyzer`

Skill de **Fase 1 (Investigación Forense Multi-Video)** para analizar links de YouTube, Instagram, Facebook o archivos locales **frame por frame**, extraer transcripción/audio (`yt-dlp` + `ffmpeg` + `earshot`), identificar contexto de coding/UI/motion graphics y entregar un **Dossier Forense** revisable antes de compilar una skill nueva con `steven-skill-architect`.

## Uso rápido del extractor

```bash
python3 scripts/forensic_ingest.py \
  --out work/forensic/mi-lote \
  --sample-fps 2 \
  --with-earshot \
  --inputs "https://www.youtube.com/watch?v=..." "https://www.instagram.com/reel/..."
```

Si un link de Instagram o Facebook requiere sesión:
```bash
python3 scripts/forensic_ingest.py --cookies-from-browser chrome --out work/forensic/mi-lote --inputs "URL"
```

## Estructura
- `SKILL.md` — Flujo forense en 5 pasos + parada obligatoria para revisión humana.
- `scripts/forensic_ingest.py` — Descarga, telemetría `ffprobe`, detección de cortes, contact sheets, ráfagas frame a frame, muestras uniformes, subtítulos/transcript y medición `earshot`.
- `references/dossier-template.md` — Plantilla del Dossier Forense multi-video (Motion/VFX, UI/SaaS y Coding/Tutorial).
- `references/platform-download-tips.md` — Tips de descarga por plataforma y cálculo exacto frame/ms.
