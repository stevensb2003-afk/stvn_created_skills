# Catálogo de 20 Pure-CSS Loaders (GPU-Safe + Reduced Motion)

Implementaciones sin dependencias externas correspondientes a `steven-ui-motion-and-interaction-engineering`. Todos animan exclusivamente propiedades aceleradas por GPU (`transform`, `opacity`, `background-position`, `stroke-dashoffset`) e incluyen accesibilidad `role="status"` y degradación para `prefers-reduced-motion`.

---

## Tokens Compartidos y Regla de Accesibilidad

```css
:root {
  --loader-accent: #e5ff00;
  --loader-ink: #111111;
  --loader-track: rgba(128, 128, 128, 0.22);
}

.loader-wrap {
  display: inline-flex;
  align-items: center;
  justify-content: center;
}

@media (prefers-reduced-motion: reduce) {
  .loader-wrap *,
  .loader-wrap *::before,
  .loader-wrap *::after {
    animation-duration: 2.4s !important;
    animation-timing-function: steps(2, end) !important;
  }
}
```

---

## Matriz Completa de los 20 Loaders

| # | Nombre | Cuándo Usarlo | Propiedad Animada | Duración Base |
|---:|---|---|---|---|
| 1 | **Bouncing Ball** | Splash ligero / estado juguetón | `translateY` + `scaleX/Y` squash | `0.65s` |
| 2 | **Spinner Arc** | Botones inline / fetches `< 2s` | `rotate(360deg)` | `0.75s` |
| 3 | **Bouncing Dots** | Carga de lista o confirmación breve | 3 puntos `translateY` con delay `120ms` | `0.9s` |
| 4 | **Pulse Rings** | Radar, conexión en vivo, voz activa | 2 aros `scale(0.4→1.5)` + `opacity` | `1.4s` |
| 5 | **Indeterminate Bar** | Subida o carga superior de página | `translateX` + `scaleX` | `1.3s` |
| 6 | **Skeleton Shimmer** | Carga estructural de cards/tablas | `background-position` en gradiente | `1.5s` |
| 7 | **Orbit** | Procesamiento espacial / sync nube | Satélites en `rotate(360deg)` | `1.2s` |
| 8 | **Equalizer Bars** | Grabación de voz / audio / música | 5 barras `scaleY(0.25→1)` escalonadas | `0.85s` |
| 9 | **Square Morph** | Marca geométrica / transición creativa | `border-radius` + `rotate(90deg)` | `1.2s` |
| 10 | **Liquid Fill** | Progreso porcentual visual en círculo | Onda `translateY` dentro de `overflow: hidden` | Según `%` |
| 11 | **Dot Grid Wave** | IA / matriz de datos / análisis lote | Grilla `3×3` `scale(0.5→1)` diagonal | `1.1s` |
| 12 | **Infinity Trail** | Procesos continuos de background | SVG `stroke-dashoffset` en lemniscata | `1.6s` |
| 13 | **Flipping Square** | Tarjetas / compilación de activos | `perspective` + `rotateX/rotateY 180deg` | `1.2s` |
| 14 | **Gradient Ring** | Indicador premium en dark mode | `conic-gradient` + `mask` + `rotate` | `0.9s` |
| 15 | **Typing Dots** | Burbuja de chat / agente escribiendo | 3 puntos `translateY` + `opacity` | `1.1s` |
| 16 | **Spoke Spinner** | UI nativa estilo iOS / tablas densas | 8–12 radios `opacity` en pasos | `0.9s` |
| 17 | **Percent Bar** | Exportación de video / archivos reales | `scaleX(progress)` + `tabular-nums` | Determinista |
| 18 | **Chasing Squares** | Pipelines multi-paso / colas | 3 bloques alternando `translate(x, y)` | `1.1s` |
| 19 | **Text Shimmer** | Estado IA (*"Searching the web..."*) | `background-clip: text` sweep | `1.8s` |
| 20 | **Battery Charge** | Energía / carga de dispositivo / cuota | Segmentos `opacity` o barra `scaleX` | `1.4s` |

---

## Snippets CSS Copiables (Los 20 Loaders)

