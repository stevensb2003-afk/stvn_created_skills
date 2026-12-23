# Pre-Launch UI Polish & Anti-AI Slop Engineering Reference

Recetas CSS, Tailwind y reglas de auditoría verificadas para `steven-ui-craft-anti-slop`. Cubre las **10 señales delatoras de webs generadas por IA (Parte 2)** y los **17 ajustes de pulido óptico/CSS antes de publicar**.

---

## 1. Matriz de las 10 Señales de Web Hecha con IA (y Cómo Corregirlas)

| # | Señal Delatora (Anti-Patrón) | Por Qué Falla en Producción | Corrección Obligatoria |
|---:|---|---|---|
| **11** | **Redondeado repetido (Affordance Collision)** | Una etiqueta informativa (`"100% vegetal"`) y un CTA (`"Añadir +"`) tienen el mismo `rounded-full`, borde y padding. El usuario intenta pulsar la etiqueta creyendo que filtra. | Botones: relleno sólido o borde nítido con contraste alto, padding táctil (`>= 36–44px`) y hover/active. Tags estáticos: texto sutil sin borde pesado o pill plana de menor peso tipográfico (`text-xs`, sin sombra ni cursor pointer). |
| **12** | **Franjas de color arbitrarias** | Bordes superiores o laterales de 4 colores distintos en 4 cards iguales sugieren jerarquía o categorías que no existen. | Usa borde hairline neutro uniforme (`1px solid color-mix(...)`). Reserva color de borde únicamente para estado real (activo, error, alerta). |
| **13** | **Efecto cristal sobre fondos variables** | `backdrop-blur` sobre una fotografía clara o con zonas blancas destruye el contraste del texto. | Sustituye por superficie sólida/casi opaca (`>= 92%`) o coloca un **eased gradient scrim** oscuro/claro detrás del texto (ver Sección 2.6). |
| **14** | **Iconos genéricos en cajas** | Un cohete, candado o rayo dentro de un cuadrado de color pastel encima de cada card manda señales semánticas falsas. | Elimina íconos decorativos en cards de texto; usa íconos solo en controles accionables, navegación o estados claros, todos del mismo set y trazo. |
| **15** | **Numeración decorativa (`01`, `02`, `03`)** | Presentar beneficios independientes como `01 / 02 / 03` hace creer al usuario que debe ejecutarlos en orden secuencial. | Elimina números cuando los ítems no son pasos ordenados. Usa títulos descriptivos claros y jerarquía tipográfica. |
| **16** | **Cifras gigantes sin contexto** | Bloques de `98% · 12k+ · 3.5x · 40+` donde la etiqueta debajo es minúscula y gris pálido destacan números vacíos sin significado. | Reduce el exceso de escala o sube la legibilidad de la etiqueta (`>= 14px`, contraste `>= 4.5:1`) y cita qué mide exactamente la cifra. |
| **17** | **Actividad ficticia (`Live · 0 running jobs`)** | Un punto verde con `animate-pulse` sobre un dashboard vacío hace pensar al usuario que hay un proceso corriendo que debe esperar. | Renderiza estado estático (`"Inactivo"` / `"Sin tareas"`) sin pulso. Activa la animación solo cuando `activeJobs > 0`. |
| **18** | **Fundidos repetidos en scroll** | Aplicar `opacity: 0 → 1` con IntersectionObserver en cada bloque obliga al lector rápido a esperar pantallas en blanco. | Muestra el contenido textual al instante (`opacity: 1` inicial). Reserva scroll-reveals para piezas editoriales muy puntuales y nunca bloquees la lectura. |
| **19** | **Flechas repetidas (`→`)** | Poner `→` en botones de hero, filtros, tarjetas y enlaces de navegación añade ruido visual constante. | Quita `→` por defecto; úsala solo en links de texto inline que navegan a detalle o en 1 CTA direccional clave. |
| **20** | **Marketing genérico** | *"Desbloquea todo tu potencial. Transforma tu manera de trabajar con soluciones innovadoras"* sirve igual para un CRM que para una cafetería. | Describe el trabajo concreto y el artefacto real: *"Cierra los gastos de cada obra. Recoge los tickets por proyecto, aprueba cada importe y envía a contabilidad en un cierre."* |

