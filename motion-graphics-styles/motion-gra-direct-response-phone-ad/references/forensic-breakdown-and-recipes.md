# Desglose Forense Frame por Frame y Recetas de Producción — Anuncio Direct-Response sobre B-Roll (Titulares 3D, Cronómetro HUD y Flujos de iPhone 2.5D)

Referencia técnica completa derivada del análisis cuadro a cuadro (`1080 × 1920`, `30.0 fps`, `33.33 ms/frame`, `600 frames / 20.00 s`) **exclusivamente del anuncio final editado**. Contiene la tabla forense íntegra de ritmo, capas y curvas físicas, más recetas listas para producción en **HyperFrames + HeyGen**, **DaVinci Resolve Fusion** y **Adobe After Effects**.

---

## 1. Tabla Forense Completa Frame por Frame (`F0000 → F0599` @ 30 fps)

| Escena / Beat del Anuncio Final | Frames (`In → Out`) | Tiempo (`ms`) | Duración (`f / ms`) | Capas (`BG / Mid / FG / FX`) | Propiedades Animadas y Valores Exactos | Curva / Easing |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1a. Whip-Zoom de Entrada + B-Roll Maquinaria** | `F0000 → F0003` | `0 → 100` | `4 f / 133 ms` | **BG**: B-roll pala cargadora en obra<br>**FX**: Desenfoque zoom/radial de apertura | `Scale` B-roll `135% → 100%`; `Radial/Zoom Blur` `38 px → 0 px`; viñeta sutil para asentar contraste central | `cubic-bezier(0.16, 1, 0.3, 1)` (`power4.out`) |
| **1b. Pop Tipográfico `HOUSTON HOMEOWNERS` + Micro-Iconos Casa** | `F0004 → F0010` | `133 → 333` | `7 f / 233 ms` | **BG**: B-roll maquinaria<br>**FG**: `HOUSTON` ultra-condensado (gradiente `#7DD3FC → #38BDF8 → #1D75B8`, trazo blanco `2 px`), `HOMEOWNERS` metálico (`#FFFFFF → #D5DCE4`), 2 micro-iconos casa en esquinas opuestas<br>**FX**: Drop shadow denso + overshoot spring | `HOUSTON` `Scale 55% → 106% → 100%`, `Opacity 0% → 100%` (pico `F0006`); `HOMEOWNERS` entra `+1 f` (`F0005`) con `TranslateY +18 px → 0 px`; micro-iconos casa escalan `0% → 115% → 100%` en `F0006–F0008` | `cubic-bezier(0.34, 1.56, 0.64, 1)` (`back.out(1.8)`) |
| **1c. Corte B-Roll Operador + Hold con Deriva** | `F0011 → F0028` | `367 → 933` | `18 f / 600 ms` | **BG**: Segundo clip B-roll de obra (operador en máquina)<br>**FG**: Bloque `HOUSTON HOMEOWNERS` anclado<br>**FX**: Push-in continuo | Corte limpio en `F0011`; B-roll hace push-in `Scale 100% → 105%`; bloque tipográfico mantiene deriva lenta `Scale 100% → 103%` | `linear` en cámara + deriva suave |
| **2a. Flash Carmesí Whip (1 Frame) + Entrada iPhone Llamada** | `F0029 → F0037` | `967 → 1233` | `9 f / 300 ms` | **BG**: B-roll oscurecido `#111318`<br>**FG**: Chasis iPhone 2.5D con pantalla iOS oscura (`Concrete Contractor • Calling...`)<br>**FX**: Flash radial rojo (`#FF1A1A → #DC2626`) de 1 frame + motion blur direccional | `F0029`: flash rojo `Opacity 100%` con blur vertical `8 px`; `F0030`: flash a `0%`, entra iPhone en `RotateY -22°`, `Scale 88%`, `Directional Blur 24 px`; `F0031 → F0037`: `RotateY -22° → -6°`, `Scale 88% → 100%`, blur `24 px → 0 px` | `cubic-bezier(0.22, 1, 0.36, 1)` (`power3.out`) |
| **2b. Flote Handheld 2.5D + Pulso `Calling...`** | `F0038 → F0069` | `1267 → 2300` | `32 f / 1067 ms` | **BG**: B-roll concreto oscuro desenfocado<br>**FG**: iPhone con avatar circular de camión mezclador, 6 botones iOS oscuros y botón rojo colgar `#DC2626`<br>**FX**: Deriva senoidal + pulso de 3 puntos | Oscilación orgánica `TranslateX/Y ±4 px`, `RotateZ ±1.2°`; los 3 puntos bajo `Calling...` alternan opacidad (`0.25 ↔ 1.0`) cada `8 frames` (`267 ms`) | Senoidal (`sin(t * 2.2)`) |
| **3. Corte B-Roll Obra + Titular Bicolor `DO THIS FIRST`** | `F0070 → F0100` | `2333 → 3333` | `31 f / 1033 ms` | **BG**: B-roll vivienda con formaleta y maquinaria<br>**FG**: `DO THIS` (`#FFFFFF`) / `FIRST` (`#38BDF8`, sombra `#0D1B2A`)<br>**FX**: Drop shadow + zoom push-in | `F0071`: corte con micro zoom-out `112% → 100%`; `DO THIS FIRST` hace pop `Scale 75% → 104% → 100%` en `4 frames`; B-roll empuja `100% → 104%` | `cubic-bezier(0.2, 0.9, 0.3, 1.1)` (`back.out(1.5)`) |
| **4a. Impacto Visor HUD Cronómetro Rojo (`00:00:00`)** | `F0101 → F0104` | `3367 → 3467` | `4 f / 133 ms` | **BG**: B-roll trabajadores alisando concreto frente a garaje<br>**FG**: Caja HUD ahumada `rgba(17,19,24,0.68)`, 4 corchetes en L rojos `#DC2626`, dígitos digitales `00:00:00` en `#FFFFFF`<br>**FX**: Bloom/Glow rojo de impacto | `F0101`: `Scale 116%`, `Glow Radius 42 px`, corchetes abiertos `+8 px`; `F0102 → F0104`: `Scale 116% → 100%`, `Glow Radius 42 px → 6 px`, corchetes cierran hacia el perímetro | `cubic-bezier(0.12, 0.95, 0.25, 1)` (`power4.out`) |
| **4b. Conteo `00:00:00 → 04:00:00` + `MOST PEOPLE WAIT A WEEK`** | `F0105 → F0143` | `3500 → 4767` | `39 f / 1300 ms` | **BG**: B-roll concreto/garaje<br>**FG**: Visor `[04:00:00]` + titular encima `MOST PEOPLE` (`#FFFFFF`) / `WAIT A WEEK` (`#38BDF8`) | Entrada por palabra: `MOST` (`F0105`), `PEOPLE` (`F0106`), `WAIT A WEEK` (`F0112`), cada bloque con pop `Scale 82% → 100%` en `3 frames`; reloj incrementa de `00` a `04:00:00` (`F0124`) | `step` discreto en dígitos + `power3.out` en texto |
| **4c. Corte B-Roll Patio + Conteo `04:00:00 → 07:00:00`** | `F0144 → F0162` | `4800 → 5400` | `19 f / 633 ms` | **BG**: Nuevo plano amplio de patio de concreto<br>**FG**: Visor `[07:00:00]` + `JUST FOR SOMEONE` (`#FFFFFF`) / `TO SHOW UP` (`#38BDF8`) | Corte limpio de B-roll en `F0144`; reloj llega a `07:00:00` en `F0158` y congela; reemplazo tipográfico con pop `Scale 85% → 100%` | `cubic-bezier(0.22, 1, 0.36, 1)` |
| **5a. Segundo Flash Carmesí (1 Frame) + Zoom iPhone WhatsApp** | `F0163 → F0166` | `5433 → 5533` | `4 f / 133 ms` | **BG**: B-roll trabajador en obra oscurecido<br>**FG**: Chasis iPhone 15/16 Pro con cabecera `Contractor • Online`<br>**FX**: Flash carmesí 1 frame + motion blur zoom | `F0163`: flash rojo `100%`; `F0164`: iPhone entra en `Scale 130%`, `Blur 20 px`; `F0165 → F0166`: frena en `Scale 100%`, nitidez total | `cubic-bezier(0.16, 1, 0.3, 1)` (`power4.out`) |
| **5b. Cascada de 5 Burbujas WhatsApp (`#22C55E`)** | `F0167 → F0197` | `5567 → 6567` | `31 f / 1033 ms` | **BG**: B-roll obra oscurecido<br>**FG**: Chat móvil con pills de fecha (`Mon, Apr 21` → `Today`) y 5 burbujas verdes salientes `#22C55E` sin respuesta + barra inferior `Message...` | Burbujas 1 a 5 disparan secuencialmente entre `F0168` y `F0176` (`stagger 2 f / 67 ms`), animando `Scale 85% → 102% → 100%` y `TranslateY +14 px → 0 px`; hold de lectura `F0177–F0197` | `cubic-bezier(0.34, 1.45, 0.64, 1)` (`back.out(1.6)`) |
| **6. Tarjeta Blanca Pattern-Interrupt `SKIP THAT`** | `F0198 → F0215` | `6600 → 7167` | `18 f / 600 ms` | **BG**: Lienzo sólido blanco `#FFFFFF`<br>**FG**: `SKIP THAT` en Sans ultra-condensada negra `#111318` centrada | `F0198`: corte duro a blanco puro; `F0199 → F0203`: `SKIP THAT` hace punch-in `Scale 114% → 100%`, `Opacity 35% → 100%`; hold estático limpio `F0204–F0215` | `cubic-bezier(0.12, 0.9, 0.2, 1)` (`power4.out`) |
| **7a. Cielo Azul Limpio + Cotizador Q1 (`Property Type`)** | `F0216 → F0260` | `7200 → 8667` | `45 f / 1500 ms` | **BG**: Cielo azul luminoso con nubes suaves (`#87CEFA → #EFF7FD`)<br>**FG**: iPhone centrado con Web App Q1 (`Residential` / `Commercial`) | `F0216`: iPhone asciende `TranslateY +180 px → 0 px`, `Scale 90% → 100%` en `9 f`; `F0240`: selección azul `#38BDF8` en `Residential` | `cubic-bezier(0.22, 1, 0.36, 1)` (`power3.out`) |
| **7b. Cotizador Q2 (`Grid 2×2` — Selección `Patio`)** | `F0261 → F0325` | `8700 → 10833` | `65 f / 2167 ms` | **BG**: Cielo con deriva lenta de nubes<br>**FG**: 4 tarjetas (`Driveway`, `Patio`, `Walkway`, `Concrete Slab`) | Slide interno horizontal (`6 f`); en `F0295–F0310` la tarjeta `Patio` hace micro-tap `Scale 100% → 97% → 100%` activando borde azul y checkmark | `cubic-bezier(0.4, 0, 0.2, 1)` (`power2.inOut`) |
| **7c. Cotizador Q3 (`Regular vs Stamped`)** | `F0326 → F0365` | `10867 → 12167` | `40 f / 1333 ms` | **BG**: Cielo azul<br>**FG**: Dos tarjetas comparativas de acabado | Slide horizontal `TranslateX +100% → 0%` (`6 f`) + tap sobre `Regular Concrete` en `F0355` | `power3.out` |
| **7d. Cotizador Q4 (`Measure Area` + `Thickness`)** | `F0366 → F0405` | `12200 → 13500` | `40 f / 1333 ms` | **BG**: Cielo azul<br>**FG**: `Enter Sq Ft` / `Satellite Map` + selector `4 inches` | Dos transiciones internas rápidas (`6 f` cada una) con estados activos azules | `cubic-bezier(0.25, 1, 0.5, 1)` |
| **7e. Pantalla de Cálculo (`Calculating Estimate`)** | `F0406 → F0425` | `13533 → 14167` | `20 f / 667 ms` | **BG**: Cielo azul<br>**FG**: Barra de progreso azul + checklist de 4 verificaciones | Progreso `scaleX 0.15 → 1.0` en `18 frames`; 4 checkmarks encienden en *stagger* de `4 frames` | `cubic-bezier(0.4, 0, 0.2, 1)` |
| **7f. Resultado Estimado (`$5,800 – $6,750`)** | `F0426 → F0450` | `14200 → 15000` | `25 f / 833 ms` | **BG**: Cielo azul<br>**FG**: iPhone con tarjeta hero navy `#13294B` mostrando `$5,800 – $6,750`, 3 métricas (`700 sq ft`, `10.0 CY`, `4 inches`) y tabla `COST BREAKDOWN` (`$2,100`, `$475`, `$2,250`) | Tarjeta de precio entra `TranslateY +20 px → 0 px`, `Opacity 0% → 100%` en `6 frames`; hold estable para lectura del rango de precio | `cubic-bezier(0.16, 1, 0.3, 1)` |
| **8a. Whip-Cut a B-Roll Varilla + Subtítulos 2.5D** | `F0451 → F0495` | `15033 → 16500` | `45 f / 1500 ms` | **BG**: B-roll malla de varilla (*rebar*) en obra<br>**FG**: Subtítulos inclinados `RotateZ -5°`, `SkewX -4°`: `AND IT'S` (`#FFFFFF`) / `USUALLY` (`#38BDF8`) → `LESS THAN WHAT`<br>**FX**: Directional blur `28 px → 0 px` | `F0451`: corte rápido con blur direccional `3 f`; pops por palabra en `F0455`, `F0456`, `F0458` siguiendo la línea de perspectiva del suelo | `cubic-bezier(0.2, 1, 0.3, 1)` |
| **8b. Corte B-Roll Concreto Curvo + `OTHER CONTRACTORS QUOTE`** | `F0496 → F0529` | `16533 → 17633` | `34 f / 1133 ms` | **BG**: B-roll bordillo curvo con formaleta<br>**FG**: `OTHER CONTRACTORS` (`#FFFFFF`) / `QUOTE` (`#38BDF8`) | Corte en `F0498`; texto entra en 2 bloques con pop `Scale 80% → 100%` | `cubic-bezier(0.22, 1, 0.36, 1)` |
| **9. Cierre B-Roll Patio Terminado + Píldora CTA** | `F0530 → F0599` | `17667 → 19967` | `70 f / 2333 ms` | **BG**: B-roll patio terminado bajo cielo azul<br>**FG**: Píldora blanca `#FFFFFF` (`Tap Below` en `#111318`) + copy `TAP BELOW AND GET YOUR` / `PRICE IN 30 SECONDS` (`#38BDF8`) | `F0530`: corte con blur residual `2 f`; `F0535`: pop píldora `Scale 85% → 103% → 100%`; `F0558`: reemplazo a `PRICE IN 30 SECONDS` (`Scale 88% → 100%`); hold limpio hasta `F0599` | `cubic-bezier(0.22, 1, 0.36, 1)` (`back.out(1.7)`) |

