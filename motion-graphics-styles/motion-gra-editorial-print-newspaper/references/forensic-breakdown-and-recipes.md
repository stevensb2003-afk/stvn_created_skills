# Desglose Forense Completo y Recetas Multi-Stack — Editorial Impreso, Periódico Halftone, Guion de Cine y Collage Táctil

Documento técnico de referencia para el skill [`motion-gra-editorial-print-newspaper`](../SKILL.md). Contiene la tabla forense depurada de todos los efectos visuales del video final (a `1080 × 1920 @ 30 fps`, `33.33 ms/frame`) y recetas listas para producción en **HyperFrames + HeyGen**, **DaVinci Resolve Fusion** y **Adobe After Effects**.

---

## 1. Tabla Forense Completa Frame por Frame (Efectos Finales Editados)

Paleta maestra del sistema editorial:
- **Verde Bosque Tinta:** `#112419` (variante profunda `#0D1D14`)
- **Papel Crema Archivo:** `#EFECE1` (variante cálida `#F2EFE4`)
- **Verde Esmeralda Oscuro:** `#1B3B2B`
- **Dorado Arena Impreso:** `#C8A96B` (acento claro `#D8C99B`)
- **Negro Tinta Carbón:** `#141414`

| Efecto Editorial | Ventana Relativa (`f / ms`) | Capas (`BG / Mid / FG / FX`) | Propiedades Animadas y Valores Calibrados | Curva / Easing Exacto | Pico Visual / SFX Asociado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01. 3D Layer Explode** | `33 f` / `1100 ms` | **BG:** Fondo `#08120D` + plano `ROOM`. **Mid:** Plano `TYPE` (serif crema). **FG:** Plano `SUBJECT` (sujeto alfa), plano `GRAPHIC` (tarjeta editorial), plano `SOUND` (onda). **FX:** Marcos wireframe `1.5 px` crema. | `f 0–9`: Pila rotada `rotateY: -28°`, `scale: 0.72`, planos separados `ΔZ = 120 px` (`-240` a `+240 px`). `f 10–18`: Subtítulo tipográfico se desliza verticalmente (`+45 px → 0`). `f 19–29`: Colapso 3D simultáneo (`rotateY: -28° → 0°`, `translateZ → 0`, `scale: 0.72 → 1.0`). `f 30–32`: Disolución de bordes wireframe. | `cubic-bezier(0.22, 1, 0.36, 1)` (`power4.out`) en colapso; `power2.out` en slide tipográfico | Pico en `f 23` (`mad = 20.53`) · `short-whoosh` |
| **02. Giant Word Stamp Serif** | `32 f` / `1067 ms` | **BG:** Estudio verde bosque. **Mid:** Tipografía serif crema `#EFECE1` (`word` pequeño itálico `72 px`; `STAMP` monumental `250–280 px`). **FG:** Sujeto recortado con canal alfa. | `f 1–11`: Palabra menor entra detrás del hombro (`scale: 0.92 → 1.0`, `y: +22 → 0`, `opacity: 0 → 1`). `f 12–23`: Palabra mayor impacta detrás de la cabeza (`scale: 1.18 → 1.0`, `y: +12 → 0`), ocluida limpiamente por gorra y hombros. `f 24–31`: Hold y salida rápida. | `cubic-bezier(0.16, 1, 0.3, 1)` (`expo.out`, impacto seco sin rebote) | Impacto en `f 12` · golpe seco / `t-bass-2` |
| **03. Live Selection Cursor** | `35 f` / `1167 ms` | **BG:** Estudio estático. **Mid:** Sujeto recortado desplazable. **FG:** Bounding box `#C8A96B` (`stroke: 2 px`) con 8 nodos `10×10 px`, pill de dimensiones monospace (`507 × 767` → `495 × 772`) y cursor vectorial etiquetado. | `f 0–7`: Aparición del recuadro de selección alrededor de la silueta. `f 8–31`: El cursor se posa en el tirador inferior derecho y arrastra ligeramente al sujeto en `X/Y` y escala, actualizando el readout numérico en vivo sobre el borde superior. `f 32–34`: Desaparición limpia antes del corte. | `cubic-bezier(0.45, 0, 0.55, 1)` (`sine.inOut`, arrastre guiado orgánico) | Agarre en `f 2–12` (`pk = 0.869`) · `clean-ding` / clic táctil |
| **04a. Cream Film Intertitle** | `18 f` / `600 ms` (extensible a `36 f`) | **BG:** Papel crema `#EFECE1` con grano sutil. **Mid:** Timecode `Space Mono` (`00:00:06:26 → 00:00:07:13`), título serif `#112419` (`TITLE` / `CARD`), línea divisoria `#C8A96B`. | `f 0`: Corte duro (o wipe `6 f`) a pantalla crema. `f 2–5`: `"TITLE"` sube desde máscara de recorte (`y: +40 → 0`). `f 10–13`: Segunda línea + regla horizontal dorada (`scaleX: 0 → 1`); timecode corre cuadro a cuadro. | Corte duro `0 f` + `cubic-bezier(0.19, 1, 0.22, 1)` (`power4.out`) en reveal tipográfico | Corte en `f 0` (`mad = 172.8`) · `shutter` seco |
| **04b. Title Card Dive** | `23 f` / `767 ms` | **BG:** Crema `#EFECE1`. **Mid:** Marco biselado verde oscuro `#1B3B2B` (`border-radius: 48 px`, barra de tiempo editorial) conteniendo la toma principal + label serif `DIVE`. | `f 0–5`: El cuadro completo se contrae (`scale: 1.0 → 0.58`) revelando el marco redondeado verde y `"DIVE"` abajo. `f 6–12`: Pausa breve (`7 f`) con la cámara corriendo dentro del marco. `f 13–17`: Zoom de inmersión explosivo (`scale: 0.58 → 1.05 → 1.0`) llenando el lienzo. `f 18–22`: Asentamiento. | Contracción `expo.out`; inmersión `cubic-bezier(0.7, 0, 0.2, 1)` (`power3.inOut`) | Contracción `f 1` (`mad = 170.4`, `simple-whoosh`); inmersión `f 16` (`mad = 69.6`, `deep-short-whoosh`) |
| **05. 3D Typographic Orbit Ring** | `34 f` / `1133 ms` | **BG:** Estudio. **Mid:** Mitad trasera del cilindro de texto serif (`Z < 0`, `opacity: 0.45`). **FG:** Sujeto recortado + mitad frontal del anillo (`Z > 0`, `opacity: 1.0`). | `f 4–31`: Anillo de texto serif crema orbita `rotateY: 0° → 360°` con inclinación `rotateX: -12°` alrededor de la cabeza; caracteres traseros quedan ocluidos por el alfa del sujeto y los frontales cruzan nítidos. `f 32–33`: Cierre rápido. | `none` (`linear`) continuo en `rotateY` + `power2.out` en entrada/salida | Paso frontal `f 14` (`pk = 0.830`) · *whoosh* tonal |
| **06. Layered Dolly Zoom** | `32 f` / `1067 ms` | **BG:** Placa de fondo del estudio. **FG:** Sujeto recortado con compensación de escala. | `f 3–28`: Contrazoom *Vertigo* por capas: `BG` escala `1.00 → 1.38` y desplaza el eje vertical `-24 px`, mientras `FG` compensa `1.00 → 0.96` manteniendo constante el tamaño aparente del sujeto. `f 29–31`: Retorno a `scale: 1.0`. | `cubic-bezier(0.37, 0, 0.63, 1)` (`sine.inOut`) | Rampa suave en `f 3–28` · subgrave ascendente |
| **07. Storyboard Fan Deck** | `41 f` / `1367 ms` | **BG:** Estudio verde bosque. **FG:** Sujeto + abanico de 3–4 tarjetas editoriales verticales (`border: 4 px #EFECE1/#C8A96B`, miniaturas de escena y pies tipográficos). | `f 4–14`: Cartas salen de la pila inferior (`y: +420 → destino`, `rotation: -11°/0°/+11°` o `-8°/-3°/+3°/+8°`, stagger `2–3 f`). `f 15–37`: Flotan en abanico con carta central elevada (`scale: 1.06`). `f 38–40`: Se recogen hacia abajo y salen. | `cubic-bezier(0.34, 1.56, 0.64, 1)` (`back.out(1.45)`) al repartir; `power3.in` al recoger | Reparto `f 11` (`pk = 0.857`) · ráfaga de 3–4 `shutter` |
| **08. Code Body Silhouette** | `38 f` / `1267 ms` | **BG:** Estudio atenuado (`opacity: 0.25`) con código monospace tenue. **Mid/FG:** Silueta del sujeto rellena de código ASCII coloreado según luminancia original. | `f 3–7`: Transición en bloques de mosaico/texto que sustituye fondo y cuerpo por matriz de código. `f 8–34`: Scroll vertical discreto y parpadeo de caracteres a `15 fps` siguiendo la silueta viva. `f 35–37`: Retorno a imagen real. | Escalonado `steps(1)` / `posterizeTime(15)` | Cambio en `f 3` (`mad = 26.9`) · `synthetic-bubble-pop` |
| **09. Blow Away Particles** | `36 f` / `1200 ms` | **BG:** Placa limpia del estudio (silla vacía reconstruida por *inpainting*). **FG:** Partículas granulares emitidas desde el alfa del sujeto. | `f 4–18`: Desintegración en polvo de derecha a izquierda (`translateX: 0 → -320 px`, turbulencia, `opacity: 1 → 0`) dejando placa vacía en `f 19–22`. `f 23–34`: Reensamblado inverso hacia el sujeto sólido en `f 35`. | `cubic-bezier(0.4, 0, 0.2, 1)` (`power2.inOut`) + ruido direccional `-X` | Pico `f 1–9` (`pk = 0.873`) · ráfaga de viento / `simple-whoosh` |
| **10. Radial Shockwave** | `29 f` / `967 ms` | **BG:** Estudio con mapa de desplazamiento radial. **Mid:** Anillo de refracción especular. **FG:** Sujeto recortado intacto. | `f 4–21`: Anillo concéntrico nace detrás del torso (`radius: 0% → 145%`), deformando el fondo (`Max Displacement: 45 px`) con destello en el borde. `f 22–28`: Disipación completa. | `cubic-bezier(0.12, 0.85, 0.25, 1)` (`expo.out` balístico) | Impacto `f 4–7` · `t-bass-2` |
| **11. Screenplay Page** | `40 f` / `1333 ms` | **BG:** Estudio. **Mid:** Hoja de guion crema `#EFECE1` en `Space Mono` (`INT. GREEN ROOM - DAY`, acotación y diálogo) + resaltador arena `#C8A96B` (`multiply`). | `f 0–3`: Hoja asciende veloz desde abajo (`y: +1920 → 0`, `rotateZ: -1.5° → 0°`). `f 4–8`: Resaltador barre de izquierda a derecha (`scaleX: 0 → 1`) sobre la frase clave. `f 9–35`: Hold de lectura. `f 36–39`: Hoja cae en `3 f`. | Entrada `expo.out` (`3 f`), marcador `linear` (`5 f`), salida `expo.in` (`3 f`) | Barrido `f 0–7` (`mad = 114.1`, `pk = 0.854`) · `short-whoosh` de papel |
| **12. File Drop Zone** | `36 f` / `1200 ms` | **BG:** Estudio. **FG:** Zona de arrastre verde translúcida (`#1B3B2B`, borde punteado `#C8A96B`) + tarjeta de clip con miniatura viva. | `f 0–4`: Barra crema se despliega verticalmente (`scaleY: 0.05 → 1.0`) formando la *drop zone*. `f 5–17`: Tarjeta de archivo cae dentro (`scale: 1.15 → 1.0`, rebote suave). `f 18–35`: Hold y cierre compacto. | `back.out(1.4)` en aterrizaje del archivo | Apertura `f 0–4` (`mad = 22.9`) · `deep-short-whoosh` + pop |
| **13. Video Backdrop** | `38 f` / `1267 ms` | **BG:** B-roll contextual o visual de apoyo a pantalla completa. **FG:** Sujeto recortado en primer plano con sutil sombra de separación. | `f 0–3`: Reemplazo limpio de la placa de estudio por video contextual corriendo detrás del sujeto. `f 4–32`: Reproducción continua con corte/crossfade limpio de regreso al estudio en `f 33–37`. | Corte limpio + interpolación lineal | Cambio en `f 13–21` (`pk = 0.841`) |
| **14. Optical Rack Focus** | `34 f` / `1133 ms` | **BG:** Estudio con desenfoque de lente progresivo. **FG:** Sujeto recortado completamente nítido. | `f 4–27`: El fondo transita de `0 px` a `28 px` de blur óptico (`f/1.4`) mientras el sujeto empuja suavemente `scale: 1.0 → 1.03`. `f 28–33`: Enfoque retorna a `0 px`. | `cubic-bezier(0.42, 0, 0.58, 1)` (`power2.inOut`) | Rampa `f 4` (`pk = 0.825`) · *whoosh* suave de anillo de enfoque |
| **15. Silent Film Intertitle + Iris** | `32 f` / `1067 ms` | **BG:** Tarjeta verde bosque `#1B3B2B` con grano fino. **Mid:** Marco doble ornamental `#EFECE1` + título serif itálica. **FG:** Máscara circular (*Iris Wipe*). | `f 0–24`: Tarjeta de cine mudo con jitter orgánico de proyector (`±1.2 px @ 12 fps`). `f 25–31`: Apertura circular (*Iris*) desde el centro (`radius: 0 → 1200 px`) revelando el plano siguiente. | `cubic-bezier(0.65, 0, 0.35, 1)` (`power2.inOut`) en apertura de iris | Apertura `f 31` (`mad = 21.5`) · clic de proyector |
| **16. Activity Post Wall** | `33 f` / `1100 ms` | **BG:** Estudio. **Mid:** Grilla editorial tipo calendario/matriz detrás del sujeto con contadores monospace ascendentes. **FG:** Sujeto recortado ocluyendo las filas inferiores. | `f 0–5`: Aparición de la retícula detrás de la silueta. `f 6–28`: Encendido escalonado de celdas de izquierda a derecha mientras el contador acelera hacia el valor objetivo. `f 29–32`: Preparación de corte duro. | Rampa exponencial rápida + stagger secuencial en celdas | Pulso rítmico de datos |
| **17. Press Front (Halftone)** | `43 f` / `1433 ms` | **BG:** Primera plana crema `#EFECE1` (*The Daily Reel*, 3 columnas, filetes dobles `#141414`). **Mid:** Retrato central en vivo con shader *halftone* monocromo grueso. | `f 0–2`: Corte duro de alto impacto (`scale: 1.04 → 1.0` en `2 f`). `f 3–42`: El retrato central permanece vivo y sincronizado dentro del recuadro *halftone* mientras el papel y las columnas quedan nítidos y estáticos. | Corte duro `0 f` + `power2.out` en `2 f` | Corte en `f 0` (`mad = 156.2`, `pk = 0.871`) · `t-bass-2` / impacto de prensa |
| **18. Physical Paper Tear** | `29 f` / `967 ms` | **BG:** Estudio verde bosque `#112419` revelado detrás del papel. **Mid/FG:** Mitad izquierda y mitad derecha de la portada rasgadas con bordes fibrosos blancos y sombra paralela. | `f 0–2`: Grieta fibrosa diagonal o vertical se abre de extremo a extremo. `f 3–12`: Ambas mitades se separan con fuerza opuesta (`±95 → ±580 px`, `rotateZ: ±3.8° → ±6°`), proyectando sombra profunda sobre el fondo verde bosque. `f 13–28`: Asentamiento limpio del plano revelado. | `cubic-bezier(0.22, 1, 0.36, 1)` (`power3.out`, aceleración inicial brusca) | Desgarro `f 4–7` (`mad = 55.8`, `pk = 0.839`) · rasgado nítido de papel |

