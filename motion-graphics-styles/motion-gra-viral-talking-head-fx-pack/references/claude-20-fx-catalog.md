# Expansión v2 — Catálogo Forense de 20+1 Efectos Talking-Head (Code-First / HyperFrames)

Referencia operativa completa para `motion-gra-viral-talking-head-fx-pack`. Cada efecto está diseñado para ráfagas rápidas (`24–45 frames` @ `30 fps` = `800–1500 ms`) sobre metraje talking-head con sujeto rotoscopeado (`subject-cutout.webm`) + fondo limpio (`clean-plate.webm`).

---

## 1. Paleta Base de Referencia (100% Reemplazable por Brand Tokens)

| Token CSS | Hex Referencia | Rol Visual |
|---|---|---|
| `--fx-forest` | `#163322` | Panel índice lateral, badge de cursor y acento editorial oscuro |
| `--fx-gold` | `#D4BE7A` | Etiqueta de dimensiones `291 × 452`, bordes de selección y métricas |
| `--fx-cream` | `#F4EFE1` | Papel prensa (*Press Front*), billete (*Banknote*) y burbuja *Voice Note* |
| `--fx-ink` | `#111312` | Tinta editorial, halftone y fotograma anime (*Impact Frame*) |

---

## 2. Tabla Maestra de los 20+1 Efectos (Capas Z, Física y Receta Técnica)

