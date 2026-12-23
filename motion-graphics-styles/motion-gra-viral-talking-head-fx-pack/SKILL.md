---
name: motion-gra-viral-talking-head-fx-pack
description: >-
  Aplica el estilo visual final del "Pack Viral Talking-Head: Paper Cutout Stop-Motion,
  Revista, Polaroid Escape, Claude 20 FX & VFX" para videos verticales (9:16) y cuadrados (1:1)
  de alto ritmo y retención en HyperFrames + HeyGen (con equivalencias en DaVinci Fusion y AE).
  Actívalo con "/motion-gra-viral-talking-head-fx-pack" cuando el usuario pida efectos virales
  de talking-head con rotoscopia Z-Sandwich: 2.5D Icon Orbit, Polaroid Frame Escape, Growth Curve,
  Paper Cutout Stop-Motion (8-10 fps), Magazine Cover, Chroma Skyline Swap, Snap/Dolly Zoom,
  Liquid Glass, Frame Break 3D, Live Cursor bounding box, Clone Row, Day Dial, Predict Keys iOS,
  Code Body, Post Wall heatmap, Letter Dive, Comment Drop, Layer Explode, Sketch Words,
  Blade Slice, Head Stack, Rack Focus, Banknote, Voice Note pill, Impact Frame anime, Press Front,
  Paper Tear y Blow Away.
---

# Pack Viral Talking-Head: Paper Cutout Stop-Motion, Revista, Polaroid Escape & VFX

Sistema modular de efectos visuales para videos **talking-head verticales (`1080×1920`, `30 fps`)** diseñado para mantener picos de retención cada `1.3–2.5 segundos`. Su lenguaje combina **rotoscopia limpia del hablante en capas de profundidad Z (*Z-Sandwich*)**, collage táctil tipo zine cuantizado a **8–10 fps**, portadas editoriales con masthead trasero, gráficos de crecimiento detrás del sujeto, golpes de cámara con desenfoque radial y micro-interacciones UI sincronizadas al audio.

---

## 1. Galería de Referencia Visual (Qué estilo produce este skill)

![Style Board — Pack Viral Talking-Head: Paper Cutout Stop-Motion, Revista, Polaroid Escape & VFX](./assets/style-board.jpg)

![Demo Renderizado en HyperFrames](./assets/hyperframes-demo-strip.jpg)

### Catálogo de Capturas de Referencia

| Referencia | Efecto Final | Descripción Visual y Arquitectura de Capas |
| :--- | :--- | :--- |
| ![2.5D Icon Orbit](./assets/ref_01_orbit-icons-25d.jpg)<br>`./assets/ref_01_orbit-icons-25d.jpg` | **2.5D Icon Orbit** | Dos anillos elípticos discontinuos inclinados (`±18°`) con 6–7 badges de herramientas orbitando en profundidad 2.5D (`scale: 0.72` detrás del hablante, `scale: 1.12` al frente). |
| ![Polaroid Frame Escape](./assets/ref_02_polaroid-frame-escape.jpg)<br>`./assets/ref_02_polaroid-frame-escape.jpg` | **Polaroid Frame Escape** | Marco blanco tipo polaroid inclinado (`-3.2°`, borde `14px`) sobre fondo negro `#050507`; la cabeza y hombros rotoscopiado rompen limpiamente el borde superior del marco. |
| ![Growth Curve Behind](./assets/ref_03_growth-curve-behind.jpg)<br>`./assets/ref_03_growth-curve-behind.jpg` | **Growth Curve Behind** | Grilla técnica oscura `#090C15` con etiqueta `■ SAMPLE DATA`, curva exponencial SVG `#E55B3C` con relleno degradado y píldora `10× GROWTH` pasando detrás del sujeto recortado. |
| ![Paper Cutout Stop-Motion](./assets/ref_04_paper-cutout-stopmotion.jpg)<br>`./assets/ref_04_paper-cutout-stopmotion.jpg` | **Paper Cutout Stop-Motion** | Fondo rojo bermellón plano `#E03E1A`, recortes geométricos Bauhaus con sombra (estrella negra, círculo azul `#2563EB`, tiras oblicuas) y sujeto con contorno blanco sticker de `14px` animado a `8–10 fps`. |
| ![Magazine Cover Roto](./assets/ref_05_magazine-cover-roto.jpg)<br>`./assets/ref_05_magazine-cover-roto.jpg` | **Magazine Cover Z-Sandwich** | Papel editorial crema `#EDE8DF`, cabecera gigante `#E55B3C` ocluida parcialmente por la coronilla del hablante, titulares laterales, código de barras y sello circular inclinado tras flash de cámara de 2 frames. |
| ![Chroma Skyline Swap](./assets/ref_06_green-screen-skyline.jpg)<br>`./assets/ref_06_green-screen-skyline.jpg` | **Chroma Skyline Swap** | Barrido rápido de 4 frames desde chroma verde `#1CA848` hacia cielo degradado nocturno (`#1426A8 → #C94B38`) y silueta vectorial urbana con ventanas naranjas centelleantes detrás del hablante. |

