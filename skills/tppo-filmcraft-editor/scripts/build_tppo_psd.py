#!/usr/bin/env python3
"""
build_tppo_psd.py — Pure Black & White Exact 1:1 tppo Reference PSD Builder (photocraft-cli).

Creates editable multi-layer .psd files (live AllRoundGothic Type layers, vector Shape
layers, and embedded SmartObject media/icons) ready to drop directly onto a FilmCraft
timeline.

HARD CONSTRAINTS:
  - STRICTLY PURE BLACK (#000000) & WHITE (#FFFFFF) by default!
    No fancy colors, no blue, no red, no orange — user does their own color tweaks on
    the live editable PhotoCraft layers. (Optional --accent #RRGGBB is only accepted if
    explicitly requested.)
  - EXACT 1:1 structural copies of /home/lucius-coder/Videos/tppo/ reference frames:
      * step-corner     -> flush top-left borderless black card, radii [0,0,16,0]
      * corner-badge    -> flush bottom-left borderless black card, radii [0,16,0,0]
      * window-frame    -> thin left vertical rail + pure white bar with × ONLY
                           (supports optional --image2 dual window & --player-bar)
      * step-tracker    -> darkened bg screenshot + 5 circles on horizontal white line,
                           NO top/bottom divider lines, NO right footer
      * stacked-hero    -> pure black canvas, ultra-tight centered ALL-CAPS lines,
                           NO hairlines, NO kicker boxes, NO footers
      * arrow-poster    -> solid #000000 or #FFFFFF canvas, tiny top -> vertical arrow ->
                           giant headline -> subtitle -> vertical arrow -> tiny bottom
      * editorial-grid  -> outlined top-left box, right title, edge-to-edge 1px rules,
                           numbered 01/02/03 media frames, tiny bottom-right index
      * three-col-split -> 3 columns divided by 1px vertical white lines
      * pill-banner     -> centered borderless solid black rounded capsule
"""
import argparse
import glob
import json
import os
import re
import struct
import subprocess
import tempfile

BLACK = "#000000"
WHITE = "#FFFFFF"

F_BOLD = "AllRoundGothic-Bold"
F_DEMI = "AllRoundGothic-Demi"
F_MED  = "AllRoundGothic-Medium"
F_BOOK = "AllRoundGothic-Book"

HEX_RE = re.compile(r"^#[0-9A-Fa-f]{6}$")


def norm_hex(c):
    if c is None:
        return None
    s = str(c).strip()
    if s.lower() == "transparent":
        return "transparent"
    if not HEX_RE.match(s):
        raise ValueError(f"Invalid hex color: {c!r} (expected #RRGGBB)")
    return s.upper()


class PaletteGuard:
    """Strict pure Black & White (#000000, #FFFFFF) by default."""

    def __init__(self, accent=None):
        if accent is None or str(accent).strip().lower() in ("none", "bw", "b&w", ""):
            self.accent = None
            self.allowed = {BLACK, WHITE}
        else:
            acc = norm_hex(accent)
            self.accent = acc
            self.allowed = {BLACK, WHITE, acc}

    def check(self, color, context=""):
        if color is None:
            return None
        c = norm_hex(color)
        if c == "transparent":
            return c
        if c not in self.allowed:
            raise ValueError(
                f"Palette violation in {context or 'layer'}: "
                f"{c} is not in allowed palette {sorted(self.allowed)}"
            )
        return c


