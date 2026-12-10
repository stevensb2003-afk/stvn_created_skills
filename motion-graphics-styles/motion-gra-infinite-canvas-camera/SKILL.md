---
name: motion-gra-infinite-canvas-camera
description: >-
  Estilo de motion graphics en Gran Lienzo Infinito sin cortes (Infinite Canvas / Spatial Camera Rig 2D y 2.5D)
  donde todas las tarjetas, métricas, diagramas, títulos y rutas vectoriales viven en un único universo continuo
  (.world) y una sola cámara virtual viaja entre estaciones mediante paneos suaves, trazos SVG guiados, dive-ins
  en perspectiva 2.5D con profundidad de campo y un pull-back panorámico final. 100% personalizable con la paleta
  y tipografía de cualquier marca (brand tokens). Actívala con "/motion-gra-infinite-canvas-camera" o cuando el
  usuario pida un video tipo lienzo infinito, recorrido espacial sin transiciones/cortes, cámara volando entre
  estaciones o estilo Prezi/Miro/Linear/Apple en HyperFrames, DaVinci Resolve Fusion o After Effects.
---

# Gran Lienzo Infinito con Cámara Virtual (`motion-gra-infinite-canvas-camera`)

En lugar de cortar entre escenas o usar transiciones tipo diapositiva, todo el relato existe sobre **un único lienzo espacial gigante** (`.world` de `3400×3600px` o mayor) y **una sola cámara virtual** viaja de estación en estación. El movimiento de cámara **es** la transición y conecta causa con efecto de forma orgánica.

---

## 1. Galería Visual del Estilo (Demo Real Renderizado en HyperFrames)

![Style Board — Infinite Canvas Camera](./assets/style-board.jpg)

![Demo Renderizado en HyperFrames — 4 Estaciones + Pull-Back](./assets/hyperframes-demo-strip.jpg)

| # | Captura de Referencia | Movimiento de Cámara y Efecto Demostrado |
| :---: | :--- | :--- |
| 01 | [ref_01_station1-hook.jpg](./assets/ref_01_station1-hook.jpg) | **Station 01 · Hook**: Encuadre inicial cerrado (`1.06×`) con micro-push sutil sobre retícula de puntos espacial. |
| 02 | [ref_02_pan-route-svg.jpg](./assets/ref_02_pan-route-svg.jpg) | **Tránsito Horizontal + Ruta SVG**: El trazo vectorial (`stroke-dashoffset`) guía la vista mientras la cámara panea con micro-inclinación (`rotZ: -1.5°`). |
| 03 | [ref_03_station2-continuity.jpg](./assets/ref_03_station2-continuity.jpg) | **Station 02 · Continuity**: Aterrizaje amortiguado (`power2.inOut`) con cascada escalonada de bloques (`stagger: 100ms`). |
| 04 | [ref_04_station3-dive-metrics.jpg](./assets/ref_04_station3-dive-metrics.jpg) | **Station 03 · 2.5D Dive-In**: Descenso vertical con perspectiva (`rotateX: 6°, rotateY: -4°`, `scale: 1.12×`) y barras métricas creciendo desde la base. |
| 05 | [ref_05_station4-payoff.jpg](./assets/ref_05_station4-payoff.jpg) | **Station 04 · Payoff**: Paneo izquierdo sobre la ruta inferior hacia la tarjeta de cierre y botón CTA. |
| 06 | [ref_06_panoramic-pullback.jpg](./assets/ref_06_panoramic-pullback.jpg) | **Panoramic Pull-Back (`0.34×`)**: Apertura cinematográfica final revelando las 4 estaciones conectadas alrededor del Hub central. |

---

## 2. Personalización de Marca y Tipografía (`Brand Tokens` — 100% Adaptable)

> [!IMPORTANT]
> Los colores del demo (`#0A0D14`, `#38BDF8`, `#A855F7`) son únicamente un ejemplo neutro. **Al usar este skill con la carpeta de marca de un cliente, reemplaza SIEMPRE las variables raíz y fuentes por las de la marca** — la arquitectura espacial de cámara no cambia.

