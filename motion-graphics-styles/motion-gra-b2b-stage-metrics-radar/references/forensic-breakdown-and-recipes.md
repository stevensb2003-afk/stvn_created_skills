# Desglose Forense y Recetas Multi-Stack — `motion-gra-b2b-stage-metrics-radar`

Referencia técnica exhaustiva del estilo **Talking-Head B2B Dark-Ámbar: Escenario 2.5D, Tarjeta SaaS de Ingresos y Radar de Leads** (`1080×1920`, `30 fps`, `33.33 ms/frame`). Todo el contenido corresponde exclusivamente a los efectos y transiciones del **video final editado**.

---

## 1. Tabla Forense Frame por Frame (`F0000 → F0367` @ `30 fps`)

| # | Escena / Beat Final | Frames (`In → Out`) | Tiempo (`ms`) | Duración (`f` / `ms`) | Capas (`BG` / `Mid` / `FG` / `FX`) | Propiedades Animadas y Valores Exactos | Curva / Easing |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Hook Talking Head Limpio** | `F0000 → F0003` | `0 → 100` | `4 f / 133 ms` | **BG**: Estudio cálido con backlight ámbar `#F59E0B`. **FG**: Orador con micrófono dinámico y gesticulación abierta. | Apertura directa sin overlays para anclar mirada y tono vocal (`mad = 4.5–6.6`). | Natural / lineal |
| **2** | **Subtítulos Cinéticos Mixtos + Burbuja de Avatares** | `F0004 → F0036` | `133 → 1200` | `33 f / 1100 ms` | **BG**: Talking head. **FG**: `Marketing` (bold gradiente `#FBBF24 → #D97706`), `funnel guides people` (`#FFFFFF`), píldora blanca `#FFFFFF` + 2 puntos guía + 3 avatares. **FX**: Drop shadow `rgba(0,0,0,0.65)`. | `F0004–F0008`: `Marketing` `opacity 0→1`, `scale 0.92→1.0` (pico `F0006`). `F0006–F0025`: entrada palabra a palabra (`funnel`, `guides`, `people`); burbuja + 3 avatares hacen pop `scale 0→1.08→1.0`. `F0026–F0036`: hold limpio. | Texto: `cubic-bezier(0.22, 1, 0.36, 1)`; Burbuja: `back.out(1.7)` |
| **3** | **Wipe Radial Oscuro Ascendente** | `F0037 → F0044` | `1233 → 1467` | `8 f / 267 ms` | **BG**: Talking head saliente. **Mid**: Domo circular `#090807` con corona cálida suave `#4A2506`. **FG**: Revela `BRAND` y arranque del pilar. | `F0037` (`hist_diff = 0.5285`): domo entra por `Y = 100%`. `F0038`: cubre `65%` vertical (pico velocidad). `F0039–F0041`: cruza borde superior (`Y = 100% → -15%`). `F0040`: nace `BRAND` `#D97706`; `F0041`: asoma el pilar vertical. | `cubic-bezier(0.65, 0, 0.35, 1)` (`power3.inOut`) |
| **4** | **Escenario 2.5D `BRAND AWARENESS` + Ascenso Pilar** | `F0045 → F0074` | `1500 → 2467` | `30 f / 1000 ms` | **BG**: `#090807` + viñeta radial `#3B1C04` + tipografía monumental ultra-condensada `BRAND / AWARENESS` (`blur ~12px`). **FG**: Monolito vertical `#160B02` con rim-light `#F59E0B` e ícono broadcast concéntrico. | `F0045–F0055`: Pilar sube desde `Y = +40%` hasta posición central inferior (`Y = 0%`), cruzando frente al centro de `AWARENESS`. `F0056–F0074`: micro-deriva de cámara 2.5D (`d = 1.0–2.1`). | `cubic-bezier(0.16, 1, 0.3, 1)` (`expo.out`) |
| **5** | **Paneo Parallax 2.5D + Pop Burbuja `Becoming a customer`** | `F0075 → F0141` | `2500 → 4700` | `67 f / 2233 ms` | **BG**: `BRAND AWARENESS` escalado `1.45×` (`blur ~16px`). **Mid**: Pilar desplazado a tercio izquierdo (`X: 50% → 16%`). **FG**: Punto semilla blanco (`F0089`) → burbuja `#FFFFFF` + copy `#D97706`. | `F0075–F0082`: paneo rápido hacia la derecha (`mad = 24.49` en `F0075`). `F0089`: nace punto blanco junto a corona del pilar. `F0090–F0105`: burbuja expande y revela `Becoming a customer`. `F0106–F0138`: deriva flotante suave. `F0139–F0141`: copy interior `opacity 1→0`. | Cámara: `cubic-bezier(0.33, 1, 0.68, 1)`; Burbuja: spring `stiffness 320, damping 22` (`back.out(1.65)`) |
| **6** | **Portal *Squircle* Zoom-In al Orador** | `F0142 → F0148` | `4733 → 4933` | `7 f / 233 ms` | **BG**: Escena 2.5D saliente. **FG**: Ventana *squircle* (`border-radius: 22% → 0%`) enmascarando el talking head. **FX**: Rampa opacidad `0.45 → 1.0`. | `F0142`: ventana `35%×30%` centrada (`opacity 0.45`). `F0143` (pico `mad = 30.14`): `55%×55%` (`opacity 0.65`). `F0144–F0146` (`hist_diff = 0.6214`): expansión completa a `100%×100%`, esquinas fuera de cuadro. `F0146`: entra `Essential`. | `cubic-bezier(0.12, 0.85, 0.25, 1)` (Snap Out) |
| **7** | **Subtítulos Mixtos + Tarjeta SaaS `Revenue Flow`** | `F0149 → F0214` | `4967 → 7133` | `66 f / 2200 ms` | **BG**: Talking head. **FG1**: `Essential to master` (`#F59E0B`) / `this to grow your business` (`#FFFFFF`). **FG2**: Card glass `#141210`, borde `1px #4A453F`, badge `• Monthly` (`#F59E0B`), 7 barras (`JAN–JUL`), barra `MAR` brillante + tooltip `March, 2026`. | `F0148–F0202`: aparición secuencial de palabras. `F0182–F0214`: card sube `y: +180px → 0` (`opacity 0→1`), 7 barras escalan `scaleY: 0 → 1`, KPI cuenta `$ 9,209 → $ 10,000` (o `$ 2,400 → $ 10,000` en versión extendida), tooltip interpola `Overall` y `Max` linealmente hasta `F0214`. | Texto: `power2.out`; Card/barras: `cubic-bezier(0.22, 1, 0.36, 1)`; Contadores: lineal |
| **8** | **Whip-Pan Direccional Horizontal + Talking Head Limpio** | `F0215 → F0229` | `7167 → 7633` | `15 f / 500 ms` | **BG/FG**: Talking head + card bajo `Directional Blur` horizontal (`angle 0°`, `length 85px`). | `F0215`: desenfoque horizontal extremo sobre toda la composición. `F0216` (`hist_diff = 0.5302`): corte donde se retira la UI card y subtítulos. `F0216–F0218`: recuperación rápida del blur a `0px`. `F0219–F0229`: talking head limpio. | Rampa triangular de blur (`0→85px` en `1 f`, `85→0px` en `3 f`) |
| **9** | **Stack Secuencial de 5 Píldoras con Flash `SoftGlow`** | `F0230 → F0261` | `7667 → 8700` | `32 f / 1067 ms` | **BG**: Talking head con `Gaussian Blur ~35px` + tinte ámbar (`#784208` / `#090807`). **Mid**: Marco wireframe redondeado (`1.5px #FFFFFF`). **FG**: 5 cápsulas `#FFFFFF` + texto `#090807`. **FX**: `SoftGlow` blanco en impacto. | `F0230` (`hist_diff = 0.9966`): corte al fondo ámbar + marco + flash Píldora 1 (`F0231` texto `Awareness`). Cascada cada `3–4 f`: Píldora 2 `Interest` (`F0234`), Píldora 3 `Decision` (`F0237`), Píldora 4 `Purchase` (`F0240`), Píldora 5 `Customer` (`F0243`). `F0246–F0261`: hold estable. | `scale 0.88 → 1.0` (`2–3 f` `power2.out`) + `SoftGlow 3.0 → 0.0` (`2 f` `power2.out`) |
| **10** | **Morph Geométrico: Píldoras → Puntos y Marco → Círculo** | `F0262 → F0272` | `8733 → 9067` | `11 f / 367 ms` | **BG**: Talking head blur ámbar. **FG**: 5 cápsulas contrayéndose a nodos circulares (`28–38px`) + marco rectangular mutando a círculo radar (`~610px Ø`). | `F0262`: texto vira a gris `#777` y `opacity 1→0` en `2 f`. `F0263` (pico global `mad = 53.21`): colapso horizontal rápido de cápsulas y redondeo del marco. `F0265–F0267`: 5 nodos blancos asentados en el círculo perfecto. `F0268–F0272`: brotan los nodos adicionales (total `12–14` puntos blancos). | `cubic-bezier(0.76, 0, 0.24, 1)` (`power3.inOut`) + `back.out(1.8)` en spawn extra |
| **11** | **Radar `Leads` Flotante + Dropout en Rojo `#EF4444` + Corte Final** | `F0273 → F0367` | `9100 → 12233` | `95 f / 3167 ms` | **BG**: Talking head blur ámbar. **FG**: Círculo radar blanco, `12–14` nodos, línea guía acodada (`45° + 0°`) + etiqueta `Leads`. **FX**: Cambio de relleno `#FFFFFF → #EF4444` + pulso rojo + colapso `scale 1→0`. | `F0273–F0278`: línea guía `Leads` hace *trim path* (`0% → 100%`) y entra texto. `F0278–F0332`: flotación armónica continua dentro del radar. `F0333–F0365`: los leads perdidos se iluminan en rojo `#EF4444` (`2 f`) y se encogen a `0` (`6 f`) escalonadamente, dejando pocos clientes blancos finales. `F0366–F0367`: corte seco final. | Flotación: armónica suave (`±16px`); Dropout: `power2.in` (`6 f`) |