class PsdBuilder:
    def __init__(self, width, height, background, name, palette: PaletteGuard):
        self.w = int(width)
        self.h = int(height)
        self.sx = self.w / 1280.0
        self.sy = self.h / 720.0
        self.s = min(self.sx, self.sy)
        self.palette = palette
        bg = "transparent" if background == "transparent" else palette.check(background, "canvas background")
        self.new_doc = {
            "width": self.w,
            "height": self.h,
            "background": bg,
            "name": name,
        }
        self.cmds = []

    def X(self, v): return round(v * self.sx, 2)
    def Y(self, v): return round(v * self.sy, 2)
    def S(self, v): return round(v * self.s, 2)

    def add(self, cmd_id, params):
        self.cmds.append((cmd_id, params))

    def shape_rect(self, x, y, w, h, fill=None, stroke_color=None, stroke_w=0, radii=None, name="Shape"):
        is_rounded = radii is not None and (
            (isinstance(radii, (int, float)) and radii > 0) or
            (isinstance(radii, (list, tuple)) and any(r > 0 for r in radii))
        )
        p = {
            "kind": "roundedRect" if is_rounded else "rect",
            "rect": [self.X(x), self.Y(y), self.X(w), self.Y(h)],
            "fill": self.palette.check(fill, name) if fill else None,
            "stroke": (
                {"width": max(1, self.S(stroke_w)), "color": self.palette.check(stroke_color, name)}
                if stroke_color and stroke_w > 0 else None
            ),
            "name": name,
        }
        if is_rounded:
            if isinstance(radii, (list, tuple)):
                p["radii"] = [self.S(r) for r in radii]
            else:
                p["radii"] = self.S(radii)
        self.add("shape.create", p)

    def shape_circle(self, cx, cy, r, fill=None, stroke_color=None, stroke_w=0, name="Circle"):
        self.add("shape.create", {
            "kind": "ellipse",
            "rect": [self.X(cx - r), self.Y(cy - r), self.X(2 * r), self.Y(2 * r)],
            "fill": self.palette.check(fill, name) if fill else None,
            "stroke": (
                {"width": max(1, self.S(stroke_w)), "color": self.palette.check(stroke_color, name)}
                if stroke_color and stroke_w > 0 else None
            ),
            "name": name,
        })

    def shape_line(self, x1, y1, x2, y2, color=WHITE, weight=2, arrow_end=False, arrow_start=False, name="Line"):
        c = self.palette.check(color, name)
        w = max(1, self.S(weight))
        p = {
            "kind": "line",
            "from": [self.X(x1), self.Y(y1)],
            "to": [self.X(x2), self.Y(y2)],
            "weight": w,
            "fill": c,
            "stroke": {"width": w, "color": c},
            "name": name,
        }
        if arrow_end:
            p["arrowEnd"] = True
            p["arrowWidth"] = self.S(12)
            p["arrowLength"] = self.S(14)
        if arrow_start:
            p["arrowStart"] = True
            p["arrowWidth"] = self.S(12)
            p["arrowLength"] = self.S(14)
        self.add("shape.create", p)

    def text(self, x, y, content, size=48, color=WHITE, font=F_BOLD, align="left", orientation="horizontal", name="Text"):
        self.add("type.create", {
            "x": self.X(x),
            "y": self.Y(y),
            "text": content,
            "size": self.S(size),
            "color": self.palette.check(color, name),
            "font": font,
            "align": align,
            "orientation": orientation,
            "name": name,
        })

    def place_image(self, image_path, x, y, w, h, desaturate=False, brightness=0.0, contrast=1.0, temp_dir=None, name="Media"):
        if not os.path.isfile(image_path):
            raise FileNotFoundError(f"Image not found: {image_path}")
        tw, th = max(2, int(round(self.X(w)))), max(2, int(round(self.Y(h))))
        vf = f"scale={tw}:{th}:force_original_aspect_ratio=increase,crop={tw}:{th}"
        if desaturate:
            vf += f",format=gray,eq=brightness={brightness}:contrast={contrast}"
        out_img = os.path.join(temp_dir, f"prep_{len(self.cmds)}.png")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", image_path, "-vf", vf, out_img], check=True)
        cx = self.X(x + w / 2.0)
        cy = self.Y(y + h / 2.0)
        self.add("file.placeEmbedded", {
            "path": out_img,
            "center": [cx, cy],
            "scale": 100.0,
            "fit": False,
            "smartObject": True,
        })

    def place_icon(self, icon_path, cx, cy, size, temp_dir=None):
        if not icon_path or not os.path.isfile(icon_path):
            raise FileNotFoundError(f"Icon not found: {icon_path}")
        px = max(2, int(round(self.S(size))))
        out_img = os.path.join(temp_dir, f"icon_{len(self.cmds)}.png")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", icon_path, "-vf", f"scale={px}:{px}", out_img], check=True)
        self.add("file.placeEmbedded", {
            "path": out_img,
            "center": [self.X(cx), self.Y(cy)],
            "scale": 100.0,
            "fit": False,
            "smartObject": True,
        })

    def build(self, out_psd):
        if not out_psd.lower().endswith(".psd"):
            raise ValueError(f"Output MUST be a .psd file (got {out_psd!r}). Never use PNGs on the timeline.")
        os.makedirs(os.path.dirname(os.path.abspath(out_psd)), exist_ok=True)
        argv = ["photocraft-cli", "run", "--new", json.dumps(self.new_doc)]
        for cid, params in self.cmds:
            argv.extend(["--cmd", cid, "--params", json.dumps(params)])
        argv.extend(["--out", out_psd])
        res = subprocess.run(argv, capture_output=True, text=True)
        if res.returncode != 0:
            raise RuntimeError(f"photocraft-cli failed:\nSTDOUT: {res.stdout}\nSTDERR: {res.stderr}")
        return out_psd


