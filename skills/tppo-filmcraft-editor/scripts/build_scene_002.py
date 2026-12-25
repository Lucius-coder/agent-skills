#!/usr/bin/env python3
"""Build scene-002 EffectCraft project (Mogoon Artist Study) v2."""
import json, os, re, subprocess, tempfile

SKILL_ROOT = "/home/lucius-coder/.agents/skills/tppo-filmcraft-editor"
VIDEO_NAME = "Copying other’s art to learn their secrets ｜ Mogoon (モ誰) Artist Study [FgqpVKzuiXM]"
OUT_ROOT = os.path.join(SKILL_ROOT, "assets", "animations", VIDEO_NAME)
SCENE_DIR = os.path.join(OUT_ROOT, "scene-002")

W, H, FPS = 1920, 1080, 24
FRAMES = 132
DUR = FRAMES / 24.0
SX = 1920.0 / 854.0
SY = 1080.0 / 480.0

PURPLE = "#B505FF"
BLACK = "#000000"
X_WHITE = "#E7E9EA"
X_GRAY = "#71767B"
X_HASH = "#8B98A5"
X_DIV = "#2F3336"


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


# ---------------------------------------------------------------- PSD shapes

CELLS = [
    ("PLACEHOLDER_01", 0.0, 0.0, 154.5, 241.5, "#773840"),
    ("PLACEHOLDER_02", 0.0, 241.5, 154.5, 238.5, "#778DB2"),
    ("PLACEHOLDER_03", 154.5, 0.0, 148.0, 241.5, "#563E39"),
    ("PLACEHOLDER_04", 154.5, 241.5, 148.0, 238.5, "#8B7C79"),
    ("PLACEHOLDER_05", 302.5, 0.0, 209.0, 241.5, "#685C72"),
    ("PLACEHOLDER_06", 302.5, 241.5, 209.0, 238.5, "#634849"),
    ("PLACEHOLDER_07", 511.5, 0.0, 170.0, 241.5, "#423336"),
    ("PLACEHOLDER_08", 511.5, 241.5, 170.0, 238.5, "#57596D"),
    ("PLACEHOLDER_09", 681.5, 0.0, 172.5, 480.0, "#746681"),
]
PILLS = [
    ("PILL_TL", 9.0, 16.0, 117.0, 16.0, 8.0, PURPLE),
    ("PILL_BL", 8.0, 450.0, 78.0, 16.0, 8.0, PURPLE),
    ("PILL_B2", 216.0, 451.0, 68.0, 14.0, 7.0, PURPLE),
]
ICONS = [
    ("ICON_TL", 15.0, 22.0, 5.0, 5.0, 1.0, BLACK),
    ("ICON_BL", 16.0, 454.0, 8.0, 8.0, 2.0, BLACK),
    ("ICON_B2", 222.0, 454.0, 10.0, 8.0, 2.0, BLACK),
]
TITLE_PILL = ("PILL_TITLE", 241.0, 205.0, 371.0, 70.0, 35.0, BLACK)


def build_psd(psd_path):
    cmds = []
    for name, x, y, w, h, color in CELLS:
        cmds.append(("shape.create", {"kind": "rect", "rect": [cx(x), cy(y), cx(w), cy(h)], "fill": color, "name": name}))
    for name, x, y, w, h, r, color in PILLS:
        cmds.append(("shape.create", {"kind": "roundedRect", "rect": [cx(x), cy(y), cx(w), cy(h)], "radii": cy(r), "fill": color, "name": name}))
    for name, x, y, w, h, r, color in ICONS:
        cmds.append(("shape.create", {"kind": "roundedRect", "rect": [cx(x), cy(y), cx(w), cy(h)], "radii": cy(r), "fill": color, "name": name}))
    name, x, y, w, h, r, color = TITLE_PILL
    cmds.append(("shape.create", {"kind": "roundedRect", "rect": [cx(x), cy(y), cx(w), cy(h)], "radii": cy(r), "fill": color, "name": name}))
    argv = ["photocraft-cli", "run", "--new",
            json.dumps({"width": W, "height": H, "background": "#000000", "name": "scene-002"})]
    for cid, params in cmds:
        argv.extend(["--cmd", cid, "--params", json.dumps(params)])
    argv.extend(["--out", psd_path])
    run(argv, timeout=300)
    return psd_path


