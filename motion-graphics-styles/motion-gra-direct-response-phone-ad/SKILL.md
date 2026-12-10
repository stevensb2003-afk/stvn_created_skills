---
name: motion-gra-direct-response-phone-ad
description: >-
  Reproduce el estilo visual de "Anuncio Direct-Response sobre B-Roll: Titulares 3D,
  Cronómetro HUD y Flujos de iPhone 2.5D" (direct-response vertical video ad, 9:16 1080x1920 @ 30fps)
  sobre metraje real de obra o servicio local: titulares gigantes condensados con gradiente azul
  y relieve metálico, flashes carmesí de 1 frame, mockups de iPhone en perspectiva 2.5D con llamada
  entrante y cascada escalonada de burbujas WhatsApp, visor HUD de cronómetro digital con esquinas
  rojas de urgencia, tarjeta blanca pattern-interrupt de alto contraste y flujo de cotizador móvil
  sobre cielo limpio. Activar cuando el usuario pida crear un anuncio vertical direct-response,
  hook de servicio local/hogar sobre B-roll, demo interactiva de app o calculadora en iPhone, o
  invoque "/motion-gra-direct-response-phone-ad".
---

# Anuncio Direct-Response sobre B-Roll: Titulares 3D, Cronómetro HUD y Flujos de iPhone 2.5D

Este skill codifica la dirección de arte, la física de movimiento a `30 fps` (`1080 × 1920`), el lenguaje tipográfico, las transiciones de impacto y las recetas de producción en **HyperFrames + HeyGen** (con equivalencias en DaVinci Resolve Fusion y Adobe After Effects) para construir anuncios verticales *direct-response* de alta conversión que alternan B-roll real con capas UI móviles 2.5D y cortes *pattern-interrupt*.

---

## 1. Galería de Referencia Visual (Qué estilo produce este skill)

![Style Board — Anuncio Direct-Response sobre B-Roll: Titulares 3D, Cronómetro HUD y Flujos de iPhone 2.5D](./assets/style-board.jpg)

![Demo Renderizado en HyperFrames](./assets/hyperframes-demo-strip.jpg)

### Capturas Individuales de Referencia

| Archivo de Referencia | Escena / Beat del Anuncio Final | Rasgo Visual Clave |
| :--- | :--- | :--- |
| [`./assets/ref_01_impact-3d-broll-title.jpg`](./assets/ref_01_impact-3d-broll-title.jpg) | Titular gigante condensado con relieve/gradiente azul sobre B-roll | `HOUSTON` ultra-condensado con degradado cielo `#38BDF8`, sombra densa, subtítulo metálico `HOMEOWNERS` y micro-iconos 3D anclados en esquinas opuestas |
| [`./assets/ref_02_iphone-incoming-call.jpg`](./assets/ref_02_iphone-incoming-call.jpg) | Mockup iPhone 2.5D con pantalla de llamada entrante y pulso de espera | Teléfono inclinado en perspectiva 2.5D sobre B-roll oscuro, avatar circular, `Calling...` con 3 puntos pulsantes y botón rojo `#DC2626` |
| [`./assets/ref_03_red-hud-timer-overlay.jpg`](./assets/ref_03_red-hud-timer-overlay.jpg) | Visor HUD de cronómetro digital con esquinas rojas y glow de urgencia | Caja translúcida ahumada enmarcada por 4 corchetes en L `#DC2626`, dígitos digitales `04:00:00` y titular bicolor (`MOST PEOPLE` blanco / `WAIT A WEEK` `#38BDF8`) |
| [`./assets/ref_04_whatsapp-cascade-25d.jpg`](./assets/ref_04_whatsapp-cascade-25d.jpg) | Cascada escalonada de burbujas de WhatsApp dentro de iPhone en ángulo | Chasis iPhone flotando sobre B-roll oscurecido con 5 burbujas verdes `#22C55E` disparadas en *stagger* rápido de `2 frames` |
| [`./assets/ref_05_white-skip-that-slam.jpg`](./assets/ref_05_white-skip-that-slam.jpg) | Tarjeta blanca pattern-interrupt a pantalla completa (`SKIP THAT`) | Corte duro a lienzo blanco `#FFFFFF` con tipografía condensada negra `#111318` entrando con punch-in rápido (`114% → 100%`) |
| [`./assets/ref_06_quote-calculator-price.jpg`](./assets/ref_06_quote-calculator-price.jpg) | Flujo interactivo de cotizador web móvil (`$5,800–$6,750`) sobre cielo azul | Fondo despejado de cielo con nubes + iPhone limpio mostrando tarjeta navy de precio instantáneo, métricas y desglose de costos |