---

## 2. Recetas Listas para Producción en HyperFrames + HeyGen

Todas las recetas respetan el contrato de HyperFrames: código dentro de `<template>`, timeline pausado en `window.__timelines["<id>"]`, `tl.fromTo` / `tl.set` (cero `transform` CSS en nodos animados), fuentes bundled y determinismo absoluto.

### Receta A — Sándwich Z de Rotoscopia (`Word Stamp` + `Rack Focus` con `media-treatment`)

```bash
# 1. Preparar sujeto con alfa y placa de fondo en sincronía exacta
npx hyperframes remove-background assets/speaker.mp4 \
  -o assets/speaker-cutout.webm --quality best \
  --background-output assets/speaker-bg.webm

# 2. Habilitar Blur óptico animable solo en la placa trasera (Rack Focus)
npx hyperframes media-treatment --file compositions/word-stamp.html \
  --selector "#ws-bg-plate" \
  --grading '{"effects":{"blur":{"enabled":true,"radius":28}}}' \
  --apply --json
```

```html
<!-- compositions/word-stamp.html -->
<template>
  <style>
    #root { position: absolute; inset: 0; overflow: hidden; background: var(--bgForest, #112419); }
    .ws-media { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
    #ws-bg-wrap { position: absolute; inset: 0; z-index: 10; }
    #ws-type-layer {
      position: absolute; inset: 0; z-index: 20;
      display: flex; flex-direction: column; padding: 260px 64px 0;
      pointer-events: none;
    }
    #ws-kicker {
      font-family: 'EB Garamond', serif; font-style: italic; font-size: 74px;
      color: var(--accentGold, #C8A96B); line-height: 1;
    }
    #ws-giant {
      font-family: 'Playfair Display', serif; font-weight: 900; font-size: 260px;
      letter-spacing: -0.04em; line-height: 0.88; color: var(--paperCream, #EFECE1);
    }
    #ws-fg-wrap {
      position: absolute; inset: 0; z-index: 30;
      filter: drop-shadow(0 18px 28px rgba(0, 0, 0, 0.45));
    }
  </style>
  <div id="root" data-composition-id="word-stamp" data-width="1080" data-height="1920">
    <div id="ws-bg-wrap">
      <video id="ws-bg-plate" class="clip ws-media" src="assets/speaker-bg.webm"
        data-start="0" data-duration="3.0" data-media-start="0" muted playsinline
        style="--hf-color-grading-blur: 0"></video>
    </div>
    <div id="ws-type-layer" data-layout-ignore>
      <span id="ws-kicker">editorial</span>
      <span id="ws-giant" data-var-text="stampWord">STAMP</span>
    </div>
    <div id="ws-fg-wrap">
      <video id="ws-fg-cutout" class="clip ws-media" src="assets/speaker-cutout.webm"
        data-start="0" data-duration="3.0" data-media-start="0" data-has-audio="true" playsinline></video>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({ paused: true });
    tl.fromTo("#ws-kicker", { opacity: 0, y: 24, scale: 0.92 }, { opacity: 1, y: 0, scale: 1, duration: 0.28, ease: "power3.out" }, 0.08)
      .fromTo("#ws-giant", { opacity: 0, scale: 1.18, y: 14 }, { opacity: 1, scale: 1, y: 0, duration: 0.34, ease: "expo.out" }, 0.24)
      // Rack Focus suave sobre la placa trasera entre 1.4s y 2.3s
      .to("#ws-bg-plate", { "--hf-color-grading-blur": 0.72, duration: 0.45, ease: "power2.inOut" }, 1.40)
      .fromTo("#ws-fg-wrap", { scale: 1 }, { scale: 1.03, duration: 0.45, ease: "power2.inOut" }, 1.40)
      .to("#ws-bg-plate", { "--hf-color-grading-blur": 0, duration: 0.30, ease: "power2.inOut" }, 2.30)
      .to("#ws-fg-wrap", { scale: 1, duration: 0.30, ease: "power2.inOut" }, 2.30);
    window.__timelines = window.__timelines || {};
    window.__timelines["word-stamp"] = tl;
  </script>
</template>
```