# ---------------------------------------------------------------- native text layers (inside COLLAGE comp)

# name, text, center_x_ref, baseline_ref, size_comp, hScale, font, style, color
TEXT_LAYERS = [
    ("TEXT_TL", "Artist Study: Mogoon (モ誰)", 71.0, 27.5, 21.0, 80.0, "AllRoundGothic-Medium", None, BLACK),
    ("TEXT_BL", "@jeonghee1414", 56.0, 462.5, 19.0, 90.0, "AllRoundGothic-Medium", None, BLACK),
    ("TEXT_B2", "件数: 18795052", 260.0, 462.5, 18.0, 88.0, "AllRoundGothic-Medium", None, BLACK),
    ("TINY_1", "mo", 481.5, 213.5, 12.0, 90.0, "AllRoundGothic-Bold", None, PURPLE),
    ("TINY_2", "dare", 534.0, 213.5, 12.0, 90.0, "AllRoundGothic-Bold", None, PURPLE),
    ("TITLE_MOGOON", "Mogoon", 358.0, 259.5, 129.0, 71.5, "AllRoundGothic-Bold", None, PURPLE),
    ("TITLE_OPEN", "[", 455.5, 250.8, 100.0, 105.0, "AllRoundGothic-Bold", None, PURPLE),
    ("TITLE_JP", "も誰", 511.5, 259.5, 105.5, 104.3, "Noto Sans CJK JP", "Bold", PURPLE),
    ("TITLE_CLOSE", "]", 567.5, 250.8, 100.0, 105.0, "AllRoundGothic-Bold", None, PURPLE),
]


def text_layer_commands():
    cmds = []
    for name, text, xr, yr, size, hs, font, style, color in TEXT_LAYERS:
        p = {"text": text, "name": name, "position": [cx(xr), cy(yr)], "font": font,
             "size": size, "fill": color, "hScale": hs}
        if style:
            p["style"] = style
        cmds.append(("layer.newText", p))
    return cmds


# ---------------------------------------------------------------- timing tables (ref px, 1-based frame index)

def table(default, data):
    t = [default] * (FRAMES + 1)
    for k, v in data.items():
        t[k] = v
    return t


DROP1 = {i: -2.5 * (i - 113) for i in range(114, 127)}  # header drift after settle
P1 = table(1000.0, {94: 462, 95: 421, 96: 355, 97: 290, 98: 241, 99: 201, 100: 167, 101: 144, 102: 120,
                    103: 102, 104: 86, 105: 72, 106: 58, 107: 47, 108: 36, 109: 26, 110: 16, 111: 13,
                    112: 6, 113: 0, **DROP1})
for i in range(127, FRAMES + 1):
    P1[i] = -30.0
B2 = table(-1000.0, {103: 243, 104: 282, 105: 314, 106: 339, 107: 361, 108: 379, 109: 396, 110: 410,
                     111: 422, 112: 433, 113: 443, 114: 451, 115: 459, 116: 466, 117: 472, 118: 477,
                     119: 480, 120: 480, 121: 480, 122: 480, 123: 480, 124: 480, 125: 480, 126: 480,
                     127: 480, 128: 480, 129: 480, 130: 480, 131: 480, 132: 480})
DROP3 = {124: -5, 125: -9, 126: -13, 127: -17, 128: -21, 129: -25}
for i in range(130, FRAMES + 1):
    DROP3[i] = -30.0
