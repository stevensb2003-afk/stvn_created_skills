# Desglose Forense Frame por Frame y Recetas Multi-Stack — `motion-gra-3d-light-ribbon-glass-roto`

Referencia técnica completa del estilo **"Lujo Editorial: Cinta de Luz 3D Envolvente, Anillos Orbitales y UI Glassmórfica con Rotoscopia"** (`1080×1920`, `9:16`, `30.0 fps`, `33.33 ms/frame`). Todo el desglose documenta exclusivamente los planos, tiempos, física y efectos del **video vertical editado final**.

---

## 1. Arquitectura de Profundidad Z (Sándwich de 5 Planos)

La credibilidad cinematográfica de este lenguaje visual depende de respetar estrictamente el apilamiento en profundidad sobre el sujeto rotoscopeado:

| Plano Z | Capa | Contenido | Técnica Principal (HyperFrames + HeyGen) |
| :--- | :--- | :--- | :--- |
| **`z: 1–5`** | `BG_Plate` | Placa de fondo real (penthouse oscuro azulado, skyline crepuscular, arquitectura con contraste controlado) | `<video muted playsinline>` (`bg_plate.webm`) + `npx hyperframes media-treatment` (grade azul frío, viñeta editorial, sutil desenfoque de fondo) |
| **`z: 10–15`** | `Mid_Back` | Mitad trasera (`z < 0`) de cintas de luz 3D y anillos orbitales, titulares dual-font gigantes (`Inter` + `Playfair Display Italic` `#1D4ED8`), gráfica de área SVG, mapa vectorial azul y arco de progreso | SVG inline con filtros `feGaussianBlur`, DOM tipográfico con `text-shadow` cian, o pase posterior de Three.js (`z < 0`) |
| **`z: 20`** | `Subject_Cutout` | Sujeto principal rotoscopeado con canal alfa limpio (cabello, hombros, brazos, manos) | `<video data-has-audio="true">` (`subject_cutout.webm` vía `remove-background --quality best` o SAM 2) |
| **`z: 21`** | `Roto_Pulse` | Pulso efímero de silueta blanca (`#F8FAFC`) con halo difuso en los primeros `3f` (`100 ms`) | Duplicado del recorte con relleno blanco puro o máscara alfa + `opacity: 0 → 1 → 0` |
| **`z: 30–36`** | `FG_Front` | Mitad frontal (`z > 0`) de cintas de luz 3D y anillos orbitales cruzando brazos/cintura + componentes UI glassmórficos (dark frosted y light frosted) | SVG frontal sincronizado al mismo `stroke-dashoffset`, pase frontal Three.js (`z > 0`) y tarjetas CSS `backdrop-filter: blur(14–18px)` |
| **`z: 40`** | `FX_Vignette` | Viñeta radial sutil (`rgba(9,11,15,0) → rgba(9,11,15,0.5)`) y cohesión atmosférica | Capa `pointer-events: none` no animada |

---

## 2. Tabla Forense Frame por Frame (Solo Efectos del Video Final Editado)

Base de tiempo: `30.0 fps` (`1 frame = 33.33 ms`). Paleta del sistema: `#090B0F` (Obsidiana), `#1D4ED8` (Azul Cobalto), `#60A5FA` (Azul Eléctrico), `#38BDF8` (Cian Bloom), `#F8FAFC` (Blanco Hielo / Vidrio Claro).

