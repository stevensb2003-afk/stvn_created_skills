# Desglose Forense y Recetas de Producción — `motion-gra-corporate-event-rotoscope`

> Documentación técnica de ingeniería inversa enfocada exclusivamente en el **video editado final vertical (`1080×1920`, `9:16`, `30.0 fps`, `33.33 ms/frame`)** con arquitectura sándwich de rotoscopia, paneles azules corporativos (`#0A36D6`), olas SVG y transiciones ópticas *light leak*.

---

## 1. Tabla Forense Completa Frame por Frame (`F:0000` → `F:0466` @ 30 fps)

| Beat Final | Frames (In → Out) | Tiempo (ms) | Duración (f / ms) | Arquitectura de Capas (BG / Mid Roto / Sujeto / FG / FX) | Propiedades Animadas y Valores Medidos | Curva / Easing | Sincronización Vocal y SFX |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **01 · Intro & Grade Teal** | `F0000 → F0015` | `0 → 500` | `16f` / `533 ms` | **BG (`z:10`)**: Pared corporativa con grade teal frío (`#2E474E` → `#1D3238`) + viñeta azul sutil inferior.<br>**Sujeto (`z:30`)**: Plano medio (`scale: 1.08×`, piel cálida protegida). | Encuadre estable inicial; contraste `+25%`, temperatura fría en sombras de fondo para separar el vestuario claro del presentador. | Hold estable (`linear`) | Apertura vocal limpia (*"Hello everyone!"*) + cama musical pop corporativa |
| **02 · Lower-Third Editorial Azul Real** | `F0016 → F0083` | `533 → 2767` | `68f` / `2267 ms` | **FG Grad (`z:38`)**: Degradado azul real inferior (`#0A36D6` → `transparent`, altura `44%`).<br>**FG Tipo (`z:42`)**: Nombre en serif condensada (`#FFFFFF → #FFF799`), cargo y organización en sans blanca + línea amarilla `#F7E642` con punto terminal (`r=12px`). | Degradado `opacity: 0 → 0.94` (`16f`); nombre `y: +64px → 0`, `opacity: 0 → 1` (`18f`); punto terminal `scale: 0 → 1` (`8f`); línea amarilla `scaleX: 0 → 1` (`10f`, `transformOrigin: 0% 50%`). | `cubic-bezier(0.16, 1, 0.3, 1)` (`expo.out`); punto `back.out(1.8)` | *Soft Whoosh* (`250 ms`) sobre énfasis del nombre (*"It's **Kimi**..."*) |
| **03 · Bandera Ondeante detrás del Sujeto** | `F0084 → F0125` | `2800 → 4167` | `42f` / `1400 ms` | **BG (`z:10`)**: Pared oscurecida (`#1F343B`).<br>**Mid Roto (`z:15`)**: Bandera ondeante con borde inferior difuminado.<br>**Sujeto (`z:30`)**: Cutout alfa recortando limpio frente a la bandera.<br>**FG (`z:42`)**: Lower-third bloqueado delante del torso. | Bandera entra en `12f` (`F0084–F0096`): `opacity: 0 → 0.85`, `y: -36px → 0`, desplazamiento continuo de onda sinusoidal suave hasta `F0125`. | `cubic-bezier(0.22, 1, 0.36, 1)` (`power3.out`) | Mención de país/institución (*"...University & College **Malaysia**"*) |
| **04 · Salida Rápida Lower-Third + Bandera** | `F0126 → F0145` | `4200 → 4833` | `20f` / `667 ms` | **Mid (`z:15`)**: Bandera ascendiendo/disolviendo.<br>**FG (`z:38–42`)**: Lower-third y degradado saliendo hacia abajo. | **Anticipación (`F0127–F0128`)**: inicio de descenso. **Pico de velocidad (`F0129–F0130`)**: bloque `y: 0 → +260px` en `9f` (`F0127–F0136`), bandera `y: 0 → -120px`, `opacity: 0.85 → 0`. | `cubic-bezier(0.7, 0, 0.84, 0)` (`expo.in`) | *Tight Down-Whoosh* (`200 ms`) cerrando frase de presentación |
| **05 · Motivo Destino + Disco detrás del Sujeto** | `F0146 → F0204` | `4867 → 6800` | `59f` / `1967 ms` | **BG (`z:10`)**: Pared con tinte verde profundo (`#0B5D4A`).<br>**Mid Roto (`z:15`)**: Disco carmesí (`#B91C32`) centrado tras torso/cabeza.<br>**FG (`z:42`)**: Texto superior + pin rojo de mapa + caja blanca con borde punteado. | Titular `scale: 0.92 → 1.0`, `opacity: 0 → 1` (`14f`); pin y caja punteada con pop-in (`9f`); disco carmesí detrás del sujeto `scale: 0.2 → 1.0` (`14f`). | `cubic-bezier(0.34, 1.56, 0.64, 1)` (`back.out(1.6)`) | *Pop / Pin Click* al mencionar ciudad o país destino |
| **06 · Wipe Diagonal Azul `#0A36D6` + Zoom Punch-In** | `F0205 → F0241` | `6833 → 8033` | `37f` / `1233 ms` | **Mid Roto (`z:15–18`)**: Panel diagonal azul eléctrico (`#0A36D6 → #0546F0`, `-14°`, borde blanco `10 px`, textura ondas `14%`) + titular en amarillo `#F7E642` italic bold.<br>**Sujeto (`z:30`)**: Zoom punch-in (`1.08× → 1.45×`) con cabeza cruzando el borde blanco diagonal. | Sujeto `scale: 1.08 → 1.45`, `y: 0 → +72px` (`10f`); panel diagonal `y: -1150px → 0` (`8f`, pico en `F0207–F0208`); titular entra `+2f` después (`y: +56px → 0`, `scale: 0.94 → 1`). | Panel `power4.out`; sujeto `power3.out`; titular `expo.out` | *Swoosh + Low Punch* en *"to **join** the event"* |
| **07 · Panel Diagonal Inferior + Pills de Fecha** | `F0242 → F0287` | `8067 → 9567` | `46f` / `1533 ms` | **Mid (`z:15`)**: Panel superior azul mantenido.<br>**FG (`z:40–44`)**: Panel diagonal inferior (`#1068D6`, `-11°`, borde superior amarillo `#F7E642` de `10 px`) + píldoras blancas `4th`, `5th` + mes en blanco italic `DEC`. | Panel inferior `y: +820px → 0` (`9f`); pills `4th` (`F0257`) y `5th` (`F0273` o stagger `2–4f`) con `scale: 0 → 1.08 → 1.0`; mes desliza desde derecha `x: +42px → 0`. | Panel `power4.out`; pills `back.out(1.7)` | Doble *UI Pop* (`+2 semitonos` en el segundo) en *"on **4th** and **5th** December"* |
| **08 · Whip-Split Lateral + Marca Aliada** | `F0288 → F0315` | `9600 → 10500` | `28f` / `933 ms` | **BG (`z:10`)**: Gradiente radial azul corporativo (`#021536 → #0B5ED7`) + marca de agua sutil.<br>**Sujeto (`z:30`)**: Desplazado a izquierda (`x: -18%`).<br>**Mid/FG (`z:20–42`)**: Logotipo institucional blanco a la derecha. | **Pico (`F0289`)**: paneles diagonales colapsan en direcciones opuestas (`5f`, `expo.in`); sujeto realiza paneo horizontal (`x: 0 → -18%`, `7f`); logo escala `0.8 → 1.0` (`6f`). | `cubic-bezier(0.83, 0, 0.17, 1)` (`expo.inOut`) | *Intense Whip-Whoosh* al presentar marca organizadora |
| **09 · Shockwave + Light Leak Violeta (`Screen`) + Reset** | `F0316 → F0369` | `10533 → 12300` | `54f` / `1800 ms` | **BG (`z:10`)**: Retorno a pared de estudio.<br>**Sujeto (`z:30`)**: Reset a plano medio (`scale: 1.05×`, `x: 0`).<br>**FX (`z:60–62`)**: Anillo de energía `#7C3AED → #38BDF8` + light leak violeta/magenta/blanco (`mix-blend-mode: screen`). | Anillo expande `scale: 0.22 → 1.80` (`3f`); light leak sube a `opacity: 0.96` (`luma ≈ 220` en `F0318–F0319`). **En pico (`F0319`)**: corte oculto restaura escala y limpia logo. Decaimiento en `6–9f` (`expo.out`). | Ataque `power2.out`; decaimiento `expo.out` (campana asimétrica) | *Luminous Riser + Flash Swell* (`350 ms`) separando bloque informativo del CTA |
| **10 · Doble Ola SVG en Sándwich + Número de Stand** | `F0370 → F0394` | `12333 → 13133` | `25f` / `833 ms` | **Mid (`z:18`)**: Ola SVG superior azul `#0A36D6 → #1A5FF5` con trazo blanco `11 px` detrás de cabeza.<br>**Sujeto (`z:30`)**: Plano medio entre ambas olas.<br>**FG (`z:40–45`)**: Ola SVG inferior (`opacity: 0.94`) delante de cintura + badge `STALL` + numeral gigante `33`. | Ola superior `y: -440 → 0` (`10f`); ola inferior `y: +560 → 0` (`10f`, stagger `+2–3f`); bloque `STALL 33` entra con `y: +90 → 0`, `scale: 0.84 → 1.0` (`10f`). | Olas `power3.out`; badge `back.out(1.45)` | *Liquid Slide / Bubble Whoosh* en *"at **stall number 33**"* |
| **11 · Flash Óptico + Fondo Marino `#0D1B4C` + Arco + Sticker 3D** | `F0395 → F0466` | `13167 → 15533` | `72f` / `2400 ms` | **BG (`z:5`)**: Azul marino nocturno (`#03091A → #0D1B4C → #16409E`) con anillos concéntricos.<br>**Mid (`z:20–24`)**: Arco SVG `<textPath>` `DON'T FORGET TO VISIT` + sticker circular blanco `33` con doblez azul y chincheta roja 3D.<br>**Sujeto (`z:30`)**: Close-up (`1.24–1.60×`).<br>**FX (`z:63`)**: Flash óptico bokeh en `screen`. | Flash sube `3–4f` (`luma ≈ 222`). **En pico (`F0399`)**: swap oculto a fondo marino + close-up. Arco entra `rotation: -8° → 0°`, `scale: 0.88 → 1` (`11f`); sticker `scale: 0 → 1`, `rotation: -18° → +7°` (`11f`, stagger `+4f`) + flotación `sine.inOut` (`Δy: -8px`). | Flash `expo.out`; arco `power3.out`; sticker `back.out(1.7)` | *Optical Swell + Punch* en *"don't forget to visit"* + *Pin Snap* final en *"33!"* |

