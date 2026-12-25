#!/usr/bin/env python3
"""Build scene-003 EffectCraft project (Mogoon Artist Study) — 3-column X-feed wall, 26f.

Reference: Scene-003.mp4 854x480 @ 24 fps, 26 frames.
Columns: C1 x 0..282, C2 x 282..575, C3 x 575..854 (1px vertical separators at x=281, x=574).
All three columns are continuous vertical feed strips (pitch 314 ref px, image 251 tall,
regular width 189; C2 slot -1 wide 247; C3 slot -1 wide 212) whose content nulls are
keyframed per frame with measured offsets (1-based frame index).
"""
import json, os, re, subprocess, tempfile

SKILL_ROOT = "/home/lucius-coder/.agents/skills/tppo-filmcraft-editor"
VIDEO_NAME = "Copying other’s art to learn their secrets ｜ Mogoon (モ誰) Artist Study [FgqpVKzuiXM]"
OUT_ROOT = os.path.join(SKILL_ROOT, "assets", "animations", VIDEO_NAME)
SCENE_DIR = os.path.join(OUT_ROOT, "scene-003")

W, H, FPS = 1920, 1080, 24
FRAMES = 26
DUR = FRAMES / 24.0
SX = 1920.0 / 854.0
SY = 1080.0 / 480.0

BLACK = "#000000"
X_WHITE = "#E7E9EA"
X_GRAY = "#71767B"
X_HASH = "#8B98A5"
AVATAR_FG = "#0F1419"
DIVIDER = "#222222"
VLINE1 = "#272727"
VLINE2 = "#252525"


def run(cmd, timeout=600):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    if r.returncode != 0:
        raise RuntimeError("CMD FAILED: " + " ".join(cmd[:4]) + "\nSTDERR:" + r.stderr[-2000:] + "\nSTDOUT:" + r.stdout[-2000:])
    return r.stdout


def ec(args, project=None, save=False, timeout=600):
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
        ec(["run", "--commands", cf], project=proj, save=True, timeout=900)
    finally:
        os.remove(cf)


# ---------------------------------------------------------------- layout (ref px)

PITCH = 314.0
IMG_H = 251.0
IMG_R = 6.5
AVATAR_D = 24.0

# per column: x0, width, img_x (relative to column), text_x (relative), avatar_cx (relative),
# icon x offsets (relative to text_x), count x offsets (relative to text_x), divider x span (relative), divider y offset (from image top)
COLUMNS = [
    {
        "id": 1, "x0": 0.0, "width_ref": 282.0, "img_x": 35.0, "text_x": 35.0, "avatar_cx": 17.5,
        "icon_off": [0.93, 60.0, 128.3, 197.5], "count_off": [15.5, 75.5, 143.5],
        "div_x0": 0.0, "div_x1": 276.0, "div_y": 271.5, "div_color": "#101010", "tdy": 0.0,
        "cards": [
            (-1, 189.0, "#73818A", "25日目,天童アリス", "May 16", ("85", "21.3K", "137.5K")),
            (0, 189.0, "#4B5F74", "28日目,天童アリス", "May 15", ("52", "11.2K", "80.3K")),
            (1, 189.0, "#6D6F90", "27日目,空崎ヒナ", "May 14", ("54", "14.4K", "95.2K")),
            (2, 189.0, "#718188", "26日目,一之瀬アスナ", "May 13", ("63", "12.1K", "88.4K")),
        ],
    },
    {
        "id": 2, "x0": 282.0, "width_ref": 293.0, "img_x": 37.0, "text_x": 37.0, "avatar_cx": 18.5,
        "icon_off": [0.93, 62.0, 132.3, 201.5], "count_off": [16.5, 76.5, 148.5],
        "div_x0": 0.0, "div_x1": 291.5, "div_y": 271.5, "div_color": "#1F1F1F", "tdy": 1.0,
        "cards": [
            (-1, 247.0, "#B7B5B8", "36日目,フォーミダブル", "May 22", ("60", "12.8K", "90.6K")),
            (0, 189.0, "#68636A", "35日目,マシュ・キリエライト", "May 22", ("41", "11.8K", "77K")),
            (1, 189.0, "#8B838B", "34日目,風雲桜", "May 21", ("33", "9.2K", "61K")),
        ],
    },
    {
        "id": 3, "x0": 575.0, "width_ref": 279.0, "img_x": 39.0, "text_x": 39.0, "avatar_cx": 21.0,
        "icon_off": [0.93, 59.0, 127.3, 197.5], "count_off": [14.5, 74.5, 142.5],
        "div_x0": 4.0, "div_x1": 278.5, "div_y": 271.5, "div_color": "#18181A", "tdy": 1.0,
        "cards": [
            (-1, 212.0, "#F9F9F9", "100日目,双葉杏", "Jul 26", ("186", "6,202", "41.1K")),
            (0, 189.0, "#B8A1BC", "99日目,砂塚あきら", "Jul 25", ("79", "14.7K", "113.2K")),
            (1, 189.0, "#4E3853", "98日目,燐々崎美露", "Jul 24", ("90", "20.2K", "143.0K")),
            (2, 189.0, "#AD95AB", "97日目,有栖川夏葉", "Jul 23", ("71", "16.4K", "121.6K")),
        ],
    },
]