---

## 2. Recetas Listas para HyperFrames (Contrato Estricto + GSAP GPU-Only)

> **Reglas críticas del contrato**: nunca declarar `transform:` en CSS sobre nodos animados por GSAP; nunca animar `width`/`height`/`left`/`top` (usar `scaleX`/`scaleY`/`x`/`y` o SVG `strokeDashoffset`); nunca usar `Math.random()` ni `repeat: -1`; envolver cada sub-composición en `<template>`.

### Receta 2.1 — Variables Globales en `index.html`

```html
<html
  lang="es"
  data-composition-variables='[
    {"id":"bgColor","type":"color","label":"Fondo Obsidiana","default":"#090807"},
    {"id":"amberKey","type":"color","label":"Ámbar Principal","default":"#F59E0B"},
    {"id":"amberDeep","type":"color","label":"Ámbar Cobrizo","default":"#D97706"},
    {"id":"alertRed","type":"color","label":"Rojo Dropout","default":"#EF4444"},
    {"id":"heroLine1","type":"string","label":"Titular 2.5D Línea 1","default":"BRAND"},
    {"id":"heroLine2","type":"string","label":"Titular 2.5D Línea 2","default":"AWARENESS"},
    {"id":"bubbleCopy","type":"string","label":"Texto Burbuja","default":"Becoming a customer"}
  ]'
>
```

