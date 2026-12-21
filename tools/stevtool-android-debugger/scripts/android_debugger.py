#!/usr/bin/env python3
"""
stevtool-android-debugger: Universal Android ADB Debugger, Auditor & Debloat Manager.

Gestiona:
- Registro persistente de todos los dispositivos Android conectados (USB o Wi-Fi)
  identificados por serial físico (ro.serialno) / android_id.
- Snapshots inmutables (baseline/) + snapshots vivos (current/) + diffs automáticos
  entre sesiones (detecta actualizaciones OTA y bloatware reinstalado).
- Auditoría integral solo lectura (hardware, batería, wakelocks, Doze, thermal,
  RAM/almacenamiento, servicios activos, privacidad/DNS/accesibilidad).
- Escaneo de telemetría y bloatware cruzando el catálogo OEM contra paquetes reales.
- Guardrails en código (NEVER_TOUCH + detección dinámica de launcher activo).
- Intervención graduada: optimización (ART/animaciones/caché), restricción suave
  en segundo plano (appops + standby bucket) y debloat reversible (--user 0).
- Bitácora acumulativa (changelog.md) y scripts de rollback idempotentes con candado
  de serial (rollback_all.sh y rollback_session.sh).
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shlex
import shutil
import stat
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
CATALOG_PATH = SKILL_DIR / "references" / "oem-catalog.json"

INVALID_SERIALS = {
    "",
    "unknown",
    "none",
    "null",
    "0123456789abcdef",
    "0000000000000000",
    "emulator",
}

TRACKED_SETTINGS = [
    ("global", "window_animation_scale"),
    ("global", "transition_animation_scale"),
    ("global", "animator_duration_scale"),
    ("global", "private_dns_mode"),
    ("global", "private_dns_specifier"),
    ("global", "stay_on_while_plugged_in"),
]

ANIMATION_PRESETS = {
    "snappy": {
        "window_animation_scale": "0.5",
        "transition_animation_scale": "0.5",
        "animator_duration_scale": "0.75",
    },
    "balanced": {
        "window_animation_scale": "0.75",
        "transition_animation_scale": "0.75",
        "animator_duration_scale": "0.75",
    },
    "off": {
        "window_animation_scale": "0",
        "transition_animation_scale": "0",
        "animator_duration_scale": "0",
    },
}


def now_iso() -> str:
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def now_session_id() -> str:
    return dt.datetime.now().strftime("%Y-%m-%d_%H%M%S")


def get_store_home() -> Path:
    env_home = os.environ.get("ADB_DEBUGGER_HOME", "").strip()
    if env_home:
        return Path(env_home).expanduser().resolve()
    return (Path.home() / "Documents" / "adb-android-devices").resolve()


def slugify(text: str, max_len: int = 40) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "-", text.strip().lower()).strip("-")
    if not cleaned:
        cleaned = "android-device"
    return cleaned[:max_len].strip("-")


def load_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def save_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    tmp.replace(path)


def write_lines(path: Path, lines: List[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    content = "\n".join(lines) + ("\n" if lines else "")
    path.write_text(content, encoding="utf-8")


def read_lines(path: Path) -> List[str]:
    if not path.exists():
        return []
    return [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def append_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as fh:
        fh.write(text)


def load_catalog(catalog_path: Path = CATALOG_PATH) -> Dict[str, Any]:
    if not catalog_path.exists():
        raise FileNotFoundError(f"No se encontró el catálogo OEM en: {catalog_path}")
    return load_json(catalog_path, {})


class AdbError(RuntimeError):
    """Error al comunicarse con ADB o resolver dispositivo."""


class AdbClient:
    """Wrapper limpio y testeable alrededor de la CLI de `adb`."""

    def __init__(self, adb_bin: Optional[str] = None) -> None:
        self.adb_bin = adb_bin or self.find_adb()

    @staticmethod
    def find_adb() -> Optional[str]:
        found = shutil.which("adb")
        if found:
            return found
        candidates = [
            Path.home() / ".local" / "bin" / "adb",
            Path.home() / ".local" / "share" / "platform-tools" / "adb",
            Path("/opt/homebrew/bin/adb"),
            Path("/usr/local/bin/adb"),
            Path.home() / "Library" / "Android" / "sdk" / "platform-tools" / "adb",
        ]
        for candidate in candidates:
            if candidate.exists() and os.access(candidate, os.X_OK):
                return str(candidate)
        return None

    def ensure_adb(self) -> str:
        if not self.adb_bin:
            raise AdbError(
                "No se encontró `adb` en el sistema. Instálalo en macOS con: "
                "`brew install android-platform-tools`"
            )
        return self.adb_bin

    def run(
        self,
        args: List[str],
        serial: Optional[str] = None,
        timeout: int = 60,
    ) -> Tuple[int, str, str]:
        adb_bin = self.ensure_adb()
        cmd = [adb_bin]
        if serial:
            cmd.extend(["-s", serial])
        cmd.extend(args)
        try:
            proc = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=timeout,
            )
        except subprocess.TimeoutExpired as exc:
            raise AdbError(f"Timeout ({timeout}s) ejecutando: {' '.join(cmd)}") from exc
        stdout = (proc.stdout or "").replace("\r\n", "\n").replace("\r", "")
        stderr = (proc.stderr or "").replace("\r\n", "\n").replace("\r", "")
        return proc.returncode, stdout, stderr

    def shell(
        self,
        command: str,
        serial: Optional[str] = None,
        timeout: int = 60,
    ) -> Tuple[int, str, str]:
        return self.run(["shell", command], serial=serial, timeout=timeout)

    def getprop(self, prop: str, serial: str) -> str:
        _, out, _ = self.shell(f"getprop {shlex.quote(prop)}", serial=serial, timeout=15)
        return out.strip()

    def list_devices(self) -> List[Dict[str, str]]:
        rc, out, err = self.run(["devices", "-l"], timeout=20)
        if rc != 0:
            raise AdbError(f"Falló `adb devices -l`: {err.strip() or out.strip()}")
        devices: List[Dict[str, str]] = []
        for line in out.splitlines():
            line = line.strip()
            if (
                not line
                or line.startswith("List of devices")
                or line.startswith("*")
            ):
                continue
            parts = line.split()
            if len(parts) < 2:
                continue
            transport = parts[0]
            state = parts[1]
            meta: Dict[str, str] = {"transport": transport, "state": state}
            for token in parts[2:]:
                if ":" in token:
                    k, v = token.split(":", 1)
                    meta[k] = v
            devices.append(meta)
        return devices

    def resolve_serial(self, explicit_serial: Optional[str] = None) -> str:
        devices = self.list_devices()
        if explicit_serial:
            for d in devices:
                if d["transport"] == explicit_serial:
                    if d["state"] != "device":
                        raise AdbError(
                            f"El dispositivo '{explicit_serial}' está en estado '{d['state']}' "
                            "(debe estar en estado 'device'). Revisa el popup de autorización USB."
                        )
                    return explicit_serial
            raise AdbError(
                f"No se encontró el dispositivo '{explicit_serial}'. "
                f"Conectados: {[d['transport'] + ':' + d['state'] for d in devices]}"
            )

        ready = [d for d in devices if d["state"] == "device"]
        if len(ready) == 1:
            return ready[0]["transport"]
        if len(ready) == 0:
            if devices:
                states = ", ".join(f"{d['transport']} ({d['state']})" for d in devices)
                raise AdbError(
                    f"Hay dispositivos detectados pero ninguno listo ('device'): {states}. "
                    "Desbloquea el teléfono y acepta '¿Permitir depuración por USB?'."
                )
            raise AdbError(
                "No hay ningún dispositivo Android conectado por ADB. "
                "Verifica cable USB (modo MTP), Depuración por USB o ADB inalámbrico."
            )
        listing = "\n".join(
            f"  - {d['transport']} (model={d.get('model', 'unknown')})" for d in ready
        )
        raise AdbError(
            "Hay múltiples dispositivos ADB conectados. Especifica cuál usar con `--serial <TRANSPORT>`:\n"
            + listing
        )


# ---------------------------------------------------------------------------
# Identificación, Registro y Seguridad (NEVER_TOUCH)
# ---------------------------------------------------------------------------

def is_valid_hw_id(val: str) -> bool:
    v = (val or "").strip().lower()
    if not v or v in INVALID_SERIALS:
        return False
    if len(v) < 4:
        return False
    return True


def identify_device(adb: AdbClient, transport: str) -> Dict[str, Any]:
    serial_ro = adb.getprop("ro.serialno", transport)
    serial_boot = adb.getprop("ro.boot.serialno", transport)
    serial_hw = serial_ro if is_valid_hw_id(serial_ro) else (serial_boot if is_valid_hw_id(serial_boot) else "")

    _, aid_out, _ = adb.shell("settings get secure android_id", serial=transport, timeout=15)
    android_id = aid_out.strip()
    if not is_valid_hw_id(android_id):
        android_id = ""

    manufacturer = adb.getprop("ro.product.manufacturer", transport) or "Unknown"
    brand = adb.getprop("ro.product.brand", transport) or manufacturer
    model = adb.getprop("ro.product.model", transport) or "UnknownModel"
    device_codename = adb.getprop("ro.product.device", transport) or ""
    market_name = (
        adb.getprop("ro.product.marketname", transport)
        or adb.getprop("ro.config.marketing_name", transport)
        or ""
    )
    android_version = adb.getprop("ro.build.version.release", transport) or "unknown"
    sdk = adb.getprop("ro.build.version.sdk", transport) or "unknown"
    security_patch = adb.getprop("ro.build.version.security_patch", transport) or "unknown"
    build_id = adb.getprop("ro.build.display.id", transport) or "unknown"
    fingerprint = adb.getprop("ro.build.fingerprint", transport) or ""
    abi = adb.getprop("ro.product.cpu.abi", transport) or ""

    if serial_hw:
        device_uid = f"sn:{serial_hw.lower()}"
        short_id = re.sub(r"[^a-z0-9]", "", serial_hw.lower())[-8:] or "sn"
    elif android_id:
        device_uid = f"aid:{android_id.lower()}"
        short_id = re.sub(r"[^a-z0-9]", "", android_id.lower())[-8:] or "aid"
    else:
        raw = f"{manufacturer}|{model}|{device_codename}|{fingerprint[:64]}"
        digest = hashlib.sha1(raw.encode("utf-8")).hexdigest()[:10]
        device_uid = f"fp:{digest}"
        short_id = digest[:8]

    connection_type = "wifi" if ":" in transport else "usb"
    return {
        "device_uid": device_uid,
        "short_id": short_id,
        "serial_hw": serial_hw,
        "android_id": android_id,
        "last_transport": transport,
        "last_connection_type": connection_type,
        "manufacturer": manufacturer,
        "brand": brand,
        "model": model,
        "market_name": market_name,
        "device_codename": device_codename,
        "android_version": android_version,
        "sdk": sdk,
        "security_patch": security_patch,
        "build_id": build_id,
        "fingerprint": fingerprint,
        "abi": abi,
    }


def detect_default_launcher(adb: AdbClient, transport: str) -> str:
    # Método 1 (Android 10+): cmd shortcut get-default-launcher
    _, out, _ = adb.shell("cmd shortcut get-default-launcher", serial=transport, timeout=15)
    match = re.search(r"ComponentInfo\{([a-zA-Z0-9._]+)/", out)
    if match:
        return match.group(1).strip()

    # Método 2 (Fallback universal): resolve-activity HOME
    _, out2, _ = adb.shell(
        "cmd package resolve-activity --brief -a android.intent.action.MAIN -c android.intent.category.HOME",
        serial=transport,
        timeout=15,
    )
    for line in out2.splitlines():
        line = line.strip()
        if "/" in line and not line.startswith("priority"):
            pkg = line.split("/", 1)[0].strip()
            if pkg and "." in pkg and pkg != "android":
                return pkg
    return ""


def is_protected_package(
    pkg: str,
    catalog: Dict[str, Any],
    default_launcher: str = "",
) -> Tuple[bool, str]:
    pkg_clean = pkg.strip()
    pkg_low = pkg_clean.lower()

    if default_launcher and pkg_low == default_launcher.strip().lower():
        return (
            True,
            f"BLOQUEADO: '{pkg_clean}' es el launcher activo actual (HOME). "
            "Instala y activa otro launcher predeterminado antes de tocarlo.",
        )

    nt = catalog.get("never_touch", {})
    exact = {p.lower() for p in nt.get("exact", [])}
    if pkg_low in exact:
        return True, f"BLOQUEADO: '{pkg_clean}' está en la lista crítica NEVER_TOUCH (riesgo de bootloop o pérdida de UI)."

    for prefix in nt.get("prefixes", []):
        if pkg_low.startswith(prefix.lower()):
            return True, f"BLOQUEADO: '{pkg_clean}' coincide con prefijo crítico protegido '{prefix}'."

    for sub in nt.get("substrings", []):
        if sub.lower() in pkg_low:
            return True, f"BLOQUEADO: '{pkg_clean}' contiene patrón de componente crítico '{sub}'."

    return False, ""


def detect_oem_key(manufacturer: str, brand: str, catalog: Dict[str, Any]) -> Optional[str]:
    haystack = f"{manufacturer} {brand}".lower()
    for oem_key, oem_data in catalog.get("oems", {}).items():
        for alias in oem_data.get("aliases", []):
            if alias.lower() in haystack:
                return oem_key
    return None


# ---------------------------------------------------------------------------
# Gestión del Registry y Carpetas Persistentes
# ---------------------------------------------------------------------------

class DeviceStore:
    def __init__(self, home: Optional[Path] = None) -> None:
        self.home = (home or get_store_home()).resolve()
        self.registry_path = self.home / "registry.json"
        self.devices_root = self.home / "devices"

    def ensure_dirs(self) -> None:
        self.home.mkdir(parents=True, exist_ok=True)
        self.devices_root.mkdir(parents=True, exist_ok=True)

    def load_registry(self) -> Dict[str, Any]:
        return load_json(
            self.registry_path,
            {"schema_version": 1, "updated_at": None, "devices": {}},
        )

    def save_registry(self, registry: Dict[str, Any]) -> None:
        registry["updated_at"] = now_iso()
        save_json(self.registry_path, registry)

    def find_device_entry(
        self,
        registry: Dict[str, Any],
        device_uid: str = "",
        serial_hw: str = "",
        android_id: str = "",
        query: str = "",
    ) -> Optional[Dict[str, Any]]:
        devices: Dict[str, Dict[str, Any]] = registry.get("devices", {})

        if device_uid and device_uid in devices:
            return devices[device_uid]

        if is_valid_hw_id(serial_hw):
            target = serial_hw.lower()
            for entry in devices.values():
                if (entry.get("serial_hw") or "").lower() == target:
                    return entry

        if is_valid_hw_id(android_id):
            target = android_id.lower()
            for entry in devices.values():
                if (entry.get("android_id") or "").lower() == target:
                    return entry

        if query:
            q = query.strip().lower()
            for entry in devices.values():
                candidates = [
                    entry.get("device_uid", ""),
                    entry.get("dir_name", ""),
                    entry.get("slug", ""),
                    entry.get("serial_hw", ""),
                    entry.get("alias", ""),
                    entry.get("model", ""),
                ]
                if any(q == c.lower() for c in candidates if c):
                    return entry
            for entry in devices.values():
                haystack = " ".join(
                    str(entry.get(k, ""))
                    for k in ("dir_name", "alias", "manufacturer", "model", "serial_hw")
                ).lower()
                if q in haystack:
                    return entry

        return None

    def device_dir(self, dir_name: str) -> Path:
        return self.devices_root / dir_name

    def default_state(self, device_uid: str) -> Dict[str, Any]:
        return {
            "schema_version": 1,
            "device_uid": device_uid,
            "last_session_id": None,
            "debloated_packages": {},
            "restricted_bg_packages": {},
            "settings_changes": {},
            "whitelist_changes": {},
            "optimizations_history": [],
        }

    def load_state(self, dev_dir: Path, device_uid: str) -> Dict[str, Any]:
        return load_json(dev_dir / "state.json", self.default_state(device_uid))

    def save_state(self, dev_dir: Path, state: Dict[str, Any]) -> None:
        save_json(dev_dir / "state.json", state)

    def get_active_session_dir(self, dev_dir: Path, state: Dict[str, Any]) -> Path:
        sid = state.get("last_session_id")
        if not sid:
            sid = now_session_id()
            state["last_session_id"] = sid
        sdir = dev_dir / "sessions" / sid
        sdir.mkdir(parents=True, exist_ok=True)
        return sdir


# ---------------------------------------------------------------------------
# Snapshots, Rollback Generator & Helpers de Paquetes
# ---------------------------------------------------------------------------

def fetch_package_list(adb: AdbClient, transport: str, flag: str = "") -> List[str]:
    cmd = f"pm list packages --user 0 {flag}".strip()
    _, out, _ = adb.shell(cmd, serial=transport, timeout=30)
    pkgs = []
    for line in out.splitlines():
        line = line.strip()
        if line.startswith("package:"):
            pkgs.append(line.split("package:", 1)[1].strip())
    return sorted(set(pkgs))


def fetch_tracked_settings(adb: AdbClient, transport: str) -> Dict[str, str]:
    values: Dict[str, str] = {}
    for ns, key in TRACKED_SETTINGS:
        _, out, _ = adb.shell(f"settings get {ns} {key}", serial=transport, timeout=15)
        val = out.strip()
        values[f"{ns}:{key}"] = val if val else "null"
    return values


def write_executable(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    current_mode = path.stat().st_mode
    path.chmod(current_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)


def render_rollback_header(profile: Dict[str, Any], scope_label: str) -> List[str]:
    serial_hw = profile.get("serial_hw", "")
    model_desc = f"{profile.get('manufacturer', '')} {profile.get('model', '')}".strip()
    lines = [
        "#!/usr/bin/env bash",
        "set -u",
        f"# Rollback ({scope_label}) generado automáticamente por stevtool-android-debugger",
        f"# Dispositivo: {model_desc} | UID: {profile.get('device_uid', '')}",
        f"# Generado: {now_iso()}",
        "",
        'ADB_BIN="${ADB_BIN:-$(command -v adb || echo "$HOME/.local/bin/adb")}"',
        'TRANSPORT="${1:-}"',
        'ADB_ARGS=()',
        'if [ -n "$TRANSPORT" ]; then',
        '  ADB_ARGS=(-s "$TRANSPORT")',
        'fi',
        "",
    ]
    if serial_hw:
        lines.extend(
            [
                f'EXPECTED_SERIAL={shlex.quote(serial_hw)}',
                'CONNECTED_SERIAL=$("$ADB_BIN" "${ADB_ARGS[@]}" shell getprop ro.serialno 2>/dev/null | tr -d "\\r\\n")',
                'if [ -n "$EXPECTED_SERIAL" ] && [ "$CONNECTED_SERIAL" != "$EXPECTED_SERIAL" ]; then',
                f'  echo "ERROR: Este rollback pertenece a {model_desc} ($EXPECTED_SERIAL), pero el dispositivo conectado es ($CONNECTED_SERIAL)." >&2',
                '  echo "Si tienes varios dispositivos, pasa el serial como argumento: ./rollback_all.sh <TRANSPORT>" >&2',
                '  exit 1',
                'fi',
                "",
            ]
        )
    return lines


def regenerate_master_rollback(
    dev_dir: Path,
    profile: Dict[str, Any],
    state: Dict[str, Any],
) -> Path:
    lines = render_rollback_header(profile, "MAESTRO ACUMULADO -> BASELINE")

    active_debloat = [
        (pkg, meta)
        for pkg, meta in sorted(state.get("debloated_packages", {}).items())
        if meta.get("status") == "active"
    ]
    active_bg = [
        (pkg, meta)
        for pkg, meta in sorted(state.get("restricted_bg_packages", {}).items())
        if meta.get("status") == "active"
    ]
    active_wl = [
        (pkg, meta)
        for pkg, meta in sorted(state.get("whitelist_changes", {}).items())
        if meta.get("status") == "active"
    ]
    settings_changes = sorted(state.get("settings_changes", {}).items())

    if not active_debloat and not active_bg and not active_wl and not settings_changes:
        lines.append('echo "No hay cambios activos que revertir en este dispositivo."')
    else:
        if active_debloat:
            lines.append('echo "=== Restaurando paquetes deshabilitados (--user 0) ==="')
            for pkg, meta in active_debloat:
                method = meta.get("method", "uninstall_user0")
                if method == "disable_user0":
                    lines.append(f'"$ADB_BIN" "${{ADB_ARGS[@]}}" shell pm enable --user 0 {shlex.quote(pkg)}')
                else:
                    lines.append(
                        f'"$ADB_BIN" "${{ADB_ARGS[@]}}" shell cmd package install-existing {shlex.quote(pkg)}'
                    )
            lines.append("")

        if active_bg:
            lines.append('echo "=== Restaurando permisos de segundo plano (appops / standby) ==="')
            for pkg, meta in active_bg:
                prev = meta.get("appops_prev", "allow") or "allow"
                if prev not in ("allow", "default", "ignore", "deny"):
                    prev = "allow"
                lines.append(
                    f'"$ADB_BIN" "${{ADB_ARGS[@]}}" shell cmd appops set {shlex.quote(pkg)} RUN_ANY_IN_BACKGROUND {shlex.quote(prev)}'
                )
                if meta.get("standby_bucket_applied"):
                    lines.append(
                        f'"$ADB_BIN" "${{ADB_ARGS[@]}}" shell am set-standby-bucket {shlex.quote(pkg)} active'
                    )
            lines.append("")

        if active_wl:
            lines.append('echo "=== Restaurando Doze Whitelist ==="')
            for pkg, meta in active_wl:
                op = "+" if meta.get("action") == "removed" else "-"
                lines.append(
                    f'"$ADB_BIN" "${{ADB_ARGS[@]}}" shell dumpsys deviceidle whitelist {op}{shlex.quote(pkg)}'
                )
            lines.append("")

        if settings_changes:
            lines.append('echo "=== Restaurando configuraciones de sistema (animaciones / energía / settings) ==="')
            for full_key, meta in settings_changes:
                ns, key = full_key.split(":", 1)
                baseline_val = str(meta.get("baseline", "null"))
                if baseline_val in ("", "null", "None"):
                    lines.append(
                        f'"$ADB_BIN" "${{ADB_ARGS[@]}}" shell settings delete {shlex.quote(ns)} {shlex.quote(key)}'
                    )
                else:
                    lines.append(
                        f'"$ADB_BIN" "${{ADB_ARGS[@]}}" shell settings put {shlex.quote(ns)} {shlex.quote(key)} {shlex.quote(baseline_val)}'
                    )
            lines.append("")

        lines.append('echo "Rollback maestro completado. Recomendado reiniciar con: adb reboot"')

    out_path = dev_dir / "rollback_all.sh"
    write_executable(out_path, "\n".join(lines) + "\n")
    return out_path


def append_session_rollback_cmd(
    session_dir: Path,
    profile: Dict[str, Any],
    cmd_line: str,
) -> Path:
    rb_path = session_dir / "rollback_session.sh"
    if not rb_path.exists():
        header = render_rollback_header(profile, f"SESIÓN {session_dir.name}")
        write_executable(rb_path, "\n".join(header) + "\n")
    append_text(rb_path, cmd_line + "\n")
    return rb_path


def log_session_action(session_dir: Path, message: str) -> None:
    append_text(session_dir / "actions.log", f"[{now_iso()}] {message}\n")


def require_synced_device(
    adb: AdbClient,
    store: DeviceStore,
    explicit_serial: Optional[str] = None,
) -> Tuple[str, Dict[str, Any], Dict[str, Any], Path, Dict[str, Any]]:
    transport = adb.resolve_serial(explicit_serial)
    info = identify_device(adb, transport)
    registry = store.load_registry()
    entry = store.find_device_entry(
        registry,
        device_uid=info["device_uid"],
        serial_hw=info["serial_hw"],
        android_id=info["android_id"],
    )
    if not entry:
        raise AdbError(
            "Este dispositivo aún no tiene carpeta de auditoría inicializada. "
            "Ejecuta primero `sync` para crear su baseline y registro persistente."
        )
    dev_dir = store.device_dir(entry["dir_name"])
    profile = load_json(dev_dir / "device_profile.json", entry)
    state = store.load_state(dev_dir, profile["device_uid"])
    return transport, info, profile, dev_dir, state


# ---------------------------------------------------------------------------
# Comandos CLI
# ---------------------------------------------------------------------------

def cmd_check_deps(adb: AdbClient, store: DeviceStore, args: argparse.Namespace) -> int:
    adb_path = adb.adb_bin
    scrcpy_path = shutil.which("scrcpy")
    adb_version = ""
    connected: List[Dict[str, str]] = []
    if adb_path:
        _, out, _ = adb.run(["version"], timeout=10)
        adb_version = " | ".join(line.strip() for line in out.splitlines()[:2] if line.strip())
        try:
            connected = adb.list_devices()
        except AdbError:
            connected = []

    registry = store.load_registry()
    result = {
        "adb_found": bool(adb_path),
        "adb_path": adb_path,
        "adb_version": adb_version,
        "scrcpy_found": bool(scrcpy_path),
        "scrcpy_path": scrcpy_path,
        "catalog_exists": CATALOG_PATH.exists(),
        "store_home": str(store.home),
        "registered_devices_count": len(registry.get("devices", {})),
        "connected_adb_devices": connected,
    }
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0 if adb_path else 1

    print("=== Verificación de Dependencias (stevtool-android-debugger) ===")
    print(f"- ADB:        {'OK -> ' + adb_path if adb_path else 'FALTA (brew install android-platform-tools)'}")
    if adb_version:
        print(f"  Versión:    {adb_version}")
    print(f"- scrcpy:     {'OK -> ' + scrcpy_path if scrcpy_path else 'No instalado (opcional: brew install scrcpy)'}")
    print(f"- Catálogo:   {'OK' if CATALOG_PATH.exists() else 'FALTA'} ({CATALOG_PATH})")
    print(f"- Almacén:    {store.home} ({len(registry.get('devices', {}))} dispositivos registrados)")
    print(f"- Conectados: {len(connected)}")
    for d in connected:
        print(f"    * {d['transport']} [{d['state']}] model={d.get('model', 'n/a')}")
    return 0 if adb_path else 1


def cmd_list(store: DeviceStore, args: argparse.Namespace) -> int:
    registry = store.load_registry()
    entries = list(registry.get("devices", {}).values())
    entries.sort(key=lambda x: x.get("last_seen", ""), reverse=True)

    enriched = []
    for e in entries:
        dev_dir = store.device_dir(e["dir_name"])
        state = store.load_state(dev_dir, e["device_uid"])
        active_debloat = sum(
            1 for m in state.get("debloated_packages", {}).values() if m.get("status") == "active"
        )
        reappeared = sum(
            1 for m in state.get("debloated_packages", {}).values() if m.get("status") == "reappeared_ota"
        )
        active_bg = sum(
            1 for m in state.get("restricted_bg_packages", {}).values() if m.get("status") == "active"
        )
        enriched.append(
            {
                **e,
                "folder": str(dev_dir),
                "active_debloat": active_debloat,
                "reappeared_ota": reappeared,
                "active_bg_restrictions": active_bg,
                "active_settings_changes": len(state.get("settings_changes", {})),
            }
        )

    if args.json:
        print(json.dumps({"store_home": str(store.home), "devices": enriched}, indent=2, ensure_ascii=False))
        return 0

    print(f"=== Dispositivos Registrados ({len(enriched)}) | Almacén: {store.home} ===")
    if not enriched:
        print("Aún no hay dispositivos registrados. Conecta un teléfono y ejecuta `sync`.")
        return 0
    for item in enriched:
        alias = f" [{item['alias']}]" if item.get("alias") else ""
        print(
            f"- {item['dir_name']}{alias}\n"
            f"  Equipo: {item.get('manufacturer')} {item.get('model')} | Android {item.get('android_version')} (SDK {item.get('sdk')})\n"
            f"  Serial: {item.get('serial_hw') or 'n/a'} | Sesiones: {item.get('session_count', 1)} | Última vez: {item.get('last_seen')}\n"
            f"  Cambios activos: debloat={item['active_debloat']}, bg_restrict={item['active_bg_restrictions']}, "
            f"settings={item['active_settings_changes']}"
            + (f", ⚠️ OTA_reaparecidos={item['reappeared_ota']}" if item["reappeared_ota"] else "")
            + f"\n  Carpeta: {item['folder']}"
        )
    return 0


def cmd_devices(adb: AdbClient, store: DeviceStore, args: argparse.Namespace) -> int:
    connected = adb.list_devices()
    registry = store.load_registry()
    results = []

    for d in connected:
        item: Dict[str, Any] = dict(d)
        if d["state"] == "device":
            info = identify_device(adb, d["transport"])
            existing = store.find_device_entry(
                registry,
                device_uid=info["device_uid"],
                serial_hw=info["serial_hw"],
                android_id=info["android_id"],
            )
            item["identity"] = info
            item["known"] = bool(existing)
            if existing:
                item["registered_dir"] = str(store.device_dir(existing["dir_name"]))
                item["alias"] = existing.get("alias", "")
                item["session_count"] = existing.get("session_count", 1)
                item["last_seen"] = existing.get("last_seen", "")
        else:
            item["known"] = False
        results.append(item)

    if args.json:
        print(json.dumps({"connected": results}, indent=2, ensure_ascii=False))
        return 0

    print(f"=== Dispositivos ADB Conectados ({len(results)}) ===")
    if not results:
        print("Ningún dispositivo conectado.")
        return 0
    for r in results:
        if r["state"] != "device":
            print(f"- {r['transport']} -> ESTADO: {r['state']} (requiere autorización o reconexión)")
            continue
        ident = r["identity"]
        status = (
            f"RECONOCIDO ({Path(r['registered_dir']).name}, sesiones={r['session_count']})"
            if r["known"]
            else "NUEVO (aún no sincronizado)"
        )
        alias_str = f" | Alias: {r['alias']}" if r.get("alias") else ""
        print(
            f"- Transport: {r['transport']} ({ident['last_connection_type'].upper()}) -> {status}{alias_str}\n"
            f"  Equipo: {ident['manufacturer']} {ident['model']} | Android {ident['android_version']} (SDK {ident['sdk']}) | Parche: {ident['security_patch']}\n"
            f"  Serial físico: {ident['serial_hw'] or 'n/a'} | UID: {ident['device_uid']}"
        )
    return 0


def cmd_connect_wifi(adb: AdbClient, args: argparse.Namespace) -> int:
    if args.pair:
        if not args.code:
            raise AdbError("Para emparejar (`--pair`) debes proporcionar `--code <6_DIGITOS>`.")
        rc, out, err = adb.run(["pair", args.pair, args.code], timeout=30)
        print(out.strip() or err.strip())
        if rc != 0:
            return rc

    if args.host:
        rc, out, err = adb.run(["connect", args.host], timeout=20)
        print(out.strip() or err.strip())
        if rc != 0 or "failed" in out.lower() or "unable to connect" in out.lower():
            return 1
    elif not args.pair:
        raise AdbError("Especifica `--host <IP:PORT>` y/o `--pair <IP:PAIR_PORT> --code <CODE>`.")
    return 0


def cmd_sync(adb: AdbClient, store: DeviceStore, args: argparse.Namespace) -> int:
    store.ensure_dirs()
    transport = adb.resolve_serial(args.serial)
    info = identify_device(adb, transport)
    registry = store.load_registry()
    existing = store.find_device_entry(
        registry,
        device_uid=info["device_uid"],
        serial_hw=info["serial_hw"],
        android_id=info["android_id"],
    )

    session_id = now_session_id()
    timestamp = now_iso()

    pkgs_all = fetch_package_list(adb, transport)
    pkgs_sys = fetch_package_list(adb, transport, "-s")
    pkgs_3p = fetch_package_list(adb, transport, "-3")
    pkgs_dis = fetch_package_list(adb, transport, "-d")
    settings_now = fetch_tracked_settings(adb, transport)
    default_launcher = detect_default_launcher(adb, transport)
    info["default_launcher"] = default_launcher

    is_new = existing is None
    diff_summary: Dict[str, Any] = {
        "os_changed": False,
        "os_changes": [],
        "packages_added": [],
        "packages_removed": [],
        "reappeared_debloated": [],
        "settings_drifted": [],
    }

    if is_new:
        base_slug = slugify(f"{info['manufacturer']}-{info['model']}")
        dir_name = f"{base_slug}__{info['short_id']}"
        dev_dir = store.device_dir(dir_name)
        dev_dir.mkdir(parents=True, exist_ok=True)

        profile = {
            **info,
            "dir_name": dir_name,
            "slug": base_slug,
            "alias": args.alias or "",
            "first_seen": timestamp,
            "last_seen": timestamp,
            "session_count": 1,
        }
        state = store.default_state(info["device_uid"])
        state["last_session_id"] = session_id

        # Guardar baseline INMUTABLE
        baseline_dir = dev_dir / "baseline"
        save_json(baseline_dir / "device_info.json", info)
        write_lines(baseline_dir / "packages_all.txt", pkgs_all)
        write_lines(baseline_dir / "packages_system.txt", pkgs_sys)
        write_lines(baseline_dir / "packages_3p.txt", pkgs_3p)
        write_lines(baseline_dir / "packages_disabled.txt", pkgs_dis)
        save_json(baseline_dir / "settings_original.json", settings_now)

        # Guardar current
        current_dir = dev_dir / "current"
        save_json(current_dir / "device_info.json", info)
        write_lines(current_dir / "packages_all.txt", pkgs_all)
        write_lines(current_dir / "packages_system.txt", pkgs_sys)
        write_lines(current_dir / "packages_3p.txt", pkgs_3p)
        write_lines(current_dir / "packages_disabled.txt", pkgs_dis)
        save_json(current_dir / "settings_current.json", settings_now)

        # Inicializar changelog.md
        alias_line = f"**Alias:** {profile['alias']}\n" if profile["alias"] else ""
        changelog_init = (
            f"# Bitácora Persistente Android: {info['manufacturer']} {info['model']}\n\n"
            f"- **UID:** `{info['device_uid']}`\n"
            f"- **Serial físico:** `{info['serial_hw'] or 'n/a'}`\n"
            f"- **Carpeta:** `{dev_dir}`\n"
            f"{alias_line}"
            f"- **Primer contacto:** {timestamp}\n\n"
            f"---\n\n"
            f"## Sesión `{session_id}` (Inicialización / Baseline)\n"
            f"- **Conexión:** `{transport}` ({info['last_connection_type'].upper()})\n"
            f"- **Sistema:** Android {info['android_version']} (SDK {info['sdk']}) | Parche: `{info['security_patch']}` | Build: `{info['build_id']}`\n"
            f"- **Launcher activo:** `{default_launcher or 'desconocido'}`\n"
            f"- **Inventario inicial:** {len(pkgs_all)} paquetes totales ({len(pkgs_sys)} sistema, {len(pkgs_3p)} terceros, {len(pkgs_dis)} deshabilitados)\n"
            f"- **Baseline inmutable guardado en:** `baseline/`\n\n"
        )
        (dev_dir / "changelog.md").write_text(changelog_init, encoding="utf-8")
    else:
        dir_name = existing["dir_name"]
        dev_dir = store.device_dir(dir_name)
        profile = load_json(dev_dir / "device_profile.json", existing)
        state = store.load_state(dev_dir, profile["device_uid"])

        # Comparar contra snapshot previo en current/
        prev_info = load_json(dev_dir / "current" / "device_info.json", {})
        prev_pkgs = set(read_lines(dev_dir / "current" / "packages_all.txt"))
        curr_pkgs = set(pkgs_all)
        prev_settings = load_json(dev_dir / "current" / "settings_current.json", {})

        for field, label in [
            ("android_version", "Android"),
            ("sdk", "SDK"),
            ("security_patch", "Parche de seguridad"),
            ("build_id", "Build"),
            ("default_launcher", "Launcher activo"),
        ]:
            old_v = prev_info.get(field, "")
            new_v = info.get(field, "")
            if old_v and new_v and old_v != new_v:
                diff_summary["os_changed"] = True
                diff_summary["os_changes"].append(f"{label}: `{old_v}` -> `{new_v}`")

        diff_summary["packages_added"] = sorted(curr_pkgs - prev_pkgs)
        diff_summary["packages_removed"] = sorted(prev_pkgs - curr_pkgs)

        # Detectar si una OTA reinstaló o re-habilitó paquetes que habíamos deshabilitado
        curr_disabled = set(pkgs_dis)
        curr_enabled = curr_pkgs - curr_disabled
        for pkg, meta in state.get("debloated_packages", {}).items():
            if meta.get("status") == "active" and pkg in curr_enabled:
                meta["status"] = "reappeared_ota"
                meta["reappeared_at"] = timestamp
                diff_summary["reappeared_debloated"].append(pkg)
            elif meta.get("status") == "reappeared_ota" and pkg not in curr_enabled:
                meta["status"] = "active"

        for k, new_val in settings_now.items():
            old_val = prev_settings.get(k)
            if old_val is not None and old_val != new_val:
                diff_summary["settings_drifted"].append(f"{k}: `{old_val}` -> `{new_val}`")

        # Actualizar current/ (NUNCA tocar baseline/)
        current_dir = dev_dir / "current"
        save_json(current_dir / "device_info.json", info)
        write_lines(current_dir / "packages_all.txt", pkgs_all)
        write_lines(current_dir / "packages_system.txt", pkgs_sys)
        write_lines(current_dir / "packages_3p.txt", pkgs_3p)
        write_lines(current_dir / "packages_disabled.txt", pkgs_dis)
        save_json(current_dir / "settings_current.json", settings_now)

        # Actualizar perfil
        prev_session_count = int(profile.get("session_count", 1))
        profile.update(info)
        profile["dir_name"] = dir_name
        profile["last_seen"] = timestamp
        profile["session_count"] = prev_session_count + 1
        if args.alias:
            profile["alias"] = args.alias
        state["last_session_id"] = session_id

        # Escribir diff_vs_previous.md en la sesión
        session_dir = dev_dir / "sessions" / session_id
        session_dir.mkdir(parents=True, exist_ok=True)
        diff_lines = [
            f"# Diff de Reconexión — Sesión `{session_id}`",
            f"- **Dispositivo:** {info['manufacturer']} {info['model']} (`{info['device_uid']}`)",
            f"- **Sesión #:** {profile['session_count']} | **Conexión:** `{transport}` ({info['last_connection_type'].upper()})",
            "",
        ]
        if diff_summary["os_changes"]:
            diff_lines.append("## Actualizaciones de Sistema / OTA Detectadas")
            diff_lines.extend(f"- {c}" for c in diff_summary["os_changes"])
            diff_lines.append("")
        if diff_summary["reappeared_debloated"]:
            diff_lines.append("## ⚠️ Paquetes Previamente Deshabilitados que Reaparecieron (Posible OTA)")
            diff_lines.extend(f"- `{p}`" for p in diff_summary["reappeared_debloated"])
            diff_lines.append("")
        if diff_summary["settings_drifted"]:
            diff_lines.append("## Cambios en Ajustes de Sistema desde la Última Sesión")
            diff_lines.extend(f"- {s}" for s in diff_summary["settings_drifted"])
            diff_lines.append("")
        diff_lines.append(f"## Paquetes Nuevos ({len(diff_summary['packages_added'])})")
        if diff_summary["packages_added"]:
            diff_lines.extend(f"- `{p}`" for p in diff_summary["packages_added"])
        else:
            diff_lines.append("- Ninguno")
        diff_lines.append("")
        diff_lines.append(f"## Paquetes Eliminados ({len(diff_summary['packages_removed'])})")
        if diff_summary["packages_removed"]:
            diff_lines.extend(f"- `{p}`" for p in diff_summary["packages_removed"])
        else:
            diff_lines.append("- Ninguno")
        diff_lines.append("")
        (session_dir / "diff_vs_previous.md").write_text("\n".join(diff_lines), encoding="utf-8")

        # Añadir nueva sesión al changelog acumulativo
        cl_block = [
            f"## Sesión `{session_id}` (Reconexión #{profile['session_count']})",
            f"- **Conexión:** `{transport}` ({info['last_connection_type'].upper()})",
            f"- **Sistema:** Android {info['android_version']} (SDK {info['sdk']}) | Parche: `{info['security_patch']}` | Build: `{info['build_id']}`",
            f"- **Inventario:** {len(pkgs_all)} paquetes ({len(pkgs_sys)} sistema, {len(pkgs_3p)} terceros, {len(pkgs_dis)} deshabilitados)",
        ]
        if diff_summary["os_changes"]:
            cl_block.append("- **Cambios de SO/OTA:** " + "; ".join(diff_summary["os_changes"]))
        if diff_summary["reappeared_debloated"]:
            cl_block.append(
                "- **⚠️ Bloatware reaparecido tras OTA:** "
                + ", ".join(f"`{p}`" for p in diff_summary["reappeared_debloated"])
            )
        cl_block.append(
            f"- **Delta paquetes vs sesión previa:** +{len(diff_summary['packages_added'])} nuevos / -{len(diff_summary['packages_removed'])} eliminados"
        )
        if diff_summary["settings_drifted"]:
            cl_block.append("- **Cambios de settings detectados:** " + "; ".join(diff_summary["settings_drifted"]))
        cl_block.append("")
        append_text(dev_dir / "changelog.md", "\n".join(cl_block) + "\n")

    # Guardar session_meta, profile, state, rollback_all y registry
    session_dir = dev_dir / "sessions" / session_id
    session_dir.mkdir(parents=True, exist_ok=True)
    save_json(
        session_dir / "session_meta.json",
        {
            "session_id": session_id,
            "started_at": timestamp,
            "transport": transport,
            "is_new_device": is_new,
            "diff_summary": diff_summary,
        },
    )
    save_json(dev_dir / "device_profile.json", profile)
    store.save_state(dev_dir, state)
    rb_path = regenerate_master_rollback(dev_dir, profile, state)

    registry["devices"][profile["device_uid"]] = {
        "device_uid": profile["device_uid"],
        "serial_hw": profile.get("serial_hw", ""),
        "android_id": profile.get("android_id", ""),
        "slug": profile.get("slug", ""),
        "dir_name": profile["dir_name"],
        "alias": profile.get("alias", ""),
        "manufacturer": profile.get("manufacturer", ""),
        "model": profile.get("model", ""),
        "android_version": profile.get("android_version", ""),
        "sdk": profile.get("sdk", ""),
        "build_id": profile.get("build_id", ""),
        "first_seen": profile.get("first_seen", timestamp),
        "last_seen": timestamp,
        "session_count": profile.get("session_count", 1),
    }
    store.save_registry(registry)

    payload = {
        "status": "new_device_initialized" if is_new else "existing_device_synced",
        "session_id": session_id,
        "device_dir": str(dev_dir),
        "changelog": str(dev_dir / "changelog.md"),
        "rollback_all": str(rb_path),
        "profile": profile,
        "inventory_counts": {
            "total": len(pkgs_all),
            "system": len(pkgs_sys),
            "third_party": len(pkgs_3p),
            "disabled": len(pkgs_dis),
        },
        "diff": diff_summary,
    }
    if args.json:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return 0

    header = "DISPOSITIVO NUEVO INICIALIZADO" if is_new else f"DISPOSITIVO RECONOCIDO (Sesión #{profile['session_count']})"
    print(f"=== {header} ===")
    print(f"- Equipo:      {profile['manufacturer']} {profile['model']}" + (f" [{profile['alias']}]" if profile.get("alias") else ""))
    print(f"- Android:     {profile['android_version']} (SDK {profile['sdk']}) | Parche: {profile['security_patch']}")
    print(f"- Serial/UID:  {profile['serial_hw'] or 'n/a'} | {profile['device_uid']}")
    print(f"- Launcher:    {default_launcher or 'desconocido'}")
    print(f"- Paquetes:    {len(pkgs_all)} totales ({len(pkgs_sys)} sistema, {len(pkgs_3p)} terceros, {len(pkgs_dis)} deshabilitados)")
    print(f"- Carpeta:     {dev_dir}")
    print(f"- Bitácora:    {dev_dir / 'changelog.md'}")
    print(f"- Rollback:    {rb_path}")
    if not is_new:
        if diff_summary["os_changes"]:
            print("- 🔄 Actualización detectada: " + "; ".join(diff_summary["os_changes"]))
        if diff_summary["reappeared_debloated"]:
            print(
                "- ⚠️  ALERTA OTA — Paquetes previamente deshabilitados que reaparecieron: "
                + ", ".join(diff_summary["reappeared_debloated"])
            )
        print(
            f"- Delta paquetes vs última sesión: +{len(diff_summary['packages_added'])} nuevos / -{len(diff_summary['packages_removed'])} eliminados"
        )
        if diff_summary["settings_drifted"]:
            print("- Cambios en settings: " + "; ".join(diff_summary["settings_drifted"]))
    return 0


def cmd_audit(adb: AdbClient, store: DeviceStore, args: argparse.Namespace) -> int:
    transport, info, profile, dev_dir, state = require_synced_device(adb, store, args.serial)
    session_dir = store.get_active_session_dir(dev_dir, state)

    _, uptime_out, _ = adb.shell("uptime", serial=transport, timeout=15)
    _, df_out, _ = adb.shell("df -h /data /storage/emulated 2>/dev/null || df -h /data", serial=transport, timeout=15)
    _, mem_out, _ = adb.shell("head -n 8 /proc/meminfo", serial=transport, timeout=15)
    _, batt_out, _ = adb.shell("dumpsys battery", serial=transport, timeout=15)
    _, thermal_out, _ = adb.shell("dumpsys thermalservice 2>/dev/null | head -n 35", serial=transport, timeout=15)
    _, doze_out, _ = adb.shell("dumpsys deviceidle get deep; dumpsys deviceidle get light", serial=transport, timeout=15)
    _, bstats_out, _ = adb.shell(
        "dumpsys batterystats --charged 2>/dev/null | grep -E 'Estimated power use|Uid |Wake lock|Screen on|Discharge:' | head -n 45",
        serial=transport,
        timeout=30,
    )
    _, top_out, _ = adb.shell("top -n 1 -b 2>/dev/null | head -n 22", serial=transport, timeout=20)
    _, svc_out, _ = adb.shell(
        "dumpsys activity services | grep -E 'ServiceRecord\\{' | head -n 50",
        serial=transport,
        timeout=20,
    )
    _, a11y_out, _ = adb.shell("settings get secure enabled_accessibility_services", serial=transport, timeout=15)
    _, dpm_out, _ = adb.shell("dumpsys device_policy | grep -E 'Admin|Device Owner|Profile Owner' | head -n 20", serial=transport, timeout=15)
    settings_now = fetch_tracked_settings(adb, transport)

    # Extraer métricas clave de batería y RAM para resumen
    batt_level = re.search(r"level:\s*(\d+)", batt_out)
    batt_temp = re.search(r"temperature:\s*(\d+)", batt_out)
    batt_health = re.search(r"health:\s*(\d+)", batt_out)
    mem_total_kb = re.search(r"MemTotal:\s*(\d+)\s*kB", mem_out)
    mem_avail_kb = re.search(r"MemAvailable:\s*(\d+)\s*kB", mem_out)

    temp_c = f"{int(batt_temp.group(1)) / 10:.1f}°C" if batt_temp else "n/a"
    ram_total_gb = round(int(mem_total_kb.group(1)) / (1024 * 1024), 2) if mem_total_kb else None
    ram_avail_gb = round(int(mem_avail_kb.group(1)) / (1024 * 1024), 2) if mem_avail_kb else None
    health_map = {"2": "Good", "3": "Overheat", "4": "Dead", "5": "Over Voltage", "7": "Cold"}
    health_str = health_map.get(batt_health.group(1), batt_health.group(1)) if batt_health else "n/a"

    # Heurística simple de perfil de optimización sugerido
    if ram_total_gb is not None and ram_total_gb <= 6.5:
        profile_hint = "Gama media/entrada (≤6GB RAM): priorizar compilación ART, escalas de animación 0.5x/0.75x, revisar almacenamiento y desactivar RAM virtual en Ajustes."
    else:
        profile_hint = "Gama media-alta/alta (>6GB RAM): priorizar limpieza de telemetría OEM, restricción de apps en segundo plano (appops) para maximizar batería en reposo y bajar temperatura."

    report_md = f"""# Reporte de Auditoría Android — {profile['manufacturer']} {profile['model']}

