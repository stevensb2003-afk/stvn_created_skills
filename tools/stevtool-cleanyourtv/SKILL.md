---
name: stevtool-cleanyourtv
description: >
  Gestor profesional multi-televisor de CleanYourTV v3.0.0 (Edición Personal 2-en-1: Clásica 3.0.0 + Minimal 2.2.0 en un único APK de ~768 KB) para Android TV y Google TV.
  Mantiene una arquitectura aislada de 3 niveles (upstream oficial, plantilla base 2-en-1 y carpeta única por TV con installed/ + backup/), audita compatibilidad hardware/RAM/SDK/CalendarContract/setupwraith por ADB, instala el launcher con Google Calendar nativo directo desde la Cuenta de Google del TV (fix allDay UTC, vista semanal adaptativa 6–9 eventos/día + modal scrolleable 'Agenda completa' de 14 días), carrusel horizontal circular 360° protegido en Minimal, Suite de Personalización, 4 presets 1080p WebP Nano Banana, QR limpio para foto de fondo desde celular, debloat reversible, animaciones 0.5x y sincronización bidireccional (apply-edition / sync-tv / export-local).
  Actívalo cuando el usuario escriba "/stevtool-cleanyourtv", "cleanyourtv", "limpiar tele", "configurar android tv", "debloat tv", "edición minimal", "actualizar launcher tv" o pida instalar, actualizar o personalizar CleanYourTV en un televisor. No lo uses para teléfonos/tablets Android genéricos (usa stevtool-android-debugger).
---

# `stevtool-cleanyourtv` — Gestor Multi-TV CleanYourTV v3.0.0 (2-en-1: Clásica & Minimal)

Este skill automatiza la instalación, actualización, debloat y personalización aislada de **CleanYourTV Edición Personal v3.0.0** (`versionCode 11`, APK único 2-en-1 de **`~768 KB`** con **Clásica `3.0.0` ↔ Minimal `2.2.0`** intercambiables en vivo desde el control remoto, Google Calendar nativo directo con la cuenta de Google del TV, fix `allDay` UTC, modal scrolleable **"Agenda completa" (14 días)** y vista semanal adaptativa con carrusel horizontal circular 360° protegido en Minimal).

---

## Arquitectura de 3 Niveles y Regla de Oro de Aislamiento

```text
~/Documents/Development/Plugins/        (configurable vía $CLEANYOURTV_UPSTREAM / $CLEANYOURTV_BASE / $CLEANYOURTV_TVS_DIR)
├── cleanyourtv-upstream/               # 1. Archivo Madre: clon limpio de Gathin23/cleanyourtv
├── cleanyourtv/                        # 2. Plantilla Base 2-en-1 (v3.0.0 + .toolchain JDK 17 / Android SDK + tools/venv)
└── cleanyourtv-tvs/<slug>/             # 3. Espacio Aislado por Televisor
    ├── installed/                      #    Copia editable/compilable (launcher/, themes/, tools/, debloat.txt, screenshots/)
    ├── backup/                         #    Respaldo exclusivo del TV (getprop, packages-*, settings-*, recovery-*.json, pre-sync-*)
    ├── tv-profile.json                 #    Metadatos, edición por defecto, versión core, IP, serial y notas
    └── README.md                       #    Resumen y comandos rápidos del televisor
```

* **Regla de Oro:** **NUNCA** edites `config.xml`, `strings.xml`, `debloat.txt`, `backup/` ni `screenshots/` directamente en la plantilla base (`$CLEANYOURTV_BASE`) para un televisor individual. Todo cambio de un TV ocurre exclusivamente dentro de `cleanyourtv-tvs/<slug>/installed/` y sus respaldos en `cleanyourtv-tvs/<slug>/backup/`.
* **Ruta del CLI:** usa siempre el script incluido en esta skill (`<SKILL_DIR>/scripts/tv_manager.py`, instalado por defecto en `~/.gemini/config/skills/stevtool-cleanyourtv/scripts/tv_manager.py`).

---

## Paso 0 — Compuerta Obligatoria de Dependencias y Versión

Ejecuta **siempre** al inicio:

```bash
python3 ~/.gemini/config/skills/stevtool-cleanyourtv/scripts/tv_manager.py check-deps
python3 ~/.gemini/config/skills/stevtool-cleanyourtv/scripts/tv_manager.py editions
```

