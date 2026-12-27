#!/usr/bin/env python3
"""Build scene-012 EffectCraft project (Mogoon Artist Study) — static design.

Reference: Scene-012.mp4 · 854x480 · 24 fps · 122 frames (5.083 s) — a static design (no motion):
  - black canvas with very faint purple "speed line" rays radiating from the centre of the video rect
  - a centred vertical b-roll video (replaced by a clean swappable PLACEHOLDER_VIDEO rect, avg fill)
  - purple chrome captions: TL "■ Artist Study: Mogoon (モ誰)", BL "Illustration Copy Practice",
    BR "12日目, 蕾電将軍 (Raiden Shogun)"
  - a hard-cut yellow subtitle "Along the video, I'll be showing you what I've learned from this study"
    appears at Scene-012 f98 and stays to the end.
"""
import json, os, shutil, subprocess, tempfile

import cv2
import numpy as np

SKILL_ROOT = "/home/lucius-coder/.agents/skills/tppo-filmcraft-editor"
VIDEO_NAME = "Copying other’s art to learn their secrets ｜ Mogoon (モ誰) Artist Study [FgqpVKzuiXM]"
OUT_ROOT = os.path.join(SKILL_ROOT, "assets", "animations", VIDEO_NAME)
SCENE_DIR = os.path.join(OUT_ROOT, "scene-012")

W, H, FPS = 1920, 1080, 24
FRAMES = 122
DUR = FRAMES / 24.0
SX = 1920.0 / 854.0
SY = 1080.0 / 480.0
COMP = "scene-012"

BLACK = "#000000"
CHROME = "#8A20C8"
YELLOW = "#FCFC94"
VIDEO_FILL = "#644266"   # average colour of the b-roll region

# radial speed lines: (angle_deg from centre, outer radius ref px, excess brightness 0..50)
RAY_CENTER = (426.5, 239.0)
RAYS = [
    (-165.75, 420, 40), (-162.25, 312, 40), (-155.75, 216, 26), (-62.25, 260, 22), (-55.75, 280, 40),
    (-46.25, 328, 14), (-42.75, 324, 20), (-40.25, 360, 30), (-36.25, 376, 36), (-31.25, 260, 30),
    (-27.75, 472, 28), (-24.75, 468, 26), (-14.25, 208, 24), (-10.75, 404, 26), (-7.75, 428, 28),
    (-0.25, 140, 26), (1.75, 148, 24), (3.25, 144, 26), (14.25, 304, 32), (20.25, 448, 48),
    (42.25, 196, 46), (44.75, 196, 44), (52.75, 288, 50), (105.75, 248, 44), (123.75, 288, 50),
    (141.75, 388, 44), (162.75, 444, 30),
]
RAY_WIDTH_REF = 2.0
RAY_R0 = 62.0   # starts just outside the video rect

# text layers: name, text, font, ink box ref px (x0,x1,y0,y1), fill, stroke width comp px (0 = none)
TEXTS = [
    ("CHROME_TL", "Artist Study: Mogoon (モ誰)", "AllRoundGothic-Medium", (36, 127, 26, 34), CHROME, 0.0),
    ("CHROME_BL", "Illustration Copy Practice", "AllRoundGothic-Medium", (27, 111, 448, 455), CHROME, 0.0),
    ("CHROME_BR", "12日目, 蕾電将軍 (Raiden Shogun)", "AllRoundGothic-Medium", (720, 827, 448, 455), CHROME, 0.0),
    ("SUB_1", "Along the video, I'll be showing you what I've learned from this study",
     "AllRoundGothic-Demi", (158, 694, 435, 452), YELLOW, 2.8),
]
SUBTITLE_ON_FRAME = 98   # 1-based Scene-012 frame where SUB_1 hard-cuts in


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


def calibrate_text_metrics(pairs):
    uniq = []
    for text, font in pairs:
        if (text, font) not in uniq:
            uniq.append((text, font))
    tmpdir = tempfile.mkdtemp(prefix="ectext_")
    proj = os.path.join(tmpdir, "cal.ecproj")
    try:
        ec(["--empty", "--save-as", proj, "exec", "comp.new", "--params",
            json.dumps({"name": "cal", "width": W, "height": H, "frameRate": FPS, "duration": 1.0,
                        "background": "#000000", "open": True})])
        cmds = []
        places = []
        for i, (text, font) in enumerate(uniq):
            px, py = 60.0, 44.0 + i * 46.0
            places.append((px, py))
            cmds.append(("layer.newText", {
                "text": text, "name": "C%03d" % i, "position": [px, py], "font": font,
                "size": 33.0, "fill": "#FFFFFF", "justify": "left"}))
        run_cmds_file(proj, cmds)
        out = os.path.join(tmpdir, "cal.png")
        ec(["render-frame", "--comp", "cal", "--frame", "0", "--out", out], project=proj)
        img = cv2.imread(out, cv2.IMREAD_GRAYSCALE)
        metrics = {}
        for i, key in enumerate(uniq):
            px, base = places[i]
            x0w, y0w = int(px) - 20, int(base) - 30
            band = img[max(0, y0w):int(base) + 14, max(0, x0w):W]
            m = band > 50
            yy, xx = np.where(m)
            x0, x1 = int(max(0, x0w) + xx.min()), int(max(0, x0w) + xx.max())
            y0, y1 = int(max(0, y0w) + yy.min()), int(max(0, y0w) + yy.max())
            metrics[key] = dict(w33=x1 - x0 + 1, h33=y1 - y0 + 1, offx33=x0 - px,
                                top33=y0 - base, bot33=y1 - base)
        return metrics
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def solve_texts(metrics):
    out = []
    for name, text, font, box, fill, sw in TEXTS:
        m = metrics[(text, font)]
        x0, x1, y0, y1 = box
        # ink box includes the stroke -> shrink by half the stroke width on each side
        tx0, tx1 = x0 * SX + sw / 2.0, x1 * SX - sw / 2.0
        ty0, ty1 = y0 * SY + sw / 2.0, y1 * SY - sw / 2.0
        size = 33.0 * (ty1 - ty0) / m["h33"]
        k = size / 33.0
        hscale = 100.0 * (tx1 - tx0) / (m["w33"] * k)
        posx = tx0 - m["offx33"] * k
        baseline = ty1 - m["bot33"] * k
        out.append({"name": name, "text": text, "font": font, "size": round(size, 2),
                    "hScale": round(hscale, 2), "x": round(posx, 2), "y": round(baseline, 2),
                    "fill": fill, "strokeWidth": sw})
    return out


