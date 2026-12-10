---
name: motion-gra-xray-glow-25d-creator
description: >-
  Aplica la estética visual final "Creador Dark-Neón: Rayos X, Texto Curvo tras
  Cabeza, Bloom Neón y UI 2.5D" para videos verticales y reels de alta retención
  en HyperFrames + HeyGen (con equivalencias para DaVinci Resolve Fusion y After
  Effects). Produce composiciones oscuras de alto contraste (#0B0A0F) con
  siluetas anatómicas estilo Rayos X en carmesí (#DC2626), tipografía curva
  orbital y titulares detrás de cabeza rotoscopiada, títulos bold con bloom
  neón cálido (#FACC15 / #F8FAFC), placas CRT con scanlines y aberración RGB,
  logos flotantes luminosos trackeados sobre pantallas (Corner Pin), toggles
  interactivos con cambio de LUT y tarjetas UI oscuras inclinadas en perspectiva
  2.5D con profundidad de campo (DoF). Activar cuando el usuario pida un reel
  cinematográfico oscuro para creadores, motion graphics dark-neon VFX, texto
  detrás del sujeto, efecto Rayos X, switch animado de LUTs, UI 2.5D con DoF o
  invoque /motion-gra-xray-glow-25d-creator.
---

# Creador Dark-Neón: Rayos X, Texto Curvo tras Cabeza, Bloom Neón y UI 2.5D (`/motion-gra-xray-glow-25d-creator`)

Sistema completo de dirección de arte, física de movimiento y composición VFX para piezas verticales (`1080×1920`, `30 fps`) centradas en creadores, educación audiovisual, tecnología y productos digitales de alto impacto. La firma visual combina **iluminación de estudio oscura de contraste dramático** con **sándwiches de profundidad Z mediante rotoscopia**, **anatomía Rayos X incandescente**, **bloom óptico neón**, **tracking planar sobre dispositivos** y **paneles UI oscuros en perspectiva 2.5D con profundidad de campo selectiva**.

---

## 1. Galería de Referencia Visual (Qué estilo produce este skill)

![Style Board — Creador Dark-Neón: Rayos X, Texto Curvo tras Cabeza, Bloom Neón y UI 2.5D](./assets/style-board.jpg)

![Demo Renderizado en HyperFrames](./assets/hyperframes-demo-strip.jpg)

### Referencias Individuales de Estilo (`./assets/`)

| Referencia Visual | Archivo | Firma Estética del Video Final Editado |
| :--- | :--- | :--- |
| **01 · Rayos X & Texto Curvo** | [`./assets/ref_01_xray-curved-text-roto.jpg`](./assets/ref_01_xray-curved-text-roto.jpg) | Composición oscura carmesí con silueta Rayos X y texto curvo envolvente |
| **02 · Bloom Neón Dramático** | [`./assets/ref_02_neon-bloom-title.jpg`](./assets/ref_02_neon-bloom-title.jpg) | Tipografía Bold con Glow/Bloom cálido intenso y contraste dramático |
| **03 · Corner Pin sobre Laptop** | [`./assets/ref_03_laptop-corner-pin-logo.jpg`](./assets/ref_03_laptop-corner-pin-logo.jpg) | Logo flotante luminoso trackeado (Corner Pin) sobre pantalla de laptop |
| **04 · Titular tras Cabeza** | [`./assets/ref_04_curved-headline-behind.jpg`](./assets/ref_04_curved-headline-behind.jpg) | Titular curvo/inclinado colocado detrás de la cabeza rotoscopiada |
| **05 · Placa Neón + Toggle LUTs** | [`./assets/ref_05_glow-toggle-luts.jpg`](./assets/ref_05_glow-toggle-luts.jpg) | Placa oscura minimalista con título neón 'LUTS' y toggle switch brillante |
| **06 · Tarjetas UI 2.5D + DoF** | [`./assets/ref_06_slanted-25d-ui-dof.jpg`](./assets/ref_06_slanted-25d-ui-dof.jpg) | Tarjetas UI oscuras inclinadas en perspectiva 2.5D con profundidad de campo |

### Paleta Cromática Base y Roles Ópticos

| Swatch | Hex | Rol en Composición | Aplicación de Glow / Contraste |
| :--- | :--- | :--- | :--- |
| **Obsidiana Base** | `#0B0A0F` | Lienzo oscuro, sombras profundas de estudio, letterbox y chasis de tarjetas UI | Base de contraste `>14:1` para todo texto frontal blanco/dorado |
| **Carmesí Neón** | `#DC2626` | Cortinas/contraluz de estudio, esqueleto Rayos X, halo exterior de `LUTS` y acentos de alerta | Halation externo (`24–58 px` blur) en modo `Screen`/`Add` con núcleo naranja `#FF4E00` |
| **Ámbar Dorado** | `#FACC15` | Palabras gancho (`EMPEZAR`, `LUTS`, `+35 clases`), núcleo incandescente cerebral y bisel metálico UI | Doble bloom (`18 px` núcleo `rgba(250,204,21,0.85)` + `56 px` difuso ámbar/rojo) |
| **Azul Cobalto** | `#3B82F6` | Logos de apps trackeados (`Ae`/`Pr`), cintas de luz volumétricas tras el sujeto y reflejos de borde UI | Estela luminosa aditiva `#3B82F6` → `#93C5FD` detrás del contorno rotoscopiado |
| **Blanco Puro Óptico** | `#F8FAFC` | Titulares frontales de choque (`DE CERO`, `CON UN MÉTODO`), placas CRT scanline y perilla de toggle | Bloom especular sutil (`0 0 22px rgba(248,250,252,0.85)`) + sombra de anclaje negra |

---

## 2. Cuándo Usar Este Estilo y Requisitos de Stack (HyperFrames + HeyGen)

### Cuándo Activar Este Skill
- **Hooks y reels de creadores/mentores** que exigen retención inmediata en los primeros `1.5 s` mediante impactos visuales fuertes (Rayos X + flashes de silueta + tipografía envolvente).
- **Lanzamientos de cursos, presets, packs creativos, SaaS o herramientas AI** donde se alterna presentador a cámara con demostraciones de UI oscura en perspectiva 2.5D y switches interactivos de antes/después de color.
- **VSLs verticales (`9:16`) de alto contraste** con ritmo musical marcado, cortes por palabra clave y profundidad real entre sujeto y tipografía.

### Matriz de Capacidades del Stack (HyperFrames + HeyGen y Skills Complementarios)

| Capa / Efecto del Estilo | Ruta Principal: **HyperFrames + HeyGen (100% Nativo)** | Cuándo Apoyarse en Skills Especializados |
| :--- | :--- | :--- |
| **Presentador / Avatar + Voz** | `npx hyperframes media-use generate` (avatares, voces HeyGen y B-rolls) o video real grabado en estudio oscuro | — |
| **Rotoscopia y Sándwich Z (texto/ribbon tras cabeza)** | `npx hyperframes remove-background input.mp4 -o assets/cutout.webm --quality best --background-output assets/plate.webm` | Usar **`video_edit_object_separation`** (SAM 2) cuando se necesite aislar objetos secundarios independientes del presentador (p. ej. solo el portátil o una mano tocando una tarjeta glassmorphism). |
| **Colorimetría Dark-Neón y Switch `LUTS` Vivo** | `npx hyperframes media-treatment` (`data-color-grading`) animando `--hf-color-grading-lut-intensity`, `--hf-color-grading-bloom` y `--hf-color-grading-exposure` con GSAP | — |
| **Rayos X, Texto Curvo Orbital, Bloom, Placas CRT y UI 2.5D** | 100% nativo en HyperFrames con SVG `<textPath>`, filtros SVG `<feGaussianBlur>`, capas CSS 3D (`perspective` + GSAP `rotationX`/`rotationY`), scanlines y timelines `window.__timelines` | Usar **`video_edit_threejs`** si la escena requiere cámara 3D real con DoF físico GPU, mallas/dados 3D giratorios o cintas de luz volumétricas WebGL/WebGPU alrededor del cuerpo. |
| **Tracking Planar (`Corner Pin`) en Laptops / Móviles** | Animación por keyframes de homografía (`matrix3d` / GSAP `rotationX/Y/Z` + `skewX/Y`) para planos de cámara estables o semiestáticos | Usar **`davinci-resolve-mcp`** (`PlanarTracker` + `CornerPositioner`) cuando el presentador gira la muñeca o la pantalla rota agresivamente en 3D con desenfoque de movimiento óptico. |
| **Transcripción por Palabra y Beat Grid** | `npx hyperframes transcribe assets/presenter.mp4 --json` y `npx hyperframes beats --json` | — |
| **Diseño Sonoro Táctil y Mezcla** | `npx hyperframes media-use resolve --type sfx`, `npx hyperframes normalize-audio --lufs=-16 --write` | Usar **`earshot`** / **`real-sfx`** para sintetizar, auditar y afinar zaps eléctricos de Rayos X, whooshes con cola sub-grave y clics mecánicos del switch `LUTS`. |

---

## 3. Tabla Cuantitativa de Física, Tiempos (Frames @ 30fps / ms) y Capas

Todos los valores corresponden exclusivamente a las composiciones VFX finales editadas a `1080×1920`, `30 fps` (`33.33 ms/frame`):

| Efecto VFX Final | Duración (f / ms) | Stagger / Cadencia | Curva Física (`cubic-bezier` / GSAP) | Blur / Glow / Óptica | Modo de Fusión y Capas Z |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Strobe Rayos X + Flashes Silueta Blanca** | `1–2 f` (`33–67 ms`) por pulso | Doble pulso en `f3–4`, `f6–7`, `f8`, `f9` | `steps(1)` (corte discreto tipo *Hold*) | Glow rojo `#DC2626` (`18–32 px`) + núcleo `#FF4E00` | `Z:10` Cortina `#520008` → `Z:20` Silueta `#050508` + Rayos X (`Screen`/`Add`) → `Z:25` Flash `#FFFFFF` |
| **Texto Curvo Orbital (`<textPath>`)** | `6–9 f` (`200–300 ms`) entrada + deriva continua | `3–4 f` (`100–133 ms`) entre arcos | `cubic-bezier(0.34, 1.56, 0.64, 1)` / `back.out(1.5)` | Motion blur radial/direccional `12 px → 0 px` + glow rojo `#DC2626` o blanco | `Z:18` arco trasero tras cabeza → `Z:22` silueta → `Z:30` arcos frontales en pecho |
| **Titular Bloom Neón (`EMPEZAR / DE CERO`)** | `7–8 f` (`233–267 ms`) | `3 f` (`100 ms`) línea 1 → línea 2 | `cubic-bezier(0.25, 1, 0.5, 1)` / `power4.out` | Barrido `blur(18px → 0px)`; doble bloom dorado `#FACC15` (`28px / 72px`) y blanco (`24px / 64px`) | `Z:10` Fondo estudio cálido → `Z:15` Línea 1 tras cabeza → `Z:22` Cutout sujeto → `Z:30` Línea 2 frontal |
| **Transición Burn + Invert Flash + Glitch** | `12 f` (`400 ms`) total (`3f` burn + `1f` invert + `1f` glitch + `7f` settle) | Secuencial sin solapamiento | Burn orgánico `power2.in`; flashes `steps(1)` | Borde quemado `#FACC15` sobre `#DC2626`; `invert(1) hue-rotate(180deg)` + `blur(24px)` en `1 f` | `Z:45` Máscara orgánica → `Z:50` Capa ajuste `Invert` / desplazamiento RGB |
| **Placa Negra CRT Scanlines + RGB Shift** | `6 f` (`200 ms`) palabra 1; `10 f` (`333 ms`) revelación granular | `4–7 f` (`133–233 ms`) entre golpes | `cubic-bezier(0.22, 1, 0.36, 1)` / `power3.out` | Scanlines `3px` sólidas / `2px` sombra; aberración cromática R/B `±3 px`; erosión `blur(12px → 0px)` | `Z:1` Fondo `#000000` → `Z:20` Texto scanline + canales R/Cian en `Screen` |
| **Logo Corner Pin en Laptop + Ribbon Azul** | `6 f` (`200 ms`) pop-in icono; cambio cada `30–36 f` (`1.0–1.2 s`) | Sincronizado a cada marca nombrada | `cubic-bezier(0.34, 1.45, 0.64, 1)` / `back.out(1.45)` | `scale: 0 → 1.12 → 1.0`; ribbon azul `#3B82F6` con glow `26 px` | `Z:10` Cortina roja → `Z:18` Ribbon/texto curvo tras cabeza → `Z:25` Cutout + portátil → `Z:32` Icono Corner Pin |
| **De-blur Óptico de Impacto (Palabra Gancho)** | `5 f` (`167 ms`) | `6–10 f` (`200–333 ms`) por golpe vocal | `cubic-bezier(0.22, 1, 0.36, 1)` / `power4.out` | `blur(28px → 0px)`, `scale: 1.15 → 1.0`, `opacity: 0 → 1` | `Z:30` Capa tipográfica sobre B-roll etalonado en alto contraste |
| **Placa Neón `LUTS` + Toggle Switch** | `6 f` (`200 ms`) deslizamiento + cambio de color | `8–10 f` (`267–333 ms`) de pausa en OFF antes del clic | `back.out(1.6)` en perilla; `power3.out` en grading | Halo rojo `#DC2626` (`58 px`) tras texto `#FACC15`; anillo neón verde-blanco `#4ADE80`/`#F8FAFC` (`36 px`) | `Z:5` Fondo desaturado → `Z:8` Wash LUT cálido animado → `Z:20` Título `LUTS` → `Z:25` Switch interactivo |
| **Tarjetas UI Oscuras 2.5D + DoF Selectivo** | `12–14 f` (`400–467 ms`) entrada + deriva continua `2–4 s` | Texto frontal entra `+6 f` tras el plano UI | Cámara `sine.inOut`; texto frontal `power4.out` | Plano `rotY: -22° → -14°`, `rotX: 14° → 8°`, `rotZ: -8°`; DoF escalonado `4.5px / 1.8px / 0px`; grano `4%` | `Z:10` Chasis 2.5D con bisel dorado y reflejo diagonal → `Z:30` Titular blanco frontal con `blur(16px → 0px)` |

---

## 4. Anatomía Frame por Frame de los Efectos Clave

Cada efecto sigue una curva cinética estricta en 5 fases (**Anticipación → Impulso → Pico de velocidad + Blur/Flash → Overshoot/Settle → Salida**) para evitar el movimiento robótico o lineal:

### A. Gancho Rayos X + Flashes de Silueta + Texto Curvo Orbital
1. **Anticipación (`f0–f2` / `0–67 ms`)**: Silueta completamente negra del presentador recortada sobre cortina carmesí oscura (`#0B0A0F` → `#520008`), generando tensión visual inmediata sin texto aún asentado.
2. **Impulso (`f3–f5` / `100–167 ms`)**: Primer pulso anatómico del cerebro incandescente (`#FEF08A` → `#FF4E00` → `#DC2626`) y columna vertebral dentro de la máscara de silueta (`scale: 0.92 → 1.0`).
3. **Pico de velocidad + Blur/Flash (`f6–f9` / `200–300 ms`)**: Doble flash binario de silueta blanca pura (`#FFFFFF`, `1–2 f`) intercalado con el máximo brillo de Rayos X mientras los arcos tipográficos (`¿Es posible`, `hacer vídeos`, `como estos?`) entran rotando con blur direccional (`14 px`).
4. **Overshoot / Settle (`f10–f16` / `333–533 ms`)**: Los arcos tipográficos frenan con `back.out(1.4)` (`scale: 1.04 → 1.0`), el blur cae a `0 px` y el cerebro mantiene una micro-respiración lumínica (`scale: 1.0 → 1.035`).
5. **Salida (`últimos 4 f` / `133 ms`)**: Destello carmesí de transición o corte por quemado (`Burn + Invert`) sincronizado al golpe del beat.

### B. Titular Bloom Neón de Alto Contraste tras Silueta (`EMPEZAR / DE CERO`)
1. **Anticipación (`0–2 f`)**: Contraluz naranja-ámbar (`#E84A00`) enciende los bordes del estudio (softbox izquierdo + aro LED derecho) y perfila la silueta del creador con rim-light cálido.
2. **Impulso (`2–6 f`)**: La línea superior (`EMPEZAR`, `#FACC15`) entra en barrido horizontal rápido desde el lateral (`x: +260 → 0 px`) en la capa trasera (`Z:12`, detrás del recorte de cabeza).
3. **Pico de velocidad + Blur (`4–8 f`)**: La línea inferior (`DE CERO`, `#F8FAFC`) golpea al frente (`scale: 1.28 → 1.0`, `blur: 18px → 0px`) alcanzando el pico de halation óptico (`text-shadow` multicapa de `24 px` y `64 px`).
4. **Overshoot / Settle (`8–12 f`)**: Frenado magnético `power4.out` mientras la cámara empuja suavemente (`scale: 1.0 → 1.04`) aumentando la sensación de paralaje entre texto trasero, silueta y texto frontal.
5. **Salida (`últimos 3 f`)**: Corte duro o flash `Invert` de `1 f` + `Glitch` de `1 f` hacia la siguiente escena.

### C. Sándwich Z Rotoscopiado + Corner Pin en Laptop
1. **Anticipación (`0–2 f`)**: Sujeto sosteniendo el portátil en ángulo oblicuo sobre fondo carmesí; pantalla negra lista como receptor visual.
2. **Impulso (`2–5 f`)**: Una cinta luminosa azul cobalto (`#3B82F6`) y el titular curvo (`maldito loco` / nombre del software) nacen detrás del cráneo (`scale: 0.72 → 1.0`, `y: +30 → 0 px`), ocultos limpiamente por el recorte de pelo del presentador.
3. **Pico + Pop-in (`5–8 f`)**: El icono de aplicación (`Ae`/`Pr`) hace pop-in sobre el plano de la pantalla mediante matriz `Corner Pin` (`scale: 0 → 1.12`, glow `#3B82F6`).
4. **Overshoot / Settle (`8–12 f`)**: El icono rebota al `1.0` (`back.out(1.45)`) y permanece pegado al plano del portátil durante `~1.0 s` antes del siguiente intercambio de app.
5. **Salida (`2 f`)**: Contracción rápida (`scale: 1.0 → 0`, `power2.in`) o corte directo al próximo software.

### D. Placa Neón `LUTS` + Toggle Switch con Activación de Grading
1. **Anticipación (`0–9 f` / `0–300 ms`)**: Escena encuadrada en letterbox `#0B0A0F` con fondo frío/desaturado (`LUT = 0`), título `LUTS` en amarillo `#FACC15` con halo rojo contenidoy toggle en posición **OFF** (izquierda).
2. **Impulso (`9–12 f`)**: La perilla blanca (`knob`) acelera hacia la derecha (`x: 0 → +108 px`) mientras se dispara un clic mecánico nítido.
3. **Pico + Halo (`12–15 f`)**: El contorno del switch enciende un bloom blanco-esmeralda (`#4ADE80` / `#F8FAFC`), una onda de luz circular se expande y `--hf-color-grading-lut-intensity` salta de `0 → 1`, tiñendo la escena con calidez carmesí-dorada y disparando el halo rojo detrás de `LUTS`.
4. **Overshoot / Settle (`15–20 f`)**: La perilla asienta con rebote táctil `back.out(1.6)` y la placa respira con saturación cinematográfica plena.
5. **Salida (`3 f`)**: Empuje de escala o corte seco hacia las tarjetas UI 2.5D.

### E. Tarjetas UI Oscuras 2.5D con Profundidad de Campo (DoF) + Barrido Frontal
1. **Anticipación (`0–2 f`)**: Fondo obsidiana con derrame lateral ámbar (`#FACC15`) y cobalto (`#3B82F6`).
2. **Impulso (`2–10 f`)**: El chasis de tarjetas UI oscuras con bisel metálico dorado entra rotando en perspectiva (`rotationY: -32° → -20°`, `rotationX: 20° → 13°`, `rotationZ: -11° → -7°`, `y: +120 → -15 px`).
3. **Pico + Barrido Frontal (`6–13 f`)**: El titular blanco frontal (`CON UN MÉTODO PRO`) cruza desde la izquierda con motion blur direccional (`blur: 14px → 0px`, `x: -180 → 0 px`) mientras el reflejo especular diagonal barre la superficie del cristal UI.
4. **Overshoot / Settle (`13–36 f`)**: El bloque UI mantiene un paneo/deriva lenta (`sine.inOut`) con **DoF selectivo** (tarjetas centrales nítidas a `0 px`, superiores e inferiores desenfocadas a `1.8–4.5 px`).
5. **Salida (`3 f`)**: Corte limpio o desvanecimiento a negro `#0B0A0F` al finalizar el cierre CTA.

---

## 5. Flujo Paso a Paso en HyperFrames + HeyGen (Ruta Principal)

### Paso 1 — Inicializar Proyecto y Preparar Media
```bash
# 1. Crear proyecto limpio sin sobrescribir skills
npx hyperframes init dark-neon-reel --skip-skills --skill=hyperframes
cd dark-neon-reel

# 2. Separar presentador y fondo limpio para el sándwich Z (texto/ribbon detrás de cabeza)
npx hyperframes remove-background assets/presenter.mp4 \
  -o assets/presenter-cutout.webm \
  --quality best \
  --background-output assets/presenter-plate.webm

# 3. Obtener timestamps exactos por palabra para sincronizar golpes tipográficos
npx hyperframes transcribe assets/presenter.mp4 --json > assets/transcript.json

# 4. (Opcional) Generar SFX, música dark trap/electrónica o B-roll oscuro vía HeyGen
npx hyperframes media-use resolve --type bgm --intent "dark electronic trap beat high energy 128 bpm" --project .
npx hyperframes media-use resolve --type sfx --intent "electric zap whoosh impact metallic switch click" --project .

# 5. Extraer grilla de beats para clavar flashes de Rayos X y cambios de escena
npx hyperframes beats --json
```

### Paso 2 — Aplicar Grading Dark-Neón y LUT Animable (`media-treatment`)
Nunca apliques filtros CSS sobre etiquetas `<video>` reales; utiliza `media-treatment` para fijar el look base y animar el encendido de LUTs en el timeline:
```bash
# Analizar exposición y colorimetría del plano base
npx hyperframes media-treatment --selector '#plate-bg' --analyze --json

# Aplicar look oscuro cinematográfico de alto contraste + bloom controlable por CSS custom properties
npx hyperframes media-treatment --selector '#plate-bg' \
  --grading '{"contrast":1.22,"saturation":1.14,"exposure":-0.18,"bloom":0.45,"vignette":0.42}' \
  --apply
```
En tu escena de switch `LUTS`, inicializa `--hf-color-grading-lut-intensity: 0; --hf-color-grading-bloom: 0.15;` en el estilo inline del video y anímalos en 6 frames (`0.20 s`) junto al desplazamiento de la perilla:
```js
tl.to("#plate-bg", {
  "--hf-color-grading-lut-intensity": 1,
  "--hf-color-grading-bloom": 1.35,
  duration: 0.20,
  ease: "power3.out"
}, 2.82);
```

### Paso 3 — Arquitectura de Proyecto (`index.html` + `compositions/*.html`)
- **`index.html` (Raíz `1080×1920`)**: declara `data-composition-variables` (colores de marca `#0B0A0F`, `#DC2626`, `#FACC15`, `#3B82F6` y textos editables), monta los hosts de escena (`data-composition-src="compositions/demo.html"`, `data-track-kind="graphics"`) y registra `window.__timelines["main"] = gsap.timeline({ paused: true })`.
- **`compositions/demo.html` (Subcomposición)**:
  - Envuelve `<style>`, `<div id="root" data-composition-id="demo" ...>` y `<script>` dentro de `<template>...</template>`.
  - Estiliza el contenedor raíz como `#root { position: absolute; inset: 0; overflow: hidden; }` con un hijo full-bleed para el color de fondo.
  - Usa exclusivamente fuentes bundled (`Archivo Black`, `Montserrat`, `Inter`, `Space Mono`, `JetBrains Mono`) y `tl.fromTo(...)` / `tl.set(...)` (sin CSS `transform` en nodos animados por GSAP, sin `Math.random()`, sin `Date.now()`, sin `repeat: -1`).
  - Para desvanecer un `<video>` cutout (`presenter-cutout.webm`), envuélvelo en un `<div>` sin `data-start` y anima la `opacity` del wrapper; mantén ambos videos (`plate` y `cutout`) con el mismo `data-start="0"` y `data-media-start="0"`.

### Paso 4 — Proyecto Ejecutable Incluido (Demo Vertical `1080×1920`, `5.0 s`, `30 fps`)
Este skill incluye un proyecto HyperFrames 100% funcional con los 4 beats característicos (Rayos X + texto curvo orbital, titular bloom `EMPEZAR DE CERO` tras silueta, placa `LUTS` con toggle switch luminoso y tarjetas UI oscuras 2.5D con DoF):

- Proyecto ejecutable: [`examples/hyperframes-example/index.html`](./examples/hyperframes-example/index.html)
- Escena principal (4 beats): [`examples/hyperframes-example/compositions/demo.html`](./examples/hyperframes-example/compositions/demo.html)
- Configuración HyperFrames: [`examples/hyperframes-example/hyperframes.json`](./examples/hyperframes-example/hyperframes.json)

```bash
# Validar contrato, lint, layout y contraste (0 errores)
cd examples/hyperframes-example
npx hyperframes check --no-craft --json

# Inspeccionar los 4 beats asentados (0.6s, 1.8s, 3.2s, 4.5s)
npx hyperframes snapshot --at 0.6,1.8,3.2,4.5

# Abrir vista previa interactiva (Studio / desktop app)
npx hyperframes preview

# Render final en MP4 1080x1920 @ 30fps
npx hyperframes render --quality delivery -o dark-neon-demo.mp4
```

---

## 6. Equivalencia Rápida en DaVinci Resolve Fusion y After Effects

| Componente VFX | DaVinci Resolve / Fusion (`davinci-resolve-mcp`) | Adobe After Effects |
| :--- | :--- | :--- |
| **Rotoscopia y Sándwich Z** | `MagicMask` (Studio) o `Polygon` + `MatteControl` separando sujeto sobre `Text+` intermedio y `MediaIn` de fondo | Duplicar clip + **Roto Brush 3.0** (modo Best Quality + Refine Edge en cabello) sobre la capa tipográfica intermedia |
| **Rayos X + Flashes Blancos** | Overlay anatómico en modo `Screen` dentro de la máscara `MagicMask` + `SoftGlow` (`Gain 1.8`, `Size 18`); `Background` `#FFFFFF` con `Blend` en keyframes `Step In` (`1–2 f`) | Capa anatómica con `Alpha Track Matte` del Roto Brush en modo `Screen` + `Deep Glow` rojo/naranja; duplicado con efecto `Fill (#FFFFFF)` y `Opacity` en keyframes `Hold` |
| **Titular Bloom Neón** | `Text+` + doble `SoftGlow` en paralelo (paso 1 núcleo estrecho `#FACC15`, paso 2 halo amplio `#DC2626`) + `DirectionalBlur` animado `0.04 → 0` en `7 f` | Texto Bold Italic + doble `Glow` / `Deep Glow` (`Threshold 45%`, `Radius 28` y `85`) + `Motion Blur` (`Shutter Angle 240°`) o `Directional Blur` |
| **Corner Pin sobre Laptop** | `PlanarTracker` (modo `Corner Pin`, `Hybrid Point/Area`) alimentando el icono del software + `Transform` con curva `Spline` overshoot (`0 → 1.12 → 1.0`) | **Track in Mocha AE** → exportar **Corner Pin** al precomp del logo + expresión de rebote elástico en `Scale` |
| **Placa CRT Scanlines** | `Text+` como máscara de `Grid` horizontal (`Y = 3px`) → `ChannelBooleans`/`PrismBlur` (`R +0.002`, `B -0.002`) → `FastNoise` en luma matte | `Venetian Blinds` (`Completion 35%`, `Dir 90°`, `Width 6px`) + `Shift Channels` (`±3px` R/B) + `Fractal Noise` animado como `Luma Matte` |
| **UI Oscura 2.5D + DoF** | `ImagePlane3D` (`RotY -22°`, `RotX 14°`) → `Merge3D` → `Camera3D` → `Renderer3D` (`Depth of Field ON`) → `FilmGrain (4%)` + `KeyStretcher` al cierre | Capa UI en modo **3D Layer** + `Camera 35mm` (`DoF ON`, `Aperture 45px`, `Blur Level 120%`) emparentada a `Null_Cam` con `posterizeTime(12); wiggle(0.8, 12);` |

> Recetas completas de código HyperFrames, grafo `GroupOperator` + `KeyStretcher` para Fusion y expresiones/hoja de keyframes de After Effects en [`references/forensic-breakdown-and-recipes.md`](./references/forensic-breakdown-and-recipes.md).

---

## 7. Diseño Sonoro (SFX), Anti-Patrones y Checklist de QA Visual

### Mapa de Diseño Sonoro Sincronizado (SFX)

| Evento Visual | Ventana / Cadencia | Textura Sonora Recomendada | Nivel / Mezcla (`LUFS`) |
| :--- | :--- | :--- | :--- |
| **Flashes de silueta + Rayos X** | `f3–f9` (`100–300 ms`) | *Sub-bass boom* de arranque + doble *electrical zap / camera shutter* seco | `-8 dB` pico bajo voz principal (`-16 LUFS` master) |
| **Barrido Bloom (`EMPEZAR DE CERO`)** | `f168–f175` (`7 f`) | *Low-mid cinematic swoosh* con cola filtrada en graves | `-10 dB`, ducking rápido del beat `-3 dB` |
| **Transición Burn + Invert + Glitch** | `12 f` (`400 ms`) | *Short fire/tape riser* (`3 f`) + *digital glitch snap* (`1 f`) + *impact hit* | `-6 dB` transitorio limpio, sin clipping |
| **Placa CRT (`ES POR ELLO` / `Y NO ESTARÁS`)** | Golpe por palabra (`4–7 f`) | *Staccato bass thuds* / *CRT static burst* con silencio breve del beat (`150 ms`) | `-9 dB` para abrir dramatismo antes del bloque |
| **Pop-in Iconos Corner Pin** | Cada `~1.0–1.2 s` (`6 f`) | *UI glass pop / crisp blip* con afinación ascendente ligera (`+2 semitonos` por app) | `-12 dB` pegado al frame exacto de `scale = 1.0` |
| **Toggle Switch `LUTS`** | Exacto en `f0` del deslizamiento (`6 f`) | *Mechanical tactile switch click* + *warm shimmering swell* de `300 ms` | `-9 dB` clic seco + `-14 dB` shimmer |
| **Entrada UI 2.5D + Título Frontal** | `6–7 f` (`200–233 ms`) | *Sharp air whoosh* + *glass slide* sutil al girar el plano 3D | `-11 dB` |

### Anti-Patrones Prohibidos
- **Nunca usar fondos grises planos o estética corporativa lavada**: el glow neón y el bloom pierden su física óptica si el fondo no cae a sombras profundas (`#0B0A0F` o carmesí oscuro `#2A0206`).
- **Nunca aplicar `transform:` en CSS sobre elementos animados por GSAP**: rompe la búsqueda determinista por frame en HyperFrames (`gsap_css_transform_conflict`). Define siempre el estado inicial dentro de `tl.fromTo(...)` o `tl.set(...)`.
- **Nunca pegar textos detrás de la cabeza sin limpiar bordes de rotoscopia**: un halo grisáceo o recorte tosco arruina el sándwich Z; usa `--quality best` en `remove-background` y añade un sutil rim-light cálido/azul en el contorno del sujeto.
- **Nunca abusar de blurs uniformes en tarjetas 2.5D**: el DoF real tiene un plano focal nítido (centro de lectura) y desenfoque progresivo hacia arriba/abajo; desenfocar todo igual vuelve ilegible la UI.
- **Nunca dejar un beat en negro o a medio fade en los puntos de impacto**: las entradas deben completarse en `5–8 frames` (`167–267 ms`) para mantener retención nerviosa y energía constante.
- **Nunca usar `Math.random()`, `Date.now()` ni `repeat: -1`** en HyperFrames: destruye el determinismo frame-by-frame del render.

### Checklist de QA Visual Antes de Entregar
- [ ] `npx hyperframes check --no-craft --json` devuelve **0 errores** (sin conflictos GSAP/CSS, sin fuentes faltantes, sin violaciones de contraste WCAG AA en textos primarios).
- [ ] Todos los titulares primarios permanecen dentro del área segura vertical (`x: 90–990 px`, `y: 220–1580 px`) y los elementos decorativos superpuestos declaran `data-layout-ignore` o `data-layout-allow-overlap`.
- [ ] Inspección visual de snapshots (`npx hyperframes snapshot --at 0.6,1.8,3.2,4.5`) confirmando que cada beat aterriza nítido, equilibrado y con jerarquía clara (Rayos X legible, bloom dorado/blanco sin quemar letras, switch `LUTS` en estado ON luminoso, plano 2.5D con DoF progresivo y titular frontal nítido).
- [ ] El bloom neón conserva el color del núcleo legible (`#FACC15` o `#F8FAFC`) rodeado por halation saturado (`#DC2626` / `#FF4E00` / `#3B82F6`), sin lavar las sombras base `#0B0A0F`.
- [ ] Audio mezclado a `-16 LUFS` integrados (`normalize-audio`) con cada flash, switch y pop-in amarrado al frame exacto.

---

## Referencias Técnicas Profundas
- Desglose forense frame a frame (exclusivo de los efectos VFX finales) + recetas multi-escena completas de HyperFrames, nodos Fusion (`GroupOperator` + `KeyStretcher`) y expresiones de After Effects: **[`references/forensic-breakdown-and-recipes.md`](./references/forensic-breakdown-and-recipes.md)**.
---

## Personalización de Marca, Tipografía y Sonorización Real (+5.25M SFX)

> [!IMPORTANT]
> **Paleta 100% Personalizable por Marca:** Los códigos Hex mostrados en la galería provienen del video de referencia original y sirven **solo como punto de partida**. Cuando apliques este skill con la carpeta de marca de un cliente, reemplaza SIEMPRE las variables `data-composition-variables` y `:root` (`--brandBg`, `--brandSurface`, `--brandAccent`, `--brandInk`) por los colores exactos de la marca manteniendo intactas las curvas físicas, tiempos en frames y arquitectura de efectos.

- **Tipografía sin límites en HyperFrames:** Puedes usar cualquiera de las **17 fuentes bundled** por nombre directo (`Inter`, `Montserrat`, `Outfit`, `Nunito`, `Poppins`, `Roboto`, `Open Sans`, `Lato`, `Archivo Black`, `Oswald`, `League Gothic`, `Playfair Display`, `EB Garamond`, `JetBrains Mono`, `Space Mono`, `IBM Plex Mono`, `Source Code Pro`) **o cualquier tipografía corporativa/custom** (`.woff2`, `.ttf`, `.otf`) colocándola en `assets/fonts/` del proyecto y declarándola con `@font-face { font-family: 'MiMarca'; src: url('assets/fonts/MiMarca-Bold.woff2') format('woff2'); }`.
- **Pipeline de Sonido Real (+5.25 millones de SFX en Openverse + `earshot` + `real-sfx`):** Una vez renderizado tu clip de HyperFrames (`.mp4`), activa el skill **`video_edit_sound_effects`** para sonorizarlo con grabaciones reales (nunca beeps sintetizados):
  1. Busca 3–6 candidatos reales por cada golpe/transición/UI en Openverse (`openverse_fetch.py`, >5.25M audios CC0/CC-BY sin registro).
  2. Evalúa y recorta el mejor candidato con el MCP **`earshot`** (`rank`, `find`, `realness`).
  3. Coloca cada SFX al frame exacto y mezcla con música/voz (`-16 LUFS`, ducking automático) mediante **`real-sfx`** (`from_hyperframes.py` / `from_cues.py` → `mix.py` → `critique.py`).
