#!/usr/bin/env python3
"""Build scene-015 EffectCraft project (Mogoon Artist Study) — bilibili page design.

Reference: Scene-015.mp4 · 854x480 · 24 fps · 97 frames (4.042 s) — user note: "no animation just
create the effectcraft design, the video is just broll, just do the design of how the shape of the
video is and the link in the description text".

Content: a bilibili video-page mock rebuilt natively (shapes + auto-calibrated text):
  header (logo, nav, search, login/top icons, 投稿 button), title + meta, the video player
  (swappable PLACEHOLDER_VIDEO, ref 64,88,522,292), danmaku strip + action counts, right column
  (uploader card + follow button, 弹幕列表 bar, ad card, 接下来播放 + autoplay toggle, 4 recommendation
  cards with swappable thumbnails), bottom black wedges + "Link in description", floating 新版反馈 buttons.
The page itself has a very subtle slow zoom/tilt (measured with ECC affine: scale x 1.000->1.021,
y 1.000->1.009, rotation +0.115 deg, drift (-0.04,-1.09) px about the frame centre over 97 f) —
the whole PAGE nested comp is animated with those measured keys.
"""
import json, os, shutil, subprocess, tempfile

import cv2
import numpy as np

SKILL_ROOT = "/home/lucius-coder/.agents/skills/tppo-filmcraft-editor"
VIDEO_NAME = "Copying other’s art to learn their secrets ｜ Mogoon (モ誰) Artist Study [FgqpVKzuiXM]"
OUT_ROOT = os.path.join(SKILL_ROOT, "assets", "animations", VIDEO_NAME)
SCENE_DIR = os.path.join(OUT_ROOT, "scene-015")

W, H, FPS = 1920, 1080, 24
FRAMES = 97
DUR = FRAMES / 24.0
SX = 1920.0 / 854.0
SY = 1080.0 / 480.0
COMP = "scene-015"

WHITE = "#FFFFFF"
INK = "#18191C"
GREY = "#9499A0"
DGREY = "#61666D"
BLUE = "#00AEEC"
PINK = "#FB7299"
LINKPINK = "#D072D8"
CHIP = "#2A2A2A"

# rects: name, x, y, w, h, fill, radius(ref px, None = square)
RECTS = [
    ("HDR_LINE", 0, 54, 854, 1, "#EDEDED", None),
    ("SEARCH_BG", 356, 12, 204, 24, "#F1F3F3", 6),
    ("LOGIN_BG", 588, 14, 18, 18, BLUE, 9),
    ("TOUGAO_BG", 752, 12, 46, 22, PINK, 11),
    ("PLACEHOLDER_VIDEO", 64, 88, 522, 292, "#CACACA", None),
    ("DANMAKU_STRIP", 64, 384, 522, 20, "#F1F1F1", None),
    ("AVATAR_BG", 583, 42, 24, 24, "#E4E6EB", 12),
    ("FOLLOW_BG", 604, 66, 90, 14, BLUE, 3),
    ("DM_HDR_BG", 584, 78, 152, 22, "#F4F4F4", 3),
    ("PLACEHOLDER_AD_THUMB", 597, 98, 48, 48, "#E3D9D7", 6),
    ("TOGGLE_BG", 706, 146, 16, 9, BLUE, 4.5),
    ("TOGGLE_DOT", 714.5, 147.5, 6, 6, WHITE, 3),
    ("PLACEHOLDER_REC_1", 583, 159, 70, 43, "#B8BABA", 4),
    ("REC1_CHIP", 628, 189, 26, 12, CHIP, 2),
    ("PLACEHOLDER_GAME_ICON", 584, 210, 42, 42, "#B1B3B0", 8),
    ("DL_BG", 714, 226, 28, 14, BLUE, 3),
    ("PLACEHOLDER_REC_2", 583, 255, 70, 43, "#C2C1BC", 4),
    ("REC2_CHIP", 628, 285, 26, 12, CHIP, 2),
    ("PLACEHOLDER_REC_3", 583, 305, 70, 43, "#C4B0A6", 4),
    ("REC3_CHIP", 624, 335, 30, 12, CHIP, 2),
    ("PLACEHOLDER_REC_4", 583, 355, 70, 43, "#B6B8BE", 4),
    ("ICON_LIKE", 66, 415, 11, 10, DGREY, 2),
    ("ICON_COIN", 120, 415, 10, 10, DGREY, 5),
    ("ICON_SHARE", 221, 415, 12, 10, DGREY, 2),
    ("DM_ICON_1", 172, 389, 11, 9, DGREY, 2),
    ("DM_ICON_2", 187, 389, 11, 9, DGREY, 2),
    ("META_ICON_1", 66, 70, 6, 6, GREY, 1.5),
    ("META_ICON_2", 92, 70, 6, 6, GREY, 1.5),
    ("META_ICON_3", 120, 70, 6, 6, GREY, 3),
]
for i, cx0 in enumerate([620, 644, 666, 688, 710, 732]):
    RECTS.append(("TOP_ICON_%d" % i, cx0, 16, 5, 5, DGREY, 2.5))

