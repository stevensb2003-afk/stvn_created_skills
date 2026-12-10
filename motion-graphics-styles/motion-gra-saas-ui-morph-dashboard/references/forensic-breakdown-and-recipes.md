# Desglose Forense Frame por Frame y Recetas Multi-Stack — `motion-gra-saas-ui-morph-dashboard`

Documentación técnica exhaustiva de la pieza comercial SaaS vertical (`1080×1920`, `30.0 fps`, `452 frames` / `15.07 s`) en verde esmeralda neón y modo claro. Todos los tiempos, capas, curvas físicas y recetas corresponden exclusivamente al video comercial final editado.

---

## 1. Tabla Forense Limpia Frame por Frame (`F:0000` → `F:0451` @ 30 fps)

Base temporal: `1 frame = 33.333 ms`. Paleta base: `#07120D` (fondo oscuro), `#22C55E` / `#10B981` (acento esmeralda), `#F8FAFC` (fondo modo claro), `#111827` (tinta y tarjetas oscuras).

| Escena / Beat | Frames (In → Out) | Tiempo (ms) | Duración (f / ms) | Capas (BG / Mid / FG / FX) | Propiedades Animadas y Valores Exactos | Curva Física / Easing |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1A. Hook: Aparición `"You just"`** | `F:0000` → `F:0015` | `0` → `500` | `16 f / 533 ms` | **BG**: `#07120D` + viñeta radial `#10241A`.<br>**FG**: `"You just"` (`#FFFFFF`, `Inter 700`).<br>**FX**: Gaussian Blur + halo sutil. | `"Yo"` (`F:0000`, `opacity: 0.18`, `blur: 8px`) → `"You"` (`F:0001–F:0006`, `opacity: 0.35→1.0`, `blur: 6px→0px`, `scale: 0.96→1.0`).<br>`"just"` entra por carácter desde `F:0007` hasta `F:0011` totalmente nítido. | `cubic-bezier(0.16, 1, 0.3, 1)` (`expo.out`) con stagger `1–2 f` (`35–66 ms`). |
| **1B. Hook: `"got [22] new orders"` + Counter** | `F:0016` → `F:0054` | `533` → `1800` | `39 f / 1300 ms` | **BG**: `#07120D`.<br>**Mid**: Badge `#22C55E` (`border-radius: 18px`).<br>**FG**: `"got"`, contador `00→22`, `"new orders"`.<br>**FX**: Glow `rgba(34,197,94,0.55)`. | `F:0016`: `"got"` aparece (`opacity: 0→1`), badge inicia en `scale: 0.35`.<br>`F:0024–F:0040`: Pop elástico del badge (`scale: 0.35→1.08→1.0`) mientras los dígitos tabulares ruedan `00→20→22`.<br>`F:0031–F:0047`: `"new orders"` entra abajo (`opacity: 0→1`, `blur: 6px→0px`).<br>`F:0048–F:0054`: Hold de lectura limpia (`233 ms`). | Badge: Spring (`stiffness: 380, damping: 20` / `back.out(1.7)`). Texto: `power2.out`. |
| **2A. Morph Badge → Hero `"Organic Content"`** | `F:0055` → `F:0065` | `1833` → `2167` | `11 f / 367 ms` | **BG**: `#07120D` → gradiente `#22C55E → #0B4A24 → #07120D`.<br>**Mid**: Retrato/presentador rotoscopiado con máscara degradada inferior.<br>**FG**: Titular `"Organic Content"` (`Inter 700`, `line-height: 0.96`).<br>**FX**: Blur de movimiento en pico `F:0059`. | `F:0055–F:0060`: El badge `[22]` se expande desde el centro (`scaleX: 1→9.5`, `scaleY: 1→14`, `borderRadius: 18px→0px`) formando el telón esmeralda; texto de Escena 1 cae (`opacity: 1→0`, `blur: 10px` en `F:0058`).<br>`F:0058–F:0062`: El sujeto rotoscopiado sube `y: +24px→0`, `opacity: 0→1`.<br>`F:0063–F:0065`: Letras de `"Organic Content"` completan entrada. | `cubic-bezier(0.76, 0, 0.24, 1)` (`power3.inOut`) en el morph; `power2.out` en retrato. |
| **2B. Cascada de Toasts Glassmorphism** | `F:0066` → `F:0102` | `2200` → `3400` | `37 f / 1233 ms` | **BG**: Gradiente esmeralda + sujeto (`z: 20`).<br>**FG (`z: 30`)**: Tarjetas flotantes alternando dark glass (`rgba(24,32,28,0.88)`), acento verde (`#22C55E`) y blanco puro (`#FFFFFF`). | `F:0064–F:0082`: Entrada escalonada cada `3–4 f` (`100–133 ms`) de notificaciones (`New order #2042`, `New customer · Instagram`, `Cart recovered`, `Order paid · $124`, `Order fulfilled`, `New order #2043`) con `y: +28px→0`, `scale: 0.88→1.0`, `opacity: 0→1`.<br>`F:0083–F:0102`: Flotación sutil/parallax (`y: ±4px`) con ligera deriva del fondo. | `cubic-bezier(0.34, 1.56, 0.64, 1)` (`back.out(1.4)`, overshoot `~4%`) por tarjeta. |
| **2C. Colapso Z-Squeeze → Píldora Verde** | `F:0103` → `F:0114` | `3433` → `3800` | `12 f / 400 ms` | **BG**: `#07120D`.<br>**Mid**: Contenedor completo de Escena 2.<br>**FX**: Motion blur radial/zoom (pico en `F:0107`) + glow esmeralda intenso. | `F:0103–F:0108`: Toda la escena colapsa al centro (`scale: 1.0→0.16`, `borderRadius: 0→44px`, `blur: 0→10px`).<br>`F:0109–F:0111`: Se condensa en una píldora vertical brillante `#22C55E`.<br>`F:0112–F:0114`: La píldora se desdobla y enlaza directamente con el asta vertical del siguiente titular (`"B"`). | `cubic-bezier(0.85, 0, 0.15, 1)` (`expo.inOut`). |
| **3. Pregunta Cinética + Píldora Highlight** | `F:0115` → `F:0176` | `3833` → `5867` | `62 f / 2067 ms` | **BG**: `#07120D`.<br>**Mid**: Píldora highlight `#22C55E` con glow `blur(18px)`.<br>**FG**: `"But which / video actually / sent them?"` + cursor vertical verde. | `F:0115–F:0145`: Cursor vertical verde (`|`) barre hacia la derecha revelando `"But which"` (`F:0124`) y `"video actually"` (`F:0140`).<br>`F:0146–F:0159`: Barra verde redondeada expande `scaleX: 0.08→1.0` con `transformOrigin: left center`.<br>`F:0160–F:0172`: `"sent them?"` se revela nítido sobre la píldora.<br>`F:0173–F:0176`: Hold de lectura. | Cursor: lineal por carácter; expansión de píldora: `cubic-bezier(0.22, 1, 0.36, 1)` (`power3.out`). |
| **4A. Punch Zoom Tipográfico (`"Meet"`)** | `F:0177` → `F:0195` | `5900` → `6500` | `19 f / 633 ms` | **BG**: `#07120D` + halo verde central.<br>**FG**: Tipografía gigante `"Meet"`.<br>**FX**: Transición cromática `#22C55E → #FFFFFF` + bloom. | `F:0177`: Corte-zoom abrupto a carácter ancla gigante verde (`scale: 1.4→1.1`).<br>`F:0178–F:0187`: Zoom-out rápido (`scale: 2.2→1.0`) mientras letras laterales deslizan (`x: -140px→0`) formando la palabra completa y cambiando de relleno verde a blanco con halo inferior verde. | `cubic-bezier(0.16, 1, 0.3, 1)` (`expo.out`). |
| **4B. Anillos Radar Concéntricos SVG → Marca** | `F:0196` → `F:0247` | `6533` → `8233` | `52 f / 1733 ms` | **BG**: `#07120D`.<br>**Mid**: Núcleo circular `#22C55E` + 2 arcos concéntricos SVG gruesos (`stroke-dasharray`).<br>**FG**: Marca / logotipo blanco.<br>**FX**: Glow esmeralda (`feGaussianBlur`). | `F:0196–F:0218`: El titular colapsa a un punto central verde mientras 2 arcos concéntricos rotan (`rotation: 0°→240°`) y se expanden radialmente (`scale: 0.4→2.6`, `opacity: 1→0`).<br>`F:0219–F:0233`: El núcleo se contrae dando paso al logotipo con blur-reveal.<br>`F:0234–F:0247`: Logotipo blanco nítido en reposo. | Anillos: `cubic-bezier(0.25, 1, 0.5, 1)` (`power2.out`) + rotación lineal; marca: `power2.out`. |
| **5A. Corte Polar Dark→Light + Dashboard KPI** | `F:0248` → `F:0264` | `8267` → `8800` | `17 f / 567 ms` | **BG**: `#F8FAFC` (inversión de polaridad total).<br>**Mid**: Ventana SaaS `"Analytics / Overview"`, tarjeta KPI `#111827`, gráfica SVG área verde.<br>**FG**: `"It lets you"` + píldora verde `"track conversions"`. | `F:0248`: Snap vertical ascendente del dashboard (`y: +180px→0`, `scale: 0.94→1.0`).<br>`F:0248–F:0264`: Contador monetario interpola `$28,000.00 → $30,797.00`; sub-KPIs `180→212`, `140→168`, `2.2%→2.9%`, `$135→$145`.<br>`F:0252–F:0264`: Curva SVG verde se dibuja (`strokeDashoffset: L→0`) revelando gradiente inferior. | Entrada UI: `cubic-bezier(0.19, 1, 0.22, 1)` (`power4.out`); contadores: `power3.out`. |
| **5B. Deriva de Cámara sobre Dashboard** | `F:0265` → `F:0289` | `8833` → `9633` | `25 f / 833 ms` | Misma pila de Escena 5A en estado asentado (`$30,797.00`). | Zoom-in sutil y paneo ascendente (`scale: 1.0→1.05`, `y: 0→-18px`) preparando el salto hacia el embudo vertical. | `cubic-bezier(0.4, 0, 1, 1)` (`power1.in`). |
| **6. Embudo Vertical de Conversión (`4 Niveles`)** | `F:0290` → `F:0358` | `9667` → `11933` | `69 f / 2300 ms` | **BG**: `#F8FAFC`.<br>**Mid**: Conectores verticales `#111827` (`width: 4px`).<br>**FG**: 4 píldoras oscuras `#111827` + 3 badges `#22C55E` (flecha blanca `↓` + pastilla blanca con `%` oscuro). | `F:0290–F:0295`: Nivel 1 entra y cuenta `1.7K→2.7K Sessions`.<br>`F:0294–F:0297`: Conector crece (`scaleY: 0→1`) y badge #1 cuenta `4.5%→6.5%`.<br>`F:0298–F:0311`: Nivel 2 (`177 Carts`) + badge `22%`.<br>`F:0312–F:0327`: Nivel 3 (`39 Checkouts`) + badge `41%`.<br>`F:0328–F:0342`: Nivel 4 (`13→16 Orders`) + cierre de marca.<br>`F:0343–F:0358`: Hold final cristalino. | Píldoras: `power3.out` (`scale: 0.86→1`, `y: -12px→0`); badges: `back.out(1.6)`. Stagger `~14 f` (`467 ms`) por escalón. |
| **7A. Pulso Radar de Retorno Oscuro** | `F:0359` → `F:0388` | `11967` → `12933` | `30 f / 1000 ms` | **BG**: `#07120D` (corte seco desde `#F8FAFC`).<br>**Mid**: Núcleo `#22C55E` + 2 anillos concéntricos rotando. | Callback simétrico de Escena 4B: núcleo pulsa (`scale: 0.7→1.1→0.9`) mientras los 2 arcos rotan y se expanden hacia afuera. | `cubic-bezier(0.25, 1, 0.5, 1)` (`power2.out`) + rotación continua. |
| **7B. Outro CTA con Wipe Luminoso** | `F:0389` → `F:0451` | `12967` → `15033` | `63 f / 2100 ms` | **BG**: `#07120D`.<br>**Mid**: Caja gradiente `#22C55E → transparent` + píldora CTA.<br>**FG**: Logo blanco, `"Sell everywhere. See what sells."`, `"Start your Free trial today."`. | `F:0389–F:0403`: Logotipo entra arriba (`opacity: 0→1`, `scale: 0.92→1.0`).<br>`F:0404–F:0419`: Barra verde despliega `"Sell everywhere."`.<br>`F:0420–F:0434`: La caja expande altura revelando `"See what sells."` + línea inferior.<br>`F:0435–F:0451`: Píldora CTA `"Free trial"` asienta con hold final. | `cubic-bezier(0.16, 1, 0.3, 1)` (`expo.out`). |