P3 = table(1000.0, {103: 464, 104: 428, 105: 367, 106: 299, 107: 250, 108: 209, 109: 175, 110: 148,
                    111: 122, 112: 106, 113: 92, 114: 75, 115: 62, 116: 51, 117: 41, 118: 32, 119: 24,
                    120: 19, 121: 11, 122: 6, 123: 0, **DROP3})

O1 = table(72.0, {96: 78, 97: 75, 98: 71, 99: 71, 100: 74, 101: 71, 102: 73, 103: 72, 104: 72, 105: 71,
                  106: 73, 107: 31, 108: -20, 109: -79, 110: -130, 111: -197, 112: -207, 113: -212,
                  114: -220, 115: -227, 116: -231, 117: -234, 118: -237, 119: -239, 120: -241,
                  121: -242, 122: -243, 123: -259, 124: -288, 125: -331, 126: -821, 127: -821,
                  128: -837, 129: -837, 130: -837, 131: -850, 132: -850})
O2 = table(278.0, {103: 278, 104: 278, 105: 278, 106: 286, 107: 296, 108: 326, 109: 373, 110: 434,
                   111: 252, 112: 292, 113: 308, 114: 310, 115: 309, 116: 310, 117: 308, 118: 309,
                   119: 310, 120: 314, 121: 321, 122: 333, 123: 350, 124: 383, 125: 430, 126: -120,
                   127: -16, 128: 11, 129: 12, 130: 19, 131: 19, 132: 19})
O3 = table(71.0, {103: 71, 104: 72, 105: 99, 106: 101, 107: 97, 108: 97, 109: 98, 110: 98, 111: 101,
                  112: 96, 113: 26, 114: -100, 115: -100, 116: -149, 117: -195, 118: -195, 119: -195,
                  120: -197, 121: -195, 122: -195, 123: -194, 124: -199, 125: -202, 126: -205,
                  127: -208, 128: -210, 129: -217, 130: -60, 131: -61, 132: -62})

CL1 = [0.0] * (FRAMES + 1)
CL2 = [0.0] * (FRAMES + 1)
CL3 = [0.0] * (FRAMES + 1)
for i in range(1, FRAMES + 1):
    CL1[i] = O1[i] if i < 114 else O1[i] - P1[i]
    drift2 = max(0, (i - 119) * 2)
    CL2[i] = O2[i] + 142.222
    CL3[i] = O3[i] if i < 124 else O3[i] - P3[i]

TOP1 = list(P1)
TOP2 = [B2[i] - 622.222 for i in range(FRAMES + 1)]
TOP3 = list(P3)

BLUR = {1: 54.0, 2: 27.0, 3: 15.7, 4: 11.2, 5: 9.0, 6: 6.7, 7: 4.5, 8: 2.25, 9: 0.9, 10: 0.0, 11: 0.0}
BRIGHT = {1: 22.0, 2: 14.5, 3: 15.5, 4: 13.6, 5: 11.4, 6: 8.8, 7: 6.5, 8: 4.1, 9: 1.6, 10: 0.0, 11: 0.0}

# ---------------------------------------------------------------- feed column specs

