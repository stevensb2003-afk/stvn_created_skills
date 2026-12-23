#!/usr/bin/env python3
"""Static 20-Point Pre-Launch Legal, Privacy, Trust & Accessibility Exposure Auditor.

Scans a web or mobile project repository (Next.js, React, Vite, Angular, Flutter, static HTML)
using Python 3 stdlib only, reporting BLOCKER / WARN / INFO findings across the 20 pre-launch
exposure checks.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Any

SKIP_DIRS = {
    ".git",
    "node_modules",
    ".next",
    "dist",
    "build",
    "out",
    ".vercel",
    ".firebase",
    "coverage",
    "__pycache__",
    ".venv",
    "venv",
    "pods",
    "Pods",
    ".dart_tool",
}

CODE_EXTS = {".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".html", ".vue", ".svelte", ".dart", ".css", ".scss"}
DOC_EXTS = {".md", ".mdx", ".txt"}

THIRD_PARTY_SDKS = {
    "google-analytics / gtag": re.compile(r"googletagmanager\.com|gtag\(|@next/third-parties|react-ga", re.I),
    "meta-pixel": re.compile(r"connect\.facebook\.net|fbq\(", re.I),
    "tiktok-pixel": re.compile(r"analytics\.tiktok\.com|ttq\.", re.I),
    "posthog": re.compile(r"\bposthog\b", re.I),
    "mixpanel": re.compile(r"\bmixpanel\b", re.I),
    "amplitude": re.compile(r"@amplitude/|amplitude\.init", re.I),
    "sentry": re.compile(r"@sentry/|sentry_flutter", re.I),
    "hotjar / clarity": re.compile(r"static\.hotjar\.com|clarity\.ms", re.I),
    "intercom / crisp": re.compile(r"widget\.intercom\.io|client\.crisp\.chat", re.I),
    "segment": re.compile(r"@segment/|cdn\.segment\.com", re.I),
    "firebase-analytics": re.compile(r"firebase/analytics|getAnalytics\(|firebase_analytics", re.I),
}

IMG_TAG_RE = re.compile(r"<img\b[^>]*>", re.I | re.S)
ALT_ATTR_RE = re.compile(r"\balt\s*=", re.I)
OUTLINE_NONE_RE = re.compile(r"outline\s*:\s*(?:none|0)\b|outline-none")
FOCUS_VISIBLE_RE = re.compile(r"focus-visible:|focus-visible\b")
PRECHECKED_CONSENT_RE = re.compile(
    r"(?:defaultChecked\s*=\s*\{?\s*true\s*\}?|checked\s*=\s*\{?\s*true\s*\}?|checked\b)[^\n]{0,160}(?:marketing|newsletter|promo|offer|consent|terms|privacy)",
    re.I,
)
DARK_CLAIM_RE = re.compile(
    r"(?:100%\s+guaranteed|only\s+\d+\s+left\s+at\s+this\s+price|loved\s+by\s+\d{2,}[,0-9]*\+?\s+(?:teams|users|customers)|#1\s+in\s+the\s+world)",
    re.I,
)


def iter_project_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".git")]
        for fn in filenames:
            p = Path(dirpath) / fn
            if p.suffix.lower() in CODE_EXTS or p.suffix.lower() in DOC_EXTS or fn in ("package.json", "pubspec.yaml"):
                files.append(p)
    return files


def scan_repo(root: Path) -> dict[str, Any]:
    files = iter_project_files(root)
    rel_paths_lower = [str(p.relative_to(root)).lower() for p in files]

    found_signals: dict[str, list[str]] = {
        "privacy": [],
        "terms": [],
        "refund": [],
        "cookie_policy": [],
        "cookie_banner": [],
        "unsubscribe": [],
        "data_deletion": [],
        "age_consent": [],
        "assets_license": [],
    }
    detected_sdks: dict[str, list[str]] = {}
    missing_alt: list[str] = []
    stripped_focus: list[str] = []
    prechecked_consent: list[str] = []
    suspect_claims: list[str] = []

    for p, rel_low in zip(files, rel_paths_lower):
        rel = str(p.relative_to(root))
        if "privacy" in rel_low or "privacidad" in rel_low:
            found_signals["privacy"].append(rel)
        if "terms" in rel_low or "terminos" in rel_low or "tos" in Path(rel_low).stem:
            found_signals["terms"].append(rel)
        if "refund" in rel_low or "reembolso" in rel_low:
            found_signals["refund"].append(rel)
        if "cookie" in rel_low:
            found_signals["cookie_policy"].append(rel)
        if "license" in rel_low and "asset" in rel_low:
            found_signals["assets_license"].append(rel)

        try:
            if p.stat().st_size > 1_500_000:
                continue
            text = p.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue

        if re.search(r"/privacy|/privacidad|privacy\s+policy|pol[ií]tica\s+de\s+privacidad", text, re.I):
            found_signals["privacy"].append(rel)
        if re.search(r"/terms|/terminos|terms\s+of\s+service|t[eé]rminos\s+y\s+condiciones", text, re.I):
            found_signals["terms"].append(rel)
        if re.search(r"/refund|refund\s+policy|pol[ií]tica\s+de\s+reembolso", text, re.I):
            found_signals["refund"].append(rel)
        if re.search(r"cookie\s+policy|pol[ií]tica\s+de\s+cookies|/cookies\b", text, re.I):
            found_signals["cookie_policy"].append(rel)
        if re.search(r"cookie.{0,24}consent|cookiebanner|accept\s+cookies|rechazar\s+cookies", text, re.I):
            found_signals["cookie_banner"].append(rel)
        if re.search(r"list-unsubscribe|/unsubscribe|cancelar\s+suscripci[oó]n", text, re.I):
            found_signals["unsubscribe"].append(rel)
        if re.search(r"delete[-_]?account|delete[-_]?my[-_]?data|eliminar\s+(?:mi\s+)?cuenta|data\s+deletion", text, re.I):
            found_signals["data_deletion"].append(rel)
        if re.search(r"coppa|age[-_]?gate|parental\s+consent|mayores\s+de\s+1[368]", text, re.I):
            found_signals["age_consent"].append(rel)

        for sdk_name, pattern in THIRD_PARTY_SDKS.items():
            if pattern.search(text):
                detected_sdks.setdefault(sdk_name, []).append(rel)

        if p.suffix.lower() in {".tsx", ".jsx", ".html", ".vue", ".svelte"}:
            for m in IMG_TAG_RE.finditer(text):
                if not ALT_ATTR_RE.search(m.group(0)):
                    missing_alt.append(rel)
                    break

        if p.suffix.lower() in CODE_EXTS:
            for line_no, line in enumerate(text.splitlines(), start=1):
                if OUTLINE_NONE_RE.search(line) and not FOCUS_VISIBLE_RE.search(line):
                    stripped_focus.append(f"{rel}:{line_no}")
                    if len(stripped_focus) >= 25:
                        break
            if PRECHECKED_CONSENT_RE.search(text):
                prechecked_consent.append(rel)
            if DARK_CLAIM_RE.search(text):
                suspect_claims.append(rel)

    for k in found_signals:
        found_signals[k] = sorted(set(found_signals[k]))[:5]
    for k in detected_sdks:
        detected_sdks[k] = sorted(set(detected_sdks[k]))[:5]

    checks: list[dict[str, Any]] = []

    def add_check(num: int, title: str, status: str, severity: str, detail: str) -> None:
        checks.append({"id": num, "title": title, "status": status, "severity": severity, "detail": detail})

    add_check(1, "Privacy Policy", "PASS" if found_signals["privacy"] else "FAIL", "BLOCKER",
              f"Found: {found_signals['privacy']}" if found_signals["privacy"] else "No privacy route/policy reference detected.")
    add_check(2, "Terms of Service", "PASS" if found_signals["terms"] else "FAIL", "BLOCKER",
              f"Found: {found_signals['terms']}" if found_signals["terms"] else "No Terms of Service route/reference detected.")
    add_check(3, "Refund Policy", "PASS" if found_signals["refund"] else "WARN", "WARN",
              f"Found: {found_signals['refund']}" if found_signals["refund"] else "No refund policy reference detected (verify if paid product).")
    add_check(4, "Cookie Policy", "PASS" if found_signals["cookie_policy"] else ("FAIL" if detected_sdks else "WARN"),
              "BLOCKER" if detected_sdks else "WARN",
              f"Found: {found_signals['cookie_policy']}" if found_signals["cookie_policy"] else "No cookie policy detected.")
    add_check(5, "Cookie Consent Banner", "PASS" if found_signals["cookie_banner"] else ("FAIL" if detected_sdks else "INFO"),
              "BLOCKER" if detected_sdks else "INFO",
              f"Found: {found_signals['cookie_banner']}" if found_signals["cookie_banner"] else (
                  f"3rd-party SDKs detected ({list(detected_sdks.keys())}) without cookie consent banner." if detected_sdks else "No tracking SDKs or banner detected."))
    add_check(6, "Form Consents (Unchecked by Default)", "FAIL" if prechecked_consent else "PASS", "BLOCKER",
              f"Pre-checked marketing/consent input found in: {prechecked_consent[:5]}" if prechecked_consent else "No pre-checked marketing consent boxes detected.")
    add_check(7, "Collect Only Needed Data", "INFO", "INFO", "Manual schema/form review required to verify data minimization.")
    add_check(8, "Audit Third-Party SDKs", "WARN" if detected_sdks else "PASS", "WARN",
              f"Detected {len(detected_sdks)} SDK(s): {list(detected_sdks.keys())}" if detected_sdks else "No common third-party tracking SDKs detected.")
    add_check(9, "Remove Dark Patterns", "WARN" if prechecked_consent or suspect_claims else "INFO", "WARN",
              "Review paywalls, cancellation flow, and urgency timers manually; verify zero roach-motel flows.")
    add_check(10, "No Hidden Fees", "INFO", "INFO", "Manual checkout review required: verify taxes, renewal cadence, and trial end date visibility.")
    add_check(11, "No Fake Reviews", "INFO", "INFO", "Manual content audit required: verify all displayed testimonials/ratings are genuine.")
    add_check(12, "No Unsupported Claims", "WARN" if suspect_claims else "PASS", "WARN",
              f"Review superlative/guarantee copy in: {suspect_claims[:5]}" if suspect_claims else "No obvious exaggerated marketing guarantees detected.")
    add_check(13, "Add Alt Text", "FAIL" if missing_alt else "PASS", "WARN",
              f"<img> without alt attribute in {len(missing_alt)} file(s): {missing_alt[:6]}" if missing_alt else "All scanned <img> tags include an alt attribute.")
    add_check(14, "Fix Color Contrast", "INFO", "INFO", "Run Lighthouse / Chrome DevTools A11y check to confirm WCAG AA (>=4.5:1 text, >=3:1 UI).")
    add_check(15, "Keyboard Navigation & Focus Ring", "FAIL" if stripped_focus else "PASS", "BLOCKER",
              f"outline:none / outline-none without focus-visible in: {stripped_focus[:6]}" if stripped_focus else "No unguarded outline:none removals detected.")
    add_check(16, "Business Details", "INFO", "INFO", "Manual check: confirm legal/trading name, country, and support email appear in footer.")
    add_check(17, "Age Consent for Kids' Data", "PASS" if found_signals["age_consent"] else "INFO", "INFO",
              f"Found: {found_signals['age_consent']}" if found_signals["age_consent"] else "No age gate/COPPA notice found; required if minors may register.")
    add_check(18, "Email Unsubscribe Link", "PASS" if found_signals["unsubscribe"] else "WARN", "WARN",
              f"Found: {found_signals['unsubscribe']}" if found_signals["unsubscribe"] else "No List-Unsubscribe / unsubscribe flow detected (required if sending non-transactional emails).")
    add_check(19, "License Stock Images / Assets", "PASS" if found_signals["assets_license"] else "INFO", "INFO",
              f"Found: {found_signals['assets_license']}" if found_signals["assets_license"] else "Consider adding ASSETS_LICENSE.md tracking CC0/paid media rights.")
    add_check(20, "Data Deletion Request Option", "PASS" if found_signals["data_deletion"] else "FAIL", "BLOCKER",
              f"Found: {found_signals['data_deletion']}" if found_signals["data_deletion"] else "No self-service account/data deletion route or action detected.")

    blockers = [c for c in checks if c["status"] == "FAIL" and c["severity"] == "BLOCKER"]
    warns = [c for c in checks if c["status"] in ("WARN", "FAIL") and c["severity"] != "BLOCKER"]
    passed = [c for c in checks if c["status"] == "PASS"]

    return {
        "project": str(root),
        "files_scanned": len(files),
        "verdict": "READY" if not blockers else "NEEDS_FIXES",
        "counts": {
            "pass": len(passed),
            "blockers": len(blockers),
            "warnings": len(warns),
            "info": sum(1 for c in checks if c["status"] == "INFO"),
        },
        "detected_sdks": detected_sdks,
        "checks": checks,
    }


def render_markdown(report: dict[str, Any]) -> str:
    c = report["counts"]
    lines = [
        "# Pre-Launch Exposure Audit Report (20 Controls)",
        "",
        f"- **Target:** `{report['project']}`",
        f"- **Files scanned:** `{report['files_scanned']}`",
        f"- **Verdict:** `{report['verdict']}` (`{c['pass']} PASS` · `{c['blockers']} BLOCKER` · `{c['warnings']} WARN` · `{c['info']} INFO`)",
        "",
        "| # | Control | Status | Severity | Findings |",
        "|---:|---|:---:|:---:|---|",
    ]
    for item in report["checks"]:
        lines.append(
            f"| {item['id']} | {item['title']} | `{item['status']}` | `{item['severity']}` | {item['detail']} |"
        )
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="Static 20-point pre-launch compliance, privacy, trust & a11y auditor.")
    ap.add_argument("project_dir", help="Path to the project repository to audit")
    ap.add_argument("--format", choices=("md", "json"), default="md", help="Output format (default: md)")
    ap.add_argument("--out", default=None, help="Optional file path to save the report")
    args = ap.parse_args()

    target = Path(args.project_dir).expanduser().resolve()
    if not target.is_dir():
        print(f"Error: directory not found: {target}", file=sys.stderr)
        return 1

    report = scan_repo(target)
    rendered = json.dumps(report, indent=2, ensure_ascii=False) if args.format == "json" else render_markdown(report)

    if args.out:
        out_path = Path(args.out).expanduser().resolve()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(rendered, encoding="utf-8")
        print(f"Audit report saved to: {out_path}")
    else:
        print(rendered)

    return 2 if report["counts"]["blockers"] > 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