| Beat Final | Frames (`In → Out`) | Tiempo (`ms`) | Duración (`f / ms`) | Planos Activos (`BG / Mid / Subj / FG`) | Propiedades Animadas y Valores Exactos | Curva CSS / GSAP Ease | Sincronía Audio / SFX |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **01. Pulso de Segmentación IA (Sello Roto)** | `F:0007 → F:0009` | `233 → 300 ms` | `3f / 100 ms` | **BG**: Luma `-15%`.<br>**Subj (`z:20`)**: Cutout limpio.<br>**Pulse (`z:21`)**: Silueta blanca `#F8FAFC` + glow `16 px`. | `opacity`: `F:0007 = 0.55`, `F:0008 = 1.00`, `F:0009 = 0.45 → 0`. Escala sutil `1.00 → 1.01 → 1.00`. | Triángulo simétrico (`power2.in` 1f → `power2.out` 2f) | Shimmer digital / escaneo cristalino breve |
| **02. Anillo Orbital Tipográfico 3D + Search Bar Glass** | `F:0010 → F:0045` | `333 → 1500 ms` | `36f / 1200 ms` | **Mid (`z:10`)**: Semianillo trasero de texto 3D + inicio cinta cian.<br>**FG (`z:30–34`)**: Semianillo frontal + barra búsqueda glassmórfica. | Barra búsqueda: `opacity: 0 → 0.92`, `scale: 0.88 → 1.00` en `3f` (`F:0010–F:0012`); tipeo progresivo en `12f` (`F:0013–F:0024`); salida `opacity: 1 → 0`, `scale: 1 → 0.92` en `4f` (`F:0028–F:0031`). Anillo 3D: `rotateY` continuo `4.5°/f` (`148°` acumulados). | Barra: `cubic-bezier(0.16, 1, 0.3, 1)` (`expo.out`) / salida `power2.in`. Órbita: `none` (`linear`) | Micro-clics de teclado en `F:0017` + *whoosh* suave en `F:0030` |
| **03. Cinta de Luz Cian 3D Envolvente + Titular Serif Tras Hombros** | `F:0046 → F:0058` | `1533 → 1933 ms` | `13f / 433 ms` | **Mid (`z:10–12`)**: Titular serif gigante `#1D4ED8` detrás de cabeza + arco posterior cinta.<br>**FG (`z:30–32`)**: Tarjetas glass reflectantes + barrido frontal cinta `#38BDF8/#60A5FA` sobre brazos/cintura. | Cinta trazada con `stroke-dashoffset` de izquierda a derecha; pico de velocidad y máximo *bloom* (`stdDeviation: 22`, núcleo `#F8FAFC`) al cruzar el torso en `F:0050`; cruce detrás de brazos y desvanecimiento `opacity: 1 → 0` en `F:0052–F:0056`. | `cubic-bezier(0.22, 1, 0.36, 1)` (`power3.out` con látigo central) | *Light-whoosh* de barrido energético sobre sílaba acentuada (`F:0050`) |
| **04. Respiro Limpio de Ritmo** | `F:0059 → F:0066` | `1967 → 2200 ms` | `8f / 267 ms` | **BG + Subj**: Cuadro despejado sin texto ni UI superpuesta. | Movimiento natural del sujeto + micro-empuje de cámara continuo (`scale: 1.00 → 1.03` lento). | `sine.inOut` | Respiración vocal natural (silencio de SFX) |
| **05. Dual-Font Detrás de Cabeza + Micro-Pill + Toggle Vidrio** | `F:0067 → F:0095` | `2233 → 3167 ms` | `29f / 967 ms` | **Mid (`z:12`)**: `Inter 500` blanco (`"can't really"`) + `Playfair Display Italic` `#1D4ED8` gigante (`"edit"`).<br>**FG (`z:32–34`)**: Pill oscura `"really edit"` con icono de ojo + toggle vidrio inferior `"can't / edit"`. | Titular: `scale: 0.85 → 1.00`, `opacity: 0 → 1`, `y: +24 → 0` en `4f` (`F:0067–F:0070`). Pill derecha: `x: +32 → 0` (`stagger: 2f`). Toggle inferior: `y: +40 → 0`, botón activo azul con gradiente `#E2E8F0 → #60A5FA → #1D4ED8` y halo `#38BDF8`. Salida en `4f` (`F:0092–F:0095`). | Titular: `cubic-bezier(0.34, 1.56, 0.64, 1)` (`back.out(1.5)`). UI vidrio: `expo.out` | Golpe vocal + *UI glass click* seco en `F:0067–F:0070` |
| **06. Burbujas de Comentarios Dark-Glass + Mapa Vectorial Azul** | `F:0096 → F:0135` | `3200 → 4500 ms` | `40f / 1333 ms` | **Mid (`z:12`)**: Segundo dual-font tras cintura (`"say the same"`) + mapa vectorial azul `#1D4ED8` con cuadrícula cian `#60A5FA` abajo derecha.<br>**FG (`z:34`)**: 2 burbujas oscuras glassmórficas con avatar. | Burbuja 1 (arriba der.): `scale: 0.70 → 1.00`, `y: +10 → 0` (`F:0098–F:0102`, `5f`). Burbuja 2 (abajo izq.): `stagger: 5f` (`F:0103–F:0107`). Mapa vectorial: `opacity: 0 → 0.90` en `12f` (`F:0100–F:0112`). | *Spring* escalonado (`back.out(1.6)` / `stiffness: 260, damping: 18`) | Doble *pop* de notificación social en `F:0102` y `F:0107` |
| **07. Anillo 3D Orbital Grueso + Tarjeta Google Search Frosted** | `F:0136 → F:0176` | `4533 → 5867 ms` | `41f / 1367 ms` | **Mid (`z:10`)**: Tramo trasero del anillo helicoidal 3D.<br>**FG (`z:30–35`)**: Tramo frontal ancho del anillo (`~18°` inclinación, filos `#F8FAFC`, bloom `#38BDF8`) + dual-font `"sent it this clip"` + tarjeta **Google Search** blanca esmerilada. | Anillo helicoidal: trazado sincronizado trasero (`z:10`, `11f`) → frontal (`z:30`, `12f`) con solape de `2f`. Tarjeta Google (`rgba(248,250,252,0.94)`): `opacity: 0 → 1`, `scale: 0.85 → 1.00`, `y: +44 → 0` en `3–4f` (`F:0149–F:0151`). | Tarjeta: `cubic-bezier(0.16, 1, 0.3, 1)` (`expo.out`). Anillo: `power3.out` | *Pop* de tarjeta + *whoosh* grave de órbita en `F:0150` |
| **08. Limpieza de Plano y Transición de Respiro** | `F:0177 → F:0205` | `5900 → 6833 ms` | `29f / 967 ms` | **BG + Subj**: Despeje completo tras salida de anillo y tarjeta. | Salida sincronizada de tarjeta Google y cinta en `6f` (`200 ms`): `opacity: 1 → 0`, `y: +36px`, `scale: 1 → 0.92`. | `power2.in` | Cola de reverberación corta |
| **09. Gráfica de Área SVG Luminosa Detrás del Torso + Píldoras Check** | `F:0206 → F:0265` | `6867 → 8833 ms` | `60f / 2000 ms` | **Mid (`z:11–12`)**: Dual-font `"and look"` detrás de cabeza + arco luminoso tras hombros + gráfica polilínea/área azul detrás de cintura.<br>**FG (`z:34–35`)**: 2 píldoras oscuras con sello circular azul `✓`. | Polilínea (`#F8FAFC` núcleo + `#38BDF8` glow): `stroke-dashoffset` completo en `18f` (`600 ms`, `F:0235–F:0253`). Relleno de área vertical: `opacity: 0 → 1` en `12f` (`400 ms`). Nodos blancos: radio `attr: { r }` escalonado cada `2f` (`67 ms`). Píldoras `✓`: `scale: 0.76 → 1.00`, `stagger: 4f` (`133 ms`). | Línea: `cubic-bezier(0.25, 1, 0.5, 1)` (`power2.out`). Nodos y checks: `back.out(1.7–2.0)` | Doble *tick* limpio cristalino en `F:0246` |
| **10. Arco Circular de Progreso + Ventana Chat Glassmórfica Finale** | `F:0266 → F:0316` | `8867 → 10533 ms` | `51f / 1700 ms` | **Mid (`z:11–12`)**: `"done • in minutes"` tras cabeza + preview skyline tras hombro izquierdo + arco circular azul `0° → 135°` tras hombro derecho con esfera blanca brillante.<br>**FG (`z:35`)**: Tarjeta **Chat Glassmórfica Oscura** (`rgba(9,11,15,0.92)`) con CTA claro inferior. | Titular entra en `F:0268–F:0282` (`14f`). Arco progresa en `14–16f` (`power3.out`); esfera terminal en `(848, 1130)` aparece con `attr: { r }` (`back.out(2.0)`) y respira suavemente (`46 → 54 → 46 px` halo). Tarjeta Chat: `y: +62 → 0`, `opacity: 0 → 1`, `scale: 0.94 → 1.00` en `11–14f` (`F:0272–F:0286`), hold estable hasta cierre. | Chat: `cubic-bezier(0.16, 1, 0.3, 1)` (`expo.out`). Arco: `power3.out` | *Riser* sutil cristalino + asentamiento armónico en cierre |