# ---------------------------------------------------------------- timing tables (ref px, 1-based frame index)

def table(default, data):
    t = [default] * (FRAMES + 1)
    for i in range(1, FRAMES + 1):
        t[i] = float(default)
    for k, v in data.items():
        t[k] = float(v)
    return t


OFF1 = table(92.0, {**{i: 92 for i in range(1, 9)}, 9: 90, 10: 71, 11: -15, 12: -64, 13: -103,
                    14: -127, 15: -147, 16: -150, 17: -152, **{i: -153 for i in range(18, 26)}, 26: -168})
OFF2 = table(-7.0, {**{i: -7 for i in range(1, 6)}, 6: -1, 7: 28, 8: 70, 9: 126, 10: 191, 11: 304,
                    12: 330, **{i: 336 for i in range(13, 23)}, 23: 344, 24: 355, 25: 382, 26: 382})
OFF3 = table(70.0, {1: 127, 2: 78, 3: 78, 4: 73, **{i: 70 for i in range(5, 14)},
                    14: 36, 15: 36, 16: -94, 17: -162, 18: -250, 19: -250, 20: -265,
                    **{i: -272 for i in range(21, 27)}})


# ---------------------------------------------------------------- panel builder (native layers)

def col_layer_commands(col):
    n = col["id"]
    w = round(col["width_ref"] * SX)
    tx = col["text_x"]
    ix = col["img_x"]
    cmds = []
    cmds.append(("layer.newSolid", {"name": f"BG_FEED_C{n}", "color": BLACK, "width": w, "height": H}))
    cmds.append(("layer.newNull", {"name": f"CNT_C{n}"}))

    def txt(name, text, x_ref, y_ref, size, color, font="AllRoundGothic-Medium", style=None,
            hscale=None, vscale=None):
        p = {"text": text, "name": name, "position": [cx(x_ref), cy(y_ref)],
             "font": font, "size": round(size, 2), "fill": color, "justify": "left"}
        if style:
            p["style"] = style
        if hscale:
            p["hScale"] = hscale
        if vscale:
            p["vScale"] = vscale
        cmds.append(("layer.newText", p))

    def shape(name, kind, size, fill, pos, roundness=None):
        p = {"kind": kind, "name": name, "size": [round(size[0], 2), round(size[1], 2)],
             "position": [round(pos[0], 2), round(pos[1], 2)], "fill": fill}
        cmds.append(("layer.newShape", p))
        if roundness is not None:
            cmds.append(("prop.set", {"layer": name, "path": "contents/group/contents/rect/roundness", "value": round(roundness, 2)}))

    content_names = []
    for (k, img_w, fill, caption, date, counts) in col["cards"]:
        sfx = "m" + str(-k) if k < 0 else str(k)
        top = k * PITCH
        shape(f"PLACEHOLDER_FEED_C{n}_S{sfx}", "rounded", (cx(img_w), cy(IMG_H)), fill,
              (cx(ix + img_w / 2.0), cy(top + IMG_H / 2.0)), roundness=cy(IMG_R))
        content_names.append(f"PLACEHOLDER_FEED_C{n}_S{sfx}")

        avc = (cx(col["avatar_cx"]), cy(top - 25.5))
        shape(f"AVATAR_C{n}_S{sfx}", "ellipse", (cx(AVATAR_D), cx(AVATAR_D)), "#FFFFFF", avc)
        content_names.append(f"AVATAR_C{n}_S{sfx}")
        shape(f"AVATAR_FG_C{n}_S{sfx}", "ellipse", (cx(AVATAR_D * 0.45), cx(AVATAR_D * 0.45)), AVATAR_FG, avc)
        content_names.append(f"AVATAR_FG_C{n}_S{sfx}")

        tdy = col["tdy"]
        txt(f"NAME_C{n}_S{sfx}", "モ誰", tx - 1.0, top - 28.5 + tdy, 26.5, X_WHITE, "Noto Sans CJK JP", "Bold", vscale=68.0)
        content_names.append(f"NAME_C{n}_S{sfx}")
        txt(f"HANDLE_C{n}_S{sfx}", f"@jeonghee1414 · {date}", tx + 23.0, top - 28.5 + tdy, 14.5, X_GRAY)
        content_names.append(f"HANDLE_C{n}_S{sfx}")
        txt(f"CAPTION_C{n}_S{sfx}", caption, tx, top - 17.8 + tdy, 16.5, X_WHITE, "Noto Sans CJK JP", "Medium")
        content_names.append(f"CAPTION_C{n}_S{sfx}")
        txt(f"HASH_C{n}_S{sfx}", "#100日チャレンジ", tx, top - 8.0 + tdy, 16.7, X_HASH)
        content_names.append(f"HASH_C{n}_S{sfx}")

        syms = ["○", "↻", "♡", "↗"]
        isz = [22.0, 27.0, 24.0, 27.0]
        for gi in range(4):
            txt(f"ACTI_C{n}_S{sfx}_{gi}", syms[gi], tx + col["icon_off"][gi], top + IMG_H + 14.3, isz[gi], X_GRAY, "DejaVu Sans")
            content_names.append(f"ACTI_C{n}_S{sfx}_{gi}")
            if gi < 3:
                txt(f"ACTC_C{n}_S{sfx}_{gi}", counts[gi], tx + col["count_off"][gi], top + IMG_H + 12.2, 14.5, X_GRAY)
                content_names.append(f"ACTC_C{n}_S{sfx}_{gi}")
        dw = col["div_x1"] - col["div_x0"]
        shape(f"DIV_C{n}_S{sfx}", "rect", (cx(dw), 2.0 * SY), col["div_color"],
              (cx(col["div_x0"] + dw / 2.0), cy(top + col["div_y"])))
        content_names.append(f"DIV_C{n}_S{sfx}")

    cmds.append(("layer.setParent", {"layers": content_names, "parent": f"CNT_C{n}", "compensate": True}))
    return cmds