---

## 2. Sincronización Audio-Visual (Cue Sheet para `earshot` / `real-sfx`)

Beat base recomendado: groove electrónico limpio a `~116 BPM` sin locución intrusiva, o con voz en off sincronizada dejando respirar los golpes de SFX diegéticos:

| Frame Pico | Tiempo (`ms`) | Magnitud Visual | Acción en Pantalla | Cue Sonoro (SFX / Transiente) |
| :--- | :--- | :--- | :--- | :--- |
| `F:0000–F:0047` | `0–1567` | Media | Blur-reveal de hook y rodamiento `[00 → 22]` | *Mechanical keyboard ticks* suaves + *tonal UI pop* al fijar `[22]` |
| `F:0059–F:0060` | `1967–2000` | Alta | Expansión de badge a telón hero esmeralda | *Air whoosh* ascendente + golpe *sub-bass* en downbeat |
| `F:0066–F:0082` | `2200–2733` | Media | Cascada de notificaciones flotantes | Serie de *soft notification chimes* cada `110 ms` (+1 semitono ascendente) |
| `F:0107–F:0108` | `3567–3600` | Muy Alta | Colapso Z-Squeeze a píldora verde | *Reverse whoosh + dry snap* al comprimir la escena |
| `F:0146–F:0170` | `4867–5667` | Media | Barrido de píldora highlight `"sent them?"` | *Typing ticks* + *soft cloth swipe* al abrir la píldora |
| `F:0177` | `5900` | Alta | Zoom-punch tipográfico | *Tight impact hit* marcando pivote narrativo |
| `F:0202` | `6733` | Media-Alta | Expansión rotatoria de anillos radar SVG | *Sonar synth pulse* modulando filtro paso-bajo hacia arriba |
| `F:0248` | `8267` | Extrema | Inversión polar `#07120D → #F8FAFC` + conteo `$30,797.00` | Golpe seco *kick/snare* + *digital rolling counter ticks* hasta `F:0264` |
| `F:0290–F:0342` | `9667–11400` | Alta | Despliegue vertical del embudo de 4 escalones | 4 *warm UI blips* descendentes + micro-clicks en cada badge `%` |
| `F:0359–F:0435` | `11967–14500` | Extrema | Corte a oscuro con segundo radar → Outro CTA | *Sonar riser* resolviendo en *chime* armónico final |

