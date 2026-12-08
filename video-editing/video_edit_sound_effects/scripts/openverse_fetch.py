#!/usr/bin/env python3
"""Search and download Creative Commons SFX from Openverse Audio API without registration.

Outputs a Real SFX-compatible local library folder containing:
  - <out>/<role>/<slug>_<id8>.<ext>
  - <out>/catalog.csv               (columns: file,type,source,hit,hits_in_source,src_start_s)
  - <out>/openverse_manifest.json   (full Openverse metadata & attributions)
  - <out>/CREDITS.md                (paste-ready license credits table)

Uses Python 3 stdlib only (no pip dependencies).
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

OPENVERSE_API = "https://api.openverse.org/v1/audio/"
USER_AGENT = "AntigravityVideoSFX/1.0 (+https://api.openverse.org)"

# Valid pack_type values recognized natively by Clipwing Real SFX (common.py -> PACK_TYPE_ROLES)
VALID_ROLES = (
    "whoosh",
    "impact",
    "riser",
    "pop",
    "chime",
    "ui",
    "click",
    "typing",
    "error",
    "camera",
    "paper",
    "glass",
    "cartoon",
    "foley",
    "water",
    "ambience",
    "glitch",
    "atmosphere",
    "granular",
    "music_transition",
    "power",
    "scifi",
    "voice",
    "other",
)

ROLE_ALIASES = {
    "hit": "impact",
    "thump": "impact",
    "slam": "impact",
    "keyboard": "typing",
    "keys": "typing",
    "keystroke": "typing",
    "swoosh": "whoosh",
    "swish": "whoosh",
    "transition": "whoosh",
    "ambient": "ambience",
    "bed": "ambience",
}

RESTRICTED_LICENSES = {"by-nc", "by-nd", "by-nc-sa", "by-nc-nd", "nc-sampling+"}

STARTER_PACK: list[dict[str, Any]] = [
    {"role": "whoosh", "query": "whoosh", "max_sec": 3.5, "limit": 6, "length": "shortest"},
    {"role": "impact", "query": "impact", "max_sec": 3.5, "limit": 5, "length": "shortest"},
    {"role": "riser", "query": "riser", "max_sec": 8.0, "limit": 4, "length": "shortest"},
    {"role": "pop", "query": "pop", "max_sec": 2.0, "limit": 5, "length": "shortest"},
    {"role": "click", "query": "click", "max_sec": 2.0, "limit": 5, "length": "shortest"},
    {"role": "typing", "query": "keyboard", "max_sec": 12.0, "limit": 4, "length": "shortest"},
    {"role": "foley", "query": "paper", "max_sec": 4.0, "limit": 5, "length": "shortest"},
    {"role": "ambience", "query": "ambience", "min_sec": 8.0, "max_sec": 60.0, "limit": 4, "length": "short"},
]


def slugify(text: str, max_len: int = 48) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", (text or "sound").strip().lower()).strip("-")
    return (s[:max_len].strip("-") or "sound")


def normalize_role(role: str) -> str:
    r = (role or "other").strip().lower()
    r = ROLE_ALIASES.get(r, r)
    if r not in VALID_ROLES:
        raise ValueError(f"Unsupported role '{role}'. Valid roles: {', '.join(VALID_ROLES)}")
    return r


def http_get_json(url: str, retries: int = 3) -> dict[str, Any]:
    headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    token = os.environ.get("OPENVERSE_ACCESS_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"

    for attempt in range(retries):
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=25) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            if exc.code == 429 and attempt < retries - 1:
                retry_after = exc.headers.get("Retry-After")
                wait_s = int(retry_after) if (retry_after and retry_after.isdigit()) else (3 * (attempt + 1))
                print(f"[openverse] HTTP 429 rate limited; waiting {wait_s}s...", file=sys.stderr)
                time.sleep(min(wait_s, 30))
                continue
            body = ""
            try:
                body = exc.read().decode("utf-8", errors="replace")[:300]
            except Exception:
                pass
            raise RuntimeError(f"Openverse HTTP {exc.code}: {body}") from exc
        except urllib.error.URLError as exc:
            if attempt < retries - 1:
                time.sleep(2)
                continue
            raise RuntimeError(f"Network error contacting Openverse: {exc}") from exc
    raise RuntimeError("Exceeded Openverse retry attempts")


def search_openverse(
    query: str,
    source: str = "freesound",
    license_slugs: str = "cc0",
    length: str | None = "shortest",
    min_sec: float | None = None,
    max_sec: float | None = None,
    limit: int = 5,
    max_pages: int = 3,
    allow_restricted: bool = False,
) -> list[dict[str, Any]]:
    # Validate requested licenses against commercial safety policy
    requested_licenses = [x.strip().lower() for x in license_slugs.split(",") if x.strip()]
    if not allow_restricted:
        bad = [x for x in requested_licenses if x in RESTRICTED_LICENSES]
        if bad:
            raise ValueError(
                f"Restricted license(s) requested ({', '.join(bad)}). "
                "Use cc0 / pdm / by for commercial video, or pass --allow-restricted explicitly."
            )

    collected: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    page_size = min(20, max(limit * 3, 10))

    for page in range(1, max_pages + 1):
        params: dict[str, str] = {
            "q": query,
            "page": str(page),
            "page_size": str(page_size),
            "format": "json",
        }
        if source and source.lower() != "all":
            params["source"] = source.lower()
        if license_slugs:
            params["license"] = license_slugs.lower()
        if length and length.lower() != "any":
            params["length"] = length.lower()
        # Note: intentionally DO NOT pass category=sound_effect for freesound because
        # Freesound records in Openverse almost universally have category=null.

        url = f"{OPENVERSE_API}?{urllib.parse.urlencode(params)}"
        data = http_get_json(url)
        results = data.get("results") or []
        if not results:
            break

        for item in results:
            item_id = item.get("id")
            audio_url = item.get("url")
            lic = (item.get("license") or "").lower()
            if not item_id or not audio_url or item_id in seen_ids:
                continue
            if not allow_restricted and lic in RESTRICTED_LICENSES:
                continue

            dur_ms = item.get("duration")
            dur_s = (dur_ms / 1000.0) if isinstance(dur_ms, (int, float)) and dur_ms > 0 else None
            if min_sec is not None and (dur_s is None or dur_s < min_sec):
                continue
            if max_sec is not None and (dur_s is None or dur_s > max_sec):
                continue

            seen_ids.add(item_id)
            collected.append(item)
            if len(collected) >= limit:
                return collected

        page_count = int(data.get("page_count") or 0)
        if page >= page_count:
            break
        time.sleep(0.35)

    return collected


def guess_ext(item: dict[str, Any]) -> str:
    ft = (item.get("filetype") or "").strip().lower().lstrip(".")
    if ft in {"mp3", "ogg", "wav", "flac", "m4a", "opus", "aac"}:
        return ft
    path = urllib.parse.urlparse(item.get("url", "")).path
    suffix = Path(path).suffix.lower().lstrip(".")
    return suffix if suffix in {"mp3", "ogg", "wav", "flac", "m4a", "opus", "aac"} else "mp3"


def download_file(url: str, dest: Path) -> int:
    dest.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    tmp = dest.with_suffix(dest.suffix + ".part")
    with urllib.request.urlopen(req, timeout=45) as resp:
        data = resp.read()
    tmp.write_bytes(data)
    tmp.replace(dest)
    return len(data)


def load_manifest(manifest_path: Path) -> dict[str, Any]:
    if manifest_path.is_file():
        try:
            data = json.loads(manifest_path.read_text(encoding="utf-8"))
            if isinstance(data, dict) and isinstance(data.get("items"), dict):
                return data
        except Exception:
            pass
    return {"schema": "openverse-sfx-manifest/v1", "items": {}}


def write_catalog_and_credits(out_dir: Path, manifest: dict[str, Any]) -> None:
    items_dict: dict[str, dict[str, Any]] = manifest.get("items", {})
    rows = sorted(items_dict.values(), key=lambda x: (x.get("role", ""), x.get("rel_path", "")))

    # 1. Write Real SFX-compatible catalog.csv
    catalog_path = out_dir / "catalog.csv"
    with catalog_path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(
            fh,
            fieldnames=["file", "type", "source", "hit", "hits_in_source", "src_start_s"],
        )
        writer.writeheader()
        for entry in rows:
            tags = " ".join(entry.get("tags", [])[:8])
            clean_title = re.sub(r"[^a-zA-Z0-9]+", "_", entry.get("title", "sound")).strip("_")
            clean_tags = re.sub(r"[^a-zA-Z0-9]+", "_", tags).strip("_")
            src_label = f"openverse/{entry.get('provider', 'freesound')}/{entry.get('role', 'other')}/{clean_title}"
            if clean_tags:
                src_label += f"_{clean_tags[:60]}"
            src_label += f".{entry.get('filetype', 'mp3')}"
            writer.writerow(
                {
                    "file": entry["rel_path"],
                    "type": entry["role"],
                    "source": src_label,
                    "hit": 1,
                    "hits_in_source": 1,
                    "src_start_s": 0,
                }
            )

    # 2. Write paste-ready CREDITS.md
    credits_path = out_dir / "CREDITS.md"
    lines = [
        "# Openverse Audio Credits & Licenses",
        "",
        "Generated automatically by `video_edit_sound_effects/scripts/openverse_fetch.py`.",
        "Keep CC-BY attributions in video descriptions. CC0 requires no credit, but keeping this list protects against platform flags.",
        "",
        "| File | Role | Title | Creator | License | Duration (s) | Source |",
        "|---|---|---|---|---|---:|---|",
    ]
    for entry in rows:
        dur_s = f"{entry['duration_ms'] / 1000:.2f}" if entry.get("duration_ms") else "n/a"
        lic = (entry.get("license") or "unknown").upper()
        if entry.get("license_version"):
            lic = f"{lic} {entry['license_version']}"
        landing = entry.get("foreign_landing_url") or entry.get("url") or ""
        title = (entry.get("title") or "").replace("|", "-")
        creator = (entry.get("creator") or "Unknown").replace("|", "-")
        lines.append(
            f"| `{entry['rel_path']}` | `{entry['role']}` | {title} | {creator} | {lic} | {dur_s} | {landing} |"
        )
    lines.append("")
    lines.append("## Paste-ready Attributions")
    lines.append("")
    for entry in rows:
        attr = entry.get("attribution")
        if attr:
            lines.append(f"- `{entry['rel_path']}`: {attr}")
    credits_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def process_batch(
    jobs: list[dict[str, Any]],
    out_dir: Path | None,
    source: str,
    license_slugs: str,
    search_only: bool,
    allow_restricted: bool,
) -> dict[str, Any]:
    summary: dict[str, Any] = {
        "mode": "search_only" if search_only else "download",
        "out_dir": str(out_dir) if out_dir else None,
        "downloaded": 0,
        "skipped_existing": 0,
        "failed": 0,
        "results": [],
    }

    manifest_path = (out_dir / "openverse_manifest.json") if out_dir else None
    manifest = load_manifest(manifest_path) if (manifest_path and not search_only) else {"items": {}}

    for job in jobs:
        role = normalize_role(job["role"])
        query = job["query"]
        items = search_openverse(
            query=query,
            source=source,
            license_slugs=license_slugs,
            length=job.get("length"),
            min_sec=job.get("min_sec"),
            max_sec=job.get("max_sec"),
            limit=job.get("limit", 5),
            allow_restricted=allow_restricted,
        )

        for item in items:
            item_id = item["id"]
            ext = guess_ext(item)
            slug = slugify(item.get("title", "sound"))
            rel_path = f"{role}/{slug}_{item_id[:8]}.{ext}"
            tags = [t["name"] for t in (item.get("tags") or []) if isinstance(t, dict) and t.get("name")]

            record = {
                "id": item_id,
                "role": role,
                "query": query,
                "title": item.get("title"),
                "creator": item.get("creator"),
                "license": item.get("license"),
                "license_version": item.get("license_version"),
                "license_url": item.get("license_url"),
                "provider": item.get("source") or item.get("provider"),
                "duration_ms": item.get("duration"),
                "filetype": ext,
                "url": item.get("url"),
                "foreign_landing_url": item.get("foreign_landing_url"),
                "attribution": item.get("attribution"),
                "tags": tags,
                "rel_path": rel_path,
            }

            if search_only:
                summary["results"].append(record)
                continue

            assert out_dir is not None
            dest = out_dir / rel_path
            if item_id in manifest["items"] and dest.is_file() and dest.stat().st_size > 0:
                record["status"] = "skipped_existing"
                record["path"] = str(dest)
                summary["skipped_existing"] += 1
                summary["results"].append(record)
                continue

            try:
                size_bytes = download_file(item["url"], dest)
                record["status"] = "downloaded"
                record["bytes"] = size_bytes
                record["path"] = str(dest)
                manifest["items"][item_id] = record
                summary["downloaded"] += 1
                summary["results"].append(record)
                time.sleep(0.25)
            except Exception as exc:
                record["status"] = "failed"
                record["error"] = str(exc)
                summary["failed"] += 1
                summary["results"].append(record)

    if not search_only and out_dir is not None and manifest_path is not None:
        out_dir.mkdir(parents=True, exist_ok=True)
        manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        write_catalog_and_credits(out_dir, manifest)

    return summary


def print_human(summary: dict[str, Any]) -> None:
    results = summary["results"]
    if summary["mode"] == "search_only":
        print(f"Found {len(results)} Openverse candidate(s):")
        for idx, r in enumerate(results, 1):
            dur = f"{r['duration_ms']/1000:.2f}s" if r.get("duration_ms") else "n/a"
            print(
                f"  {idx:2d}. [{r['role']}] {r['title']} ({dur}, {str(r['license']).upper()}, "
                f"{r['provider']}) -> {r['url']}"
            )
            if r.get("foreign_landing_url"):
                print(f"      source: {r['foreign_landing_url']}")
        return

    print(
        f"Openverse fetch complete -> {summary['out_dir']} "
        f"(downloaded: {summary['downloaded']}, skipped: {summary['skipped_existing']}, failed: {summary['failed']})"
    )
    for r in results:
        dur = f"{r['duration_ms']/1000:.2f}s" if r.get("duration_ms") else "n/a"
        status = r.get("status", "ok")
        print(f"  [{status:16s}] {r['rel_path']} ({dur}, {str(r['license']).upper()})")
        if r.get("error"):
            print(f"      error: {r['error']}")
    print("Updated: catalog.csv, openverse_manifest.json, CREDITS.md")


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Search and download CC0/CC-BY SFX from Openverse API into a Real SFX-ready library."
    )
    ap.add_argument("--query", "-q", help="English search query (e.g. 'deep whoosh', 'mechanical keyboard')")
    ap.add_argument(
        "--role",
        default="other",
        help=f"Real SFX pack role/folder (default: other). Aliases: hit->impact, keyboard->typing. Valid: {', '.join(VALID_ROLES)}",
    )
    ap.add_argument("--source", default="freesound", help="Openverse source: freesound (default), wikimedia_audio, jamendo, all")
    ap.add_argument("--license", default="cc0", help="Comma-separated license slugs (default: cc0; e.g. cc0,by)")
    ap.add_argument("--length", default="shortest", choices=["shortest", "short", "medium", "long", "any"], help="Coarse Openverse duration bucket (default: shortest)")
    ap.add_argument("--min-sec", type=float, default=None, help="Exact minimum duration in seconds")
    ap.add_argument("--max-sec", type=float, default=None, help="Exact maximum duration in seconds")
    ap.add_argument("--limit", type=int, default=5, help="Max items per query (default: 5)")
    ap.add_argument("--out", "-o", default=None, help="Output library directory (required unless --search-only)")
    ap.add_argument("--search-only", action="store_true", help="List candidates without downloading")
    ap.add_argument("--pack-starter", action="store_true", help="Download a balanced 8-role CC0 starter pack for Real SFX")
    ap.add_argument("--allow-restricted", action="store_true", help="Allow NC/ND licenses (NOT for commercial video)")
    ap.add_argument("--json", action="store_true", help="Print JSON summary")
    args = ap.parse_args()

    if not args.pack_starter and not args.query:
        ap.error("Provide --query '...' or --pack-starter")
    if not args.search_only and not args.out:
        ap.error("Provide --out <DIR> (or use --search-only)")

    out_dir = Path(args.out).expanduser().resolve() if args.out else None

    if args.pack_starter:
        jobs = list(STARTER_PACK)
    else:
        jobs = [
            {
                "role": args.role,
                "query": args.query,
                "length": args.length,
                "min_sec": args.min_sec,
                "max_sec": args.max_sec,
                "limit": args.limit,
            }
        ]

    try:
        summary = process_batch(
            jobs=jobs,
            out_dir=out_dir,
            source=args.source,
            license_slugs=args.license,
            search_only=args.search_only,
            allow_restricted=args.allow_restricted,
        )
    except Exception as exc:
        print(f"openverse_fetch.py: error: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(summary, indent=2, ensure_ascii=False))
    else:
        print_human(summary)
    return 0 if summary["failed"] == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