COLUMNS = [
    {
        "id": 1, "x0": 0.0, "width_ref": 298.0, "img_x": 35.0, "img_w": 189.0, "img_h": 251.0,
        "avatar_x": 5.0, "avatar_d": 19.0, "name_x": 28.0, "pitch": 314.0, "scale": 1.0,
        "cards": [
            ("30日目,陰八魔アル", "May 17", "51", "14.1K", "93.1K", "#9C8B7C"),
            ("21日目 赤髪ショコラ", "May 16", "88", "21.3K", "157.5K", "#4E6177"),
            ("28日目,天童アリス", "May 15", "65", "21.3K", "137.5K", "#77879A"),
            ("18日目,陰八魔アル", "May 14", "40", "12.4K", "77K", "#4E6277"),
            ("30日目,天童アリス", "May 20", "58", "32.4K", "112K", "#6E7C8C"),
            ("100日目,双葉杏", "Jul 26", "186", "11", "41.1K", "#5C6B7C"),
            ("2日目 赤髪ショコラ", "May 14", "68", "18.1K", "108.3K", "#8A7F74"),
        ],
    },
    {
        "id": 2, "x0": 296.0, "width_ref": 284.0, "img_x": 23.0, "img_w": 189.0, "img_h": 225.0,
        "avatar_x": 2.0, "avatar_d": 19.0, "name_x": 22.0, "pitch": 289.0, "scale": 1.0,
        "cards": [
            ("9日目メルトリリス", "May 19", "24", "9.4K", "60K", "#6A6476"),
            ("3日目シャニ・オルタ", "May 20", "21", "13.4K", "72K", "#635F63"),
            ("33日目,ジャンヌ・オルタ", "May 20", "58", "32.4K", "112K", "#685E68"),
            ("30日目,藍御前", "May 21", "41", "17.1K", "97K", "#656067"),
            ("28日目,天童アリス", "May 21", "65", "13.4K", "72K", "#61605F"),
            ("21日目 赤髪ショコラ", "May 16", "88", "21.3K", "157.5K", "#635F63"),
            ("9日目メルトリリス", "May 19", "24", "13.4K", "72K", "#685E68"),
        ],
    },
    {
        "id": 3, "x0": 580.0, "width_ref": 274.0, "img_x": 34.0, "img_w": 212.0, "img_h": 250.0,
        "avatar_x": 6.0, "avatar_d": 21.0, "name_x": 27.0, "pitch": 314.0, "scale": 1.12,
        "cards": [
            ("2日目 赤髪ショコラ", "May 14", "68", "18.1K", "108.3K", "#5F5872"),
            ("100日目,双葉杏", "Jul 26", "186", "11", "41.1K", "#F7F7F7"),
            ("1日目,双葉杏", "Jul 25", "204", "84", "22.1K", "#B89EB9"),
            ("30日目,ジャンヌ・オルタ", "May 20", "58", "32.4K", "112K", "#6B5F78"),
            ("9日目メルトリリス", "May 19", "24", "9.4K", "60K", "#665C6F"),
            ("18日目,藍御前", "May 21", "41", "17.1K", "97K", "#7E8494"),
            ("2日目 赤髪ショコラ", "May 14", "68", "18.1K", "108.3K", "#5F5872"),
        ],
    },
]


