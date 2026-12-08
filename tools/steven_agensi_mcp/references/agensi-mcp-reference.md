# Referencia Completa del MCP de `agensi` (`https://mcp.agensi.io/mcp/auth`)

Documento técnico de parámetros, categorías oficiales, reglas de validación y herramientas disponibles en el servidor MCP de **Agensi.io**.

---

## 1. Catálogo de Herramientas MCP (`agensi`)

### A. Gestión de Creador y Publicación (Seller)
| Herramienta | Cuándo usarla | Parámetros clave / Notas |
| :--- | :--- | :--- |
| `creator_status` | **Siempre primero** antes de crear o publicar. | `{}` -> Verifica `creator_mode`, `can_publish_free`, `can_publish_paid`, `payouts_connected`, `skills_by_status`. |
| `list_categories` | Para elegir hasta 3 `tags` oficiales válidos. | `{}` -> Lista los 4 grupos (`Develop`, `Grow`, `Operate`, `Create`) y sus slugs exactos. |
| `submit_skill` | Publicar una nueva skill en 2 pasos (Preview -> Confirm). | **Paso 1 (Preview):** Enviar `files: [{path, content}]` + metadata sin `confirm`. Devuelve `draft_id` (vigente 7 días). **Paso 2 (Publicar):** `{ draft_id, confirm: true }` sin reenviar `files`. Revisión Agensi: 24–48h. |
| `my_skills` | Verificar estado tras publicar o listar catálogo propio. | `{}` -> Devuelve `review_status` (`pending`, `live`, etc.), `security_status` (`pass`, `approved`), `pricing`, `uses`, `url`. |
| `update_skill` | Publicar una nueva versión (`v1.1`, `v1.2`, etc.). | `{ skill_slug, files, version?, changelog?, agensi_tools? }`. La versión `live` actual sigue activa hasta aprobar la nueva. |
| `edit_changelog` | Corregir notas de versión en `live` o `pending`. | `{ skill_slug, changelog, version? }`. Solo texto; no regresa a revisión. |
| `upload_skill_media` | Subir o reemplazar logo, capturas o video demo. | `{ skill_slug, logo?, screenshots?, demo_video_url? }`. Funciona tanto en `pending` como en `live`. |
| `get_skill_requests` | Investigar demanda real del mercado (qué piden los usuarios). | Útil para decidir qué skill construir o vender después. |
| `get_creator` | Consultar perfil público de un creador. | Parámetros de consulta de creador. |

### B. Descubrimiento, Carga y Compra (Buyer / Explorer)
| Herramienta | Uso exacto | Reglas críticas |
| :--- | :--- | :--- |
| `search_skills` | Buscar skills por necesidad. | `query`, `category` (slug), `sort` (`relevance`, `trending`, `newest`, `most_installed`, `best_rated`, `most_voted`), `limit` (default 5, máx 50), `reason`. *Tip:* Usa "uses" al reportar `install_count`. |
| `get_skill` | Inspeccionar o cargar una skill en la sesión actual. | `slug`, `reason`, opcional `file` / `path`. **Pagas:** Primero sin `confirm`; solo tras confirmación explícita del usuario pasar `confirm: true` (y `price_usd` / `topup_usd` si aplica). |
| `my_library` | Ver skills que el usuario ya posee. | `{}` |
| `my_credits` | Consultar saldo del usuario (llamarlo "balance" en dólares). | `{}` |
| `buy_credits` | Generar enlace de recarga de balance (desde \$5 USD). | Usar si el balance no cubre una compra o herramienta solicitada. |
| `review_skill` / `skill_feedback` / `get_popular` / `submit_skill_request` | Reseñar skills usadas, reportar feedback o ver populares. | Seguir prompts interactivos al usuario antes de enviar reseñas públicas. |

### C. Herramientas Cloud Hosteadas (`Agensi Tools`)
Para skills que orquestan generación de imagen, video, voz, música o datos sin requerir API keys al comprador:
- `find_tools` -> `skill_tools` / `set_skill_tools` -> `quote_tool` -> `run_tool` -> `check_job` (tareas lentas como video) -> `read_result` / `upload_file`.
- **Protocolo anti-doble cobro:** Si `quote_tool` indica `ask_first`, informa el precio y espera aprobación. Antes de volver a correr `run_tool`, consulta `quote_status(quote_id)` por si el usuario la ejecutó con el botón *Approve* de la UI.

---

## 2. Slugs Oficiales de Categorías (`list_categories`)