### Receta 2.2 — Escenario 2.5D + Parallax + Burbuja (`compositions/scene-awareness.html`)

```html
<template>
  <style>
    #root {
      position: absolute;
      inset: 0;
      overflow: hidden;
      background: var(--bgColor, #090807);
      font-family: "Inter", sans-serif;
    }
    #aw-glow {
      position: absolute;
      inset: 0;
      background: radial-gradient(circle at 50% 62%, rgba(217, 119, 6, 0.34) 0%, rgba(9, 8, 7, 0) 64%);
    }
    #aw-type-wrap {
      position: absolute;
      inset: 0;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      pointer-events: none;
    }
    .aw-giant {
      font-family: "Oswald", sans-serif;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: -0.02em;
      line-height: 0.9;
      color: var(--amberKey, #F59E0B);
      filter: blur(5px);
      text-shadow: 0 0 65px rgba(245, 158, 11, 0.55);
    }
    #aw-line1 { font-size: 270px; opacity: 0.72; }
    #aw-line2 { font-size: 310px; opacity: 0.9; }
    #aw-pillar-slot {
      position: absolute;
      left: 0;
      right: 0;
      bottom: -80px;
      display: flex;
      justify-content: center;
    }
    #aw-pillar {
      width: 248px;
      height: 1120px;
      border-radius: 124px 124px 0 0;
      background: linear-gradient(180deg, #241204 0%, #0D0703 42%, #070402 100%);
      border: 3px solid var(--amberKey, #F59E0B);
      border-bottom: none;
      box-shadow: 0 -20px 80px rgba(245, 158, 11, 0.55), inset 0 18px 40px rgba(245, 158, 11, 0.32);
      display: flex;
      justify-content: center;
      padding-top: 64px;
    }
    #aw-bubble-anchor {
      position: absolute;
      top: 700px;
      left: 330px;
    }
    #aw-bubble {
      background: #FFFFFF;
      color: var(--amberDeep, #D97706);
      font-family: "Inter", sans-serif;
      font-weight: 700;
      font-size: 38px;
      padding: 28px 48px;
      border-radius: 999px;
      box-shadow: 0 24px 60px rgba(0, 0, 0, 0.65);
      transform-origin: left center;
    }
  </style>

  <div id="root" data-composition-id="scene-awareness" data-width="1080" data-height="1920">
    <div id="aw-glow" data-layout-ignore></div>
    <div id="aw-type-wrap" data-layout-ignore>
      <div id="aw-line1" class="aw-giant" data-var-text="heroLine1">BRAND</div>
      <div id="aw-line2" class="aw-giant" data-var-text="heroLine2">AWARENESS</div>
    </div>
    <div id="aw-pillar-slot" data-layout-ignore>
      <div id="aw-pillar">
        <svg width="110" height="110" viewBox="0 0 110 110" aria-hidden="true">
          <circle cx="55" cy="55" r="44" fill="none" stroke="#F59E0B" stroke-width="3" opacity="0.45" />
          <circle cx="55" cy="55" r="30" fill="none" stroke="#F59E0B" stroke-width="3.5" opacity="0.72" />
          <circle cx="55" cy="46" r="10" fill="#FBBF24" />
          <path d="M38 72 C38 61 72 61 72 72" fill="#FBBF24" />
        </svg>
      </div>
    </div>
    <div id="aw-bubble-anchor">
      <div id="aw-bubble" data-var-text="bubbleCopy">Becoming a customer</div>
    </div>
  </div>

  <script>
    const tl = gsap.timeline({ paused: true });
    // Ascenso rápido del monolito (F0040 -> F0055)
    tl.fromTo("#aw-pillar", { y: 620, opacity: 0 }, { y: 0, opacity: 1, duration: 0.45, ease: "expo.out" }, 0);
    // Paneo parallax 2.5D: pilar al tercio izquierdo, texto trasero escala y se acerca
    tl.fromTo("#aw-pillar", { x: 0 }, { x: -310, duration: 0.46, ease: "power2.inOut" }, 0.85);
    tl.fromTo("#aw-type-wrap", { x: 0, scale: 1 }, { x: 145, scale: 1.38, duration: 0.46, ease: "power2.inOut" }, 0.85);
    // Pop elástico de la burbuja
    tl.fromTo("#aw-bubble", { scale: 0, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.36, ease: "back.out(1.65)" }, 1.15);
    window.__timelines = window.__timelines || {};
    window.__timelines["scene-awareness"] = tl;
  </script>
</template>
```

