#!/usr/bin/env python3
"""
build_tppo_bw_thumb.py — Pure Black & White @tppo Thumbnail Builder (3 Reference Folders).

Implements 12 exact editorial/graphic-design layouts extracted exclusively from:
  1. Learn How To Make Your Art POP By Copying Mika Pikazo [AM69kS7y6Jc]/images/
     -> mika-chapter, mika-quad-pill, mika-window-compare, mika-callout-notes
  2. pov： you found a tutorial you didn’t know you needed ✨ [-Nj1QF0NE7Y]/images/
     -> pov-title-ghost, pov-card-columns, pov-framed-quote, pov-study-formula
  3. Why ZZZ's Art Looks So Good… And How to Draw Like Them! [y08Wek1FgOU]/images/
     -> zzz-hud-window, zzz-chapter-block, zzz-poster-strip, zzz-sidebar-venn

HARD CONSTRAINTS:
  - STRICTLY MONOCHROME BLACK & WHITE (R == G == B on every hex color, ZERO hue/chroma!).
  - All embedded images desaturated via FFmpeg (format=gray).
  - Rendered 1280x720 PNG verified pixel-by-pixel for zero chroma (max channel diff <= 1).
  - Typography: AllRoundGothic exclusively.
  - Icons: Simple Icons monochrome SVGs (https://cdn.simpleicons.org/).
  - Outputs BOTH editable multi-layer .psd (via photocraft-cli) and .png preview.
"""
import argparse
import json
import os
import re
import subprocess
import tempfile
import urllib.request

C_BLACK  = "#000000"
C_WHITE  = "#FFFFFF"
C_MATTE  = "#141414"
C_WELL   = "#1F1F1F"
C_TRACK  = "#333333"
C_MID    = "#7A7A7A"
C_MID_L  = "#BDBDBD"
C_LIGHT  = "#DCDCDC"

F_BOLD   = "AllRoundGothic-Bold"
F_OBLIQ  = "AllRoundGothic-BoldOblique"
F_DEMI   = "AllRoundGothic-Demi"
F_MED    = "AllRoundGothic-Medium"
F_BOOK   = "AllRoundGothic-Book"

HEX_RE = re.compile(r"^#([0-9A-Fa-f]{2})([0-9A-Fa-f]{2})([0-9A-Fa-f]{2})$")


def check_monochrome(color, context=""):
    if color is None:
        return None
    s = str(color).strip().upper()
    m = HEX_RE.match(s)
    if not m:
        raise ValueError(f"Invalid hex color in {context}: {color!r}")
    r, g, b = m.group(1), m.group(2), m.group(3)
    if not (r == g == b):
        raise ValueError(f"MONOCHROME VIOLATION in {context}: {s} has chroma! Strictly B&W (R==G==B) ONLY.")
    return s


def fetch_simple_icon(slug, hex_color, icon_dir, size=256):
    hex_color = check_monochrome(hex_color, f"icon:{slug}")
    os.makedirs(icon_dir, exist_ok=True)
    c = hex_color.lstrip("#")
    svg_path = os.path.join(icon_dir, f"{slug}_{c}.svg")
    png_path = os.path.join(icon_dir, f"{slug}_{c}_{size}.png")
    if not os.path.isfile(svg_path):
        url = f"https://cdn.simpleicons.org/{slug}/{c}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        data = urllib.request.urlopen(req, timeout=15).read()
        with open(svg_path, "wb") as f:
            f.write(data)
    if not os.path.isfile(png_path):
        subprocess.run(["rsvg-convert", "-w", str(size), "-h", str(size), svg_path, "-o", png_path], check=True)
    return png_path


def verify_png_zero_chroma(png_path):
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", png_path, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        capture_output=True, check=True
    ).stdout
    max_diff = 0
    for i in range(0, len(raw), 3):
        r, g, b = raw[i], raw[i + 1], raw[i + 2]
        d = max(r, g, b) - min(r, g, b)
        if d > max_diff:
            max_diff = d
    if max_diff > 1:
        raise RuntimeError(f"Chroma detected in {png_path}: max channel diff = {max_diff}")
    return max_diff