Usa **únicamente** estos slugs exactos en `tags` (normalmente 2–3 relevantes):

- **Develop:** `agents-orchestration`, `prompt-skill-engineering`, `llm-ops`, `frontend-web-apps`, `mobile-development`, `apis-backend`, `code-quality-review`, `testing-debugging`, `devops-cloud`, `data-databases`, `web3-crypto`, `security`, `technical-documentation`
- **Grow:** `marketing-seo`, `sales-lead-gen`, `social-media`, `ecommerce`, `digital-products`, `research-analysis`
- **Operate:** `business-operations`, `product-management`, `workflow-automation`, `productivity`, `finance-accounting`, `legal-compliance`, `trading-investing`, `hr-recruiting`
- **Create:** `writing-content`, `branding-design`, `ux-ui-design`, `image-video`, `education-learning`, `translation-localization`, `game-development`

---

## 3. Reglas Exactas de Campos en `submit_skill`

1. **`files`:** Array de objetos `{ "path": "SKILL.md", "content": "..." }`. Máximo **100 archivos / 5 MB** totales. Debe ser texto válido; **nunca `.mjs`** ni binarios. En el paso 2 (`confirm: true`), **no vuelvas a enviar `files`**.
2. **`requirements` y `optional_requirements`:**
   - Cada elemento debe tener **menos de 40 caracteres** (ej. `"Node.js 18+"`, `"Firebase CLI"`, `"macOS or Windows"`).
   - **NUNCA incluyas el agente IA del comprador** (como `"Claude Code"` o `"Cursor"`) en `requirements`; eso va en `compatibility_note`.
   - Para opciones combinadas usa 1 solo ítem corto (ej. `"Stripe or PayPal account"`).
   - Si no necesita nada externo al agente, pasa `nothing_needed: true`.
3. **`requirement_note`:** Máximo **300 caracteres** para aclaraciones cortas (ej. reinicios requeridos o permisos locales).
4. **`agensi_tools`:** Pasar `[]` cuando la skill sea autónoma y no invoque herramientas cloud facturadas por Agensi (evita vinculaciones automáticas no deseadas).
5. **`logo` y `screenshots`:**
   - `logo`: URL `https://` o `data:image/png;base64,...` (máximo **2 MB**). Alternativa web manual: `https://agensi.io/dashboard/submit?media-upload=logo`.
   - `screenshots`: hasta **6 imágenes** (máximo **5 MB** cada una).
6. **`pricing_type` y `price`:**
   - `"free"` (sin `price`),
   - `"paid"` (requiere `price` numérico en USD),
   - `"subscription"` (requiere `subscription_price_monthly`, opcional `annual_billing` y `annual_discount_percent` 0–50, default 17).
7. **Otros campos recomendados para máxima conversión:**
   - `summary` (subtítulo de 1 línea claro),
   - `keywords` (términos de búsqueda incluyendo nombres exactos de herramientas),
   - `use_cases` (3–4 bullets orientados a resultados),
   - `sample_input` + `sample_output` + `usage_example`,
   - `known_limitations`, `docs_url`, `support_method`, `faq` (hasta 10 preguntas/respuestas),
   - `permissions`: `{ "tools": [...], "file_scopes": [...], "hosts": [...], "notes": "..." }`.

---

## 4. Plantilla de Copywriting para `description` (Markdown)

```markdown
[Hook: Qué dolor o error real elimina esta skill en 2-3 líneas.]

### Before vs. After
- **Before:** [Qué falla hoy con un agente genérico: errores, pasos olvidados, tiempo perdido.]
- **After:** [Resultado determinista: pasos, validaciones visuales/técnicas y entregables exactos.]

### What's Included
- **[Módulo / Workflow 1]:** ...
- **[Módulo / Checklist 2]:** ...
- **[Scripts / Referencias]:** ...
- **Error Recovery Matrix:** Soluciones probadas para los fallos más frecuentes.

### Compatible Agents
Works with **Claude Code, Cursor, GitHub Copilot, Windsurf, Codex CLI, Google Antigravity**, and any `SKILL.md`-compatible agent.
```

---

## 5. URLs Clave de Creador

- **Panel de Skills:** `https://agensi.io/dashboard#my-skills`
- **Conectar / Revisar Pagos (Stripe / USDC):** `https://agensi.io/dashboard#my-skills/payouts`
- **Subida manual de archivos con binarios:** `https://agensi.io/submit`
- **Subida de logo:** `https://agensi.io/dashboard/submit?media-upload=logo`
