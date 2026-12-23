---
name: steven-ui-motion-and-interaction-engineering
description: >-
  Ingeniería cuantitativa de animaciones UI, curvas físicas, duraciones exactas, principios Disney,
  leyes psicológicas de UX, microinteracciones optimistas de 0ms, catálogo de 36 microinteracciones
  nombradas de alto craft (arrow relay, letter roll, square fill, tracing outline, closing brackets,
  hold-to-confirm, magnetic button, elastic switch/tab, velocity tilt, gooey plus, neighbor avatar
  hover, liquid heart, pen underline, skeleton cross-fade, decaying shake, button-to-progress) y 20
  CSS loaders GPU-safe. Actívalo cuando el usuario escriba "/steven-ui-motion-and-interaction-engineering",
  "/motion-ui", "/animar-ui", pida microinteracciones de estudio, loaders CSS o arreglar transiciones robóticas.
  No usar para producción de video o transiciones de timeline (usa video_edit_transitions_and_pacing o hyperframes).
---

# UI Motion & Interaction Engineering

Toda transición UI existe para aclarar **causa, origen espacial y respuesta del sistema**, nunca para hacer esperar al usuario. Las IA suelen omitir las microinteracciones de nivel estudio a menos que se nombren explícitamente; este skill combina **física cuantitativa**, un **catálogo de 36 microinteracciones nombradas** y **20 loaders puros en CSS**.

---

## 1. Compuertas Obligatorias Antes de Animar (`Pre-Flight`)

1. **Frequency of Use (Emil Kowalski) — `0ms` en flujos repetitivos:** Nunca animes la apertura de herramientas de uso continuo (`Cmd+K`, paletas de comandos, cambio rápido de tabs en IDE o menús contextuales ejecutados decenas de veces por sesión). Allí `duration: 0ms` se siente más rápido y profesional.
2. **Umbral de Doherty (`< 400ms`) + Optimistic UI (`0ms`):** En acciones frecuentes (Like, Guardar, Archivar, Toggle), actualiza la UI al **instante (`0ms`)** antes de la respuesta de red; revierte limpiamente si falla. Prohibido bloquear con spinners acciones sub-segundo.
3. **Respeto a `prefers-reduced-motion`:** Toda animación de desplazamiento/zoom debe degradar automáticamente a fades instantáneos (`<= 1ms` o simple opacidad corta) bajo `@media (prefers-reduced-motion: reduce)`.
4. **Propiedades GPU-Safe únicamente (`>= 60fps`):** Anima `transform`, `opacity`, `clip-path` y `filter` corto (`<= 4px`). Evita animar `width`, `height`, `top`, `left` o `margin` (o usa FLIP / `layout` de Motion).

---

## 2. Tabla Cuantitativa de Física, Curvas y Tiempos Exactos

