#!/usr/bin/env python3
"""
build_scene_animations.py

Recreates frame-by-frame animations from pre-split Mogoon (モ誰) Artist Study scene clips
inside native EffectCraft projects (.ecproj) via effectcraft-cli.

Each scene clip -> its own folder under:
  assets/animations/Copying other's art to learn their secrets | Mogoon (モ誰) Artist Study [FgqpVKzuiXM]/

Method (analysis tool: reference-video-recreation / reverse-video principles):
  1. Extract the scene clip's frames at native 24fps (854x480) with ffmpeg.
  2. Measure timing, bounding boxes, palette, and easing frame by frame.
  3. Build the layers natively in EffectCraft at 1920x1080 @ 24fps using the exact
     reference colors (NOT forced monochrome).
  4. Animate frame-accurately with keyframes / in-out points.
  5. Render QA frames and compare against the reference frames.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

SKILL_ROOT = "/home/lucius-coder/.agents/skills/tppo-filmcraft-editor"
VIDEO_NAME = "Copying other’s art to learn their secrets ｜ Mogoon (モ誰) Artist Study [FgqpVKzuiXM]"
SRC_DIR = os.path.join("/home/lucius-coder/Videos/tppo", VIDEO_NAME)
OUT_ROOT = os.path.join(SKILL_ROOT, "assets", "animations", VIDEO_NAME)

W, H, FPS = 1920, 1080, 24
SX = W / 854.0
SY = H / 480.0


def ec(*args, capture=True, timeout=300):
    argv = ["effectcraft-cli", *args]
    r = subprocess.run(argv, capture_output=True, text=True, timeout=timeout)
    if r.returncode != 0:
        raise RuntimeError(f"effectcraft-cli failed: {argv}\n{r.stderr or r.stdout}")
    return r.stdout


def create_project(ecproj, comp_params, layers):
    """layers: list of (command_id, params)."""
    if os.path.exists(ecproj):
        os.remove(ecproj)
    argv = ["--empty", "--save-as", ecproj, "run"]
    for cid, params in [("comp.new", comp_params), *layers]:
        argv.extend([cid, json.dumps(params)])
    ec(*argv)
    return ecproj


def run_jsx(ecproj, code):
    fd, path = tempfile.mkstemp(suffix=".jsx")
    os.close(fd)
    try:
        with open(path, "w") as f:
            f.write(code)
        return ec("--project", ecproj, "--save", "script", path)
    finally:
        os.remove(path)


def render_frame(ecproj, frame, out_png, comp="-"):
    ec("--project", ecproj, "render-frame", "--comp", comp, "--frame", str(frame), "--out", out_png)


def build_scene_001():
    """Scene-001: 'THIS' -> 'IS' hard-cut kinetic word swap on #000000 with tiny #B505FF
    chrome labels (reference: 854x480, 18 frames, swap at frame 13)."""
    folder = os.path.join(OUT_ROOT, "scene-001")
    os.makedirs(folder, exist_ok=True)
    ecproj = os.path.join(folder, "scene-001.ecproj")
    dur = 18 / 24.0

    fill = "#B505FF"
    layers = [
        # center kinetic words (exact #B505FF on #000000)
        ("layer.newText", {"text": "THIS", "name": "L02-text-word-this",
                           "position": [957, 711], "font": "AllRoundGothic-Bold",
                           "size": 546, "hScale": 65.5, "fill": fill}),
        ("layer.newText", {"text": "IS", "name": "L03-text-word-is",
                           "position": [956.5, 711], "font": "AllRoundGothic-Bold",
                           "size": 546, "hScale": 75.3, "fill": fill}),
        # top-left chrome
        ("layer.newShape", {"kind": "rect", "name": "L04-shape-tl-square",
                            "size": [10, 10], "fill": fill, "position": [66, 66]}),
        ("layer.newText", {"text": "Artist Study: Mogoon (モ誰)", "name": "L05-text-tl-label",
                           "position": [182, 73], "font": "AllRoundGothic-Medium",
                           "size": 18, "hScale": 87, "fill": fill}),
        # bottom chrome
        ("layer.newText", {"text": "Illustration Copy Practice --", "name": "L06-text-bl-label",
                           "position": [163, 1021], "font": "AllRoundGothic-Medium",
                           "size": 18, "hScale": 86.7, "fill": fill}),
        ("layer.newText", {"text": "12日目, 靈感降臨", "name": "L07-text-br-label",
                           "position": [572, 1022], "font": "Noto Sans JP",
                           "size": 16, "hScale": 92, "fill": fill}),
    ]
    create_project(ecproj, {
        "name": "scene-001", "width": W, "height": H, "frameRate": FPS,
        "duration": dur, "background": "#000000",
    }, layers)

    run_jsx(ecproj, """
var comp = app.project.activeItem;
var cut = 13/24;
comp.layer("L02-text-word-this").outPoint = cut;
comp.layer("L03-text-word-is").inPoint = cut;
writeLn("scene-001 timing locked");
""")

    # QA renders
    for f in (0, 12, 13, 17):
        render_frame(ecproj, f, os.path.join(folder, f"preview_f{f:02d}.png"))

    meta = {
        "scene": "Scene-001",
        "source_clip": os.path.join(SRC_DIR, f"{VIDEO_NAME}-Scene-001.mp4"),
        "canvas": {"width": W, "height": H, "fps": FPS},
        "duration_s": dur,
        "frames": 18,
        "colors": {"background": "#000000", "text": "#B505FF"},
        "typography": {"family": "AllRoundGothic", "weights": ["Bold", "Medium"], "jp": "Noto Sans JP"},
        "animations": [
            {
                "name": "kinetic-word-swap",
                "type": "hard-cut swap",
                "cuts": [{"frame": 13, "time_s": round(13 / 24.0, 4)}],
                "words": [
                    {"text": "THIS", "frames": "0-12", "bbox_ref_854x480": [261, 155, 329, 165],
                     "bbox_1080p": [587, 349, 740, 371]},
                    {"text": "IS", "frames": "13-17", "bbox_ref_854x480": [360, 155, 138, 165],
                     "bbox_1080p": [809, 349, 310, 371]},
                ],
                "easing": "none (hard cut)",
            }
        ],
        "chrome": {
            "top_left": {"square_ref": [28, 28, 4, 4], "label": "Artist Study: Mogoon (モ誰)"},
            "bottom_left": {"bbox_ref": [27, 448, 84, 6], "label": "Illustration Copy Practice --"},
            "bottom_right": {"bbox_ref": [230, 448, 50, 7], "label": "12日目, 靈感降臨"},
        },
        "asset_slots": [],
    }
    with open(os.path.join(folder, "meta.json"), "w") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)
    return ecproj


SCENES = {
    1: build_scene_001,
}


if __name__ == "__main__":
    only = [int(a) for a in sys.argv[1:] if a.isdigit()]
    for num, fn in SCENES.items():
        if only and num not in only:
            continue
        print(f"building scene-{num:03d}...")
        print(" ->", fn())
