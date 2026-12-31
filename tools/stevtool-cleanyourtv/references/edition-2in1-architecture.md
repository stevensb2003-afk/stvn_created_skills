# Arquitectura Técnica — CleanYourTV Edición Personal v3.0.0 (APK Único 2-en-1)

Especificación exacta basada en el código fuente en `resources/personal-overrides/` (`Core 3.0.0`, `versionCode 11`, `minSdk 26`, `compileSdk/targetSdk 34`, Java 17, R8 + `shrinkResources true` + `tools:shrinkMode="strict"`).

---

## 1. Arquitectura Unificada 2-en-1 (`app-release.apk`, ~768 KB)

En lugar de mantener dos APKs o flavors separados, **Clásica (`3.0.0`)** y **Minimal (`2.2.0`)** conviven en un solo binario ultra-liviano con **100% paridad funcional**:

* **Selector en vivo:** `CalendarStore.KEY_UI_EDITION` (`"classic"` | `"minimal"`), accesible desde **Ajustes del lanzador → Estilo de interfaz**. Cambiar el modo recrea `MainActivity` al instante sin reinstalar ni perder apps, orden, fondos ni calendarios.
* **Valor inicial por televisor:** se define en `res/values/config.xml` (`<string name="default_ui_edition">classic</string>` o `minimal`), o vía `config.json` del tema (`"ui_edition"`), o mediante `tv_manager.py create --edition minimal` / `configure --edition minimal`.
* **Cero desperdicio de RAM por el modo inactivo:** `MainActivity` infla únicamente `activity_main.xml` **o** `activity_main_minimal.xml` según `UiEdition.isMinimal(this, config)`. La interfaz no activa ocupa **0 bytes de RAM y 0% CPU**.
* **Ajustes inteligentes por modo (`LauncherSettingsActivity`):** en Minimal oculta *"Filas bajo el dock"* y renombra *"Columnas"* a ***"Apps visibles en el carrusel"***.

### Clases Clave de la Edición Personal (`com.gathin.tvhome`)