---

## 3. Receta de Producción en HyperFrames + HeyGen (Ruta Principal)

### 3.1 `index.html` con Video Real Rotoscopeado (`bg_plate.webm` + `subject_cutout.webm`) y Variables Editables

Para aplicar este estilo a un presentador real o avatar HeyGen, separa el fondo y el sujeto con `npx hyperframes remove-background input.mp4 -o assets/subject_cutout.webm --quality best --background-output assets/bg_plate.webm` y monta la escena gráfica sobre las variables globales:

```html
<!DOCTYPE html>
<html
  lang="es"
  data-composition-variables='[
    {"id":"bgObsidian","type":"color","label":"Fondo Obsidiana","default":"#090B0F"},
    {"id":"cobaltBlue","type":"color","label":"Azul Cobalto Editorial","default":"#1D4ED8"},
    {"id":"electricBlue","type":"color","label":"Azul Eléctrico","default":"#60A5FA"},
    {"id":"cyanGlow","type":"color","label":"Cian Bloom 3D","default":"#38BDF8"},
    {"id":"headlineKicker","type":"string","label":"Subtítulo Superior","default":"can\u0027t really"},
    {"id":"headlineWord","type":"string","label":"Palabra Clave Serif","default":"edit"},
    {"id":"searchQuery","type":"string","label":"Consulta Glass Search","default":"sent it this clip"}
  ]'
>
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Lujo Editorial — Cinta 3D y UI Glassmórfica</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * { box-sizing: border-box; margin: 0; padding: 0; }
      html, body, #root { width: 1080px; height: 1920px; overflow: hidden; background: #090b0f; font-family: "Inter", sans-serif; }
      #root { position: relative; }
      .full-frame { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="10.5" data-width="1080" data-height="1920">
      <!-- Z=1: Placa de fondo tratada con hyperframes media-treatment (nunca CSS filter) -->
      <video id="bg-plate" class="clip full-frame" src="assets/bg_plate.webm" muted playsinline
        data-start="0" data-duration="10.5" data-media-start="0" data-track-index="1" style="z-index: 1"></video>

      <!-- Z=10: Escena trasera (titulares detrás de cabeza, arco trasero cinta, gráfica SVG, arco progreso) -->
      <div id="mid-back" class="clip full-frame" data-composition-id="mid-back" data-composition-src="compositions/mid-back.html"
        data-start="0" data-duration="10.5" data-track-index="2" data-track-kind="graphics"
        data-width="1080" data-height="1920" style="z-index: 10"></div>

      <!-- Z=20: Sujeto rotoscopeado con audio principal sincronizado -->
      <video id="subject-cutout" class="clip full-frame" src="assets/subject_cutout.webm" playsinline data-has-audio="true"
        data-start="0" data-duration="10.5" data-media-start="0" data-track-index="3" style="z-index: 20"></video>

      <!-- Z=30: Escena frontal (arco delantero cinta 3D, toggle vidrio, burbujas, Google Search, checks y Chat) -->
      <div id="fg-front" class="clip full-frame" data-composition-id="fg-front" data-composition-src="compositions/fg-front.html"
        data-start="0" data-duration="10.5" data-track-index="4" data-track-kind="graphics"
        data-width="1080" data-height="1920" style="z-index: 30"></div>

      <!-- Audio BGM + SFX colocados en pista independiente con id obligatorio -->
      <audio id="bgm-editorial" class="clip" src="assets/bgm_minimal_pulse.mp3"
        data-start="0" data-duration="10.5" data-volume="0.22" data-fade-in="0.4" data-fade-out="0.8" data-track-index="5"></audio>
    </div>

    <script>
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = gsap.timeline({ paused: true });
    </script>
  </body>
</html>
```