_TTF_CACHE = {}


def _ttf_text_width(ttf_path, text, size_pt):
    if ttf_path not in _TTF_CACHE:
        with open(ttf_path, "rb") as f:
            data = f.read()
        num_tables = struct.unpack(">H", data[4:6])[0]
        tables = {}
        for i in range(num_tables):
            tag, _, offset, length = struct.unpack(">4sIII", data[12 + i * 16 : 28 + i * 16])
            tables[tag.decode("latin1")] = (offset, length)
        upm = struct.unpack(">H", data[tables["head"][0] + 18 : tables["head"][0] + 20])[0]
        num_hmetrics = struct.unpack(">H", data[tables["hhea"][0] + 34 : tables["hhea"][0] + 36])[0]
        hmtx_off = tables["hmtx"][0]
        advances = [struct.unpack(">H", data[hmtx_off + i * 4 : hmtx_off + i * 4 + 2])[0] for i in range(num_hmetrics)]
        cmap_off = tables["cmap"][0]
        n_enc = struct.unpack(">H", data[cmap_off + 2 : cmap_off + 4])[0]
        sub_off = None
        for i in range(n_enc):
            pid, _, soff = struct.unpack(">HHI", data[cmap_off + 4 + i * 8 : cmap_off + 12 + i * 8])
            if struct.unpack(">H", data[cmap_off + soff : cmap_off + soff + 2])[0] == 4 and (pid == 3 or pid == 0):
                sub_off = cmap_off + soff
                break
        seg_count = struct.unpack(">H", data[sub_off + 6 : sub_off + 8])[0] // 2
        end_codes = struct.unpack(f">{seg_count}H", data[sub_off + 14 : sub_off + 14 + seg_count * 2])
        start_codes = struct.unpack(f">{seg_count}H", data[sub_off + 16 + seg_count * 2 : sub_off + 16 + seg_count * 4])
        id_deltas = struct.unpack(f">{seg_count}h", data[sub_off + 16 + seg_count * 4 : sub_off + 16 + seg_count * 6])
        range_pos = sub_off + 16 + seg_count * 6
        id_ranges = struct.unpack(f">{seg_count}H", data[range_pos : range_pos + seg_count * 2])
        _TTF_CACHE[ttf_path] = (data, upm, num_hmetrics, advances, seg_count, end_codes, start_codes, id_deltas, range_pos, id_ranges)
    data, upm, num_hmetrics, advances, seg_count, end_codes, start_codes, id_deltas, range_pos, id_ranges = _TTF_CACHE[ttf_path]
    total = 0
    for ch in text:
        cp = ord(ch)
        gid = 0
        for i in range(seg_count):
            if start_codes[i] <= cp <= end_codes[i]:
                if id_ranges[i] == 0:
                    gid = (cp + id_deltas[i]) & 0xFFFF
                else:
                    pos = range_pos + i * 2 + id_ranges[i] + (cp - start_codes[i]) * 2
                    g = struct.unpack(">H", data[pos : pos + 2])[0]
                    gid = (g + id_deltas[i]) & 0xFFFF if g else 0
                break
        total += advances[gid] if gid < num_hmetrics else advances[-1]
    return total * size_pt / upm


