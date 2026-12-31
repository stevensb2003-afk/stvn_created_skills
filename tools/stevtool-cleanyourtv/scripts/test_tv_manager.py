#!/usr/bin/env python3
"""Unit tests for tv_manager.py v3.0.0 (stdlib unittest only, no live TV required)."""

from __future__ import annotations

import io
import json
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tv_manager  # noqa: E402


SAMPLE_CONFIG_XML = """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="live_tv_package" translatable="false">com.sony.dtv.tvx</string>
    <string name="greeting_name" translatable="false"></string>
    <integer name="columns">4</integer>
    <integer name="rows_below_dock">0</integer>
    <bool name="show_input_tiles">true</bool>
    <bool name="reduced_motion">false</bool>
    <bool name="show_stats">false</bool>
    <bool name="cinematic_home">false</bool>
    <string name="calendar_url" translatable="false"></string>
    <string name="default_ui_edition" translatable="false">classic</string>
</resources>
"""

OLD_CONFIG_XML = """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string-array name="dock_apps">
        <item>com.custom.tv.app</item>
    </string-array>
    <string name="live_tv_package" translatable="false">com.mediatek.wwtv.tvcenter</string>
    <integer name="columns">5</integer>
    <bool name="cinematic_home">false</bool>
</resources>
"""

SAMPLE_BUILD_GRADLE = """android {
    defaultConfig {
        versionCode 11
        versionName '3.0'
    }
}
"""

SAMPLE_EDITIONS_JSON = {
    "schema_version": 2,
    "architecture": "unified-2in1-single-apk",
    "apk_relative_path": "launcher/app/build/outputs/apk/release/app-release.apk",
    "core": {"version": "3.0.0", "version_code": 11, "updated_at": "2026-12-30"},
    "editions": {
        "classic": {"label": "Clásica", "ui_version": "3.0.0", "description": "Classic mode"},
        "minimal": {"label": "Minimal", "ui_version": "2.2.0", "description": "Minimal mode"},
    },
}


def _make_fake_base(root: Path, init_git: bool = False) -> Path:
    """Create a realistic minimal CleanYourTV v2.7.0 base directory for testing."""
    base = root / "cleanyourtv"
    (base / "launcher/app/src/main/res/values").mkdir(parents=True)
    (base / "launcher/app/src/main/res/values-es").mkdir(parents=True)
    (base / "launcher/app/src/main/res/drawable-nodpi").mkdir(parents=True)
    (base / "launcher/app/src/main/res/drawable").mkdir(parents=True)
    (base / "launcher/app/src/main/res/layout").mkdir(parents=True)
    (base / "launcher/app/src/main/res/layout-iw").mkdir(parents=True)
    (base / "launcher/app/src/main/res/raw").mkdir(parents=True)
    (base / "launcher/app/src/main/java/com/gathin/tvhome").mkdir(parents=True)
    (base / "launcher/app/src/test/java/com/gathin/tvhome").mkdir(parents=True)
    (base / "themes/default").mkdir(parents=True)
    (base / "tools/venv/bin").mkdir(parents=True)
    (base / "tools/google-calendar-apps-script").mkdir(parents=True)
    (base / ".toolchain/jdk-17").mkdir(parents=True)
    (base / ".toolchain/android-sdk").mkdir(parents=True)

    (base / "launcher/build-and-install.sh").write_text("#!/usr/bin/env bash\necho ok\n", encoding="utf-8")
    (base / "launcher/build-and-install.sh").chmod(0o755)
    (base / "launcher/app/build.gradle").write_text(SAMPLE_BUILD_GRADLE, encoding="utf-8")
    (base / "launcher/app/src/main/AndroidManifest.xml").write_text("<manifest/>\n", encoding="utf-8")
    (base / "launcher/app/src/main/res/values/config.xml").write_text(SAMPLE_CONFIG_XML, encoding="utf-8")
    (base / "launcher/app/src/main/res/values/strings.xml").write_text("<resources><string name='a'>1</string></resources>\n", encoding="utf-8")
    (base / "launcher/app/src/main/res/values-es/strings.xml").write_text("<resources><string name='a'>1</string></resources>\n", encoding="utf-8")
    (base / "launcher/app/src/main/res/values/ids.xml").write_text("<resources/>\n", encoding="utf-8")
    (base / "launcher/app/src/main/res/values/styles.xml").write_text("<resources/>\n", encoding="utf-8")
    (base / "launcher/app/src/main/res/raw/keep.xml").write_text("<resources/>\n", encoding="utf-8")
    (base / "launcher/app/src/main/java/com/gathin/tvhome/UiEdition.java").write_text("class UiEdition {}\n", encoding="utf-8")
    (base / "launcher/app/src/main/res/drawable-nodpi/preset_ocean_dusk.webp").write_bytes(b"RIFF\x00\x00\x00\x00WEBP")
    (base / "tools/tv.py").write_text("print('tv')\n", encoding="utf-8")
    (base / "tools/venv/bin/python").write_text("#!/bin/sh\n", encoding="utf-8")
    (base / "tools/google-calendar-apps-script/Code.gs").write_text("function doGet() {}\n", encoding="utf-8")
    (base / "EDITIONS.json").write_text(json.dumps(SAMPLE_EDITIONS_JSON, indent=2), encoding="utf-8")
    (base / "CHANGELOG.md").write_text("# Changelog\n", encoding="utf-8")

    if init_git:
        subprocess.run(["git", "init", "-q", str(base)], check=True)
        subprocess.run(["git", "-C", str(base), "config", "user.email", "test@example.com"], check=True)
        subprocess.run(["git", "-C", str(base), "config", "user.name", "Test"], check=True)
        subprocess.run(["git", "-C", str(base), "add", "launcher/app/build.gradle", "launcher/app/src/main/res/values/config.xml"], check=True)
        subprocess.run(["git", "-C", str(base), "commit", "-q", "-m", "base"], check=True)
        # Mutate tracked file + add private backup to verify exclusion
        (base / "launcher/app/build.gradle").write_text(SAMPLE_BUILD_GRADLE + "// personal\n", encoding="utf-8")
        (base / "backup-private").mkdir()
        (base / "backup-private/getprop.txt").write_text("ro.serialno=SECRET\n", encoding="utf-8")
        (base / "screenshots").mkdir()
        (base / "screenshots/private.png").write_bytes(b"\x89PNG")

    return base


