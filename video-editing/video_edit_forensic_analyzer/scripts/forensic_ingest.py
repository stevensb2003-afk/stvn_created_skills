#!/usr/bin/env python3
"""Forensic multi-video ingest & frame extractor (YouTube, Instagram, Facebook, local files).

Downloads/loads one or more videos, probes exact frame-level telemetry (ffprobe),
detects scene cuts, builds an overview contact sheet, extracts consecutive frame
bursts around each cut plus optional uniform FPS samples (for smooth UI/coding/motion),
converts downloaded subtitles or runs local transcription, and optionally runs
earshot audio measurement. Outputs manifest.json + dossier_skeleton.md ready for
visual inspection before compiling a skill.

Uses Python 3 stdlib + external CLIs (yt-dlp, ffmpeg, ffprobe; optional earshot/hyperframes).
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


def is_url(value: str) -> bool:
    return value.startswith(("http://", "https://"))


def slugify(text: str, max_len: int = 48) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9_-]+", "-", text.strip()).strip("-_").lower()
    return (cleaned[:max_len] or "video").strip("-")


def run_cmd(cmd: list[str], cwd: Path | None = None, check: bool = False) -> tuple[int, str, str]:
    proc = subprocess.run(
        cmd,
        cwd=str(cwd) if cwd else None,
        capture_output=True,
        text=True,
    )
    if check and proc.returncode != 0:
        raise RuntimeError(f"Command failed ({proc.returncode}): {' '.join(cmd)}\n{proc.stderr}")
    return proc.returncode, proc.stdout, proc.stderr


def parse_fraction(rate_str: str | None) -> float:
    if not rate_str or rate_str == "0/0":
        return 30.0
    try:
        return float(Fraction(rate_str))
    except Exception:
        try:
            return float(rate_str)
        except Exception:
            return 30.0


def download_video(
    url: str,
    dest_dir: Path,
    cookies_from_browser: str | None,
    cookies_file: Path | None,
) -> tuple[Path | None, dict[str, Any]]:
    yt_dlp = shutil.which("yt-dlp")
    if not yt_dlp:
        return None, {"error": "yt-dlp not found in PATH"}

    dest_dir.mkdir(parents=True, exist_ok=True)
    cmd = [
        yt_dlp,
        "--no-playlist",
        "-f",
        "bv*+ba/b",
        "--merge-output-format",
        "mp4",
        "--write-info-json",
        "--write-subs",
        "--write-auto-subs",
        "--sub-langs",
        "es.*,en.*",
        "--convert-subs",
        "srt",
        "-o",
        str(dest_dir / "source.%(ext)s"),
    ]
    if cookies_from_browser:
        cmd.extend(["--cookies-from-browser", cookies_from_browser])
    if cookies_file:
        cmd.extend(["--cookies", str(cookies_file)])
    cmd.append(url)

    rc, out, err = run_cmd(cmd)
    if rc != 0:
        return None, {"error": (err or out).strip()}

    video_path = None
    for ext in (".mp4", ".mkv", ".webm", ".mov"):
        cand = dest_dir / f"source{ext}"
        if cand.is_file():
            video_path = cand
            break
    if not video_path:
        for f in sorted(dest_dir.iterdir()):
            if f.suffix.lower() in (".mp4", ".mkv", ".webm", ".mov"):
                video_path = f
                break

    meta: dict[str, Any] = {}
    info_json = dest_dir / "source.info.json"
    if not info_json.is_file():
        jsons = list(dest_dir.glob("*.info.json"))
        info_json = jsons[0] if jsons else info_json
    if info_json.is_file():
        try:
            raw = json.loads(info_json.read_text(encoding="utf-8"))
            meta = {
                "id": raw.get("id"),
                "title": raw.get("title"),
                "uploader": raw.get("uploader") or raw.get("channel"),
                "webpage_url": raw.get("webpage_url") or url,
                "extractor": raw.get("extractor_key") or raw.get("extractor"),
                "duration": raw.get("duration"),
                "description": (raw.get("description") or "")[:3000],
                "chapters": raw.get("chapters") or [],
            }
        except Exception:
            pass
    return video_path, meta


def probe_video(video_path: Path) -> dict[str, Any]:
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        raise RuntimeError("ffprobe not found in PATH")
    cmd = [
        ffprobe,
        "-v",
        "error",
        "-show_format",
        "-show_streams",
        "-of",
        "json",
        str(video_path),
    ]
    _, out, _ = run_cmd(cmd, check=True)
    data = json.loads(out)
    v_stream = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), {})
    a_stream = next((s for s in data.get("streams", []) if s.get("codec_type") == "audio"), None)
    fmt = data.get("format", {})

    fps_raw = v_stream.get("avg_frame_rate") or v_stream.get("r_frame_rate") or "30/1"
    fps = parse_fraction(fps_raw)
    duration = float(fmt.get("duration") or v_stream.get("duration") or 0.0)
    nb_frames_raw = v_stream.get("nb_frames")
    total_frames = int(nb_frames_raw) if (nb_frames_raw and str(nb_frames_raw).isdigit()) else int(round(duration * fps))

    return {
        "width": int(v_stream.get("width") or 0),
        "height": int(v_stream.get("height") or 0),
        "fps_raw": fps_raw,
        "fps": round(fps, 6),
        "frame_ms": round(1000.0 / fps, 3) if fps > 0 else 0.0,
        "duration_s": round(duration, 3),
        "total_frames": total_frames,
        "has_audio": a_stream is not None,
        "audio_sample_rate": int(a_stream.get("sample_rate")) if (a_stream and a_stream.get("sample_rate")) else None,
        "audio_channels": int(a_stream.get("channels")) if (a_stream and a_stream.get("channels")) else None,
    }


def detect_cuts(video_path: Path, fps: float, scene_threshold: float, max_cuts: int) -> list[dict[str, Any]]:
    cuts: list[dict[str, Any]] = []
    hf = shutil.which("hyperframes")
    if hf:
        rc, out, _ = run_cmd([hf, "measure", "cuts", str(video_path), "--json"])
        if rc == 0 and out.strip():
            try:
                parsed = json.loads(out)
                raw_cuts = parsed if isinstance(parsed, list) else parsed.get("cuts", [])
                for item in raw_cuts[:max_cuts]:
                    if isinstance(item, dict):
                        frame = int(item.get("frame", round(float(item.get("t", 0.0)) * fps)))
                        t_s = float(item.get("t", frame / fps if fps else 0.0))
                        cuts.append({"frame": frame, "t_s": round(t_s, 3), "source": "hyperframes"})
                if cuts:
                    return cuts
            except Exception:
                pass

    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        return cuts

    cmd = [
        ffmpeg,
        "-hide_banner",
        "-i",
        str(video_path),
        "-vf",
        f"select='gt(scene,{scene_threshold})',showinfo",
        "-f",
        "null",
        "-",
    ]
    _, _, err = run_cmd(cmd)
    seen_frames: set[int] = set()
    for line in err.splitlines():
        if "Parsed_showinfo" not in line or "pts_time:" not in line:
            continue
        m_t = re.search(r"pts_time:([0-9.]+)", line)
        if not m_t:
            continue
        t_s = float(m_t.group(1))
        frame = int(round(t_s * fps))
        if frame in seen_frames:
            continue
        seen_frames.add(frame)
        cuts.append({"frame": frame, "t_s": round(t_s, 3), "source": "ffmpeg_scene"})
        if len(cuts) >= max_cuts:
            break
    return cuts


def build_contact_sheet(video_path: Path, out_image: Path, duration_s: float, width: int, height: int) -> bool:
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg or duration_s <= 0:
        return False
    cols, rows = 4, 4
    total_tiles = cols * rows
    sample_fps = max(total_tiles / max(duration_s, 1.0), 0.05)
    tile_w = 320 if width >= height else 220
    vf = f"fps={sample_fps:.5f},scale={tile_w}:-1,tile={cols}x{rows}:padding=4:color=0x111827"
    cmd = [
        ffmpeg,
        "-y",
        "-hide_banner",
        "-loglevel",
        "error",
        "-i",
        str(video_path),
        "-vf",
        vf,
        "-frames:v",
        "1",
        "-q:v",
        "3",
        str(out_image),
    ]
    rc, _, _ = run_cmd(cmd)
    return rc == 0 and out_image.is_file()


def extract_cut_bursts(
    video_path: Path,
    burst_root: Path,
    cuts: list[dict[str, Any]],
    fps: float,
    total_frames: int,
    radius: int,
    full_res: bool,
) -> list[dict[str, Any]]:
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        return []

    burst_root.mkdir(parents=True, exist_ok=True)
    # Always include frame 0..radius as Hook burst if first cut is later (or if no cuts detected)
    targets = list(cuts)
    if not targets or targets[0]["frame"] > radius:
        targets.insert(0, {"frame": 0, "t_s": 0.0, "source": "hook_start"})

    results: list[dict[str, Any]] = []
    scale_filter = "" if full_res else ",scale='min(1280,iw)':-2"
    for idx, c in enumerate(targets, start=1):
        center = c["frame"]
        start_f = max(0, center - radius)
        end_f = min(max(0, total_frames - 1), center + radius)
        if end_f < start_f:
            continue
        folder = burst_root / f"cut_{idx:02d}_f{center:04d}"
        folder.mkdir(parents=True, exist_ok=True)
        vf = f"select='between(n\\,{start_f}\\,{end_f})'{scale_filter}"

        def _run_burst(fps_flag: list[str]) -> tuple[int, str]:
            cmd = [
                ffmpeg,
                "-y",
                "-hide_banner",
                "-loglevel",
                "error",
                "-i",
                str(video_path),
                "-vf",
                vf,
                *fps_flag,
                "-start_number",
                str(start_f),
                "-q:v",
                "2",
                str(folder / "frame_%04d.jpg"),
            ]
            rc_val, _, err_val = run_cmd(cmd)
            return rc_val, err_val

        rc, err = _run_burst(["-fps_mode", "passthrough"])
        if rc != 0 and "fps_mode" in err:
            rc, err = _run_burst(["-vsync", "0"])
        if rc == 0:
            files = sorted(p.name for p in folder.glob("frame_*.jpg"))
            results.append(
                {
                    "index": idx,
                    "center_frame": center,
                    "center_t_s": c["t_s"],
                    "start_frame": start_f,
                    "end_frame": end_f,
                    "source": c["source"],
                    "dir": str(folder.relative_to(burst_root.parent)),
                    "frames_count": len(files),
                }
            )
    return results


def extract_uniform_samples(
    video_path: Path,
    out_dir: Path,
    sample_fps: float,
    full_res: bool,
) -> int:
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg or sample_fps <= 0:
        return 0
    out_dir.mkdir(parents=True, exist_ok=True)
    scale_filter = "" if full_res else ",scale='min(1280,iw)':-2"
    cmd = [
        ffmpeg,
        "-y",
        "-hide_banner",
        "-loglevel",
        "error",
        "-i",
        str(video_path),
        "-vf",
        f"fps={sample_fps}{scale_filter}",
        "-q:v",
        "2",
        str(out_dir / "sample_%04d.jpg"),
    ]
    rc, _, _ = run_cmd(cmd)
    if rc != 0:
        return 0
    return len(list(out_dir.glob("sample_*.jpg")))


def format_srt_to_markdown(srt_files: list[Path]) -> str:
    if not srt_files:
        return ""
    chosen = sorted(srt_files, key=lambda p: (0 if ".es" in p.name else 1, p.name))[0]
    raw = chosen.read_text(encoding="utf-8", errors="replace")
    blocks = re.split(r"\r?\n\r?\n+", raw.strip())
    lines: list[str] = [f"_Fuente de subtítulos: `{chosen.name}`_\n"]
    last_text = ""
    for b in blocks:
        parts = [ln.strip() for ln in b.splitlines() if ln.strip()]
        if len(parts) < 2:
            continue
        ts_line = next((p for p in parts if "-->" in p), None)
        if not ts_line:
            continue
        ts = ts_line.split("-->")[0].strip().replace(",", ".")
        text_lines = [p for p in parts if p != ts_line and not p.isdigit()]
        text = re.sub(r"<[^>]+>", "", " ".join(text_lines)).strip()
        if not text or text == last_text:
            continue
        last_text = text
        lines.append(f"- **[{ts}]** {text}")
    return "\n".join(lines) + "\n"


def maybe_transcribe_audio(video_path: Path, dest_dir: Path, has_audio: bool, enable_transcribe: bool) -> Path | None:
    transcript_md = dest_dir / "transcript.md"
    srt_files = list(dest_dir.glob("*.srt"))
    if srt_files:
        md = format_srt_to_markdown(srt_files)
        if md.strip():
            transcript_md.write_text(f"# Transcript\n\n{md}", encoding="utf-8")
            return transcript_md

    if not enable_transcribe or not has_audio:
        return None

    ffmpeg = shutil.which("ffmpeg")
    audio_wav = dest_dir / "audio.wav"
    if ffmpeg and not audio_wav.is_file():
        run_cmd([ffmpeg, "-y", "-hide_banner", "-loglevel", "error", "-i", str(video_path), "-vn", "-ac", "1", "-ar", "16000", str(audio_wav)])

    hf = shutil.which("hyperframes")
    if hf and audio_wav.is_file():
        rc, out, _ = run_cmd([hf, "transcribe", str(audio_wav), "--json"])
        if rc == 0 and out.strip():
            try:
                data = json.loads(out)
                segs = data.get("segments") or []
                lines = ["# Transcript (hyperframes transcribe)\n"]
                for s in segs:
                    lines.append(f"- **[{s.get('start', 0):.2f}s]** {str(s.get('text', '')).strip()}")
                if len(lines) > 1:
                    transcript_md.write_text("\n".join(lines) + "\n", encoding="utf-8")
                    return transcript_md
            except Exception:
                pass

    mlx_whisper_bin = shutil.which("mlx_whisper")
    if mlx_whisper_bin and audio_wav.is_file():
        rc, _, _ = run_cmd([
            mlx_whisper_bin,
            str(audio_wav),
            "--model",
            "mlx-community/whisper-large-v3-turbo",
            "--output-format",
            "srt",
            "--output-dir",
            str(dest_dir),
            "--output-name",
            "mlx_transcript",
        ])
        srt_files = list(dest_dir.glob("*.srt"))
        if rc == 0 and srt_files:
            transcript_md.write_text(f"# Transcript (mlx_whisper)\n\n{format_srt_to_markdown(srt_files)}", encoding="utf-8")
            return transcript_md

    whisper_bin = shutil.which("whisper")
    if whisper_bin and audio_wav.is_file():
        rc, _, _ = run_cmd([whisper_bin, str(audio_wav), "--output_format", "srt", "--output_dir", str(dest_dir)])
        srt_files = list(dest_dir.glob("*.srt"))
        if rc == 0 and srt_files:
            transcript_md.write_text(f"# Transcript (whisper)\n\n{format_srt_to_markdown(srt_files)}", encoding="utf-8")
            return transcript_md

    return None


def maybe_measure_earshot(video_path: Path, dest_dir: Path, has_audio: bool) -> dict[str, Any] | None:
    earshot_bin = shutil.which("earshot") or str(Path.home() / ".local/bin/earshot")
    if not has_audio or not Path(earshot_bin).is_file():
        return None
    rc, out, _ = run_cmd([earshot_bin, "measure", str(video_path), "--music", "--json"])
    if rc == 0 and out.strip():
        try:
            data = json.loads(out)
            (dest_dir / "audio_measure.json").write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
            return data
        except Exception:
            pass
    return None


def process_input(idx: int, raw_input: str, out_root: Path, args: argparse.Namespace) -> dict[str, Any]:
    vid_dir = out_root / f"V{idx:02d}"
    vid_dir.mkdir(parents=True, exist_ok=True)
    meta: dict[str, Any] = {"index": idx, "input": raw_input}

    if is_url(raw_input):
        cookies_path = Path(args.cookies).expanduser().resolve() if args.cookies else None
        video_path, dl_meta = download_video(raw_input, vid_dir, args.cookies_from_browser, cookies_path)
        meta.update(dl_meta)
        if not video_path:
            meta["status"] = "download_failed"
            return meta
    else:
        src = Path(raw_input).expanduser().resolve()
        if not src.is_file():
            meta["status"] = "file_not_found"
            return meta
        video_path = src
        meta["title"] = src.stem

    meta["video_path"] = str(video_path)
    probe = probe_video(video_path)
    meta["telemetry"] = probe

    cuts = detect_cuts(video_path, probe["fps"], args.scene_threshold, args.max_cuts)
    meta["cuts"] = cuts

    sheet_path = vid_dir / "overview_contact_sheet.jpg"
    meta["contact_sheet"] = str(sheet_path) if build_contact_sheet(
        video_path, sheet_path, probe["duration_s"], probe["width"], probe["height"]
    ) else None

    bursts = extract_cut_bursts(
        video_path,
        vid_dir / "bursts",
        cuts,
        probe["fps"],
        probe["total_frames"],
        args.burst_radius,
        args.full_res,
    )
    meta["bursts"] = bursts

    if args.sample_fps > 0:
        sample_count = extract_uniform_samples(video_path, vid_dir / "uniform_samples", args.sample_fps, args.full_res)
        meta["uniform_samples_count"] = sample_count
        meta["uniform_sample_fps"] = args.sample_fps

    transcript_path = maybe_transcribe_audio(video_path, vid_dir, probe["has_audio"], args.transcribe)
    meta["transcript_path"] = str(transcript_path) if transcript_path else None

    if args.with_earshot:
        meta["audio_measure"] = maybe_measure_earshot(video_path, vid_dir, probe["has_audio"])

    meta["status"] = "ok"
    (vid_dir / "manifest.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    return meta


def write_skeleton(out_root: Path, results: list[dict[str, Any]]) -> Path:
    lines = [
        "# Esqueleto de Dossier Forense (Generado Automáticamente)",
        "",
        "Inspecciona los contact sheets y bursts con `read_file` antes de completar el análisis.",
        "",
    ]
    for r in results:
        tag = f"[V{r['index']:02d}]"
        title = r.get("title") or r.get("input")
        lines.append(f"## {tag} {title}")
        lines.append(f"- **Estado:** `{r.get('status')}` | **Fuente:** `{r.get('input')}`")
        if r.get("status") != "ok":
            lines.append(f"- **Error:** {r.get('error', 'No se pudo procesar')}\n")
            continue
        t = r["telemetry"]
        lines.append(
            f"- **Telemetría:** `{t['width']}x{t['height']}` · `{t['fps']} fps` (`1f = {t['frame_ms']} ms`) · `{t['total_frames']} frames` · `{t['duration_s']} s` · audio=`{t['has_audio']}`"
        )
        lines.append(f"- **Cortes detectados:** {len(r.get('cuts', []))} | **Bursts:** {len(r.get('bursts', []))}")
        if r.get("contact_sheet"):
            lines.append(f"- **Contact sheet:** `{r['contact_sheet']}`")
        if r.get("transcript_path"):
            lines.append(f"- **Transcript:** `{r['transcript_path']}`")
        if r.get("cuts"):
            cuts_str = ", ".join(f"F:{c['frame']} ({c['t_s']}s)" for c in r["cuts"][:12])
            lines.append(f"- **Primeros cortes:** {cuts_str}")
        lines.append("")

    skeleton = out_root / "dossier_skeleton.md"
    skeleton.write_text("\n".join(lines), encoding="utf-8")
    return skeleton


def main() -> int:
    ap = argparse.ArgumentParser(description="Multi-video forensic download & frame-by-frame extractor.")
    ap.add_argument("--out", required=True, help="Output working directory (e.g. work/forensic/batch1)")
    ap.add_argument("--inputs", nargs="+", required=True, help="One or more URLs (YouTube/IG/FB) or local video paths")
    ap.add_argument("--cookies-from-browser", default=None, help="Browser for yt-dlp cookies (chrome, safari, firefox, edge)")
    ap.add_argument("--cookies", default=None, help="Path to Netscape cookies.txt for yt-dlp")
    ap.add_argument("--burst-radius", type=int, default=6, help="Frames before/after each cut to extract (default: 6)")
    ap.add_argument("--sample-fps", type=float, default=2.0, help="Additional uniform sampling FPS (0 to disable, default: 2.0)")
    ap.add_argument("--scene-threshold", type=float, default=0.25, help="FFmpeg scene cut threshold (default: 0.25)")
    ap.add_argument("--max-cuts", type=int, default=20, help="Maximum number of cut bursts per video (default: 20)")
    ap.add_argument("--full-res", action="store_true", help="Keep original resolution instead of capping width at 1280px")
    ap.add_argument("--transcribe", action="store_true", help="Fallback to local hyperframes/whisper transcription if no subtitles")
    ap.add_argument("--with-earshot", action="store_true", help="Run earshot measure on videos with audio")
    args = ap.parse_args()

    out_root = Path(args.out).expanduser().resolve()
    out_root.mkdir(parents=True, exist_ok=True)

    results = [process_input(i, inp, out_root, args) for i, inp in enumerate(args.inputs, start=1)]
    summary_path = out_root / "batch_manifest.json"
    summary_path.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    skeleton = write_skeleton(out_root, results)

    ok_count = sum(1 for r in results if r.get("status") == "ok")
    print(f"Processed {ok_count}/{len(results)} input(s) -> {out_root}")
    print(f"Manifest: {summary_path}")
    print(f"Skeleton: {skeleton}")
    return 0 if ok_count == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
