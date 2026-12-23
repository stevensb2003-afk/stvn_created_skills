# Desglose Forense y Recetas Multi-Motor — `motion-gra-editorial-map-creator-story`

Referencia técnica frame por frame (`1080×1920 @ 30fps`, `1f = 33.33ms`) derivada del análisis de storytelling editorial de creador.

---

## 1. Tabla Forense Completa (Arquitectura de 6 Beats)

| Beat | Frames (`In → Out`) | Tiempo (`ms`) | Capas (`BG / Mid / FG / FX`) | Animación y Curva | SFX Real (Openverse + `earshot`) |
|---|---:|---:|---|---|---|
| **1. Map Route Spline** | `F:0000 → F:0045` | `0 → 1500` | Mapa pergamino (`1`) / Ruta SVG `#E11D48` (`10`) / Píldora blanca `"and more..."` (`20`) | `stroke-dashoffset: 1→0` en `24f` (`power2.inOut`) + pan cámara siguiendo punta + pop píldora (`back.out(1.4)`) | `paper map slide` + `soft chime pop` |
| **2. Dual-Font Studio Split** | `F:0045 → F:0090` | `1500 → 3000` | Plano oscuro con silla/estudio (`1`) / Viñeta (`10`) / Texto dual (`30`) | Palabras serif blancas en esquinas (`expo.out`, `5f`) + palabra clave amarilla `#FACC15` con halo `28px` + zoom lento `1.00→1.03` | `deep subtle thump` |
| **3. macOS Finder Folder Pop** | `F:0090 → F:0132` | `3000 → 4400` | Fondo `#F4F6F9` (`1`) / 4 fotos en abanico (`15`) / Carpeta azul macOS (`20`) / Cursor mano (`35`) | Cursor llega en `8f` (`power3.out`), click `scale 0.92` (`3f`), fotos se abren `rotate: -18°..+18°`, `y: -90px` (`back.out(1.5)`) | `mouse click crisp` + `card fan flick` |
| **4. Map-Framed Pillar Card** | `F:0132 → F:0186` | `4400 → 6200` | Mapa pergamino (`1`) / Ventana video `rounded-[36px]` (`15`) / Títulos arriba/abajo (`30`) | Tarjeta entra desde derecha (`x: 900→0`, `12f`, `power3.out`), palabras duales escalonadas `+3f` | `soft paper whoosh` |
| **5. Triptych Contact Strip** | `F:0186 → F:0240` | `6200 → 8000` | Mapa pergamino (`1`) / Marco blanco 3 paneles (`20`) / Subtítulo serif dorado (`35`) | Tira se desliza en X (`x: 420 → -160`, `power2.out`) mostrando 3 encuadres simultáneos | `film advance click` + `gentle swoosh` |
| **6. Warm Studio Glow CTA** | `F:0240 → F:0294` | `8000 → 9800` | Estudio cálido laptop (`1`) / Tipografía apilada centro-inferior (`30`) | Palabras aparecen sincronizadas a voz (`3f`, `expo.out`), cierre hold con micro-zoom `1.00→1.02` | `warm ambient swell` |

---

## 2. Equivalencia en DaVinci Resolve Fusion & After Effects

### DaVinci Resolve Fusion (`1080×1920 @ 30fps`)
- **Mapa & Ruta:** importa textura de mapa en alta resolución (`3000×2000`) → `Transform` con pan continuo; encima añade `Paint` (Polyline Stroke rojo `#E11D48`, `Write On End: 0 → 1`) + `DropShadow`.
- **Tipografía Dual + Glow:** dos nodos `Text+` (`EB Garamond` blanco + `Archivo Black` `#FACC15`) pasando el nodo amarillo por `SoftGlow` (`Gain: 0.65`, `Glow Size: 18`) antes del `Merge`.
- **Carpeta Finder:** `Background` `#F4F6F9` → 4 `MediaIn` pequeños emparentados a un `Transform` central animando `Angle` (`-18°`, `-6°`, `+6°`, `+18°`) y `Center Y` justo en el frame del click.

### Adobe After Effects (`1080×1920 @ 30fps`)
- **Ruta Cartográfica:** `Shape Layer` con `Trim Paths` (`End: 0% → 100%`, `Easy Ease` 75% handles) + cámara 2.5D con `Depth of Field` leve en las esquinas del mapa.
- **Glow Amarillo Óptico:** duplica el texto amarillo o aplica `Glow` (`Threshold: 40%`, `Radius: 32`, `Intensity: 0.6`) en modo `Screen` encima del texto nítido.
- **Triptych Strip:** precompón los 3 videos verticales dentro de una máscara con borde blanco de `16px` (`Rounded Corners: 24px`) y anima `Position X` con deriva continua para evitar cuadros congelados.
