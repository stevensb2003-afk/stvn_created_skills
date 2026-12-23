# `video_edit_transitions_and_pacing`

Playbook multi-motor (HyperFrames GSAP, DaVinci Resolve Fusion, After Effects, Premiere Pro y FFmpeg) para dominar las **5 Transiciones Maestras**, la **Ley del Ratio `1:2` en Match Cuts**, el **Glitch nativo gratis con modo `Difference`**, las **3 transiciones anti-bloqueo** y la **Ley de Cero Cuadros Estáticos**.

## Contenido
- **`SKILL.md`:** Mapa ejecutivo de las 5 transiciones, 3 patrones anti-bloqueo, ley de micro-drift continuo y checklist de QA.
- **`scripts/match_cut_calc.py`:** Calculadora CLI en Python 3 stdlib para tiempos exactos (`1:2` frames/ms, rampa de micro-zoom continuo y patrón irregular de glitch `Difference`).
- **`references/5-master-transitions-and-match-cut-1-2-law.md`:** Recetas exactas para HyperFrames, DaVinci Resolve Fusion, After Effects y FFmpeg.
- **`references/continuous-drift-and-editorial-storytelling.md`:** Ley de Cero Cuadros Estáticos (`100% → 102.4%`) y narrativa visual editorial.
- **`assets/`:** Capturas de referencia verificadas (`transitions-pacing-board.jpg`, `ref_01..04`).

## Uso de la Calculadora
```bash
python3 scripts/match_cut_calc.py --fps 30 --pre-frames 5
python3 scripts/match_cut_calc.py --fps 24 --pre-frames 4 --clip-duration 3.5 --json
```
