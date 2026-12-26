#!/usr/bin/env python3
"""Build scene-007-008-009 EffectCraft project (Mogoon Artist Study) — 5 full-screen illustration cards + 2 subtitles, 86 f.

Scene-007 (20 f) + Scene-008 (20 f) + Scene-009 (46 f) are ONE continuous animation in the reference.
Reference frames 1..86 = Scene-007 f1-20, Scene-008 f1-20, Scene-009 f1-46 (24 fps).
  Card A  f1-10  (s007 f1-10)   soft-blur-in (Gaussian sigma 3.25 -> 1.40 -> 0 ref px), then static
  Card B  f11-20 (s007 f11-20)  blur-in 2.75 -> 1.00 -> 0, static
  Card C  f21-30 (s008 f1-10)   blur-in 3.25 -> 1.40 -> 0, static
  Card D  f31-40 (s008 f11-20)  blur-in 2.75 -> 1.20 -> 0, static
  Card E  f41-86 (s009 f1-46)   blur-in 2.75 -> 1.20 -> 0, then slow LINEAR Ken-Burns zoom-in
                                scale(k) = 1 + 0.000402*(k-3), k = 0-based frame within scene-009,
                                zoom centre (427, 558) ref px = (960.0, 1255.5) comp px; captions do NOT zoom.
Each card = white page (#FFFFFF) with a full-bleed illustration rect inset 4 ref px (x 4..850, y 4..476):
  comp rect x 8.99, y 9.00, w 1902.01, h 1062.00 -> swappable PLACEHOLDER_CARD_A..E filled with the
  reference card's average colour (no baked artwork).
Subtitles (hard cuts, layer in/out points, static, on top of the cards):
  SUB_1 "So in order to figure that out,"            f38-72   yellow fill #FCFC94, black outline, AllRoundGothic-Demi 35 px hScale 100%
  SUB_2 "I've watched over 15 hrs of Mogoon's online course on Coloso"  f73-86  size 40.7 px hScale 90.4%
"""
import json, os, subprocess, tempfile

SKILL_ROOT = "/home/lucius-coder/.agents/skills/tppo-filmcraft-editor"
VIDEO_NAME = "Copying other’s art to learn their secrets ｜ Mogoon (モ誰) Artist Study [FgqpVKzuiXM]"
OUT_ROOT = os.path.join(SKILL_ROOT, "assets", "animations", VIDEO_NAME)
SCENE_DIR = os.path.join(OUT_ROOT, "scene-007-008-009")

W, H, FPS = 1920, 1080, 24
FRAMES = 86
DUR = FRAMES / 24.0
SX = 1920.0 / 854.0
SY = 1080.0 / 480.0
COMP = "scene-007-008-009"
WHITE = "#FFFFFF"
YELLOW = "#FCFC94"
BLACK = "#000000"

# card id, 1-based in, 1-based out (exclusive), placeholder avg fill, blur sigmas for local frames 0,1,2 (ref px)
CARDS = [
    ("A", 1, 11, "#D6BDC4", [3.25, 1.40, 0.0]),
    ("B", 11, 21, "#8E787E", [2.75, 1.00, 0.0]),
    ("C", 21, 31, "#A2AEB0", [3.25, 1.40, 0.0]),
    ("D", 31, 41, "#B68D8E", [2.75, 1.20, 0.0]),
    ("E", 41, 87, "#B19BB1", [2.75, 1.20, 0.0]),
]
# E zoom (scene-009 local 0-based k -> scale), linear
ZOOM_SLOPE = 0.000402
ZOOM_K0 = 3.0
ZOOM_CENTER = [960.0, 1255.5]

# subtitle: layer name, text, in F, out F (exclusive), size, hScale %, x, y (left-baseline anchor, comp px computed from cal)
SUBS = [
    ("SUB_1", "So in order to figure that out,", 38, 73, 35.0, 100.0, 702.0, 1007.0),
    ("SUB_2", "I've watched over 15 hrs of Mogoon's online course on Coloso", 73, 87, 40.7, 90.0, 407.3, 1006.9),
]
SUB_FONT = "AllRoundGothic-Demi"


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
        ec(["run", "--commands", cf], project=proj, save=True, timeout=1200)
    finally:
        os.remove(cf)


