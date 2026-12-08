#!/usr/bin/env python3
"""Health check for the 3-pillar Video Sound Engineering stack (agent-agnostic):
  1. System tools: Python 3.10+, FFmpeg/ffprobe (ebur128, drawtext, rubberband), Node/uv/git
  2. Openverse Audio API (optional live connectivity check with --check-network)
  3. Clipwing Real SFX skill (Antigravity, Claude Code, Codex, .agents, or sibling dir)
  4. Leonxlnx/earshot (CLI/uv/venv, listening models cache, MCP config for Antigravity/Claude/Codex/Cursor)

Uses Python 3 stdlib only.
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path
from typing import Any

SKILL_DIR = Path(__file__).resolve().parent.parent
OPENVERSE_STATS_URL = "https://api.openverse.org/v1/audio/stats/"
USER_AGENT = "AntigravityVideoSFX-Doctor/1.0"


def run_cmd(cmd: list[str], timeout: int = 10) -> tuple[int, str]:
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        out = (proc.stdout or "") + ("\n" + proc.stderr if proc.stderr else "")
        return proc.returncode, out.strip()
    except Exception as exc:
        return 1, str(exc)


def check_ffmpeg() -> dict[str, Any]:
    ff = shutil.which("ffmpeg")
    fp = shutil.which("ffprobe")
    info: dict[str, Any] = {
        "ffmpeg": ff,
        "ffprobe": fp,
        "version": None,
        "filters": {"ebur128": False, "drawtext": False, "rubberband": False},
    }
    if ff:
        code, out = run_cmd([ff, "-version"])
        if code == 0 and out:
            info["version"] = out.splitlines()[0]
        code, fout = run_cmd([ff, "-filters"])
        if code == 0:
            for flt in ("ebur128", "drawtext", "rubberband"):
                info["filters"][flt] = f" {flt} " in fout or f"\t{flt} " in fout
    return info


def check_openverse(check_network: bool) -> dict[str, Any]:
    if not check_network:
        return {"checked": False, "status": "skipped (run with --check-network to test live API)"}
    try:
        req = urllib.request.Request(OPENVERSE_STATS_URL, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(req, timeout=15) as resp:
            stats = json.loads(resp.read().decode("utf-8"))
        total = sum(int(s.get("media_count") or 0) for s in stats if isinstance(s, dict))
        sources = {s.get("source_name"): s.get("media_count") for s in stats if isinstance(s, dict)}
        return {"checked": True, "ok": True, "total_audio": total, "sources": sources}
    except Exception as exc:
        return {"checked": True, "ok": False, "error": str(exc)}


def check_real_sfx(custom_dir: str | None) -> dict[str, Any]:
    candidates: list[Path] = []
    if custom_dir:
        candidates.append(Path(custom_dir).expanduser())
    home = Path.home()
    candidates.extend(
        [
            SKILL_DIR.parent / "real-sfx",
            home / ".gemini/config/skills/real-sfx",
            home / ".claude/skills/real-sfx",
            home / ".codex/skills/real-sfx",
            home / ".agents/skills/real-sfx",
        ]
    )

    found: Path | None = None
    for c in candidates:
        if (c / "SKILL.md").is_file() and (c / "scripts/mix.py").is_file():
            found = c.resolve()
            break

    if not found:
        return {"installed": False, "path": None}

    cfg_path = found / "config.json"
    info: dict[str, Any] = {
        "installed": True,
        "path": str(found),
        "config_exists": cfg_path.is_file(),
        "libraries": [],
        "index_sounds": 0,
        "uisfx_ready": False,
    }
    if cfg_path.is_file():
        try:
            cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
            for lib in cfg.get("libraries", []):
                lp = Path(lib.get("path", ""))
                info["libraries"].append(
                    {
                        "name": lib.get("name"),
                        "tier": lib.get("tier", "main"),
                        "path": str(lp),
                        "exists": lp.is_dir(),
                    }
                )
            idx_rel = cfg.get("index_path", "library_index.json")
            idx_path = Path(idx_rel) if Path(idx_rel).is_absolute() else (found / idx_rel)
            if idx_path.is_file():
                idx_data = json.loads(idx_path.read_text(encoding="utf-8"))
                info["index_sounds"] = int(idx_data.get("count") or 0)
            ui_rel = (cfg.get("uisfx") or {}).get("path", "vendor/node_modules/uisfx")
            ui_path = Path(ui_rel) if Path(ui_rel).is_absolute() else (found / ui_rel)
            info["uisfx_ready"] = (ui_path / "manifest.json").is_file()
        except Exception as exc:
            info["config_error"] = str(exc)
    return info


def check_earshot() -> dict[str, Any]:
    home = Path.home()
    exe = shutil.which("earshot")
    if not exe:
        for cand in (
            home / ".local/bin/earshot",
            home / ".local/bin/earshot.exe",
            home / ".local/share/earshot-venv/bin/earshot",
            home / ".local/share/earshot-venv/Scripts/earshot.exe",
        ):
            if cand.is_file():
                exe = str(cand)
                break

    info: dict[str, Any] = {
        "installed": bool(exe),
        "binary": exe,
        "models_cache_dir": None,
        "models_cached": False,
        "mcp_clients": [],
    }

    cache_root = Path(os.environ.get("EARSHOT_HOME", str(home / ".cache/earshot"))) / "hf"
    info["models_cache_dir"] = str(cache_root)
    if cache_root.is_dir():
        has_clap = any("clap" in p.name.lower() for p in cache_root.rglob("*"))
        has_ast = any("ast" in p.name.lower() for p in cache_root.rglob("*"))
        info["models_cached"] = has_clap and has_ast

    json_mcp_files = [
        ("antigravity", home / ".gemini/config/mcp_config.json"),
        ("antigravity-alt", home / ".gemini/antigravity/mcp_config.json"),
        ("claude-code", home / ".claude.json"),
        ("cursor", home / ".cursor/mcp.json"),
    ]
    for label, mcp_path in json_mcp_files:
        if mcp_path.is_file():
            try:
                data = json.loads(mcp_path.read_text(encoding="utf-8"))
                servers = data.get("mcpServers") or {}
                if "earshot" in servers:
                    info["mcp_clients"].append(f"{label} ({mcp_path})")
            except Exception:
                pass

    codex_toml = home / ".codex/config.toml"
    if codex_toml.is_file():
        try:
            if "[mcp_servers.earshot]" in codex_toml.read_text(encoding="utf-8"):
                info["mcp_clients"].append(f"codex ({codex_toml})")
        except Exception:
            pass

    info["mcp_configured"] = bool(info["mcp_clients"])
    return info


def main() -> int:
    ap = argparse.ArgumentParser(description="Check installation status of Openverse, Real SFX, and earshot.")
    ap.add_argument("--check-network", action="store_true", help="Test live HTTPS connectivity to Openverse Audio API")
    ap.add_argument("--real-sfx-dir", default=None, help="Custom path to Clipwing real-sfx folder")
    ap.add_argument("--json", action="store_true", help="Output JSON report")
    args = ap.parse_args()

    py_ver = sys.version_info
    report: dict[str, Any] = {
        "os": platform.system(),
        "skill_dir": str(SKILL_DIR),
        "python": {
            "version": f"{py_ver.major}.{py_ver.minor}.{py_ver.micro}",
            "executable": sys.executable,
            "ok_for_real_sfx": (py_ver.major, py_ver.minor) >= (3, 9),
            "ok_for_earshot": (py_ver.major, py_ver.minor) >= (3, 10),
        },
        "tools": {
            "uv": shutil.which("uv"),
            "node": shutil.which("node"),
            "git": shutil.which("git"),
        },
        "ffmpeg": check_ffmpeg(),
        "openverse": check_openverse(args.check_network),
        "real_sfx": check_real_sfx(args.real_sfx_dir),
        "earshot": check_earshot(),
    }

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0

    installer = SKILL_DIR / "scripts/install_audio_stack.py"
    print("=== Video Edit Sound Effects Stack Doctor ===")
    print(f"OS:       {report['os']}")
    print(f"SkillDir: {report['skill_dir']}")
    print(
        f"Python:   {report['python']['version']} ({report['python']['executable']}) "
        f"[Real SFX: {'OK' if report['python']['ok_for_real_sfx'] else 'NEED 3.9+'} | "
        f"earshot: {'OK' if report['python']['ok_for_earshot'] else 'use uv --python 3.12'}]"
    )
    print(
        f"Helpers:  uv={'OK' if report['tools']['uv'] else 'missing'} | "
        f"node={'OK' if report['tools']['node'] else 'missing (optional)'} | "
        f"git={'OK' if report['tools']['git'] else 'missing'}"
    )

    ff = report["ffmpeg"]
    flt = ff["filters"]
    print(
        f"FFmpeg:   {'OK' if ff['ffmpeg'] and ff['ffprobe'] else 'MISSING'} "
        f"(ebur128={'OK' if flt['ebur128'] else 'NO'}, "
        f"drawtext={'OK' if flt['drawtext'] else 'NO'}, "
        f"rubberband={'OK' if flt['rubberband'] else 'NO'})"
    )
    if report["os"] == "Darwin" and (not flt["drawtext"] or not flt["rubberband"]):
        print("  -> Optional macOS tip (for rubberband pitch-shift): brew install ffmpeg-full")

    ov = report["openverse"]
    if not ov["checked"]:
        print(f"1. Openverse: ready (zero-install API; {ov['status']})")
    elif ov["ok"]:
        print(f"1. Openverse: OK ({ov['total_audio']:,} total audio files indexed across {len(ov['sources'])} sources)")
    else:
        print(f"1. Openverse: ERROR ({ov['error']})")

    rs = report["real_sfx"]
    if rs["installed"]:
        print(
            f"2. Real SFX:  INSTALLED at {rs['path']} "
            f"(libraries={len(rs['libraries'])}, indexed={rs['index_sounds']}, uisfx={'OK' if rs['uisfx_ready'] else 'NO'})"
        )
    else:
        print("2. Real SFX:  NOT INSTALLED")

    ea = report["earshot"]
    if ea["installed"]:
        mcp_str = ", ".join(ea["mcp_clients"]) if ea["mcp_clients"] else "not configured"
        print(
            f"3. earshot:   INSTALLED at {ea['binary']} "
            f"(models_cached={'OK' if ea['models_cached'] else 'NO -> run: earshot doctor --fetch'}, "
            f"mcp={mcp_str})"
        )
    else:
        print("3. earshot:   NOT INSTALLED (remember: NEVER pip install earshot from PyPI!)")

    if not rs["installed"] or not ea["installed"] or not ea["models_cached"] or not ea["mcp_configured"]:
        print(f"\nOne-command automated setup:\n  python3 \"{installer}\" --all")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
