#!/usr/bin/env python3
"""Build scene-005 EffectCraft project (Mogoon Artist Study) — 3-column X-feed wall + kinetic overlay, 68f.

Reference: Scene-005.mp4 854x480 @ 24 fps, 68 frames.
Same 3-column feed wall as scene-003/004 (nested FEED_C1/2/3 comps, content null CNT_Cn keyed per frame),
all cards regular pitch 314 ref px, image 189x250, placeholder artwork swappable.
This scene continues the same feed (C1 23日目..20日目 match scene-004's C1 23日目; C2 38日目 大鳳 = scene-004 C2 S1).
NEW in scene-005:
  - "..." menu dots at the right edge of every card header (col-local x 274.5..280.5 / 276.5..282.5 / 277.5..283.5, y top-32.3)
  - C3 94日目,芹沢あさひ is liked: filled pink heart (#FA317D) + pink heart count
  - big kinetic overlay typography appearing cumulatively with hard cuts (no animation):
      WHAT f26, KIND f38, OF f43, SUPER f57.
    AllRoundGothic-Bold, per-letter text layers calibrated so each letter's ink box equals the reference
    letter bbox (cap height 88 ref px, bands y 52..139 and 148..237). Reference fill is a two-tone
    pink/violet texture; approximated per letter with the measured median RGB of each letter.
"""
import json, os, re, subprocess, tempfile

SKILL_ROOT = "/home/lucius-coder/.agents/skills/tppo-filmcraft-editor"
VIDEO_NAME = "Copying other’s art to learn their secrets ｜ Mogoon (モ誰) Artist Study [FgqpVKzuiXM]"
OUT_ROOT = os.path.join(SKILL_ROOT, "assets", "animations", VIDEO_NAME)
SCENE_DIR = os.path.join(OUT_ROOT, "scene-005")

W, H, FPS = 1920, 1080, 24
FRAMES = 68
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
DOTS_COLOR = "#A8A8A8"
LIKE_HEART = "#FA317D"
LIKE_COUNT = "#C25577"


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
PITCH = 314.0

# card tuple: (tag, k, fill, caption, date, counts, liked)
# content top_ref = PITCH * k  (k may be negative: C2 scrolls down revealing slots -4..1)
COLUMNS = [
    {
        "id": 1, "x0": 0.0, "width_ref": 277.5, "img_x": 35.0, "text_x": 35.0, "avatar_cx": 17.5,
        "icon_off": [0.93, 60.0, 128.3, 197.5], "count_off": [15.5, 75.5, 143.5],
        "div_x0": 5.0, "div_x1": 272.0, "div_y": 271.5, "div_color": "#242424", "tdy": 0.0,
        "dots_x": [275.5, 278.5, 281.5],
        "cards": [
            ("S0", 0, "#4C3633", "24日目,ゴールドシップ", "May 11", ("101", "20.2K", "111.2K"), False),
            ("S1", 1, "#89858C", "23日目,ダイワスカーレット", "May 10", ("77", "19.2K", "111.5K"), False),
            ("S2", 2, "#5F4E58", "22日目,ライスシャワー", "May 9", ("74", "17.3K", "112.9K"), False),
            ("S3", 3, "#B59EA6", "21日目,メジロマックイーン", "May 8", ("42", "13.6K", "80.8K"), False),
            ("S4", 4, "#8AB9D7", "20日目,猫(lumine)", "May 7", ("75", "19.3K", "126.8K"), False),
        ],
    },
    {
        "id": 2, "x0": 282.0, "width_ref": 293.0, "img_x": 37.0, "text_x": 37.0, "avatar_cx": 18.5,
        "icon_off": [0.93, 62.0, 132.3, 201.5], "count_off": [16.5, 76.5, 148.5],
        "div_x0": 3.0, "div_x1": 289.0, "div_y": 271.5, "div_color": "#191919", "tdy": 1.0,
        "dots_x": [277.5, 280.5, 283.5],
        "cards": [
            ("S0", -4, "#C7C6C7", "43日目,メイ", "May 30", ("37", "10.2K", "81.4K"), False),
            ("S1", -3, "#6D6872", "42日目,ルリナ", "May 29", ("61", "10.9K", "78.1K"), False),
            ("S2", -2, "#4E2D51", "41日目,マリィ", "May 28", ("48", "10.3K", "77.3K"), False),
            ("S3", -1, "#4A515B", "40日目,シュヴァルツ", "May 27", ("52", "10K", "70.3K"), False),
            ("S4", 0, "#6E5054", "39日目,スルト", "May 26", ("62", "13K", "83K"), False),
            ("S5", 1, "#909CA9", "38日目,大鳳", "May 25", ("110", "16.8K", "128.6K"), False),
            # 44日目: only its bottom sliver + action row show at the top of C2 in f57-68 (header never visible)
            ("S6", -5, "#1D1A1B", "44日目,?", "May 30", ("68", "7.7K", "55.0K"), False),
        ],
    },
    {
        "id": 3, "x0": 575.0, "width_ref": 279.0, "img_x": 39.0, "text_x": 39.0, "avatar_cx": 21.0,
        "icon_off": [0.93, 59.0, 127.3, 197.5], "count_off": [14.5, 74.5, 142.5],
        "div_x0": 4.0, "div_x1": 277.5, "div_y": 271.5, "div_color": "#1E1E1E", "tdy": 1.0,
        "dots_x": [278.2, 281.2, 284.2],
        "cards": [
            ("S0", 0, "#625260", "95日目,樋口円香", "Jul 21", ("69", "16.3K", "107.3K"), False),
            ("S1", 1, "#C3BBC7", "94日目,芹沢あさひ", "Jul 20", ("60", "20.5K", "132.2K"), True),
            ("S2", 2, "#B27A7B", "93日目,ヴァンパイア", "Jul 19", ("51", "20.1K", "152.5K"), False),
            ("S3", 3, "#B2B8CA", "92日目,Tell Your World", "Jul 18", ("64", "21.6K", "140.3K"), False),
            ("S4", 4, "#7F8687", "91日目,レーシングミク2022", "Jul 17", ("71", "24.4K", "165.6K"), False),
            ("S5", 5, "#564B56", "90日目,World is Mine", "Jul 16", ("74", "21.5K", "137.2K"), False),
            ("S6", 6, "#A7BBB8", "89日目,炉心融解", "Jul 15", ("58", "14.2K", "96.5K"), False),
        ],
    },
]


