# Desglose Forense y Recetas Multi-Stack — `motion-gra-viral-talking-head-fx-pack`

Referencia técnica exhaustiva enfocada **exclusivamente en los efectos visuales del video final editado** (`1080×1920`, `30 fps`, `33.333 ms/frame`) para producción en **HyperFrames + HeyGen**, **DaVinci Resolve Fusion** y **Adobe After Effects**.

---

## 1. Tabla Forense Limpia por Efecto Final (`30 fps`)

| # | Efecto Final | Ventana Típica (f / ms) | Capas (BG / Mid / FG / FX) | Propiedades Animadas y Valores Medidos | Curva / Easing Exacto | Trigger SFX Exacto |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | **2.5D Icon Orbit** | `48f / 1600 ms` | **BG**: Talking head fullscreen.<br>**Mid**: 2 elipses discontinuas (`±18°`) + iconos traseros.<br>**FG**: Sujeto rotoscopiado + iconos frontales (`CC`, `Aa`, `Play`, `Tijeras`, `Onda`, `Spark`). | Órbita elíptica paramétrica (`rx: 430px, ry: 150px`, velocidad angular `120°/s`). Escala dinámica ligada a `sin(θ)`: `0.72` atrás (`z-index: 10`, `blur: 1px`, `opacity: 0.85`) → `1.12` frente (`z-index: 30`, `blur: 0`, `opacity: 1`). | Entrada iconos `back.out(1.5)` (`5f`); ángulo `linear` (`none`). | *Air whoosh* ligero en `f00` + zumbido orbital sutil. |
| 2 | **Chat / Prompt Takeover** | `61f / 2033 ms` | **BG**: `#090C15` + halo radial `#10204A`.<br>**Mid**: Tarjeta UI `#F8F7F4` (`radius: 24px`).<br>**FG**: Talking head contraído a PiP `31%` en esquina inferior derecha. | **In (`f00–f08`)**: clip contrae `100% → 31%` (`x: 640, y: 540, radius: 0→24px`), modal `scale: 0.92→1.00`, `opacity: 0→1`.<br>**Mid (`f12–f48`)**: respuesta + 3 checks progresivos (`stagger: 6f`).<br>**Out (`f49–f56`)**: modal sale (`opacity: 1→0`), clip vuelve `31% → 100%`. | `cubic-bezier(0.16, 1, 0.3, 1)` (`expo.out`) en ida y retorno. | *Swipe whoosh* en contracción + *bubble chime* + tecleo suave. |
| 3 | **Polaroid Frame Escape** | `51f / 1700 ms` | **BG**: Negro `#050507`.<br>**Mid**: Marco blanco polaroid (`border: 14px #FFF`, margen inferior ancho, `rotate: -3.2°`) con torso del sujeto adentro.<br>**FG**: Cabeza y hombros rotoscopiado sobresaliendo del marco. | **In (`f00–f06`)**: marco `scale: 1.00 → 0.84`, `rotate: 0° → -3.2°`.<br>**Hold (`f06–f45`)**: deriva vertical `±6px` mientras la silueta superior rompe el borde blanco.<br>**Out (`f46–f50`)**: expansión brusca `0.84 → 1.00`, `rotate: -3.2° → 0°`. | Entrada `power3.out`; salida `expo.in` (`4f`). | *Card snap* en `f02` + *bass impact* en estallido final `f48`. |
| 4 | **Snap Zoom** | `68f / 2267 ms` | **BG**: Talking head (`transform-origin: 50% 42%`).<br>**FX**: Radial / Zoom Motion Blur en picos. | **Golpe 1 (`f04–f09`)**: `scale: 1.00 → 1.38 → 1.35` (blur radial máximo en `f04–f05`).<br>**Golpe 2 (`f35–f40`)**: `scale: 1.35 → 1.58 → 1.55` (blur radial máximo en `f35–f36`).<br>**Reset (`f67`)**: corte a `1.00`. | `power4.in` (`2f` impulso) + `power2.out` (`3f` micro-overshoot `-0.03`). | *Whip punch whoosh* en `f04` y segundo *camera snap* en `f35`. |
| 5 | **Checklist Pop** | `55f / 1833 ms` | **BG**: Talking head.<br>**FG**: 3 píldoras blancas `#FFFFFF` (`radius: 999px`) con círculo `#E55B3C` y check blanco apiladas en lateral derecho. | Cascada desde derecha (`stagger: 5f / 167 ms`): `x: +120px → -8px → 0px`, `scale: 0.75 → 1.05 → 1.00`, `opacity: 0 → 1`. Salida rápida (`f50–f54`): `x: 0 → +80px`, `opacity: 1 → 0`. | `cubic-bezier(0.34, 1.56, 0.64, 1)` (`back.out(1.7)`). | 3 *UI pops* ascendentes sincronizados con cada ítem (`+0, +5f, +10f`). |
| 6 | **Headline Storm** | `59f / 1967 ms` | **BG**: Talking head.<br>**Mid**: 3 cintas *breaking news* detrás del hablante.<br>**FG**: Sujeto roto + 3 cintas diagonales al frente. | 6 bandas `#F9F9F9` con etiqueta `#E55B3C` (`BREAKING`, `JUST IN`, `UPDATE`) con rotaciones fijas (`-8°`, `+5°`, `-3°`, `+7°`). Entran alternadas desde izq/der (`stagger: 3f`) y derivan a `800–1400 px/s`. | `cubic-bezier(0.19, 1, 0.22, 1)` (`expo.out`) + deriva lineal constante. | *Paper / news ticker whooshes* rápidos en cascada. |
| 7 | **Zoom Portal** | `72f / 2400 ms` | **BG**: Talking head.<br>**Mid**: Portal circular con borde `#E55B3C` luminoso en cuadrante superior izquierdo.<br>**FG/FX**: Clon/siguiente plano saliendo del portal + Directional Zoom Blur. | Portal abre `scale: 0 → 1.0` (`f00–f10`). Luego el plano interno viaja desde esquina superior izquierda hacia el centro escalando `0.28 → 1.00` (`f55–f65`) con fuerte blur direccional e impacto fullscreen en `f65`. | `power3.inOut` en apertura; `expo.in` en aceleración de impacto (`f60–f65`). | *Short riser* + *portal whoosh* con caída grave en `f65`. |
| 8 | **Growth Curve Behind** | `62f / 2067 ms` | **BG**: Grilla técnica `#090C15` con líneas `#1B2438` y `■ SAMPLE DATA`.<br>**Mid**: Curva SVG `#E55B3C` + gradiente vertical bajo la curva.<br>**FG**: Sujeto roto al frente + pill `1× → 10× GROWTH`. | `strokeDashoffset` recorre el path ascendente (`x: 15%→90%`, `y: 78%→22%`) en `18f` (`600 ms`) con punto blanco brillante en la punta. Contador interpola `1× → 10×` mientras la píldora entra con rebote. | `cubic-bezier(0.4, 0, 0.2, 1)` con pendiente exponencial en último tercio; pill `back.out(1.6)`. | *Rising synth shimmer* + *pop chime* al marcar `10×`. |
| 9 | **Studio Reveal** | `63f / 2100 ms` | **BG**: Estudio oscuro `#141215` con reflejo en suelo.<br>**Mid**: 2 softboxes laterales inclinados (`±12°`) con bloom `#FFF8EC` + badge rojo `ON AIR`.<br>**FG**: Sujeto roto con rim-light lateral. | Corte seco en `f00`. Los dos paneles LED encienden (`opacity: 0→1`, `glow: 0→35px`, `scale: 0.95→1.02`) en `9f` (`300 ms`), mientras `ON AIR` entra con pop elástico arriba. | Corte seco `f00`; `power3.out` (`f00–f09`). | *Switch click + electrical hum burst* en `f00`. |
| 10 | **B-Roll Window Overlay** | `75f / 2500 ms` | **BG**: Talking head oscurecido (`brightness: 0.45`).<br>**Mid**: Ventana flotante oscura `#0E1117` con visor B-roll + pistas `V2` (`#E55B3C`) sobre `V1` (`#2563EB`).<br>**FX**: Motion blur vertical en entrada/salida. | **In (`f00–f05`)**: desliza verticalmente con motion blur fuerte.<br>**Hold (`f06–f69`)**: cabezal blanco recorre la pista sincronizado al clip interno.<br>**Out (`f70–f74`)**: desliza fuera de cuadro. | `expo.out` entrada (`5f`); `power3.in` salida (`4f`). | Doble *mechanical whoosh* vertical (entrada `f00` y salida `f70`). |
| 11 | **Paper Cutout Stop-Motion** | `56f / 1867 ms` | **BG**: Rojo bermellón plano `#E03E1A`.<br>**Mid**: Estrella negra, círculo azul `#2563EB`, puntos azul/crema y tiras oblicuas con drop-shadow.<br>**FG**: Sujeto roto con borde sticker blanco dentado de `14px`. | Corte seco en `f00`. Todo el plano oscila en rotación (`±3.5°`) y traslación (`±8px`) estrictamente cuantizado a **`8–10 fps`** (`steps(10)` / `posterizeTime(10)`). | Escalonado puro (`steps(N)`). | *Dry paper rip / crinkle* exacto en `f00`. |
| 12 | **Dolly Zoom (Vértigo)** | `57f / 1900 ms` | **BG**: Clean plate del fondo separado.<br>**FG**: Sujeto rotoscopiado centrado. | Contra-zoom opuesto y continuo durante los `57f`: capa **BG** escala `1.00 → 1.48` mientras capa **FG** (sujeto) escala inversamente `1.08 → 0.88`, comprimiendo dramáticamente la perspectiva espacial. | `cubic-bezier(0.37, 0, 0.63, 1)` (`sine.inOut`). | *Sub-bass pitch bend / tension riser* durante todo el plano. |
| 13 | **Magazine Cover Roto** | `64f / 2133 ms` | **BG**: Papel editorial crema `#EDE8DF`.<br>**Mid**: Masthead gigante `#E55B3C`, titulares laterales, regla superior.<br>**FG**: Sujeto roto ocluyendo el centro del masthead (*Z-sandwich*) + código de barras + sello circular `-12°`. | **Flash (`f00–f01`)**: destello blanco de cámara (`luma ≈ 222`).<br>**Settle (`f02–f11`)**: titulares, barcode y sello asientan (`expo.out` / `back.out(1.5)`).<br>**Hold (`f12–f63`)**: micro-push `1.00 → 1.015`. | Flash lineal `2f` → `expo.out` en layout. | *DSLR camera shutter + flash pop* clavado en `f00`. |
| 14 | **Liquid Glass Sweep** | `40f / 1333 ms` | **BG**: Talking head.<br>**FG/FX**: Cápsula *glassmorphism* con `backdrop-filter: blur(14px)`, borde luminoso especular y mapa de desplazamiento refractivo. | El elemento de vidrio líquido barre diagonalmente sobre el encuadre (`f02–f30`), refractando el fondo y proyectando un destello especular curvo blanco sobre el sujeto. | `cubic-bezier(0.25, 1, 0.5, 1)` (flujo viscoso suave). | *Shimmer / glass sweep* agudo en `f02`. |
| 15 | **Zoom Through Cut** | `76f / 2533 ms` | **BG**: Toma A → Toma B.<br>**FX**: Whip-zoom + flash blanco + Radial Blur. | Aceleración agresiva `scale: 1.0 → 3.2` (`f18–f23`), pico de corte con flash blanco en `f24` (`luma ≈ 222`), y desaceleración entrando a Toma B (`scale: 1.8 → 1.0` en `f25–f36`). | `expo.in` hasta el corte (`f24`) + `expo.out` en salida. | *High-speed whip swoosh* con golpe en `f24`. |
| 16 | **Chroma Skyline Swap** | `57f / 1900 ms` | **BG 1 (`f00–f31`)**: Chroma verde `#1CA848`.<br>**BG 2 (`f32–f56`)**: Degradado `#1426A8 → #C94B38` + skyline negro con ventanas `#E55B3C`.<br>**FG**: Sujeto roto. | El fondo verde aparece en `f00`; en `f32–f35` un barrido (*wipe*) de `4f` descubre el cielo nocturno y skyline detrás del sujeto. Ventanas centellean deterministamente. | Wipe `power2.out` en `4f` (`133 ms`). | *Digital key-blip* en `f00` y *chime sweep* en `f32`. |
| 17 | **Frame Break (Shatter)** | `43f / 1433 ms` | **BG**: Toma limpia nueva debajo.<br>**Mid/FX**: Congelado del plano anterior fracturado en ~25 polígonos con grietas blancas `#FFFFFF` explotando en 3D. | En `f12–f15` se trazan grietas blancas radiales; entre `f16–f40` los fragmentos rotan (`rotateX/Y/Z: ±45°–180°`) y caen hacia cámara revelando la toma limpia debajo. | Impulso radial inicial + gravedad (`cubic-bezier(0.11, 0, 0.5, 0)`). | *Crisp glass shatter* en `f12`. |
| 18 | **Digital Viewfinder Zoom** | `60f / 2000 ms` | **BG**: Talking head con zoom por saltos.<br>**FG**: Visor de cámara (`REC`, pill `1.0×→2.6×`, timecode, retículas en 4 esquinas, regla inferior). | Tres saltos digitales rítmicos: `1.0×` → `1.6×` (`f10`) → `2.6×` (`f23`) → corte de retorno (`f47`). | `power2.out` en rampas cortas de `4f`. | *AF beep* en cada salto + *REC click* inicial. |
| 19 | **Phone Mockup PiP** | `31f / 1033 ms` | **BG**: `#050814` + halo azul `#2563EB`.<br>**Mid**: Chasis móvil negro con borde metálico `#2C2F36` y *Dynamic Island*.<br>**FG**: Clip encogido (`scale: 0.44`) dentro del teléfono. | En `f00–f06` el video contrae limpiamente a `scale: 0.44` dentro del chasis que entra de `scale: 0.88 → 1.00`, asentando nítido en `f11`. | `cubic-bezier(0.22, 1, 0.36, 1)` (`power3.out`). | *UI lock snap* en `f03`. |
| 20 | **Word-by-Word Pop Captions** | `3f / 100 ms` por palabra | **FG Top (`z-index: 50`)**: Texto sans geométrico ExtraBold `#FFFFFF`, trazo exterior negro `14px`, centrado en `y ≈ 84%`. | 1 palabra por golpe vocal entrando con `scale: 0.84 → 1.06 → 1.00` en `3 frames`. | `back.out(1.8)`. | Anclado directamente al onset de cada palabra en la pista de voz. |

