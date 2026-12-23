# Desglose Forense y Recetas Multi-Motor — `motion-gra-cobalt-25d-node-explainer`

Referencia técnica frame por frame (`1920×1080 @ 30fps`, `1f = 33.33ms`; escalable a `24fps` o vertical `1080×1920`) para el estilo explicador cobalto 2.5D con movimiento continuo.

---

## 1. Tabla Forense Completa (6 Beats Principales)

| Beat | Frames (`In → Out`) | Tiempo (`ms`) | Capas (`BG / Mid / FG / FX`) | Animación y Curva | SFX Real (Openverse + `earshot`) |
|---|---:|---:|---|---|---|
| **1. Hero Prop + Glow Headline** | `F:0000 → F:0042` | `0 → 1400` | Gradiente cobalto (`1`) / Laptop inclinada (`10`) / Titular blanco con bloom (`25`) | Prop sube `y: 80→0` (`power3.out`, `10f`), texto escala `0.94→1.02` continuo | `cinematic soft whoosh` |
| **2. Luminous Branching Node Tree** | `F:0042 → F:0090` | `1400 → 3000` | Cobalto (`1`) / 3 curvas Bézier SVG blancas (`10`) / Etiquetas + íconos 3D (`20`) | `stroke-dashoffset: 1→0` (`14f`, `power3.out`, stagger `4f`), íconos flotan con micro-drift | `light electric swoop` + `3x subtle UI pops` |
| **3. Behind-Head Kinetic Type** | `F:0090 → F:0126` | `3000 → 4200` | Estudio base (`1`) / Palabras blancas con bloom (`10`) / Sujeto rotoscopeado (`20`) | Palabras entran con `scale: 0.90→1.00`, `autoAlpha: 0→1` (`6f`, `expo.out`), plano en push `1.00→1.02` | `soft air pop` |
| **4. 3D Depth Number Emblem** | `F:0126 → F:0174` | `4200 → 5800` | Cobalto (`1`) / Elementos periféricos `blur(8px)` (`10`) / Cifra `7` monumental (`20`) / Subtítulo (`30`) | Cifra aterriza `scale: 0.72→1.00` (`10f`, `expo.out`), periféricos orbitan lento hacia cámara | `deep bass thump` + `glass shimmer` |
| **5. Live Scale-Ramp HUD** | `F:0174 → F:0234` | `5800 → 7800` | Cobalto (`1`) / Ventana video redondeada (`15`) / Riel keyframe + contador `Escala 100,2 %` (`30`) | Escala video `1.000→1.024` (`ease: "none"`) sincronizada al diamante moviéndose en la barra inferior | `soft mechanical tick` |
| **6. Floating 2.5D Screens** | `F:0234 → F:0288` | `7800 → 9600` | Cobalto + grilla `6%` (`1`) / 2 pantallas laterales (`15`) / Pantalla central destacada (`25`) | Carrusel entra en perspectiva (`power3.out`, `12f`) y continúa deriva horizontal suave (`-24px`) | `smooth swoosh` |

---

## 2. Equivalencia en DaVinci Resolve Fusion & After Effects

### DaVinci Resolve Fusion (`1920×1080 @ 24/30fps`)
- **Fondo Cobalto Atmosférico:** `Background` (`#050E2B`) + `Ellipse` grande desenfocada (`Soft Edge: 0.35`) en azul `#1E40AF` con `Transform` derivando lentamente en X/Y.
- **Árbol de Nodos Luminosos:** `Paint` o `Polygon` con `Border Width: 0.004`, `Length: 0 → 1` (Spline `Expo Out`) conectado a `SoftGlow` (`Gain: 0.85`, `Glow Size: 16`).
- **HUD de Escala Continua:** expresión simple en `Text+` enlazada al `Transform.Size` del video: `string.format("Escala %.1f %%", Transform1.Size * 100)`.
- **Depth of Field Periférico:** coloca los íconos secundarios en `ImagePlane3D` a distintas profundidades `Z` frente a `Camera3D` con `Depth of Field` activo en `Renderer3D`.

### Adobe After Effects (`1920×1080 @ 24/30fps`)
- **Curvas Luminosas:** `Shape Layer` (stroke `4px` blanco) + `Trim Paths` (`End: 0% → 100%`) + `Glow` (`Radius: 28`, `Intensity: 0.7`).
- **Micro-Drift Continuo:** en el video talking-head agrega expresión limpia en `Scale`: `s = 100 + time * 0.6; [s, s];` para garantizar cero cuadros congelados.
- **Behind-Head Type:** `Roto Brush 3.0` duplicando al hablante arriba de las capas de texto con `Glow` sutil.
