---
name: motion-gra-saas-ui-morph-dashboard
description: >-
  Estilo comercial SaaS de alto impacto en verde esmeralda neón y modo claro con morphs continuos de interfaz (badge numérico a hero, Z-squeeze a píldora tipográfica), blur-reveal cinético, cascadas de notificaciones glassmorphism, anillos radar concéntricos SVG, inversión dramática Dark-to-Light hacia dashboards analíticos de ingresos con contadores tabulares y embudos verticales de conversión. Actívalo al producir comerciales verticales SaaS/e-commerce, lanzamientos de producto, demos de atribución de ventas o motion graphics de analítica con /motion-gra-saas-ui-morph-dashboard.
---

# Comercial SaaS Esmeralda y Modo Claro: Morph Continuo de UI, Radar SVG y Embudo

Sistema de dirección de arte y motion graphics diseñado para piezas comerciales verticales (`1080×1920`, `30 fps`) de productos SaaS, plataformas e-commerce y herramientas de atribución analítica. Combina un universo oscuro esmeralda de alto contraste (`#07120D` + glow `#22C55E`) con morphs elásticos de componentes UI, profundidad en capas con sujeto rotoscopiado y una inversión polar brusca a modo claro (`#F8FAFC`) para entregar prueba social, métricas de ingresos en tiempo real y embudos de conversión legibles al instante.

---

## 1. Galería de Referencia Visual (Qué estilo produce este skill)

![Style Board — Comercial SaaS Esmeralda y Modo Claro: Morph Continuo de UI, Radar SVG y Embudo](./assets/style-board.jpg)

![Demo Renderizado en HyperFrames](./assets/hyperframes-demo-strip.jpg)

### Capturas Individuales de Referencia

| Archivo de Referencia | Beat Visual y Técnica Principal |
| :--- | :--- |
| [ref_01_blur-reveal-badge-22.jpg](./assets/ref_01_blur-reveal-badge-22.jpg) | Tipografía cinética con blur-reveal y badge numérico verde brillante `[22]` |
| [ref_02_hero-morph-order-toasts.jpg](./assets/ref_02_hero-morph-order-toasts.jpg) | Morph del badge hacia tarjeta hero verde con cascada de toasts de órdenes |
| [ref_03_emerald-pill-highlight.jpg](./assets/ref_03_emerald-pill-highlight.jpg) | Píldora highlight verde esmeralda brillante envolviendo frase clave |
| [ref_04_svg-radar-rings-glow.jpg](./assets/ref_04_svg-radar-rings-glow.jpg) | Anillos radar concéntricos SVG rotando con glow esmeralda en transición |
| [ref_05_light-mode-revenue-dash.jpg](./assets/ref_05_light-mode-revenue-dash.jpg) | Inversión Dark→Light hacia dashboard limpio de ventas (`$30,797.00`) y curva verde |
| [ref_06_conversion-funnel-stack.jpg](./assets/ref_06_conversion-funnel-stack.jpg) | Embudo vertical escalonado (`Sessions → Carts → Checkouts → Orders`) con `%` verdes |

### Paleta Cromática y Sistema Tipográfico Base

| Token Semántico | Hex / Valor | Rol en Composición |
| :--- | :--- | :--- |
| `--bg-obsidian-emerald` | `#07120D` | Lienzo principal en modo oscuro con viñeta radial interna `#10241A` |
| `--accent-emerald-neon` | `#22C55E` | Badges contadores, píldoras highlight, anillos radar, botones de conversión y curvas KPI |
| `--accent-emerald-deep` | `#10B981` | Segundo tono en gradientes hero, bordes luminosos, sombras cromáticas y halos |
| `--bg-light-canvas` | `#F8FAFC` | Fondo del bloque analítico tras la inversión polar Dark→Light (dashboard y embudo) |
| `--ink-slate-dark` | `#111827` | Tarjeta KPI hero oscura sobre modo claro, píldoras del embudo, conectores y tinta principal |
| `--glass-toast-dark` | `rgba(24, 32, 28, 0.88)` | Tarjetas de notificación flotantes con borde `1px solid rgba(255, 255, 255, 0.12)` |
| `--surface-toast-light` | `#FFFFFF` | Tarjetas de contraste alternado (`Order fulfilled`, `Cart recovered`) e inset numérico del embudo |

