---
name: steven-agentic-ai-interface-ux
description: >
  Arquitectura full-stack UX y de ingeniería para agentes de chat IA rápidos, confiables y verificables:
  fast-paths Pre-LLM en 0ms, calibración adaptativa de ThinkingLevel/tokens, estrategia 0-Tool First Turn,
  normalización difusa pre-prompt, voz multimodal en 1 turno, streaming NDJSON con suavizador rAF a 60fps,
  hold-buffer para marcadores, traza en vivo multi-etapa con colapso automático, botones Click-Pap (<<OPCIONES>>),
  renderizado semántico sin dangerouslySetInnerHTML, reportes progresivos, citas origin-aware, brushing & linking,
  HITL con Undo optimista, circuit breaker multi-modelo y persistencia FIFO 10×24. Actívalo cuando el usuario
  escriba "/steven-agentic-ai-interface-ux", "/ai-ux", "/chat-ux", o diseñe copilotos, chats IA o agentes.
---

# Agentic AI Interface UX & High-Speed Chat Architecture

Los chats de IA fracasan cuando muestran burbujas genéricas lentas, spinners ciegos de 10 segundos, JSON crudo ante fallos o saltos de layout al recibir bloques. El estándar de producción combina **velocidad percibida y real** (fast-paths en `0ms`, `ThinkingLevel` calibrado y streaming `60fps`) con **transparencia agéntica** (traza en vivo colapsable, citas verificables, botones Click-Pap y control humano HITL).

> **Regla anti-slop visual:** Nunca uses avatares robot genéricos, orbes 3D vacíos ni degradados neón sin propósito. Integra el asistente a la superficie del producto con neutros cálidos o tokens semánticos del dominio, tipografía tabular (`tabular-nums`) para métricas/tiempos, áreas táctiles mínimas (`>= 36px` / inputs `text-[16px] sm:text-sm` anti-zoom iOS) y respeto estricto a `prefers-reduced-motion`.

---

## Pilar 1 — Velocidad, Fast-Paths e Inmediatez de Inferencia

Para que las consultas simples respondan en `< 1.5s` y las complejas no agoten cuota ni tiempo:

1. **Guardrails Determinísticos Pre-LLM en `0ms`:**
   - Filtra con regex consultas evidentemente fuera de dominio (`OBVIOUS_OUT_OF_DOMAIN` excepto si contienen keywords del dominio) y bloqueos duros de RBAC (ej. usuario sin módulos asignados) **antes** de instanciar el SDK o consumir tokens.
2. **Router de Complejidad (`classifyQueryMode`: `concise` | `broad` | `detailed`):**
   - Clasifica el prompt en el servidor antes de llamar al modelo para calibrar presupuesto de cómputo y recuperación RAG:
     - `concise` (duda puntual, default): `ThinkingLevel.MINIMAL`, `maxOutputTokens: 480–560`, `timeoutMs: 16_000`, respuesta directa en 2–4 pasos o líneas.
     - `broad` (pregunta panorámica de módulo/área): `ThinkingLevel.MINIMAL`, `maxOutputTokens: 480`, mini resumen en 1–2 líneas + `3–4` botones Click-Pap para elegir el flujo puntual.
     - `detailed` (petición explícita de detalle/reglas/tablas): `ThinkingLevel.LOW`, `maxOutputTokens: 950–1050`, `timeoutMs: 22_000–25_000`.
3. **Estrategia de 2 Niveles para Herramientas (`0-Tool First Turn` + `detailLevel`):**
   - **Consultas abiertas sin periodo o alcance definido:** Cero llamadas a herramientas en el primer turno (`0 API calls`). Confirma la entidad en 1 oración breve y devuelve `3–4` botones `<<OPCIONES>>` para que el usuario acote alcance/formato en un toque.
   - **Consultas acotadas o clic en Click-Pap:** Ejecuta herramientas usando `detailLevel: 'quick'` por defecto (solo KPIs/totales) y reserva `'table'` o `'full'` únicamente cuando se solicite tabla, lista o auditoría.
4. **Normalización Difusa Pre-Prompt (Damerau-Levenshtein + Caché TTL `120s`):**
   - Resuelve typos en entidades críticas (vendedores, catálogos, categorías) antes de invocar al modelo usando distancia Damerau-Levenshtein sobre un catálogo cacheado en RAM (`TTL 120s`). Inyecta la coincidencia normalizada en el `systemInstruction` para evitar invocaciones erróneas a herramientas equivocadas.