### Receta B — 3D Layer Explode (Colapso Isométrico de 5 Planos)

```html
<!-- compositions/layer-explode.html -->
<template>
  <style>
    #root {
      position: absolute; inset: 0; overflow: hidden;
      background: #08120D; perspective: 1400px;
    }
    #le-stack { position: absolute; inset: 0; transform-style: preserve-3d; }
    .le-plane {
      position: absolute; inset: 90px 70px;
      border: 2px solid rgba(239, 236, 225, 0.58);
      border-radius: 12px; backface-visibility: hidden;
    }
    .le-label {
      position: absolute; top: -40px; left: 4px;
      font-family: 'Space Mono', monospace; font-size: 24px; font-weight: 700;
      letter-spacing: 0.14em; color: #EFECE1;
    }
  </style>
  <div id="root" data-composition-id="layer-explode" data-width="1080" data-height="1920">
    <div id="le-stack" data-layout-ignore>
      <div id="le-p1" class="le-plane" style="background:#112419;"><span class="le-label">ROOM</span></div>
      <div id="le-p2" class="le-plane" style="background:rgba(27,59,43,0.35);"><span class="le-label">TYPE</span></div>
      <div id="le-p3" class="le-plane" style="background:rgba(17,36,25,0.25);"><span class="le-label">SUBJECT</span></div>
      <div id="le-p4" class="le-plane" style="background:rgba(200,169,107,0.12);"><span class="le-label">GRAPHIC</span></div>
      <div id="le-p5" class="le-plane" style="background:transparent;"><span class="le-label">SOUND</span></div>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({ paused: true });
    const zs = [-240, -120, 0, 120, 240];
    tl.set("#le-stack", { rotateY: -28, scale: 0.72 });
    zs.forEach((z, idx) => tl.set(`#le-p${idx + 1}`, { z }, 0));
    tl.to("#le-stack", { rotateY: 0, scale: 1, duration: 0.38, ease: "power4.out" }, 0.55);
    zs.forEach((_, idx) => {
      tl.to(`#le-p${idx + 1}`, { z: 0, borderColor: "rgba(239,236,225,0)", duration: 0.38, ease: "power4.out" }, 0.55);
    });
    tl.to(".le-label", { opacity: 0, duration: 0.14, ease: "power2.out" }, 0.88);
    window.__timelines = window.__timelines || {};
    window.__timelines["layer-explode"] = tl;
  </script>
