# Configuración Inicial en macOS y Conexión ADB (USB e Inalámbrica)

## 1. Requisitos en macOS

Verificar dependencias con:
```bash
python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py check-deps
```

Si faltara `adb` en el equipo:
```bash
brew install android-platform-tools
# Opcional: proyectar y controlar la pantalla Android desde macOS
brew install scrcpy
```

---

## 2. Activar Depuración por USB en Android (Por Fabricante)

### Pasos universales (Pixel / Motorola / AOSP / OnePlus / Honor)
1. Abrir **Ajustes > Acerca del teléfono**.
2. Tocar **7 veces seguidas** sobre **Número de compilación** hasta ver *"Ahora eres desarrollador"*.
3. Ir a **Ajustes > Sistema > Opciones para desarrolladores**.
4. Activar **Depuración por USB**.
5. Conectar por cable USB en modo **Transferencia de archivos (MTP)** y aceptar **¿Permitir depuración por USB?** marcando *Permitir siempre desde esta computadora*.

### Samsung (One UI)
* **Ajustes > Acerca del teléfono > Información de software > Número de compilación** (7 toques).
* Luego volver a **Ajustes** y bajar hasta el final: **Opciones de desarrollador > Depuración de USB**.

### Xiaomi / Redmi / POCO (HyperOS / MIUI)
* **Ajustes > Acerca del teléfono** -> tocar **7 veces** en **Versión del SO** (HyperOS) o **Versión de MIUI**.
* Ir a **Ajustes > Ajustes adicionales > Opciones de desarrollador**.
* Activar **dos** interruptores:
  1. **Depuración por USB**
  2. **Depuración USB (Ajustes de seguridad)** *(obligatorio en Xiaomi para poder cambiar escalas de animación, `appops` y permisos vía ADB; suele requerir cuenta Mi iniciada y SIM insertada en algunos modelos)*.

---

## 3. Conexión por ADB Inalámbrico (Android 11+, sin cable)

Útil para re-auditar dispositivos que ya conoces sin buscar cable USB. **El registro persistente sigue reconociendo el mismo teléfono** porque usa el serial físico (`ro.serialno`) y no la IP temporal.

### Pasos en el teléfono (misma red Wi-Fi que la Mac):
1. Ir a **Opciones para desarrolladores > Depuración inalámbrica** y activarla.
2. **Solo la primera vez (emparejamiento):**
   * Tocar **Vincular dispositivo con código de vinculación**.
   * Anotar la `IP:PUERTO_VINCULACION` y el código de 6 dígitos.
   * Ejecutar en la Mac:
     ```bash
     python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py connect-wifi \
       --pair "<IP:PUERTO_VINCULACION>" --code "<CODIGO_6_DIGITOS>" --host "<IP:PUERTO_PRINCIPAL>"
     ```
3. **Siguientes veces (ya vinculado):**
   * Anotar la `IP:PUERTO` principal que aparece en **Depuración inalámbrica**.
   * Ejecutar:
     ```bash
     python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py connect-wifi \
       --host "<IP:PUERTO>"
     ```

---

## 4. Solución Rápida de Problemas de Conexión

| Estado en `adb devices` | Causa | Solución |
| :--- | :--- | :--- |
| *(lista vacía)* | Cable solo de carga, modo USB en "Solo cargar", o depuración desactivada. | Cambiar a modo **Transferencia de archivos (MTP)**, probar otro cable/puerto USB-C o reiniciar servidor: `adb kill-server && adb start-server`. |
| `unauthorized` | Falta aceptar el diálogo RSA en la pantalla del teléfono. | Desbloquear el teléfono y aceptar el popup. Si no aparece, revocar autorizaciones de depuración USB en Opciones de desarrollador y reconectar. |
| `offline` | Sesión USB/Wi-Fi colgada. | Desconectar y reconectar el cable, o correr `adb reconnect`. |
| Múltiples dispositivos | Hay emulador o 2 teléfonos conectados. | Usar `--serial <TRANSPORT_ID>` en todos los subcomandos (mostrado por `devices`). |