### Expansión v2 — Pack de 20+1 Efectos Virales de Talking-Head (Estilo Claude / Code-First)

![Style Board — Expansión Claude 20 FX](./assets/claude-20fx-board.jpg)

Además de los 6 beats insignia arriba, este pack integra el catálogo completo de **20+1 micro-efectos de alta cadencia** (`1.0–1.5 s` por efecto, ideal para reels educativos, demos IA y listas rápidas). Especificación completa frame por frame, código HyperFrames HTML/SVG/GSAP y equivalencias Fusion/AE en **[`./references/claude-20-fx-catalog.md`](./references/claude-20-fx-catalog.md)**:

| Ref / Grupo | Efectos Incluidos (con Receta Completa en `references/claude-20-fx-catalog.md`) |
| :--- | :--- |
| ![Live Cursor](./assets/ref_07_claude-live-cursor.jpg)<br>**Interacción & UI (6)** | `01 Live Cursor` (caja de selección Figma `W×H` + 8 handles + cursor con etiqueta moviendo al hablante) · `04 Predict Keys` (teclado iOS escribiendo con 3 sugerencias en vivo) · `+ Comment Drop` (tarjetas de comentarios entrando sobre la cabeza) · `12 Head Stack` (píldoras apilándose sobre la cabeza) · `15 Voice Note` ([ver ref](./assets/ref_09_claude-voice-note.jpg) — píldora de audio con waveform viva) · `06 Code Body` (código fuente scrolleando tras la silueta rotoscopeada) |
| ![Post Wall](./assets/ref_08_claude-post-wall.jpg)<br>**Rotoscopia Z & Cámara (9)** | `02 Clone Row` (6 clones rotoscopeados hablando en fila trasera) · `03 Day Dial` (dial radial girando desde la cabeza como eje) · `05 Orbit Ring` (anillo 3D de texto pasando detrás y delante de la cabeza) · `07 Post Wall` (mosaico estilo GitHub heatmap `DAY 564 · 1,711 POSTS` detrás del hablante) · `08 Letter Dive` (cámara entrando por hueco de letra gigante) · `09 Layer Explode` (hojas Z explotadas en 3D + onda de audio) · `11 Blade Slice` (línea blanca fina que corta al sujeto en dos mitades vivas) · `13 Rack Focus` (clean plate se desenfoca mientras el sujeto sigue nítido) · `17 Dolly Zoom` |
| ![The Daily Reel](./assets/ref_10_claude-daily-reel.jpg)<br>**Editorial, Gráfica & VFX (6)** | `10 Sketch Words` (palabras dibujadas a lápiz con `stroke-dashoffset`) · `14 Banknote` (retrato grabado tipo billete en vivo + cifra protagonista) · `16 Impact Frame` (fotograma anime B&N de alto contraste con líneas de velocidad) · `18 Press Front` (primera plana de periódico halftone *The Daily Reel*) · `19 Paper Tear` (rasgado físico de papel) · `20 Blow Away` (desintegración en partículas del sujeto) |

### Paleta Cromática Base

| Token CSS | Hex | Rol Visual |
| :--- | :--- | :--- |
| `--bg-grid` | `#090C15` | Fondo técnico oscuro para *Growth Curve*, *Phone Mockup* y *Chat Takeover* |
| `--accent-coral` | `#E55B3C` | Curva exponencial, masthead editorial, píldoras `10× GROWTH`, checks y borde del *Zoom Portal* |
| `--bg-paper-red` | `#E03E1A` | Fondo bermellón saturado del collage *Paper Cutout Stop-Motion* |
| `--bg-editorial` | `#EDE8DF` | Cartulina editorial crema de *Magazine Cover* y tarjetas UI cálidas |
| `--accent-cobalt` | `#2563EB` | Círculo geométrico Bauhaus, cielo nocturno del *Skyline Swap* y acentos de contraste frío |

---

## 2. Cuándo Usar Este Estilo y Requisitos de Stack (HyperFrames + HeyGen)

### Cuándo activarlo
- **Reels, Shorts y TikToks educativos, tech, IA, negocios o lanzamientos** con un presentador a cámara (`9:16`) que necesiten cambios visuales de alto impacto cada 1.5–2.5 s.
- Explicaciones de métricas (*Growth Curve*), listas rápidas (*Checklist Pop*, *Headline Storm*), énfasis dramáticos (*Snap Zoom*, *Dolly Zoom*, *Frame Break*) y rupturas editoriales (*Paper Cutout*, *Magazine Cover*, *Polaroid Frame Escape*).