| Interacción / Elemento | Curva / Spring | Duración / Parámetro Exacto | Regla de Ejecución |
|---|---|---|---|
| **Entradas estándar** | `ease-out` `cubic-bezier(0.22, 1, 0.36, 1)` | `200ms–250ms` | Llega rápido al foco y frena con suavidad |
| **Salidas / Cierres / Toasts** | `ease-in` o `ease-out` corta | **`20%–30%` más corta** (`250ms → 180ms`) | El usuario ya decidió irse; despeja rápido |
| **Movimientos en pantalla** | `ease-in-out` `cubic-bezier(0.65, 0, 0.35, 1)` | `250ms–300ms` | De un punto visible a otro en el mismo viewport |
| **Dropdowns & Popovers** | `ease-out` | `150ms–220ms`; `scale(0.95) → 1` | **Origin-aware:** fijar `transform-origin` al trigger |
| **Stagger de listas / dígitos** | `ease-out` | **`30ms–40ms`** entre ítems (**techo `< 250ms`** totales) | Nunca obligar a esperar ítems inferiores |
| **Follow-through secundario** | `ease-out` | **`+50ms–80ms`** tras el titular/contenedor | Subtítulos, badges o segunda línea aterrizan después |
| **Press Feedback (Tap)** | Out rápido | `scale(0.96–0.97)` en `100ms–140ms` | Confirma contacto táctil antes de soltar |
| **Elastic Switch / Tabs** | Spring rápido | Estiramiento **`~12–18%`** (`scaleX`) al deslizar | Borde frontal avanza primero, borde trasero alcanza |
| **Everyday UI Springs** | Critically Damped | `stiffness: 420, damping: 32, mass: 0.8` | Sin rebote (*wobble*) en modales/drawers diarios |
| **Drag & Velocity Tilt** | **`1:1` sin tween** + *Interruptible* | `rotate = clamp(dx/dt * k, -14deg, 14deg)` | Tooltip/burbuja de slider se inclina según velocidad |
| **Icon & Text State Morph** | Blur + Scale + Opacity | `scale(0.6→1)` + `opacity(0→1)` + `blur(2–4px→0)` (`180ms`) | Reemplaza cortes secos (`play↔pause`, `copy↔check`) |
| **Error State Shake** | Decaying oscillation | `±7px → ±5px → ±2px → 0` (`280ms`) | **Última oscilación más pequeña** (amortiguada) |
| **Hold-to-Confirm (Destructivo)** | Progreso lineal + reset spring | Mantener `900ms–1200ms`; si suelta antes, se vacía | Previene borrados accidentales sin modal extra |
| **Profundidad 3D & Tilt** | `perspective: 800px` | `rotateX/Y ±8°` + brillo especular siguiendo puntero | Glare radial anclado al cursor sobre la tarjeta |

---

## 3. Catálogo Rápido de 36 Microinteracciones Nombradas (Qué Pedir por Nombre)

Recetas completas listas para copiar (CSS + React/Motion + filtros SVG + el detalle óptico clave *"Notice the craft"*) en **[`./references/named-microinteractions-catalog.md`](./references/named-microinteractions-catalog.md)**.

| Familia | Microinteracciones Nombradas (con Receta Completa en `references/`) |
|---|---|
| **Botones y Enlaces (13)** | `Arrow relay` (flecha sale derecha, nueva entra izquierda) · `Letter roll` (rollo vertical escalonado por letra) · `Square fill` (cuadrado acento expande y llena botón) · `Tracing outline` (borde luminoso trazado) · `Lift & tilt` (elevación + flecha `45°`) · `Closing brackets` (4 corchetes `[ ]` cierran hacia adentro) · `Button to Sent` (ancho fluido a `"✓ Sent"`) · `Button to Progress` (botón muta a barra `0–100%` y vuelve) · `Pen underline` (entra por izquierda, sale por derecha) · `Learn more hover` (chevron se abre/extiende) · `Magnetic parallax button` (el texto se inclina `1.4×` más que el botón) · `Hold-to-confirm` (mantener para borrar) · `Cursor ring snap` |
| **Controles y Feedback (13)** | `Elastic stretch switch` · `Elastic sliding tab pill` · `Velocity-tilted slider tooltip` · `Expandable search icon` · `Gooey plus reveal` (SVG `feGaussianBlur` + `feColorMatrix`) · `Icon swap with blur` · `Self-drawing checkbox` (`stroke-dashoffset`) · `Success check` · `Decaying error shake` · `Input clear with word dissolve` · `Liquid-filling heart` · `Particle Like button` · `Confetti landing on button` · `Selection hop` · `Plus to cross (+ → ×)` |
| **Texto, Carga y Superficies (10)** | `3D tilt with cursor glare` · `Staggered number pop-in` · `Blurred text state swap` · `Trailing text reveal` (segunda línea retrasada) · `Soft-edged shimmer text` · `Organic edge shimmer` · `Blurred skeleton cross-fade` (nunca corte seco) · `Neighbor-lifting avatar stack` (vecinos suben en ola) · `Spring card stack hover` · `Origin-aware dropdown morph` · `Faster-exit toast` |

---

