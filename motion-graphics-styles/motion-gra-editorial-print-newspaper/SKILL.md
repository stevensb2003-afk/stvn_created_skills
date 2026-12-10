---
name: motion-gra-editorial-print-newspaper
description: >-
  Diseño y dirección de motion graphics en estilo Editorial Impreso, Periódico Halftone,
  Guion de Cine y Collage Táctil (editorial print, halftone broadsheet newspaper, film intertitle,
  screenplay highlight, 3D layer explode, serif word stamp behind subject, storyboard fan deck,
  ASCII code silhouette y paper tear reveal) para video vertical 9:16 y horizontal 16:9 usando
  HyperFrames + HeyGen como ruta principal, con equivalencias en DaVinci Resolve Fusion y
  After Effects. Actívalo cuando el usuario pida estética de prensa impresa, periódico halftone,
  tipografía serif monumental detrás de persona recortada, intertítulos crema estilo cine,
  hojas de guion con subrayado, tarjetas storyboard en abanico, silueta de código ASCII o
  transiciones físicas de rasgado de papel, o al invocar "/motion-gra-editorial-print-newspaper".
---

# Editorial Impreso, Periódico Halftone, Guion de Cine y Collage Táctil

Sistema completo de dirección de arte, física de movimiento y producción para construir videos con estética **editorial impresa y táctil**: paleta de tinta verde bosque (`#112419`) y papel crema de archivo (`#EFECE1`), tipografía serif monumental detrás del sujeto recortado, planos isométricos 3D, intertítulos cinematográficos, tarjetas de storyboard en abanico, siluetas rellenas de código ASCII y portadas de periódico *halftone* con rasgado físico de papel.

---

## 1. Galería de Referencia Visual (Estilo del Video Final)

![Style Board — Editorial Impreso, Periódico Halftone, Guion de Cine y Collage Táctil](./assets/style-board.jpg)

![Demo Renderizado en HyperFrames](./assets/hyperframes-demo-strip.jpg)

### Capturas Individuales de Referencia

| Referencia | Efecto Editorial Final | Uso Narrativo Típico |
| :--- | :--- | :--- |
| ![3D Layer Explode](./assets/ref_01_layer-explode-3d.jpg)<br>`./assets/ref_01_layer-explode-3d.jpg` | **3D Layer Explode** — Planos isométricos apilados (`BG / TYPE / SUBJECT / GRAPHIC / SOUND`) colapsando al encuadre plano | Apertura de alto impacto que descompone visualmente las capas de una idea o escena |
| ![Word Stamp Serif](./assets/ref_02_word-stamp-serif.jpg)<br>`./assets/ref_02_word-stamp-serif.jpg` | **Word Stamp Serif** — Tipografía serif monumental estampada detrás de la cabeza y hombros del sujeto recortado | Énfasis de palabra clave en talking-head con profundidad espacial Z real |
| ![Cream Intertitle](./assets/ref_03_cream-intertitle.jpg)<br>`./assets/ref_03_cream-intertitle.jpg` | **Intertítulo Editorial Crema** — Pantalla completa de papel crema con timecode monospace, serif clásica y transición *Dive* | Separación de capítulos, pausas rítmicas cinematográficas y cambios de tema |
| ![Storyboard Fan Deck](./assets/ref_04_storyboard-deck.jpg)<br>`./assets/ref_04_storyboard-deck.jpg` | **Storyboard Fan Deck** — Cartas editoriales verticales repartidas en abanico con rebote elástico | Resumen visual de 3–4 pasos, catálogo de escenas o comparación de conceptos |
| ![Code Body Silhouette](./assets/ref_05_code-body-silhouette.jpg)<br>`./assets/ref_05_code-body-silhouette.jpg` | **Code Body Silhouette** — Silueta humana rellena de código ASCII/monospace coloreado por mapa de luminancia | Momentos técnicos, revelación de arquitectura, automatización o narrativa dev/AI |
| ![Newspaper Paper Tear](./assets/ref_06_newspaper-paper-tear.jpg)<br>`./assets/ref_06_newspaper-paper-tear.jpg` | **Press Front + Paper Tear** — Portada de periódico crema con retrato *halftone* vivo y rasgado físico de papel | Clímax editorial, titulares de impacto, noticias de industria y cierre táctil |

### Sistema Cromático y Tipográfico Base