### Receta 2.3 — Contador Determinista Tabular + Barras GPU (`Revenue Flow`)

```javascript
// Determinista: vinculado 100% al progreso del timeline (sin Date.now ni RAF suelto)
const revState = { value: 2400 };
const revEl = document.getElementById("rev-amount");
const formatUSD = (n) => "$ " + Math.round(n).toLocaleString("en-US");

tl.fromTo(
  revState,
  { value: 2400 },
  {
    value: 10000,
    duration: 0.75,
    ease: "power2.out",
    onUpdate: () => {
      revEl.textContent = formatUSD(revState.value);
    },
  },
  0.15,
);

// Crecimiento GPU-only de barras verticales (transform-origin: bottom center en CSS, SIN transform inicial en CSS)
tl.fromTo(
  ".rev-bar-fill",
  { scaleY: 0.04, opacity: 0.2 },
  { scaleY: 1, opacity: 1, duration: 0.45, stagger: 0.05, ease: "power3.out" },
  0.12,
);
```

### Receta 2.4 — Cascada de 5 Píldoras con Flash `SoftGlow` + Morph a Radar de 14 Leads

```javascript
// 1. Cascada rítmica cada 3-4 frames (0.11s) con pulso SoftGlow aditivo
const pillIds = ["#pill-0", "#pill-1", "#pill-2", "#pill-3", "#pill-4"];
pillIds.forEach((sel, idx) => {
  const t = idx * 0.11;
  tl.fromTo(
    sel,
    { opacity: 0, scale: 0.88, boxShadow: "0 0 84px 22px rgba(255,255,255,0.96)" },
    { opacity: 1, scale: 1, boxShadow: "0 0 0px 0px rgba(255,255,255,0)", duration: 0.14, ease: "power2.out" },
    t,
  );
  tl.fromTo(`${sel} .pill-label`, { opacity: 0 }, { opacity: 1, duration: 0.06, ease: "none" }, t + 0.04);
});

// 2. Morph geométrico sin animar width/height:
//    - Las 5 cápsulas se contraen en scaleX/scaleY mientras el marco rectángulo converge al círculo SVG radar
//    - 14 nodos deterministas aparecen dentro del círculo y 10 cambian a #EF4444 antes de colapsar a scale 0
const dropoutIndices = [0, 2, 3, 5, 6, 8, 9, 10, 12, 13]; // 10 de 14 leads perdidos -> 4 clientes finales
dropoutIndices.forEach((dotIdx, order) => {
  const start = 1.45 + order * 0.065;
  const dot = `#radar-dot-${dotIdx}`;
  tl.to(dot, { fill: "#EF4444", duration: 0.06, ease: "none" }, start)
    .to(dot, { scale: 0, opacity: 0, transformOrigin: "center center", duration: 0.2, ease: "power2.in" }, start + 0.12);
});
```

---

## 3. Grafo de Nodos DaVinci Resolve Fusion (`.setting` Macro con `GroupOperator` + `KeyStretcher`)

### 3.1. Topología de Nodos por Módulo

1. **Escena 2.5D `BRAND AWARENESS`**:
   - `BG_Obsidian` (`#090807`) + `BG_AmberVignette` (Radial `#3B1C04`) → `Merge_BG`.
   - `Text_Monumental` (`BRAND\nAWARENESS`, fuente condensada, `#F59E0B`) → `Blur_DoF` (`Size: 12 → 16`) → `ImagePlane3D_Text` (`Z = -2.0`).
   - `Rect_Pillar` (`Width 0.24`, `Height 0.62`, `CornerRadius 1.0` superior) + `Icon_Broadcast` → `SoftGlow_Rim` (`Gain 1.45`, `GlowSize 18`, tint `#F59E0B`) → `ImagePlane3D_Pillar` (`Z = 0.0`).
   - `Merge3D` + `Camera3D` (`Translate.X: 0.0 → +0.34`, Spline S-Curve en `F0075–F0089`) → `Renderer3D`.
   - `Bubble_Group`: `Rectangle` (`CornerRadius 1.0`, `#FFFFFF`) + 2 `Ellipse` cola + `Text+` (`#D97706`) → `Transform_Bubble` (`Size: 0 → 1.05 → 1.0`).