5. **Captura Híbrida de Voz Multimodal en 1 Solo Turno:**
   - Graba audio real con `MediaRecorder` mientras muestra dictado preliminar en vivo (`SpeechRecognition`, ej. `es-CR`).
   - **Fast-path de voz:** Si el dictado preliminar tiene `>= 6` caracteres, omite la llamada bloqueante previa de transcripción; envía audio + texto preliminar en un **único turno multimodal** instruyendo iniciar con `[TRANSCRIPCIÓN: texto exacto]`, que el filtro de stream extrae al vuelo vía evento `meta` para corregir la burbuja del usuario sin retrasar el primer token.
6. **Presupuesto Estricto de Historial (`4 turnos × 480 chars`):**
   - Limpia bloques internos (`<<OPCIONES>>...`) de respuestas previas y envía solo los últimos `4` mensajes acotados a `480` caracteres para mantener constante el *Time-To-First-Token* (TTFT).
7. **Circuit Breaker Multi-Modelo por Ámbito + Síntesis Forzada Post-Tools:**
   - Ante errores reintentables (`429`, `503`, `404`, `timeout`) y siempre que `!emittedAny`, rota al siguiente modelo saludable (`ACTIVE_FLASH_MODELS`) marcando el modelo fallido en cuarentena por ámbito (`5 min` congestión, `30 min` cuota diaria `PerDay`, `60 min` `404`).
   - En bucles multi-tool (máx. `3` rondas, preservando `thought` y `thoughtSignature` en `modelParts`), si las herramientas terminan sin emitir texto visible, dispara una ronda de síntesis final con `includeTools: false` para garantizar respuesta útil.

---

## Pilar 2 — Streaming NDJSON, Suavizador `rAF` 60fps y Revelación Progresiva

1. **Contrato de Streaming NDJSON Tipado:**
   - Un único endpoint POST devuelve `Content-Type: application/x-ndjson; charset=utf-8` con `Cache-Control: no-store, no-transform` y `X-Accel-Buffering: no`, emitiendo 5 eventos:
     - `stage`: progreso en tiempo real de cada etapa del agente.
     - `meta`: metadatos tempranos (alcance RBAC, `chatId`, transcripción refinada de voz).
     - `delta`: fragmentos de texto limpio listos para revelar.
     - `done`: payload completo consolidado (`message` con `trace`, `quickOptions`, `visualReport`, `proposedAction`).
     - `error`: mensaje sanitizado apto para usuario final.
2. **Suavizador `requestAnimationFrame` a 60fps (`ActiveStreamSmoother`):**
   - Desacopla los tirones de red del pintado en pantalla revelando caracteres izquierda → derecha con velocidad adaptativa al backlog:
     `speed = Math.min(950, (donePayload ? 240 : 135) + backlog * 4.8)` chars/seg.
   - **Protección de pares subrogados UTF-16 (`0xD800..0xDBFF`):** Si el corte cae en un high-surrogate, avanza `+1` carácter para nunca partir emojis en un frame.
   - **Barrera `donePayload`:** Retiene tarjetas finales (reportes visuales, botones Click-Pap, colapso de traza) hasta que `displayedLen >= targetText.length`. Ante `prefers-reduced-motion: reduce` o `document.hidden`, hace bypass inmediato sin animar frame a frame.
3. **Filtro de Stream con Hold-Buffer (`createAgentStreamFilter`):**
   - Mantiene `holdingPrefix` al inicio cuando hay audio hasta capturar `[TRANSCRIPCIÓN: ...]`, disparando `onTranscript()` y limpiando el prefijo.
   - En el cuerpo, retiene únicamente el sufijo ambiguo `k < maxMarkerLen` cuando el final del buffer coincide con un prefijo de `<<OPCIONES>>` o `<<SIGUIENTES>>`, evitando parpadeos de marcadores crudos sin tragarse signos `<` legítimos (como `< ₡50,000`).
4. **Cascada Progresiva Post-Stream en Reportes Visuales (`<ProgressiveVisualReportCard />`):**
   - Al terminar el texto, entra la tarjeta visual con `fade-in` (`200ms`), KPIs escalonados (`idx * 55ms`), barras de porcentaje que crecen a los `90ms` y filas de tabla reveladas por lotes (`step = Math.ceil(totalRows / 26)` cada `38ms`), disparando `onProgressiveTick()` en cada lote para acompañar el scroll sin saltos bruscos (`CLS < 0.05`).
5. **Auto-Scroll Inteligente (`useSmartStreamScroll`):**
   - Sigue el stream automáticamente **solo** si `distanceFromBottom <= 80px` (o `48px` estricto). En cuanto el usuario sube a leer, desactiva el anclado al instante y muestra el botón flotante `"↓ Ir al final"`.

---

## Pilar 3 — Visibilidad de Procesamiento en Vivo & Recomendaciones Click-Pap

