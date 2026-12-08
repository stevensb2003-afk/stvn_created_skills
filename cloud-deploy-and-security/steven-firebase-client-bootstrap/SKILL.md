---
name: steven-firebase-client-bootstrap
description: >
  Provisionador automatizado de proyectos Google Cloud + Firebase + Control Plane OIDC + App Hosting para arquitecturas multi-cliente de 1 solo código base (ramas demo y main).
  Configura el Control Plane (WIF OIDC, CRM_SHARED_GEMINI_API_KEY, Cloud DNS), aprovisiona proyectos cliente con 23 APIs, Blaze Billing, Firestore Native, Auth, Storage, reCAPTCHA Enterprise + App Check, 15 roles OIDC del deployer, IAM cross-project de solo lectura, Artifact Registry cleanup, Cloud Functions, migraciones Expand-and-Contract y monitoreo de flota.
  Actívalo cuando el usuario escriba "/steven-firebase-client-bootstrap", "/nuevo-cliente", "/firebase-bootstrap", "créame un nuevo Firebase Project", "provisionar cliente nuevo", "onboard cliente" o "conectar nuevo proyecto Firebase a GitHub".
---

# Provisionador Automático Multi-Cliente Firebase + Control Plane OIDC + App Hosting (`steven-firebase-client-bootstrap`)

Este skill automatiza el ciclo de vida multi-cliente sobre la arquitectura de **1 código base (`demo` → `main`) + 1 proyecto Firebase aislado por cliente + 1 Control Plane GCP (`ticocrm-control-plane`)** usando OIDC sin llaves JSON persistentes.

---

## 1. Principios de Arquitectura Multi-Cliente

1. **Reglas 100% Recicladas:** Todos los clientes comparten idénticos `firestore.rules`, `storage.rules` y `firestore.indexes.json` sin correos quemados (gobernados por roles dinámicos y Claim `platformDev: true`).
2. **Control Plane + OIDC Sin Secretos Estáticos (`scripts/setup-control-plane.mjs`):**
   - Crea el proyecto `ticocrm-control-plane` con **2 Service Accounts separadas (`CSO-04`)**: `demo-deployer` (solo rama `demo`) y `fleet-deployer` (solo rama `main`), Workload Identity Pool `github-pool` + OIDC Provider `github-provider`, secreto compartido `CRM_SHARED_GEMINI_API_KEY` y zona pública opcional Cloud DNS (`ticocrm-root`).
3. **23 APIs + Identidades Determinísticas + IAM Cross-Project (`scripts/provision-firebase-crm.mjs`):**
   - Habilita **23 APIs** en cada proyecto cliente (incluyendo `serviceusage`, `cloudresourcemanager`, `pubsub`, `iamcredentials`).
   - Pre-crea identidades `firebaseapphosting`, `eventarc`, `pubsub` y `firebase-app-hosting-compute@<project>` antes de asignar IAM (`tokenCreator`/`signBlob`, `firebasecloudmessaging.admin`, `run.invoker`, `eventarc.eventReceiver`, `firebaseapphosting.computeRunner`, `firebase.sdkAdminServiceAgent`) y bindings sin fallo silencioso sobre `CRM_VAULT_MASTER_KEY`.
   - Asigna **15 roles** al deployer correspondiente (`demo-deployer` o `fleet-deployer`) y otorga acceso **exclusivo de solo lectura (`secretAccessor` + `viewer`, NUNCA `secretVersionManager`)** sobre `CRM_SHARED_GEMINI_API_KEY` en el Control Plane.
   - Configura políticas de limpieza en Artifact Registry (`gcf-artifacts`, `firebaseapphosting-images`: `keepCount: 2`, borrar `> 7d`).
4. **Modo Pre-Dominio (`*.hosted.app`) vs Modo Dominio Propio (`Cloud DNS`):**
   - **Modo Pre-Dominio:** Deja el dominio propio en blanco; el sistema enlaza `https://<backendId>--<projectId>.us-central1.hosted.app`, congela auto-rollout en `main` (`rolloutPolicy.disabled = true`) y converge Auth, reCAPTCHA, `crm_system/platform_config` y `crm_settings/branding`.
   - **Modo Dominio Propio (Cloud DNS):** `scripts/bind-client-domain-gcloud.mjs` registra el dominio personalizado en Firebase App Hosting, aplica registros DNS idempotentes vía Cloud DNS REST API (unión en `TXT` preservando tokens `fah-claim=` previos y punto final `.` en FQDNs y targets `CNAME`), fusiona tanto `.hosted.app` como el dominio propio en Auth y reCAPTCHA, y valida/guarda la clave Web Push VAPID EC P-256 en `crm_secrets/integrations.webPush`.
5. **Rutas Firestore Reales (siembra `create-if-missing`):**
   - `crm_settings/branding` (`businessName`, `appCheckSiteKey`, `publicAppUrl`, paleta y branding)
   - `crm_settings/catalog_config`
   - `crm_settings/announcements`
   - `crm_system/tenant_license` (`planTier`, `subscriptionStatus`, `maxSeats`, `rolloutRing`, `aiQuota`, `enabledModules`)
   - `crm_system/bootstrap_guard` (solo `role=client`: guarda `tokenHash` SHA-256 de `setupToken` de un solo uso para `https://<host>/setup?claim=<TOKEN>`)
   - `crm_system/platform_config` (`canonicalAppUrl` solo-servidor, `nativeAppUrl`, `backendId`)
   - `config/app_version` (sincronizado con `package.json.version`)
   - `crm_system/schema_migrations` (gestionado por `scripts/run-fleet-migrations.mjs` bajo regla **Expand-and-Contract**)
   - `crm_secrets/integrations` (`webPush.vapidPublicKey` + `publicMeta`)