---

## 2. Recetas Multi-Escena Listas para HyperFrames (Video Real + Rotoscopia)

### 2.1 `index.html` Maestro con Video Real Rotoscopeado Sincronizado
Esta plantilla conecta una toma real del presentador (`bg_plate.webm` + `presenter_cutout.webm`) con las subcomposiciones modulares de gráficos delante y detrás del sujeto:

```html
<!DOCTYPE html>
<html
  lang="es"
  data-composition-variables='[
    {"id":"brandBlue","type":"color","label":"Azul Corporativo","default":"#0A36D6"},
    {"id":"brandNavy","type":"color","label":"Azul Marino Cierre","default":"#0D1B4C"},
    {"id":"brandAccent","type":"color","label":"Amarillo Acento","default":"#F7E642"},
    {"id":"presenterName","type":"string","label":"Nombre Presentador","default":"Ms. Kimi"},
    {"id":"presenterRole","type":"string","label":"Cargo","default":"Official Representative"},
    {"id":"eventTitle","type":"string","label":"Titular Evento","default":"JOIN THE GLOBAL SUMMIT"},
    {"id":"stallNumber","type":"string","label":"Número de Stand","default":"33"}
  ]'
>
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * { box-sizing: border-box; margin: 0; padding: 0; }
      html, body, #root { width: 1080px; height: 1920px; overflow: hidden; background: #0d1b4c; }
      #root { position: relative; }
      .full-frame { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
      .scene-host { position: absolute; inset: 0; width: 1080px; height: 1920px; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="15.5" data-width="1080" data-height="1920">
      <!-- Z=1: Placa de fondo real con media-treatment teal aplicado vía CLI -->
      <video
        id="bg-plate"
        class="clip full-frame"
        src="assets/bg_plate.webm"
        muted
        playsinline
        data-start="0"
        data-duration="15.5"
        data-media-start="0"
        data-track-index="1"
        style="z-index: 1"
      ></video>

      <!-- Z=15: Gráficos DETRÁS del sujeto (bandera, panel diagonal azul, ola superior, arco y sticker) -->
      <div
        id="roto-mid-bg"
        class="clip scene-host"
        data-composition-id="roto-mid-bg"
        data-composition-src="compositions/roto-mid-bg.html"
        data-start="0"
        data-duration="15.5"
        data-track-index="2"
        data-track-kind="graphics"
        data-width="1080"
        data-height="1920"
        style="z-index: 15"
      ></div>

      <!-- Z=30: Sujeto rotoscopeado con canal alfa + audio principal sincronizado -->
      <div id="subject-rig" class="scene-host" style="z-index: 30">
        <video
          id="presenter-cutout"
          class="clip full-frame"
          src="assets/presenter_cutout.webm"
          playsinline
          data-has-audio="true"
          data-start="0"
          data-duration="15.5"
          data-media-start="0"
          data-track-index="3"
        ></video>
      </div>

      <!-- Z=40: Gráficos DELANTE del sujeto (lower-third, pills fecha, ola frontal, light leaks) -->
      <div
        id="front-mograph"
        class="clip scene-host"
        data-composition-id="front-mograph"
        data-composition-src="compositions/front-mograph.html"
        data-start="0"
        data-duration="15.5"
        data-track-index="4"
        data-track-kind="graphics"
        data-width="1080"
        data-height="1920"
        style="z-index: 40"
      ></div>

      <!-- Audio BGM corporativo con ducking bajo voz -->
      <audio
        id="bgm-corporate"
        class="clip"
        src="assets/bgm_corporate.mp3"
        data-timeline-role="music"
        data-start="0"
        data-duration="15.5"
        data-volume="0.22"
        data-fade-in="0.4"
        data-fade-out="0.8"
        data-track-index="5"
      ></audio>
    </div>

    <script>
      // Animación sincronizada del rig de cámara del sujeto (zoom punch-ins ocultos en flashes)
      gsap.set("#subject-rig", { transformOrigin: "50% 35%", scale: 1.08, x: 0, y: 0 });
      const mainTl = gsap.timeline({ paused: true });
      mainTl
        .to("#subject-rig", { scale: 1.45, y: 72, duration: 10 / 30, ease: "power3.out" }, 205 / 30)
        .to("#subject-rig", { x: -190, duration: 7 / 30, ease: "expo.inOut" }, 288 / 30)
        .set("#subject-rig", { scale: 1.05, x: 0, y: 0 }, 319 / 30) // Corte oculto en pico light leak violeta
        .set("#subject-rig", { scale: 1.56, y: 210 }, 399 / 30);    // Corte oculto en pico flash bokeh cierre
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = mainTl;
    </script>
  </body>
</html>
```