- **Fecha:** {now_iso()}
- **Sesión:** `{session_dir.name}`
- **UID:** `{profile['device_uid']}` | **Serial:** `{profile.get('serial_hw') or 'n/a'}`
- **Sistema:** Android {info['android_version']} (SDK {info['sdk']}) | Parche: `{info['security_patch']}` | Build: `{info['build_id']}`
- **Launcher activo:** `{info.get('default_launcher') or 'desconocido'}`

## Resumen Rápido
- **Batería:** {batt_level.group(1) + '%' if batt_level else 'n/a'} | **Temp:** {temp_c} | **Salud:** {health_str}
- **RAM:** {f'{ram_avail_gb} GB libres / {ram_total_gb} GB totales' if ram_total_gb else 'n/a'}
- **Animaciones:** window=`{settings_now.get('global:window_animation_scale')}`, transition=`{settings_now.get('global:transition_animation_scale')}`, animator=`{settings_now.get('global:animator_duration_scale')}`
- **DNS Privado:** mode=`{settings_now.get('global:private_dns_mode')}`, host=`{settings_now.get('global:private_dns_specifier')}`
- **Servicios de Accesibilidad activos:** `{a11y_out.strip() or 'ninguno'}`
- **Perfil sugerido:** {profile_hint}

## Uptime y Almacenamiento (`/data`)
```text
{uptime_out.strip()}

{df_out.strip()}
```