class TppoThumbBuilder:
    def __init__(self, name, bg=C_WHITE):
        self.new_doc = {"width": 1280, "height": 720, "background": check_monochrome(bg, "bg"), "name": name}
        self.cmds = []

    def add(self, cid, params):
        self.cmds.append((cid, params))

    def rect(self, x, y, w, h, fill=None, stroke_color=None, stroke_w=0, stroke_align="inside", radii=None, name="Rect"):
        is_r = radii is not None and ((isinstance(radii, (int, float)) and radii > 0) or (isinstance(radii, list) and any(r > 0 for r in radii)))
        p = {
            "kind": "roundedRect" if is_r else "rect",
            "rect": [x, y, w, h],
            "fill": check_monochrome(fill, name) if fill else None,
            "stroke": (
                {"width": stroke_w, "color": check_monochrome(stroke_color, name), "align": stroke_align}
                if stroke_color and stroke_w > 0 else None
            ),
            "name": name,
        }
        if is_r:
            p["radii"] = radii
        self.add("shape.create", p)

    def circle(self, cx, cy, r, fill=None, stroke_color=None, stroke_w=0, name="Circle"):
        self.add("shape.create", {
            "kind": "ellipse",
            "rect": [cx - r, cy - r, 2 * r, 2 * r],
            "fill": check_monochrome(fill, name) if fill else None,
            "stroke": (
                {"width": stroke_w, "color": check_monochrome(stroke_color, name)}
                if stroke_color and stroke_w > 0 else None
            ),
            "name": name,
        })

    def line(self, x1, y1, x2, y2, color=C_WHITE, weight=2, arrow_end=False, arrow_start=False, name="Line"):
        c = check_monochrome(color, name)
        p = {
            "kind": "line", "from": [x1, y1], "to": [x2, y2],
            "weight": weight, "fill": c, "stroke": {"width": weight, "color": c}, "name": name,
        }
        if arrow_end:
            p["arrowEnd"] = True
            p["arrowWidth"] = 12
            p["arrowLength"] = 14
        if arrow_start:
            p["arrowStart"] = True
            p["arrowWidth"] = 12
            p["arrowLength"] = 14
        self.add("shape.create", p)

    def text(self, x, y, content, size=48, color=C_BLACK, font=F_BOLD, align="left", orientation="horizontal", name="Text"):
        self.add("type.create", {
            "x": x, "y": y, "text": content, "size": size,
            "color": check_monochrome(color, name), "font": font,
            "align": align, "orientation": orientation, "name": name,
        })

    def rotate(self, deg):
        self.add("edit.transform", {"rotate": deg, "reference": "center"})

    def shadow_fx(self, distance=8, size=20, opacity=55, angle=120):
        self.add("layer.layerStyle.dropShadow", {
            "enabled": True, "color": C_BLACK, "opacity": opacity, "angle": angle,
            "distance": distance, "spread": 0, "size": size, "blend": "multiply",
        })

    def place_png(self, path, cx, cy, scale=100.0):
        self.add("file.placeEmbedded", {
            "path": path, "center": [cx, cy], "scale": scale, "fit": False, "smartObject": True,
        })

    def place_bw_media(self, img_path, x, y, w, h, temp_dir, contrast=1.18, brightness=0.0, blur=0):
        if not os.path.isfile(img_path):
            raise FileNotFoundError(f"Media not found: {img_path}")
        tw, th = max(2, int(round(w))), max(2, int(round(h)))
        out_img = os.path.join(temp_dir, f"bw_{len(self.cmds)}.png")
        vf = f"scale={tw}:{th}:force_original_aspect_ratio=increase,crop={tw}:{th},format=gray,eq=contrast={contrast}:brightness={brightness}"
        if blur > 0:
            vf += f",boxblur={blur}:1"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", img_path, "-vf", vf, out_img], check=True)
        self.place_png(out_img, x + w / 2.0, y + h / 2.0, 100.0)

    def os_window(self, x, y, w, h, img_path, title, temp_dir, fg=C_BLACK, bar_bg=C_WHITE, player_bar=False, idx=1):
        bar_h = 30
        foot_h = 28 if player_bar else 0
        img_h = h - bar_h - foot_h
        # Outer frame
        self.rect(x - 3, y - 3, w + 6, h + 6, fill=fg, name=f"Win {idx} Border")
        self.shadow_fx(distance=8, size=22, opacity=45)
        self.rect(x, y, w, h, fill=bar_bg, name=f"Win {idx} Body")
        self.place_bw_media(img_path, x, y + bar_h, w, img_h, temp_dir, contrast=1.24)
        # Clean top title bar + thin ×
        self.rect(x, y, w, bar_h, fill=bar_bg, name=f"Win {idx} Bar")
        self.line(x, y + bar_h, x + w, y + bar_h, color=fg, weight=2, name=f"Win {idx} Bar Rule")
        if title:
            self.text(x + 12, y + 20, title, size=14, color=fg, font=F_DEMI, align="left", name=f"Win {idx} Title")
        self.line(x + w - 22, y + 8, x + w - 8, y + 22, color=fg, weight=2, name=f"Win {idx} Close A")
        self.line(x + w - 8, y + 8, x + w - 22, y + 22, color=fg, weight=2, name=f"Win {idx} Close B")
        if player_bar:
            py = y + bar_h + img_h
            self.rect(x, py, w, foot_h, fill=bar_bg, name=f"Win {idx} Player")
            self.line(x, py, x + w, py, color=fg, weight=1.5, name=f"Win {idx} Player Rule")
            self.rect(x + 12, py + 7, 4, 14, fill=fg, name=f"Win {idx} Pause L")
            self.rect(x + 19, py + 7, 4, 14, fill=fg, name=f"Win {idx} Pause R")
            self.line(x + 38, py + 14, x + w - 18, py + 14, color=fg, weight=1.5, name=f"Win {idx} Scrub")
            self.circle(x + 38 + (w - 56) * 0.35, py + 14, 5, fill=bar_bg, stroke_color=fg, stroke_w=1.8, name=f"Win {idx} Knob")

    def zzz_hud_marks(self, fg=C_BLACK, tl="01 / REF", tr="SYS.1280", bl="TPPO-BW", br="FRAME"):
        # Corner ticks
        for (x1, y1, x2, y2) in [
            (22, 22, 46, 22), (22, 22, 22, 46),
            (1258, 22, 1234, 22), (1258, 22, 1258, 46),
            (22, 698, 46, 698), (22, 698, 22, 674),
            (1258, 698, 1234, 698), (1258, 698, 1258, 674),
        ]:
            self.line(x1, y1, x2, y2, color=fg, weight=2, name="HUD Tick")
        # Iconic ZZZ centered left & right vertical notch pills
        self.rect(14, 336, 7, 48, fill=fg, radii=3, name="HUD Notch Left")
        self.rect(1259, 336, 7, 48, fill=fg, radii=3, name="HUD Notch Right")
        # Micro coordinates
        self.text(56, 30, tl, size=11, color=fg, font=F_DEMI, align="left", name="HUD TL")
        self.text(1224, 30, tr, size=11, color=fg, font=F_DEMI, align="right", name="HUD TR")
        self.text(56, 700, bl, size=11, color=fg, font=F_BOOK, align="left", name="HUD BL")
        self.text(1224, 700, br, size=11, color=fg, font=F_BOOK, align="right", name="HUD BR")

    def build(self, out_psd, export_png=True):
        if not out_psd.lower().endswith(".psd"):
            raise ValueError(f"Output must end with .psd (got {out_psd!r})")
        out_dir = os.path.dirname(os.path.abspath(out_psd))
        os.makedirs(out_dir, exist_ok=True)
        argv = ["photocraft-cli", "run", "--new", json.dumps(self.new_doc)]
        for cid, params in self.cmds:
            argv.extend(["--cmd", cid, "--params", json.dumps(params)])
        argv.extend(["--out", out_psd])
        res = subprocess.run(argv, capture_output=True, text=True)
        if res.returncode != 0:
            raise RuntimeError(f"photocraft-cli failed:\nSTDOUT: {res.stdout}\nSTDERR: {res.stderr}")
        out_png = os.path.splitext(out_psd)[0] + ".png"
        max_chroma = 0
        if export_png:
            subprocess.run(["photocraft-cli", "convert", out_psd, out_png], check=True)
            max_chroma = verify_png_zero_chroma(out_png)
        return {"ok": True, "psd": out_psd, "png": out_png if export_png else None, "layers": len(self.cmds), "max_chroma": max_chroma}


