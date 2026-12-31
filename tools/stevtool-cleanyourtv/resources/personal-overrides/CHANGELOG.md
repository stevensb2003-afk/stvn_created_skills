# Changelog — CleanYourTV Edición Personal (APK Único 2-en-1: Clásica & Minimal)

Registro cronológico de mejoras del **core funcional compartido (`src/main/`)** y de ambos **modos de interfaz (`classic` y `minimal`)** compilados en **un único APK ultra-liviano (`app-release.apk`, ~753 KB)** con paridad funcional garantizada al 100%.

---

## 2026-12-30 — Core `3.0.0` (versionCode `11`) · APK Único 2-en-1 · Classic UI `3.0.0` · Minimal UI `2.2.0`

### Core Compartido (`3.0.0`) — Calendario Completo sin Límites y Fix `allDay` UTC
- **Corrección exacta de eventos `allDay` UTC (`CalendarDayGrouper` + `CalendarEvent`):** evalúa eventos de "Todo el día" en fecha UTC pura (`ZoneOffset.UTC`), evitando que cumpleaños o recordatorios se dupliquen la noche anterior en zonas `UTC-6` o desaparezcan antes de medianoche local. Cubierto con 4 pruebas unitarias JVM en `CalendarDayGrouperTest` (19 suites en total).
- **Modal interactivo "Agenda completa" (`CalendarAgendaDialog`):** muestra el **100% de los eventos de los próximos 14 días** en un `ScrollView` navegable con D-pad (`↑`/`↓`), agrupado por día, con barra de color real, rango completo de horas, nombre de calendario, ubicación y botones rápidos *Mis calendarios* / *Sincronizar*. Disponible tanto en Minimal (1 clic `OK` sobre el calendario) como en Clásica (opción *Ver agenda completa (14 días)* en el menú de calendario).

### Modo `minimal` (`2.2.0`) — Vista Semanal Adaptativa con Carrusel de Apps Protegido
- **Altura flexible que respeta el selector de apps (`activity_main_minimal.xml`):** `WeekCalendarView` aprovecha únicamente el espacio vertical libre entre el header y el carrusel (`0dp` + `layout_weight="1"` + `marginBottom="14dp"`), manteniendo el carrusel horizontal de apps en **`156dp` fijos + `14dp` de aire garantizado** sin moverlo ni recortarlo jamás.
- **Densidad adaptativa y pre-agrupación en `WeekCalendarView`:**
  - Pre-agrupa los 7 días una sola vez al actualizar eventos (cero filtrado `O(N)` dentro de `onDraw`, ideal para TVs `low_ram`).
  - Dibuja eventos `allDay` como **píldoras finas de 1 línea** (`16dp`) en la parte superior de cada columna.
  - Si una columna tiene muchos eventos (5+), cambia automáticamente a **filas compactas de 1 línea** (`17.5dp`, ej. `10a Vuelo…`) permitiendo ver **6 a 9 eventos por día** directo en el inicio, con chip **`+N más`** cuando un día tiene aún más eventos.

---

## 2026-12-28 — Core `2.9.0` (versionCode `10`) · APK Único 2-en-1 · Classic UI `2.9.0` · Minimal UI `2.1.0`

### Core Compartido (`2.9.0`) — Google Calendar Nativo Directo con la Cuenta de Google del TV
- **Conexión automática con la cuenta de Google del televisor (`DeviceCalendarProvider` sobre `CalendarContract` + `GoogleCalendarSyncAdapter`):** lee automáticamente **todos los calendarios** de la cuenta de Google iniciada en Android TV con sus **colores reales** y eventos recurrentes ya expandidos — **sin QR, sin iCal, sin `.ics` y sin expirar nunca**.
- **Selector de calendarios con el control remoto (`Mis calendarios de Google`):** permite encender o apagar calendarios individuales de tu cuenta, forzar sincronización inmediata con Google y abrir **Cuentas de Google del TV** para agregar o cambiar cuentas.
- **Permiso automático (`READ_CALENDAR` + `WRITE_SYNC_SETTINGS`):** otorgado automáticamente en `build-and-install.sh` (con solicitud limpia en runtime si se instala manual).
- **QR limpio exclusivo para Foto de Fondo:** movido directamente a **Superficie y fondo → `Subir foto desde mi celular (QR)…`**, con vista previa 16:9 en el celular y cero referencias confusas a iCal.

