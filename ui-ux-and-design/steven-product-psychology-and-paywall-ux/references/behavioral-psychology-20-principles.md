# Los 20 Principios de Psicología de Producto (Guía Operativa + Límites Éticos)

Referencia detallada para `steven-product-psychology-and-paywall-ux`. Cada principio incluye su mecanismo psicológico, una implementación UI concreta y su frontera ética obligatoria.

---

| # | Principio | Mecanismo Psicológico | Patrón UI / Copy Concreto | Límite Ético (Anti-Dark-Pattern) |
|---:|---|---|---|---|
| **1** | **Variable Reward** | Las recompensas impredecibles generan mayor enganche que una recompensa idéntica repetitiva. | Cofre/ruleta de bonus o recomendaciones sorpresa descubribles al completar hitos reales. | Nunca diseñar mecánicas de apuesta con dinero real ni cajas loot pagas engañosas. |
| **2** | **Loss Aversion** | Perder algo duele ~`2×` más de lo que se disfruta ganarlo. | Recordar progreso real acumulado (`"Mantén tu racha de 14 días"` o `"Conserva tu historial"`). | Prohibido usar *confirmshaming* (`"No gracias, prefiero ser pobre"`). |
| **3** | **Price Anchoring** | El primer precio visto se convierte en la referencia mental para evaluar todos los demás. | Mostrar primero el plan anual/pro o el costo real de la alternativa tradicional (`Trainer $100+` vs `App $0.55/day`). | Prohibido inflar un precio tachado falso que jamás existió. |
| **4** | **Theory of Reciprocity** | Entregar valor real primero genera disposición natural a corresponder. | Permitir probar una auditoría, plantilla o herramienta gratuita sin tarjeta antes del paywall. | El regalo debe ser genuinamente útil, no un cebo bloqueado al último clic. |
| **5** | **FOMO** | Los plazos y eventos con fin cercano aceleran la decisión frente a ofertas eternas. | Ventanas reales de lanzamiento, cohortes o promociones con fecha/hora de cierre verídica. | **Prohibido** usar temporizadores falsos que se resetean por cookie/recarga. |
| **6** | **IKEA Effect** | Las personas valoran mucho más aquello que ayudaron a configurar o construir. | Wizard corto de 3 pasos en onboarding donde el usuario arma su propio plan, objetivos o tablero antes de ver el resultado. | Que las elecciones realmente personalicen el producto (nunca cuestionarios teatro). |
| **7** | **Decoy Effect** | Una opción claramente menos conveniente hace que el plan objetivo parezca la decisión obvia. | 3 planes transparentes (ej. Mensual `$14.99`, Semestral `$59.99`, Anual `$69.99` = `$5.83/mes`) con badge sobrio `"Best value"`. | Todos los planes deben existir y poder contratarse honestamente. |
| **8** | **Commitment & Consistency** | Tras un compromiso pequeño y explícito, el usuario actúa para mantenerse coherente con su palabra. | Tarjeta en onboarding: `"I'll practice 10 min a day"` + botón de confirmación táctil `"Commit ✓"`. | El compromiso es voluntario y editable en cualquier momento desde ajustes. |
| **9** | **Sunk Cost Fallacy** | Cuando el usuario invirtió tiempo/datos/progreso, prefiere continuar antes que desperdiciarlo. | Visualizar biblioteca construida, métricas históricas y avance acumulado en el perfil. | Siempre permitir exportar datos y borrar cuenta (nunca secuestrar datos). |
| **10** | **Endowed Progress Effect** | Arrancar un objetivo con progreso inicial aumenta drásticamente la tasa de finalización. | Tarjeta de lealtad o checklist de onboarding iniciando en `2 / 10` (`"Welcome gift: 2 stars"` o `"Paso 1/4: Cuenta creada ✓"`). | El progreso otorgado debe ser real dentro de la regla de recompensa. |
| **11** | **Curiosity Gap** | Una brecha visible entre lo que sabes y lo que quieres saber motiva a cerrar el ciclo. | Mostrar resumen de hallazgos + vista previa parcial del diagnóstico completo que desbloquea Pro. | No ocultar información crítica de seguridad o facturación tras blur. |
| **12** | **Framing Effect** | El mismo precio se percibe mucho menor expresado por día (`$0.11/day`) que por año (`$39.99/yr`). | Mostrar ambos valores juntos: `$0.55/day` destacado + `Billed $198.99/year` legible justo debajo (`>= 12–13px`, contraste `>= 4.5:1`). | Jamás esconder la recurrencia o monto total de cobro. |
| **13** | **Loading the Trigger** | Hacer que el usuario programe su próxima visita vuelve el recordatorio bienvenido en vez de intrusivo. | Selector en onboarding: `"¿A qué hora quieres tu recordatorio diario?"` (`08:00 AM`). | Respetar silenciamiento y desactivación en 1 toque. |
| **14** | **Fresh Start Effect** | Los inicios temporales (lunes, día 1 del mes, año nuevo) reactivan la motivación. | Tarjeta de reinicio amigable cada lunes o inicio de mes (`"Monday · New week, fresh goal"`). | Tono constructivo sin culpabilizar rachas rotas. |
| **15** | **Tamagotchi Effect** | Los usuarios desarrollan apego emocional hacia entidades digitales que reflejan su cuidado/constancia. | Indicador vivo o compañero minimalista que refleja el estado de hábitos/salud del workspace. | Nunca penalizar agresivamente ni monetizar con culpa la salud del compañero. |
| **16** | **Scarcity** | Lo limitado en cantidad o disponibilidad incrementa su valor percibido. | Cupos reales de mentoría, plazas físicas o inventario real (`"3 cupos restantes para mayo"`). | Prohibido fabricar escasez falsa en software infinito. |
| **17** | **Status** | Las personas se esfuerzan por progresar en niveles o rangos visibles entre pares. | Niveles de maestría, insignias verificadas o contribuciones destacadas por mérito real. | Permitir optar por privacidad / modo privado en leaderboards. |
| **18** | **Social Proof** | Ante incertidumbre, confiamos en la experiencia verificada de personas parecidas a nosotros. | Rating real (`4.8★`), conteo verídico y `>= 5` testimonios específicos con contexto de uso. | Cero reseñas inventadas o estadísticas sin fuente verificable. |
| **19** | **Social Currency** | Compartimos aquello que nos hace lucir bien, inteligentes o disciplinados frente a otros. | Tarjetas visuales limpias listas para compartir (ej. resumen mensual de logros, certificado, Wrapped). | Compartir siempre opt-in; cero publicación automática sin permiso. |
| **20** | **Identity-Based Habits** | Los hábitos perduran cuando refuerzan quién cree ser la persona (`"Soy corredor"`, no `"Quiero correr"`). | Copy y resúmenes que nombran la identidad elegida por el usuario (`"Week 4 as a Runner"`). | Dejar que el usuario elija su propia identidad/etiqueta sin encasillarlo. |

---

## Regla de Combinación (Máximo 3–5 Principios por Pantalla)

- **Paywall / Pricing:** `#3 Price Anchoring` + `#7 Decoy` + `#12 Framing` + `#18 Social Proof` + `#2 Loss Aversion` (suave) + Recordatorio pre-cobro.
- **Onboarding (3 pasos):** `#6 IKEA Effect` + `#8 Commitment` + `#10 Endowed Progress` + `#13 Loading the Trigger`.
- **Dashboard de Retención:** `#14 Fresh Start` + `#20 Identity-Based Habits` + `#19 Social Currency`.
