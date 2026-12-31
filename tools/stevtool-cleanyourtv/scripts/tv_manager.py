#!/usr/bin/env python3
"""Manage isolated per-TV CleanYourTV v3.0.0 (2-in-1 Classic + Minimal) profiles and editions.

Architecture (3 tiers):
  1. UPSTREAM_DIR: clean clone of https://github.com/Gathin23/cleanyourtv
  2. BASE_DIR:     personal 2-in-1 unified template (Classic 3.0.0 + Minimal 2.2.0 single APK, ~768 KB)
  3. TVS_DIR/<slug>/: isolated per-TV workspace with installed/ + backup/ + tv-profile.json + README.md

Uses Python 3 stdlib only. Cross-platform (macOS / Linux / Windows).
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from typing import Any, Dict, Iterable, List, Optional, Tuple
from xml.sax.saxutils import escape as xml_escape

SKILL_DIR = Path(__file__).resolve().parent.parent
RESOURCES_DIR = SKILL_DIR / "resources"
DEFAULT_UPSTREAM_DIR = os.environ.get(
    "CLEANYOURTV_UPSTREAM",
    str(Path.home() / "Documents/Development/Plugins/cleanyourtv-upstream"),
)
DEFAULT_BASE_DIR = os.environ.get(
    "CLEANYOURTV_BASE",
    str(Path.home() / "Documents/Development/Plugins/cleanyourtv"),
)
DEFAULT_TVS_DIR = os.environ.get(
    "CLEANYOURTV_TVS_DIR",
    str(Path.home() / "Documents/Development/Plugins/cleanyourtv-tvs"),
)
CLEANYOURTV_REPO_URL = "https://github.com/Gathin23/cleanyourtv"
VALID_EDITIONS = ("classic", "minimal")

# Curated allowlist for untracked new files exported from local BASE_DIR -> resources/personal-overrides/
EXPORT_NEW_EXACT = {
    "CHANGELOG.md",
    "EDITIONS.json",
    "launcher/build-and-install.sh",
}
EXPORT_NEW_PREFIXES = (
    "launcher/app/src/",
    "tools/google-calendar-apps-script/",
)
EXPORT_DENY_FRAGMENTS = (
    ".DS_Store",
    "/.git/",
    "/.gradle/",
    "/.toolchain/",
    "/build/",
    "/venv/",
    "/adbkey/",
    "local.properties",
)
EXPORT_DENY_PREFIXES = (
    "backup",
    "screenshots/",
    ".toolchain/",
    "tools/venv/",
    "tools/adbkey/",
)
EXPORT_DENY_SUFFIXES = (".apk", ".jks", ".keystore", ".pyc", ".pyo")

TEXT_SCAN_SUFFIXES = {
    ".java", ".xml", ".gradle", ".sh", ".ps1", ".py", ".gs", ".js",
    ".json", ".md", ".txt", ".properties", ".pro", ".yml", ".yaml",
}
PERSONAL_PATH_RE = re.compile(
    r"(/Users/([^/\s'\"`]+)/|C:\\\\Users\\\\([^\\\s'\"`]+)\\\\)"
)
EXAMPLE_USER_RE = re.compile(
    r"^(?:<[^>]+>|you|your[_-]?name|user(?:name)?|nombre|usuario|alice|bob|example|\.\.\.)$",
    re.IGNORECASE,
)
SECRET_RE = re.compile(
    r"(sk-[A-Za-z0-9]{20,}|AIza[0-9A-Za-z\-_]{30,}|ghp_[A-Za-z0-9]{30,})"
)


def utc_now_iso() -> str:
    """Return current UTC timestamp in ISO-8601 format."""
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def timestamp_slug() -> str:
    """Return compact local timestamp for filenames."""
    return datetime.now().strftime("%Y%m%d-%H%M%S")


def slugify(name: str) -> str:
    """Convert a TV name into a safe lowercase alphanumeric-and-hyphen slug."""
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    if not slug:
        raise ValueError(f"Cannot derive a valid slug from name: {name!r}")
    return slug


def resolve_path(path_str: str) -> Path:
    """Expand user home and resolve a filesystem path."""
    return Path(path_str).expanduser().resolve()


def sha256_file(path: Path) -> str:
    """Return hex SHA-256 digest of a file."""
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(path: Path) -> Optional[Dict[str, Any]]:
    """Load a JSON object file, returning None on error."""
    if not path.is_file():
        return None
    try:
        with path.open("r", encoding="utf-8") as fh:
            data = json.load(fh)
        return data if isinstance(data, dict) else None
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Warning: failed to read {path}: {exc}", file=sys.stderr)
        return None


def save_json(path: Path, data: Dict[str, Any]) -> None:
    """Write a JSON object file atomically with pretty formatting."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    tmp.replace(path)


def parse_bool_flag(val: str) -> bool:
    """Parse common truthy/falsy CLI strings."""
    low = val.strip().lower()
    if low in ("1", "true", "yes", "si", "sí", "on"):
        return True
    if low in ("0", "false", "no", "off"):
        return False
    raise argparse.ArgumentTypeError(f"Invalid boolean value: {val!r} (use true or false)")


def detect_config_value(config_xml: Path, tag: str, name: str) -> Optional[str]:
    """Read a scalar <string|bool|integer name='...'> value from config.xml."""
    if not config_xml.is_file():
        return None
    text = config_xml.read_text(encoding="utf-8", errors="replace")
    pat = re.compile(
        rf"<{tag}\b[^>]*\bname=\"{re.escape(name)}\"[^>]*>(.*?)</{tag}>",
        re.DOTALL,
    )
    m = pat.search(text)
    return m.group(1).strip() if m else None


def patch_config_xml(
    config_xml: Path,
    updates: List[Tuple[str, str, str, Optional[str]]],
) -> List[str]:
    """Safely update or insert scalar resources in config.xml without losing comments.

    Each tuple in updates is: (tag, name, raw_value, optional_attrs_str)
    where tag is 'string', 'bool', or 'integer'.
    Returns list of resource names modified or inserted.
    """
    text = config_xml.read_text(encoding="utf-8")
    changed: List[str] = []

    for tag, name, raw_value, extra_attrs in updates:
        escaped_val = xml_escape(raw_value)
        pat = re.compile(
            rf"(<{tag}\b[^>]*\bname=\"{re.escape(name)}\"[^>]*>)(.*?)(</{tag}>)",
            re.DOTALL,
        )
        m = pat.search(text)
        if m:
            if m.group(2) != escaped_val:
                text = text[: m.start(2)] + escaped_val + text[m.end(2) :]
                changed.append(name)
        else:
            attrs = f' name="{name}"'
            if extra_attrs:
                attrs += f" {extra_attrs}"
            new_line = f"    <{tag}{attrs}>{escaped_val}</{tag}>\n"
            close_idx = text.rfind("</resources>")
            if close_idx == -1:
                raise ValueError(f"Malformed XML (missing </resources>): {config_xml}")
            text = text[:close_idx] + new_line + text[close_idx:]
            changed.append(name)

    if changed:
        config_xml.write_text(text, encoding="utf-8")
    return changed


def detect_gradle_version(build_gradle: Path) -> Tuple[Optional[str], Optional[int]]:
    """Read versionName and versionCode from launcher/app/build.gradle."""
    if not build_gradle.is_file():
        return None, None
    text = build_gradle.read_text(encoding="utf-8", errors="replace")
    m_name = re.search(r"versionName\s+['\"]([^'\"]+)['\"]", text)
    m_code = re.search(r"versionCode\s+(\d+)", text)
    ver_name = m_name.group(1).strip() if m_name else None
    ver_code = int(m_code.group(1)) if m_code else None
    return ver_name, ver_code


def detect_tv_runtime_meta(profile_dir: Path, profile: Dict[str, Any]) -> Tuple[str, str]:
    """Return (ui_edition, core_version) from profile or fallback inspection of installed/."""
    installed = profile_dir / "installed"
    edition = (profile.get("ui_edition") or "").strip()
    if not edition:
        cfg_xml = installed / "launcher/app/src/main/res/values/config.xml"
        edition = detect_config_value(cfg_xml, "string", "default_ui_edition") or "classic"

    core_ver = (profile.get("core_version") or "").strip()
    if not core_ver:
        ed_json = load_json(installed / "EDITIONS.json")
        if ed_json and isinstance(ed_json.get("core"), dict):
            core_ver = str(ed_json["core"].get("version") or "").strip()
    if not core_ver:
        vname, vcode = detect_gradle_version(installed / "launcher/app/build.gradle")
        if vname:
            core_ver = f"{vname} (vc {vcode})" if vcode else vname
        else:
            core_ver = "-"
    return edition, core_ver


def scan_profiles(tvs_dir: Path) -> List[Dict[str, Any]]:
    """Scan TVS_DIR for tv-profile.json files and return profile records."""
    if not tvs_dir.exists():
        return []
    records: List[Dict[str, Any]] = []
    for entry in sorted(tvs_dir.iterdir(), key=lambda p: p.name.lower()):
        if not entry.is_dir():
            continue
        profile_path = entry / "tv-profile.json"
        if not profile_path.is_file():
            continue
        data = load_json(profile_path)
        if data is None:
            continue
        data["_profile_dir"] = str(entry)
        records.append(data)
    return records


def find_venv_python(base_dir: Path) -> Optional[Path]:
    """Return the venv python path inside base_dir/tools/venv if present."""
    for rel in ("tools/venv/bin/python", "tools/venv/Scripts/python.exe"):
        cand = base_dir / rel
        if cand.exists():
            return cand
    return None


