#!/usr/bin/env python3
"""Match Cut 1:2 Ratio, Irregular Difference-Glitch & Continuous Drift Calculator.

Computes exact frame counts, milliseconds, GSAP/Fusion timing parameters, irregular
Difference-blend glitch slices, and subtle continuous scale-drift increments for any FPS.
Uses Python 3 stdlib only.
"""

from __future__ import annotations

import argparse
import json
import sys


def compute_timings(fps: float, pre_frames: int, clip_duration: float, drift_pct_per_sec: float) -> dict:
    frame_ms = 1000.0 / fps
    post_frames = pre_frames * 2  # Strict 1:2 Match Cut Timing Law
    total_frames = pre_frames + post_frames
    pre_s = pre_frames / fps
    post_s = post_frames / fps

    # Irregular Difference-blend glitch pattern scaled safely for 24-60fps
    scale = max(1, round(fps / 30.0))
    glitch_slices = [
        {"offset_frames": 0 * scale, "duration_frames": 2 * scale, "state": "ON"},
        {"offset_frames": 2 * scale, "duration_frames": 1 * scale, "state": "OFF"},
        {"offset_frames": 3 * scale, "duration_frames": 1 * scale, "state": "ON (CUT FRAME)"},
        {"offset_frames": 4 * scale, "duration_frames": 2 * scale, "state": "OFF"},
        {"offset_frames": 6 * scale, "duration_frames": 3 * scale, "state": "ON"},
    ]

    end_scale = round(1.0 + (drift_pct_per_sec / 100.0) * clip_duration, 4)

    return {
        "fps": fps,
        "frame_ms": round(frame_ms, 3),
        "match_cut_1_to_2": {
            "pre_cut_frames": pre_frames,
            "pre_cut_ms": round(pre_frames * frame_ms, 2),
            "pre_cut_s": round(pre_s, 4),
            "pre_cut_gsap_ease": "power3.in",
            "post_cut_frames": post_frames,
            "post_cut_ms": round(post_frames * frame_ms, 2),
            "post_cut_s": round(post_s, 4),
            "post_cut_gsap_ease": "power4.out",
            "total_frames": total_frames,
            "total_ms": round(total_frames * frame_ms, 2),
        },
        "difference_glitch_irregular": {
            "blend_mode": "difference",
            "fill_color": "#FFFFFF",
            "total_frames": 9 * scale,
            "total_ms": round(9 * scale * frame_ms, 2),
            "slices": glitch_slices,
        },
        "continuous_micro_drift": {
            "clip_duration_s": clip_duration,
            "clip_frames": int(round(clip_duration * fps)),
            "drift_pct_per_sec": drift_pct_per_sec,
            "start_scale": 1.0,
            "end_scale": end_scale,
            "end_scale_pct": f"{end_scale * 100:.2f}%",
            "ease": "none",
        },
    }


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Calculate exact 1:2 Match Cut timings, irregular Difference-Glitch slices, and continuous scale drift."
    )
    ap.add_argument("--fps", type=float, default=30.0, help="Timeline FPS (e.g. 24, 25, 29.97, 30, 60; default: 30)")
    ap.add_argument("--pre-frames", type=int, default=5, help="Pre-cut acceleration frames (post-cut will be 2x; default: 5)")
    ap.add_argument("--clip-duration", type=float, default=4.0, help="Clip duration in seconds for micro-drift calc (default: 4.0)")
    ap.add_argument("--drift-rate", type=float, default=0.6, help="Continuous zoom drift percent per second (default: 0.6%%/s)")
    ap.add_argument("--json", action="store_true", help="Output pure JSON")
    args = ap.parse_args()

    if args.fps <= 0 or args.pre_frames <= 0 or args.clip_duration <= 0:
        print("Error: --fps, --pre-frames, and --clip-duration must be > 0", file=sys.stderr)
        return 1

    data = compute_timings(args.fps, args.pre_frames, args.clip_duration, args.drift_rate)
    if args.json:
        print(json.dumps(data, indent=2))
        return 0

    mc = data["match_cut_1_to_2"]
    gl = data["difference_glitch_irregular"]
    dr = data["continuous_micro_drift"]
    print(f"=== Transitions & Pacing Calculator ({data['fps']} fps | 1f = {data['frame_ms']} ms) ===")
    print(f"\n[1] Match Cut 1:2 Law")
    print(f"    Pre-cut  (1x): {mc['pre_cut_frames']} f ({mc['pre_cut_ms']} ms / {mc['pre_cut_s']}s) -> ease: {mc['pre_cut_gsap_ease']}")
    print(f"    Post-cut (2x): {mc['post_cut_frames']} f ({mc['post_cut_ms']} ms / {mc['post_cut_s']}s) -> ease: {mc['post_cut_gsap_ease']}")
    print(f"    Total window : {mc['total_frames']} f ({mc['total_ms']} ms)")
    print(f"\n[2] Zero-Plugin Difference Glitch ({gl['total_frames']} f / {gl['total_ms']} ms)")
    for s in gl["slices"]:
        print(f"    +f{s['offset_frames']:02d} ({s['duration_frames']}f): {s['state']}")
    print(f"\n[3] Continuous Micro-Drift (Zero Dead Frames)")
    print(f"    {dr['clip_duration_s']}s ({dr['clip_frames']} f) @ {dr['drift_pct_per_sec']}%/s -> Scale 100.00% -> {dr['end_scale_pct']} (ease: {dr['ease']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