# ==============================================================================
# FOLDER 1: Mika Pikazo [AM69kS7y6Jc]/images/
# ==============================================================================

def tpl_mika_chapter(args, icon_dir, _tmp):
    bg = check_monochrome(args.bg, "bg")
    fg = C_BLACK if bg == C_WHITE else C_WHITE
    b = TppoThumbBuilder(os.path.basename(args.out), bg=bg)
    if args.top_left:
        b.text(46, 46, args.top_left, size=15, color=fg, font=F_DEMI, name="Corner Index")
    b.line(46, 668, 1234, 668, color=fg, weight=1.5, name="Bottom Hairline")
    if args.bottom_left:
        b.text(46, 694, args.bottom_left, size=13, color=fg, font=F_BOOK, name="Bottom Note")
    lines = [s.strip() for s in args.lines.split("|") if s.strip()]
    size = 136 if len(lines) <= 2 else 108
    step = int(size * 0.92)
    y0 = 360 - ((len(lines) - 1) * step) / 2.0 + size * 0.34
    for i, ln in enumerate(lines):
        b.text(640, y0 + i * step, ln, size=size, color=fg, font=F_BOLD, align="center", name=f"Headline {i+1}")
    if args.pill:
        b.rect(795, 396, 268, 56, fill=bg, stroke_color=fg, stroke_w=4, radii=28, name="Pill Badge")
        b.text(929, 434, args.pill, size=24, color=fg, font=F_BOLD, align="center", name="Pill Text")
    if args.icon:
        ico = fetch_simple_icon(args.icon, fg, icon_dir, size=104)
        b.place_png(ico, 1085, 226, 100.0)
    return b


def tpl_mika_quad_pill(args, _icon_dir, temp_dir):
    b = TppoThumbBuilder(os.path.basename(args.out), bg=C_BLACK)
    imgs = [p.strip() for p in args.images.split("|") if p.strip()]
    while len(imgs) < 4:
        imgs.append(imgs[-1])
    coords = [(0, 0), (644, 0), (0, 364), (644, 364)]
    for i, ((x, y), p) in enumerate(zip(coords, imgs[:4])):
        b.place_bw_media(p, x, y, 636, 356, temp_dir, contrast=1.22)
    b.rect(636, 0, 8, 720, fill=C_BLACK, name="Center Seam V")
    b.rect(0, 356, 1280, 8, fill=C_BLACK, name="Center Seam H")
    pw = max(420, min(900, len(args.pill) * 44 + 120))
    b.rect(640 - pw / 2, 304, pw, 112, fill=C_BLACK, stroke_color=C_WHITE, stroke_w=5, radii=56, name="Center Pill")
    b.text(640, 381, args.pill, size=62, color=C_WHITE, font=F_BOLD, align="center", name="Center Pill Text")
    return b