### 3.2 Reglas Críticas de Implementación en Subcomposiciones (`compositions/*.html`)

1. **Sincronía sin costuras entre `mid-back.html` y `fg-front.html`**:
   - La curva trasera de la cinta (`z: 10`) y la curva frontal (`z: 30`) comparten el mismo punto de tangencia en el flanco derecho (por ejemplo `(952, 1044)`). El tramo trasero traza `t = 1.28s → 1.64s` y el tramo frontal entra exactamente `0.06s` (`2f`) antes de que finalice la curva trasera, con igual `stroke-width` y gradiente `#38BDF8 → #60A5FA` para un empalme continuo.
2. **Nodos de gráfica SVG y punta luminosa sin deriva en Chromium**:
   - Evita escalar `<g>` dentro de `<svg>` mediante CSS `scale` con `transformOrigin` en píxeles. Anima el radio nativo del atributo SVG con `attr: { r: ... }` sobre cada `<circle>` (mantiene el centro `(cx, cy)` anclado al vértice exacto de la polilínea o al extremo del arco con error de `0 px`).
3. **Cero conflictos con el linter de HyperFrames**:
   - No pongas CSS `transform` sobre ningún elemento que GSAP anime (`gsap_css_transform_conflict`).
   - Usa únicamente `tl.fromTo(...)` en subcomposiciones para garantizar determinismo al hacer *seek* hacia atrás.
   - Usa exclusivamente fuentes bundled (`Inter`, `Playfair Display`, `Outfit`, `Montserrat`) o declara `@font-face` local en `assets/fonts/`.
   - Coloca `data-layout-ignore` sobre titulares gigantes parcialmente ocluidos detrás de la cabeza, siluetas, cintas 3D y gráficas decorativas; añade `data-layout-allow-overlap` y `data-layout-allow-safe-zone` solo en tarjetas UI editoriales intencionalmente ubicadas en bordes.

