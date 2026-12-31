# Compatibilidad SDK 26–34, Guardrails de Debloat y Rollback

Guía operativa basada en instalaciones reales (Xiaomi MiTV-MOOR4, Sony Bravia 4K GB, JVC/KTC `mt5867` Android TV 14) y validada por `tv_manager.py check-compat`.

---

## 1. Matriz de Compatibilidad por Versión de Android TV / Google TV

| Función | Android 8–9 (SDK 26–28) | Android 10–11 (SDK 29–30) | Android 12–14+ (SDK 31–34+) |
| :--- | :--- | :--- | :--- |
| **APK Único 2-en-1 (`Clásica 3.0.0 ↔ Minimal 2.2.0`)** | ✅ Completo | ✅ Completo | ✅ Completo |
| **Google Calendar Nativo (`DeviceCalendarProvider`)** | ✅ Automático (`READ_CALENDAR` por `build-and-install.sh`) | ✅ Automático (`READ_CALENDAR`) | ✅ Automático (`READ_CALENDAR`) |
| **Carrusel Horizontal 360° & Suite de Personalización** | ✅ Completo (`RGB_565`) | ✅ Completo (`RGB_565`) | ✅ Completo (`RGB_565`) |
| **Subida de Foto Propia por QR (`:8765`)** | ✅ Completo en misma LAN | ✅ Completo en misma LAN | ✅ Completo en misma LAN |
| **Wi-Fi Popover (redes guardadas / detalle)** | ✅ Directo | ✅ Guardadas directas | ✅ Guardadas directas |
| **Wi-Fi Popover (red nueva con contraseña)** | ✅ Diálogo nativo directo | ⚠️ Fallback automático a Ajustes de Wi-Fi | ⚠️ Fallback automático a Ajustes de Wi-Fi |
| **Bluetooth Popover & `%` batería** | ✅ `BLUETOOTH` + `BLUETOOTH_ADMIN` | ✅ `BLUETOOTH` + `BLUETOOTH_ADMIN` | ✅ Requiere `BLUETOOTH_CONNECT` (concedido por `build-and-install.sh`) |
| **Modo Ambiente (botón Atrás)** | ✅ Si tiene `Somnambulator` + `dreamx` | ✅ Si tiene `Somnambulator` + `dreamx` | ✅ Si tiene `Somnambulator` + `dreamx` |
| **Entradas HDMI (`TvInputManager`)** | ✅ En TVs (`live_tv`); oculto en Box/Stick | ✅ En TVs (`live_tv`); oculto en Box/Stick | ✅ En TVs (`live_tv`); oculto en Box/Stick |
| **Ajustes del sistema** | ✅ Intent estándar o fallback Xiaomi | ✅ Intent estándar o fallback Xiaomi | ✅ Intent estándar o fallback Xiaomi |

---

## 2. Guardrails de Hardware y Rendimiento

### A. Televisores `low_ram` (1 GB – 1.5 GB RAM)
Cuando `check-compat` detecta `ro.config.low_ram=true` o `MemTotal <= 1536 MB`:
* `BackdropRendererView` cambia automáticamente los presets Nano Banana a **`960×540 RGB_565`** (`~1 MB` RAM) y las fotos subidas a **`1280×720 RGB_565`** (`~1.8 MB` RAM), y desactiva la animación `ValueAnimator` del degradado reactivo.
* Para la máxima fluidez posible en 1 GB RAM, recomienda `Obsidiana Pura` / `Carbón Cálido` (`0 KB` RAM), mantener `advanced_effects=false` y ajustar las escalas de animación del sistema a `0.5x`:
  ```bash
  python3 ~/.gemini/config/skills/stevtool-cleanyourtv/scripts/tv_manager.py animations --ip <IP_TV> --scale 0.5
  ```

### B. Chipsets con GPU Limitada (ej. MediaTek `mt5895` en Android 10)
Si `check-compat` reporta `platform=mt5895`:
* Activa `reduced_motion=true`:
  ```bash
  python3 ~/.gemini/config/skills/stevtool-cleanyourtv/scripts/tv_manager.py configure --slug <slug> --reduced-motion true
  ```

### C. Espacio Libre en `/data`
* Si `check-compat` advierte `< 150 MB` libres en `/data`, limpia caché o desinstala apps no usadas antes de correr `build-and-install.sh` (`pm install` + `cmd package compile -m speed` requieren margen en `/data` aunque el APK pese `~768 KB`).