| Token | Hex | Rol Visual | Contraste / Regla de Uso |
| :--- | :--- | :--- | :--- |
| **Verde Bosque Tinta** | `#112419` | Fondo de estudio editorial, tinta principal sobre papel crema | Contraste **13.5:1** frente a `#EFECE1` (WCAG AAA) |
| **Papel Crema Archivo** | `#EFECE1` | Intertítulos, hoja de guion, tarjetas storyboard, portada de periódico, tipografía gigante sobre oscuro | Nunca usar blanco `#FFFFFF` puro como papel; mantener calidez orgánica |
| **Verde Esmeralda Oscuro** | `#1B3B2B` | Superficies elevadas, marcos de intertítulo mudo, zonas de *drop* y viñetas de estudio | Usar con texto `#EFECE1` o `#C8A96B` (contraste ≥ 5.4:1) |
| **Dorado Arena Impreso** | `#C8A96B` | Filetes divisorios, *bounding box* de cursor, subrayador de guion, acentos y etiquetas sobre oscuro | Usar como texto **solo** sobre fondos oscuros (`#112419` / `#1B3B2B`); sobre crema reservar para líneas y bordes |
| **Negro Tinta Carbón** | `#141414` | Cuerpo de columnas de periódico, filetes dobles de cabecera, texto de guion monospace | Contraste **15.8:1** sobre `#EFECE1` |

**Emparejamiento tipográfico (fuentes bundled de HyperFrames):**
- **Display Editorial / Cabecera / Word Stamp:** `Playfair Display` (700 / 900, normal e itálica)
- **Cuerpo Impreso / Columnas / Subtítulos Narrativos:** `EB Garamond` (400 / 600 / itálica)
- **Timecodes / Guion / Código ASCII / Readouts:** `Space Mono` y `JetBrains Mono` (400 / 700)
- **Micro-UI Táctil / Etiquetas:** `Inter` (500 / 700)

---

## 2. Cuándo Usar Este Estilo y Requisitos de Stack (HyperFrames + HeyGen)

### Cuándo activarlo
- Reels editoriales, ensayos visuales, storytelling de tecnología/negocios, lanzamientos culturales o cápsulas explicativas con presentador en cámara que necesiten **autoridad de revista impresa + dinamismo táctil**.
- Piezas de 5 a 60 segundos con ritmo rápido (beats cada `0.9s – 1.5s`) donde la voz guía golpes tipográficos detrás del sujeto, cortes secos a papel crema y transiciones físicas.

### Matriz de Capacidades del Stack Principal (HyperFrames + HeyGen)

| Capacidad / Efecto | Ruta Nativa HyperFrames + HeyGen (100% código + CLI) | Cuándo escalar a Skill Especializado |
| :--- | :--- | :--- |
| **Rotoscopia y Sándwich Z** (`Word Stamp`, `Orbit Ring`, `Dolly Zoom`, `Rack Focus`, `Post Wall`) | `npx hyperframes remove-background <in> -o assets/subject-cutout.webm --quality best --background-output assets/bg-plate.webm` (o `--type cutout` con HeyGen) | Usa `video_edit_object_separation` (SAM 2) si hay oclusiones finas (dedos, lentes, utilería) o fondos muy complejos con bajo contraste |
| **Placa Limpia / Avatar / Voz / Texturas** (`Blow Away` clean plate, talking-head) | `npx hyperframes media-use generate --type image\|avatar\|voice\|music` y `npx hyperframes transcribe <file> --engine heygen --json` para timestamps por palabra | — (nativo vía HeyGen en HyperFrames CLI) |
| **Halftone, ASCII y Rack Focus Blur** (`Press Front`, `Code Body`, `Rack Focus`) | `npx hyperframes media-treatment` usando las recetas nativas `Editorial Halftone`, `Two-Ink Editorial Print`, `Procedural ASCII` y propiedades animables `--hf-color-grading-blur`, `--hf-color-grading-ascii`, `--hf-color-grading-dither` | Usa DaVinci Resolve (`Camera Lens Blur` / `Halftone` OFX) si necesitas bokeh anamórfico real con forma de iris poligonal sobre material LOG/HDR |
| **3D Layer Explode, Intertítulos, Storyboard Deck, Guion, Paper Tear** | **100% nativo** en HyperFrames con `GSAP 3.15`, `CSS 3D` (`perspective`, `preserve-3d`), máscaras `SVG clip-path` dentadas y filtros `drop-shadow` | Usa `video_edit_threejs` para cilindros tipográficos 3D reales con iluminación especular (`Orbit Ring`), cámaras orbitales o sistemas de partículas GPU (`Blow Away` a 10,000+ partículas) |
| **Tracking Planar / Óptico Avanzado** | No requerido para planos fijos de estudio | Usa `davinci-resolve-mcp` cuando la cámara tenga movimiento handheld y las capas editoriales deban anclarse a paredes o mesas en movimiento |
| **Diseño Sonoro Táctil (SFX)** | `npx hyperframes media-use resolve --type sfx`, `npx hyperframes beats --json`, `npx hyperframes normalize-audio --lufs=-16 --write` | Usa `earshot` / `real-sfx` para sintetizar, auditar y renderizar SFX foley exactos (rasgado fibroso de papel, ráfaga de cartas, impacto de prensa, clic mecánico) |

