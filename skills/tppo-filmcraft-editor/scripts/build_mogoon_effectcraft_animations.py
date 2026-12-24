#!/usr/bin/env python3
"""
build_mogoon_effectcraft_animations.py

Builds ALL 12 frame-by-frame animations & transitions extracted from:
  Copying other’s art to learn their secrets ｜ Mogoon (モ誰) Artist Study [FgqpVKzuiXM].webm
  (854x480 @ 24fps, 168 pre-split scenes, analyzed via kelano86/reverse-video principles)

PIPELINE PER ANIMATION:
  1. Generate a multi-layer editable 1920x1080 .psd via photocraft-cli:
       - STRICT PURE BLACK & WHITE (#000000, #FFFFFF, neutral grays #1A1A1A/#2E2E2E/#7A7A7A/#BDBDBD)
       - ZERO embedded real images/photos — ALL asset slots are clean swappable placeholder shapes
         named PLACEHOLDER_01, PLACEHOLDER_02, ...
       - Typography: AllRoundGothic exclusively
  2. Import the .psd into EffectCraft via effectcraft-cli (`importAs: compositionLayerSizes`)
  3. Run an ExtendScript (.jsx) animation script in EffectCraft to add exact 24fps frame-by-frame
     keyframes & easing on every layer, and save as `animation_XX.ecproj`
  4. Render a midpoint QA preview frame via `effectcraft-cli render-frame`
  5. Write `meta.json` describing source scenes, fps, duration, easing, and placeholder slots.
"""
import json
import os
import subprocess
import sys

VIDEO_FOLDER_NAME = "Copying other’s art to learn their secrets ｜ Mogoon (モ誰) Artist Study [FgqpVKzuiXM]"
OUT_ROOT = os.path.join(
    "/home/lucius-coder/.agents/skills/tppo-filmcraft-editor/assets/animations",
    VIDEO_FOLDER_NAME,
)

W, H, FPS = 1920, 1080, 24

C_BLACK = "#000000"
C_WHITE = "#FFFFFF"
C_MATTE = "#141414"
C_PH    = "#2A2A2A"
C_PH_L  = "#3D3D3D"
C_GRAY  = "#7A7A7A"
C_LIGHT = "#DCDCDC"

F_BOLD = "AllRoundGothic-Bold"
F_DEMI = "AllRoundGothic-Demi"
F_MED  = "AllRoundGothic-Medium"
F_BOOK = "AllRoundGothic-Book"