## Memoria (`/proc/meminfo`)
```text
{mem_out.strip()}
```

## Batería y Doze
```text
{batt_out.strip()}

--- Doze (deep / light) ---
{doze_out.strip()}
```

## Consumidores de Batería y Wakelocks (`batterystats --charged`)
```text
{bstats_out.strip() or '(sin datos disponibles en este dispositivo)'}
```

## Estado Térmico (`thermalservice`)
```text
{thermal_out.strip() or '(no disponible)'}
```

## Procesos Top CPU (`top`)
```text
{top_out.strip() or '(no disponible)'}
```

## Servicios Activos en Segundo Plano (muestra hasta 50)
```text
{svc_out.strip() or '(no disponible)'}
```

## Administradores de Dispositivo (`device_policy`)
```text
{dpm_out.strip() or '(ninguno reportado)'}
```
"""

    current_report = dev_dir / "current" / "audit_report.md"
    session_report = session_dir / "audit_report.md"
    current_report.write_text(report_md, encoding="utf-8")
    session_report.write_text(report_md, encoding="utf-8")
    log_session_action(session_dir, f"Auditoría completada -> {session_report.name}")

    summary = {
        "report_path": str(current_report),
        "session_report_path": str(session_report),
        "battery_level": int(batt_level.group(1)) if batt_level else None,
        "battery_temp_c": temp_c,
        "battery_health": health_str,
        "ram_total_gb": ram_total_gb,
        "ram_avail_gb": ram_avail_gb,
        "settings": settings_now,
        "accessibility_services": a11y_out.strip(),
        "profile_hint": profile_hint,
    }
    if args.json:
        print(json.dumps(summary, indent=2, ensure_ascii=False))
        return 0

    print(f"=== Auditoría Completada: {profile['manufacturer']} {profile['model']} ===")
    print(f"- Batería:     {summary['battery_level']}% | Temp: {temp_c} | Salud: {health_str}")
    if ram_total_gb:
        print(f"- RAM:         {ram_avail_gb} GB disponibles / {ram_total_gb} GB totales")
    print(
        f"- Animaciones: window={settings_now.get('global:window_animation_scale')}, "
        f"transition={settings_now.get('global:transition_animation_scale')}, "
        f"animator={settings_now.get('global:animator_duration_scale')}"
    )
    print(
        f"- DNS Privado: {settings_now.get('global:private_dns_mode')} "
        f"({settings_now.get('global:private_dns_specifier')})"
    )
    print(f"- Accesibil.:  {a11y_out.strip() or 'ninguno'}")
    print(f"- Sugerencia:  {profile_hint}")
    print(f"- Reporte MD:  {current_report}")
    return 0


def cmd_scan_bloat(adb: AdbClient, store: DeviceStore, args: argparse.Namespace) -> int:
    transport, info, profile, dev_dir, state = require_synced_device(adb, store, args.serial)
    catalog = load_catalog()
    installed = set(fetch_package_list(adb, transport, "-e"))
    default_launcher = detect_default_launcher(adb, transport)
    oem_key = detect_oem_key(info["manufacturer"], info["brand"], catalog)

    telemetry_hits: List[Dict[str, Any]] = []
    optional_hits: List[Dict[str, Any]] = []
    seen_pkgs = set()

    def collect_entries(entries: List[Dict[str, Any]], source: str, bucket: List[Dict[str, Any]]) -> None:
        for item in entries:
            pkg = item["pkg"]
            if pkg in installed and pkg not in seen_pkgs:
                blocked, _ = is_protected_package(pkg, catalog, default_launcher)
                if blocked:
                    continue
                seen_pkgs.add(pkg)
                bucket.append({**item, "source": source})

    collect_entries(catalog.get("universal", {}).get("telemetry", []), "universal", telemetry_hits)
    collect_entries(catalog.get("universal", {}).get("optional_bloat", []), "universal", optional_hits)

    oem_warnings: List[str] = []
    oem_display = "Genérico / AOSP"
    if oem_key:
        oem_data = catalog["oems"][oem_key]
        oem_display = oem_data.get("display_name", oem_key)
        oem_warnings = oem_data.get("warnings", [])
        collect_entries(oem_data.get("telemetry", []), oem_key, telemetry_hits)
        collect_entries(oem_data.get("optional_bloat", []), oem_key, optional_hits)

    # Heurística + búsqueda de operadora
    keywords = [k.lower() for k in catalog.get("heuristic_keywords", [])]
    if args.carrier:
        for kw in args.carrier.split(","):
            if kw.strip():
                keywords.append(kw.strip().lower())

    heuristic_hits: List[Dict[str, Any]] = []
    for pkg in sorted(installed):
        if pkg in seen_pkgs:
            continue
        blocked, _ = is_protected_package(pkg, catalog, default_launcher)
        if blocked:
            continue
        pkg_low = pkg.lower()
        segments = set(pkg_low.split("."))
        matched_kw = []
        for kw in keywords:
            # Para keywords cortos (<=4 caracteres, ej. 'ice', 'msa', 'vzw', 'att'), exigir segmento exacto para evitar falsos positivos ('service', 'device').
            kw_clean = kw.strip(".")
            if len(kw_clean) <= 4 and "." not in kw:
                if kw_clean in segments:
                    matched_kw.append(kw)
            else:
                if kw in pkg_low:
                    matched_kw.append(kw)
        if matched_kw:
            heuristic_hits.append(
                {
                    "pkg": pkg,
                    "matched_keywords": matched_kw,
                    "note": "Candidato detectado por heurística/operadora. Inspeccionar con `inspect-pkg` antes de tocar.",
                }
            )

    reappeared = [
        pkg
        for pkg, meta in sorted(state.get("debloated_packages", {}).items())
        if meta.get("status") == "reappeared_ota" and pkg in installed
    ]

    scan_result = {
        "scanned_at": now_iso(),
        "oem_detected": oem_key,
        "oem_display": oem_display,
        "oem_warnings": oem_warnings,
        "default_launcher": default_launcher,
        "reappeared_after_ota": reappeared,
        "telemetry_present": telemetry_hits,
        "optional_bloat_present": optional_hits,
        "heuristic_candidates": heuristic_hits,
    }
    save_json(dev_dir / "current" / "bloat_scan.json", scan_result)

    if args.json:
        print(json.dumps(scan_result, indent=2, ensure_ascii=False))
        return 0

    print(f"=== Escaneo de Telemetría y Bloatware: {profile['manufacturer']} {profile['model']} ({oem_display}) ===")
    if oem_warnings:
        for w in oem_warnings:
            print(f"⚠️  AVISO OEM: {w}")
    if reappeared:
        print(f"\n🔄 Reaparecidos tras OTA ({len(reappeared)}):")
        for p in reappeared:
            print(f"  - {p}")

    print(f"\n📡 Telemetría / Publicidad instalada ({len(telemetry_hits)}):")
    if telemetry_hits:
        for item in telemetry_hits:
            print(f"  - {item['pkg']} [{item['risk']}] — {item['label']}: {item['description']}")
    else:
        print("  (Ninguno del catálogo detectado actualmente)")

    print(f"\n🧹 Bloatware opcional instalado ({len(optional_hits)}):")
    if optional_hits:
        for item in optional_hits:
            print(f"  - {item['pkg']} [{item['risk']}] — {item['label']}: {item['description']}")
    else:
        print("  (Ninguno del catálogo detectado actualmente)")

    print(f"\n🔍 Candidatos por heurística / operadora ({len(heuristic_hits)}):")
    if heuristic_hits:
        for item in heuristic_hits[:40]:
            print(f"  - {item['pkg']} (match: {', '.join(item['matched_keywords'])})")
        if len(heuristic_hits) > 40:
            print(f"  ... y {len(heuristic_hits) - 40} más (ver {dev_dir / 'current' / 'bloat_scan.json'})")
    else:
        print("  (Ninguno)")

    print(f"\nGuardado en: {dev_dir / 'current' / 'bloat_scan.json'}")
    return 0


def cmd_inspect_pkg(adb: AdbClient, args: argparse.Namespace) -> int:
    transport = adb.resolve_serial(args.serial)
    catalog = load_catalog()
    pkg = args.pkg.strip()
    default_launcher = detect_default_launcher(adb, transport)
    blocked, reason = is_protected_package(pkg, catalog, default_launcher)

    _, path_out, _ = adb.shell(f"pm path {shlex.quote(pkg)}", serial=transport, timeout=15)
    _, ver_out, _ = adb.shell(
        f"dumpsys package {shlex.quote(pkg)} | grep -E 'versionName|versionCode|firstInstallTime|lastUpdateTime|pkgFlags|installerPackageName' | head -n 12",
        serial=transport,
        timeout=20,
    )
    _, appops_out, _ = adb.shell(
        f"cmd appops get {shlex.quote(pkg)} RUN_ANY_IN_BACKGROUND 2>/dev/null",
        serial=transport,
        timeout=15,
    )
    _, bucket_out, _ = adb.shell(
        f"am get-standby-bucket {shlex.quote(pkg)} 2>/dev/null",
        serial=transport,
        timeout=15,
    )
    _, pid_out, _ = adb.shell(f"pidof {shlex.quote(pkg)} 2>/dev/null", serial=transport, timeout=10)

    installed = bool(path_out.strip())
    is_system = any(
        p in path_out for p in ("/system/", "/product/", "/vendor/", "/system_ext/", "/apex/")
    )

    result = {
        "package": pkg,
        "installed": installed,
        "is_system": is_system,
        "protected_never_touch": blocked,
        "protection_reason": reason,
        "apk_paths": [l.replace("package:", "").strip() for l in path_out.splitlines() if l.strip()],
        "running_pids": pid_out.strip().split() if pid_out.strip() else [],
        "standby_bucket": bucket_out.strip(),
        "run_any_in_background": appops_out.strip(),
        "metadata": [l.strip() for l in ver_out.splitlines() if l.strip()],
    }
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0

    print(f"=== Inspección de Paquete: {pkg} ===")
    print(f"- Instalado:  {'Sí' if installed else 'No'} ({'Sistema' if is_system else 'Terceros'})")
    print(f"- Protegido:  {'⛔ SÍ — ' + reason if blocked else 'No (permitido tras revisión)'}")
    print(f"- En ejecuc.: {'Sí (PIDs: ' + ', '.join(result['running_pids']) + ')' if result['running_pids'] else 'No'}")
    print(f"- Standby:    {result['standby_bucket'] or 'n/a'}")
    print(f"- AppOps BG:  {result['run_any_in_background'] or 'n/a'}")
    if result["apk_paths"]:
        print("- APK Path:   " + ", ".join(result["apk_paths"]))
    if result["metadata"]:
        print("- Metadatos:")
        for m in result["metadata"]:
            print(f"    {m}")
    return 0


def cmd_debloat(adb: AdbClient, store: DeviceStore, args: argparse.Namespace) -> int:
    transport, _, profile, dev_dir, state = require_synced_device(adb, store, args.serial)
    catalog = load_catalog()
    default_launcher = detect_default_launcher(adb, transport)
    session_dir = store.get_active_session_dir(dev_dir, state)

    raw_pkgs = [p.strip() for p in args.pkgs.split(",") if p.strip()]
    if not raw_pkgs:
        raise AdbError("Debes indicar al menos un paquete con `--pkgs pkg1,pkg2`.")

    # Fase 1: Validación estricta de TODOS los paquetes antes de tocar el teléfono
    blocked_list = []
    for pkg in raw_pkgs:
        blocked, reason = is_protected_package(pkg, catalog, default_launcher)
        if blocked:
            blocked_list.append((pkg, reason))
    if blocked_list:
        msg = "OPERACIÓN ABORTADA POR GUARDRAIL DE SEGURIDAD:\n" + "\n".join(
            f"  - {pkg}: {reason}" for pkg, reason in blocked_list
        )
        raise AdbError(msg)

    results = []
    changed_pkgs = []
    for pkg in raw_pkgs:
        if args.dry_run:
            results.append({"pkg": pkg, "status": "dry_run", "output": f"Simulado: pm uninstall --user 0 {pkg}"})
            continue

        rc, out, err = adb.shell(f"pm uninstall --user 0 {shlex.quote(pkg)}", serial=transport, timeout=30)
        combined = f"{out} {err}".strip()

        # FIX CRÍTICO: `pm uninstall --user 0` puede retornar exit code 0 aunque imprima Failure.
        if "success" in combined.lower():
            state["debloated_packages"][pkg] = {
                "method": "uninstall_user0",
                "applied_at": now_iso(),
                "session_id": session_dir.name,
                "reason": args.reason or "Debloat aprobado por usuario",
                "status": "active",
            }
            changed_pkgs.append(pkg)
            log_session_action(session_dir, f"DEBLOAT OK (uninstall --user 0): {pkg} | out={combined}")
            append_session_rollback_cmd(
                session_dir,
                profile,
                f'"$ADB_BIN" "${{ADB_ARGS[@]}}" shell cmd package install-existing {shlex.quote(pkg)}',
            )
            results.append({"pkg": pkg, "status": "success", "method": "uninstall_user0", "output": combined})
        elif "not installed" in combined.lower():
            log_session_action(session_dir, f"DEBLOAT SKIPPED (no instalado): {pkg} | out={combined}")
            results.append({"pkg": pkg, "status": "skipped_not_installed", "output": combined})
        else:
            # Fallback automático para Android 17+ / apps de sistema protegidas contra uninstall --user 0:
            # `pm disable-user --user 0` deshabilita limpiamente sin root y se revierte con `pm enable --user 0`.
            rc2, out2, err2 = adb.shell(f"pm disable-user --user 0 {shlex.quote(pkg)}", serial=transport, timeout=30)
            combined2 = f"{out2} {err2}".strip()
            if "disabled-user" in combined2.lower() or "disabled" in combined2.lower():
                state["debloated_packages"][pkg] = {
                    "method": "disable_user0",
                    "applied_at": now_iso(),
                    "session_id": session_dir.name,
                    "reason": args.reason or "Debloat aprobado por usuario",
                    "status": "active",
                }
                changed_pkgs.append(pkg)
                log_session_action(session_dir, f"DEBLOAT OK (disable-user --user 0): {pkg} | out={combined2}")
                append_session_rollback_cmd(
                    session_dir,
                    profile,
                    f'"$ADB_BIN" "${{ADB_ARGS[@]}}" shell pm enable --user 0 {shlex.quote(pkg)}',
                )
                results.append({"pkg": pkg, "status": "success", "method": "disable_user0", "output": combined2})
            else:
                log_session_action(
                    session_dir,
                    f"DEBLOAT FAILED (rc={rc}/{rc2}): {pkg} | uninstall={combined} | disable={combined2}",
                )
                results.append(
                    {"pkg": pkg, "status": "failed", "output": f"uninstall: {combined} | disable-user: {combined2}"}
                )

    if not args.dry_run and changed_pkgs:
        store.save_state(dev_dir, state)
        regenerate_master_rollback(dev_dir, profile, state)
        reason_note = f" *(Motivo: {args.reason})*" if args.reason else ""
        cl = (
            f"### Debloat aplicado (`{now_iso()}`){reason_note}\n"
            + "\n".join(f"- Deshabilitado (`--user 0`): `{p}`" for p in changed_pkgs)
            + "\n\n"
        )
        append_text(dev_dir / "changelog.md", cl)

    if args.json:
        print(json.dumps({"dry_run": args.dry_run, "results": results}, indent=2, ensure_ascii=False))
        return 0

    tag = " [DRY-RUN]" if args.dry_run else ""
    print(f"=== Resultado Debloat{tag} ===")
    for r in results:
        print(f"- {r['pkg']}: {r['status']} ({r['output']})")
    if changed_pkgs:
        print(f"Rollback maestro actualizado: {dev_dir / 'rollback_all.sh'}")
    return 0


def cmd_restrict_bg(adb: AdbClient, store: DeviceStore, args: argparse.Namespace) -> int:
    transport, _, profile, dev_dir, state = require_synced_device(adb, store, args.serial)
    catalog = load_catalog()
    default_launcher = detect_default_launcher(adb, transport)
    session_dir = store.get_active_session_dir(dev_dir, state)

    raw_pkgs = [p.strip() for p in args.pkgs.split(",") if p.strip()]
    if not raw_pkgs:
        raise AdbError("Debes indicar al menos un paquete con `--pkgs pkg1,pkg2`.")

    for pkg in raw_pkgs:
        blocked, reason = is_protected_package(pkg, catalog, default_launcher)
        if blocked:
            raise AdbError(f"OPERACIÓN ABORTADA POR GUARDRAIL: {pkg} -> {reason}")

    results = []
    changed = []
    for pkg in raw_pkgs:
        _, prev_out, _ = adb.shell(
            f"cmd appops get {shlex.quote(pkg)} RUN_ANY_IN_BACKGROUND 2>/dev/null",
            serial=transport,
            timeout=15,
        )
        prev_mode = "allow"
        m = re.search(r"RUN_ANY_IN_BACKGROUND:\s*(\w+)", prev_out)
        if m:
            prev_mode = m.group(1).lower()

        if args.dry_run:
            results.append({"pkg": pkg, "status": "dry_run", "prev_mode": prev_mode, "target_bucket": args.bucket})
            continue

        rc1, out1, err1 = adb.shell(
            f"cmd appops set {shlex.quote(pkg)} RUN_ANY_IN_BACKGROUND ignore",
            serial=transport,
            timeout=15,
        )
        bucket_out = ""
        if args.bucket:
            _, b_out, b_err = adb.shell(
                f"am set-standby-bucket {shlex.quote(pkg)} {shlex.quote(args.bucket)}",
                serial=transport,
                timeout=15,
            )
            bucket_out = f"{b_out} {b_err}".strip()

        combined = f"{out1} {err1}".strip()
        if rc1 == 0 and "error" not in combined.lower() and "exception" not in combined.lower():
            state["restricted_bg_packages"][pkg] = {
                "appops_prev": prev_mode,
                "appops_applied": "ignore",
                "standby_bucket_applied": args.bucket or "",
                "applied_at": now_iso(),
                "session_id": session_dir.name,
                "reason": args.reason or "Restricción de consumo en segundo plano",
                "status": "active",
            }
            changed.append(pkg)
            log_session_action(
                session_dir,
                f"RESTRICT-BG OK: {pkg} (prev={prev_mode} -> ignore, bucket={args.bucket or 'unchanged'})",
            )
            append_session_rollback_cmd(
                session_dir,
                profile,
                f'"$ADB_BIN" "${{ADB_ARGS[@]}}" shell cmd appops set {shlex.quote(pkg)} RUN_ANY_IN_BACKGROUND {shlex.quote(prev_mode)}',
            )
            if args.bucket:
                append_session_rollback_cmd(
                    session_dir,
                    profile,
                    f'"$ADB_BIN" "${{ADB_ARGS[@]}}" shell am set-standby-bucket {shlex.quote(pkg)} active',
                )
            results.append({"pkg": pkg, "status": "success", "prev_mode": prev_mode, "bucket_out": bucket_out})
        else:
            log_session_action(session_dir, f"RESTRICT-BG FAILED: {pkg} | {combined}")
            results.append({"pkg": pkg, "status": "failed", "output": combined})

    if not args.dry_run and changed:
        store.save_state(dev_dir, state)
        regenerate_master_rollback(dev_dir, profile, state)
        cl = (
            f"### Restricción de segundo plano (`{now_iso()}`)\n"
            + "\n".join(
                f"- `{p}` -> `RUN_ANY_IN_BACKGROUND=ignore`"
                + (f", standby=`{args.bucket}`" if args.bucket else "")
                for p in changed
            )
            + "\n\n"
        )
        append_text(dev_dir / "changelog.md", cl)

    if args.json:
        print(json.dumps({"dry_run": args.dry_run, "results": results}, indent=2, ensure_ascii=False))
        return 0

    print("=== Resultado Restricción en Segundo Plano ===")
    for r in results:
        print(f"- {r['pkg']}: {r['status']}")
    return 0


def cmd_optimize(adb: AdbClient, store: DeviceStore, args: argparse.Namespace) -> int:
    transport, _, profile, dev_dir, state = require_synced_device(adb, store, args.serial)
    session_dir = store.get_active_session_dir(dev_dir, state)
    baseline_settings = load_json(dev_dir / "baseline" / "settings_original.json", {})

    if not any([args.art, args.trim_caches, args.anim_preset]):
        raise AdbError("Indica al menos una optimización: `--art`, `--trim-caches` y/o `--anim-preset <preset>`.")

    actions_summary: List[str] = []
    results: Dict[str, Any] = {}

    if args.anim_preset:
        preset = args.anim_preset
        if preset == "stock":
            for key in ("window_animation_scale", "transition_animation_scale", "animator_duration_scale"):
                full_key = f"global:{key}"
                base_val = str(baseline_settings.get(full_key, "1.0"))
                if base_val in ("", "null", "None"):
                    adb.shell(f"settings delete global {key}", serial=transport, timeout=15)
                else:
                    adb.shell(f"settings put global {key} {shlex.quote(base_val)}", serial=transport, timeout=15)
                state["settings_changes"].pop(full_key, None)
            actions_summary.append("Animaciones restauradas al baseline original (`stock`).")
            results["animations"] = "restored_to_baseline"
        else:
            targets = ANIMATION_PRESETS[preset]
            for key, target_val in targets.items():
                full_key = f"global:{key}"
                base_val = str(baseline_settings.get(full_key, "null"))
                adb.shell(f"settings put global {key} {shlex.quote(target_val)}", serial=transport, timeout=15)
                state["settings_changes"][full_key] = {
                    "baseline": base_val,
                    "current_applied": target_val,
                    "applied_at": now_iso(),
                    "session_id": session_dir.name,
                }
                if base_val in ("", "null", "None"):
                    rb_cmd = f'"$ADB_BIN" "${{ADB_ARGS[@]}}" shell settings delete global {shlex.quote(key)}'
                else:
                    rb_cmd = f'"$ADB_BIN" "${{ADB_ARGS[@]}}" shell settings put global {shlex.quote(key)} {shlex.quote(base_val)}'
                append_session_rollback_cmd(session_dir, profile, rb_cmd)
            actions_summary.append(f"Escalas de animación ajustadas a preset `{preset}` ({targets}).")
            results["animations"] = targets

    if args.trim_caches:
        rc, out, err = adb.shell("pm trim-caches 999G", serial=transport, timeout=60)
        combined = f"{out} {err}".strip()
        ok = rc == 0 and "exception" not in combined.lower() and "security" not in combined.lower()
        results["trim_caches"] = {"ok": ok, "output": combined or "OK"}
        state["optimizations_history"].append(
            {"type": "trim_caches", "applied_at": now_iso(), "session_id": session_dir.name, "ok": ok, "output": combined}
        )
        actions_summary.append(
            "Limpieza de cachés (`pm trim-caches 999G`): " + ("OK" if ok else f"Omitido/restringido ({combined})")
        )

    if args.art:
        print("Ejecutando recompilación nativa ART (`cmd package bg-dexopt-job`), esto puede tardar 2–12 minutos...", file=sys.stderr)
        rc, out, err = adb.shell("cmd package bg-dexopt-job", serial=transport, timeout=900)
        combined = f"{out} {err}".strip()
        cancelled = "cancelled" in combined.lower() or "canceled" in combined.lower()
        if cancelled:
            print(
                "`bg-dexopt-job` fue cancelado por condiciones del scheduler (térmica/batería/pantalla). "
                "Aplicando fallback directo `pm compile -m speed-profile -a`...",
                file=sys.stderr,
            )
            rc2, out2, err2 = adb.shell("pm compile -m speed-profile -a", serial=transport, timeout=900)
            combined2 = f"{out2} {err2}".strip()
            ok_count = combined2.count("] Success")
            fail_count = combined2.count("] Failure")
            if ok_count > 0:
                short_summary = f"Success ({ok_count} paquetes compilados, {fail_count} fallos)"
                ok = rc2 == 0 and fail_count == 0
            else:
                short_summary = combined2[:240] or "Success"
                ok = rc2 == 0 and ("success" in combined2.lower() or combined2 == "")
            results["art_bg_dexopt"] = {
                "ok": ok,
                "method": "pm_compile_speed_profile",
                "output": short_summary,
                "bg_dexopt_output": combined,
            }
            state["optimizations_history"].append(
                {
                    "type": "art_compile_speed_profile",
                    "applied_at": now_iso(),
                    "session_id": session_dir.name,
                    "ok": ok,
                    "output": short_summary,
                }
            )
            actions_summary.append(
                f"Compilación ART (`pm compile -m speed-profile -a`, fallback por cancelación de `bg-dexopt-job`): {short_summary}"
            )
        else:
            ok = rc == 0 and ("success" in combined.lower() or combined == "")
            results["art_bg_dexopt"] = {"ok": ok, "method": "bg_dexopt_job", "output": combined or "OK"}
            state["optimizations_history"].append(
                {"type": "art_bg_dexopt", "applied_at": now_iso(), "session_id": session_dir.name, "ok": ok, "output": combined}
            )
            actions_summary.append(f"Compilación ART (`bg-dexopt-job`): {combined or 'Completado'}")

    store.save_state(dev_dir, state)
    regenerate_master_rollback(dev_dir, profile, state)
    for line in actions_summary:
        log_session_action(session_dir, f"OPTIMIZE: {line}")

    cl = (
        f"### Optimizaciones de sistema (`{now_iso()}`)\n"
        + "\n".join(f"- {a}" for a in actions_summary)
        + "\n\n"
    )
    append_text(dev_dir / "changelog.md", cl)

    if args.json:
        print(json.dumps({"results": results, "summary": actions_summary}, indent=2, ensure_ascii=False))
        return 0

    print("=== Optimizaciones Aplicadas ===")
    for a in actions_summary:
        print(f"- {a}")
    return 0


def cmd_set_setting(adb: AdbClient, store: DeviceStore, args: argparse.Namespace) -> int:
    transport, _, profile, dev_dir, state = require_synced_device(adb, store, args.serial)
    session_dir = store.get_active_session_dir(dev_dir, state)
    baseline_settings = load_json(dev_dir / "baseline" / "settings_original.json", {})

    ns = args.namespace.strip().lower()
    key = args.key.strip()
    target_val = args.value.strip()
    full_key = f"{ns}:{key}"

    _, cur_out, _ = adb.shell(f"settings get {shlex.quote(ns)} {shlex.quote(key)}", serial=transport, timeout=15)
    current_val = cur_out.strip() or "null"

    existing_meta = state.setdefault("settings_changes", {}).get(full_key)
    if existing_meta and "baseline" in existing_meta:
        base_val = str(existing_meta["baseline"])
    elif full_key in baseline_settings:
        base_val = str(baseline_settings[full_key])
    else:
        base_val = current_val

    if args.dry_run:
        res = {"setting": full_key, "current": current_val, "baseline": base_val, "target": target_val, "status": "dry_run"}
        if args.json:
            print(json.dumps(res, indent=2, ensure_ascii=False))
        else:
            print(f"[DRY-RUN] {full_key}: {current_val} -> {target_val} (baseline={base_val})")
        return 0

    rc, out, err = adb.shell(
        f"settings put {shlex.quote(ns)} {shlex.quote(key)} {shlex.quote(target_val)}",
        serial=transport,
        timeout=15,
    )
    _, verify_out, _ = adb.shell(f"settings get {shlex.quote(ns)} {shlex.quote(key)}", serial=transport, timeout=15)
    verified_val = verify_out.strip() or "null"
    combined = f"{out} {err}".strip()
    ok = rc == 0 and verified_val == target_val and "exception" not in combined.lower() and "security" not in combined.lower()

    if ok:
        state["settings_changes"][full_key] = {
            "baseline": base_val,
            "current_applied": target_val,
            "applied_at": now_iso(),
            "session_id": session_dir.name,
            "reason": args.reason or "",
        }
        store.save_state(dev_dir, state)
        regenerate_master_rollback(dev_dir, profile, state)
        if base_val in ("", "null", "None"):
            rb_cmd = f'"$ADB_BIN" "${{ADB_ARGS[@]}}" shell settings delete {shlex.quote(ns)} {shlex.quote(key)}'
        else:
            rb_cmd = f'"$ADB_BIN" "${{ADB_ARGS[@]}}" shell settings put {shlex.quote(ns)} {shlex.quote(key)} {shlex.quote(base_val)}'
        append_session_rollback_cmd(session_dir, profile, rb_cmd)
        log_session_action(session_dir, f"SET-SETTING OK: {full_key} ({current_val} -> {verified_val}, baseline={base_val})")
        reason_note = f" — {args.reason}" if args.reason else ""
        append_text(
            dev_dir / "changelog.md",
            f"- Ajuste sistema `{full_key}`: `{current_val}` -> `{verified_val}` (baseline: `{base_val}`){reason_note}\n",
        )
    else:
        log_session_action(session_dir, f"SET-SETTING FAILED: {full_key} -> {target_val} | verified={verified_val} | {combined}")

    res = {
        "setting": full_key,
        "previous": current_val,
        "baseline": base_val,
        "target": target_val,
        "verified": verified_val,
        "ok": ok,
        "output": combined,
    }
    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0 if ok else 1

    print(f"{'OK' if ok else 'FALLÓ'}: {full_key} ({current_val} -> {verified_val})" + (f" | {combined}" if combined else ""))
    return 0 if ok else 1


def cmd_doze_whitelist(adb: AdbClient, store: DeviceStore, args: argparse.Namespace) -> int:
    transport, _, profile, dev_dir, state = require_synced_device(adb, store, args.serial)
    session_dir = store.get_active_session_dir(dev_dir, state)
    catalog = load_catalog()
    default_launcher = detect_default_launcher(adb, transport)

    if not args.remove and not args.add:
        raise AdbError("Indica `--remove <PKG>` o `--add <PKG>`.")

    pkg = (args.remove or args.add).strip()
    action = "removed" if args.remove else "added"
    op = "-" if args.remove else "+"

    if args.remove:
        blocked, reason = is_protected_package(pkg, catalog, default_launcher)
        if blocked:
            raise AdbError(f"OPERACIÓN ABORTADA POR GUARDRAIL: {pkg} -> {reason}")

    rc, out, err = adb.shell(f"dumpsys deviceidle whitelist {op}{shlex.quote(pkg)}", serial=transport, timeout=15)
    combined = f"{out} {err}".strip()
    ok = rc == 0 and "error" not in combined.lower() and "exception" not in combined.lower()

    if ok:
        state.setdefault("whitelist_changes", {})[pkg] = {
            "action": action,
            "applied_at": now_iso(),
            "session_id": session_dir.name,
            "reason": args.reason or "",
            "status": "active",
        }
        store.save_state(dev_dir, state)
        regenerate_master_rollback(dev_dir, profile, state)
        rev_op = "+" if action == "removed" else "-"
        append_session_rollback_cmd(
            session_dir,
            profile,
            f'"$ADB_BIN" "${{ADB_ARGS[@]}}" shell dumpsys deviceidle whitelist {rev_op}{shlex.quote(pkg)}',
        )
        log_session_action(session_dir, f"DOZE-WHITELIST {action.upper()}: {pkg} | {combined}")
        append_text(
            dev_dir / "changelog.md",
            f"- Doze Whitelist (`{action}`): `{pkg}`" + (f" — {args.reason}" if args.reason else "") + "\n",
        )

    if args.json:
        print(json.dumps({"pkg": pkg, "action": action, "ok": ok, "output": combined}, indent=2, ensure_ascii=False))
        return 0 if ok else 1

    print(f"{'OK' if ok else 'FALLÓ'} Doze Whitelist ({action}): {pkg} ({combined or 'aplicado'})")
    return 0 if ok else 1


def cmd_logcat(adb: AdbClient, store: DeviceStore, args: argparse.Namespace) -> int:
    transport, _, profile, dev_dir, state = require_synced_device(adb, store, args.serial)
    session_dir = store.get_active_session_dir(dev_dir, state)

    level = args.level.upper()
    tag = "all"
    cmd_parts = ["logcat", "-d", "-v", "time"]

    if args.pkg:
        tag = slugify(args.pkg, max_len=32)
        _, pid_out, _ = adb.shell(f"pidof {shlex.quote(args.pkg)} 2>/dev/null", serial=transport, timeout=10)
        pids = pid_out.strip().split()
        if pids:
            cmd_parts.extend([f"--pid={pids[0]}"])
        else:
            # Si no está corriendo, capturamos todo y filtramos por nombre de paquete en Python
            pass

    cmd_parts.append(f"*:{level}")
    _, out, err = adb.run(cmd_parts, serial=transport, timeout=30)
    lines = out.splitlines()

    if args.pkg and not any(p.startswith("--pid=") for p in cmd_parts):
        needle = args.pkg.lower()
        lines = [l for l in lines if needle in l.lower()]

    if args.lines > 0 and len(lines) > args.lines:
        lines = lines[-args.lines :]

    ts = dt.datetime.now().strftime("%H%M%S")
    out_file = session_dir / f"logcat_{tag}_{level}_{ts}.txt"
    write_lines(out_file, lines)
    log_session_action(session_dir, f"LOGCAT capturado ({len(lines)} líneas) -> {out_file.name}")

    if args.json:
        print(
            json.dumps(
                {"file": str(out_file), "lines_captured": len(lines), "stderr": err.strip()},
                indent=2,
                ensure_ascii=False,
            )
        )
        return 0

    print(f"=== Logcat capturado ({len(lines)} líneas) ===")
    print(f"- Dispositivo: {profile['manufacturer']} {profile['model']}")
    print(f"- Archivo:     {out_file}")
    if lines:
        print("\n--- Últimas 25 líneas ---")
        for l in lines[-25:]:
            print(l)
    else:
        print("(Sin líneas coincidentes para ese filtro/nivel)")
    return 0


def cmd_rollback(adb: AdbClient, store: DeviceStore, args: argparse.Namespace) -> int:
    transport, _, profile, dev_dir, state = require_synced_device(adb, store, args.serial)
    session_dir = store.get_active_session_dir(dev_dir, state)
    baseline_settings = load_json(dev_dir / "baseline" / "settings_original.json", {})

    if not any([args.pkg, args.appops, args.animations, args.settings, args.whitelist, args.all]):
        raise AdbError(
            "Especifica qué revertir: `--pkg <PKG>`, `--appops <PKG>`, `--animations`, `--settings`, `--whitelist <PKG>` o `--all`."
        )

    reverted: List[str] = []

    def restore_pkg(pkg: str) -> None:
        meta = state.get("debloated_packages", {}).get(pkg, {})
        method = meta.get("method", "uninstall_user0")
        cmd = (
            f"pm enable --user 0 {shlex.quote(pkg)}"
            if method == "disable_user0"
            else f"cmd package install-existing {shlex.quote(pkg)}"
        )
        if args.dry_run:
            reverted.append(f"[DRY-RUN] Restaurar paquete `{pkg}` ({cmd})")
            return
        _, out, err = adb.shell(cmd, serial=transport, timeout=30)
        combined = f"{out} {err}".strip()
        if pkg in state.get("debloated_packages", {}):
            state["debloated_packages"][pkg]["status"] = "restored"
            state["debloated_packages"][pkg]["restored_at"] = now_iso()
        log_session_action(session_dir, f"ROLLBACK PKG: {pkg} | {combined}")
        reverted.append(f"Paquete restaurado `{pkg}` ({combined or 'OK'})")

    def restore_appops(pkg: str) -> None:
        meta = state.get("restricted_bg_packages", {}).get(pkg, {})
        prev = meta.get("appops_prev", "allow") or "allow"
        if args.dry_run:
            reverted.append(f"[DRY-RUN] Restaurar appops `{pkg}` -> {prev}")
            return
        adb.shell(
            f"cmd appops set {shlex.quote(pkg)} RUN_ANY_IN_BACKGROUND {shlex.quote(prev)}",
            serial=transport,
            timeout=15,
        )
        if meta.get("standby_bucket_applied"):
            adb.shell(f"am set-standby-bucket {shlex.quote(pkg)} active", serial=transport, timeout=15)
        if pkg in state.get("restricted_bg_packages", {}):
            state["restricted_bg_packages"][pkg]["status"] = "restored"
            state["restricted_bg_packages"][pkg]["restored_at"] = now_iso()
        log_session_action(session_dir, f"ROLLBACK APPOPS: {pkg} -> {prev}")
        reverted.append(f"Segundo plano restaurado `{pkg}` -> `{prev}`")

    def restore_settings_keys(keys: List[str], label: str) -> None:
        for full_key in keys:
            ns, key = full_key.split(":", 1)
            base_val = str(
                state.get("settings_changes", {}).get(full_key, {}).get(
                    "baseline", baseline_settings.get(full_key, "null")
                )
            )
            if args.dry_run:
                reverted.append(f"[DRY-RUN] Restaurar {full_key} -> {base_val}")
                continue
            if base_val in ("", "null", "None"):
                adb.shell(f"settings delete {shlex.quote(ns)} {shlex.quote(key)}", serial=transport, timeout=15)
            else:
                adb.shell(
                    f"settings put {shlex.quote(ns)} {shlex.quote(key)} {shlex.quote(base_val)}",
                    serial=transport,
                    timeout=15,
                )
            state.get("settings_changes", {}).pop(full_key, None)
        if not args.dry_run and keys:
            log_session_action(session_dir, f"ROLLBACK {label} -> baseline ({len(keys)} keys)")
            reverted.append(f"{label} restaurados al baseline original ({len(keys)} ajustes).")

    def restore_whitelist(pkg: str) -> None:
        meta = state.get("whitelist_changes", {}).get(pkg, {})
        rev_op = "+" if meta.get("action", "removed") == "removed" else "-"
        if args.dry_run:
            reverted.append(f"[DRY-RUN] Restaurar Doze Whitelist `{pkg}` ({rev_op})")
            return
        adb.shell(f"dumpsys deviceidle whitelist {rev_op}{shlex.quote(pkg)}", serial=transport, timeout=15)
        if pkg in state.get("whitelist_changes", {}):
            state["whitelist_changes"][pkg]["status"] = "restored"
            state["whitelist_changes"][pkg]["restored_at"] = now_iso()
        log_session_action(session_dir, f"ROLLBACK WHITELIST: {rev_op}{pkg}")
        reverted.append(f"Doze Whitelist restaurado `{pkg}` ({rev_op})")

    if args.pkg:
        for p in [x.strip() for x in args.pkg.split(",") if x.strip()]:
            restore_pkg(p)
    if args.appops:
        for p in [x.strip() for x in args.appops.split(",") if x.strip()]:
            restore_appops(p)
    if args.whitelist:
        for p in [x.strip() for x in args.whitelist.split(",") if x.strip()]:
            restore_whitelist(p)
    if args.animations:
        restore_settings_keys(
            [
                "global:window_animation_scale",
                "global:transition_animation_scale",
                "global:animator_duration_scale",
            ],
            "Escalas de animación",
        )
    if args.settings:
        restore_settings_keys(list(state.get("settings_changes", {}).keys()), "Ajustes de sistema")
    if args.all:
        for p, meta in list(state.get("debloated_packages", {}).items()):
            if meta.get("status") == "active":
                restore_pkg(p)
        for p, meta in list(state.get("restricted_bg_packages", {}).items()):
            if meta.get("status") == "active":
                restore_appops(p)
        for p, meta in list(state.get("whitelist_changes", {}).items()):
            if meta.get("status") == "active":
                restore_whitelist(p)
        if state.get("settings_changes"):
            restore_settings_keys(list(state.get("settings_changes", {}).keys()), "Ajustes de sistema")

    if not args.dry_run and reverted:
        store.save_state(dev_dir, state)
        regenerate_master_rollback(dev_dir, profile, state)
        cl = f"### Rollback ejecutado (`{now_iso()}`)\n" + "\n".join(f"- {r}" for r in reverted) + "\n\n"
        append_text(dev_dir / "changelog.md", cl)

    if args.json:
        print(json.dumps({"dry_run": args.dry_run, "reverted": reverted}, indent=2, ensure_ascii=False))
        return 0

    print("=== Resultado Rollback ===")
    if not reverted:
        print("No había cambios activos pendientes de revertir.")
    else:
        for r in reverted:
            print(f"- {r}")
    return 0


def cmd_note(adb: AdbClient, store: DeviceStore, args: argparse.Namespace) -> int:
    registry = store.load_registry()
    if args.device:
        entry = store.find_device_entry(registry, query=args.device)
        if not entry:
            raise AdbError(f"No se encontró el dispositivo '{args.device}' en registry.json.")
        dev_dir = store.device_dir(entry["dir_name"])
    else:
        _, _, _, dev_dir, _ = require_synced_device(adb, store, args.serial)

    append_text(dev_dir / "changelog.md", f"- **Nota (`{now_iso()}`):** {args.text.strip()}\n")
    print(f"Nota guardada en: {dev_dir / 'changelog.md'}")
    return 0


def cmd_history(adb: AdbClient, store: DeviceStore, args: argparse.Namespace) -> int:
    registry = store.load_registry()
    if args.device:
        entry = store.find_device_entry(registry, query=args.device)
        if not entry:
            raise AdbError(f"No se encontró el dispositivo '{args.device}' en registry.json.")
        dev_dir = store.device_dir(entry["dir_name"])
        profile = load_json(dev_dir / "device_profile.json", entry)
        state = store.load_state(dev_dir, profile["device_uid"])
    else:
        _, _, profile, dev_dir, state = require_synced_device(adb, store, args.serial)

    changelog_path = dev_dir / "changelog.md"
    cl_lines = changelog_path.read_text(encoding="utf-8").splitlines() if changelog_path.exists() else []
    tail = cl_lines[-args.lines :] if args.lines > 0 else cl_lines

    if args.json:
        print(
            json.dumps(
                {
                    "device_dir": str(dev_dir),
                    "profile": profile,
                    "state": state,
                    "changelog_tail": tail,
                },
                indent=2,
                ensure_ascii=False,
            )
        )
        return 0

    print(f"=== Historial: {profile.get('manufacturer')} {profile.get('model')} ({dev_dir.name}) ===")
    active_debloat = [p for p, m in state.get("debloated_packages", {}).items() if m.get("status") == "active"]
    reappeared = [p for p, m in state.get("debloated_packages", {}).items() if m.get("status") == "reappeared_ota"]
    active_bg = [p for p, m in state.get("restricted_bg_packages", {}).items() if m.get("status") == "active"]
    print(f"- Debloat activos ({len(active_debloat)}): {', '.join(active_debloat) or 'ninguno'}")
    if reappeared:
        print(f"- ⚠️ Reaparecidos tras OTA ({len(reappeared)}): {', '.join(reappeared)}")
    print(f"- Restringidos en BG ({len(active_bg)}): {', '.join(active_bg) or 'ninguno'}")
    print(f"- Settings modificados: {list(state.get('settings_changes', {}).keys()) or 'ninguno'}")
    print(f"\n--- Últimas líneas de {changelog_path} ---")
    print("\n".join(tail))
    return 0


# ---------------------------------------------------------------------------
# Parser & Entrypoint
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="android_debugger.py",
        description="Universal Android ADB Debugger, Auditor & Debloat Manager con registro persistente por dispositivo.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_deps = sub.add_parser("check-deps", help="Verifica adb, scrcpy, catálogo y almacén persistente.")
    p_deps.add_argument("--json", action="store_true")

    p_list = sub.add_parser("list", help="Lista todos los dispositivos registrados históricamente.")
    p_list.add_argument("--json", action="store_true")

    p_dev = sub.add_parser("devices", help="Detecta dispositivos conectados por ADB y verifica si ya están registrados.")
    p_dev.add_argument("--json", action="store_true")

    p_wifi = sub.add_parser("connect-wifi", help="Empareja/conecta un Android vía ADB inalámbrico (Android 11+).")
    p_wifi.add_argument("--pair", help="IP:PUERTO de vinculación (primera vez)")
    p_wifi.add_argument("--code", help="Código de vinculación de 6 dígitos")
    p_wifi.add_argument("--host", help="IP:PUERTO principal de Depuración inalámbrica")

    p_sync = sub.add_parser("sync", help="Detecta dispositivo nuevo o existente, toma snapshot, calcula diff y abre sesión.")
    p_sync.add_argument("--serial", help="Transport ID de ADB (requerido si hay >1 dispositivo)")
    p_sync.add_argument("--alias", help="Nombre amigable opcional (ej. 'Samsung S24 Personal')")
    p_sync.add_argument("--json", action="store_true")

    p_audit = sub.add_parser("audit", help="Ejecuta auditoría integral solo lectura y guarda current/audit_report.md.")
    p_audit.add_argument("--serial")
    p_audit.add_argument("--json", action="store_true")

    p_scan = sub.add_parser("scan-bloat", help="Cruza el catálogo OEM + heurísticas contra los paquetes realmente instalados.")
    p_scan.add_argument("--serial")
    p_scan.add_argument("--carrier", help="Operadoras extra separadas por coma (ej. claro,kolbi,movistar)")
    p_scan.add_argument("--json", action="store_true")

    p_insp = sub.add_parser("inspect-pkg", help="Inspecciona un paquete específico antes de restringirlo o deshabilitarlo.")
    p_insp.add_argument("--pkg", required=True)
    p_insp.add_argument("--serial")
    p_insp.add_argument("--json", action="store_true")

    p_deb = sub.add_parser("debloat", help="Deshabilita paquetes (--user 0) con validación NEVER_TOUCH y rollback automático.")
    p_deb.add_argument("--pkgs", required=True, help="Lista de paquetes separados por coma")
    p_deb.add_argument("--reason", default="")
    p_deb.add_argument("--dry-run", action="store_true")
    p_deb.add_argument("--serial")
    p_deb.add_argument("--json", action="store_true")

    p_bg = sub.add_parser("restrict-bg", help="Restringe consumo en segundo plano (appops + standby bucket) sin desinstalar.")
    p_bg.add_argument("--pkgs", required=True, help="Lista de paquetes separados por coma")
    p_bg.add_argument("--bucket", choices=["rare", "restricted", "frequent", "working_set"], default="")
    p_bg.add_argument("--reason", default="")
    p_bg.add_argument("--dry-run", action="store_true")
    p_bg.add_argument("--serial")
    p_bg.add_argument("--json", action="store_true")

    p_opt = sub.add_parser("optimize", help="Aplica optimizaciones universales (compilación ART, cachés, animaciones).")
    p_opt.add_argument("--art", action="store_true", help="Ejecuta `cmd package bg-dexopt-job` (3-12 min)")
    p_opt.add_argument("--trim-caches", action="store_true", help="Limpia cachés temporales (`pm trim-caches 999G`)")
    p_opt.add_argument("--anim-preset", choices=["snappy", "balanced", "off", "stock"])
    p_opt.add_argument("--serial")
    p_opt.add_argument("--json", action="store_true")

    p_set = sub.add_parser("set-setting", help="Modifica un ajuste de Android (global/system/secure) con registro y rollback automático.")
    p_set.add_argument("--namespace", choices=["global", "system", "secure"], required=True)
    p_set.add_argument("--key", required=True)
    p_set.add_argument("--value", required=True)
    p_set.add_argument("--reason", default="")
    p_set.add_argument("--dry-run", action="store_true")
    p_set.add_argument("--serial")
    p_set.add_argument("--json", action="store_true")

    p_wl = sub.add_parser("doze-whitelist", help="Quita o agrega una app de la Doze Whitelist con rollback automático.")
    p_wl.add_argument("--remove", help="Paquete a retirar de la Doze Whitelist")
    p_wl.add_argument("--add", help="Paquete a agregar a la Doze Whitelist")
    p_wl.add_argument("--reason", default="")
    p_wl.add_argument("--serial")
    p_wl.add_argument("--json", action="store_true")

    p_log = sub.add_parser("logcat", help="Captura logs filtrados (crashes/errores o por paquete) en la sesión actual.")
    p_log.add_argument("--pkg", default="", help="Filtrar por paquete específico")
    p_log.add_argument("--level", choices=["V", "D", "I", "W", "E", "F"], default="E")
    p_log.add_argument("--lines", type=int, default=200)
    p_log.add_argument("--serial")
    p_log.add_argument("--json", action="store_true")

    p_rb = sub.add_parser("rollback", help="Revierte cambios de forma quirúrgica o total al baseline.")
    p_rb.add_argument("--pkg", help="Paquete(s) a restaurar separados por coma")
    p_rb.add_argument("--appops", help="Paquete(s) para restaurar permisos de segundo plano")
    p_rb.add_argument("--whitelist", help="Paquete(s) para restaurar en Doze Whitelist")
    p_rb.add_argument("--animations", action="store_true", help="Restaura escalas de animación al baseline")
    p_rb.add_argument("--settings", action="store_true", help="Restaura todos los settings modificados al baseline")
    p_rb.add_argument("--all", action="store_true", help="Revierte todos los cambios activos registrados")
    p_rb.add_argument("--dry-run", action="store_true")
    p_rb.add_argument("--serial")
    p_rb.add_argument("--json", action="store_true")

    p_note = sub.add_parser("note", help="Agrega una nota o resultado de seguimiento al changelog.md del dispositivo.")
    p_note.add_argument("--text", required=True)
    p_note.add_argument("--device", help="Slug, alias o serial de un dispositivo registrado (sin necesidad de tenerlo conectado)")
    p_note.add_argument("--serial")

    p_hist = sub.add_parser("history", help="Muestra estado acumulado y últimas entradas del changelog.md.")
    p_hist.add_argument("--device", help="Slug, alias o serial (opcional; si se omite usa el conectado)")
    p_hist.add_argument("--lines", type=int, default=60)
    p_hist.add_argument("--serial")
    p_hist.add_argument("--json", action="store_true")

    return parser


def dispatch(args: argparse.Namespace, adb: Optional[AdbClient] = None, store: Optional[DeviceStore] = None) -> int:
    adb = adb or AdbClient()
    store = store or DeviceStore()

    if args.command == "check-deps":
        return cmd_check_deps(adb, store, args)
    if args.command == "list":
        return cmd_list(store, args)
    if args.command == "devices":
        return cmd_devices(adb, store, args)
    if args.command == "connect-wifi":
        return cmd_connect_wifi(adb, args)
    if args.command == "sync":
        return cmd_sync(adb, store, args)
    if args.command == "audit":
        return cmd_audit(adb, store, args)
    if args.command == "scan-bloat":
        return cmd_scan_bloat(adb, store, args)
    if args.command == "inspect-pkg":
        return cmd_inspect_pkg(adb, args)
    if args.command == "debloat":
        return cmd_debloat(adb, store, args)
    if args.command == "restrict-bg":
        return cmd_restrict_bg(adb, store, args)
    if args.command == "optimize":
        return cmd_optimize(adb, store, args)
    if args.command == "set-setting":
        return cmd_set_setting(adb, store, args)
    if args.command == "doze-whitelist":
        return cmd_doze_whitelist(adb, store, args)
    if args.command == "logcat":
        return cmd_logcat(adb, store, args)
    if args.command == "rollback":
        return cmd_rollback(adb, store, args)
    if args.command == "note":
        return cmd_note(adb, store, args)
    if args.command == "history":
        return cmd_history(adb, store, args)
    raise AdbError(f"Comando no soportado: {args.command}")


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return dispatch(args)
    except AdbError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    except Exception as exc:
        print(f"ERROR INESPERADO: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