def approx_text_w(s, size_pt):
    matches = sorted(glob.glob(os.path.expanduser("~/.local/share/fonts/all-round-gothic/AllRoundGothic-Bold_*.ttf")))
    if matches:
        try:
            return _ttf_text_width(matches[0], s, size_pt)
        except Exception:
            pass
    w = 0.0
    for ch in s:
        if ch == " ":
            w += size_pt * 0.28
        elif ch in "I!.,:|":
            w += size_pt * 0.30
        elif ch in "MW":
            w += size_pt * 0.80
        else:
            w += size_pt * 0.64
    return w


def build_step_corner(args, pal, temp_dir):
    """Exact 1:1 copy of uploaded 'Step 2: SCRIPT & BRAINSTORM' & Scene-030-02/035-02."""
    b = PsdBuilder(args.width, args.height, "transparent", os.path.basename(args.out), pal)
    parts = [p for p in args.title.split("|") if p]
    full_text = "".join(parts)
    icon_pad = 64 if args.icon else 0
    box_w = max(320, min(960, approx_text_w(full_text, 38) + 64 + icon_pad))
    b.shape_rect(0, 0, box_w, 102, fill=BLACK, stroke_color=None, radii=[0, 0, 16, 0], name="Step Corner BG")
    b.text(26, 33, args.label, size=17, color=WHITE, font=F_DEMI, name="Step Label")
    if len(parts) == 2:
        p1, p2 = parts[0], parts[1]
        b.text(26, 79, p1.rstrip(), size=38, color=WHITE, font=F_BOLD, name="Title Part 1")
        p2_x = 26 + approx_text_w(p1.rstrip() + " ", 38) + 2
        b.text(p2_x, 79, p2.lstrip(), size=38, color=WHITE, font=F_BOLD, name="Title Part 2 (Recolor Here)")
    else:
        b.text(26, 79, full_text, size=38, color=WHITE, font=F_BOLD, name="Title")
    if args.icon:
        b.place_icon(args.icon, box_w - 40, 56, 40, temp_dir=temp_dir)
    return b


def build_step_corner_br(args, pal, temp_dir):
    """Exact bottom-right mirror of step-corner, radii [16,0,0,0]."""
    b = PsdBuilder(args.width, args.height, "transparent", os.path.basename(args.out), pal)
    parts = [p for p in args.title.split("|") if p]
    full_text = "".join(parts)
    font_sz = 32
    icon_pad = 62 if args.icon else 0
    title_w = approx_text_w(full_text, font_sz)
    label_w = approx_text_w(args.label, 16)
    box_w = max(340, min(720, max(title_w, label_w) + 64 + icon_pad))
    box_h = 96
    bx = 1280 - box_w
    by = 720 - box_h
    b.shape_rect(bx, by, box_w, box_h, fill=BLACK, stroke_color=None, radii=[16, 0, 0, 0], name="Sub Corner BG")
    b.text(bx + 26, by + 31, args.label, size=16, color=WHITE, font=F_DEMI, name="Step Label")
    if len(parts) == 2:
        p1, p2 = parts[0], parts[1]
        b.text(bx + 26, by + 73, p1.rstrip(), size=font_sz, color=WHITE, font=F_BOLD, name="Title Part 1")
        p2_x = bx + 26 + approx_text_w(p1.rstrip() + " ", font_sz) + 2
        b.text(p2_x, by + 73, p2.lstrip(), size=font_sz, color=WHITE, font=F_BOLD, name="Title Part 2 (Recolor Here)")
    else:
        b.text(bx + 26, by + 73, full_text, size=font_sz, color=WHITE, font=F_BOLD, name="Title")
    if args.icon:
        b.place_icon(args.icon, 1280 - 38, by + 50, 36, temp_dir=temp_dir)
    return b


def build_corner_badge(args, pal, temp_dir):
    """Exact 1:1 copy of Scene-070-02 lower-left flush borderless card."""
    b = PsdBuilder(args.width, args.height, "transparent", os.path.basename(args.out), pal)
    icon_pad = 66 if args.icon else 0
    box_w = max(320, min(860, max(approx_text_w(args.kicker, 17), approx_text_w(args.headline, 38)) + 60 + icon_pad))
    b.shape_rect(0, 720 - 102, box_w, 102, fill=BLACK, stroke_color=None, radii=[0, 16, 0, 0], name="Corner Badge BG")
    b.text(26, 650, args.kicker, size=17, color=WHITE, font=F_DEMI, name="Badge Kicker")
    b.text(26, 696, args.headline, size=38, color=WHITE, font=F_BOLD, name="Badge Headline")
    if args.icon:
        b.place_icon(args.icon, box_w - 42, 669, 44, temp_dir=temp_dir)
    return b