### Modo `minimal` (`2.1.0`)
- **Esquina inferior izquierda 100% despejada:** eliminado el contador de apps (`1 / 11 · ← →`), dejando únicamente la fila discreta de acceso rápido (`Personalizar · Ordenar · Calendario`) a la derecha.

---

## 2026-12-28 — Core `2.8.0` (versionCode `9`) · APK Único 2-en-1 · Classic UI `2.8.0` · Minimal UI `2.0.0`

### Modo `minimal` (`2.0.0`) — Carrusel Horizontal Circular 360° y Pulido en Pantalla Real
- **Carrusel horizontal continuo en bucle circular (`LinearLayoutManager.HORIZONTAL`):** las apps ya no bajan verticalmente; con `←` y `→` giran en un círculo infinito horizontal (`última → primera` y `primera → última`) flotando limpiamente en el tercio inferior.
- **Separación física garantizada (`18dp` de aire real en 4, 5, 6 y 7 apps visibles):** elimina definitivamente el solapamiento horizontal entre tarjetas incluso en arranque en frío y al hacer zoom de foco.
- **Acceso obvio en 1 clic (`minimalFooterBar`):** con `↓` desde cualquier app del carrusel accedes al instante a **`Personalizar`**, **`Ordenar`** y **`Calendario`** junto a un indicador limpio `1 / N · ← →`.
- **Borde de foco en `foreground` + atenuación pizarra (`SharedTileStyler`):** el marco de foco se dibuja por encima del banner con hairline interior de contraste (nítido incluso sobre banners blancos como YouTube/Netflix) y las apps monocromo inactivas se atenúan con suavidad.
- **Ajustes inteligentes por modo (`LauncherSettingsActivity`):** en Minimal oculta "Filas bajo el dock" y renombra "Columnas" a **"Apps visibles en el carrusel"**.

### Core Compartido (`2.8.0`) — UX Humana para Google Calendar y Foto QR (aplica a `classic` y `minimal`)
- **Diálogo QR limpio en el TV (`CalendarUiHelper`):** sin jerga técnica ("Apps Script JSON", ".ics", "LAN"); muestra 3 pasos claros con la cámara del celular, QR más grande y **se cierra automáticamente** al aplicar la foto o calendario.
- **Panel web móvil rediseñado (`CalendarPairingServer`):** vista previa 16:9 en vivo al elegir foto de la galería, botón directo a Ajustes de Google Calendar, guía desplegable en 3 pasos cotidianos y validación amigable del enlace.
- **Estado inicial limpio de Agenda:** reemplaza el "QR" gigante por la fecha del día + llamada a la acción clara (*"Conectar Google Calendar · Pulsa OK para conectar u ocultar"*).
- **Edición `classic` (`2.8.0`):** intacta al 100% en su navegación y layout tvOS original, heredando el diálogo QR y panel móvil mejorados.

---

## 2026-12-25 — Core `2.7.0` (versionCode `8`) · APK Único 2-en-1 · Classic UI `2.7.0` · Minimal UI `1.2.0`

### Arquitectura Unificada 2-en-1 y Rendimiento para TVs Antiguos
- **Dos lanzadores en un solo APK (`app-release.apk`, `753 KB`):** se unificaron los antiguos flavors `classic` y `minimal` en un único APK compilado con R8 + resource shrinking.
- **Cambio en vivo desde el control remoto (`Ajustes del lanzador → Estilo de interfaz`):** el usuario cambia entre **`Clásica`** y **`Minimal`** en 1 clic sin reinstalar ni perder sus configuraciones, apps ni vínculo de Google Calendar.
- **Estilo por defecto configurable por televisor (`default_ui_edition` en `config.xml` / `"ui_edition"` en `config.json`):** `tv_manager.py create --edition classic|minimal` preconfigura el estilo inicial de cada TV sin limitar el cambio posterior en el tele.
- **Optimización extrema de memoria y fluidez (`low_ram` / TVs de 1 GB RAM):**
  - `MainActivity` infla **únicamente** el layout activo (`activity_main.xml` **o** `activity_main_minimal.xml`): la interfaz inactiva ocupa **0 bytes de RAM y 0% CPU**.
  - `BackdropRendererView`: **0 KB de bitmap en RAM** para `Clásico original` y superficies mate (`Obsidiana Pura` / `Carbón Cálido`); presets Nano Banana y fotos subidas se decodifican en **`RGB_565`** (mitad de memoria), auto-limitados a `540p`/`720p` en dispositivos `ActivityManager.isLowRamDevice()`, con scrim dibujado en `onDraw()` (sin copia `ARGB_8888`) y `recycle()` limpio al salir o cambiar de modo.
  - Popovers nativos (`glassPopup`) adoptan automáticamente `glass_panel_minimal` en modo Minimal y anclan el menú de Entradas al `railInputs` cuando el rail lateral está activo.