# ---------------------------------------------------------------- timing tables (ref px, 1-based frame index; image top of slot k=0)

def table(values):
    t = [0.0] * (FRAMES + 1)
    for i, v in enumerate(values, start=1):
        t[i] = float(v)
    return t


OFF1 = table([-37.0, -93.1, -93.1, -104.3, -113.5, -116.5, -116.5, -116.5, -116.5, -116.5, -116.5, -116.5, -116.5, -116.5, -116.5, -116.5, -134.5, -218.5, -218.5, -278.2, -391.5, -445.4, -445.4, -452.3, -458.5, -458.5, -458.5, -458.5, -458.5, -458.5, -458.5, -458.5, -458.5, -473.3, -669.8, -669.8, -669.8, -709.5, -709.5, -709.5, -744.6, -751.8, -751.8, -751.8, -751.8, -751.8, -751.8, -751.8, -751.8, -751.8, -751.8, -751.8, -751.8, -753.8, -753.8, -769.6, -852.6, -958.3, -958.3, -999.8, -1024.7, -1044.7, -1044.7, -1045.0, -1045.0, -1045.0, -1045.0, -1045.0])
OFF2 = table([40.0, 40.0, 40.0, 78.1, 354.2, 354.2, 354.2, 354.2, 354.2, 354.2, 354.2, 357.2, 366.4, 380.5, 412.4, 461.6, 585.7, 628.4, 646.4, 647.4, 647.4, 647.4, 647.4, 647.4, 647.4, 647.4, 647.4, 647.4, 647.4, 647.4, 647.8, 650.3, 674.5, 710.3, 763.5, 763.5, 956.6, 984.5, 989.5, 989.5, 989.5, 989.5, 989.5, 989.5, 989.5, 989.5, 989.5, 989.5, 989.5, 989.5, 992.5, 992.5, 997.4, 997.4, 997.4, 1227.4, 1320.7, 1331.5, 1331.5, 1331.5, 1331.5, 1331.5, 1331.5, 1331.5, 1331.5, 1331.5, 1331.5, 1331.9])
OFF3 = table([-140.0, -140.0, -207.47, -271.48, -325.39, -360.2, -375.3, -383.0, -382.9, -382.9, -382.9, -382.9, -382.9, -382.9, -382.9, -382.9, -382.9, -386.2, -403.3, -673.2, -673.2, -673.2, -704.4, -704.4, -717.5, -721.8, -724.2, -724.6, -724.6, -724.6, -724.6, -724.6, -724.6, -724.6, -724.6, -724.6, -726.5, -748.9, -800.8, -955.8, -1024.8, -1077.0, -1104.3, -1115.1, -1115.5, -1115.5, -1115.5, -1115.5, -1115.5, -1115.5, -1115.5, -1115.5, -1120.7, -1357.7, -1357.7, -1409.6, -1409.6, -1409.6, -1439.8, -1456.8, -1457.2, -1457.2, -1457.2, -1457.2, -1457.2, -1457.2, -1457.2, -1457.2])
OFFS = {1: OFF1, 2: OFF2, 3: OFF3}


