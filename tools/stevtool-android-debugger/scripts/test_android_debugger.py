#!/usr/bin/env python3
"""Pruebas unitarias para stevtool-android-debugger (android_debugger.py)."""

from __future__ import annotations

import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from typing import Dict, List, Optional, Tuple

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

import android_debugger as ad  # noqa: E402


class FakeAdbClient(ad.AdbClient):
    """Simulador determinista de ADB para probar flujos completos sin teléfono físico."""

    def __init__(self) -> None:
        super().__init__(adb_bin="/usr/bin/fake-adb")
        self.devices: List[Dict[str, str]] = [
            {"transport": "R5CX123456", "state": "device", "model": "SM_S928B"}
        ]
        self.props: Dict[str, str] = {
            "ro.serialno": "R5CX123456",
            "ro.boot.serialno": "R5CX123456",
            "ro.product.manufacturer": "samsung",
            "ro.product.brand": "samsung",
            "ro.product.model": "SM-S928B",
            "ro.product.device": "e3q",
            "ro.product.marketname": "Galaxy S24 Ultra",
            "ro.build.version.release": "15",
            "ro.build.version.sdk": "35",
            "ro.build.version.security_patch": "2026-10-01",
            "ro.build.display.id": "AP3A.240905.015.S928BXXU1",
            "ro.build.fingerprint": "samsung/e3qxxx/e3q:15/AP3A/1:user/release-keys",
            "ro.product.cpu.abi": "arm64-v8a",
        }
        self.android_id = "a1b2c3d4e5f60708"
        self.default_launcher = "com.sec.android.app.launcher"
        self.system_pkgs = {
            "com.android.systemui",
            "com.sec.android.app.launcher",
            "com.samsung.android.rubin.app",
            "com.aura.oobe.samsung",
            "com.facebook.system",
            "com.samsung.android.app.spage",
            "com.claro.superapp",
        }
        self.third_party_pkgs = {"com.whatsapp", "com.heavy.social"}
        self.disabled_pkgs = set()
        self.settings: Dict[str, str] = {
            "global:window_animation_scale": "null",
            "global:transition_animation_scale": "null",
            "global:animator_duration_scale": "null",
            "global:private_dns_mode": "opportunistic",
            "global:private_dns_specifier": "null",
            "global:stay_on_while_plugged_in": "0",
        }
        self.appops: Dict[str, str] = {"com.heavy.social": "allow"}
        self.shell_log: List[str] = []

    def list_devices(self) -> List[Dict[str, str]]:
        return list(self.devices)

    def run(
        self,
        args: List[str],
        serial: Optional[str] = None,
        timeout: int = 60,
    ) -> Tuple[int, str, str]:
        if args == ["version"]:
            return 0, "Android Debug Bridge version 1.0.41\nVersion 37.0.1", ""
        if args and args[0] == "logcat":
            return 0, "12-09 17:00:00.000 E/TestApp(1234): Sample crash\n", ""
        if args and args[0] == "shell":
            return self.shell(args[1], serial=serial, timeout=timeout)
        return 0, "OK", ""

    def shell(
        self,
        command: str,
        serial: Optional[str] = None,
        timeout: int = 60,
    ) -> Tuple[int, str, str]:
        self.shell_log.append(command)

        if command.startswith("getprop "):
            prop = command.split("getprop ", 1)[1].strip().strip("'\"")
            return 0, self.props.get(prop, ""), ""

        if command == "settings get secure android_id":
            return 0, self.android_id, ""

        if command == "settings get secure enabled_accessibility_services":
            return 0, "null", ""

        if command.startswith("settings get "):
            _, _, ns, key = command.split()
            return 0, self.settings.get(f"{ns}:{key}", "null"), ""

        if command.startswith("settings put "):
            parts = command.split()
            ns, key, val = parts[2], parts[3], parts[4].strip("'\"")
            self.settings[f"{ns}:{key}"] = val
            return 0, "", ""

        if command.startswith("settings delete "):
            parts = command.split()
            ns, key = parts[2], parts[3]
            self.settings[f"{ns}:{key}"] = "null"
            return 0, "Deleted 1 rows", ""

        if command == "cmd shortcut get-default-launcher":
            return 0, f"Launcher: ComponentInfo{{{self.default_launcher}/.Launcher}}", ""

        if command.startswith("pm list packages"):
            tokens = command.split()
            if "-s" in tokens:
                pkgs = sorted(self.system_pkgs)
            elif "-3" in tokens:
                pkgs = sorted(self.third_party_pkgs)
            elif "-d" in tokens:
                pkgs = sorted(self.disabled_pkgs)
            elif "-e" in tokens:
                pkgs = sorted((self.system_pkgs | self.third_party_pkgs) - self.disabled_pkgs)
            else:
                pkgs = sorted(self.system_pkgs | self.third_party_pkgs)
            return 0, "\n".join(f"package:{p}" for p in pkgs), ""

        if command.startswith("pm disable-user --user 0 "):
            pkg = command.split("pm disable-user --user 0 ", 1)[1].strip().strip("'\"")
            self.disabled_pkgs.add(pkg)
            return 0, f"Package {pkg} new state: disabled-user", ""

        if command.startswith("pm uninstall --user 0 "):
            pkg = command.split("pm uninstall --user 0 ", 1)[1].strip().strip("'\"")
            if pkg in self.system_pkgs:
                self.system_pkgs.remove(pkg)
                return 0, "Success", ""
            if pkg in self.third_party_pkgs:
                self.third_party_pkgs.remove(pkg)
                return 0, "Success", ""
            # Simula el bug real de ADB: exit code 0 pero Failure en stdout
            return 0, "Failure [not installed for 0]", ""

        if command.startswith("cmd package install-existing "):
            pkg = command.split("cmd package install-existing ", 1)[1].strip().strip("'\"")
            self.system_pkgs.add(pkg)
            return 0, f"Package {pkg} installed for user: 0", ""

        if command.startswith("cmd appops get "):
            pkg = command.split()[3].strip("'\"")
            mode = self.appops.get(pkg, "allow")
            return 0, f"Uid mode: RUN_ANY_IN_BACKGROUND: {mode}", ""

        if command.startswith("cmd appops set "):
            parts = command.split()
            pkg = parts[3].strip("'\"")
            mode = parts[5].strip("'\"")
            self.appops[pkg] = mode
            return 0, "", ""

        if command.startswith("am set-standby-bucket "):
            return 0, "", ""

        if command == "pm trim-caches 999G":
            return 0, "", ""

        if command == "cmd package bg-dexopt-job":
            return 0, "Success", ""

        if command == "pm compile -m speed-profile -a":
            return 0, "Success", ""

        if command.startswith("dumpsys deviceidle whitelist "):
            return 0, "Added/Removed", ""

        if command == "uptime":
            return 0, " 17:30:00 up 2 days,  4:12,  0 users,  load average: 1.12, 1.05, 0.98", ""

        if command.startswith("df -h"):
            return 0, "Filesystem      Size  Used Avail Use% Mounted on\n/dev/block/dm-5 220G   98G  122G  45% /data", ""

        if command.startswith("head -n 8 /proc/meminfo"):
            return 0, "MemTotal:       11744051 kB\nMemFree:          812000 kB\nMemAvailable:    5242880 kB", ""

        if command == "dumpsys battery":
            return 0, "Current Battery Service state:\n  level: 82\n  scale: 100\n  health: 2\n  temperature: 315", ""

        return 0, "", ""


class AndroidDebuggerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.store = ad.DeviceStore(Path(self.tmp.name))
        self.adb = FakeAdbClient()
        self.parser = ad.build_parser()

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def run_cli(self, argv: List[str]) -> Tuple[int, str]:
        args = self.parser.parse_args(argv)
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = ad.dispatch(args, adb=self.adb, store=self.store)
        return rc, buf.getvalue()

    def test_catalog_has_no_conflicts_with_never_touch(self) -> None:
        catalog = ad.load_catalog()
        all_candidates = []
        all_candidates.extend(catalog["universal"]["telemetry"])
        all_candidates.extend(catalog["universal"]["optional_bloat"])
        for oem_data in catalog["oems"].values():
            all_candidates.extend(oem_data.get("telemetry", []))
            all_candidates.extend(oem_data.get("optional_bloat", []))

        for item in all_candidates:
            blocked, reason = ad.is_protected_package(item["pkg"], catalog)
            self.assertFalse(
                blocked,
                f"El paquete del catálogo '{item['pkg']}' fue bloqueado por never_touch: {reason}",
            )

    def test_never_touch_and_dynamic_launcher_guardrails(self) -> None:
        catalog = ad.load_catalog()
        for critical in [
            "com.android.systemui",
            "com.miui.securitycenter",
            "com.samsung.android.knox.containercore",
            "com.motorola.actions",
            "com.android.providers.contacts",
            "com.samsung.android.spen.service",
        ]:
            blocked, _ = ad.is_protected_package(critical, catalog)
            self.assertTrue(blocked, f"Debería bloquear {critical}")

        # Launcher personalizado activo detectado dinámicamente
        blocked, reason = ad.is_protected_package(
            "com.teslacoilsw.launcher",
            catalog,
            default_launcher="com.teslacoilsw.launcher",
        )
        self.assertTrue(blocked)
        self.assertIn("launcher activo", reason.lower())

    def test_full_lifecycle_usb_debloat_wifi_reconnect_ota_and_rollback(self) -> None:
        # 1. Primera conexión por USB -> inicializa baseline y registry
        rc, out = self.run_cli(["sync", "--alias", "S24 Ultra Personal", "--json"])
        self.assertEqual(rc, 0)
        sync1 = json.loads(out)
        self.assertEqual(sync1["status"], "new_device_initialized")
        dev_dir = Path(sync1["device_dir"])
        self.assertTrue((dev_dir / "baseline" / "packages_all.txt").exists())
        self.assertTrue((dev_dir / "changelog.md").exists())
        self.assertTrue((dev_dir / "rollback_all.sh").exists())

        # 2. Scan bloat -> encuentra Samsung + Universal + Operadora Claro
        rc, out = self.run_cli(["scan-bloat", "--carrier", "claro", "--json"])
        self.assertEqual(rc, 0)
        scan = json.loads(out)
        telemetry_pkgs = {x["pkg"] for x in scan["telemetry_present"]}
        self.assertIn("com.samsung.android.rubin.app", telemetry_pkgs)
        self.assertIn("com.aura.oobe.samsung", telemetry_pkgs)
        heur_pkgs = {x["pkg"] for x in scan["heuristic_candidates"]}
        self.assertIn("com.claro.superapp", heur_pkgs)

        # 3. Intentar deshabilitar paquete crítico -> debe fallar sin ejecutar nada
        with self.assertRaises(ad.AdbError):
            self.run_cli(["debloat", "--pkgs", "com.android.systemui"])

        # 4. Debloat real: uno existe (Success) y uno no existe (exit 0 + Failure)
        rc, out = self.run_cli(
            [
                "debloat",
                "--pkgs",
                "com.aura.oobe.samsung,com.no.existe.pkg",
                "--reason",
                "Quitar AppCloud",
                "--json",
            ]
        )
        self.assertEqual(rc, 0)
        deb = json.loads(out)
        statuses = {r["pkg"]: r["status"] for r in deb["results"]}
        self.assertEqual(statuses["com.aura.oobe.samsung"], "success")
        self.assertEqual(statuses["com.no.existe.pkg"], "skipped_not_installed")

        # Verifica que el paquete inexistente NO contaminó state.json ni rollback_all.sh
        state = json.loads((dev_dir / "state.json").read_text(encoding="utf-8"))
        self.assertIn("com.aura.oobe.samsung", state["debloated_packages"])
        self.assertNotIn("com.no.existe.pkg", state["debloated_packages"])
        rb_content = (dev_dir / "rollback_all.sh").read_text(encoding="utf-8")
        self.assertIn("install-existing com.aura.oobe.samsung", rb_content)
        self.assertNotIn("com.no.existe.pkg", rb_content)
        self.assertIn("EXPECTED_SERIAL=R5CX123456", rb_content)

        # 5. Restricción de segundo plano + animaciones (baseline era 'null') + set-setting + doze-whitelist
        rc, _ = self.run_cli(["restrict-bg", "--pkgs", "com.heavy.social", "--bucket", "rare"])
        self.assertEqual(rc, 0)
        rc, _ = self.run_cli(["optimize", "--anim-preset", "snappy", "--trim-caches"])
        self.assertEqual(rc, 0)
        self.adb.settings["system:screen_off_timeout"] = "600000"
        rc, _ = self.run_cli([
            "set-setting", "--namespace", "system", "--key", "screen_off_timeout",
            "--value", "120000", "--reason", "Bajar timeout de 10m a 2m"
        ])
        self.assertEqual(rc, 0)
        rc, _ = self.run_cli(["doze-whitelist", "--remove", "com.samsung.android.mdx", "--reason", "Sin Windows"])
        self.assertEqual(rc, 0)
        rb_content = (dev_dir / "rollback_all.sh").read_text(encoding="utf-8")
        self.assertIn("settings delete global window_animation_scale", rb_content)
        self.assertIn("settings put system screen_off_timeout 600000", rb_content)
        self.assertIn("dumpsys deviceidle whitelist +com.samsung.android.mdx", rb_content)
        self.assertIn("RUN_ANY_IN_BACKGROUND allow", rb_content)

        # Validar sintaxis bash real de rollback_all.sh
        syntax_check = subprocess.run(
            ["bash", "-n", str(dev_dir / "rollback_all.sh")],
            capture_output=True,
            text=True,
        )
        self.assertEqual(syntax_check.returncode, 0, f"Error sintaxis bash: {syntax_check.stderr}")

        # 6. Auditoría solo lectura, logcat, nota e historial
        rc, out = self.run_cli(["audit", "--json"])
        self.assertEqual(rc, 0)
        audit_data = json.loads(out)
        self.assertTrue(Path(audit_data["report_path"]).exists())
        self.assertEqual(audit_data["battery_level"], 82)
        self.assertEqual(audit_data["battery_temp_c"], "31.5°C")

        rc, out = self.run_cli(["logcat", "--level", "E", "--lines", "50", "--json"])
        self.assertEqual(rc, 0)
        log_data = json.loads(out)
        self.assertTrue(Path(log_data["file"]).exists())
        self.assertEqual(log_data["lines_captured"], 1)

        rc, _ = self.run_cli(["note", "--text", "Prueba de seguimiento 48h OK"])
        self.assertEqual(rc, 0)
        rc, hist_out = self.run_cli(["history", "--device", "S24 Ultra Personal"])
        self.assertEqual(rc, 0)
        self.assertIn("Prueba de seguimiento 48h OK", hist_out)

        # 7. RECONEXIÓN FUTURA POR WI-FI + ACTUALIZACIÓN OTA QUE REINSTALA BLOATWARE
        self.adb.devices = [
            {"transport": "192.168.1.45:41235", "state": "device", "model": "SM_S928B"}
        ]
        self.adb.props["ro.build.display.id"] = "AP3A.241105.020.S928BXXU2"
        self.adb.props["ro.build.version.security_patch"] = "2026-12-01"
        self.adb.system_pkgs.add("com.aura.oobe.samsung")  # OTA lo reinstaló!
        self.adb.third_party_pkgs.add("com.new.app.installed")

        rc, out = self.run_cli(["sync", "--json"])
        self.assertEqual(rc, 0)
        sync2 = json.loads(out)
        self.assertEqual(sync2["status"], "existing_device_synced")
        # Debe encontrar EXACTAMENTE la misma carpeta pese a cambiar de USB a Wi-Fi
        self.assertEqual(Path(sync2["device_dir"]), dev_dir)
        self.assertEqual(sync2["profile"]["session_count"], 2)
        self.assertTrue(sync2["diff"]["os_changed"])
        self.assertIn("com.aura.oobe.samsung", sync2["diff"]["reappeared_debloated"])
        self.assertIn("com.new.app.installed", sync2["diff"]["packages_added"])

        # Baseline inmutable no debe incluir la app nueva
        baseline_pkgs = (dev_dir / "baseline" / "packages_all.txt").read_text(encoding="utf-8")
        self.assertNotIn("com.new.app.installed", baseline_pkgs)

        # Changelog acumulativo conserva ambas sesiones
        changelog = (dev_dir / "changelog.md").read_text(encoding="utf-8")
        self.assertIn("Inicialización / Baseline", changelog)
        self.assertIn("Reconexión #2", changelog)
        self.assertIn("Bloatware reaparecido tras OTA", changelog)

        # 8. Rollback completo vuelve settings (animaciones + screen_off_timeout) y restaura appops
        rc, _ = self.run_cli(["rollback", "--all"])
        self.assertEqual(rc, 0)
        self.assertEqual(self.adb.settings["global:window_animation_scale"], "null")
        self.assertEqual(self.adb.settings["system:screen_off_timeout"], "600000")
        self.assertEqual(self.adb.appops["com.heavy.social"], "allow")

    def test_multi_device_requires_explicit_serial(self) -> None:
        self.adb.devices = [
            {"transport": "R5CX123456", "state": "device", "model": "SM_S928B"},
            {"transport": "emulator-5554", "state": "device", "model": "sdk_gphone64"},
        ]
        with self.assertRaises(ad.AdbError) as ctx:
            self.adb.resolve_serial()
        self.assertIn("--serial", str(ctx.exception))

    def test_android17_disable_fallback_and_short_carrier_heuristic(self) -> None:
        # 1. Sync inicial con app de sistema protegida contra uninstall --user 0
        self.adb.system_pkgs.add("com.android.mms.service")
        self.adb.system_pkgs.add("cr.go.ice.mav.activity")
        rc, out = self.run_cli(["sync", "--json"])
        self.assertEqual(rc, 0)
        dev_dir = Path(json.loads(out)["device_dir"])

        # 2. Heurística con --carrier ice NO debe dar falso positivo en com.android.mms.service
        rc, out = self.run_cli(["scan-bloat", "--carrier", "ice", "--json"])
        self.assertEqual(rc, 0)
        heur = {x["pkg"] for x in json.loads(out)["heuristic_candidates"]}
        self.assertIn("cr.go.ice.mav.activity", heur)
        self.assertNotIn("com.android.mms.service", heur)

        # 3. Simular bloqueo de Android 17 en pm uninstall --user 0 y verificar fallback a disable-user
        orig_shell = self.adb.shell

        def android17_shell(command: str, serial: Optional[str] = None, timeout: int = 60):
            if command.startswith("pm uninstall --user 0 com.facebook.system"):
                return 0, "Failure [only root can delete system app for a particular user]", ""
            if command == "cmd package bg-dexopt-job":
                return 0, "Job running...\nJob cancelled. See logs for details", ""
            return orig_shell(command, serial=serial, timeout=timeout)

        self.adb.shell = android17_shell  # type: ignore[method-assign]
        rc, out = self.run_cli(["debloat", "--pkgs", "com.facebook.system", "--json"])
        self.assertEqual(rc, 0)
        res = json.loads(out)["results"][0]
        self.assertEqual(res["status"], "success")
        self.assertEqual(res["method"], "disable_user0")
        rb = (dev_dir / "rollback_all.sh").read_text(encoding="utf-8")
        self.assertIn("pm enable --user 0 com.facebook.system", rb)

        # 4. Verificar fallback ART a pm compile -m speed-profile -a
        rc, out = self.run_cli(["optimize", "--art", "--json"])
        self.assertEqual(rc, 0)
        art_res = json.loads(out)["results"]["art_bg_dexopt"]
        self.assertTrue(art_res["ok"])
        self.assertEqual(art_res["method"], "pm_compile_speed_profile")


if __name__ == "__main__":
    unittest.main(verbosity=2)
