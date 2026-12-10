---
name: motion-gra-corporate-event-rotoscope
description: >-
  Aplica el estilo visual de "Corporativo y Eventos con Rotoscopia de Fondo, Paneles Azules y Light Leaks"
  para videos verticales 9:16 de presentadores, anuncios institucionales, ferias, universidades y cumbres.
  Produce composiciones en sándwich Z con sujeto rotoscopeado frente a banderas ondeantes, paneles diagonales
  en azul real (#0A36D6), lower-thirds editoriales en serif condensada con línea acento amarilla, transiciones
  ópticas por light leaks violeta/magenta en modo Screen (#7C3AED), olas SVG envolviendo el torso con badges
  numéricos gigantes de stand y cierres en azul marino (#0D1B4C) con texto curvo en arco y sticker circular 3D
  con chincheta roja. Activar cuando el usuario pida videos corporativos dinámicos con talking head, invitaciones
  a eventos, anuncios de stand/booth, rotoscopia con gráficos detrás de la persona o invoque
  /motion-gra-corporate-event-rotoscope. Stack principal: HyperFrames + HeyGen (con equivalencias en DaVinci
  Resolve Fusion y After Effects).
---

# Corporativo y Eventos con Rotoscopia de Fondo, Paneles Azules y Light Leaks

Sistema de diseño y animación para videos verticales (`1080×1920`, `9:16`, `30 fps`) centrados en un presentador a cámara (*talking head*) rodeado por una arquitectura de capas en profundidad **sándwich Z**: fondo de estudio con gradación fría teal, gráficos institucionales que deslizan **detrás** de la silueta rotoscopeada (banderas, discos temáticos, paneles diagonales azul real, ola superior y arco tipográfico), gráficos de primer plano **delante** del torso (lower-thirds editoriales, píldoras de fecha y ola frontal con número de stand) y destellos ópticos *light leak* en modo `screen` que ocultan los cambios de encuadre y escala.

---

## 1. Galería de Referencia Visual (Qué estilo produce este skill)

![Style Board — Corporativo y Eventos con Rotoscopia de Fondo, Paneles Azules y Light Leaks](./assets/style-board.jpg)

![Demo Renderizado en HyperFrames](./assets/hyperframes-demo-strip.jpg)

### Capturas Clave del Estilo Final

| Referencia | Archivo | Efecto Visual Documentado |
| :--- | :--- | :--- |
| **01 · Lower-Third Editorial** | [ref_01_blue-lower-third.jpg](./assets/ref_01_blue-lower-third.jpg) | Royal Blue Lower-Third editorial con serif condensada, degradado `#0A36D6` inferior y línea acento amarilla con punto terminal |
| **02 · Rotoscopia Sándwich** | [ref_02_flag-behind-subject.jpg](./assets/ref_02_flag-behind-subject.jpg) | Bandera ondeando detrás del sujeto mediante rotoscopia sándwich mientras el lower-third permanece delante del torso |
| **03 · Panel Diagonal Azul** | [ref_03_diagonal-blue-panel.jpg](./assets/ref_03_diagonal-blue-panel.jpg) | Panel diagonal azul sólido `#0A36D6` con borde blanco y titular del evento detrás del sujeto + zoom punch-in `1.45×` |
| **04 · Light Leak Óptico** | [ref_04_purple-light-leak.jpg](./assets/ref_04_purple-light-leak.jpg) | Transición óptica por Light Leak violeta/magenta (`#7C3AED`) y anillo de energía en modo `Screen` ocultando corte/reencuadre |
| **05 · Doble Ola SVG + Stand** | [ref_05_wave-badge-stall.jpg](./assets/ref_05_wave-badge-stall.jpg) | Olas SVG azules delante/detrás del sujeto con borde blanco festoneado + número gigante de stand (`33`) |
| **06 · Arco Curvo + Sticker 3D** | [ref_06_curved-text-pin-sticker.jpg](./assets/ref_06_curved-text-pin-sticker.jpg) | Fondo azul marino `#0D1B4C` con texto curvo en arco sobre la cabeza + sticker circular 3D con doblez azul y chincheta roja |

### Paleta Cromática Base y Tokens Funcionales

| Token | Hex | Rol Visual en Composición |
| :--- | :--- | :--- |
| `brandBlue` | `#0A36D6` | Azul real protagonista: lavado de lower-third, panel diagonal, olas SVG y tipografía del sticker |
| `brandNavy` | `#0D1B4C` | Azul marino profundo: fondo de cierre nocturno con foco radial y sombras proyectadas de alto contraste |
| `pureWhite` | `#FFFFFF` | Bordes diagonales (`8–11 px`), trazos de olas SVG, subtítulos institucionales, base del sticker circular |
| `opticalViolet` | `#7C3AED` | Destello óptico *light leak* y anillo de choque en `mix-blend-mode: screen` |
| `cyanHighlight` | `#38BDF8` | Acentos luminosos secundarios, contorno *rim-light*, arcos ambientales y chevrons `»` |
| `editorialYellow` *(acento)* | `#F7E642` / `#FFF799` | Gradiente crema-amarillo del nombre editorial, línea acento con nodo circular, titulares de evento y borde de pills |
| `studioTeal` *(grade)* | `#1D3238` / `#2E474E` | Tinte frío de sombras sobre el fondo arquitectónico real para separar la piel cálida del presentador |

---

## 2. Cuándo Usar Este Estilo y Requisitos de Stack (HyperFrames + HeyGen)

### Casos de Uso Ideales
- **Invitaciones a eventos, cumbres, congresos y ferias** con portavoz a cámara o avatar corporativo.
- **Anuncios universitarios, institucionales y B2B** que necesitan comunicar nombre, cargo, fechas (`4th / 5th DEC`), marca aliada y número de stand (`Stall 33`) en 15–30 segundos verticales.
- **Reels, Shorts y TikToks ejecutivos** donde la autoridad de marca exige geometría limpia, alta legibilidad y profundidad óptica sin estética *gaming* ni ruido visual excesivo.

### Matriz de Capacidades: Qué Resuelve HyperFrames + HeyGen vs. Skills Complementarios

| Capa / Necesidad | Ruta Principal: 100% Nativo en HyperFrames + HeyGen | Cuándo Escalar a Skills Complementarios |
| :--- | :--- | :--- |
| **Presentador a cámara / Voz** | Video real o avatar generado con `npx hyperframes media-use generate` (HeyGen) + transcripción exacta por palabra con `npx hyperframes transcribe` | — |
| **Rotoscopia y placa limpia** | `npx hyperframes remove-background input.mp4 -o assets/subject_cutout.webm --quality best --background-output assets/bg_plate.webm` | Usar `video_edit_object_separation` (SAM 2) si hay gafas con reflejos complejos, telas translúcidas o manos cruzando rápido fondos muy concurridos |
| **Gradación fría de estudio (teal)** | `npx hyperframes media-treatment --selector "#bg-plate" --grading '<json>' --apply` (shader realtime Rec.709; nunca CSS `filter` sobre video real) | — |
| **Paneles diagonales, lower-thirds, olas SVG, texto curvo y sticker** | 100% nativo en HyperFrames con `GSAP 3.15` (`fromTo`), SVG inline (`<textPath>`, ondas cúbicas Bézier, chincheta 3D vectorizada) y fuentes bundled (`Playfair Display`, `Montserrat`, `Inter`, `Archivo Black`) | Usar `video_edit_threejs` si el cliente exige tela 3D física real en la bandera, iluminación especular dinámica en la chincheta o doblez de papel 3D con cámara en perspectiva |
| **Light leaks y shockwaves** | Capas radiales/anamórficas en `mix-blend-mode: screen` animadas en GSAP o assets ópticos resueltos con `npx hyperframes media-use resolve` | — |
| **Diseño sonoro (SFX y mezcla)** | Catálogo BGM/SFX de `npx hyperframes media-use resolve` + nivelación `-16 LUFS` con `npx hyperframes normalize-audio` | Usar `earshot` / `real-sfx` para sintetizar/evaluar *whooshes* direccionales, *pops* táctiles de fechas, *light-leak swells* y validar mezcla final |
| **Tracking planar o entrega NLE** | No requerido para planos fijos en trípode con zoom programático en GSAP | Usar `davinci-resolve-mcp` cuando la cámara tenga movimiento handheld que exija *Planar Tracker* / *Magic Mask* nativo o entrega como macro `.setting` editable en Resolve |

---

## 3. Tabla Cuantitativa de Física, Tiempos (Frames @ 30fps / ms) y Capas

Todos los valores corresponden al ritmo del video editado final (`1080×1920`, `30.0 fps`, `33.33 ms/frame`):

| Efecto / Beat Final | Duración (f / ms) | Stagger | Curva CSS / GSAP Ease | Blur / Glow / Blend | Plano Z (Sándwich) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Grade Teal de Estudio (Base)** | Hold continuo (`16f / 533 ms` intro) | — | `linear` (estable) | Sombra teal `#1F343B`, contraste `+25%`, blur óptico de fondo `3–6 px` vía `media-treatment` | `z: 10` (`BG_Plate`) |
| **Entrada Lower-Third Azul Real + `Playfair Display`** | `18f / 600 ms` entrada (`68f / 2267 ms` hold) | `2f` (`67 ms`) grad → texto → punto → línea | `cubic-bezier(0.16, 1, 0.3, 1)` / `expo.out`; punto `back.out(1.8)` | Sombra tipográfica `0 12px 32px rgba(4,15,58,0.65)`; glow amarillo `14–18 px` | `z: 38–42` (`FG_MoGraph`) |
| **Bandera Ondeante detrás del Sujeto** | `12f / 400 ms` entrada (`42f / 1400 ms` hold) | — | `cubic-bezier(0.22, 1, 0.36, 1)` / `power3.out` | Opacidad `0 → 0.85`, degradado inferior suavizado sobre hombros | `z: 15` (`Mid_Roto_BG`) |
| **Salida Veloz Lower-Third + Bandera** | `9f / 300 ms` (`F0127–F0136`) | `0–2f` simultáneo | `cubic-bezier(0.7, 0, 0.84, 0)` / `expo.in` | Motion blur direccional vertical (`180°` en NLE) | `z: 15` y `z: 42` |
| **Motivo Destino (Pin + Caja Punteada + Disco Rojo)** | `16f / 533 ms` entrada (`59f / 1967 ms` beat) | `4f` (`133 ms`) titular → pin → disco | `cubic-bezier(0.34, 1.56, 0.64, 1)` / `back.out(1.6)` | Tinte verde `#0B5D4A` en BG + disco `#B91C32` escalado `0.2 → 1.0` | Disco `z: 15` / Pin `z: 42` |
| **Wipe Diagonal Azul `#0A36D6` + Zoom Punch-In `1.45×`** | `8f / 267 ms` wipe; `10f / 333 ms` zoom | `2f` (`67 ms`) panel → titular | Panel `power4.out` (`cubic-bezier(0.16, 1, 0.3, 1)`); zoom `power3.out` | Borde blanco `8–10 px`, rotación fija `-14°` a `-15°`, textura sutil `14%` | Panel/Titular `z: 15–18` / Sujeto `z: 30` |
| **Panel Diagonal Inferior + Pills `4th` `5th` `DEC`** | `9f / 300 ms` panel; `8f / 267 ms` por pill | `2f` (`67 ms`) entre `4th`, `5th` y `DEC` | Panel `power4.out`; pills `back.out(1.7)` (`cubic-bezier(0.34, 1.56, 0.64, 1)`) | Borde superior amarillo `#F7E642` (`10 px`), sombra `0 16px 34px rgba(4,15,66,0.45)` | `z: 40–44` (`FG_MoGraph`) |
| **Whip-Split Lateral + Marca Aliada** | `7f / 233 ms` (`F0288–F0295`) | `0f` barrido acoplado | `cubic-bezier(0.83, 0, 0.17, 1)` / `expo.inOut` | Sujeto `x: 0 → -18%`, degradado radial `#021536 → #0B5ED7` | `z: 15` y `z: 30` |
| **Shockwave + Light Leak Violeta (`Screen`) + Reset** | `3–4f` (`100–133 ms`) ataque; `6–9f` (`200–300 ms`) caída | `1f` (`33 ms`) anillo → flash | Ataque `power2.out`; decaimiento `expo.out` (campana asimétrica) | `mix-blend-mode: screen`; pico luminoso `luma ≈ 220` (`#FFFFFF → #C4B5FD → #7C3AED`) | `z: 60–62` (`FX_Optical`) |
| **Doble Ola SVG (Detrás y Delante del Torso) + `STALL 33`** | `10f / 333 ms` por ola; `10f` badge | `2–3f` (`67–100 ms`) ola superior → ola inferior → `33` | Olas `power3.out`; numeral `back.out(1.45)` | Trazo blanco `11 px`, ola frontal `opacity: 0.94`, glow suave `#F7E642` en numeral | Ola sup `z: 18` / Sujeto `z: 30` / Ola inf `z: 40–45` |
| **Flash Óptico + Fondo Marino `#0D1B4C` + Arco Curvo + Sticker 3D** | `4f` (`133 ms`) flash; `11f` (`367 ms`) arco; `11f` sticker | `4f` (`133 ms`) arco → sticker | Arco `power3.out`; sticker `back.out(1.7)` + flotación `sine.inOut` | `mix-blend-mode: screen` en flash; `feDropShadow` (`dy: 18`, `stdDeviation: 16`) en sticker | Fondo `z: 5` / Arco `z: 20` / Sticker `z: 24` / Sujeto `z: 30` |

---

## 4. Anatomía Frame por Frame de los Efectos Clave

Cada movimiento sigue una curva cinética estricta en 5 fases (**Anticipación → Impulso → Pico de velocidad + Blur/Flash → Overshoot/Settle → Salida**):

### 4.1 Jerarquía Sándwich de Rotoscopia (5 Planos Z Obligatorios)
1. **`z-index: 1–5` (`BG_Plate` / `BG_Navy`)**: Placa de estudio con gradación fría teal (`#1D343D`) o fondo marino nocturno `#0D1B4C` en el cierre.
2. **`z-index: 15–24` (`Mid_Roto_BG`)**: Todo gráfico que debe quedar **detrás de la cabeza y hombros** del presentador: bandera ondeante, disco temático, panel diagonal azul `#0A36D6` con titular, ola SVG superior, arco tipográfico `DON'T FORGET TO VISIT` y sticker `33` asomando sobre la coronilla.
3. **`z-index: 30` (`Subject_Cutout`)**: Capa de video rotoscopeado con canal alfa (`subject_cutout.webm`) o silueta vectorizada, sincronizada al mismo `data-media-start="0"` que el fondo y animada en `scale`/`x`/`y` con `transformOrigin: "50% 35%"` para mantener los ojos centrados en cada zoom punch-in.
4. **`z-index: 38–45` (`FG_MoGraph`)**: Gráficos que cruzan **por delante** de la cintura o el pecho: degradado royal blue, nombre editorial `Playfair Display` + línea acento amarilla, panel diagonal inferior con pills `4th / 5th DEC`, ola SVG frontal y badge gigante `STALL 33`.
5. **`z-index: 60–63` (`FX_Optical_Screen`)**: Anillo de energía y destellos *light leak* en `mix-blend-mode: screen`.

### 4.2 Lower-Third Editorial Azul Real + Regla Acento Amarilla
- **Anticipación (`0–2f`)**: El degradado azul real (`z: 38`) inicia ascenso desde `y: +110 px`, `opacity: 0` preparando contraste instantáneo sobre la camisa/pantalón del presentador.
- **Impulso (`2–8f`)**: El titular en `Playfair Display` (`#FFF799`) entra con `y: +72 → 0 px` y `expo.out`; `3f` después aparece el punto circular amarillo (`scale: 0 → 1`).
- **Pico de velocidad (`3–6f`)**: Mayor desplazamiento vertical del bloque tipográfico y extensión horizontal de la línea amarilla (`scaleX: 0 → 1`, `transformOrigin: "0% 50%"`).
- **Overshoot / Settle (`8–15f`)**: El punto terminal rebota suavemente (`back.out(1.8)`) mientras la línea frena de golpe en el borde derecho sin rebote para transmitir rigor corporativo.
- **Salida (`6–9f`)**: Descenso rápido en bloque (`y: 0 → +280 px`, `opacity: 1 → 0`, `expo.in`) justo antes de la entrada del siguiente golpe gráfico.

### 4.3 Wipe Diagonal Azul `#0A36D6` + Zoom Punch-In + Pills de Fecha
- **Anticipación (`0–1f`)**: El sujeto inicia el empuje de cámara (`scale: 1.03 → 1.24–1.45×`) con `power3.out` para enfatizar el anuncio del evento.
- **Impulso (`1–4f`)**: El panel superior `#0A36D6` (rotado `-14°` exclusivamente vía GSAP, con borde blanco inferior de `10 px`) barre desde `y: -1150 px` **por detrás** de la cabeza.
- **Pico de velocidad (`2–5f`)**: El corte diagonal blanco cruza la línea de los hombros/nuca creando la ilusión inmediata de profundidad 2.5D; el panel inferior (`-11°`, borde superior amarillo `#F7E642`) responde `4f` después desde abajo.
- **Overshoot / Settle (`6–12f`)**: El titular `JOIN THE GLOBAL SUMMIT` asienta con `expo.out`, seguido por el pop escalonado (`stagger: 2f`) de las píldoras `4th`, `5th` (`back.out(1.7)`) y `DEC`.
- **Salida (`5f`)**: Ambos paneles se retraen en direcciones opuestas (`top: -1180 px`, `bottom: +840 px`, `expo.in`) en sincronía exacta con el inicio del light leak violeta.

### 4.4 Transición Óptica por Light Leak Violeta en Modo `Screen`
- **Anticipación (`0–2f`)**: Un anillo circular violeta-cian (`#7C3AED → #38BDF8`) se expande desde `scale: 0.22 → 1.80` detrás y sobre el eje central.
- **Impulso (`1–3f`)**: El destello radial + barrido diagonal magenta/violeta (`mix-blend-mode: screen`) sube en `3–4f` (`100–133 ms`) hasta `opacity: 0.96`.
- **Pico de velocidad + Flash (`frame 4`)**: En el frame exacto de máxima luminancia (`luma ≈ 220`), `tl.set()` ejecuta el **corte oculto**: restablece la escala del presentador (`1.24× → 1.04×`, `y: 0`) o intercambia el fondo al azul marino `#0D1B4C` sin que el espectador perciba ningún salto duro.
- **Overshoot / Settle (`5–13f`)**: El pico blanco decae exponencialmente (`expo.out`, `9f / 300 ms`), dejando un velo ambiental violeta anamórfico (`opacity: 0.65–0.78` en `screen`) que baña las olas SVG entrantes.
- **Salida (`5f`)**: Disolución limpia (`power2.in`) al disparar la siguiente transición óptica.

### 4.5 Doble Ola SVG en Sándwich + Arco Curvo + Sticker Circular 3D
- **Anticipación (`0–2f`)**: La ola superior azul (`z: 18`) inicia descenso tras la cabeza mientras el destello violeta abre paso.
- **Impulso y Pico (`2–9f`)**: Doble movimiento convergente: ola superior cae detrás de la nuca (`y: -440 → 0`) y `2–3f` después la ola inferior (`z: 40`, trazo blanco `11 px`) asciende delante del torso (`y: +560 → 0`), encuadrando una ventana central limpia del estudio; el badge `STALL 33` emerge con `back.out(1.45)`.
- **Cierre Marino + Arco + Sticker (`Beat 4`)**: Tras el flash cian-violeta que revela `#0D1B4C` y acerca al presentador, el arco SVG `<textPath>` (`DON'T FORGET TO VISIT`) rota y escala en `11f` (`rotation: -8° → 0°`, `power3.out`), y `4f` después el sticker circular blanco `33` con doblez azul y chincheta roja 3D cae con rebote elástico (`scale: 0 → 1`, `rotation: -18° → +7°`, `back.out(1.7)`), manteniéndose vivo mediante micro-flotación `sine.inOut` (`Δy: -8 px`, `Δrot: +2°`) hasta el frame final.

---

## 5. Flujo Paso a Paso en HyperFrames + HeyGen (Ruta Principal)

### Paso 1: Inicializar el proyecto y preparar el media (Rotoscopia + Transcripción + Grade)
```bash
# 1. Crear proyecto base vertical
npx hyperframes init corporate-event-promo --skip-skills --skill=hyperframes
cd corporate-event-promo

# 2. (Opcional) Generar avatar portavoz o BGM con HeyGen / catálogo HyperFrames
npx hyperframes media-use resolve --type bgm --intent "upbeat modern corporate event pop" --project .

# 3. Separar sujeto rotoscopeado con canal alfa + placa de fondo limpia (calidad máxima)
npx hyperframes remove-background assets/presenter_raw.mp4 \
  -o assets/presenter_cutout.webm \
  --quality best \
  --background-output assets/bg_plate.webm

# 4. Obtener timestamps exactos por palabra para sincronizar cada golpe gráfico a la voz
npx hyperframes transcribe assets/presenter_raw.mp4 --json > assets/transcript.json

# 5. Aplicar gradación fría teal al fondo real (sin CSS filter sobre video)
npx hyperframes media-treatment \
  --selector "#bg-plate" \
  --grading '{"adjustments":{"contrast":0.22,"temperature":-0.24,"exposure":-0.12,"saturation":-0.1},"details":{"vignette":0.28,"blur":0.14}}' \
  --apply --json
```

### Paso 2: Arquitectura de `index.html` y `compositions/*.html` (Contrato HyperFrames)
- **Variables editables en `index.html`**: Declara `brandBlue` (`#0A36D6`), `brandNavy` (`#0D1B4C`), `brandAccent` (`#F7E642`), `presenterName`, `eventTitle` y `stallNumber` en `<html data-composition-variables='[...]'>` y enlázalas con `var(--brandBlue)` y `data-var-text="..."`.
- **Sincronización exacta del sándwich de video real**: Tanto `#bg-plate` (`z-index: 1`, `muted playsinline`) como `#presenter-cutout` (`z-index: 30`, `data-has-audio="true" playsinline`) deben compartir `data-start="0"` y `data-media-start="0"` para decodificar exactamente en el mismo frame.
- **Reglas críticas del timeline GSAP**:
  1. Envuelve cada subcomposición dentro de `<template>...</template>` y estiliza la raíz como `#root { position: absolute; inset: 0; overflow: hidden; }`.
  2. Nunca escribas `transform: ...` en CSS sobre un elemento que GSAP vaya a animar (evita `gsap_css_transform_conflict`). Define todos los estados iniciales con `gsap.set(...)` **fuera** del timeline pausado y usa `tl.fromTo(...)` para cada animación determinista.
  3. Usa solo fuentes bundled (`Playfair Display`, `Montserrat`, `Inter`, `Archivo Black`) o declara `@font-face` local en `assets/fonts/`.
  4. Al final del `<script>`, registra el timeline: `window.__timelines["<scene-id>"] = tl;`.
  5. Marca siluetas, paneles rotados, olas y light leaks con `data-layout-ignore`, y los textos diseñados sobre capas gráficas con `data-layout-allow-overlap` / `data-layout-allow-safe-zone` cuando correspondan a tercios inferiores editoriales.

### Paso 3: Proyecto Ejecutable Incluido y Comandos de Preview / Render
Este skill incluye un proyecto completo y verificado (`1080×1920`, `5.0 s`, `30 fps`, **0 errores / 0 warnings** en `hyperframes check`) con los 4 beats clave y variables editables:
- Proyecto raíz: [examples/hyperframes-example/index.html](./examples/hyperframes-example/index.html)
- Composición principal: [examples/hyperframes-example/compositions/demo.html](./examples/hyperframes-example/compositions/demo.html)
- Configuración: [examples/hyperframes-example/hyperframes.json](./examples/hyperframes-example/hyperframes.json)

```bash
# Validar lint, runtime, contraste y layout
npx hyperframes check examples/hyperframes-example --no-craft --json

# Inspeccionar los 4 beats clave en contact sheet
npx hyperframes snapshot examples/hyperframes-example --at 0.6,1.8,3.2,4.5 --output /tmp/preview-shots --json

# Abrir vista previa interactiva en vivo
npx hyperframes preview examples/hyperframes-example

# Renderizar MP4 final 1080x1920 @ 30 fps
npx hyperframes render examples/hyperframes-example -o out/corporate-event-rotoscope.mp4
```

---

## 6. Equivalencia Rápida en DaVinci Resolve Fusion y After Effects

> Para grafos completos, parámetros del `.setting` macro (`GroupOperator` + `KeyStretcher`), hoja de keyframes y expresiones listas para pegar, consulta [references/forensic-breakdown-and-recipes.md](./references/forensic-breakdown-and-recipes.md).

### DaVinci Resolve Fusion
- **Rotoscopia**: `MediaIn1` → bifurcación hacia `ColorCorrector_TealGrade` (`BG`) y `MagicMask` (`Object/Person`, `Faster`/`Better`, *Clean Black/White* + `MatteControl` `Blur: 1.5`, `Contract/Expand: -0.002`).
- **Sándwich de nodos**: `ColorCorrector` → `Merge_MidBG` (bandera, panel `Background #0A36D6` + `Polygon` rotado `-14°`, ola superior, `Text+` en arco) → `Merge_Subject` (`MagicMask` + `Transform_CamZoom`) → `Merge_FrontMoGraph` (lower-third `Text+`, píldoras `Ellipse`, ola inferior, sticker `33`) → `Merge_FX` (`ApplyMode: Screen` con `SoftGlow` `Gain: 2.5`, `Glow Size: 25`) → `KeyStretcher` → `MediaOut`.
- **Curvas (`Spline`)**: Entradas con *Ease Out* (`Handle Tension: 75%`), salidas con *Ease In* agresivo y `Motion Blur` (`Shutter Angle: 180°`, `Quality: 6`). Encapsula todo en un `GroupOperator` con `InstanceInput` para editar colores y textos desde el Inspector de Edit.

### Adobe After Effects
- **Stack de capas (`1080×1920`, `30 fps`)**:
  - `L06 [BG_Graded]`: Video base + `Lumetri Color` (*Shadow Tint* `#1F343B`, *Contrast* `+25`) + `Camera Lens Blur` (`4 px`).
  - `L05 [Mid_Roto_BG]`: Bandera (`Wave Warp`), panel diagonal (`Solid #0A36D6`, rotación `-14°`, trazo blanco), ola superior (`Shape Layer`), texto curvo (`Path Options` con `First Margin` animado).
  - `L04 [Subject_Roto]`: Duplicado con **Roto Brush 3.0** (`Feather: 4 px`, `Shift Edge: -8%`), emparentado a `Null_CamZoom` (`Scale: 103% → 145% → 105% → 160%`).
  - `L03 [Front_MoGraph]`: Lower-third `Playfair Display` con *Alpha Track Matte*, línea amarilla con `Trim Paths` (`0% → 100%`), píldoras `4th / 5th`, ola frontal + `33`, sticker con `CC Page Turn` + chincheta roja.
  - `L02 [FX_LightLeaks]`: Flare violeta/magenta y flash óptico en `Blend Mode: Screen`.
- **Speed Graph**: `85% Outgoing / 15% Incoming` en entradas; invertir (`15% / 85%`) en salidas; expresión elástica amortiguada en el `Scale` de pills y sticker `33`.

---

## 7. Diseño Sonoro (SFX), Anti-Patrones y Checklist de QA Visual

### Mapa de Diseño Sonoro (SFX y Mezcla)

| Momento Visual | SFX Recomendado | Nivel / Mezcla (`-16 LUFS` Master) |
| :--- | :--- | :--- |
| Entrada lower-third + línea amarilla | *Soft Air Whoosh* (`250 ms`) + *Subtle Pen Swipe* | `-14 dB` bajo voz (`-16 LUFS`) |
| Salida veloz lower-third / Whip-split | *Tight Whip-Whoosh* descendente (`180–220 ms`) | `-10 dB`, corte limpio en transiente |
| Wipe diagonal azul + zoom punch-in | *Clean Modern Swoosh + Soft Low Impact* (`260 ms`) | `-9 dB`, sincronizado a la sílaba clave |
| Pop secuencial de pills `4th` / `5th` | Doble *UI Bubble Pop / Crisp Click* (`stagger: 67 ms`) | `-12 dB`, ligera variación de pitch (`+2 semitonos` en el segundo) |
| Anillo de energía + Light leak violeta | *Luminous Riser + Optical Flash Swell* (`350 ms`) | `-8 dB` en el pico del flash (`luma ≈ 220`) |
| Olas SVG + aparición `STALL 33` | *Liquid Slide / Subtle Whoosh* + *Warm Hit* | `-11 dB` |
| Cierre sticker circular `33` + chincheta | *Paper Peel + Tactile Pin Snap / Pop* | `-10 dB` rematando el CTA final |

> Usa `npx hyperframes normalize-audio --lufs=-16 --write` y aplica *ducking* de `-14` a `-18 dB` en la cama musical pop corporativa durante la locución. Para síntesis a medida o auditoría de realismo sónico, apoya con `earshot` / `real-sfx`.

### Anti-Patrones Prohibidos
- **Poner `transform` en CSS sobre nodos animados con GSAP**: rompe el determinismo al hacer seek y falla `gsap_css_transform_conflict`.
- **Usar `tl.set(..., 0)` para ocultar elementos iniciales dentro de un timeline pausado**: en `t = 0` aparece un destello fantasma; usa `gsap.set(...)` fuera del timeline o `opacity: 0` en CSS.
- **Usar `mix-blend-mode: normal` en los light leaks**: aplasta el contraste y vuelve lechosa la imagen; todo flare óptico debe ir en `screen` (o `plus-lighter` en compositing lineal).
- **Cambiar escala o fondo fuera del frame pico del flash**: si el reencuadre ocurre 2 frames antes o después del pico del light leak, el corte queda expuesto.
- **Desincronizar `bg_plate.webm` y `subject_cutout.webm`**: omitir `data-media-start="0"` o aplicar `playbackRate` distinto crea fantasmas en los bordes de la rotoscopia.
- **Aplicar filtros CSS (`filter: blur(...)`) sobre `<video>` real en HyperFrames**: la gradación de video real va siempre vía `npx hyperframes media-treatment`.
- **Superponer el sticker `33` sobre el texto curvo o sobre el rostro**: en el cierre marino, separa verticalmente el arco `DON'T FORGET TO VISIT`, el sticker `33` y la coronilla del presentador.

### Checklist de QA Visual antes de Entregar
- [ ] **Sándwich Z real verificado**: el panel diagonal `#0A36D6`, la bandera y la ola superior pasan *detrás* de la cabeza; el lower-third, las píldoras de fecha y la ola inferior pasan *delante* del torso.
- [ ] **Bordes de rotoscopia limpios**: sin halos grises/verdes en cabello, gafas u hombros contra fondos azul real `#0A36D6` y marino `#0D1B4C`.
- [ ] **Contraste WCAG AA y legibilidad**: todos los titulares sobre paneles azules y degradados superan `3:1` (texto grande) y `4.5:1` (subtítulos).
- [ ] **Picos ópticos precisos**: el cambio de escala del sujeto (`1.24–1.45× → 1.04× → 1.38–1.60×`) ocurre exactamente en el frame pico del light leak.
- [ ] **Cero errores de contrato**: `npx hyperframes check --no-craft --json` reporta `errorCount: 0` en `lint`, `runtime`, `layout` y `contrast`.
- [ ] **Inspección de frames asentados**: los snapshots en los 4 beats clave muestran composiciones completas y equilibradas (nunca en negro ni a medio fade).

---

## 8. Referencia Técnica Profunda

Consulta el desglose forense completo frame por frame y las recetas listas para producción (HyperFrames con video real rotoscopeado, macro `.setting` de DaVinci Resolve Fusion y rig/expresiones de After Effects) en:
- [references/forensic-breakdown-and-recipes.md](./references/forensic-breakdown-and-recipes.md)
---

## Personalización de Marca, Tipografía y Sonorización Real (+5.25M SFX)

> [!IMPORTANT]
> **Paleta 100% Personalizable por Marca:** Los códigos Hex mostrados en la galería provienen del video de referencia original y sirven **solo como punto de partida**. Cuando apliques este skill con la carpeta de marca de un cliente, reemplaza SIEMPRE las variables `data-composition-variables` y `:root` (`--brandBg`, `--brandSurface`, `--brandAccent`, `--brandInk`) por los colores exactos de la marca manteniendo intactas las curvas físicas, tiempos en frames y arquitectura de efectos.

- **Tipografía sin límites en HyperFrames:** Puedes usar cualquiera de las **17 fuentes bundled** por nombre directo (`Inter`, `Montserrat`, `Outfit`, `Nunito`, `Poppins`, `Roboto`, `Open Sans`, `Lato`, `Archivo Black`, `Oswald`, `League Gothic`, `Playfair Display`, `EB Garamond`, `JetBrains Mono`, `Space Mono`, `IBM Plex Mono`, `Source Code Pro`) **o cualquier tipografía corporativa/custom** (`.woff2`, `.ttf`, `.otf`) colocándola en `assets/fonts/` del proyecto y declarándola con `@font-face { font-family: 'MiMarca'; src: url('assets/fonts/MiMarca-Bold.woff2') format('woff2'); }`.
- **Pipeline de Sonido Real (+5.25 millones de SFX en Openverse + `earshot` + `real-sfx`):** Una vez renderizado tu clip de HyperFrames (`.mp4`), activa el skill **`video_edit_sound_effects`** para sonorizarlo con grabaciones reales (nunca beeps sintetizados):
  1. Busca 3–6 candidatos reales por cada golpe/transición/UI en Openverse (`openverse_fetch.py`, >5.25M audios CC0/CC-BY sin registro).
  2. Evalúa y recorta el mejor candidato con el MCP **`earshot`** (`rank`, `find`, `realness`).
  3. Coloca cada SFX al frame exacto y mezcla con música/voz (`-16 LUFS`, ducking automático) mediante **`real-sfx`** (`from_hyperframes.py` / `from_cues.py` → `mix.py` → `critique.py`).