### 3.3 Escalamiento a 3D Real con `video_edit_threejs` (Opcional para Anillos Giratorios con Cámara)

Cuando el cliente solicite rotación continua `360°` de un anillo tipográfico o hélice con perspectiva real y reflejos especulares físicos:
- Crea una escena Three.js r186 dentro de una subcomposición (`<canvas>` con `alpha: true`, renderizado determinista leyendo `tl.time()` en un `onUpdate` del timeline pausado — nunca `requestAnimationFrame` libre ni `Date.now()`).
- Construye la cinta con `THREE.TubeGeometry(catmullRomCurve3, 160, 0.24, 24, false)` y material `MeshPhysicalMaterial` (`color: 0x38bdf8`, `emissive: 0x1d4ed8`, `emissiveIntensity: 1.8`, `roughness: 0.12`, `transmission: 0.55`).
- Separa en dos renderers/capas o usa un plano `MeshBasicMaterial({ colorWrite: false, depthWrite: true })` con la máscara alfa del sujeto actuando como **Z-occluder** para que la mitad trasera del anillo (`z < 0`) quede ocluida automáticamente detrás del cuerpo.

---

## 4. Receta en DaVinci Resolve Fusion (`GroupOperator` + `KeyStretcher`)

### 4.1 Grafo de Nodos Exacto (`Fusion Page`)