---

## 2. Recetas Multi-Escena Listas para HyperFrames (`<template>` + GSAP `fromTo`)

> [!IMPORTANT]
> Cumple siempre las reglas del contrato HyperFrames:
> 1. Todo dentro de `<template>...</template>` y raíz `#root { position: absolute; inset: 0; overflow: hidden; }`.
> 2. **Cero CSS `transform`** sobre elementos animados con GSAP (usa `tl.fromTo(...)` / `tl.set(...)`).
> 3. Usa fuentes bundled (`Inter`, `Montserrat`, `Outfit`, `Oswald`, `Playfair Display`, `EB Garamond`, `Space Mono`, `JetBrains Mono`, `Archivo Black`).
> 4. Usa `<video muted playsinline>` para el recorte alfa (`subject-cutout.webm`) y `<video data-has-audio="true" playsinline>` solo en la pista principal con voz.

### Receta A — Z-Sandwich con Video Real Rotoscopiado (`index.html` de producción)

```html
<!DOCTYPE html>
<html
  lang="es"
  data-composition-variables='[
    {"id":"brandAccent","type":"color","label":"Color acento","default":"#E55B3C"},
    {"id":"paperBg","type":"color","label":"Fondo Paper Cutout","default":"#E03E1A"},
    {"id":"editorialBg","type":"color","label":"Papel Revista","default":"#EDE8DF"},
    {"id":"growthBadge","type":"string","label":"Badge Crecimiento","default":"10× GROWTH"},
    {"id":"masthead","type":"string","label":"Cabecera Revista","default":"CREATOR"}
  ]'
>
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * { box-sizing: border-box; margin: 0; padding: 0; }
      body, #root { width: 1080px; height: 1920px; overflow: hidden; background: #090C15; position: relative; }
      .media-full { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="8" data-width="1080" data-height="1920">
      <!-- Capa 1: Fondo / Clean Plate (para Dolly Zoom y planos base) -->
      <video id="bg-footage" class="clip media-full" src="assets/clean-plate.webm"
        data-start="0" data-duration="8" data-track-index="1" muted playsinline style="z-index: 1"></video>

      <!-- Capa 2: Gráficos traseros (Curva Growth, Masthead Revista, Formas Paper Cutout) -->
      <div id="bg-fx" class="clip" data-composition-id="bg-fx" data-composition-src="compositions/bg-fx.html"
        data-start="0" data-duration="8" data-track-index="2" data-track-kind="graphics"
        data-width="1080" data-height="1920" style="z-index: 10"></div>

      <!-- Capa 3: Hablante rotoscopiado con canal alfa (Z-Sandwich) -->
      <video id="fg-subject" class="clip media-full" src="assets/subject-cutout.webm"
        data-start="0" data-duration="8" data-track-index="3" data-has-audio="true" playsinline style="z-index: 20"></video>

      <!-- Capa 4: Overlays frontales (Iconos frontales Orbit, Pill 10x, Barcode, Sello Revista) -->
      <div id="fg-fx" class="clip" data-composition-id="fg-fx" data-composition-src="compositions/fg-fx.html"
        data-start="0" data-duration="8" data-track-index="4" data-track-kind="graphics"
        data-width="1080" data-height="1920" style="z-index: 30"></div>

      <!-- Capa 5: Subtítulos palabra por palabra -->
      <div id="captions" class="clip" data-composition-id="captions" data-composition-src="compositions/captions.html"
        data-start="0" data-duration="8" data-track-index="5" data-track-kind="captions"
        data-width="1080" data-height="1920" style="z-index: 50"></div>
    </div>
    <script>
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = gsap.timeline({ paused: true });
    </script>
  </body>
</html>
```