def tpl_mika_window_compare(args, icon_dir, temp_dir):
    bg = check_monochrome(args.bg, "bg")
    fg = C_BLACK if bg == C_WHITE else C_WHITE
    win_bar = C_WHITE if bg == C_WHITE else C_WHITE
    b = TppoThumbBuilder(os.path.basename(args.out), bg=bg)
    if args.mode == "vs":
        b.os_window(52, 92, 608, 430, args.img1, args.title1, temp_dir, fg=C_BLACK, bar_bg=win_bar, idx=1)
        b.os_window(620, 166, 608, 430, args.img2, args.title2, temp_dir, fg=C_BLACK, bar_bg=win_bar, idx=2)
        b.circle(640, 336, 66, fill=C_BLACK, stroke_color=C_WHITE, stroke_w=8, name="VS Badge")
        b.shadow_fx(distance=8, size=24, opacity=65)
        b.text(640, 356, "VS", size=54, color=C_WHITE, font=F_BOLD, align="center", name="VS Text")
    else:
        b.os_window(60, 56, 1020, 540, args.img1, args.title1, temp_dir, fg=C_BLACK, bar_bg=win_bar, player_bar=True, idx=1)
        b.os_window(768, 356, 460, 306, args.img2, args.title2, temp_dir, fg=C_BLACK, bar_bg=win_bar, idx=2)
    if args.label:
        pill_w = max(360, min(680, len(args.label) * 32 + (116 if args.icon else 68)))
        b.rect(48, 616, pill_w, 68, fill=fg, radii=8, name="Bottom Label BG")
        tx = 76 + (54 if args.icon else 0)
        b.text(tx, 665, args.label, size=40, color=bg, font=F_BOLD, align="left", name="Bottom Label Text")
        if args.icon:
            ico = fetch_simple_icon(args.icon, bg, icon_dir, size=64)
            b.place_png(ico, 92, 650, 100.0)
    return b


def tpl_mika_callout_notes(args, _icon_dir, temp_dir):
    b = TppoThumbBuilder(os.path.basename(args.out), bg=C_BLACK)
    b.place_bw_media(args.bg_img, 0, 0, 1280, 720, temp_dir, contrast=1.12, brightness=-0.32, blur=2)
    if args.inset_img:
        b.os_window(670, 180, 540, 360, args.inset_img, "RESULT", temp_dir, fg=C_BLACK, bar_bg=C_WHITE, idx=1)
    notes = [s.strip() for s in args.notes.split("|") if s.strip()][:3]
    positions = [(84, 150, 620, 260), (112, 340, 665, 365), (84, 520, 615, 470)]
    for i, (note, (nx, ny, tx, ty)) in enumerate(zip(notes, positions)):
        is_hi = (i == 1)
        nw = max(290, min(480, len(note) * 20 + 64))
        b.line(nx + nw, ny + 34, tx, ty, color=C_WHITE, weight=3, name=f"Leader {i+1}")
        b.circle(tx, ty, 7, fill=C_WHITE, stroke_color=C_BLACK, stroke_w=2, name=f"Anchor {i+1}")
        b.rect(nx, ny, nw, 68, fill=C_WHITE if is_hi else C_BLACK, stroke_color=C_WHITE, stroke_w=3, radii=34, name=f"Note Pill {i+1}")
        b.text(nx + nw / 2, ny + 44, note, size=27, color=C_BLACK if is_hi else C_WHITE, font=F_BOLD, align="center", name=f"Note Text {i+1}")
    return b


# ==============================================================================
# FOLDER 2: pov: you found a tutorial you didn't know you needed [-Nj1QF0NE7Y]/images/
# ==============================================================================

def tpl_pov_title_ghost(args, _icon_dir, temp_dir):
    bg = check_monochrome(args.bg, "bg")
    fg = C_BLACK if bg == C_WHITE else C_WHITE
    b = TppoThumbBuilder(os.path.basename(args.out), bg=bg)
    if args.bg_img:
        bright = 0.62 if bg == C_WHITE else -0.62
        b.place_bw_media(args.bg_img, 0, 0, 1280, 720, temp_dir, contrast=0.55, brightness=bright, blur=3)
    b.text(46, 44, "tutorial / notes", size=12, color=fg, font=F_BOOK, name="Corner TL")
    b.text(1234, 44, "bw edition", size=12, color=fg, font=F_BOOK, align="right", name="Corner TR")
    if args.kicker:
        b.text(192, 272, args.kicker, size=28, color=fg, font=F_DEMI, name="Step Kicker")
    b.text(640, 386, args.title, size=args.size, color=fg, font=F_BOLD, align="center", name="Main Title")
    if args.part:
        b.line(488, 466, 568, 466, color=fg, weight=3, arrow_end=True, name="Part Arrow")
        b.text(592, 476, args.part, size=28, color=fg, font=F_DEMI, align="left", name="Part Label")
    return b


