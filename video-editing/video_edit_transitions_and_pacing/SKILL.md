---
name: video_edit_transitions_and_pacing
description: >-
  Playbook universal multi-motor (HyperFrames GSAP, DaVinci Resolve Fusion, After Effects,
  Premiere Pro y FFmpeg) para dominar las 5 Transiciones Maestras (Barrido/Wipe, Masking/Portal,
  Shape Morphing, Glitch gratis con modo Difference en fragmentos irregulares y Match Cut con
  Ley de Ratio 1:2 — 5f antes → 10f después — y curva de velocidad pico en el corte), las 3
  transiciones anti-bloqueo (Camera Pull-Back, Track Matte, Match Cuts), la Ley de Cero Cuadros
  Estáticos (micro-zoom continuo 100%→102.4%) y narrativa visual editorial. Incluye calculadora
  ejecutable match_cut_calc.py. Actívalo cuando el usuario escriba "/video_edit_transitions_and_pacing",
  pida mejorar transiciones, arreglar cortes secos, calcular tiempos de match cut o dar ritmo pro a un video.
  No usar para reemplazar el contrato interno de HyperFrames (combínalo con motion-doctrine y cut-the-curve).
---

# `video_edit_transitions_and_pacing` — Transiciones Maestras, Ratio 1:2 y Ritmo Continuo

No necesitas packs comprados de 50 transiciones prefabricadas para que un video se vea fluido y profesional. El 90% de la calidad percibida depende de **5 transiciones fundamentales**, el **timing asimétrico `1:2` en Match Cuts**, la **Ley de Cero Cuadros Estáticos** y una intención clara de luz y cámara.

![Board de Referencia — Match Cut 1:2, Curva de Velocidad, Track Matte y Drift Continuo](./assets/transitions-pacing-board.jpg)

---

## Paso 0 — Calcular Timing Exacto por FPS (`scripts/match_cut_calc.py`)

Antes de animar cortes o match cuts en cualquier FPS (`24`, `25`, `29.97`, `30`, `60`), calcula frames, milisegundos, curvas GSAP y secuencia irregular de glitch con la herramienta incluida:

```bash
python3 "<SKILL_DIR>/scripts/match_cut_calc.py" --fps 30 --pre-frames 5
python3 "<SKILL_DIR>/scripts/match_cut_calc.py" --fps 24 --pre-frames 4 --clip-duration 4.0
```

---

## 1. Las 5 Transiciones Maestras (Cero Packs Comprados)

Especificaciones completas multi-motor (HyperFrames GSAP, DaVinci Resolve Fusion, After Effects y FFmpeg) en **[`./references/5-master-transitions-and-match-cut-1-2-law.md`](./references/5-master-transitions-and-match-cut-1-2-law.md)**.

| # | Transición | Mecánica Exacta | Timing de Referencia (`@25–30fps`) | Cuándo Usarla |
|---:|---|---|---|---|
| **1** | **Barrido (Foreground Wipe)** | Un objeto o forma escala/cruza tapando `100%` del cuadro (`position` + `scale`) mientras una máscara solidaria revela la Escena B detrás. | `10–14 f` (`333–467 ms`) · `power3.inOut` | Cambios de capítulo limpios o barridos con objetos reales / tarjetas UI. |
| **2** | **Masking (Aperture / Portal)** | La Escena B aparece a través del hueco o silueta de un elemento (letra, ventana, tarjeta, logo) animando `scale` + `opacity`. | `12–16 f` (`400–533 ms`) · `expo.in` → `expo.out` | Sumergirse en una idea, entrar a una pantalla o cambiar de escenario. |
| **3** | **Morphing de Forma** | Un objeto/contenedor geométrico transforma su forma (`border-radius`, `clip-path`, path SVG o escala/aspecto) convirtiéndose directamente en el elemento protagonista de la Escena B. | `14–20 f` (`467–667 ms`) · `power4.inOut` | La base del motion graphics SaaS y explicadores de alto nivel (cero cortes duros). |
| **4** | **Glitch Nativo Gratis (`Difference`)** | Un rectángulo blanco a pantalla completa en modo de fusión **`Difference`** (`mix-blend-mode: difference`) cortado en la timeline en **fragmentos irregulares de `1–3 frames`** (ej. `2f ON, 1f OFF, 1f ON, 2f OFF, 3f ON`). | `7–10 f` totales (`233–333 ms`) | Golpes rítmicos, rupturas tecnológicas o cambios de tono sin plugins. |
| **5** | **Match Cut (`Ratio 1:2`)** | Dos planos/formas emparejan dirección o geometría a través del corte siguiendo estrictamente el **Ratio `1:2`**: si el movimiento antes del corte dura **`N` frames**, el movimiento después del corte dura **`2N` frames** (ej. `5 f` antes → `10 f` después). | **`5 f` in (`power3.in`) → Corte → `10 f` out (`power4.out`)** | El 90% falla el match cut por usar tiempos `1:1` o curvas lineales; el ratio `1:2` dispara la aceleración al corte y permite aterrizar con peso. |