</template>
```

### Receta C — Screenplay Page + Barrido de Resaltador (`multiply`)

```html
<!-- compositions/screenplay-page.html -->
<template>
  <style>
    #root { position: absolute; inset: 0; overflow: hidden; background: #112419; }
    #sp-sheet {
      position: absolute; inset: 0; background: #EFECE1; color: #141414;
      padding: 260px 104px; font-family: 'Space Mono', monospace;
    }
    #sp-slug { font-size: 32px; font-weight: 700; letter-spacing: 0.08em; margin-bottom: 64px; }
    #sp-char { font-size: 30px; font-weight: 700; text-align: center; margin-bottom: 24px; letter-spacing: 0.12em; }
    #sp-dialog { font-size: 34px; line-height: 1.6; max-width: 760px; margin: 0 auto; }
    .sp-mark-wrap { position: relative; display: inline-block; padding: 0 8px; }
    #sp-hl {
      position: absolute; inset: 4px 0; background: #E2C98A;
      mix-blend-mode: multiply; transform-origin: left center; z-index: 0;
    }
    .sp-mark-text { position: relative; z-index: 1; font-weight: 700; }
    #sp-cut { font-size: 28px; font-weight: 700; text-align: right; margin-top: 96px; letter-spacing: 0.1em; }
  </style>
  <div id="root" data-composition-id="screenplay-page" data-width="1080" data-height="1920">
    <div id="sp-sheet">
      <div id="sp-slug">INT. EDITORIAL STUDIO — DAY</div>
      <div id="sp-char">NARRATOR (TO CAMERA)</div>
      <p id="sp-dialog">
        Every cut feels tactile when the words land like ink on
        <span class="sp-mark-wrap">
          <span id="sp-hl" data-layout-ignore></span>
          <span class="sp-mark-text">a printed script page.</span>
        </span>
      </p>
      <div id="sp-cut">CUT TO:</div>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({ paused: true });
    tl.fromTo("#sp-sheet", { y: 1920, rotation: -1.5 }, { y: 0, rotation: 0, duration: 0.14, ease: "expo.out" }, 0)
      .fromTo("#sp-hl", { scaleX: 0 }, { scaleX: 1, duration: 0.20, ease: "none" }, 0.22)
      .to("#sp-sheet", { y: 1920, rotation: 1.2, duration: 0.14, ease: "expo.in" }, 1.18);
    window.__timelines = window.__timelines || {};
    window.__timelines["screenplay-page"] = tl;
  </script>