> [!CAUTION]
> **PROHIBICIÓN ESTRICTA SOBRE `/setup`:**
> **NUNCA** reclames la ruta `/setup?claim=<TOKEN>` usando tu correo de soporte, agencia o desarrollador (por ejemplo `stevensb.2003@gmail.com`). El enlace `/setup?claim=<TOKEN>` es de **uso único exclusivo para la cuenta del Propietario del cliente**. El acceso técnico de la agencia se otorga después mediante `npm run grant:platform-dev -- --project <PROJECT_ID> --email <DEV_EMAIL>`.

---

## 2. Flujo Interactivo Obligatorio (`ask_question`)

Antes de crear o mutar infraestructura en Google Cloud, pregunta siempre al usuario usando `ask_question`:

```json
{
  "questions": [
    {
      "question": "¿Qué operación de infraestructura multi-cliente deseas ejecutar?",
      "is_multi_select": false,
      "options": [
        "(Recommended) Onboarding guiado de Cliente Nuevo (npm run client:onboard)",
        "Provisionar / verificar Control Plane OIDC compartido (scripts/setup-control-plane.mjs)",
        "Enlazar dominio / App Hosting / VAPID a un proyecto existente (scripts/bind-client-domain-gcloud.mjs)",
        "Auditoría de flota y salud en vivo (npm run fleet:status -- --deep)"
      ]
    },
    {
      "question": "¿Qué modo de dominio utilizará este cliente?",
      "is_multi_select": false,
      "options": [
        "(Recommended) Modo Pre-Dominio (*.us-central1.hosted.app, sin DNS personalizado aún)",
        "Modo Dominio Propio vía Cloud DNS (*.ticocrm.com / dominio delegado en Control Plane)"
      ]
    }
  ]
}
```

---

## 3. Comandos Operativos del Repositorio

### A. Inicializar Control Plane (una sola vez por plataforma)
```bash
# Vista previa segura:
node scripts/setup-control-plane.mjs --project ticocrm-control-plane --repo stevensb2003-afk/crm-tico --dry-run

# Modo Pre-Dominio (sin Cloud DNS aún) o con --domain ticocrm.com:
node scripts/setup-control-plane.mjs --project ticocrm-control-plane --repo stevensb2003-afk/crm-tico [--domain ticocrm.com]
```
*(Si `CRM_SHARED_GEMINI_API_KEY` queda con 0 versiones, carga la llave de forma segura con `read -rsp` sin guardarla en disco).*

### B. Onboarding Guiado Completo de Cliente Nuevo (con Checkpoints en `.firebase/`)
```bash
# Vista previa:
node scripts/onboard-client.mjs --dry-run

# Asistente interactivo oficial:
npm run client:onboard
```
El asistente ejecuta automáticamente:
1. Captura de datos y reanudación por checkpoint (`.firebase/onboard-<projectId>.state.json`).
2. `scripts/provision-firebase-crm.mjs --seed --deploy-rules` (23 APIs, Blaze, Firestore Native, Auth, Storage, App Check, 15 roles OIDC, acceso cross-project a Gemini compartida, siembra `create-if-missing` y `bootstrap_guard`).
3. Entrega los enlaces de Firebase Console para conectar App Hosting (`main`) y generar VAPID key en Cloud Messaging; al presionar Enter autodescubre `backendId` vía REST y valida la clave VAPID P-256.
4. Ejecuta `scripts/bind-client-domain-gcloud.mjs` (desactiva auto-rollout en `main`, aplica Cloud DNS si hay dominio propio, fusiona `.hosted.app` + dominio en Auth/reCAPTCHA, actualiza `platform_config`/`branding` y guarda VAPID).
5. Corre `npm --prefix functions ci`, despliega Functions y ejecuta `scripts/run-fleet-migrations.mjs`.
6. Actualiza `deploy/clients.manifest.json` preservando `rolloutRing`, `backendId` y `active`.
7. Ejecuta sondas `--verify-only` y entrega `https://<host>/setup?claim=<TOKEN>` listo para el propietario del cliente.

### C. Monitoreo de Flota y Migraciones
```bash
# Salud HTTP/TLS paralela (/api/version vs package.json.version):
npm run fleet:status

# Inspección profunda (licencia, cuota IA % consumido y migraciones aplicadas):
npm run fleet:status -- --deep

# Ejecutar migraciones Expand-and-Contract manualmente en un proyecto:
node scripts/run-fleet-migrations.mjs --project <PROJECT_ID> --dry-run
node scripts/run-fleet-migrations.mjs --project <PROJECT_ID>
```

### D. Post-Setup: Acceso Técnico Platform Developer
Una vez que **el propietario del cliente** haya reclamado `/setup?claim=<TOKEN>`:
```bash
npm run grant:platform-dev -- --project <PROJECT_ID> --email <CORREO_SOPORTE>
```

---

## 4. Verificación Obligatoria Post-Creación

Siempre valida el estado final sin mutar recursos:
```bash
node scripts/provision-firebase-crm.mjs --project "<PROJECT_ID>" --verify-only
node scripts/bind-client-domain-gcloud.mjs --project "<PROJECT_ID>" --verify-only
npm run fleet:status -- --deep
```