---

## 2. Sincronización Audio-Visual (Mapa de Picos & SFX del Anuncio Final)

| Frame (`30 fps`) | Tiempo (`ms`) | Evento Visual | Diseño Sonoro / Voz Sincronizada |
| :--- | :--- | :--- | :--- |
| `F0000 – F0006` | `0 → 200` | Whip-zoom de apertura + pop `HOUSTON HOMEOWNERS` | *Low whoosh* + *pop* + entrada de locución (*"Houston homeowners"*) + arranque de beat |
| `F0029 – F0030` | `967 → 1000` | Flash carmesí 1 frame + entrada iPhone 2.5D llamada | *Sharp whip-whoosh* + tono breve de llamada saliente (*ringtone*) |
| `F0071` | `2367` | Corte B-roll obra + `DO THIS FIRST` | Golpe seco (*percussive hit*) en *"do this first"* |
| `F0101` | `3367` | Impacto visor HUD rojo `00:00:00` con glow máximo | *Digital shutter hit* + tictac rápido acompasado al avance `00 → 07` |
| `F0163 – F0176` | `5433 → 5867` | Segundo flash rojo + iPhone WhatsApp + 5 burbujas | *Whip-whoosh* + 5 *pops* suaves de mensajería con `67 ms` de separación |
| `F0198` | `6600` | Corte duro a tarjeta blanca `SKIP THAT` | Silencio breve del beat (*beat-cut*) + *sub-thud* seco en *"Skip that"* |
| `F0216 – F0426` | `7200 → 14200` | Cielo azul + flujo cotizador (`Q1 → Q4 → $5,800–$6,750`) | Reentrada de beat limpio + 4 clics táctiles UI + *chime* cristalino al revelar el precio |
| `F0451` | `15033` | Whip-cut a B-roll varilla con subtítulos 2.5D | *Swoosh* direccional limpio |
| `F0530 – F0558` | `17667 → 18600` | Patio terminado + píldora `Tap Below` + `PRICE IN 30 SECONDS` | *Pop* de botón + remate musical de cierre |