def _draw_clean_window(b, x, y, w, h, img_path, temp_dir, player_bar=False, desaturate=True, idx=1):
    bar_h = 28
    foot_h = 28 if player_bar else 0
    img_h = h - bar_h - foot_h
    # Outer white chrome box
    b.shape_rect(x, y, w, h, fill=WHITE, stroke_color=None, name=f"Window {idx} Frame")
    # Embedded screenshot/meme
    b.place_image(img_path, x + 2, y + bar_h, w - 4, img_h, desaturate=desaturate, contrast=1.08, temp_dir=temp_dir, name=f"Window {idx} Media")
    # Clean white top bar — ONLY thin × on far right (Scene-040-02 exact)
    b.shape_rect(x, y, w, bar_h, fill=WHITE, name=f"Window {idx} Top Bar")
    b.shape_line(x + w - 22, y + 7, x + w - 8, y + 21, BLACK, 1.8, name=f"Window {idx} Close X1")
    b.shape_line(x + w - 8, y + 7, x + w - 22, y + 21, BLACK, 1.8, name=f"Window {idx} Close X2")
    # Optional Scene-085-02 clean bottom player scrub bar
    if player_bar:
        py = y + bar_h + img_h
        b.shape_rect(x, py, w, foot_h, fill=WHITE, name=f"Window {idx} Player Bar")
        b.shape_line(x, py, x + w, py, BLACK, 1.5, name=f"Window {idx} Player Rule")
        # Pause icon ||
        b.shape_rect(x + 12, py + 7, 4, 14, fill=BLACK, name=f"Window {idx} Pause 1")
        b.shape_rect(x + 19, py + 7, 4, 14, fill=BLACK, name=f"Window {idx} Pause 2")
        # Scrub line + hollow circle playhead
        b.shape_line(x + 38, py + 14, x + w - 18, py + 14, BLACK, 1.5, name=f"Window {idx} Scrub Track")
        knob_x = x + 38 + (w - 56) * 0.28
        b.shape_circle(knob_x, py + 14, 5, fill=WHITE, stroke_color=BLACK, stroke_w=1.5, name=f"Window {idx} Playhead")


def build_window_frame(args, pal, temp_dir):
    """Exact 1:1 copy of Scene-040-02 (single or dual side-by-side) & Scene-085-02 player bar."""
    b = PsdBuilder(args.width, args.height, BLACK, os.path.basename(args.out), pal)
    # Thin left vertical rail
    b.shape_line(46, 0, 46, 720, WHITE, 1.2, name="Vertical Rail Line")
    if args.rail_top:
        b.text(28, 108, args.rail_top, size=10, color=WHITE, font=F_BOOK, align="center", orientation="vertical", name="Rail Top")
    b.text(28, 360, args.rail or "SHOWCASE", size=19, color=WHITE, font=F_BOLD, align="center", orientation="vertical", name="Rail Title")
    if args.rail_bottom:
        b.text(28, 612, args.rail_bottom, size=10, color=WHITE, font=F_BOOK, align="center", orientation="vertical", name="Rail Bottom")

    if args.image2:
        # Dual side-by-side clean windows (exact Scene-040-02 composition)
        _draw_clean_window(b, 82, 118, 560, 484, args.image, temp_dir, player_bar=args.player_bar, desaturate=args.desaturate_media, idx=1)
        _draw_clean_window(b, 682, 118, 560, 484, args.image2, temp_dir, player_bar=args.player_bar, desaturate=args.desaturate_media, idx=2)
    else:
        _draw_clean_window(b, 92, 68, 1136, 584, args.image, temp_dir, player_bar=args.player_bar, desaturate=args.desaturate_media, idx=1)
    return b