---

## 3. Recetas Multi-Escena Listas para HyperFrames (`<template>` + GSAP)

> Estas recetas cumplen el contrato determinista de HyperFrames: sin `transform` CSS en elementos animados por GSAP, solo fuentes bundled (`Inter`, `JetBrains Mono`), `tl.fromTo(...)` / `tl.set(...)` para seek exacto en cualquier frame, y cero llamadas a `Math.random()` o `Date.now()`.

### Receta 3.1 — Variables Globales de Marca en `index.html`

```html
<html
  lang="es"
  data-composition-variables='[
    {"id":"bgDark","type":"color","label":"Fondo oscuro esmeralda","default":"#07120D"},
    {"id":"emerald","type":"color","label":"Acento esmeralda","default":"#22C55E"},
    {"id":"emeraldDeep","type":"color","label":"Esmeralda secundario","default":"#10B981"},
    {"id":"bgLight","type":"color","label":"Fondo modo claro","default":"#F8FAFC"},
    {"id":"inkDark","type":"color","label":"Tinta modo claro","default":"#111827"},
    {"id":"heroTitle","type":"string","label":"Titular Hero","default":"Organic Content"}
  ]'
>
```

### Receta 3.2 — Sándwich Z con Presentador HeyGen Rotoscopiado (`compositions/hero-toasts.html`)