---

## 3. Recetas Multi-Escena Listas para Producción en HyperFrames

### 3.1 Composición Raíz (`index.html`) — Arquitectura Modular con Media y Variables
Este patrón monta un anuncio completo de `20 s` con pistas `<video>`, `<audio>` y sub-composiciones independientes por acto (Hook, Llamada, HUD Timer, WhatsApp, Pattern-Interrupt, Cotizador y CTA):

```html
<!doctype html>
<html
  lang="es"
  data-composition-variables='[
    {"id":"brandBlue","type":"color","label":"Azul Acento","default":"#38BDF8"},
    {"id":"alertRed","type":"color","label":"Rojo HUD / Flash","default":"#DC2626"},
    {"id":"whatsappGreen","type":"color","label":"Verde WhatsApp","default":"#22C55E"},
    {"id":"hookTop","type":"string","label":"Titular Principal","default":"HOUSTON"},
    {"id":"hookSub","type":"string","label":"Subtítulo Hero","default":"HOMEOWNERS"},
    {"id":"priceRange","type":"string","label":"Rango Cotizador","default":"$5,800 - $6,750"},
    {"id":"ctaText","type":"string","label":"Texto CTA","default":"GET YOUR PRICE IN 30 SECONDS"}
  ]'
>
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=1080, height=1920" />
  <title>Direct-Response Phone Ad</title>
  <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    html, body { width: 1080px; height: 1920px; overflow: hidden; background: #111318; }
    #root { position: relative; width: 1080px; height: 1920px; overflow: hidden; }
    .scene-host { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    .bg-video { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
  </style>
</head>
<body>
  <div id="root" data-composition-id="main" data-start="0" data-duration="20" data-width="1080" data-height="1920">
    <!-- B-roll base (pre-tratado con npx hyperframes media-treatment) -->
    <video id="broll-hook" class="clip bg-video" src="assets/broll-site-treated.mp4" muted playsinline
      data-start="0" data-duration="3.367" data-track-index="1" style="z-index: 1"></video>
    <video id="broll-hud" class="clip bg-video" src="assets/broll-pour-treated.mp4" muted playsinline
      data-start="3.367" data-duration="3.233" data-track-index="1" style="z-index: 1"></video>

    <!-- Escenas de gráficos / UI -->
    <div id="scene-hook" class="clip scene-host" data-composition-id="scene-hook"
      data-composition-src="compositions/scene-hook.html"
      data-start="0" data-duration="3.367" data-track-index="2" data-track-kind="graphics"
      data-width="1080" data-height="1920" style="z-index: 10"></div>

    <div id="scene-hud" class="clip scene-host" data-composition-id="scene-hud"
      data-composition-src="compositions/scene-hud.html"
      data-start="3.367" data-duration="3.233" data-track-index="2" data-track-kind="graphics"
      data-width="1080" data-height="1920" style="z-index: 10"></div>

    <div id="scene-quote" class="clip scene-host" data-composition-id="scene-quote"
      data-composition-src="compositions/scene-quote.html"
      data-start="6.6" data-duration="13.4" data-track-index="2" data-track-kind="graphics"
      data-width="1080" data-height="1920" style="z-index: 10"></div>

    <!-- Pistas de audio sincronizadas (siempre con id único) -->
    <audio id="vo-main" class="clip" src="assets/voiceover.mp3" data-start="0" data-duration="20" data-volume="1.0" data-track-index="3"></audio>
    <audio id="bgm-bed" class="clip" src="assets/bgm-upbeat.mp3" data-start="0" data-duration="20" data-volume="0.22" data-fade-out="0.6" data-track-index="4"></audio>
    <audio id="sfx-whip-1" class="clip" src="assets/sfx-whip.wav" data-start="0.967" data-duration="0.35" data-volume="0.85" data-track-index="5"></audio>
    <audio id="sfx-hud-hit" class="clip" src="assets/sfx-shutter.wav" data-start="3.367" data-duration="0.4" data-volume="0.85" data-track-index="5"></audio>
    <audio id="sfx-skip-thud" class="clip" src="assets/sfx-thud.wav" data-start="6.6" data-duration="0.35" data-volume="0.95" data-track-index="5"></audio>
  </div>
  <script>
    window.__timelines = window.__timelines || {};
    window.__timelines["main"] = gsap.timeline({ paused: true });
  </script>
</body>
</html>
```