### Receta B — Paper Cutout Stop-Motion Cuantizado (`8–10 fps`) + Contorno Sticker Blanco

```html
<template>
  <style>
    #root { position: absolute; inset: 0; overflow: hidden; }
    #pc-bg { position: absolute; inset: 0; background: var(--paperBg, #E03E1A); }
    .pc-shape { position: absolute; filter: drop-shadow(8px 10px 0 rgba(0, 0, 0, 0.28)); }
    /* Contorno sticker blanco sobre el wrapper del sujeto rotoscopiado */
    .sticker-outline {
      filter:
        drop-shadow(7px 0 0 #FFFFFF) drop-shadow(-7px 0 0 #FFFFFF)
        drop-shadow(0 7px 0 #FFFFFF) drop-shadow(0 -7px 0 #FFFFFF)
        drop-shadow(5px 5px 0 #FFFFFF) drop-shadow(-5px -5px 0 #FFFFFF)
        drop-shadow(5px -5px 0 #FFFFFF) drop-shadow(-5px 5px 0 #FFFFFF)
        drop-shadow(0 16px 24px rgba(0, 0, 0, 0.32));
    }
  </style>
  <div id="root" data-composition-id="paper-cutout" data-width="1080" data-height="1920">
    <div id="pc-bg" data-layout-ignore></div>
    <svg id="pc-star" class="pc-shape" data-layout-ignore width="210" height="210" viewBox="0 0 210 210" style="left: 72px; top: 380px;">
      <polygon points="105,12 132,76 200,82 148,128 164,196 105,160 46,196 62,128 10,82 78,76" fill="#0B0D12" />
    </svg>
    <div id="pc-circle" class="pc-shape" data-layout-ignore style="right: 54px; top: 320px; width: 320px; height: 320px; border-radius: 50%; background: #2563EB;"></div>
  </div>
  <script>
    const tl = gsap.timeline({ paused: true });
    // Cuantización determinista a 8-10 fps (12 pasos en 1.3s ≈ 9.2 fps)
    tl.fromTo("#pc-star",
      { rotation: -12, scale: 0.85, y: 12 },
      { rotation: 10, scale: 1.04, y: -10, duration: 0.65, ease: "steps(6)" }, 0
    ).to("#pc-star",
      { rotation: -8, scale: 0.96, y: 6, duration: 0.65, ease: "steps(6)" }, 0.65
    );
    tl.fromTo("#pc-circle",
      { x: 18, y: -14, scale: 0.92 },
      { x: -12, y: 10, scale: 1.04, duration: 0.65, ease: "steps(6)" }, 0
    ).to("#pc-circle",
      { x: 10, y: -6, scale: 0.98, duration: 0.65, ease: "steps(6)" }, 0.65
    );
    window.__timelines = window.__timelines || {};
    window.__timelines["paper-cutout"] = tl;
  </script>
</template>
```