```text
MediaIn1 (Raw 1080×1920)
 ├──► ColorCorrector_BG (Lift azul frío, Gain -0.15)
 │     └──► Merge_MidBack (Background)
 │           ▲
 │           ├── Text+_DualFont (Inter blanco + Playfair Display Italic #1D4ED8)
 │           ├── Ribbon_Back (Polygon1 → BG_Cyan #38BDF8 → SoftGlow Gain 2.0)
 │           ├── Chart_Behind (Polyline WriteOn 0→1 → SoftGlow)
 │           └── ProgressArc_Behind (Ellipse WriteOn 0→0.38 → SoftGlow + WhiteOrb)
 │
 ├──► MagicMask1 (Mode: Better, Refine Edge Blur=1.5, Clean Plate ON)
 │     ├──► BG_White (#F8FAFC, EffectMask=MagicMask1) ──► Merge_RotoPulse (Blend: F6=0, F8=1, F10=0)
 │     └──► Merge_Subject (Foreground sobre Merge_MidBack)
 │
 └──► Merge_FG_Front (sobre Merge_Subject)
       ▲
       ├── Ribbon_Front (Polygon2 cruzando cintura → DirectionalBlur Length 0.035 → SoftGlow Gain 2.4)
       ├── Glass_Toggle / Glass_GoogleSearch / Glass_Chat (Rectangle Mask → Blur 16px sobre BG + Border 1.5px + DropShadow)
       └── KeyStretcher1 (SourceStart=0, SourceEnd=150, StretchStart=36, StretchEnd=120) ──► MediaOut1
```

### 4.2 Plantilla `.setting` Parametrizada (`GroupOperator` + `KeyStretcher`)

Empaqueta cualquier beat (por ejemplo, el bloque **Dual-Font + Glass Toggle** o la **Tarjeta Chat Glassmórfica**) como `GroupOperator` en `Templates/Edit/Titles/` (instalable vía `davinci-resolve-mcp` con `create_motion_graphic_template`) exponiendo `InstanceInput` para el Inspector de la página Edit:

```lua
{
  Tools = ordered() {
    LuxuryRibbonGlassTitle = GroupOperator {
      Inputs = ordered() {
        MainInput1 = InstanceInput { SourceOp = "Merge_MidBack", Source = "Background" },
        KickerText = InstanceInput { SourceOp = "Text_Kicker", Source = "StyledText", Name = "Subtítulo Sans" },
        HeroText = InstanceInput { SourceOp = "Text_Hero", Source = "StyledText", Name = "Palabra Clave Serif" },
        CobaltColor = InstanceInput { SourceOp = "Text_Hero", Source = "Red1", ControlGroup = 1, Name = "Color Azul Cobalto" },
        GlowGain = InstanceInput { SourceOp = "RibbonGlow", Source = "Gain", Default = 2.2, Name = "Intensidad Bloom Cian" },
        GlassBlur = InstanceInput { SourceOp = "GlassBlurNode", Source = "XBlurSize", Default = 16.0, Name = "Desenfoque Vidrio" },
      },
      Outputs = {
        MainOutput1 = InstanceOutput { SourceOp = "KeyStretcher1", Source = "Output" },
      },
      Tools = ordered() {
        -- Nodos internos: Text_Kicker (Inter Medium), Text_Hero (Playfair Display Italic),
        -- RibbonGlow (SoftGlow Threshold=0.35, GlowSize=18, Gain=2.2),
        -- GlassBlurNode (Blur XBlurSize=16), Merge_MidBack, Merge_FG_Front
        KeyStretcher1 = KeyStretcher {
          Inputs = {
            SourceStart = Input { Value = 0 },
            SourceEnd = Input { Value = 150 },
            StretchStart = Input { Value = 28 },
            StretchEnd = Input { Value = 128 },
            Input = Input { SourceOp = "Merge_FG_Front", Source = "Output" },
          },
        },
      },
    },
  },
}
```

- **Curvas en `Spline`**: Selecciona los keyframes de entrada de tarjetas (`Glass_Toggle`, `GoogleSearch`, `ChatCard`), pulsa `F` (*Flatten*) y abre `T` (*Ease In/Out*) configurando `Ease In = 85%`, `Ease Out = 15%` para emular exactamente `cubic-bezier(0.16, 1, 0.3, 1)` (`expo.out`).
- **Anillo 3D en Fusion**: Conecta `Text+` → `ImagePlane3D` → `Bender3D` (`Amount = 1.0`, `Angle = 360°`, `Axis = Y`) → `Transform3D` (`Rotation.Y` lineal `4.5°/frame`) y utiliza un `ImagePlane3D` alimentado por `MagicMask1` como oclusor Z dentro de `Renderer3D` (`Enable Z-Buffer`).