### Paleta Cromática Base

| Muestra / Hex | Rol Funcional en el Anuncio |
| :--- | :--- |
| `#111318` | Chasis del iPhone, caja ahumada del HUD (`rgba(17,19,24,0.68)`), sombras densas y tinta negra del pattern-interrupt |
| `#DC2626` | Flashes *whip* de 1 frame (`33 ms`), corchetes de visor HUD, resplandor de urgencia y botón de colgar llamada |
| `#38BDF8` | Gradiente principal de titulares hero (`HOUSTON`), segunda línea de subtítulos de énfasis (`WAIT A WEEK`, `FIRST`, `QUOTE`) y atmósfera de cielo |
| `#22C55E` | Burbujas salientes de WhatsApp y estados de confirmación/disponibilidad (`Online`) |
| `#FFFFFF` | Lienzo *pattern-interrupt* (`SKIP THAT`), línea primaria de subtítulos, dígitos del cronómetro HUD, pantalla del cotizador y píldora CTA |

---

## 2. Cuándo Usar Este Estilo y Requisitos de Stack (HyperFrames + HeyGen)

### Casos de Uso Ideales
- **Anuncios verticales Direct-Response (Meta Ads, TikTok, Reels, Shorts)** para servicios locales, reformas del hogar, contratistas, clínicas, seguros o apps B2C con cotizador instantáneo.
- **Narrativa Problema → Agitación → Interrupción → Solución Móvil → CTA**: combina autenticidad táctil de metraje real (B-roll de campo) con la claridad persuasiva de interfaces nativas de iOS/WhatsApp/Web App.
- **Videos cortos de `15–30 s`** donde la retención en los primeros `3 s` depende de un hook local gigante y cortes de ritmo rápido cada `1.0–1.5 s`.

### Mapa de Capacidades del Stack Principal (**HyperFrames + HeyGen**)

| Capacidad | Herramienta Principal | Cuándo Usarla |
| :--- | :--- | :--- |
| **Composición, tipografía 3D-style, HUD, mockups 2.5D y animaciones GSAP** | **HyperFrames nativo** (`HTML` + `CSS` + `SVG` + `GSAP 3.15`) | 100% de las escenas tipográficas, cronómetro HUD de 7 segmentos, flashes rojos de 1 frame, cascada de WhatsApp, tarjeta blanca `SKIP THAT`, cotizador móvil y píldora CTA. |
| **Voiceover direct-response, B-roll sintético, fondos de cielo, música y SFX** | **HeyGen / HyperFrames Media** (`npx hyperframes media-use generate` y `resolve`) | Generar locución enérgica (`Voice Turbo`), cielo limpio (`--type image`), B-roll de apoyo cuando el cliente no entrega suficiente metraje y catálogo musical/SFX. |
| **Tratamiento de color, contraste y oscurecimiento sobre B-roll real** | **`npx hyperframes media-treatment`** | Bajar exposición/saturación del B-roll bajo el HUD o los mockups de iPhone (nunca aplicar CSS `filter` directamente sobre un `<video>` en HyperFrames). |
| **Separación de fondo / sándwich Z-depth con presentador** | **`npx hyperframes remove-background --quality best --background-output plate.webm`** | Cuando un presentador o portavoz de cámara deba pasar *por delante* de un titular gigante (`HOUSTON`) manteniendo el fondo limpio detrás. |
| **Sincronización exacta palabra por palabra** | **`npx hyperframes transcribe`** | Extraer timestamps exactos del audio/voiceover para clavar los cortes de subtítulos, los flashes rojos y el conteo del HUD al milisegundo. |
| **Rotaciones 3D completas de hardware con reflejos PBR** | `video_edit_threejs` *(opcional)* | Solo si el cliente exige un modelo `.glb` real de iPhone orbitando más de `±35°` o iluminación física especular en 3D real (para inclinaciones `±22°`, CSS 3D en HyperFrames basta). |
| **Rotoscopia selectiva de objetos en movimiento (manos/maquinaria)** | `video_edit_object_separation` *(opcional)* | Cuando una excavadora, herramienta o mano del B-roll deba ocluir parcialmente el titular 3D en planos handheld complejos (SAM 2). |
| **Diseño sonoro de precisión y verificación perceptual** | `earshot` / `real-sfx` *(opcional)* | Construir y auditar impactos *whip-whoosh*, tictac acelerado del cronómetro, *pops* de burbuja y *sub-thud* del corte blanco. |
| **Tracking planar/óptico avanzado o entrega Macro `.setting`** | `davinci-resolve-mcp` *(opcional)* | Cuando haya que anclar subtítulos en perspectiva a superficies de B-roll muy inestables o entregar plantillas editables para operadores de DaVinci Resolve. |