Antes de montar esta escena, prepara el sujeto con:
```bash
npx hyperframes remove-background assets/presenter-raw.mp4 --quality best --output assets/presenter-cutout.webm --background-output assets/presenter-plate.webm
npx hyperframes media-treatment assets/presenter-cutout.webm --output assets/presenter-graded.webm
```

```html
<template>
  <style>
    #root {
      position: absolute;
      inset: 0;
      overflow: hidden;
      font-family: "Inter", sans-serif;
      background: var(--bgDark, #07120D);
    }
    #hero-backdrop {
      position: absolute;
      inset: 0;
      z-index: 10;
      background: linear-gradient(180deg, var(--emerald, #22C55E) 0%, #0B4A24 44%, var(--bgDark, #07120D) 78%);
    }
    #hero-title {
      position: absolute;
      top: 220px;
      left: 90px;
      right: 90px;
      z-index: 15;
      color: #FFFFFF;
      font-size: 132px;
      font-weight: 700;
      line-height: 0.96;
      letter-spacing: -0.04em;
      text-align: center;
    }
    #hero-presenter {
      position: absolute;
      left: 0;
      top: 420px;
      width: 1080px;
      height: 1500px;
      object-fit: cover;
      z-index: 20;
      -webkit-mask-image: linear-gradient(180deg, #000000 58%, transparent 96%);
      mask-image: linear-gradient(180deg, #000000 58%, transparent 96%);
    }
    .toast-card {
      position: absolute;
      z-index: 30;
      border-radius: 26px;
      padding: 26px 32px;
      display: flex;
      align-items: center;
      gap: 22px;
      box-shadow: 0 24px 48px rgba(0, 0, 0, 0.42);
    }
    .toast-dark {
      background: rgba(20, 28, 24, 0.90);
      border: 1px solid rgba(255, 255, 255, 0.14);
      color: #FFFFFF;
    }
    .toast-light {
      background: #FFFFFF;
      color: var(--inkDark, #111827);
    }
  </style>

  <div id="root" data-composition-id="hero-toasts" data-width="1080" data-height="1920">
    <div id="hero-stage" style="position: absolute; inset: 0;">
      <div id="hero-backdrop" data-layout-ignore></div>
      <h1 id="hero-title" data-var-text="heroTitle">Organic Content</h1>

      <!-- Sujeto rotoscopiado: timed directo en el <video>, sin CSS filters -->
      <video
        id="hero-presenter"
        class="clip"
        src="assets/presenter-graded.webm"
        muted
        playsinline
        data-start="0.15"
        data-duration="2.2"
        data-layout-ignore
      ></video>

      <div id="hero-toast-1" class="toast-card toast-dark" style="top: 760px; right: 92px; width: 640px;">
        <div>
          <div style="font-size: 32px; font-weight: 700;">New order #2042</div>
          <div style="font-size: 24px; color: #86EFAC; margin-top: 4px;">2 items · $68.00</div>
        </div>
      </div>

      <div id="hero-toast-2" class="toast-card toast-dark" style="top: 1030px; left: 92px; width: 610px;">
        <div>
          <div style="font-size: 32px; font-weight: 700;">Order paid $124</div>
          <div style="font-size: 24px; color: #D1FAE5; margin-top: 4px;">James R. · Verified</div>
        </div>
      </div>

      <div id="hero-toast-3" class="toast-card toast-light" style="top: 1300px; right: 92px; width: 620px;">
        <div>
          <div style="font-size: 32px; font-weight: 700;">Order fulfilled</div>
          <div style="font-size: 24px; color: #374151; margin-top: 4px;">Ships today · Express</div>
        </div>
      </div>
    </div>
  </div>

  <script>
    const tl = gsap.timeline({ paused: true });

    // Morph de apertura desde badge compacto a lienzo completo (0.00s -> 0.33s)
    tl.fromTo(
      "#hero-stage",
      { scale: 0.24, borderRadius: "48px", opacity: 0 },
      { scale: 1, borderRadius: "0px", opacity: 1, duration: 0.33, ease: "power3.inOut" },
      0
    );

    // Entrada titular
    tl.fromTo(
      "#hero-title",
      { y: 28, opacity: 0 },
      { y: 0, opacity: 1, duration: 0.28, ease: "expo.out" },
      0.16
    );

    // Cascada de toasts con rebote elástico cada 110ms
    ["#hero-toast-1", "#hero-toast-2", "#hero-toast-3"].forEach((sel, idx) => {
      tl.fromTo(
        sel,
        { y: 42, scale: 0.88, opacity: 0 },
        { y: 0, scale: 1, opacity: 1, duration: 0.34, ease: "back.out(1.4)" },
        0.34 + idx * 0.11
      );
    });

    // Colapso Z-Squeeze de salida (2.00s -> 2.35s)
    tl.to(
      "#hero-stage",
      { scale: 0.16, borderRadius: "56px", opacity: 0, duration: 0.35, ease: "expo.inOut" },
      2.0
    );

    window.__timelines = window.__timelines || {};
    window.__timelines["hero-toasts"] = tl;
  </script>
</template>
```

