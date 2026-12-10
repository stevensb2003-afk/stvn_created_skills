# Desglose Forense y Recetas Multi-Stack — `motion-gra-xray-glow-25d-creator`

Referencia técnica profunda enfocada **exclusivamente en los efectos VFX y motion graphics del video final editado** (`1080×1920`, `29.97/30 fps`, duración base `55.76 s` / `1671 frames`). Incluye la tabla forense limpia escena por escena y recetas completas listas para producción en **HyperFrames + HeyGen**, **DaVinci Resolve Fusion** y **Adobe After Effects**.

---

## 1. Tabla Forense Limpia Frame por Frame (Solo Efectos Finales Editados)

Reloj base: `29.97 fps` (`1 frame ≈ 33.37 ms`). En proyectos nuevos de HyperFrames a `30 fps` (`1 frame = 33.33 ms`), conserva exactamente el conteo de frames (`F(n) = n / 30`).

| Escena / Beat VFX | Frames (In → Out) | Tiempo (ms) | Duración (f / ms) | Capas Z (BG / Mid / Roto-FG / FX) | Propiedades Animadas y Valores Exactos | Curva / Easing |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **01a. Pulso Rayos X + Flashes Silueta Blanca** | `F:0000 → F:0013` | `0 → 434` | `14 f / 467 ms` | **BG (`Z:1`)**: Cortina rojo oscuro `#4A0006` con viñeta `#0B0A0F`. **Mid (`Z:10`)**: Silueta negra del creador + overlay anatómico cerebro/columna (`#FF4E00` / `#DC2626`). **FG (`Z:20`)**: Arco superior `"¿Es posible"`. **FX (`Z:25`)**: Silueta flash `#FFFFFF` + glow rojo. | `F:0003–0004` y `F:0008`: overlay Rayos X visible al `100%` en `Screen` con glow `24 px`. `F:0006–0007` y `F:0009`: flashes binarios de silueta blanca pura (`#FFFFFF`, `opacity: 1`). Arco `"¿Es posible"` asienta sobre cráneo (`scale: 0.9 → 1.0`, `opacity: 0 → 1`). | `steps(1)` en pulsos flash y Rayos X; `cubic-bezier(0.16, 1, 0.3, 1)` en asentamiento del arco. |
| **01b. Gancho Kinetic + Rayos X Tracked** | `F:0014 → F:0078` | `467 → 2603` | `65 f / 2169 ms` | **BG (`Z:1`)**: Cortina carmesí `#520008`. **Mid (`Z:10`)**: Silueta negra + anatomía cerebro/costillas/mano en `#FF3B00`. **FG (`Z:25`)**: Tipografía curva mixta (`¿Es posible`, `hacer vídeos`, `como estos?`, `sin ser`, `bueno`, `editando?`). **FX (`Z:30`)**: Motion blur direccional + glow carmesí `#FF1E1E`. | `"hacer vídeos"` entra en arco sobre el pecho (`scale: 1.35 → 1.0`, blur vertical `16 → 0 px`); `"como estos?"` blanco anida debajo en `5 f`; `"sin ser"` cruza con blur horizontal a ambos lados de la cabeza (`F:0045`); `"bueno"` entra carmesí saturado con blur lateral (`F:0058`); `"editando?"` entra en cursiva blanca (`scale: 0.85 → 1.04 → 1.0`). | `OutBack` ligero (`cubic-bezier(0.34, 1.56, 0.64, 1)`) en pops; tracking continuo lineal sobre silueta. |
| **02. Estudio Oscuro + Bloom Neón (`empezar de cero`)** | `F:0079 → F:0190` | `2636 → 6340` | `112 f / 3737 ms` | **BG (`Z:1`)**: Estudio oscuro `#0B0A0F` con contraluz naranja-ámbar `#E84A00`, softbox izquierdo y aro LED derecho. **Mid (`Z:12`)**: Titular `"empezar"` dorado `#FACC15`. **Roto-FG (`Z:20`)**: Creador en escritorio con contraste alto teal/orange. **FG (`Z:28`)**: `"de cero"` blanco `#F8FAFC` con bloom intenso. | `F:0079–0125`: `"siempre"` (`opacity: 0 → 1`) + `"igual"` blanco condensado (`y: +40 → 0 px`). `F:0126–0190`: `"empezar"` gigante `#FACC15` barre de derecha a izquierda (`x: +420 → 0 px`, `F:0173`, `7 f`) con sombra profunda; `"de cero"` blanco bold hace punch-in (`scale: 0.9 → 1.0`, `blur: 14 → 0 px`) con halation radial `48 px`. | `Quartic Out` (`cubic-bezier(0.25, 1, 0.5, 1)` / `power4.out`) en barrido horizontal y punch-in. |
| **03a. Transición Burn + Invert Flash + Glitch** | `F:0191 → F:0202` | `6373 → 6740` | `12 f / 400 ms` | **BG (`Z:1`)**: Plano saliente → plano entrante frontal. **FX1 (`Z:35`)**: Máscara circular orgánica carmesí `#B81424` con borde quemado dorado `#FFE64D`. **FX2 (`Z:45`)**: Capa `Invert` negativo cian + `Directional Blur` + glitch RGB horizontal. | `F:0191–0193` (`3 f`): máscara elíptica con desplazamiento turbulento expande `15% → 100%`. `F:0194` (`1 f`): negativo invertido total + `blur(24px)` horizontal. `F:0195` (`1 f`): ruido cromático RGB + scanlines desplazadas. `F:0196–0202` (`7 f`): estabilización limpia al plano frontal. | `power2.in` en erosión orgánica; `steps(1)` en `F:0194` y `F:0195`. |
| **03b. Overlays UI Aditivos + Keyframes + Estética Dolor** | `F:0203 → F:0415` | `6773 → 13847` | `213 f / 7107 ms` | **BG (`Z:1`)**: Plano medio con luz inferior carmesí `#C80000` + contraste frío `#2C5B6E`. **Mid (`Z:15`)**: Overlays UI en modo `Screen/Add` (caja delimitadora roja con cursor `I-beam`, curvas Bézier de velocidad, dados 3D flotantes). **FG (`Z:30`)**: Palabras `"texto manualmente"`, `"keyframes"`, `"ACABE"` rojo neón `#FF1111`. | `F:0203–0260`: typewriter a `1 letra / 2 f` dentro de caja delimitadora inclinada. `F:0261–0315`: zoom lento de overlay Graph Editor (`scale: 1.0 → 1.08`). `F:0316–0360`: rotación 3D de dados (`rotY: 0° → 360°`, `y ± 15 px`). `F:0361–0385`: `"ACABE"` rojo pulsa con glow (`radius: 25 → 55 px`). `F:0386–0415`: pop-in rápido cada `4–5 f`. | `Linear` en zoom lento y typewriter; `OutExpo` en golpes tipográficos. |
| **04. Placa Negra Scanline CRT (`ES POR ELLO`)** | `F:0416 → F:0450` | `13880 → 15015` | `35 f / 1168 ms` | **BG (`Z:1`)**: Negro puro `#000000`. **FG (`Z:20`)**: Tipografía bold blanca `#FFFFFF` con scanlines horizontales CRT (`3 px` llenos / `2 px` oscuros) + aberración RGB. | `F:0416–0424`: `"ES POR"` entra desde máscara de scanlines (`blur: 8 → 0 px`, `y: +8 → 0 px`, `6 f`). `F:0425–0436`: `"ELLO"` se revela mediante erosión de ruido granular horizontal + desfase de canales R/B (`±3 px`, `scaleX: 1.08 → 1.0`, `10 f`), quedando sólido hasta `F:0450`. | `Cubic Out` (`power3.out`) + textura visual posterizada en ruido/scanlines. |
| **05. Rotoscopia tras Cabeza + Ribbon Azul + Corner Pin Laptop** | `F:0451 → F:0603` | `15048 → 20120` | `153 f / 5105 ms` | **BG (`Z:1`)**: Cortina roja saturada `#A80000` + aro LED oscuro superior. **Mid (`Z:15`)**: Cinta de luz azul `#3B82F6` y arcos de texto tras cabeza (`CapCut`, `Premiere Pro`, `After Effects`, `DaVinci`). **Roto-FG (`Z:25`)**: Sujeto sosteniendo laptop abierto. **Tracked-FG (`Z:35`)**: Logo flotante (`Ae`, `Pr`, rueda DaVinci) con `Corner Pin` en pantalla. | Cambios sincronizados cada `30–36 f` (`1.0–1.2 s`): ribbon azul fluye tras cráneo con glow `26 px`; textos curvos emergen tras hombros (`scale: 0.7 → 1.0`, `y: +30 → 0 px`, glow cálido `#FF8C42`); icono sobre pantalla negra hace pop-in elástico (`scale: 0 → 1.12 → 1.0` en `6 f`) bloqueado a los 4 vértices de la pantalla. | `Back Out` (`cubic-bezier(0.34, 1.45, 0.64, 1)`) en iconos Corner Pin; `power2.out` en textos curvos tras cabeza. |
| **06. Titular Curvo/Inclinado detrás de Cabeza (`maldito loco`)** | `F:0604 → F:0636` | `20153 → 21221` | `33 f / 1101 ms` | **BG (`Z:1`)**: Salón oscuro con backlight coral/naranja `#FF5E1A`. **Mid (`Z:15`)**: Titular en dos líneas (`maldito` en arco superior, `loco` inclinado `-12°`, color `#F2D2A9`). **Roto-FG (`Z:25`)**: Creador mirando el móvil con recorte limpio de cabello ocluyendo la base de `"loco"`. | `F:0622–0636`: `"maldito loco"` hace punch-in detrás del cráneo (`scale: 0.85 → 1.02 → 1.0`, `x: +8 → 0 px` en `6 f`) manteniendo el borde superior del cabello limpio por encima de la tipografía. | `OutQuad` suave con leve overshoot (`1.02`). |
| **07. De-blur Óptico de Alto Impacto (`Creator Club`)** | `F:0637 → F:0720` | `21255 → 24024` | `84 f / 2803 ms` | **BG (`Z:1`)**: B-roll cinematográfico alto contraste teal/cyan `#1B5E63`. **FG (`Z:25`)**: Palabras sueltas de impacto (`Creator`, `Club`, `es lo único`, `que`, `necesitas`). | Corte duro en `F:0637`; `F:0639–0644` (`5 f`): `"Creator"` pasa de desenfoque óptico fuerte a nítido (`blur: 28 → 0 px`, `scale: 1.15 → 1.0`, `opacity: 0 → 1`). Cada palabra subsecuente replica el de-blur de `4–5 f`. | `Quintic Out` (`cubic-bezier(0.22, 1, 0.36, 1)` / `power4.out`). |
| **08. Barrido Primer Plano + Tarjeta Glassmorphism Tracked** | `F:0721 → F:0845` | `24057 → 28228` | `125 f / 4171 ms` | **BG (`Z:1`)**: Planos oscuros de claqueta y presentador. **Mid (`Z:15`)**: Barras verticales en primer plano con motion blur lateral (`F:0776–0820`). **FG (`Z:25`)**: Tarjeta UI glassmorphism azul (`backdrop-filter: blur(16px)`, borde `1px rgba(255,255,255,0.28)`) trackeada a la mano + texto rojo `#FF2424`. | `F:0776–0820`: barras verticales cruzan el encuadre (`x: -200 → +200 px`) revelando `"de recursos"` en rojo `#FF2424`. `F:0821–0845`: tarjeta translúcida sigue la trayectoria del dedo (`tracking X/Y`) mientras `"arrastrar y soltar"` se despliega por tracking y opacidad. | `Linear` en barrido de barras; `power2.inOut` en tracking de tarjeta. |
| **09. Showcase Rápido + Placa Neón `LUTS` con Toggle Switch** | `F:0846 → F:1020` | `28261 → 34034` | `175 f / 5840 ms` | **BG (`Z:1`)**: Cortes rápidos oscuros (grid 2.5D, coche rojo `#D11919` con paneo lateral, placa letterbox `#0B0A0F` para `LUTS`). **FX (`Z:10`)**: Halo rojo carmesí `#DC2626` + wash LUT cálido activable. **FG (`Z:25`)**: `"SFX"` dorado con glow rojo, `"LUTS"` amarillo `#FACC15` + toggle luminoso `#4ADE80`/`#F8FAFC`. | `F:0846–0878`: paneo 3D sobre grid inclinado (`rotX: 18°`, `rotY: -22°`). `F:0911–0950`: `"SFX"` amarillo con halo rojo sigue paneo del vehículo. `F:0976–1000`: placa `LUTS` inicia desaturada; en `6 f` (`200 ms`) la perilla desliza de izquierda a derecha (`x: -22 → +22` relativo / `+108 px` a escala `1080p`), encendiendo halo verde-blanco y saturando el fondo de frío a cálido vibrante. | `Expo Out` en cortes de ítem; `back.out(1.6)` en perilla `LUTS`. |
| **10. Tarjetas UI Oscuras 2.5D con DoF + Smear Neón + Barrido Rojo** | `F:1021 → F:1234` | `34067 → 41174` | `214 f / 7140 ms` | **BG (`Z:1`)**: Fondo oscuro `#0B0A0F` con luz lateral ámbar. **Mid (`Z:12`)**: Panel UI oscuro con bisel metálico dorado inclinado en 2.5D (`CLASE 0`–`CLASE 8`) y reflejo especular diagonal + DoF por profundidad. **FG (`Z:30`)**: `"con un"` blanco nítido + palabra en barrido direccional; luego smear verde `#55FF66` (`F:1181–1202`) y `"en redes"` rojo `#D92020` (`F:1213–1220`). | `F:1021–1125`: cámara 3D orbita suavemente sobre el panel UI (`rotY: -25° → +12°`, `rotX: 14°`, `scale: 1.0 → 1.18`), manteniendo foco nítido en las tarjetas centrales (`blur: 0 px`) y desenfoque óptico en extremos (`blur: 4–7 px`). `F:1213–1220` (`6 f`): `"en redes"` entra de izquierda a derecha dejando estela roja y motion blur hasta clavar a `-6°`. | `sine.inOut` en cámara 2.5D; `cubic-bezier(0.16, 1, 0.3, 1)` en barrido frontal. |
| **11. Placa CRT Staccato (`Y NO ESTARÁS SOLO`) + Arco 3D** | `F:1235 → F:1382` | `41208 → 46113` | `148 f / 4938 ms` | **BG (`Z:1`)**: Negro puro `#000000` (`F:1235–1254`) → plano cálido oscuro (`F:1255–1382`). **FG (`Z:25`)**: `"Y NO ESTARÁS SOLO"` en CRT scanlines + palabras alternadas blanco/naranja `#E88B38`. | `F:1235`: `"Y"` pop-on; `F:1237–1238`: glitch horizontal; `F:1239`: `"NO"`; `F:1242–1251`: `"ESTARÁS"` erosiona a sólido. `F:1324`: `"comunidades"` se curva en arco 3D con glow cálido. | `steps(1)` + scanlines en placa negra; `OutBack` en titulares posteriores. |
| **12. Feed UI Oscuro 2.5D con Grano + Bloom Amarillo** | `F:1383 → F:1513` | `46146 → 50484` | `131 f / 4371 ms` | **BG (`Z:1`)**: Interfaz oscura inclinada en 2.5D (`rotX: 14°`, `rotY: 10°`) con grano fino `4%` y scroll continuo. **FG (`Z:25`)**: Subtítulos cinéticos destacando `"apoyarte"` en amarillo `#FFE042` con bloom intenso y `"proceso"` en cursiva blanca. | Scroll vertical continuo (`y: 0 → -240 px`) sobre plano 3D durante `4.37 s`; palabras clave con `SoftGlow` cálido `24 px` y aparición secuencial por frase. | `Linear` suave en scroll UI; `power2.out` en aparición de texto. |
| **13. Cierre CTA con Motion Blur Lateral + Bloom Dorado** | `F:1514 → F:1670` | `50517 → 55722` | `157 f / 5239 ms` | **BG (`Z:1`)**: Plano medio cálido oscuro con sombra roja en fondo. **FG (`Z:25`)**: `"Así que"`, `"dejar de perder horas"`, `"en el botón de aquí abajo"` con palabras clave en amarillo `#FFE042` + bloom `24 px`. | `F:1514–1521` (`7 f`): `"Así que"` entra desde derecha (`x: +350 → 0 px`) con `Directional Blur` intenso (`45 → 0 px`). `F:1555–1670`: `"horas"` y `"en el botón"` hacen punch-in (`scale: 0.88 → 1.0`, `5 f`) con bloom dorado sostenido hasta el final. | `Quintic Out` (`cubic-bezier(0.19, 1, 0.22, 1)`) en entrada lateral; `back.out(1.6)` en CTA final. |

