# Referencia Técnica y Recetas — `motion-gra-infinite-canvas-camera`

## 1. Arquitectura Matemática de la Cámara Virtual Seek-Safe (HyperFrames / GSAP)

El principio rector del **Gran Lienzo Infinito** es que **el lienzo (`.world`) nunca cambia de DOM ni corta**: únicamente transformamos el mundo en sentido inverso al movimiento percibido de la cámara.

### Fórmula de Centrado Exacto de Estación
Dado un viewport de tamaño `(VW, VH)` (ej. `1080 × 1920` en vertical o `1920 × 1080` en horizontal) y una estación cuyo centro geométrico en coordenadas del mundo es `(cx, cy)` con zoom deseado `s`:

```js
const tx = VW / 2 - cx * s;
const ty = VH / 2 - cy * s;
// Aplicar sobre #ic-world con transform-origin: 0 0
world.style.transform = `translate3d(${tx.toFixed(2)}px, ${ty.toFixed(2)}px, 0px) scale(${s.toFixed(4)}) rotateZ(${rotZ}deg) rotateX(${rotX}deg) rotateY(${rotY}deg)`;
```

### Reglas Inviolables de Determinismo (`hyperframes check`)
1. **Un solo escritor (`applyCamera()`):** Toda transformación del `.world` se compone en una única función conectada al `onUpdate` del timeline maestro pausado (`gsap.timeline({ paused: true, onUpdate: applyCamera })`). Al hacer seek a cualquier segundo `t`, GSAP interpola el objeto `cam` y `applyCamera()` reproduce exactamente ese milisegundo.
2. **Prohibido medir layout durante el tween:** Jamás llames `getBoundingClientRect()` dentro de `onUpdate` (cambia con cada frame transformado). Define coordenadas determinísticas en CSS (`left`, `top`, `width`, `height`) o mídelas una sola vez antes de construir el timeline.
3. **Opt-out explícito de overflow:** Marca el contenedor `#ic-world` con `data-layout-allow-overflow` y mantén `overflow: hidden` en `#root` y `#ic-viewport`. Sin ese atributo, el auditor de layout reportará overflow por las estaciones que esperan fuera de cuadro.
4. **Cero `transform` estático en CSS sobre elementos animados por GSAP:** Si una estación o barra interna se anima con GSAP, inicialízala con `tl.fromTo(...)` y nunca pongas un `transform:` inicial en su regla CSS.

---

## 2. Tabla Cronológica Frame por Frame del Demo de Referencia (`8.0s · 240 frames @ 30fps`)

| Tramo / Parada | Frames (`In → Out`) | Tiempo (`s`) | Estado de Cámara `(x, y, scale, rot)` | Acción Interna en Escena | Easing |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01. Entrada Hook + Micro-Push** | `F:0000 → F:0039` | `0.00 → 1.30s` | `(680, 940, 1.04 → 1.09, 0°)` | Tarjeta Estación 01 entra `scale: 0.92→1.00`, `opacity: 0.2→1.0` en `16f`. | `power4.out` + `sine.inOut` |
| **02. Ruta SVG 1→2 + Paneo Horizontal** | `F:0038 → F:0072` | `1.25 → 2.40s` | `(680,940) → (2480,950)`, `scale: 1.03`, `rotZ: -1.5°→0°` | Curva Bezier `#ic-route-12` se dibuja `3f` antes del paneo; pasos de Estación 02 entran con `stagger: 100ms` desde `t=2.05s`. | `power2.inOut` + `power3.out` |
| **03. Hold Estación 02** | `F:0072 → F:0090` | `2.40 → 3.00s` | `(2480, 950, 1.03, 0°)` | Lectura limpia de los 3 pasos sin vibración de texto. | Hold |
| **04. Ruta SVG 2→3 + Dive-In 2.5D** | `F:0090 → F:0132` | `3.00 → 4.40s` | `(2480,950) → (2440,2520)`, `scale: 1.12`, `rotX: 6°→0°, rotY: -4°→0°` | Curva vertical `#ic-route-23` guía la caída; las 4 barras métricas crecen `scaleY: 0.08→1.0` con `stagger: 80ms`. | `power2.inOut` + `power4.out` |
| **05. Ruta SVG 3→4 + Paneo Izquierdo** | `F:0142 → F:0177` | `4.75 → 5.90s` | `(2440,2520) → (740,2560)`, `scale: 1.05`, `rotZ: +1.2°→0°` | Ruta `#ic-route-34` conecta hacia la tarjeta de cierre Payoff + CTA. | `power2.inOut` + `power3.out` |
| **06. Pull-Back Panorámico Final** | `F:0189 → F:0240` | `6.30 → 8.00s` | `(740,2560) → (1620,1760)`, `scale: 1.05 → 0.34`, `0°` | El Hub central (`4 STATIONS · 0 CUTS`) aparece en el centro mientras toda la constelación de 4 estaciones entra en cuadro y sostiene hasta `F:0240`. | `power3.inOut` |