def compare_editions(base_dir: Path, resources_dir: Path = RESOURCES_DIR) -> Dict[str, Any]:
    """Compare local base_dir EDITIONS.json vs bundled skill resources/EDITIONS.json."""
    base_ed = load_json(base_dir / "EDITIONS.json")
    bundled_ed = load_json(resources_dir / "EDITIONS.json")
    base_core = (base_ed or {}).get("core") or {}
    bundled_core = (bundled_ed or {}).get("core") or {}

    base_vc = base_core.get("version_code")
    bundled_vc = bundled_core.get("version_code")
    base_ver = base_core.get("version")
    bundled_ver = bundled_core.get("version")

    if not bundled_ed:
        status = "missing_bundled_editions"
    elif not base_ed:
        status = "missing_base_editions"
    elif base_vc == bundled_vc and base_ver == bundled_ver:
        status = "in_sync"
    elif isinstance(base_vc, int) and isinstance(bundled_vc, int) and base_vc > bundled_vc:
        status = "base_ahead"
    elif isinstance(base_vc, int) and isinstance(bundled_vc, int) and base_vc < bundled_vc:
        status = "base_behind"
    else:
        status = "version_mismatch"

    apk_rel = (base_ed or bundled_ed or {}).get(
        "apk_relative_path",
        "launcher/app/build/outputs/apk/release/app-release.apk",
    )
    apk_path = base_dir / apk_rel
    return {
        "sync_status": status,
        "base_version": base_ver,
        "base_version_code": base_vc,
        "bundled_version": bundled_ver,
        "bundled_version_code": bundled_vc,
        "base_editions": base_ed,
        "bundled_editions": bundled_ed,
        "apk_exists": apk_path.is_file(),
        "apk_path": str(apk_path),
        "apk_size_kb": round(apk_path.stat().st_size / 1024, 1) if apk_path.is_file() else None,
    }


def cmd_check_deps(args: argparse.Namespace) -> int:
    """Check CleanYourTV base directory, scripts, venv, toolchains, and v2.7.0 edition sync."""
    base_dir = resolve_path(args.base)
    if not base_dir.exists():
        result = {
            "ok": False,
            "base_dir": str(base_dir),
            "error": (
                f"CleanYourTV base directory not found at {base_dir}. "
                f"Run 'tv_manager.py apply-edition --clone-upstream --target {base_dir}' "
                f"or clone {CLEANYOURTV_REPO_URL} and set CLEANYOURTV_BASE."
            ),
        }
        if args.json:
            print(json.dumps(result, indent=2, ensure_ascii=False))
        else:
            print(f"[MISSING] {result['error']}", file=sys.stderr)
        return 1

    launcher_script = base_dir / "launcher/build-and-install.sh"
    tv_script = base_dir / "tools/tv.py"
    venv_python = find_venv_python(base_dir) or (base_dir / "tools/venv/bin/python")

    toolchain_jdk = base_dir / ".toolchain/jdk-17"
    env_java_home = os.environ.get("JAVA_HOME", "")
    jdk_ok = toolchain_jdk.exists() or (bool(env_java_home) and Path(env_java_home).exists())

    toolchain_sdk = base_dir / ".toolchain/android-sdk"
    env_android_home = os.environ.get("ANDROID_HOME", "")
    sdk_ok = toolchain_sdk.exists() or (bool(env_android_home) and Path(env_android_home).exists())

    upstream_dir = resolve_path(DEFAULT_UPSTREAM_DIR)
    ed_cmp = compare_editions(base_dir)
    cal_script = base_dir / "tools/google-calendar-apps-script/Code.gs"
    manifest_file = RESOURCES_DIR / "manifest.json"

    checks = {
        "upstream_dir": {
            "ok": upstream_dir.is_dir(),
            "path": str(upstream_dir),
            "source": "archivo madre oficial (GitHub)",
            "optional": True,
        },
        "base_dir": {
            "ok": base_dir.is_dir(),
            "path": str(base_dir),
            "source": "versión personal instalable 2-en-1",
        },
        "launcher_build_and_install": {
            "ok": launcher_script.is_file(),
            "path": str(launcher_script),
        },
        "tools_tv_py": {
            "ok": tv_script.is_file(),
            "path": str(tv_script),
        },
        "tools_venv_python": {
            "ok": venv_python.exists(),
            "path": str(venv_python),
        },
        "jdk_17": {
            "ok": jdk_ok,
            "path": str(toolchain_jdk) if toolchain_jdk.exists() else (env_java_home or str(toolchain_jdk)),
            "source": ".toolchain/jdk-17" if toolchain_jdk.exists() else ("JAVA_HOME" if env_java_home else "missing"),
        },
        "android_sdk": {
            "ok": sdk_ok,
            "path": str(toolchain_sdk) if toolchain_sdk.exists() else (env_android_home or str(toolchain_sdk)),
            "source": ".toolchain/android-sdk" if toolchain_sdk.exists() else ("ANDROID_HOME" if env_android_home else "missing"),
        },
        "edition_2in1_metadata": {
            "ok": (base_dir / "EDITIONS.json").is_file(),
            "path": str(base_dir / "EDITIONS.json"),
            "source": f"base={ed_cmp['base_version'] or '?'} vs skill={ed_cmp['bundled_version'] or '?'} ({ed_cmp['sync_status']})",
            "optional": True,
        },
        "google_calendar_script": {
            "ok": cal_script.is_file(),
            "path": str(cal_script),
            "optional": True,
        },
        "skill_bundled_manifest": {
            "ok": manifest_file.is_file(),
            "path": str(manifest_file),
            "optional": True,
        },
    }

    required_keys = [k for k, info in checks.items() if not info.get("optional")]
    all_ok = all(checks[k]["ok"] for k in required_keys)
    payload = {
        "ok": all_ok,
        "base_dir": str(base_dir),
        "repo_url": CLEANYOURTV_REPO_URL,
        "edition_sync": {
            "status": ed_cmp["sync_status"],
            "base_version": ed_cmp["base_version"],
            "base_version_code": ed_cmp["base_version_code"],
            "bundled_version": ed_cmp["bundled_version"],
            "bundled_version_code": ed_cmp["bundled_version_code"],
            "apk_exists": ed_cmp["apk_exists"],
            "apk_size_kb": ed_cmp["apk_size_kb"],
        },
        "checks": checks,
    }

    if args.json:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        print(f"CleanYourTV base: {base_dir}")
        for name, info in checks.items():
            tag = "OK" if info["ok"] else ("WARN" if info.get("optional") else "MISSING")
            extra = f" ({info['source']})" if "source" in info else ""
            print(f"  [{tag}] {name}: {info['path']}{extra}")
        if ed_cmp["apk_exists"]:
            print(f"  [APK] {ed_cmp['apk_path']} ({ed_cmp['apk_size_kb']} KB)")
        if ed_cmp["sync_status"] == "base_behind":
            print("\nTip: Tu plantilla local está detrás de la skill. Ejecuta 'tv_manager.py apply-edition'.")
        elif ed_cmp["sync_status"] == "base_ahead":
            print("\nTip: Tu plantilla local tiene mejoras más recientes. Ejecuta 'tv_manager.py export-local'.")
        if not all_ok:
            print(f"\nSome required dependencies are missing. See {CLEANYOURTV_REPO_URL}", file=sys.stderr)

    return 0 if all_ok else 1


def cmd_editions(args: argparse.Namespace) -> int:
    """Display bundled and local 2-in-1 edition metadata (Classic & Minimal)."""
    base_dir = resolve_path(args.base)
    cmp_data = compare_editions(base_dir)
    active = cmp_data["base_editions"] or cmp_data["bundled_editions"]
    if not active:
        print("Error: EDITIONS.json not found in base_dir or skill resources.", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(cmp_data, indent=2, ensure_ascii=False))
        return 0

    core = active.get("core", {})
    print(f"CleanYourTV Personal Edition — {active.get('architecture', 'unified')}")
    print(f"  Core version : {core.get('version')} (versionCode {core.get('version_code')}) [{core.get('updated_at')}]")
    print(f"  Sync status  : {cmp_data['sync_status']} (local={cmp_data['base_version']} vs skill={cmp_data['bundled_version']})")
    if cmp_data["apk_exists"]:
        print(f"  Release APK  : {cmp_data['apk_path']} ({cmp_data['apk_size_kb']} KB)")
    print("  UI Editions  :")
    for key, info in (active.get("editions") or {}).items():
        print(f"    - {key}: {info.get('label')} (UI {info.get('ui_version')})")
        print(f"      {info.get('description')}")
    return 0


def _is_curated_new_file(rel_posix: str) -> bool:
    """Return True if an untracked file belongs to the shareable Personal Edition."""
    if rel_posix in EXPORT_NEW_EXACT:
        return True
    if not any(rel_posix.startswith(p) for p in EXPORT_NEW_PREFIXES):
        return False
    return not _is_denied_path(rel_posix)


def _is_denied_path(rel_posix: str) -> bool:
    """Return True if a path contains private backups, build outputs, or secrets."""
    if any(rel_posix.startswith(p) for p in EXPORT_DENY_PREFIXES):
        return True
    if any(frag in f"/{rel_posix}" for frag in EXPORT_DENY_FRAGMENTS):
        return True
    if rel_posix.endswith(EXPORT_DENY_SUFFIXES):
        return True
    return False


def scan_file_privacy(path: Path, rel_label: str) -> List[str]:
    """Scan a text file for hardcoded personal paths or obvious secrets."""
    if path.suffix.lower() not in TEXT_SCAN_SUFFIXES:
        return []
    text = path.read_text(encoding="utf-8", errors="replace")
    issues: List[str] = []
    for m in PERSONAL_PATH_RE.finditer(text):
        user_part = (m.group(2) or m.group(3) or "").strip()
        if "(" in user_part or "[" in user_part:
            continue
        if not EXAMPLE_USER_RE.match(user_part):
            issues.append(f"Hardcoded personal path in {rel_label}: {m.group(1)}")
            break
    if SECRET_RE.search(text):
        issues.append(f"Possible hardcoded secret/API key in {rel_label}")
    return issues