| Clase | Responsabilidad |
| :--- | :--- |
| `DeviceCalendarProvider.java` | Proveedor nativo de Google Calendar sobre `CalendarContract` + `GoogleCalendarSyncAdapter`. Lista todos los calendarios de la cuenta de Google del TV con sus colores reales, expande recurrencias en `[-7 días, +14 días]` y dispara `ContentResolver.requestSync()` en 1 clic — sin QR ni iCal. |
| `CalendarDayGrouper.java` | **Nuevo en v3.0.0.** Evaluador puro de fechas `allDay` en `ZoneOffset.UTC` (evita duplicados la noche anterior en `UTC-6` o desaparición antes de medianoche local) y pre-agrupación en un solo paso por día (`CalendarDayGrouperTest` con 4 pruebas JVM, 19 suites totales). |
| `CalendarAgendaDialog.java` | **Nuevo en v3.0.0.** Modal scrolleable **"Agenda completa"** con el 100% de eventos de los próximos 14 días, navegable con D-pad (`↑`/`↓`), agrupado por día, barras de color real, horas completas, nombre de calendario, ubicación y botones *Mis calendarios* / *Sincronizar* (Minimal vía `OK` en calendario y Clásica vía *Ver agenda completa*). |
| `UiEdition.java` | Delegado runtime 2-en-1: enlaza `classicCalendarLine` (Clásica) o `minimalRail`, tarjetas Bento, `WeekCalendarView`, `swissEditorialPane`, el **carrusel horizontal circular 360°** y la fila de acceso rápido `minimalFooterBar` (`Personalizar · Ordenar · Calendario`, esquina izquierda despejada). |
| `CalendarStore.java` | Repositorio unificado (`SharedPreferences` + archivos privados): `ui_edition`, filtros de calendarios visibles/ocultos de Google, privacidad, vista de agenda (`bento` / `week` / `compact`), `minimal_layout`, `app_tile_style`, `focus_style`, `minimal_accent`, `backdrop_preset`, `custom_wallpaper.jpg` y soporte fallback opcional de URL Apps Script/`.ics`. |
| `BackdropRendererView.java` | Motor de fondos ultra-liviano: sólidos mate `0 KB`, degradados `480×270 RGB_565`, presets WebP Nano Banana y fotos propias con protección `isLowRamDevice()`. |
| `SharedTileStyler.java` | Motor compartido de apariencia de tiles (`default`, `mono_focus`, `matte_16_9`, `squircle`, `minimal_white`), **borde de foco en `foreground` con hairline interior de contraste** (nítido incluso sobre banners blancos como YouTube/Netflix), atenuación pizarra suave en inactivos, 4 estilos de foco y 4 acentos. |
| `MinimalAppIcons.java` | Mapeo de apps conocidas a 11 vectores blancos (`ic_min_*.xml`: YouTube/SmartTube, Netflix, Disney+, Prime Video, Crunchyroll, Spotify, Play Store, Twitch, Jellyfin, Live TV, HDMI) y wordmarks tipográficos limpios (`max`, `tv`, `plex`, `stremio`, `kodi`, `VLC`, `Cast`, `PS5`). |
| `CalendarPairingServer.java` | Servidor HTTP efímero en LAN (puerto `8765`, fallback a puerto libre) que sirve el **Panel Móvil** rediseñado con **vista previa 16:9 en vivo** para subir/eliminar foto de fondo (`/wallpaper`, `/wallpaper/clear`, redimensionada en navegador a `1920×1080` JPEG Q85 ~180 KB) y cierre automático del diálogo QR en el TV al aplicar. |
| `CalendarUiHelper.java` | Diálogo QR limpio y humano en el TV (3 pasos claros con la cámara del celular, QR más grande, sin jerga técnica y cierre automático) usando `QrMatrix` (ISO/IEC 18004 Byte Mode, ECC-L, versiones 1–4, cero dependencias externas) y `QrCodeView`. |
| `CalendarParser.java` / `CalendarEvent.java` | Modelo de eventos y parser fallback opcional (JSON Apps Script / `.ics`) con etiquetas relativas (`HOY`, `MAÑANA`, cuenta regresiva). |
| `WeekCalendarView.java` | Vista semanal adaptativa de 7 columnas para Minimal (`calendar_view = "week"`): pre-agrupa los 7 días al actualizar eventos (cero `O(N)` en `onDraw`), píldoras finas `allDay` (`16dp`), modo compacto automático de 1 línea (`17.5dp`, 6–9 eventos/día) en días con 5+ eventos + chip `+N más`. |
| `LauncherSettingsActivity.java` | Pantalla de Ajustes amigable con D-Pad: selector `Clásica ↔ Minimal`, **Mis calendarios de Google** (encender/apagar por calendario + sincronizar ahora + Cuentas de Google del TV), Suite de Personalización, **Superficie y fondo → Subir foto desde mi celular (QR)…**, apps visibles/columnas, entradas HDMI y animaciones. |
| `InputKeyService.java` | Servicio de accesibilidad opt-in con repetición suave de volumen (`KEYCODE_VOLUME_UP/DOWN`, retardo `300 ms`) y limpieza en `onInterrupt`/`onDestroy`. |

---

## 2. Vista Semanal Adaptativa y Carrusel Circular 360° en Minimal (`2.2.0`)