---

## 3. Tabla Cuantitativa de Física, Tiempos (`30 fps` / `ms`) y Capas

Mediciones calibradas a `30 fps` (`33.33 ms/frame`) exclusivamente para los efectos del video final editado:

| Efecto Editorial | Duración Total (`f / ms`) | Fase de Impacto / Stagger | Curva Física (`CSS` / `GSAP`) | Blur / Sombra / Modo de Fusión | Profundidad Z (Orden de Pintado) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **3D Layer Explode** | `33 f / 1100 ms` | Colapso en `11 f` (`367 ms`), planos escalonados `ΔZ = 120 px` | `cubic-bezier(0.22, 1, 0.36, 1)` / `power4.out` | Wireframe `1.5 px` crema `rgba(239,236,225,0.55)`, `perspective: 1400px` | `BG (-240)` → `TYPE (-120)` → `SUBJECT (0)` → `GRAPHIC (+120)` → `SOUND (+240)` |
| **Giant Word Stamp Serif** | `32 f / 1067 ms` | Palabra menor `10 f`; golpe mayor `12 f` (`scale 1.18 → 1.0`) | `cubic-bezier(0.16, 1, 0.3, 1)` / `expo.out` | Sin blur en reposo; sombra suave detrás del cutout `drop-shadow(0 18px 28px rgba(0,0,0,0.45))` | `z:10` Estudio → `z:20` Serif `#EFECE1` → `z:30` Sujeto alfa |
| **Live Selection Cursor** | `35 f / 1167 ms` | Aparición box `7 f`; arrastre guiado `24 f`; salida `3 f` | `cubic-bezier(0.45, 0, 0.55, 1)` / `sine.inOut` | Borde `2 px #C8A96B`, 8 handles `10×10 px`, sin blur | `z:10` Estudio → `z:20` Sujeto recortado → `z:30` Bounding Box + Cursor |
| **Cream Film Intertitle** | `18 f / 600 ms` (hasta `36 f / 1200 ms` en demo) | Corte duro `0 f` o wipe `6 f`; reveal título `4–6 f`; regla dorada `8 f` | `cubic-bezier(0.19, 1, 0.22, 1)` / `power4.out` | Grano de papel sutil (`opacity: 0.05`, `mix-blend-mode: multiply`), viñeta cálida | `z:10` Papel `#EFECE1` → `z:20` Marco doble + Timecode + Serif `#112419` |
| **Title Card Dive** | `23 f / 767 ms` | Contracción a marco `5 f` (`scale 1.0 → 0.58`); inmersión `5 f` (`0.58 → 1.05 → 1.0`) | Entrada `expo.out`; inmersión `cubic-bezier(0.7, 0, 0.2, 1)` / `power3.inOut` | Borde biselado `48 px` `#1B3B2B`, sombra difusa `0 32px 64px rgba(17,36,25,0.35)` | `z:10` Papel `#EFECE1` → `z:20` Visor de cámara biselado + Label `DIVE` |
| **3D Orbit Ring** | `34 f / 1133 ms` | Rotación continua `360°` en `28 f` (`933 ms`), inclinación `rotateX: -12°` | `none` (`linear`) en `rotateY`; `power2.out` en opacidad | Mitad trasera `opacity: 0.45` + ligero desenfoque `1.5 px`; mitad frontal nítida `1.0` | `z:10` Estudio → `z:20` Arco trasero (`Z<0`) → `z:30` Sujeto → `z:40` Arco frontal (`Z>0`) |
| **Layered Dolly Zoom** | `32 f / 1067 ms` | Rampa ida `25 f` (`BG 1.0→1.38`, `FG 1.0→0.96`); retorno `3 f` | `cubic-bezier(0.37, 0, 0.63, 1)` / `sine.inOut` | Desplazamiento sutil de punto de fuga `translateY: -24 px` en `BG` | `z:10` Placa de fondo escalada → `z:30` Sujeto con escala compensada |
| **Storyboard Fan Deck** | `41 f / 1367 ms` | Reparto en `10–14 f`, stagger `2–3 f` (`67–100 ms`), arcos `±11°` / `±8°, ±3°` | `cubic-bezier(0.34, 1.56, 0.64, 1)` / `back.out(1.45)` | Sombra proyectada entre cartas `0 22px 44px rgba(0,0,0,0.48)` | `z:10` Estudio → `z:20` Cartas laterales (`-11°`, `+11°`) → `z:30` Carta central hero (`0°`, `scale 1.06`) |
| **Code Body Silhouette** | `38 f / 1267 ms` | Transición por mosaico `5 f`; scroll ASCII `27 f` a `15 fps` escalonados | `steps(1)` / `posterizeTime(15)` en refresco de glifos | Fondo oscurecido `opacity: 0.25`; silueta con luminancia mapeada (`mix-blend-mode: screen` / shader ASCII) | `z:10` Estudio + código tenue → `z:20` Matriz ASCII recortada a alfa del sujeto |
| **Blow Away Particles** | `36 f / 1200 ms` | Desintegración `15 f` (`translateX: 0 → -320 px`); pausa placa vacía `4 f`; reensamblado `12 f` | `cubic-bezier(0.4, 0, 0.2, 1)` / `power2.inOut` + turbulencia direccional `-X` | Desenfoque de movimiento horizontal en partículas salientes | `z:10` Clean Plate (silla vacía) → `z:20` Emisor granular del sujeto |
| **Radial Shockwave** | `29 f / 967 ms` | Expansión `18 f` (`radius: 0% → 145%`); disipación `7 f` | `cubic-bezier(0.12, 0.85, 0.25, 1)` / `expo.out` | Mapa de desplazamiento `45 px` + brillo especular `screen` en borde del anillo | `z:10` Estudio deformado → `z:20` Anillo especular → `z:30` Sujeto intacto |
| **Screenplay Page** | `40 f / 1333 ms` | Entrada hoja `3 f` (`y: +1920→0`, `rot: -1.5°→0°`); subrayador `5 f`; salida `3 f` | Entrada `expo.out`; subrayado `none` (lineal); salida `expo.in` | Resaltador `#C8A96B` / `#E5D29E` con `mix-blend-mode: multiply` sobre tinta negra | `z:10` Estudio → `z:20` Hoja crema + Guion monospace + Barrido marcador |
| **Optical Rack Focus** | `34 f / 1133 ms` | Rampa enfoque `24 f` (`blur 0 → 28 px`, sujeto `scale 1.0 → 1.03`); retorno `6 f` | `cubic-bezier(0.42, 0, 0.58, 1)` / `power2.inOut` | `--hf-color-grading-blur` (0→0.75) o `Camera Lens Blur` `28 px` solo en `BG` | `z:10` Placa desenfocada → `z:30` Sujeto perfectamente nítido |
| **Silent Film Intertitle** | `32 f / 1067 ms` | Hold `18 f` con jitter `±1.2 px @ 12 fps`; apertura *Iris Wipe* `7 f` (`r: 0→1200 px`) | `cubic-bezier(0.65, 0, 0.35, 1)` / `power2.inOut` en máscara circular | Marco doble ornamental `#EFECE1`, grano fílmico sutil `opacity: 0.08` | `z:10` Tarjeta verde `#1B3B2B` → `z:20` Máscara circular revelando estudio |
| **Press Front (Halftone)** | `43 f / 1433 ms` | Impacto seco `2 f` (`scale 1.04 → 1.0`); retrato vivo *halftone* continuo | Corte duro `0 f` + `power2.out` en asentamiento `2 f` | Trama *halftone* gruesa monocroma en el retrato central, papel crema nítido | `z:10` Maqueta de periódico `#EFECE1` → `z:20` Retrato *halftone* + columnas |
| **Paper Tear Reveal** | `29 f / 967 ms` | Grieta inicial `3 f`; desgarro explosivo `5–12 f` (`±95→±580 px`, `±3.8°→±6°`) | `cubic-bezier(0.22, 1, 0.36, 1)` / `power3.out` (desgarro con inercia) | Borde fibroso blanco `#FAF8F2` + `drop-shadow(0 24px 36px rgba(0,0,0,0.65))` | `z:10` Fondo verde bosque `#112419` revelado → `z:20` Mitad izq + Mitad der rasgadas |