def cmd_export_local(args: argparse.Namespace) -> int:
    """Export personal improvements from local BASE_DIR into skill resources/ with SHA-256 manifest."""
    base_dir = resolve_path(args.base)
    res_dir = resolve_path(args.resources)
    if not (base_dir / ".git").exists():
        print(f"Error: {base_dir} is not a git repository.", file=sys.stderr)
        return 1

    head_proc = subprocess.run(
        ["git", "-C", str(base_dir), "rev-parse", "HEAD"],
        capture_output=True, text=True, check=False,
    )
    if head_proc.returncode != 0:
        print(f"Error reading git HEAD in {base_dir}: {head_proc.stderr.strip()}", file=sys.stderr)
        return 1
    base_commit = head_proc.stdout.strip()

    status_proc = subprocess.run(
        ["git", "-C", str(base_dir), "status", "--porcelain", "-uall"],
        capture_output=True, text=True, check=False,
    )
    if status_proc.returncode != 0:
        print(f"Error running git status in {base_dir}: {status_proc.stderr.strip()}", file=sys.stderr)
        return 1

    tracked_modified: List[str] = []
    curated_new: List[str] = []
    skipped_untracked: List[str] = []

    for line in status_proc.stdout.splitlines():
        if len(line) < 4:
            continue
        xy = line[:2]
        rel = line[3:].strip().strip('"')
        if " -> " in rel:
            rel = rel.split(" -> ", 1)[1].strip().strip('"')
        if xy == "??":
            if _is_curated_new_file(rel):
                curated_new.append(rel)
            else:
                skipped_untracked.append(rel)
        elif "M" in xy or "A" in xy:
            if not _is_denied_path(rel):
                tracked_modified.append(rel)

    tracked_modified.sort()
    curated_new.sort()
    all_files: List[Tuple[str, str]] = (
        [(p, "modified") for p in tracked_modified]
        + [(p, "new") for p in curated_new]
    )

    # Privacy & secret audit BEFORE writing anything
    privacy_issues: List[str] = []
    for rel, _ in all_files:
        src = base_dir / rel
        if src.is_file():
            privacy_issues.extend(scan_file_privacy(src, rel))
    if privacy_issues:
        print("Error: privacy/secret scan failed — export aborted:", file=sys.stderr)
        for issue in privacy_issues:
            print(f"  - {issue}", file=sys.stderr)
        return 1

    diff_proc = subprocess.run(
        ["git", "-C", str(base_dir), "diff", "--"] + tracked_modified,
        capture_output=True, text=True, check=False,
    ) if tracked_modified else None
    patch_text = diff_proc.stdout if diff_proc else ""

    editions_data = load_json(base_dir / "EDITIONS.json") or {}
    core_meta = editions_data.get("core") or {}
    vname, vcode = detect_gradle_version(base_dir / "launcher/app/build.gradle")
    apk_rel = editions_data.get(
        "apk_relative_path", "launcher/app/build/outputs/apk/release/app-release.apk"
    )
    apk_path = base_dir / apk_rel

    manifest_files: List[Dict[str, Any]] = []
    total_bytes = 0
    for rel, kind in all_files:
        src = base_dir / rel
        if not src.is_file():
            continue
        size = src.stat().st_size
        total_bytes += size
        manifest_files.append({
            "path": rel,
            "kind": kind,
            "size_bytes": size,
            "sha256": sha256_file(src),
            "executable": os.access(src, os.X_OK),
        })

    manifest: Dict[str, Any] = {
        "schema_version": 2,
        "generated_at": utc_now_iso(),
        "upstream_repo": CLEANYOURTV_REPO_URL,
        "base_upstream_commit": base_commit,
        "core_version": core_meta.get("version") or vname or "unknown",
        "version_code": core_meta.get("version_code") or vcode or 0,
        "architecture": editions_data.get("architecture", "unified-2in1-single-apk"),
        "apk_size_bytes": apk_path.stat().st_size if apk_path.is_file() else None,
        "patch_file": "cleanyourtv-personal.patch",
        "counts": {
            "tracked_modified": len(tracked_modified),
            "new_files": len(curated_new),
            "total_overrides": len(manifest_files),
            "total_bytes": total_bytes,
            "skipped_untracked": len(skipped_untracked),
        },
        "files": manifest_files,
    }

    if not args.dry_run:
        res_dir.mkdir(parents=True, exist_ok=True)
        overrides_dir = res_dir / "personal-overrides"
        if overrides_dir.exists():
            shutil.rmtree(overrides_dir)
        overrides_dir.mkdir(parents=True, exist_ok=True)

        for entry in manifest_files:
            rel = entry["path"]
            src = base_dir / rel
            dst = overrides_dir / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)

        (res_dir / "cleanyourtv-personal.patch").write_text(patch_text, encoding="utf-8")
        for top_meta in ("EDITIONS.json", "CHANGELOG.md"):
            src_meta = base_dir / top_meta
            if src_meta.is_file():
                shutil.copy2(src_meta, res_dir / top_meta)
        save_json(res_dir / "manifest.json", manifest)

    result = {
        "ok": True,
        "dry_run": bool(args.dry_run),
        "base_dir": str(base_dir),
        "resources_dir": str(res_dir),
        "base_upstream_commit": base_commit,
        "core_version": manifest["core_version"],
        "version_code": manifest["version_code"],
        "counts": manifest["counts"],
    }
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        mode = "[DRY-RUN] " if args.dry_run else ""
        print(
            f"{mode}Exported CleanYourTV Personal Edition v{manifest['core_version']} "
            f"(versionCode {manifest['version_code']}, base {base_commit[:8]})"
        )
        print(f"  Tracked modified : {manifest['counts']['tracked_modified']}")
        print(f"  New curated files: {manifest['counts']['new_files']}")
        print(f"  Total overrides  : {manifest['counts']['total_overrides']} ({round(total_bytes / 1024, 1)} KB)")
        print(f"  Skipped private/upstream untracked: {manifest['counts']['skipped_untracked']}")
        print(f"  Destination      : {res_dir}")
    return 0


def cmd_apply_edition(args: argparse.Namespace) -> int:
    """Apply bundled Personal Edition overrides to a CleanYourTV base directory with SHA-256 verification."""
    res_dir = resolve_path(args.resources)
    manifest_path = res_dir / "manifest.json"
    overrides_dir = res_dir / "personal-overrides"
    manifest = load_json(manifest_path)
    if not manifest or not overrides_dir.is_dir():
        print(f"Error: bundled resources missing or invalid at {res_dir}.", file=sys.stderr)
        return 1

    # Verify bundled integrity first
    integrity_errors: List[str] = []
    entries = manifest.get("files") or []
    for item in entries:
        rel = item["path"]
        src = overrides_dir / rel
        if not src.is_file():
            integrity_errors.append(f"Missing override file: {rel}")
            continue
        actual_sha = sha256_file(src)
        if actual_sha != item.get("sha256"):
            integrity_errors.append(f"SHA-256 mismatch for {rel}: expected {item.get('sha256')[:12]}, got {actual_sha[:12]}")
    if integrity_errors:
        print("Error: bundled personal-overrides failed SHA-256 integrity check:", file=sys.stderr)
        for err in integrity_errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    target_dir = resolve_path(args.target)
    if not target_dir.exists():
        if args.clone_upstream and not args.verify_only and not args.dry_run:
            target_dir.parent.mkdir(parents=True, exist_ok=True)
            clone = subprocess.run(
                ["git", "clone", CLEANYOURTV_REPO_URL, str(target_dir)],
                capture_output=True, text=True, check=False,
            )
            if clone.returncode != 0:
                print(f"Error cloning {CLEANYOURTV_REPO_URL}: {clone.stderr.strip()}", file=sys.stderr)
                return 1
            base_commit = manifest.get("base_upstream_commit")
            if args.pin_commit and base_commit:
                subprocess.run(
                    ["git", "-C", str(target_dir), "checkout", base_commit],
                    capture_output=True, text=True, check=False,
                )
        elif not args.dry_run:
            print(
                f"Error: target directory not found: {target_dir}. "
                "Pass --clone-upstream to clone Gathin23/cleanyourtv first.",
                file=sys.stderr,
            )
            return 1

    added: List[str] = []
    updated: List[str] = []
    unchanged: List[str] = []

    for item in entries:
        rel = item["path"]
        src = overrides_dir / rel
        dst = target_dir / rel
        if not dst.is_file():
            added.append(rel)
        elif sha256_file(dst) == item["sha256"]:
            unchanged.append(rel)
        else:
            updated.append(rel)

        if not args.verify_only and not args.dry_run and (rel in added or rel in updated):
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            if item.get("executable"):
                dst.chmod(dst.stat().st_mode | 0o111)

    report = {
        "ok": True,
        "target": str(target_dir),
        "core_version": manifest.get("core_version"),
        "version_code": manifest.get("version_code"),
        "verify_only": bool(args.verify_only),
        "dry_run": bool(args.dry_run),
        "counts": {
            "added": len(added),
            "updated": len(updated),
            "unchanged": len(unchanged),
            "total": len(entries),
        },
        "added": added,
        "updated": updated,
    }
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        prefix = "[VERIFY] " if args.verify_only else ("[DRY-RUN] " if args.dry_run else "")
        print(
            f"{prefix}Personal Edition v{manifest.get('core_version')} (vc {manifest.get('version_code')}) "
            f"-> {target_dir}"
        )
        print(f"  Added: {len(added)} | Updated: {len(updated)} | Unchanged: {len(unchanged)} (SHA-256 verified)")
    return 0


def _md_cell(value: Any) -> str:
    """Format a value safely for a Markdown table cell."""
    text = str(value).strip() if value is not None else ""
    if not text:
        return "-"
    return text.replace("|", "\\|").replace("\n", " ")