* **Carrusel protegido con altura fija (`activity_main_minimal.xml`):** el carrusel horizontal circular 360° (`LinearLayoutManager.HORIZONTAL`, `última → primera` y `primera → última`, `18dp` de aire horizontal garantizado en 4–7 apps) permanece fijo en **`156dp` + `14dp` de margen superior**. `WeekCalendarView` usa únicamente el espacio vertical libre (`0dp` + `layout_weight="1"` + `marginBottom="14dp"`) sin mover ni recortar jamás las apps.
* **Densidad adaptativa en `WeekCalendarView`:** eventos `allDay` en píldoras finas (`16dp`) arriba de cada columna; días con 5+ eventos pasan automáticamente a filas compactas de 1 línea (`17.5dp`, ej. `10a Vuelo…`) mostrando **6 a 9 eventos por día** directo en Inicio + chip **`+N más`**; pulsar `OK` abre `CalendarAgendaDialog` con el 100% de los 14 días.
* **Acceso rápido en 1 clic (`minimalFooterBar`):** presionar `↓` desde cualquier app del carrusel enfoca directamente **`Personalizar`**, **`Ordenar`** y **`Calendario`** en la esquina inferior derecha, manteniendo la esquina inferior izquierda **100% despejada** (sin contador).

---

## 3. Presupuesto de Memoria RAM y Rendimiento (`low_ram` / TVs 1 GB)

| Modo de Fondo (`backdrop_preset`) | Resolución / Formato en RAM | Consumo Estimado | Comportamiento en `isLowRamDevice()` |
| :--- | :--- | :--- | :--- |
| `classic_default` | Vista en `GONE` (sin bitmap) | **0 KB** | Idéntico (`0 KB`) |
| `obsidian` (`#0A0B0D`) / `warm` (`#100F0E`) | `setBackgroundColor()` directo | **0 KB** | Recomendado para TVs antiguos de 1 GB RAM |
| `slate`, `grad_ocean`, `grad_dusk`, `grad_aurora`, `grad_sky`, `grad_reactive` | `480×270` `RGB_565` escalado por GPU | **~259 KB** | `grad_reactive` salta `ValueAnimator` (cambio instantáneo sin jank) |
| `art_ocean` (53 KB), `art_alpine` (51 KB), `art_arch` (123 KB), `art_silk` (56 KB) | `1920×1080` WebP Q92 decodificado en `RGB_565` | **~4.1 MB** (normal) / **~1.0 MB** (`low_ram`) | Aplica `inSampleSize = 2` (`960×540 RGB_565`) automáticamente |
| `custom_photo` (subida vía QR) | JPEG `1920×1080` decodificado en `RGB_565` | **~4.1 MB** (normal) / **~1.8 MB** (`low_ram`) | Auto-limitado a `1280×720 RGB_565` |

* **Cero copia `ARGB_8888`:** el degradado de legibilidad (`scrimPaint`) se dibuja en `onDraw()`.
* **Limpieza estricta:** `releaseBitmaps()` invoca `recycle()` en `onDetachedFromWindow()` y al alternar modos.

---

## 4. Suite de Personalización y Popovers Glass UI

* **Estructuras en Minimal (`minimal_layout`):** `bento` (Bento + Rail lateral `60dp`), `pure` (Pure Canvas sin cajas + reloj `48sp`) y `swiss` (Swiss Split editorial `290dp` + reloj `54sp`).
* **Estilos de apps (`app_tile_style`):** `default` (solo Clásica), `mono_focus` (defecto en Minimal: monocromo pizarra → 100% color al enfocar), `matte_16_9`, `squircle`, `minimal_white`.
* **Estilos de foco (`focus_style`) y acentos (`minimal_accent`):** `border` (en `foreground` con hairline interior), `line`, `frame`, `contrast` × `white`, `amber`, `ice`, `app` (color dominante de la app enfocada).
* **Popovers Glass UI in-place (`AutoTransition` `180 ms` + botón Volver):** **Wi-Fi** (`%` señal, `Mbps`, `2.4/5 GHz`, IP, candado, conectar/desconectar/olvidar), **Bluetooth** (`A2DP`/`HEADSET`/`HID_HOST`, `%` batería, desvincular), **Temporizador** (presets `15–120 min` + personalizado `-5/+5 min` in-place + cuenta `MM:SS`), **Atrás → Modo Ambiente** y pie sutil.