def col_layer_commands(col):
    n = col["id"]
    sx = col["scale"]
    w = round(col["width_ref"] * SX)
    cmds = []
    # opaque black panel background (bottom-most, created first)
    cmds.append(("layer.newSolid", {"name": f"BG_FEED_C{n}", "color": BLACK, "width": w, "height": H}))
    cmds.append(("layer.newNull", {"name": f"CNT_C{n}"}))

    def txt(name, text, x, y, size, color, font="AllRoundGothic-Medium", style=None, hscale=None):
        p = {"text": text, "name": name, "position": [round(x, 2), round(y, 2)],
             "font": font, "size": round(size, 2), "fill": color}
        if style:
            p["style"] = style
        if hscale:
            p["hScale"] = hscale
        cmds.append(("layer.newText", p))

    def shape(name, kind, size, fill, pos, stroke=None, stroke_w=None, roundness=None):
        p = {"kind": kind, "name": name, "size": [round(size[0], 2), round(size[1], 2)],
             "position": [round(pos[0], 2), round(pos[1], 2)], "fill": fill}
        if stroke:
            p["stroke"] = stroke
            p["strokeWidth"] = round(stroke_w, 2)
        cmds.append(("layer.newShape", p))
        if roundness is not None:
            cmds.append(("prop.set", {"layer": name, "path": "contents/group/contents/rect/roundness", "value": round(roundness, 2)}))

    content_names = []
    for k, (caption, date, rep, rt, hrt, color) in enumerate(col["cards"]):
        img_top = k * col["pitch"]
        shape(f"PLACEHOLDER_FEED_C{n}_{k}", "rounded", (cx(col["img_w"]), cy(col["img_h"])), color,
              (cx(col["img_x"] + col["img_w"] / 2.0), cy(img_top + col["img_h"] / 2.0)), roundness=cy(10.0))
        content_names.append(f"PLACEHOLDER_FEED_C{n}_{k}")
        avc = (cx(col["avatar_x"] + col["avatar_d"] / 2.0), cy(img_top - 32.0 + col["avatar_d"] / 2.0))
        shape(f"AVATAR_C{n}_{k}", "ellipse", (cx(col["avatar_d"]) * sx, cx(col["avatar_d"]) * sx), X_WHITE, avc)
        content_names.append(f"AVATAR_C{n}_{k}")
        shape(f"AVATAR_FG_C{n}_{k}", "ellipse", (cx(col["avatar_d"]) * 0.45 * sx, cx(col["avatar_d"]) * 0.45 * sx), "#0F1419", avc)
        content_names.append(f"AVATAR_FG_C{n}_{k}")

        base = col["name_x"] * SX * sx
        txt(f"NAME_C{n}_{k}", "モ誰", base, cy(img_top - 22.0), 24.0 * sx, X_WHITE, "Noto Sans CJK JP", "Bold")
        content_names.append(f"NAME_C{n}_{k}")
        txt(f"HANDLE_C{n}_{k}", f"@jeonghee1414 · {date}", base + 46.0 * sx, cy(img_top - 22.0), 16.5 * sx, X_GRAY)
        content_names.append(f"HANDLE_C{n}_{k}")
        txt(f"CAPTION_C{n}_{k}", caption, base, cy(img_top - 9.0), 21.0 * sx, X_WHITE, "Noto Sans CJK JP", "Medium")
        content_names.append(f"CAPTION_C{n}_{k}")
        txt(f"HASH_C{n}_{k}", "#100日チャレンジ", base, cy(img_top - 1.0), 17.0 * sx, X_HASH)
        content_names.append(f"HASH_C{n}_{k}")

        ax = (col["img_x"] - 11.0) * SX
        ay = cy(img_top + col["img_h"] + 17.0)
        gaps = [0.0, 52.0, 90.0, 130.0]
        syms = ["○", "↻", "♡", "↗"]
        counts = [rep, rt, hrt, None]
        for gi in range(4):
            ix = ax + gaps[gi] * SX * sx
            txt(f"ACTI_C{n}_{k}_{gi}", syms[gi], ix, ay, 13.0 * sx, X_GRAY, "DejaVu Sans")
            content_names.append(f"ACTI_C{n}_{k}_{gi}")
            if counts[gi] is not None:
                txt(f"ACTC_C{n}_{k}_{gi}", counts[gi], ix + 11.0 * SX * sx, ay, 11.5 * sx, X_GRAY)
                content_names.append(f"ACTC_C{n}_{k}_{gi}")
        dy = cy(img_top + col["img_h"] + 25.0)
        shape(f"DIV_C{n}_{k}", "rect", (cx(col["width_ref"] - 30.0), 2.0), X_DIV,
              (cx((col["width_ref"] - 30.0) / 2.0 + 8.0), dy))
        content_names.append(f"DIV_C{n}_{k}")

    # header layers (drawn above content)
    bar_h = cy(25.0)
    shape(f"HDR_BAR_C{n}", "rect", (float(w), bar_h), BLACK, (w / 2.0, bar_h / 2.0))
    cmds.append(("layer.setParent", {"layers": content_names, "parent": f"CNT_C{n}", "compensate": True}))
    txt(f"HDR_ARROW_C{n}", "←", cx(10.0), cy(15.0), 20.0, X_WHITE, "DejaVu Sans")
    txt(f"HDR_NAME_C{n}", "モ誰", cx(30.0), cy(15.0), 28.0, X_WHITE, "Noto Sans CJK JP", "Bold")
    txt(f"HDR_SUB_C{n}", "687 Photos & videos", cx(30.0), cy(23.0), 17.0, X_GRAY)
    shape(f"HDR_FOLLOW_BG_C{n}", "rounded", (cx(58.0), cy(13.0)), BLACK,
          (cx(233.0 + 29.0), cy(5.0 + 6.5)), stroke=X_WHITE, stroke_w=2.5, roundness=29.0)
    txt(f"HDR_FOLLOW_C{n}", "Following", cx(262.0), cy(14.2), 12.5, X_WHITE, "AllRoundGothic-Bold")
    return cmds