def cmd_list(args: argparse.Namespace) -> int:
    """List all TV profiles in TVS_DIR as a Markdown table or JSON."""
    tvs_dir = resolve_path(args.tvs_dir)
    profiles = scan_profiles(tvs_dir)

    enriched: List[Dict[str, Any]] = []
    for p in profiles:
        pdir = Path(p["_profile_dir"])
        edition, core_ver = detect_tv_runtime_meta(pdir, p)
        item = {k: v for k, v in p.items() if k != "_profile_dir"}
        item["ui_edition"] = edition
        item["core_version"] = core_ver
        item["path"] = str(pdir)
        enriched.append(item)

    if args.json:
        print(json.dumps(enriched, indent=2, ensure_ascii=False))
        return 0

    if not enriched:
        print(f"No TV profiles found in {tvs_dir}.")
        return 0

    headers = [
        "Name", "Slug", "Edition", "Core Ver", "Brand/Model", "IP", "Serial", "Updated At", "Path",
    ]
    print("| " + " | ".join(headers) + " |")
    print("| " + " | ".join(["---"] * len(headers)) + " |")
    for prof in enriched:
        brand = (prof.get("brand") or "").strip()
        model = (prof.get("model") or "").strip()
        brand_model = " / ".join(part for part in (brand, model) if part) or "-"
        row = [
            _md_cell(prof.get("name")),
            _md_cell(prof.get("slug")),
            _md_cell(prof.get("ui_edition")),
            _md_cell(prof.get("core_version")),
            _md_cell(brand_model),
            _md_cell(prof.get("ip")),
            _md_cell(prof.get("serial")),
            _md_cell(prof.get("updated_at")),
            _md_cell(prof.get("path")),
        ]
        print("| " + " | ".join(row) + " |")
    return 0


def cmd_find(args: argparse.Namespace) -> int:
    """Find matching TV profile(s) by serial (primary) or IP (secondary)."""
    if not args.serial and not args.ip:
        print("Error: provide at least --serial or --ip to search.", file=sys.stderr)
        return 2

    tvs_dir = resolve_path(args.tvs_dir)
    profiles = scan_profiles(tvs_dir)

    matches: List[Dict[str, Any]] = []
    if args.serial:
        target_serial = args.serial.strip().lower()
        matches = [
            p for p in profiles if (p.get("serial") or "").strip().lower() == target_serial
        ]
    if not matches and args.ip:
        target_ip = args.ip.strip()
        matches = [p for p in profiles if (p.get("ip") or "").strip() == target_ip]

    if not matches:
        print("No matching TV profile found.", file=sys.stderr)
        return 1

    output = []
    for p in matches:
        pdir = Path(p["_profile_dir"])
        edition, core_ver = detect_tv_runtime_meta(pdir, p)
        item = {k: v for k, v in p.items() if k != "_profile_dir"}
        item["ui_edition"] = edition
        item["core_version"] = core_ver
        item["path"] = str(pdir)
        output.append(item)
    print(json.dumps(output, indent=2, ensure_ascii=False))
    return 0


def _create_symlink(target: Path, link_path: Path) -> None:
    """Create a symlink at link_path pointing to target if target exists."""
    if not target.exists():
        return
    if link_path.exists() or link_path.is_symlink():
        link_path.unlink()
    link_path.symlink_to(target)


def _render_tv_readme(profile: Dict[str, Any], profile_dir: Path) -> str:
    """Generate a clear, actionable per-TV README.md."""
    brand_model = (
        " ".join(part for part in (profile.get("brand", ""), profile.get("model", "")) if part).strip()
        or "Unknown"
    )
    ip_addr = profile.get("ip") or "Not set"
    serial = profile.get("serial") or "Not set"
    edition = profile.get("ui_edition") or "classic"
    core_ver = profile.get("core_version") or "3.0.0"
    return (
        f"# {profile['name']}\n\n"
        f"- **Slug:** `{profile['slug']}`\n"
        f"- **Device:** {brand_model}\n"
        f"- **Default UI Edition:** `{edition}` (switchable live in Launcher Settings: Clásica ↔ Minimal)\n"
        f"- **Core Version:** `{core_ver}`\n"
        f"- **IP:** `{ip_addr}`\n"
        f"- **Serial:** `{serial}`\n"
        f"- **Base Repo:** `{profile['base_dir']}`\n"
        f"- **Profile Dir:** `{profile_dir}`\n"
        f"- **Created At:** `{profile['created_at']}`\n\n"
        "## Isolated Directories\n\n"
        "- `installed/` — Per-TV isolated CleanYourTV workspace (`launcher/`, `themes/`, `tools/`, `debloat.txt`, `screenshots/`)\n"
        "- `backup/` — Original TV state backups (`getprop.txt`, `packages-*.txt`, `settings-*.txt`, `recovery-*.json`)\n"
        "- `tv-profile.json` — Profile metadata\n\n"
        "## Quick Commands\n\n"
        "```bash\n"
        f"cd \"{profile_dir / 'installed'}\"\n"
        f"TV_HOST={ip_addr} ./tools/disable.sh debloat.txt\n"
        f"TV_HOST={ip_addr} ./launcher/build-and-install.sh\n"
        "```\n"
    )


def cmd_create(args: argparse.Namespace) -> int:
    """Create an isolated per-TV CleanYourTV v3.0.0 profile directory."""
    base_dir = resolve_path(args.base)
    if not base_dir.is_dir():
        print(
            f"Error: CleanYourTV base directory not found at {base_dir}. "
            f"Run 'tv_manager.py apply-edition --clone-upstream' or set CLEANYOURTV_BASE.",
            file=sys.stderr,
        )
        return 1

    try:
        slug = slugify(args.name)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    tvs_dir = resolve_path(args.tvs_dir)
    profile_dir = tvs_dir / slug
    if profile_dir.exists():
        print(f"Error: profile directory already exists: {profile_dir}", file=sys.stderr)
        return 1

    tvs_dir.mkdir(parents=True, exist_ok=True)
    profile_dir.mkdir(parents=True, exist_ok=False)
    installed_dir = profile_dir / "installed"
    backup_dir = profile_dir / "backup"
    installed_dir.mkdir(exist_ok=False)
    backup_dir.mkdir(exist_ok=False)

    try:
        launcher_src = base_dir / "launcher"
        if launcher_src.is_dir():
            shutil.copytree(
                launcher_src,
                installed_dir / "launcher",
                ignore=shutil.ignore_patterns("build", ".gradle", "local.properties"),
                symlinks=True,
            )

        themes_src = base_dir / "themes"
        if themes_src.is_dir():
            shutil.copytree(themes_src, installed_dir / "themes", symlinks=True)

        tools_src = base_dir / "tools"
        if tools_src.is_dir():
            shutil.copytree(
                tools_src,
                installed_dir / "tools",
                ignore=shutil.ignore_patterns("venv", "__pycache__", "adbkey"),
                symlinks=True,
            )

        for meta_file in ("EDITIONS.json", "CHANGELOG.md"):
            src_meta = base_dir / meta_file
            if src_meta.is_file():
                shutil.copy2(src_meta, installed_dir / meta_file)

        _create_symlink(base_dir / ".toolchain", installed_dir / ".toolchain")
        if (installed_dir / "tools").is_dir():
            _create_symlink(base_dir / "tools/venv", installed_dir / "tools/venv")

        android_sdk = base_dir / ".toolchain/android-sdk"
        if android_sdk.exists() and (installed_dir / "launcher").is_dir():
            (installed_dir / "launcher/local.properties").write_text(
                f"sdk.dir={android_sdk}\n", encoding="utf-8"
            )

        (installed_dir / "screenshots").mkdir(exist_ok=True)
        (installed_dir / "debloat.txt").write_text("", encoding="utf-8")

        # Apply initial config.xml overrides requested at creation time
        config_xml = installed_dir / "launcher/app/src/main/res/values/config.xml"
        xml_updates: List[Tuple[str, str, str, Optional[str]]] = []
        edition = args.edition
        if config_xml.is_file():
            xml_updates.append(("string", "default_ui_edition", edition, 'translatable="false"'))
            if args.live_tv_pkg is not None:
                xml_updates.append(("string", "live_tv_package", args.live_tv_pkg.strip(), 'translatable="false"'))
            if args.columns is not None:
                xml_updates.append(("integer", "columns", str(args.columns), None))
            if args.greeting is not None:
                xml_updates.append(("string", "greeting_name", args.greeting.strip(), 'translatable="false"'))
            if args.calendar_url is not None:
                xml_updates.append(("string", "calendar_url", args.calendar_url.strip(), 'translatable="false"'))
            if args.reduced_motion:
                xml_updates.append(("bool", "reduced_motion", "true", None))
            if xml_updates:
                patch_config_xml(config_xml, xml_updates)

        ed_meta = load_json(base_dir / "EDITIONS.json") or {}
        core_meta = ed_meta.get("core") or {}
        vname, vcode = detect_gradle_version(base_dir / "launcher/app/build.gradle")
        now = utc_now_iso()
        profile: Dict[str, Any] = {
            "name": args.name.strip(),
            "slug": slug,
            "ip": (args.ip or "").strip(),
            "brand": (args.brand or "").strip(),
            "model": (args.model or "").strip(),
            "serial": (args.serial or "").strip(),
            "ui_edition": edition,
            "core_version": str(core_meta.get("version") or vname or "3.0.0"),
            "version_code": core_meta.get("version_code") or vcode or 11,
            "base_dir": str(base_dir),
            "installed_dir": str(installed_dir),
            "backup_dir": str(backup_dir),
            "created_at": now,
            "updated_at": now,
            "notes": "",
        }
        save_json(profile_dir / "tv-profile.json", profile)
        (profile_dir / "README.md").write_text(
            _render_tv_readme(profile, profile_dir), encoding="utf-8"
        )
    except Exception as exc:
        shutil.rmtree(profile_dir, ignore_errors=True)
        print(f"Error creating TV profile: {exc}", file=sys.stderr)
        return 1

    result = dict(profile)
    result["path"] = str(profile_dir)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


