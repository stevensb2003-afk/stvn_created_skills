---
name: steven-ui-craft-anti-slop
description: >-
  Auditoría y reconstrucción visual para eliminar clichés de "AI slop" (30 reglas anti-slop +
  17 reglas de pulido pre-publicación), calibrar microtipografía (hanging-punctuation, slashed-zero,
  sin pesos <400 en texto pequeño), color perceptual OKLCH, radios concéntricos, sombras ambientales
  teñidas, gradientes suavizados (scrims), viewport estable 100svh, opacidad de grupo (isolation: isolate),
  botones de una sola línea, superficies no planas y tarjetas técnicas Neo-Brutalistas. Actívalo cuando
  el usuario escriba "/steven-ui-craft-anti-slop", "/unslop", "/pulir-ui", o pida limpiar diseño genérico
  de IA, revisar detalles de polish antes de publicar, mejorar contraste, tipografía, jerarquía o fondos.
  No usar para arquitectura de paywalls/psicología de conversión (usa steven-product-psychology-and-paywall-ux)
  ni para cumplimiento legal/privacidad (usa steven-launch-compliance-and-trust-audit).
---

# UI Craft, Anti-AI Slop & Pre-Publish Polish

Elimina la estética genérica generada por IA (*badges* vacíos, colisión de affordance entre tags y botones, actividad ficticia parpadeante, numeración decorativa, grises mezclados y saltos de `100dvh`) reemplazándola por geometría óptica exacta, color perceptual `OKLCH`, jerarquía intencional y pulido de nivel estudio antes de publicar.

---

## 1. Las 25 Reglas Anti-AI Slop (`DON'T` / `DO`)

### Copy, Tipografía y Clichés
1. **Sin badges de relleno:** `DON'T` apilar pills `"✨ NEW · Now GA →"` sobre cada hero. `DO` entrar directo con el titular principal.
2. **Sin etiquetas redundantes:** `DON'T` poner un eyebrow `"FAQ"` encima de *"Questions, answered."*. `DO` eliminar etiquetas que duplican al H2.
3. **Sin cursivas aleatorias:** `DON'T` italiar una palabra suelta del titular por estética (`Small studio. *Wide-open* thinking.`). `DO` reservar cursiva para énfasis semántico real.
4. **Monospace restringido:** `DON'T` redactar párrafos de producto en `monospace`. `DO` limitarlo a código, comandos CLI, hashes y métricas técnicas (siempre con `slashed-zero`).
5. **Titulares con resultado concreto (cero marketing genérico):** `DON'T` usar eslóganes intercambiables (*"Desbloquea todo tu potencial"*, *"Curiosity, meet clarity"*). `DO` enunciar el resultado observable (*"Cierra los gastos de cada obra"*, *"Cited answers from papers"*).
6. **Contraste editorial legible + cero pesos finos pequeños:** `DON'T` usar gris pálido ni `font-weight: 100–300` en textos `<= 16px` (los trazos finos desaparecen). `DO` garantizar contraste WCAG AA `>= 4.5:1` (`>= 3:1` en display) y `font-weight >= 400` en cuerpo/microcopia.
7. **Cero huérfanas ni viudas (`text-wrap`):** `DON'T` dejar una palabra suelta en la última línea del H1. `DO` aplicar `text-wrap: balance` en títulos y `text-wrap: pretty` en párrafos.