class PsdSpec:
    def __init__(self, name, bg=C_BLACK):
        self.new_doc = {"width": W, "height": H, "background": bg, "name": name}
        self.cmds = []
        self.placeholders = []

    def cmd(self, cid, params):
        self.cmds.append((cid, params))

    def rect(self, x, y, w, h, fill=None, stroke=None, sw=0, radii=0, name="Rect"):
        p = {
            "kind": "roundedRect" if radii > 0 else "rect",
            "rect": [x, y, w, h],
            "fill": fill,
            "stroke": {"width": sw, "color": stroke, "align": "inside"} if (stroke and sw > 0) else None,
            "name": name,
        }
        if radii > 0:
            p["radii"] = radii
        self.cmd("shape.create", p)

    def ellipse(self, cx, cy, rx, ry, fill=None, stroke=None, sw=0, name="Ellipse"):
        self.cmd("shape.create", {
            "kind": "ellipse",
            "rect": [cx - rx, cy - ry, 2 * rx, 2 * ry],
            "fill": fill,
            "stroke": {"width": sw, "color": stroke, "align": "inside"} if (stroke and sw > 0) else None,
            "name": name,
        })

    def line(self, x1, y1, x2, y2, color=C_WHITE, weight=3, name="Line"):
        self.cmd("shape.create", {
            "kind": "line", "from": [x1, y1], "to": [x2, y2],
            "weight": weight, "fill": color,
            "stroke": {"width": weight, "color": color},
            "name": name,
        })

    def text(self, x, y, txt, size=72, color=C_WHITE, font=F_BOLD, align="center", name="Text"):
        self.cmd("type.create", {
            "text": txt, "x": x, "y": y, "font": font, "size": size,
            "color": color, "align": align, "name": name,
        })

    def placeholder(self, x, y, w, h, idx=1, radii=10, fill=C_PH, stroke=C_WHITE, sw=4, label=None):
        pname = f"PLACEHOLDER_{idx:02d}"
        self.rect(x, y, w, h, fill=fill, stroke=stroke, sw=sw, radii=radii, name=pname)
        self.placeholders.append({"name": pname, "x": x, "y": y, "w": w, "h": h, "aspect": round(w / h, 3)})
        # Minimal monochrome crosshair inside placeholder label (separate layer so easy to hide/delete)
        self.line(x + 24, y + 24, x + w - 24, y + h - 24, color=C_PH_L, weight=2, name=f"{pname}_GuideA")
        self.line(x + w - 24, y + 24, x + 24, y + h - 24, color=C_PH_L, weight=2, name=f"{pname}_GuideB")
        tag = label or f"SWAP {pname} ({w}x{h})"
        self.text(x + w / 2, y + h / 2 + 8, tag, size=max(16, min(28, int(min(w, h) * 0.08))),
                  color=C_LIGHT, font=F_MED, align="center", name=f"{pname}_Label")

    def build_psd(self, out_psd):
        os.makedirs(os.path.dirname(out_psd), exist_ok=True)
        argv = ["photocraft-cli", "run", "--new", json.dumps(self.new_doc)]
        for cid, params in self.cmds:
            argv.extend(["--cmd", cid, "--params", json.dumps(params)])
        argv.extend(["--out", out_psd])
        r = subprocess.run(argv, capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError(f"photocraft-cli failed for {out_psd}:\n{r.stderr or r.stdout}")


def anim_01_kinetic_word_pop():
    s = PsdSpec("animation_01_kinetic_word_pop", bg=C_BLACK)
    s.text(960, 360, "WHAT KIND OF", size=112, color=C_WHITE, font=F_BOLD, name="WORD_LINE_1")
    s.text(960, 520, "SUPER OPTIMIZED", size=124, color=C_WHITE, font=F_BOLD, name="WORD_LINE_2")
    s.text(960, 680, "WORKFLOW", size=144, color=C_WHITE, font=F_BOLD, name="WORD_LINE_3")
    s.text(960, 825, "DID HE HAVE?", size=104, color=C_LIGHT, font=F_DEMI, name="WORD_LINE_4")
    jsx = """
function easeOut(p, t, v1, v2) {
  p.setValueAtTime(t[0], v1);
  p.setValueAtTime(t[1], v2);
}
var comp = app.project.activeItem || app.project.item(1);
comp.duration = 2.5;
comp.frameRate = 24;
var names = ["WORD_LINE_1", "WORD_LINE_2", "WORD_LINE_3", "WORD_LINE_4"];
for (var i = 0; i < names.length; i++) {
  var l = comp.layer(names[i]);
  if (!l) continue;
  var t0 = i * (6/24);
  var t1 = t0 + (5/24);
  var t2 = t0 + (8/24);
  var op = l.property("Opacity");
  op.setValueAtTime(t0, 0);
  op.setValueAtTime(t0 + (2/24), 100);
  var sc = l.property("Scale");
  var s0 = sc.valueAtTime(0, false);
  sc.setValueAtTime(t0, [s0[0]*1.22, s0[1]*1.22]);
  sc.setValueAtTime(t1, [s0[0]*0.97, s0[1]*0.97]);
  sc.setValueAtTime(t2, [s0[0], s0[1]]);
}
writeLn("OK animation_01");
"""
    return {
        "slug": "kinetic-word-pop",
        "scenes": ["S001", "S005", "S006", "S050", "S123"],
        "duration_s": 2.5,
        "preview_frame": 28,
        "easing": "Pop overshoot (122% -> 97% -> 100% in 8f @ 24fps, 6f stagger per line)",
        "psd": s,
        "jsx": jsx,
    }


def anim_02_collage_pill_reveal():
    s = PsdSpec("animation_02_collage_pill_reveal", bg=C_BLACK)
    gw, gh, gap = 420, 440, 28
    ox = (W - (4 * gw + 3 * gap)) // 2
    oy = (H - (2 * gh + gap)) // 2
    idx = 1
    for r in range(2):
        for c in range(4):
            s.placeholder(ox + c * (gw + gap), oy + r * (gh + gap), gw, gh, idx=idx, radii=14)
            idx += 1
    s.rect(560, 452, 800, 176, fill=C_WHITE, stroke=C_BLACK, sw=8, radii=88, name="PILL_BG")
    s.text(960, 566, "ARTIST STUDY", size=78, color=C_BLACK, font=F_BOLD, name="PILL_TEXT")
    jsx = """
var comp = app.project.activeItem || app.project.item(1);
comp.duration = 3.0;
comp.frameRate = 24;
for (var i = 1; i <= 8; i++) {
  var nm = "PLACEHOLDER_0" + i;
  var l = comp.layer(nm);
  if (!l) continue;
  var t0 = (i - 1) * (2/24);
  var t1 = t0 + (10/24);
  var p = l.property("Position");
  var pv = p.valueAtTime(0, false);
  var dy = (i <= 4) ? -80 : 80;
  p.setValueAtTime(t0, [pv[0], pv[1] + dy]);
  p.setValueAtTime(t1, pv);
  var op = l.property("Opacity");
  op.setValueAtTime(t0, 0);
  op.setValueAtTime(t0 + (5/24), 100);
}
var pillNames = ["PILL_BG", "PILL_TEXT"];
for (var j = 0; j < pillNames.length; j++) {
  var pl = comp.layer(pillNames[j]);
  if (!pl) continue;
  var ps = pl.property("Scale");
  var sv = ps.valueAtTime(0, false);
  ps.setValueAtTime(14/24, [0, 0]);
  ps.setValueAtTime(22/24, [sv[0]*1.06, sv[1]*1.06]);
  ps.setValueAtTime(26/24, sv);
}
writeLn("OK animation_02");
"""
    return {
        "slug": "collage-pill-reveal",
        "scenes": ["S002", "S003", "S004", "S163"],
        "duration_s": 3.0,
        "preview_frame": 36,
        "easing": "Staggered vertical slide-in (2f offset, 10f glide) + center pill pop (14f..26f)",
        "psd": s,
        "jsx": jsx,
    }


def anim_03_workflow_loop_diagram():
    s = PsdSpec("animation_03_workflow_loop_diagram", bg=C_BLACK)
    s.ellipse(960, 540, 620, 320, fill=None, stroke=C_WHITE, sw=5, name="LOOP_RING")
    nodes = [
        (960, 220, "1. Line Art"),
        (1460, 340, "2. Base Color"),
        (1580, 560, "3. Background"),
        (1340, 810, "4. Texture"),
        (820, 860, "5. Light & Shadow"),
        (360, 680, "6. Refining"),
        (430, 350, "7. Finishing"),
    ]
    for i, (x, y, txt) in enumerate(nodes, 1):
        s.rect(x - 175, y - 42, 350, 84, fill=C_BLACK, stroke=C_WHITE, sw=4, radii=42, name=f"NODE_BG_{i}")
        s.text(x, y + 12, txt, size=34, color=C_WHITE, font=F_BOLD, name=f"NODE_TX_{i}")
    jsx = """
var comp = app.project.activeItem || app.project.item(1);
comp.duration = 3.5;
comp.frameRate = 24;
var ring = comp.layer("LOOP_RING");
if (ring) {
  var ro = ring.property("Opacity");
  ro.setValueAtTime(0, 0);
  ro.setValueAtTime(10/24, 100);
}
for (var i = 1; i <= 7; i++) {
  var t0 = 4/24 + (i - 1) * (5/24);
  var t1 = t0 + (6/24);
  var t2 = t0 + (9/24);
  var grp = ["NODE_BG_" + i, "NODE_TX_" + i];
  for (var k = 0; k < grp.length; k++) {
    var l = comp.layer(grp[k]);
    if (!l) continue;
    var op = l.property("Opacity");
    op.setValueAtTime(t0, 0);
    op.setValueAtTime(t0 + (2/24), 100);
    var sc = l.property("Scale");
    var sv = sc.valueAtTime(0, false);
    sc.setValueAtTime(t0, [sv[0]*0.6, sv[1]*0.6]);
    sc.setValueAtTime(t1, [sv[0]*1.07, sv[1]*1.07]);
    sc.setValueAtTime(t2, sv);
  }
}
writeLn("OK animation_03");
"""
    return {
        "slug": "workflow-loop-diagram",
        "scenes": ["S011"],
        "duration_s": 3.5,
        "preview_frame": 60,
        "easing": "Loop fade-in (10f) + 7 staggered node pops (5f interval, 60%->107%->100%)",
        "psd": s,
        "jsx": jsx,
    }


def anim_04_chapter_card_slide():
    s = PsdSpec("animation_04_chapter_card_slide", bg=C_BLACK)
    s.rect(0, 0, W, H, fill=C_WHITE, name="CARD_PANEL")
    s.text(960, 480, "01", size=92, color=C_GRAY, font=F_DEMI, name="CHAPTER_NUM")
    s.text(960, 625, "1. Line Art", size=178, color=C_BLACK, font=F_BOLD, name="CHAPTER_TITLE")
    jsx = """
var comp = app.project.activeItem || app.project.item(1);
comp.duration = 2.0;
comp.frameRate = 24;
var panel = comp.layer("CARD_PANEL");
if (panel) {
  var p = panel.property("Position");
  var pv = p.valueAtTime(0, false);
  p.setValueAtTime(0, [pv[0] + 1920, pv[1]]);
  p.setValueAtTime(10/24, pv);
  p.setValueAtTime(38/24, pv);
  p.setValueAtTime(48/24, [pv[0] - 1920, pv[1]]);
}
var items = ["CHAPTER_NUM", "CHAPTER_TITLE"];
for (var i = 0; i < items.length; i++) {
  var l = comp.layer(items[i]);
  if (!l) continue;
  var lp = l.property("Position");
  var lpv = lp.valueAtTime(0, false);
  lp.setValueAtTime(2/24, [lpv[0] + 1200, lpv[1]]);
  lp.setValueAtTime(12/24, lpv);
  lp.setValueAtTime(36/24, lpv);
  lp.setValueAtTime(46/24, [lpv[0] - 1200, lpv[1]]);
}
writeLn("OK animation_04");
"""
    return {
        "slug": "chapter-card-slide",
        "scenes": ["S014", "S021", "S044", "S048", "S063", "S108", "S127"],
        "duration_s": 2.0,
        "preview_frame": 24,
        "easing": "Full-screen horizontal slide transition (10f in, 28f hold, 10f out, zero blur)",
        "psd": s,
        "jsx": jsx,
    }


def anim_05_callout_arrow_lock():
    s = PsdSpec("animation_05_callout_arrow_lock", bg=C_BLACK)
    s.placeholder(120, 120, 1260, 840, idx=1, radii=12, label="SWAP UI / CANVAS PLACEHOLDER")
    s.line(1560, 540, 1280, 390, color=C_WHITE, weight=8, name="ARROW_SHAFT")
    s.rect(1490, 515, 290, 96, fill=C_WHITE, stroke=C_BLACK, sw=4, radii=48, name="CALLOUT_PILL")
    s.text(1635, 579, "LOCK LAYER", size=34, color=C_BLACK, font=F_BOLD, name="CALLOUT_TEXT")
    jsx = """
var comp = app.project.activeItem || app.project.item(1);
comp.duration = 2.5;
comp.frameRate = 24;
var arr = comp.layer("ARROW_SHAFT");
if (arr) {
  var ao = arr.property("Opacity");
  ao.setValueAtTime(6/24, 0);
  ao.setValueAtTime(12/24, 100);
}
var cp = ["CALLOUT_PILL", "CALLOUT_TEXT"];
for (var i = 0; i < cp.length; i++) {
  var l = comp.layer(cp[i]);
  if (!l) continue;
  var p = l.property("Position");
  var pv = p.valueAtTime(0, false);
  p.setValueAtTime(8/24, [pv[0] + 180, pv[1]]);
  p.setValueAtTime(16/24, pv);
  var o = l.property("Opacity");
  o.setValueAtTime(8/24, 0);
  o.setValueAtTime(12/24, 100);
}
writeLn("OK animation_05");
"""
    return {
        "slug": "callout-arrow-lock",
        "scenes": ["S033", "S101"],
        "duration_s": 2.5,
        "preview_frame": 30,
        "easing": "Arrow reveal (6f..12f) + callout pill slide-left (8f..16f)",
        "psd": s,
        "jsx": jsx,
    }


def anim_06_without_with_compare():
    s = PsdSpec("animation_06_without_with_compare", bg=C_BLACK)
    s.text(510, 175, "WITHOUT", size=72, color=C_LIGHT, font=F_BOLD, name="LABEL_LEFT")
    s.text(1410, 175, "WITH", size=72, color=C_WHITE, font=F_BOLD, name="LABEL_RIGHT")
    s.placeholder(120, 220, 780, 720, idx=1, radii=16, label="SWAP BEFORE")
    s.placeholder(1020, 220, 780, 720, idx=2, radii=16, label="SWAP AFTER")
    jsx = """
var comp = app.project.activeItem || app.project.item(1);
comp.duration = 2.8;
comp.frameRate = 24;
var lefts = ["PLACEHOLDER_01", "LABEL_LEFT"];
var rights = ["PLACEHOLDER_02", "LABEL_RIGHT"];
for (var i = 0; i < lefts.length; i++) {
  var l = comp.layer(lefts[i]);
  if (!l) continue;
  var p = l.property("Position");
  var pv = p.valueAtTime(0, false);
  p.setValueAtTime(0, [pv[0] - 260, pv[1]]);
  p.setValueAtTime(12/24, pv);
  l.property("Opacity").setValueAtTime(0, 0);
  l.property("Opacity").setValueAtTime(6/24, 100);
}
for (var j = 0; j < rights.length; j++) {
  var r = comp.layer(rights[j]);
  if (!r) continue;
  var rp = r.property("Position");
  var rpv = rp.valueAtTime(0, false);
  rp.setValueAtTime(6/24, [rpv[0] + 260, rpv[1]]);
  rp.setValueAtTime(18/24, rpv);
  r.property("Opacity").setValueAtTime(6/24, 0);
  r.property("Opacity").setValueAtTime(12/24, 100);
}
writeLn("OK animation_06");
"""
    return {
        "slug": "without-with-compare",
        "scenes": ["S034", "S035"],
        "duration_s": 2.8,
        "preview_frame": 34,
        "easing": "Opposing horizontal slides (left 0..12f, right 6..18f)",
        "psd": s,
        "jsx": jsx,
    }


def anim_07_pip_light_ref_card():
    s = PsdSpec("animation_07_pip_light_ref_card", bg=C_BLACK)
    s.placeholder(80, 90, 1180, 900, idx=1, radii=14, label="SWAP MAIN CANVAS")
    s.placeholder(1310, 90, 530, 390, idx=2, radii=12, label="SWAP REF 1")
    s.placeholder(1310, 510, 530, 390, idx=3, radii=12, label="SWAP REF 2")
    s.rect(1310, 922, 530, 68, fill=C_WHITE, radii=34, name="CAPTION_PILL")
    s.text(1575, 968, "3D Light Reference", size=28, color=C_BLACK, font=F_BOLD, name="CAPTION_TEXT")
    jsx = """
var comp = app.project.activeItem || app.project.item(1);
comp.duration = 3.0;
comp.frameRate = 24;
var seq = [["PLACEHOLDER_01", 0, -140, 0], ["PLACEHOLDER_02", 8, 220, 0], ["PLACEHOLDER_03", 14, 220, 0], ["CAPTION_PILL", 20, 0, 80], ["CAPTION_TEXT", 20, 0, 80]];
for (var i = 0; i < seq.length; i++) {
  var l = comp.layer(seq[i][0]);
  if (!l) continue;
  var t0 = seq[i][1] / 24;
  var p = l.property("Position");
  var pv = p.valueAtTime(0, false);
  p.setValueAtTime(t0, [pv[0] + seq[i][2], pv[1] + seq[i][3]]);
  p.setValueAtTime(t0 + 10/24, pv);
  var o = l.property("Opacity");
  o.setValueAtTime(t0, 0);
  o.setValueAtTime(t0 + 4/24, 100);
}
writeLn("OK animation_07");
"""
    return {
        "slug": "pip-light-ref-card",
        "scenes": ["S090", "S091", "S092", "S124", "S125", "S126"],
        "duration_s": 3.0,
        "preview_frame": 42,
        "easing": "Staggered main + 2 stacked ref cards sliding from right + bottom pill rise",
        "psd": s,
        "jsx": jsx,
    }


def anim_08_copy_original_split():
    s = PsdSpec("animation_08_copy_original_split", bg=C_BLACK)
    s.placeholder(240, 80, 680, 920, idx=1, radii=10, label="SWAP COPY")
    s.placeholder(1000, 80, 680, 920, idx=2, radii=10, label="SWAP ORIGINAL")
    s.text(120, 560, "COPY", size=112, color=C_WHITE, font=F_BOLD, name="SIDE_COPY")
    s.text(1800, 560, "ORIG", size=112, color=C_WHITE, font=F_BOLD, name="SIDE_ORIG")
    jsx = """
var comp = app.project.activeItem || app.project.item(1);
comp.duration = 2.8;
comp.frameRate = 24;
var sl = comp.layer("SIDE_COPY");
if (sl) { sl.property("Rotation").setValue(-90); }
var sr = comp.layer("SIDE_ORIG");
if (sr) { sr.property("Rotation").setValue(90); }
var p1 = comp.layer("PLACEHOLDER_01");
if (p1) {
  var a = p1.property("Position"); var av = a.valueAtTime(0, false);
  a.setValueAtTime(0, [av[0], av[1] - 420]); a.setValueAtTime(14/24, av);
}
var p2 = comp.layer("PLACEHOLDER_02");
if (p2) {
  var b = p2.property("Position"); var bv = b.valueAtTime(0, false);
  b.setValueAtTime(4/24, [bv[0], bv[1] + 420]); b.setValueAtTime(18/24, bv);
}
writeLn("OK animation_08");
"""
    return {
        "slug": "copy-original-split",
        "scenes": ["S107", "S160"],
        "duration_s": 2.8,
        "preview_frame": 34,
        "easing": "Opposite vertical slide-ins (COPY down 0..14f, ORIGINAL up 4..18f) + ±90° side labels",
        "psd": s,
        "jsx": jsx,
    }


def anim_09_checklist_sidebar_reveal():
    s = PsdSpec("animation_09_checklist_sidebar_reveal", bg=C_BLACK)
    s.rect(90, 95, 310, 62, fill=C_WHITE, radii=31, name="KICKER_PILL")
    s.text(245, 138, "6. Refining", size=32, color=C_BLACK, font=F_BOLD, name="KICKER_TEXT")
    s.text(90, 275, "Check:", size=96, color=C_WHITE, font=F_BOLD, align="left", name="HEADING")
    items = ["• Shadows", "• Materials", "• Ambient Occlusion", "• Edge Contrast"]
    for i, it in enumerate(items, 1):
        s.text(130, 345 + i * 110, it, size=64, color=C_LIGHT, font=F_DEMI, align="left", name=f"ITEM_{i}")
    jsx = """
var comp = app.project.activeItem || app.project.item(1);
comp.duration = 3.0;
comp.frameRate = 24;
var head = ["KICKER_PILL", "KICKER_TEXT", "HEADING"];
for (var h = 0; h < head.length; h++) {
  var hl = comp.layer(head[h]);
  if (!hl) continue;
  hl.property("Opacity").setValueAtTime(0, 0);
  hl.property("Opacity").setValueAtTime(6/24, 100);
}
for (var i = 1; i <= 4; i++) {
  var l = comp.layer("ITEM_" + i);
  if (!l) continue;
  var t0 = 6/24 + (i - 1) * (8/24);
  var p = l.property("Position"); var pv = p.valueAtTime(0, false);
  p.setValueAtTime(t0, [pv[0] - 80, pv[1]]);
  p.setValueAtTime(t0 + 8/24, pv);
  var o = l.property("Opacity");
  o.setValueAtTime(t0, 0);
  o.setValueAtTime(t0 + 4/24, 100);
}
writeLn("OK animation_09");
"""
    return {
        "slug": "checklist-sidebar-reveal",
        "scenes": ["S115"],
        "duration_s": 3.0,
        "preview_frame": 48,
        "easing": "Staggered left-to-right bullet slide-ins (8f interval, 80px glide)",
        "psd": s,
        "jsx": jsx,
    }


def anim_10_blend_mode_rail_showcase():
    s = PsdSpec("animation_10_blend_mode_rail_showcase", bg=C_BLACK)
    s.placeholder(360, 70, 1200, 940, idx=1, radii=14, label="SWAP ARTWORK PLACEHOLDER")
    left_modes = ["Overlay", "Screen", "Color Dodge"]
    right_modes = ["Soft Light", "Hard Light", "Pin Light"]
    for i, m in enumerate(left_modes, 1):
        y = 210 + (i - 1) * 320
        s.rect(60, y - 40, 260, 80, fill=C_WHITE, radii=40, name=f"L_PILL_{i}")
        s.text(190, y + 10, m, size=28, color=C_BLACK, font=F_BOLD, name=f"L_TXT_{i}")
    for i, m in enumerate(right_modes, 1):
        y = 210 + (i - 1) * 320
        s.rect(1600, y - 40, 260, 80, fill=C_WHITE, radii=40, name=f"R_PILL_{i}")
        s.text(1730, y + 10, m, size=28, color=C_BLACK, font=F_BOLD, name=f"R_TXT_{i}")
    jsx = """
var comp = app.project.activeItem || app.project.item(1);
comp.duration = 3.0;
comp.frameRate = 24;
for (var i = 1; i <= 3; i++) {
  var tL = (i - 1) * (5/24);
  var tR = 8/24 + (i - 1) * (5/24);
  var lg = ["L_PILL_" + i, "L_TXT_" + i];
  var rg = ["R_PILL_" + i, "R_TXT_" + i];
  for (var a = 0; a < 2; a++) {
    var ll = comp.layer(lg[a]);
    if (ll) {
      var lp = ll.property("Position"); var lpv = lp.valueAtTime(0, false);
      lp.setValueAtTime(tL, [lpv[0] - 260, lpv[1]]);
      lp.setValueAtTime(tL + 8/24, lpv);
    }
    var rl = comp.layer(rg[a]);
    if (rl) {
      var rp = rl.property("Position"); var rpv = rp.valueAtTime(0, false);
      rp.setValueAtTime(tR, [rpv[0] + 260, rpv[1]]);
      rp.setValueAtTime(tR + 8/24, rpv);
    }
  }
}
writeLn("OK animation_10");
"""
    return {
        "slug": "blend-mode-rail-showcase",
        "scenes": ["S142", "S143", "S144", "S145"],
        "duration_s": 3.0,
        "preview_frame": 42,
        "easing": "Dual rail pill cascades (left 5f stagger, right 5f stagger, 8f slide)",
        "psd": s,
        "jsx": jsx,
    }


def anim_11_filmstrip_diagonal_wipe():
    s = PsdSpec("animation_11_filmstrip_diagonal_wipe", bg=C_BLACK)
    tw, th, gap = 540, 310, 26
    ox = (W - (3 * tw + 2 * gap)) // 2
    oy = (H - (3 * th + 2 * gap)) // 2
    idx = 1
    for r in range(3):
        for c in range(3):
            s.placeholder(ox + c * (tw + gap), oy + r * (th + gap), tw, th, idx=idx, radii=8)
            idx += 1
    jsx = """
var comp = app.project.activeItem || app.project.item(1);
comp.duration = 2.5;
comp.frameRate = 24;
for (var i = 1; i <= 9; i++) {
  var l = comp.layer("PLACEHOLDER_0" + i);
  if (!l) continue;
  var t0 = (i - 1) * (2/24);
  var p = l.property("Position"); var pv = p.valueAtTime(0, false);
  p.setValueAtTime(t0, [pv[0] - 240, pv[1] + 240]);
  p.setValueAtTime(t0 + 10/24, pv);
  var o = l.property("Opacity");
  o.setValueAtTime(t0, 0);
  o.setValueAtTime(t0 + 4/24, 100);
}
writeLn("OK animation_11");
"""
    return {
        "slug": "filmstrip-diagonal-wipe",
        "scenes": ["S158"],
        "duration_s": 2.5,
        "preview_frame": 34,
        "easing": "3x3 grid diagonal sweep-in (2f stagger, -240/+240px vector glide)",
        "psd": s,
        "jsx": jsx,
    }


def anim_12_diagonal_split_wipe():
    s = PsdSpec("animation_12_diagonal_split_wipe", bg=C_BLACK)
    s.placeholder(0, 0, W, H, idx=1, radii=0, fill=C_MATTE, stroke=C_WHITE, sw=4, label="SWAP SHOT A (OUTGOING)")
    s.placeholder(0, 0, W, H, idx=2, radii=0, fill=C_PH, stroke=C_WHITE, sw=4, label="SWAP SHOT B (INCOMING)")
    jsx = """
var comp = app.project.activeItem || app.project.item(1);
comp.duration = 1.5;
comp.frameRate = 24;
var top = comp.layer("PLACEHOLDER_02");
if (top) {
  var p = top.property("Position"); var pv = p.valueAtTime(0, false);
  p.setValueAtTime(4/24, [pv[0] + 1920, pv[1] - 1080]);
  p.setValueAtTime(18/24, pv);
}
writeLn("OK animation_12");
"""
    return {
        "slug": "diagonal-split-wipe",
        "scenes": ["S078", "S112", "S128"],
        "duration_s": 1.5,
        "preview_frame": 14,
        "easing": "Corner-to-corner diagonal slide wipe (14f @ 24fps, zero blur)",
        "psd": s,
        "jsx": jsx,
    }


ANIMATIONS = [
    anim_01_kinetic_word_pop,
    anim_02_collage_pill_reveal,
    anim_03_workflow_loop_diagram,
    anim_04_chapter_card_slide,
    anim_05_callout_arrow_lock,
    anim_06_without_with_compare,
    anim_07_pip_light_ref_card,
    anim_08_copy_original_split,
    anim_09_checklist_sidebar_reveal,
    anim_10_blend_mode_rail_showcase,
    anim_11_filmstrip_diagonal_wipe,
    anim_12_diagonal_split_wipe,
]


def main():
    os.makedirs(OUT_ROOT, exist_ok=True)
    only = set(int(x) for x in sys.argv[1:]) if len(sys.argv) > 1 else None
    catalog_rows = []
    for i, fn in enumerate(ANIMATIONS, 1):
        if only and i not in only:
            continue
        spec = fn()
        folder_name = f"animation_{i:02d}_{spec['slug']}"
        adir = os.path.join(OUT_ROOT, folder_name)
        os.makedirs(adir, exist_ok=True)
        psd_path = os.path.join(adir, f"animation_{i:02d}.psd")
        ecproj_path = os.path.join(adir, f"animation_{i:02d}.ecproj")
        jsx_path = os.path.join(adir, f"animate_{i:02d}.jsx")
        preview_path = os.path.join(adir, f"preview_{i:02d}.png")
        meta_path = os.path.join(adir, "meta.json")

        # 1. Build PSD
        spec["psd"].build_psd(psd_path)

        # 2. Import PSD into EffectCraft
        imp_params = json.dumps({"paths": [psd_path], "importAs": "compositionLayerSizes"})
        r_imp = subprocess.run(
            ["effectcraft-cli", "--empty", "--save-as", ecproj_path, "exec", "file.import", "--params", imp_params],
            capture_output=True, text=True
        )
        if r_imp.returncode != 0:
            raise RuntimeError(f"effectcraft import failed for #{i}:\n{r_imp.stderr}\n{r_imp.stdout}")

        # 3. Write & run JSX keyframe animation script
        with open(jsx_path, "w") as jf:
            jf.write(spec["jsx"].strip() + "\n")
        r_jsx = subprocess.run(
            ["effectcraft-cli", "--project", ecproj_path, "--save", "script", jsx_path],
            capture_output=True, text=True
        )
        if r_jsx.returncode != 0:
            print(f"[WARN] jsx failed for #{i}: {r_jsx.stderr.strip() or r_jsx.stdout.strip()}")

        # 4. Render QA frame
        subprocess.run(
            ["effectcraft-cli", "--project", ecproj_path, "render-frame", "--comp", "-",
             "--frame", str(spec["preview_frame"]), "--max-side", "960", "--out", preview_path],
            capture_output=True, text=True
        )

        # 5. Write meta.json
        meta = {
            "id": i,
            "slug": spec["slug"],
            "folder": folder_name,
            "source_video": VIDEO_FOLDER_NAME + ".webm",
            "source_scenes": spec["scenes"],
            "canvas": {"width": W, "height": H, "fps": FPS},
            "duration_seconds": spec["duration_s"],
            "duration_frames": int(round(spec["duration_s"] * FPS)),
            "easing": spec["easing"],
            "font": "AllRoundGothic",
            "monochrome_only": True,
            "placeholders": spec["psd"].placeholders,
            "files": {
                "psd": os.path.basename(psd_path),
                "ecproj": os.path.basename(ecproj_path),
                "jsx": os.path.basename(jsx_path),
                "preview": os.path.basename(preview_path),
            },
        }
        with open(meta_path, "w") as mf:
            json.dump(meta, mf, indent=2)
        catalog_rows.append(meta)
        print(f"BUILT animation_{i:02d}_{spec['slug']} | placeholders={len(meta['placeholders'])} | scenes={spec['scenes']}")

    # Write CATALOG.md
    cat_path = os.path.join(OUT_ROOT, "CATALOG.md")
    with open(cat_path, "w") as cf:
        cf.write(f"# EffectCraft Animation Library — `{VIDEO_FOLDER_NAME}`\n\n")
        cf.write("All animations built as **multi-layer editable `.psd` → EffectCraft `.ecproj`** (1920×1080 @ **24 fps**, pure B&W `#000000`/`#FFFFFF`, **`AllRoundGothic`** bundled in `../../fonts/`).\n\n")
        cf.write("> **Zero baked images:** Every media area is a swappable placeholder shape (`PLACEHOLDER_01`, `PLACEHOLDER_02`, …). Swap the placeholder shape in EffectCraft to drop in any clip/image.\n\n")
        cf.write("| # | Animation | Scenes | Duration | Placeholders | Easing / Motion |\n")
        cf.write("|---:|---|---|---:|---:|---|\n")
        for m in catalog_rows:
            cf.write(f"| {m['id']:02d} | [`{m['folder']}`](./{m['folder']}/) | {', '.join(m['source_scenes'])} | {m['duration_seconds']}s ({m['duration_frames']}f) | {len(m['placeholders'])} | {m['easing']} |\n")
    print(f"WROTE {cat_path} ({len(catalog_rows)} animations)")


if __name__ == "__main__":
    main()
