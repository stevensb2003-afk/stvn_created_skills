# Guía de Descarga y Extracción por Plataforma (`yt-dlp` + `ffmpeg`)

## 1. Plataformas y Flags Recomendados

### YouTube (Videos largos, Shorts, tutoriales de coding)
- Descarga estándar con subtítulos/auto-subtítulos en español e inglés (muy útiles en tutoriales de coding donde mencionan paquetes y flags):
  ```bash
  yt-dlp -f "bv*+ba/b" --merge-output-format mp4 \
    --write-subs --write-auto-subs --sub-langs "es.*,en.*" --convert-subs srt \
    --write-info-json -o "%(id)s.%(ext)s" "<URL>"
  ```
- Si un tutorial dura > 10 minutos y solo te interesa analizar ciertos capítulos o tramos, descarga igual el metadata primero (`--dump-json`) para ver `chapters` y luego usa `--download-sections "*01:30-03:00"`.

### Instagram (Reels / Carruseles de video) & Facebook (Reels / Watch)
- Los links públicos suelen bajar directo con `yt-dlp`.
- Si devuelve `HTTP Error 403`, `login required` o pide autenticación:
  1. Usa las cookies del navegador donde ya tienes sesión iniciada:
     ```bash
     yt-dlp --cookies-from-browser chrome "<URL>"
     # o safari / firefox / brave / edge
     ```
  2. Si falla por bloqueo anti-bot o requiere verificación en pantalla, **no intentes evadirlo por script**: pídele al usuario que lo descargue manualmente o exporte `cookies.txt` y pásalo con `--cookies ruta/cookies.txt`, o trabaja directo sobre el `.mp4` local.

## 2. Por qué combinar Cortes + Muestreo Uniforme
- `ffmpeg` scene detection (`gt(scene,0.25)`) detecta muy bien cortes duros de cámara y cambios de pantalla en Reels.
- **Trampa común en UI/Coding/Motion suave:** cuando una tarjeta hace *morph*, un texto hace *blur-reveal* o un usuario hace scroll lento en un editor de código, `scene` puede dar `0.03` y **no** disparar un corte. Por eso en videos de UI/coding o motion continuo conviene activar `--sample-fps 2` (o `4` en piezas cortas `< 20 s`) en `forensic_ingest.py`.

## 3. Cálculo Exacto de Frames vs Milisegundos
- Nunca redondees `fps` si el video es NTSC (`30000/1001 ≈ 29.97` o `24000/1001 ≈ 23.976`).
- `forensic_ingest.py` calcula automáticamente `frame_ms = 1000.0 / fps` y etiqueta cada archivo extraído con el número de frame exacto y su timestamp en milisegundos.