class TvManagerTests(unittest.TestCase):
    def _run_cli(self, argv: list[str]) -> tuple[int, str]:
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = tv_manager.main(argv)
        return code, buf.getvalue()

    def test_create_configure_list_find_update(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            base = _make_fake_base(root)
            tvs_dir = root / "cleanyourtv-tvs"

            code, out = self._run_cli([
                "create",
                "--name", "Sala Minimal 4K",
                "--edition", "minimal",
                "--ip", "192.168.1.50",
                "--brand", "Xiaomi",
                "--model", "MiTV-MOOR4",
                "--serial", "ABC123456",
                "--live-tv-pkg", "com.mitv.livetv",
                "--columns", "5",
                "--greeting", "Steven & Co",
                "--calendar-url", "https://script.google.com/macros/s/test/exec?a=1&b=2",
                "--reduced-motion",
                "--base", str(base),
                "--tvs-dir", str(tvs_dir),
            ])
            self.assertEqual(code, 0)
            created = json.loads(out)
            self.assertEqual(created["slug"], "sala-minimal-4k")
            self.assertEqual(created["ui_edition"], "minimal")
            self.assertEqual(created["core_version"], "3.0.0")

            cfg_xml = tvs_dir / "sala-minimal-4k/installed/launcher/app/src/main/res/values/config.xml"
            self.assertEqual(tv_manager.detect_config_value(cfg_xml, "string", "default_ui_edition"), "minimal")
            self.assertEqual(tv_manager.detect_config_value(cfg_xml, "string", "live_tv_package"), "com.mitv.livetv")
            self.assertEqual(tv_manager.detect_config_value(cfg_xml, "integer", "columns"), "5")
            self.assertEqual(tv_manager.detect_config_value(cfg_xml, "bool", "reduced_motion"), "true")
            # XML ampersands escaped safely
            self.assertIn("&amp;", cfg_xml.read_text(encoding="utf-8"))

            # Verify configure mutates TV config without touching base
            code, out = self._run_cli([
                "configure",
                "--slug", "sala-minimal-4k",
                "--edition", "classic",
                "--columns", "6",
                "--show-stats", "true",
                "--tvs-dir", str(tvs_dir),
            ])
            self.assertEqual(code, 0)
            cfg_res = json.loads(out)
            self.assertIn("default_ui_edition", cfg_res["changed_keys"])
            self.assertIn("columns", cfg_res["changed_keys"])
            self.assertEqual(tv_manager.detect_config_value(cfg_xml, "string", "default_ui_edition"), "classic")
            # Base stays intact
            base_cfg = base / "launcher/app/src/main/res/values/config.xml"
            self.assertEqual(tv_manager.detect_config_value(base_cfg, "integer", "columns"), "4")

            # Verify list & find
            code, out = self._run_cli(["list", "--tvs-dir", str(tvs_dir), "--json"])
            self.assertEqual(code, 0)
            listed = json.loads(out)
            self.assertEqual(len(listed), 1)
            self.assertEqual(listed[0]["ui_edition"], "classic")

            code, out = self._run_cli(["find", "--serial", "abc123456", "--tvs-dir", str(tvs_dir)])
            self.assertEqual(code, 0)
            self.assertEqual(json.loads(out)[0]["slug"], "sala-minimal-4k")

    def test_sync_tv_preserves_custom_config_and_injects_v270_keys(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            base = _make_fake_base(root)
            tvs_dir = root / "cleanyourtv-tvs"
            tv_dir = tvs_dir / "old-jvc"
            cfg_dir = tv_dir / "installed/launcher/app/src/main/res/values"
            cfg_dir.mkdir(parents=True)
            (tv_dir / "backup").mkdir(parents=True)
            (tv_dir / "installed/debloat.txt").write_text("com.bloat.one\n", encoding="utf-8")
            (cfg_dir / "config.xml").write_text(OLD_CONFIG_XML, encoding="utf-8")
            tv_manager.save_json(tv_dir / "tv-profile.json", {
                "name": "Old JVC",
                "slug": "old-jvc",
                "ip": "192.168.100.156",
                "brand": "JVC",
                "model": "2K",
                "serial": "SER1",
                "created_at": "2026-11-15T00:00:00Z",
                "updated_at": "2026-11-15T00:00:00Z",
                "notes": "",
            })

            code, out = self._run_cli([
                "sync-tv",
                "--slug", "old-jvc",
                "--edition", "minimal",
                "--base", str(base),
                "--tvs-dir", str(tvs_dir),
                "--json",
            ])
            self.assertEqual(code, 0)
            res = json.loads(out)
            self.assertTrue(res["ok"])
            self.assertIn("default_ui_edition", res["config_keys_injected"])
            self.assertIn("calendar_url", res["config_keys_injected"])

            # Custom TV values must remain preserved!
            new_cfg = (cfg_dir / "config.xml").read_text(encoding="utf-8")
            self.assertIn("com.custom.tv.app", new_cfg)
            self.assertIn("com.mediatek.wwtv.tvcenter", new_cfg)
            self.assertEqual(tv_manager.detect_config_value(cfg_dir / "config.xml", "integer", "columns"), "5")
            self.assertEqual(tv_manager.detect_config_value(cfg_dir / "config.xml", "string", "default_ui_edition"), "minimal")
            # New v2.7.0 Java & WebP files must be synced
            self.assertTrue((tv_dir / "installed/launcher/app/src/main/java/com/gathin/tvhome/UiEdition.java").is_file())
            self.assertTrue((tv_dir / "installed/launcher/app/src/main/res/drawable-nodpi/preset_ocean_dusk.webp").is_file())
            self.assertEqual((tv_dir / "installed/debloat.txt").read_text(encoding="utf-8"), "com.bloat.one\n")
            self.assertTrue(Path(res["snapshot_backup"]).is_dir())

    def test_export_local_and_apply_edition_roundtrip(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            base = _make_fake_base(root, init_git=True)
            res_dir = root / "resources"

            code, out = self._run_cli([
                "export-local",
                "--base", str(base),
                "--resources", str(res_dir),
                "--json",
            ])
            self.assertEqual(code, 0)
            exp = json.loads(out)
            self.assertEqual(exp["core_version"], "3.0.0")
            self.assertTrue((res_dir / "manifest.json").is_file())
            self.assertTrue((res_dir / "cleanyourtv-personal.patch").is_file())
            # Private backups & screenshots must NEVER be exported
            self.assertFalse((res_dir / "personal-overrides/backup-private").exists())
            self.assertFalse((res_dir / "personal-overrides/screenshots").exists())
            # Curated new files must be exported
            self.assertTrue((res_dir / "personal-overrides/launcher/app/src/main/java/com/gathin/tvhome/UiEdition.java").is_file())
            self.assertTrue((res_dir / "personal-overrides/tools/google-calendar-apps-script/Code.gs").is_file())

            # Apply onto a fresh target folder and verify SHA-256 roundtrip
            target = root / "fresh-target"
            target.mkdir()
            code, out = self._run_cli([
                "apply-edition",
                "--target", str(target),
                "--resources", str(res_dir),
                "--json",
            ])
            self.assertEqual(code, 0)
            applied = json.loads(out)
            self.assertGreater(applied["counts"]["added"], 0)
            self.assertEqual(applied["counts"]["updated"], 0)

            # Re-verify -> 100% unchanged
            code, out = self._run_cli([
                "apply-edition",
                "--target", str(target),
                "--resources", str(res_dir),
                "--verify-only",
                "--json",
            ])
            self.assertEqual(code, 0)
            ver = json.loads(out)
            self.assertEqual(ver["counts"]["added"], 0)
            self.assertEqual(ver["counts"]["updated"], 0)
            self.assertEqual(ver["counts"]["unchanged"], ver["counts"]["total"])

    def test_privacy_scanner_catches_personal_paths_and_secrets(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "leak.sh"
            synthetic_leak = "/" + "Users" + "/testperson/secret"
            p.write_text(f"echo {synthetic_leak}\n", encoding="utf-8")
            issues = tv_manager.scan_file_privacy(p, "leak.sh")
            self.assertTrue(any("Hardcoded personal path" in i for i in issues))

            p2 = Path(td) / "clean.sh"
            p2.write_text("echo $HOME/Documents/Development/Plugins/cleanyourtv\n", encoding="utf-8")
            self.assertEqual(tv_manager.scan_file_privacy(p2, "clean.sh"), [])


if __name__ == "__main__":
    unittest.main()