---

## 4. Anatomía Frame por Frame de los 6 Efectos Clave

Cada efecto editorial sigue una gramática mecánica de **5 fases** que evita el aspecto genérico de "fade lineal":

### 4.1 3D Layer Explode (Colapso de Planos Isométricos)
1. **Anticipación (`F:0000–F:0009`):** Los 5 planos (`BG`, `TYPE`, `SUBJECT`, `GRAPHIC`, `SOUND`) nacen ya rotados en `rotateY(-28°)`, `scale(0.72)` y separados en `Z` (`-240` a `+240 px`) con finos bordes de registro crema (`1.5 px`).
2. **Impulso (`F:0010–F:0018`):** La capa tipográfica se desliza verticalmente dentro de su propio plano (`translateY: +45 px → 0`) marcando la profundidad entre el texto y el sujeto.
3. **Pico de velocidad (`F:0019–F:0024`):** Toda la pila colapsa al unísono (`rotateY: -28° → -4°`, `translateZ → 0`, `scale: 0.72 → 0.96`) con velocidad máxima en `F:0023` (`mad ≈ 20.5`).
4. **Settle (`F:0025–F:0029`):** Desaceleración suave `power4.out` hasta `rotateY(0°)` y `scale(1.0)` exacto sin rebote artificial.
5. **Salida (`F:0030–F:0032`):** Los bordes wireframe y etiquetas superiores se disuelven en `3 frames`, dejando un cuadro fotográfico limpio.