### 3.2 Receta Sub-Composición: Visor HUD de Cronómetro Rojo + Flash Carmesí (`compositions/scene-hud.html`)
Cumple el contrato estricto de HyperFrames: envuelto en `<template>`, cero `transform:` en CSS sobre elementos animados, reloj determinista por progreso de timeline y fuentes bundled (`Montserrat`, `Archivo Black`, `Space Mono`).

```html
<template>
  <style>
    #root { position: absolute; inset: 0; overflow: hidden; }
    #hud-wrap {
      position: absolute; left: 90px; right: 90px; top: 690px;
      display: flex; flex-direction: column; align-items: center; gap: 22px;
    }
    #hud-headline-top {
      font-family: "Montserrat", sans-serif; font-weight: 900; font-size: 56px;
      letter-spacing: 0.02em; color: #FFFFFF; text-align: center;
      text-shadow: 0 6px 20px rgba(17, 19, 24, 0.85);
    }
    #hud-headline-accent {
      font-family: "Archivo Black", sans-serif; font-size: 82px; line-height: 0.96;
      color: var(--brandBlue, #38BDF8); text-align: center;
      text-shadow: 0 8px 24px rgba(17, 19, 24, 0.9);
    }
    #hud-box {
      position: relative; width: 820px; height: 210px;
      background: rgba(17, 19, 24, 0.72); border-radius: 10px;
      display: flex; align-items: center; justify-content: center;
      box-shadow: 0 18px 44px rgba(0, 0, 0, 0.5);
    }
    #hud-digits {
      font-family: "Space Mono", monospace; font-weight: 700; font-size: 112px;
      letter-spacing: 0.08em; color: #FFFFFF; font-variant-numeric: tabular-nums;
    }
    #hud-brackets { position: absolute; inset: -10px; width: calc(100% + 20px); height: calc(100% + 20px); pointer-events: none; }
    #hud-red-flash {
      position: absolute; inset: 0; pointer-events: none; z-index: 90;
      background: radial-gradient(circle, #FF2424 12%, var(--alertRed, #DC2626) 62%, #111318 100%);
    }
  </style>

  <div id="root" data-composition-id="scene-hud" data-width="1080" data-height="1920">
    <div id="hud-wrap">
      <div id="hud-headline-top">MOST PEOPLE</div>
      <div id="hud-headline-accent">WAIT A WEEK</div>
      <div id="hud-box" data-layout-allow-overlap>
        <svg id="hud-brackets" viewBox="0 0 840 230" fill="none" data-layout-ignore>
          <path d="M8 62 V8 H74 M766 8 H832 V62 M8 168 V222 H74 M766 222 H832 V168"
                stroke="#DC2626" stroke-width="12" stroke-linecap="square" />
        </svg>
        <div id="hud-digits">00:00:00</div>
      </div>
    </div>
    <div id="hud-red-flash" data-layout-ignore></div>
  </div>

  <script>
    const tl = gsap.timeline({ paused: true });
    const clock = { day: 0 };
    const digitsEl = document.getElementById("hud-digits");

    // Impacto inicial del visor HUD (4 frames = 0.133s)
    tl.set("#hud-red-flash", { opacity: 0 }, 0)
      .fromTo("#hud-box",
        { scale: 1.16, opacity: 0, boxShadow: "0 0 42px rgba(220,38,38,0.95)" },
        { scale: 1, opacity: 1, boxShadow: "0 0 10px rgba(220,38,38,0.45)", duration: 0.133, ease: "power4.out" },
        0)
      .fromTo("#hud-headline-top",
        { scale: 0.82, opacity: 0, y: 14 },
        { scale: 1, opacity: 1, y: 0, duration: 0.12, ease: "power3.out" },
        0.133)
      .fromTo("#hud-headline-accent",
        { scale: 0.82, opacity: 0, y: 18 },
        { scale: 1, opacity: 1, y: 0, duration: 0.14, ease: "back.out(1.6)" },
        0.233)
      // Conteo determinista 00:00:00 -> 07:00:00 (04:00:00 en t = 0.78s local)
      .to(clock, {
        day: 7, duration: 1.8, ease: "none",
        onUpdate: () => {
          const d = Math.min(7, Math.floor(clock.day));
          digitsEl.textContent = "0" + d + ":00:00";
        }
      }, 0.08)
      // Flash carmesí de salida exacto de 1 frame (33ms) antes de WhatsApp
      .set("#hud-red-flash", { opacity: 1 }, 2.067)
      .set("#hud-red-flash", { opacity: 0 }, 2.100);

    window.__timelines = window.__timelines || {};
    window.__timelines["scene-hud"] = tl;
  </script>
</template>
```

