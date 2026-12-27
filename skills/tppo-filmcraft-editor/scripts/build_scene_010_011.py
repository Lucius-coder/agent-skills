#!/usr/bin/env python3
"""Build scene-010-011 EffectCraft project (Mogoon Artist Study).

Reference: Scene-010.mp4 ending (f107-109) + Scene-011.mp4 (f1-107) = ONE continuous 110-frame
animation (combined 1-based F1..F110: F1-3 = Scene-010 f107-109, F4-110 = Scene-011 f1-107).

Content (measured from the reference at 854x480 with OpenCV):
  - A dark Photoshop + Coloso course-page app screen (rebuilt as a native editable mock; the artwork
    canvas is a swappable PLACEHOLDER_APP_ARTWORK rect; the Photoshop side panels live in the nested
    comp PS_UI with a gaussian blur to match the soft reference look).
  - The purple "Artist Study workflow" diagram (7 outlined pills, 7 AllRoundGothic-Bold labels,
    5 curved connectors, 3 chrome captions + bullet) fades in over 10 frames.
  - The app screen fades to a 4.65% ghost (it never reaches black in the reference; the ghost stays
    visible behind the diagram for the rest of Scene-011) and keeps its tiny slow zoom (~+0.028%/frame).

Measured per-frame opacities (least-squares against the reference frames):
  APP_OPACITY  = 0.953, 0.905, 0.855, 0.776, 0.736, 0.664, 0.577, 0.482, 0.349, 0.0465 (then hold)
  DIAG_OPACITY = 0.31, 0.51, 0.57, 0.82, 0.86, 0.89, 0.94, 0.97, 1.0, 1.0 (then hold)

Text layers are auto-calibrated: every string is rendered once at size 33 in a scratch project to
measure its ink metrics, then size / horizontal scale / position are solved so the rendered ink box
matches the measured reference ink box.
"""
import json, os, shutil, subprocess, tempfile

import cv2
import numpy as np

SKILL_ROOT = "/home/lucius-coder/.agents/skills/tppo-filmcraft-editor"
VIDEO_NAME = "Copying other’s art to learn their secrets ｜ Mogoon (モ誰) Artist Study [FgqpVKzuiXM]"
OUT_ROOT = os.path.join(SKILL_ROOT, "assets", "animations", VIDEO_NAME)
SCENE_DIR = os.path.join(OUT_ROOT, "scene-010-011")

W, H, FPS = 1920, 1080, 24
FRAMES = 110
DUR = FRAMES / 24.0
SX = 1920.0 / 854.0
SY = 1080.0 / 480.0
COMP = "scene-010-011"

BLACK = "#000000"
PURPLE = "#B400FC"       # diagram label fill (measured 181,5,253)
PILL_STROKE = "#5B2871"  # pill outlines (dim; measured peak ~68,30,85 at 1.2 ref px)
PILL_STROKE_W = 1.2      # ref px
CONN_COLOR = "#B836F5"   # connectors (matches reference ink: peak ~170,48,227 after AA)
CHROME = "#8A20C8"       # small chrome captions

# app screen palette (sampled from Scene-010 f106)
APP_WORKSPACE = "#272727"
APP_DARK = "#111111"
APP_PANEL = "#262626"
APP_PANE = "#535054"
APP_SCROLL = "#6D6A6E"
APP_ORANGE = "#8E6140"
APP_RED = "#8C4C52"
APP_HILITE = "#696969"
APP_ART = "#70696C"      # average colour of the artwork area (swappable placeholder)
APP_TEXT = "#F2F2F2"
APP_TEXT_DIM = "#9A9A9A"
APP_LINE = "#4A4A4A"

# ------------------------------------------------------------------ fade keys (measured)

APP_OPACITY = {1: 0.953, 2: 0.905, 3: 0.855, 4: 0.776, 5: 0.736, 6: 0.664, 7: 0.577, 8: 0.482,
               9: 0.349, 10: 0.0465}
DIAG_OPACITY = {1: 0.31, 2: 0.51, 3: 0.57, 4: 0.82, 5: 0.86, 6: 0.89, 7: 0.94, 8: 0.97, 9: 1.0, 10: 1.0}
APP_SCALE = {f: 100.016 + 0.028 * (f - 1) for f in range(1, 11)}  # % (slow zoom tail of Scene-010)

# ------------------------------------------------------------------ diagram geometry (ref px)

