#!/usr/bin/env python3
"""Build scene-004 EffectCraft project (Mogoon Artist Study) — 3-column X-feed wall, 55f.

Reference: Scene-004.mp4 854x480 @ 24 fps, 55 frames.
Columns: C1 x 0..282, C2 x 282..575, C3 x 575..854 (1px vertical separators at x=281, x=574).
All three columns are continuous vertical feed strips whose content nulls CNT_Cn are keyframed
per frame with measured offsets (1-based frame index). Standard cards: pitch 314 ref px,
image 189x250; C2 36日目 is a wide special (247x245, next card 310 below).
"""
import json, os, re, subprocess, tempfile

SKILL_ROOT = "/home/lucius-coder/.agents/skills/tppo-filmcraft-editor"
VIDEO_NAME = "Copying other’s art to learn their secrets ｜ Mogoon (モ誰) Artist Study [FgqpVKzuiXM]"
OUT_ROOT = os.path.join(SKILL_ROOT, "assets", "animations", VIDEO_NAME)
SCENE_DIR = os.path.join(OUT_ROOT, "scene-004")

W, H, FPS = 1920, 1080, 24
FRAMES = 55
DUR = FRAMES / 24.0
SX = 1920.0 / 854.0
SY = 1080.0 / 480.0

BLACK = "#000000"
X_WHITE = "#E7E9EA"
X_GRAY = "#71767B"
X_HASH = "#8B98A5"
AVATAR_FG = "#0F1419"
VLINE1 = "#272727"
VLINE2 = "#262626"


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

IMG_W = 189.0
IMG_H = 250.0
IMG_R = 6.5
AVATAR_D = 24.0

# card tuple: (tag, top_content_y, img_w, img_h, fill, caption, date, counts)
# standard pitch 314; C2 36日目 wide (247x245) followed by 35日目 at top 1252.
COLUMNS = [
    {
        "id": 1, "x0": 0.0, "width_ref": 282.0, "img_x": 35.0, "text_x": 35.0, "avatar_cx": 17.5,
        "icon_off": [0.93, 60.0, 128.3, 197.5], "count_off": [15.5, 75.5, 143.5],
        "div_x0": 5.0, "div_x1": 272.0, "div_y": 271.5, "div_color": "#242424", "tdy": 0.0,
        "cards": [
            ("S0", 0.0, 189.0, 250.0, "#777291", "27日目,空崎ヒナ", "May 14", ("54", "14.4K", "95.2K")),
            ("S1", 314.0, 189.0, 250.0, "#7E7D7E", "26日目,一之瀬アスナ", "May 13", ("94", "20.7K", "143.7K")),
            ("S2", 628.0, 189.0, 250.0, "#948890", "25日目,角楯カリン", "May 12", ("67", "12.6K", "88.6K")),
            ("S3", 942.0, 189.0, 250.0, "#533D3C", "24日目,ゴールドシップ", "May 11", ("101", "20.2K", "111.2K")),
            ("S4", 1256.0, 189.0, 250.0, "#746A73", "23日目,ダイワスカーレット", "May 10", ("58", "13.8K", "98.2K")),
        ],
    },
    {
        "id": 2, "x0": 282.0, "width_ref": 293.0, "img_x": 37.0, "text_x": 37.0, "avatar_cx": 18.5,
        "icon_off": [0.93, 62.0, 132.3, 201.5], "count_off": [16.5, 76.5, 148.5],
        "div_x0": 3.0, "div_x1": 289.0, "div_y": 271.5, "div_color": "#191919", "tdy": 1.0,
        "cards": [
            ("S0", 0.0, 189.0, 250.0, "#6A484A", "39日目,赤城", "May 26", ("62", "13K", "83K")),
            ("S1", 314.0, 189.0, 250.0, "#848F9C", "38日目,大鳳", "May 25", ("110", "16.8K", "128.6K")),
            ("S2", 628.0, 189.0, 250.0, "#786F6A", "37日目,セントルイス", "May 24", ("169", "19.3K", "148.2K")),
            ("S3", 942.0, 247.0, 245.0, "#B5B2B6", "36日目,フォーミダブル", "May 23", ("60", "12.8K", "90.6K")),
            ("S4", 1252.0, 189.0, 250.0, "#CCCACC", "35日目,マシュ・キリエライト", "May 22", ("41", "11.8K", "77K")),
        ],
    },
    {
        "id": 3, "x0": 575.0, "width_ref": 279.0, "img_x": 39.0, "text_x": 39.0, "avatar_cx": 21.0,
        "icon_off": [0.93, 59.0, 127.3, 197.5], "count_off": [14.5, 74.5, 142.5],
        "div_x0": 4.0, "div_x1": 277.5, "div_y": 271.5, "div_color": "#1E1E1E", "tdy": 1.0,
        "cards": [
            ("S0", 0.0, 189.0, 250.0, "#48334C", "99日目,砂塚あきら", "Jul 25", ("79", "14.7K", "113.2K")),
            ("S1", 314.0, 189.0, 250.0, "#4C3751", "98日目,燐々崎美露", "Jul 24", ("90", "20.2K", "143.0K")),
            ("S2", 628.0, 189.0, 250.0, "#A498B1", "97日目,有栖川夏葉", "Jul 23", ("65", "16.2K", "116.4K")),
            ("S3", 942.0, 189.0, 250.0, "#929AA4", "96日目,風野灯織", "Jul 22", ("35", "10.3K", "76.6K")),
            ("S4", 1256.0, 189.0, 250.0, "#725B65", "95日目,樋口円香", "Jul 21", ("69", "15.9K", "107.3K")),
            ("S5", 1570.0, 189.0, 250.0, "#C5BDCA", "94日目,芹沢あさひ", "Jul 20", ("52", "14.8K", "101.5K")),
        ],
    },
]


