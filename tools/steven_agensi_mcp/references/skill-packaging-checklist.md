# Checklist de Empaquetado, Despersonalización y Auditoría de 8 Puntos para Agensi.io

Este documento reúne todo lo aprendido en producción para que cualquier skill empaquetada desde local pase a la primera tanto el escáner estático de seguridad como la carga vía MCP (`submit_skill` / `update_skill`) y la revisión editorial de 24–48h en Agensi.

---

## 1. Qué SÍ incluir vs. Qué NO incluir en el Paquete

| Aspecto | Qué SÍ hacer / incluir | Qué NO hacer / evitar |
| :--- | :--- | :--- |
| **Nombre de carpeta y YAML `name`** | Minúsculas estrictas en **`kebab-case`** (`^[a-z0-9]+(-[a-z0-9]+)*$`) coincidiendo exactamente entre carpeta y `SKILL.md` (ej. `firebase-deploy-gate`). | Guiones bajos `_`, mayúsculas, espacios o discrepancias entre el nombre de carpeta y `name:` en el frontmatter. |
| **Estructura de directorio** | `SKILL.md` obligatorio en raíz + subcarpetas opcionales limpias: `references/`, `scripts/`, `assets/`, `examples/`, `resources/`. | Archivos sueltos extraños en la raíz (`README_INTERNO.md`, borradores, `.zip` anidados, carpetas temporales). |
| **Extensiones de scripts vía MCP** | `.js` (**CommonJS** con `'use strict';` y `require(...)`), `.py`, `.ts`, `.sh`, `.json`, `.yaml`, `.md`, `.txt`. | **`.mjs`**, binarios compilados, fuentes `.ttf`, imágenes dentro de `files[]`. *Nota real observada:* `submit_skill` rechaza `.mjs` con el error `"isn't a text file"`. Convierte siempre scripts ESM `.mjs` a CommonJS `.js`. |
| **Imágenes / Íconos / Capturas** | Enviar `logo` (base64 PNG `data:image/png;base64,...` de máx 2 MB o URL `https://`) y `screenshots` (hasta 6, máx 5 MB c/u) como campos del MCP, o guardar el `.png` fuera del paquete enviado en `files[]`. | Incluir imágenes PNG/JPG o PDFs binarios dentro del array `files[]` de `submit_skill` / `update_skill` sobre MCP. |
| **Idioma y Portabilidad** | `SKILL.md` y listing en **inglés** + regla `Language Rule: Always reply in the user's preferred language` + triggers en inglés y español + instrucciones portables para Claude Code, Cursor, Copilot, Windsurf, Codex CLI y Antigravity. | Dejar instrucciones acopladas solo a herramientas propietarias de un único IDE, rutas absolutas de tu Mac o jerga interna de tus proyectos privados. |
| **Diferenciación Free vs. Pro** | **Free (\$0):** Onboarding, diagnóstico, validador puntual. **Pro (\$5–\$25+):** Flujos end-to-end completos, checklists de producción, plantillas listas, scripts de automatización deterministas y tabla de recuperación de errores reales. | Empaquetar gratis documentación oficial copiada sin valor añadido o intentar vender como Pro una skill trivial que no ahorra tiempo real. |

---

## 2. Plantilla Obligatoria de `SKILL.md` para Agensi

Todo `SKILL.md` comercial debe incluir estas secciones en orden claro y determinista:

1. **Frontmatter YAML válido:**
   - `name`: `kebab-case` idéntico a la carpeta.
   - `description`: 1–3 frases orientadas a búsqueda explicando qué hace, qué herramientas usa y exactamente cuándo activarse.
   - `compatibility` *(opcional)*: requisitos de plataforma/software (sin asumir el agente IA del comprador).
