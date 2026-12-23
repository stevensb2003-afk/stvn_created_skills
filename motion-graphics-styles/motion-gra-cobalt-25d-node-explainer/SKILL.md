---
name: motion-gra-cobalt-25d-node-explainer
description: >-
  Aplica el estilo visual "Explicador 2.5D Azul Cobalto Atmosférico: Árbol de Nodos Luminosos,
  Tipografía Tras Cabeza, HUD de Escala Continua y Pantallas Flotantes 2.5D" para videos 16:9
  (1920x1080) y 9:16 (1080x1920) @ 24/30fps de YouTube, cursos técnicos, demos SaaS y ensayos
  de edición en HyperFrames (con equivalencias en DaVinci Resolve Fusion y After Effects).
  Actívalo con "/motion-gra-cobalt-25d-node-explainer" cuando el usuario pida fondo azul cobalto
  profundo con halos atmosféricos, ramas SVG blancas luminosas hacia íconos/conceptos, texto
  blanco con bloom detrás del hablante, HUD de línea de tiempo/escala continua (Escala 100.2%→102.4%)
  y tarjetas de video/UI flotando en espacio 2.5D sin cuadros estáticos.
---

# Explicador 2.5D Azul Cobalto Atmosférico: Nodos Luminosos & Micro-Drift Continuo

Sistema de dirección de arte diseñado para **videos explicativos técnicos, YouTube educativo, lanzamientos SaaS y tutoriales de alto nivel** (`1920×1080` `16:9` y adaptable a `1080×1920` `9:16`, `24/30 fps`). Combina un **lienzo azul cobalto profundo con haces atmosféricos suaves**, **árboles de conectores curvos blancos luminosos**, **tipografía blanca con halo óptico detrás de la cabeza**, un **HUD técnico de escala en vivo** y la **Ley de Cero Cuadros Estáticos** (`micro-drift` continuo).

---

## 1. Galería de Referencia Visual

![Style Board — Cobalt 2.5D Node Explainer](./assets/style-board.jpg)

![Demo Renderizado en HyperFrames](./assets/hyperframes-demo-strip.jpg)

### Catálogo de Capturas de Referencia

| Referencia | Beat / Efecto | Descripción Visual y Capas |
| :--- | :--- | :--- |
| ![Laptop Step Title](./assets/ref_01_laptop-step-title.jpg)<br>`./assets/ref_01_laptop-step-title.jpg` | **Hero Prop + Glow Headline** | Objeto 3D/foto limpia (laptop inclinada) sobre lienzo cobalto `#081642` con titular blanco grueso (`editando un vídeo`) + halo luminoso suave cruzando en primer plano. |
| ![Cobalt Node Tree](./assets/ref_02_cobalt-node-tree.jpg)<br>`./assets/ref_02_cobalt-node-tree.jpg` | **Luminous Branching Node Tree** | Tres curvas Bézier blancas luminosas nacen desde el borde izquierdo y ramifican hacia palabras clave (`cámara`, `iluminación`, `efectos`) + íconos 3D flotantes con ligera profundidad. |
| ![Behind Head Kinetic Type](./assets/ref_03_behind-head-kinetic-type.jpg)<br>`./assets/ref_03_behind-head-kinetic-type.jpg` | **Behind-Head Kinetic Type** | Palabras clave blancas en sans heavy (`la primera`) con bloom suave apareciendo en sándwich Z detrás de la cabeza/hombro del hablante en su estudio. |
| ![Seven Rules Hero Badge](./assets/ref_04_seven-rules-hero-badge.jpg)<br>`./assets/ref_04_seven-rules-hero-badge.jpg` | **3D Depth Number Emblem** | Cifra monumental (`7`) + título superpuesto (`Las reglas de la edición`) rodeado de elementos periféricos con desenfoque óptico radial (Depth of Field simulado). |
| ![Continuous Scale HUD](./assets/ref_05_continuous-scale-hud.jpg)<br>`./assets/ref_05_continuous-scale-hud.jpg` | **Live Scale-Ramp HUD** | Ventana de metraje ligeramente curvada/elevada sobre el lienzo cobalto con riel inferior de keyframes (`Escala 100,2 % → 102,4 %`) evidenciando el micro-zoom continuo. |
| ![Floating 2.5D Screens](./assets/ref_06_floating-25d-screens.jpg)<br>`./assets/ref_06_floating-25d-screens.jpg` | **Floating 2.5D Screen Carousel** | Tres capturas/tarjetas UI flotando en perspectiva suave con la pantalla central iluminada y laterales atenuadas sobre un gradiente cobalto con retícula tenue. |

### Paleta Cromática Base (100% Adaptable a Brand Tokens)

| Token CSS | Hex Referencia | Rol Visual |
| :--- | :--- | :--- |
| `--cobalt-abyss` | `#050E2B` | Fondo profundo perimetral y viñeta cinematográfica |
| `--cobalt-core` | `#122D82` | Núcleo luminoso del gradiente atmosférico principal |
| `--cobalt-glow` | `#3B82F6` | Haces de luz ambiental, bordes de tarjetas y halo de nodos |
| `--ink-pure` | `#F8FAFC` | Tipografía protagonista, curvas conectoras SVG y diamantes de keyframe |
| `--hud-muted` | `#93C5FD` | Etiquetas técnicas HUD (`Escala 100,2 %`, guías de retícula `8%`) |