### 2.2 Patrón de Subcomposición `<template>` para Panel Diagonal + Olas + Arco + Sticker
Reglas clave verificadas con `hyperframes check --no-craft --json`:
- Inicializar toda geometría rotada o escalada con `gsap.set(...)` **antes** de crear `gsap.timeline({ paused: true })`.
- No asignar nunca `transform` en el bloque `<style>` sobre nodos controlados por GSAP.
- Mantener la etiqueta `<svg>` del arco tipográfico y el sticker circular con `data-layout-ignore` para permitir el encuadre creativo tras la silueta sin falsos positivos de colisión.

```html
<!-- Fragmento modular de composiciones de arco SVG + sticker 3D (compositions/closing-badge.html) -->
<template>
  <style>
    #root { position: absolute; inset: 0; overflow: hidden; }
    #cb-navy { position: absolute; inset: 0; background: radial-gradient(ellipse 92% 62% at 50% 42%, #16409e 0%, var(--brandNavy, #0d1b4c) 52%, #03091a 100%); opacity: 0; }
    #cb-arc { position: absolute; inset: 0; opacity: 0; }
    #cb-sticker { position: absolute; left: 345px; top: 475px; width: 390px; height: 390px; opacity: 0; }
  </style>
  <div id="root" data-composition-id="closing-badge" data-width="1080" data-height="1920">
    <div id="cb-navy" data-layout-ignore></div>
    <div id="cb-arc" data-layout-ignore>
      <svg viewBox="0 0 1080 1920" width="1080" height="1920" fill="none">
        <defs><path id="cb-arc-path" d="M 110,760 A 430,430 0 0,1 970,760" /></defs>
        <text font-family="Montserrat, sans-serif" font-weight="900" font-size="56" letter-spacing="8" fill="#E0F2FE">
          <textPath href="#cb-arc-path" startOffset="50%" text-anchor="middle">DON'T FORGET TO VISIT</textPath>
        </text>
      </svg>
    </div>
    <div id="cb-sticker" data-layout-ignore>
      <svg viewBox="0 0 420 420" width="420" height="420" fill="none">
        <circle cx="210" cy="212" r="164" fill="#FFFFFF" />
        <path d="M 62,282 C 110,300 152,320 198,374 C 142,354 94,322 62,282 Z" fill="#0A36D6" />
        <text id="cb-num" x="220" y="266" text-anchor="middle" font-family="Playfair Display, serif" font-weight="900" font-size="168" fill="#0A36D6">33</text>
        <ellipse cx="236" cy="40" rx="26" ry="22" fill="#DC2626" />
      </svg>
    </div>
  </div>
  <script>
    gsap.set("#cb-arc", { transformOrigin: "50% 42%", scale: 0.88, rotation: -8, opacity: 0 });
    gsap.set("#cb-sticker", { transformOrigin: "50% 50%", scale: 0, rotation: -18, opacity: 0 });
    const tl = gsap.timeline({ paused: true });
    tl.set("#cb-navy", { opacity: 1 }, 0.0)
      .fromTo("#cb-arc", { scale: 0.88, rotation: -8, opacity: 0 }, { scale: 1, rotation: 0, opacity: 1, duration: 0.38, ease: "power3.out" }, 0.04)
      .fromTo("#cb-sticker", { scale: 0, rotation: -18, y: -36, opacity: 0 }, { scale: 1, rotation: 7, y: 0, opacity: 1, duration: 0.38, ease: "back.out(1.7)" }, 0.18)
      .to("#cb-sticker", { y: -8, rotation: 9, duration: 0.65, ease: "sine.inOut" }, 0.6);
    window.__timelines = window.__timelines || {};
    window.__timelines["closing-badge"] = tl;
  </script>
</template>
```