### 4.2 Giant Word Stamp Serif (Sándwich de Profundidad Z)
1. **Anticipación (`0–2 f`):** El sujeto recortado permanece centrado en primer plano (`z:30`) sobre el fondo oscuro `#112419` (`z:10`).
2. **Impulso (`3–10 f`):** La palabra menor en `EB Garamond` itálica (`"word"`) emerge detrás del hombro izquierdo (`y: +22 px → 0`, `scale: 0.92 → 1.0`, `opacity: 0 → 1`).
3. **Pico de velocidad (`11–18 f`):** La palabra monumental en `Playfair Display` (`"STAMP"`, `250–280 px`) impacta en `z:20` con caída de escala `1.18 → 1.0` (`expo.out`), ocluida limpiamente por cabeza y hombros.
4. **Overshoot / Settle (`19–28 f`):** Asentamiento firme; opcionalmente el marco de selección *Live Cursor* (`#C8A96B`) encuadra la silueta y actualiza el readout en vivo (`507 × 767 px`).
5. **Salida (`29–32 f`):** Limpieza rápida por corte seco a papel crema o barrido vertical (`4 f`).

### 4.3 Cream Film Intertitle & Dive Frame
1. **Anticipación (`0 f`):** Corte seco de alto contraste (o wipe ascendente veloz de `6 f`) que cambia instantáneamente la luminancia global de verde bosque `#112419` a papel crema `#EFECE1`.
2. **Impulso (`2–6 f`):** El timecode monospace (`00:00:01:24`) entra arriba; la línea principal en `Playfair Display` se revela desde una máscara de recorte inferior (`y: +44 px → 0`).
3. **Pico de velocidad (`7–12 f`):** La segunda línea y el filete dorado `#C8A96B` se expanden desde el eje central (`scaleX: 0 → 1`, `power4.out`).
4. **Settle (`13–28 f`):** Lectura limpia con micro-progreso del timecode o indicador sutil (sin congelamiento muerto).
5. **Salida / Dive (`29–36 f`):** Ya sea mediante contracción a marco biselado verde (`scale: 1.0 → 0.58`) seguida de inmersión explosiva (`0.58 → 1.05 → 1.0` en `5 f`), o barrido hacia el siguiente beat.

### 4.4 Storyboard Fan Deck (Abanico Elástico)
1. **Anticipación (`0–2 f`):** Las 3–4 tarjetas editoriales parten apiladas en el borde inferior central (`x: 0`, `y: +420 px`, `scale: 0.72`, `rotation: 0°`).
2. **Impulso (`3–12 f`):** Se disparan en cascada con stagger de `2–3 frames` (`67–100 ms`), abriéndose en abanico lateral (`x: -265 / 0 / +265 px`, `rotation: -11° / 0° / +11°`).
3. **Pico de velocidad (`6–10 f`):** Separación simultánea de sombras proyectadas entre cartas, dando volumen físico de cartulina gruesa.
4. **Overshoot / Settle (`11–28 f`):** La curva `back.out(1.45)` genera un sobre-giro táctil de `~1.8°` antes de posarse, con la tarjeta central elevada (`y: -36 px`, `scale: 1.06`).
5. **Salida (`29–36 f`):** Recogida sincronizada hacia la base (`y: +520 px`, `power3.in`) dando paso al impacto del siguiente corte.

### 4.5 Code Body Silhouette (Silueta ASCII por Luminancia)
1. **Anticipación (`0–2 f`):** El fondo de estudio cae a luminancia baja (`opacity: 0.25`) con textura tenue de código monospace.
2. **Impulso (`3–6 f`):** Transición escalonada (`steps(3)`) donde la máscara alfa del sujeto se rellena de bloques de código real coloreados por luminancia (dorado/crema en altas luces, tonos cálidos en prendas).
3. **Pico / Ritmo (`7–32 f`):** Scroll vertical discreto de líneas de código actualizado a `15 fps` (`posterizeTime`) mientras el cuerpo sigue hablando en vivo.
4. **Settle (`33–35 f`):** Breve estabilización en el bloque de código protagonista.
5. **Salida (`36–38 f`):** Retorno nítido a la toma real en `2–3 frames` para disparar partículas o corte editorial.