def build_step_tracker(args, pal, temp_dir):
    """Exact 1:1 copy of Scene-008-02 & Scene-012-02 (no top/bottom divider lines, real darkened bg)."""
    b = PsdBuilder(args.width, args.height, BLACK, os.path.basename(args.out), pal)
    if args.bg_image:
        b.place_image(args.bg_image, 0, 0, 1280, 720, desaturate=True, brightness=-0.58, contrast=1.1, temp_dir=temp_dir, name="Darkened Background")

    labels = [s.strip() for s in args.steps.split("|") if s.strip()]
    n = len(labels)
    active = int(args.active)
    b.text(42, 42, args.top_label or f"{active}. {labels[active-1]}", size=14, color=WHITE, font=F_BOLD, name="Top Left Step Header")

    span_left, span_right = 335, 945
    xs = [640] if n == 1 else [span_left + i * (span_right - span_left) / (n - 1) for i in range(n)]
    cy = 345
    if n > 1:
        b.shape_line(xs[0], cy, xs[-1], cy, WHITE, 3.5, name="Step Connector Line")

    for i, lbl in enumerate(labels):
        idx = i + 1
        cx = xs[i]
        is_active = (idx == active)
        r = 30
        if is_active:
            b.shape_circle(cx, cy, r, fill=BLACK, stroke_color=WHITE, stroke_w=4, name=f"Step {idx} Active Circle")
            b.text(cx, cy + 11, str(idx), size=31, color=WHITE, font=F_BOLD, align="center", name=f"Step {idx} Num")
        else:
            b.shape_circle(cx, cy, r, fill=WHITE, stroke_color=None, name=f"Step {idx} Circle")
            b.text(cx, cy + 11, str(idx), size=31, color=BLACK, font=F_BOLD, align="center", name=f"Step {idx} Num")
        b.text(cx, cy + 56, lbl, size=14, color=WHITE, font=F_BOLD, align="center", name=f"Step {idx} Label")

    if args.footer:
        lines = args.footer.split("|")
        b.text(42, 668, lines[0].strip(), size=13, color=WHITE, font=F_BOLD, name="Footer Line 1")
        if len(lines) > 1:
            b.text(42, 686, lines[1].strip(), size=13, color=WHITE, font=F_BOOK, name="Footer Line 2")
    return b


def build_stacked_hero(args, pal, temp_dir):
    """Exact 1:1 copy of Scene-025-02 (pure black, zero hairlines/boxes/footers)."""
    b = PsdBuilder(args.width, args.height, BLACK, os.path.basename(args.out), pal)
    lines = [ln.strip() for ln in args.lines.split("|") if ln.strip()]
    n = len(lines)
    size = 128 if n <= 4 else 104
    step = 114 if n <= 4 else 94
    y_center_shift = 42 if args.icon and args.icon_pos == "top" else (-36 if args.icon and args.icon_pos == "bottom" else 0)
    start_y = (360 + y_center_shift) - ((n - 1) * step) / 2.0 + size * 0.34
    for i, ln in enumerate(lines):
        b.text(640, start_y + i * step, ln, size=size, color=WHITE, font=F_BOLD, align="center", name=f"Hero Line {i+1}")
    if args.icon:
        iy = 86 if args.icon_pos == "top" else 632
        b.place_icon(args.icon, 640, iy, 68, temp_dir=temp_dir)
    return b


def build_arrow_poster(args, pal, temp_dir):
    """Exact 1:1 copy of Scene-060-02 (no pills, no boxes — just arrows & crisp hierarchy)."""
    bg = pal.check(args.bg, "poster bg") if args.bg else BLACK
    fg = BLACK if bg == WHITE else WHITE
    b = PsdBuilder(args.width, args.height, bg, os.path.basename(args.out), pal)
    if args.icon:
        b.place_icon(args.icon, 640, 72, 54, temp_dir=temp_dir)
    if args.top:
        b.text(640, 128, args.top, size=15, color=fg, font=F_DEMI, align="center", name="Top Annotation")
        b.shape_line(640, 148, 640, 232, color=fg, weight=2, arrow_end=True, name="Top Down Arrow")
    b.text(640, 388, args.headline, size=args.size, color=fg, font=F_BOLD, align="center", name="Poster Headline")
    if args.subtitle:
        b.text(640, 464, args.subtitle, size=34, color=fg, font=F_BOOK, align="center", name="Poster Subtitle")
    if args.bottom:
        b.shape_line(640, 588, 640, 496, color=fg, weight=2, arrow_end=True, name="Bottom Up Arrow")
        b.text(640, 624, args.bottom, size=15, color=fg, font=F_DEMI, align="center", name="Bottom Annotation")
    return b