PILLS = [
    ("PILL_1", 315.0, 43.0, 478.0, 97.0),
    ("PILL_2", 487.5, 107.5, 710.0, 164.0),
    ("PILL_3", 534.0, 227.5, 790.0, 278.0),
    ("PILL_4", 478.5, 336.5, 660.0, 390.0),
    ("PILL_5", 235.0, 342.5, 427.5, 437.5),
    ("PILL_6", 61.5, 268.5, 253.5, 321.5),
    ("PILL_7", 90.0, 107.5, 309.0, 206.5),
]
# label lines: name, text, ref ink box (x0, x1, y0, y1), ref ink area (px)
# (multi-line labels are split into one editable text layer per line; y box = cap-top .. ink-bottom)
LABEL_LINES = [
    ("LBL_1", "1. Line Art", (332, 459, 56, 83), 2159),
    ("LBL_2", "2. Base Color", (509, 689, 120, 151), 3584),
    ("LBL_3", "3. Background", (557, 759, 238, 272), 4164),
    ("LBL_4", "4. Texture", (499, 632, 348, 379), 2599),
    ("LBL_5A", "5. Light &", (270, 393, 359, 396), 2440),
    ("LBL_5B", "Shadows", (266, 397, 398, 423), 2941),
    ("LBL_6", "6. Refining", (82, 229, 278, 313), 3306),
    ("LBL_7A", "7. Finishing", (126, 278, 125, 163), 3163),
    ("LBL_7B", "Touches", (128, 278, 164, 189), 2710),
]
LABEL_FONT = "AllRoundGothic-Bold"
CHROME_TEXTS = [
    ("CHROME_TL", "Artist Study: Mogoon (モ誰)", "AllRoundGothic-Medium", 18.9, 82.0, 79.0, 74.4),
    ("CHROME_BL", "Illustration Copy Practice", "AllRoundGothic-Medium", 19.1, 80.0, 59.6, 1021.6),
    ("CHROME_BR", "Mogoon's Workshop", "AllRoundGothic-Medium", 19.1, 81.0, 1707.9, 1021.6),
]
CHROME_BULLET = (28.0, 27.0, 3.5, 3.5)
# 7 connector lines of the ring (extracted centerlines from Scene-011 f107, draw order = "from" pill -> "to" pill)
CONNECTOR_PATHS = [
    ("CONN_1", [[487.5, 75.0], [492.0, 75.7], [496.7, 76.8], [501.3, 77.9], [506.0, 79.1], [510.7, 80.4], [515.6, 82.1], [520.3, 83.8], [524.9, 85.6], [529.7, 87.3], [534.3, 89.0], [539.1, 90.8], [543.9, 92.8], [548.6, 94.9], [553.3, 97.0], [558.2, 99.0], [562.8, 101.2], [567.4, 103.0], [570.0, 104.0]]),
    ("CONN_2", [[641.5, 166.5], [643.8, 170.0], [645.8, 173.5], [647.9, 176.7], [650.0, 179.9], [651.5, 183.2], [652.8, 186.5], [653.9, 189.7], [655.3, 193.0], [656.8, 196.3], [657.9, 199.7], [659.1, 202.9], [659.8, 205.9], [660.9, 209.2], [661.5, 212.7], [661.6, 216.0], [662.3, 219.4], [664.5, 225.5]]),
    ("CONN_3", [[649.5, 288.5], [648.5, 291.2], [646.9, 293.8], [645.2, 296.5], [643.5, 299.2], [642.0, 301.8], [640.2, 304.2], [638.7, 306.8], [636.5, 309.5], [633.9, 312.2], [632.0, 314.8], [630.2, 317.3], [628.0, 320.0], [625.5, 322.5], [623.0, 325.2], [620.2, 327.8], [615.8, 331.3], [612.3, 334.0]]),
    ("CONN_4", [[496.5, 392.0], [492.3, 393.0], [488.5, 393.9], [484.5, 395.1], [481.0, 395.7], [477.4, 396.5], [473.4, 397.3], [469.4, 398.2], [465.6, 399.4], [462.0, 400.2], [458.5, 400.1], [454.5, 400.6], [450.5, 401.4], [446.8, 401.5], [443.4, 401.5], [439.5, 401.5], [435.4, 401.7], [430.5, 400.5]]),
    ("CONN_5", [[232.0, 364.0], [227.8, 362.2], [224.4, 360.4], [221.3, 358.8], [217.9, 356.9], [214.5, 354.4], [211.0, 352.0], [207.8, 349.9], [204.5, 347.9], [201.0, 345.5], [197.8, 343.0], [194.5, 340.4], [191.0, 337.4], [187.6, 334.5], [184.4, 331.8], [181.2, 329.1], [177.8, 326.0], [174.4, 323.5], [172.5, 322.5]]),
    ("CONN_6", [[139.0, 266.0], [138.8, 262.1], [137.7, 258.7], [137.5, 255.3], [137.0, 252.0], [136.0, 248.7], [135.5, 245.5], [135.5, 242.3], [135.5, 239.0], [135.5, 235.7], [135.5, 232.3], [135.5, 229.1], [135.5, 225.9], [135.7, 222.7], [136.3, 219.4], [137.2, 215.9], [137.5, 212.6], [138.2, 209.1], [139.0, 207.0]]),
    ("CONN_7", [[229.5, 104.0], [233.5, 102.4], [237.5, 100.5], [241.5, 98.6], [245.5, 96.8], [249.9, 95.0], [254.2, 93.1], [258.4, 91.0], [262.5, 89.5], [266.5, 88.0], [270.5, 86.3], [274.7, 85.0], [279.0, 83.5], [283.4, 82.2], [287.5, 80.8], [291.6, 79.7], [295.3, 78.6], [296.8, 78.0]]),
]
CONN_W_REF = 2.05
CONN_ARROW = [(297.5, 73.2), (304.2, 78.4), (297.5, 82.0)]  # triangle at the end of CONN_7