### 4.6 Halftone Press Front + Physical Paper Tear
1. **Anticipación (`0 f`):** Corte duro de impacto máximo (`scale: 1.06 → 1.0` en `4–5 f`) a la portada completa de periódico crema `#EFECE1` (*The Daily Reel*) con columnas reales y retrato *halftone* en vivo.
2. **Hold de lectura (`5–13 f`):** La maqueta permanece intacta y nítida para que el ojo lea la cabecera, el titular bold y la textura de puntos del retrato.
3. **Impulso de rasgado (`14–16 f`):** Una fractura diagonal irregular se abre de extremo a extremo cruzando el titular y el retrato, mostrando bordes fibrosos blancos `#FAF8F2`.
4. **Pico de velocidad + Sombra (`17–24 f`):** Ambas mitades del periódico se desgarran en direcciones opuestas (`±95 px → ±580 px`, rotación `±3.8° → ±6°`, `power3.out`), proyectando una sombra profunda sobre el fondo verde bosque `#112419` recién revelado.
5. **Settle / Salida (`25–36 f`):** El plano verde bosque inferior (estudio o sello editorial de cierre) domina el encuadre mientras las mitades rasgadas encuadran o salen del lienzo.

---

## 5. Flujo Paso a Paso en HyperFrames + HeyGen (Ruta Principal)

### Paso 1 — Preparación de Media, Rotoscopia y Timestamps

```bash
# 1. Inicializar proyecto HyperFrames
npx hyperframes init editorial-reel --skip-skills

# 2. Extraer sujeto con canal alfa y placa de fondo separada (para sándwich Z)
npx hyperframes remove-background assets/host-raw.mp4 \
  -o assets/subject-cutout.webm \
  --quality best \
  --background-output assets/bg-plate.webm

# Alternativa nube vía HeyGen para cutouts difíciles o generación de clean plate:
npx hyperframes media-use generate --type cutout --video assets/host-raw.mp4 --out assets/subject-cutout.webm
npx hyperframes media-use generate --type image --reference assets/frame-host.png \
  --prompt "same green studio room with empty terracotta chair, no person, no text" \
  --out assets/clean-plate.png

# 3. Transcripción palabra por palabra (sincronizar Word Stamp, Screenplay y Paper Tear)
npx hyperframes transcribe assets/host-raw.mp4 --engine heygen --json

# 4. Aplicar tratamientos de imprenta (Halftone y Procedural ASCII) sin CSS filters
npx hyperframes media-treatment --file compositions/press.html --selector "#portrait-live" \
  --grading '{"effects":{"halftone":{"enabled":true,"scale":0.42,"contrast":1.35}}}' --apply --json

# 5. Extraer grilla de beats musicales si existe pista de acompañamiento
npx hyperframes beats --json
```

### Paso 2 — Contrato de Composición HyperFrames

1. **`index.html` (Raíz):** Declara `data-composition-variables` en `<html>` (colores de marca + textos principales), define `#root` con `data-composition-id="main"`, `data-width="1080"`, `data-height="1920"` y monta las escenas con `data-composition-src="compositions/<escena>.html"`.
2. **`compositions/<escena>.html` (Sub-composiciones):**
   - Encierra `<style>`, `<div id="root">` y `<script>` dentro de `<template>...</template>`.
   - Registra el timeline pausado al final del script: `window.__timelines["<id>"] = tl;`.
   - Usa siempre `tl.fromTo(...)` y `tl.set(...)` (nunca `from()` ni `transform` CSS en elementos animados con GSAP) para garantizar *seeking* determinista cuadro por cuadro.
   - Usa únicamente fuentes bundled (`Playfair Display`, `EB Garamond`, `Space Mono`, `JetBrains Mono`, `Inter`) o `@font-face` local en `assets/fonts/`.
   - Cero `Math.random()`, `Date.now()` o `repeat: -1`.
   - Marca elementos decorativos de fondo o capas partidas con `data-layout-ignore` o `data-layout-allow-overlap` para mantener la auditoría de layout limpia sin perder verificación sobre los textos primarios.

### Paso 3 — Proyecto Ejecutable Incluido

Este skill incluye una demo vertical completa (`1080×1920`, `5.0 s @ 30 fps`) con los 4 beats característicos (**Word Stamp + Live Cursor** → **Intertítulo Crema** → **Storyboard Fan Deck** → **Portada `THE DAILY REEL` + Rasgado Diagonal**):

- Entrada principal: [examples/hyperframes-example/index.html](./examples/hyperframes-example/index.html)
- Escena animada: [examples/hyperframes-example/compositions/demo.html](./examples/hyperframes-example/compositions/demo.html)
- Configuración: [examples/hyperframes-example/hyperframes.json](./examples/hyperframes-example/hyperframes.json)