---

## 4. Receta DaVinci Resolve / Fusion (`GroupOperator` + `KeyStretcher`)

### Grafo de Nodos del Anuncio Final (`1080 × 1920`, `30 fps`)
1. **Acto 1 — Titular 3D sobre B-Roll**:
   - `MediaIn1` (B-roll) → `Transform1` (`Size: 1.35 → 1.00` en `F0000–F0003`, `Motion Blur` ON) → `Merge1`.
   - `TextPlus_Houston` (fuente `Oswald Bold`, `Shading Element 1`: gradiente vertical `#7DD3FC → #38BDF8 → #1D75B8`; `Shading Element 2`: Outline blanco `0.015`; `Shading Element 3`: Drop Shadow denso) + `TextPlus_Homeowners` → `Transform_Title` (`Size: 0.55 → 1.06 → 1.00` en `F0004–F0010`) → `Merge1`.
2. **Acto 2 — Flash Carmesí 1 Frame + iPhone 2.5D**:
   - `Background_Flash` (`Type = Gradient Radial`, `#FF1A1A` a `#111318`) → `DirectionalBlur` (`Length = 0.14`, `Angle = 90°`) → `Merge_Flash` (`Blend = 1.0` solo en `F0029` y `F0163`, `0.0` en el resto).
   - `MediaIn_PhoneUI` → `Rectangle` (`Corner Radius = 0.08`) → `ImagePlane3D` (`Rotation Y: -22° → -6°` en `8 f`, `Scale: 0.88 → 1.0`) → `Merge3D` + `Camera3D` → `Renderer3D` (`Motion Blur` ON, `Quality = 6`, `Shutter Angle = 180°`).