def cmd_configure(args: argparse.Namespace) -> int:
    """Safely edit config.xml for one isolated TV without touching BASE_DIR."""
    tvs_dir = resolve_path(args.tvs_dir)
    profile_dir = tvs_dir / args.slug
    profile_path = profile_dir / "tv-profile.json"
    config_xml = profile_dir / "installed/launcher/app/src/main/res/values/config.xml"

    if not profile_path.is_file() or not config_xml.is_file():
        print(f"Error: TV profile or config.xml not found under {profile_dir}", file=sys.stderr)
        return 1

    updates: List[Tuple[str, str, str, Optional[str]]] = []
    if args.edition is not None:
        updates.append(("string", "default_ui_edition", args.edition, 'translatable="false"'))
    if args.columns is not None:
        updates.append(("integer", "columns", str(args.columns), None))
    if args.rows_below_dock is not None:
        updates.append(("integer", "rows_below_dock", str(args.rows_below_dock), None))
    if args.live_tv_pkg is not None:
        updates.append(("string", "live_tv_package", args.live_tv_pkg.strip(), 'translatable="false"'))
    if args.greeting is not None:
        updates.append(("string", "greeting_name", args.greeting.strip(), 'translatable="false"'))
    if args.calendar_url is not None:
        updates.append(("string", "calendar_url", args.calendar_url.strip(), 'translatable="false"'))
    if args.reduced_motion is not None:
        updates.append(("bool", "reduced_motion", "true" if args.reduced_motion else "false", None))
    if args.show_stats is not None:
        updates.append(("bool", "show_stats", "true" if args.show_stats else "false", None))
    if args.cinematic_home is not None:
        updates.append(("bool", "cinematic_home", "true" if args.cinematic_home else "false", None))
    if args.show_input_tiles is not None:
        updates.append(("bool", "show_input_tiles", "true" if args.show_input_tiles else "false", None))
    if args.app_library is not None:
        updates.append(("bool", "app_library", "true" if args.app_library else "false", None))

    if not updates:
        print("Error: specify at least one configuration option to change.", file=sys.stderr)
        return 2

    changed = patch_config_xml(config_xml, updates)
    profile = load_json(profile_path) or {}
    if args.edition is not None:
        profile["ui_edition"] = args.edition
    profile["updated_at"] = utc_now_iso()
    save_json(profile_path, profile)

    result = {
        "ok": True,
        "slug": args.slug,
        "config_xml": str(config_xml),
        "changed_keys": changed,
        "ui_edition": profile.get("ui_edition"),
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


def _ensure_required_config_keys(tv_config: Path, base_config: Path, edition_override: Optional[str]) -> List[str]:
    """Ensure new scalar keys present in base config.xml exist in tv_config without overwriting TV customizations."""
    required_keys = [
        ("bool", "show_input_tiles", "true", None),
        ("string", "calendar_url", "", 'translatable="false"'),
        ("string", "default_ui_edition", "classic", 'translatable="false"'),
    ]
    to_apply: List[Tuple[str, str, str, Optional[str]]] = []
    for tag, name, fallback, attrs in required_keys:
        existing = detect_config_value(tv_config, tag, name)
        if name == "default_ui_edition" and edition_override:
            to_apply.append((tag, name, edition_override, attrs))
        elif existing is None:
            base_val = detect_config_value(base_config, tag, name)
            to_apply.append((tag, name, base_val if base_val is not None else fallback, attrs))
    if not to_apply:
        return []
    return patch_config_xml(tv_config, to_apply)


def cmd_sync_tv(args: argparse.Namespace) -> int:
    """Upgrade an existing TV's installed/ codebase from BASE_DIR while preserving per-TV config & debloat."""
    base_dir = resolve_path(args.base)
    tvs_dir = resolve_path(args.tvs_dir)
    profile_dir = tvs_dir / args.slug
    profile_path = profile_dir / "tv-profile.json"
    installed_dir = profile_dir / "installed"
    backup_dir = profile_dir / "backup"

    if not profile_path.is_file() or not installed_dir.is_dir():
        print(f"Error: TV profile not found under {profile_dir}", file=sys.stderr)
        return 1
    if not (base_dir / "launcher/app/src").is_dir():
        print(f"Error: CleanYourTV base repo invalid at {base_dir}", file=sys.stderr)
        return 1

    # Relative paths to sync verbatim from BASE_DIR -> installed/
    sync_files = [
        "EDITIONS.json",
        "CHANGELOG.md",
        "launcher/build-and-install.sh",
        "launcher/app/build.gradle",
        "launcher/app/src/main/AndroidManifest.xml",
        "launcher/app/src/main/res/raw/keep.xml",
        "launcher/app/src/main/res/values/ids.xml",
        "launcher/app/src/main/res/values/styles.xml",
        "launcher/app/src/main/res/values/strings.xml",
        "launcher/app/src/main/res/values-es/strings.xml",
    ]
    sync_dirs = [
        "launcher/app/src/main/java",
        "launcher/app/src/test",
        "launcher/app/src/main/res/drawable",
        "launcher/app/src/main/res/drawable-nodpi",
        "launcher/app/src/main/res/layout",
        "launcher/app/src/main/res/layout-iw",
        "tools/google-calendar-apps-script",
    ]

    tv_config = installed_dir / "launcher/app/src/main/res/values/config.xml"
    base_config = base_dir / "launcher/app/src/main/res/values/config.xml"
    snapshot_dir = backup_dir / f"pre-sync-{timestamp_slug()}"

    planned_files: List[str] = []
    for rel in sync_files:
        if (base_dir / rel).is_file():
            planned_files.append(rel)
    for drel in sync_dirs:
        sdir = base_dir / drel
        if sdir.is_dir():
            for fp in sorted(sdir.rglob("*")):
                if fp.is_file() and fp.name != ".DS_Store":
                    planned_files.append(str(fp.relative_to(base_dir)))

    injected_keys: List[str] = []
    if not args.dry_run:
        snapshot_dir.mkdir(parents=True, exist_ok=True)
        for preserve in (
            "launcher/app/src/main/res/values/config.xml",
            "launcher/app/src/main/res/values/strings.xml",
            "launcher/app/src/main/res/values-es/strings.xml",
        ):
            src_old = installed_dir / preserve
            if src_old.is_file():
                dst_bak = snapshot_dir / Path(preserve).name
                if dst_bak.exists():
                    dst_bak = snapshot_dir / f"{src_old.parent.name}-{src_old.name}"
                shutil.copy2(src_old, dst_bak)

        for rel in planned_files:
            src = base_dir / rel
            dst = installed_dir / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)

        if tv_config.is_file() and base_config.is_file():
            injected_keys = _ensure_required_config_keys(tv_config, base_config, args.edition)

        ed_meta = load_json(base_dir / "EDITIONS.json") or {}
        core_meta = ed_meta.get("core") or {}
        vname, vcode = detect_gradle_version(base_dir / "launcher/app/build.gradle")
        profile = load_json(profile_path) or {}
        profile["core_version"] = str(core_meta.get("version") or vname or "3.0.0")
        profile["version_code"] = core_meta.get("version_code") or vcode or 11
        if args.edition:
            profile["ui_edition"] = args.edition
        elif tv_config.is_file():
            profile["ui_edition"] = detect_config_value(tv_config, "string", "default_ui_edition") or "classic"
        profile["synced_at"] = utc_now_iso()
        profile["updated_at"] = profile["synced_at"]
        save_json(profile_path, profile)

    result = {
        "ok": True,
        "dry_run": bool(args.dry_run),
        "slug": args.slug,
        "synced_file_count": len(planned_files),
        "preserved": [
            "installed/launcher/app/src/main/res/values/config.xml",
            "installed/debloat.txt",
            "installed/screenshots/",
            "backup/",
        ],
        "config_keys_injected": injected_keys,
        "snapshot_backup": None if args.dry_run else str(snapshot_dir),
    }
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        prefix = "[DRY-RUN] " if args.dry_run else ""
        print(f"{prefix}Synced '{args.slug}' with {len(planned_files)} files from {base_dir}")
        print(f"  Preserved TV config.xml, debloat.txt, screenshots/, backup/")
        if injected_keys:
            print(f"  Injected/updated config.xml keys: {', '.join(injected_keys)}")
        if not args.dry_run:
            print(f"  Pre-sync snapshot saved to: {snapshot_dir}")
    return 0


def cmd_update(args: argparse.Namespace) -> int:
    """Update fields in an existing tv-profile.json and refresh updated_at."""
    tvs_dir = resolve_path(args.tvs_dir)
    profile_dir = tvs_dir / args.slug
    profile_path = profile_dir / "tv-profile.json"

    if not profile_path.is_file():
        print(f"Error: profile not found at {profile_path}", file=sys.stderr)
        return 1

    profile = load_json(profile_path)
    if profile is None:
        return 1

    updates = {
        "ip": args.ip,
        "brand": args.brand,
        "model": args.model,
        "serial": args.serial,
        "ui_edition": args.edition,
        "core_version": args.core_version,
        "notes": args.note,
    }
    changed = False
    for key, value in updates.items():
        if value is not None:
            profile[key] = value.strip()
            changed = True

    if not changed:
        print("Warning: no fields specified to update.", file=sys.stderr)

    profile["updated_at"] = utc_now_iso()
    save_json(profile_path, profile)

    result = dict(profile)
    result["path"] = str(profile_dir)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


def _run_tv_py(base_dir: Path, ip: str, cli_args: List[str], timeout: int = 30) -> str:
    """Invoke CleanYourTV's tools/tv.py with TV_HOST set."""
    py_bin = find_venv_python(base_dir)
    tv_py = base_dir / "tools/tv.py"
    if not py_bin or not tv_py.is_file():
        raise RuntimeError("CleanYourTV tools/tv.py or tools/venv missing; run check-deps first.")
    env = os.environ.copy()
    env["TV_HOST"] = ip
    proc = subprocess.run(
        [str(py_bin), "-I", str(tv_py)] + cli_args,
        env=env,
        capture_output=True,
        text=True,
        timeout=timeout,
    )
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip() or proc.stdout.strip() or f"ADB command failed ({proc.returncode})")
    return proc.stdout


def _resolve_tv_ip(tvs_dir: Path, slug: str, explicit_ip: Optional[str]) -> Tuple[Path, str]:
    """Return (profile_dir, ip) for a slug, using explicit_ip or tv-profile.json."""
    profile_dir = tvs_dir / slug
    profile = load_json(profile_dir / "tv-profile.json")
    if not profile:
        raise RuntimeError(f"TV profile not found: {profile_dir / 'tv-profile.json'}")
    ip = (explicit_ip or profile.get("ip") or "").strip()
    if not ip:
        raise RuntimeError(f"No IP address recorded for '{slug}'. Pass --ip <IP_TV>.")
    return profile_dir, ip