### Matriz de Capacidades por Stack

| Efecto / Necesidad | Ruta Principal: **HyperFrames + HeyGen (100% Nativo)** | Cuándo Escalar a Skills Complementarios |
| :--- | :--- | :--- |
| **Rotoscopia + Clean Plate** (*Polaroid Escape, Growth Curve, Paper Cutout, Dolly Zoom, Magazine Cover, Skyline*) | `npx hyperframes remove-background --quality best --background-output plate.webm` (separa alfa del hablante + fondo limpio para Dolly Zoom). | **`video_edit_object_separation` (SAM 2)**: usar si hay cabello muy suelto, lentes con reflejos complejos o si se requiere aislar múltiples objetos independientes. |
| **Gráficos vectoriales, Z-Sandwich y Collage** (*Orbit 2.5D, Polaroid, Growth Curve, Paper Cutout, Magazine Cover, Checklist Pop, Headline Storm, Viewfinder, Phone Mockup*) | 100% HTML + CSS + SVG inline + GSAP `fromTo` dentro de `compositions/*.html` con fuentes bundled de HyperFrames. | — (HTML/SVG es más nítido y rápido que video prerrenderizado). |
| **Tratamiento de Footage, Color, Grano y Blur** | `npx hyperframes media-treatment` para looks reales sobre `<video>` (evita filtros CSS costosos en video base); `npx hyperframes media-use generate` para fondos editoriales o B-roll con HeyGen. | **`davinci-resolve-mcp`**: para gradación Log/RAW, MagicMask en 4K o tracking planar/óptico acoplado a movimiento real de cámara. |
| **Subtítulos Palabra por Palabra** | `npx hyperframes transcribe` (timestamps por palabra) + pista `data-track-kind="captions"` con contorno negro grueso y micro-pop. | — |
| **3D Real, Shatter y Refracción Óptica** (*Frame Break 3D, Liquid Glass avanzado, Orbit 3D real*) | En HyperFrames nativo se logran versiones 2.5D/CSS/SVG muy limpias (`clip-path` poligonal, `backdrop-filter` + SVG displacement). | **`video_edit_threejs`**: usar cuando el cliente pida *Frame Break* con fragmentos 3D extruidos con sombreado PBR, refracción shader WebGL real para *Liquid Glass* o órbitas 3D con luz especular. |
| **Foley y SFX Sincronizados** | `npx hyperframes media-use resolve --type sfx` (catálogo HeyGen) + mezcla con `data-volume` / `data-fade-in`. | **`earshot` / `real-sfx`**: usar para sintetizar, rankear o auditar perceptualmente impactos exactos (shutter DSLR, paper rip, glass shatter, punch whooshes). |

---

## 3. Tabla Cuantitativa de Física, Tiempos (Frames @ 30 fps / ms) y Capas

Todas las duraciones corresponden exclusivamente al resultado editado final (`1080×1920`, `30 fps`, `33.33 ms/frame`):