| # | Efecto | Capas Z (`BG → Mid → FG`) | Física y Duración (`@30fps`) | Implementación HyperFrames (HTML/SVG/GSAP) + Equivalencia Fusion/AE |
|---:|---|---|---|---|
| **01** | **Live Cursor** | `BG` limpio (`1`) → `Sujeto roto` (`10`) → `Caja selección + 8 handles + cursor "Claude"` (`30`) | `30f / 1000ms` · drag `expo.out` | Div de bounding box `#D4BE7A` (`border: 2px`) + 8 cuadrados `10×10px` en esquinas + badge dimensional `W × H` (`tabular-nums`) y SVG de cursor arrastrando el nodo `subject-cutout`. |
| **02** | **Clone Row** | `BG` (`1`) → `4–6 copias <video> sujeto` (`10`) → `Sujeto central` (`25`) | `30f / 1000ms` · stagger `2f` desde centro | Clona `<video src="assets/subject-cutout.webm">` con `scale: 0.82→0.72`, `x: ±180px, ±320px` y `opacity: 0.85→0.55` saliendo desde atrás del torso (`expo.out`). |
| **03** | **Day Dial** | `BG` (`1`) → `Cono/disco reloj impreso` (`10`, eje en coronilla) → `Sujeto roto` (`20`) | `36f / 1200ms` · rotación lineal + blur ligero | SVG polar/reloj detrás de la cabeza con `transform-origin` en el centro del cráneo girando `0° → -42°` con máscara radial cónica superior. |
| **04** | **Predict Keys** | `Video` (`1`) → `Teclado iOS + barra de 3 sugerencias` (`30`) | `36f / 1200ms` · tecla activa `3f` | Componente HTML teclado móvil en la mitad inferior; sincroniza highlight de teclas + píldora central de predicción con los timestamps del transcript. |
| **05** | **Orbit Ring** | `BG` (`1`) → `Mitad trasera texto 3D` (`10`) → `Sujeto roto` (`20`) → `Mitad frontal texto 3D` (`30`) | `36f / 1200ms` · órbita `180°` | Divide el anillo de texto curvo en dos contenedores con `clip-path` frontal/trasero y `rotateY` sincronizado en Z-sandwich alrededor del cuello/cabeza. |
| **06** | **Code Body** | `BG oscuro` (`1`) → `Código fuente monospace scrolleando` (`10`) → `Sujeto roto` (`20`) | `36f / 1200ms` · scroll vertical `480px/s` | `<pre>` en `JetBrains Mono` (`opacity: 0.45`, color `#86EFAC`) moviéndose en `y` continuo detrás del sujeto rotoscopeado. |
| **07** | **Post Wall** | `BG` (`1`) → `Grilla mosaico tipo GitHub + contador` (`10`) → `Sujeto roto` (`20`) | `42f / 1400ms` · pop celdas `stagger: 0.5f` | Grid SVG `24×12` con 4 tonos de actividad (`#163322`, `#58725F`, `#D4BE7A`, `#F4EFE1`) + contador `tabular-nums` (`DAY 564 · 1,711 POSTS`) ocluido por la cabeza. |
| **08** | **Letter Dive** | `Escena B` (`1`) → `Máscara de letra gigante escalando` (`20`) | `18f / 600ms` · `scale: 1 → 28` (`expo.in`) | SVG `<clipPath>` o máscara invertida con una letra display pesada (`Archivo Black`) centrando el ojo/hueco sobre el sujeto mientras escala hacia cámara. |
| **+** | **Comment Drop** | `Video` (`1`) → `Tarjetas de comentario social` (`30`) | `30f / 1000ms` · `back.out(1.5)`, stagger `4f` | Cards blancas `rounded-2xl` con avatar, usuario, texto y contador de corazones cayendo desde `-40px` sobre la cabeza. |
| **09** | **Layer Explode** | `Fondo oscuro` (`1`) → `4 planos 3D separados en Z + waveform` (`20`) | `36f / 1200ms` · `rotateY(-24deg) translateZ(±90px)` | Contenedor `perspective: 1100px` que separa fondo, tipografía, sujeto y pista de audio SVG en láminas paralelas translúcidas con bordes finos. |
| **10** | **Sketch Words** | `Video` (`1`) → `Trazo SVG dibujado a mano` (`30`) | `24f / 800ms` · `stroke-dashoffset: 1→0` | Palabra vectorial en trazo irregular tipo grafito/lápiz con filtro `feTurbulence` sutil + `steps(12)` para textura orgánica. |
| **11** | **Blade Slice** | `Mitad superior video` (`10`) + `Mitad inferior video` (`10`) + `Línea blanca 2px` (`30`) | `24f / 800ms` · corte `4f`, desplazamiento `±28px` | Duplica el `<video>` con dos `clip-path: polygon(...)` complementarios a lo largo de una diagonal; desliza ambas mitades opuestas en el plano del corte mientras el sujeto sigue hablando. |
| **12** | **Head Stack** | `Video` (`1`) → `3–5 píldoras apiladas con leve tilt` (`30`) | `30f / 1000ms` · `stagger: 3f`, `back.out(1.6)` | Badges inclinados (`±6°`) que caen y se apilan encima de la cabeza del hablante siguiendo un offset suave de posición. |
| **13** | **Rack Focus** | `Clean plate BG` (`1`, blur `0→14px`) → `Sujeto roto` (`20`, nítido) | `24f / 800ms` · `power2.inOut` | En HyperFrames usa una versión prerrenderizada desenfocada vía `media-treatment` haciendo crossfade de opacidad sobre el `clean-plate` detrás de `subject-cutout` (evita CSS blur sobre `<video>`). |
| **14** | **Banknote** | `Papel crema + marco guilloché SVG` (`1`) → `Retrato halftone sujeto` (`15`) → `Cifra + leyenda` (`25`) | `36f / 1200ms` · entrada corte seco + micro-zoom `1.00→1.04` | Composición estilo billete con óvalo grabado, número protagonista (`174,9` en serif tabular) y retrato en alto contraste duotono verde/crema. |
| **15** | **Voice Note** | `Video` (`1`) → `Píldora audio + botón play + barras vivas + avatar` (`30`) | `36f / 1200ms` · barras sincronizadas a amplitud | Píldora `#F4EFE1` superior con botón play `#163322`, 26 barras verticales que se colorean progresivamente de izquierda a derecha y contador `0:00` en `tabular-nums`. |
| **16** | **Impact Frame** | `Fondo blanco + rayos radiales anime` (`1`) → `Silueta sujeto umbral B&N` (`20`) | `6–12f / 200–400ms` · corte duro + micro-shake `±6px` | Flash de impacto estilo manga: líneas de velocidad radiales SVG negras sobre blanco + retrato de alto contraste umbralizado (en Fusion: `BrightnessContrast` + `ColorCurves` + `FastNoise` radial). |
| **17** | **Dolly Zoom** | `Clean plate BG` (`1`, `scale 1.00→1.45`) → `Sujeto roto` (`20`, `scale 1.06→0.90`) | `45f / 1500ms` · `sine.inOut` | Contra-zoom óptico clásico donde el fondo se agranda mientras el sujeto se mantiene fijo o se aleja sutilmente. |
| **18** | **Press Front** | `Portada completa The Daily Reel` (`10`) con foto halftone en vivo (`20`) | `40f / 1333ms` · entrada flash `1f` + micro-zoom `1.00→1.03` | Masthead serif + filetes horizontales + titular masivo + 2 columnas de texto editorial + retrato halftone central. |
| **19** | **Paper Tear** | `Escena B` (`1`) → `Escena A dividida en 2 mitades rasgadas` (`20`) | `14f / 467ms` · `expo.in` con borde rasgado blanco | Dos polígonos irregulares con contorno blanco rasgado de `6px` y sombra dura separándose hacia bordes opuestos para revelar la siguiente escena. |
| **20** | **Blow Away** | `Clean plate BG` (`1`) → `Sujeto roto con wipe diagonal + canvas partículas` (`20`) | `30f / 1000ms` · barrido `power2.in` + deriva derecha/arriba | Combina máscara progresiva `linear-gradient` sobre `subject-cutout` con un `<canvas>` determinista (semilla fija, sin `Math.random()`) emitiendo 400–800 partículas del tono de la prenda/piel. |