def build():
    os.makedirs(SCENE_DIR, exist_ok=True)
    ecproj = os.path.join(SCENE_DIR, f"{COMP}.ecproj")

    print("calibrating text metrics...")
    metrics = calibrate_text_metrics([(t[1], t[2]) for t in TEXTS])
    sol = solve_texts(metrics)
    for s in sol:
        print("  %-10s size %5.2f hScale %6.2f x %7.1f y %6.1f  %r" % (
            s["name"], s["size"], s["hScale"], s["x"], s["y"], s["text"]))

    if os.path.exists(ecproj):
        os.remove(ecproj)
    ec(["--empty", "--save-as", ecproj, "exec", "comp.new", "--params",
        json.dumps({"name": COMP, "width": W, "height": H, "frameRate": FPS, "duration": DUR,
                    "background": BLACK, "open": True})])
    ec(["exec", "comp.settings", "--params",
        json.dumps({"comp": COMP, "frameRate": FPS, "duration": DUR, "background": BLACK})],
       project=ecproj, save=True)

    cmds = []
    # radial speed lines (thin open paths with stroke, behind the video)
    for i, (ang, r1, e) in enumerate(RAYS):
        th = np.deg2rad(ang)
        bx = cx(RAY_CENTER[0] + RAY_R0 * np.cos(th))
        by = cy(RAY_CENTER[1] + RAY_R0 * np.sin(th))
        ex = cx(RAY_CENTER[0] + r1 * np.cos(th))
        ey = cy(RAY_CENTER[1] + r1 * np.sin(th))
        # colour from measured purple excess ratio (R,G,B) = e * (1.43, 0.82, 2.13)
        col = "#%02X%02X%02X" % tuple(int(min(255, c * e * 0.26)) for c in (1.43, 0.82, 2.13))
        nm = "RAY_%02d" % (i + 1)
        cmds.append(("layer.newShape", {"kind": "none", "name": nm}))
        cmds.append(("shape.newPath", {
            "layer": nm, "vertices": [[bx, by], [ex, ey]], "closed": False, "space": "comp",
            "fill": False, "stroke": col, "strokeWidth": round(RAY_WIDTH_REF * SX, 2)}))
        cmds.append(("prop.set", {"layer": nm, "path": "contents/group/contents/stroke/cap", "value": 1}))
    # vertical video placeholder (swappable)
    cmds.append(("layer.newShape", {"kind": "rect", "name": "PLACEHOLDER_VIDEO",
                                    "size": [cx(221.0), cy(462.0)],
                                    "position": [cx(316.0) + cx(221.0) / 2.0, cy(8.0) + cy(462.0) / 2.0],
                                    "fill": VIDEO_FILL}))
    # TL bullet
    cmds.append(("layer.newShape", {"kind": "rect", "name": "CHROME_BULLET", "size": [cx(4.0), cy(4.0)],
                                    "position": [cx(30.0), cy(30.0)], "fill": CHROME}))
    # text layers
    for s in sol:
        p = {"text": s["text"], "name": s["name"], "position": [s["x"], s["y"]], "font": s["font"],
             "size": s["size"], "fill": s["fill"], "justify": "left", "hScale": s["hScale"]}
        if s["strokeWidth"] > 0:
            p.update({"stroke": BLACK, "applyFill": True, "applyStroke": True,
                      "strokeWidth": s["strokeWidth"], "strokeOverFill": False, "lineJoin": "round"})
        cmds.append(("layer.newText", p))
    run_cmds_file(ecproj, cmds)

    # subtitle hard-cut at Scene-012 f98 (comp frame 97): opacity 0 until t=(98-1)/24, then 100
    t_on = round((SUBTITLE_ON_FRAME - 1) / float(FPS), 5)
    key_cmds = [
        ("prop.addKey", {"layer": "SUB_1", "path": "transform/opacity", "time": 0.0, "timeBase": "comp", "value": 0}),
        ("prop.addKey", {"layer": "SUB_1", "path": "transform/opacity", "time": t_on, "timeBase": "comp", "value": 100}),
    ]
    run_cmds_file(ecproj, key_cmds)
    print("done —", ecproj)


if __name__ == "__main__":
    build()