* **Si falta `cleanyourtv/` en una máquina nueva (o está detrás de v3.0.0):** despliega/actualiza la edición personal 2-en-1 verificada por SHA-256 en un comando:
  ```bash
  python3 ~/.gemini/config/skills/stevtool-cleanyourtv/scripts/tv_manager.py apply-edition --clone-upstream --pin-commit
  ```
* **Compuerta de Detención:** si falta `tools/venv`, **JDK 17** o **Android SDK** (en `.toolchain/` o en `JAVA_HOME`/`ANDROID_HOME`), detente e indica al usuario exactamente qué dependencia falta antes de intentar compilar.
* **Requisito del TV:** únicamente **Android TV** o **Google TV** (`minSdk 26` / Android 8.0+) con **Opciones de desarrollador** y **Depuración de red (ADB puerto `5555`)** activadas. No funciona en Samsung Tizen, LG webOS ni Linux TV.

---

## Flujo Operativo Completo (6 Fases)

### Fase 1 — Inventariar, Conectar y Auditar Compatibilidad por ADB

1. Lista los televisores registrados (muestra edición `classic`/`minimal` y versión core auto-detectada):
   ```bash
   python3 ~/.gemini/config/skills/stevtool-cleanyourtv/scripts/tv_manager.py list
   ```
2. Si no conoces la IP del TV, pídesela al usuario. En **macOS**, usa siempre `tools/venv/bin/python -I tools/tv.py` (evita bloqueos de red local del binario `adb`).
3. Ejecuta la **auditoría Pro de compatibilidad** (`check-compat` lee serial, marca, modelo, SDK, ABI, RAM total, `ro.config.low_ram`, `/data` libre, versión instalada de `com.gathin.tvhome`, `CalendarProvider`/`GoogleCalendarSyncAdapter`, trampa `setupwraith`, Modo Ambiente, Wi-Fi, Bluetooth, HDMI, chipset MT5895 y escalas de animación actuales):
   ```bash
   python3 ~/.gemini/config/skills/stevtool-cleanyourtv/scripts/tv_manager.py check-compat --ip "<IP_TV>"
   ```
4. Busca si el televisor ya tiene perfil por serial (primario) o IP (secundario):
   ```bash
   python3 ~/.gemini/config/skills/stevtool-cleanyourtv/scripts/tv_manager.py find --serial "<SERIAL>" --ip "<IP_TV>"
   ```

### Fase 2 — Crear Perfil Nuevo o Actualizar TV Existente a v3.0.0

* **Si el TV ya existe:** pregunta con `ask_question` si trabajar sobre la carpeta existente (recomendado) o crear una nueva copia. Si está en una versión anterior (ej. `2.4`, `2.7` o `2.9`), actualízalo a **v3.0.0 2-en-1** sin perder su `config.xml` ni `debloat.txt`:
  ```bash
  python3 ~/.gemini/config/skills/stevtool-cleanyourtv/scripts/tv_manager.py sync-tv --slug "<slug>" --dry-run
  python3 ~/.gemini/config/skills/stevtool-cleanyourtv/scripts/tv_manager.py sync-tv --slug "<slug>"
  ```
  *(Guarda respaldo automático `backup/pre-sync-<timestamp>/`, inyecta `default_ui_edition` y `calendar_url` si faltaban, y sincroniza Java/XML/WebP/Apps Script).*
* **Si el TV es nuevo:** pide nombre descriptivo y estilo inicial (`classic` o `minimal` — ambos viven dentro del mismo APK y se cambian luego en vivo desde el control remoto):
  ```bash
  python3 ~/.gemini/config/skills/stevtool-cleanyourtv/scripts/tv_manager.py create \
    --name "<NOMBRE_DEL_TELE>" --edition classic \
    --serial "<SERIAL>" --ip "<IP_TV>" --brand "<MANUFACTURER>" --model "<MODEL>"
  ```
  *(Opcionales en `create`: `--live-tv-pkg <pkg>`, `--columns 4..7`, `--greeting "<texto>"`, `--calendar-url "<url>"`, `--reduced-motion`).*

### Fase 3 — Menú Interactivo de Acciones