# Connector draw-on animation (measured from Scene-011 frames, region-integral ink progress).
# Keys are Scene-011 1-based frame -> trim-end percent; the builders convert to combined frames F = f + 3.
CONN_TRIM_KEYS = {
    "CONN_1": {15: 0.0, 16: 6, 17: 16, 18: 54, 19: 75, 20: 86, 21: 93, 22: 99, 23: 100},
    "CONN_2": {18: 0.0, 19: 4, 20: 10, 21: 52, 22: 73, 23: 86, 24: 94, 25: 100},
    "CONN_3": {21: 0.0, 22: 3, 23: 10, 24: 51, 25: 71, 26: 82, 27: 92, 28: 98, 29: 100},
    "CONN_4": {25: 0.0, 26: 11, 27: 37, 28: 57, 29: 83, 30: 91, 31: 97, 32: 98, 33: 99, 34: 100},
    "CONN_5": {28: 0.0, 29: 11, 30: 46, 31: 68, 32: 79, 33: 84, 34: 94, 35: 100},
    "CONN_6": {31: 0.0, 32: 10, 33: 53, 34: 74, 35: 87, 36: 99, 37: 100},
    "CONN_7": {33: 0.0, 34: 2, 35: 11, 36: 47, 37: 65, 38: 77, 39: 85, 40: 89, 41: 90.5, 42: 91.5,
               43: 92, 44: 94, 45: 98, 46: 100},
}
# arrowhead opacity reveal (Scene-011 frames -> opacity percent)
CONN_ARROW_KEYS = {36: 0, 39: 1, 40: 21, 41: 39, 42: 40, 43: 41, 44: 60, 45: 77, 46: 85, 47: 90,
                   50: 100}

# ------------------------------------------------------------------ app screen layout (ref px)

# course panel text: name, text, font, ink box (x0,x1,y0,y1 or x0,x1,bottom / x0,x1,top) ref px,
# color, mode ("ink" = full ink box; "top" = clipped at bottom; "bot" = clipped at top), size group
COURSE_TEXTS = [
    ("T_HEADING", "Fundamentals 3: Light and Color", "AllRoundGothic-Medium", (614, 756, 7), APP_TEXT, "bot", "sec"),
    ("T_PROG1", "1 / 6", "AllRoundGothic-Medium", (615, 632, 17, 25), APP_TEXT, "ink", "prog"),
    # row 12 (checked)
    ("T12", "12.Light and Color 1: Light", "AllRoundGothic-Medium", (625, 739, 40, 54), APP_TEXT, "ink", "title"),
    ("D12", "51:17", "AllRoundGothic-Bold", (777, 802, 40, 48), APP_TEXT, "ink", "dur"),
    # row 13
    ("T13A", "13.Light and Color 2: Diffused", "AllRoundGothic-Medium", (626, 754, 76, 91), APP_TEXT, "ink", "title"),
    ("T13B", "Reflection 1", "AllRoundGothic-Medium", (625, 676, 94, 102), APP_TEXT, "ink", "title"),
    ("D13", "1:34:43", "AllRoundGothic-Bold", (770, 803, 83, 91), APP_TEXT, "ink", "dur"),
    # row 14
    ("T14A", "14.Light and Color 3: Diffused", "AllRoundGothic-Medium", (626, 754, 126, 141), APP_TEXT, "ink", "title"),
    ("T14B", "Reflection 2", "AllRoundGothic-Medium", (625, 676, 143, 151), APP_TEXT, "ink", "title"),
    ("D14", "1:31:32", "AllRoundGothic-Bold", (770, 803, 134, 141), APP_TEXT, "ink", "dur"),
    # row 15
    ("T15A", "15.Light and Color 4: Specular", "AllRoundGothic-Medium", (626, 758, 176, 190), APP_TEXT, "ink", "title"),
    ("T15B", "Reflection and Refraction", "AllRoundGothic-Medium", (625, 736, 193, 201), APP_TEXT, "ink", "title"),
    ("D15", "1:20:21", "AllRoundGothic-Bold", (770, 803, 185, 192), APP_TEXT, "ink", "dur"),
    # row 16
    ("T16A", "16.Light and Color 5:", "AllRoundGothic-Medium", (626, 715, 226, 239), APP_TEXT, "ink", "title"),
    ("T16B", "Combining Colors", "AllRoundGothic-Medium", (625, 704, 242, 252), APP_TEXT, "ink", "title"),
    ("D16", "1:18:33", "AllRoundGothic-Bold", (770, 803, 235, 242), APP_TEXT, "ink", "dur"),
    # row 17
    ("T17A", "17.Light and Color 6:", "AllRoundGothic-Medium", (626, 715, 275, 289), APP_TEXT, "ink", "title"),
    ("T17B", "Expressive Colors", "AllRoundGothic-Medium", (626, 702, 292, 301), APP_TEXT, "ink", "title"),
    ("D17", "1:27:49", "AllRoundGothic-Bold", (771, 803, 285, 292), APP_TEXT, "ink", "dur"),
    # section 05 panel
    ("T_SEC", "Section 05. Why Do We Draw This Way?", "AllRoundGothic-Bold", (615, 788, 360, 373), APP_TEXT, "ink", "sec"),
    ("T_FUND4", "Fundamentals 4: Integral Thinking", "AllRoundGothic-Medium", (615, 767, 376, 389), APP_TEXT, "ink", "sec"),
    ("T_ZERO", "0", "AllRoundGothic-Bold", (614, 621, 394, 402), APP_TEXT, "ink", "sec"),
    ("T_SLASH2", "/ 2", "AllRoundGothic-Medium", (623, 633, 396, 401), APP_TEXT_DIM, "ink", "prog"),
    # row 18 / 19
    ("T18", "18.Mixing it Up", "AllRoundGothic-Medium", (626, 689, 422, 433), APP_TEXT, "ink", "title"),
    ("D18", "1:14:10", "AllRoundGothic-Bold", (772, 805, 427, 435), APP_TEXT, "ink", "dur"),
    ("T19A", "19.Adding the Finishing", "AllRoundGothic-Medium", (626, 729, 456, 469), APP_TEXT, "ink", "title"),
    ("T19B", "Touches", "AllRoundGothic-Medium", (626, 663, 472), APP_TEXT, "top", "title"),
    ("D19", "1:03:46", "AllRoundGothic-Bold", (772, 804, 469, 478), APP_TEXT, "ink", "dur"),
]