def tpl_pov_card_columns(args, _icon_dir, temp_dir):
    bg = check_monochrome(args.bg, "bg")
    fg = C_BLACK if bg == C_WHITE else C_WHITE
    b = TppoThumbBuilder(os.path.basename(args.out), bg=bg)
    pills = [s.strip() for s in args.pills.split("|") if s.strip()]
    titles = [s.strip() for s in args.titles.split("|") if s.strip()]
    imgs = [s.strip() for s in args.images.split("|") if s.strip()]
    n = max(2, min(3, len(imgs)))
    cw = 1280.0 / n
    for i in range(n):
        x0 = i * cw
        cx = x0 + cw / 2.0
        if i > 0:
            b.line(x0, 0, x0, 720, color=fg, weight=2.5, name=f"Col Rule {i}")
        pill = pills[i] if i < len(pills) else f"step {i+1}"
        b.rect(cx - 76, 48, 152, 34, fill=fg, radii=6, name=f"Col {i+1} Pill")
        b.text(cx, 72, pill, size=18, color=bg, font=F_BOLD, align="center", name=f"Col {i+1} Pill Text")
        t1 = titles[i * 2] if i * 2 < len(titles) else ""
        t2 = titles[i * 2 + 1] if i * 2 + 1 < len(titles) else ""
        b.text(cx, 152, t1, size=56 if n == 2 else 44, color=fg, font=F_BOLD, align="center", name=f"Col {i+1} T1")
        if t2:
            b.text(cx, 208 if n == 2 else 194, t2, size=56 if n == 2 else 44, color=fg, font=F_BOLD, align="center", name=f"Col {i+1} T2")
        bw = cw - 96
        bh = 370
        bx = cx - bw / 2
        by = 258
        b.rect(bx - 5, by - 5, bw + 10, bh + 10, fill=fg, name=f"Col {i+1} Img Border")
        b.place_bw_media(imgs[i], bx, by, bw, bh, temp_dir, contrast=1.28)
        # Signature overlapping circle number badge
        b.circle(bx + 18 if i == 0 else bx + bw - 18, by + bh - 12, 34, fill=fg, stroke_color=bg, stroke_w=5, name=f"Col {i+1} Num Circle")
        b.text(bx + 18 if i == 0 else bx + bw - 18, by + bh + 3, str(i + 1), size=42, color=bg, font=F_BOLD, align="center", name=f"Col {i+1} Num")
    return b


def tpl_pov_framed_quote(args, _icon_dir, temp_dir):
    bg = check_monochrome(args.bg, "bg")
    fg = C_BLACK if bg == C_WHITE else C_WHITE
    b = TppoThumbBuilder(os.path.basename(args.out), bg=bg)
    imgs = [s.strip() for s in args.images.split("|") if s.strip()]
    # Tiny vertical edge captions
    if args.side_label:
        b.text(28, 360, args.side_label, size=12, color=fg, font=F_DEMI, align="center", orientation="vertical", name="Side L")
        b.text(1252, 360, args.side_label, size=12, color=fg, font=F_DEMI, align="center", orientation="vertical", name="Side R")
    if args.mode == "split-wrap":
        b.text(72, 232, args.left_top or "how to", size=64, color=fg, font=F_BOLD, align="left", name="Wrap LT")
        b.text(72, 310, args.left_bot or "fix it?", size=64, color=fg, font=F_BOLD, align="left", name="Wrap LB")
        b.text(1208, 430, args.right_top or "1-click", size=64, color=fg, font=F_BOLD, align="right", name="Wrap RT")
        b.text(1208, 508, args.right_bot or "clean!", size=64, color=fg, font=F_BOLD, align="right", name="Wrap RB")
        b.rect(410, 96, 460, 528, fill=fg, name="Center Frame")
        b.rotate(-3)
        b.shadow_fx(distance=10, size=26, opacity=55)
        b.place_bw_media(imgs[0], 422, 108, 436, 504, temp_dir, contrast=1.28)
        b.rotate(-3)
    else:
        n = min(3, len(imgs))
        total_w = 1040
        gap = 18
        cell_w = (total_w - gap * (n - 1)) / n
        bx0 = 120
        by = 92
        bh = 448
        b.rect(bx0 - 12, by - 12, total_w + 24, bh + 24, fill=fg, name="Showcase Outer")
        for i in range(n):
            b.place_bw_media(imgs[i], bx0 + i * (cell_w + gap), by, cell_w, bh, temp_dir, contrast=1.28)
        if args.quote:
            b.rect(bx0 - 12, by + bh + 22, total_w + 24, 68, fill=fg, name="Quote Bar")
            b.text(640, by + bh + 66, args.quote, size=28, color=bg, font=F_DEMI, align="center", name="Quote Text")
    return b