1. **Empty State Contextual y Filtrado por Rol (*Recognition over Recall*):**
   - Saludo directo por primer nombre, breadcrumb de ubicación actual (`Área › Subcontexto`), rol activo visible y **`3–4` chips accionables** filtrados dinámicamente según la ruta abierta y los permisos RBAC del usuario (en asistentes flotantes persistentes, combina barra horizontal de chips rápidos + panel Guía desplegable).
2. **Traza Multi-Etapa en Vivo (`<LiveStageTrace />`) → Resumen Colapsable (`<TraceSummaryCard />`):**
   - Antes del primer `delta` de texto, muestra tarjeta en vivo (`role="status"`, `aria-live="polite"`) con cada etapa (`context`, `voice`, `rbac`, `retrieval`, `tool_${round}_${idx}`, `compose`), etiquetas de negocio legibles (`TOOL_STAGE_LABELS`), argumentos clave resumidos (`Cliente · rango de fechas · query`) y **4 estados semánticos**:
     - `active`: pulso + spinner/ping.
     - `done`: check verde.
     - `blocked`: candado ámbar (restricción RBAC).
     - `error`: cruz roja (fallo controlado de herramienta/API).
   - **Regla de colapso:** Al completarse el turno, la traza en vivo desaparece y queda un resumen compacto de 1 línea (`"✓ Analizó N secciones · Área · 1.2s"` o `"✓ Consultó N herramientas · Alcance · 1.8s"`), desplegable bajo demanda con `grid-rows-[0fr] -> grid-rows-[1fr]` para auditar etapas, fuentes/líneas y modelo usado.
3. **Recomendaciones Interactivas "Click-Pap" (`<<OPCIONES>> Etiqueta corta::Prompt completo`):**
   - Al final de **toda** respuesta, el prompt exige una línea `<<OPCIONES>>` con 2 a 4 opciones separadas por `|`:
     `<<OPCIONES>> 📋 Ver pasos completos::Dame los pasos detallados para... | 📊 Tabla resumen::Muéstrame la tabla resumen de...`
   - El parser tolera viñetas/saltos si el modelo varía formato, deduplica por `prompt`, trunca de forma segura (`label <= 48`, `prompt <= 240`, máx. `4` chips) y soporta retrocompatibilidad con `suggestions?: string[]`.

---

## Pilar 4 — Renderizado Semántico, HITL, Resiliencia y Persistencia Acotada

1. **Renderizador Semántico Seguro (Cero `dangerouslySetInnerHTML`):**
   - Parsea líneas a bloques tipados (`heading`, `steps`, `bullets`, `callout`, `table`, `para`) y elementos inline:
     - `[[Botón]]` → `<kbd>` táctil con bisel inferior.
     - Pasos numerados (`1.`, `2.`) → riel vertical continuo con badges `tabular-nums`.
     - Avisos (`> Regla:`, `> Automático:`, `> Importante:`, `> Sin acceso:`) → callouts semánticos con ícono y color calibrado.
     - Tablas Markdown → contenedor `overflow-x-auto` con celdas `font-mono tabular-nums`.
     - Cursor pulsante anclado exclusivamente al último bloque con contenido mientras `isStreaming === true`.
2. **Citas Verificables *Origin-Aware* y *Brushing & Linking*:**
   - Para documentos/fuentes en línea, enlaza superíndices `[1]` con popovers que nacen desde el trigger (`transformOrigin: "bottom left"`); para análisis comparativos texto-gráfica, enlaza hover bidireccional mediante `activeId`.
3. ***Human-in-the-Loop* (HITL) para Acciones Mutantes (`<AgentActionConfirmationCard />`):**
   - Ningún agente ejecuta escrituras o sincronizaciones en silencio. Las herramientas de escritura retornan `proposedAction` para renderizar una tarjeta con badge de dirección/riesgo, `method + endpoint`, metadatos clave y botones explícitos (`Descartar` / `Confirmar`), o ejecución optimista `0ms` con ventana de gracia `Undo` de `4s` cuando la acción sea reversible.
4. **Sanitización de Errores RPC + Reintento en 1 Toque:**
   - Jamás exponer JSON de Google/API en UI. `formatAiErrorForUser()` traduce códigos (`401/403`, `429` con extracción de `retryDelay` en lenguaje humano, `503`, `timeout`), preservando errores de negocio limpios (`< 220` chars sin `{`), y el cliente muestra `<SanitizedAiErrorCard />` con botón `"Reintentar consulta"` ligado a `retryPrompt`.