```bash
# Validar lint, runtime, layout y contraste WCAG AA (0 errores)
npx hyperframes check ./examples/hyperframes-example --no-craft --json

# Capturar los 4 beats clave para QA visual
npx hyperframes snapshot ./examples/hyperframes-example --at 0.6,1.8,3.2,4.5 --no-end

# Abrir vista previa interactiva en navegador
npx hyperframes preview ./examples/hyperframes-example

# Renderizar MP4 final en calidad delivery
npx hyperframes render ./examples/hyperframes-example --quality delivery -o editorial-print-demo.mp4
```

---

## 6. Equivalencia Rápida en DaVinci Resolve Fusion y After Effects

### DaVinci Resolve / Fusion
- **Rotoscopia reutilizable:** `MediaIn1` → `MagicMask1` (*Better*) alimentando un `Matte` compartido para `Word Stamp`, `Orbit Ring`, `Dolly Zoom`, `Rack Focus` y `Code Body`.
- **Planos 3D y Rasgado:** 5 nodos `ImagePlane3D` → `Merge3D` → `Camera3D` → `Render3D` para *Layer Explode*; nodos `Polygon` dentados complementarios + `DropShadow` + `Transform` (`Angle ±6°`) para *Paper Tear*.
- **Macro reutilizable:** Encapsula los intertítulos, el *Storyboard Deck* y la portada *Press Front* en un `GroupOperator` con `InstanceInput` (títulos, colores `#112419`/`#EFECE1`/`#C8A96B`) y un `KeyStretcher` al final para adaptar la duración en la página Edit.

### Adobe After Effects
- **Stack de 4 capas (`1080×1920 @ 30 fps`):** `01_FX_Front_Editorial` (cursor, tarjetas, periódico rasgado) → `02_FG_Subject_Roto` (*Roto Brush 3.0*, `Feather: 2 px`, `Shift Edge: -10%`) → `03_Mid_Behind_Subject` (`Word Stamp`, mitad trasera de `Orbit Ring`, `Shockwave`, `Code Body`) → `04_BG_Studio_CleanPlate` (fondo reconstruido con *Content-Aware Fill*).
- **Efectos nativos clave:** `Camera Lens Blur` (`Hexagon`, `0→28 px`) para *Rack Focus*, `Color Halftone` en escala de grises para el retrato de prensa, `Roughen Edges` (`Edge Type: Cut`, `Border: 14`, `Scale: 65`) en máscaras duplicadas invertidas para *Paper Tear*, y *Speed Graph* con `85%` de influencia al aterrizar.

> Consulta el desglose forense completo, las recetas multi-escena en HyperFrames, el grafo `.setting` de Fusion y las expresiones de After Effects en [references/forensic-breakdown-and-recipes.md](./references/forensic-breakdown-and-recipes.md).

---

## 7. Diseño Sonoro (SFX), Anti-Patrones y Checklist de QA Visual

### Paleta Sonora Táctil (Sincronización `±1–3 frames`)

| Evento Visual | Perfil SFX | Timing Exacto |
| :--- | :--- | :--- |
| Colapso de **3D Layer Explode** | `short-whoosh` seco de papel | Pico en el frame de máxima velocidad (`F:0023`) |
| Impacto de **Word Stamp** / **Press Front** | `t-bass-2` (subgrave amortiguado) o golpe de prensa tipográfica | Exactamente en el frame de entrada (`0 f` de retraso) |
| **Live Cursor** / **File Drop** | `clean-ding` o clic mecánico suave | En el agarre del vértice del *bounding box* |
| **Cream Intertitle** / **Screenplay Page** | `shutter` mecánico + `short-whoosh` de hoja deslizada | Corte duro + inicio del barrido del marcador |
| **Storyboard Fan Deck** | Ráfaga de 3–4 clics/cartas (`shutter` / *card riffle* con stagger `70–90 ms`) | Uno por cada tarjeta al abandonar la pila |
| **Code Body** / **Blow Away** | Pulso digital breve / ráfaga de viento seca con caída | Al cruzar el umbral de mosaico o desintegración |
| **Paper Tear** | Rasgado fibroso de papel grueso (alta definición en medios-agudos) | Sincronizado al frame exacto de apertura de la grieta |

