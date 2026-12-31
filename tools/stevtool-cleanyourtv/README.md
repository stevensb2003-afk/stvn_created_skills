# `stevtool-cleanyourtv` — Steven CleanYourTV v3.0.0 (APK Único 2-en-1 & Gestor Multi-TV)

Gestor aislado multi-televisor de **CleanYourTV** para **Android TV / Google TV**, empaquetado con la **Edición Personal v3.0.0 (`versionCode 11`)**: **dos interfaces completas (`Clásica 3.0.0` y `Minimal 2.2.0`) dentro de un único APK de `~768 KB`**, intercambiables en vivo desde el control remoto sin reinstalar, con **Google Calendar nativo completo** (cuenta de Google del TV sin QR ni iCal, fix `allDay` UTC, vista semanal adaptativa de 6–9 eventos/día + modal scrolleable **"Agenda completa" de 14 días**), **carrusel horizontal circular 360° protegido** en Minimal, optimización extrema `low_ram`, Suite de Personalización, 4 presets 1080p WebP de Nano Banana y QR exclusivo para foto de fondo desde celular.

---

## Novedades Clave de la v3.0.0 (Edición Personal 2-en-1)

| Pilar | Capacidades Reales Incluidas |
| :--- | :--- |
| **APK Único 2-en-1 (`~768 KB`)** | `Clásica 3.0.0` (tvOS oscuro intacto + dock flotante + `GlassView`) y `Minimal 2.2.0` (**carrusel horizontal circular 360° protegido** + vista semanal adaptativa + `Bento + Rail`, `Pure Canvas`, `Swiss Split`) compiladas con R8 + strict resource shrinking. Cambio en vivo en **Ajustes del lanzador → Estilo de interfaz**. |
| **Google Calendar Nativo Completo (`3.0.0`)** | **`DeviceCalendarProvider`** + **`CalendarDayGrouper`** (fix `allDay` UTC puro que evita duplicados la noche anterior en `UTC-6`, con 4 tests JVM en `CalendarDayGrouperTest`) + **`CalendarAgendaDialog`** (modal scrolleable con D-pad del **100% de eventos de los próximos 14 días** en Minimal y Clásica) + selector **Mis calendarios de Google** y `READ_CALENDAR` automático. |
| **Minimal `2.2.0` — Semanal Adaptativa + Carrusel Protegido** | `WeekCalendarView` crece solo en el espacio vertical libre (`0dp` + `layout_weight="1"`) protegiendo el carrusel horizontal en **`156dp` fijos + `14dp` aire** (bucle 360°, `18dp` entre apps, esquina izquierda despejada). Píldoras `allDay` de `16dp`, modo compacto automático de 1 línea en días cargados (**6–9 eventos/día**) + chip **`+N más`**, y acceso 1-clic `↓` a **`Personalizar · Ordenar · Calendario`**. |
| **Optimización `low_ram` (TVs 1 GB RAM)** | `MainActivity` infla únicamente el layout XML activo (`0 B` de RAM para el modo inactivo). `BackdropRendererView` usa **`0 KB`** en modo clásico/mate (`Obsidiana Pura` / `Carbón Cálido`), decodifica presets WebP y fotos en **`RGB_565`** (`540p`/`720p` automático en `isLowRamDevice()`), dibuja scrim en `onDraw()` sin copia `ARGB_8888` y libera con `recycle()`. |
| **Suite de Personalización + Foto Propia por QR** | **5 estilos de apps** (con borde de foco en `foreground` + hairline interior nítido sobre banners blancos), **4 estilos de foco**, **4 acentos**, **4 presets 1080p WebP Nano Banana** (`282 KB` los 4), **5 degradados dinámicos/interactivos**, **3 mates** y **QR limpio dedicado a Foto de Fondo** en *Superficie y fondo → Subir foto desde mi celular (QR)…* con vista previa 16:9 en el celular y cierre automático al aplicar. |
| **Popovers Glass UI & Utilidades TV** | Popovers animados in-place (`AutoTransition`, botón **Volver**): **Wi-Fi** (señal `%`, `Mbps`, banda `2.4/5 GHz`, IP, candado, conectar/desconectar/olvidar), **Bluetooth** (`A2DP`/`HEADSET`/`HID_HOST`, `%` batería, desvincular), **Temporizador de reposo** (presets + personalizado `-5/+5 min` in-place + cuenta `MM:SS`), **Atrás → Modo Ambiente** y pie sutil para controles sin botón Menú. |