### Evidencia Visual de la Ley `1:2` del Match Cut
- Distribución `5 f` (antes del corte) vs `10 f` (después del corte): [ref_01_match-cut-1-2-ratio.jpg](./assets/ref_01_match-cut-1-2-ratio.jpg)
- Curva de velocidad pico exactamente en el corte: [ref_02_match-cut-speed-curve.jpg](./assets/ref_02_match-cut-speed-curve.jpg)

---

## 2. Las 3 Salidas Anti-Bloqueo en Motion Design

Cuando te quedes sin ideas entre dos escenas de motion design, aplica uno de estos 3 patrones probados:
1. **Camera Pull-Back:** aleja la cámara (`scale: 1.0 → 0.82`) sobre un lienzo degradado continuo para reencuadrar la siguiente frase o tarjeta dentro del mismo espacio físico.
2. **Track Matte Transitions** ([ver ref](./assets/ref_03_track-matte-transition.jpg)): usa una forma audaz (arcos opuestos, logotipo escalado, curva de crecimiento) como máscara alfa/luma animada que barre de golpe hacia la escena nueva.
3. **Geometric / UI Match Cuts:** conecta elementos estructuralmente equivalentes entre escenas (filas de tarjetas → notificaciones → estrellas/cruces → onda de audio) respetando siempre el ratio `1:2`.

---

## 3. Regla #1 de Edición Pro: Cero Cuadros Estáticos (Continuous Micro-Drift)

Guía completa de ritmo continuo, iluminación de rostro y encuadre narrativo en **[`./references/continuous-drift-and-editorial-storytelling.md`](./references/continuous-drift-and-editorial-storytelling.md)**.

- **Ley de Movimiento Continuo:** El público nota de inmediato cuando un plano o animación se "congela" por completo. Nunca dejes un plano talking-head o una tarjeta motion `100%` inmóvil por más de `1.0 s`:
  - **Talking-head sobre trípode:** aplica un zoom constante casi imperceptible (`Escala 100.0% → 102.4%` a `104%` lineal durante todo el clip — [ver ref](./assets/ref_04_continuous-scale-hud.jpg)).
  - **Motion graphics / UI cards:** tras aterrizar una entrada (`expo.out`), mantén un **micro-drift direccional constante** (`+0.8%–1.5%` de escala o `6–12 px/s` de paralaje en cámara 2.5D) — *ojo:* deriva continua de cámara ≠ *idle wobble* caricaturesco (prohibido en `motion-doctrine`).
- **Narrativa Visual Editorial:** antes de añadir efectos, valida 3 fundamentos de captura:
  1. **Iluminación con intención** (modelado facial con key/shadow, nunca plano frontal sin contraste).
  2. **Movimiento de cámara con emoción** (la cámara acerca/aleja para enfatizar antes de que el cerebro procese el texto).
  3. **Encuadre que detiene el scroll sin palabras** (silueta limpia, profundidad y contraste visual incluso en silencio).

---

## 4. Anti-Patrones Prohibidos

- **Match Cuts `1:1` o con `ease-in-out` simétrico en cada clip:** rompen la velocidad en el corte y se sienten como dos clips pegados. Usa siempre **`1:2`** con pico de velocidad justo en el frame del corte (`power3.in` → Corte → `power4.out`).
- **Cortes simétricos en Glitch `Difference`:** intervalos regulares (`2f ON / 2f OFF / 2f ON`) parecen un parpadeo de error eléctrico aburrido; corta SIEMPRE fragmentos **irregulares** (`2f / 1f / 1f / 3f`).
- **Disolver (crossfade) por pereza entre beats de alto ritmo:** mata la energía. Usa Barrido, Track Matte, Match Cut `1:2` o `cut-the-curve`.
- **Confundir micro-drift con *wobble* ocioso:** la cámara deriva suavemente en 1 dirección constante (`scale 1.00 → 1.03`), nunca rebota arriba y abajo sin causa.

---

## 5. Checklist de Verificación Final

1. [ ] ¿Se ejecutó `scripts/match_cut_calc.py` para clavar los frames exactos al FPS real del proyecto (`24 / 25 / 29.97 / 30 / 60`)?
2. [ ] ¿Todo Match Cut cumple estrictamente el ratio `1:2` (el doble de frames después del corte que antes) y llega a velocidad máxima justo en el frame del corte?
3. [ ] ¿Las transiciones Glitch `Difference` usan duraciones irregulares (`1–3 f`) sin depender de plugins de pago?
4. [ ] ¿Ningún plano o tarjeta permanece `100%` congelado (existe micro-drift continuo `100% → 102.4%` o deriva de cámara 2.5D)?
5. [ ] ¿Si el proyecto corre en HyperFrames, pasó `npx hyperframes check --json` y `seam-gate.mjs` sin flashes blancos?