### Receta 3.3 — Píldora Highlight Esmeralda con Cursor + Anillos Radar SVG (`compositions/pill-radar.html`)

```html
<template>
  <style>
    #root {
      position: absolute;
      inset: 0;
      overflow: hidden;
      background: var(--bgDark, #07120D);
      font-family: "Inter", sans-serif;
    }
    #pr-question {
      position: absolute;
      inset: 0;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 22px;
      padding: 0 96px;
    }
    .pr-line {
      font-size: 86px;
      font-weight: 700;
      letter-spacing: -0.03em;
      color: #FFFFFF;
      text-align: center;
    }
    #pr-pill-wrap {
      position: relative;
      padding: 16px 46px;
      border-radius: 26px;
    }
    #pr-pill-bg {
      position: absolute;
      inset: 0;
      border-radius: 26px;
      background: linear-gradient(135deg, #22C55E 0%, #10B981 100%);
      box-shadow: 0 0 56px rgba(34, 197, 94, 0.58);
      transform-origin: left center;
    }
    #pr-pill-text {
      position: relative;
      z-index: 2;
      font-size: 86px;
      font-weight: 700;
      letter-spacing: -0.03em;
      color: #052E16;
    }
    #pr-radar-svg {
      position: absolute;
      left: 140px;
      top: 560px;
      width: 800px;
      height: 800px;
    }
  </style>

  <div id="root" data-composition-id="pill-radar" data-width="1080" data-height="1920">
    <div id="pr-question">
      <div id="pr-line-1" class="pr-line">But which</div>
      <div id="pr-line-2" class="pr-line">video actually</div>
      <div id="pr-pill-wrap">
        <div id="pr-pill-bg" data-layout-ignore></div>
        <div id="pr-pill-text">sent them?</div>
      </div>
    </div>

    <svg id="pr-radar-svg" viewBox="0 0 800 800" data-layout-ignore>
      <defs>
        <filter id="radarGlow" x="-40%" y="-40%" width="180%" height="180%">
          <feGaussianBlur stdDeviation="12" result="blur" />
          <feMerge>
            <feMergeNode in="blur" />
            <feMergeNode in="SourceGraphic" />
          </feMerge>
        </filter>
      </defs>
      <g id="pr-ring-outer" filter="url(#radarGlow)">
        <circle cx="400" cy="400" r="300" fill="none" stroke="#22C55E" stroke-width="58"
                stroke-dasharray="1180 710" stroke-linecap="butt" />
      </g>
      <g id="pr-ring-inner" filter="url(#radarGlow)">
        <circle cx="400" cy="400" r="205" fill="none" stroke="#10B981" stroke-width="52"
                stroke-dasharray="780 510" stroke-linecap="butt" />
      </g>
      <circle id="pr-core" cx="400" cy="400" r="106" fill="#22C55E" filter="url(#radarGlow)" />
    </svg>
  </div>

  <script>
    const tl = gsap.timeline({ paused: true });

    // Pregunta cinética + expansión izquierda-derecha de píldora
    tl.fromTo("#pr-line-1", { opacity: 0, filter: "blur(8px)", y: 18 }, { opacity: 1, filter: "blur(0px)", y: 0, duration: 0.30, ease: "expo.out" }, 0.0)
      .fromTo("#pr-line-2", { opacity: 0, filter: "blur(8px)", y: 18 }, { opacity: 1, filter: "blur(0px)", y: 0, duration: 0.30, ease: "expo.out" }, 0.22)
      .fromTo("#pr-pill-bg", { scaleX: 0.08, opacity: 0 }, { scaleX: 1, opacity: 1, duration: 0.34, ease: "power3.out" }, 0.48)
      .fromTo("#pr-pill-text", { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.24, ease: "power2.out" }, 0.62)
      .to("#pr-question", { opacity: 0, scale: 0.85, duration: 0.22, ease: "power2.in" }, 1.25);

    // Anillos radar SVG concéntricos girando y expandiendo
    tl.fromTo("#pr-core", { scale: 0, opacity: 0, svgOrigin: "400 400" }, { scale: 1, opacity: 1, duration: 0.28, ease: "back.out(1.6)", svgOrigin: "400 400" }, 1.42)
      .fromTo("#pr-ring-inner", { scale: 0.45, rotation: -30, opacity: 0, svgOrigin: "400 400" }, { scale: 1.05, rotation: 160, opacity: 0.92, duration: 0.72, ease: "power2.out", svgOrigin: "400 400" }, 1.48)
      .fromTo("#pr-ring-outer", { scale: 0.45, rotation: 20, opacity: 0, svgOrigin: "400 400" }, { scale: 1.18, rotation: 235, opacity: 0.75, duration: 0.78, ease: "power2.out", svgOrigin: "400 400" }, 1.54)
      .to("#pr-radar-svg", { scale: 2.3, opacity: 0, duration: 0.28, ease: "expo.in" }, 2.25);

    window.__timelines = window.__timelines || {};
    window.__timelines["pill-radar"] = tl;
  </script>
</template>
```

