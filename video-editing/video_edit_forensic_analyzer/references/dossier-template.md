# Plantilla del Dossier Forense (`forensic_dossier.md`)

Usa esta estructura como base al redactar `work/forensic/<lote>/forensic_dossier.md`. Elimina solo las subsecciones que no apliquen al arquetipo del video, pero **nunca omitas la evidencia verificable (frames/timecodes, transcripción y preguntas abiertas)**.

---

```markdown
# Dossier Forense — <Título o Tema del Lote>

- **Fecha de análisis:** YYYY-MM-DD
- **Videos analizados:** N
- **Arquetipos detectados:** Coding / UI-SaaS / Motion Graphics / Edición
- **Propósito declarado por el usuario:** <objetivo de la futura skill>

---

## 1. Matriz de Síntesis Multi-Video *(incluir si hay 2+ videos)*

| Video / Fuente | Duración & FPS | Arquetipo | Aporte Único ("Carnita") | Patrones Compartidos con Otros Videos |
| :--- | :--- | :--- | :--- | :--- |
| `[V1]` ... | `15.0s @ 30fps` | ... | ... | ... |
| `[V2]` ... | `42.5s @ 60fps` | ... | ... | ... |

### Patrones Consensuados (Reglas candidatas para la Skill)
1. ...
2. ...

### Diferencias / Decisiones por Tomar
- En `[V1]` hacen X; en `[V2]` hacen Y → *¿Cuál priorizar o dejar ambos como modos?*

---

## 2. Ficha Forense por Video (`[V1]`, `[V2]`, ...)

### `[V1]` — <Título del Video>
- **Fuente:** <URL o archivo> · **Autor/Canal:** <creador>
- **Telemetría:** `<width>x<height>` · `<fps> fps` (`1 frame = <ms> ms`) · `<total_frames> frames` · `<duration_s> s`
- **Audio / Voz / SFX:** <idioma, tiene locución sí/no, música sí/no, métricas de `earshot measure` si se corrió>
- **Contexto hablado (síntesis del transcript):**
  - `[00:00 - 00:08]` ...
  - `[00:08 - 00:20]` ...

#### A. Si es Motion Graphics / Edición / VFX — Tabla Frame por Frame
| Escena / Beat | Frames (`In → Out`) | Tiempo (`ms`) | Duración (`f / ms`) | Capas (`BG / Mid / FG / FX`) | Propiedades / Animaciones / Efectos Medidos | Curva / Easing Estimado | Evidencia Visual |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Hook** | `F:0000 → F:0018` | `0 → 600` | `18 f / 600 ms` | ... | ... | ... | `bursts/cut_01/...` |

#### B. Si es UI / SaaS / Product Demo — Tokens y Coreografía
- **Paleta extraída (hex observados):** fondo `#...`, superficie `#...`, acento `#...`, texto `#...`.
- **Tipografía y jerarquía:** display ..., body ..., tabular-nums sí/no, tracking/pesos.
- **Componentes & micro-interacciones clave:**
  - *Componente 1:* qué dispara la transición, estado inicial → final, duración aproximada en frames, blur/shadow/border.
- **Narrativa visual:** qué muestra primero (problema) → prueba social / demo → cierre CTA.

#### C. Si es Coding / Tutorial Técnico — Stack, Código y Flujo
- **Herramientas / Stack visibles en pantalla o mencionados:** ...
- **Flujo paso a paso (con timecodes exactos):**
  1. `[00:12]` **Paso:** ... — *Comando / código visible:* `...`
  2. `[00:45]` **Paso:** ... — *Gotcha / advertencia del autor:* ...
- **Detalle que la voz dice pero no está en pantalla (y viceversa):** ...

#### D. Cue Sheet Sonoro (`Audio / SFX`) *(si aplica)*
| Timecode (`s` / `frame`) | Evento Visual | Sonido Observado / Medido | Rol sugerido (`whoosh` / `hit` / `click` / `riser` / `bed`) |
| :--- | :--- | :--- | :--- |
| `0.53s (F:0016)` | ... | ... | ... |

---

## 3. Banco de "Carnita" Candidata para la Skill Nueva

Lista concreta de reglas, números, prompts, recetas o anti-patrones listos para pasar a `steven-skill-architect`:
- **Regla / Receta 1:** ...
- **Anti-patrón detectado (qué evitar):** ...
- **Assets o frames de referencia útiles (`ref_01`, etc.):** ...

---

## 4. Puntos para Revisión Humana (Antes de Crear la Skill)

1. ¿Falta algún video, ángulo o herramienta que viste y quieras enfatizar?
2. ¿La futura skill debe cubrir **[enfoque A]** o también **[enfoque B]**?
3. ¿En qué categoría de `AI Skills/skills/` quieres ubicarla y con qué nombre tentativo?
```