3. **Acto 3 — Visor HUD Cronómetro Rojo (Macro Reutilizable `.setting`)**:
   - `Background_Scrim` (`rgba(0.067, 0.075, 0.094, 0.72)`) con `Rectangle` mask + 4 `PolylineStroke`/`Polygon` rojos (`#DC2626`) para esquinas en L → `SoftGlow` (`Gain: 2.5 → 0.45` en `4 f`) → `Merge_HUD` con `TextPlus_Clock` (`Space Mono`, expresión `string.format("0%d:00:00", math.floor(math.min(7, time / 8)))`).
4. **Acto 4 — Empaquetado como Macro Editable (`Templates/Edit/Titles/DirectResponse_HUD_Timer.setting`)**:
   - Encierra toda la cadena del HUD dentro de un `GroupOperator` exponiendo `InstanceInput` para `HeadlineTop`, `HeadlineAccent`, `AccentColor`, `BracketColor` y `MaxDays`, conectando un nodo **`KeyStretcher`** justo antes de `MediaOut1` (`SourceStart = 0`, `SourceEnd = 90`, `StretchStart = 15`, `StretchEnd = 75`) para que el editor pueda alargar o acortar el clip en el timeline Edit sin deformar el impacto de 4 frames.

```lua
-- Estructura esencial de GroupOperator + KeyStretcher para Fusion (.setting)
{
  Tools = ordered() {
    DirectResponse_HUD_Timer = GroupOperator {
      Inputs = ordered() {
        HeadlineTop = InstanceInput { SourceOp = "TextTop", Source = "StyledText", Default = "MOST PEOPLE" },
        HeadlineAccent = InstanceInput { SourceOp = "TextAccent", Source = "StyledText", Default = "WAIT A WEEK" },
        AccentRed = InstanceInput { SourceOp = "BracketBg", Source = "TopLeftRed", Default = 0.863 },
        AccentGreen = InstanceInput { SourceOp = "BracketBg", Source = "TopLeftGreen", Default = 0.149 },
        AccentBlue = InstanceInput { SourceOp = "BracketBg", Source = "TopLeftBlue", Default = 0.149 },
      },
      Outputs = { MainOutput1 = InstanceOutput { SourceOp = "KeyStretcher1", Source = "Output" } },
      Tools = ordered() {
        -- ... nodos Background_Scrim, Polygon_Brackets, SoftGlow1, TextTop, TextAccent, TextClock, Merge_Final ...
        KeyStretcher1 = KeyStretcher {
          Inputs = {
            Input = Input { SourceOp = "Merge_Final", Source = "Output" },
            SourceStart = Input { Value = 0 },
            SourceEnd = Input { Value = 90 },
            StretchStart = Input { Value = 12 },
            StretchEnd = Input { Value = 78 },
          }
        }
      }
    }
  }
}
```