def tpl_pov_study_formula(args, _icon_dir, temp_dir):
    b = TppoThumbBuilder(os.path.basename(args.out), bg=C_MATTE)
    b.text(42, 42, args.top_left, size=14, color=C_LIGHT, font=F_DEMI, name="Study TL")
    if args.timer:
        b.text(1238, 52, args.timer, size=34, color=C_WHITE, font=F_BOLD, align="right", name="Timer Tag")
    items = [s.strip() for s in args.formula.split("|") if s.strip()][:3] if args.formula else []
    media_x = 310 if items else 96
    media_w = 920 if items else 1088
    if items:
        b.text(42, 168, "Formula:", size=24, color=C_WHITE, font=F_BOLD, name="Formula Header")
        for i, txt in enumerate(items):
            yy = 224 + i * 74
            b.rect(42, yy, 34, 34, fill=C_WHITE, radii=4, name=f"Step Box {i+1}")
            b.text(59, yy + 25, str(i + 1), size=22, color=C_BLACK, font=F_BOLD, align="center", name=f"Step Num {i+1}")
            b.text(90, yy + 25, txt, size=20, color=C_WHITE, font=F_DEMI, name=f"Step Text {i+1}")
    gap = 20
    pw = (media_w - gap) / 2.0
    ph = 472
    py = 132
    for i, (img, tag) in enumerate([(args.img1, args.tag1), (args.img2, args.tag2)]):
        px = media_x + i * (pw + gap)
        b.rect(px - 3, py - 3, pw + 6, ph + 6, fill=C_WHITE if i == 1 else C_MID, name=f"Plate Border {i+1}")
        b.place_bw_media(img, px, py, pw, ph, temp_dir, contrast=1.28)
        if tag:
            b.rect(px + 12, py + ph - 40, 118, 28, fill=C_WHITE if i == 1 else C_BLACK, radii=4, name=f"Tag BG {i+1}")
            b.text(px + 71, py + ph - 20, tag, size=15, color=C_BLACK if i == 1 else C_WHITE, font=F_BOLD, align="center", name=f"Tag Text {i+1}")
    # Bottom segmented progress bar
    b.rect(42, 658, 1196, 10, fill=C_TRACK, name="Progress Track")
    b.rect(42, 658, 760, 10, fill=C_WHITE, name="Progress Active")
    return b


# ==============================================================================
# FOLDER 3: Why ZZZ's Art Looks So Good... [y08Wek1FgOU]/images/
# ==============================================================================

def tpl_zzz_hud_window(args, _icon_dir, temp_dir):
    bg = check_monochrome(args.bg, "bg")
    fg = C_BLACK if bg == C_WHITE else C_WHITE
    b = TppoThumbBuilder(os.path.basename(args.out), bg=bg)
    b.zzz_hud_marks(fg=fg, tl=args.top_left or "01 / CLEAN", tr="ZZZ-BW", bl="1280×720", br="EDITABLE PSD")
    wx, wy, ww, wh = 104, 112, 1072, 496
    b.rect(wx - 4, wy - 4, ww + 8, wh + 8, fill=fg, name="ZZZ Window Frame")
    b.shadow_fx(distance=10, size=28, opacity=50)
    # Header bar
    b.rect(wx, wy, ww, 48, fill=fg, name="ZZZ Header Bar")
    b.text(wx + 24, wy + 33, args.header, size=28, color=bg, font=F_BOLD, align="left", name="ZZZ Header Text")
    b.line(wx + ww - 36, wy + 13, wx + ww - 14, wy + 35, color=bg, weight=3, name="ZZZ Close A")
    b.line(wx + ww - 14, wy + 13, wx + ww - 36, wy + 35, color=bg, weight=3, name="ZZZ Close B")
    # Monochrome image inside
    b.place_bw_media(args.image, wx, wy + 48, ww, wh - 48, temp_dir, contrast=1.28)
    if args.tab:
        tw = max(210, len(args.tab) * 26 + 56)
        b.rect(wx + ww - tw, wy + wh - 56, tw, 56, fill=fg, name="ZZZ Bottom Tab")
        b.text(wx + ww - tw / 2, wy + wh - 17, args.tab, size=30, color=bg, font=F_BOLD, align="center", name="ZZZ Tab Text")
    return b


def tpl_zzz_chapter_block(args, _icon_dir, _tmp):
    bg = check_monochrome(args.bg, "bg")
    fg = C_BLACK if bg == C_WHITE else C_WHITE
    b = TppoThumbBuilder(os.path.basename(args.out), bg=bg)
    b.zzz_hud_marks(fg=fg, tl="CHAPTER", tr="01", bl="TPPO / ZZZ", br="MONOCHROME")
    b.text(640, 396, args.title, size=args.size, color=fg, font=F_BOLD, align="center", name="Chapter Title")
    if args.badge:
        b.rect(860, 424, 178, 48, fill=fg, radii=6, name="Level Badge")
        b.text(949, 458, args.badge, size=26, color=bg, font=F_BOLD, align="center", name="Level Text")
    return b