# ---------------------------------------------------------------- PSD design asset (frame-1 visible placeholder images)

def build_psd(psd_path):
    cmds = []
    for col in COLUMNS:
        off = {1: OFF1[1], 2: OFF2[1], 3: OFF3[1]}[col["id"]]
        for (k, img_w, fill, caption, date, counts) in col["cards"]:
            top = off + k * PITCH
            if top >= 480 or top + IMG_H <= 0:
                continue
            sfx = "m" + str(-k) if k < 0 else str(k)
            cmds.append(("shape.create", {"kind": "roundedRect",
                                          "rect": [cx(col["x0"] + col["img_x"]), cy(top), cx(img_w), cy(IMG_H)],
                                          "radii": cy(IMG_R), "fill": fill,
                                          "name": f"PLACEHOLDER_FEED_C{col['id']}_S{sfx}"}))
    argv = ["photocraft-cli", "run", "--new",
            json.dumps({"width": W, "height": H, "background": "#000000", "name": "scene-003"})]
    for cid, params in cmds:
        argv.extend(["--cmd", cid, "--params", json.dumps(params)])
    argv.extend(["--out", psd_path])
    run(argv, timeout=300)
    return psd_path


ANIM_JSX = r"""
function findComp(name) {
  for (var i = 1; i <= app.project.numItems; i++) {
    var it = app.project.item(i);
    if (it && it.typeName === "Composition" && it.name === name) return it;
  }
  return null;
}
var main = findComp("scene-003");
if (!main) { writeLn("ERR no main comp"); } else {
  var FPS = 24;
  function T(i) { return (i - 1) / FPS; }
  var SY = 2.25;
  var OFF = {1: __OFF1__, 2: __OFF2__, 3: __OFF3__};
  for (var n = 1; n <= 3; n++) {
    var pc = findComp("FEED_C" + n);
    if (!pc) { writeLn("ERR missing nested FEED_C" + n); continue; }
    var nl = pc.layer("CNT_C" + n);
    if (!nl) { writeLn("ERR missing CNT_C" + n); continue; }
    var np = nl.property("ADBE Transform Group").property("ADBE Position");
    var nb = np.valueAtTime(0, false);
    for (var j = 1; j <= __FRAMES__; j++) {
      np.setValueAtTime(T(j), [nb[0], nb[1] + OFF[n][j] * SY, 0]);
    }
  }
  writeLn("OK scene-003 animation");
}
"""


