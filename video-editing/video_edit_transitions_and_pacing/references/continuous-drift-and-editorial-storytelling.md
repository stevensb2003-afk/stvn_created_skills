# Ley de Cero Cuadros Estáticos & Narrativa Visual Editorial

Referencia operativa de ritmo, micro-movimiento continuo y fundamentos visuales para `video_edit_transitions_and_pacing`.

---

## 1. Regla #1 de Edición Pro: Cero Cuadros Estáticos (Continuous Micro-Drift)

Incluso con una cámara profesional y buena luz, un video se siente "plano" o amateur cuando los planos o animaciones se detienen por completo entre cortes.

### Receta Exacta por Tipo de Plano

| Tipo de Plano | Qué Evitar | Regla Exacta de Movimiento Continuo |
|---|---|---|
| **Talking-Head en Trípode** | Plano fijo al `100.0%` durante `5–10 s` | Rampa lineal lenta de **`100.0% → 102.4%` a `104.0%`** a lo largo del clip (`~0.6%–1.0%` por segundo) centrada en los ojos (`transform-origin: 50% 35%`). |
| **Tarjetas UI / Capturas 2.5D** | Tarjeta entra en `0.3s` y queda inmóvil `3.5s` | Tras el asentamiento inicial (`expo.out`), encadena una deriva continua de cámara (`scale: 1.00 → 1.035`, `rotateY: -4deg → +2deg`, `ease: "none"`). |
| **Fondos / Gradients / Nodos** | Fondo sólido estático | Desplazamiento sutil del halo/haz de luz ambiental (`±3%` en X/Y) o partículas de profundidad muy lentas (`<= 8%` opacidad). |
| **Vlogs / B-Roll con Trípode** | Encuadre sin sujeto móvil ni cámara | Incluye movimiento real en plano (persona caminando, tráfico, hojas) o agrega micro-push digital en post (`1.00 → 1.03`). |

### Diferencia Crítica: Continuous Drift vs. Idle Wobble
- **Continuous Drift (CORRECTO):** deriva unidireccional imperceptible y elegante (`ease: "none"`, `0.6%–1.0%/s`) que simula una cámara sobre slider motorizado o respiración óptica natural.
- **Idle Wobble (PROHIBIDO):** tarjetas flotando arriba y abajo en bucle sinusoidal (`sin(t)`) o rotando `±5°` repetitivamente sin causa narrativa (se siente infantil y barato).

### Snippet FFmpeg para Micro-Zoom Continuo sin Jitter (`zoompan` a 60fps/30fps)
Para evitar el temblor de píxel entero en `zoompan`, escala primero `4×` o usa precisión flotante sobre `30fps`:
```bash
# Push lento 1.000 -> 1.030 en un clip de 4.0s @ 30fps (120 frames)
ffmpeg -i input.mp4 \
  -vf "scale=iw*2:ih*2,zoompan=z='1+0.03*(on/120)':x='iw/2-(iw/zoom/2)':y='ih*0.38-(ih/zoom*0.38)':d=1:s=1080x1920:fps=30" \
  -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a copy output_drift.mp4
```

---

## 2. Los 3 Fundamentos Editoriales Antes de Meter Efectos

Cuando un video de creador tiene alta retención con pocos efectos, casi siempre cumple estos 3 pilares en captura y montaje:

1. **Iluminación con Modelado Facial ("Light a face so it means something"):**
   - Separa sujeto y fondo con luz principal lateral (`45°` Rembrandt/short-lighting) + contra/práctica cálida (`2700K` lámpara de mesa o fondo arquitectónico) en lugar de luz frontal plana.
2. **Movimiento de Cámara con Emoción ("Move a camera so people feel it before they understand it"):**
   - Acerca lentamente en momentos de vulnerabilidad o revelación; aleja (*pull-back*) cuando amplías perspectiva o entregas la moraleja.
3. **Encuadre que Detiene el Scroll en Silencio ("Make a frame that stops someone without a single word"):**
   - Evalúa los primeros `3 frames` con el audio apagado y sin subtítulos: ¿hay profundidad (foreground/midground/background), contraste claro y un punto focal inmediato?

---

## 3. Recursos Narrativos de Ritmo Editorial (Para Intercalar Cada `2–4 s`)

- **Mapa / Ruta Espacial:** mapa editorial vintage con línea de ruta SVG trazándose (`stroke-dashoffset`) + píldora limpia de ubicación (`"and more..."`).
- **Revelado de Carpeta / Archivo (macOS Finder):** ícono de carpeta azul + conteo real (`"241 Files, 8 Folders"`) + cursor de mano clicando para desplegar un abanico de fotografías/clips reales.
- **Triptych Strip (Hoja de Contactos Deslizante):** marco blanco con 3 ventanas verticales paralelas deslizándose horizontalmente mientras el narrador enumera 3 pilares visuales.
- **Tipografía Dual de Contraste:** alternar serif editorial blanca (`EB Garamond` / `Playfair Display`) para conectores + sans condensada/heavy en amarillo luminoso (`#FACC15`) con glow suave para las palabras de impacto (`LIGHT`, `CAMERA`, `FRAME`).