> Ver la implementación ejecutable completa de los 4 beats en [../examples/hyperframes-example/compositions/demo.html](../examples/hyperframes-example/compositions/demo.html).

---

## 3. Receta Completa para DaVinci Resolve Fusion (`GroupOperator` + `KeyStretcher`)

### 3.1 Topología del Grafo de Nodos (`1080×1920`, `30 fps`)

```text
[MediaIn_Raw] ─┬─► [ColorCorrector_TealGrade] ─► [Blur_BGDepth] ─► [Merge_MidBG] ─► [Merge_Subject] ─► [Merge_FrontMoGraph] ─► [Merge_LightLeakFX] ─► [KeyStretcher_1] ─► [MediaOut1]
               │                                                        ▲                  ▲                    ▲                       ▲
               └─► [MagicMask_Person] ─► [MatteControl_Edge] ─► [Transform_CamZoom] ───────┘                    │                       │
                                                                        │                                       │                       │
                                                   [Background_DiagBlue #0A36D6 + Polygon -14°]    [TextPlus_LowerThird + Pills]  [Ellipse_Ring + SoftGlow (Screen)]
                                                   [MediaIn_Flag + Displace_Wave]                  [Background_WaveBot + Text_33]
                                                   [Background_WaveTop + TextPlus_ArcPath]         [Sticker_33 + DVE_Peel + Pin]
```

