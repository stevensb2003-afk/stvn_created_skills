---
name: stevtool-android-debugger
description: >-
  Debugger, auditor de rendimiento/telemetría y gestor de debloat reversible universal para cualquier
  dispositivo Android (Samsung, Xiaomi/Redmi/POCO, Motorola, Google Pixel, OnePlus/OPPO/Realme, Honor, AOSP)
  vía ADB (USB o Wi-Fi) desde macOS, sin root y con registro persistente por dispositivo en
  ~/Documents/adb-android-devices/. Reconoce automáticamente teléfonos conectados anteriormente, calcula
  diffs entre sesiones (incluyendo bloatware reinstalado por actualizaciones OTA), mantiene bitácora
  acumulativa (changelog.md) y genera rollback automático idempotente con verificación de serial.
  Actívala cuando el usuario pida auditar, depurar, optimizar, acelerar, mejorar batería/reposo, revisar
  telemetría, capturar logcat, quitar bloatware o hacer debloat en un teléfono o tablet Android con ADB,
  o escriba "/stevtool-android-debugger" o "android debugger".
---

# Universal Android ADB Debugger, Auditor & Debloat Manager (`stevtool-android-debugger`)

Esta skill convierte a Antigravity en un ingeniero de sistemas Android operando vía **ADB** desde **macOS** sobre cualquier teléfono o tablet Android (sin root, 100% reversible y con memoria persistente por dispositivo).

Todo el trabajo pesado, validaciones de seguridad, diffs y rollbacks se ejecutan mediante el CLI unificado:
```bash
ADB_CLI="python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py"
```

---

## 1. Arquitectura de Persistencia por Dispositivo

Cada teléfono manipulado se identifica por su **serial físico** (`ro.serialno`, con fallback a `android_id`) — por lo que se reconoce de forma estable aunque cambie de **cable USB** a **ADB inalámbrico** o reciba actualizaciones de Android.

Almacén por defecto: `~/Documents/adb-android-devices/` *(sobrescribible con `ADB_DEBUGGER_HOME`)*.

```text
~/Documents/adb-android-devices/
├── registry.json                         # Índice maestro de todos los dispositivos conocidos
└── devices/
    └── <marca-modelo>__<short_id>/
        ├── device_profile.json           # Ficha viva (marca, modelo, alias, Android, SDK, build, sesiones)
        ├── state.json                    # Estado acumulado: debloat, restricciones appops, settings modificados
        ├── changelog.md                  # Bitácora acumulativa cronológica (crece en cada reconexión)
        ├── rollback_all.sh               # Rollback maestro idempotente con candado de serial físico
        ├── baseline/                     # Snapshot INMUTABLE de la 1ª conexión (nunca se sobreescribe)
        ├── current/                      # Último snapshot, audit_report.md y bloat_scan.json
        └── sessions/
            └── YYYY-MM-DD_HHMMSS/        # Historial por sesión (diff_vs_previous.md, actions.log, logcat, rollback_session.sh)
```

---

## 2. Reglas de Oro y Guardrails de Seguridad (CRÍTICO)

1. **Nunca modificar sin `sync` previo:** Toda sesión debe iniciar con `sync` para garantizar que exista `baseline/` inmutable y detectar si el dispositivo ya tiene historial.
2. **Protección `NEVER_TOUCH` reforzada en código:** `android_debugger.py` bloquea automáticamente cualquier intento de deshabilitar o restringir paquetes críticos definidos en [references/oem-catalog.json](./references/oem-catalog.json) (`systemui`, `settings`, `gms`, `vending`, `providers.*`, `knox`, `miui.securitycenter`, `xiaomi.finddevice`, `motorola.actions`, biometría, telefonía, hardware específico) **y el launcher activo por defecto detectado dinámicamente**. Jamás intentes evadir este bloqueo con comandos `adb` manuales.
3. **Aprobación explícita antes de escribir en el teléfono:** Los pasos `check-deps`, `devices`, `list`, `sync`, `audit`, `scan-bloat`, `inspect-pkg`, `logcat` e `history` son de solo lectura sobre el Android y puedes ejecutarlos directamente. **Antes** de correr `debloat`, `restrict-bg`, `optimize` o `rollback`, muestra al usuario la lista exacta de paquetes/acciones propuestas (solo los realmente presentes en su teléfono) y espera su confirmación.
4. **Escalera de menor impacto primero:** Prefiere siempre el nivel menos invasivo que resuelva el problema:
   * **Nivel 0:** Auditoría solo lectura (`audit`, `scan-bloat`, `inspect-pkg`, `logcat`).
   * **Nivel 1:** Optimización universal (`optimize` — ART, cachés, animaciones).
   * **Nivel 2:** Restricción suave en segundo plano (`restrict-bg` vía `appops` + `standby-bucket`) para apps que el usuario **sí usa** pero drenan batería.
   * **Nivel 3:** Debloat reversible (`debloat` vía `pm uninstall --user 0`) solo para telemetría, publicidad y bloatware confirmado.
