---
name: video_edit_forensic_analyzer
description: >-
  Analizador forense multi-video frame por frame para extraer contexto completo (coding, UI/SaaS,
  motion graphics, efectos, animaciones, transiciones, paleta, tipografía, audio/SFX y transcripción)
  desde links de YouTube, Instagram, Facebook, TikTok o archivos locales, generando un Dossier Forense
  con capturas reales listo para revisión humana antes de construir una skill nueva.
  Actívalo cuando el usuario pase links de redes/YouTube o videos para analizarlos frame por frame,
  sacar contexto de tutoriales de coding/UI, diseccionar animaciones/efectos, extraer documentación
  previa o preparar la base ("carnita") para crear una skill con steven-skill-architect.
---

# `video_edit_forensic_analyzer` — Análisis Forense Multi-Video Frame por Frame

Skill de **Fase 1 (Investigación y Extracción de Contexto)**. Su propósito NO es crear la skill final directamente ni resumir por encima: su trabajo es **descargar, medir, inspeccionar cuadro por cuadro y transcribir** uno o varios videos de referencia para producir un **Dossier Forense verificable** con evidencia visual y datos exactos, y **detenerse** para que el usuario lo revise, corrija y agregue contexto antes de compilar la skill definitiva (con `steven-skill-architect`).

## Reglas Inquebrantables

1. **Nunca adivines lo que no viste o mediste:** cada FPS, resolución, duración, timestamp (`ms`), frame (`F:0000`), hex de color, texto en pantalla y corte debe salir de `ffprobe`, `ffmpeg`, `hyperframes measure`, `earshot` o inspección visual directa de los frames extraídos con `read_file`.
2. **Inspección visual obligatoria de frames:** un transcript o metadata de `yt-dlp` nunca basta para videos de coding, UI o motion graphics. Abre los `overview_contact_sheet.jpg` y las tiras de `bursts/` con `read_file` para leer código en pantalla, componentes UI, curvas, blurs y estados antes/después.
3. **Respetar el punto de control humano (STOP obligatorio):** al terminar el Dossier Forense, **detente y preséntalo al usuario** junto con preguntas concretas de consolidación. No crees ni modifiques la skill final hasta recibir su aprobación o ajustes.
4. **Trabajo aislado en `work/`:** guarda descargas, frames y dossier en una carpeta temporal del proyecto o scratch (`work/forensic/<lote>/`), nunca dentro de la carpeta de esta skill.
5. **Multi-video = síntesis cruzada:** cuando el usuario pase 2 o más links (ej. varios Reels de IG + un tutorial de YouTube), analiza cada video por separado primero y luego consolida una matriz comparativa (qué patrones se repiten, qué técnicas son únicas y qué conflictos hay entre referencias).

---

## Flujo Completo (5 Pasos)

### Paso 1 — Ingesta y Extracción Automática (`scripts/forensic_ingest.py`)
Ejecuta el extractor sobre todos los links (YouTube, Instagram, Facebook, TikTok) o rutas locales que dio el usuario:

```bash
python3 "<SKILL_DIR>/scripts/forensic_ingest.py" \
  --out work/forensic/<nombre-lote> \
  --inputs "URL_1" "URL_2" "/ruta/video.mp4"
```

Opciones clave según el caso:
- `--cookies-from-browser chrome` (o `safari`, `firefox`, `edge`, o `--cookies cookies.txt`) → cuando Facebook o Instagram pidan sesión para descargar Reels o posts privados/restringidos.
- `--burst-radius 6` → cuántos frames antes y después de cada corte extraer en ráfaga consecutiva (sube a `10–12` en transiciones rápidas o morphs).
- `--sample-fps 2` → muestreo uniforme adicional (ej. 2 fps) ideal para **animaciones suaves, UI demos o coding screens** donde el cambio entre cuadros es sutil y el detector de cortes por escena no dispara.
- `--crop-ui` / `--full-res` → conserva resolución original en los bursts (por defecto extrae frames en alta calidad para poder leer código pequeño e interfaces).
- `--with-earshot` → ejecuta `earshot measure` y `earshot timeline` (si está disponible) sobre el audio extraído.
- `--transcribe` → intenta obtener transcripción automática con timestamp (primero subtítulos de `yt-dlp`; si no existen, intenta `hyperframes transcribe` o `whisper`/`faster-whisper` si está instalado).

> **Si `yt-dlp` falla por login/rate-limit en IG/FB:** NO intentes burlar captchas ni gates. Reporta el enlace bloqueado al usuario y pídele probar `--cookies-from-browser <navegador>` o descargar el MP4 manualmente para procesarlo como archivo local. Consulta [references/platform-download-tips.md](./references/platform-download-tips.md).

