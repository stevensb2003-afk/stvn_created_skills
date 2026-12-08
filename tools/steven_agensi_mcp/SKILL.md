---
name: steven_agensi_mcp
description: >
  Guía maestra y runbook operativo para mantener conectada la integración MCP de Agensi.io (OAuth 2.1 vía mcp-remote), convertir o despersonalizar skills locales (steven-* o plugins) en paquetes estándar SKILL.md multi-agente, auditar seguridad de 8 puntos, generar íconos PNG, redactar listings optimizados y publicar, actualizar o gestionar ventas y herramientas en Agensi.io.
  Actívalo cuando el usuario mencione "/steven_agensi_mcp", "steven_agensi_mcp", "agensi", "subir skill a agensi", "vender skill", "publicar en agensi", "actualizar skill en agensi", "estado de mis skills en agensi", "conectar agensi mcp" o quiera buscar/comprar skills y herramientas del marketplace Agensi.
---

# `steven_agensi_mcp` — Operación Completa en Agensi.io (Conexión, Empaquetado Pro y Publicación)

Este skill documenta de punta a punta la conexión permanente con el MCP de **Agensi.io** y el flujo reproducible exacto para tomar skills creadas localmente (por ejemplo `steven-*` en `~/.gemini/config/skills/` o plugins propios), adaptarlas al formato estándar multi-agente (`Claude Code`, `Cursor`, `GitHub Copilot`, `Windsurf`, `Codex CLI`, `Antigravity`), pasar el escaneo de seguridad de Agensi sin errores y publicarlas o actualizarlas para venderlas.

---

## 1. Arquitectura de Conexión Permanente (`agensi` MCP) y Health Check

### Configuración registrada en Antigravity
En `~/.gemini/config/mcp_config.json`, bajo `mcpServers`:

```json
"agensi": {
  "command": "npx",
  "args": [
    "-y",
    "mcp-remote",
    "https://mcp.agensi.io/mcp/auth"
  ]
}
```

- **Cómo funciona:** `mcp-remote` actúa como puente `stdio <-> Streamable HTTP` hacia `https://mcp.agensi.io/mcp/auth` usando **OAuth 2.1 + PKCE**.
- **Persistencia:** La sesión OAuth autorizada queda guardada localmente en `~/.mcp-auth/mcp-remote-v1/`, por lo que Antigravity permanece conectado entre conversaciones sin necesidad de pedir API keys.

### Paso 0 Obligatorio (Health Check antes de cualquier publicación o gestión)
Antes de preparar o subir cualquier skill, llama siempre a:
1. `agensi::creator_status({})`
2. Verifica en la respuesta:
   - `status: "ok"`
   - `creator_mode: true`
   - `can_publish_free: true`
   - `can_publish_paid: true` y `payouts_connected: true` (si `payouts_connected` fuese `false`, indica configurar Stripe/USDC en `https://agensi.io/dashboard#my-skills/payouts`).

### Protocolo de Reconexión (Si el MCP no responde o expiró el OAuth)
1. Verifica que la entrada `"agensi"` siga intacta en `~/.gemini/config/mcp_config.json`.
2. **Prohibido:** NUNCA pidas al usuario tokens, API keys ni cookies pegadas en el chat, NUNCA cambies a una conexión anónima y NUNCA leas archivos internos de `~/.mcp-auth/`.
3. Si alguna herramienta devuelve enlace de inicio de sesión o falla OAuth, muestra la URL exacta de autorización al usuario, pide que inicie sesión y pulse **Allow**, y luego reconecta/reintenta `creator_status`.

---

## 2. Reglas Inquebrantables (Iron Laws)

1. **Aislamiento Total de Fuentes:** NUNCA edites ni sobrescribas las skills locales originales (`~/.gemini/config/skills/steven-*` o repositorios activos). Copia o sintetiza siempre la versión exportable dentro de un staging limpio en `~/.gemini/antigravity/scratch/agensi-exports/<slug-en-kebab-case>/`.
2. **Protección de Precios Pro:** NUNCA publiques una skill comercial como `"free"`, ni siquiera temporalmente para probar, si llegara a bloquearse el cobro.
3. **Auditoría 8/8 Obligatoria antes de subir:** Ninguna skill pasa a `submit_skill` ni `update_skill` sin aprobar `8/8 PASS` con `./scripts/audit_and_pack.py`.
4. **Confirmación de Cobros al Comprar o Usar Tools:** Si operas como comprador (`get_skill` pago o `run_tool` con `ask_first`), muestra el precio exacto en dólares y espera confirmación explícita antes de confirmar.