---

## Arquitectura de 3 Niveles

```text
~/Documents/Development/Plugins/
├── cleanyourtv-upstream/          # Clon limpio del repo oficial (Gathin23/cleanyourtv)
├── cleanyourtv/                   # Plantilla personal base v3.0.0 (+ .toolchain JDK 17 / Android SDK + tools/venv)
└── cleanyourtv-tvs/               # Una carpeta aislada por cada televisor instalado
    └── <slug-del-tv>/
        ├── installed/             # Copia editable, compilable y capturas (launcher/, themes/, tools/, debloat.txt, screenshots/)
        ├── backup/                # Respaldo original del TV (getprop.txt, packages-*.txt, settings-*.txt, pre-sync-*)
        ├── tv-profile.json        # Metadatos, edición por defecto, versión core, IP, serial y notas
        └── README.md              # Resumen operativo del televisor
```

> **Privacidad:** Los respaldos reales de televisores (`cleanyourtv-tvs/`), capturas y cualquier enlace privado permanecen exclusivamente en local y nunca se exportan a este repositorio (`export-local` ejecuta un escaneo estricto de privacidad antes de escribir).

---

## Referencia del CLI (`scripts/tv_manager.py`)

El CLI usa únicamente la biblioteca estándar de Python 3 y ofrece **14 subcomandos**:

| Comando | Qué hace |
| :--- | :--- |
| `check-deps [--json]` | Verifica `cleanyourtv`, `tools/venv`, JDK 17, Android SDK, `EDITIONS.json`, `Code.gs` y paridad de versión entre local y skill. |
| `editions [--json]` | Muestra los metadatos de Core `3.0.0`, `Clásica 3.0.0`, `Minimal 2.2.0`, tamaño del APK y estado de sincronización. |
| `apply-edition [--clone-upstream] [--pin-commit] [--verify-only]` | Instala o actualiza una copia base de `Gathin23/cleanyourtv` con los **72 archivos** de la Edición Personal v3.0.0 verificados por **SHA-256**. |
| `export-local [--dry-run]` | Sincronización inversa: exporta mejoras futuras de tu `~/Documents/Development/Plugins/cleanyourtv` hacia `resources/` (regenera parche, overrides y `manifest.json` con auditoría de privacidad). |
| `check-compat --ip <IP> [--json]` | Audita el TV por ADB: SDK, RAM/`low_ram`, `/data` libre, versión de `tvhome`, `CalendarProvider`/`GoogleCalendarSyncAdapter`, trampa `setupwraith`, Modo Ambiente, Wi-Fi, Bluetooth, HDMI, MT5895 y escalas de animación. |
| `list [--json]` | Lista todos los televisores con su edición (`classic`/`minimal`), versión core auto-detectada, marca/modelo, IP y serial. |
| `find --serial <S> [--ip <IP>]` | Localiza el perfil de un TV por serial físico (primario) o IP (secundario). |
| `create --name "<N>" --edition classic\|minimal [...]` | Crea un workspace aislado nuevo con `--live-tv-pkg`, `--columns`, `--greeting`, `--calendar-url` y `--reduced-motion`. |
| `configure --slug <slug> [...]` | Modifica de forma segura `config.xml` de un TV aislado (sin tocar `BASE_DIR`) con escape XML automático. |
| `sync-tv --slug <slug> [--edition classic\|minimal] [--dry-run]` | Actualiza un TV existente (ej. v2.4 / v2.7 / v2.9 → v3.0.0) preservando su `config.xml`, `debloat.txt`, `screenshots/` y `backup/`, con snapshot previo automático. |
| `backup --slug <slug> [--ip <IP>]` | Extrae `getprop`, `packages-*`, `settings-*`, `animation-scales` y `recovery-*.json` hacia `backup/`. |
| `animations --ip <IP> [--scale 0.5]` | Lee o ajusta `window`/`transition`/`animator` animation scales en el TV. |
| `screenshot --slug <slug> [--label after]` | Toma `screencap` por ADB, lo descarga a `installed/screenshots/` y limpia `/sdcard/`. |
| `update --slug <slug> [--edition ...] [--core-version ...] [--note "..."]` | Actualiza los metadatos de `tv-profile.json`. |