### Affordance, Jerarquía y Señales Delatoras de IA
8. **Cero colisión de affordance (Redondeado repetido):** `DON'T` estilizar etiquetas estáticas (`"100% vegetal"`) con la misma forma pill, borde y tamaño que botones clicables (`"Añadir"`). `DO` diferenciar claramente controles accionables vs metadatos estáticos. *Prueba rápida:* muestra la pantalla a alguien y pídele señalar qué se puede pulsar.
9. **Sin franjas ni bordes de color decorativos:** `DON'T` añadir líneas superiores o izquierdas de colores arbitrarios en cada card sin significado. `DO` reservar el color en bordes exclusivamente para estados semánticos reales o categorías de datos.
10. **Cero glassmorphism ilegible sobre fotos:** `DON'T` apilar paneles traslúcidos (`backdrop-blur`) sobre fotografías variables/claras donde el texto pierde contraste. `DO` usar superficies sólidas calibradas o degradados protectores suavizados (*eased scrims*) detrás del texto.
11. **Sin numeración decorativa (`01 / 02 / 03`):** `DON'T` numerar características paralelas como si fueran pasos obligatorios. `DO` numerar únicamente secuencias cronológicas reales.
12. **Sin cifras gigantes sin contexto:** `DON'T` pintar bloques vanidosos (`98%`, `12k+`, `3.5×`, `40+`) con etiquetas ilegibles o sin fuente. `DO` mostrar cifras verificables con su unidad y contexto al mismo nivel de legibilidad.
13. **Cero actividad ficticia ("Live Theater"):** `DON'T` colocar puntos verdes parpadeantes (`"Live · 0 running jobs"`) que simulan actividad cuando no hay proceso real; hacen que el usuario espere. `DO` animar indicadores únicamente cuando existe trabajo activo real.
14. **Sin flechas repetidas (`→`) por todas partes:** `DON'T` añadir `→` a cada botón, enlace y tarjeta. `DO` usar flechas solo cuando aclaran dirección o navegación externa/progresiva.
15. **Sin fundidos repetidos en scroll:** `DON'T` ocultar cada sección tras `fade-in` en scroll obligando al usuario a esperar para leer. `DO` renderizar el contenido principal de inmediato y reservar animación para transiciones con causa.
16. **Producto real > decoración 3D:** `DON'T` insertar orbes, mallas o cristales 3D abstractos en el hero. `DO` mostrar la interfaz real con datos creíbles (ej. tarjeta `"Gastos de la obra · 428,60 €"`).
17. **Jerarquía asimétrica y aire sin cajas:** `DON'T` repetir 3 columnas idénticas encerradas en bordes redundantes ni poner íconos genéricos en cajas cuadradas sobre cada card. `DO` escalar la capacidad principal (`2×`), agrupar por espacio y usar íconos uniformes solo donde refuerzan acción (`steven-pictogrammers-icon-lib`).
18. **Un solo CTA primario + color semántico calibrado al sistema:** `DON'T` pintar todas las tarjetas de pricing con botones sólidos iguales ni inyectar rojos/verdes chillones fuera de paleta. `DO` resaltar 1 CTA primario por vista y adaptar luminosidad/croma de verdes/rojos a la superficie del design system.
19. **Urgencia en palabras + icono, nunca solo rojo:** `DON'T` depender únicamente del color rojo (`"Due Aug 9"` en rojo) para errores o vencimientos (inaccesible para daltonismo). `DO` expresar urgencia explícita en texto e ícono (`"⚠ Past due"` + CTA `"Pay now"`).
20. **Cero halos neón:** `DON'T` rodear cards con glows rosa/violeta difusos. `DO` separar por pasos de superficie, hairlines o sombras ambientales teñidas.

### Precisión Óptica y Estados de Interfaz
21. **Radios concéntricos matemáticos:** `DO` calcular esquinas anidadas con `--inner-r: max(0px, calc(var(--outer-r) - var(--pad)))`.
22. **Alineación óptica > geométrica:** `DO` compensar triángulos `▶` (`translateX(2px)`), colgar comillas iniciales fuera del margen (`hanging-punctuation`) y sangrar el highlight de filas activas hacia afuera con margen negativo para que el texto de todas las filas comparta un único eje vertical.
23. **Cifras tabulares y ceros tachados:** `DO` aplicar `font-variant-numeric: tabular-nums` en métricas/precios y `font-variant-numeric: slashed-zero` en códigos de acceso, API keys y bloques de código (`0` vs `O`).
24. **Estados estructurales de carga y vacío:** `DO` usar *skeleton screens* de altura fija (`CLS < 0.05`) y *empty states* accionables.
25. **Feedback táctil y confirmación:** `DO` comprimir al clic (`scale(0.96–0.97)`) y confirmar estado (`"ADD TO CART" → "ADDED ✓"`).

---

## 2. Los 17 Detalles de Pulido Pre-Publicación (Resumen Cuantitativo)

Recetas CSS/Tailwind copiables y tablas *Antes/Después* completas en **[`./references/pre-launch-ui-polish-checklist.md`](./references/pre-launch-ui-polish-checklist.md)**.

| # | Regla de Pulido | Valor / Regla Exacta | Problema que Elimina |
|---:|---|---|---|
| 1 | **Menos líneas de alineación** | Reducir bordes izquierdos a `1–2` ejes verticales por bloque | Caos visual por bordes escalonados sueltos |
| 2 | **Meta tags + Preview Image** | `<title>`, `og:title`, `og:description`, `og:image` `1200×630` reales | Compartir `"Create Next App"` en chats/Google |
| 3 | **Movimiento `>= 24 fps` (meta `60fps`)** | Animar solo `transform`/`opacity`/`clip-path` en GPU | Animaciones cortadas a `10–15 fps` |
| 4 | **Grises del mismo matiz (hue)** | Toda la escala neutra comparte el mismo ángulo `H` en `OKLCH` (`C = 0.008–0.02`) | Mezcla amateur de gris frío + gris cálido |
| 5 | **Botones en 1 sola línea** | `whitespace-nowrap` + copy corto (`1–3` palabras) | Botones rotos en 2 líneas en móviles `<= 390px` |
| 6 | **Gradientes suavizados (Eased Scrims)** | Curva multi-stop (5–7 paradas easing) en vez de `linear-gradient` de 2 paradas | Línea dura artificial donde termina el fade |
| 7 | **Ceros tachados en código/IDs** | `font-variant-numeric: slashed-zero` (o `font-feature-settings: "zero" 1`) | Confusión entre `0` y `O` en códigos |
| 8 | **Opacidad en grupo al superponer** | `opacity` en el contenedor padre con `isolation: isolate` | Costuras visibles al atenuar avatares apilados |
| 9 | **Highlights sobresalientes (Bleed)** | Fila activa con `-mx-3 px-3` (sangrado horizontal) | Texto de la fila activa desplazado hacia adentro |
| 10 | **Semánticos afinados a la paleta** | Ajustar `L`/`C` de verde/rojo al fondo sin perder significado | Alertas chillonas desconectadas del design system |
| 11 | **Preservar `:focus-visible`** | Nunca `outline: none` sin reemplazo de contraste `>= 3:1` | Usuarios de teclado pierden su ubicación |
| 12 | **Cero scroll horizontal** | `overflow-x: clip` + `overflow-wrap: anywhere` en URLs/tablas | La página baila lateralmente en móvil |
| 13 | **Sin texto pequeño fino** | Peso mínimo `400` en `<= 16px` (`>= 500` sobre fondo oscuro) | Trazos `Thin/Light` que desaparecen al renderizar |
| 14 | **Urgencia en palabras + ícono** | `"⚠ Past due"` + botón `"Pay now"` (no solo texto rojo) | Inaccesible para usuarios con daltonismo |
| 15 | **Pantallas completas en `svh`** | `min-height: 100svh` en heroes móviles (no `100dvh`/`100vh`) | Saltos bruscos cuando se oculta la barra URL móvil |
| 16 | **Sombras teñidas sobre color** | Sombra derivada del hue del fondo (`oklch(0.35 0.14 H / 0.35)`) | Sombras grises sucias sobre tarjetas/fondos de color |
| 17 | **Comillas colgantes** | `hanging-punctuation: first last` + `text-indent: -0.45em` fallback | Margen izquierdo roto por la comilla `“` en citas |