---

## 3. La Trampa Dual de `com.google.android.tungsten.setupwraith` (Google TV 14)

| Escenario | Qué ocurre | Acción recomendada |
| :--- | :--- | :--- |
| **Xiaomi Google TV 14** (y TVs donde `setupwraith` reclama `HOME`) | Al deshabilitar `com.google.android.apps.tv.launcherx`, Android intenta caer en `setupwraith/.RecoveryActivity` y puede provocar crash-loop de `system_server`. | Deshabilita `setupwraith` **antes** de `build-and-install.sh` (después de confirmar que el Wi-Fi no depende de él). |
| **JVC / KTC `mt5867` Android TV 14** (y OEMs donde `setupwraith` es dueño del perfil Wi-Fi) | Deshabilitar `setupwraith` invalida la conexión Wi-Fi del televisor y te deja sin ADB de red. | **Mantén `setupwraith` HABILITADO** (coméntalo en `debloat.txt`) y verifica primero con `dumpsys wifi` quién es el `creatorName` de tu SSID. |

Verificación rápida antes de tocar `setupwraith`:
```bash
cd ~/Documents/Development/Plugins/cleanyourtv
TV_HOST=<IP_TV> tools/venv/bin/python -I tools/tv.py "dumpsys wifi | grep -E 'SSID:|creatorName=' | head -n 20"
```

---

## 4. Servicios de Accesibilidad (`InputKeyService` y `HomeKeyService`)

* Ambos servicios son **opt-in** en `launcher/build-and-install.sh` (`INPUT_KEY_SERVICE=1` / `HOME_KEY_SERVICE=1`) y se apagan por seguridad en cada reinstalación.
* **No los actives si no hacen falta:** si el botón `Input` y `Home` ya responden bien (Sony Bravia, Xiaomi con botón nativo), déjalos apagados.
* Si el TV requiere `INPUT_KEY_SERVICE=1`, la v3.0.0 incluye repetición suave de volumen (`300 ms`) y limpieza en `onInterrupt`/`onDestroy`.

---

## 5. Paquetes que Debes Proteger en `debloat.txt`

Nunca deshabilites estos paquetes si el usuario utiliza sus funciones:
* **`com.android.providers.calendar`** y **`com.google.android.syncadapters.calendar`** — **Google Calendar Nativo v3.0.0** (`DeviceCalendarProvider` + `CalendarDayGrouper`). Si estaban deshabilitados en un debloat viejo, reactívalos con `pm enable --user 0`.
* `com.google.android.apps.mediashell` — **Google Cast / Chromecast built-in** (ya viene comentado en `examples/xiaomi-tv-a-pro-2026/debloat.txt`).
* `com.google.android.apps.tv.dreamx` — **Modo Ambiente** (requerido por botón Atrás en Inicio).
* `com.android.vending` / `com.google.android.gms` — **Play Store / Google Play Services**.
* `com.android.tv.settings` / `com.xiaomi.mitv.settings` — **Ajustes del televisor** (nunca deshabilitar).

---

## 6. Procedimientos de Rollback y Rescate

### Revertir paquetes deshabilitados
```bash
cd ~/Documents/Development/Plugins/cleanyourtv-tvs/<slug>/installed
TV_HOST=<IP_TV> ./tools/restore.sh debloat.txt
```

### Restaurar launcher stock manualmente por ADB
Si un handover de Home falla, `build-and-install.sh` hace rollback automático y guarda el rescate en `~/cleanyourtv-handover-<IP>.txt`. También puedes ejecutar:
```bash
cd ~/Documents/Development/Plugins/cleanyourtv
TV_HOST=<IP_TV> tools/venv/bin/python -I tools/tv.py "pm enable --user 0 <STOCK_PKG>"
TV_HOST=<IP_TV> tools/venv/bin/python -I tools/tv.py "cmd package set-home-activity --user 0 \$(cmd package resolve-activity --brief -a android.intent.action.MAIN -c android.intent.category.HOME <STOCK_PKG> | tail -n 1)"
```

### Restaurar escalas de animación a fábrica (`1.0x`)
```bash
python3 ~/.gemini/config/skills/stevtool-cleanyourtv/scripts/tv_manager.py animations --ip <IP_TV> --scale 1.0
```
