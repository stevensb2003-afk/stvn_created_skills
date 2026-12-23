# Catálogo de 36 Microinteracciones Nombradas de Alto Craft

Recetas listas para producción correspondientes a `steven-ui-motion-and-interaction-engineering`. Cada patrón especifica su **detalle óptico clave ("Notice the craft")**, parámetros físicos y código ejecutable completo (CSS / React + Motion).

---

## Grupo A — Botones y Enlaces de Estudio (13 Patrones)

### 1. Arrow Relay (`Notice the arrow handing off`)
La flecha actual sale acelerando hacia la derecha mientras una segunda flecha entra desde la izquierda dentro de un contenedor `overflow: hidden`.
```css
.btn-arrow-relay .arrow-track {
  position: relative;
  display: inline-flex;
  width: 1.125rem;
  height: 1.125rem;
  overflow: hidden;
}
.btn-arrow-relay .arrow-a,
.btn-arrow-relay .arrow-b {
  position: absolute;
  inset: 0;
  transition: transform 240ms cubic-bezier(0.22, 1, 0.36, 1);
}
.btn-arrow-relay .arrow-b { transform: translateX(-130%); }
.btn-arrow-relay:hover .arrow-a { transform: translateX(130%); }
.btn-arrow-relay:hover .arrow-b { transform: translateX(0); }
```

### 2. Letter Roll (`Notice each letter rolling up`)
Cada carácter se duplica verticalmente (`0%` y `100%`) y rota hacia arriba en hover con un stagger de `18ms` (tope `< 220ms`).
```tsx
"use client";
import React from "react";

export function LetterRollLink({ text }: { text: string }) {
  return (
    <span className="group inline-flex overflow-hidden leading-none">
      {Array.from(text).map((ch, idx) => (
        <span key={idx} className="relative inline-block overflow-hidden">
          <span
            style={{ transitionDelay: `${Math.min(idx * 18, 180)}ms` }}
            className="inline-block transition-transform duration-300 ease-[cubic-bezier(0.22,1,0.36,1)] group-hover:-translate-y-full"
          >
            {ch === " " ? "\u00A0" : ch}
          </span>
          <span
            aria-hidden="true"
            style={{ transitionDelay: `${Math.min(idx * 18, 180)}ms` }}
            className="absolute left-0 top-full inline-block transition-transform duration-300 ease-[cubic-bezier(0.22,1,0.36,1)] group-hover:-translate-y-full"
          >
            {ch === " " ? "\u00A0" : ch}
          </span>
        </span>
      ))}
    </span>
  );
}
```

### 3. Square Fill (`Notice the square growing to fill`)
Un pequeño marcador cuadrado (`8×8px`) o punto acento dentro del botón se expande con `scale(28)` al hacer hover para rellenar toda la superficie mientras invierte el color del texto.
```css
.btn-square-fill {
  position: relative;
  overflow: hidden;
  isolation: isolate;
}
.btn-square-fill .dot-fill {
  position: absolute;
  left: 14px;
  top: 50%;
  width: 8px;
  height: 8px;
  border-radius: 2px;
  background: var(--accent, #2563eb);
  transform: translateY(-50%) scale(1);
  transition: transform 340ms cubic-bezier(0.22, 1, 0.36, 1);
  z-index: -1;
}
.btn-square-fill:hover .dot-fill {
  transform: translateY(-50%) scale(36);
}
```

### 4. Tracing Outline (`Notice the outline tracing round`)
Un trazo SVG `pathLength="100"` recorre el perímetro del botón en hover o estado activo usando `stroke-dashoffset`.
```css
.btn-trace { position: relative; }
.btn-trace svg {
  position: absolute;
  inset: -1px;
  width: calc(100% + 2px);
  height: calc(100% + 2px);
  pointer-events: none;
}
.btn-trace rect {
  fill: none;
  stroke: currentColor;
  stroke-width: 1.5;
  stroke-dasharray: 28 72;
  stroke-dashoffset: 100;
  transition: stroke-dashoffset 480ms cubic-bezier(0.22, 1, 0.36, 1), opacity 200ms;
  opacity: 0;
}
.btn-trace:hover rect {
  opacity: 1;
  stroke-dashoffset: 0;
}
```