```css
:root {
  --brandBg: #0A0D14;        /* Fondo del lienzo infinito y retícula */
  --brandSurface: #131926;   /* Fondo de tarjetas / estaciones */
  --brandAccent: #38BDF8;    /* Color principal (rutas SVG, métricas, CTA) */
  --brandAccent2: #A855F7;   /* Color secundario (degradados, etiquetas) */
  --brandInk: #F8FAFC;       /* Texto principal (alto contraste WCAG AA) */
  --brandMuted: #94A3B8;     /* Subtítulos y metadatos */
  --fontDisplay: 'Outfit', sans-serif;
  --fontBody: 'Inter', sans-serif;
  --fontMono: 'JetBrains Mono', monospace;
}
```
- **Tipografías custom de marca:** Copia los archivos `.woff2`/`.ttf`/`.otf` del cliente en `assets/fonts/` del proyecto HyperFrames y decláralos con `@font-face` dentro de `<style>` en `compositions/*.html`. Si no hay fuente custom, usa cualquiera de las 17 fuentes bundled de HyperFrames (`Inter`, `Outfit`, `Montserrat`, `Oswald`, `Playfair Display`, `EB Garamond`, `JetBrains Mono`, `Space Mono`, `Archivo Black`, etc.).

---

## 3. Tabla Cuantitativa de Física, Cámara y Tiempos (`30 fps`)

| Fase / Movimiento | Duración (`f` / `ms`) | Curva / Easing GSAP | Parámetros Cuantitativos Exactos | Regla de Craft |
| :--- | :--- | :--- | :--- | :--- |
| **Micro-push en reposo (*Hold Drift*)** | `30–45 f` / `1000–1500 ms` | `sine.inOut` | `scale: 1.04 → 1.09` | Mantiene viva la estación mientras el usuario lee, sin mover el texto. |
| **Trazado de ruta guía (`svg-path-draw`)** | `24–27 f` / `800–900 ms` | `power2.inOut` | `strokeDashoffset: len → 0` | Arranca `100ms` (3 frames) **antes** que la cámara para "tirar" de la vista. |
| **Paneo 2D entre estaciones** | `27–30 f` / `900–1000 ms` | `power2.inOut` | `x/y` al centro exacto de estación + `rotZ: ±1.5° → 0°` | **Prohibido** usar `elastic` o `back` en cámara: marea al espectador. |
| **Dive-In 2.5D con perspectiva** | `28–32 f` / `950–1050 ms` | `power2.inOut` → `power4.out` | `perspective: 1800px`, `rotX: 6° → 0°`, `rotY: -4° → 0°`, `scale: 1.12` | Se aplana a `0°` justo al aterrizar para máxima nitidez de lectura. |
| **Revelado interno de estación** | `12–16 f` / `400–550 ms` | `power3.out` | `stagger: 80–100ms`, `opacity: 0→1`, `x/y: +36px→0` | Dispara al `70%` del viaje de cámara (solapamiento limpio). |
| **Pull-Back Panorámico (Overview)** | `34–40 f` / `1150–1300 ms` | `power3.inOut` | `scale: 1.05 → 0.34`, centro geométrico del mapa `(1620, 1760)` | Revela el sistema completo y la conexión entre todas las paradas. |
| **Motion Blur de viaje (opcional)** | Durante tránsitos rápidos | Automático en render | `data-motion-blur="on"` en `#root` | Aplica desenfoque real por velocidad en paneos rápidos y *whip sweeps*. |

---

## 4. Dos Variantes del Estilo (Basadas en `hyperframes-animation`)

1. **Variante A — Lienzo 2D de Estaciones (`spatial-pan-stations`):**
   - Estaciones en línea horizontal (línea de tiempo) o red 2D conectadas por flechas/líneas trazadas a mano o vectores luminosos.
   - Ideal para explicar procesos paso a paso, roadmaps, embudos, arquitectura de sistemas y comparativas.