# ---------------------------------------------------------------- timing tables (ref px, 1-based frame index; image top of S0)

def table(default, data):
    t = [default] * (FRAMES + 1)
    for i in range(1, FRAMES + 1):
        t[i] = float(default)
    for k, v in data.items():
        t[k] = float(v)
    return t


OFF1 = table(-102.0, {
    **{i: -102 for i in range(1, 4)},
    **{i: -118 for i in range(4, 6)}, 6: -124, 7: -128, 8: -130,
    **{i: -131 for i in range(9, 17)}, 17: -148, 18: -185, 19: -240, 20: -350, 21: -387,
    22: -408, 23: -417, 24: -421, **{i: -424 for i in range(25, 33)}, 33: -425, 34: -433,
    **{i: -674.5 for i in range(35, 38)}, **{i: -720 for i in range(38, 40)}, 40: -747,
    **{i: -762 for i in range(41, 43)}, **{i: -765 for i in range(43, 52)}, 52: -783,
    **{i: -844.5 for i in range(53, 55)}, 55: -889,
})
OFF2 = table(-822.0, {
    **{i: -822 for i in range(1, 4)},
    **{i: -622 for i in range(4, 13)},
    **{i: -619 for i in range(13, 16)}, 16: -592.5,
    **{i: -559 for i in range(17, 19)}, **{i: -507 for i in range(19, 21)},
    **{i: -444 for i in range(21, 24)}, **{i: -329 for i in range(24, 30)},
    **{i: -328 for i in range(30, 32)}, **{i: -311 for i in range(32, 34)},
    **{i: -240 for i in range(34, 36)}, **{i: -51 for i in range(36, 38)},
    **{i: 11 for i in range(38, 40)}, **{i: 13 for i in range(40, 50)},
    **{i: 14 for i in range(50, 52)}, 52: 16, **{i: 23 for i in range(53, 56)},
})
OFF3 = table(-271.0, {
    **{i: -271 for i in range(1, 3)}, 3: -271.5,
    **{i: -14 for i in range(4, 6)}, 6: -76, 7: -145.5,
    **{i: -255 for i in range(8, 10)}, 10: -283, 11: -610.5, 12: -612.5,
    **{i: -613 for i in range(13, 20)}, 20: -616, 21: -637, 22: -681,
    **{i: -811 for i in range(23, 25)}, 25: -869.5, 26: -914.5, 27: -948, 28: -952, 29: -954,
    **{i: -955 for i in range(30, 39)}, 39: -976,
    **{i: -1093.5 for i in range(40, 42)}, 42: -1167, 43: -1270, 44: -1289, 45: -1294,
    46: -1296, **{i: -1296.5 for i in range(47, 55)}, 55: -1307,
})
OFFS = {1: OFF1, 2: OFF2, 3: OFF3}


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
    for (tag, top, img_w, img_h, fill, caption, date, counts) in col["cards"]:
        sfx = tag
        act_dy = img_h - IMG_H  # wide card (245 tall) shifts action row / divider up 5 px
        shape(f"PLACEHOLDER_FEED_C{n}_{sfx}", "rounded", (cx(img_w), cy(img_h)), fill,
              (cx(ix + img_w / 2.0), cy(top + img_h / 2.0)), roundness=cy(IMG_R))
        content_names.append(f"PLACEHOLDER_FEED_C{n}_{sfx}")

        avc = (cx(col["avatar_cx"]), cy(top - 25.5))
        shape(f"AVATAR_C{n}_{sfx}", "ellipse", (cx(AVATAR_D), cx(AVATAR_D)), "#FFFFFF", avc)
        content_names.append(f"AVATAR_C{n}_{sfx}")
        shape(f"AVATAR_FG_C{n}_{sfx}", "ellipse", (cx(AVATAR_D * 0.45), cx(AVATAR_D * 0.45)), AVATAR_FG, avc)
        content_names.append(f"AVATAR_FG_C{n}_{sfx}")

        tdy = col["tdy"]
        txt(f"NAME_C{n}_{sfx}", "モ誰", tx - 1.0, top - 28.5 + tdy, 26.5, X_WHITE, "Noto Sans CJK JP", "Bold", vscale=68.0)
        content_names.append(f"NAME_C{n}_{sfx}")
        txt(f"HANDLE_C{n}_{sfx}", f"@jeonghee1414 · {date}", tx + 23.0, top - 28.5 + tdy, 14.5, X_GRAY)
        content_names.append(f"HANDLE_C{n}_{sfx}")
        txt(f"CAPTION_C{n}_{sfx}", caption, tx, top - 17.8 + tdy, 16.5, X_WHITE, "Noto Sans CJK JP", "Medium")
        content_names.append(f"CAPTION_C{n}_{sfx}")
        txt(f"HASH_C{n}_{sfx}", "#100日チャレンジ", tx, top - 8.0 + tdy, 16.7, X_HASH)
        content_names.append(f"HASH_C{n}_{sfx}")

        syms = ["○", "↻", "♡", "↗"]
        isz = [22.0, 27.0, 24.0, 27.0]
        for gi in range(4):
            txt(f"ACTI_C{n}_{sfx}_{gi}", syms[gi], tx + col["icon_off"][gi], top + 265.3 + act_dy, isz[gi], X_GRAY, "DejaVu Sans")
            content_names.append(f"ACTI_C{n}_{sfx}_{gi}")
            if gi < 3:
                txt(f"ACTC_C{n}_{sfx}_{gi}", counts[gi], tx + col["count_off"][gi], top + 263.2 + act_dy, 14.5, X_GRAY)
                content_names.append(f"ACTC_C{n}_{sfx}_{gi}")
        dw = col["div_x1"] - col["div_x0"]
        shape(f"DIV_C{n}_{sfx}", "rect", (cx(dw), 1.0 * SY), col["div_color"],
              (cx(col["div_x0"] + dw / 2.0), cy(top + col["div_y"] + act_dy)))
        content_names.append(f"DIV_C{n}_{sfx}")

    cmds.append(("layer.setParent", {"layers": content_names, "parent": f"CNT_C{n}", "compensate": True}))
    return cmds


