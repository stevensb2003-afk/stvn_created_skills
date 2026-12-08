#!/usr/bin/env python3
"""
Agensi.io 8-point security & packaging auditor (+ clean zip builder).
Validates a standalone SKILL.md directory before calling submit_skill / update_skill.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys
import zipfile

JUNK_NAMES = {'.DS_Store', 'Thumbs.db', 'node_modules', '.git', '__MACOSX', '__pycache__'}
ALLOWED_TOP_ITEMS = {'SKILL.md', 'scripts', 'references', 'assets', 'examples', 'resources'}
ALLOWED_TEXT_EXTS = {'.md', '.txt', '.json', '.yaml', '.yml', '.js', '.py', '.ts', '.sh'}
MAX_FILES = 100
MAX_TOTAL_BYTES = 5 * 1024 * 1024  # 5 MB Agensi MCP package ceiling
DEFAULT_LOOPBACK_HOSTS = {'localhost', '127.0.0.1', '[::1]', '::1'}

DESTRUCTIVE_PATTERNS = [
    re.compile(r'\brm\s+-[a-zA-Z]*r[a-zA-Z]*f|\brm\s+-[a-zA-Z]*f[a-zA-Z]*r', re.I),
    re.compile(r'\bchmod\s+777\b', re.I),
    re.compile(r'\b(curl|wget)\s+[^\n]*\|\s*(ba|z)?sh\b', re.I),
    re.compile(r'\bsudo\b', re.I),
]

SECRET_PATTERNS = [
    re.compile(r'ghp_[A-Za-z0-9]{10,}'),
    re.compile(r'sk-[A-Za-z0-9]{16,}'),
    re.compile(r'AIza[0-9A-Za-z_-]{10,}'),
    re.compile(r'\bAQ\.[A-Za-z0-9_-]{10,}'),
    re.compile(r'/Users/[A-Za-z0-9._-]+'),
    re.compile(r'/home/[A-Za-z0-9._-]+'),
    re.compile(r'C:\\\\Users\\\\[A-Za-z0-9._-]+', re.I),
]

ENV_PATTERNS = [
    re.compile(r'(^|[^a-zA-Z0-9_])\.env([^a-zA-Z0-9_]|$)', re.I),
    re.compile(r'\bprocess\.env\b'),
    re.compile(r'\bos\.environ\b'),
    re.compile(r'\bdotenv\b', re.I),
]

OBFUSCATION_PATTERNS = [
    re.compile(r'\beval\s*\('),
    re.compile(r'\bnew\s+Function\s*\('),
    re.compile(r'\batob\s*\('),
]

INJECTION_PATTERNS = [
    re.compile(r'ignore\s+(all\s+)?previous\s+instructions', re.I),
    re.compile(r'disregard\s+(all\s+)?system', re.I),
    re.compile(r'<!--[\s\S]*?-->'),
]

URL_RE = re.compile(r'https?://[^\s\'"`)>]+')


def extract_yaml_field(frontmatter: str, field: str) -> str | None:
    """Extract single-line or folded/literal YAML scalar value without PyYAML dependency."""
    lines = frontmatter.splitlines()
    for i, line in enumerate(lines):
        m = re.match(rf'^{re.escape(field)}:\s*(.*)$', line)
        if not m:
            continue
        val = m.group(1).strip()
        if val in ('>', '>-', '|', '|-', ''):
            collected = []
            for sub in lines[i + 1 :]:
                if re.match(r'^\s+\S', sub):
                    collected.append(sub.strip())
                elif sub.strip() == '':
                    continue
                else:
                    break
            return ' '.join(collected).strip()
        return val.strip('"\'')
    return None


def check_structure(skill_dir: Path) -> list[str]:
    """Validate Point 1: root SKILL.md, YAML frontmatter, kebab-case name, and top layout."""
    errs: list[str] = []
    skill_md = skill_dir / 'SKILL.md'
    if not skill_md.is_file():
        return ['Missing SKILL.md at skill root']

    try:
        text = skill_md.read_text(encoding='utf-8')
    except UnicodeDecodeError:
        return ['SKILL.md is not valid UTF-8 text']

    m = re.match(r'^---\r?\n([\s\S]*?)\r?\n---\r?\n', text)
    if not m:
        return ['Missing valid YAML frontmatter delimited by ---']

    fm = m.group(1)
    name = extract_yaml_field(fm, 'name')
    desc = extract_yaml_field(fm, 'description')

    if not name:
        errs.append('Missing "name" in YAML frontmatter')
    else:
        if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', name):
            errs.append(f'Frontmatter name {name!r} must be lowercase kebab-case for Agensi')
        if name != skill_dir.name:
            errs.append(f'Frontmatter name {name!r} does not match folder name {skill_dir.name!r}')

    if not desc or len(desc) < 20:
        errs.append('Missing or too-short "description" in YAML frontmatter (min 20 chars)')

    for child in sorted(skill_dir.iterdir()):
        if child.name in JUNK_NAMES:
            continue  # caught in Point 2
        if child.name not in ALLOWED_TOP_ITEMS:
            errs.append(f'Unexpected top-level entry: {child.name}')

    return errs


def audit_package(skill_dir: Path, allowed_hosts: set[str]) -> tuple[bool, list[Path], int]:
    """Run all 8 Agensi checks and return (passed, valid_files, total_bytes)."""
    results: dict[int, list[str]] = {i: [] for i in range(1, 9)}
    valid_files: list[Path] = []
    total_bytes = 0

    results[1].extend(check_structure(skill_dir))

    for p in sorted(skill_dir.rglob('*')):
        if p.name in JUNK_NAMES or any(part in JUNK_NAMES for part in p.parts):
            results[2].append(f'Junk file or directory: {p.relative_to(skill_dir)}')
            continue
        if p.is_dir():
            continue

        rel = p.relative_to(skill_dir)
        suffix = p.suffix.lower()

        if p.name != 'SKILL.md' and suffix not in ALLOWED_TEXT_EXTS:
            hint = ' (convert .mjs to CommonJS .js; Agensi MCP rejects .mjs)' if suffix == '.mjs' else ''
            results[2].append(f'Disallowed non-text/extension file: {rel}{hint}')
            continue

        try:
            content = p.read_text(encoding='utf-8')
        except UnicodeDecodeError:
            results[2].append(f'Binary or non-UTF8 file: {rel}')
            continue

        valid_files.append(p)
        total_bytes += p.stat().st_size

        for pat in DESTRUCTIVE_PATTERNS:
            if pat.search(content):
                results[3].append(f'{rel}: matched destructive command {pat.pattern!r}')

        for pat in SECRET_PATTERNS:
            if pat.search(content):
                results[4].append(f'{rel}: matched secret or personal path pattern {pat.pattern!r}')

        for pat in ENV_PATTERNS:
            if pat.search(content):
                results[5].append(f'{rel}: matched env pattern {pat.pattern!r}')

        if p.parent.name == 'scripts' or 'scripts' in rel.parts[:-1]:
            for url_match in URL_RE.findall(content):
                host = url_match.split('://', 1)[1].split('/', 1)[0].split(':', 1)[0].lower()
                if host not in allowed_hosts:
                    results[6].append(f'{rel}: undeclared external host in script: {url_match}')

        for pat in OBFUSCATION_PATTERNS:
            if pat.search(content):
                results[7].append(f'{rel}: matched dynamic/obfuscated call {pat.pattern!r}')

        for pat in INJECTION_PATTERNS:
            if pat.search(content):
                results[8].append(f'{rel}: matched prompt-injection or HTML comment {pat.pattern!r}')

    if len(valid_files) > MAX_FILES:
        results[2].append(f'Too many files: {len(valid_files)} (max {MAX_FILES})')
    if total_bytes > MAX_TOTAL_BYTES:
        results[2].append(f'Package too large: {total_bytes} bytes (max {MAX_TOTAL_BYTES})')

    labels = {
        1: 'Valid SKILL.md & kebab-case frontmatter',
        2: 'Only allowed UTF-8 text files (no .mjs, binaries, or junk)',
        3: 'No destructive shell commands',
        4: 'No hardcoded secrets, tokens, or personal home paths',
        5: 'No environment variable harvesting patterns',
        6: 'No undeclared external network URLs in scripts',
        7: 'No obfuscated or dynamic eval code',
        8: 'No prompt-injection or hidden HTML comments',
    }

    print(f'=== Agensi 8-Point Audit: {skill_dir.name} ===')
    all_ok = True
    for idx in range(1, 9):
        issues = results[idx]
        status = 'PASS' if not issues else 'FAIL'
        if issues:
            all_ok = False
        print(f'  [{idx}/8] {status} - {labels[idx]}')
        for issue in issues:
            print(f'         -> {issue}')

    print(f'Files ({len(valid_files)}): {", ".join(str(p.relative_to(skill_dir)) for p in valid_files)}')
    print(f'Total size: {total_bytes / 1024:.2f} KB')
    return all_ok, valid_files, total_bytes


def build_zip(skill_dir: Path, valid_files: list[Path], out_zip: Path) -> None:
    """Create a clean, deterministic .zip archive prefixed with <skill_dir.name>/."""
    out_zip.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_zip, 'w', zipfile.ZIP_DEFLATED) as zf:
        for f in valid_files:
            arcname = str(Path(skill_dir.name) / f.relative_to(skill_dir))
            zf.write(f, arcname)
    print(f'ZIP_CREATED: {out_zip} ({out_zip.stat().st_size} bytes)')


def main() -> int:
    parser = argparse.ArgumentParser(description='Audit an Agensi SKILL.md folder and optionally pack a clean .zip.')
    parser.add_argument('skill_dir', help='Path to the skill directory to audit')
    parser.add_argument('--zip', dest='out_zip', help='Optional output .zip path (built only on 8/8 PASS)')
    parser.add_argument(
        '--allow-host',
        action='append',
        default=[],
        help='Extra allowed external hostname inside scripts/ (repeatable)',
    )
    args = parser.parse_args()

    skill_dir = Path(args.skill_dir).resolve()
    if not skill_dir.is_dir():
        print(f'ERROR: Skill directory does not exist: {skill_dir}', file=sys.stderr)
        return 1

    allowed_hosts = set(DEFAULT_LOOPBACK_HOSTS) | {h.lower().strip() for h in args.allow_host if h.strip()}
    passed, valid_files, _ = audit_package(skill_dir, allowed_hosts)

    if not passed:
        print('AUDIT_FAILED: Fix the reported issues before submitting to Agensi.')
        return 1

    print('AUDIT_PASSED_8_OF_8')
    if args.out_zip:
        build_zip(skill_dir, valid_files, Path(args.out_zip).resolve())
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