> Para el proyecto completo y ejecutable de los 4 beats integrados (Blur-Reveal + Badge `[22]`, Hero `"Organic Content"` + 3 Toasts, Radar SVG → Inversión Dark→Light Dashboard `$30,797.00`, y Embudo Vertical de 4 niveles), revisa [../examples/hyperframes-example/compositions/demo.html](../examples/hyperframes-example/compositions/demo.html).

---

## 4. Grafo de Nodos y Macro Reutilizable en DaVinci Resolve Fusion

Configuración de línea de tiempo: `1080×1920`, `30.0 fps`. Todos los templates deben envolverse en un `GroupOperator` con `InstanceInput` expuestos al Inspector de Edit y finalizar en `KeyStretcher` antes de `MediaOut1` para conservar intactos los tiempos de los morphs (`11–12 f`) al alargar o recortar el clip.

### 4.1 Topología de Nodos por Bloque

1. **Fondo Oscuro Esmeralda (`BG_EmeraldObsidian`)**:
   - `Background1` (`#07120D`, `1080×1920`) → `Merge_Vignette` con `Background2` (`#10241A`) enmascarado por `Ellipse_Halo` (`Width: 0.85`, `Height: 0.55`, `Soft Edge: 0.35`).
2. **Blur-Reveal Tipográfico + Badge `[22]` (`GRP_HookCounter`)**:
   - `TextPlus_Hook` (`Font: Inter Bold`, `Tracking: -0.03`, `Modifier: Follower`, `Order: Left to Right`, `Delay: 1.5`, animando `Opacity: 0 → 1` y `Size: 0.94 → 1.0`).
   - Conectado a `Blur_Reveal` (`Blur Size: 12.0 → 0.0` sincronizado) → `SoftGlow_White` (`Threshold: 0.65`, `Gain: 0.28`, `Glow Size: 16.0`).
   - `Background_Badge` (`Gradient`: `#22C55E → #10B981`) enmascarado por `Rectangle_Badge` (`Corner Radius: 0.24`) + `SoftGlow_Green` (`Gain: 0.45`, `Glow Size: 24.0`, tint `#22C55E`) + `TextPlus_Counter` con expresión Lua en `Styled Text`:
     ```lua
     string.format("%02d", math.floor(math.min(22, math.max(0, (time - 18) * 1.1))))
     ```