### 5. Lift & Tilt (`Notice the arrow tilting up`)
El botón sube `-2px` en hover con sombra teñida y su flecha circular interna rota de `0deg → -45deg` (`200ms ease-out`).

### 6. Closing Brackets (`Notice the corners closing in`)
Cuatro esquinas `[ ]` posicionadas a `±8px` fuera del botón se cierran hacia adentro (`translate(0, 0)`) en `200ms cubic-bezier(0.22, 1, 0.36, 1)` enmarcando el CTA al acercar el cursor.

### 7. Pen Underline (`Notice the line leaving to the right`)
Error común de IA: animar `scaleX(0 → 1)` desde el centro o desde la izquierda en entrada Y salida. El detalle de estudio cambia `transform-origin` entre entrada (`left`) y salida (`right`):
```css
.pen-underline {
  position: relative;
  display: inline-block;
}
.pen-underline::after {
  content: "";
  position: absolute;
  left: 0;
  bottom: -2px;
  width: 100%;
  height: 1.5px;
  background: currentColor;
  transform: scaleX(0);
  transform-origin: right center;
  transition: transform 240ms cubic-bezier(0.22, 1, 0.36, 1);
}
.pen-underline:hover::after {
  transform: scaleX(1);
  transform-origin: left center;
}
```

### 8. Learn More Opening Chevron (`Notice the arrow opening up`)
Un chevron `>` gana un astil horizontal (`line` con `scaleX(0 → 1)`) y avanza `+3px` al hacer hover, transformando `>` en `→`.

### 9. Magnetic Parallax Button (`Text leans even further than button`)
Al mover el cursor dentro del hitbox, el contenedor del botón se desplaza `0.22×` del delta `(dx, dy)` y la etiqueta interna se desplaza `0.34×` (efecto paralaje táctil). Al salir, vuelve con spring `stiffness: 350, damping: 22`.
```tsx
"use client";
import React, { useRef } from "react";
import { motion, useMotionValue, useSpring } from "motion/react";

export function MagneticButton({ children, onClick }: { children: React.ReactNode; onClick?: () => void }) {
  const ref = useRef<HTMLButtonElement>(null);
  const bx = useMotionValue(0);
  const by = useMotionValue(0);
  const tx = useMotionValue(0);
  const ty = useMotionValue(0);
  const springCfg = { stiffness: 360, damping: 24, mass: 0.5 };
  const sbx = useSpring(bx, springCfg);
  const sby = useSpring(by, springCfg);
  const stx = useSpring(tx, springCfg);
  const sty = useSpring(ty, springCfg);

  function handleMove(e: React.MouseEvent<HTMLButtonElement>) {
    const r = ref.current?.getBoundingClientRect();
    if (!r) return;
    const dx = e.clientX - (r.left + r.width / 2);
    const dy = e.clientY - (r.top + r.height / 2);
    bx.set(dx * 0.22);
    by.set(dy * 0.22);
    tx.set(dx * 0.14); // Desplazamiento adicional sobre el contenedor = 1.6x total
    ty.set(dy * 0.14);
  }

  function handleLeave() {
    bx.set(0); by.set(0); tx.set(0); ty.set(0);
  }

  return (
    <motion.button
      ref={ref}
      type="button"
      onClick={onClick}
      onMouseMove={handleMove}
      onMouseLeave={handleLeave}
      style={{ x: sbx, y: sby }}
      className="relative inline-flex items-center justify-center rounded-full bg-neutral-950 px-6 py-3 text-sm font-medium text-white whitespace-nowrap"
    >
      <motion.span style={{ x: stx, y: sty }} className="inline-flex items-center gap-2">
        {children}
      </motion.span>
    </motion.button>
  );
}
```