def cmd_backup(args: argparse.Namespace) -> int:
    """Capture original TV properties, packages, settings, and recovery files into backup/."""
    base_dir = resolve_path(args.base)
    tvs_dir = resolve_path(args.tvs_dir)
    try:
        profile_dir, ip = _resolve_tv_ip(tvs_dir, args.slug, args.ip)
    except RuntimeError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    backup_dir = profile_dir / "backup"
    backup_dir.mkdir(parents=True, exist_ok=True)

    probes = {
        "getprop.txt": "getprop",
        "packages-all.txt": "pm list packages | sort",
        "packages-enabled.txt": "pm list packages -e | sort",
        "packages-disabled.txt": "pm list packages -d | sort",
        "packages-3rdparty.txt": "pm list packages -3 | sort",
        "settings-global.txt": "settings list global | sort",
        "settings-secure.txt": "settings list secure | sort",
        "animation-scales.txt": (
            'echo "window_animation_scale=$(settings get global window_animation_scale)"; '
            'echo "transition_animation_scale=$(settings get global transition_animation_scale)"; '
            'echo "animator_duration_scale=$(settings get global animator_duration_scale)"'
        ),
    }

    written: List[str] = []
    for filename, cmd in probes.items():
        try:
            out = _run_tv_py(base_dir, ip, [cmd], timeout=30)
            (backup_dir / filename).write_text(out, encoding="utf-8")
            written.append(filename)
        except Exception as exc:
            print(f"Warning: failed capturing {filename}: {exc}", file=sys.stderr)

    # Copy matching ~/.cleanyourtv/recovery-<ip>-*.json if present
    recovery_dir = Path.home() / ".cleanyourtv"
    if recovery_dir.is_dir():
        for rec in sorted(recovery_dir.glob(f"recovery-{ip}-*.json")):
            shutil.copy2(rec, backup_dir / rec.name)
            written.append(rec.name)

    payload = {
        "ok": len(written) > 0,
        "slug": args.slug,
        "ip": ip,
        "backup_dir": str(backup_dir),
        "files_written": written,
    }
    if args.json:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        print(f"Backup complete for '{args.slug}' ({ip}) -> {backup_dir}")
        for f in written:
            print(f"  - {f}")
    return 0 if written else 1


def cmd_animations(args: argparse.Namespace) -> int:
    """Read or set Android TV animation scales (0.5x recommended, 1.0x stock, 0.0x off)."""
    base_dir = resolve_path(args.base)
    if args.scale is not None:
        scale_val = f"{args.scale:g}"
        cmd = (
            f"settings put global window_animation_scale {scale_val}; "
            f"settings put global transition_animation_scale {scale_val}; "
            f"settings put global animator_duration_scale {scale_val}; "
            'echo "window=$(settings get global window_animation_scale)"; '
            'echo "transition=$(settings get global transition_animation_scale)"; '
            'echo "animator=$(settings get global animator_duration_scale)"'
        )
    else:
        cmd = (
            'echo "window=$(settings get global window_animation_scale)"; '
            'echo "transition=$(settings get global transition_animation_scale)"; '
            'echo "animator=$(settings get global animator_duration_scale)"'
        )
    try:
        raw = _run_tv_py(base_dir, args.ip, [cmd], timeout=20)
    except Exception as exc:
        print(json.dumps({"ok": False, "ip": args.ip, "error": str(exc)}, indent=2))
        return 1

    scales: Dict[str, str] = {}
    for line in raw.splitlines():
        if "=" in line:
            k, v = line.split("=", 1)
            scales[k.strip()] = v.strip()

    payload = {"ok": True, "ip": args.ip, "scales": scales}
    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        action = f"updated to {args.scale:g}x" if args.scale is not None else "current"
        print(f"Animation scales ({action}) on {args.ip}: "
              f"window={scales.get('window', '?')}, "
              f"transition={scales.get('transition', '?')}, "
              f"animator={scales.get('animator', '?')}")
    return 0


def cmd_screenshot(args: argparse.Namespace) -> int:
    """Capture a live ADB screenshot from the TV into installed/screenshots/."""
    base_dir = resolve_path(args.base)
    tvs_dir = resolve_path(args.tvs_dir)
    try:
        profile_dir, ip = _resolve_tv_ip(tvs_dir, args.slug, args.ip)
    except RuntimeError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    shots_dir = profile_dir / "installed/screenshots"
    shots_dir.mkdir(parents=True, exist_ok=True)
    safe_label = slugify(args.label) if args.label else "verify"
    filename = f"{safe_label}-{timestamp_slug()}.png"
    remote_path = f"/sdcard/{filename}"
    local_path = shots_dir / filename

    try:
        _run_tv_py(base_dir, ip, [f"screencap -p {remote_path}"], timeout=25)
        _run_tv_py(base_dir, ip, ["--pull", remote_path, str(local_path)], timeout=30)
    finally:
        try:
            _run_tv_py(base_dir, ip, [f"rm -f {remote_path}"], timeout=15)
        except Exception:
            pass

    if not local_path.is_file() or local_path.stat().st_size == 0:
        print(f"Error: screenshot pull failed ({local_path})", file=sys.stderr)
        return 1

    payload = {
        "ok": True,
        "slug": args.slug,
        "ip": ip,
        "path": str(local_path),
        "size_kb": round(local_path.stat().st_size / 1024, 1),
    }
    if args.json:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        print(f"Screenshot saved: {local_path} ({payload['size_kb']} KB)")
    return 0