| Efecto | Duración Típica (f / ms) | Stagger / Cadencia | Curva Física (`cubic-bezier` / GSAP) | Blur / Glow / Blend | Profundidad Z (`z-index`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **2.5D Icon Orbit** | `48f / 1600 ms` | Entrada `5f` (`167 ms`); órbita `120°/s` | Entrada `back.out(1.5)`; ángulo `none` (lineal) | Icono trasero: `blur(1px)`, `scale: 0.72`; frontal: `scale: 1.12` | BG Video `1` → Órbita trasera `10` → Sujeto roto `20` → Órbita frontal `30` |
| **Polaroid Frame Escape** | `51f / 1700 ms` | Entrada `6f` (`200 ms`); salida estallido `4f` (`133 ms`) | Entrada `power3.out` (`cubic-bezier(0.22,1,0.36,1)`); salida `expo.in` | Sombra polaroid `0 28px 60px rgba(0,0,0,0.65)` | Fondo `#050507` `1` → Marco polaroid + torso `10` → Cabeza/hombros roto `25` |
| **Snap Zoom (Doble Golpe)** | `68f / 2267 ms` (`5f` por golpe) | Golpe 1 `1.00→1.38→1.35`; Golpe 2 `1.35→1.58→1.55` | Impulso `power4.in` (`2f`); settle `power2.out` (`3f`) | Radial Motion Blur pico `2f` (`blur(6px)` / `Length 0.14`) | Video base `10` (transform-origin `50% 42%`) |
| **Checklist Pop** | `55f / 1833 ms` | `stagger: 5f` (`167 ms`) entre píldoras | `back.out(1.7)` (`cubic-bezier(0.34,1.56,0.64,1)`) | Sombra suave `0 12px 30px rgba(0,0,0,0.22)` | BG Video `1` → Píldoras UI laterales `30` |
| **Headline Storm** | `59f / 1967 ms` | `stagger: 3f` (`100 ms`), 6 cintas inclinadas (`-8°` a `+7°`) | `expo.out` (`cubic-bezier(0.19,1,0.22,1)`) + deriva lineal `900 px/s` | Sombra paralela `0 10px 24px rgba(0,0,0,0.28)` | BG `1` → Cintas traseras `10` → Sujeto roto `20` → Cintas frontales `30` |
| **Zoom Portal** | `72f / 2400 ms` | Apertura `10f`; expansión impacto `6f` (`200 ms`) | Crecimiento `power3.inOut`; impacto `expo.in` | Borde glow naranja `0 0 28px #E55B3C` + zoom blur en últimos `5f` | BG `1` → Aro portal `15` → Clip interior escalando `25` |
| **Growth Curve Behind** | `62f / 2067 ms` | Trazado curva `18f` (`600 ms`); contador `1×→10×` en `14f` | `cubic-bezier(0.4,0,0.2,1)` con aceleración final | Glow SVG `stdDeviation="6"` en línea `#E55B3C` + punto guía blanco | Grilla `#090C15` `1` → Curva SVG + área `10` → Sujeto roto `20` → Pill `10×` `30` |
| **Studio Reveal** | `63f / 2100 ms` | Corte seco `0f`; encendido softbox `9f` (`300 ms`) | `power3.out` (`cubic-bezier(0.22,1,0.36,1)`) | Bloom cálido `0→35px` `#FFF8EC` (`mix-blend-mode: screen`) | Estudio `#141215` `1` → Softboxes `±12°` `10` → Sujeto con rim-light `20` |
| **Paper Cutout Stop-Motion** | `56f / 1867 ms` | Cuantizado estricto a **`8–10 fps`** (`steps(10)`) | Escalonado puro (`steps(N)`) — cero interpolación fluida | Contorno blanco sticker `14px` `#FFFFFF` + drop-shadow duro `8px 10px 0 rgba(0,0,0,0.28)` | Papel `#E03E1A` `1` → Formas geométricas `10` → Sujeto sticker `20` |
| **Dolly Zoom (Contra-Zoom)** | `57f / 1900 ms` | Continuo durante todo el plano | `sine.inOut` (`cubic-bezier(0.37,0,0.63,1)`) | Desenfoque óptico leve en BG (`1.5px`) para separar plano | Clean plate BG (`1.00→1.48`) `1` → Sujeto roto FG (`1.08→0.88`) `20` |
| **Magazine Cover Roto** | `64f / 2133 ms` | Flash cámara `2f` (`67 ms`, `luma ~222`); settle `9f` | `expo.out` desde flash blanco | Grano editorial sutil + sombra sello circular | Papel `#EDE8DF` `1` → Masthead gigante `10` → Sujeto roto `20` → Barcode/Sello `30` |
| **Liquid Glass Sweep** | `40f / 1333 ms` | Barrido diagonal continuo `28f` (`933 ms`) | `power3.out` (`cubic-bezier(0.25,1,0.5,1)`) | `backdrop-filter: blur(14px)` + brillo especular curvo `screen` | BG Video `1` → Lente vidrio líquido `30` |
| **Zoom Through Cut** | `76f / 2533 ms` | Aceleración `6f` (`1.0→3.2`) + flash `1f` + salida `11f` (`1.8→1.0`) | Entrada `expo.in` → Corte flash → Salida `expo.out` | Flash blanco pico `1f` + radial blur pico `5f` | Toma A `10` → Flash overlay `40` → Toma B `10` |
| **Chroma Skyline Swap** | `57f / 1900 ms` | Chroma verde `32f` → Wipe revelador `4f` (`133 ms`) | `power2.out` en barrido horizontal/vertical | Ventanas `#E55B3C` parpadeando en fase determinista | Cielo degradado + Skyline `1` → Chroma wipe `5` → Sujeto roto `20` |
| **Frame Break (Shatter)** | `43f / 1433 ms` | Grietas `4f` (`133 ms`); dispersión `24f` (`800 ms`) | Impulso radial + gravedad (`cubic-bezier(0.11,0,0.5,0)`) | Grietas `#FFFFFF` 3px + sombreado en ~25 fragmentos poligonales | Toma limpia nueva `1` → Fragmentos congelados 3D `20` |
| **Digital Viewfinder Zoom** | `60f / 2000 ms` | 3 saltos digitales (`1.0× → 1.6× → 2.6×`), rampa `4f` | `power2.out` + cortes rítmicos | Retículas blancas, `REC` rojo parpadeante `2 Hz` | Video base `10` → HUD visor de cámara `30` |
| **Chat / B-Roll / Phone PiP** | `31–75f` | Contracción clip `6–8f` (`200–267 ms`, `scale: 1.0 → 0.31/0.44`) | `expo.out` (`cubic-bezier(0.16,1,0.3,1)`) | Sombra de elevación `0 30px 70px rgba(0,0,0,0.55)` | Fondo `#090C15` `1` → Ventana UI / Chasis móvil `20` → Video PiP `25` |
| **Word-by-Word Pop Captions** | `3f / 100 ms` por palabra | 1 palabra por golpe vocal (`y ≈ 84%`) | `scale: 0.84 → 1.06 → 1.00` (`back.out(1.8)`) | Contorno negro `-webkit-text-stroke: 14px #000`, `paint-order: stroke fill` | Capa superior `50` (siempre dentro de zona segura 80%) |

---

## 4. Anatomía Frame por Frame de los Efectos Clave

### A. Polaroid Frame Escape (`51f / 1700 ms`)
1. **Anticipación (`f00–f02`)**: Corte a fondo negro profundo `#050507`; la máscara del encuadre polaroid inicia escalada a `1.04` sin inclinación.
2. **Impulso (`f02–f08`)**: El marco blanco (`border: 14px #FFF`) contrae de `1.04 → 0.84` mientras rota `0° → -3.2°` (`expo.out`); simultáneamente se activa la capa rotoscopiada del hablante encima del marco (`z-index: 25`).
3. **Pico / Separación Z (`f08–f12`)**: La cabeza y hombros del sujeto sobresalen ~28% por encima del borde superior blanco del marco, generando el efecto 3D de ruptura de plano.
4. **Settle / Flotación (`f12–f45`)**: Micro-deriva vertical suave (`±6px`) y rotación sutil (`-3.2° → -2.6°`) manteniendo legibilidad absoluta del rostro y la caption dentro del marco.
5. **Salida (`f46–f50`)**: Expansión brusca (`0.84 → 1.02`, `rotate: -3.2° → 0°`, `expo.in`) que empalma limpiamente con el primer golpe de *Snap Zoom* o el siguiente plano.

### B. Growth Curve Behind (`62f / 2067 ms`)
1. **Anticipación (`f00–f02`)**: Aparición instantánea de la grilla técnica `#090C15` (`z-index: 1`) y etiqueta `■ SAMPLE DATA` detrás del hablante recortado (`z-index: 20`).
2. **Impulso (`f02–f20`)**: El trazado SVG `#E55B3C` se dibuja de izquierda a derecha mediante `strokeDashoffset` pasando detrás de los hombros del hablante, acompañado por el área degradada y el punto luminoso blanco.
3. **Pico de Velocidad + Glow (`f14–f22`)**: En el último 30% del recorrido, la pendiente se vuelve exponencial rumbo a la esquina superior derecha; el glow del punto blanco aumenta y dispara la píldora `10× GROWTH`.
4. **Overshoot / Settle (`f20–f28`)**: La píldora naranja entra con `back.out(1.6)` (`scale: 0.72 → 1.05 → 1.00`) mientras el contador llega a `10×`.
5. **Hold & Salida (`f28–f61`)**: Respiración luminosa sutil sobre el pico de la curva hasta el corte seco al siguiente beat.

### C. Paper Cutout Stop-Motion (`56f / 1867 ms`)
1. **Anticipación (`f00`)**: Corte seco (*hard cut*) de alta energía cromática hacia rojo bermellón `#E03E1A` (`hist_diff > 0.95`).
2. **Impulso (`f00–f06`)**: Las figuras geométricas (estrella negra, círculo azul `#2563EB`, tiras blanca y negra) entran en pasos bruscos (`steps(2)`) mientras el sujeto adquiere contorno blanco sticker de `14px`.
3. **Cadencia Stop-Motion (`f06–f50`)**: Todo el conjunto (figuras + silueta con borde blanco) oscila en posición (`±8px`) y rotación (`±3.5°`) estrictamente cuantizado a **`8–10 fps`** (`ease: "steps(10)"`). Ningún elemento interpola suavemente a 30 fps.
4. **Settle / Contraste Táctil**: Sombras paralelas duras (`rgba(0,0,0,0.28)`) anclan visualmente cada recorte como cartulina física sobre papel.
5. **Salida (`f51–f55`)**: Corte seco o barrido de recorte hacia *Dolly Zoom* o *Magazine Cover*.

### D. Magazine Cover Z-Sandwich (`64f / 2133 ms`)
1. **Anticipación + Flash (`f00–f02`)**: Destello blanco de obturador DSLR (`opacity: 0.92 → 0`, `luma ≈ 222`) en 2 frames exactos que enmascara el cambio total de mundo visual.
2. **Impulso (`f02–f10`)**: Revelado inmediato del papel crema `#EDE8DF`, el masthead naranja gigante detrás de la cabeza (`z-index: 10`), y el sujeto rotoscopiado al frente (`z-index: 20`) ocluyendo el centro de las letras.
3. **Pico + Asentamiento Tipográfico (`f04–f14`)**: Titulares laterales (`COVER STORY`, `INSIDE`), código de barras inferior izquierdo y sello circular inclinado (`-12°`) entran con `expo.out` y micro-rebote en el sello (`scale: 0.7 → 1.06 → 1.00`).
4. **Settle Editorial (`f14–f60`)**: Composición serena de portada de revista con micro-escala imperceptible (`1.00 → 1.015`) que da vida sin distraer del mensaje hablado.
5. **Salida (`f60–f63`)**: Barrido *Liquid Glass* o corte limpio al siguiente plano.

### E. Snap Zoom & Zoom Through Cut (`68–76f`)
1. **Anticipación (`f00–f03`)**: Plano estable preparando el acento vocal.
2. **Impulso (`f04–f06`)**: Aceleración violenta de escala (`1.00 → 1.38` en `2f` para *Snap Zoom*; `1.00 → 3.20` en `6f` para *Zoom Through Cut*).
3. **Pico de Velocidad + Blur/Flash (`f05–f07`)**: Desenfoque radial (`Directional / Radial Blur`) exactamente en los 2 frames de velocidad máxima; en *Zoom Through Cut*, suma un flash blanco de 1 frame en el punto de corte entre Toma A y Toma B.
4. **Overshoot / Settle (`f07–f11`)**: Micro-retroceso de `-0.03` (`1.38 → 1.35`) en `3–4f` con `power2.out`, recuperando nitidez total al instante.
5. **Salida**: Segundo golpe acumulativo (`1.35 → 1.58 → 1.55`) o corte de retorno a `1.00`.

---

## 5. Flujo Paso a Paso en HyperFrames + HeyGen (Ruta Principal)

### Paso 1: Preparar media, rotoscopia, clean plate y transcripción

```bash
# 1. Crear proyecto base (si aún no existe)
npx hyperframes init mi-talking-head --skip-skills --skill=hyperframes

# 2. Extraer sujeto con canal alfa + fondo limpio (clean plate) para Z-Sandwich y Dolly Zoom
npx hyperframes remove-background assets/talking-head.mp4 \
  --quality best \
  --output assets/subject-cutout.webm \
  --background-output assets/clean-plate.webm

# 3. Transcribir con timestamps exactos por palabra para Word-by-Word Pop Captions
npx hyperframes transcribe assets/talking-head.mp4 --json > assets/transcript.json

# 4. Aplicar look/color/grano sobre el footage real (nunca CSS filters sobre <video>)
npx hyperframes media-treatment assets/talking-head.mp4 \
  --intent "clean punchy creator studio contrast with natural skin tones"

# 5. (Opcional) Generar fondos estilizados o SFX con HeyGen
npx hyperframes media-use generate --type image --intent "editorial cream magazine paper grain texture" --project .
npx hyperframes media-use resolve --type sfx --intent "dslr camera shutter flash pop" --project .
```

### Paso 2: Arquitectura de Proyecto (`index.html` + `compositions/*.html`)

Sigue estrictamente el contrato de HyperFrames para render determinista y edición directa en la app de escritorio:

1. **`index.html` (Raíz `1080×1920`, `30 fps`)**:
   - Declara variables editables en `<html data-composition-variables='[...]'>` (colores de paleta, masthead de revista, etiqueta `10× GROWTH`, textos de titulares).
   - Monta las pistas de `<video>` (con `data-has-audio="true"` en la pista principal y `muted` en la pista `subject-cutout.webm`) y los hosts de escenas gráficas (`data-track-kind="graphics"` y `data-track-kind="captions"`).
   - Registra `window.__timelines["main"] = gsap.timeline({ paused: true })`.
2. **`compositions/<escena>.html` (Sub-composiciones en `<template>`)**:
   - Todo el `<style>`, `<div id="root" data-composition-id="...">` y `<script>` viven dentro de `<template>...</template>`.
   - Usa **únicamente fuentes bundled** (`Inter`, `Montserrat`, `Outfit`, `Oswald`, `Playfair Display`, `EB Garamond`, `Space Mono`, `JetBrains Mono`, `Archivo Black`).
   - **Cero `transform` en CSS** sobre nodos animados con GSAP; declara estado inicial y final con `tl.fromTo(...)` o `tl.set(...)` dentro del timeline.
   - **Cero `Math.random()`, `Date.now()` o `repeat: -1`**: toda oscilación stop-motion usa keyframes deterministas con `ease: "steps(N)"`.
   - Marca capas decorativas o superposiciones intencionales del Z-Sandwich con `data-layout-ignore` o `data-layout-allow-overlap` para que `npx hyperframes check --json` valide los textos primarios sin falsos positivos.

### Paso 3: Proyecto Ejecutable Incluido (Demo 4 Beats en 5.0 s)

Este skill incluye una composición vertical completa `1080×1920` de `5.0 s` (`30 fps`) que implementa los 4 beats insignia (*Polaroid Frame Escape + 2.5D Orbit*, *Growth Curve Z-Sandwich*, *Paper Cutout Stop-Motion* y *Magazine Cover Editorial*) listos para previsualizar, editar variables o renderizar:

- Entrada principal: [examples/hyperframes-example/index.html](./examples/hyperframes-example/index.html)
- Escena de 4 beats: [examples/hyperframes-example/compositions/demo.html](./examples/hyperframes-example/compositions/demo.html)

```bash
cd examples/hyperframes-example

# Validar contrato, layout y contraste (0 errores)
npx hyperframes check --no-craft --json

# Inspeccionar los 4 beats asentados (t = 0.6s, 1.8s, 3.2s, 4.5s)
npx hyperframes snapshot --at 0.6,1.8,3.2,4.5

# Abrir vista previa interactiva en vivo
npx hyperframes preview

# Renderizar MP4 final 1080x1920 @ 30fps
npx hyperframes render --quality delivery -o out.mp4
```

---

## 6. Equivalencia Rápida en DaVinci Resolve Fusion y After Effects

- **DaVinci Resolve Fusion (`1080×1920 @ 30fps`)**:
  - Divide `MediaIn1` en dos ramas: **BG** (`Transform` + `DirectionalBlur` tipo *Zoom*) y **FG Cutout** (`MagicMask` Quality: *Better*).
  - Para **Paper Cutout**, conecta la salida alfa de `MagicMask` a `ErodeDilate` (`Amount: 0.015`) multiplicada por un `Background` blanco (`#FFFFFF`) debajo del sujeto + `TimeStretcher` / `StopMotion` cuantizado a `10 fps`.
  - Para **2.5D Icon Orbit**, coloca 6–7 `ImagePlane3D` orbitando en `Merge3D` alrededor del sujeto central y procesa con `Camera3D` + `Renderer3D` (Depth Blur activo).
  - Para **Dolly Zoom**, enlaza `Transform_BG.Size` (`1.00 → 1.48`) inversamente a `Transform_FG.Size` (`1.08 → 0.88`). Empaqueta cada efecto en un `GroupOperator` con `InstanceInput` y `KeyStretcher` al final.
- **Adobe After Effects (`1080×1920 @ 30fps`)**:
  - Usa **Roto Brush 3.0** (`Feather: 3px`, `Shift Edge: -5%`) en una capa `Subject_Cutout` para los beats de sándwich Z.
  - Aplica `Layer Style → Stroke` (`14px`, `#FFFFFF`, `Outside`) + `Adjustment Layer` con `Posterize Time (10)` para *Paper Cutout*.
  - En *Speed Graph*, configura manijas `85% Incoming / 15% Outgoing` para entradas elásticas UI y `CC Radial Fast Blur` (`0 → 45 → 0` en 3 frames) para *Snap Zoom*.
  - Usa `Shatter` (`Pattern: Glass`, `Repetitions: 22`) sobre un `Freeze Frame` para *Frame Break*.

Para la tabla forense completa por efecto, recetas multi-escena completas de HyperFrames, nodos exactos de Fusion y expresiones completas de After Effects, consulta [references/forensic-breakdown-and-recipes.md](./references/forensic-breakdown-and-recipes.md).

---

## 7. Diseño Sonoro (SFX), Anti-Patrones y Checklist de QA Visual

### Mapa de Foley y SFX por Efecto
- **Base musical**: Electrónica minimalista rítmica (`115–120 BPM`) en ducking (`-14 dB` bajo voz).
- **2.5D Icon Orbit**: *Soft whoosh* de entrada + zumbido aéreo sutil.
- **Polaroid Frame Escape**: *Cardboard snap / lock* al inclinar el marco + *bass thump* en el estallido de salida.
- **Snap Zoom / Zoom Through Cut**: *Whip whoosh* agudo exactamente en los 2 frames de blur radial pico.
- **Growth Curve**: *Digital rising shimmer* sincronizado al trazo + *pop chime* al aparecer `10× GROWTH`.
- **Paper Cutout Stop-Motion**: *Paper rip / crinkle* seco en el corte de entrada (`f00`).
- **Dolly Zoom**: *Sub-bass pitch bend / sci-fi riser* continuo durante los `57f` de contra-zoom.
- **Magazine Cover**: *DSLR camera shutter + flash pop* clavado en el frame exacto del flash blanco.
- **Chroma Skyline Swap**: *Digital key-blip* en el barrido de 4 frames.
- **Frame Break**: *Glass shatter* nítido sincronizado con el nacimiento de las grietas blancas.
- **Checklist Pop / Captions**: Micro *UI pops* melódicos ascendentes sincronizados a cada píldora.

### Anti-Patrones Prohibidos
- **Nunca interpolar fluido el Paper Cutout**: si el collage rojo se mueve suave a 30 fps pierde el alma táctil de stop-motion; cuantiza siempre a `8–10 fps` (`steps()`).
- **Nunca aplicar filtros CSS de color/blur sobre `<video>` en HyperFrames**: usa `npx hyperframes media-treatment` para footage real y reserva CSS/SVG filters para capas vectoriales.
- **Nunca omitir el Z-Sandwich en Growth Curve o Magazine Cover**: si la curva o el masthead tapan la cara del hablante en lugar de pasar detrás, el efecto se siente plano y amateur.
- **Nunca mezclar CSS `transform` con GSAP `fromTo`**: provoca conflictos de matriz y falla el linter `gsap_css_transform_conflict`.
- **Nunca dejar captions sin contorno ni fuera de zona segura**: mantén subtítulos dentro del 80% seguro (`y ≤ 1580px`) y con alto contraste sobre cualquier fondo.

### Checklist de QA Visual (Pre-Render)
- [ ] `npx hyperframes check --no-craft --json` devuelve **0 errores** (sin conflictos GSAP/CSS, sin fuentes faltantes, sin textos primarios con bajo contraste).
- [ ] En `Polaroid Frame Escape`, la cabeza del hablante rompe limpiamente por encima del borde superior blanco sin halo oscuro ni recorte duro.
- [ ] En `Growth Curve`, la curva `#E55B3C` pasa detrás del hablante y apunta limpiamente hacia la píldora `10× GROWTH`.
- [ ] En `Paper Cutout`, el contorno blanco sticker (`14px`) es continuo y todo el beat respeta cadencia `8–10 fps`.
- [ ] En `Magazine Cover`, el flash dura exactamente 2 frames y el masthead queda detrás de la coronilla sin comprometer la legibilidad del título ni los titulares laterales.
- [ ] Los snapshots en los puntos asentados de cada beat se ven como piezas terminadas de agencia (sin fades a medias ni frames negros).

---

**Documentación técnica profunda y recetas completas**: [references/forensic-breakdown-and-recipes.md](./references/forensic-breakdown-and-recipes.md)
---

## Personalización de Marca, Tipografía y Sonorización Real (+5.25M SFX)

> [!IMPORTANT]
> **Paleta 100% Personalizable por Marca:** Los códigos Hex mostrados en la galería provienen del video de referencia original y sirven **solo como punto de partida**. Cuando apliques este skill con la carpeta de marca de un cliente, reemplaza SIEMPRE las variables `data-composition-variables` y `:root` (`--brandBg`, `--brandSurface`, `--brandAccent`, `--brandInk`) por los colores exactos de la marca manteniendo intactas las curvas físicas, tiempos en frames y arquitectura de efectos.

- **Tipografía sin límites en HyperFrames:** Puedes usar cualquiera de las **17 fuentes bundled** por nombre directo (`Inter`, `Montserrat`, `Outfit`, `Nunito`, `Poppins`, `Roboto`, `Open Sans`, `Lato`, `Archivo Black`, `Oswald`, `League Gothic`, `Playfair Display`, `EB Garamond`, `JetBrains Mono`, `Space Mono`, `IBM Plex Mono`, `Source Code Pro`) **o cualquier tipografía corporativa/custom** (`.woff2`, `.ttf`, `.otf`) colocándola en `assets/fonts/` del proyecto y declarándola con `@font-face { font-family: 'MiMarca'; src: url('assets/fonts/MiMarca-Bold.woff2') format('woff2'); }`.
- **Pipeline de Sonido Real (+5.25 millones de SFX en Openverse + `earshot` + `real-sfx`):** Una vez renderizado tu clip de HyperFrames (`.mp4`), activa el skill **`video_edit_sound_effects`** para sonorizarlo con grabaciones reales (nunca beeps sintetizados):
  1. Busca 3–6 candidatos reales por cada golpe/transición/UI en Openverse (`openverse_fetch.py`, >5.25M audios CC0/CC-BY sin registro).
  2. Evalúa y recorta el mejor candidato con el MCP **`earshot`** (`rank`, `find`, `realness`).
  3. Coloca cada SFX al frame exacto y mezcla con música/voz (`-16 LUFS`, ducking automático) mediante **`real-sfx`** (`from_hyperframes.py` / `from_cues.py` → `mix.py` → `critique.py`).