def build_psd(psd_path):
    # frame-1 design: white page + swappable illustration placeholder of Card A
    cmds = [("shape.create", {"kind": "rect", "rect": [cx(4.0), cy(4.0), cx(846.0), cy(472.0)],
                              "fill": CARDS[0][3], "name": "PLACEHOLDER_CARD_A"})]
    argv = ["photocraft-cli", "run", "--new",
            json.dumps({"width": W, "height": H, "background": WHITE, "name": COMP})]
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
var main = findComp("scene-007-008-009");
if (!main) { writeLn("ERR no main comp"); } else {
  var FPS = 24;
  function T(f) { return (f - 1) / FPS; }
  var CARDS = __CARDS__;   // [name, inF, outF, [s0,s1,s2]]
  for (var c = 0; c < CARDS.length; c++) {
    var cd = CARDS[c];
    var l = main.layer("CARD_" + cd[0]);
    if (!l) { writeLn("ERR missing CARD_" + cd[0]); continue; }
    l.inPoint = T(cd[1]);
    l.outPoint = T(cd[2]);
    var fx = l.property("ADBE Effect Parade");
    var blur = fx.addProperty("ec.blur.gaussian");
    if (!blur) { writeLn("ERR no gaussian on " + cd[0]); continue; }
    var bp = blur.property(1);
    for (var k = 0; k < 3; k++) {
      // local 0-based frame k -> comp time T(cd[1] + k); 24 fps
      bp.setValueAtTime((cd[1] - 1 + k) / FPS, cd[3][k]);
    }
    // hold the sharp value to the end of the layer
    bp.setValueAtTime((cd[2] - 1) / FPS, 0.0);
  }
  // Card E slow linear Ken-Burns zoom-in (captions are separate layers, not zoomed)
  var e = main.layer("CARD_E");
  if (e) {
    var tr = e.property("ADBE Transform Group");
    var anc = tr.property("ADBE Anchor Point");
    var pos = tr.property("ADBE Position");
    anc.setValue(__ZC__);
    pos.setValue(__ZC__);
    var sc = tr.property("ADBE Scale");
    var S0 = 1 + __SLOPE__ * (0 - __K0__);
    var S45 = 1 + __SLOPE__ * (45 - __K0__);
    var S46 = 1 + __SLOPE__ * (46 - __K0__);
    sc.setValueAtTime((41 - 1) / FPS, [S0 * 100, S0 * 100, 100]);
    sc.setValueAtTime((86 - 1) / FPS, [S45 * 100, S45 * 100, 100]);
    sc.setValueAtTime((87 - 1) / FPS, [S46 * 100, S46 * 100, 100]);
  } else { writeLn("ERR missing E"); }
  // subtitles: hard-cut visibility only
  var SUBS = __SUBS__;   // [name, inF, outF]
  for (var s = 0; s < SUBS.length; s++) {
    var sl = main.layer(SUBS[s][0]);
    if (!sl) { writeLn("ERR missing " + SUBS[s][0]); continue; }
    sl.inPoint = T(SUBS[s][1]);
    sl.outPoint = T(SUBS[s][2]);
  }
  writeLn("OK scene-007-008-009 animation");
}
"""


def build():
    os.makedirs(SCENE_DIR, exist_ok=True)
    psd_path = os.path.join(SCENE_DIR, f"{COMP}.psd")
    ecproj = os.path.join(SCENE_DIR, f"{COMP}.ecproj")
    jsx_path = os.path.join(SCENE_DIR, "animate-007-008-009.jsx")

    print("building PSD design asset...")
    build_psd(psd_path)

    if os.path.exists(ecproj):
        os.remove(ecproj)
    ec(["--empty", "--save-as", ecproj, "exec", "comp.new", "--params",
        json.dumps({"name": COMP, "width": W, "height": H, "frameRate": FPS, "duration": DUR,
                    "background": WHITE, "open": True})])
    ec(["exec", "comp.settings", "--params",
        json.dumps({"comp": COMP, "frameRate": FPS, "duration": DUR, "background": WHITE})],
       project=ecproj, save=True)

    # nested card comps: white page + swappable full-bleed placeholder
    for (tag, fin, fout, fill, sig) in CARDS:
        cname = f"CARD_{tag}"
        ec(["exec", "comp.new", "--params",
            json.dumps({"name": cname, "width": W, "height": H, "frameRate": FPS, "duration": DUR,
                        "background": WHITE, "open": True})], project=ecproj, save=True)
        ec(["exec", "comp.open", "--params", json.dumps({"comp": cname})], project=ecproj, save=True)
        run_cmds_file(ecproj, [
            ("layer.newSolid", {"name": f"BG_PAGE_{tag}", "color": WHITE, "width": W, "height": H}),
            ("layer.newShape", {"kind": "rect", "name": f"PLACEHOLDER_CARD_{tag}",
                                "size": [cx(846.0), cy(472.0)],
                                "position": [cx(4.0) + cx(846.0) / 2.0, cy(4.0) + cy(472.0) / 2.0],
                                "fill": fill}),
        ])
        ec(["exec", "comp.open", "--params", json.dumps({"comp": COMP})], project=ecproj, save=True)
        ec(["exec", "layer.addItem", "--params",
            json.dumps({"item": cname, "index": 1, "position": [W / 2.0, H / 2.0]})],
           project=ecproj, save=True)

    # subtitles on top (native editable text layers)
    cmds = []
    for (name, text, fin, fout, size, hs, px, py) in SUBS:
        cmds.append(("layer.newText", {
            "text": text, "name": name, "position": [px, py], "font": SUB_FONT, "size": size,
            "fill": YELLOW, "stroke": BLACK, "applyFill": True, "applyStroke": True,
            "strokeWidth": 2.8, "strokeOverFill": False, "lineJoin": "round",
            "justify": "left", "hScale": hs,
        }))
    run_cmds_file(ecproj, cmds)

    jsx = (ANIM_JSX
           .replace("__CARDS__", json.dumps([[c[0], c[1], c[2], c[4]] for c in CARDS]))
           .replace("__ZC__", json.dumps(ZOOM_CENTER))
           .replace("__SLOPE__", repr(ZOOM_SLOPE))
           .replace("__K0__", repr(ZOOM_K0))
           .replace("__SUBS__", json.dumps([[s[0], s[2], s[3]] for s in SUBS])))
    with open(jsx_path, "w") as f:
        f.write(jsx)
    print("applying animation jsx...")
    out = ec(["script", jsx_path], project=ecproj, save=True, timeout=900)
    print(out[-600:])
    print("done")


if __name__ == "__main__":
    build()