### Receta C — Snap Zoom + Dolly Zoom Determinista (Timeline de Cámara)

```javascript
// Snap Zoom: Doble golpe rítmico con radial blur de 2 frames (sin CSS transform inicial)
tl.fromTo("#cam-wrap", { scale: 1.0 }, { scale: 1.38, duration: 0.067, ease: "power4.in" }, 0.133)
  .to("#cam-wrap", { scale: 1.35, duration: 0.10, ease: "power2.out" }, 0.20)
  .to("#cam-wrap", { scale: 1.58, duration: 0.067, ease: "power4.in" }, 1.167)
  .to("#cam-wrap", { scale: 1.55, duration: 0.10, ease: "power2.out" }, 1.233);

// Dolly Zoom (Efecto Vértigo): BG crece mientras sujeto rotoscopiado encoge en sentido opuesto
tl.fromTo("#bg-clean-plate", { scale: 1.00 }, { scale: 1.48, duration: 1.90, ease: "sine.inOut" }, 2.00);
tl.fromTo("#fg-roto-subject", { scale: 1.08 }, { scale: 0.88, duration: 1.90, ease: "sine.inOut" }, 2.00);
```

---

## 3. Grafo de Nodos DaVinci Resolve Fusion (`GroupOperator` + `KeyStretcher`)

