---
name: steven-product-psychology-and-paywall-ux
description: >-
  Arquitectura de psicología conductual aplicada a producto (20 principios verificados), diseño de
  paywalls y páginas de pricing de 0/10 a 10/10 (mensajería orientada a resultados, price anchoring
  y tabla comparativa, prueba social real +270%, manejo de objeciones con recordatorio pre-cobro +23%
  y CTAs bajo Ley de Fitts) con compuerta estricta anti-dark-patterns. Actívalo cuando el usuario
  escriba "/steven-product-psychology-and-paywall-ux", "/paywall-ux", "/pricing-ux", o pida diseñar,
  auditar o mejorar conversión de paywalls, suscripciones, onboarding, retención o tablas de precios.
  No usar para pulido estético CSS (usa steven-ui-craft-anti-slop) ni auditoría legal completa
  (usa steven-launch-compliance-and-trust-audit).
---

# Product Psychology, Ethical Persuasion & 10/10 Paywall UX

Convierte listas genéricas de características y botones diminutos en experiencias de onboarding, retención y suscripción basadas en **evidencia conductual y transparencia radical**. Combina la **Escalera 0/10 → 10/10 de Paywalls** con los **20 Principios de Psicología de Producto**, gobernados siempre por una compuerta ética anti-dark-patterns.

---

## Paso 0 — Diagnóstico Rápido del Producto y Objetivo

Antes de escribir copy o código, identifica en el repositorio o pregunta en 1 turno:
1. **Modelo de monetización:** App móvil por suscripción (trial → anual/mensual), SaaS B2B (tiers), o producto digital / e-commerce.
2. **Resultado medible del usuario:** Qué logra el cliente en `30–90 días` (no qué botones tiene la app).
3. **Prueba real disponible:** Reseñas reales existentes, política de reembolso real y si existe envío automático de recordatorio antes de finalizar el trial.

---

## Compuerta Ética Inquebrantable (Persuasión Ética vs. Dark Patterns)

> [!CAUTION]
> **Prohibido cruzar hacia manipulación engañosa.** Toda técnica psicológica de esta skill debe apoyarse en hechos reales del producto y respetar `steven-launch-compliance-and-trust-audit`:
> - **NUNCA** uses contadores regresivos falsos que se reinician al recargar la página (FOMO artificial).
> - **NUNCA** inventes reseñas, ratings (`4.8★`), logos de prensa ni métricas falsas (`"Loved by 10,000+"`). Si faltan reseñas reales, deja un bloque placeholder explícito para testimonios verificados del cliente.
> - **NUNCA** ocultes el precio de renovación anual debajo de un `$0.11/day` en letra ilegible; muestra ambos (`$0.55/day · billed $198.99/year`) con contraste WCAG AA `>= 4.5:1`.
> - **NUNCA** construyas cancelación laberíntica (*roach motel*) ni cargos ocultos al terminar el trial.

---

## 1. La Escalera de Conversión de Paywalls (`0/10 → 10/10`)

Cada nivel suma una palanca concreta y medible. Si un paywall solo lista funciones + precio + botón chico, está en `0/10`:

| Nivel | Mejora Estructural | Regla Concreta de Implementación | Impacto / Evidencia |
| :---: | :--- | :--- | :--- |
| **`0/10`** | *Baseline fallido* | Lista técnica de features (`"20-week program, tracker"`), precio suelto y CTA pequeño | Fricción alta; el usuario no percibe el resultado |
| **`2/10`** | **Mensajería orientada a resultados** | Sustituye features por el resultado concreto + fecha meta personalizada (`"More muscle by April · Finish your path by Apr 24"`) | Conecta el pago con la transformación deseada |
| **`4/10`** | **Price Anchoring + Comparativa + Decoy** | Compara el costo diario/mensual contra alternativas conocidas (`App $0.55/day` vs `Coffee $5` vs `Trainer $100+`) y coloca el plan mensual como ancla junto al anual recomendado | Reencuadra la suscripción como barata frente a hábitos diarios |
| **`6/10`** | **Prueba Social Real** | Muestra `>= 5` reseñas verificadas con nombre/contexto real y resultados específicos antes de las objeciones | Productos con `>= 5` reseñas son **`+270%`** más propensos a vender (*Spiegel Research Center*) |
| **`8/10`** | **Manejo de Objeciones + Recordatorio Pre-Cobro** | Acordeón FAQ respondiendo las 3 dudas universales (`"Is it worth it?"`, `"Can I get a refund?"`, `"What if I forget to cancel?"`) + promesa explícita `"We'll remind you 2 days before your trial ends"` | Prometer recordatorio pre-cobro elevó conversiones **`+23%`** (*Blinkist*) |
| **`10/10`** | **Ley de Fitts en el CTA** | Botón primario grande (`min-height: 52–56px`, ancho completo `w-full` en móvil), color acento de alto contraste, repetido tras cada bloque clave o anclado en barra inferior sticky (`env(safe-area-inset-bottom)`) | Cero fricción de alcance en el momento exacto de convicción |

