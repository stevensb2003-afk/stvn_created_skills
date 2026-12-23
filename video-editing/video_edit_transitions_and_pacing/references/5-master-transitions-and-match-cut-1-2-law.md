# Las 5 Transiciones Maestras & Ley del Ratio 1:2 (Recetas Multi-Motor)

Guía de implementación exacta para **HyperFrames (GSAP)**, **DaVinci Resolve Fusion**, **After Effects / Premiere Pro** y **FFmpeg** correspondiente a `video_edit_transitions_and_pacing`.

---

## 1. Barrido (Foreground Wipe)
Un elemento sólido o gráfico cruza cubriendo la totalidad de la pantalla mientras la máscara que lo sigue revela la Escena B.

- **HyperFrames (GSAP):**
  ```js
  // Wipe de izquierda a derecha en 12f @ 30fps (0.40s)
  tl.fromTo("#wipeBlock", { x: "-110%", scaleX: 1.15 }, { x: "110%", scaleX: 1.0, duration: 0.40, ease: "power3.inOut" }, cutT - 0.16)
    .fromTo("#sceneB", { clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0% 0 0)", duration: 0.34, ease: "power3.inOut" }, cutT - 0.13);
  ```
- **DaVinci Resolve Fusion:** `Background` (color marca) → `Transform` (`Center X: -0.6 → 1.6`, Spline ease-in-out) sobre `Merge` + `RectangleMask` conectada a `SceneB` copiando la misma curva en `Center X`.
- **After Effects:** Capa de forma sólida con `Position` + `Scale`, duplicada arriba de `SceneB` como **Alpha Track Matte** (o efecto `Linear Wipe` emparentado a la posición del objeto).

---

## 2. Masking (Aperture / Portal Reveal)
La nueva escena nace a través del hueco interior de una letra, icono, ventana o tarjeta.

- **HyperFrames (GSAP):**
  ```js
  // Portal circular o tipográfico en 14f @ 30fps (0.467s)
  tl.fromTo("#portalSceneB",
    { clipPath: "circle(0% at 50% 50%)", autoAlpha: 0.25, scale: 1.12 },
    { clipPath: "circle(85% at 50% 50%)", autoAlpha: 1, scale: 1.0, duration: 0.467, ease: "expo.out" },
    cutT
  );
  ```
- **DaVinci Resolve Fusion:** `Polygon` / `Text+` conectado como máscara en `Merge` o `MatteControl`, animando `Size` (`0.08 → 14.0`, `Expo In`) + `Blend` (`0 → 1`) en los primeros 4 frames.

---

## 3. Morphing de Forma (Shape Morph)
Un objeto de la Escena A se transforma físicamente en el protagonista de la Escena B.

- **HyperFrames (GSAP):**
  ```js
  // Badge cuadrado se estira a tarjeta SaaS completa (16f @ 30fps = 0.533s)
  tl.to("#morphContainer", {
    width: 880, height: 520, borderRadius: 32, backgroundColor: "#0F172A",
    duration: 0.533, ease: "power4.inOut"
  }, cutT - 0.20)
  .to("#contentA", { autoAlpha: 0, scale: 0.88, duration: 0.14, ease: "power2.in" }, cutT - 0.20)
  .fromTo("#contentB", { autoAlpha: 0, y: 18 }, { autoAlpha: 1, y: 0, duration: 0.24, ease: "expo.out" }, cutT + 0.14);
  ```
- **DaVinci Resolve Fusion / AE:** En Fusion, anima `RectangleMask` (`Width`, `Height`, `CornerRadius`) con `Spline` S-curve (`85%` handles); en AE convierte capas a *Bezier Path* y haz keyframe en `Path` + `Fill Color`.

---

## 4. Glitch Nativo Gratis (`Difference` Blend Mode — Cero Plugins)
Un rectángulo blanco `#FFFFFF` a pantalla completa en modo de fusión `Difference` cortado en bloques **irregulares de `1–3 frames`**:

- **Patrón irregular verificado (`@ 30fps`, `9 frames = 300ms` totales):**
  - `f+0..f+1` (`2f`): ON (`opacity: 1`)
  - `f+2` (`1f`): OFF (`opacity: 0`)
  - `f+3` (`1f`): ON (`opacity: 1`) — **corte de Escena A → Escena B justo aquí**
  - `f+4..f+5` (`2f`): OFF (`opacity: 0`)
  - `f+6..f+8` (`3f`): ON (`opacity: 1`) → OFF en `f+9`
- **HyperFrames (GSAP):**
  ```js
  // Rectángulo blanco #diffFlash con style="mix-blend-mode: difference; background: #fff;"
  const f = 1 / 30;
  const pulses = [[0, 2], [3, 1], [6, 3]]; // [offsetFrames, durFrames]
  pulses.forEach(([off, dur]) => {
    tl.set("#diffFlash", { autoAlpha: 1 }, cutT - 3 * f + off * f)
      .set("#diffFlash", { autoAlpha: 0 }, cutT - 3 * f + (off + dur) * f);
  });
  ```
- **DaVinci Resolve / Premiere / AE:** Coloca un `Solid Color` blanco (`#FFFFFF`) en la pista superior, cambia `Composite Mode / Blend Mode` a **`Difference`**, y recorta con cuchilla bloques irregulares de `1`, `2` y `3` frames centrados sobre el corte.

---

## 5. Match Cut — La Ley del Ratio `1:2` y Curva de Velocidad Pico

El error #1 al editar match cuts es usar duraciones iguales (`5f` antes y `5f` después) o curvas simétricas. La física perceptual exige **el doble de duración al salir del corte** para que el ojo absorba el nuevo plano:

| Fase | Relación | Ejemplo `@ 25fps` | Ejemplo `@ 30fps` | Curva GSAP | Curva AE / Fusion Speed Graph |
|---|---|---|---|---|---|
| **Pre-Corte (Aceleración)** | **`1×`** | `5 f` (`200 ms`) | `5–6 f` (`167–200 ms`) | `power3.in` / `power4.in` | Entrada lenta → manija jalada `85%` hacia el frame del corte (velocidad máxima al cortar) |
| **Corte Exacto** | `0 f` | Frame `N` | Frame `N` | `tl.set` (cero solapamiento) | Velocidad máxima compartida en el mismo eje y dirección |
| **Post-Corte (Desaceleración)** | **`2×`** | `10 f` (`400 ms`) | `10–12 f` (`333–400 ms`) | `power4.out` / `expo.out` | Arranca a velocidad máxima en el corte → manija jalada `85%` a la izquierda frenando suave |

- **HyperFrames (GSAP — Match Cut `1:2` en rotación o escala):**
  ```js
  const fps = 30;
  const pre = 5 / fps;   // 166.7ms (1x)
  const post = 10 / fps; // 333.3ms (2x)
  // Salida Escena A acelerando hacia el corte
  tl.to("#clipA", { scale: 1.28, x: -180, duration: pre, ease: "power3.in" }, cutT - pre)
    .set("#clipA", { autoAlpha: 0 }, cutT)
    // Entrada Escena B continuando dirección en el doble de tiempo
    .fromTo("#clipB",
      { autoAlpha: 1, scale: 0.82, x: 220 },
      { scale: 1.0, x: 0, duration: post, ease: "power4.out" },
      cutT
    );
  ```

---

## 6. Las 3 Transiciones Anti-Bloqueo (Resumen de Implementación)

1. **Camera Pull-Back:** Agrupa dos frases/tarjetas en un lienzo padre `.stage`; anima `scale: 1.22 → 0.92` (`power3.inOut`, `18f`) mientras la frase A sale y la frase B entra en plano más amplio sobre el mismo gradiente.
2. **Track Matte Transitions:** Anima dos arcos opuestos, una silueta de marca o una línea de gráfico con grosor creciente (`stroke-width: 6 → 2200`) actuando como `<mask>`/`clipPath` para revelar el siguiente color/escena.
3. **UI / Geometric Match Cuts:** Igualar el rectángulo central o la trayectoria (p. ej., lista de 4 tarjetas UI deslizándose en X → corte `1:2` → lista nueva ya en vuelo en X; o un ícono de estrella girando `+45°` en `5f` → corte → texto/forma siguiente completando `+90°` en `10f`).