---

## 2. Recetas Multi-Escena Listas para Producción en HyperFrames

Todas las recetas siguen estrictamente el contrato de HyperFrames (`<template>`, `#root` con `inset: 0`, fuentes bundled, `tl.fromTo`, sin `transform` CSS en elementos animados por GSAP, determinismo total y registro `window.__timelines["<id>"] = tl`).

### Receta HF-1 — Sándwich Z Rotoscopiado (Texto Curvo + Ribbon Azul tras Cabeza + Cutout WebM)

Requiere haber ejecutado previamente:
```bash
npx hyperframes remove-background assets/presenter.mp4 \
  -o assets/presenter-cutout.webm --quality best \
  --background-output assets/presenter-plate.webm
```

```html
<!-- compositions/roto-behind-head.html -->
<template>
  <style>
    #root {
      position: absolute;
      inset: 0;
      overflow: hidden;
      background: #0B0A0F;
      font-family: 'Archivo Black', 'Montserrat', sans-serif;
    }
    .full-video {
      position: absolute;
      left: 0;
      top: 0;
      width: 1080px;
      height: 1920px;
      object-fit: cover;
    }
    #rbh-mid-stage {
      position: absolute;
      inset: 0;
      z-index: 15;
      pointer-events: none;
    }
    #rbh-cutout-wrap {
      position: absolute;
      inset: 0;
      z-index: 25;
      pointer-events: none;
    }
    #rbh-laptop-pin {
      position: absolute;
      left: 635px;
      top: 720px;
      width: 180px;
      height: 180px;
      border-radius: 34px;
      background: linear-gradient(145deg, #2563EB 0%, #1D4ED8 100%);
      border: 3px solid rgba(147, 197, 253, 0.65);
      box-shadow: 0 0 42px rgba(59, 130, 246, 0.85), 0 18px 36px rgba(0, 0, 0, 0.6);
      display: flex;
      align-items: center;
      justify-content: center;
      color: #F8FAFC;
      font-size: 86px;
      letter-spacing: -0.04em;
      z-index: 35;
    }
  </style>

  <div id="root" data-composition-id="roto-behind-head" data-width="1080" data-height="1920">
    <!-- Z:10 Fondo limpio sin el presentador -->
    <video
      id="rbh-plate"
      class="clip full-video"
      src="assets/presenter-plate.webm"
      data-start="0"
      data-media-start="0"
      data-duration="3.0"
      data-track-index="1"
      muted
      playsinline
      style="z-index: 10;"
    ></video>

    <!-- Z:15 Capa intermedia detrás del cabello/hombros: Ribbon azul + Texto curvo -->
    <div id="rbh-mid-stage" data-layout-ignore>
      <svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;inset:0;">
        <defs>
          <filter id="rbh-blue-glow" x="-30%" y="-30%" width="160%" height="160%">
            <feGaussianBlur stdDeviation="16" result="blur" />
            <feMerge>
              <feMergeNode in="blur" />
              <feMergeNode in="SourceGraphic" />
            </feMerge>
          </filter>
          <path id="rbh-head-arc" d="M 110,640 Q 540,420 970,640" fill="none" />
        </defs>
        <path
          id="rbh-ribbon"
          d="M 180,820 C 420,760 560,600 940,650"
          fill="none"
          stroke="#60A5FA"
          stroke-width="26"
          stroke-linecap="round"
          stroke-dasharray="900"
          filter="url(#rbh-blue-glow)"
        />
        <text
          id="rbh-curved-title"
          fill="#FDE68A"
          font-size="118"
          font-family="'Archivo Black', 'Montserrat', sans-serif"
          letter-spacing="-2"
        >
          <textPath href="#rbh-head-arc" startOffset="50%" text-anchor="middle" data-var-text="behindHeadline">
            AFTER EFFECTS
          </textPath>
        </text>
      </svg>
    </div>

    <!-- Z:25 Presentador rotoscopiado al frente (el wrapper untimed permite animar opacidad si hace falta) -->
    <div id="rbh-cutout-wrap">
      <video
        id="rbh-cutout"
        class="clip full-video"
        src="assets/presenter-cutout.webm"
        data-start="0"
        data-media-start="0"
        data-duration="3.0"
        data-track-index="2"
        data-has-audio="true"
        playsinline
      ></video>
    </div>

    <!-- Z:35 Icono luminoso sobre la pantalla de laptop (Corner Pin 2.5D) -->
    <div id="rbh-laptop-pin" data-layout-allow-overlap>Ae</div>
  </div>

  <script>
    const tl = gsap.timeline({ paused: true });

    tl.fromTo(
      "#rbh-ribbon",
      { strokeDashoffset: 900, opacity: 0 },
      { strokeDashoffset: 0, opacity: 0.95, duration: 0.35, ease: "power3.out" },
      0.10
    )
    .fromTo(
      "#rbh-curved-title",
      { y: 50, opacity: 0 },
      { y: 0, opacity: 1, duration: 0.28, ease: "power3.out" },
      0.16
    )
    .fromTo(
      "#rbh-laptop-pin",
      { scale: 0, rotationY: -24, rotationX: 10, rotationZ: 7, opacity: 0 },
      { scale: 1, rotationY: -18, rotationX: 8, rotationZ: 5, opacity: 1, duration: 0.20, ease: "back.out(1.5)" },
      0.28
    );

    window.__timelines = window.__timelines || {};
    window.__timelines["roto-behind-head"] = tl;
  </script>
</template>
```