### 10. Hold-to-Confirm Destructive Button (`Safe delete without modal`)
El relleno carmesí avanza linealmente durante `1000ms` mientras `onPointerDown` sigue activo. Si el usuario suelta antes (`onPointerUp` / `onPointerLeave`), el relleno se vacía suavemente en `220ms ease-out` cancelando el borrado.
```tsx
"use client";
import React, { useRef, useState } from "react";

export function HoldToDeleteButton({
  onConfirm,
  durationMs = 1000,
}: {
  onConfirm: () => void;
  durationMs?: number;
}) {
  const [holding, setHolding] = useState(false);
  const [done, setDone] = useState(false);
  const timerRef = useRef<number | null>(null);

  function startHold() {
    if (done) return;
    setHolding(true);
    timerRef.current = window.setTimeout(() => {
      setDone(true);
      setHolding(false);
      onConfirm();
    }, durationMs);
  }

  function cancelHold() {
    setHolding(false);
    if (timerRef.current !== null) {
      window.clearTimeout(timerRef.current);
      timerRef.current = null;
    }
  }

  return (
    <button
      type="button"
      onPointerDown={startHold}
      onPointerUp={cancelHold}
      onPointerLeave={cancelHold}
      onPointerCancel={cancelHold}
      className="relative overflow-hidden rounded-lg border border-red-200 bg-red-50 px-4 py-2.5 text-sm font-medium text-red-700 select-none whitespace-nowrap"
    >
      <span
        aria-hidden="true"
        style={{
          transform: holding || done ? "scaleX(1)" : "scaleX(0)",
          transitionDuration: holding ? `${durationMs}ms` : "220ms",
          transitionTimingFunction: holding ? "linear" : "cubic-bezier(0.22, 1, 0.36, 1)",
        }}
        className="absolute inset-0 origin-left bg-red-600/20 transition-transform"
      />
      <span className="relative z-10">{done ? "Deleted ✓" : holding ? "Keep holding…" : "Hold to delete"}</span>
    </button>
  );
}
```

### 11. Button to Sent / Button to Progress Morph
Usa `motion.button layout` con `borderRadius` y `AnimatePresence mode="popLayout"` para contraer el CTA de envío a una barra de progreso (`height: 6px`, `0% → 100%`) o a una píldora compacta verde `"✓ Sent"` en `260ms` (`stiffness: 400, damping: 32`) sin saltos de layout.

### 12. 3D Tilt with Cursor-Tracked Glare (`Notice the glare under the cursor`)
En `onPointerMove`, normaliza `(nx, ny)` en `[-0.5, +0.5]`, rota `rotateX(-ny * 14deg) rotateY(nx * 14deg)` con `perspective(900px)` y mueve un overlay radial `radial-gradient(circle at var(--gx) var(--gy), rgba(255,255,255,0.28), transparent 55%)` en `mix-blend-mode: soft-light`.

### 13. Cursor Ring Snap (`Notice the cursor ring opening`)
Un anillo `pointer-events: none` sigue el puntero en `desktop` (`@media (pointer: fine)`) y expande su diámetro/borde con spring al entrar en elementos `[data-cursor-snap]`. Desactivar siempre en pantallas táctiles y bajo `prefers-reduced-motion`.

---

## Grupo B — Controles, Inputs y Feedback Emocional (13 Patrones)

### 14. Elastic Stretch Switch (`Thumb stretches while sliding, lands round`)
Al pulsar (`:active`) o durante el recorrido del cambio de estado, el `thumb` pasa de `width: 22px` a `width: 28px` (`140ms`) y aterriza redondo (`22px`) con spring (`stiffness: 500, damping: 30`).