### 3.2 Ajustes Exactos por Nodo
1. **`ColorCorrector_TealGrade`**: *Shadows Gain* `R: 0.76, G: 0.94, B: 1.02`, *Contrast* `1.22`, *Lift* `-0.04`, *Saturation* `0.88`.
2. **`MagicMask_Person` + `MatteControl_Edge`**: Calidad `Better`, `Matte Blur: 1.4`, `Contract/Expand: -0.002`, `Post Multiply Image: Enabled` (evita halo claro en bordes contra `#0A36D6` y `#0D1B4C`).
3. **`Transform_CamZoom`**: `Pivot: (0.5, 0.65)` (anclado a la altura de ojos/hombros); `Size` animado en `Spline`: `1.08` (`F0000`) → `1.45` (`F0205–F0215`, *Ease Out Tension 75%*) → `1.05` (`F0319`, corte en *Step In* sobre pico de flare) → `1.56` (`F0399`, *Step In* sobre pico de flash).
4. **`Merge_LightLeakFX`**: `ApplyMode: "Screen"`, conectado a un `Background` violeta (`#7C3AED`) + `Ellipse` suave (`Soft Edge: 0.25`) pasando por `SoftGlow` (`Threshold: 0.15`, `Gain: 2.6`, `Glow Size: 28`). Anima `Blend`: `0.0` (`F0315`) → `1.0` (`F0319`) → `0.0` (`F0327`).
5. **`Spline` y `Motion Blur`**: En todos los `Transform` de paneles diagonales, lower-thirds y olas, habilita `Motion Blur = true`, `Quality = 6`, `Shutter Angle = 180`.