- **Tipografía**: `Inter` (pesos `500`, `700`, `900`, tracking `-0.03em` a `-0.04em` en titulares) con `font-variant-numeric: tabular-nums` obligatorio en todos los contadores monetarios y porcentajes; `JetBrains Mono` opcional para metadatos de orden (`#2042`) o sellos de tiempo (`now`).

---

## 2. Cuándo Usar Este Estilo y Requisitos de Stack (HyperFrames + HeyGen)

### Cuándo activarlo
- Anuncios de rendimiento y reels de lanzamiento (`5–20 s`, `9:16`) para SaaS, e-commerce, fintech o plataformas de atribución.
- Piezas sin locución o con voz en off rápida donde la **interfaz animada es la protagonista narrativa** (problema → flujo de órdenes → pregunta de atribución → dashboard de ingresos → embudo).
- Demos donde necesitas pasar de energía oscura cinética a claridad corporativa en modo claro sin perder cohesión cromática.

### Capacidades 100% Nativas en HyperFrames + HeyGen
Todo el lenguaje visual de este skill corre de forma determinista y sin plugins externos sobre **HyperFrames + HeyGen**:

| Componente | Implementación Nativa en HyperFrames + HeyGen |
| :--- | :--- |
| **Presentador / Retrato en Escena Hero** | Grabación real o avatar HeyGen recortado con `npx hyperframes remove-background --quality best --background-output plate.webm` para crear un sándwich real de profundidad Z (`fondo esmeralda` → `sujeto` → `toasts frontales`). |
| **Color Grade, Viñeta y Grano en Footage** | `npx hyperframes media-treatment` para teñir las altas luces del sujeto hacia esmeralda sin usar filtros CSS sobre `<video>`. |
| **B-roll / Assets de Apoyo** | `npx hyperframes media-use generate` cuando se requiera metraje editorial de creador trabajando en laptop o planos de producto. |
| **Tipografía Blur-Reveal, Morphs, Toasts, Radar y Embudo** | HTML + CSS + SVG inline + GSAP (`tl.fromTo`, `strokeDashoffset`, interpolación numérica con `tabular-nums`) bajo `window.__timelines` para render 100% idéntico cuadro a cuadro. |

### Cuándo Apoyarse en Skills Complementarios del Stack
- **`video_edit_threejs`**: Actívalo si el brief exige extruir la tarjeta de dashboard en 3D real, rotar una cámara orbital sobre múltiples pantallas o aplicar reflejos PBR metálicos sobre las tarjetas glassmorphism.
- **`video_edit_object_separation`**: Úsalo cuando el retrato de la escena Hero provenga de rodaje con fondo complejo, movimiento rápido de manos frente al rostro o iluminación irregular que requiera máscaras SAM 2 de borde fino.
- **`earshot` / `real-sfx`**: Indispensable para sintetizar, medir y alinear al frame los SFX diegéticos de UI (clicks mecánicos, air whooshes, pops de notificaciones, pulso sonar y contador digital) sin depender de librerías genéricas.
- **`davinci-resolve-mcp`**: Úsalo cuando necesites exportar macros nativas `.setting` (`GroupOperator` + `KeyStretcher`) para editores en DaVinci Resolve, aplicar tracking planar sobre una laptop física o hacer conformado de color HDR final.

---

## 3. Tabla Cuantitativa de Física, Tiempos (Frames @ 30fps / ms) y Capas