### Arquitectura Maestra de Nodos

```text
MediaIn1 (1080×1920 @ 30fps)
 ├──► [Rama BG] Transform_BG (Dolly / Snap) ─► DirectionalBlur (Type: Zoom, Length: 0→0.14→0)
 │                                              └──► Merge_Mid (Growth Curve / Magazine Masthead / Paper BG)
 └──► [Rama FG Cutout] MagicMask (Quality: Better)
       ├──► ErodeDilate (Amount: +0.015) ─► MatteControl ─► Background_White (#FFFFFF) ─► Merge_StickerOutline
       └──► Transform_FG (Dolly Inverso 1.08→0.88) ─► Merge_Master (Over Merge_Mid)
                                                        └──► Merge_FrontOverlays (Orbit Front / Pill 10x / Seal)
                                                              └──► KeyStretcher (SourceStart:0, SourceEnd:60, StretchStart:12, StretchEnd:48)
                                                                    └──► MediaOut1
```

### Parámetros Exactos por Macro `.setting`
1. **Macro `PaperCutout_StopMotion.setting` (`GroupOperator`)**:
   - `InstanceInput`: `BackdropColor` (`#E03E1A`), `OutlineThickness` (`0.015`), `PosterizeFPS` (`10`), `JitterAmplitude` (`0.008`).
   - `StopMotion` / `TimeSpeed` con expresión en `SourceTime`: `floor(time / (30 / PosterizeFPS)) * (30 / PosterizeFPS)`.
   - `KeyStretcher` al final para permitir estirar el clip en la página Edit sin deformar la entrada de `6f`.