# ---------------------------------------------------------------- kinetic overlay typography (AllRoundGothic-Bold)

# word, letter, ref ink bbox (x0,x1,y0,y1), EffectCraft size px (vScale 100), hScale %, ARG ink offset from position
# (dx, dy; dy negative = ink top is above baseline), measured median fill RGB of the reference letter, start frame
OVERLAY = [
    ("WHAT", "W", (138, 227, 52, 139), 296.63, 82.36, (13, -194), "#F009FF", 26),
    ("WHAT", "H", (230, 281, 52, 139), 302.29, 67.98, (14, -198), "#9F01FE", 26),
    ("WHAT", "A", (284, 345, 52, 139), 297.02, 81.20, (12, -198), "#A203FE", 26),
    ("WHAT", "T", (346, 381, 52, 139), 302.67, 51.32, (4, -198), "#FC0CFD", 26),
    ("KIND", "K", (402, 455, 52, 139), 302.29, 71.21, (14, -198), "#D607FE", 38),
    ("KIND", "I", (458, 481, 52, 139), 302.29, 109.96, (22, -198), "#FF0CFD", 38),
    ("KIND", "N", (488, 537, 52, 139), 297.02, 67.17, (10, -198), "#A101FF", 38),
    ("KIND", "D", (545, 597, 52, 139), 302.29, 67.65, (14, -198), "#A101FE", 38),
    ("OF", "O", (620, 671, 50, 141), 304.77, 55.13, (6, -203), "#A603FE", 43),
    ("OF", "F", (678, 716, 52, 139), 302.29, 60.78, (12, -198), "#A201FE", 43),
    ("SUPER", "S", (68, 119, 148, 237), 297.06, 79.81, (7, -198), "#A303FE", 57),
    ("SUPER", "U", (124, 177, 148, 237), 302.63, 71.59, (11, -198), "#A101FE", 57),
    ("SUPER", "P", (184, 231, 148, 235), 302.67, 69.09, (14, -198), "#9F01FE", 57),
    ("SUPER", "E", (236, 275, 148, 235), 302.29, 61.20, (12, -198), "#9F01FE", 57),
    ("SUPER", "R", (280, 329, 148, 235), 302.29, 69.31, (14, -198), "#A101FE", 57),
]
OVERLAY_FONT = "AllRoundGothic-Bold"


def overlay_commands():
    cmds = []
    for word, L, (x0, x1, y0, y1), size, hs, (dx, dy), fill, start in OVERLAY:
        cmds.append(("layer.newText", {
            "text": L, "name": f"OV_{word}_{L}",
            "position": [round(x0 * SX - dx, 2), round(y0 * SY - dy, 2)],
            "font": OVERLAY_FONT, "size": round(size, 2), "fill": fill, "justify": "left",
            "hScale": round(hs, 2),
        }))
    return cmds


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
    for (tag, k, fill, caption, date, counts, liked) in col["cards"]:
        sfx = tag
        top = PITCH * k
        shape(f"PLACEHOLDER_FEED_C{n}_{sfx}", "rounded", (cx(IMG_W), cy(IMG_H)), fill,
              (cx(ix + IMG_W / 2.0), cy(top + IMG_H / 2.0)), roundness=cy(IMG_R))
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

        # "..." menu dots (three tiny circles at the right edge of the header)
        for di, dx_ref in enumerate(col["dots_x"]):
            shape(f"DOTS_C{n}_{sfx}_{di}", "ellipse", (cx(1.9), cy(1.9)), DOTS_COLOR,
                  (cx(dx_ref), cy(top - 32.2)))
            content_names.append(f"DOTS_C{n}_{sfx}_{di}")

        syms = ["○", "↻", "♥" if liked else "♡", "↗"]
        isz = [22.0, 27.0, 24.0, 27.0]
        for gi in range(4):
            is_heart = gi == 2
            txt(f"ACTI_C{n}_{sfx}_{gi}", syms[gi], tx + col["icon_off"][gi], top + 265.3, isz[gi],
                LIKE_HEART if (is_heart and liked) else X_GRAY, "DejaVu Sans")
            content_names.append(f"ACTI_C{n}_{sfx}_{gi}")
            if gi < 3:
                colr = LIKE_COUNT if (gi == 2 and liked) else X_GRAY
                txt(f"ACTC_C{n}_{sfx}_{gi}", counts[gi], tx + col["count_off"][gi], top + 263.2, 14.5, colr)
                content_names.append(f"ACTC_C{n}_{sfx}_{gi}")
        dw = col["div_x1"] - col["div_x0"]
        shape(f"DIV_C{n}_{sfx}", "rect", (cx(dw), 1.0 * SY), col["div_color"],
              (cx(col["div_x0"] + dw / 2.0), cy(top + col["div_y"])))
        content_names.append(f"DIV_C{n}_{sfx}")

    cmds.append(("layer.setParent", {"layers": content_names, "parent": f"CNT_C{n}", "compensate": True}))
    return cmds


