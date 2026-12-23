---
name: motion-gra-editorial-map-creator-story
description: >-
  Aplica el estilo visual "Storytelling Editorial: Mapa Vintage, Tipografía Dual Serif-Ámbar
  Luminosa y Carpeta macOS Finder" para reels verticales (9:16, 1080x1920 @ 30fps) de creadores,
  re-introducciones, documentales cortos, viajes, marca personal y ensayos visuales en HyperFrames
  (con equivalencias en DaVinci Resolve Fusion y After Effects). Actívalo con
  "/motion-gra-editorial-map-creator-story" cuando el usuario pida estética de mapa vintage con
  ruta roja animada, títulos mixtos serif blanca + display amarillo luminoso con glow, carpeta
  macOS Finder desplegando fotos en abanico, tira tríptico horizontal sobre pergamino o narrativa
  de creador con iluminación cinematográfica de estudio.
---

# Storytelling Editorial: Mapa Vintage, Serif-Ámbar Luminosa & Finder Reveal

Sistema de dirección de arte vertical (`1080×1920`, `30 fps`) diseñado para **storytelling personal, re-introducciones de marca, documentales breves y ensayos visuales de creadores**. Mezcla la calidez táctil de un **lienzo de mapa pergamino vintage con ruta roja trazada**, el contraste tipográfico entre **serif clásica blanca y display condensada amarilla con brillo óptico (`#FACC15`)**, irrupciones limpias en **modo claro estilo macOS Finder** y encuadres de estudio con luz cálida lateral.

---

## 1. Galería de Referencia Visual

![Style Board — Editorial Map Creator Story](./assets/style-board.jpg)

![Demo Renderizado en HyperFrames](./assets/hyperframes-demo-strip.jpg)

### Catálogo de Capturas de Referencia

| Referencia | Beat / Efecto | Descripción Visual y Capas |
| :--- | :--- | :--- |
| ![Map Route Spline](./assets/ref_01_map-route-spline.jpg)<br>`./assets/ref_01_map-route-spline.jpg` | **Vintage Map Route Spline** | Pergamino cartográfico desenfocado ópticamente (`blur` suave en bordes) mientras una curva SVG roja (`#E11D48`) traza una ruta guiando a la cámara hacia una píldora blanca (`"and more..."`). |
| ![Dual Font Disappeared](./assets/ref_02_disappeared-dual-font.jpg)<br>`./assets/ref_02_disappeared-dual-font.jpg` | **Dual-Font Editorial Split** | Conectores en serif blanca (`EB Garamond`) distribuidos a los lados + palabra clave en sans pesada amarillo luminoso (`#FACC15`) con glow suave sobre plano fijo cinematográfico oscuro. |
| ![Finder Folder Reveal](./assets/ref_03_finder-folder-reveal.jpg)<br>`./assets/ref_03_finder-folder-reveal.jpg` | **macOS Finder Folder Pop** | Corte seco a lienzo claro (`#F5F7FA`), carpeta azul macOS (`#38BDF8`), etiqueta `"Trips · 241 Files, 8 Folders"` y cursor de mano sobredimensionado abriendo fotografías en abanico. |
| ![Light a Face Card](./assets/ref_04_light-a-face-map-card.jpg)<br>`./assets/ref_04_light-a-face-map-card.jpg` | **Map-Framed Pillar Card** | Ventana vertical redondeada (`border-radius: 36px`) con video de estudio oscuro flotando sobre el mapa vintage, flanqueada arriba y abajo por tipografía dual (`how to LIGHT a face`). |
| ![Triptych Frame Strip](./assets/ref_05_triptych-frame-strip.jpg)<br>`./assets/ref_05_triptych-frame-strip.jpg` | **Triptych Contact Strip** | Marco blanco horizontal tipo hoja de contactos con 3 ventanas verticales paralelas deslizándose de derecha a izquierda sobre el mapa mientras se enuncia el pilar (`how to make a FRAME`). |
| ![Editorial Glow CTA](./assets/ref_06_editorial-glow-cta.jpg)<br>`./assets/ref_06_editorial-glow-cta.jpg` | **Warm Studio Glow CTA** | Cierre sobre escritorio de madera cálida y laptop oscura con palabras clave apiladas (`that I / MENTIONED / in this / VIDEO`) alternando serif blanca, amarillo brillante y blanco bold con bloom suave. |

### Paleta Cromática Base (100% Adaptable a Brand Tokens)

| Token CSS | Hex Referencia | Rol Visual |
| :--- | :--- | :--- |
| `--map-parchment` | `#9F7B4D` | Fondo cartográfico cálido texturizado (lienzo infinito principal) |
| `--accent-gold` | `#FACC15` | Palabras de alto impacto (`LIGHT`, `CAMERA`, `FRAME`, `MENTIONED`) + glow cálido |
| `--route-crimson` | `#E11D48` | Trazo de ruta cartográfica SVG y acento de recorrido |
| `--studio-obsidian` | `#0F1110` | Encuadres de estudio oscuro y tarjetas de video empotradas |
| `--finder-canvas` | `#F4F6F9` | Ruptura luminosa de contraste para el beat *macOS Finder Folder* |
| `--finder-blue` | `#38BDF8` | Carpeta macOS icónica en el descanso visual en modo claro |

---

## 2. Cuándo Usar Este Estilo y Stack Recomendado