def cmd_check_compat(args: argparse.Namespace) -> int:
    """Audit a connected TV over ADB for CleanYourTV v3.0.0 (2-in-1) compatibility & guardrails."""
    base_dir = resolve_path(args.base)
    if not (base_dir / "tools/tv.py").exists() or not find_venv_python(base_dir):
        print(json.dumps({"error": "CleanYourTV tools/tv.py or tools/venv missing; run check-deps first."}, indent=2))
        return 1

    probe_script = "; ".join([
        'echo "MFR=$(getprop ro.product.manufacturer)"',
        'echo "MODEL=$(getprop ro.product.model)"',
        'echo "SERIAL=$(getprop ro.serialno)"',
        'echo "REL=$(getprop ro.build.version.release)"',
        'echo "SDK=$(getprop ro.build.version.sdk)"',
        'echo "ABI=$(getprop ro.product.cpu.abi)"',
        'echo "PLATFORM=$(getprop ro.board.platform)"',
        'echo "LOW_RAM=$(getprop ro.config.low_ram)"',
        'echo "MEM_KB=$(awk \'/MemTotal/{print $2}\' /proc/meminfo 2>/dev/null)"',
        'echo "DATA_FREE_KB=$(df -k /data 2>/dev/null | tail -n 1 | awk \'{print $4}\')"',
        'echo "HOME=$(cmd package resolve-activity --brief -a android.intent.action.MAIN -c android.intent.category.HOME 2>/dev/null | tail -n 1)"',
        'echo "SETUPWRAITH=$(pm list packages -e com.google.android.tungsten.setupwraith 2>/dev/null | head -n 1)"',
        'echo "CAL_PROV=$(pm list packages -e com.android.providers.calendar 2>/dev/null | head -n 1)"',
        'echo "CAL_SYNC=$(pm list packages -e com.google.android.syncadapters.calendar 2>/dev/null | head -n 1)"',
        'echo "SOMNAMBULATOR=$(cmd package resolve-activity --brief com.android.systemui/.Somnambulator 2>/dev/null | tail -n 1)"',
        'echo "DREAMX=$(pm path com.google.android.apps.tv.dreamx 2>/dev/null | head -n 1)"',
        'echo "SCREENSAVER_EN=$(settings get secure screensaver_enabled 2>/dev/null)"',
        'echo "FEAT_BT=$(pm list features 2>/dev/null | grep -c android.hardware.bluetooth)"',
        'echo "FEAT_WIFI=$(pm list features 2>/dev/null | grep -c android.hardware.wifi)"',
        'echo "FEAT_TV=$(pm list features 2>/dev/null | grep -c android.software.live_tv)"',
        'echo "SETTINGS_ACT=$(cmd package resolve-activity --brief -a android.settings.SETTINGS 2>/dev/null | tail -n 1)"',
        'echo "TVHOME=$(pm path com.gathin.tvhome 2>/dev/null | head -n 1)"',
        'echo "TVHOME_VER=$(dumpsys package com.gathin.tvhome 2>/dev/null | grep -E "versionCode=|versionName=" | tr "\n" " ")"',
        'echo "ANIM_WIN=$(settings get global window_animation_scale 2>/dev/null)"',
        'echo "ANIM_TRN=$(settings get global transition_animation_scale 2>/dev/null)"',
        'echo "ANIM_DUR=$(settings get global animator_duration_scale 2>/dev/null)"',
    ])

    try:
        raw = _run_tv_py(base_dir, args.ip, [probe_script], timeout=30)
    except Exception as exc:
        print(json.dumps({"ok": False, "ip": args.ip, "error": str(exc)}, indent=2))
        return 1

    kv: Dict[str, str] = {}
    for line in raw.splitlines():
        if "=" in line:
            k, v = line.split("=", 1)
            kv[k.strip()] = v.strip()

    sdk = int(kv.get("SDK", "0") or 0)
    mem_mb = round(int(kv.get("MEM_KB", "0") or 0) / 1024) if kv.get("MEM_KB", "").isdigit() else None
    data_free_mb = round(int(kv.get("DATA_FREE_KB", "0") or 0) / 1024) if kv.get("DATA_FREE_KB", "").isdigit() else None
    low_ram = kv.get("LOW_RAM", "").lower() == "true" or (mem_mb is not None and mem_mb <= 1536)
    platform = kv.get("PLATFORM", "").lower()
    has_bt = kv.get("FEAT_BT", "0") != "0"
    has_wifi = kv.get("FEAT_WIFI", "0") != "0"
    has_live_tv = kv.get("FEAT_TV", "0") != "0"
    has_somnambulator = "Somnambulator" in kv.get("SOMNAMBULATOR", "")
    has_dreamx = kv.get("DREAMX", "").startswith("package:")
    has_std_settings = "/" in kv.get("SETTINGS_ACT", "")
    has_setupwraith = "setupwraith" in kv.get("SETUPWRAITH", "")
    has_cal_prov = "providers.calendar" in kv.get("CAL_PROV", "")
    has_cal_sync = "syncadapters.calendar" in kv.get("CAL_SYNC", "")
    tvhome_installed = kv.get("TVHOME", "").startswith("package:")
    tvhome_ver_raw = kv.get("TVHOME_VER", "")
    vc_match = re.search(r"versionCode=(\d+)", tvhome_ver_raw)
    vn_match = re.search(r"versionName=([^\s]+)", tvhome_ver_raw)
    installed_vc = int(vc_match.group(1)) if vc_match else None
    installed_vn = vn_match.group(1) if vn_match else None

    ed_cmp = compare_editions(base_dir)
    target_vc = ed_cmp.get("base_version_code") or ed_cmp.get("bundled_version_code") or 11

    checks = [
        {
            "feature": "Android SDK / APK 2-en-1 (minSdk 26)",
            "status": "ok" if sdk >= 26 else "unsupported",
            "detail": (
                f"Android {kv.get('REL', '?')} (SDK {sdk}, {kv.get('ABI', '?')}, platform={kv.get('PLATFORM', '?')}) — "
                f"{kv.get('MFR', '')} {kv.get('MODEL', '')}"
            ).strip(),
        },
        {
            "feature": "Memoria RAM & Perfil Backdrop (low_ram)",
            "status": "warn" if low_ram else "ok",
            "detail": (
                f"RAM={mem_mb or '?'} MB, low_ram={kv.get('LOW_RAM') or 'false'} -> "
                + (
                    "BackdropRendererView activará RGB_565 540p/720p automático; se recomienda Obsidiana/Carbón (0 KB RAM) o presets Nano Banana"
                    if low_ram
                    else "Soporte completo 1080p RGB_565, degradados interactivos y foto propia QR LAN"
                )
            ),
        },
        {
            "feature": "Almacenamiento libre en /data",
            "status": "warn" if (data_free_mb is not None and data_free_mb < 150) else "ok",
            "detail": f"{data_free_mb} MB libres" if data_free_mb is not None else "No reportado",
        },
        {
            "feature": "Stock Home / Versión de CleanYourTV",
            "status": "ok" if (not tvhome_installed or (installed_vc or 0) >= target_vc) else "warn",
            "detail": (
                f"Home actual: {kv.get('HOME') or 'desconocido'}; "
                + (
                    f"tvhome v{installed_vn or '?'} (vc {installed_vc or '?'}) — "
                    + ("actualizado" if (installed_vc or 0) >= target_vc else f"actualizable a vc {target_vc} (2-en-1 Clásica+Minimal)")
                    if tvhome_installed
                    else "com.gathin.tvhome aún no instalado"
                )
            ),
        },
        {
            "feature": "Trampa Google TV setupwraith",
            "status": "warn" if has_setupwraith else "ok",
            "detail": (
                "com.google.android.tungsten.setupwraith está HABILITADO: revisa si posee tu red Wi-Fi antes de deshabilitarlo (ver compatibility-and-debloat-guardrails.md)"
                if has_setupwraith
                else "setupwraith ausente o ya deshabilitado"
            ),
        },
        {
            "feature": "Modo Ambiente (Atrás en Inicio)",
            "status": "ok" if (has_somnambulator and has_dreamx) else ("warn" if has_somnambulator else "unsupported"),
            "detail": (
                f"Somnambulator={'sí' if has_somnambulator else 'no'}, dreamx={'sí' if has_dreamx else 'no'}, "
                f"screensaver_enabled={kv.get('SCREENSAVER_EN', '?')}"
            ),
        },
        {
            "feature": "Wi-Fi Popover",
            "status": "ok" if (has_wifi and sdk <= 28) else ("warn" if has_wifi else "unsupported"),
            "detail": (
                "SDK <= 28: conexión directa desde launcher"
                if sdk <= 28
                else "SDK >= 29: redes guardadas directas; redes nuevas hacen fallback a Ajustes de Wi-Fi"
            ),
        },
        {
            "feature": "Bluetooth Popover y Batería",
            "status": "ok" if has_bt else "unsupported",
            "detail": (
                f"Bluetooth presente; permiso {'BLUETOOTH_CONNECT (SDK 31+)' if sdk >= 31 else 'BLUETOOTH+ADMIN (SDK <= 30)'}; "
                "perfiles A2DP/HEADSET/HID_HOST + Desvincular"
            ),
        },
        {
            "feature": "Entradas HDMI (TvInputManager)",
            "status": "ok" if has_live_tv else "warn",
            "detail": (
                "Live TV / entradas HDMI soportadas"
                if has_live_tv
                else "TV Box/Stick sin android.software.live_tv (se ocultan entradas HDMI automáticamente)"
            ),
        },
        {
            "feature": "Google Calendar Nativo (Cuenta Google del TV)",
            "status": "ok" if (has_cal_prov and has_cal_sync) else ("warn" if has_cal_prov else "unsupported"),
            "detail": (
                "CalendarProvider y GoogleCalendarSyncAdapter habilitados: lectura automática de todos tus calendarios con colores reales (sin QR ni iCal)"
                if (has_cal_prov and has_cal_sync)
                else f"providers.calendar={'sí' if has_cal_prov else 'no'}, syncadapters.calendar={'sí' if has_cal_sync else 'no'} (no deshabilitar en debloat; fallback opcional vía Apps Script/.ics)"
            ),
        },
        {
            "feature": "GPU / Animaciones y Subida de Foto QR LAN",
            "status": "warn" if "mt5895" in platform else "ok",
            "detail": (
                f"Escalas actuales: win={kv.get('ANIM_WIN', '?')}, trn={kv.get('ANIM_TRN', '?')}, dur={kv.get('ANIM_DUR', '?')}; "
                f"QR Foto de Fondo (puerto 8765): {'listo' if has_wifi else 'requiere red LAN'}"
                + ("; chipset MT5895 detectado -> usa --reduced-motion" if "mt5895" in platform else "")
            ),
        },
        {
            "feature": "Ajustes del Sistema",
            "status": "ok" if has_std_settings else "warn",
            "detail": f"Intent estándar: {kv.get('SETTINGS_ACT') or 'no resuelve (usará fallback Xiaomi/OEM)'}",
        },
    ]

    report = {
        "ok": True,
        "ip": args.ip,
        "device": {
            "manufacturer": kv.get("MFR", ""),
            "model": kv.get("MODEL", ""),
            "serial": kv.get("SERIAL", ""),
            "android_release": kv.get("REL", ""),
            "sdk": sdk,
            "abi": kv.get("ABI", ""),
            "platform": kv.get("PLATFORM", ""),
            "ram_mb": mem_mb,
            "low_ram": low_ram,
            "data_free_mb": data_free_mb,
            "setupwraith_enabled": has_setupwraith,
            "calendar_provider_enabled": has_cal_prov,
            "calendar_sync_enabled": has_cal_sync,
            "tvhome_installed": tvhome_installed,
            "tvhome_version_name": installed_vn,
            "tvhome_version_code": installed_vc,
            "animation_scales": {
                "window": kv.get("ANIM_WIN", ""),
                "transition": kv.get("ANIM_TRN", ""),
                "animator": kv.get("ANIM_DUR", ""),
            },
        },
        "checks": checks,
    }

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        icons = {"ok": "✅", "warn": "⚠️", "unsupported": "❌"}
        print(
            f"Compatibilidad CleanYourTV v3.0.0 — {report['device']['manufacturer']} {report['device']['model']} "
            f"(Android {report['device']['android_release']} / SDK {sdk} / RAM {mem_mb or '?'} MB) [{args.ip}]"
        )
        for c in checks:
            print(f"  {icons[c['status']]} {c['feature']}: {c['detail']}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    """Build the CLI argument parser for tv_manager.py v3.0.0."""
    parser = argparse.ArgumentParser(
        prog="tv_manager.py",
        description="Manage isolated per-TV CleanYourTV v3.0.0 (2-in-1 Classic + Minimal) profiles & edition sync.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # 1. check-deps
    p_check = subparsers.add_parser("check-deps", help="Verify CleanYourTV base repo, toolchains, and v3.0.0 sync.")
    p_check.add_argument("--base", default=DEFAULT_BASE_DIR, help=f"CleanYourTV base repo (default: {DEFAULT_BASE_DIR})")
    p_check.add_argument("--json", action="store_true", help="Output dependency status as JSON.")
    p_check.set_defaults(func=cmd_check_deps)

    # 2. editions
    p_ed = subparsers.add_parser("editions", help="Show bundled & local 2-in-1 Edition metadata (Classic & Minimal).")
    p_ed.add_argument("--base", default=DEFAULT_BASE_DIR, help=f"CleanYourTV base repo (default: {DEFAULT_BASE_DIR})")
    p_ed.add_argument("--json", action="store_true", help="Output edition metadata as JSON.")
    p_ed.set_defaults(func=cmd_editions)

    # 3. export-local
    p_exp = subparsers.add_parser(
        "export-local",
        help="Sync local CleanYourTV Personal Edition improvements into skill resources/ with SHA-256 manifest.",
    )
    p_exp.add_argument("--base", default=DEFAULT_BASE_DIR, help=f"Local CleanYourTV base repo (default: {DEFAULT_BASE_DIR})")
    p_exp.add_argument("--resources", default=str(RESOURCES_DIR), help=f"Destination resources dir (default: {RESOURCES_DIR})")
    p_exp.add_argument("--dry-run", action="store_true", help="Audit & preview without modifying resources/.")
    p_exp.add_argument("--json", action="store_true", help="Output export report as JSON.")
    p_exp.set_defaults(func=cmd_export_local)

    # 4. apply-edition
    p_app = subparsers.add_parser(
        "apply-edition",
        help="Install or update a CleanYourTV base repo with the bundled v3.0.0 2-in-1 Personal Edition.",
    )
    p_app.add_argument("--target", default=DEFAULT_BASE_DIR, help=f"Target CleanYourTV dir (default: {DEFAULT_BASE_DIR})")
    p_app.add_argument("--resources", default=str(RESOURCES_DIR), help=f"Source resources dir (default: {RESOURCES_DIR})")
    p_app.add_argument("--clone-upstream", action="store_true", help="Clone Gathin23/cleanyourtv if --target does not exist.")
    p_app.add_argument("--pin-commit", action="store_true", help="Checkout manifest base_upstream_commit after cloning.")
    p_app.add_argument("--verify-only", action="store_true", help="Verify SHA-256 and diff against target without writing.")
    p_app.add_argument("--dry-run", action="store_true", help="Preview changes without modifying target.")
    p_app.add_argument("--json", action="store_true", help="Output apply report as JSON.")
    p_app.set_defaults(func=cmd_apply_edition)

    # 5. list
    p_list = subparsers.add_parser("list", help="List all TV profiles in TVS_DIR with edition & core version.")
    p_list.add_argument("--tvs-dir", default=DEFAULT_TVS_DIR, help=f"Directory with TV profiles (default: {DEFAULT_TVS_DIR})")
    p_list.add_argument("--json", action="store_true", help="Output profiles as JSON.")
    p_list.set_defaults(func=cmd_list)

    # 6. find
    p_find = subparsers.add_parser("find", help="Find existing TV profile(s) by serial (primary) or IP.")
    p_find.add_argument("--ip", help="TV IP address (secondary match).")
    p_find.add_argument("--serial", help="TV ADB serial (primary match).")
    p_find.add_argument("--tvs-dir", default=DEFAULT_TVS_DIR, help=f"Directory with TV profiles (default: {DEFAULT_TVS_DIR})")
    p_find.set_defaults(func=cmd_find)

    # 7. create
    p_create = subparsers.add_parser("create", help="Create a new isolated per-TV profile directory (v3.0.0 2-in-1).")
    p_create.add_argument("--name", required=True, help="Human-readable TV name.")
    p_create.add_argument("--edition", choices=VALID_EDITIONS, default="classic", help="Initial UI style (classic | minimal).")
    p_create.add_argument("--ip", default="", help="TV IP address.")
    p_create.add_argument("--brand", default="", help="TV brand.")
    p_create.add_argument("--model", default="", help="TV model.")
    p_create.add_argument("--serial", default="", help="TV ADB serial.")
    p_create.add_argument("--live-tv-pkg", default=None, help="Override live_tv_package in config.xml.")
    p_create.add_argument("--columns", type=int, choices=(4, 5, 6, 7), default=None, help="Initial apps per row (4..7).")
    p_create.add_argument("--greeting", default=None, help="Optional greeting_name in config.xml.")
    p_create.add_argument("--calendar-url", default=None, help="Optional Google Calendar URL (Apps Script JSON or .ics).")
    p_create.add_argument("--reduced-motion", action="store_true", help="Enable reduced_motion=true (recommended for MT5895).")
    p_create.add_argument("--base", default=DEFAULT_BASE_DIR, help=f"CleanYourTV base repo (default: {DEFAULT_BASE_DIR})")
    p_create.add_argument("--tvs-dir", default=DEFAULT_TVS_DIR, help=f"Directory with TV profiles (default: {DEFAULT_TVS_DIR})")
    p_create.set_defaults(func=cmd_create)

    # 8. configure
    p_cfg = subparsers.add_parser("configure", help="Safely update config.xml for an existing isolated TV.")
    p_cfg.add_argument("--slug", required=True, help="TV profile slug.")
    p_cfg.add_argument("--edition", choices=VALID_EDITIONS, default=None, help="Set default_ui_edition (classic | minimal).")
    p_cfg.add_argument("--columns", type=int, choices=(4, 5, 6, 7), default=None, help="Apps per row (4..7).")
    p_cfg.add_argument("--rows-below-dock", type=int, choices=(0, 1, 2, 3), default=None, help="Grid rows visible under dock (0..3).")
    p_cfg.add_argument("--live-tv-pkg", default=None, help="Set live_tv_package.")
    p_cfg.add_argument("--greeting", default=None, help="Set greeting_name.")
    p_cfg.add_argument("--calendar-url", default=None, help="Set calendar_url (Apps Script JSON or .ics).")
    p_cfg.add_argument("--reduced-motion", type=parse_bool_flag, default=None, help="Set reduced_motion (true|false).")
    p_cfg.add_argument("--show-stats", type=parse_bool_flag, default=None, help="Set show_stats (true|false).")
    p_cfg.add_argument("--cinematic-home", type=parse_bool_flag, default=None, help="Set cinematic_home (true|false).")
    p_cfg.add_argument("--show-input-tiles", type=parse_bool_flag, default=None, help="Set show_input_tiles (true|false).")
    p_cfg.add_argument("--app-library", type=parse_bool_flag, default=None, help="Set app_library (true|false).")
    p_cfg.add_argument("--tvs-dir", default=DEFAULT_TVS_DIR, help=f"Directory with TV profiles (default: {DEFAULT_TVS_DIR})")
    p_cfg.set_defaults(func=cmd_configure)

    # 9. sync-tv
    p_sync = subparsers.add_parser(
        "sync-tv",
        help="Upgrade an existing TV's installed/ folder to the latest BASE_DIR code while preserving config.xml & debloat.txt.",
    )
    p_sync.add_argument("--slug", required=True, help="TV profile slug.")
    p_sync.add_argument("--edition", choices=VALID_EDITIONS, default=None, help="Optionally set default_ui_edition during sync.")
    p_sync.add_argument("--base", default=DEFAULT_BASE_DIR, help=f"CleanYourTV base repo (default: {DEFAULT_BASE_DIR})")
    p_sync.add_argument("--tvs-dir", default=DEFAULT_TVS_DIR, help=f"Directory with TV profiles (default: {DEFAULT_TVS_DIR})")
    p_sync.add_argument("--dry-run", action="store_true", help="Preview upgrade without modifying files.")
    p_sync.add_argument("--json", action="store_true", help="Output sync report as JSON.")
    p_sync.set_defaults(func=cmd_sync_tv)

    # 10. backup
    p_bak = subparsers.add_parser("backup", help="Capture TV getprop, packages, settings, and recovery into backup/.")
    p_bak.add_argument("--slug", required=True, help="TV profile slug.")
    p_bak.add_argument("--ip", default=None, help="Override TV IP address.")
    p_bak.add_argument("--base", default=DEFAULT_BASE_DIR, help=f"CleanYourTV base repo (default: {DEFAULT_BASE_DIR})")
    p_bak.add_argument("--tvs-dir", default=DEFAULT_TVS_DIR, help=f"Directory with TV profiles (default: {DEFAULT_TVS_DIR})")
    p_bak.add_argument("--json", action="store_true", help="Output backup summary as JSON.")
    p_bak.set_defaults(func=cmd_backup)

    # 11. animations
    p_anim = subparsers.add_parser("animations", help="Read or adjust TV global animation scales (0.5x recommended).")
    p_anim.add_argument("--ip", required=True, help="TV IP address.")
    p_anim.add_argument("--scale", type=float, default=None, help="Target scale (e.g. 0.5, 0.0, 1.0). Omit to only read.")
    p_anim.add_argument("--base", default=DEFAULT_BASE_DIR, help=f"CleanYourTV base repo (default: {DEFAULT_BASE_DIR})")
    p_anim.add_argument("--json", action="store_true", help="Output scales as JSON.")
    p_anim.set_defaults(func=cmd_animations)

    # 12. screenshot
    p_shot = subparsers.add_parser("screenshot", help="Take an ADB screenshot and pull it into installed/screenshots/.")
    p_shot.add_argument("--slug", required=True, help="TV profile slug.")
    p_shot.add_argument("--ip", default=None, help="Override TV IP address.")
    p_shot.add_argument("--label", default="verify", help="Filename prefix (e.g. before, classic, minimal).")
    p_shot.add_argument("--base", default=DEFAULT_BASE_DIR, help=f"CleanYourTV base repo (default: {DEFAULT_BASE_DIR})")
    p_shot.add_argument("--tvs-dir", default=DEFAULT_TVS_DIR, help=f"Directory with TV profiles (default: {DEFAULT_TVS_DIR})")
    p_shot.add_argument("--json", action="store_true", help="Output screenshot metadata as JSON.")
    p_shot.set_defaults(func=cmd_screenshot)

    # 13. update
    p_upd = subparsers.add_parser("update", help="Update metadata in an existing tv-profile.json.")
    p_upd.add_argument("--slug", required=True, help="TV profile slug.")
    p_upd.add_argument("--ip", help="Updated TV IP address.")
    p_upd.add_argument("--brand", help="Updated TV brand.")
    p_upd.add_argument("--model", help="Updated TV model.")
    p_upd.add_argument("--serial", help="Updated TV ADB serial.")
    p_upd.add_argument("--edition", choices=VALID_EDITIONS, help="Updated default UI edition.")
    p_upd.add_argument("--core-version", help="Updated core version string.")
    p_upd.add_argument("--note", help="Updated notes.")
    p_upd.add_argument("--tvs-dir", default=DEFAULT_TVS_DIR, help=f"Directory with TV profiles (default: {DEFAULT_TVS_DIR})")
    p_upd.set_defaults(func=cmd_update)

    # 14. check-compat
    p_compat = subparsers.add_parser(
        "check-compat",
        help="Probe a connected TV over ADB for CleanYourTV v3.0.0 compatibility, low_ram, CalendarContract & setupwraith.",
    )
    p_compat.add_argument("--ip", required=True, help="TV IP address.")
    p_compat.add_argument("--base", default=DEFAULT_BASE_DIR, help=f"CleanYourTV base repo (default: {DEFAULT_BASE_DIR})")
    p_compat.add_argument("--json", action="store_true", help="Output compatibility report as JSON.")
    p_compat.set_defaults(func=cmd_check_compat)

    return parser


def main(argv: Optional[List[str]] = None) -> int:
    """Entry point for tv_manager.py."""
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