def build_editorial_grid(args, pal, temp_dir):
    """Exact 1:1 copy of Scene-015-02 & Scene-020-02 (edge-to-edge 1px rules, numbered images)."""
    b = PsdBuilder(args.width, args.height, BLACK, os.path.basename(args.out), pal)
    # Top-left tiny outlined box
    b.shape_rect(26, 30, 210, 28, fill=None, stroke_color=WHITE, stroke_w=1.2, name="Chapter Box")
    b.text(131, 49, args.kicker, size=11, color=WHITE, font=F_DEMI, align="center", name="Chapter Kicker")
    # Top-right bold title
    b.text(1254, 88, args.title, size=62, color=WHITE, font=F_BOLD, align="right", name="Grid Title")
    # Edge-to-edge 1px horizontal rules
    b.shape_line(0, 118, 1280, 118, WHITE, 1.2, name="Top Edge Rule")
    b.shape_line(0, 602, 1280, 602, WHITE, 1.2, name="Bottom Edge Rule")

    imgs = [p for p in args.images.split("|") if p]
    n = len(imgs)
    gap = 46
    margin = 48
    cell_w = (1280 - 2 * margin - gap * (n - 1)) / n
    for i, path in enumerate(imgs):
        ix = margin + i * (cell_w + gap)
        b.text(ix - 22, 162, f"{i+1:02d}", size=13, color=WHITE, font=F_BOLD, name=f"Item {i+1} Number")
        b.place_image(path, ix, 148, cell_w, 424, desaturate=args.desaturate_media, contrast=1.1, temp_dir=temp_dir, name=f"Item {i+1} Image")

    if args.footer_right:
        b.text(1254, 650, args.footer_right, size=13, color=WHITE, font=F_DEMI, align="right", name="Index Caption")
    return b


def build_three_col_split(args, pal, temp_dir):
    """Exact 1:1 copy of Scene-055-02 (3 columns split by two 1px vertical white lines)."""
    b = PsdBuilder(args.width, args.height, BLACK, os.path.basename(args.out), pal)
    imgs = args.images.split("|")
    titles = args.titles.split("|")
    subs = args.subs.split("|")
    cw = 1280 / 3.0
    for i in range(3):
        cx = i * cw
        b.place_image(imgs[i], cx + 10, 48, cw - 20, 490, desaturate=args.desaturate_media, contrast=1.1, temp_dir=temp_dir, name=f"Col {i+1} Media")
        b.text(cx + cw / 2, 608, titles[i], size=40, color=WHITE, font=F_BOLD, align="center", name=f"Col {i+1} Title")
        b.text(cx + cw / 2, 644, subs[i], size=13, color=WHITE, font=F_BOOK, align="center", name=f"Col {i+1} Sub")
    b.shape_line(426, 20, 426, 680, WHITE, 1.5, name="Divider 1")
    b.shape_line(853, 20, 853, 680, WHITE, 1.5, name="Divider 2")
    return b


def build_pill_banner(args, pal, temp_dir):
    """Exact 1:1 copy of Scene-045-02 (solid black borderless capsule pill)."""
    b = PsdBuilder(args.width, args.height, "transparent", os.path.basename(args.out), pal)
    bw = max(420, min(980, approx_text_w(args.text, 60) + 120 + (60 if args.icon else 0)))
    bx = (1280 - bw) / 2.0
    b.shape_rect(bx, 296, bw, 128, fill=BLACK, stroke_color=None, radii=64, name="Capsule Pill BG")
    tx = 640 + (26 if args.icon else 0)
    b.text(tx, 382, args.text, size=60, color=WHITE, font=F_BOLD, align="center", name="Capsule Text")
    if args.icon:
        b.place_icon(args.icon, bx + 68, 360, 52, temp_dir=temp_dir)
    return b