Cada valor proviene de la telemetría forense a `30.0 fps` (`1 frame = 33.33 ms`) del comercial final editado:

| Beat / Efecto | Duración (f / ms) | Stagger | Curva Física (`cubic-bezier` / GSAP) | Blur / Glow / Blend | Capas y Profundidad (`z-index`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Blur-Reveal Tipográfico** (`You just got`) | `16 f` / `533 ms` | `1–2 f` (`35 ms`) por carácter | `cubic-bezier(0.16, 1, 0.3, 1)` · `expo.out` | `blur: 8px → 0px`, `text-shadow: 0 0 24px rgba(255,255,255,0.22)` | `z: 10` fondo `#07120D` · `z: 20` líneas de texto |
| **2. Pop Badge Contador `[22]`** | `16 f` pop / `24 f` conteo (`533–800 ms`) | `0 ms` (anclado a `"got"`) | Spring (`stiffness: 380, damping: 20`) · `back.out(1.7)` | `box-shadow: 0 0 42px rgba(34,197,94,0.55)` | `z: 22` badge verde `#22C55E` + dígitos tabulares |
| **3. Morph Badge → Hero `"Organic Content"`** | `11 f` / `367 ms` | `2 f` en letras hero | `cubic-bezier(0.76, 0, 0.24, 1)` · `power3.inOut` | Directional/Gaussian `blur: 0 → 8px → 0` en pico `f+4` | `z: 10` gradiente `#22C55E→#07120D` · `z: 15` titular · `z: 20` sujeto rotoscopiado |
| **4. Cascada de Toasts Glassmorphism** | `18 f` entrada (`600 ms`) + `20 f` flotación | `3–4 f` (`100–120 ms`) entre tarjetas | `cubic-bezier(0.34, 1.56, 0.64, 1)` · `back.out(1.4)` | `backdrop-filter` / alpha `0.88`, sombra `0 18px 40px rgba(0,0,0,0.42)` | `z: 30` tarjetas UI frontales sobre `z: 20` sujeto |
| **5. Colapso Z-Squeeze → Píldora Verde** | `12 f` / `400 ms` | N/A (contenedor maestro) | `cubic-bezier(0.85, 0, 0.15, 1)` · `expo.inOut` | `blur: 0 → 10px`, glow esmeralda `48px`, `border-radius: 0 → 44px` | `z: 35` contenedor colapsado → píldora vertical |
| **6. Pregunta Cinética + Píldora Highlight** (`sent them?`) | `62 f` / `2067 ms` (`14 f` barra) | `1–2 f` cursor por letra | `cubic-bezier(0.22, 1, 0.36, 1)` · `power3.out` | Glow barra `box-shadow: 0 0 46px rgba(34,197,94,0.58)` | `z: 20` texto blanco · `z: 18` barra highlight `scaleX: 0.08 → 1` |
| **7. Punch Zoom Tipográfico** (`Meet`) | `19 f` / `633 ms` | Entrada lateral `M` / `et` | `cubic-bezier(0.16, 1, 0.3, 1)` · `expo.out` | Halo radial verde `#22C55E` en `mix-blend-mode: screen` | `z: 25` letra ancla `scale: 2.2 → 1.0` |
| **8. Anillos Radar Concéntricos SVG** | `30–52 f` / `1000–1733 ms` | `4 f` entre anillo interior y exterior | `cubic-bezier(0.25, 1, 0.5, 1)` · `power2.out` + rotación lineal | Filtro SVG `feGaussianBlur` (`stdDeviation: 6–10`) + núcleo neón | `z: 22` punto central · `z: 24` 2 arcos `stroke-dasharray` rotando `0° → 240°` |
| **9. Inversión Dark→Light + Dashboard KPI** | `17 f` entrada (`567 ms`) + `25 f` deriva | `4 f` header → tarjeta → gráfica | `cubic-bezier(0.19, 1, 0.22, 1)` · `power4.out` | Corte seco de polaridad `#07120D → #F8FAFC`; curva SVG con gradiente vertical `0.32 → 0` | `z: 10` fondo `#F8FAFC` · `z: 20` ventana SaaS · `z: 25` tarjeta `#111827` y curva SVG |
| **10. Embudo Vertical de Conversión (4 niveles)** | `69 f` / `2300 ms` (`~14 f` por nivel) | `14 f` (`467 ms`) por escalón; `2 f` conectores | Nodos `power3.out` (`scale: 0.86 → 1`), Badges `back.out(1.6)` | Sombra suave `0 12px 28px rgba(17,24,39,0.12)`; inset blanco de alto contraste en `%` | `z: 15` espina/conectores `#111827` · `z: 20` píldoras oscuras · `z: 25` badges `#22C55E` |
| **11. Outro CTA con Wipe Luminoso** | `63 f` / `2100 ms` | `15 f` logo → barra línea 1 → línea 2 → píldora | `cubic-bezier(0.16, 1, 0.3, 1)` · `expo.out` | Gradiente lineal `#22C55E → transparent` con glow `32px` | `z: 20` caja wipe · `z: 25` titular + CTA pill |

---

## 4. Anatomía Frame por Frame de los Efectos Clave

Cada efecto sigue una arquitectura cinética de 5 fases para transmitir peso y tactilidad de producto real:

### A. Blur-Reveal Tipográfico + Pop del Badge `[22]`
1. **Anticipación (`0–33 ms`)**: Lienzo `#07120D` con pulso ambiental radial mínimo (`opacity: 0.25`) estableciendo el foco central.
2. **Impulso (`33–367 ms`)**: Cada carácter/palabra arranca en `opacity: 0`, `scale: 0.94`, `filter: blur(10px)` y avanza con stagger de `35 ms` en `expo.out`.
3. **Pico de velocidad + Glow (`400–600 ms`)**: El badge `[22]` dispara desde `scale: 0.30` con bloom verde (`0 0 48px rgba(34,197,94,0.6)`) mientras el valor numérico interpola rápido (`00 → 20 → 22`).
4. **Overshoot / Settle (`600–1050 ms`)**: El badge sobrepasa a `scale: 1.08` (`back.out(1.7)`) y asienta en `1.00`; la línea inferior (`new orders`) limpia su blur a `0px` logrando un hold de lectura cristalino.
5. **Salida (`1050–1200 ms`)**: El texto blanco se difumina hacia atrás (`opacity: 0`, `blur: 10px`, `scale: 0.95`) mientras el badge verde inicia su expansión de morph.

### B. Morph del Badge a Escena Hero + Sándwich de Toasts + Z-Squeeze
1. **Anticipación (`-66 ms` del corte)**: El badge verde concentra saturación y eleva su glow justo antes de abrirse.
2. **Impulso (`0–133 ms`)**: El rectángulo verde escala de badge compacto a lienzo hero superior (`border-radius: 24px → 0px`, gradiente `#22C55E → #0B4A24 → #07120D`) con `power3.inOut`.
3. **Pico de velocidad + Blur (`133–267 ms`)**: El titular `"Organic Content"` cae con tracking cerrado (`-0.04em`) y el sujeto rotoscopiado asciende `24px` dentro de una máscara suave degradada en la base.
4. **Overshoot / Settle (`267–1000 ms`)**: Las tarjetas toast (`New order #2042`, `Order paid $124`, `Order fulfilled`) entran escalonadas cada `110 ms` desde `y: +32px, scale: 0.88` con rebote elástico (`back.out(1.4)`), alternando estilos (glass oscuro, acento esmeralda, blanco puro) sobre el plano frontal `z: 30`.
5. **Salida (`1000–1200 ms`)**: Colapso **Z-Squeeze** del contenedor completo (`scale: 1.0 → 0.16`, `border-radius: 0 → 44px`, `blur: 0 → 10px`) que condensa toda la escena en una píldora verde luminosa.

### C. Anillos Radar Concéntricos SVG → Inversión Dark→Light y Dashboard KPI
1. **Anticipación (`0–100 ms`)**: Un núcleo circular `#22C55E` aparece en el centro exacto del lienzo oscuro (`scale: 0.4 → 1.0`) actuando como ancla óptica.
2. **Impulso (`100–350 ms`)**: Dos arcos concéntricos SVG (`stroke-dasharray` al `62%` y `58%` de circunferencia) nacen con desenfoque radial (`feGaussianBlur`) y rotan en sentidos coordinados (`0° → 180°`).
3. **Pico de velocidad + Flash Polar (`350–500 ms`)**: Los anillos se expanden hacia afuera (`scale: 0.6 → 2.4`, `opacity: 1 → 0`) sincronizados con un corte duro de polaridad `#07120D → #F8FAFC` (el contraste extremo reemplaza cualquier transición genérica).
4. **Overshoot / Settle (`500–1000 ms`)**: La ventana `Overview` entra con snap vertical ascendente (`y: +140px → 0`, `scale: 0.94 → 1.0`, `power4.out`); el KPI principal rueda `$28,000.00 → $30,797.00` con `tabular-nums` mientras la curva SVG verde se dibuja de izquierda a derecha (`strokeDashoffset: L → 0`).
5. **Salida (`1000–1200 ms`)**: Leve deriva de cámara ascendente (`scale: 1.0 → 1.04`, `y: 0 → -14px`) que empuja la vista limpiamente hacia el embudo vertical.

### D. Embudo Vertical de Conversión Escalonado
1. **Anticipación (`0–66 ms`)**: El lienzo permanece en `#F8FAFC` limpio para mantener continuidad del bloque analítico.
2. **Impulso (`66–950 ms`)**: Cada nivel se construye de arriba hacia abajo: aparece la píldora oscura `#111827` (`2.7K Sessions`), crece el conector vertical (`scaleY: 0 → 1`, `transform-origin: top`), rebota el badge verde `#22C55E` con su pastilla blanca de porcentaje (`6.5%`) y da paso al siguiente nivel (`177 Carts` → `22%` → `39 Checkouts` → `41%` → `16 Orders`).
3. **Pico de velocidad (`300–700 ms`)**: Los contadores de cada escalón (`Sessions`, `%`, `Orders`) completan su breve incremento numérico justo al asentarse su contenedor.
4. **Overshoot / Settle (`950–1400 ms`)**: Todos los badges verdes terminan con `back.out(1.6)` y reposan con lectura total durante `~450 ms` para cierre o salto al outro.
5. **Salida (`>1400 ms` en piezas largas)**: Corte seco a `#07120D` con un segundo pulso de anillos radar para cerrar el bucle visual.

---

## 5. Flujo Paso a Paso en HyperFrames + HeyGen (Ruta Principal)

### Paso 1: Preparación de Media (Sujeto Hero, Grado y Tiempos)
Si tu comercial incluye presentador grabado o avatar generado con HeyGen para la escena Hero (`Organic Content`), prepara las capas antes de animar:

```bash
# 1. Separar sujeto sobre fondo transparente y conservar plate de respaldo
npx hyperframes remove-background assets/presenter-raw.mp4 \
  --quality best \
  --output assets/presenter-cutout.webm \
  --background-output assets/presenter-plate.webm

# 2. Aplicar tinte esmeralda en altas luces y grano sutil al video (sin filtros CSS en <video>)
npx hyperframes media-treatment assets/presenter-cutout.webm \
  --output assets/presenter-graded.webm

# 3. Opcional: generar b-roll de creador o fondo atmosférico si no hay rodaje
npx hyperframes media-use generate --help
```

> Si la pieza lleva locución o voz HeyGen, extrae marcas de tiempo por palabra para alinear cada morph y cambio de escena exactamente con las sílabas tónicas del guion.

### Paso 2: Arquitectura del Proyecto HyperFrames
Organiza el proyecto siguiendo estrictamente el contrato determinista de HyperFrames:

1. **`hyperframes.json`**: define `blocks: "compositions"`, `components: "compositions/components"`, `assets: "assets"` y `media.autoProxy: true`.
2. **`index.html` (Composición Raíz)**:
   - Declara en `<html data-composition-variables='[...]'>` las variables editables (colores de marca `--bg-dark`, `--emerald`, `--bg-light`, textos de hook, titular hero y KPI principal) para poder generar variantes en lote sin tocar el timeline.
   - Monta un host de escena `<div id="demo" class="clip scene-host" data-composition-id="demo" data-composition-src="compositions/demo.html" data-start="0" data-duration="5" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index: 1"></div>`.
   - Inicializa `window.__timelines["main"] = gsap.timeline({ paused: true });`.
3. **`compositions/demo.html` (Escena Contenida en `<template>`)**:
   - Encierra `<style>`, `<div id="root">` y `<script>` dentro de `<template>...</template>`.
   - Usa únicamente fuentes bundled (`Inter`, `JetBrains Mono`) para que nunca falle la tipografía en renders locales o en la nube.
   - **Regla anti-conflicto GSAP**: jamás definas `transform:` en CSS sobre elementos animados por GSAP; establece estados iniciales y finales únicamente con `tl.fromTo(...)` o `tl.set(...)`.
   - **Regla de capas y layout**: evita `class="clip"` en divs animados internamente por `tl`, conserva textos clave dentro del área segura (`x: 90..990px`, `y: 220..1580px`) y etiqueta elementos decorativos superpuestos (anillos radar, silueta de fondo, halos) con `data-layout-ignore` o `data-layout-allow-overlap`.
   - Registra el timeline al final del script: `window.__timelines["demo"] = tl;`.

### Paso 3: Proyecto Ejecutable Incluido, Validación y Render
Este skill incluye un proyecto completo y funcional de `5.0 s` (`1080×1920`, `30 fps`) con los 4 beats clave listos para inspeccionar y renderizar:

- Proyecto ejecutable: [examples/hyperframes-example/index.html](./examples/hyperframes-example/index.html)
- Composición GSAP + SVG: [examples/hyperframes-example/compositions/demo.html](./examples/hyperframes-example/compositions/demo.html)

```bash
cd examples/hyperframes-example

# 1. Validar contrato, layout, contraste y determinismo (debe reportar 0 errores)
npx hyperframes check --no-craft --json

# 2. Capturar los 4 beats asentados para auditoría visual
npx hyperframes snapshot --at 0.6,1.8,3.2,4.5 --json

# 3. Abrir vista previa interactiva para afinar variables y curvas
npx hyperframes preview

# 4. Renderizar video final MP4 1080x1920 @ 30fps
npx hyperframes render --output out/emerald-saas-morph.mp4
```

---

## 6. Equivalencia Rápida en DaVinci Resolve Fusion y After Effects

Cuando el proyecto deba integrarse en una isla de edición tradicional, traduce las mismas físicas así (consulta el grafo completo y todas las expresiones en [references/forensic-breakdown-and-recipes.md](./references/forensic-breakdown-and-recipes.md)):

| Efecto del Estilo | DaVinci Resolve Fusion | Adobe After Effects |
| :--- | :--- | :--- |
| **Blur-Reveal Tipográfico** | `TextPlus` + `Follower` (`Character Level`, `Delay: 1.5 f`) → `Blur` animado → `SoftGlow` (`#4ADE80`) | `Text Animator` (`Opacity 0%`, `Blur 24px`, `Scale 92%`, `Ramp Up`, `Ease Low 85%`) |
| **Morph Badge → Hero & Z-Squeeze** | `Background` gradiente recortado por `Rectangle` (`Corner Radius` + `Width/Height`) + `Transform` + `DirectionalBlur (Zoom)` | `Shape Layer` (`Rectangle Path` `Size`/`Roundness`) + Precomp con `Shutter Angle 220°` y `CC Force Motion Blur` |
| **Anillos Radar SVG** | `Ellipse` (`Solid: OFF`, `Length: 0.62`, `Position` animado) + `Transform` escala + `SoftGlow` | `Ellipse Path` + `Stroke 42px` + `Trim Paths` (`End 62%`, `Offset 0°→240°`) + `Deep Glow` |
| **Dashboard KPI & Curva** | `Polygon` (`Solid: OFF`, `Length 0→1`) + `Camera3D`/`ImagePlane3D` para deriva; empaquetar en `GroupOperator` + `KeyStretcher` | `Slider Control` con `toLocaleString("en-US")` + `Trim Paths` en curva + `Alpha Matte` para gradiente |
| **Curvas de Velocidad** | `Spline Editor` → `F` (*Flatten*), manija derecha larga para ataque en `3 f` y asentamiento sedoso en `6 f` | `Speed Graph`: `15%` influencia de salida / `88%` de llegada en morphs; `25% / 78%` en toasts |

---

## 7. Diseño Sonoro (SFX), Anti-Patrones y Checklist de QA Visual

### Mapa de Diseño Sonoro (`~116 BPM` + UI Diegética)
Genera o valida los stems con `earshot` / `real-sfx` y alinéalos a los frames de pico de velocidad:
- **Blur-Reveal + Badge `[22]` (`0.0–1.2 s`)**: Ráfaga suave de *mechanical keyboard ticks* (`35 ms` de separación) culminando en un *UI pop* agudo tonal cuando el badge `[22]` asienta.
- **Morph Hero + Cascada Toasts (`1.2–2.4 s`)**: *Air whoosh* ascendente con golpe de *sub-bass* en la apertura del gradiente verde, seguido de 3 *notification chimes* suaves escalonados cada `110 ms` (variando pitch `+1` semitono por tarjeta).
- **Anillos Radar → Inversión Light-Mode (`2.4–3.6 s`)**: *Sonar synth pulse* ascendente durante la rotación de los anillos, resuelto por un *kick/snare snap* limpio en el corte a `#F8FAFC` más *digital counter ticks* veloces hasta fijar `$30,797.00`.
- **Embudo Vertical (`3.6–5.0 s`)**: 4 *UI blips* cálidos descendentes emparejados con cada píldora oscura (`Sessions → Carts → Checkouts → Orders`) y micro-clicks cristalinos en cada badge verde de porcentaje.

### Anti-Patrones (Qué Evitar Siempre)
- **Usar curvas lineales o `power1.inOut` en los morphs**: destruye la energía de producto premium; los morphs necesitan aceleración explosiva (`expo.inOut` / `power3.inOut`) y los aterrizajes colas largas (`power4.out` / `back.out`).
- **Omitir `font-variant-numeric: tabular-nums` en contadores**: hace que `$30,797.00` o `[22]` tiemblen horizontalmente en cada frame.
- **Poner texto blanco puro sobre verde neón claro sin control de contraste**: en pills claras o badges pequeños, usa tinta oscura `#052E16` / `#111827`, un recuadro interior blanco (`#FFFFFF`) para los `%` del embudo o un verde esmeralda profundo `#047857` detrás del texto blanco para cumplir WCAG AA.
- **Aplicar `transform` en CSS sobre elementos animados con GSAP**: provoca desincronización al hacer seek determinista (`gsap_css_transform_conflict`).
- **Usar filtros CSS (`filter: blur/contrast`) sobre `<video>` en HyperFrames**: procesa siempre el video con `npx hyperframes media-treatment`.
- **Dejar frames clave a medio fade**: cada beat debe aterrizar en un estado nítido de lectura (`blur: 0px`, `opacity: 1`) con suficiente hold visual (`>= 350 ms`).

### Checklist de QA Visual Antes de Entregar
- [ ] `npx hyperframes check --no-craft --json` devuelve **0 errores** de contrato, tipografía, determinismo y layout.
- [ ] Todos los contadores (`22`, `$30,797.00`, `2.7K`, `6.5%`) usan `tabular-nums` y aterrizan exactamente en su valor final antes de terminar el beat.
- [ ] Los 4 beats clave (`0.6 s`, `1.8 s`, `3.2 s`, `4.5 s` en la demo) muestran composición terminada, alto contraste WCAG AA y todos los textos primarios dentro de la zona segura (`x: 90..990px`, `y: 220..1580px`).
- [ ] La inversión Dark→Light (`#07120D` → `#F8FAFC`) ocurre limpia en un solo corte sincronizado con la expansión del radar, sin grises sucios intermedios.
- [ ] La curva SVG de ventas termina exactamente en el borde derecho (`strokeDashoffset: 0`) con su gradiente inferior alineado sin costuras.

---

## Referencia Forense y Recetas Multi-Stack

Para consultar la tabla forense completa frame por frame (los 11 sub-beats de la pieza de `15.07 s`), recetas avanzadas multi-escena en HyperFrames, grafo detallado de nodos DaVinci Resolve Fusion (`GroupOperator` + `KeyStretcher`) y la hoja de keyframes y expresiones de After Effects, lee:

→ [references/forensic-breakdown-and-recipes.md](./references/forensic-breakdown-and-recipes.md)
---

## Personalización de Marca, Tipografía y Sonorización Real (+5.25M SFX)

> [!IMPORTANT]
> **Paleta 100% Personalizable por Marca:** Los códigos Hex mostrados en la galería provienen del video de referencia original y sirven **solo como punto de partida**. Cuando apliques este skill con la carpeta de marca de un cliente, reemplaza SIEMPRE las variables `data-composition-variables` y `:root` (`--brandBg`, `--brandSurface`, `--brandAccent`, `--brandInk`) por los colores exactos de la marca manteniendo intactas las curvas físicas, tiempos en frames y arquitectura de efectos.

- **Tipografía sin límites en HyperFrames:** Puedes usar cualquiera de las **17 fuentes bundled** por nombre directo (`Inter`, `Montserrat`, `Outfit`, `Nunito`, `Poppins`, `Roboto`, `Open Sans`, `Lato`, `Archivo Black`, `Oswald`, `League Gothic`, `Playfair Display`, `EB Garamond`, `JetBrains Mono`, `Space Mono`, `IBM Plex Mono`, `Source Code Pro`) **o cualquier tipografía corporativa/custom** (`.woff2`, `.ttf`, `.otf`) colocándola en `assets/fonts/` del proyecto y declarándola con `@font-face { font-family: 'MiMarca'; src: url('assets/fonts/MiMarca-Bold.woff2') format('woff2'); }`.
- **Pipeline de Sonido Real (+5.25 millones de SFX en Openverse + `earshot` + `real-sfx`):** Una vez renderizado tu clip de HyperFrames (`.mp4`), activa el skill **`video_edit_sound_effects`** para sonorizarlo con grabaciones reales (nunca beeps sintetizados):
  1. Busca 3–6 candidatos reales por cada golpe/transición/UI en Openverse (`openverse_fetch.py`, >5.25M audios CC0/CC-BY sin registro).
  2. Evalúa y recorta el mejor candidato con el MCP **`earshot`** (`rank`, `find`, `realness`).
  3. Coloca cada SFX al frame exacto y mezcla con música/voz (`-16 LUFS`, ducking automático) mediante **`real-sfx`** (`from_hyperframes.py` / `from_cues.py` → `mix.py` → `critique.py`).