def tpl_zzz_poster_strip(args, _icon_dir, temp_dir):
    b = TppoThumbBuilder(os.path.basename(args.out), bg=C_BLACK)
    imgs = [s.strip() for s in args.images.split("|") if s.strip()]
    headers = [s.strip() for s in args.headers.split("|") if s.strip()] if args.headers else []
    if args.mode == "collage":
        while len(imgs) < 6:
            imgs.append(imgs[len(imgs) % max(1, len(imgs))])
        cw, ch = 1280 / 3.0, 360.0
        for i in range(6):
            r, c = divmod(i, 3)
            b.place_bw_media(imgs[i], c * cw, r * ch, cw, ch, temp_dir, contrast=1.18, brightness=-0.35)
        b.rect(0, 274, 1280, 172, fill=C_BLACK, name="Headline Band")
        b.line(0, 274, 1280, 274, color=C_WHITE, weight=4, name="Band Rule T")
        b.line(0, 446, 1280, 446, color=C_WHITE, weight=4, name="Band Rule B")
        b.text(640, 394, args.headline or "WHY IT WORKS", size=106, color=C_WHITE, font=F_BOLD, align="center", name="Collage Headline")
    else:
        n = max(3, min(5, len(imgs)))
        gap = 12
        pad_x = 34
        pw = (1280 - 2 * pad_x - gap * (n - 1)) / n
        for i in range(n):
            px = pad_x + i * (pw + gap)
            b.rect(px - 3, 62, pw + 6, 596, fill=C_WHITE, name=f"Poster Border {i+1}")
            b.rect(px, 65, pw, 48, fill=C_WHITE, name=f"Poster Head {i+1}")
            hdr = headers[i] if i < len(headers) else f"0{i+1}"
            b.text(px + pw / 2, 99, hdr, size=22, color=C_BLACK, font=F_BOLD, align="center", name=f"Poster Text {i+1}")
            b.place_bw_media(imgs[i], px, 113, pw, 542, temp_dir, contrast=1.28)
    b.zzz_hud_marks(fg=C_WHITE, tl="POSTER STRIP", tr=f"{len(imgs)} PANELS", bl="ZZZ-BW", br="2026")
    return b


def tpl_zzz_sidebar_venn(args, _icon_dir, temp_dir):
    b = TppoThumbBuilder(os.path.basename(args.out), bg=C_BLACK)
    if args.mode == "venn":
        b.zzz_hud_marks(fg=C_WHITE, tl="SYSTEM", tr="VENN", bl="ZZZ-BW", br="3 PILLARS")
        labels = [s.strip() for s in args.labels.split("|") if s.strip()]
        while len(labels) < 3:
            labels.append("PILLAR")
        circles = [(516, 290, 178), (764, 290, 178), (640, 468, 178)]
        for i, (cx, cy, r) in enumerate(circles):
            b.circle(cx, cy, r, fill=None, stroke_color=C_WHITE, stroke_w=5, name=f"Venn Circle {i+1}")
        label_pos = [(460, 260), (820, 260), (640, 520)]
        for i, ((lx, ly), lbl) in enumerate(zip(label_pos, labels[:3])):
            b.text(lx, ly, lbl, size=34, color=C_WHITE, font=F_BOLD, align="center", name=f"Venn Label {i+1}")
    else:
        # High-contrast vertical sidebar rail + rule-of-thirds overlay over monochrome image
        b.rect(0, 0, 82, 720, fill=C_WHITE, name="ZZZ Side Rail")
        b.text(42, 360, args.rail or "1. EDGES", size=34, color=C_BLACK, font=F_BOLD, align="center", orientation="vertical", name="Rail Label")
        if args.image:
            b.place_bw_media(args.image, 82, 0, 1198, 720, temp_dir, contrast=1.26)
        if args.grid:
            for gx in (82 + 399, 82 + 798):
                b.line(gx, 0, gx, 720, color=C_WHITE, weight=2, name="Third V")
            for gy in (240, 480):
                b.line(82, gy, 1280, gy, color=C_WHITE, weight=2, name="Third H")
        b.zzz_hud_marks(fg=C_WHITE, tl="", tr="COMPOSITION", bl="", br="RULE OF 3RDS")
    return b


