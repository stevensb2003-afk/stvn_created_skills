#!/usr/bin/env python3
"""Local Video Object Separation CLI — Dual Engine: Meta SAM 3 (text/multi-object) & SAM 2.1 (points).

Runs 100% locally on Apple Silicon (MPS), NVIDIA CUDA, or CPU via Hugging Face `transformers`.
Outputs per-frame binary PNG masks, a green-highlighted QA preview MP4 (with original audio),
and optional solid chroma-green screen MP4 for HyperFrames / DaVinci Resolve / After Effects.
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any


def detect_hf_auth() -> tuple[bool, str]:
    if os.environ.get("HF_TOKEN") or os.environ.get("HUGGING_FACE_HUB_TOKEN"):
        return True, "env"
    tok = Path.home() / ".cache" / "huggingface" / "token"
    if tok.is_file() and tok.stat().st_size > 0:
        return True, "cache_token"
    try:
        from huggingface_hub import get_token  # type: ignore

        if get_token():
            return True, "hf_hub"
    except Exception:
        pass
    return False, "none"


def list_cached_sam_models() -> list[str]:
    hub = Path.home() / ".cache" / "huggingface" / "hub"
    if not hub.is_dir():
        return []
    return sorted(p.name for p in hub.iterdir() if p.is_dir() and "sam" in p.name.lower())


def pick_device_and_sam2_model() -> tuple[str, str]:
    import torch  # type: ignore

    if torch.cuda.is_available():
        gb = torch.cuda.get_device_properties(0).total_memory / 1e9
        return "cuda", "facebook/sam2.1-hiera-" + ("large" if gb >= 12 else "base-plus")
    if getattr(torch.backends, "mps", None) and torch.backends.mps.is_available():
        return "mps", "facebook/sam2.1-hiera-base-plus"
    return "cpu", "facebook/sam2.1-hiera-tiny"


def run_doctor(as_json: bool = False) -> int:
    info: dict[str, Any] = {
        "os": platform.system(),
        "arch": platform.machine(),
        "python": sys.version.split()[0],
        "python_executable": sys.executable,
        "ffmpeg": shutil.which("ffmpeg"),
        "ffprobe": shutil.which("ffprobe"),
        "cached_sam_models": list_cached_sam_models(),
    }
    hf_ok, hf_src = detect_hf_auth()
    info["hf_auth"] = {"logged_in": hf_ok, "source": hf_src}

    try:
        import torch  # type: ignore

        dev, sam2_default = pick_device_and_sam2_model()
        info["torch"] = {
            "version": torch.__version__,
            "device": dev,
            "cuda": torch.cuda.is_available(),
            "mps": bool(getattr(torch.backends, "mps", None) and torch.backends.mps.is_available()),
            "recommended_sam2_model": sam2_default,
        }
    except Exception as exc:
        info["torch"] = {"error": str(exc)}

    try:
        import transformers  # type: ignore

        info["transformers"] = {
            "version": transformers.__version__,
            "sam2_video": hasattr(transformers, "Sam2VideoModel"),
            "sam3_video": hasattr(transformers, "Sam3VideoModel"),
        }
    except Exception as exc:
        info["transformers"] = {"error": str(exc)}

    try:
        import cv2  # type: ignore

        info["opencv"] = cv2.__version__
    except Exception as exc:
        info["opencv"] = f"MISSING ({exc})"

    if as_json:
        print(json.dumps(info, indent=2))
        return 0

    print("=== Video Object Separation Doctor (SAM 3 + SAM 2.1) ===")
    print(f"OS / Arch   : {info['os']} ({info['arch']})")
    print(f"Python      : {info['python']} ({info['python_executable']})")
    print(f"FFmpeg      : {info['ffmpeg'] or 'MISSING'}")
    print(f"FFprobe     : {info['ffprobe'] or 'MISSING'}")
    t = info["torch"]
    if "error" in t:
        print(f"PyTorch     : MISSING ({t['error']})")
    else:
        print(f"PyTorch     : {t['version']} | device={t['device']} (mps={t['mps']}, cuda={t['cuda']})")
        print(f"SAM 2.1 rec : {t['recommended_sam2_model']}")
    tr = info["transformers"]
    if "error" in tr:
        print(f"Transformers: MISSING ({tr['error']})")
    else:
        print(f"Transformers: {tr['version']} | SAM2={tr['sam2_video']} | SAM3={tr['sam3_video']}")
    print(f"OpenCV      : {info['opencv']}")
    print(f"HF Auth     : {'OK (' + hf_src + ')' if hf_ok else 'NOT LOGGED IN (needed for gated facebook/sam3)'}")
    print(f"Cached SAM  : {info['cached_sam_models'] or 'none yet'}")
    return 0


def read_frames(video_path: Path, start: int, end: int, work_width: int) -> tuple[list[Any], float, tuple[int, int]]:
    import cv2  # type: ignore

    cap = cv2.VideoCapture(str(video_path))
    if not cap.isOpened():
        raise RuntimeError(f"Could not open video: {video_path}")
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) or 0
    fps = float(cap.get(cv2.CAP_PROP_FPS) or 30.0)
    orig_w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    orig_h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    if end < 0 or (total > 0 and end >= total):
        end = max(start, total - 1)

    cap.set(cv2.CAP_PROP_POS_FRAMES, start)
    frames = []
    target_w = min(work_width, orig_w) if work_width > 0 else orig_w
    target_h = max(2, int(round(orig_h * (target_w / orig_w))))
    for _ in range(start, end + 1):
        ok, bgr = cap.read()
        if not ok:
            break
        resized = cv2.resize(bgr, (target_w, target_h)) if target_w != orig_w else bgr
        frames.append(cv2.cvtColor(resized, cv2.COLOR_BGR2RGB))
    cap.release()
    if not frames:
        raise RuntimeError(f"No frames decoded in range [{start}..{end}] from {video_path}")
    return frames, fps, (orig_w, orig_h)


def save_grid_preview(video_path: Path, frame_idx: int, out_path: Path, work_width: int) -> Path:
    import cv2  # type: ignore

    frames, _, _ = read_frames(video_path, frame_idx, frame_idx, work_width)
    im = cv2.cvtColor(frames[0], cv2.COLOR_RGB2BGR)
    h, w = im.shape[:2]
    step_x = max(60, w // 10)
    step_y = max(60, h // 12)
    for x in range(0, w, step_x):
        cv2.line(im, (x, 0), (x, h), (0, 255, 255), 1)
        cv2.putText(im, str(x), (x + 3, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)
    for y in range(0, h, step_y):
        cv2.line(im, (0, y), (w, y), (0, 255, 255), 1)
        cv2.putText(im, str(y), (4, max(16, y - 4)), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(out_path), im)
    return out_path


def parse_points_and_labels(points_str: str, labels_str: str) -> tuple[list[list[float]], list[int]]:
    pts = []
    for pair in points_str.split(";"):
        pair = pair.strip()
        if not pair:
            continue
        xs, ys = pair.split(",")
        pts.append([float(xs.strip()), float(ys.strip())])
    lbls = [int(x.strip()) for x in labels_str.split(",") if x.strip()]
    if len(pts) != len(lbls) or not pts:
        raise ValueError(f"Points ({len(pts)}) and labels ({len(lbls)}) must be non-empty and equal length.")
    return pts, lbls


def separate_with_sam2(
    video_path: Path,
    start: int,
    end: int,
    pts: list[list[float]],
    lbls: list[int],
    model_id: str | None,
    work_width: int,
    chunk_size: int,
) -> tuple[dict[int, Any], str]:
    import numpy as np  # type: ignore
    import torch  # type: ignore
    from transformers import Sam2VideoModel, Sam2VideoProcessor  # type: ignore

    dev, default_model = pick_device_and_sam2_model()
    chosen_model = model_id or default_model
    print(f"[SAM 2.1] device={dev} | model={chosen_model}")

    model = Sam2VideoModel.from_pretrained(chosen_model).to(dev).eval()
    proc = Sam2VideoProcessor.from_pretrained(chosen_model)

    def _run_chunk(frames_chunk: list[Any], seed_mask: Any = None) -> dict[int, Any]:
        h_c, w_c = frames_chunk[0].shape[:2]
        session = proc.init_video_session(
            video=frames_chunk,
            inference_device=dev,
            video_storage_device="cpu",
            inference_state_device="cpu",
            dtype=torch.float32,
        )
        if seed_mask is None:
            proc.add_inputs_to_inference_session(
                inference_session=session,
                frame_idx=0,
                obj_ids=1,
                input_points=[[pts]],
                input_labels=[[lbls]],
            )
        else:
            proc.add_inputs_to_inference_session(
                inference_session=session,
                frame_idx=0,
                obj_ids=1,
                input_masks=seed_mask.astype(np.uint8),
            )
        chunk_out: dict[int, Any] = {}
        with torch.inference_mode():
            model(inference_session=session, frame_idx=0)
            for out in model.propagate_in_video_iterator(session, start_frame_idx=0):
                m = proc.post_process_masks([out.pred_masks], original_sizes=[[h_c, w_c]], binarize=True)[0]
                chunk_out[int(out.frame_idx)] = m.squeeze().cpu().numpy().astype(bool)
        return chunk_out

    all_masks: dict[int, Any] = {}
    cur = start
    seed = None
    # Determine real end frame once
    _, _, _ = read_frames(video_path, start, start, work_width)
    import cv2  # type: ignore

    cap = cv2.VideoCapture(str(video_path))
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) or 0
    cap.release()
    real_end = end if (end >= 0 and (total == 0 or end < total)) else max(start, total - 1)

    while cur <= real_end:
        hi = min(real_end, cur + chunk_size)
        frames_chunk, _, _ = read_frames(video_path, cur, hi, work_width)
        res = _run_chunk(frames_chunk, seed_mask=seed)
        for k, mask in res.items():
            all_masks[cur + k] = mask
        if hi >= real_end:
            break
        seed = res[len(frames_chunk) - 1]
        cur = hi
    return all_masks, chosen_model


def separate_with_sam3(
    video_path: Path,
    start: int,
    end: int,
    text_prompts: list[str],
    model_id: str | None,
    work_width: int,
) -> tuple[dict[int, Any], dict[int, dict[int, Any]], str]:
    import numpy as np  # type: ignore
    import torch  # type: ignore
    from transformers import Sam3VideoModel, Sam3VideoProcessor  # type: ignore

    dev, _ = pick_device_and_sam2_model()
    chosen_model = model_id or "facebook/sam3"
    dtype = torch.bfloat16 if dev in ("cuda", "mps") else torch.float32
    print(f"[SAM 3] device={dev} | dtype={dtype} | model={chosen_model} | prompts={text_prompts}")

    frames, _, _ = read_frames(video_path, start, end, work_width)
    h_w, w_w = frames[0].shape[:2]

    model = Sam3VideoModel.from_pretrained(chosen_model).to(dev, dtype=dtype).eval()
    proc = Sam3VideoProcessor.from_pretrained(chosen_model)

    session = proc.init_video_session(
        video=frames,
        inference_device=dev,
        video_storage_device="cpu",
        inference_state_device="cpu",
        dtype=dtype,
    )
    session = proc.add_text_prompt(inference_session=session, text=text_prompts if len(text_prompts) > 1 else text_prompts[0])

    combined_masks: dict[int, Any] = {}
    per_object_masks: dict[int, dict[int, Any]] = {}
    with torch.inference_mode():
        for out in model.propagate_in_video_iterator(session, start_frame_idx=0):
            post = proc.postprocess_outputs(session, out, original_sizes=[[h_w, w_w]])
            f_abs = start + int(out.frame_idx)
            masks_t = post["masks"]  # (N, H, W) bool
            obj_ids = post["object_ids"].tolist()
            if masks_t.shape[0] == 0:
                combined_masks[f_abs] = np.zeros((h_w, w_w), dtype=bool)
            else:
                masks_np = masks_t.cpu().numpy().astype(bool)
                combined_masks[f_abs] = np.any(masks_np, axis=0)
                for oid, m_i in zip(obj_ids, masks_np):
                    per_object_masks.setdefault(int(oid), {})[f_abs] = m_i
    return combined_masks, per_object_masks, chosen_model


def render_output_video(
    video_path: Path,
    masks: dict[int, Any],
    start: int,
    end: int,
    out_mp4: Path,
    mode: str,
    feather: int,
) -> None:
    import cv2  # type: ignore
    import numpy as np  # type: ignore

    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("ffmpeg not found in PATH")

    cap = cv2.VideoCapture(str(video_path))
    fps = float(cap.get(cv2.CAP_PROP_FPS) or 30.0)
    orig_w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    orig_h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    cap.set(cv2.CAP_PROP_POS_FRAMES, start)

    k = feather if feather % 2 == 1 else feather + 1
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        ffmpeg, "-v", "error", "-y",
        "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{orig_w}x{orig_h}", "-r", f"{fps:.6f}", "-i", "-",
        "-ss", f"{start / fps:.4f}", "-t", f"{(end - start + 1) / fps:.4f}", "-i", str(video_path),
        "-map", "0:v", "-map", "1:a?",
        "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest",
        str(out_mp4),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    assert proc.stdin is not None
    for f in range(start, end + 1):
        ok, img = cap.read()
        if not ok or f not in masks:
            break
        m = cv2.resize(masks[f].astype(np.float32), (orig_w, orig_h))
        if k >= 3:
            m = cv2.GaussianBlur(m, (k, k), 0)
        img_f = img.astype(np.float32)
        if mode == "greenscreen":
            bg = np.array([0, 255, 0], np.float32)
            out_f = img_f * m[..., None] + bg * (1.0 - m[..., None])
        else:
            edge = cv2.morphologyEx((m > 0.5).astype(np.uint8), cv2.MORPH_GRADIENT, np.ones((7, 7), np.uint8)).astype(np.float32)
            glow = np.clip(cv2.GaussianBlur(edge, (37, 37), 0) * 2.5, 0, 1)[..., None]
            col = np.array([20, 255, 57], np.float32)
            out_f = img_f * (1 - m[..., None] * 0.35) + col * m[..., None] * 0.35 + col * glow * 0.9
            out_f = out_f * (1 - edge[..., None]) + np.array([220, 255, 200], np.float32) * edge[..., None]
        proc.stdin.write(np.clip(out_f, 0, 255).astype(np.uint8).tobytes())
    proc.stdin.close()
    rc = proc.wait()
    cap.release()
    if rc != 0:
        raise RuntimeError(f"ffmpeg failed with code {rc}")


def main() -> int:
    ap = argparse.ArgumentParser(description="Local frame-by-frame video object separation with Meta SAM 3 & SAM 2.1.")
    ap.add_argument("--doctor", action="store_true", help="Inspect Python, PyTorch MPS/CUDA, transformers SAM2/SAM3, HF auth & ffmpeg")
    ap.add_argument("--json", action="store_true", help="JSON output (used with --doctor)")
    ap.add_argument("--video", default=None, help="Input CFR video path (mp4/mov)")
    ap.add_argument("--out", default="work/separation", help="Output folder for masks and rendered MP4")
    ap.add_argument("--start", type=int, default=0, help="Start frame index (0-based, default: 0)")
    ap.add_argument("--end", type=int, default=-1, help="End frame index inclusive (-1 = last frame)")
    ap.add_argument("--work-width", type=int, default=960, help="Working width for segmentation (default: 960)")
    ap.add_argument("--preview", action="store_true", help="Only save START frame with coordinate grid to pick click points")
    ap.add_argument("--engine", choices=("auto", "sam3", "sam2"), default="auto", help="Model engine (default: auto)")
    ap.add_argument("--model", default=None, help="Override Hugging Face model ID")
    ap.add_argument("--text", nargs="+", default=None, help="SAM 3 open-vocabulary text prompt(s), e.g. --text 'person' 'microphone'")
    ap.add_argument("--points", default=None, help="SAM 2.1 click points in work-width coords: 'x1,y1;x2,y2'")
    ap.add_argument("--labels", default=None, help="SAM 2.1 labels matching --points (1=subject, 0=exclude): '1,0'")
    ap.add_argument("--chunk-size", type=int, default=60, help="SAM 2.1 frame chunk size (default: 60)")
    ap.add_argument("--render-mode", choices=("highlight", "greenscreen", "both"), default="highlight", help="Preview MP4 mode")
    ap.add_argument("--feather", type=int, default=5, help="Mask edge blur kernel size in pixels (default: 5)")
    args = ap.parse_args()

    if args.doctor:
        return run_doctor(as_json=args.json)

    if not args.video:
        ap.error("--video is required unless using --doctor")

    video_path = Path(args.video).expanduser().resolve()
    out_dir = Path(args.out).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    if args.preview:
        prev = save_grid_preview(video_path, args.start, out_dir / "preview_grid.jpg", args.work_width)
        print(f"Saved coordinate grid preview: {prev}")
        return 0

    hf_ok, _ = detect_hf_auth()
    engine = args.engine
    if engine == "auto":
        if args.text and hf_ok:
            engine = "sam3"
        elif args.points:
            engine = "sam2"
        elif args.text and not hf_ok:
            print(
                "Error: --text requires Meta SAM 3 (gated repo facebook/sam3), but Hugging Face auth is not configured.\n"
                "Either run `hf auth login` after accepting https://huggingface.co/facebook/sam3,\n"
                "or run `--preview` and pass `--engine sam2 --points 'x,y' --labels '1'` for offline SAM 2.1.",
                file=sys.stderr,
            )
            return 2
        else:
            ap.error("Provide --text (for SAM 3) or --points + --labels (for SAM 2.1), or run --preview first.")

    per_obj: dict[int, dict[int, Any]] = {}
    if engine == "sam3":
        if not args.text:
            ap.error("--engine sam3 requires --text prompt(s), e.g. --text 'person'")
        masks, per_obj, used_model = separate_with_sam3(video_path, args.start, args.end, args.text, args.model, args.work_width)
    else:
        if not args.points or not args.labels:
            ap.error("--engine sam2 requires --points and --labels (run --preview first to pick coordinates)")
        pts, lbls = parse_points_and_labels(args.points, args.labels)
        masks, used_model = separate_with_sam2(video_path, args.start, args.end, pts, lbls, args.model, args.work_width, args.chunk_size)

    import cv2  # type: ignore
    import numpy as np  # type: ignore

    frame_keys = sorted(masks.keys())
    real_start, real_end = frame_keys[0], frame_keys[-1]

    masks_dir = out_dir / "masks" / "subject"
    masks_dir.mkdir(parents=True, exist_ok=True)
    for f in frame_keys:
        cv2.imwrite(str(masks_dir / f"{f:05d}.png"), masks[f].astype(np.uint8) * 255)

    for oid, omap in per_obj.items():
        odir = out_dir / "masks" / f"obj_{oid:02d}"
        odir.mkdir(parents=True, exist_ok=True)
        for f, m in omap.items():
            cv2.imwrite(str(odir / f"{f:05d}.png"), m.astype(np.uint8) * 255)

    outputs: list[str] = []
    if args.render_mode in ("highlight", "both"):
        hl_mp4 = out_dir / "separated_highlight.mp4"
        render_output_video(video_path, masks, real_start, real_end, hl_mp4, "highlight", args.feather)
        outputs.append(str(hl_mp4))
    if args.render_mode in ("greenscreen", "both"):
        gs_mp4 = out_dir / "separated_greenscreen.mp4"
        render_output_video(video_path, masks, real_start, real_end, gs_mp4, "greenscreen", args.feather)
        outputs.append(str(gs_mp4))

    summary = {
        "engine": engine,
        "model": used_model,
        "frames": [real_start, real_end],
        "frame_count": len(frame_keys),
        "masks_dir": str(masks_dir),
        "multi_object_ids": sorted(per_obj.keys()),
        "videos": outputs,
    }
    (out_dir / "separation_manifest.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
