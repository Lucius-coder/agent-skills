#!/usr/bin/env python3
"""Build scene-017 EffectCraft project (Mogoon Artist Study) — b-roll + bottom design bar.

Reference: Scene-017.mp4 · 854x480 · 24 fps · 101 frames (4.208 s).
User note: "scene 17 is just video broll but do the design at the bottom".
Content: full-frame Photoshop-screen-recording b-roll (swappable PLACEHOLDER_VIDEO) + a static black
bottom bar (ref y 461..480) carrying three purple captions:
  0% completed (10..61, 466..475) · 1. Sketch (410..443, 466..473) · (Recreating line art) (770..843, 466..475).
"""
import json, os, shutil, subprocess, tempfile

import cv2
import numpy as np

SKILL_ROOT = "/home/lucius-coder/.agents/skills/tppo-filmcraft-editor"
VIDEO_NAME = "Copying other’s art to learn their secrets ｜ Mogoon (モ誰) Artist Study [FgqpVKzuiXM]"
OUT_ROOT = os.path.join(SKILL_ROOT, "assets", "animations", VIDEO_NAME)
SCENE_DIR = os.path.join(OUT_ROOT, "scene-017")

W, H, FPS = 1920, 1080, 24
FRAMES = 101
DUR = FRAMES / 24.0
SX = 1920.0 / 854.0
SY = 1080.0 / 480.0
COMP = "scene-017"

BAR = "#000000"
TXT = "#9A2FD0"
VIDEO_FILL = "#535353"   # average of the b-roll region

TEXTS = [
    ("CHROME_L", "0% completed", "AllRoundGothic-Medium", (10, 61, 466, 475), TXT),
    ("CHROME_C", "1. Sketch", "AllRoundGothic-Medium", (410, 443, 466, 473), TXT),
    ("CHROME_R", "(Recreating line art)", "AllRoundGothic-Medium", (770, 843, 466, 475), TXT),
]


def run(cmd, timeout=900):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    if r.returncode != 0:
        raise RuntimeError("CMD FAILED: " + " ".join(cmd[:4]) + "\nSTDERR:" + r.stderr[-2000:] + "\nSTDOUT:" + r.stdout[-2000:])
    return r.stdout


def ec(args, project=None, save=False, timeout=900):
    cmd = ["effectcraft-cli"]
    if project:
        cmd += ["--project", project]
    if save:
        cmd += ["--save"]
    cmd += args
    return run(cmd, timeout=timeout)


def cx(x):
    return round(x * SX, 2)


def cy(y):
    return round(y * SY, 2)


def run_cmds_file(proj, cmds):
    fd, cf = tempfile.mkstemp(suffix=".json")
    os.close(fd)
    with open(cf, "w") as f:
        for cid, params in cmds:
            f.write(json.dumps({"command": cid, "params": params}) + "\n")
    try:
        ec(["run", "--commands", cf], project=proj, save=True, timeout=1800)
    finally:
        os.remove(cf)


def calibrate(pairs):
    uniq = []
    for p in pairs:
        if p not in uniq:
            uniq.append(p)
    tmpdir = tempfile.mkdtemp(prefix="ectext_")
    proj = os.path.join(tmpdir, "cal.ecproj")
    try:
        ec(["--empty", "--save-as", proj, "exec", "comp.new", "--params",
            json.dumps({"name": "cal", "width": 1920, "height": 1080, "frameRate": FPS, "duration": 1.0,
                        "background": "#000000", "open": True})])
        cmds = []
        places = []
        for i, (text, font) in enumerate(uniq):
            px, py = 60.0, 60.0 + i * 60.0
            places.append((px, py))
            cmds.append(("layer.newText", {"text": text, "name": "C%03d" % i, "position": [px, py],
                                           "font": font, "size": 33.0, "fill": "#FFFFFF", "justify": "left"}))
        run_cmds_file(proj, cmds)
        out = os.path.join(tmpdir, "cal.png")
        ec(["render-frame", "--comp", "cal", "--frame", "0", "--out", out], project=proj)
        img = cv2.imread(out, cv2.IMREAD_GRAYSCALE)
        metrics = {}
        for i, key in enumerate(uniq):
            px, base = places[i]
            band = img[int(base) - 30:int(base) + 14, int(px) - 20:1900]
            m = band > 50
            yy, xx = np.where(m)
            x0, x1 = int(px) - 20 + xx.min(), int(px) - 20 + xx.max()
            y0, y1 = int(base) - 30 + yy.min(), int(base) - 30 + yy.max()
            metrics[key] = dict(w33=x1 - x0 + 1, h33=y1 - y0 + 1, offx33=x0 - px,
                                top33=y0 - base, bot33=y1 - base)
        return metrics
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def solve(metrics):
    out = []
    for name, text, font, box, fill in TEXTS:
        m = metrics[(text, font)]
        x0, x1, y0, y1 = box
        tx0, tx1, ty0, ty1 = x0 * SX, x1 * SX, y0 * SY, y1 * SY
        size = 33.0 * (ty1 - ty0) / m["h33"]
        k = size / 33.0
        hs = 100.0 * (tx1 - tx0) / (m["w33"] * k)
        out.append({"name": name, "text": text, "font": font, "size": round(size, 2),
                    "hScale": round(hs, 2), "x": round(tx0 - m["offx33"] * k, 2),
                    "y": round(ty1 - m["bot33"] * k, 2), "fill": fill})
    return out


def build():
    os.makedirs(SCENE_DIR, exist_ok=True)
    ecproj = os.path.join(SCENE_DIR, f"{COMP}.ecproj")
    metrics = calibrate([(t[1], t[2]) for t in TEXTS])
    sol = solve(metrics)
    if os.path.exists(ecproj):
        os.remove(ecproj)
    ec(["--empty", "--save-as", ecproj, "exec", "comp.new", "--params",
        json.dumps({"name": COMP, "width": W, "height": H, "frameRate": FPS, "duration": DUR,
                    "background": "#000000", "open": True})])
    ec(["exec", "comp.settings", "--params",
        json.dumps({"comp": COMP, "frameRate": FPS, "duration": DUR, "background": "#000000"})],
       project=ecproj, save=True)
    cmds = [
        ("layer.newShape", {"kind": "rect", "name": "PLACEHOLDER_VIDEO",
                            "size": [cx(854.0), cy(461.0)],
                            "position": [cx(427.0), cy(230.5)], "fill": VIDEO_FILL}),
        ("layer.newShape", {"kind": "rect", "name": "BOTTOM_BAR",
                            "size": [cx(854.0), cy(19.0)],
                            "position": [cx(427.0), cy(461.0) + cy(19.0) / 2.0], "fill": BAR}),
    ]
    for s in sol:
        cmds.append(("layer.newText", {"text": s["text"], "name": s["name"], "position": [s["x"], s["y"]],
                                       "font": s["font"], "size": s["size"], "fill": s["fill"],
                                       "justify": "left", "hScale": s["hScale"]}))
    run_cmds_file(ecproj, cmds)
    print("done —", ecproj)


if __name__ == "__main__":
    build()