3. **Morph Hero `"Organic Content"` + Cascada de Toasts + Colapso Z-Squeeze (`GRP_HeroMorph`)**:
   - `Background_HeroGrad` (`Top: #22C55E`, `Mid: #0B4A24`, `Bottom: #07120D`) recortado por `Rectangle_Morph`:
     - `F:55 → F:60`: `Width: 0.14 → 1.0`, `Height: 0.08 → 1.0`, `Corner Radius: 0.22 → 0.0`.
   - `MediaIn_Presenter` (cutout con alpha o `MagicMask1` en Studio) unido con `Merge_Presenter` usando `Rectangle_FadeMask` (`Soft Edge: 0.22`) en la base del torso.
   - 3–6 nodos de tarjetas (`Rectangle_Card` + `TextPlus_Card`) compuestos sobre `Merge_Toasts`, cada una entrando con `Transform` (`Center Y: -0.03 → 0.0`, `Size: 0.88 → 1.0`, stagger `3.5 frames`).
   - Salida de `Merge_Toasts` → `Transform_ZSqueeze` (`F:103 → F:108`: `Size: 1.0 → 0.16`, `Edges: Canvas`) → `DirectionalBlur_Zoom` (`Blur Type: Zoom`, `Blur Strength: 0.0 → 0.18 → 0.0` con pico en `F:107`) → `Glow_Pill`.
4. **Anillos Radar Concéntricos (`GRP_RadarRings`)**:
   - `Ellipse_Ring1` (`Solid: OFF`, `Border Width: 0.042`, `Length: 0.62`, `Position` animado `0.0 → 0.72`) y `Ellipse_Ring2` (`Width: 0.56`, `Height: 0.315`, `Border Width: 0.036`, `Length: 0.58`, `Position` animado `0.15 → 0.95`) sobre `Background_Neon` (`#22C55E`).
   - `Ellipse_Core` (`Solid: ON`, `Width: 0.20`, `Height: 0.1125`) → `Merge_Radar` → `Transform_RadarScale` (`Size: 0.45 → 2.4`) → `SoftGlow_Radar` (`Glow Size: 30.0`, `Gain: 0.55`).
5. **Dashboard Light-Mode & Embudo (`GRP_DashboardFunnel`)**:
   - `Background_Light` (`#F8FAFC`) → `Merge_Window` (`Rectangle_Card` `#FFFFFF` + `Rectangle_KPI` `#111827`).
   - `Polygon_Curve` (`Solid: OFF`, `Border Width: 0.008`, `Length: 0.0 → 1.0` en `20 frames`) + `Polygon_Area` (`Opacity: 0.28`) recortado por `Rectangle_Wipe` (`Center X` acompañando la punta de la curva).
   - Opcional 2.5D: `ImagePlane3D` + `Camera3D` (`Z: 2.0 → 1.90` en `25 frames`) → `Renderer3D`.
   - `KeyStretcher1` (`Source Start: 0`, `Source End: 150`, `Stretch Start: 36`, `Stretch End: 115`) → `MediaOut1`.

### 4.2 Plantilla `.setting` (`GroupOperator` + `KeyStretcher` para `Templates/Edit/Titles`)

```lua
{
  Tools = ordered() {
    EmeraldSaaS_HeroCard = GroupOperator {
      Inputs = ordered() {
        MainTitle = InstanceInput { SourceOp = "Text_Hero", Source = "StyledText", Name = "Titular Hero" },
        AccentColorR = InstanceInput { SourceOp = "BG_Accent", Source = "TopLeftRed", Name = "Acento Esmeralda", ControlGroup = 1 },
        AccentColorG = InstanceInput { SourceOp = "BG_Accent", Source = "TopLeftGreen", ControlGroup = 1 },
        AccentColorB = InstanceInput { SourceOp = "BG_Accent", Source = "TopLeftBlue", ControlGroup = 1 },
        GlowIntensity = InstanceInput { SourceOp = "SoftGlow_Main", Source = "Gain", Name = "Intensidad Glow", Default = 0.42 },
      },
      Outputs = {
        MainOutput1 = InstanceOutput { SourceOp = "KeyStretcher1", Source = "Output" },
      },
      Tools = ordered() {
        -- Conectar BG_Accent -> Rectangle_Morph -> Merge_Toasts -> Transform_ZSqueeze -> KeyStretcher1
        KeyStretcher1 = KeyStretcher {
          Inputs = {
            SourceStart = Input { Value = 0 },
            SourceEnd = Input { Value = 150 },
            StretchStart = Input { Value = 38 },
            StretchEnd = Input { Value = 112 },
          },
        },
      },
    },
  },
}
```