2. **Variante B — Vuelo Cinemático 2.5D / 3D (`camera-journey`):**
   - Perspectiva activa (`perspective: 1800px; transform-style: preserve-3d`), tarjetas flotando en distintos planos `translateZ`, desenfoque selectivo (*Depth of Field* vía `--dof` en vecinos fuera de foco) y giros que aplanan la tarjeta activa frente a cámara.
   - Ideal para lanzamientos de producto SaaS, presentaciones corporativas premium y reels de marca sin talking-head (o con un nodo de talking-head incrustado como una estación más del lienzo!).

---

## 5. Flujo en HyperFrames + HeyGen (Ruta Principal)

1. **Un solo contenedor `.world` + un solo escritor `applyCamera()`:**
   - Coloca `data-layout-allow-overflow` en `#ic-world` (obligatorio para que `hyperframes check` permita contenido fuera del viewport mientras la cámara viaja).
   - **Nunca** uses `getBoundingClientRect()` dentro de `onUpdate`: precalcula los centros `(x, y)` de cada estación y calcula `tx = VW/2 - cam.x * cam.scale`, `ty = VH/2 - cam.y * cam.scale` determinísticamente en `applyCamera()`.
2. **Usa el demo ejecutable incluido como plantilla base:**
   - Proyecto completo: [examples/hyperframes-example/index.html](./examples/hyperframes-example/index.html)
   - Composición principal: [examples/hyperframes-example/compositions/demo.html](./examples/hyperframes-example/compositions/demo.html)
   - Comandos de verificación y render:
     ```bash
     cd examples/hyperframes-example
     npx hyperframes check --no-craft --json .
     npx hyperframes preview
     npx hyperframes render . -q high -o ./infinite-canvas-demo.mp4
     ```
3. **Si quieres incrustar un presentador en una estación:** genera el clip con HeyGen o tu cámara, recórtalo gratis con `npx hyperframes remove-background host.mp4 -o assets/cutout.webm --quality best`, y colócalo dentro de la Estación 1 como un elemento más del `.world`.

---

## 6. Sonorización Real (+5.25M SFX con `video_edit_sound_effects` + `earshot` + `real-sfx`)

El secreto de que un lienzo infinito se sienta caro es la física sonora en cada arranque y frenado de cámara:
- **Arranque de paneo / trazado de línea (`-2 frames` antes del pico de velocidad):** *soft airy whoosh* o *pen/chalk stroke* buscando candidatos reales en **Openverse (+5.25M sonidos)** mediante `video_edit_sound_effects` (`openverse_fetch.py`), rankeando con `earshot rank` y colocando al frame con `real-sfx`.
- **Aterrizaje de estación / pop de métricas:** micro-*thud* suave o *clean UI tick/click* sincronizado exactamente al frame donde `stagger` entra en pantalla.
- **Pull-Back panorámico final:** *cinematic reverse swell / bass sub-drop* suave que culmina al `100%` de la apertura del mapa.

---

## 7. Equivalencia Rápida en DaVinci Resolve Fusion y After Effects

- **DaVinci Resolve Fusion:** Construye un `Merge` maestro de resolución extendida (`3840×3840`) o coloca cada estación en `ImagePlane3D` dentro de un `Merge3D` + `Camera3D` + `Renderer3D` (con `Enable Depth of Field` y `Motion Blur` activados) y `KeyStretcher` al final.
- **Adobe After Effects:** Activa el interruptor 3D en todas las estaciones, crea una **Camera 3D** emparentada a un **3D Null Object (`CAM_RIG`)**, anima `Position` / `Orientation` del Null con curvas suavizadas (`80%` incoming / `65%` outgoing en el *Graph Editor*) y activa `Motion Blur` global.

Ver fórmulas exactas de cámara, arquitectura de múltiples nodos y recetas completas de Fusion y After Effects en [references/forensic-breakdown-and-recipes.md](./references/forensic-breakdown-and-recipes.md).