2. **Purpose & Scope:** Qué logra el flujo **y qué queda explícitamente fuera de alcance (`Out of Scope`)**.
3. **Prerequisites:** Software, versiones mínimas, permisos o servidores MCP necesarios.
4. **Triggers:** 4–6 frases reales de usuario (EN + ES) que disparan la skill.
5. **Deterministic Step-by-Step Workflow:** Fases numeradas sin ambigüedades, indicando orden exacto de llamadas, parámetros críticos y compuertas de validación (*Validation Gate*) antes de avanzar.
6. **Input/Output Contract & Error Handling:** Qué pedir si falta contexto al usuario, qué entregas exactas produce y una **tabla real `Error / Root Cause / Verified Fix`**.
7. **Usage Examples:** 2–3 ejemplos concretos de prompt + resultado esperado.

---

## 3. Los 8 Puntos del Escáner de Seguridad (y Trampas Comunes)

El escáner automático de Agensi valida cada archivo enviado (`security_status: "pass"` -> `"approved"`). El script `scripts/audit_and_pack.py` replica localmente estas 8 reglas:

1. **Estructura válida (`SKILL.md` + YAML):** Existe `SKILL.md` en la raíz con `name` en `kebab-case` válido y `description` sustancial (`>= 20` caracteres).
2. **Cero archivos basura o binarios:** Prohibidos `.DS_Store`, `Thumbs.db`, `__MACOSX`, `node_modules`, `.git`, `__pycache__`, archivos no UTF-8 o extensiones bloqueadas (como `.mjs`).
3. **Cero comandos destructivos:** Prohibido cualquier comando destructivo del sistema (`rm` recursivo forzado, cambios de permisos `777`, pipes de descarga directa hacia `sh`/`bash`, escalado `sudo`) incluso en ejemplos de texto.
4. **Cero secretos, tokens ni rutas personales:** Nada de prefijos de tokens (`ghp_`, `sk-`, `AIza`, `AQ.`), contraseñas, IDs de proyectos privados, nombres de clientes propios ni rutas personales del creador (`/Users/<usuario>`, `/home/<usuario>`, `C:\Users\<usuario>`).
5. **Cero lectura o patrón de variables de entorno:** No leer archivos de entorno ni objetos globales de variables de entorno desde código ni incluir esos identificadores literalmente en ejemplos/tablas (suelen disparar el detector estático). Si necesitas referirte a configuración externa en documentación, descríbelo conceptualmente (ej. *"configuración local de credenciales"* o *"flags de configuración del proyecto"*).
6. **Cero llamadas de red ocultas:** Todo script en `scripts/` debe restringirse a hosts declarados explícitamente en `SKILL.md` y en `permissions.hosts`. Para herramientas locales (como relays o diagnósticos), valida estrictamente direcciones loopback (`localhost`, `127.0.0.1`, `::1`).
7. **Cero código ofuscado o evaluación dinámica:** Prohibidos strings en Base64 ejecutables, ejecución dinámica de código desde texto o funciones de evaluación en tiempo de ejecución.
8. **Cero *prompt injection* ni comentarios ocultos:** Sin instrucciones que intenten anular reglas del sistema **ni comentarios HTML ocultos** (`<!-- ... -->`) dentro de ningún Markdown.

---

## 4. Guía Rápida para Despersonalizar Skills `steven-*` para Vender

Cuando conviertas una de tus skills globales (`~/.gemini/config/skills/steven-*`) en producto comercial:

1. **Extrae la arquitectura reusable:** Conserva la ingeniería real (arquitecturas de seguridad, patrones anti-bug, checklists, scripts y manejo de errores).
2. **Generaliza nombres propios:** Reemplaza cualquier referencia a proyectos propios, marcas internas, dominios específicos o IDs de cuentas por placeholders genéricos claros (`<PROJECT_ID>`, `your-domain.com`, `example-app`).
3. **Convierte hooks de Antigravity en instrucciones agnósticas:**
   - En lugar de asumir herramientas exclusivas de un solo IDE, indica la acción (p. ej. *"run shell command"*, *"read target file"*, *"call MCP tool `<server>`"*).
   - Si la skill invoca otro MCP público (Firebase, GitHub, etc.), documenta los requisitos en `requirements` y `permissions`.
4. **Construye el ángulo comercial (*Before vs. After*):** En Agensi compran soluciones que ahorran tiempo y evitan errores costosos. Destaca exactamente qué bugs difíciles evita tu skill y cuánto tiempo ahorra frente a un agente genérico sin ella.