### 4.3 Curvas en el `Spline Editor` de Fusion
- Selecciona todos los keyframes de morph (`F:55–60`, `F:103–108`) y snap de dashboard (`F:248`), presiona **`F`** (*Flatten*) y abre `Set Ease`:
  - **Morphs (`power3.inOut` / `expo.inOut`)**: *Ease Out* `75%` en el keyframe inicial + *Ease In* `88%` en el keyframe final.
  - **Entradas de Toasts y Embudo (`back.out`)**: tira ligeramente la manija superior por encima del valor objetivo (`+4%` de overshoot) y asienta en `4 frames`.

---

## 5. Hoja de Keyframes y Expresiones en Adobe After Effects

Composición: `1080×1920`, `30 fps`, `Shutter Angle: 220°`, `Motion Blur` activado en precomposiciones de morph.

### 5.1 Stack de Capas
1. `CAM_Master` (`35mm`, parented a `NULL_CamCtrl` 3D para zoom-punch y deriva del dashboard).
2. `BG_Canvas` (`Solid` `#07120D` con `Gradient Ramp` radial `#10241A`; corte en `F:248` a `Solid` `#F8FAFC`).
3. `TXT_KineticHook` (`Inter Bold`): `Text Animator` con `Opacity: 0%`, `Blur: 24px`, `Scale: 92%`; en `Range Selector > Advanced`, `Shape: Ramp Up`, `Ease High: 0%`, `Ease Low: 85%`, animando `Offset: -100% → 100%`.
4. `SHP_EmeraldMorph` (`Shape Layer`: `Rectangle Path` + `Gradient Fill` `#22C55E→#10B981` + `Deep Glow`): animar `Size` y `Roundness` (`F:55 → F:60`).
5. `PRE_HeroToasts`: contiene el telón esmeralda, sujeto con `Luma Matte` degradado y tarjetas toast con desfase de `3–4 f`; al salir (`F:103 → F:108`), animar `Scale [100,100] → [16,16]` + `CC Force Motion Blur` + `Glow`.
6. `SHP_RadarRings`: `Ellipse Path` + `Stroke` (`42–56 px`, `#22C55E`) + `Trim Paths` (`End: 62%`, `Offset: 0° → 240°`) + `Glow` (`Radius: 65`, `Intensity: 1.4`).
7. `PRE_Dashboard`: ventana blanca `#FFFFFF`, tarjeta `#111827`, texto KPI con `Slider Control` (`28000 → 30797`) y `SHP_SalesCurve` con `Trim Paths` (`End: 0% → 100%`) + área degradada en `Alpha Matte`.
8. `PRE_ConversionFunnel`: 4 píldoras oscuras `#111827`, conectores `Trim Paths` (`4 px`) y 3 badges `#22C55E` con pastilla blanca de `%`.

### 5.2 Speed Graph (Influencia Exacta)
- **Morphs y Z-Squeeze**: Salida `15%` / Llegada `88%`.
- **Toasts, Nodos del Embudo y Snap Dashboard**: Salida `25%` / Llegada `78%`.

### 5.3 Expresiones Listas para Copiar y Pegar

**1. Contador monetario tabular (`TXT_SalesCounter > Source Text`)**:
```javascript
var s = effect("Slider Control")("Slider").value;
var val = Math.round(s * 100) / 100;
"$" + val.toLocaleString("en-US", {
  minimumFractionDigits: 2,
  maximumFractionDigits: 2
});
```

**2. Overshoot elástico en tarjetas toast y badges de porcentaje (`Scale` o `Position`)**:
```javascript
amp = 0.05;
freq = 2.8;
decay = 6.5;
n = 0;
if (numKeys > 0) {
  n = nearestKey(time).index;
  if (key(n).time > time) n--;
}
t = (n == 0) ? 0 : time - key(n).time;
if (n > 0 && t < 1) {
  v = velocityAtTime(key(n).time - thisComp.frameDuration / 10);
  value + v * amp * Math.sin(freq * t * 2 * Math.PI) / Math.exp(decay * t);
} else {
  value;
}
```

**3. Flotación sutil orgánica en tarjetas flotantes (`Position` durante el hold)**:
```javascript
wiggle(1.2, 6);
```

**4. Contador escalonado tipo telemetría para sesiones del embudo (`Source Text`)**:
```javascript
posterizeTime(15);
(Math.round(linear(time, 9.67, 9.83, 1.7, 2.7) * 10) / 10).toFixed(1) + "K";
```