2. **Transiciones Portal *Squircle* y Whip-Pan**:
   - `Rectangle_Squircle` conectado al `EffectMask` (triángulo azul) del `Merge_Speaker`: `F0142` (`Width 0.35, Height 0.30, CornerRadius 0.25`) → `F0146` (`Width 1.0, Height 1.0, CornerRadius 0.0`, tirador Spline izquierdo al `85%`).
   - `DirectionalBlur_Whip` (`Angle 0°`, `Length: 0 → 0.12` en `F0215`, corte de tarjeta en `F0216`, `0.12 → 0` en `F0218`).
3. **Stack de 5 Píldoras + Morph a Radar de Leads**:
   - `MediaIn` → `Blur_BG` (`Size 35`) → `ColorCorrector_Amber` (`Tint #D97706`, `Gain 0.45`, `Saturation 0.85`).
   - 5 nodos `Rectangle` (`CornerRadius 1.0`) + `Text+` + `SoftGlow` (`Blend: 1.0 → 0.0` en `2 f` por cada escalón).
   - Morph en `F0262–F0267`: `Rectangle_Frame` (`Solid: Off`, `BorderWidth: 0.002`) anima `Width 0.82 → 0.56`, `Height 0.75 → 0.315`, `CornerRadius 0.08 → 1.0` (círculo exacto en relación `9:16`).
   - Callout `Leads`: `Polygon` acodado con `WriteOn.End: 0 → 1` (`F0273–F0278`).