def build():
    os.makedirs(SCENE_DIR, exist_ok=True)
    psd_path = os.path.join(SCENE_DIR, "scene-003.psd")
    ecproj = os.path.join(SCENE_DIR, "scene-003.ecproj")
    jsx_path = os.path.join(SCENE_DIR, "animate-003.jsx")

    print("building PSD design asset...")
    build_psd(psd_path)

    if os.path.exists(ecproj):
        os.remove(ecproj)
    print("creating native project...")
    ec(["--empty", "--save-as", ecproj, "exec", "comp.new", "--params",
        json.dumps({"name": "scene-003", "width": W, "height": H, "frameRate": FPS, "duration": DUR,
                    "background": "#000000", "open": True})])
    ec(["exec", "comp.settings", "--params",
        json.dumps({"comp": "scene-003", "frameRate": FPS, "duration": DUR, "background": "#000000"})],
       project=ecproj, save=True)
    ec(["exec", "comp.open", "--params", json.dumps({"comp": "scene-003"})], project=ecproj, save=True)

    for col in COLUMNS:
        n = col["id"]
        w = round(col["width_ref"] * SX)
        cname = f"FEED_C{n}"
        print("creating", cname, w)
        ec(["exec", "comp.new", "--params",
            json.dumps({"name": cname, "width": w, "height": H, "frameRate": FPS, "duration": DUR,
                        "background": "#000000", "open": True})], project=ecproj, save=True)
        ec(["exec", "comp.open", "--params", json.dumps({"comp": cname})], project=ecproj, save=True)
        run_cmds_file(ecproj, col_layer_commands(col))
        ec(["exec", "comp.open", "--params", json.dumps({"comp": "scene-003"})], project=ecproj, save=True)
        posx = round(col["x0"] * SX + w / 2.0, 2)
        ec(["exec", "layer.addItem", "--params",
            json.dumps({"item": cname, "index": 1, "position": [posx, 540]})],
           project=ecproj, save=True)

    # 1px vertical separators between columns (drawn on top of the panels)
    ec(["exec", "comp.open", "--params", json.dumps({"comp": "scene-003"})], project=ecproj, save=True)
    run_cmds_file(ecproj, [
        ("layer.newShape", {"kind": "rect", "name": "VLINE_1", "size": [round(SX, 2), H],
                            "position": [cx(281.0) + SX / 2.0, 540.0], "fill": VLINE1}),
        ("layer.newShape", {"kind": "rect", "name": "VLINE_2", "size": [round(SX, 2), H],
                            "position": [cx(574.0) + SX / 2.0, 540.0], "fill": VLINE2}),
    ])

    jsx = (ANIM_JSX
           .replace("__OFF1__", json.dumps(OFF1))
           .replace("__OFF2__", json.dumps(OFF2))
           .replace("__OFF3__", json.dumps(OFF3))
           .replace("__FRAMES__", str(FRAMES)))
    with open(jsx_path, "w") as f:
        f.write(jsx)
    print("applying animation jsx...")
    out = ec(["script", jsx_path], project=ecproj, save=True, timeout=600)
    print(out[-600:])
    print("done")


if __name__ == "__main__":
    build()