---

## 3. Cómo Añadir Profundidad de Campo Selectiva (Depth-of-Field) entre Estaciones

Para lograr el acabado cinemático tipo `camera-journey` donde las estaciones vecinas quedan suavemente desenfocadas mientras la estación activa está nítida:

```js
// Desenfoca estaciones inactivas durante el aterrizaje en Estación 3
tl.to(["#ic-st1", "#ic-st2", "#ic-st4"], { filter: "blur(6px)", opacity: 0.45, duration: 0.4, ease: "power2.out" }, 3.3);
tl.to("#ic-st3", { filter: "blur(0px)", opacity: 1, duration: 0.4, ease: "power2.out" }, 3.3);

// Devuelve foco nítido a todo el mapa en el Pull-Back Panorámico
tl.to(["#ic-st1", "#ic-st2", "#ic-st3", "#ic-st4"], { filter: "blur(0px)", opacity: 1, duration: 0.6, ease: "power2.inOut" }, 6.3);
```

---

## 4. Receta de Nodos en DaVinci Resolve Fusion (`.setting` 3D Rig)

```text
[Background_Grid 3840x3840] ──► [ImagePlane3D_Grid (Z = -0.3)] ──┐
[Station1_Group]            ──► [ImagePlane3D_St1  (X=-1.2,Y=+0.8,Z=0)] ──┤
[Station2_Group]            ──► [ImagePlane3D_St2  (X=+1.2,Y=+0.8,Z=0)] ──┼──► [Merge3D] ──► [Renderer3D (OpenGL/Hardware, DoF + MotionBlur)] ──► [KeyStretcher] ──► [MediaOut]
[Station3_Group]            ──► [ImagePlane3D_St3  (X=+1.2,Y=-0.8,Z=+0.15)]┤
[Station4_Group]            ──► [ImagePlane3D_St4  (X=-1.2,Y=-0.8,Z=0)] ──┤
[Camera3D_Main (Animate XYZ + FocalPlane)] ───────────────────────────────┘
```
- Expón en un `GroupOperator` vía `InstanceInput` los colores de marca (`BrandBg`, `BrandAccent`), el texto de cada estación y los parámetros de `FocalPlane` / `Aperture`.
- En el editor `Spline` de `Camera3D_Main`, selecciona los keyframes de posición XYZ y aplica `Smooth (S)` con asas del `75%` de influencia para un viaje continuo sin tirones.

---

## 5. Receta en Adobe After Effects (3D Camera Null Rig)

1. Crea una composición `1080×1920` a `30 fps`, activa **3D Layer** en todas las estaciones y distribúyelas en coordenadas XY amplias (`[-900, -700]`, `[+900, -700]`, `[+900, +700]`, `[-900, +700]`, variando `Z` entre `-120` y `+80` para paralaje real).
2. Crea una **Camera (35mm)** con *Depth of Field = On* y emparéntala a un **3D Null (`CAM_RIG`)**.
3. Anima únicamente `Position` y `Z Rotation` del Null `CAM_RIG` con *Easy Ease* (`Speed Graph`: `78%` incoming / `62%` outgoing).
4. Para conectar estaciones con líneas animadas, usa una *Shape Layer 3D* con **Trim Paths** (`End: 0% → 100%`) arrancando `3 frames` antes que cada movimiento de `CAM_RIG`.
5. Expresión opcional de micro-respiración orgánica solo cuando la cámara está en pausa (sin marear):
```js
// Aplicar en Point of Interest o Rotation sutil de Camera
amp = 0.35;
freq = 0.4;
wiggle(freq, amp);
```