---

### Receta HF-2 — Placa Negra CRT Scanlines + Aberración Cromática + Transición Invert/Glitch

```html
<!-- compositions/crt-impact.html -->
<template>
  <style>
    #root {
      position: absolute;
      inset: 0;
      overflow: hidden;
      background: #000000;
      font-family: 'Archivo Black', 'Montserrat', sans-serif;
    }
    #crt-bg {
      position: absolute;
      inset: 0;
      background: radial-gradient(circle at 50% 50%, #14121B 0%, #000000 72%);
      z-index: 1;
    }
    #crt-stage {
      position: absolute;
      inset: 0;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 18px;
      z-index: 10;
    }
    .crt-word {
      font-size: 132px;
      line-height: 0.94;
      letter-spacing: -0.03em;
      text-transform: uppercase;
      color: #F8FAFC;
      text-shadow:
        -4px 0 0 rgba(220, 38, 38, 0.85),
        4px 0 0 rgba(59, 130, 246, 0.85),
        0 0 28px rgba(248, 250, 252, 0.55);
      padding: 4px 18px;
    }
    #crt-scanlines {
      position: absolute;
      inset: 0;
      background: repeating-linear-gradient(
        to bottom,
        transparent 0px,
        transparent 3px,
        rgba(0, 0, 0, 0.55) 3px,
        rgba(0, 0, 0, 0.55) 6px
      );
      pointer-events: none;
      z-index: 20;
    }
    #crt-invert-flash {
      position: absolute;
      inset: 0;
      background: #38BDF8;
      mix-blend-mode: difference;
      pointer-events: none;
      z-index: 30;
    }
  </style>

  <div id="root" data-composition-id="crt-impact" data-width="1080" data-height="1920">
    <div id="crt-bg" data-layout-ignore></div>
    <div id="crt-stage">
      <div id="crt-line-1" class="crt-word">ES POR</div>
      <div id="crt-line-2" class="crt-word">ELLO</div>
    </div>
    <div id="crt-scanlines" data-layout-ignore></div>
    <div id="crt-invert-flash" data-layout-ignore></div>
  </div>

  <script>
    const F = (n) => n / 30;
    const tl = gsap.timeline({ paused: true });

    // Flash negativo de 1 frame al arranque (corte tipo Burn/Invert)
    tl.set("#crt-invert-flash", { opacity: 1 }, 0)
      .set("#crt-invert-flash", { opacity: 0 }, F(1))
      .fromTo(
        "#crt-line-1",
        { opacity: 0, y: 14, filter: "blur(10px)" },
        { opacity: 1, y: 0, filter: "blur(0px)", duration: F(6), ease: "power3.out" },
        F(2)
      )
      .fromTo(
        "#crt-line-2",
        { opacity: 0, scaleX: 1.14, filter: "blur(16px)" },
        { opacity: 1, scaleX: 1, filter: "blur(0px)", duration: F(9), ease: "power4.out" },
        F(8)
      );

    window.__timelines = window.__timelines || {};
    window.__timelines["crt-impact"] = tl;
  </script>
</template>
```

