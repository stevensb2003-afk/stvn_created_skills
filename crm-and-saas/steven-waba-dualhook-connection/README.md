# `steven-waba-dualhook-connection` (v5.6)

Skill maestra **100% autocontenida** para diseñar, aprovisionar desde terminal, construir desde cero (`crm-from-scratch`), orquestar por olas multi-agente, desplegar en flujo GitHub 2-ramas (`demo` → `main` multi-cliente), extender con add-ons comerciales y auditar un **CRM Omnicanal** sobre **WhatsApp Business Dualhook (`v25.0`, Coexistencia `smb_message_echoes`)**, **Instagram Direct** y **Facebook Messenger**, con **Catálogo Maestro Parametrizable** (`crm_settings/catalog_config` + Buscador CABYS en vivo), **Arquitectura IA Token-Densa (`<slug>_ai_agent_docs/` + Poda RBAC + `Click-Pap`)**, **POS de 4 Modos** y **Facturación Electrónica Costa Rica Hacienda DGT v4.4 (`XAdES-EPES` + XSD offline)**.

---

## ✨ Novedades Destacadas (v5.6)

* **Chat Workspace Pro & Audio Sincronizado (`v5.6`):** controlador compartido de reproducción de notas de voz con velocidades sincronizadas (`1x → 1.5x → 2x`), waveform determinístico, edición de mensajes (`15 min`), aviso automático determinístico sin IA ante mensajes temporales (`131060` / `131051`, `TempMessageAutoReplyCard`) y guardado unificado en vivo de ubicación de entrega.
* **Erradicación Total de `limit(300)` y Búsqueda Indexada Profunda (`v5.6`):** estándar transversal anti-`limit(300)` en buscadores y filtros de todos los módulos CRM + Sidebar Híbrida anti-evicción (`LIVE_LIMIT = 80` + `loadMoreTabHistory`) y búsqueda histórica total en `collectionGroup(messages)` con `searchTokens`.
* **POS Auditado (`PosGlobalDiscountBar`) & Reglas Canónicas de Catálogo (`v5.5`–`v5.6`):** barra global de descuentos auditada (6 hallazgos blindados), checkout modular, regla de precio final único (`price_final` vs `price_unit` a 5 decimales), constructor visual de SKUs (3 letras), idempotencia, Kardex paginado, `crm_settings/catalog_config` y **Buscador CABYS en vivo**.
* **Wizard Interactivo de 5 Rondas (`Ronda 0` + `Rondas 1..4`) & Protocolo por Olas:** captura `PROJECT_ID`, país fiscal, moneda y reglas del catálogo antes de escribir código, y despacha construcción paralela en 3 Olas disjuntas.
* **Ingeniería IA & Copiloto de Alta Eficiencia (`Blueprint 15`):** estándar `<slug>_ai_agent_docs/` (`< 500` líneas, doble TOC `Lxxx-Lyyy`, tags `[ROL: ...]`), **Poda Física RBAC Pre-LLM**, Streaming SSE **`Click-Pap`** (`<<OPCIONES>>`), serialización 1-línea (`-65%` a `-90%` tokens), Prefix Caching, Circuit Breaker multi-ámbito y `crm_help_chats`.
* **Auditor Forense Ampliado (`audit-crm-forensic.mjs`):** `14` controles estáticos (incluyendo erradicación de `limit(300)` y consistencia de activos Chat `v5.6`, `0` escrituras `lastMessageAt: null`, `131051`/`131060` + índice `searchTokens`, `0` fugas de `price_cost` en `web_catalog`, higiene `<slug>_ai_agent_docs/` y privacidad de `crm_help_chats`) + **Checklist Forense de 66 puntos**.

---

## 📂 Estructura de la Skill

| Elemento | Descripción |
| :--- | :--- |
| [`SKILL.md`](./SKILL.md) | Especificación maestra v5.6 (Ronda 0 + Fases 0 a 8, Wizard Interactivo de 5 Rondas, Protocolo Multi-Agente por Olas, estándar anti-`limit(300)` y Checklist Forense de 66 puntos). |
| [`references/`](./references/) | **15 blueprints modulares (`01` a `15`):** Design System/Tooltips/Favicon SVG, Chat Workspace + Sidebar Híbrida/Búsqueda Total, Settings Hub (8 tarjetas), IA Automations + Blindaje `131051`, Directorio/Analytics, POS Global 4 Modos, Meta Omnicanal, RBAC/Invites/Licensing, Banners/Theming/Copiloto, Extensión Multi-Cliente, Hacienda CR v4.4, Entregas/Agenda/Proyectos, Catálogo Parametrizable/CABYS/Cuentas/Excel, Add-Ons B2B (`admin_preview`)/PWA, y Arquitectura KB `<slug>_ai_agent_docs/` + Eficiencia IA (`Blueprint 15`). |
| [`scripts/`](./scripts/) | **8 scripts CLI/motores `.mjs`:** `provision-firebase-crm.mjs` (con `--fiscal-code-mode` y `--sku-mode` + seed `catalog_config`), `audit-crm-forensic.mjs` (14 controles estáticos), `preflight-and-drift-sentinel.mjs`, `sign-and-validate-v44.mjs`, `hacienda-math-and-clave-v44.mjs`, `hacienda-xml-builder-v44.mjs`, `dgt-error-humanizer.mjs`, `generate-lab-p12.mjs`. |
| [`resources/`](./resources/) | Esquemas XSD oficiales v4.4 (`resources/xsd/v4.4/*.xsd`) y `xmldsig-core-schema.xsd`. |

---

## ⚙️ Prerrequisitos

* Node.js 18+, `gcloud` CLI, `firebase-tools` (para aprovisionamiento Firebase Blaze + Firestore Native + App Check).
* `openssl` y `xmllint` si se utiliza validación local de firma y XSD para Hacienda CR v4.4.

## 🚀 Instalación y Uso Rápido

```bash
./install.sh --skill steven-waba-dualhook-connection

# Aprovisionamiento inicial (Fase 0) con modo fiscal y regla SKU de catálogo:
node ~/.gemini/config/skills/steven-waba-dualhook-connection/scripts/provision-firebase-crm.mjs \
  --project <PROJECT_ID> --region us-central1 --role <demo|client> \
  --dev-emails <TU_CORREO_DEV> --fiscal-code-mode cabys_cr_api \
  --sku-mode prefix_origin_sub_seq --seed

# Auditoría forense estática (14 controles):
node ~/.gemini/config/skills/steven-waba-dualhook-connection/scripts/audit-crm-forensic.mjs .
```

**Triggers:** `/steven-waba-dualhook-connection`, `/waba-dualhook`, `/dualhook-crm`, `/whatsapp-crm-setup`, `/waba-audit`, `/facturacion-hacienda`, `/hacienda-v44`.