Presenta el plan al usuario con `ask_question`:
1. **(Recommended) Launcher 2-en-1 completo (v3.0.0) + respaldo + debloat + animaciones `0.5x`**
2. **Actualizar TV existente a v3.0.0 (Agenda completa 14 días + fix `allDay` UTC + vista semanal adaptativa + Carrusel 360°)**
3. **Solo debloat + optimización de animaciones `0.5x` (sin reemplazar launcher)**
4. **Ajustes rápidos sobre un TV existente (cambiar `default_ui_edition`, apps visibles en carrusel/columnas, `live_tv_package` o paquetes)**

### Fase 4 — Respaldo, Configuración, Debloat y Animaciones

1. **Respaldo obligatorio previo** (guarda `getprop.txt`, `packages-*.txt`, `settings-*.txt`, `animation-scales.txt` y copia `~/.cleanyourtv/recovery-<IP>-*.json` en `cleanyourtv-tvs/<slug>/backup/`):
   ```bash
   python3 ~/.gemini/config/skills/stevtool-cleanyourtv/scripts/tv_manager.py backup --slug "<slug>"
   ```
2. **Configuración segura de `config.xml`** (solo toca el TV objetivo, nunca `BASE_DIR`):
   ```bash
   python3 ~/.gemini/config/skills/stevtool-cleanyourtv/scripts/tv_manager.py configure --slug "<slug>" \
     --edition minimal --columns 5 --live-tv-pkg "com.mitv.livetv"
   ```
   *(Soporta también `--rows-below-dock 0..3`, `--greeting`, `--calendar-url`, `--reduced-motion true|false`, `--show-stats true|false`, `--cinematic-home true|false`, `--show-input-tiles true|false`, `--app-library true|false`).*
3. **Debloat reversible desde `installed/`** (consulta [references/compatibility-and-debloat-guardrails.md](./references/compatibility-and-debloat-guardrails.md) antes de deshabilitar paquetes críticos):
   ```bash
   cd ~/Documents/Development/Plugins/cleanyourtv-tvs/<slug>/installed
   TV_HOST=<IP_TV> ./tools/disable.sh debloat.txt
   # Para revertir en caso de problema:
   TV_HOST=<IP_TV> ./tools/restore.sh debloat.txt
   ```
4. **Escalas de animación a `0.5x`** (respuesta táctil instantánea sin perder fluidez):
   ```bash
   python3 ~/.gemini/config/skills/stevtool-cleanyourtv/scripts/tv_manager.py animations --ip "<IP_TV>" --scale 0.5
   ```

### Fase 5 — Compilación del APK Único 2-en-1 e Inspección Visual por ADB

1. Compila e instala `app-release.apk` (`~768 KB`, R8 + strict resource shrinking + concesión automática de `READ_CALENDAR`, `BLUETOOTH_CONNECT` y ubicación) desde `installed/`:
   ```bash
   cd ~/Documents/Development/Plugins/cleanyourtv-tvs/<slug>/installed
   TV_HOST=<IP_TV> ./launcher/build-and-install.sh
   ```
   *(Servicios de accesibilidad son **opt-in**: añade `INPUT_KEY_SERVICE=1` o `HOME_KEY_SERVICE=1` solo si el control remoto lo necesita).*
2. Captura un screenshot real del televisor y revísalo visualmente con `read_file`:
   ```bash
   python3 ~/.gemini/config/skills/stevtool-cleanyourtv/scripts/tv_manager.py screenshot --slug "<slug>" --label after
   ```

### Fase 6 — Actualizar Perfil del TV (y Sincronizar Mejoras Base si Aplica)

1. Registra los cambios finales en `tv-profile.json`:
   ```bash
   python3 ~/.gemini/config/skills/stevtool-cleanyourtv/scripts/tv_manager.py update \
     --slug "<slug>" --edition "<classic|minimal>" --core-version "3.0.0" --note "<Resumen técnico>"
   ```
2. **Solo cuando el usuario mejore la plantilla base (`$CLEANYOURTV_BASE`)** y quiera actualizar esta skill/repositorio, ejecuta:
   ```bash
   python3 ~/.gemini/config/skills/stevtool-cleanyourtv/scripts/tv_manager.py export-local
   ```

---

## Qué NO Hacer (Anti-patrones y Trampas Reales)