---

## 3. Flujo Reproducible en 6 Fases para Subir y Vender una Skill en Agensi

Sigue estas 6 fases en orden estricto cada vez que el usuario quiera convertir o publicar una skill en Agensi.io:

### Fase 1 — Auditoría de la Skill Origen y Estrategia Comercial
1. Lee completa la skill o plugin de origen y consulta las categorías activas con `agensi::list_categories({})`.
2. Decide con el usuario el posicionamiento:
   - **Gratis (`pricing_type: "free"`):** Ideal como embudo de entrada (onboarding, diagnóstico, validador rápido). *Nota:* Agensi rechaza wrappers triviales sin valor real; incluso la skill gratuita debe resolver un problema concreto.
   - **De Pago (`pricing_type: "paid"`, \$5–\$25+ USD pago único) o Suscripción (`"subscription"`):** Para flujos completos de producción, automatización avanzada o playbooks especializados. Agensi otorga un **boost de `1.25x` en relevancia de búsqueda** a las skills de pago.
3. Desacopla cualquier referencia exclusiva de Antigravity (paths internos, subagentes propietarios, nombres de herramientas exclusivas) para que funcione de forma portable en **Claude Code, Cursor, GitHub Copilot, Windsurf, Codex CLI y Antigravity**.

### Fase 2 — Despersonalización y Redacción Estándar (`SKILL.md` + `references/`)
Lee `./references/skill-packaging-checklist.md` completo antes de escribir los archivos en `~/.gemini/antigravity/scratch/agensi-exports/<kebab-slug>/`.

Reglas clave que debes aplicar en esta fase:
- **Idioma comercial:** Redacta `SKILL.md` y los campos del listing público en **inglés** (para captar el tráfico global de Agensi), agregando la regla: `Language Rule: Always reply in the user's preferred language (e.g., English, Spanish)` y ejemplos de triggers en inglés y español.
- **Nombre obligatorio en Agensi (`kebab-case`):** Tanto la carpeta exportada como el `name:` del frontmatter YAML deben ir en minúsculas con guiones (`mi-skill-pro`, nunca guiones bajos `_`).
- **Cero código `.mjs`:** Si necesitas scripts Node.js en `scripts/`, escríbelos siempre como **CommonJS `.js`** (`'use strict'; const ... = require(...);`), ya que `submit_skill` rechaza archivos `.mjs`.
- **Cero rastros privados o falsos positivos:** Elimina rutas locales personales, nombres de clientes/proyectos privados, comentarios HTML y referencias literales a lectura de variables de entorno o comandos destructivos.

### Fase 3 — Auditoría de 8 Puntos, Logo PNG (`256x256`) y `.zip` Local
1. Ejecuta el validador estricto incluido en esta skill:
   ```bash
   python3 ~/.gemini/config/skills/steven_agensi_mcp/scripts/audit_and_pack.py \
     ~/.gemini/antigravity/scratch/agensi-exports/<kebab-slug> \
     --zip ~/.gemini/antigravity/scratch/agensi-exports/zips/<kebab-slug>.zip
   ```
   - Exige `8/8 PASS` (`AUDIT_PASSED_8_OF_8`). Si falla algún punto, corrige en la carpeta exportada y re-ejecuta hasta obtener `8/8 PASS`.
   - Si la skill documenta integraciones con APIs externas explícitas, declara los hosts en `SKILL.md` y `permissions.hosts`, y autorízalos en el script con `--allow-host api.ejemplo.com`.
2. Genera un ícono limpio `256x256` PNG (o usa uno provisto por el usuario):
   ```bash
   python3 ~/.gemini/config/skills/steven_agensi_mcp/scripts/make_skill_logo.py \
     --text "SK" --bg "#0F172A" --accent "#38BDF8" --fg "#F8FAFC" \
     --out ~/.gemini/antigravity/scratch/agensi-exports/logos/<kebab-slug>.png \
     --print-data-url
   ```
   El comando imprime el `data:image/png;base64,...` listo para pasar en el parámetro `logo` de `submit_skill` (máx 2 MB).

### Fase 4 — Subida en 2 Pasos vía `agensi::submit_skill` (`draft_preview` -> `confirm: true`)
Consulta `./references/agensi-mcp-reference.md` para la especificación exacta de cada parámetro y la plantilla de copywriting.

