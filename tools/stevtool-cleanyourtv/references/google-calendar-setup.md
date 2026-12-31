# Google Calendar Nativo (Cuenta Google del TV) y Foto Propia por QR

A partir de la **v2.9.0** y potenciado en **v3.0.0**, Google Calendar funciona de forma **100% nativa y automática** usando la cuenta de Google ya iniciada en el televisor (`DeviceCalendarProvider` + `CalendarDayGrouper` + `CalendarAgendaDialog` sobre `CalendarContract` + `GoogleCalendarSyncAdapter`), y el flujo QR queda limpio y enfocado en **subir fotos de fondo desde tu celular**.

---

## 1. Google Calendar Nativo Automático (Recomendado — Cero Configuración)

### Cómo funciona
* Al instalar con `./launcher/build-and-install.sh`, se otorga automáticamente el permiso `android.permission.READ_CALENDAR` (además de `WRITE_SYNC_SETTINGS` en el manifest). Si se instala manualmente, el launcher solicita el permiso en runtime de forma limpia.
* `DeviceCalendarProvider` + `CalendarDayGrouper` leen y agrupan los calendarios sincronizados en el TV por `GoogleCalendarSyncAdapter`:
  * Muestra **todos tus calendarios de Google** (Personal, Trabajo, Familia, Feriados, compartidos) con sus **colores reales de Google Calendar**.
  * Expande eventos recurrentes en una ventana de **`-7 días` a `+14 días`** y evalúa eventos `allDay` en **UTC puro (`ZoneOffset.UTC`)**, eliminando duplicados la noche anterior en zonas `UTC-6`.
  * **No requiere QR, ni enlaces iCal `.ics`, ni Google Apps Script, ni caduca nunca.**

### Modal "Agenda completa" (14 días) y Controles con Control Remoto
* **Minimal (`2.2.0`):** pulsar **`OK`** sobre la tarjeta Bento o sobre `WeekCalendarView` abre directamente **`CalendarAgendaDialog`** (lista scrolleable con D-pad `↑`/`↓` del **100% de eventos de los próximos 14 días**, agrupados por día, con color real, horario completo, calendario, ubicación y botones rápidos *Mis calendarios* / *Sincronizar*). Pulsar largo cicla `bento` → `week` (vista semanal adaptativa de 6–9 eventos/día + píldoras `allDay` + `+N más`) → `compact`.
* **Clásica (`3.0.0`):** clic sobre la línea de próximo evento → ***Ver agenda completa (14 días)***.
* **Ajustes → Mis calendarios de Google:** encender/apagar calendarios individuales, forzar `ContentResolver.requestSync()` inmediato, abrir Cuentas de Google del TV y alternar **Modo Discreto** (`railPrivacy`).

### Si no aparecen eventos en un TV recién limpiado
1. Verifica que no hayas deshabilitado los proveedores del sistema con `tv_manager.py check-compat --ip <IP_TV>`.
2. Si fueron deshabilitados en un debloat previo, reactívalos:
   ```bash
   cd ~/Documents/Development/Plugins/cleanyourtv
   TV_HOST=<IP_TV> tools/venv/bin/python -I tools/tv.py "pm enable --user 0 com.android.providers.calendar; pm enable --user 0 com.google.android.syncadapters.calendar; pm grant com.gathin.tvhome android.permission.READ_CALENDAR"
   ```

---

## 2. Subir Foto Propia de Fondo desde el Celular (QR Limpio)

En la v2.9.0 el QR es exclusivo y claro para fondos de pantalla:

1. En el televisor abre **Ajustes del lanzador → Superficie y fondo → `Subir foto desde mi celular (QR)…`**.
2. El TV levanta `CalendarPairingServer` en el puerto local **`8765`** (o puerto libre) y muestra un código **QR nativo** (`QrMatrix` + `QrCodeView`) con 3 pasos simples.
3. Escanea el QR con la cámara de tu celular (en el mismo Wi-Fi):
   * Selecciona cualquier foto de tu galería y revisa la **vista previa 16:9 en vivo** en el panel móvil.
   * Al pulsar **Enviar foto al TV** (`POST /wallpaper`), el navegador recorta en `cover` y comprime a **`1920×1080` JPEG calidad 0.85 (~180 KB)**.
   * El televisor aplica la foto al instante (`backdrop_preset = "custom_photo"`), **cierra automáticamente el diálogo QR** y apaga el servidor HTTP efímero.

---

## 3. Fallback Opcional para TVs sin Cuenta de Google o sin `GoogleCalendarSyncAdapter`

Si un dispositivo Android TV / AOSP no tiene servicios de Google Calendar sincronizados, el motor mantiene compatibilidad total con URLs externas vía `config.xml` (`calendar_url`) o `config.json` del tema:

* **Opción A — Google Apps Script JSON (`Code.gs`):** despliega [`resources/personal-overrides/tools/google-calendar-apps-script/Code.gs`](../resources/personal-overrides/tools/google-calendar-apps-script/Code.gs) en [script.google.com](https://script.google.com) con `SECRET_TOKEN` (payload `~2–4 KB`, recurrencias exactas y colores reales).
* **Opción B — Dirección secreta iCal (`.ics`):** desde Google Calendar web → *Configuración del calendario → Integrar calendario → Dirección secreta en formato iCal*.
* Inyecta la URL en local *(sin subir tokens a Git)*:
  ```bash
  python3 ~/.gemini/config/skills/stevtool-cleanyourtv/scripts/tv_manager.py configure \
    --slug "<slug>" --calendar-url "https://script.google.com/macros/s/.../exec?token=TU_CLAVE"
  ```