### 3.2. Esqueleto de Macro `.setting` (`GroupOperator` + `InstanceInput` + `KeyStretcher`)

Instálalo en `Templates/Edit/Titles/` (o vía `davinci-resolve-mcp`) para exponer textos, colores y velocidad de cascada directo en el Inspector de la página Edit:

```lua
{
  Tools = ordered() {
    DarkAmberB2BFunnelStack = GroupOperator {
      CtrlWZoom = false,
      Inputs = ordered() {
        MainInput1 = InstanceInput { SourceOp = "BG_BlurTint", Source = "Input" },
        Stage1Text = InstanceInput { SourceOp = "Text_Pill1", Source = "StyledText", Name = "Stage 1" },
        Stage2Text = InstanceInput { SourceOp = "Text_Pill2", Source = "StyledText", Name = "Stage 2" },
        Stage3Text = InstanceInput { SourceOp = "Text_Pill3", Source = "StyledText", Name = "Stage 3" },
        Stage4Text = InstanceInput { SourceOp = "Text_Pill4", Source = "StyledText", Name = "Stage 4" },
        Stage5Text = InstanceInput { SourceOp = "Text_Pill5", Source = "StyledText", Name = "Stage 5" },
        LeadsLabel = InstanceInput { SourceOp = "Text_Leads", Source = "StyledText", Name = "Radar Label" },
        AmberTintR = InstanceInput { SourceOp = "CC_Amber", Source = "MasterRGBGain", Name = "Amber Gain" },
        GlowIntensity = InstanceInput { SourceOp = "Glow_Pill1", Source = "Gain", Name = "Flash SoftGlow Gain", Default = 2.4 },
      },
      Outputs = {
        MainOutput1 = InstanceOutput { SourceOp = "KeyStretcher_Final", Source = "Output" }
      },
      Tools = ordered() {
        -- Al final de la cadena interna: KeyStretcher protege el timing de entrada (0..45f) y salida (100..135f)
        KeyStretcher_Final = KeyStretcher {
          Inputs = {
            SourceTime = Input { Value = 135 },
            StretchStart = Input { Value = 48 },
            StretchEnd = Input { Value = 92 },
            Input = Input { SourceOp = "Merge_RadarFinal", Source = "Output" },
          }
        }
      }
    }
  }
}
```

---

## 4. Hoja de Keyframes y Expresiones en Adobe After Effects

### 4.1. Expresión de Contador Monetario Tabular (`Revenue Flow` — `Source Text`)

```javascript
// Vincular a Effect > Expression Controls > Slider Control ("RevenueValue")
// Configurar la capa con fuente tabular (Inter / JetBrains Mono) y párrafo alineado a la izquierda
const val = effect("RevenueValue")("Slider").value;
"$ " + Math.round(val).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ",");
```

### 4.2. Expresión de Rebote Elástico para Burbujas (`Scale` en `F0020` y `F0090`)

```javascript
// Overshoot controlado (~6%) sin vibración excesiva
const amp = 0.06;
const freq = 3.2;
const decay = 6.2;
let n = 0;
if (numKeys > 0) {
  n = nearestKey(time).index;
  if (key(n).time > time) n--;
}
const t = n > 0 ? time - key(n).time : 0;
if (n > 0 && t < 1) {
  const v = velocityAtTime(key(n).time - thisComp.frameDuration / 10);
  value + (v * amp * Math.sin(freq * t * 2 * Math.PI)) / Math.exp(decay * t);
} else {
  value;
}
```