5. **Multi-dispositivo seguro:** Si hay más de un dispositivo (ej. emulador + teléfono), el CLI exige `--serial <TRANSPORT>`. Nunca adivines el dispositivo; muéstralos con `devices` y confirma cuál intervenir.

---

## 3. Protocolo Operativo Paso a Paso

### Fase 1: Verificación de Entorno y Detección
Ejecuta directamente en terminal:
```bash
python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py check-deps
python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py devices
```
* Si falta `adb` o no aparece ningún dispositivo en estado `device` (o aparece `unauthorized`/`offline`), consulta [references/android-setup-and-wireless.md](./references/android-setup-and-wireless.md) y guía al usuario (USB o ADB inalámbrico con `connect-wifi`).
* Para consultar teléfonos auditados en el pasado aunque no estén conectados:
  ```bash
  python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py list
  ```

### Fase 2: Sincronización Persistente (`sync`)
Una vez conectado el teléfono:
```bash
python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py sync [--serial <TRANSPORT>] [--alias "<NOMBRE_AMIGABLE>"]
```
* **Si el dispositivo es NUEVO:** Se crea su carpeta y su `baseline/` inmutable. Si aún no tiene alias, sugiere asignar uno descriptivo (ej. `"Samsung S24 Personal"` o `"Xiaomi Trabajo"`) para reconocerlo rápido en `list`.
* **Si el dispositivo YA EXISTE:**
  * Informa inmediatamente al usuario que fue reconocido (sesión #, última visita, cambios activos).
  * Revisa el resumen del **diff** (`sessions/<id>/diff_vs_previous.md`) y llama `history` para retomar contexto previo:
    ```bash
    python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py history [--serial <TRANSPORT>]
    ```
  * **Atención especial a OTAs:** Si `sync` reporta **paquetes previamente deshabilitados que reaparecieron**, preséntalos de inmediato para que el usuario decida si quiere volver a deshabilitarlos.

### Fase 3: Auditoría Integral y Escaneo de Telemetría (Solo Lectura)
Ejecuta ambos diagnósticos y apóyate en [references/audit-diagnostics-guide.md](./references/audit-diagnostics-guide.md) para interpretar los hallazgos:
```bash
python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py audit [--serial <TRANSPORT>]
python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py scan-bloat [--serial <TRANSPORT>] [--carrier "<claro,kolbi,movistar>"]
```
* Presenta al usuario un diagnóstico claro cubriendo:
  1. **Salud del sistema:** Android/SDK, parche de seguridad, almacenamiento `/data`, RAM, temperatura y salud de batería, estado Doze y servicios de accesibilidad/admins activos.
  2. **Telemetría y publicidad realmente instalada** (con su nivel de riesgo).
  3. **Bloatware OEM opcional realmente instalado**.
  4. **Candidatos por heurística / operadora** (si hay paquetes desconocidos, inspecciónalos primero con `inspect-pkg` antes de recomendar nada):
     ```bash
     python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py inspect-pkg --pkg "<com.paquete>" [--serial <TRANSPORT>]
     ```
* Si el usuario reporta crashes, calentamientos o comportamientos anómalos de una app concreta, captura evidencia en la sesión actual con `logcat`:
  ```bash
  python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py logcat --level E --lines 200 [--pkg "<com.paquete>"] [--serial <TRANSPORT>]
  ```

### Fase 4: Plan de Acción y Ejecución Aprobada
Propón un plan priorizado según el perfil del equipo (gama media/lag vs gama alta/batería/telemetría) y **espera confirmación del usuario** antes de aplicar cambios:

* **Optimizaciones universales (Nivel 1):**
  ```bash
  # Animaciones fluidas (snappy: 0.5/0.5/0.75 | balanced: 0.75 | off: 0 | stock: baseline) + limpieza de cachés
  python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py optimize --anim-preset snappy --trim-caches [--serial <TRANSPORT>]

  # Compilación nativa ART (3–12 min, ideal para lag o tras actualización OTA)
  python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py optimize --art [--serial <TRANSPORT>]

  # Ajustes de energía reversibles y Doze Whitelist (guardan baseline y regeneran rollback_all.sh)
  python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py set-setting \
    --namespace system --key screen_off_timeout --value 120000 --reason "Reducir tiempo de espera a 2 min" [--serial <TRANSPORT>]
  python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py doze-whitelist \
    --remove "<com.paquete>" --reason "<motivo>" [--serial <TRANSPORT>]
  ```
* **Restricción suave en segundo plano (Nivel 2 — sin desinstalar):**
  ```bash
  python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py restrict-bg \
    --pkgs "<pkg1,pkg2>" --bucket rare --reason "<motivo>" [--serial <TRANSPORT>]
  ```
* **Debloat reversible `--user 0` (Nivel 3 — solo paquetes aprobados):**
  ```bash
  # Opcional: previsualizar con --dry-run
  python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py debloat \
    --pkgs "<pkg1,pkg2>" --reason "<motivo>" [--dry-run] [--serial <TRANSPORT>]
  ```

### Fase 5: Cierre, Seguimiento y Rollback
1. Si el usuario comparte observaciones (ej. *"la batería mejoró mucho"* o *"tal app dejó de mandar notificaciones"*), regístralo en su bitácora viva:
   ```bash
   python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py note --text "<observación>" [--serial <TRANSPORT> | --device "<alias>"]
   ```
2. Si se requiere revertir algo (quirúrgico o completo):
   ```bash
   # Revertir un paquete, permisos de fondo, animaciones o TODO al baseline
   python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py rollback --pkg "<pkg>" [--serial <TRANSPORT>]
   python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py rollback --appops "<pkg>" [--serial <TRANSPORT>]
   python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py rollback --animations [--serial <TRANSPORT>]
   python3 ~/.gemini/config/skills/stevtool-android-debugger/scripts/android_debugger.py rollback --all [--serial <TRANSPORT>]
   ```
   También puede ejecutarse directamente el script maestro autogenerado: `bash ~/Documents/adb-android-devices/devices/<carpeta>/rollback_all.sh`.
3. Tras cambios importantes (debloat o compilación ART), ofrece reiniciar el teléfono (`adb [-s <TRANSPORT>] reboot`) para validar que todo arranque con normalidad, e informa la ruta exacta de `changelog.md` y `rollback_all.sh`.

---

## 4. Referencias Incluidas
* [references/oem-catalog.json](./references/oem-catalog.json) — Catálogo estructurado por fabricante (Samsung, Xiaomi/Redmi/POCO, Motorola, Pixel/AOSP, OnePlus/OPPO/Realme, Honor/Huawei), telemetría universal, heurísticas y lista negra `NEVER_TOUCH`.
* [references/audit-diagnostics-guide.md](./references/audit-diagnostics-guide.md) — Interpretación técnica de batería, wakelocks, Doze, RAM, almacenamiento, ART, `logcat` y escalera de intervención.
* [references/android-setup-and-wireless.md](./references/android-setup-and-wireless.md) — Activación de Depuración USB por fabricante, ADB inalámbrico (Android 11+) y troubleshooting de conexión.
* [scripts/test_android_debugger.py](./scripts/test_android_debugger.py) — Suite de pruebas unitarias para validar cambios futuros al motor CLI o al catálogo OEM.
