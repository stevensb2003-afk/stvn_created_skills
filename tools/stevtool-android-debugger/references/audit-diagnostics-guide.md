# Guía de Auditoría, Diagnóstico y Debugging Android

Utiliza esta guía para interpretar la salida de `audit`, `scan-bloat`, `inspect-pkg` y `logcat` generada por `scripts/android_debugger.py`, y elegir la intervención menos invasiva y más efectiva.

---

## 1. Escalera de Intervención (De menor a mayor impacto)

Antes de deshabilitar paquetes, evalúa siempre en qué nivel conviene intervenir:

| Nivel | Acción | Cuándo usarla | Reversibilidad |
| :--- | :--- | :--- | :--- |
| **Nivel 0** | Auditoría solo lectura (`audit`, `scan-bloat`, `inspect-pkg`, `logcat`) | Siempre primero. Permite diagnosticar sin alterar el equipo. | N/A |
| **Nivel 1** | Optimización de sistema (`optimize --art --trim-caches --anim-preset snappy`) | Teléfonos lentos, lag al abrir apps, micro-tirones tras actualización OTA. | 100% (`rollback --animations`) |
| **Nivel 2** | Restricción en segundo plano (`restrict-bg`) via `appops` + `standby-bucket` | Apps que **el usuario sí usa** (ej. redes sociales, compras, apps de banco o utilidades pesadas) pero que consumen batería en reposo o disparan servicios ocultos. | 100% (`rollback --appops <pkg>`) |
| **Nivel 3** | Debloat reversible (`debloat`, usa `pm uninstall --user 0`) | Telemetría pura, publicidad del fabricante, instaladores patrocinados (*AppCloud / Digital Turbine*) y bloatware confirmado que el usuario no usa. | 100% (`rollback --pkg <pkg>`) |

---

## 2. Cómo Interpretar el Reporte de Auditoría (`current/audit_report.md`)

### 2.1. Batería y Drenaje en Reposo (*Idle Drain*)
* **Temperatura (`temperature` en décimas de °C):**
  * Normal en reposo: `25°C – 34°C`.
  * En carga rápida / uso intenso: `35°C – 41°C`.
  * Alerta en reposo (`> 38°C` sin cargar): suele indicar un proceso trabado en bucle o un *wakelock* sostenido. Revisar sección de procesos/CPU y `logcat --level E`.
* **Salud (`health`):** `2` = Good, `3` = Overheat, `4` = Dead, `5` = Over voltage, `7` = Cold.
* **Doze (`deviceidle`):**
  * Si el teléfono nunca entra en `DEEP` idle cuando tiene pantalla apagada y está quieto, revisa apps con `RUN_ANY_IN_BACKGROUND` o wakelocks parciales frecuentes en `batterystats`.
* **Top consumidores en `batterystats`:**
  * Identifica qué UID/paquete acumula más tiempo de CPU en segundo plano o wakelocks. Si es una app que el usuario sí usa, aplica **Nivel 2 (`restrict-bg`)** en lugar de desinstalarla.

### 2.2. Memoria RAM y Almacenamiento
* **Almacenamiento `/data`:**
  * Si el uso supera el **85–90%**, Android sufre ralentización severa en escritura NAND/UFS y falla al optimizar perfiles ART. Prioriza liberar espacio y ejecutar `optimize --trim-caches`.
* **RAM virtual (*RAM Plus / Expansión de memoria*):**
  * En dispositivos gama media o con almacenamiento UFS lento (o eMMC), la RAM virtual usando disco suele provocar *stuttering* al cambiar de app y mayor desgaste de flash. Recomienda desactivarla en los Ajustes del fabricante si hay lag.

### 2.3. Fluidez, Animaciones y Compilación ART
* **`bg-dexopt-job` (Compilación ART):**
  * Compila el bytecode de las apps a código nativo optimizado para el SoC. Especialmente útil tras una actualización grande de Android/One UI/HyperOS o cuando el teléfono lleva meses sin dejarse cargando en reposo toda la noche.
  * Tarda entre 3 y 12 minutos; el teléfono puede entibiarse levemente durante el proceso (es normal).
* **Escalas de animación:**
  * `snappy` (`0.5 / 0.5 / 0.75`): sensación mucho más ágil manteniendo animaciones suaves (evita bugs visuales que a veces causa `0.0` en apps bancarias o gestos de navegación).
  * `balanced` (`0.75 / 0.75 / 0.75`): sutil mejora para pantallas 120Hz.
  * `stock`: devuelve al valor original capturado en `baseline/settings_original.json`.

### 2.4. Privacidad, Telemetría y Red
* **DNS Privado (`private_dns_mode`):**
  * Si está en `off` o `opportunistic` y el usuario quiere reducir rastreadores/anuncios a nivel de red sin tocar paquetes del sistema, puede configurar un DNS privado en **Ajustes > Red e Internet > DNS privado** (ej. `dns.adguard-dns.com` o `security.cloudflare-dns.com` / NextDNS personal).
  * *Nota:* El agente puede sugerirlo o configurarlo solo con autorización explícita del usuario.
* **Administradores de dispositivo y Accesibilidad:**
  * Revisar la sección `device_policy` y `enabled_accessibility_services` en `audit_report.md` permite detectar apps sospechosas, *adware* o utilidades olvidadas que consumen CPU interceptando cada toque de pantalla.

---

## 3. Debugging Activo con `logcat` e `inspect-pkg`

Cuando el usuario reporta un síntoma concreto (*"una app se cierra sola"*, *"se calienta sin hacer nada"*, *"aparecen anuncios"*, *"no llegan notificaciones"*):

1. **Inspección de paquete sospechoso:**
   ```bash
   python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py inspect-pkg --pkg "<com.ejemplo.app>"
   ```
   Verifica ruta del APK (`/system`, `/product`, `/data/app`), si está en `NEVER_TOUCH`, estado de `appops`, *standby bucket* y servicios declarados.

2. **Captura de crashes/errores recientes (`logcat`):**
   ```bash
   python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py logcat --level E --lines 250
   ```
   O enfocado en una app específica:
   ```bash
   python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py logcat --pkg "<com.ejemplo.app>" --level W --lines 300
   ```
   El log se guarda automáticamente en la carpeta de la sesión actual (`sessions/<timestamp>/logcat_*.txt`) para análisis sin perder trazabilidad.

---

## 4. Detección de Re-instalaciones tras Actualizaciones OTA

Al reconectar un teléfono semanas o meses después con `sync`:
* `android_debugger.py` compara automáticamente el build/Android actual y la lista de paquetes instalados contra `state.json` y la sesión anterior.
* Si el fabricante lanzó una actualización OTA y reinstaló bloatware que ya habíamos deshabilitado (muy común con `com.aura.oobe.samsung`, `com.miui.msa.global`, `com.dti.*`), aparecerá marcado en `diff_vs_previous.md` bajo **Paquetes previamente deshabilitados que reaparecieron**.
* Esto permite reaplicar la limpieza selectivamente con 1 confirmación, manteniendo un historial continuo en `changelog.md`.