# ---------------------------------------------------------------- PSD design asset (frame-1 visible placeholder images)

def build_psd(psd_path):
    cmds = []
    for col in COLUMNS:
        off = OFFS[col["id"]][1]
        for (tag, top, img_w, img_h, fill, caption, date, counts) in col["cards"]:
            y = off + top
            if y >= 480 or y + img_h <= 0:
                continue
            cmds.append(("shape.create", {"kind": "roundedRect",
                                          "rect": [cx(col["x0"] + col["img_x"]), cy(y), cx(img_w), cy(img_h)],
                                          "radii": cy(IMG_R), "fill": fill,
                                          "name": f"PLACEHOLDER_FEED_C{col['id']}_{tag}"}))
    argv = ["photocraft-cli", "run", "--new",
            json.dumps({"width": W, "height": H, "background": "#000000", "name": "scene-004"})]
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
var main = findComp("scene-004");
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
  writeLn("OK scene-004 animation");
}
"""


def build():
    os.makedirs(SCENE_DIR, exist_ok=True)
    psd_path = os.path.join(SCENE_DIR, "scene-004.psd")
    ecproj = os.path.join(SCENE_DIR, "scene-004.ecproj")
    jsx_path = os.path.join(SCENE_DIR, "animate-004.jsx")

    print("building PSD design asset...")
    build_psd(psd_path)

    if os.path.exists(ecproj):
        os.remove(ecproj)
    print("creating native project...")
    ec(["--empty", "--save-as", ecproj, "exec", "comp.new", "--params",
        json.dumps({"name": "scene-004", "width": W, "height": H, "frameRate": FPS, "duration": DUR,
                    "background": "#000000", "open": True})])
    ec(["exec", "comp.settings", "--params",
        json.dumps({"comp": "scene-004", "frameRate": FPS, "duration": DUR, "background": "#000000"})],
       project=ecproj, save=True)
    ec(["exec", "comp.open", "--params", json.dumps({"comp": "scene-004"})], project=ecproj, save=True)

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
        ec(["exec", "comp.open", "--params", json.dumps({"comp": "scene-004"})], project=ecproj, save=True)
        posx = round(col["x0"] * SX + w / 2.0, 2)
        ec(["exec", "layer.addItem", "--params",
            json.dumps({"item": cname, "index": 1, "position": [posx, 540]})],
           project=ecproj, save=True)

    # 1px vertical separators between columns (drawn on top of the panels)
    ec(["exec", "comp.open", "--params", json.dumps({"comp": "scene-004"})], project=ecproj, save=True)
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