---

## 2. Recetas CSS / Tailwind Exactas para los 17 Detalles de Pulido Pre-Publicación

### 2.1 Menos Líneas de Alineación (`1–2` ejes verticales)
Evita centrar el logo, alinear a la izquierda el H1, indentar una lista con checkmarks y centrar el botón CTA en una misma tarjeta (genera 5+ ejes verticales). Alinea ícono, titular, subtítulo, checkmarks y botón sobre el mismo borde izquierdo (`items-start text-left`).

### 2.2 Meta Tags + Social Preview Image (`og:image`)
Nunca publiques con `<title>Create Next App</title>` ni sin imagen social:
```html
<title>Pilcrow — Offline-first design boards for Mac and iPad</title>
<meta name="description" content="Organize research, export boards in 1.4s, and work completely offline." />
<meta property="og:type" content="website" />
<meta property="og:title" content="Pilcrow — Offline-first design boards" />
<meta property="og:description" content="Organize research, export boards in 1.4s, and work completely offline." />
<meta property="og:image" content="https://example.com/og-preview.png" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta name="twitter:card" content="summary_large_image" />
```

### 2.3 Grises del Mismo Matiz (`OKLCH` Single-Hue Neutral Ramp)
Mezclar grises azulados (`slate`) con grises cálidos (`stone`) en la misma pantalla delata generación automática. Define una sola variable de matiz `--neutral-h`:
```css
:root {
  --neutral-h: 65; /* cálido editorial (usa 255 para grafito frío) */
  --surface-0: oklch(0.985 0.008 var(--neutral-h));
  --surface-1: oklch(0.955 0.010 var(--neutral-h));
  --border-subtle: oklch(0.86 0.012 var(--neutral-h));
  --ink-muted: oklch(0.52 0.014 var(--neutral-h));
  --ink-primary: oklch(0.20 0.012 var(--neutral-h));
}
```

### 2.4 Botones Siempre en Una Línea (`whitespace-nowrap`)
```css
.btn-action {
  white-space: nowrap;
  flex-shrink: 0;
  min-height: 44px;
  padding-inline: 1rem;
}
```
Si dos botones compiten en pantallas `<= 390px`, acorta el copy (`"Start free"` en vez de `"Start your 14-day free trial"`) o apila verticalmente (`flex-col sm:flex-row`) en lugar de permitir que el texto salte a 2 líneas dentro del botón.

### 2.5 Gradientes Suavizados (Eased Scrim Gradients)
Un `linear-gradient(to bottom, rgba(0,0,0,0.7), transparent)` deja una línea óptica dura al final. Usa una curva suave multi-stop (aproximación cúbica):
```css
.scrim-top-eased {
  background: linear-gradient(
    to bottom,
    oklch(0.14 0.01 250 / 0.72) 0%,
    oklch(0.14 0.01 250 / 0.62) 19%,
    oklch(0.14 0.01 250 / 0.45) 36%,
    oklch(0.14 0.01 250 / 0.25) 54%,
    oklch(0.14 0.01 250 / 0.10) 72%,
    oklch(0.14 0.01 250 / 0.02) 88%,
    oklch(0.14 0.01 250 / 0) 100%
  );
}
```

### 2.6 Ceros Tachados en Códigos y Claves (`slashed-zero`)
Evita que el usuario confunda `0` con `O` en códigos de acceso, licencias, OTPs o bloques de código:
```css
.access-code,
code,
pre {
  font-family: "JetBrains Mono", "Geist Mono", ui-monospace, monospace;
  font-variant-numeric: slashed-zero tabular-nums;
  font-feature-settings: "zero" 1, "tnum" 1;
}
```