- **Ideal para:** historias personales de marca, anuncios de serie/canal, documentales de viajes/emprendimiento, ensayos creativos y reels donde el *craft* visual y la emoción pesan más que efectos caóticos.
- **Ruta Principal:** **HyperFrames** (HTML/CSS/SVG + GSAP determinista con fuentes bundled `EB Garamond` + `Archivo Black` + `Inter`).
- **Equivalencia Fusion / AE:** mapa en plano 2.5D con `Camera3D` / `3D Layer`, ruta con `Paint` / `Trim Paths`, glow cálido en `SoftGlow` / `Deep Glow` sobre capa de texto amarillo y corte limpio al lienzo blanco Finder.

---

## 3. Tabla Cuantitativa de Física, Tiempos (`30 fps`) y Capas

| Beat / Efecto | Duración (`f / ms`) | Curva Física (GSAP / CSS) | Glow / Profundidad / Blur | Capas (`z-index`) |
| :--- | :--- | :--- | :--- | :--- |
| **Map Route Spline** | `45f / 1500 ms` | `power2.inOut` (cámara siguiendo trazo) | Bordes mapa con viñeta cálida + sombra suave en píldora | Mapa `1` → Ruta SVG `10` → Píldora `20` |
| **Dual-Font Kinetic Split** | `36f / 1200 ms` | Entrada `expo.out` (`5f`), hold con micro-drift `1.00→1.03` | `text-shadow: 0 0 28px rgba(250,204,21,0.55)` en amarillo | Video `1` → Viñeta `10` → Tipografía Dual `30` |
| **macOS Finder Folder Pop** | `42f / 1400 ms` | Click cursor `3f` → abanico fotos `back.out(1.5)` (`10f`) | Sombra ambiental suave `0 24px 50px rgba(15,23,42,0.16)` | Lienzo `#F4F6F9` `1` → Fotos abanico `15` → Carpeta `20` → Cursor `35` |
| **Map-Framed Pillar Card** | `54f / 1800 ms` | Slide horizontal `power3.out` (`12f`) + deriva `12 px/s` | `border-radius: 36px`, sombra profunda `0 30px 70px rgba(0,0,0,0.45)` | Mapa `1` → Video card `15` → Tipografía Dual `30` |
| **Triptych Contact Strip** | `54f / 1800 ms` | Desplazamiento X continuo `power2.out` + pan interno | Marco blanco `#F8FAFC` de `16px`, `gap: 12px` | Mapa `1` → Marco Triptych `20` → Subtítulo serif `35` |

---

## 4. Reglas de Oro y Anti-Patrones

1. **Contraste Dual de Tipografía Obligatorio:** nunca pongas toda la frase en el mismo peso ni toda en amarillo. Reserva `EB Garamond` blanca para las palabras puente (`it was`, `how to`, `a face`) y `Archivo Black` en `#FACC15` con halo suave para **1 sola palabra protagonista por golpe** (`LEARNING`, `LIGHT`, `FRAME`).
2. **Ruptura de Polaridad Oscuro ↔ Claro:** intercala un beat breve (`1.2–1.6 s`) en blanco limpio (`macOS Finder` o mockup de teléfono sobre `#F4F6F9`) tras 8–12 segundos de tonos oscuros/pergamino para resetear la atención visual.
3. **Movimiento Continuo del Mapa:** mientras las tarjetas o el tríptico se muestran encima, el mapa pergamino trasero sigue derivando lentamente (`scale 1.04 → 1.09` o pan suave en X/Y) — cero fondos congelados.
4. **Cero Glow Sucio:** mantén el halo del amarillo `#FACC15` acotado (`20–32px`, opacidad `0.45–0.55`) y añade una sombra oscura fina (`0 3px 12px rgba(0,0,0,0.6)`) detrás del texto serif blanco para legibilidad perfecta sobre pergamino.

---

## 5. Proyecto Demo Reproducible en HyperFrames & Documentación Completa

- Demo vertical `1080×1920 @ 30fps` (4 beats en `5.0 s`): [examples/hyperframes-example/index.html](./examples/hyperframes-example/index.html) y [examples/hyperframes-example/compositions/demo.html](./examples/hyperframes-example/compositions/demo.html).
- Desglose forense frame por frame, recetas DaVinci Fusion / After Effects y cue sheet de SFX: [references/forensic-breakdown-and-recipes.md](./references/forensic-breakdown-and-recipes.md).

```bash
cd examples/hyperframes-example
npx hyperframes check --no-craft --json
npx hyperframes snapshot --at 0.7,1.9,3.2,4.4
npx hyperframes render --quality delivery -o out.mp4
```

---

## 6. Personalización de Marca y Sonorización Real (`video_edit_sound_effects`)

- **100% Personalizable:** reemplaza `--map-parchment`, `--accent-gold` y `--route-crimson` mediante `data-composition-variables` por la paleta del cliente conservando el contraste dual serif + display y el ritmo de polaridad.
- **Sonorización Openverse-First:** aplica `video_edit_sound_effects` + `earshot` para colocar `pencil/map rustle` en la ruta, `macos mouse click + paper fan` en la carpeta Finder, `soft film whoosh` al entrar el tríptico y cama musical lo-fi/cinemática en `-14 dB` bajo voz (`-16 LUFS` máster).