---

## Contenido de esta Carpeta

| Ruta | Descripción |
| :--- | :--- |
| [`SKILL.md`](./SKILL.md) | Protocolo operativo completo, compuertas de seguridad, anti-patrones y checklist post-ejecución. |
| [`scripts/tv_manager.py`](./scripts/tv_manager.py) | CLI multi-TV v3.0.0 (14 subcomandos, stdlib Python 3, portable). |
| [`scripts/test_tv_manager.py`](./scripts/test_tv_manager.py) | Suite de pruebas unitarias (`create`, `configure`, `sync-tv`, `export-local`, `apply-edition` y escáner de privacidad). |
| [`references/edition-2in1-architecture.md`](./references/edition-2in1-architecture.md) | Especificación técnica del APK 2-en-1 v3.0.0, `CalendarDayGrouper`, `CalendarAgendaDialog`, `WeekCalendarView` adaptativo, carrusel 360° y motores de RAM. |
| [`references/compatibility-and-debloat-guardrails.md`](./references/compatibility-and-debloat-guardrails.md) | Matriz SDK 26–34, protección de `CalendarContract`, trampa Google TV 14 `setupwraith`, chipsets `low_ram`/MT5895 y rollback. |
| [`references/google-calendar-setup.md`](./references/google-calendar-setup.md) | Google Calendar nativo (Cuenta del TV, fix `allDay` UTC, modal Agenda completa 14 días), QR foto 16:9 y fallback opcional Apps Script/`.ics`. |
| [`resources/EDITIONS.json`](./resources/EDITIONS.json) | Metadatos schema v2 (Core `3.0.0`, `versionCode 11`, `classic 3.0.0` & `minimal 2.2.0`). |
| [`resources/CHANGELOG.md`](./resources/CHANGELOG.md) | Registro histórico completo desde v2.4.0 hasta v3.0.0. |
| [`resources/manifest.json`](./resources/manifest.json) | Inventario SHA-256 de los 72 archivos (20 rastreados modificados + 52 nuevos curados) sobre commit base `687b5ee2`. |
| [`resources/cleanyourtv-personal.patch`](./resources/cleanyourtv-personal.patch) | `git diff` completo de los 20 archivos rastreados modificados sobre `Gathin23/cleanyourtv`. |
| [`resources/personal-overrides/`](./resources/personal-overrides/) | Overlay completo de los 72 archivos listos para aplicar con `tv_manager.py apply-edition` (~913 KB total). |

---

## Instalación y Arranque Rápido

```bash
# 1. Instalar esta skill desde la raíz de stvn_created_skills:
./install.sh --skill stevtool-cleanyourtv

# 2. En una máquina nueva: clonar CleanYourTV oficial y aplicar la Edición Personal v3.0.0 verificada:
python3 ~/.gemini/config/skills/stevtool-cleanyourtv/scripts/tv_manager.py apply-edition --clone-upstream --pin-commit

# 3. Verificar dependencias y estado de sincronización:
python3 ~/.gemini/config/skills/stevtool-cleanyourtv/scripts/tv_manager.py check-deps

# 4. Auditar un televisor nuevo o existente por ADB:
python3 ~/.gemini/config/skills/stevtool-cleanyourtv/scripts/tv_manager.py check-compat --ip <IP_TV>

# 5. Crear perfil aislado (eligiendo estilo inicial classic o minimal):
python3 ~/.gemini/config/skills/stevtool-cleanyourtv/scripts/tv_manager.py create \
  --name "Sala 4K" --edition minimal --serial "<SERIAL>" --ip "<IP_TV>" --brand "<Marca>" --model "<Modelo>"

# 6. O actualizar un TV existente a v3.0.0 preservando su config.xml y debloat.txt:
python3 ~/.gemini/config/skills/stevtool-cleanyourtv/scripts/tv_manager.py sync-tv --slug "<slug>"
```

**Triggers:** `/stevtool-cleanyourtv`, `cleanyourtv`, `limpiar tele`, `configurar android tv`, `debloat tv`, `edición minimal`, `actualizar launcher tv`.