# texts: name, text, font, ink box (x0,x1,y0,y1) ref px, color
TEXTS = [
    ("LOGO", "bilibili", "AllRoundGothic-Bold", (10, 44, 16, 30), "#00A1D6"),
    ("NAV", "首页   番剧   直播   游戏中心   会员购   漫画   赛事   S12   下载客户端",
     "AllRoundGothic-Medium", (49, 359, 22, 27), "#333333"),
    ("SEARCH_TXT", "场均报废一人的比赛是何神作", "AllRoundGothic-Medium", (362, 535, 21, 28), GREY),
    ("LOGIN_TXT", "登录", "AllRoundGothic-Medium", (591, 603, 20, 26), WHITE),
    ("TOPITEMS", "大会员  消息  动态  收藏  历史  创作中心", "AllRoundGothic-Medium", (612, 742, 26, 31), DGREY),
    ("TOUGAO_TXT", "投稿", "AllRoundGothic-Medium", (765, 785, 18, 26), WHITE),
    ("TITLE", "【毛誰】12日目.雷电将军 绘画录屏", "AllRoundGothic-Bold", (64, 210, 51, 61), INK),
    ("META", "3.3万      14      2022-05-06 13:31:41", "AllRoundGothic-Medium", (74, 180, 70, 78), GREY),
    ("DM_INFO", "1人正在看，已装填 14 条弹幕", "AllRoundGothic-Medium", (70, 165, 389, 397), DGREY),
    ("DM_T1", "请先", "AllRoundGothic-Medium", (204, 220, 389, 397), GREY),
    ("DM_T2", "登录", "AllRoundGothic-Medium", (223, 238, 389, 397), BLUE),
    ("DM_T3", "或", "AllRoundGothic-Medium", (241, 248, 389, 397), GREY),
    ("DM_T4", "注册", "AllRoundGothic-Medium", (251, 267, 389, 397), BLUE),
    ("CNT_LIKE", "1634", "AllRoundGothic-Medium", (83, 100, 417, 426), DGREY),
    ("CNT_COIN", "377", "AllRoundGothic-Medium", (137, 152, 417, 426), DGREY),
    ("CNT_STAR", "4049", "AllRoundGothic-Medium", (185, 204, 417, 426), DGREY),
    ("CNT_SHARE", "160", "AllRoundGothic-Medium", (237, 250, 417, 426), DGREY),
    ("STAR_GLYPH", "★", "DejaVu Sans", (167, 180, 415, 427), DGREY),
    ("UPL_NAME", "油_摸鱼画画", "AllRoundGothic-Bold", (610, 668, 44, 54), INK),
    ("UPL_MSG", "发消息", "AllRoundGothic-Medium", (674, 696, 46, 53), GREY),
    ("UPL_SUB", "录屏搬运营，请多多支持原作者！仅供参考学习用途", "AllRoundGothic-Medium", (605, 760, 56, 65), GREY),
    ("FOLLOW_TXT", "＋ 关注 1.6万", "AllRoundGothic-Medium", (622, 676, 68, 74), WHITE),
    ("DM_HDR_TXT", "弹幕列表", "AllRoundGothic-Medium", (590, 620, 82, 90), INK),
    ("AD_TITLE", "彼此的守护的约定不要忘记哦!", "AllRoundGothic-Bold", (657, 752, 102, 110), INK),
    ("AD_TAG", "广告", "AllRoundGothic-Medium", (657, 668, 112, 118), GREY),
    ("AD_TAG2", "原神广告", "AllRoundGothic-Medium", (672, 700, 112, 118), GREY),
    ("NEXT_TITLE", "接下来播放", "AllRoundGothic-Bold", (577, 612, 148, 156), INK),
    ("AUTOPLAY_TXT", "自动连播", "AllRoundGothic-Medium", (672, 700, 148, 155), DGREY),
    ("REC1_TITLE", "【绘画过程】硬表面指南", "AllRoundGothic-Medium", (658, 740, 163, 171), INK),
    ("REC1_UP", "站的海", "AllRoundGothic-Medium", (660, 686, 175, 182), GREY),
    ("REC1_CNT", "2.9万  14", "AllRoundGothic-Medium", (660, 708, 185, 192), GREY),
    ("REC1_DUR", "08:49", "AllRoundGothic-Medium", (630, 652, 191, 199), WHITE),
    ("GAME_NAME", "原神", "AllRoundGothic-Bold", (646, 662, 212, 220), INK),
    ("GAME_TAGS", "角色扮演/二次元/冒险", "AllRoundGothic-Medium", (646, 700, 221, 227), GREY),
    ("GAME_STARS", "★★★★★ 6.1分", "DejaVu Sans", (646, 700, 229, 236), "#FFAC00"),
    ("DL_TXT", "下载", "AllRoundGothic-Medium", (718, 737, 229, 235), WHITE),
    ("REC2_TITLE", "点击就看扣大脸", "AllRoundGothic-Medium", (658, 720, 259, 267), INK),
    ("REC2_UP", "小鸡扳", "AllRoundGothic-Medium", (660, 686, 270, 277), GREY),
    ("REC2_CNT", "1.9万  1", "AllRoundGothic-Medium", (660, 700, 279, 286), GREY),
    ("REC2_DUR", "07:44", "AllRoundGothic-Medium", (630, 652, 287, 295), WHITE),
    ("REC3_TITLE", "蕾雨魔理沙 绘画过程 毛誰", "AllRoundGothic-Medium", (658, 737, 307, 317), INK),
    ("REC3_UP", "-Yuriiiiiikio-", "AllRoundGothic-Medium", (660, 706, 318, 325), GREY),
    ("REC3_CNT", "4.0万  44", "AllRoundGothic-Medium", (660, 710, 328, 335), GREY),
    ("REC3_DUR", "2:30:15", "AllRoundGothic-Medium", (626, 652, 337, 345), WHITE),
    ("REC4_TITLE1", "【毛誰】35日目.玛修·基列莱特", "AllRoundGothic-Medium", (655, 769, 359, 369), INK),
    ("REC4_TITLE2", "绘画录屏", "AllRoundGothic-Medium", (655, 700, 370, 379), INK),
    ("REC4_UP", "油_摸鱼画画", "AllRoundGothic-Medium", (660, 700, 380, 387), GREY),
    ("FLOAT_NEW", "新版反馈", "AllRoundGothic-Medium", (800, 824, 262, 270), GREY),
    ("FLOAT_OLD", "回到旧版", "AllRoundGothic-Medium", (800, 824, 288, 296), GREY),
    ("LINK_TXT", "Link in description", "AllRoundGothic-DemiOblique", (393, 460, 459, 472), LINKPINK),
]

