#!/usr/bin/env python3
"""Static validator for AI Skills folders (SKILL.md, links, privacy, scripts, hygiene).

Checks:
1. SKILL.md exists and has valid YAML-like frontmatter with `name` and `description`.
2. Folder name matches frontmatter `name` (optional --strict-kebab check).
3. All relative markdown links in SKILL.md resolve to existing files/directories.
4. No leaked absolute personal home paths (/Users/<name>, C:\\Users\\<name>) or obvious secret tokens.
5. Python scripts compile (`py_compile`) and JS/MJS scripts parse (`node --check` if node is available).
6. No leftover template placeholders (TODO, FIXME, <REEMPLAZAR>, etc.) in SKILL.md.

Uses Python 3 stdlib only.
"""

from __future__ import annotations

import argparse
import py_compile
import re
import shutil
import subprocess
import sys
from pathlib import Path


PLACEHOLDER_RE = re.compile(r"(?:\b(?:TODO|FIXME|TBD)\s*[:\-\[]|<REEMPLAZAR>|<PLACEHOLDER>)")
PERSONAL_PATH_RE = re.compile(r"(/Users/([^/\s'\"`]+)/|C:\\\\Users\\\\([^\\\s'\"`]+)\\\\)")
EXAMPLE_USER_RE = re.compile(r"^(?:<[^>]+>|you|your[_-]?name|user(?:name)?|nombre|usuario|alice|bob|example|\.\.\.|[a-z]\.\.\.)$", re.IGNORECASE)
MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
SECRET_RE = re.compile(r"(sk-[A-Za-z0-9]{20,}|AIza[0-9A-Za-z\-_]{30,}|ghp_[A-Za-z0-9]{30,})")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    raw_fm = text[4:end]
    body = text[end + 5 :]
    data: dict[str, str] = {}
    current_key: str | None = None
    buf: list[str] = []
    for line in raw_fm.splitlines():
        m = re.match(r"^([a-zA-Z0-9_-]+):\s*(.*)$", line)
        if m and not line.startswith((" ", "\t")):
            if current_key is not None:
                data[current_key] = " ".join(buf).strip()
            current_key = m.group(1)
            val = m.group(2).strip()
            buf = [] if val in (">", ">-", "|", "|-") else [val]
        elif current_key is not None:
            buf.append(line.strip())
    if current_key is not None:
        data[current_key] = " ".join(buf).strip()
    return data, body


def validate_skill(skill_dir: Path, strict_kebab: bool = False) -> tuple[list[str], list[str]]:
    fails: list[str] = []
    warns: list[str] = []

    if not skill_dir.is_dir():
        return [f"Skill directory does not exist: {skill_dir}"], warns

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [f"Missing required SKILL.md in {skill_dir}"], warns

    text = skill_md.read_text(encoding="utf-8", errors="replace")
    fm, body = parse_frontmatter(text)

    name = fm.get("name", "").strip().strip('"').strip("'")
    desc = fm.get("description", "").strip().strip('"').strip("'")

    if not fm:
        fails.append("SKILL.md is missing valid YAML frontmatter delimited by '---'.")
    if not name:
        fails.append("Frontmatter missing required `name`.")
    elif name != skill_dir.name:
        warns.append(f"Frontmatter `name` ('{name}') differs from folder name ('{skill_dir.name}').")

    if strict_kebab and name and not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", name):
        fails.append(f"Name '{name}' is not strict kebab-case.")

    if not desc:
        fails.append("Frontmatter missing required `description`.")
    elif len(desc) < 60:
        warns.append(f"`description` is quite short ({len(desc)} chars); consider adding trigger phrases and scope.")

    line_count = len(text.splitlines())
    if line_count > 500:
        warns.append(f"SKILL.md has {line_count} lines (>500); consider moving dense specs into references/.")

    # Check relative links & placeholders in SKILL.md (ignoring code fences and inline code spans)
    stripped_body = re.sub(r"```.*?```", "", body, flags=re.DOTALL)
    stripped_no_inline = re.sub(r"`[^`\n]+`", "", stripped_body)
    if PLACEHOLDER_RE.search(stripped_no_inline):
        fails.append("SKILL.md contains unresolved placeholders (TODO/FIXME/TBD/<REEMPLAZAR>).")

    for m in MD_LINK_RE.finditer(stripped_body):
        target = m.group(1).strip()
        if not target or target.startswith(("http://", "https://", "#", "mailto:", "file://", "conversation://")):
            continue
        rel_path = target.split("#", 1)[0].split("?", 1)[0]
        resolved = (skill_dir / rel_path).resolve()
        if not resolved.exists():
            fails.append(f"Broken relative link in SKILL.md: '{target}' -> {resolved}")

    # Privacy & secret scan across text files in skill_dir
    for p in skill_dir.rglob("*"):
        if not p.is_file() or p.suffix.lower() not in (".md", ".py", ".js", ".mjs", ".cjs", ".sh", ".json", ".yaml", ".yml"):
            continue
        content = p.read_text(encoding="utf-8", errors="replace")
        rel = p.relative_to(skill_dir)
        # Allow explicit documentation examples of /Users/<user> only if clearly placeholder
        for pm in PERSONAL_PATH_RE.finditer(content):
            snippet = pm.group(1)
            user_part = (pm.group(2) or pm.group(3) or "").strip()
            if "(" in user_part or "[" in user_part:
                continue
            if not EXAMPLE_USER_RE.match(user_part):
                warns.append(f"Possible hardcoded personal path in {rel}: '{snippet}'")
                break
        if SECRET_RE.search(content):
            fails.append(f"Possible hardcoded API key/token detected in {rel}!")

    # Syntax check scripts
    node_bin = shutil.which("node")
    scripts_dir = skill_dir / "scripts"
    if scripts_dir.is_dir():
        for sp in sorted(scripts_dir.rglob("*")):
            if not sp.is_file():
                continue
            if sp.suffix == ".py":
                try:
                    py_compile.compile(str(sp), doraise=True)
                except py_compile.PyCompileError as exc:
                    fails.append(f"Python syntax error in {sp.relative_to(skill_dir)}: {exc}")
            elif sp.suffix in (".js", ".mjs", ".cjs") and node_bin:
                proc = subprocess.run([node_bin, "--check", str(sp)], capture_output=True, text=True)
                if proc.returncode != 0:
                    fails.append(f"Node syntax error in {sp.relative_to(skill_dir)}: {proc.stderr.strip()}")

    return fails, warns


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate an AI Skills directory before release/sync.")
    ap.add_argument("skill_dir", help="Path to the skill folder containing SKILL.md")
    ap.add_argument("--strict-kebab", action="store_true", help="Require strict kebab-case folder & skill name")
    args = ap.parse_args()

    target = Path(args.skill_dir).expanduser().resolve()
    fails, warns = validate_skill(target, strict_kebab=args.strict_kebab)

    print(f"=== Skill Validation: {target.name} ===")
    for w in warns:
        print(f"  [WARN] {w}")
    for f in fails:
        print(f"  [FAIL] {f}")

    if not fails and not warns:
        print("  [PASS] All checks passed cleanly (0 warnings, 0 failures).")
    elif not fails:
        print(f"  [PASS] Passed with {len(warns)} warning(s).")
    else:
        print(f"  [ERROR] Failed with {len(fails)} error(s) and {len(warns)} warning(s).")

    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
