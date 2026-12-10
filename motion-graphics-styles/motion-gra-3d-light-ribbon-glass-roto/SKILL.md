---
name: motion-gra-3d-light-ribbon-glass-roto
description: >-
  Aplica el estilo visual de "Lujo Editorial: Cinta de Luz 3D Envolvente, Anillos Orbitales y UI Glassmórfica con
  Rotoscopia" (3D light ribbon, orbital rings, glassmorphism UI, Z-depth rotoscopy) para videos verticales 9:16
  de presentadores, marcas tecnológicas de lujo, creadores editoriales y demostraciones de IA. Construye un
  sándwich de profundidad Z sobre fondos arquitectónicos oscuros azulados (#090B0F) con pulso inicial de silueta
  blanca (#F8FAFC), tipografía dual-font detrás de la cabeza (Inter blanca + Playfair Display italic gigante en
  azul cobalto #1D4ED8), cintas de luz cian 3D (#38BDF8 / #60A5FA) con bloom envolviendo brazos y cintura
  (arco trasero + arco frontal), gráficas de área SVG y arcos circulares de progreso con punta blanca detrás del
  torso, y tarjetas glassmórficas frontales oscuras y claras (toggles, burbujas de comentarios, barras de búsqueda
  y ventanas de chat). Activar cuando el usuario pida estética de lujo editorial con cintas luminosas 3D, anillos
  orbitales alrededor de la persona, glassmorphism moderno con rotoscopia o invoque
  /motion-gra-3d-light-ribbon-glass-roto. Stack principal: HyperFrames + HeyGen (con equivalencias en DaVinci
  Resolve Fusion y After Effects).
---

# Lujo Editorial: Cinta de Luz 3D Envolvente, Anillos Orbitales y UI Glassmórfica con Rotoscopia

Sistema de dirección de arte y *motion graphics* para videos verticales (`1080×1920`, `9:16`, `30 fps`) centrados en un presentador a cámara (*talking head*) integrado en un entorno nocturno o crepuscular de alto contraste (*penthouse* / arquitectura azulada). Su firma visual combina un **sándwich de profundidad Z por rotoscopia** con cinco lenguajes sincronizados a la voz: **pulso inicial de silueta blanca IA**, **tipografía dual-font gigante parcialmente ocluida detrás de la cabeza**, **cintas de luz cian 3D y anillos orbitales con *bloom* envolviendo el torso**, **gráficas de área SVG y arcos de progreso luminosos detrás del cuerpo**, y **componentes UI glassmórficos** de doble polaridad (vidrio oscuro obsidiana y vidrio esmerilado claro) flotando en primer plano.

---

## 1. Galería de Referencia Visual (Qué estilo produce este skill)

![Style Board — Lujo Editorial: Cinta de Luz 3D Envolvente, Anillos Orbitales y UI Glassmórfica con Rotoscopia](./assets/style-board.jpg)

![Demo Renderizado en HyperFrames](./assets/hyperframes-demo-strip.jpg)

### Capturas Clave del Estilo Final

| Referencia | Archivo | Efecto Visual Documentado |
| :--- | :--- | :--- |
| **01 · Cinta de Luz 3D Cian** | [ref_01_cyan-3d-light-ribbon.jpg](./assets/ref_01_cyan-3d-light-ribbon.jpg) | Cinta luminosa cyan 3D con bloom envolviendo brazos y cintura (delante/detrás) |
| **02 · Dual-Font + Toggle Vidrio** | [ref_02_dual-font-behind-toggle.jpg](./assets/ref_02_dual-font-behind-toggle.jpg) | Tipografía dual-font (sans blanca + serif itálica gigante azul) tras sujeto + toggle vidrio |
| **03 · Comentarios + Mapa Azul** | [ref_03_comment-bubbles-map.jpg](./assets/ref_03_comment-bubbles-map.jpg) | Burbujas de comentarios glassmórficas oscuras + mapa vectorial azul tras torso |
| **04 · Anillo 3D + Google Search** | [ref_04_3d-orbital-ring-google.jpg](./assets/ref_04_3d-orbital-ring-google.jpg) | Anillo 3D azul brillante orbitando cintura + tarjeta Google Search flotante frontal |
| **05 · Gráfica SVG + Checkmarks** | [ref_05_glow-area-chart-behind.jpg](./assets/ref_05_glow-area-chart-behind.jpg) | Gráfica de área/línea SVG luminosa azul detrás del sujeto + checkmarks frontales |
| **06 · Chat Glass + Arco Progreso** | [ref_06_glass-chat-progress-arc.jpg](./assets/ref_06_glass-chat-progress-arc.jpg) | Ventana Chat glassmórfica frontal + arco circular de progreso con punta luminosa |

### Paleta Cromática Base y Tokens de Diseño

| Token CSS / Variable | Hex | Rol Visual en la Composición |
| :--- | :--- | :--- |
| `--bgObsidian` | `#090B0F` | Obsidiana editorial: fondo nocturno, paneles dark-glass (`rgba(9,11,15,0.84–0.92)`), burbujas, checks y ventana de chat |
| `--cobaltBlue` | `#1D4ED8` | Azul cobalto profundo: palabras clave gigantes en `Playfair Display Italic` detrás de la cabeza, mapa vectorial y aura base de cintas |
| `--electricBlue` | `#60A5FA` | Azul eléctrico luminoso: brillo especular en tipografía serif, cuerpo principal de anillos orbitales, relleno de gráfica y botón activo del toggle |
| `--cyanGlow` | `#38BDF8` | Cian de alto brillo: núcleo energético de cintas de luz 3D, arcos de progreso, puntos separadores y halos `feGaussianBlur` |
| `--iceWhite` | `#F8FAFC` | Blanco hielo: pulso de segmentación IA, subtítulos sans (`Inter`), filos especulares de cintas, nodos de gráfica, punta del arco y tarjetas frosted claras |

---

## 2. Cuándo Usar Este Estilo y Requisitos de Stack (HyperFrames + HeyGen)

### Casos de Uso Ideales
- **Reels, Shorts y TikToks de marcas de lujo tecnológico, SaaS premium, IA y moda editorial** con portavoz real o avatar HeyGen.
- **Lanzamientos de producto, demostraciones de flujo de trabajo y casos de impacto** donde métricas (gráficas), pruebas sociales (comentarios/checkmarks) y búsquedas en pantalla deben convivir con una estética sobria y cinematográfica.
- **Narrativas de ritmo rápido (`10–30 s`)** sin cortes bruscos de cámara: cada golpe visual entra anclado a sílabas clave mientras el sujeto permanece continuo en plano medio/americano.

### Matriz de Stack: Nativo en HyperFrames + HeyGen vs. Skills Complementarios

| Capacidad / Efecto | 100% Nativo en HyperFrames + HeyGen (Ruta Principal) | Cuándo Escalar a Skills Complementarios |
| :--- | :--- | :--- |
| **Presentador a cámara / Voz** | Clip real o avatar generado con `npx hyperframes media-use generate` (HeyGen) + timestamps por palabra con `npx hyperframes transcribe` | — |
| **Rotoscopia y placa limpia** | `npx hyperframes remove-background assets/raw.mp4 -o assets/subject_cutout.webm --quality best --background-output assets/bg_plate.webm` | Escalar a `video_edit_object_separation` (SAM 2) si hay cabello muy fino con contraluz fuerte, manos rápidas cruzando objetos o fondos muy complejos |
| **Gradación azulada editorial** | `npx hyperframes media-treatment --selector "#bg-plate" --grading '<json>' --apply` (shader Rec.709 nativo; nunca CSS `filter` sobre video) | — |
| **Tipografía dual-font, cintas 2.5D, gráfica SVG, arcos y UI glassmórfica** | 100% nativo en HyperFrames: GSAP 3.15 (`fromTo`), SVG inline (`stroke-dashoffset`, filtros `feGaussianBlur`, nodos `attr: { r }`), CSS glassmorphism (`backdrop-filter`) y fuentes bundled (`Inter`, `Playfair Display`, `Outfit`) | Escalar a `video_edit_threejs` cuando se requiera rotación orbital 3D continua `360°` con perspectiva real, `TubeGeometry`, `UnrealBloomPass` y plano *Z-occluder* WebGL |
| **Diseño sonoro (SFX y mezcla)** | Búsqueda en catálogo con `npx hyperframes media-use resolve --type sfx/bgm` + normalización `-16 LUFS` | Escalar a `earshot` / `real-sfx` para sintetizar y auditar *light-whooshes* direccionales, clics táctiles de vidrio, *shimmers* de rotoscopia y validar mezcla |
| **Tracking óptico o entrega NLE** | No requerido para cámara en trípode o micro-zoom programático en GSAP | Escalar a `davinci-resolve-mcp` cuando la cámara tenga movimiento *handheld* que exija *Planar Tracker* / *Magic Mask* nativo o entrega como plantilla `.setting` de Fusion |

---

## 3. Tabla Cuantitativa de Física, Tiempos (Frames @ 30fps / ms) y Capas

Valores medidos sobre la ejecución del video vertical editado (`1080×1920`, `30.0 fps`, `33.33 ms/frame`):

| Efecto / Beat del Video Final | Duración (`f / ms`) | Stagger | Curva CSS / GSAP Ease | Blur / Glow / Blend | Profundidad Z |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Pulso Inicial de Silueta Blanca IA** | `3f / 100 ms` (`1f` subida + `2f` caída) | — | `power2.in` → `power2.out` (triángulo rápido) | Relleno `#F8FAFC` + `feGaussianBlur` (`stdDeviation: 16`), BG `-15%` luma | `z: 21` (sobre `z: 20` sujeto) |
| **Anillo Orbital Tipográfico 3D** | `33f / 1100 ms` (`~4.5°/f`) | — | `linear` (`none`) en rotación Y continua | Profundidad dividida: mitad trasera detrás de nuca y frontal delante de hombros | `z: 10` (trasero) / `z: 30` (frontal) |
| **Cinta de Luz Cian 3D Envolvente** | `11–13f / 367–433 ms` trazado | `2f` (`67 ms`) arco trasero → frontal | `cubic-bezier(0.22, 1, 0.36, 1)` (`power3.out`) | Triple capa: aura `#1D4ED8` (`76–84 px`), cuerpo `#38BDF8/#60A5FA` (`44–46 px`), filos `#F8FAFC` (`5.5 px`), `feGaussianBlur: 20–22` | `z: 10` (espalda) / `z: 30` (cintura) |
| **Titular Dual-Font Detrás de Cabeza** | `4–8f / 133–267 ms` entrada; `4f` salida | `0–1f` bloque unido | `cubic-bezier(0.34, 1.56, 0.64, 1)` (`back.out(1.4–1.5)`) | `text-shadow` azul `#1D4ED8` (`48 px`) + borde luminoso `#60A5FA` (`2 px`) + halo cian `#38BDF8` (`40 px`) | `z: 11–12` (`Mid_Back`) |
| **Toggle Vidrio & Micro-Pill Oscura** | `8f / 267 ms` entrada (`29f` hold) | `1–2f` (`33–67 ms`) pill → toggle | `cubic-bezier(0.16, 1, 0.3, 1)` (`expo.out`) | Dark glass `rgba(9,11,15,0.78–0.86)`, `backdrop-filter: blur(16px)`, botón activo `#E2E8F0 → #60A5FA → #1D4ED8` + glow `38 px` | `z: 32–34` (`FG_Front`) |
| **Burbujas de Comentarios + Mapa Azul** | `5f / 167 ms` por burbuja; `12f` mapa | `5f` (`167 ms`) entre burbuja 1 y 2 | *Spring* (`back.out(1.6)` / `stiffness: 260, damping: 18`) | Dark glass borde `1px solid rgba(248,250,252,0.16)`; mapa `#1D4ED8` con retícula `#60A5FA` (`opacity: 0.90`) | Burbujas `z: 34` / Mapa `z: 12` |
| **Tarjeta Google Search Frosted** | `4–8f / 133–267 ms` entrada; `6f` salida | `2f` tras anillo frontal | `cubic-bezier(0.16, 1, 0.3, 1)` (`expo.out`) / `power2.in` | Light glass `rgba(248,250,252,0.94)`, `backdrop-filter: blur(16px)`, sombra `0 32px 76px rgba(0,0,0,0.62)` | `z: 35` (`FG_Front`) |
| **Gráfica de Área SVG + Nodos + Checks** | `14–18f / 467–600 ms` trazado; `10f` área | `2f` (`67 ms`) nodos; `4f` (`133 ms`) checks | Línea `power2.out`; nodos/checks `back.out(1.7–2.0)` | Línea `#F8FAFC` (`6.5 px`) + glow `#38BDF8` (`18 px`, `stdDeviation: 16`), relleno vertical `#38BDF8 → #1D4ED8 → 0%` | Gráfica `z: 12` / Checks `z: 34–35` |
| **Arco de Progreso + Chat Glass Finale** | `14–16f / 467–533 ms` arco; `11–14f` chat | `2–3f` arco → chat → esfera | Chat `expo.out`; arco `power3.out`; esfera `back.out(2.0)` + `sine.inOut` | Halo arco `#1D4ED8` (`44 px`) + `#38BDF8` (`22 px`) + núcleo `#F8FAFC` (`7 px`); chat `rgba(9,11,15,0.92)` sombra `84 px` | Arco `z: 12` / Chat `z: 35` |

---

## 4. Anatomía Frame por Frame de los Efectos Clave

Cada elemento sigue una disciplina de cinco fases (**Anticipación → Impulso → Pico de velocidad + Blur/Bloom → Overshoot/Settle → Salida**) sin rebotes infantiles ni cortes duros accidentales:

### 4.1 Sándwich Z de Rotoscopia + Pulso Inicial de Silueta Blanca
- **Anticipación (`0–1f`)**: Fondo arquitectónico (`z: 1`) establece temperatura fría azulada (`#101D2D → #090B0F`) y el sujeto recortado (`z: 20`) inicia un micro-empuje imperceptible (`scale: 1.00 → 1.03` en todo el plano).
- **Impulso y Pico (`1–3f`)**: La capa de pulso (`z: 21`, idéntica a la silueta alfa en `#F8FAFC`) asciende a `opacity: 0.92–1.00` en `1–3f` (`power2.in`) con halo blanco-cian de `16 px`, revelando visualmente el plano de segmentación IA.
- **Settle (`4–8f`)**: Cae limpiamente a `opacity: 0` (`power2.out`) justo cuando el primer titular gigante aparece detrás de la coronilla (`z: 12`), sellando la ilusión de profundidad 3D.

### 4.2 Tipografía Dual-Font Editorial Detrás de la Cabeza
- **Anticipación (`0–1f`)**: El bloque (`Inter 500` blanca arriba-izquierda + `Playfair Display Italic 700` gigante `#1D4ED8` debajo) parte en `scale: 0.84`, `y: +26 px`, `opacity: 0`.
- **Impulso y Pico (`2–6f`)**: Asciende velozmente detrás de la cabeza (`z: 11–12`), de modo que los ascendentes y extremos laterales de la serif sobresalen a ambos lados del cabello mientras el centro queda ocluido por la cabeza.
- **Overshoot / Settle (`6–9f`)**: Rebote mínimo (`back.out(1.4–1.5)`) que asienta el peso tipográfico con halo azul `#60A5FA` sin tapar el rostro.
- **Salida (`4–5f`)**: Retirada vertical sutil (`y: -22 px`, `scale: 0.95`, `opacity: 0`, `power2.in`) `2f` antes del beat siguiente.

### 4.3 Cinta de Luz Cian 3D Envolvente y Anillo Orbital (Split Trasero / Frontal)
- **Anticipación (`0–1f`)**: El arco trasero (`z: 10`) aparece con `opacity: 0 → 1` saliendo desde el flanco izquierdo detrás de los hombros.
- **Impulso (`1–6f`)**: `stroke-dashoffset` barre rápidamente detrás de la espalda hasta el punto de tangencia derecho (`power3.out`).
- **Pico de velocidad + Bloom (`4–10f`)**: `2f` antes de completar la curva trasera, el arco frontal (`z: 30`) toma el relevo exactamente en la misma tangente y cruza **por delante de la cintura** con máxima anchura (`46 px` + aura `84 px`), filos especulares `#F8FAFC` y *bloom* intenso (`stdDeviation: 22`).
- **Settle y Salida (`10–35f`)**: La hélice sostiene su resplandor abrazando al sujeto mientras emerge la tarjeta Google Search frontal, y se disuelve al unísono en `5f` (`power2.in`).

### 4.4 Gráfica de Área SVG Detrás del Torso + Arco de Progreso con Esfera Blanca
- **Anticipación (`0–2f`)**: El arco semicircular de hombro (`z: 12`) abre el escenario espacial detrás de la persona.
- **Impulso y Pico (`2–14f`)**: La polilínea blanca-cian (`#F8FAFC` + `#38BDF8`) se traza de izquierda a derecha detrás de la cintura (`stroke-dashoffset`, `power2.out`), mientras el degradado vertical de área hace `fade-in` debajo de la curva.
- **Overshoot / Settle (`6–18f`)**: Los nodos blancos brotan secuencialmente (`stagger: 2f`, `attr: { r }` con `back.out(2.0)` para cero deriva de coordenadas) acompañados por las dos píldoras dark-glass frontales (`✓`). En el beat final, el arco circular tras el hombro derecho culmina encendiendo una esfera blanca incandescente con respiración sinusoidal lenta (`sine.inOut`) sobre la ventana de chat frontal.

---

## 5. Flujo Paso a Paso en HyperFrames + HeyGen (Ruta Principal)

### Paso 1: Preparar proyecto, rotoscopia IA, transcripción y grade del fondo

```bash
# 1. Inicializar proyecto HyperFrames vertical
npx hyperframes init editorial-ribbon-reel --skip-skills --skill=hyperframes
cd editorial-ribbon-reel

# 2. (Opcional) Generar presentador HeyGen o buscar BGM/SFX editoriales
npx hyperframes media-use resolve --type bgm --intent "sleek minimal luxury tech pulse electronic" --project .

# 3. Separar sujeto rotoscopeado con canal alfa + placa de fondo limpia
npx hyperframes remove-background assets/presenter_raw.mp4 \
  -o assets/subject_cutout.webm \
  --quality best \
  --background-output assets/bg_plate.webm

# 4. Transcribir con tiempos exactos por palabra para anclar cada beat a la locución
npx hyperframes transcribe assets/presenter_raw.mp4 --json > assets/transcript.json

# 5. Gradación nocturna azulada del fondo real (nunca usar CSS filter sobre <video>)
npx hyperframes media-treatment \
  --selector "#bg-plate" \
  --grading '{"adjustments":{"temperature":-0.26,"exposure":-0.18,"contrast":0.2,"saturation":-0.08},"details":{"vignette":0.34,"blur":0.1}}' \
  --apply --json
```

### Paso 2: Arquitectura de `index.html` y `compositions/*.html` (Contrato HyperFrames)

- Declara los tokens cromáticos y textos editables en `index.html` mediante `data-composition-variables='[...]'` (`bgObsidian`, `cobaltBlue`, `electricBlue`, `cyanGlow`, `headlineKicker`, `headlineWord`, `searchQuery`).
- Monta las escenas como hosts (`data-composition-src`, `data-track-kind="graphics"`) con el mismo `id` en host, `#root` de la subcomposición y clave `window.__timelines["<id>"]`.
- Dentro de cada subcomposición en `compositions/*.html`:
  - Envuelve `<style>`, `<div id="root">` y `<script>` dentro de `<template>...</template>`.
  - Estila la raíz con `#root { position: absolute; inset: 0; overflow: hidden; }`.
  - Usa exclusivamente `tl.fromTo(...)` (nunca `tl.from()` ni CSS `transform` sobre elementos animados por GSAP) y cero `Math.random()` / `Date.now()` / `repeat: -1`.
  - Utiliza únicamente fuentes bundled (`Inter`, `Playfair Display`, `Outfit`) y `attr: { r }` para animar nodos SVG circulares sin deriva.

### Paso 3: Proyecto Ejecutable de Referencia Incluido

Este skill incluye una demo completa y verificada de **`5.0 s` (`1080×1920`, `30 fps`)** implementando los 4 beats característicos sobre silueta SVG rotoscopeada en:
- **[examples/hyperframes-example/index.html](./examples/hyperframes-example/index.html)** (subcomposición en [compositions/demo.html](./examples/hyperframes-example/compositions/demo.html) y configuración en [hyperframes.json](./examples/hyperframes-example/hyperframes.json)).

```bash
# Validar linter, runtime, layout y contraste WCAG AA (0 errores)
cd examples/hyperframes-example
npx hyperframes check --no-craft --json

# Abrir vista previa interactiva con variables editables
npx hyperframes preview

# Renderizar video vertical final 1080x1920 @ 30fps
npx hyperframes render --output out/editorial-ribbon-demo.mp4
```

---

## 6. Equivalencia Rápida en DaVinci Resolve Fusion y After Effects

- **DaVinci Resolve Fusion**:
  - Extrae al sujeto con `MagicMask1` (*Better*, *Refine Edge Blur* `1.5`, *Clean Plate ON*) y bifurca su salida hacia un `Background` blanco (`#F8FAFC`) para el pulso de `3f` (`Blend: 0 → 1 → 0`) y hacia `Merge_Subject`.
  - Coloca `Text+` dual-font, la mitad trasera de la cinta (`Polygon` + `SoftGlow Gain 2.2`) y la gráfica (`Polyline WriteOn`) **antes** de `Merge_Subject`; coloca el tramo frontal de la cinta (`DirectionalBlur` + `SoftGlow`) y las tarjetas glassmórficas (`Blur 16 px` recortado por `Rectangle` sobre el fondo) **después** de `Merge_Subject`.
  - Encapsula el bloque en un `GroupOperator` con `InstanceInput` y cierra con `KeyStretcher` para estirar libremente la duración en la página Edit.
- **Adobe After Effects**:
  - Orden estricto de capas: `UI_GLASS_FRONT` (con `Adjustment Layer` `Gaussian Blur 28 px` en `Alpha Matte`) → `RIBBON_FRONT` (`Trim Paths` + `Deep Glow` / `CC Cylinder: Outside`) → `SUBJECT_ROTO_PULSE` (`Fill #F8FAFC` en `3f`) → `SUBJECT_ROTO` (`Roto Brush 3.0`, *Feather* `2 px`, *Shift Edge* `-8%`) → `RIBBON_BACK` (`CC Cylinder: Inside`) → `CHART_AREA_BEHIND` → `TITLES_BEHIND_SUBJECT` → `BG_PENTHOUSE_GRADE`.
  - Configura *Speed Graph* al `85%` de *Incoming Influence* para entradas *Expo Out* de tarjetas vidrio y `75%` con expresión de rebote amortiguado para titulares y checks.

*(Consulta grafos completos, código `.setting` Lua y expresiones exactas en [references/forensic-breakdown-and-recipes.md](./references/forensic-breakdown-and-recipes.md)).*

---

## 7. Diseño Sonoro (SFX), Anti-Patrones y Checklist de QA Visual

### Diseño Sonoro Recomendado (`-16 LUFS`, `earshot` / `real-sfx` / catálogo HyperFrames)
- **Pulso de segmentación (`0.03–0.27 s`)**: *Digital shimmer / glass scan* agudo y corto (`-18 dB`) que justifica el destello blanco de la silueta.
- **Cinta de luz 3D y anillo orbital**: *Airy light-whoosh* filtrado con barrido estéreo izquierda→derecha en el pico frontal (`-14 dB`), nunca un *boom* pesado de tráiler.
- **Toggle vidrio, burbujas de comentarios y checks `✓`**: *Soft tactile glass clicks* y *micro-pops* cristalinos (`-16 dB`) sincronizados al frame exacto de entrada (`stagger: 4–5f`).
- **Gráfica SVG y arco de progreso final**: *Subtle rising chime* / *electronic tick* sutil al trazarse la curva y resolución armónica limpia al asentarse la tarjeta de chat.
- **Base musical (`BGM`)**: Electrónica minimalista editorial (`108–118 BPM`) con *ducking* automático `-12 dB` bajo la voz principal.

### Anti-Patrones Prohibidos
1. **Romper el sándwich Z**: poner los titulares gigantes `#1D4ED8`, la gráfica de área o el arco de progreso **delante** de la cara del presentador destruye el efecto editorial.
2. **Costura visible en la cinta 3D**: desconectar el ángulo o grosor del arco trasero (`z: 10`) respecto al arco frontal (`z: 30`) delata el truco; ambos deben compartir tangente, gradiente y solape de `2f`.
3. **Colores neón saturados o multicolores ajenos a la paleta**: evitar verdes neón, magentas agresivos o sombras sucias; fuera del logotipo puntual de Google Search, todo el sistema respira dentro de `#090B0F`, `#1D4ED8`, `#60A5FA`, `#38BDF8` y `#F8FAFC`.
4. **Glassmorphism ilegible**: tarjetas translúcidas sin contraste suficiente sobre ropa clara o sin borde especular `1–1.5 px` (`rgba(248,250,252,0.18–0.22)`).
5. **Deriva de nodos SVG o conflictos CSS/GSAP**: nunca mezclar CSS `transform` con tweens GSAP ni escalar grupos `<g>` filtrados sin anclar el centro; usar `attr: { r }` en nodos circulares y `fromTo` determinista.

### Checklist de QA Visual antes de Entregar
- [ ] `npx hyperframes check --no-craft --json` reporta `0` errores de lint, runtime, layout y contraste WCAG AA.
- [ ] El pulso inicial de silueta blanca dura `~3f` (`100 ms`) y desaparece por completo antes de que el primer titular se asiente.
- [ ] La tipografía dual-font (`Inter` + `Playfair Display Italic` `#1D4ED8`) queda parcialmente ocluida detrás de la cabeza manteniendo lectura instantánea de los extremos.
- [ ] La cinta de luz 3D cian pasa de forma continua detrás de hombros (`z: 10`) y delante de la cintura (`z: 30`) con núcleo blanco `#F8FAFC` y *bloom* limpio.
- [ ] La gráfica de área SVG y el arco circular de progreso se dibujan detrás del torso con todos los nodos blancos y la esfera final centrados al píxel sobre los vértices.
- [ ] Todas las tarjetas glassmórficas frontales (toggle, burbujas, Google Search, checks y chat) presentan contraste nítido y bordes especulares limpios.

---

**Referencia Técnica Completa:** [references/forensic-breakdown-and-recipes.md](./references/forensic-breakdown-and-recipes.md)
---

## Personalización de Marca, Tipografía y Sonorización Real (+5.25M SFX)

> [!IMPORTANT]
> **Paleta 100% Personalizable por Marca:** Los códigos Hex mostrados en la galería provienen del video de referencia original y sirven **solo como punto de partida**. Cuando apliques este skill con la carpeta de marca de un cliente, reemplaza SIEMPRE las variables `data-composition-variables` y `:root` (`--brandBg`, `--brandSurface`, `--brandAccent`, `--brandInk`) por los colores exactos de la marca manteniendo intactas las curvas físicas, tiempos en frames y arquitectura de efectos.

- **Tipografía sin límites en HyperFrames:** Puedes usar cualquiera de las **17 fuentes bundled** por nombre directo (`Inter`, `Montserrat`, `Outfit`, `Nunito`, `Poppins`, `Roboto`, `Open Sans`, `Lato`, `Archivo Black`, `Oswald`, `League Gothic`, `Playfair Display`, `EB Garamond`, `JetBrains Mono`, `Space Mono`, `IBM Plex Mono`, `Source Code Pro`) **o cualquier tipografía corporativa/custom** (`.woff2`, `.ttf`, `.otf`) colocándola en `assets/fonts/` del proyecto y declarándola con `@font-face { font-family: 'MiMarca'; src: url('assets/fonts/MiMarca-Bold.woff2') format('woff2'); }`.
- **Pipeline de Sonido Real (+5.25 millones de SFX en Openverse + `earshot` + `real-sfx`):** Una vez renderizado tu clip de HyperFrames (`.mp4`), activa el skill **`video_edit_sound_effects`** para sonorizarlo con grabaciones reales (nunca beeps sintetizados):
  1. Busca 3–6 candidatos reales por cada golpe/transición/UI en Openverse (`openverse_fetch.py`, >5.25M audios CC0/CC-BY sin registro).
  2. Evalúa y recorta el mejor candidato con el MCP **`earshot`** (`rank`, `find`, `realness`).
  3. Coloca cada SFX al frame exacto y mezcla con música/voz (`-16 LUFS`, ducking automático) mediante **`real-sfx`** (`from_hyperframes.py` / `from_cues.py` → `mix.py` → `critique.py`).