# course panel icons (ref px)
CHECK_POLY = [(596.6, 50.6), (597.9, 49.3), (600.8, 52.0), (604.1, 47.2), (605.5, 48.3), (601.0, 54.4), (599.8, 54.4)]
PLAY_BOXES = [(599.0, 89.0, 603.5, 94.5), (599.0, 137.0, 603.5, 142.5), (599.0, 187.0, 603.5, 192.5),
              (599.0, 235.0, 603.5, 240.5), (599.0, 285.0, 603.5, 290.5), (599.0, 422.0, 603.5, 427.5),
              (600.0, 464.0, 603.5, 469.5)]
BADGE = (595.0, 366.0, 6.0)   # cx, cy, r
CARET_POLY = [(799.6, 369.6), (802.2, 366.2), (804.8, 369.6), (803.9, 370.4), (802.2, 368.0), (800.5, 370.4)]
CURSOR_POLY = [(810.0, 349.3), (818.2, 357.3), (814.6, 357.6), (816.6, 361.0), (815.0, 362.0), (813.1, 358.6),
               (810.3, 360.6)]

# Photoshop side panel (nested comp PS_UI) content, ref px
PS_BLUR = 9.0
PS_THUMBS = [(2, 24, "#B9B7B9"), (31, 22, "#ABA9AB"), (59, 22, "#CBC9CB"), (87, 22, "#B3B1B3"),
             (115, 22, "#C6C4C6"), (143, 22, "#A9A7A9"), (171, 22, "#D2D0D2"), (199, 22, "#BCBABC"),
             (227, 22, "#C4C2C4"), (255, 22, "#A6A4A6"), (283, 30, "#959395"), (317, 30, "#A09E9F"),
             (351, 30, "#8A888A"), (385, 18, "#828082"), (408, 24, "#BFBDBF"), (436, 22, "#ACAAAC"),
             (462, 18, "#C5C3C5")]


# ------------------------------------------------------------------ helpers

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