---

### Receta HF-3 — Switch `LUTS` Vinculado en Vivo a `media-treatment` (`--hf-color-grading-*`)

Cuando trabajas con video real etalonado por HyperFrames (`npx hyperframes media-treatment --selector '#luts-footage' --grading '{"lut":"assets/dark-neon.cube","bloom":0.9,"contrast":1.18}' --apply`), anima la transición de OFF a ON en `6 frames (0.20 s)` con las propiedades CSS nativas del motor de grading:

```js
// Dentro del <script> de la subcomposición LUTs
tl.set("#luts-footage", {
  "--hf-color-grading-lut-intensity": 0,
  "--hf-color-grading-bloom": 0.1
}, 0)
.fromTo(
  "#luts-knob",
  { x: 0 },
  { x: 108, duration: 0.20, ease: "back.out(1.6)" },
  0.32
)
.to(
  "#luts-footage",
  {
    "--hf-color-grading-lut-intensity": 1,
    "--hf-color-grading-bloom": 1.35,
    duration: 0.20,
    ease: "power3.out"
  },
  0.32
);
```

> Para ver el proyecto completo ejecutable de 4 beats en `5.0 s` (Rayos X + `EMPEZAR DE CERO` + `LUTS` Toggle + Tarjetas UI 2.5D con DoF), inspecciona [`../examples/hyperframes-example/compositions/demo.html`](../examples/hyperframes-example/compositions/demo.html).