---

## 2026-12-25 — Core `2.6.0` (versionCode `7`) · Classic UI `2.6.0` · Minimal UI `1.1.0`

### Core Funcional Compartido (aplica automáticamente a `classic` y `minimal`)
- **Suite de Personalización en el TV (`LauncherSettingsActivity` + `SharedTileStyler` + `BackdropRendererView`):**
  - **Forma de apps (usando los íconos y banners reales instalados en el TV):** `Mono → Color al enfocar`, `Mate 16:9 limpio`, `Íconos cuadrados`, `Vectores blancos minimal` (y `Clásico original` por defecto en `classic`).
  - **Estilo de foco:** `Borde limpio`, `Línea inferior minimal`, `Marco con aire` y `Contraste puro`, con acento `Blanco`, `Ámbar`, `Azul hielo` o **`Color de la app enfocada`**.
  - **Fondos y superficies (`BackdropRendererView`):**
    - **4 presets minimalistas generados con Nano Banana** en `drawable-nodpi/` (`1920×1080` WebP Q92, `~51–123 KB` c/u, `282 KB` los 4 juntos): `Océano Nocturno`, `Bruma Alpina`, `Arquitectura Cálida` y `Seda Obsidiana`.
    - **Degradados interactivos y dinámicos (0 KB):** `Tinte de app enfocada` (reacciona en vivo al mover el foco), `Cielo según hora del día`, `Océano Profundo`, `Atardecer`, `Aurora Suave`.
    - **Superficies mate puras:** `Obsidiana Pura`, `Carbón Cálido`, `Pizarra Profunda`.
  - **Subida de foto propia desde el celular vía QR LAN (`CalendarPairingServer` `/wallpaper`):** el panel móvil optimiza en el navegador cualquier foto de la galería a `1920×1080` JPEG (~180 KB) y la aplica al instante en el televisor.
- **Motor nativo de Google Calendar (`CalendarEvent`, `CalendarParser`, `CalendarStore`, `QrMatrix`, `QrCodeView`):**
  - Soporte dual automático: **Google Apps Script JSON** (`tools/google-calendar-apps-script/Code.gs`) y **URL secreta iCal (`.ics`)** en Java puro con caché offline, sincronización cada 15 min, emparejamiento QR LAN y Modo Discreto.

### Modo `classic` (`2.6.0`)
- Mantiene intacta la estética clásica por defecto (`classic_default`), heredando toda la Suite de Personalización y línea sutil opcional de próximo evento de Google Calendar.

### Modo `minimal` (`1.1.0`)
- **3 estructuras seleccionables en el TV:** `Bento + Rail lateral`, `Pure Canvas (Sin cajas)` y `Swiss Split (Editorial asimétrico)`.
- Barra superior limpia sin fondos individuales, Google Calendar en tarjetas Bento + `WeekCalendarView` semanal de 7 columnas, y tiles por defecto en **`Mono → Color al enfocar`** sobre el preset **Océano Nocturno (Nano Banana 1080p)**.

---

## 2026-11-28 — Core `2.4.1` (versionCode `5`) · Classic UI `2.4.1`
- Permiso `BLUETOOTH_ADMIN` (SDK ≤ 30), perfiles `A2DP`/`HEADSET`/`HID_HOST`, popovers in-place con `AutoTransition` y botón **Volver** (Wi-Fi detalle/IP/Olvidar, Bluetooth Desvincular, Temporizador personalizado integrado).

## 2026-11-14 — Core `2.4.0` (versionCode `5`) · Classic UI `2.4.0`
- Edición personal inicial: reloj `72sp` + fecha `16sp`, botones superiores Wi-Fi / Bluetooth / Entradas / Temporizador / Ajustes, Back → Modo Ambiente (`Somnambulator`/`dreamx`) y pie de página sutil.