ANIM_JSX = r"""
function findComp(name) {
  for (var i = 1; i <= app.project.numItems; i++) {
    var it = app.project.item(i);
    if (it && it.typeName === "Composition" && it.name === name) return it;
  }
  return null;
}
var main = findComp("scene-002");
if (!main) { writeLn("ERR no main comp"); } else {
  var FPS = 24;
  function T(i) { return (i - 1) / FPS; }
  var SY = 2.25;

  // --- COLLAGE effects & scale
  var col = main.layer("COLLAGE");
  var fx = col.property("ADBE Effect Parade");
  var blur = fx.addProperty("ec.blur.gaussian");
  var bp = blur.property(1);
  var bc = fx.addProperty("ec.color.brightnesscontrast");
  var br = bc.property(1);
  var BLUR = __BLUR__, BRIGHT = __BRIGHT__;
  for (var k in BLUR) { bp.setValueAtTime(T(parseInt(k)), BLUR[k]); }
  for (var k2 in BRIGHT) { br.setValueAtTime(T(parseInt(k2)), BRIGHT[k2]); }
  var tr = col.property("ADBE Transform Group");
  var sc = tr.property("ADBE Scale");
  sc.setValueAtTime(0, [100, 100, 100]);
  sc.setValueAtTime(T(10), [100, 100, 100]);
  sc.setValueAtTime(T(93), [97.1, 97.1, 100]);
  sc.setValueAtTime(T(132), [95.74, 95.74, 100]);

  // --- feed panels
  var TOP1 = __TOP1__, TOP2 = __TOP2__, TOP3 = __TOP3__;
  var layers = {1: "FEED_C1", 2: "FEED_C2", 3: "FEED_C3"};
  var tops = {1: TOP1, 2: TOP2, 3: TOP3};
  for (var n = 1; n <= 3; n++) {
    var l = main.layer(layers[n]);
    if (!l) { writeLn("ERR missing " + layers[n]); continue; }
    var trg = l.property("ADBE Transform Group");
    var trp = trg.property("ADBE Position");
    var anc = trg.property("ADBE Anchor Point").valueAtTime(0, false);
    var base = trp.valueAtTime(0, false);
    var bx = base[0];
    for (var i = 1; i <= 132; i++) {
      trp.setValueAtTime(T(i), [bx, tops[n][i] * SY + anc[1], 0]);
    }
  }

  // --- content nulls inside panels
  var CL1 = __CL1__, CL2 = __CL2__, CL3 = __CL3__;
  var offs = {1: CL1, 2: CL2, 3: CL3};
  var Wn = {1: 634, 2: 627, 3: 616};
  for (var n2 = 1; n2 <= 3; n2++) {
    var pc = findComp("FEED_C" + n2);
    if (!pc) { writeLn("ERR missing nested FEED_C" + n2); continue; }
    var nl = pc.layer("CNT_C" + n2);
    if (!nl) { writeLn("ERR missing CNT_C" + n2); continue; }
    var np = nl.property("ADBE Transform Group").property("ADBE Position");
    var nb = np.valueAtTime(0, false);
    for (var j = 1; j <= 132; j++) {
      np.setValueAtTime(T(j), [nb[0], nb[1] + offs[n2][j] * SY, 0]);
    }
  }
  writeLn("OK scene-002 animation v2");
}
"""