5. **Higiene de Sesión y Persistencia Transaccional FIFO (`10 × 24`):**
   - **Concurrencia en cliente:** Guardia síncrona `inFlightRef` (anti-doble envío), cancelación limpia vía `AbortController` al abrir otro chat/cerrar/desmontar, y reset completo de RAM (`messages`, `chatId`, `chats`, `scope`) cuando cambia `user.uid`.
   - **Límites duros en DB:** Máximo `10` conversaciones por usuario y `24` mensajes por chat; sanitizador `stripUndefined()` antes de persistir (eliminando blobs `audioDataUrl` en memoria y acotando `tableRows` a `50` filas); poda FIFO ejecutada atómicamente dentro de `runTransaction` usando un único `orderBy('updatedAt', 'desc')` (cero índices compuestos).

---

## Mapa de Referencias de Código Listo para Producción

| Necesidad | Archivo de Referencia | Contenido Principal |
| :--- | :--- | :--- |
| **Traza, Click-Pap & Renderizador UI** | [`./references/agentic-ui-patterns-and-code.md`](./references/agentic-ui-patterns-and-code.md) | `<LiveStageTrace />`, `<TraceSummaryCard />`, `<QuickOptionsClickPapBar />` y `<SemanticAiMessageRenderer />` |
| **Reportes, HITL, Errores y Citas** | [`./references/visual-reports-hitl-and-citations.md`](./references/visual-reports-hitl-and-citations.md) | `<ProgressiveVisualReportCard />`, `<AgentActionConfirmationCard />` con `Undo`, `<SanitizedAiErrorCard />`, `<OriginAwareCitation />` y `<BrushingLinkReport />` |
| **Velocidad, Streaming y Orquestación** | [`./references/streaming-fastpaths-and-orchestration.md`](./references/streaming-fastpaths-and-orchestration.md) | Contratos NDJSON, `createAgentStreamFilter()`, `classifyQueryMode()`, `damerauLevenshteinDistance()`, Circuit Breaker multi-modelo, bucle multi-tool con síntesis forzada, `useAgentStreamChat()` (rAF 60fps + UTF-16 + `useSmartStreamScroll()`), `useVoiceCapture()` y persistencia FIFO `10×24` |

---

## Checklist de Auditoría AI / Chat UX (14 Puntos)

1. [ ] **Empty State:** ¿Evita orbes/robots genéricos, muestra ubicación + rol activo y ofrece `3–4` chips filtrados por ruta/RBAC?
2. [ ] **Guardrails `0ms`:** ¿Bloquea consultas fuera de dominio y usuarios sin permisos antes de llamar al modelo?
3. [ ] **Fast-Paths de Inferencia:** ¿Calibra `ThinkingLevel` (`MINIMAL` vs `LOW`) y `maxOutputTokens` según complejidad, y usa `0-Tool First Turn` en consultas abiertas?
4. [ ] **Normalización Pre-Prompt:** ¿Corrige typos de entidades críticas en RAM antes del turno del LLM y acota el historial a `4 turnos × 480 chars`?
5. [ ] **Voz en 1 Turno:** ¿Evita doble RTT enviando `audio + preview` directo al turno principal cuando hay dictado preliminar?
6. [ ] **Live Trace → Colapso:** ¿Muestra etapas reales (`active | done | blocked | error`) con etiquetas de negocio y colapsa en 1 línea al finalizar?
7. [ ] **Streaming `60fps`:** ¿Usa NDJSON sin buffering + suavizador `requestAnimationFrame` con protección UTF-16 y barrera `donePayload`?
8. [ ] **Hold-Buffer:** ¿Filtra `[TRANSCRIPCIÓN: ...]` y `<<OPCIONES>>` en streaming sin parpadeos ni pérdida de `<` legítimos?
9. [ ] **Smart Auto-Scroll + Zero-CLS:** ¿Se desengancha al instante si el usuario sube a leer y mantiene `CLS < 0.05`?
10. [ ] **Click-Pap:** ¿Cierra cada respuesta con `2–4` opciones accionables `Etiqueta::Prompt` alineadas al rol?
11. [ ] **Renderizado Seguro:** ¿Renderiza `[[Botón]]`, callouts, pasos con riel y tablas `tabular-nums` sin `dangerouslySetInnerHTML`?
12. [ ] **HITL & Citas/Brushing:** ¿Exige tarjeta de confirmación explícita (o `Undo` optimista) para toda escritura, y enlaza fuentes/gráficos cuando aplica?
13. [ ] **Circuit Breaker & Retry:** ¿Rota modelos ante `429/503/404`, sanitiza errores RPC y ofrece botón `"Reintentar consulta"` en UI?
14. [ ] **Higiene & FIFO:** ¿Bloquea doble envío con `inFlightRef`, limpia estado al cambiar de cuenta y poda chats a `10 × 24` en transacción atómica?
