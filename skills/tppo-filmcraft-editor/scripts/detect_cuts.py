#!/usr/bin/env python3
"""
detect_cuts.py — 20ms RMS acoustic speech detector & frame-locked FilmCraft cut plan generator.

Outputs exact integer frame and tick coordinates (254016000000 ticks/sec) so V1 and A1
stay 100% locked with zero sub-frame drift.
"""
import argparse
import json
import math
import struct
import subprocess

TICKS_PER_SEC = 254016000000


def main():
    p = argparse.ArgumentParser(description="Detect non-silent speech segments and build frame-locked cut plan")
    p.add_argument("--audio", required=True, help="Voiceover audio/video file path")
    p.add_argument("--fps", type=int, default=30, help="Sequence integer FPS (default: 30)")
    p.add_argument("--video-offset-frames", type=int, default=0, help="Video sourceIn offset in frames relative to audio")
    p.add_argument("--thresh-db", type=float, default=-35.0, help="Speech RMS threshold in dB (default: -35.0)")
    p.add_argument("--min-gap", type=float, default=0.22, help="Minimum silence gap in seconds to split (default: 0.22)")
    p.add_argument("--pad-before", type=float, default=0.04, help="Lead padding seconds (default: 0.04)")
    p.add_argument("--pad-after", type=float, default=0.06, help="Tail padding seconds (default: 0.06)")
    p.add_argument("--out", required=True, help="Output cut_plan.json path")
    args = p.parse_args()

    wav_raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", args.audio,
        "-ac", "1", "-ar", "16000", "-f", "s16le", "-"
    ])
    samples = struct.unpack(f"<{len(wav_raw) // 2}h", wav_raw)
    sr = 16000
    total_sec = len(samples) / sr
    win = int(sr * 0.02)

    active = []
    for i in range(0, len(samples) - win, win):
        ch = samples[i:i + win]
        ms = sum(s * s for s in ch) / len(ch)
        db = 20.0 * math.log10(max(math.sqrt(ms) / 32768.0, 1e-6))
        active.append(db > args.thresh_db)

    raw_segs = []
    in_seg = False
    start = 0
    for i, a in enumerate(active):
        if a and not in_seg:
            start = i
            in_seg = True
        elif not a and in_seg:
            raw_segs.append([start, i])
            in_seg = False
    if in_seg:
        raw_segs.append([start, len(active)])

    merged = []
    for s, e in raw_segs:
        if merged and (s - merged[-1][1]) * 0.02 < args.min_gap:
            merged[-1][1] = e
        else:
            merged.append([s, e])

    clean = []
    for s, e in merged:
        if (e - s) * 0.02 >= 0.08:
            ps = max(0.0, s * 0.02 - args.pad_before)
            pe = min(total_sec, e * 0.02 + args.pad_after)
            clean.append((ps, pe))

    final = []
    for s, e in clean:
        if final and s <= final[-1][1] + 0.03:
            final[-1] = (final[-1][0], max(final[-1][1], e))
        else:
            final.append((s, e))

    tpf = TICKS_PER_SEC // args.fps
    clips = []
    tl_f = 0
    for idx, (s, e) in enumerate(final):
        sf = round(s * args.fps)
        ef = round(e * args.fps)
        if ef <= sf:
            continue
        dur = ef - sf
        clips.append({
            "idx": idx,
            "src_s": round(sf / args.fps, 3),
            "src_e": round(ef / args.fps, 3),
            "tl_s": round(tl_f / args.fps, 3),
            "tl_e": round((tl_f + dur) / args.fps, 3),
            "dur_s": round(dur / args.fps, 3),
            "tl_ticks": tl_f * tpf,
            "dur_ticks": dur * tpf,
            "src_a_ticks": sf * tpf,
            "src_v_ticks": (sf + args.video_offset_frames) * tpf,
        })
        tl_f += dur

    plan = {
        "audio": args.audio,
        "fps": args.fps,
        "ticks_per_frame": tpf,
        "video_offset_frames": args.video_offset_frames,
        "orig_seconds": round(total_sec, 2),
        "kept_seconds": round(tl_f / args.fps, 2),
        "removed_seconds": round(total_sec - tl_f / args.fps, 2),
        "clips": clips,
    }
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(plan, f, indent=2)
    print(f"Detected {len(clips)} segments: {plan['kept_seconds']}s kept / {plan['orig_seconds']}s orig (cut {plan['removed_seconds']}s)")


if __name__ == "__main__":
    main()