---

## 2. Cuándo Usar Este Estilo y Stack Recomendado

- **Ideal para:** explicadores educativos de YouTube (`16:9`), demos de software/IA, breakdown de sistemas/reglas numeradas y reels comparativos *Antes vs. Después*.
- **Ruta Principal:** **HyperFrames** (HTML/CSS/SVG + GSAP determinista con `Inter` / `Montserrat` / `Archivo Black` + `npx hyperframes remove-background` para el sándwich Z del hablante).
- **Equivalencia Fusion / AE:** fondo `FastNoise` azul cobalto + `Glow`, curvas con `Paint` / `Shape Trim Paths`, capa `Camera3D` con `Depth of Field` en partículas periféricas y `Transform` lineal continuo `1.000 → 1.024` en todo plano talking-head.

---

## 3. Tabla Cuantitativa de Física, Tiempos (`24–30 fps`) y Capas

| Beat / Efecto | Duración (`f / ms @ 30fps`) | Curva Física | Glow / Profundidad / Blur | Capas (`z-index`) |
| :--- | :--- | :--- | :--- | :--- |
| **Luminous Node Tree** | `48f / 1600 ms` | Curvas `stroke-dashoffset` `power3.out` (`14f`), stagger `4f` | `drop-shadow(0 0 12px rgba(255,255,255,0.65))` | Gradiente cobalto `1` → Curvas SVG `10` → Texto + Íconos `20` |
| **Behind-Head Kinetic Type** | `36f / 1200 ms` | Entrada `expo.out` (`6f`), deriva `scale 1.00→1.03` | `text-shadow: 0 0 24px rgba(255,255,255,0.45)` | BG video `1` → Texto blanco `10` → Sujeto roto `20` |
| **3D Depth Number Emblem** | `48f / 1600 ms` | Cifra `scale: 0.72→1.00` (`expo.out`, `10f`) + drift continuo | Objetos periféricos `blur(6px–10px)` + bloom central `30px` | Cobalto `1` → Periféricos DoF `10` → Cifra `20` → Subtítulo `30` |
| **Live Scale-Ramp HUD** | `60f / 2000 ms` | Video + diamante keyframe `ease: "none"` (`100.0% → 102.4%`) | Borde azul brillante `1px`, contador `tabular-nums` | Cobalto `1` → Tarjeta video `15` → Riel HUD + contador `30` |
| **Floating 2.5D Screens** | `54f / 1800 ms` | Entrada `power3.out` (`12f`) + desplazamiento lateral continuo | Central `scale: 1.04`, sombra `0 28px 65px rgba(3,8,28,0.65)` | Cobalto + grilla `1` → Laterales `15` → Central `25` |

---

## 4. Reglas de Oro y Anti-Patrones

1. **Cero Cuadros Estáticos:** todo beat mantiene una deriva direccional sutil (`1.00 → 1.024–1.035` en `ease: "none"`) después de su animación de entrada. Nunca congeles la escena tras el `expo.out`.
2. **Bloom Controlado (No Quemado):** el halo blanco sobre texto y curvas debe sentirse óptico (`12–24px`, opacidad `0.45–0.65`), manteniendo nítidos los contornos de las letras.
3. **Profundidad por Escala + Desenfoque:** los elementos decorativos periféricos (íconos, llaves, tarjetas secundarias) llevan `blur(4px–10px)` y menor opacidad (`0.55`) para que el ojo se clave en el centro nítido.
4. **Cifras Técnicas en `tabular-nums`:** cualquier HUD de escala (`Escala 100,2 %`) o temporizador usa `font-variant-numeric: tabular-nums` para evitar temblor horizontal al incrementar decimales.

---

## 5. Proyecto Demo Reproducible en HyperFrames & Documentación Completa

- Demo `1920×1080 @ 30fps` (4 beats en `5.0 s`): [examples/hyperframes-example/index.html](./examples/hyperframes-example/index.html) y [examples/hyperframes-example/compositions/demo.html](./examples/hyperframes-example/compositions/demo.html).
- Desglose forense completo, cue sheet de SFX y recetas DaVinci Fusion / After Effects: [references/forensic-breakdown-and-recipes.md](./references/forensic-breakdown-and-recipes.md).

```bash
cd examples/hyperframes-example
npx hyperframes check --no-craft --json
npx hyperframes snapshot --at 0.7,2.0,3.3,4.5
npx hyperframes render --quality delivery -o out.mp4
```

---

## 6. Personalización de Marca y Sonorización Real (`video_edit_sound_effects`)

- **100% Personalizable:** cambia `--cobalt-abyss`, `--cobalt-core` y `--cobalt-glow` en `data-composition-variables` por la gama cromática oscura de tu cliente (esmeralda oscuro, borgoña profundo, grafito ámbar) conservando el bloom óptico y el micro-drift.
- **Sonorización Openverse-First:** aplica `video_edit_sound_effects` + `earshot` para colocar `soft air whoosh` en las ramas SVG, `clean ui tick` en los nodos, `subtle sub-bass hit` en la cifra monumental y cama electrónica ambiental discreta (`-16 LUFS` máster).