### 3.3 Esqueleto `.setting` Reutilizable (`Templates/Edit/Titles/CorporateEventRotoscope.setting`)
```lua
{
  Tools = ordered() {
    CorporateEventRotoscope = GroupOperator {
      CtrlWZoom = false,
      Inputs = ordered() {
        MainInput1 = InstanceInput { SourceOp = "Merge_MidBG", Source = "Background" },
        BrandBlueR = InstanceInput { SourceOp = "BG_DiagBlue", Source = "TopLeftRed", Name = "Azul Corporativo", ControlGroup = 1, Default = 0.039 },
        BrandBlueG = InstanceInput { SourceOp = "BG_DiagBlue", Source = "TopLeftGreen", ControlGroup = 1, Default = 0.212 },
        BrandBlueB = InstanceInput { SourceOp = "BG_DiagBlue", Source = "TopLeftBlue", ControlGroup = 1, Default = 0.839 },
        PresenterName = InstanceInput { SourceOp = "Text_LowerThird", Source = "StyledText", Name = "Nombre Presentador" },
        EventHeadline = InstanceInput { SourceOp = "Text_Headline", Source = "StyledText", Name = "Titular Evento" },
        StallBadge = InstanceInput { SourceOp = "Text_StallNum", Source = "StyledText", Name = "Número de Stand" },
      },
      Outputs = { MainOutput1 = InstanceOutput { SourceOp = "KeyStretcher1", Source = "Output" } },
      Tools = ordered() {
        BG_DiagBlue = Background {
          Inputs = {
            Width = Input { Value = 1080 }, Height = Input { Value = 1920 },
            TopLeftRed = Input { Value = 0.039 }, TopLeftGreen = Input { Value = 0.212 }, TopLeftBlue = Input { Value = 0.839 },
          }
        },
        Text_LowerThird = TextPlus {
          Inputs = {
            StyledText = Input { Value = "Ms. Kimi" },
            Font = Input { Value = "Playfair Display" }, Style = Input { Value = "Black" },
            Size = Input { Value = 0.125 },
            Red1 = Input { Value = 1.0 }, Green1 = Input { Value = 0.969 }, Blue1 = Input { Value = 0.6 },
          }
        },
        Text_Headline = TextPlus {
          Inputs = {
            StyledText = Input { Value = "JOIN THE GLOBAL SUMMIT" },
            Font = Input { Value = "Montserrat" }, Style = Input { Value = "Black Italic" },
            Size = Input { Value = 0.068 },
            Red1 = Input { Value = 0.969 }, Green1 = Input { Value = 0.902 }, Blue1 = Input { Value = 0.259 },
          }
        },
        Text_StallNum = TextPlus {
          Inputs = {
            StyledText = Input { Value = "33" },
            Font = Input { Value = "Archivo Black" }, Size = Input { Value = 0.21 },
          }
        },
        Merge_MidBG = Merge { Inputs = { Foreground = Input { SourceOp = "BG_DiagBlue", Source = "Output" } } },
        KeyStretcher1 = KeyStretcher {
          Inputs = {
            SourceTime = Input { Value = 150 },
            StretchStart = Input { Value = 35 },
            StretchEnd = Input { Value = 115 },
            Input = Input { SourceOp = "Merge_MidBG", Source = "Output" },
          }
        },
      },
    }
  }
}
```

---

## 4. Receta Completa para Adobe After Effects (`1080×1920`, `30 fps`)