</template>
```

### Receta D — Portada Halftone (`Press Front`) + Rasgado Diagonal SVG (`Paper Tear`)

1. Para video real en el recuadro central del periódico, aplica `npx hyperframes media-treatment --selector "#np-portrait" --grading '{"effects":{"halftone":{"enabled":true,"scale":0.42,"contrast":1.35}}}' --apply`.
2. Para gráficos vectoriales autónomos o demos sin video, usa un patrón `<pattern>` de puntos SVG en `clip-path` diagonal complementario, tal como se implementa completo y ejecutable en [../examples/hyperframes-example/compositions/demo.html](../examples/hyperframes-example/compositions/demo.html).

### Receta E — Code Body Silhouette con Shader Procedural ASCII

```bash
# Aplicar el shader Procedural ASCII nativo sobre el sujeto recortado y animar intensidad
npx hyperframes media-treatment --file compositions/code-body.html \
  --selector "#cb-subject" \
  --grading '{"effects":{"ascii":{"enabled":true,"scale":0.48,"colorMode":"source"}}}' \
  --apply --json
```

En el timeline GSAP de `compositions/code-body.html`:

```javascript
// Transición escalonada a código ASCII y regreso limpio a imagen real
tl.fromTo("#cb-subject", { "--hf-color-grading-ascii": 0 }, { "--hf-color-grading-ascii": 1, duration: 0.16, ease: "steps(3)" }, 0.12)
  .to("#cb-subject", { "--hf-color-grading-ascii": 0, duration: 0.14, ease: "steps(3)" }, 1.10);