def main():
    p = argparse.ArgumentParser(description="Build strictly B&W @tppo-style .psd + .png thumbnails from the 3 target folders")
    sub = p.add_subparsers(dest="template", required=True)

    def add_common(sp, default_bg=C_WHITE):
        sp.add_argument("--out", required=True)
        sp.add_argument("--bg", default=default_bg)
        sp.add_argument("--no-png", action="store_true")

    # Folder 1: Mika Pikazo
    sp = sub.add_parser("mika-chapter")
    add_common(sp, C_WHITE)
    sp.add_argument("--lines", required=True)
    sp.add_argument("--top-left", default="")
    sp.add_argument("--bottom-left", default="")
    sp.add_argument("--pill", default="")
    sp.add_argument("--icon", default="")

    sp = sub.add_parser("mika-quad-pill")
    add_common(sp, C_BLACK)
    sp.add_argument("--images", required=True)
    sp.add_argument("--pill", required=True)

    sp = sub.add_parser("mika-window-compare")
    add_common(sp, C_WHITE)
    sp.add_argument("--mode", choices=["vs", "pip"], default="vs")
    sp.add_argument("--img1", required=True)
    sp.add_argument("--img2", required=True)
    sp.add_argument("--title1", default="Before")
    sp.add_argument("--title2", default="After")
    sp.add_argument("--label", default="")
    sp.add_argument("--icon", default="")

    sp = sub.add_parser("mika-callout-notes")
    add_common(sp, C_BLACK)
    sp.add_argument("--bg-img", required=True)
    sp.add_argument("--inset-img", default="")
    sp.add_argument("--notes", required=True)

    # Folder 2: POV Tutorial
    sp = sub.add_parser("pov-title-ghost")
    add_common(sp, C_WHITE)
    sp.add_argument("--title", required=True)
    sp.add_argument("--size", type=float, default=118)
    sp.add_argument("--kicker", default="")
    sp.add_argument("--part", default="")
    sp.add_argument("--bg-img", default="")

    sp = sub.add_parser("pov-card-columns")
    add_common(sp, C_WHITE)
    sp.add_argument("--pills", required=True)
    sp.add_argument("--titles", required=True)
    sp.add_argument("--images", required=True)

    sp = sub.add_parser("pov-framed-quote")
    add_common(sp, C_WHITE)
    sp.add_argument("--mode", choices=["quote", "split-wrap"], default="quote")
    sp.add_argument("--images", required=True)
    sp.add_argument("--quote", default="")
    sp.add_argument("--side-label", default="")
    sp.add_argument("--left-top", default="")
    sp.add_argument("--left-bot", default="")
    sp.add_argument("--right-top", default="")
    sp.add_argument("--right-bot", default="")

    sp = sub.add_parser("pov-study-formula")
    add_common(sp, C_MATTE)
    sp.add_argument("--top-left", default="study")
    sp.add_argument("--timer", default="")
    sp.add_argument("--img1", required=True)
    sp.add_argument("--img2", required=True)
    sp.add_argument("--tag1", default="before")
    sp.add_argument("--tag2", default="after")
    sp.add_argument("--formula", default="")

    # Folder 3: Why ZZZ
    sp = sub.add_parser("zzz-hud-window")
    add_common(sp, C_WHITE)
    sp.add_argument("--header", required=True)
    sp.add_argument("--image", required=True)
    sp.add_argument("--top-left", default="")
    sp.add_argument("--tab", default="")

    sp = sub.add_parser("zzz-chapter-block")
    add_common(sp, C_BLACK)
    sp.add_argument("--title", required=True)
    sp.add_argument("--size", type=float, default=136)
    sp.add_argument("--badge", default="")

    sp = sub.add_parser("zzz-poster-strip")
    add_common(sp, C_BLACK)
    sp.add_argument("--mode", choices=["strip", "collage"], default="strip")
    sp.add_argument("--images", required=True)
    sp.add_argument("--headers", default="")
    sp.add_argument("--headline", default="")

    sp = sub.add_parser("zzz-sidebar-venn")
    add_common(sp, C_BLACK)
    sp.add_argument("--mode", choices=["rail", "venn"], default="venn")
    sp.add_argument("--labels", default="Speed|Clean|1-Click")
    sp.add_argument("--rail", default="1. EDGES")
    sp.add_argument("--image", default="")
    sp.add_argument("--grid", action="store_true")

    args = p.parse_args()
    out_dir = os.path.dirname(os.path.abspath(args.out))
    icon_dir = os.path.join(out_dir, "_simpleicons")

    with tempfile.TemporaryDirectory(prefix="tppo_bw_thumb_") as tmp:
        fn = {
            "mika-chapter": tpl_mika_chapter,
            "mika-quad-pill": tpl_mika_quad_pill,
            "mika-window-compare": tpl_mika_window_compare,
            "mika-callout-notes": tpl_mika_callout_notes,
            "pov-title-ghost": tpl_pov_title_ghost,
            "pov-card-columns": tpl_pov_card_columns,
            "pov-framed-quote": tpl_pov_framed_quote,
            "pov-study-formula": tpl_pov_study_formula,
            "zzz-hud-window": tpl_zzz_hud_window,
            "zzz-chapter-block": tpl_zzz_chapter_block,
            "zzz-poster-strip": tpl_zzz_poster_strip,
            "zzz-sidebar-venn": tpl_zzz_sidebar_venn,
        }[args.template]
        b = fn(args, icon_dir, tmp)
        res = b.build(args.out, export_png=not args.no_png)
        print(json.dumps(res))


if __name__ == "__main__":
    main()