---

## 3. Grafo de Nodos y Macro para DaVinci Resolve Fusion (`.setting`)

### Topología de Nodos Fusion para los 4 Pilares Visuales

1. **Sándwich Rayos X + Flashes Blancos**:
   - `MediaIn1` (Video estudio oscuro) → `MagicMask1` (aislamiento de sujeto).
   - Rama Flash Blanco: `Background_White (#FFFFFF)` enmascarado por `MagicMask1` → `Merge_Flash` (`Blend` animado por keyframes `Step In`: `1` en `f6–7` y `f9`, `0` en el resto).
   - Rama Rayos X: `MediaIn_XRay` enmascarado por `MagicMask1` → `SoftGlow_Red` (`Gain = 1.85`, `GlowSize = 18`, tinte `#DC2626`) → `Merge_XRay` (`ApplyMode = Screen`).
2. **Bloom Neón Dual (`EMPEZAR / DE CERO` y `LUTS`)**:
   - `TextPlus_Hero` → bifurcar en `SoftGlow_Core` (`GlowSize = 8`, `Gain = 1.2`, `#FACC15`) + `SoftGlow_Halo` (`GlowSize = 48`, `Gain = 1.6`, `#DC2626`) → `Merge_Add` (`ApplyMode = Screen`) → `DirectionalBlur` (`Length` animado `0.045 → 0` en `7 f`).
