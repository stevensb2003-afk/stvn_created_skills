# `steven_agensi_mcp`

Guía maestra y runbook operativo para mantener conectada la integración **MCP de Agensi.io** (OAuth 2.1 vía `mcp-remote`), convertir y sanear skills locales hacia paquetes comerciales vendibles sin modificar las fuentes originales, auditar su empaquetado (`.zip`), generar logos profesionales y publicar/gestionar listings en el marketplace de Agensi.io.

---

## ⚙️ Qué Incluye

* **Health Check & Conexión Permanente (`agensi` MCP):** configuración de `mcp_config.json`, diagnóstico OAuth y verificación de identidad de creador.
* **Staging Aislado & Auditoría Automática:** copia/síntesis en `~/.gemini/antigravity/scratch/agensi-exports/<slug>/` validando seguridad, cero secretos/rutas locales y empaquetado limpio con `scripts/audit_and_pack.py`.
* **Generación de Identidad Visual:** creación de logos consistentes mediante `scripts/make_skill_logo.py`.

---

## 📂 Contenido de esta Carpeta

* [`SKILL.md`](./SKILL.md) — Runbook completo de conexión, auditoría, empaquetado y publicación en Agensi.io.
* [`references/agensi-mcp-reference.md`](./references/agensi-mcp-reference.md) — Referencia de herramientas del servidor MCP `agensi`.
* [`references/skill-packaging-checklist.md`](./references/skill-packaging-checklist.md) — Checklist obligatorio antes de empaquetar y subir una skill.
* [`scripts/audit_and_pack.py`](./scripts/audit_and_pack.py) — Validador de seguridad/estructura y empaquetador `.zip`.
* [`scripts/make_skill_logo.py`](./scripts/make_skill_logo.py) — Generador de logos PNG para listings de skills.

## 🚀 Instalación y Triggers

```bash
./install.sh --skill steven_agensi_mcp
```

**Triggers:** `/steven_agensi_mcp`, `agensi`, `subir skill a agensi`, `vender skill`.