def bezier_polygon(p0, ctrl, p2, thick, steps=18):
    left, right = [], []
    for i in range(steps + 1):
        t = i / float(steps)
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * ctrl[0] + t ** 2 * p2[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * ctrl[1] + t ** 2 * p2[1]
        dx = 2 * (1 - t) * (ctrl[0] - p0[0]) + 2 * t * (p2[0] - ctrl[0])
        dy = 2 * (1 - t) * (ctrl[1] - p0[1]) + 2 * t * (p2[1] - ctrl[1])
        ln = max(1e-6, (dx * dx + dy * dy) ** 0.5)
        nx, ny = -dy / ln, dx / ln
        hx, hy = nx * thick / 2.0, ny * thick / 2.0
        left.append([cx(x + hx), cy(y + hy)])
        right.append([cx(x - hx), cy(y - hy)])
    return left + right[::-1]


def poly_ref(points):
    return [[cx(x), cy(y)] for x, y in points]


# ------------------------------------------------------------------ text metric calibration

def calibrate_text_metrics(texts):
    """Render every unique (text, font) at size 33 and measure its ink metrics."""
    uniq = []
    for text, font in texts:
        key = (text, font)
        if key not in uniq:
            uniq.append(key)
    tmpdir = tempfile.mkdtemp(prefix="ectext_")
    proj = os.path.join(tmpdir, "cal.ecproj")
    try:
        ec(["--empty", "--save-as", proj, "exec", "comp.new", "--params",
            json.dumps({"name": "cal", "width": W, "height": H, "frameRate": FPS, "duration": 1.0,
                        "background": "#000000", "open": True})])
        cmds = []
        places = []
        for i, (text, font) in enumerate(uniq):
            col = i % 2
            row = i // 2
            px = 100.0 + col * 920.0
            py = 44.0 + row * 44.0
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
            x0w = int(px) - 20
            y0w = int(base) - 30
            band = img[max(0, y0w):int(base) + 14, max(0, x0w):int(px) + 700]
            m = band > 50
            yy, xx = np.where(m)
            if len(xx) == 0:
                raise RuntimeError("calibration: no ink for %r" % (key,))
            x0, x1 = int(max(0, x0w) + xx.min()), int(max(0, x0w) + xx.max())
            y0, y1 = int(max(0, y0w) + yy.min()), int(max(0, y0w) + yy.max())
            metrics[key] = dict(w33=x1 - x0 + 1, h33=y1 - y0 + 1, offx33=x0 - px,
                                top33=y0 - base, bot33=y1 - base)
        return metrics
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def solve_course_texts(metrics):
    """Turn the reference ink boxes into exact EffectCraft text layer params."""
    group_sizes = {}
    for e in COURSE_TEXTS:
        name, text, font, box, color, mode, group = e
        if mode != "ink":
            continue
        m = metrics[(text, font)]
        target_h = (box[3] - box[2]) * SY
        size = 33.0 * target_h / m["h33"]
        group_sizes.setdefault(group, []).append(size)
    group_sizes = {g: float(np.median(v)) for g, v in group_sizes.items()}
    out = []
    for e in COURSE_TEXTS:
        name, text, font, box, color, mode, group = e
        m = metrics[(text, font)]
        size = group_sizes[group]
        x0c, x1c = box[0] * SX, box[1] * SX
        k = size / 33.0
        hscale = 100.0 * (x1c - x0c) / (m["w33"] * k)
        posx = x0c - m["offx33"] * k
        if mode == "top":
            baseline = box[2] * SY - m["top33"] * k
        else:
            y1c = (box[3] if mode == "ink" else box[2]) * SY
            baseline = y1c - m["bot33"] * k
        out.append({
            "name": name, "text": text, "font": font, "size": round(size, 2),
            "hScale": round(hscale, 2), "x": round(posx, 2), "y": round(baseline, 2),
            "fill": color,
        })
    return out


def calibrate_label_lines(base_metrics):
    """Solve size / hScale / strokeWidth / position for each diagram label line so the rendered
    ink box AND ink area match the measured reference (AllRoundGothic-Bold + same-colour stroke to
    reproduce the reference's very heavy condensed label type)."""
    # strokes > 8 comp px bloat the AllRoundGothic counters past the reference's heavy-but-open look
    strokes = [4.0, 5.0, 6.0, 7.0, 8.0]
    CW, CH = 620, 240
    gW, gH = CW * len(strokes), CH * len(LABEL_LINES)
    tmpdir = tempfile.mkdtemp(prefix="eclabel_")
    proj = os.path.join(tmpdir, "lcal.ecproj")
    try:
        ec(["--empty", "--save-as", proj, "exec", "comp.new", "--params",
            json.dumps({"name": "lcal", "width": gW, "height": gH, "frameRate": FPS, "duration": 1.0,
                        "background": "#000000", "open": True})])
        cmds = []
        cells = {}
        for li, (name, text, box, area) in enumerate(LABEL_LINES):
            m = base_metrics[(text, LABEL_FONT)]
            x0, x1, y0, y1 = box
            Wt, Ht = (x1 - x0) * SX, (y1 - y0) * SY
            for si, s in enumerate(strokes):
                Sw = 33.0 * (Ht - s) / m["h33"]
                kw = 100.0 * (Wt - s) / (m["w33"] * Sw / 33.0)
                px = si * CW + 30.0 - m["offx33"] * (Sw / 33.0)
                bl = li * CH + 180.0 - m["bot33"] * (Sw / 33.0)
                cmds.append(("layer.newText", {
                    "text": text, "name": "L%02d_%d" % (li, si), "position": [px, bl],
                    "font": LABEL_FONT, "size": Sw, "fill": PURPLE, "justify": "left", "hScale": kw,
                    "stroke": PURPLE, "applyFill": True, "applyStroke": s > 0, "strokeWidth": s,
                    "strokeOverFill": False, "lineJoin": "round"}))
                cells[(li, si)] = (s, Sw, kw, px, bl)
        run_cmds_file(proj, cmds)
        out = os.path.join(tmpdir, "lcal.png")
        ec(["render-frame", "--comp", "lcal", "--frame", "0", "--out", out], project=proj)
        img = cv2.imread(out)[:, :, ::-1].astype(np.float32)
        mask = (img[:, :, 2] > 140) & (img[:, :, 0] > 100) & (img[:, :, 1] < 90)

        solved = []
        for li, (name, text, box, area_ref) in enumerate(LABEL_LINES):
            area_t = area_ref * SX * SY
            best = None
            for si, s in enumerate(strokes):
                reg = mask[li * CH:(li + 1) * CH, si * CW:(si + 1) * CW]
                yy, xx = np.where(reg)
                if len(xx) == 0:
                    continue
                mx0, mx1 = si * CW + xx.min(), si * CW + xx.max()
                my0, my1 = li * CH + yy.min(), li * CH + yy.max()
                area = float(reg.sum())
                _, Sw, kw, px, bl = cells[(li, si)]
                score = abs(area - area_t) / area_t
                if best is None or score < best[0]:
                    best = (score, si, s, Sw, kw, px, bl, mx0, mx1, my0, my1, area)
            score, si, s, Sw, kw, px, bl, mx0, mx1, my0, my1, area = best
            x0, x1, y0, y1 = box
            tx0, tx1, ty0, ty1 = x0 * SX, x1 * SX, y0 * SY, y1 * SY
            Wt, Ht = tx1 - tx0, ty1 - ty0
            Wm, Hm = mx1 - mx0 + 1, my1 - my0 + 1
            S2 = Sw * Ht / Hm
            k2 = kw * Wt / Wm
            px2 = tx0 - (mx0 - px) * (S2 / Sw)
            bl2 = ty1 - (my1 - bl) * (S2 / Sw)
            solved.append({"name": name, "text": text, "font": LABEL_FONT, "size": round(S2, 2),
                           "hScale": round(k2, 2), "x": round(px2, 2), "y": round(bl2, 2),
                           "strokeWidth": float(s), "fill": PURPLE})
        return solved
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


# ------------------------------------------------------------------ build

def build_psd(psd_path):
    cmds = []
    for name, l, t, r, b in PILLS:
        cmds.append(("shape.create", {"kind": "roundedRect",
                                      "rect": [cx(l), cy(t), cx(r - l), cy(b - t)], "radii": cy((b - t) / 2.0),
                                      "fill": "#000000", "stroke": {"color": PILL_STROKE, "width": round(PILL_STROKE_W * SX, 2)},
                                      "name": name}))
    argv = ["photocraft-cli", "run", "--new",
            json.dumps({"width": W, "height": H, "background": BLACK, "name": COMP})]
    for cid, params in cmds:
        argv.extend(["--cmd", cid, "--params", json.dumps(params)])
    argv.extend(["--out", psd_path])
    run(argv, timeout=300)
    return psd_path


def ps_ui_commands():
    """Nested comp PS_UI: blurred Photoshop side panels (layers panel, tools, orange strip, thumbnails)."""
    cmds = []

    def rect(name, x, y, w, h, fill, roundness=None):
        cmds.append(("layer.newShape", {
            "kind": "rounded" if roundness is not None else "rect", "name": name,
            "size": [cx(w), cy(h)], "position": [cx(x + w / 2.0), cy(y + h / 2.0)], "fill": fill}))
        if roundness is not None:
            cmds.append(("prop.set", {"layer": name, "path": "contents/group/contents/rect/roundness",
                                      "value": round(cy(roundness), 2)}))

    rect("PS_PANE_LAYERS", 296, 0, 256, 480, APP_PANE)
    rect("PS_SCROLL", 544, 0, 8, 480, APP_SCROLL)
    rect("PS_HIGHLIGHT", 347, 226, 197, 26, APP_HILITE)
    rect("PS_ORANGE", 333, 4, 15, 476, APP_ORANGE, roundness=7.5)
    rect("PS_RED1", 333, 286, 15, 38, APP_RED, roundness=7.5)
    rect("PS_RED2", 333, 346, 15, 30, APP_RED, roundness=7.5)
    rect("PS_RED3", 333, 408, 15, 72, APP_RED, roundness=7.5)
    icon_cols = ["#8F8C91", "#7A777C", "#A3A0A5", "#848186"]
    i = 0
    y = 8.0
    while y < 466:
        for col in (306.0, 318.0):
            rect("PS_TOOL_%02d" % i, col, y, 7.0, 7.0, icon_cols[i % len(icon_cols)], roundness=1.5)
            i += 1
        y += 24.0
    for i, (ty, th, tcol) in enumerate(PS_THUMBS):
        rect("PS_THUMB_%02d" % i, 364, ty, 34, th, tcol, roundness=2.5)
        rect("PS_NAME_%02d" % i, 402, ty + 7, 46, 7, "#868388", roundness=2.0)
        rect("PS_EYE_%02d" % i, 530, ty + 8, 8, 6, "#8E8B90", roundness=1.8)
    return cmds


def add_effect_jsx(comp_name, layer_name, effect_id, value):
    return ('\n  var __c = findComp("%s");\n'
            '  if (__c) { var __l = __c.layer("%s"); if (__l) { var __fx = __l.property("ADBE Effect Parade");\n'
            '    var __e = __fx.addProperty("%s"); __e.property(1).setValue(%s); } }\n'
            % (comp_name, layer_name, effect_id, value))


ANIM_JSX = r"""
function findComp(name) {
  for (var i = 1; i <= app.project.numItems; i++) {
    var it = app.project.item(i);
    if (it && it.typeName === "Composition" && it.name === name) return it;
  }
  return null;
}
var main = findComp("scene-010-011");
if (!main) { writeLn("ERR no main comp"); } else {
  var FPS = 24;
  function T(f) { return (f - 1) / FPS; }
  // PS_UI soft focus (blur) inside the app mock
  __PS_BLUR__
  // APP screen: opacity fade (to 4.65% ghost) + slow zoom tail
  var appL = main.layer("APP_SCREEN");
  if (appL) {
    var trg = appL.property("ADBE Transform Group");
    var op = trg.property("ADBE Opacity");
    var AO = __APP_OP__;
    for (var k in AO) { op.setValueAtTime(T(parseInt(k)), AO[k] * 100); }
    var sc = trg.property("ADBE Scale");
    var AS = __APP_SC__;
    for (var k2 in AS) { sc.setValueAtTime(T(parseInt(k2)), [AS[k2], AS[k2], 100]); }
  } else { writeLn("ERR missing APP_SCREEN"); }
  // diagram overlay fade in
  var DIAG = __DIAG__;
  var DO = __DIAG_OP__;
  for (var d = 0; d < DIAG.length; d++) {
    var l = main.layer(DIAG[d]);
    if (!l) { writeLn("ERR missing " + DIAG[d]); continue; }
    var o = l.property("ADBE Transform Group").property("ADBE Opacity");
    for (var k3 in DO) { o.setValueAtTime(T(parseInt(k3)), DO[k3] * 100); }
  }
  writeLn("OK scene-010-011 animation (" + DIAG.length + " diagram layers)");
}
"""


def build():
    os.makedirs(SCENE_DIR, exist_ok=True)
    psd_path = os.path.join(SCENE_DIR, f"{COMP}.psd")
    ecproj = os.path.join(SCENE_DIR, f"{COMP}.ecproj")
    jsx_path = os.path.join(SCENE_DIR, "animate-010-011.jsx")

    print("calibrating text metrics...")
    all_pairs = [(e[1], e[2]) for e in COURSE_TEXTS] + [(l[1], LABEL_FONT) for l in LABEL_LINES]
    metrics = calibrate_text_metrics(all_pairs)
    sol = solve_course_texts(metrics)
    for s in sol:
        print("  %-10s size %5.2f hScale %6.2f x %7.1f y %6.1f  %r" % (
            s["name"], s["size"], s["hScale"], s["x"], s["y"], s["text"]))
    print("calibrating diagram labels (ink box + ink area / stroke)...")
    lsol = calibrate_label_lines(metrics)
    for s in lsol:
        print("  %-8s size %5.2f hScale %6.2f stroke %3.1f x %7.1f y %6.1f  %r" % (
            s["name"], s["size"], s["hScale"], s["strokeWidth"], s["x"], s["y"], s["text"]))

    print("building PSD design asset...")
    build_psd(psd_path)

    if os.path.exists(ecproj):
        os.remove(ecproj)
    ec(["--empty", "--save-as", ecproj, "exec", "comp.new", "--params",
        json.dumps({"name": COMP, "width": W, "height": H, "frameRate": FPS, "duration": DUR,
                    "background": BLACK, "open": True})])
    ec(["exec", "comp.settings", "--params",
        json.dumps({"comp": COMP, "frameRate": FPS, "duration": DUR, "background": BLACK})],
       project=ecproj, save=True)

    # ---- nested comp PS_UI (Photoshop side panels)
    ec(["exec", "comp.new", "--params",
        json.dumps({"name": "PS_UI", "width": W, "height": H, "frameRate": FPS, "duration": DUR,
                    "background": BLACK, "open": True})], project=ecproj, save=True)
    ec(["exec", "comp.open", "--params", json.dumps({"comp": "PS_UI"})], project=ecproj, save=True)
    run_cmds_file(ecproj, ps_ui_commands())

    # ---- nested comp APP_SCREEN (app screen mock)
    ec(["exec", "comp.new", "--params",
        json.dumps({"name": "APP_SCREEN", "width": W, "height": H, "frameRate": FPS, "duration": DUR,
                    "background": BLACK, "open": True})], project=ecproj, save=True)
    ec(["exec", "comp.open", "--params", json.dumps({"comp": "APP_SCREEN"})], project=ecproj, save=True)

    cmds = []

    def rect(name, x, y, w, h, fill, roundness=None):
        cmds.append(("layer.newShape", {
            "kind": "rounded" if roundness is not None else "rect", "name": name,
            "size": [cx(w), cy(h)], "position": [cx(x + w / 2.0), cy(y + h / 2.0)], "fill": fill}))
        if roundness is not None:
            cmds.append(("prop.set", {"layer": name, "path": "contents/group/contents/rect/roundness",
                                      "value": round(cy(roundness), 2)}))

    def poly_solid(name, pts_ref, fill):
        cmds.append(("layer.newSolid", {"name": name, "color": fill, "width": W, "height": H}))
        cmds.append(("mask.new", {"layer": name, "vertices": poly_ref(pts_ref), "closed": True, "mode": "add"}))

    cmds.append(("layer.newSolid", {"name": "BG_WORKSPACE", "color": APP_WORKSPACE, "width": W, "height": H}))
    rect("APP_GAP", 552, 0, 20, 480, APP_DARK)
    rect("APP_BAND_R", 828, 0, 26, 480, APP_DARK)
    rect("PANE_COURSE1", 571, 0, 255, 327, APP_PANEL)
    rect("PANE_COURSE2", 571, 338, 255, 142, APP_PANEL)
    rect("PLACEHOLDER_APP_ARTWORK", 0, 0, 190, 458, APP_ART, roundness=2.0)
    run_cmds_file(ecproj, cmds)

    # place PS_UI above the panels
    ec(["exec", "layer.addItem", "--params",
        json.dumps({"item": "PS_UI", "index": 1, "position": [W / 2.0, H / 2.0]})], project=ecproj, save=True)

    cmds = []
    # course panel details (timeline + icons + badge + caret + cursor)
    rect("CPT_LINE1", 601, 3, 1, 322, APP_LINE)
    rect("CPT_LINE2", 601, 374, 1, 106, APP_LINE)
    poly_solid("ICON_CHECK", CHECK_POLY, APP_TEXT)
    for i, (x0, y0, x1, y1) in enumerate(PLAY_BOXES):
        poly_solid("ICON_PLAY_%d" % i, [(x0, y0), (x1, (y0 + y1) / 2.0), (x0, y1)], APP_TEXT)
    poly_solid("ICON_CARET", CARET_POLY, "#C8C8C8")
    poly_solid("ICON_CURSOR", CURSOR_POLY, "#FFFFFF")
    bx, by, br = BADGE
    cmds.append(("layer.newShape", {"kind": "ellipse", "name": "BADGE_RING",
                                    "size": [cx(br * 2), cy(br * 2)], "position": [cx(bx), cy(by)],
                                    "fill": BLACK, "fillOpacity": 0, "stroke": "#5E5E5E",
                                    "strokeWidth": round(1.1 * SX, 2)}))
    cmds.append(("layer.newText", {"text": "5", "name": "BADGE_TXT", "position": [cx(bx), cy(by + 3.3)],
                                   "font": "AllRoundGothic-Bold", "size": round(6.6 * SY, 2),
                                   "fill": APP_TEXT}))
    run_cmds_file(ecproj, cmds)

    # text layers
    cmds = []
    for s in sol:
        cmds.append(("layer.newText", {
            "text": s["text"], "name": s["name"], "position": [s["x"], s["y"]], "font": s["font"],
            "size": s["size"], "fill": s["fill"], "justify": "left", "hScale": s["hScale"]}))
    run_cmds_file(ecproj, cmds)

    # ---- main comp: diagram layers then APP_SCREEN on top
    ec(["exec", "comp.open", "--params", json.dumps({"comp": COMP})], project=ecproj, save=True)

    cmds = []
    diag_names = []
    for name, l, t, r, b in PILLS:
        p = {"kind": "rounded", "name": name, "size": [cx(r - l), cy(b - t)],
             "position": [cx((l + r) / 2.0), cy((t + b) / 2.0)], "fill": BLACK, "fillOpacity": 0,
             "stroke": PILL_STROKE, "strokeWidth": round(PILL_STROKE_W * SX, 2)}
        cmds.append(("layer.newShape", p))
        cmds.append(("prop.set", {"layer": name, "path": "contents/group/contents/rect/roundness", "value": round(cy((b - t) / 2.0), 2)}))
        diag_names.append(name)
    for s in lsol:
        p = {"text": s["text"], "name": s["name"], "position": [s["x"], s["y"]], "font": LABEL_FONT,
             "size": s["size"], "fill": PURPLE, "justify": "left", "hScale": s["hScale"],
             "stroke": PURPLE, "applyFill": True, "applyStroke": s["strokeWidth"] > 0,
             "strokeWidth": s["strokeWidth"], "strokeOverFill": False, "lineJoin": "round"}
        cmds.append(("layer.newText", p))
        diag_names.append(s["name"])
    # connector lines: shape paths with Trim Paths (draw-on), NOT part of the fade group
    conn_names = []
    for cname, pts_ref in CONNECTOR_PATHS:
        P = [[cx(x), cy(y)] for x, y in pts_ref]
        n = len(P)
        ins = [[0.0, 0.0] for _ in range(n)]
        outs = [[0.0, 0.0] for _ in range(n)]
        for i in range(n):
            if i == 0:
                outs[i] = [round((P[1][0] - P[0][0]) / 3.0, 2), round((P[1][1] - P[0][1]) / 3.0, 2)]
            elif i == n - 1:
                ins[i] = [round((P[n - 2][0] - P[n - 1][0]) / 3.0, 2), round((P[n - 2][1] - P[n - 1][1]) / 3.0, 2)]
            else:
                v = [round((P[i + 1][0] - P[i - 1][0]) / 6.0, 2), round((P[i + 1][1] - P[i - 1][1]) / 6.0, 2)]
                outs[i] = v
                ins[i] = [-v[0], -v[1]]
        cmds.append(("layer.newShape", {"kind": "none", "name": cname}))
        cmds.append(("shape.newPath", {
            "layer": cname, "vertices": P, "inTangents": ins, "outTangents": outs, "closed": False,
            "space": "comp", "fill": False, "stroke": CONN_COLOR,
            "strokeWidth": round(CONN_W_REF * SX, 2)}))
        cmds.append(("layer.addShapeItem", {"layer": cname, "kind": "trim"}))
        cmds.append(("prop.set", {"layer": cname, "path": "contents/group/contents/stroke/cap", "value": 1}))
        cmds.append(("prop.set", {"layer": cname, "path": "contents/group/contents/stroke/join", "value": 1}))
        conn_names.append(cname)
    cmds.append(("layer.newShape", {"kind": "none", "name": "CONN_7_ARROW"}))
    cmds.append(("shape.newPath", {
        "layer": "CONN_7_ARROW", "vertices": poly_ref(CONN_ARROW), "closed": True, "space": "comp",
        "fill": CONN_COLOR, "stroke": False}))
    bx, by, bw, bh = CHROME_BULLET
    cmds.append(("layer.newShape", {"kind": "rect", "name": "CHROME_BULLET", "size": [cx(bw), cy(bh)],
                                    "position": [cx(bx + bw / 2.0), cy(by + bh / 2.0)], "fill": CHROME}))
    diag_names.append("CHROME_BULLET")
    for name, text, font, size, hs, px, py in CHROME_TEXTS:
        cmds.append(("layer.newText", {"text": text, "name": name, "position": [px, py], "font": font,
                                       "size": size, "fill": CHROME, "justify": "left", "hScale": hs}))
        diag_names.append(name)
    print("adding diagram layers:", len(diag_names), "(+ %d connectors + arrow)" % len(conn_names))
    run_cmds_file(ecproj, cmds)

    # connector draw-on keyframes (Trim Paths End) + arrowhead opacity reveal
    key_cmds = []
    for name, keys in CONN_TRIM_KEYS.items():
        key_cmds.append(("prop.addKey", {"layer": name, "path": "contents/trim/end", "time": 0.0,
                                         "timeBase": "comp", "value": 0}))
        for f, pct in sorted(keys.items()):
            F = f + 3  # combined frame: F4 = Scene-011 f1
            key_cmds.append(("prop.addKey", {"layer": name, "path": "contents/trim/end",
                                             "time": round((F - 1) / float(FPS), 5),
                                             "timeBase": "comp", "value": pct}))
    for f, pct in sorted(CONN_ARROW_KEYS.items()):
        F = f + 3
        key_cmds.append(("prop.addKey", {"layer": "CONN_7_ARROW", "path": "transform/opacity",
                                         "time": round((F - 1) / float(FPS), 5),
                                         "timeBase": "comp", "value": pct}))
    run_cmds_file(ecproj, key_cmds)

    ec(["exec", "layer.addItem", "--params",
        json.dumps({"item": "APP_SCREEN", "index": 1, "position": [W / 2.0, H / 2.0]})],
       project=ecproj, save=True)

    jsx = (ANIM_JSX
           .replace("__FRAMES__", str(FRAMES))
           .replace("__PS_BLUR__", add_effect_jsx("APP_SCREEN", "PS_UI", "ec.blur.gaussian", PS_BLUR))
           .replace("__APP_OP__", json.dumps(APP_OPACITY))
           .replace("__APP_SC__", json.dumps(APP_SCALE))
           .replace("__DIAG_OP__", json.dumps(DIAG_OPACITY))
           .replace("__DIAG__", json.dumps(diag_names)))
    with open(jsx_path, "w") as f:
        f.write(jsx)
    print("applying animation jsx...")
    out = ec(["script", jsx_path], project=ecproj, save=True, timeout=900)
    print(out[-800:])
    print("done")


if __name__ == "__main__":
    build()