### 15. Elastic Sliding Tab Pill (`Leading edge stretches, trailing edge catches up`)
Con Motion `layoutId="active-tab-pill"`, el indicador se estira en dirección del desplazamiento (`stiffness: 380, damping: 28, mass: 0.75`) dando efecto elástico natural entre pestañas sin recalcular el texto.

### 16. Velocity-Tilted Slider Tooltip (`Bubble swings according to drag speed`)
En `onPointerMove` de un range slider, calcula `velocity = clientX - prevX`, aplica `rotate = clamp(velocity * 1.4, -18, 18)deg` suavizado con `useSpring(rotate, { stiffness: 320, damping: 18 })` sobre la burbuja de valor sobre el thumb.

### 17. Expandable Search Icon (`Icon unfolds into search field`)
Un botón circular `40×40px` con lupa se expande horizontalmente (`motion.div layout`, `240ms cubic-bezier(0.22, 1, 0.36, 1)`) revelando el `<input>` con foco automático y botón `×` de colapso al hacer `Escape`.

### 18. Gooey Plus Reveal (`Notice the liquid stretch`)
Envuelve el botón `+` y sus sub-acciones en un contenedor con filtro SVG `goo` (desenfoque + matriz alfa de alto contraste):
```html
<svg class="sr-only" aria-hidden="true">
  <defs>
    <filter id="ui-goo">
      <feGaussianBlur in="SourceGraphic" stdDeviation="8" result="blur" />
      <feColorMatrix in="blur" mode="matrix"
        values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 22 -9" result="goo" />
      <feComposite in="SourceGraphic" in2="goo" operator="atop" />
    </filter>
  </defs>
</svg>
```
Aplica `filter: url(#ui-goo)` únicamente al contenedor padre de botones sólidos (sin texto dentro de la zona filtrada para evitar bordes blandos en tipografía).

### 19. Icon Swap with Blur (`Notice the scale and blur`)
`play ↔ pause` o `copy ↔ check`: el ícono saliente hace `scale: 1 → 0.55, opacity: 1 → 0, filter: blur(3px)` en `140ms` mientras el entrante hace el inverso en `180ms` con `AnimatePresence mode="popLayout"`.

### 20. Self-Drawing Checkbox & Success Check (`Notice the check drawing itself`)
Trazo `<path pathLength="1" />` animando `stroke-dashoffset: 1 → 0` en `220ms cubic-bezier(0.22, 1, 0.36, 1)` acompañado de un micro-pop de `scale: 0.92 → 1.04 → 1` en la caja.

### 21. Decaying Error Shake (`Notice the smaller last shake`)
A diferencia de un shake simétrico robótico, cada rebote pierde amplitud progresivamente:
```css
@keyframes ui-decay-shake {
  0%, 100% { transform: translateX(0); }
  18% { transform: translateX(-8px); }
  38% { transform: translateX(6px); }
  58% { transform: translateX(-4px); }
  78% { transform: translateX(2px); }
}
.animate-decay-shake {
  animation: ui-decay-shake 300ms cubic-bezier(0.22, 1, 0.36, 1) 1;
}
```

### 22. Input Clear with Word Dissolve (`Notice the shadow under each word`)
Al pulsar `Clear`, divide el texto en palabras (`<span>`), desplaza cada palabra `-6px` en Y con `opacity: 0`, `filter: blur(4px)` y un stagger de `22ms` (`180ms` total) antes de limpiar el valor real.

### 23. Liquid-Filling Heart (`Fills like a glass, shakes and settles`)
Un `<clipPath>` del icono corazón enmascara una onda SVG (`<path>` sinusoidal) que sube de `translateY(100%) → translateY(0%)` en `380ms` mientras oscila en X (`±12px`) y cierra con micro-tilt `rotate: 0 → -6deg → 4deg → 0`.