# ---------------------------------------------------------------- PSD design asset (frame-1 visible placeholder images)

def build_psd(psd_path):
    cmds = []
    for col in COLUMNS:
        off = OFFS[col["id"]][1]
        for (tag, k, fill, caption, date, counts, liked) in col["cards"]:
            y = off + PITCH * k
            if y >= 480 or y + IMG_H <= 0:
                continue
            cmds.append(("shape.create", {"kind": "roundedRect",
                                          "rect": [cx(col["x0"] + col["img_x"]), cy(y), cx(IMG_W), cy(IMG_H)],
                                          "radii": cy(IMG_R), "fill": fill,
                                          "name": f"PLACEHOLDER_FEED_C{col['id']}_{tag}"}))
    argv = ["photocraft-cli", "run", "--new",
            json.dumps({"width": W, "height": H, "background": "#000000", "name": "scene-005"})]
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
var main = findComp("scene-005");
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
  // kinetic overlay typography: hard-cut appearance (layer in-points, no animation)
  var OV = __OVERLAY_STARTS__;
  for (var k = 0; k < OV.length; k++) {
    var ol = main.layer(OV[k][0]);
    if (!ol) { writeLn("ERR missing overlay layer " + OV[k][0]); continue; }
    ol.inPoint = T(OV[k][1]);
  }
  writeLn("OK scene-005 animation");
}
"""


def build():
    os.makedirs(SCENE_DIR, exist_ok=True)
    psd_path = os.path.join(SCENE_DIR, "scene-005.psd")
    ecproj = os.path.join(SCENE_DIR, "scene-005.ecproj")
    jsx_path = os.path.join(SCENE_DIR, "animate-005.jsx")

    print("building PSD design asset...")
    build_psd(psd_path)

    if os.path.exists(ecproj):
        os.remove(ecproj)
    print("creating native project...")
    ec(["--empty", "--save-as", ecproj, "exec", "comp.new", "--params",
        json.dumps({"name": "scene-005", "width": W, "height": H, "frameRate": FPS, "duration": DUR,
                    "background": "#000000", "open": True})])
    ec(["exec", "comp.settings", "--params",
        json.dumps({"comp": "scene-005", "frameRate": FPS, "duration": DUR, "background": "#000000"})],
       project=ecproj, save=True)
    ec(["exec", "comp.open", "--params", json.dumps({"comp": "scene-005"})], project=ecproj, save=True)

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
        ec(["exec", "comp.open", "--params", json.dumps({"comp": "scene-005"})], project=ecproj, save=True)
        posx = round(col["x0"] * SX + w / 2.0, 2)
        ec(["exec", "layer.addItem", "--params",
            json.dumps({"item": cname, "index": 1, "position": [posx, 540]})],
           project=ecproj, save=True)

    # 1px vertical separators between columns
    ec(["exec", "comp.open", "--params", json.dumps({"comp": "scene-005"})], project=ecproj, save=True)
    run_cmds_file(ecproj, [
        ("layer.newShape", {"kind": "rect", "name": "VLINE_1", "size": [round(SX, 2), H],
                            "position": [cx(281.0) + SX / 2.0, 540.0], "fill": VLINE1}),
        ("layer.newShape", {"kind": "rect", "name": "VLINE_2", "size": [round(SX, 2), H],
                            "position": [cx(574.0) + SX / 2.0, 540.0], "fill": VLINE2}),
    ])

    # kinetic overlay typography on top of the feed
    print("adding overlay letters...")
    run_cmds_file(ecproj, overlay_commands())

    starts = [[f"OV_{word}_{L}", start] for (word, L, box, size, hs, off, fill, start) in OVERLAY]
    jsx = (ANIM_JSX
           .replace("__OFF1__", json.dumps(OFF1))
           .replace("__OFF2__", json.dumps(OFF2))
           .replace("__OFF3__", json.dumps(OFF3))
           .replace("__FRAMES__", str(FRAMES))
           .replace("__OVERLAY_STARTS__", json.dumps(starts)))
    with open(jsx_path, "w") as f:
        f.write(jsx)
    print("applying animation jsx...")
    out = ec(["script", jsx_path], project=ecproj, save=True, timeout=600)
    print(out[-600:])
    print("done")


if __name__ == "__main__":
    build()