3. **Corner Pin en Laptop**:
   - `MediaIn1` → `PlanarTracker1` (Tracker: `Hybrid Point/Area`, Operation Mode: `Corner Pin`) → conectar entrada `Corner Pin 1` al `MediaIn_AppLogo` pasado por `Transform_Pop` (`Size: 0 → 1.12 → 1.0` en `6 f`, curva Spline overshoot) → `SoftGlow_Blue` (`#3B82F6`).
4. **UI Oscura 2.5D + Profundidad de Campo (`DoF`)**:
   - `MediaIn_UI` → `ImagePlane3D` (`RotationY = -20°`, `RotationX = 13°`, `RotationZ = -7°`) → `Merge3D` ← `Camera3D` (con paneo `Y` sutil y plano focal en el centro de las tarjetas) → `Renderer3D` (`Software/Hardware`, `Enable Lighting = Off`, `Accumulation Effects -> Depth of Field = On`, `Focal Plane` centrado en `CLASE 04`, `DoF Blur = 0.04`) → `FilmGrain` (`4%`).

### Macro Reutilizable `.setting` (`GroupOperator` + `KeyStretcher`) para Títulos Bloom Neón

Instala este template en `Templates/Edit/Titles/` (o vía `davinci-resolve-mcp`) para controlar texto, color del núcleo, color del bloom y duración flexible desde el Inspector de la página Edit:

```lua
{
	Tools = ordered() {
		DarkNeonBloomTitle = GroupOperator {
			Inputs = ordered() {
				MainText = InstanceInput { SourceOp = "TitleText", Source = "StyledText", Name = "Texto Principal", Default = "DE CERO" },
				FontFamily = InstanceInput { SourceOp = "TitleText", Source = "Font", Name = "Tipografía", Default = "Montserrat" },
				FontSize = InstanceInput { SourceOp = "TitleText", Source = "Size", Name = "Tamaño", Default = 0.14 },
				CoreColorR = InstanceInput { SourceOp = "TitleText", Source = "Red1", Name = "Color Núcleo", ControlGroup = 1, Default = 0.98 },
				CoreColorG = InstanceInput { SourceOp = "TitleText", Source = "Green1", ControlGroup = 1, Default = 0.80 },
				CoreColorB = InstanceInput { SourceOp = "TitleText", Source = "Blue1", ControlGroup = 1, Default = 0.08 },
				BloomGain = InstanceInput { SourceOp = "NeonBloom", Source = "Gain", Name = "Intensidad Bloom", Default = 1.65 },
				BloomSize = InstanceInput { SourceOp = "NeonBloom", Source = "GlowSize", Name = "Radio Bloom", Default = 34.0 },
				MotionBlurLen = InstanceInput { SourceOp = "SwipeBlur", Source = "Length", Name = "Pico Motion Blur", Default = 0.04 }
			},
			Outputs = {
				MainOutput1 = InstanceOutput { SourceOp = "TimingStretcher", Source = "Output" }
			},
			Tools = ordered() {
				TitleText = TextPlus {
					Inputs = {
						Width = Input { Value = 1080 },
						Height = Input { Value = 1920 },
						StyledText = Input { Value = "DE CERO" },
						Font = Input { Value = "Montserrat" },
						Style = Input { Value = "Black Italic" },
						Size = Input { Value = 0.14 },
						Red1 = Input { Value = 0.98 },
						Green1 = Input { Value = 0.80 },
						Blue1 = Input { Value = 0.08 }
					}
				},
				SwipeTransform = Transform {
					Inputs = {
						Input = Input { SourceOp = "TitleText", Source = "Output" },
						Center = Input { SourceOp = "SwipeCenterPath", Source = "Value" },
						Size = Input { SourceOp = "PunchScaleSpline", Source = "Value" }
					}
				},
				SwipeBlur = DirectionalBlur {
					Inputs = {
						Input = Input { SourceOp = "SwipeTransform", Source = "Output" },
						Angle = Input { Value = 0.0 },
						Length = Input { SourceOp = "BlurDecaySpline", Source = "Value" }
					}
				},
				NeonBloom = SoftGlow {
					Inputs = {
						Input = Input { SourceOp = "SwipeBlur", Source = "Output" },
						Threshold = Input { Value = 0.25 },
						Gain = Input { Value = 1.65 },
						GlowSize = Input { Value = 34.0 },
						ColorScale = Input { Value = 1 },
						RedScale = Input { Value = 1.0 },
						GreenScale = Input { Value = 0.22 },
						BlueScale = Input { Value = 0.15 }
					}
				},
				TimingStretcher = KeyStretcher {
					Inputs = {
						Input = Input { SourceOp = "NeonBloom", Source = "Output" },
						SourceStart = Input { Value = 0 },
						SourceEnd = Input { Value = 60 },
						StretchStart = Input { Value = 12 },
						StretchEnd = Input { Value = 52 }
					}
				},
				SwipeCenterPath = Path {
					KeyFrames = {
						[0] = { 0, RH = { 2, 0.72 }, Flags = { Linear = true } },
						[7] = { 1, LH = { 1, 1.0 } }
					}
				},
				PunchScaleSpline = BezierSpline {
					KeyFrames = {
						[0] = { 1.24, RH = { 2.2, 1.02 } },
						[7] = { 1.0, LH = { 2.0, 1.0 } }
					}
				},
				BlurDecaySpline = BezierSpline {
					KeyFrames = {
						[0] = { 0.04, RH = { 2.0, 0.005 } },
						[6] = { 0.0, LH = { 1.5, 0.0 } }
					}
				}
			}
		}
	}
}
```