2. **Macro `Orbit_25D_Icons.setting` (`GroupOperator`)**:
   - 6 nodos `ImagePlane3D` distribuidos a `60°` en radio `0.85` en `Merge3D_Orbit` con `Rotation.Y` animado `0° → 360°`.
   - `ImagePlane3D_Subject` centrado en `(0, 0, 0)` con el sujeto rotoscopiado.
   - `Camera3D` + `Renderer3D` (`Enable Depth of Field = true`, `Focal Plane = 2.0`) para desenfoque automático en los iconos traseros.
3. **Macro `MagazineCover_ZSandwich.setting`**:
   - `Background_Flash` (`#FFFFFF`, `Blend`: `1.0` en `f00`, `0.5` en `f01`, `0.0` en `f02`).
   - `Background_Cream` (`#EDE8DF`) → `TextPlus_Masthead` (`#E55B3C`, `Size: 0.24`, expuesto como `InstanceInput`) → `Merge_Subject` (`FG = MagicMask`) → `Merge_SealAndBarcode` → `KeyStretcher`.

---

## 4. Hoja de Keyframes y Expresiones en Adobe After Effects

### Stack de Capas (`1080×1920`, `30 fps`)
1. **`CAPTIONS_WordPop`** — Texto ExtraBold `#FFFFFF`, Stroke exterior `#000000` (`14px`), `y = 1610px`.
2. **`UI_Front_Overlays`** — Píldoras *Checklist Pop*, pill `10× GROWTH`, sello revista, código de barras, visor `REC`, iconos frontales *Orbit*.
3. **`SUBJECT_Cutout`** — Duplicado con **Roto Brush 3.0** (`Feather: 3px`, `Shift Edge: -5%`, `Decontaminate Edge Colors: On`). Activo en *Orbit*, *Polaroid Escape*, *Headline Storm*, *Growth Curve*, *Paper Cutout*, *Dolly Zoom*, *Magazine Cover* y *Skyline Swap*.
4. **`BG_Mid_Graphics`** — Grilla `#090C15` + curva `Trim Paths`, masthead de revista, formas geométricas *Paper Cutout*, marco Polaroid, cielo + skyline.
5. **`FX_Adjustment`** — `CC Radial Fast Blur`, `Posterize Time (10)`, `Deep Glow` / `Glow`, `Shatter` (sobre `Freeze Frame` para *Frame Break*).
6. **`FOOTAGE_Base`** — Emparentado a `Null_MasterCam` para *Snap Zoom* y *Zoom Through Cut*.

