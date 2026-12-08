#!/usr/bin/env python3
"""Universal, cross-platform, agent-agnostic installer for the 3-pillar Video Sound Engineering stack:
  1. Openverse Audio API starter pack (CC0 SFX + Real SFX catalog.csv + CREDITS.md)
  2. Clipwing Real SFX skill (installed alongside this skill + connected to Openverse + 78 uisfx cues + indexed)
  3. Leonxlnx/earshot (from GitHub, NEVER PyPI! + CPU listening models CLAP/AST + MCP registration)

Supports Antigravity, Claude Code, OpenAI Codex CLI, Cursor, and generic .mcp.json clients on macOS, Linux, and Windows.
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
import tempfile
from pathlib import Path
from typing import Any

SKILL_DIR = Path(__file__).resolve().parent.parent
SKILLS_PARENT_DIR = SKILL_DIR.parent
OPENVERSE_SCRIPT = SKILL_DIR / "scripts/openverse_fetch.py"
CLIPWING_REPO = "https://github.com/Clipwing/skills.git"
EARSHOT_SPEC = "earshot[listen,mcp,images] @ git+https://github.com/Leonxlnx/earshot"


def run(cmd: list[str], cwd: Path | None = None, dry_run: bool = False, env: dict[str, str] | None = None) -> int:
    rendered = " ".join(f'"{c}"' if " " in c else c for c in cmd)
    prefix = "[dry-run] " if dry_run else "[run] "
    loc = f" (cwd={cwd})" if cwd else ""
    print(f"{prefix}{rendered}{loc}", flush=True)
    if dry_run:
        return 0
    proc = subprocess.run(cmd, cwd=str(cwd) if cwd else None, env=env)
    return proc.returncode


def find_earshot_binary() -> Path | None:
    exe = shutil.which("earshot")
    if exe:
        return Path(exe).resolve()
    home = Path.home()
    candidates = [
        home / ".local/bin/earshot",
        home / ".local/bin/earshot.exe",
        home / ".local/share/earshot-venv/bin/earshot",
        home / ".local/share/earshot-venv/Scripts/earshot.exe",
    ]
    for c in candidates:
        if c.is_file():
            return c.resolve()
    return None


def install_openverse_starter(sfx_dir: Path, dry_run: bool) -> bool:
    print(f"\n=== [1/4] Openverse CC0 Starter Pack -> {sfx_dir} ===", flush=True)
    cmd = [sys.executable, str(OPENVERSE_SCRIPT), "--pack-starter", "--out", str(sfx_dir)]
    rc = run(cmd, dry_run=dry_run)
    if rc != 0:
        print(f"WARN: openverse_fetch.py exited with code {rc} (partial downloads may still be usable).", file=sys.stderr)
    return rc in (0, 2)


def install_real_sfx(target_dir: Path, sfx_dir: Path, dry_run: bool) -> bool:
    print(f"\n=== [2/4] Clipwing Real SFX -> {target_dir} ===", flush=True)
    if not shutil.which("git"):
        print("ERROR: git is required to clone Clipwing/skills.", file=sys.stderr)
        return False

    if (target_dir / "SKILL.md").is_file() and (target_dir / "scripts/setup.py").is_file():
        print(f"Real SFX already present at {target_dir}; skipping git clone.", flush=True)
    else:
        if dry_run:
            print(f"[dry-run] git clone --depth 1 {CLIPWING_REPO} <tmp> && copy skills/real-sfx -> {target_dir}")
        else:
            with tempfile.TemporaryDirectory(prefix="clipwing-skills-") as tmp:
                tmp_repo = Path(tmp) / "repo"
                rc = run(["git", "clone", "--depth", "1", CLIPWING_REPO, str(tmp_repo)])
                if rc != 0:
                    print("ERROR: Failed to clone Clipwing/skills.", file=sys.stderr)
                    return False
                src = tmp_repo / "skills/real-sfx"
                if not src.is_dir():
                    print(f"ERROR: skills/real-sfx not found in cloned repo.", file=sys.stderr)
                    return False
                target_dir.parent.mkdir(parents=True, exist_ok=True)
                if target_dir.exists():
                    shutil.rmtree(target_dir)
                shutil.copytree(src, target_dir)
                print(f"Copied Real SFX into {target_dir}", flush=True)

    setup_py = target_dir / "scripts/setup.py"
    cfg_json = target_dir / "config.json"

    # Decide whether to run init or add-library
    has_openverse = False
    if cfg_json.is_file() and not dry_run:
        try:
            cfg = json.loads(cfg_json.read_text(encoding="utf-8"))
            has_openverse = any(
                lib.get("name") == "openverse" or Path(lib.get("path", "")).resolve() == sfx_dir.resolve()
                for lib in cfg.get("libraries", [])
            )
        except Exception:
            has_openverse = False

    if not cfg_json.is_file():
        init_cmd = [sys.executable, str(setup_py), "init", "--uisfx", "--index"]
        if sfx_dir.is_dir() or dry_run:
            init_cmd = [
                sys.executable,
                str(setup_py),
                "init",
                "--library",
                f"openverse={sfx_dir}",
                "--uisfx",
                "--index",
            ]
        rc = run(init_cmd, cwd=target_dir, dry_run=dry_run)
        if rc != 0:
            return False
    else:
        if (sfx_dir.is_dir() or dry_run) and not has_openverse:
            rc = run(
                [sys.executable, str(setup_py), "add-library", "openverse", str(sfx_dir), "--tier", "main", "--index"],
                cwd=target_dir,
                dry_run=dry_run,
            )
            if rc != 0:
                return False
        else:
            rc = run([sys.executable, str(target_dir / "scripts/build_index.py")], cwd=target_dir, dry_run=dry_run)
            if rc != 0:
                return False

    run([sys.executable, str(setup_py), "check"], cwd=target_dir, dry_run=dry_run)
    return True


def install_earshot(skip_models: bool, dry_run: bool) -> Path | None:
    print("\n=== [3/4] Leonxlnx/earshot (from GitHub, CPU-only) ===", flush=True)
    uv_bin = shutil.which("uv")
    existing = find_earshot_binary()

    if existing:
        print(f"earshot binary already found at {existing}; skipping package install.", flush=True)
        earshot_bin = existing
    elif uv_bin:
        rc = run(
            [uv_bin, "tool", "install", "--python", "3.12", EARSHOT_SPEC],
            dry_run=dry_run,
        )
        if rc != 0:
            print("ERROR: uv tool install for earshot failed.", file=sys.stderr)
            return None
        earshot_bin = find_earshot_binary() or (Path.home() / ".local/bin/earshot")
    else:
        if sys.version_info < (3, 10):
            print(
                f"ERROR: Python {sys.version_info.major}.{sys.version_info.minor} detected and 'uv' is not installed. "
                "earshot requires Python 3.10+ (install uv: https://docs.astral.sh/uv/getting-started/installation/ "
                "or install Python 3.12+).",
                file=sys.stderr,
            )
            return None
        venv_dir = Path.home() / ".local/share/earshot-venv"
        py_in_venv = venv_dir / ("Scripts/python.exe" if platform.system() == "Windows" else "bin/python")
        earshot_bin = venv_dir / ("Scripts/earshot.exe" if platform.system() == "Windows" else "bin/earshot")
        if not py_in_venv.is_file():
            if run([sys.executable, "-m", "venv", str(venv_dir)], dry_run=dry_run) != 0:
                return None
        if run([str(py_in_venv), "-m", "pip", "install", "torch", "--index-url", "https://download.pytorch.org/whl/cpu"], dry_run=dry_run) != 0:
            return None
        if run([str(py_in_venv), "-m", "pip", "install", EARSHOT_SPEC], dry_run=dry_run) != 0:
            return None

    if not skip_models:
        rc = run([str(earshot_bin), "doctor", "--fetch"], dry_run=dry_run)
        if rc != 0:
            print("WARN: earshot doctor --fetch returned non-zero; run it again once online.", file=sys.stderr)
    else:
        print("Skipping model download (--skip-models). Listening commands will fetch models on first use.", flush=True)

    return earshot_bin


def merge_json_mcp(config_path: Path, entry: dict[str, Any], dry_run: bool) -> bool:
    if dry_run:
        print(f"[dry-run] Merge mcpServers.earshot into {config_path}: {json.dumps(entry)}")
        return True
    data: dict[str, Any] = {}
    if config_path.is_file():
        try:
            data = json.loads(config_path.read_text(encoding="utf-8"))
        except Exception as exc:
            print(f"ERROR: Could not parse existing JSON at {config_path}: {exc}", file=sys.stderr)
            return False
    if not isinstance(data.get("mcpServers"), dict):
        data["mcpServers"] = {}
    data["mcpServers"]["earshot"] = entry
    config_path.parent.mkdir(parents=True, exist_ok=True)
    config_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Registered earshot MCP server in {config_path}", flush=True)
    return True


def merge_codex_toml_mcp(config_path: Path, command: str, args: list[str], threads: int, dry_run: bool) -> bool:
    block = (
        "\n[mcp_servers.earshot]\n"
        f'command = "{command}"\n'
        f"args = {json.dumps(args)}\n"
        f'env = {{ EARSHOT_THREADS = "{threads}" }}\n'
    )
    if dry_run:
        print(f"[dry-run] Append [mcp_servers.earshot] to {config_path}:\n{block}")
        return True
    existing = config_path.read_text(encoding="utf-8") if config_path.is_file() else ""
    if "[mcp_servers.earshot]" in existing:
        print(f"[mcp_servers.earshot] already exists in {config_path}; skipping overwrite.", flush=True)
        return True
    config_path.parent.mkdir(parents=True, exist_ok=True)
    config_path.write_text(existing.rstrip() + "\n" + block, encoding="utf-8")
    print(f"Registered earshot MCP server in {config_path}", flush=True)
    return True


def configure_mcp(mode: str, earshot_bin: Path | None, threads: int, dry_run: bool) -> None:
    print(f"\n=== [4/4] MCP Configuration (mode={mode}) ===", flush=True)
    if mode == "none":
        print("Skipped MCP configuration (--configure-mcp none).")
        return
    if not earshot_bin:
        print("WARN: earshot binary not found; cannot register MCP server.", file=sys.stderr)
        return

    home = Path.home()
    entry = {
        "command": str(earshot_bin),
        "args": ["mcp"],
        "env": {"EARSHOT_THREADS": str(threads)},
    }

    targets: list[str] = []
    if mode == "auto":
        if (home / ".gemini/config").is_dir():
            targets.append("antigravity")
        if shutil.which("claude") or (home / ".claude.json").is_file():
            targets.append("claude")
        if shutil.which("codex") or (home / ".codex/config.toml").is_file():
            targets.append("codex")
        if (home / ".cursor").is_dir():
            targets.append("cursor")
        if not targets:
            print("No known agent MCP directory detected automatically. Add this entry to your client's MCP config:")
            print(json.dumps({"mcpServers": {"earshot": entry}}, indent=2))
            return
    else:
        targets = [mode]

    for t in targets:
        if t == "antigravity":
            merge_json_mcp(home / ".gemini/config/mcp_config.json", entry, dry_run)
        elif t == "claude":
            claude_cli = shutil.which("claude")
            if claude_cli:
                run(
                    [
                        claude_cli,
                        "mcp",
                        "add",
                        "earshot",
                        "--scope",
                        "user",
                        "-e",
                        f"EARSHOT_THREADS={threads}",
                        "--",
                        str(earshot_bin),
                        "mcp",
                    ],
                    dry_run=dry_run,
                )
            else:
                merge_json_mcp(home / ".claude.json", entry, dry_run)
        elif t == "codex":
            merge_codex_toml_mcp(home / ".codex/config.toml", str(earshot_bin), ["mcp"], threads, dry_run)
        elif t == "cursor":
            merge_json_mcp(home / ".cursor/mcp.json", entry, dry_run)


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Universal installer for Openverse + Clipwing Real SFX + Leonxlnx/earshot (Antigravity, Claude Code, Codex, Cursor)."
    )
    ap.add_argument("--all", action="store_true", help="Install all 3 pillars + configure MCP")
    ap.add_argument("--openverse-starter", action="store_true", help="Download CC0 8-role starter SFX pack from Openverse")
    ap.add_argument("--real-sfx", action="store_true", help="Install & initialize Clipwing Real SFX alongside this skill")
    ap.add_argument("--earshot", action="store_true", help="Install Leonxlnx/earshot + listening models")
    ap.add_argument("--skip-models", action="store_true", help="Skip downloading 1.1 GB CLAP/AST listening models")
    ap.add_argument(
        "--sfx-dir",
        default=str(Path.home() / "Sounds/openverse-sfx"),
        help="Target folder for Openverse local SFX library (default: ~/Sounds/openverse-sfx)",
    )
    ap.add_argument(
        "--real-sfx-dir",
        default=str(SKILLS_PARENT_DIR / "real-sfx"),
        help="Target folder for Clipwing Real SFX skill (default: sibling 'real-sfx' next to this skill)",
    )
    ap.add_argument(
        "--configure-mcp",
        choices=["auto", "antigravity", "claude", "codex", "cursor", "none"],
        default="auto",
        help="Which AI client MCP config to update (default: auto)",
    )
    ap.add_argument("--threads", type=int, default=3, help="EARSHOT_THREADS value for MCP server (default: 3)")
    ap.add_argument("--dry-run", action="store_true", help="Print actions without making any changes")
    args = ap.parse_args()

    do_openverse = args.all or args.openverse_starter
    do_real_sfx = args.all or args.real_sfx
    do_earshot = args.all or args.earshot

    if not (do_openverse or do_real_sfx or do_earshot):
        ap.error("Specify --all or at least one of --openverse-starter, --real-sfx, --earshot")

    sfx_dir = Path(args.sfx_dir).expanduser().resolve()
    real_sfx_dir = Path(args.real_sfx_dir).expanduser().resolve()

    ok = True
    if do_openverse:
        ok &= install_openverse_starter(sfx_dir, dry_run=args.dry_run)
    if do_real_sfx:
        ok &= install_real_sfx(real_sfx_dir, sfx_dir=sfx_dir, dry_run=args.dry_run)

    earshot_bin = find_earshot_binary()
    if do_earshot:
        earshot_bin = install_earshot(skip_models=args.skip_models, dry_run=args.dry_run)
        ok &= earshot_bin is not None

    if args.all or do_earshot:
        configure_mcp(args.configure_mcp, earshot_bin, threads=args.threads, dry_run=args.dry_run)

    print("\n=== Done ===")
    print(f"Verify anytime with:\n  python3 \"{SKILL_DIR / 'scripts/check_audio_stack.py'}\" --check-network")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