1. **Paso A — Enviar borrador (`confirm` omitido):**
   - Lee todos los archivos de texto de `<kebab-slug>/` (`SKILL.md`, `references/*`, `scripts/*`) y pásalos completos en `files: [{ "path": "...", "content": "..." }]`. *(Nota: nunca metas imágenes PNG dentro de `files`; el logo va en `logo` y capturas en `screenshots`).*
   - Incluye metadata completa optimizada:
     - `name`, `summary` (1 línea), `description` (markdown con hook + *Before vs. After* + *What's Included*),
     - `pricing_type` (`"free"`, `"paid"` o `"subscription"`) + `price` en USD,
     - `tags` (máx 3 slugs válidos obtenidos de `list_categories`), `keywords`,
     - `requirements` (ítems **menores a 40 caracteres cada uno**, sin mencionar el agente IA del comprador), `optional_requirements`, `requirement_note` (máx 300 chars),
     - `agensi_tools: []` (o IDs reales de `find_tools` si usa herramientas cloud de Agensi),
     - `compatibility_note`, `known_limitations`, `permissions` (`tools`, `file_scopes`, `hosts`, `notes`), `use_cases`, `sample_input`, `sample_output`, `usage_example`, `faq`, `version: "1.0"`, `logo`.
2. **Paso B — Validar `draft_preview` y confirmar:**
   - Revisa `draft_preview`: confirma `file_count`, `pricing`, `media.logo: "will be uploaded"` y que no haya campos mal interpretados.
   - Si el usuario ya aprobó el precio y enfoque, llama inmediatamente a:
     ```json
     { "draft_id": "<DRAFT_ID>", "confirm": true }
     ```
     **No reenvíes `files`** al confirmar; solo pasa `draft_id` y `confirm: true` (más cualquier campo puntual a corregir).

### Fase 5 — Verificación Post-Publicación (`my_skills`)
1. Llama a `agensi::my_skills({})`.
2. Verifica que aparezca el registro con:
   - `pricing` exacto (`Free`, `$12`, `$15`, etc.),
   - `security_status`: `"pass"` o `"approved"`,
   - `review_status`: `"pending"` (la revisión humana de Agensi demora 24–48h) o `"live"`.
3. Entrega al usuario el resumen con el enlace público del listing (`https://agensi.io/skills/<slug>`) y su panel (`https://agensi.io/dashboard#my-skills`).

### Fase 6 — Mantenimiento y Nuevas Versiones (`update_skill`, `edit_changelog`, `upload_skill_media`)
- **Subir nueva versión (`v1.1`, `v1.2`):** Ejecuta la auditoría 8/8 en local y llama a `agensi::update_skill` con `skill_slug`, paquete completo `files`, `version` nueva y `changelog` (hasta 2,000 chars). La versión `live` actual sigue vendiéndose sin interrupciones hasta que aprueben la actualización.
- **Corregir notas de lanzamiento:** Usa `agensi::edit_changelog` (solo texto; no reinicia revisión).
- **Cambiar logo, screenshots o video demo:** Usa `agensi::upload_skill_media` (acepta hasta 6 `screenshots` + `logo` + `demo_video_url`, funciona tanto en `pending` como en `live`).

---

## 4. Uso del Marketplace como Comprador o Explorador

Cuando el usuario busque habilidades existentes o herramientas cloud sin API keys propias:
- **Buscar / Descubrir:** `search_skills` (puedes filtrar por `category` de `list_categories` y ordenar por `relevance`, `trending`, `newest`, `most_installed`, `best_rated`, `most_voted`).
- **Cargar / Comprar:** Llama primero a `get_skill` sin `confirm`. Para skills gratuitas o ya adquiridas (`my_library`) devuelve el `SKILL.md` en el acto; si es de pago, muestra el precio en dólares de su balance (`my_credits`) o el link de Stripe y espera confirmación explícita antes de pasar `confirm: true` (y si un paquete es grande, carga archivos individuales con el parámetro `file`). Nunca guardes skills compradas dentro de carpetas del proyecto; cárgalas frescas con `get_skill` en cada sesión.
- **Herramientas Cloud de Agensi:** Consulta `find_tools` -> `quote_tool` (mismo protocolo `runs_without_asking` vs `ask_first` + verificar `quote_status` antes de re-ejecutar `run_tool`). Consulta el detalle completo en `./references/agensi-mcp-reference.md`.