def main():
    p = argparse.ArgumentParser(description="Build exact pure Black & White tppo-reference PSDs via photocraft-cli")
    sub = p.add_subparsers(dest="template", required=True)

    def add_common(sp):
        sp.add_argument("--out", required=True)
        sp.add_argument("--width", type=int, default=1280)
        sp.add_argument("--height", type=int, default=720)
        sp.add_argument("--accent", default="none", help="Default 'none' = pure Black & White (#000000/#FFFFFF) ONLY")
        sp.add_argument("--desaturate-media", action="store_true", default=True)
        sp.add_argument("--icon", default="", help="Optional monochrome PNG icon path to embed as SmartObject")

    sp = sub.add_parser("step-corner")
    add_common(sp)
    sp.add_argument("--label", required=True, help="e.g. 'Step 1:'")
    sp.add_argument("--title", required=True, help="e.g. 'SELECT |ALL NODES' (pipe splits editable Type layers)")

    sp = sub.add_parser("step-corner-br")
    add_common(sp)
    sp.add_argument("--label", required=True, help="e.g. 'Secret Step (Pros Only):'")
    sp.add_argument("--title", required=True, help="e.g. 'PROS SUBSCRIBE |NOOBS SCROLL' (pipe splits editable Type layers)")

    sp = sub.add_parser("corner-badge")
    add_common(sp)
    sp.add_argument("--kicker", required=True)
    sp.add_argument("--headline", required=True)

    sp = sub.add_parser("window-frame")
    add_common(sp)
    sp.add_argument("--image", required=True)
    sp.add_argument("--image2", default="")
    sp.add_argument("--rail", default="SHOWCASE")
    sp.add_argument("--rail-top", default="")
    sp.add_argument("--rail-bottom", default="")
    sp.add_argument("--player-bar", action="store_true")

    sp = sub.add_parser("step-tracker")
    add_common(sp)
    sp.add_argument("--steps", required=True)
    sp.add_argument("--active", type=int, required=True)
    sp.add_argument("--top-label", default="")
    sp.add_argument("--footer", default="")
    sp.add_argument("--bg-image", default="")

    sp = sub.add_parser("stacked-hero")
    add_common(sp)
    sp.add_argument("--lines", required=True)
    sp.add_argument("--icon-pos", choices=["top", "bottom"], default="top")

    sp = sub.add_parser("arrow-poster")
    add_common(sp)
    sp.add_argument("--headline", required=True)
    sp.add_argument("--size", type=float, default=136)
    sp.add_argument("--bg", default="#000000")
    sp.add_argument("--top", default="")
    sp.add_argument("--subtitle", default="")
    sp.add_argument("--bottom", default="")

    sp = sub.add_parser("editorial-grid")
    add_common(sp)
    sp.add_argument("--kicker", required=True)
    sp.add_argument("--title", required=True)
    sp.add_argument("--images", required=True)
    sp.add_argument("--footer-right", default="")

    sp = sub.add_parser("three-col-split")
    add_common(sp)
    sp.add_argument("--images", required=True)
    sp.add_argument("--titles", required=True)
    sp.add_argument("--subs", required=True)

    sp = sub.add_parser("pill-banner")
    add_common(sp)
    sp.add_argument("--text", required=True)

    args = p.parse_args()
    pal = PaletteGuard(args.accent)

    with tempfile.TemporaryDirectory(prefix="tppo_bw_psd_") as tmp:
        fn = {
            "step-corner": lambda: build_step_corner(args, pal, tmp),
            "step-corner-br": lambda: build_step_corner_br(args, pal, tmp),
            "corner-badge": lambda: build_corner_badge(args, pal, tmp),
            "window-frame": lambda: build_window_frame(args, pal, tmp),
            "step-tracker": lambda: build_step_tracker(args, pal, tmp),
            "stacked-hero": lambda: build_stacked_hero(args, pal, tmp),
            "arrow-poster": lambda: build_arrow_poster(args, pal, tmp),
            "editorial-grid": lambda: build_editorial_grid(args, pal, tmp),
            "three-col-split": lambda: build_three_col_split(args, pal, tmp),
            "pill-banner": lambda: build_pill_banner(args, pal, tmp),
        }[args.template]
        b = fn()
        out = b.build(args.out)
        print(json.dumps({"ok": True, "psd": out, "palette": sorted(pal.allowed), "layers": len(b.cmds)}))


if __name__ == "__main__":
    main()