### 2.7 Opacidad de Grupo para Elementos Superpuestos (`isolation: isolate`)
Al atenuar una pila de avatares o capas superpuestas, aplicar `opacity: 0.5` a cada hijo revela la intersección oscura detrás de cada círculo. Aplica la opacidad al contenedor padre aislado:
```css
.avatar-stack-muted {
  display: inline-flex;
  isolation: isolate;
  opacity: 0.55; /* Atenúa la composición completa sin costuras internas */
}
.avatar-stack-muted > img {
  opacity: 1;
  margin-inline-start: -0.5rem;
}
```

### 2.8 Highlights Sobresalientes en Navegación Lateral (Optical Bleed)
Cuando una fila de menú activa agrega `padding-inline: 12px` para su fondo redondeado, el texto se empuja 12px a la derecha y rompe la alineación con las filas inactivas. Usa sangrado negativo equivalente:
```css
.nav-item {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.5rem 0.75rem;
  margin-inline: -0.75rem; /* El fondo sobresale; texto e icono siguen alineados */
  border-radius: 0.5rem;
}
.nav-item[aria-current="page"] {
  background: var(--surface-active);
}
```

### 2.9 Preservar `:focus-visible` (Teclado Accesible)
```css
:is(a, button, input, select, textarea, [tabindex]):focus-visible {
  outline: 2px solid var(--focus-ring, oklch(0.48 0.18 255));
  outline-offset: 2px;
}
```
Nunca escribas `outline: none` globalmente ni `focus:outline-none` sin proveer `focus-visible:ring-2 focus-visible:ring-offset-2`.

### 2.10 Cero Scroll Horizontal en Móvil
```css
html,
body {
  overflow-x: clip; /* Preferir clip sobre hidden para no romper position: sticky */
}
.prose a,
.url-value {
  overflow-wrap: anywhere;
  word-break: break-word;
}
```

### 2.11 Sin Texto Pequeño Fino + Urgencia en Palabras
- En tamaños `<= 16px`, prohíbe `font-weight: 100`, `200` y `300`. Usa `400` mínimo (`500` para etiquetas pequeñas sobre fondos oscuros o fotográficos).
- Para vencimientos/errores, nunca comuniques urgencia solo cambiando el color a rojo:
  - **Mal:** `<p class="text-red-600">Due Aug 9</p><button>Pay</button>`
  - **Bien:** `<p class="flex items-center gap-1.5 font-semibold text-red-700"><AlertTriangleIcon aria-hidden="true" /> Past due (Aug 9)</p><button class="btn-primary">Pay now</button>`

### 2.12 Pantallas Completas Estables en Móvil (`100svh`)
En iOS Safari / Android Chrome, `100dvh` recalcula la altura mientras el usuario hace scroll y la barra de direcciones se contrae, provocando saltos en el hero. Usa `100svh` (small viewport height) para secciones hero estables:
```css
.hero-viewport {
  min-height: 100svh;
  padding-bottom: max(1.5rem, env(safe-area-inset-bottom));
}
```

### 2.13 Sombras Teñidas sobre Fondos de Color
Una sombra negra/gris (`rgba(0, 0, 0, 0.25)`) sobre una superficie naranja, azul o verde se ve sucia y apagada. Tinta la sombra con el mismo matiz `H` del fondo a baja luminosidad:
```css
/* Ejemplo sobre fondo naranja vibrante oklch(0.68 0.19 45) */
.card-on-orange {
  background: #ffffff;
  box-shadow:
    0 2px 6px oklch(0.38 0.16 42 / 0.22),
    0 14px 28px -6px oklch(0.34 0.15 40 / 0.34);
}
```

### 2.14 Comillas Colgantes (`hanging-punctuation`)
Para que todas las líneas de una cita display inicien exactamente sobre el mismo eje vertical sin que la comilla de apertura `“` desplace la primera línea:
```css
.editorial-quote {
  hanging-punctuation: first last;
}

/* Fallback cross-browser para Chromium/Firefox */
@supports not (hanging-punctuation: first) {
  .editorial-quote {
    text-indent: -0.44em;
  }
}
```