---

## 3. Tabla Cuantitativa de Física, Tiempos (Frames @ 30 fps / ms) y Capas

| Efecto / Beat del Anuncio Final | Duración (`f @ 30fps` / `ms`) | Stagger / Cadencia | Curva Física (`cubic-bezier` / GSAP) | Blur / Glow / Blend | Profundidad Z (`z-index`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Whip-Zoom de Entrada sobre B-Roll** | `4 f` / `133 ms` | Inmediato en `t = 0.000 s` | `cubic-bezier(0.16, 1, 0.3, 1)` (`power4.out`) | Desenfoque zoom/radial `38 px → 0 px` (vía `media-treatment` o capa FX) | `z: 10` (B-roll) |
| **Pop Titular Hero (`HOUSTON HOMEOWNERS`)** | `7 f` / `233 ms` (`Scale 55% → 106% → 100%`) | Subtítulo `+1 f` (`33 ms`); micro-iconos casa `+2 f` (`67 ms`) | `cubic-bezier(0.34, 1.56, 0.64, 1)` (`back.out(1.8)`) | Drop shadow denso `0 12px 28px rgba(0,0,0,0.65)`; trazo suave blanco `2 px` | `z: 20` (título), `z: 25` (iconos) |
| **Flash Carmesí Whip (Transición de Dolor)** | `1 f` / `33 ms` (pico total) + `1 f` cola | Exacto 1 frame antes de cada escena iPhone de fricción | `step` duro en entrada (`0 → 1`), decaimiento instantáneo (`1 → 0`) | Gradiente radial `#FF1A1A → #DC2626 → #111318`, `blur(8px)`, `screen`/`normal` | `z: 90` (encima de todas las escenas) |
| **Entrada iPhone 2.5D Llamada Entrante** | `8 f` / `267 ms` (`RotateY -22° → -6°`, `Scale 88% → 100%`) | Puntos `Calling...` pulsan cada `8 f` (`267 ms`) | `cubic-bezier(0.22, 1, 0.36, 1)` (`power3.out`) + deriva senoidal `±4 px / ±1.2°` | Motion blur direccional `24 px → 0 px` en entrada; sombra `0 28px 60px rgba(0,0,0,0.55)` | `z: 10` (B-roll oscuro), `z: 30` (iPhone 2.5D) |
| **Subtítulo de Corte (`DO THIS FIRST`)** | `4 f` / `133 ms` (`Scale 75% → 104% → 100%`) | Corte de B-roll sincronizado (`Scale 112% → 100%`) | `cubic-bezier(0.2, 0.9, 0.3, 1.1)` (`back.out(1.5)`) | Drop shadow duro `#0D1B2A` (`0 6px 18px`) | `z: 25` |
| **Impacto Visor HUD Cronómetro Rojo** | `4 f` / `133 ms` (`Scale 116% → 100%`) + conteo `57 f` (`1900 ms`) | Palabras `MOST` (`+0 f`), `PEOPLE` (`+1 f`), `WAIT A WEEK` (`+6 f`) | Decaimiento exponencial (`power4.out`) + incremento discreto (`Math.floor`) | Glow rojo en corchetes `#DC2626`: `42 px → 6 px`; caja fondo `rgba(17,19,24,0.68)` | `z: 10` (B-roll), `z: 25` (HUD + texto) |
| **Cascada de Burbujas WhatsApp en iPhone** | Entrada chasis `3 f` (`100 ms`); cada burbuja `4 f` (`133 ms`) | `2 f` (`67 ms`) entre burbujas (`5` burbujas en `10 f`) | `cubic-bezier(0.34, 1.45, 0.64, 1)` (`back.out(1.6)`) | Motion blur entrada `20 px → 0 px`; sombra flotante bajo chasis | `z: 10` (B-roll oscuro), `z: 30` (iPhone), `z: 35` (burbujas) |
| **Tarjeta Blanca Pattern-Interrupt (`SKIP THAT`)** | Slam `5 f` / `167 ms` (`Scale 114% → 100%`) + hold `13 f` (`433 ms`) | Corte duro inmediato sin disolvencia (`0 f`) | `cubic-bezier(0.12, 0.9, 0.2, 1)` (`power4.out`) | Sin blur ni sombra; contraste puro `#111318` sobre `#FFFFFF` (`18.7:1`) | `z: 40` (pantalla completa) |
| **Flujo Cotizador Móvil sobre Cielo Azul** | Entrada iPhone `9 f` / `300 ms` (`Y +180 px → 0`, `Scale 90% → 100%`); slides internos `6 f` (`200 ms`) | Tap táctil `3 f` (`Scale 100% → 97% → 100%`); barra carga `18 f` (`600 ms`); tarjeta precio `6 f` (`200 ms`) | `cubic-bezier(0.22, 1, 0.36, 1)` (`power3.out`); tap `power2.inOut` | Fondo cielo limpio `#87CEFA → #FFFFFF` con nubes suaves; tarjeta navy `#13294B` con sombra limpia | `z: 10` (cielo/nubes), `z: 30` (iPhone), `z: 35` (tarjeta `$5,800–$6,750`) |
| **Subtítulos en Perspectiva sobre B-Roll** | Whip-cut `3 f` (`100 ms`) + pop por palabra `3 f` (`100 ms`) | `1–2 f` (`33–67 ms`) por palabra (`AND` / `IT'S` / `USUALLY`) | `cubic-bezier(0.2, 1, 0.3, 1)` (`power3.out`) | Directional blur de entrada `28 px → 0 px`; inclinación fija `rotateZ(-5deg) skewX(-4deg)` | `z: 10` (B-roll), `z: 25` (subtítulos 2.5D) |
| **Píldora CTA Final (`Tap Below` + `PRICE IN 30 SECONDS`)** | `7 f` / `233 ms` (`Scale 85% → 103% → 100%`) | Cambio de copy secundario a `+21 f` (`700 ms`) | `cubic-bezier(0.22, 1, 0.36, 1)` (`back.out(1.7)`) | Sombra elevada `0 12px 28px rgba(0,0,0,0.32)` | `z: 35` (píldora + texto CTA) |

---

## 4. Anatomía Frame por Frame de los Efectos Clave

Cada efecto estrella sigue una física de 5 fases diseñada para lectura instantánea en pantallas móviles sin *silencios visuales*.

### Efecto 1 — Titular Gigante Condensado sobre B-Roll (`HOUSTON HOMEOWNERS`)
1. **Anticipación (`F0000–F0003`, `0–100 ms`)**: El B-roll entra con *whip-zoom* (`Scale 135% → 102%`) y ligera deriva de cámara para captar el ojo antes de que aparezca texto.
2. **Impulso (`F0004`, `133 ms`)**: `HOUSTON` arranca desde `Scale 55%` y `Opacity 0%` con relleno de gradiente vertical azul cielo (`#7DD3FC → #38BDF8 → #1D75B8`) y trazo luminoso sutil.
3. **Pico de velocidad + Stagger (`F0005–F0006`, `167–200 ms`)**: `HOMEOWNERS` (blanco metálico) se dispara `+1 frame` después subiendo `TranslateY +18 px → 0 px`; los micro-iconos 3D de casa arrancan en `F0006` desde `Scale 0%`.
4. **Overshoot / Settle (`F0007–F0010`, `233–333 ms`)**: `HOUSTON` rebota a `106%` y asienta en `100%`; los iconos rebotan a `115% → 100%`.
5. **Hold con Micro-Deriva y Salida (`F0011–F0028`, `367–933 ms`)**: Mientras el B-roll hace corte de plano y push-in `100% → 105%`, el bloque tipográfico mantiene una deriva continua imperceptible (`Scale 100% → 103%`) hasta ser cortado de golpe por el flash rojo en `F0029`.

### Efecto 2 — Flash Carmesí de 1 Frame + iPhone 2.5D (`Calling...` / WhatsApp)
1. **Anticipación (`F-1`)**: El último frame de la escena anterior corre sin fade-out previo para maximizar el contraste del impacto.
2. **Impulso / Pico de Flash (`F0000`, `33 ms`)**: Una capa full-bleed radial carmesí (`#FF1A1A → #DC2626 → #111318`) golpea a `Opacity 100%` exactamente **1 frame (`33 ms`)**.
3. **Pico de velocidad + Blur (`F0001`, `33–67 ms`)**: El flash desaparece (`Opacity 0%`) y el chasis del iPhone aparece inclinado (`RotateY -22°`, `Scale 88%` en llamada; o `Scale 130%` en WhatsApp) acompañado de blur direccional (`20–24 px`).
4. **Overshoot / Settle (`F0002–F0008`, `67–267 ms`)**: El iPhone frena con `power3.out` hasta `RotateY -6°`, `Scale 100%` y `blur 0 px`. En la escena WhatsApp, las burbujas `#22C55E` explotan en cascada cada `2 frames` (`TranslateY +14 px → 0`, `Scale 85% → 102% → 100%`).
5. **Vida orgánica / Salida**: Oscilación handheld suave (`±4 px`, `±1.2°`) durante la lectura hasta el corte duro al siguiente beat.

### Efecto 3 — Visor HUD de Cronómetro Digital con Esquinas Rojas (`04:00:00`)
1. **Anticipación (`F0000`)**: Corte directo a B-roll de obra con luminosidad controlada para que el blanco y el azul del titular mantengan contraste `≥ 7:1`.
2. **Impulso + Pico de Glow (`F0000`, `0 ms`)**: La caja HUD (`rgba(17,19,24,0.68)`) y sus 4 corchetes rojos en L (`#DC2626`) golpean desde `Scale 116%` con halo de resplandor rojo máximo (`42 px`) y esquinas abiertas `+8 px` hacia afuera.
3. **Settle de Visor (`F0001–F0004`, `33–133 ms`)**: El visor se encaja en `Scale 100%`, los corchetes se cierran hacia el perímetro y el glow decae exponencialmente a `6 px`.
4. **Progresión Dinámica (`F0005–F0058`, `167–1933 ms`)**: Encima del visor entran palabra por palabra `MOST PEOPLE` (blanco) y `WAIT A WEEK` (`#38BDF8`) con pops cortos de `3 frames`, mientras el reloj salta discretamente `00:00:00 → 04:00:00 → 07:00:00`.
5. **Salida**: Corte explosivo vía segundo flash carmesí de 1 frame hacia la cascada de mensajes sin respuesta.

### Efecto 4 — Pattern-Interrupt Blanco (`SKIP THAT`) → Cotizador Móvil sobre Cielo Azul
1. **Anticipación**: Culminación de tensión visual (fondos oscuros, rojo de alerta, 5 mensajes ignorados).
2. **Impulso Pattern-Interrupt (`F0000`, `0 ms`)**: Salto abrupto de luminancia media a blanco puro `#FFFFFF` (`18 frames / 600 ms` totales).
3. **Pico de Velocidad + Settle (`F0000–F0005`, `0–167 ms`)**: `SKIP THAT` en negro condensado `#111318` golpea desde `Scale 114%`, `Opacity 35%` hacia `Scale 100%`, `Opacity 100%` con `power4.out` y mantiene hold estático de lectura limpia (`433 ms`).
4. **Transición a Alivio Visual (`F0018–F0027`, `600–900 ms`)**: Aparece el fondo de cielo azul luminoso con nubes en deriva y el iPhone asciende desde `TranslateY +180 px`, `Scale 90% → 100%`.
5. **Interacción Interna y Cierre (`900 ms → fin`)**: Cada paso de la calculadora usa *slide* horizontal interno (`6 f`) y micro-tap (`Scale 100% → 97% → 100%`), culminando en la tarjeta navy `$5,800 – $6,750` y la barra CTA inferior `GET YOUR PRICE IN 30 SECONDS`.

---

## 5. Flujo Paso a Paso en HyperFrames + HeyGen (Ruta Principal)

### Paso 1 — Preparación de Media, Audio y Transcripción
Ejecuta estos comandos desde la raíz del proyecto HyperFrames para preparar metraje, locución, cielo limpio y marcas de tiempo antes de animar:

```bash
# 1. Crear proyecto base HyperFrames
npx hyperframes init my-direct-response-ad --skip-skills --skill=hyperframes

# 2. Generar voiceover enérgico con HeyGen Voice Turbo (o resolver audio existente)
npx hyperframes media-use generate --type voice \
  --prompt "Houston homeowners, before you call a concrete guy, do this first. Most people wait a week just to get a price. Skip that. Use our free calculator and get your price in 30 seconds." \
  --project my-direct-response-ad

# 3. Transcribir palabra por palabra para clavar cada beat del timeline
npx hyperframes transcribe my-direct-response-ad/assets/voiceover.mp3 --json

# 4. Generar fondo limpio de cielo azul para el acto del cotizador (si no hay foto)
npx hyperframes media-use generate --type image \
  --prompt "Clean bright blue morning sky with soft white wispy cumulus clouds, vertical 9:16, airy minimal commercial background" \
  --project my-direct-response-ad

# 5. Oscurecer y dar contraste uniforme al B-roll de obra (nunca CSS filter en <video>)
npx hyperframes media-treatment my-direct-response-ad/assets/broll-site.mp4 \
  --intent "clean high-contrast commercial grade, slightly darkened for readable foreground white and sky-blue HUD overlays"

# 6. Opcional: si hay presentador a cámara para capas Z-depth detrás del titular 3D
npx hyperframes remove-background my-direct-response-ad/assets/presenter.mp4 \
  --quality best --background-output my-direct-response-ad/assets/plate.webm
```

### Paso 2 — Arquitectura de `index.html` y `compositions/*.html` (Contrato HyperFrames)
1. **`index.html` (Composición Raíz)**:
   - Declara variables editables en `<html data-composition-variables='[...]'>` para que el cliente cambie colores (`brandBlue`, `alertRed`, `whatsappGreen`) y copy (`hookHeadline`, `quoteRange`, `ctaLabel`) sin tocar código.
   - Define `#root` con `data-composition-id="main"`, `data-width="1080"`, `data-height="1920"`, `data-duration="<segundos>"`.
   - Monta cada escena como host `.clip` con `data-composition-src="compositions/<escena>.html"`, `data-track-kind="graphics"` y `z-index` explícito. Las pistas de voz, música y SFX viven como `<audio id="..." class="clip" data-start="..." data-volume="...">` en `index.html`.
2. **`compositions/<escena>.html` (Sub-composiciones)**:
   - Envuelve `<style>`, `<div id="root" data-composition-id="...">` y `<script>` dentro de `<template>...</template>`.
   - Usa **únicamente fuentes bundled** (`Oswald`, `Archivo Black`, `Montserrat`, `Inter`, `Space Mono`, `JetBrains Mono`) o `@font-face` apuntando a `assets/fonts/`.
   - Usa **`tl.fromTo(...)`** y **`tl.set(...)`** (nunca `tl.from()` ni `transform:` en CSS sobre nodos animados por GSAP) para garantizar scrubbing determinista cuadro a cuadro.
   - Registra el timeline pausado al final del script: `window.__timelines["<id>"] = tl;`.
   - Marca capas puramente decorativas o superposiciones artísticas intencionales con `data-layout-ignore` o `data-layout-allow-overlap`.

### Paso 3 — Proyecto Ejecutable Incluido, Validación y Render
Este skill incluye un proyecto **100% ejecutable y autocontenido** de `5.0 s` (`1080 × 1920 @ 30 fps`) que reproduce los 4 beats maestros del estilo sin dependencias externas de imagen:

- Proyecto ejecutable: [`examples/hyperframes-example/index.html`](./examples/hyperframes-example/index.html)
- Composición de los 4 beats: [`examples/hyperframes-example/compositions/demo.html`](./examples/hyperframes-example/compositions/demo.html)
- Configuración HyperFrames: [`examples/hyperframes-example/hyperframes.json`](./examples/hyperframes-example/hyperframes.json)

```bash
# Validar contrato, layout, contraste y determinismo (debe devolver 0 errores)
npx hyperframes check examples/hyperframes-example --no-craft --json

# Previsualizar e iterar en vivo con timeline interactivo
npx hyperframes preview examples/hyperframes-example

# Renderizar MP4 final 1080x1920 a 30fps
npx hyperframes render examples/hyperframes-example -o direct-response-phone-ad.mp4
```

---

## 6. Equivalencia Rápida en DaVinci Resolve Fusion y After Effects

- **DaVinci Resolve / Fusion (`1080 × 1920`, `30 fps`)**:
  - **Mockups iPhone 2.5D**: `MediaIn` (pantalla UI + máscara redondeada) → `ImagePlane3D` (`Rotation Y: -22° → -6°` en `8 f`) → `Merge3D` + `Camera3D` → `Renderer3D` (`Motion Blur` ON, `Shutter Angle 180°`).
  - **Flash Carmesí 1 Frame**: `Background` radial `#FF1A1A → #111318` → `DirectionalBlur` → `Merge` con `Blend = 1.0` durante exactamente 1 frame.
  - **Cronómetro HUD**: 4 `Polygon` en L (`#DC2626`) + `Text+` monoespaciado conectado a expresión de días → `SoftGlow` (`Gain 2.5 → 0.4` en `4 f`).
  - Empaquetar la macro reutilizable en `GroupOperator` con `InstanceInput` de textos/colores y `KeyStretcher` al final antes de `MediaOut`.
- **Adobe After Effects (`1080 × 1920`, `30 fps`)**:
  - Activar **3D Layer + Motion Blur** en el chasis del iPhone parentado a un `Null Object` maestro; aplicar `Easy Ease` (`F9`) con **Speed Graph `85%` influencia saliente / `20%` entrante**.
  - **Cronómetro HUD**: `Text Layer` vinculada a `Slider Control` (`0 → 7`) con expresión `"0" + Math.floor(effect("Slider Control")("Slider")) + ":00:00"`.
  - **Burbujas WhatsApp**: 5 `Shape/Precomp Layers` escalonadas cada `2 frames` con expresión de inercia (*overshoot spring*) en `Scale`.
  - **Handheld 2.5D**: `wiggle(1.8, 6)` en `Position` y `wiggle(1.5, 1.2)` en `Z Rotation` sobre el `Null Object` de llamada entrante.

Consulta el desglose forense completo frame por frame y las recetas íntegras listas para copiar en [`references/forensic-breakdown-and-recipes.md`](./references/forensic-breakdown-and-recipes.md).

---

## 7. Diseño Sonoro (SFX), Anti-Patrones y Checklist de QA Visual

### Mapa de Diseño Sonoro (SFX)
| Evento Visual | SFX Recomendado | Nivel Relativo (vs. Voz `-14 LUFS`) |
| :--- | :--- | :--- |
| Whip-zoom inicial + pop `HOUSTON HOMEOWNERS` | *Short low whoosh* + *crisp pop* + arranque de beat rítmico | `-10 dB` (SFX) / `-20 dB` (música con ducking) |
| Flash carmesí 1 frame + iPhone 2.5D | *Sharp whip-whoosh* agudo (`150 ms`) + *ringtone* breve | `-8 dB` |
| Impacto visor HUD rojo `00:00:00` | *Digital shutter hit* + tictac mecánico acelerado sincronizado a cada incremento | `-9 dB` golpe / `-16 dB` tictac |
| Cascada de burbujas WhatsApp | Secuencia de 3–5 *message pop* suaves espaciados exactamente al *stagger* visual (`67 ms`) | `-11 dB` |
| Corte a tarjeta blanca `SKIP THAT` | Pausa seca del beat musical (*beat drop / mute* `200 ms`) + *sub-thud* seco | `-6 dB` |
| Flujo del cotizador móvil y resultado `$5,800–$6,750` | Reentrada del beat luminoso + clics táctiles sutiles por selección + *chime* limpio al aparecer el precio | `-12 dB` clics / `-10 dB` chime |
| Píldora CTA `Tap Below` / `GET YOUR PRICE IN 30 SECONDS` | *Bubble pop* limpio + golpe final de cierre musical | `-10 dB` |

### Anti-Patrones que Destruyen Este Estilo
1. **Usar `ease: "linear"` o transiciones lentas (`> 450 ms`) en los impactos**: el estilo vive de entradas explosivas (`100–267 ms`) con frenado seco (`power4.out` / `back.out`).
2. **Poner el cronómetro HUD directamente sobre B-roll claro sin caja ahumada**: sin el rectángulo oscuro translúcido (`rgba(17,19,24,0.68)`), los dígitos blancos y los corchetes rojos pierden legibilidad inmediata.
3. **Alargar el flash rojo más de 1–2 frames (`> 67 ms`)**: deja de sentirse como un látigo editorial y se percibe como un error de color o pantalla roja estática.
4. **Animar todas las burbujas de WhatsApp a la vez**: sin *stagger* rápido de `50–70 ms`, se pierde la sensación psicológica de seguimiento insistente sin respuesta.
5. **Olvidar el contraste emocional entre Acto 1 (fricción oscura/roja) y Acto 2 (alivio en cielo azul + blanco limpio)**: la tarjeta `SKIP THAT` solo funciona como reset psicológico si rompe la paleta oscura y da paso inmediato a la atmósfera despejada del cotizador.
6. **Mezclar `transform` en CSS con GSAP en HyperFrames**: rompe el determinante de posición y dispara el error `gsap_css_transform_conflict`.

### Checklist de QA Visual antes de Entregar
- [ ] **Resolución y Cadencia**: `1080 × 1920`, `30 fps`, duración exacta declarada en `#root` sin frames negros al inicio ni al final.
- [ ] **Zona Segura Móvil (Reels / TikTok / Ads)**: Titulares primarios, visor HUD, precio del cotizador y barra CTA dentro de `x: 90..990 px` y `y: 200..1620 px` para no chocar con iconos de UI social.
- [ ] **Contraste WCAG AA**: Todo texto principal sobre B-roll o UI mantiene ratio `≥ 4.5:1` (respaldado por scrim oscuro, caja HUD ahumada o tarjeta navy/blanca).
- [ ] **Sincronización Exacta**: Cada flash rojo dura exactamente 1 frame (`33 ms`), cada burbuja entra en cascada visible y el reloj HUD avanza de forma limpia y legible.
- [ ] **Contrato HyperFrames Limpio**: `npx hyperframes check --no-craft --json` termina con `0` errores, sin `Math.random()`, `Date.now()` ni `repeat: -1`.

---

**Referencia Técnica Completa**: Para consultar la tabla forense íntegra (`F0000 → F0599`) del anuncio editado, las recetas multi-escena completas de HyperFrames, el grafo de nodos Fusion con `GroupOperator` + `KeyStretcher` y las expresiones de After Effects, lee [`references/forensic-breakdown-and-recipes.md`](./references/forensic-breakdown-and-recipes.md).
---

## Personalización de Marca, Tipografía y Sonorización Real (+5.25M SFX)

> [!IMPORTANT]
> **Paleta 100% Personalizable por Marca:** Los códigos Hex mostrados en la galería provienen del video de referencia original y sirven **solo como punto de partida**. Cuando apliques este skill con la carpeta de marca de un cliente, reemplaza SIEMPRE las variables `data-composition-variables` y `:root` (`--brandBg`, `--brandSurface`, `--brandAccent`, `--brandInk`) por los colores exactos de la marca manteniendo intactas las curvas físicas, tiempos en frames y arquitectura de efectos.

- **Tipografía sin límites en HyperFrames:** Puedes usar cualquiera de las **17 fuentes bundled** por nombre directo (`Inter`, `Montserrat`, `Outfit`, `Nunito`, `Poppins`, `Roboto`, `Open Sans`, `Lato`, `Archivo Black`, `Oswald`, `League Gothic`, `Playfair Display`, `EB Garamond`, `JetBrains Mono`, `Space Mono`, `IBM Plex Mono`, `Source Code Pro`) **o cualquier tipografía corporativa/custom** (`.woff2`, `.ttf`, `.otf`) colocándola en `assets/fonts/` del proyecto y declarándola con `@font-face { font-family: 'MiMarca'; src: url('assets/fonts/MiMarca-Bold.woff2') format('woff2'); }`.
- **Pipeline de Sonido Real (+5.25 millones de SFX en Openverse + `earshot` + `real-sfx`):** Una vez renderizado tu clip de HyperFrames (`.mp4`), activa el skill **`video_edit_sound_effects`** para sonorizarlo con grabaciones reales (nunca beeps sintetizados):
  1. Busca 3–6 candidatos reales por cada golpe/transición/UI en Openverse (`openverse_fetch.py`, >5.25M audios CC0/CC-BY sin registro).
  2. Evalúa y recorta el mejor candidato con el MCP **`earshot`** (`rank`, `find`, `realness`).
  3. Coloca cada SFX al frame exacto y mezcla con música/voz (`-16 LUFS`, ducking automático) mediante **`real-sfx`** (`from_hyperframes.py` / `from_cues.py` → `mix.py` → `critique.py`).