## 4. Catálogo de 20 Loaders Puros en CSS (Enrutamiento Semántico)

Implementaciones completas GPU-safe (`@keyframes` + `prefers-reduced-motion`) en **[`./references/css-loaders-catalog.md`](./references/css-loaders-catalog.md)**. Elige el loader según el contexto real (nunca uses un spinner genérico para todo):

| Contexto de Espera | Loaders Recomendados del Catálogo |
|---|---|
| **Layout / Feed / Tarjetas (`> 300ms`)** | `#6 Skeleton Shimmer` (siempre seguido de *blurred cross-fade* al revelar contenido) |
| **Pensamiento IA / Búsqueda / Chat** | `#15 Typing Dots` · `#19 Text Shimmer` (*"Searching the web"*) · `#11 Dot Grid Wave` |
| **Audio / Voz / Transcripción** | `#8 Equalizer Bars` · `#4 Pulse Rings` |
| **Subida / Exportación / Progreso Real** | `#17 Percent Bar` · `#5 Indeterminate Bar` · `#10 Liquid Fill` · `#20 Battery Charge` |
| **Botones / Acciones Inline Compactas** | `#2 Spinner Arc` · `#14 Gradient Ring` · `#16 Spoke Spinner` · `#3 Bouncing Dots` |
| **Splash / Creativo / Estados de Marca** | `#1 Bouncing Ball` · `#7 Orbit` · `#9 Square Morph` · `#12 Infinity Trail` · `#13 Flipping Square` · `#18 Chasing Squares` |

---

## 5. Las 7 Leyes Psicológicas de UX + Principios Disney

1. **Ley de Fitts:** Minimiza distancia entre foco y siguiente CTA y garantiza áreas táctiles `>= 44×44px`.
2. **Ley de Hick:** Reduce opciones primarias (`<= 4` categorías/planes); usa `<Combobox>` si superan `8–10` ítems.
3. **Ley de Miller (Chunking):** Agrupa códigos/tarjetas en bloques de 4 (`4tdp-a3cV-Uqr2`).
4. **Ley de Postel (Input Tolerante):** Acepta formatos flexibles de fechas/teléfonos sin exigir plantillas rígidas.
5. **Ley de Jakob:** Respeta ubicaciones convencionales (marca izquierda, búsqueda/perfil derecha).
6. **Staging + Overlap (Disney):** Atenúa el fondo detrás de modales y solapa salida/entrada (cero huecos vacíos).
7. **Rechazo Físico Amortiguado:** Ante error al enviar, aplica *decaying shake* (`±7px → ±5px → ±2px → 0`) + foco automático al campo erróneo.

> Recetas base de tokens CSS, Springs, Segmented Tabs y Optimistic UI: **[`./references/optimistic-ui-and-microinteraction-recipes.md`](./references/optimistic-ui-and-microinteraction-recipes.md)**.

---

## 6. Checklist de Auditoría de Movimiento

1. [ ] ¿Tienen `0ms` de animación los comandos de altísima frecuencia (`Cmd+K`, atajos de teclado, tabs de trabajo)?
2. [ ] ¿Todas las acciones frecuentes (toggle, like, guardar) responden en `0ms` optimista y las destructivas usan `Hold-to-confirm` o `Undo`?
3. [ ] ¿Las salidas/toasts duran `20%–30%` menos que las entradas y los staggers suman `< 250ms`?
4. [ ] ¿Los dropdowns/popovers nacen con `transform-origin` anclado al botón disparador y `scale(0.95 → 1)`?
5. [ ] ¿Los skeletons transicionan al contenido real con *blurred cross-fade* (sin corte seco) y el shake de error amortigua su última oscilación?
6. [ ] ¿Está declarado `@media (prefers-reduced-motion: reduce)` en todas las microinteracciones y CSS loaders?
7. [ ] ¿Se animan únicamente propiedades GPU-safe (`transform`, `opacity`, `clip-path`, `stroke-dashoffset`) manteniendo `>= 60fps`?