1. **No deshabilites `com.android.providers.calendar` ni `com.google.android.syncadapters.calendar`:** la v3.0.0 usa el motor nativo `DeviceCalendarProvider` + `CalendarDayGrouper` sobre `CalendarContract` para mostrar automáticamente todos los calendarios de tu Cuenta de Google del TV con sus colores reales y agenda completa de 14 días.
2. **No deshabilites `com.google.android.tungsten.setupwraith` a ciegas:** en algunos TVs Google TV 14 (ej. Xiaomi) deshabilitarlo evita que `RecoveryActivity` haga crash-loop al quitar `launcherx`, **PERO** en otros (ej. JVC/KTC `mt5867` Android TV 14) `setupwraith` es dueño del perfil Wi-Fi y deshabilitarlo desconecta el TV de la red. Verifica primero según [references/compatibility-and-debloat-guardrails.md](./references/compatibility-and-debloat-guardrails.md).
3. **No edites `BASE_DIR` para un TV puntual:** cambia `live_tv_package`, `dock_apps` o `default_ui_edition` únicamente con `tv_manager.py configure --slug <slug>` o dentro de `cleanyourtv-tvs/<slug>/installed/`.
4. **No actives `INPUT_KEY_SERVICE=1` si el botón Input ya funciona:** en varios televisores (Sony Bravia, Xiaomi) no hace falta y mantenerlo apagado garantiza cero interferencias con volumen o inactividad.
5. **No uses `adb` nativo en macOS si falla por permisos de Red Local:** usa siempre `tools/venv/bin/python -I tools/tv.py` (usado internamente por `tv_manager.py`).
6. **No subas respaldos ni credenciales a Git:** `cleanyourtv-tvs/`, `backup*/`, `screenshots/` y cualquier enlace privado de calendario son estrictamente locales.

---

## Guías de Referencia (Progressive Disclosure)

* **Arquitectura 2-en-1 v3.0.0, Agenda Completa 14 días, Vista Semanal Adaptativa y Optimización `low_ram`:** [references/edition-2in1-architecture.md](./references/edition-2in1-architecture.md)
* **Matriz de Compatibilidad SDK 26–34, `CalendarContract`, Trampa `setupwraith` y Rollback:** [references/compatibility-and-debloat-guardrails.md](./references/compatibility-and-debloat-guardrails.md)
* **Google Calendar Nativo (Cuenta del TV, fix `allDay` UTC, Modal Agenda Completa) + QR Foto de Fondo:** [references/google-calendar-setup.md](./references/google-calendar-setup.md)
* **Metadatos, Changelog y Paquete Verificado v3.0.0:** [resources/EDITIONS.json](./resources/EDITIONS.json), [resources/CHANGELOG.md](./resources/CHANGELOG.md) y [resources/manifest.json](./resources/manifest.json)

---

## Checklist de Verificación Post-Ejecución

- [ ] `tv_manager.py check-deps` y `editions` pasaron sin errores y confirmaron dependencias (`tools/venv`, JDK 17, Android SDK).
- [ ] `tv_manager.py check-compat --ip <IP>` auditó SDK, RAM/`low_ram`, `/data` libre, `CalendarContract`/`GoogleCalendarSyncAdapter`, `setupwraith`, Modo Ambiente y versión de `tvhome`.
- [ ] El televisor quedó aislado en `cleanyourtv-tvs/<slug>/` (nuevo con `create` o actualizado con `sync-tv`) y `$CLEANYOURTV_BASE` permaneció intacto.
- [ ] Se guardó respaldo completo en `cleanyourtv-tvs/<slug>/backup/` mediante `tv_manager.py backup` antes de deshabilitar paquetes.
- [ ] Si se instaló o actualizó el launcher, `launcher/build-and-install.sh` compiló e instaló el APK único 2-en-1 (`versionCode 11`) con `READ_CALENDAR` concedido y `Home now resolves to com.gathin.tvhome/.MainActivity`.
- [ ] Se capturó y revisó al menos un screenshot real del TV (`tv_manager.py screenshot`) en `installed/screenshots/`.
- [ ] `tv-profile.json` quedó actualizado con edición, versión core (`3.0.0`) y notas técnicas mediante `tv_manager.py update`.