### 24. Confetti Landing on Button & Particle Like
Usa `8–12` partículas con física simple `(vx, vy, gravity = 0.35)` donde `2–3` partículas aterrizan y reposan brevemente sobre el borde superior del botón `"Publish"` antes de desvanecerse (`opacity: 0` tras `650ms`).

### 25. Selection Hop & Plus to Cross (`+ → ×`)
- **Selection hop:** al elegir una opción (talla `S/M/L`, plan), el ícono interno ejecuta `y: [0, -7, 0]` (`240ms`, spring `stiffness: 480, damping: 24`).
- **Plus to cross:** en FAQs/acordeones, el `+` rota exactamente `45deg` (`200ms cubic-bezier(0.22, 1, 0.36, 1)`) sin desmontar el SVG.

---

## Grupo C — Texto, Revelado y Superficies Interactivas (10 Patrones)

| # | Patrón Nombrado | Detalle Óptico ("Notice the craft") | Parámetros Clave |
|---:|---|---|---|
| **26** | **Staggered Number Pop-in** | Cada dígito entra escalonado (`7 → 7 → . → 0 → 5`) | `tabular-nums`, `y: 12 → 0`, `blur(3px → 0)`, stagger `28ms` |
| **27** | **Blurred Text State Swap** | `"Transaction processing..." → "Paid"` con desenfoque suave | `opacity: 0`, `filter: blur(4px)`, `y: ±6px`, `200ms ease-out` |
| **28** | **Trailing Text Reveal** | La segunda línea/subtítulo arranca `70ms` después del titular | `y: 10 → 0`, `opacity: 0 → 1`, delay `70ms` |
| **29** | **Soft-Edged Shimmer Text** | Barrido luminoso suave sobre `"Searching the web"` | `background-size: 220% 100%`, `background-clip: text`, `1.8s linear` |
| **30** | **Organic Edge Shimmer** | Brillo suave recorriendo los bordes de tarjetas/media en carga | `conic-gradient` rotando en borde mask `1.5px` + blur `6px` |
| **31** | **Blurred Skeleton Cross-Fade** | Nunca reemplazar el skeleton con corte seco | Skeleton sale `opacity: 1→0, blur(0→4px)` mientras el contenido entra `opacity: 0→1, blur(4px→0)` en `240ms` |
| **32** | **Neighbor-Lifting Avatar Stack** | Al hacer hover sobre el avatar `i`, `i` sube `-8px` y `i±1` suben `-3px` | En CSS puro con `:has()` (`img:hover`, `img:hover + img`, `img:has(+ img:hover)`) |
| **33** | **Spring Card Stack Hover** | Al pasar cursor, las cartas se abren en abanico con overshoot sutil | `rotate: [-8deg, 0, 8deg]`, `x: [-24, 0, 24]`, spring `stiffness: 340, damping: 22` |
| **34** | **Origin-Aware Dropdown Morph** | El menú nace desde la esquina exacta del botón trigger | `transform-origin` dinámico (`top right`/`top left`), `scale(0.94 → 1)` en `180ms` |
| **35** | **Faster-Exit Toast** | Entra en `240ms` con spring/ease-out y se retira en `160ms` (`33%` más rápido) | Nunca usar la misma duración de entrada al cerrar |

### Snippet CSS Puro para `#32 Neighbor-Lifting Avatar Stack` (cero JS)
```css
.avatar-wave {
  display: inline-flex;
  align-items: center;
}
.avatar-wave > .avatar {
  margin-inline-start: -10px;
  transition: transform 220ms cubic-bezier(0.22, 1, 0.36, 1);
}
.avatar-wave > .avatar:first-child { margin-inline-start: 0; }
.avatar-wave > .avatar:hover {
  transform: translateY(-9px) scale(1.08);
  z-index: 3;
}
.avatar-wave > .avatar:hover + .avatar,
.avatar-wave > .avatar:has(+ .avatar:hover) {
  transform: translateY(-4px) scale(1.03);
  z-index: 2;
}
```