---

## 5. Hoja de Keyframes y Expresiones en Adobe After Effects (`1080 × 1920`, `30 fps`)

### 5.1 Configuración de Curvas en el `Graph Editor` (Speed Graph)
- **Whip-Zoom y Entrada iPhone 2.5D**: Seleccionar keyframes → `F9` (*Easy Ease*) → abrir **Speed Graph** → tirador saliente `20%` (velocidad máxima instantánea al inicio), tirador entrante **`85%`** (frenado largo y sedoso).
- **Activar Motion Blur nativo**: `Comp Settings > Advanced > Shutter Angle = 180°`, `Shutter Phase = -90°`; habilitar el interruptor Motion Blur en todas las capas 3D y de whip-zoom.

### 5.2 Expresión 1 — Cascada de Burbujas WhatsApp con Rebote Elástico (`Scale`)
Aplicar en `Scale` de cada burbuja (con keyframes `85% → 100%` en `4 frames`, desfasando cada capa `+2 frames`):
```javascript
amp = 0.08;
freq = 3.0;
decay = 6.5;
n = 0;
if (numKeys > 0) {
  n = nearestKey(time).index;
  if (key(n).time > time) n--;
}
t = (n === 0) ? 0 : (time - key(n).time);
if (n > 0 && t < 1) {
  v = velocityAtTime(key(n).time - thisComp.frameDuration / 10);
  value + v * amp * Math.sin(freq * t * 2 * Math.PI) / Math.exp(decay * t);
} else {
  value;
}
```