```css
/* 01. Bouncing Ball (con squash en impacto) */
.ld-ball { width: 16px; height: 16px; border-radius: 50%; background: var(--loader-accent); animation: ld-bounce 650ms cubic-bezier(.33,0,.67,1) infinite; }
@keyframes ld-bounce { 0%,100% { transform: translateY(0) scale(1.12,.88); } 50% { transform: translateY(-22px) scale(.94,1.06); } }

/* 02. Spinner Arc */
.ld-arc { width: 22px; height: 22px; border-radius: 50%; border: 2.5px solid var(--loader-track); border-top-color: var(--loader-accent); animation: ld-spin 750ms linear infinite; }
@keyframes ld-spin { to { transform: rotate(360deg); } }

/* 03. Bouncing Dots (3 spans hijos) */
.ld-dots { display: inline-flex; gap: 6px; }
.ld-dots span { width: 8px; height: 8px; border-radius: 50%; background: var(--loader-ink); animation: ld-dot 900ms ease-in-out infinite; }
.ld-dots span:nth-child(2) { background: var(--loader-accent); animation-delay: 140ms; }
.ld-dots span:nth-child(3) { animation-delay: 280ms; }
@keyframes ld-dot { 0%,80%,100% { transform: translateY(0); } 40% { transform: translateY(-9px); } }

/* 04. Pulse Rings (2 spans hijos) */
.ld-pulse { position: relative; width: 32px; height: 32px; }
.ld-pulse span { position: absolute; inset: 0; border-radius: 50%; border: 2px solid var(--loader-accent); animation: ld-ring 1.4s cubic-bezier(0,.5,.5,1) infinite; }
.ld-pulse span:nth-child(2) { animation-delay: 700ms; }
@keyframes ld-ring { 0% { transform: scale(.3); opacity: 1; } 100% { transform: scale(1.5); opacity: 0; } }

/* 05. Indeterminate Bar */
.ld-bar { position: relative; width: 160px; height: 3px; border-radius: 99px; background: var(--loader-track); overflow: hidden; }
.ld-bar::after { content: ""; position: absolute; inset: 0; width: 45%; background: var(--loader-ink); border-radius: inherit; animation: ld-slide 1.25s cubic-bezier(.65,0,.35,1) infinite; }
@keyframes ld-slide { 0% { transform: translateX(-110%); } 100% { transform: translateX(260%); } }

/* 06. Skeleton Shimmer */
.ld-skeleton { background: linear-gradient(90deg, #e5e7eb 25%, #f3f4f6 50%, #e5e7eb 75%); background-size: 200% 100%; animation: ld-shimmer 1.5s linear infinite; }
@keyframes ld-shimmer { to { background-position: -200% 0; } }

/* 07. Orbit (1 contenedor + 2 satélites) */
.ld-orbit { position: relative; width: 34px; height: 34px; border-radius: 50%; border: 1px solid var(--loader-track); animation: ld-spin 1.2s linear infinite; }
.ld-orbit::before { content: ""; position: absolute; top: -3px; left: 50%; width: 6px; height: 6px; margin-left: -3px; border-radius: 50%; background: var(--loader-accent); }

/* 08. Equalizer Bars (5 spans hijos) */
.ld-eq { display: inline-flex; align-items: center; gap: 3px; height: 24px; }
.ld-eq span { width: 3px; height: 100%; border-radius: 99px; background: var(--loader-ink); animation: ld-eq 850ms ease-in-out infinite; }
.ld-eq span:nth-child(2) { animation-delay: 120ms; }
.ld-eq span:nth-child(3) { background: var(--loader-accent); animation-delay: 240ms; }
.ld-eq span:nth-child(4) { animation-delay: 360ms; }
.ld-eq span:nth-child(5) { animation-delay: 480ms; }
@keyframes ld-eq { 0%,100% { transform: scaleY(.25); } 50% { transform: scaleY(1); } }

/* 09. Square Morph */
.ld-morph { width: 22px; height: 22px; background: var(--loader-accent); animation: ld-morph 1.2s cubic-bezier(.65,0,.35,1) infinite; }
@keyframes ld-morph { 0%,100% { border-radius: 4px; transform: rotate(0deg); } 50% { border-radius: 50%; transform: rotate(180deg) scale(.82); } }

/* 10. Liquid Fill (usa --pct: 0%..100%) */
.ld-liquid { position: relative; width: 48px; height: 48px; border-radius: 50%; border: 1.5px solid var(--loader-track); overflow: hidden; display: grid; place-items: center; font-variant-numeric: tabular-nums; }
.ld-liquid::before { content: ""; position: absolute; left: -25%; bottom: calc(var(--pct, 45%) - 100%); width: 150%; height: 100%; border-radius: 42%; background: var(--loader-accent); opacity: .35; animation: ld-spin 2.4s linear infinite; }

/* 11. Dot Grid Wave (9 spans en grid 3x3) */
.ld-grid { display: grid; grid-template-columns: repeat(3, 6px); gap: 5px; }
.ld-grid span { width: 6px; height: 6px; border-radius: 50%; background: var(--loader-ink); animation: ld-grid-p 1.1s ease-in-out infinite; }
.ld-grid span:nth-child(2), .ld-grid span:nth-child(4) { animation-delay: 110ms; }
.ld-grid span:nth-child(3), .ld-grid span:nth-child(5), .ld-grid span:nth-child(7) { animation-delay: 220ms; }
.ld-grid span:nth-child(6), .ld-grid span:nth-child(8) { animation-delay: 330ms; }
.ld-grid span:nth-child(9) { animation-delay: 440ms; }
@keyframes ld-grid-p { 0%,100% { transform: scale(.45); opacity: .35; } 50% { transform: scale(1); opacity: 1; } }

/* 12. Infinity Trail (SVG path length="100") */
.ld-infinity path { fill: none; stroke: var(--loader-accent); stroke-width: 3; stroke-linecap: round; stroke-dasharray: 28 72; animation: ld-inf 1.5s linear infinite; }
@keyframes ld-inf { to { stroke-dashoffset: -100; } }

/* 13. Flipping Square */
.ld-flip { width: 22px; height: 22px; border-radius: 4px; background: var(--loader-accent); border: 1.5px solid var(--loader-ink); animation: ld-flip 1.2s cubic-bezier(.65,0,.35,1) infinite; }
@keyframes ld-flip { 0% { transform: perspective(120px) rotateX(0) rotateY(0); } 50% { transform: perspective(120px) rotateX(-180deg) rotateY(0); } 100% { transform: perspective(120px) rotateX(-180deg) rotateY(-180deg); } }

/* 14. Gradient Ring */
.ld-grad-ring { width: 28px; height: 28px; border-radius: 50%; background: conic-gradient(from 0deg, transparent 15%, var(--loader-accent)); -webkit-mask: radial-gradient(farthest-side, transparent calc(100% - 3px), #000 calc(100% - 2px)); mask: radial-gradient(farthest-side, transparent calc(100% - 3px), #000 calc(100% - 2px)); animation: ld-spin 850ms linear infinite; }

/* 15. Typing Dots (dentro de burbuja chat) */
.ld-typing { display: inline-flex; gap: 4px; padding: 8px 12px; border-radius: 16px; background: #e5e7eb; }
.ld-typing span { width: 6px; height: 6px; border-radius: 50%; background: #52525b; animation: ld-type 1.1s ease-in-out infinite; }
.ld-typing span:nth-child(2) { animation-delay: 160ms; }
.ld-typing span:nth-child(3) { animation-delay: 320ms; }
@keyframes ld-type { 0%,60%,100% { opacity: .35; transform: translateY(0); } 30% { opacity: 1; transform: translateY(-4px); } }

/* 16. Spoke Spinner (CSS conic stepping) */
.ld-spoke { width: 24px; height: 24px; border-radius: 50%; background: repeating-conic-gradient(from 0deg, var(--loader-ink) 0 18deg, transparent 18deg 45deg); -webkit-mask: radial-gradient(farthest-side, transparent 52%, #000 54%); mask: radial-gradient(farthest-side, transparent 52%, #000 54%); animation: ld-spin 900ms steps(8, end) infinite; }

/* 17. Percent Bar (usa --progress: 0..1) */
.ld-pct-track { width: 200px; height: 4px; border-radius: 99px; background: var(--loader-track); overflow: hidden; }
.ld-pct-fill { height: 100%; background: var(--loader-accent); transform-origin: left center; transform: scaleX(var(--progress, 0.35)); transition: transform 180ms cubic-bezier(.22,1,.36,1); }

/* 18. Chasing Squares (2 spans hijos en caja 22x22) */
.ld-chase { position: relative; width: 22px; height: 22px; }
.ld-chase span { position: absolute; width: 9px; height: 9px; border-radius: 2px; background: var(--loader-accent); animation: ld-chase 1.1s ease-in-out infinite; }
.ld-chase span:nth-child(2) { background: #ffffff; animation-delay: -550ms; }
@keyframes ld-chase { 0%,100% { transform: translate(0,0); } 25% { transform: translate(13px,0); } 50% { transform: translate(13px,13px); } 75% { transform: translate(0,13px); } }

/* 19. Text Shimmer ("Searching the web...") */
.ld-text-shimmer { font-weight: 500; color: transparent; background: linear-gradient(100deg, #71717a 32%, #111111 50%, #71717a 68%); background-size: 240% 100%; -webkit-background-clip: text; background-clip: text; animation: ld-shimmer 1.8s linear infinite; }

/* 20. Battery Charge */
.ld-battery { position: relative; width: 42px; height: 20px; border: 2px solid var(--loader-ink); border-radius: 4px; padding: 2px; }
.ld-battery::after { content: ""; position: absolute; right: -5px; top: 50%; width: 3px; height: 8px; transform: translateY(-50%); background: var(--loader-ink); border-radius: 0 2px 2px 0; }
.ld-battery span { display: block; height: 100%; background: var(--loader-ink); transform-origin: left center; animation: ld-bat 1.5s steps(4, end) infinite; }
@keyframes ld-bat { 0% { transform: scaleX(.15); } 100% { transform: scaleX(1); } }
```