---

## 3. Snippet Determinista: `01 Live Cursor` + `11 Blade Slice` en HyperFrames (GSAP)

```html
<template>
  <style>
    #root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #0e1a14; }
    .bbox {
      position: absolute; left: 260px; top: 440px; width: 560px; height: 840px;
      border: 3px solid #d4be7a; pointer-events: none;
    }
    .bbox-dim {
      position: absolute; top: -54px; left: 50%; margin-left: -110px; width: 220px;
      background: #d4be7a; color: #163322; font: 700 28px/40px "JetBrains Mono", monospace;
      text-align: center; border-radius: 6px; font-variant-numeric: tabular-nums;
    }
    .handle {
      position: absolute; width: 18px; height: 18px; background: #fff; border: 3px solid #d4be7a;
    }
    .cursor-tag {
      position: absolute; left: 780px; top: 1180px; display: flex; align-items: flex-start; gap: 8px;
    }
    .cursor-pill {
      margin-top: 28px; padding: 8px 20px; border-radius: 999px;
      background: #163322; color: #f4efe1; border: 2px solid #d4be7a;
      font: 700 30px/1 "Inter", sans-serif;
    }
    .slice-line {
      position: absolute; left: -120px; top: 960px; width: 1320px; height: 4px;
      background: #ffffff; box-shadow: 0 0 18px rgba(255, 255, 255, 0.85);
    }
  </style>
  <div id="root" data-composition-id="claude-fx-demo">
    <div class="bbox" id="liveBox" data-layout-ignore>
      <div class="bbox-dim" id="dimLabel">291 × 452</div>
      <span class="handle" style="top:-9px;left:-9px"></span>
      <span class="handle" style="top:-9px;right:-9px"></span>
      <span class="handle" style="bottom:-9px;left:-9px"></span>
      <span class="handle" style="bottom:-9px;right:-9px"></span>
    </div>
    <div class="cursor-tag" id="claudeCursor" data-layout-ignore>
      <svg width="42" height="52" viewBox="0 0 24 30" fill="#ffffff" stroke="#163322" stroke-width="2">
        <path d="M2 2 L2 25 L8 19 L14 28 L18 26 L12 17 L21 17 Z" />
      </svg>
      <span class="cursor-pill">Claude</span>
    </div>
    <div class="slice-line" id="bladeLine" data-layout-ignore></div>
  </div>
  <script>
    window.__timelines = window.__timelines || {};
    const tl = gsap.timeline({ paused: true });
    // Beat 1: Live Cursor grabs and nudges subject bounding box (0.0s -> 1.1s)
    tl.fromTo("#liveBox", { autoAlpha: 0, scale: 0.92 }, { autoAlpha: 1, scale: 1, duration: 0.2, ease: "expo.out" }, 0)
      .fromTo("#claudeCursor", { autoAlpha: 0, x: 160, y: 120 }, { autoAlpha: 1, x: 0, y: 0, duration: 0.25, ease: "expo.out" }, 0.05)
      .to(["#liveBox", "#claudeCursor"], { x: -48, y: -24, duration: 0.45, ease: "power3.inOut" }, 0.35)
      .to(["#liveBox", "#claudeCursor"], { autoAlpha: 0, duration: 0.15, ease: "power2.in" }, 0.95);
    // Beat 2: Blade Slice white hairline flash (1.1s -> 1.9s)
    tl.fromTo("#bladeLine", { autoAlpha: 0, scaleX: 0, rotation: -14 }, { autoAlpha: 1, scaleX: 1, rotation: -14, duration: 0.12, ease: "expo.out" }, 1.1)
      .to("#bladeLine", { autoAlpha: 0, duration: 0.22, ease: "power2.in" }, 1.55);
    window.__timelines["claude-fx-demo"] = tl;
  </script>
</template>
```

---

## 4. Cues de Sonido Real (`video_edit_sound_effects` — Openverse-First + `earshot`)

- **Live Cursor / Predict Keys:** `mouse click` + `iphone keyboard tap` (Openverse CC0).
- **Blade Slice / Impact Frame:** `katana sword slice` + `anime bass impact` (clavado exactamente en el frame del hairline blanco).
- **Voice Note / Comment Drop:** `soft bubble pop` + `ui notification chime`.
- **Paper Tear / Press Front:** `crisp paper rip` + `newspaper fold snap`.
- **Blow Away:** `sand wind whoosh` suave sincronizado al barrido de partículas.