---

## 3. Tokens de Microtipografía, Componentes y Superficies

- **Measure (ancho de lectura):** `max-width: 60ch–65ch` (`45ch–75ch` máx.).
- **Leading:** `1.1–1.2` en H1–H3 · `1.5–1.6` en cuerpo.
- **Tracking:** `-0.02em` a `-0.03em` en display grande · `+0.05em` a `+0.15em` **solo** en ALL-CAPS (nunca abrir tracking en minúsculas).
- **Touch targets & Safe Areas:** mínimo `44×44px` (`48×48px` CTA móvil) + `env(safe-area-inset-bottom)`.
- **Densidad inteligente:** `<Combobox>` buscable cuando hay `> 8–10` ítems; *Progressive Disclosure* para controles avanzados; tarjetas técnicas Neo-Brutalistas (`2px solid`, sombra halftone `+6px +6px`, pares `MÍNIMO` vs `EXTRAS`) para documentación/benchmarks.
- **Superficies No Planas (22 fórmulas CSS/SVG):** consulta **[`./references/surfaces-and-backgrounds-catalog.md`](./references/surfaces-and-backgrounds-catalog.md)** (DevTools: *Speckled graphite / Blueprint*; Fintech/Docs: *Paper / Grainy gradients*; Diseño/Media: *Fluted glass / Halftone*; Viajes/Clima: *Cloud sky / Single-hue*).

---

## 4. Checklist de Auditoría Pre-Entrega (15 Controles)

1. [ ] **Affordance:** ¿Se distinguen de inmediato los botones clicables de las etiquetas/pills estáticas?
2. [ ] **Alineación & Comillas:** ¿Cada bloque usa `<= 2` ejes verticales, las filas activas sangran hacia afuera (`-mx-3 px-3`) y las comillas cuelgan del borde?
3. [ ] **Anti-Slop Copy & Visual:** ¿Cero pills de relleno, cero actividad falsa parpadeante, cero numeración decorativa, cero flechas repetidas y cero marketing genérico?
4. [ ] **Tipografía Técnica:** ¿`text-wrap: balance` en H1, `font-weight >= 400` en texto pequeño, `tabular-nums` en cifras y `slashed-zero` en códigos?
5. [ ] **Botones & Overflow Móvil:** ¿Todos los botones caben en 1 línea (`whitespace-nowrap`), nada hace scroll horizontal (`overflow-wrap: anywhere`) y los heroes usan `100svh`?
6. [ ] **Color & Sombras:** ¿Todos los neutros comparten 1 mismo hue `OKLCH` y las sombras sobre color están teñidas del entorno (nunca gris sucio)?
7. [ ] **Gradientes & Opacidad:** ¿Los fades sobre imágenes usan scrims multi-stop suavizados y los avatares/capas superpuestas se atenúan como grupo (`isolation: isolate`)?
8. [ ] **Accesibilidad Real:** ¿Se conserva `:focus-visible`, la urgencia usa palabras + icono (no solo rojo) y el contraste cumple WCAG AA `>= 4.5:1`?
9. [ ] **Radios & Óptica:** ¿Se cumple `inner_radius = outer_radius - padding` y los íconos asimétricos (`▶`) están centrados ópticamente?
10. [ ] **Meta Tags & Velocidad:** ¿Existen `<title>`/`og:image` reales (nunca `"Create Next App"`), skeletons de altura fija (`CLS < 0.05`) y animaciones `>= 24–60 fps`?