### 4.1 Jerarquía de Capas en la Composición Maestra (`Corporate_Event_Final_9x16`)
1. `L01 [FX_LightLeaks_Screen]`: Capa de ajuste/footage óptico de *Violet Energy Ring* (`F0316–F0325`) y *Optical Swell* (`F0395–F0402`), `Mode: Screen`, `Motion Blur: ON`.
2. `L02 [FG_Waves_Stall33]`: `Shape Layer` con onda inferior (`#0A36D6`, `Opacity: 94%`, trazo blanco `11 px`) + texto `STALL` / `33` (`Archivo Black`, `Drop Shadow` `Opacity 65%`, `Distance 14`, `Softness 32`).
3. `L03 [FG_DatePills_Panel]`: Panel diagonal inferior (`Solid #1060F0`, rotación `-11°`, borde superior `#F7E642`) + `Shape Layers` para pills `4th` / `5th` + texto `DEC`.
4. `L04 [FG_LowerThird_Kimi]`: `Solid` con `Ramp` (`#0A36D6` → transparente) + texto `Playfair Display` con `Alpha Track Matte` rectangular + `Shape Layer` línea amarilla con `Trim Paths` (`End: 0% → 100%` en `10f`).
5. `L05 [Subject_Roto_Core]`: Toma del presentador con **Roto Brush 3.0** (`Feather: 4 px`, `Shift Edge: -8%`, `Decontaminate Edge Colors: ON`), emparentada a `Null_CamZoom`.
6. `L06 [Mid_Sticker33_Pushpin]`: Precomp circular blanca `390×390` con `CC Page Turn` estático en la esquina inferior izquierda (reverso azul `#0A36D6`) + pin rojo 3D posicionada detrás de la coronilla del sujeto (`L05`).
7. `L07 [Mid_CurvedText_Arc]`: Texto `DON'T FORGET TO VISIT` enlazado a máscara semicircular mediante `Text > Path Options > Path = Mask 1`, animando `First Margin` y `Scale` (`F0402–F0425`).
8. `L08 [Mid_WaveTop_And_DiagPanel]`: Panel diagonal `#0A36D6` (`Rotation: -14°`, `Stroke #FFFFFF 10 px`), ola superior azul y clip de bandera con efecto `Wave Warp` (`Wave Height: 18`, `Wave Width: 240`, `Direction: 75°`).
9. `L09 [BG_Studio_Graded_And_Navy]`: Toma original con `Lumetri Color` (*Shadow Tint* `#1F343B`, *Contrast* `+25`, *Highlights* `-15`) + `Camera Lens Blur` (`4 px`) + `Solid` marino `#0D1B4C` activado mediante keyframe `Hold` exactamente en `F0399`.

### 4.2 Curvas del Graph Editor y Expresiones Listas para Pegar

- **Speed Graph (entradas rápidas editoriales `F0016`, `F0205`, `F0370`)**: Selecciona ambos keyframes → `F9` → Keyframe Velocity: `Outgoing Influence = 85%`, `Incoming Influence = 15%`.
- **Speed Graph (salidas whip `F0127`, `F0288`)**: Invertir a `Outgoing Influence = 15%`, `Incoming Influence = 85%`.

**Expresión 1 — Rebote Elástico Amortiguado para Pills `4th / 5th`, Badge `33` y Sticker Circular (`Scale`)**:
```javascript
amp = 0.065;
freq = 3.2;
decay = 6.5;
n = 0;
if (numKeys > 0) {
  n = nearestKey(time).index;
  if (key(n).time > time) n--;
}
if (n == 0) {
  t = 0;
} else {
  t = time - key(n).time;
}
if (n > 0 && t < 1) {
  v = velocityAtTime(key(n).time - thisComp.frameDuration / 10);
  value + (v * amp * Math.sin(freq * t * 2 * Math.PI)) / Math.exp(decay * t);
} else {
  value;
}
```

**Expresión 2 — Micro-Flotación Orgánica para Sticker `33` y Chincheta Roja (`Position` tras el asentamiento)**:
```javascript
settleTime = 14.5; // segundos donde asienta el sticker
if (time > settleTime) {
  t = time - settleTime;
  [value[0], value[1] + Math.sin(t * 2.4) * 8];
} else {
  value;
}
```