```

---

## 3. Grafo de Nodos Completo — DaVinci Resolve Fusion (`.setting` Macro)

### Arquitectura de Composición Principal

```text
MediaIn_Speaker (1080x1920 @ 30fps)
 ├──► MagicMask1 (Mode: Better, Subject Matte) ──────────────────────────┐
 ├──► CleanPlate / MediaIn_CleanRoom                                     │
 │      ├──► Transform_DollyBG (Size: 1.0 → 1.38)                        │
 │      ├──► LensBlur_RackFocus (BlurSize: 0 → 28)                       │
 │      └──► Displace_Shockwave ◄── Ellipse1 (Border: 0.08, SoftGlow)    │
 │              │                                                        │
 │              ▼                                                        │
 │         Merge_Behind ◄── TextPlus_WordStamp (Playfair Display #EFECE1)│
 │              │                                                        │
 │              ▼                                                        │
 │         Merge_Subject ◄── Transform_DollyFG (Size: 1.0 → 0.96) ◄──────┘
 │              │
 │              ▼
 │         Merge_NewspaperTear ◄── GroupOperator (EditorialPressTear)
 │              │
 │              ▼
 └────────► MediaOut1
```

### Plantilla de Macro `.setting` para `Paper Tear` con `GroupOperator` + `KeyStretcher`

Guarda como `Editorial_PaperTear_Reveal.setting` en `Templates/Edit/Transitions` o `Templates/Edit/Titles` (o instálalo vía `davinci-resolve-mcp`):

```lua
{
  Tools = ordered() {
    Editorial_PaperTear_Reveal = GroupOperator {
      CtrlWZoom = false,
      Inputs = ordered() {
        MainInput1 = InstanceInput { SourceOp = "NewspaperIn", Source = "Input" },
        TearAngle = InstanceInput { SourceOp = "Transform_Left", Source = "Angle", Name = "Tear Tilt", Default = -4.5 },
        SplitDistance = InstanceInput { SourceOp = "Transform_Left", Source = "Center", Name = "Left Split Offset" },
        ShadowStrength = InstanceInput { SourceOp = "DropShadow_L", Source = "ShadowStrength", Default = 0.72 },
      },
      Outputs = {
        MainOutput1 = InstanceOutput { SourceOp = "KeyStretcher1", Source = "Output" },
      },
      Tools = ordered() {
        NewspaperIn = PipeRouter {},
        TearMask_Left = Polygon {
          Inputs = {
            Polyline = Input {
              Value = Polyline {
                Closed = true,
                Points = {
                  { Linear = true, X = -0.5, Y = 0.5 },
                  { Linear = true, X = 0.08, Y = 0.5 },
                  { Linear = true, X = 0.04, Y = 0.25 },
                  { Linear = true, X = 0.01, Y = 0.0 },
                  { Linear = true, X = -0.04, Y = -0.25 },
                  { Linear = true, X = -0.10, Y = -0.5 },
                  { Linear = true, X = -0.5, Y = -0.5 },
                }
              }
            }
          }
        },
        TearMask_Right = Polygon {
          Inputs = {
            Invert = Input { Value = 1 },
            Polyline = Input { Expression = "TearMask_Left.Polyline" }
          }
        },
        Matte_Left = MatteControl {
          Inputs = {
            Background = Input { SourceOp = "NewspaperIn", Source = "Output" },
            GarbageMatte = Input { SourceOp = "TearMask_Right", Source = "Mask" },
          }
        },
        Matte_Right = MatteControl {
          Inputs = {
            Background = Input { SourceOp = "NewspaperIn", Source = "Output" },
            GarbageMatte = Input { SourceOp = "TearMask_Left", Source = "Mask" },
          }
        },
        DropShadow_L = ofx.com.blackmagicdesign.resolvefx.DropShadow {
          Inputs = {
            Source = Input { SourceOp = "Matte_Left", Source = "Output" },
            ShadowStrength = Input { Value = 0.72 },
            DropDistance = Input { Value = 0.035 },
            Blur = Input { Value = 0.45 },
          }
        },
        DropShadow_R = ofx.com.blackmagicdesign.resolvefx.DropShadow {
          Inputs = {
            Source = Input { SourceOp = "Matte_Right", Source = "Output" },
            ShadowStrength = Input { Value = 0.72 },
            DropDistance = Input { Value = 0.035 },
            Blur = Input { Value = 0.45 },
          }
        },
        Transform_Left = Transform {
          Inputs = {
            Input = Input { SourceOp = "DropShadow_L", Source = "Output" },
            Center = Input { SourceOp = "LeftSplitPath", Source = "Value" },
            Angle = Input { Value = -4.5 },
          }
        },
        Transform_Right = Transform {
          Inputs = {
            Input = Input { SourceOp = "DropShadow_R", Source = "Output" },
            Center = Input { SourceOp = "RightSplitPath", Source = "Value" },
            Angle = Input { Value = 4.5 },
          }
        },
        Merge_Halves = Merge {
          Inputs = {
            Background = Input { SourceOp = "Transform_Left", Source = "Output" },
            Foreground = Input { SourceOp = "Transform_Right", Source = "Output" },
          }
        },
        KeyStretcher1 = KeyStretcher {
          Inputs = {
            Source = Input { SourceOp = "Merge_Halves", Source = "Output" },
            SourceStart = Input { Value = 0 },
            SourceEnd = Input { Value = 45 },
            StretchStart = Input { Value = 8 },
            StretchEnd = Input { Value = 28 },
          }
        }
      }
    }
  }
}
```

**Ajuste de curvas en el panel `Spline` de Fusion:**
- Selecciona todos los keyframes de entrada/colapso (`Layer Explode`, `Word Stamp`, `Screenplay Page`, `Paper Tear`), presiona `F` (*Smooth*) y tira del manejador izquierdo hasta ~`85%` de influencia en la llegada para reproducir la curva `power4.out` / `expo.out`.

---

## 4. Hoja de Keyframes, Track Mattes y Expresiones — Adobe After Effects

### Jerarquía de Comp (`1080 × 1920 @ 30 fps`)
1. `01_FX_Front_Editorial`: Cursor de selección, abanico `Storyboard Deck`, portada `Press Front` dividida en dos precomps (`Left` / `Right` con `Roughen Edges`).
2. `02_FG_Subject_Roto`: Clip duplicado con **Roto Brush 3.0** (`Refine Edge`, `Feather: 2 px`, `Shift Edge: -10%`, `Reduce Chatter: 40%`).
3. `03_Mid_Behind_Subject`: `Word Stamp` (`Playfair Display`), mitad trasera de `Orbit Ring`, `Shockwave` (`Displacement Map`), `Code Body` (usando `02_FG_Subject_Roto` como *Alpha Track Matte*), `Post Wall`.
4. `04_BG_Studio_CleanPlate`: Estudio original y placa reconstruida con *Content-Aware Fill* para `Dolly Zoom`, `Rack Focus` y `Blow Away`.

### Expresiones Deterministas de Producción

#### 1. Inercia / Rebote Táctil (`Storyboard Fan Deck` y `File Drop`)
```javascript
// Aplicar en Position, Scale o Rotation
const amp = 0.06;
const freq = 3.2;
const decay = 6.5;
let n = 0;
if (numKeys > 0) {
  n = nearestKey(time).index;
  if (key(n).time > time) n--;
}
if (n === 0) {
  value;
} else {
  const t = time - key(n).time;
  const v = velocityAtTime(key(n).time - thisComp.frameDuration / 10);
  value + (v * amp * Math.sin(freq * t * 2 * Math.PI)) / Math.exp(decay * t);
}
```

#### 2. Jitter Orgánico Determinista de Cine Mudo (`Silent Film Intertitle`)
```javascript
// Aplicar en Position de la tarjeta verde ornamental
posterizeTime(12);
seedRandom(index, false);
value + [random(-1.2, 1.2), random(-1.5, 1.5)];
```

#### 3. Timecode Editorial en Vivo (`Cream Film Intertitle`)
```javascript
// Aplicar en Source Text (Space Mono)
timeToTimecode(time + 6.866, 30, false);
```

#### 4. Contador Ascendente (`Post Wall` / Estadísticas Editoriales)
```javascript
// Aplicar en Source Text
const startT = 0.2;
const endT = 1.05;
const p = Math.min(1, Math.max(0, (time - startT) / (endT - startT)));
const eased = 1 - Math.pow(1 - p, 3);
Math.round(eased * 1711).toLocaleString("en-US") + " POSTS";
```

#### 5. Configuración de `Paper Tear` con `Roughen Edges`
- Duplica la precomp `Press_Front` en `Press_Left` y `Press_Right`.
- Dibuja una máscara diagonal dentada en `Press_Left` (modo `Add`) y cópiala en `Press_Right` en modo `Subtract`.
- Aplica **Roughen Edges** en ambas capas: `Edge Type: Cut`, `Border: 14`, `Edge Sharpness: 3.5`, `Fractal Influence: 0.9`, `Scale: 65`.
- Añade un **Drop Shadow** (`Opacity: 68%`, `Distance: 28`, `Softness: 42`) y activa **Motion Blur** (`Shutter Angle: 180°`) al animar `Position X/Y` y `Rotation` (`±4° → ±6°` en `8–10 frames`).