### Paso 2 — Lectura de Telemetría y Audio (`manifest.json` + Transcript + `earshot`)
Para cada video procesado en `work/forensic/<nombre-lote>/<video_id>/`:
1. Lee `manifest.json`: verifica `fps` exacto (`1 frame = 1000 / fps ms`), `width x height`, `duration_s`, `total_frames`, lista de cortes detectados y descripción/capítulos del creador.
2. Lee `transcript.md` (o `.vtt`/`.srt` descargado): extrae **qué dice el autor**, herramientas/librerías que menciona de palabra, atajos, prompts, warnings y nombres propios que no siempre se ven escritos en pantalla.
3. Si el video tiene diseño sonoro relevante o locución + SFX, revisa `audio_measure.json` o corre `earshot timeline` / `earshot describe` (via MCP o CLI) para documentar dónde caen los hits, whooshes, clicks de UI o risers respecto a los cortes visuales.

### Paso 3 — Inspección Visual Frame por Frame (`read_file` sobre imágenes)
Sigue este orden para no perder contexto ni saturar tu ventana de contexto:
1. Abre **`overview_contact_sheet.jpg`** de cada video para mapear la estructura macro (Hook → Desarrollo → Clímax → Cierre) y localizar dónde ocurren cambios de pantalla, bloques de código o efectos.
2. Abre las **tiras de ráfaga (`bursts/cut_XX_fNNNN/*.jpg`)** y los **`uniform_samples/`** en los tramos relevantes para capturar:
   - **Animaciones y física:** frame exacto de inicio y asentamiento (`F:In → F:Out`), duración en `f` y `ms`, tipo de movimiento (`scale`, `translate`, `blur`, `clip-path`, `stroke-dashoffset`), stagger entre elementos y curva estimada (`expo.out`, `back.out`, spring, lineal).
   - **Capas y efectos visuales:** fondo (`BG`), capa media (`Mid`), primer plano (`FG`), overlays/blend modes (`FX`), rotoscopia/recortes, glows, aberración cromática, gradientes o cámaras 2.5D/3D.
   - **Contexto de Coding / UI / SaaS (si aplica):**
     - Qué editor, terminal, framework, librería, comando o arquitectura aparece en pantalla.
     - Patrón visual de UI (paleta `hex`, tipografía aproximada, radios, bordes, espaciado, jerarquía, micro-interacciones, skeletons, toasts, dashboards).
     - Qué **código exacto, flags o prompts** son visibles en los frames de alta resolución.
3. Si algún tramo clave quedó entre dos muestras, extrae una ráfaga puntual con `ffmpeg` (`-ss T -frames:v 15`) y léela antes de redactar.

### Paso 4 — Compilar el Dossier Forense (`forensic_dossier.md`)
Redacta el dossier completo usando la estructura de [references/dossier-template.md](./references/dossier-template.md), adaptando el énfasis según el tipo de video detectado:
- **Arquetipo A — Motion Graphics / VFX / Reels:** tabla forense frame por frame (`F:In → F:Out`, `ms`, capas `BG/Mid/FG/FX`, propiedades animadas, easing), paleta, tipografía, cue sheet de SFX y recetas técnicas.
- **Arquetipo B — Coding / Tutorial Técnico / Flujo Dev:** stack completo (lo visto en pantalla + lo dicho en voz), paso a paso cronológico con timecodes, comandos/snippets transcritos de los frames, trampas/gotchas mencionados y arquitectura del flujo.
- **Arquetipo C — UI / SaaS / Product Demo:** desglose de componentes y pantallas, tokens visuales (`hex`, fuentes, contrastes, bordes, sombras), coreografía de interacciones/transiciones y copywriting/estructura narrativa.
- **Si hay múltiples videos:** agrega al inicio una **Matriz de Síntesis Multi-Video** que cruce patrones repetidos, variantes entre creadores y qué conviene unificar vs dejar como opción.

### Paso 5 — Entrega y Pausa de Revisión (STOP)
Entrega al usuario:
1. Ruta al `forensic_dossier.md` generado (y enlace clickable `file://`) + ruta a las capturas clave.
2. Resumen ejecutivo en el chat: cuántos videos se procesaron, qué arquetipos salieron, los hallazgos de mayor valor ("carnita") y qué quedó incierto o requiere decisión suya.
3. **2 a 4 preguntas puntuales** para definir la futura skill (ej. enfoque principal si mezcló UI + audio + coding, nombre/categoría tentativa, si quiere fusionar todo en 1 skill o separar en 2).
4. Indica explícitamente que, en cuanto apruebe o ajuste el dossier, invocas **`steven-skill-architect`** para compilar la skill definitiva.