### Anti-Patrones Prohibidos
1. **Blanco digital puro (`#FFFFFF`) como papel:** Rompe la calidez de prensa impresa. Usa siempre `#EFECE1` (con gradiente sutil `#F5F2E8 → #E6E0CE`) y `#FAF8F2` solo en el borde fibroso del rasgado.
2. **Tipografía sans-serif genérica para titulares:** El contraste entre **serif editorial de alto contraste** (`Playfair Display`) y **monospace técnico** (`Space Mono`) es la firma del estilo.
3. **Eases lineales o rebotes gomosos excesivos:** El papel y la imprenta tienen peso real; usa `expo.out` / `power4.out` para impactos y reserva `back.out(1.45)` exclusivamente para el abanico de tarjetas físicas.
4. **Texto detrás del sujeto ilegible o sin separación Z:** Asegura alto contraste (`#EFECE1` sobre `#112419`) y proyecta una sombra sutil desde la silueta sobre la tipografía trasera para que el plano se perciba físicamente detrás.
5. **Texto dorado `#C8A96B` sobre papel crema `#EFECE1`:** Falla contraste WCAG (`1.9:1`). Sobre crema, toda tipografía debe ir en `#112419`, `#141414` o `#1B3B2B`.
6. **Frames en negro entre cortes:** Las transiciones deben ser cortes duros al papel crema, wipes rápidos de hoja (`3–6 f`), iris circular o rasgado físico; nunca *fade to black*.
7. **Recorte de silueta con bordes duros o halo del fondo:** Un borde serrado rompe inmediatamente la ilusión espacial en *Word Stamp*, *Orbit Ring* y *Rack Focus*; usa siempre `--quality best` en `remove-background` (o `Shift Edge: -10%` y `Feather: 2 px` en Fusion/AE).

### Checklist de QA Visual Antes de Renderizar
- [ ] `npx hyperframes check --no-craft --json` devuelve `0` errores de lint, runtime, layout y contraste.
- [ ] El frame `0.0 s` muestra composición editorial completa (nunca pantalla vacía ni negro).
- [ ] En el *Word Stamp*, la cabeza/hombros del sujeto ocluyen limpiamente la tipografía trasera sin halo verde ni bordes serrados.
- [ ] En los intertítulos y el periódico, todo texto legible mantiene contraste ≥ `4.5:1` (`#112419` / `#141414` sobre `#EFECE1`) y márgenes seguros (`x: 90–990 px`, `y: 220–1580 px`).
- [ ] En el *Storyboard Fan Deck*, las 3–4 cartas muestran rotación y sombra diferenciada sin salirse del cuadro en su estado asentado.
- [ ] En *Press Front + Paper Tear*, la trama *halftone* es claramente perceptible a tamaño móvil (`360 px`) y la línea de rasgado exhibe borde fibroso irregular más sombra proyectada sobre el fondo `#112419`.
- [ ] Todos los SFX aterrizan dentro de `±2 frames` del pico visual y la mezcla final está normalizada a `-16 LUFS`.

---

## Referencias Técnicas Detalladas

- [Desglose Forense Completo y Recetas Multi-Stack (HyperFrames, Fusion y After Effects)](./references/forensic-breakdown-and-recipes.md)
- [Proyecto Ejecutable de Referencia en HyperFrames](./examples/hyperframes-example/index.html)
---

## Personalización de Marca, Tipografía y Sonorización Real (+5.25M SFX)

> [!IMPORTANT]
> **Paleta 100% Personalizable por Marca:** Los códigos Hex mostrados en la galería provienen del video de referencia original y sirven **solo como punto de partida**. Cuando apliques este skill con la carpeta de marca de un cliente, reemplaza SIEMPRE las variables `data-composition-variables` y `:root` (`--brandBg`, `--brandSurface`, `--brandAccent`, `--brandInk`) por los colores exactos de la marca manteniendo intactas las curvas físicas, tiempos en frames y arquitectura de efectos.

- **Tipografía sin límites en HyperFrames:** Puedes usar cualquiera de las **17 fuentes bundled** por nombre directo (`Inter`, `Montserrat`, `Outfit`, `Nunito`, `Poppins`, `Roboto`, `Open Sans`, `Lato`, `Archivo Black`, `Oswald`, `League Gothic`, `Playfair Display`, `EB Garamond`, `JetBrains Mono`, `Space Mono`, `IBM Plex Mono`, `Source Code Pro`) **o cualquier tipografía corporativa/custom** (`.woff2`, `.ttf`, `.otf`) colocándola en `assets/fonts/` del proyecto y declarándola con `@font-face { font-family: 'MiMarca'; src: url('assets/fonts/MiMarca-Bold.woff2') format('woff2'); }`.
- **Pipeline de Sonido Real (+5.25 millones de SFX en Openverse + `earshot` + `real-sfx`):** Una vez renderizado tu clip de HyperFrames (`.mp4`), activa el skill **`video_edit_sound_effects`** para sonorizarlo con grabaciones reales (nunca beeps sintetizados):
  1. Busca 3–6 candidatos reales por cada golpe/transición/UI en Openverse (`openverse_fetch.py`, >5.25M audios CC0/CC-BY sin registro).
  2. Evalúa y recorta el mejor candidato con el MCP **`earshot`** (`rank`, `find`, `realness`).
  3. Coloca cada SFX al frame exacto y mezcla con música/voz (`-16 LUFS`, ducking automático) mediante **`real-sfx`** (`from_hyperframes.py` / `from_cues.py` → `mix.py` → `critique.py`).