---

## 4. Hoja de Keyframes y Expresiones para Adobe After Effects

### Jerarquía de Composición (`1080×1920`, `29.97/30 fps`, `Shutter Angle: 240°`)
1. `Layer 1 — [FX] Adjustment_Burn_Invert_Glitch`: activo solo en cortes clave (`1 f` efecto `Invert` + `Directional Blur 35 px`, seguido de `1 f` `VR Digital Glitch` con `Distortion = 40`, `Color Distortion = 25`).
2. `Layer 2 — [FG] Title_Hero_Bloom`: capa de texto bold italic con doble `Glow` / `Deep Glow` (`Radius 26` dorado + `Radius 78` rojo/ámbar) y `Motion Blur` activado.
3. `Layer 3 — [Tracked] Precomp_Laptop_Logo`: vinculado a datos `Corner Pin` exportados desde **Mocha AE** sobre la pantalla del portátil.
4. `Layer 4 — [Roto] Presenter_Foreground`: duplicado del metraje con **Roto Brush 3.0** (`Best Quality`, `Feather 2.5 px`, `Shift Edge -8%` para eliminar halo gris de borde). Para los flashes blancos (`f6–7`, `f9`), duplicar esta capa con efecto `Fill (#FFFFFF)` y `Opacity` en keyframes tipo **Hold**.
5. `Layer 5 — [Mid] Curved_Text_And_Blue_Ribbon`: texto en trazado circular (`Path Options`) + trazo `Trim Paths` azul `#3B82F6` con `Glow` intenso; al estar debajo de `Layer 4`, queda limpiamente oculto detrás de la cabeza.
6. `Layer 6 — [BG] Studio_Plate_Graded`: metraje base con Lumetri Color (sombras aplastadas hacia `#0B0A0F`, contraluz carmesí `#DC2626` o ámbar `#E84A00`, viñeta `-1.8`).

### Expresión 1 — Rebote Elástico para Pop-in de Iconos Corner Pin y Toggle `LUTS`
Aplicar en `Scale` (logos en laptop) o `Position` (perilla del switch `LUTS`) tras colocar dos keyframes separados `6 frames` (`Easy Ease` con `80%` influencia de entrada):

```javascript
// Overshoot elástico limpio (frenado en ~10 frames sin vibración excesiva)
n = 0;
if (numKeys > 0) {
  n = nearestKey(time).index;
  if (key(n).time > time) n--;
}
t = (n == 0) ? 0 : (time - key(n).time);
if (n > 0 && t < 0.8) {
  v = velocityAtTime(key(n).time - thisComp.frameDuration / 10);
  amp = 0.042;
  freq = 3.2;
  decay = 7.5;
  value + v * amp * Math.sin(freq * t * 2 * Math.PI) / Math.exp(decay * t);
} else {
  value;
}
```

### Expresión 2 — Deriva Orgánica de Cámara 3D sobre Tarjetas UI Oscuras (`Null_Cam`)
Activar `3D Layer` en el panel UI (`Rotation Y = -20°`, `Rotation X = 13°`, `Rotation Z = -7°`), crear `Camera 35mm` con `Depth of Field = ON`, `Aperture = 45 px`, `Blur Level = 120%`, y aplicar en `Position` de `Null_Cam`:

```javascript
// Micro-flotación táctil para paneles UI 2.5D sin mareo
posterizeTime(15);
wiggle(0.65, 10);
```

### Expresión 3 — Pulso Orgánico del Halo Neón (`Glow Intensity` / `Opacity`)
Aplicar en `Glow Intensity` del cerebro Rayos X o del título `LUTS` una vez activado:

```javascript
// Respiración luminosa determinista a 128 BPM (~2.13 Hz)
bpm = 128;
baseIntensity = 1.45;
pulseAmount = 0.22;
baseIntensity + Math.sin(time * (bpm / 60) * Math.PI * 2) * pulseAmount;
```