### 4.3. Flotación de Nodos `Leads` (`Position`) y Receta de Dropout (`Fill` + `Scale`)

```javascript
// Flotación suave dentro del radar circular (F0278 -> F0365)
seedRandom(index * 17, true);
const phase = random(0, Math.PI * 2);
const dx = Math.sin(time * 2.1 + phase) * 14;
const dy = Math.cos(time * 1.7 + phase * 1.3) * 14;
value + [dx, dy];
```

- **Dropout por nodo**:
  - `Fill > Color`: keyframe `#FFFFFF` en `t_drop` → `#EF4444` en `t_drop + 2f` (Hold/Linear).
  - `Scale`: keyframe `[100, 100]` en `t_drop + 3f` → `[0, 0]` en `t_drop + 9f` (Speed Graph: `80%` influencia de salida para colapso acelerado).
- **Portal *Squircle* (`F0142 → F0148`)**:
  - `Shape Layer` (`Rounded Rectangle`) como *Alpha Track Matte* del Talking Head.
  - `Size`: `[380, 570]` → `[1080, 1920]` (`6 f`), `Roundness`: `120` → `0` (`6 f`), Speed Graph con pico de velocidad inicial al `85%`.
- **Flash `SoftGlow` en las 5 Píldoras (`F0230, 234, 237, 240, 243`)**:
  - `Glow Threshold`: `60%`, `Glow Radius`: `45`, `Glow Intensity`: `2.5 → 0.0` en `2 f` (`Easy Ease Out`), acompañado de `Scale: 88% → 100%` en `2 f`.

---

## 5. Hoja de Diseño Sonoro (SFX Cue Sheet)

| Frame (`F`) | Tiempo (`ms`) | Evento Visual | Diseño Sonoro / Parámetros `earshot` / `real-sfx` | Nivel Relativo a Voz |
| :--- | :--- | :--- | :--- | :--- |
| `F0004` | `133` | Entrada `Marketing` | *Soft percussive pop* (`45 ms`, tono fundamental `320 Hz`) | `-14 dB` |
| `F0020` | `667` | Burbuja + 3 avatares | *Bubble blip* ascendente (`380 Hz → 720 Hz`, `55 ms`) | `-12 dB` |
| `F0037` | `1233` | Wipe radial oscuro ascendente | *Low-pass whoosh + sub-drop* (`240 ms`, corte `1.8 kHz`) | `-10 dB` |
| `F0075` | `2500` | Paneo 2.5D `BRAND AWARENESS` | *Smooth airy camera pan whoosh* (`320 ms`, banda `300–2400 Hz`) | `-12 dB` |
| `F0090` | `3000` | Pop burbuja `Becoming a customer` | *Crisp UI pop* (`50 ms`, ataque rápido, sin reverb larga) | `-11 dB` |
| `F0142` | `4733` | Portal *squircle* zoom-in | *Snap whoosh* ascendente (`180 ms`, énfasis `1–4 kHz`) | `-9 dB` |
| `F0190–F0214` | `6333–7133` | Contador `$ 10,000` + barras | *Micro digital ticks* (`16–20 Hz` tren discreto, high-passed `2 kHz`) | `-18 dB` |
| `F0215` | `7167` | Whip-pan horizontal de salida | *Dry fast whip swoosh* (`120 ms`, transiente nítido) | `-9 dB` |
| `F0230 / 234 / 237 / 240 / 243` | `7667–8100` | Cascada de 5 píldoras con flash | **5 UI pops con *pitch step-up*** (`C5 → D5 → E5 → G5 → A5`, `45 ms` c/u) | `-10 dB` |
| `F0263` | `8767` | Pico de morph a círculo | *Elastic morph zip* (`190 ms`, barrido de resonancia) | `-10 dB` |
| `F0333–F0365` | `11100–12167` | Leads viran a rojo y desaparecen | *Muted downward drop ticks* (`60 ms`, pitch descendente `420 → 180 Hz`) | `-14 dB` |
| `F0366` | `12200` | Corte seco final | Silencio limpio / cola de voz sin cama intrusiva | `—` |