### 5.3 Expresión 2 — Cronómetro Digital HUD (`Source Text`)
Añadir un efecto `Slider Control` llamado `Days` animado de `0` (`F0101`) a `7` (`F0158`):
```javascript
var d = Math.max(0, Math.min(7, Math.floor(effect("Days")("Slider"))));
"0" + d + ":00:00";
```

### 5.4 Expresión 3 — Flote Orgánico 2.5D en iPhone de Llamada Entrante
Parentar pantalla UI y chasis a un `Null Object` 3D centrado (`540, 960`):
- `Position`: `wiggle(1.8, 5)`
- `Z Rotation`: `wiggle(1.5, 1.2)`
- `Y Rotation`: keyframeado `-22°` (`F0030`) → `-6°` (`F0037`) con Speed Graph `20% / 85%`.

### 5.5 Receta Flash Carmesí 1 Frame (`F0029` y `F0163`)
- Crear `Solid` `#DC2626` de exactamente **1 frame** de duración (`Ctrl+Shift+D` / recortar `Out` en `In + 1 f`).
- Añadir `Glow` (`Glow Threshold: 38%`, `Glow Radius: 65`, `Glow Intensity: 1.4`) + `Directional Blur` (`Direction: 0°`, `Blur Length: 75`).
- Modo de fusión `Normal` (o `Screen` al `100%` si se quiere dejar intuir la silueta del corte).

### 5.6 Subtítulos en Perspectiva sobre B-Roll (`F0455–F0529`)
- Activar `3D Layer` en la capa de texto, fijar `Z Rotation = -5°`, `X Rotation = 8°`, `Y Rotation = -6°` (o usar efecto `Corner Pin` / `CC Power Pin` alineado al suelo o borde de obra) + `Drop Shadow` (`Opacity 80%`, `Distance 8`, `Softness 14`).