### Curvas de Speed Graph
- **Entradas UI elásticas (`Checklist Pop`, `Pill 10×`, `Phone Mockup`)**: `F9` + `Incoming Influence: 85%`, `Outgoing Influence: 15%`.
- **Snap Zoom (`f04–f09`)**: 2 frames con `Outgoing Velocity` máxima (`~1200%/s`) + `Incoming Influence: 90%`; `CC Radial Fast Blur` (`Amount: 0 → 45 → 0` en 3 frames).
- **Zoom Through Cut**: Curva en tienda de campaña (`Incoming 92%` hacia el corte con flash blanco 1f, `Outgoing 92%` saliendo a la nueva toma).

### Expresiones Listas para Copiar

#### 1. Overshoot Elástico (`Scale` en `Checklist Pop`, `10× GROWTH` y `Captions`)
```javascript
amp = 0.08; freq = 3.2; decay = 6.5;
n = 0;
if (numKeys > 0) {
  n = nearestKey(time).index;
  if (key(n).time > time) n--;
}
if (n == 0) {
  value;
} else {
  t = time - key(n).time;
  v = velocityAtTime(key(n).time - thisComp.frameDuration / 10);
  value + v * amp * Math.sin(freq * t * 2 * Math.PI) / Math.exp(decay * t);
}
```

#### 2. Wiggle Cuantizado Stop-Motion (`Position` / `Rotation` en `Paper Cutout`)
```javascript
posterizeTime(10);
wiggle(4, 12);
```

#### 3. Dolly Zoom Matemático Inverso (`Scale` en `BG_CleanPlate`)
```javascript
fgScale = thisComp.layer("SUBJECT_Cutout").transform.scale[0];
s = linear(fgScale, 108, 88, 100, 148);
[s, s];
```

#### 4. Órbita 2.5D Paramétrica (`Position` y `Scale` para cada icono en `Orbit`)
```javascript
// Aplicar en Position (ajustar phaseOffset = 0, 60, 120, 180, 240, 300 por icono)
phaseOffset = 0;
angle = degreesToRadians(time * 120 + phaseOffset);
rx = 430; ry = 150; tilt = degreesToRadians(-18);
lx = Math.cos(angle) * rx;
ly = Math.sin(angle) * ry;
x = 540 + lx * Math.cos(tilt) - ly * Math.sin(tilt);
y = 920 + lx * Math.sin(tilt) + ly * Math.cos(tilt);
[x, y];

// Aplicar en Scale del mismo icono para profundidad 2.5D (0.72 atrás, 1.12 frente)
phaseOffset = 0;
depth = Math.sin(degreesToRadians(time * 120 + phaseOffset)); // -1 atrás .. +1 frente
s = linear(depth, -1, 1, 72, 112);
[s, s];
```