def build():
    os.makedirs(SCENE_DIR, exist_ok=True)
    psd_path = os.path.join(SCENE_DIR, "scene-002.psd")
    ecproj = os.path.join(SCENE_DIR, "scene-002.ecproj")
    jsx_path = os.path.join(SCENE_DIR, "animate-002.jsx")

    print("building PSD shapes...")
    build_psd(psd_path)

    if os.path.exists(ecproj):
        os.remove(ecproj)
    print("importing PSD...")
    ec(["--empty", "--save-as", ecproj, "exec", "file.import", "--params",
        json.dumps({"paths": [psd_path], "importAs": "compositionLayerSizes"})])
    ec(["exec", "comp.settings", "--params",
        json.dumps({"comp": "scene-002", "frameRate": FPS, "duration": DUR, "background": "#000000"})],
       project=ecproj, save=True)

    info = ec(["info"], project=ecproj)
    m = re.search(r'active comp \d+ "scene-002"[^\n]*\n((?:  #\d+ id .*\n)+)', info)
    if not m:
        raise RuntimeError("cannot parse main comp layers:\n" + info)
    lidxs = [int(x) for x in re.findall(r'#(\d+) id', m.group(1))]
    print("main layer indexes:", lidxs)
    ec(["exec", "layer.precompose", "--params",
        json.dumps({"layers": lidxs, "name": "COLLAGE", "mode": "move"})], project=ecproj, save=True)

    print("adding native text layers to COLLAGE...")
    ec(["exec", "comp.open", "--params", json.dumps({"comp": "COLLAGE"})], project=ecproj, save=True)
    run_cmds_file(ecproj, text_layer_commands())
    ec(["exec", "comp.open", "--params", json.dumps({"comp": "scene-002"})], project=ecproj, save=True)

    for col in COLUMNS:
        n = col["id"]
        w = round(col["width_ref"] * SX)
        cname = f"FEED_C{n}"
        print("creating", cname, w)
        ec(["exec", "comp.new", "--params",
            json.dumps({"name": cname, "width": w, "height": (1400 if n == 2 else H), "frameRate": FPS, "duration": DUR,
                        "background": "#000000", "open": True})], project=ecproj, save=True)
        ec(["exec", "comp.open", "--params", json.dumps({"comp": cname})], project=ecproj, save=True)
        run_cmds_file(ecproj, col_layer_commands(col))
        ec(["exec", "comp.open", "--params", json.dumps({"comp": "scene-002"})], project=ecproj, save=True)
        cxl = 0.0 if n == 1 else (296.0 if n == 2 else 580.0)
        posx = round(cxl * SX + w / 2.0, 2)
        ec(["exec", "layer.addItem", "--params",
            json.dumps({"item": cname, "index": 1, "position": [posx, 540]})],
           project=ecproj, save=True)

    jsx = (ANIM_JSX
           .replace("__BLUR__", json.dumps(BLUR))
           .replace("__BRIGHT__", json.dumps(BRIGHT))
           .replace("__TOP1__", json.dumps(TOP1))
           .replace("__TOP2__", json.dumps(TOP2))
           .replace("__TOP3__", json.dumps(TOP3))
           .replace("__CL1__", json.dumps(CL1))
           .replace("__CL2__", json.dumps(CL2))
           .replace("__CL3__", json.dumps(CL3)))
    with open(jsx_path, "w") as f:
        f.write(jsx)
    print("applying animation jsx...")
    out = ec(["script", jsx_path], project=ecproj, save=True, timeout=600)
    print(out[-600:])
    print("done")


if __name__ == "__main__":
    build()