> Implementación completa en React + TypeScript + Tailwind (Outcome Hero, Tabla Comparativa de Anclaje, Carrusel de Reseñas Reales, Acordeón de Objeciones + Trial Reminder y CTA Sticky) en **[`./references/paywall-0-to-10-architecture-and-components.md`](./references/paywall-0-to-10-architecture-and-components.md)**.

---

## 2. Los 20 Principios de Psicología de Producto (Mapa Operativo)

Guía detallada de cada principio, cuándo aplicarlo, copy ejemplo y límites éticos en **[`./references/behavioral-psychology-20-principles.md`](./references/behavioral-psychology-20-principles.md)**.

| Fase del Funnel | Principios Clave (del Catálogo de 20) | Aplicación UI / UX Concreta |
|---|---|---|
| **Onboarding & Activación** | `#4 Reciprocity` · `#6 IKEA Effect` · `#8 Commitment & Consistency` · `#10 Endowed Progress` | Dar valor útil antes de pedir registro; dejar que el usuario configure su meta (`"10 min/day → Committed ✓"`); arrancar tarjetas de progreso con avance inicial (`"2/10 stars · Welcome gift"`). |
| **Pricing & Paywall** | `#3 Price Anchoring` · `#7 Decoy Effect` · `#12 Framing Effect` · `#18 Social Proof` · `#2 Loss Aversion` | Mostrar ancla comparativa real; 3 planes donde el recomendado es la elección evidente; enmarcar en costo diario + total anual claro; `>= 5` reseñas verificadas; explicar qué progreso conserva al seguir. |
| **Retención & Hábitos** | `#1 Variable Reward` · `#9 Sunk Cost` · `#13 Loading the Trigger` · `#14 Fresh Start` · `#15 Tamagotchi` · `#20 Identity-Based Habits` | Pedir al usuario elegir su hora de recordatorio; reiniciar campañas en lunes/inicio de mes (`"New week"`); mostrar racha/mascota o progreso acumulado; reforzar identidad (`"Runner"`, `"Builder"`). |
| **Crecimiento & Viralidad** | `#5 FOMO` *(solo eventos reales)* · `#11 Curiosity Gap` · `#16 Scarcity` *(solo cupos reales)* · `#17 Status` · `#19 Social Currency` | Artefactos compartibles que hacen quedar bien al usuario (resumen anual, logros); revelar adelanto parcial antes de desbloquear análisis completo; rankings/niveles ganados por mérito real. |

---

## 3. Anti-Patrones Comunes al Diseñar Paywalls y Flujos de Retención

- **Listar especificaciones técnicas en lugar de resultados:** `"20-week Build Muscle program"` vende menos que `"You walk into the gym knowing what to do — finish by Apr 24"`.
- **Ocultar la facturación real tras el framing diario:** mostrar `"$0.11/day"` en 36px y `"Billed $39.99/yr"` en 9px gris pálido genera contracargos y reseñas de 1 estrella.
- **Un solo CTA al fondo de una página larga:** si el usuario se convence leyendo las reseñas a mitad de pantalla y debe volver arriba o scrollear 3 pantallas para suscribirse, pierdes la conversión.
- **Usar todos los 20 principios a la vez:** satura y huele a spam. Selecciona **3–5 principios coherentes** por flujo (ej. *Outcome + Anchoring + Social Proof + Trial Reminder + Fitts CTA* en paywall).

---

## 4. Checklist de Auditoría de Conversión y Paywall (10 Controles)

1. [ ] **Outcome Hero:** ¿El titular promete un resultado tangible con horizonte temporal en lugar de una lista seca de funciones?
2. [ ] **Anclaje Transparente:** ¿Incluye comparación real (diario vs alternativa cotidiana) mostrando el precio total de facturación con contraste `>= 4.5:1`?
3. [ ] **Jerarquía de Planes:** ¿Existe un único plan recomendado visualmente destacado (1 CTA primario) sin sobrecarga cognitiva (`<= 3` planes)?
4. [ ] **Prueba Social Verificada:** ¿Muestra testimonios/calificaciones reales (nunca fabricados) con casos concretos?
5. [ ] **Objeciones Cubiertas:** ¿Responde directamente valor, reembolso y cancelación antes del botón de pago?
6. [ ] **Promesa de Recordatorio:** ¿Informa claramente cuándo termina el trial y (si el backend lo soporta) promete aviso 48h antes del cobro?
7. [ ] **Ley de Fitts:** ¿El CTA mide `>= 52px` de alto, ocupa el ancho completo en móvil, usa el color acento y permanece accesible tras cada sección o sticky?
8. [ ] **Onboarding con Impulso:** ¿Aplica *Endowed Progress* o *Commitment* real (meta elegida por el usuario) antes del primer paywall?
9. [ ] **Trigger Consentido:** ¿Permite al usuario elegir su propio horario de recordatorio (*Loading the trigger*) en vez de spamear notificaciones?
10. [ ] **Compuerta Ética:** ¿Cero contadores falsos, cero reseñas inventadas, cero cargos ocultos y cancelación igual de clara que el alta?
