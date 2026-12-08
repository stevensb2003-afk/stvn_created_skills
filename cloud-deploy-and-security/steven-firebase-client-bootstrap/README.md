# `steven-firebase-client-bootstrap`

Provisionador automatizado de proyectos **Google Cloud + Firebase + Control Plane OIDC + App Hosting** desde CLI/REST para arquitecturas multi-cliente de **1 solo código base** con flujo de 2 ramas (`demo` → `main`) y reglas de seguridad 100% recicladas.

---

## ⚙️ Qué Automatiza

* **Control Plane OIDC:** configuración de Workload Identity Federation (WIF OIDC), `CRM_SHARED_GEMINI_API_KEY` y Cloud DNS (con modo pre-dominio).
* **Onboarding Guiado Multi-Cliente con Checkpoints (`.firebase/`):** creación/vinculación de `PROJECT_ID`, activación de las 23 APIs Cloud requeridas, vinculación de facturación Blaze y despliegue de App Hosting.
* Creación de **Cloud Firestore** en modo `FIRESTORE_NATIVE`, **Authentication** (Email/Password y dominios autorizados) y bucket de **Cloud Storage**.
* Registro de **Web App SDK**, **reCAPTCHA Enterprise + Firebase App Check**, reglas recicladas (`firestore.rules`, `storage.rules`, `firestore.indexes.json`) y registro en `deploy/clients.manifest.json`.
* **Monitoreo de Flota & Migraciones:** salud HTTP/TLS paralela (`/api/version`), inspección profunda (licencias, cuotas IA, migraciones) y ejecución Expand-and-Contract.

---

## 📂 Contenido de esta Carpeta

* [`SKILL.md`](./SKILL.md) — Principios multi-cliente, flujo interactivo `ask_question`, ejecución `--dry-run` / real y verificación `--verify-only`.
* [`references/github-actions-demo-main-multiclient.md`](./references/github-actions-demo-main-multiclient.md) — Workflows `deploy-demo.yml`, `deploy-clients.yml`, protección de `main` y seed Día 0.
* [`scripts/provision-firebase-project.mjs`](./scripts/provision-firebase-project.mjs) — Script CLI automatizado.

## 🚀 Instalación y Triggers

```bash
./install.sh --skill steven-firebase-client-bootstrap
```

**Triggers:** `/steven-firebase-client-bootstrap`, `/nuevo-cliente`, `/firebase-bootstrap`, `provisionar cliente nuevo`.