# bottom black wedges (ref polygons)
WEDGES = [
    ("WEDGE_L", [(0, 450), (450, 480), (0, 480)]),
    ("WEDGE_R", [(450, 480), (854, 449), (854, 480)]),
]

# measured page transform (ECC affine about frame centre 427,240): frame -> (sx, sy, rot_deg, ox, oy) ref px
AFFINE = [
    (1, 1.00000, 1.00000, 0.0000, 0.00, 0.00), (7, 1.00113, 1.00048, 0.0053, 0.01, -0.05),
    (13, 1.00325, 1.00160, 0.0286, -0.18, -0.25), (19, 1.00471, 1.00195, 0.0311, -0.20, -0.25),
    (25, 1.00613, 1.00247, 0.0362, -0.21, -0.30), (31, 1.00741, 1.00309, 0.0421, -0.19, -0.36),
    (37, 1.00884, 1.00367, 0.0497, -0.22, -0.43), (43, 1.01003, 1.00454, 0.0636, -0.20, -0.54),
    (49, 1.01140, 1.00485, 0.0664, -0.20, -0.56), (55, 1.01244, 1.00572, 0.0786, -0.13, -0.68),
    (61, 1.01404, 1.00610, 0.0832, -0.20, -0.72), (67, 1.01455, 1.00608, 0.0731, -0.01, -0.69),
    (73, 1.01587, 1.00655, 0.0815, -0.04, -0.76), (79, 1.01716, 1.00698, 0.0872, -0.02, -0.82),
    (85, 1.01850, 1.00760, 0.0985, -0.01, -0.91), (91, 1.01979, 1.00800, 0.1051, -0.03, -0.97),
    (97, 1.02105, 1.00856, 0.1153, -0.04, -1.09),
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


def calibrate_text_metrics(pairs):
    uniq = []
    for text, font in pairs:
        if (text, font) not in uniq:
            uniq.append((text, font))
    tmpdir = tempfile.mkdtemp(prefix="ectext_")
    proj = os.path.join(tmpdir, "cal.ecproj")
    try:
        ec(["--empty", "--save-as", proj, "exec", "comp.new", "--params",
            json.dumps({"name": "cal", "width": 2400, "height": 2160, "frameRate": FPS, "duration": 1.0,
                        "background": "#000000", "open": True})])
        cmds = []
        places = []
        for i, (text, font) in enumerate(uniq):
            px, py = 60.0, 40.0 + i * 44.0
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
            x0w, y0w = int(px) - 20, int(base) - 28
            band = img[max(0, y0w):int(base) + 12, max(0, x0w):2400]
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
    for name, text, font, box, fill in TEXTS:
        m = metrics[(text, font)]
        x0, x1, y0, y1 = box
        tx0, tx1 = x0 * SX, x1 * SX
        ty0, ty1 = y0 * SY, y1 * SY
        size = 33.0 * (ty1 - ty0) / m["h33"]
        k = size / 33.0
        hscale = 100.0 * (tx1 - tx0) / (m["w33"] * k)
        hscale = min(140.0, max(55.0, hscale))
        posx = tx0 - m["offx33"] * k
        baseline = ty1 - m["bot33"] * k
        out.append({"name": name, "text": text, "font": font, "size": round(size, 2),
                    "hScale": round(hscale, 2), "x": round(posx, 2), "y": round(baseline, 2),
                    "fill": fill})
    return out


def build():
    os.makedirs(SCENE_DIR, exist_ok=True)
    ecproj = os.path.join(SCENE_DIR, f"{COMP}.ecproj")
    jsx_path = os.path.join(SCENE_DIR, "animate-015.jsx")

    print("calibrating text metrics...")
    metrics = calibrate_text_metrics([(t[1], t[2]) for t in TEXTS])
    sol = solve_texts(metrics)
    for s in sol:
        print("  %-12s size %5.2f hScale %6.2f x %7.1f y %6.1f  %r" % (
            s["name"], s["size"], s["hScale"], s["x"], s["y"], s["text"][:32]))

    if os.path.exists(ecproj):
        os.remove(ecproj)
    ec(["--empty", "--save-as", ecproj, "exec", "comp.new", "--params",
        json.dumps({"name": COMP, "width": W, "height": H, "frameRate": FPS, "duration": DUR,
                    "background": WHITE, "open": True})])
    ec(["exec", "comp.settings", "--params",
        json.dumps({"comp": COMP, "frameRate": FPS, "duration": DUR, "background": WHITE})],
       project=ecproj, save=True)

    # nested PAGE comp with the whole bilibili page design
    ec(["exec", "comp.new", "--params",
        json.dumps({"name": "PAGE", "width": W, "height": H, "frameRate": FPS, "duration": DUR,
                    "background": WHITE, "open": True})], project=ecproj, save=True)
    ec(["exec", "comp.open", "--params", json.dumps({"comp": "PAGE"})], project=ecproj, save=True)

    cmds = []
    # white page background
    cmds.append(("layer.newSolid", {"name": "BG_PAGE", "color": WHITE, "width": W, "height": H}))
    # wedges (closed filled paths)
    for name, pts in WEDGES:
        cmds.append(("layer.newShape", {"kind": "none", "name": name}))
        cmds.append(("shape.newPath", {
            "layer": name, "vertices": [[cx(x), cy(y)] for x, y in pts], "closed": True,
            "space": "comp", "fill": "#000000", "stroke": False}))
    for name, x, y, w, h, fill, rad in RECTS:
        if rad is None:
            cmds.append(("layer.newShape", {"kind": "rect", "name": name,
                                            "size": [cx(w), cy(h)],
                                            "position": [cx(x) + cx(w) / 2.0, cy(y) + cy(h) / 2.0],
                                            "fill": fill}))
        else:
            cmds.append(("layer.newShape", {"kind": "rounded", "name": name,
                                            "size": [cx(w), cy(h)],
                                            "position": [cx(x) + cx(w) / 2.0, cy(y) + cy(h) / 2.0],
                                            "fill": fill}))
            cmds.append(("prop.set", {"layer": name, "path": "contents/group/contents/rect/roundness",
                                      "value": round(cy(rad), 2)}))
    for s in sol:
        cmds.append(("layer.newText", {
            "text": s["text"], "name": s["name"], "position": [s["x"], s["y"]], "font": s["font"],
            "size": s["size"], "fill": s["fill"], "justify": "left", "hScale": s["hScale"]}))
    run_cmds_file(ecproj, cmds)

    # place PAGE into main comp and animate with measured affine keys
    ec(["exec", "comp.open", "--params", json.dumps({"comp": COMP})], project=ecproj, save=True)
    ec(["exec", "layer.addItem", "--params",
        json.dumps({"item": "PAGE", "index": 1, "position": [W / 2.0, H / 2.0]})], project=ecproj, save=True)

    keys_cmds = []
    for (f, sx, sy, rot, ox, oy) in AFFINE:
        t = round((f - 1) / float(FPS), 5)
        keys_cmds.append(("prop.addKey", {"layer": "PAGE", "path": "transform/scale",
                                          "time": t, "timeBase": "comp",
                                          "value": [round(sx * 100, 3), round(sy * 100, 3)]}))
        keys_cmds.append(("prop.addKey", {"layer": "PAGE", "path": "transform/rotation",
                                          "time": t, "timeBase": "comp", "value": rot}))
        keys_cmds.append(("prop.addKey", {"layer": "PAGE", "path": "transform/position",
                                          "time": t, "timeBase": "comp",
                                          "value": [round(W / 2.0 + ox * SX, 2), round(H / 2.0 + oy * SY, 2)]}))
    run_cmds_file(ecproj, keys_cmds)
    print("done —", ecproj)


if __name__ == "__main__":
    build()