---

## 5. Receta en Adobe After Effects (Capas, Speed Graph y Expresiones)

### 5.1 Stack de Capas (De Arriba a Abajo)

1. **`UI_GLASS_FRONT` (Precomp)**:
   - Tarjetas glassmórficas oscuras (`#090B0F` al `88%`, borde `1.5 px` blanco al `20%`) y claras (`#F8FAFC` al `94%`).
   - Debajo de cada tarjeta, una `Adjustment Layer` con `Gaussian Blur (28 px)` recortada por `Alpha Matte` de la forma redondeada para producir vidrio esmerilado real sobre el presentador.
2. **`RIBBON_FRONT` & `ORBIT_TEXT_FRONT` (3D / Shape Layers)**:
   - Anillo tipográfico con **`CC Cylinder`** (`Radius = 420`, `Render = Outside` aquí; capa gemela con `Render = Inside` en el plano posterior debajo del sujeto).
   - Cinta luminosa con `Shape Layer` + `Trim Paths` (`Start/End`) + doble trazo (`#38BDF8` 44 px + `#F8FAFC` 6 px) + **`Deep Glow`** (o `Glow` nativo: `Threshold 38%`, `Radius 48`, `Intensity 1.7`).
3. **`SUBJECT_ROTO_PULSE` (F:0007–F:0009)**:
   - Duplicado de `SUBJECT_ROTO` con efecto `Fill (#F8FAFC)` + `Glow (Radius 24)` y `Opacity` animada `0% (F6) → 100% (F8) → 0% (F10)`.
4. **`SUBJECT_ROTO`**:
   - **`Roto Brush 3.0`** (*Feather* `2 px`, *Shift Edge* `-8%`, *Decontaminate Edge Colors* `40%`).
5. **`RIBBON_BACK` & `ORBIT_TEXT_BACK`**:
   - Mitad trasera de la cinta (`Trim Paths` sincronizado con adelanto de `2f`) y `CC Cylinder` (`Render = Inside`).
6. **`CHART_AREA_BEHIND` & `PROGRESS_ARC_BEHIND`**:
   - `Shape Layer` polilínea + `Trim Paths` (`End: 0% → 100%`, `18f`) + capa de relleno con degradado vertical (`Linear Ramp` `#38BDF8 → #090B0F` al `0%`).
7. **`TITLES_BEHIND_SUBJECT` (Precomp)**:
   - Titulares dual-font (`Inter Medium` `#F8FAFC` + `Playfair Display Italic` `#1D4ED8` + `Outer Glow` `#60A5FA` `18 px`).
8. **`BG_PENTHOUSE_GRADE`**:
   - Clip original + `Lumetri Color` (*Temperature* `-14`, *Shadows* tintados hacia `#0F1E36`, *Exposure* `-0.25`, *Vignette* `-1.4`).

### 5.2 Influencias del `Speed Graph` y Expresiones Listas para Producción

- **Tarjetas glassmórficas (`Expo Out`)**: *Incoming Velocity* `0%`, *Incoming Influence* `85%`, *Outgoing Influence* `15%`.
- **Titulares detrás del sujeto y píldoras check (`Back Out`)**: *Incoming Influence* `75%` + expresión de rebote elástico amortiguado en `Scale`:

```javascript
// Rebote amortiguado determinista para titulares dual-font y píldoras check
amp = 0.055;
freq = 2.6;
decay = 6.8;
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

```javascript
// Trazado exacto por número de frame en Trim Paths (ej. gráfica F:0235 -> F:0253)
easeOut(time, framesToTime(235), framesToTime(253), 0, 100);
```

```javascript
// Respiración determinista de la esfera blanca en la punta del arco final (sin wiggle aleatorio)
base = 100;
amp = 12;
freq = 1.6;
s = base + amp * Math.sin((time - inPoint) * freq * Math.PI * 2);
[s, s];
```
