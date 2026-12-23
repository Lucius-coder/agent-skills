#!/usr/bin/env python3
"""
build_dacctal_bw_thumb.py — Strictly Pure Black & White @dacctal-style Thumbnail Builder.

Builds multi-layer editable 1280x720 .psd files (via photocraft-cli) + .png exports
for any of the 5 @dacctal high-CTR archetypes, using AllRoundGothic typography and
monochrome icons from https://simpleicons.org/.

HARD CONSTRAINT:
  - STRICTLY MONOCHROME BLACK & WHITE ONLY (R == G == B on every hex color, ZERO hue!).
  - Embedded screenshots/photos are desaturated via FFmpeg (format=gray).
  - Final rendered PNG is verified pixel-by-pixel for zero chroma (max(R,G,B) - min(R,G,B) <= 1).
"""
import argparse
import json
import os
import re
import subprocess
import tempfile
import urllib.request

# Strict Achromatic Black & White Value Palette (R == G == B EVERYWHERE — ZERO COLOR!)
C_BLACK   = "#000000"
C_DARK    = "#0B0B0B"
C_WHITE   = "#FFFFFF"
C_LIGHT   = "#DCDCDC"
C_MID_L   = "#BDBDBD"
C_MID     = "#7A7A7A"
C_BORDER  = "#4A4A4A"
C_PANEL   = "#161616"
C_WELL    = "#0E0E0E"

RINGS_DARK = ["#111111", "#1B1B1B", "#262626", "#333333"]
RINGS_EDGE = ["#141414", "#202020", "#2E2E2E", "#3E3E3E"]

F_BOLD  = "AllRoundGothic-Bold"
F_OBLIQ = "AllRoundGothic-BoldOblique"
F_DEMI  = "AllRoundGothic-Demi"

HEX_RE = re.compile(r"^#([0-9A-Fa-f]{2})([0-9A-Fa-f]{2})([0-9A-Fa-f]{2})$")


def check_monochrome(color, context=""):
    """Hard-reject ANY non-grayscale color (must have R == G == B)."""
    if color is None:
        return None
    s = str(color).strip().upper()
    m = HEX_RE.match(s)
    if not m:
        raise ValueError(f"Invalid hex color in {context}: {color!r}")
    r, g, b = m.group(1), m.group(2), m.group(3)
    if not (r == g == b):
        raise ValueError(f"MONOCHROME VIOLATION in {context}: {s} has chroma! Strictly Black & White (R==G==B) ONLY.")
    return s


def fetch_simple_icon(slug, hex_color, icon_dir, size=400):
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
    """Mathematically verify 0 colored pixels across the entire rendered PNG."""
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
        raise RuntimeError(f"Chroma detected in {png_path}: max channel diff = {max_diff} (expected <= 1)")
    return max_diff


class BwThumbBuilder:
    def __init__(self, name, bg=C_BLACK):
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

    def star(self, cx, cy, r, sides=4, ratio=0.28, fill=C_WHITE, corner_r=6, name="Sparkle"):
        self.add("shape.create", {
            "kind": "star",
            "rect": [cx - r, cy - r, 2 * r, 2 * r],
            "sides": sides,
            "starRatio": ratio,
            "cornerRadius": corner_r,
            "fill": check_monochrome(fill, name),
            "stroke": None,
            "name": name,
        })

    def path_poly(self, pts, fill=None, stroke_color=None, stroke_w=0, stroke_join="miter", name="Polygon"):
        self.add("shape.create", {
            "kind": "path",
            "path": {"subpaths": [{"closed": True, "knots": pts}]},
            "fill": check_monochrome(fill, name) if fill else None,
            "stroke": (
                {"width": stroke_w, "color": check_monochrome(stroke_color, name), "join": stroke_join, "align": "outside"}
                if stroke_color and stroke_w > 0 else None
            ),
            "name": name,
        })

    def text(self, x, y, content, size=96, color=C_WHITE, font=F_BOLD, align="center", name="Text"):
        self.add("type.create", {
            "x": x, "y": y, "text": content, "size": size,
            "color": check_monochrome(color, name), "font": font, "align": align, "name": name,
        })

    def place_png(self, path, cx, cy, scale=100.0):
        self.add("file.placeEmbedded", {
            "path": path, "center": [cx, cy], "scale": scale, "fit": False, "smartObject": True,
        })

    def place_bw_media(self, img_path, cx, cy, w, h, temp_dir, contrast=1.30, brightness=0.0):
        if not os.path.isfile(img_path):
            raise FileNotFoundError(f"Media not found: {img_path}")
        out_img = os.path.join(temp_dir, f"bw_{len(self.cmds)}.png")
        vf = f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},format=gray,eq=contrast={contrast}:brightness={brightness}"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", img_path, "-vf", vf, out_img], check=True)
        self.place_png(out_img, cx, cy, 100.0)

    def rotate(self, deg):
        self.add("edit.transform", {"rotate": deg, "reference": "center"})

    def stroke_fx(self, size, color, position="outside", add=False):
        self.add("layer.layerStyle.stroke", {
            "size": size, "color": check_monochrome(color, "stroke_fx"),
            "position": position, "opacity": 100, "add": add,
        })

    def shadow_fx(self, distance=12, size=28, spread=12, opacity=80, angle=120):
        self.add("layer.layerStyle.dropShadow", {
            "enabled": True, "color": C_BLACK, "opacity": opacity, "angle": angle,
            "distance": distance, "spread": spread, "size": size, "blend": "multiply",
        })

    def glow_fx(self, color=C_WHITE, size=36, spread=12, opacity=48):
        self.add("layer.layerStyle.outerGlow", {
            "enabled": True, "color": check_monochrome(color, "glow_fx"),
            "opacity": opacity, "blend": "screen", "size": size, "spread": spread,
        })

    def concentric_rings(self, cx, cy, radii, colors, prefix="Ring"):
        for i, (r, col) in enumerate(zip(radii, colors)):
            self.circle(cx, cy, r, fill=col, name=f"{prefix} {i+1}")

    def pointer_cursor(self, x, y, scale=1.0, angle=0.0, name="Pointer Cursor"):
        raw = [
            (0, 0),
            (0, 142),
            (38, 106),
            (64, 158),
            (88, 146),
            (62, 94),
            (108, 92),
        ]
        pts = [[round(x + px * scale, 1), round(y + py * scale, 1)] for px, py in raw]
        self.path_poly(pts, fill=C_BLACK, stroke_color=C_WHITE, stroke_w=round(10 * scale, 1), stroke_join="miter", name=name)
        if angle:
            self.rotate(angle)
        self.shadow_fx(distance=10, size=24, opacity=80)

    def white_frame(self, thickness=18):
        t = thickness
        self.rect(0, 0, 1280, t, fill=C_WHITE, name="Frame Top")
        self.rect(0, 720 - t, 1280, t, fill=C_WHITE, name="Frame Bottom")
        self.rect(0, t, t, 720 - 2 * t, fill=C_WHITE, name="Frame Left")
        self.rect(1280 - t, t, t, 720 - 2 * t, fill=C_WHITE, name="Frame Right")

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


def build_shock_banner(args, icon_dir, _tmp):
    b = BwThumbBuilder(os.path.basename(args.out))
    b.concentric_rings(950, 360, [480, 370, 260, 160], RINGS_DARK, prefix="Backdrop Ring")

    ico = fetch_simple_icon(args.icon, C_WHITE, icon_dir, size=480)
    b.place_png(ico, 945, 360, 100.0)
    b.rotate(10)
    b.stroke_fx(12, C_BLACK, position="outside", add=False)
    b.shadow_fx(distance=14, size=34, opacity=85)

    b.star(1145, 130, 30, fill=C_WHITE, name="Top Sparkle")
    b.star(720, 145, 20, fill=C_LIGHT, name="Mid Sparkle")

    # Full-width solid WHITE shock banner with pure BLACK bold text
    b.rect(18, 290, 1244, 148, fill=C_WHITE, name="Shock Banner")
    b.shadow_fx(distance=0, size=34, spread=12, opacity=85)
    b.text(640, 400, args.headline, size=112, color=C_BLACK, font=F_BOLD, align="center", name="Banner Headline")

    if args.kicker:
        b.text(92, 535, args.kicker, size=72, color=C_WHITE, font=F_OBLIQ, align="left", name="Curiosity Kicker")

    if args.tag:
        b.rect(76, 86, 264, 56, fill=C_BLACK, stroke_color=C_WHITE, stroke_w=4, radii=10, name="Tag Pill")
        b.text(208, 125, args.tag, size=28, color=C_WHITE, font=F_BOLD, align="center", name="Tag Text")

    b.white_frame(18)
    return b


def build_choice_dialog(args, icon_dir, _tmp):
    b = BwThumbBuilder(os.path.basename(args.out))

    # Crisp monochrome sparkle cluster top-left
    b.star(195, 225, 118, sides=4, ratio=0.25, fill=C_WHITE, corner_r=10, name="Big Sparkle")
    b.star(292, 135, 44, sides=4, ratio=0.28, fill=C_LIGHT, corner_r=4, name="Top Sparkle")
    b.star(118, 305, 32, sides=4, ratio=0.28, fill=C_LIGHT, corner_r=3, name="Bot Sparkle")

    b.text(365, 200, args.line1, size=96, color=C_WHITE, font=F_BOLD, align="left", name="Question Line 1")
    b.text(365, 308, args.line2, size=96, color=C_WHITE, font=F_BOLD, align="left", name="Question Line 2")

    if args.icon:
        ico = fetch_simple_icon(args.icon, C_WHITE, icon_dir, size=110)
        b.place_png(ico, 1152, 124, 100.0)
        b.rotate(12)

    # Left muted dark button
    b.rect(136, 405, 475, 198, fill=C_PANEL, stroke_color=C_BORDER, stroke_w=14, stroke_align="inside", name="Left Button")
    b.text(373, 535, args.left_btn, size=72, color=C_LIGHT, font=F_BOLD, align="center", name="Left Button Text")

    # Right high-contrast solid WHITE focal button with crisp white outer glow
    b.rect(668, 405, 475, 198, fill=C_WHITE, stroke_color=C_LIGHT, stroke_w=14, stroke_align="inside", name="Right Button")
    b.glow_fx(C_WHITE, size=34, spread=10, opacity=38)
    b.text(905, 536, args.right_btn, size=86, color=C_BLACK, font=F_BOLD, align="center", name="Right Button Text")

    b.pointer_cursor(960, 492, scale=1.06, angle=-6, name="Click Cursor")
    b.white_frame(18)
    return b


def build_split_stamp(args, icon_dir, temp_dir):
    b = BwThumbBuilder(os.path.basename(args.out))
    b.concentric_rings(640, 360, [560, 420, 300, 190], RINGS_DARK, prefix="Center Ring")

    # LEFT CARD (BEFORE): Monochrome desaturated media inside muted gray border
    b.rect(72, 118, 512, 480, fill=C_MID, radii=16, name="Left Frame")
    b.rotate(-4)
    b.shadow_fx(distance=12, size=30, opacity=85)
    b.place_bw_media(args.left_img, 328, 358, 484, 452, temp_dir, contrast=1.30)
    b.rotate(-4)

    # RIGHT CARD (AFTER): Monochrome desaturated media inside pure WHITE border
    b.rect(696, 118, 512, 480, fill=C_WHITE, radii=16, name="Right Frame")
    b.rotate(4)
    b.shadow_fx(distance=12, size=30, opacity=85)
    b.place_bw_media(args.right_img, 952, 358, 484, 452, temp_dir, contrast=1.30)
    b.rotate(4)

    # BEFORE (dark pill w/ white border) vs AFTER (solid white pill w/ black text)
    b.rect(105, 58, 224, 58, fill=C_BLACK, stroke_color=C_WHITE, stroke_w=4, radii=10, name="Before Tag")
    b.text(217, 98, args.left_label, size=34, color=C_WHITE, font=F_BOLD, align="center", name="Before Text")

    b.rect(952, 58, 224, 58, fill=C_WHITE, stroke_color=C_BLACK, stroke_w=4, radii=10, name="After Tag")
    b.text(1064, 98, args.right_label, size=34, color=C_BLACK, font=F_BOLD, align="center", name="After Text")

    if args.icon:
        ico = fetch_simple_icon(args.icon, C_WHITE, icon_dir, size=140)
        b.place_png(ico, 640, 128, 100.0)
        b.stroke_fx(10, C_BLACK, position="outside", add=False)
        b.stroke_fx(18, C_WHITE, position="outside", add=True)
        b.shadow_fx(distance=8, size=24, opacity=85)

    # Tilted center pure BLACK stamp with glowing pure WHITE border
    b.rect(368, 290, 544, 168, fill=C_BLACK, stroke_color=C_WHITE, stroke_w=14, stroke_align="inside", radii=14, name="Center Stamp Box")
    b.rotate(-4)
    b.glow_fx(C_WHITE, size=48, spread=16, opacity=65)
    b.shadow_fx(distance=14, size=34, opacity=90)
    b.text(640, 412, args.stamp, size=104, color=C_WHITE, font=F_BOLD, align="center", name="Center Stamp Text")
    b.rotate(-4)

    b.white_frame(18)
    return b


def build_tier_secret(args, icon_dir, _tmp):
    b = BwThumbBuilder(os.path.basename(args.out))
    b.concentric_rings(70, 680, [520, 400, 290, 180], RINGS_EDGE, prefix="BottomLeft Ring")
    b.concentric_rings(1230, 50, [540, 410, 290, 170], RINGS_EDGE, prefix="TopRight Ring")

    b.rect(170, 108, 940, 560, fill=C_PANEL, stroke_color="#303030", stroke_w=10, name="Tier Board")
    b.shadow_fx(distance=16, size=44, opacity=90)

    # ROW S (Pure WHITE focal tier)
    b.rect(192, 130, 168, 174, fill=C_WHITE, name="S Tier Box")
    b.text(276, 260, "S", size=124, color=C_BLACK, font=F_BOLD, align="center", name="S Label")
    for i in range(3):
        b.rect(382 + i * 240, 130, 220, 174, fill=C_WELL, stroke_color="#2D2D2D", stroke_w=8, name=f"S Slot {i+1}")

    # ROW A (Light monochrome gray tier + crisp WHITE bordered slots & icons)
    b.rect(192, 326, 168, 174, fill=C_MID_L, name="A Tier Box")
    b.text(276, 456, "A", size=124, color=C_BLACK, font=F_BOLD, align="center", name="A Label")
    a_slugs = [s.strip() for s in args.a_icons.split(",") if s.strip()][:3]
    for i in range(3):
        sx = 382 + i * 240
        has_ico = i < len(a_slugs)
        b.rect(sx, 326, 220, 174, fill=C_WELL, stroke_color=C_WHITE if has_ico else "#2D2D2D", stroke_w=10 if has_ico else 8, name=f"A Slot {i+1}")
        if has_ico:
            ico = fetch_simple_icon(a_slugs[i], C_WHITE, icon_dir, size=118)
            b.place_png(ico, sx + 110, 413, 100.0)

    # ROW B (Medium gray tier)
    b.rect(192, 522, 168, 126, fill=C_MID, name="B Tier Box")
    b.text(276, 628, "B", size=110, color=C_BLACK, font=F_BOLD, align="center", name="B Label")
    b_slugs = [s.strip() for s in args.b_icons.split(",") if s.strip()][:3]
    for i in range(3):
        sx = 382 + i * 240
        has_ico = i < len(b_slugs)
        b.rect(sx, 522, 220, 126, fill=C_WELL, stroke_color=C_MID_L if has_ico else "#2D2D2D", stroke_w=8, name=f"B Slot {i+1}")
        if has_ico:
            ico = fetch_simple_icon(b_slugs[i], C_LIGHT, icon_dir, size=86)
            b.place_png(ico, sx + 110, 585, 100.0)

    # Massive tilted double-stroked "???" sticker (WHITE text + thick BLACK stroke + thick WHITE outer sticker rim)
    b.text(650, 294, args.mystery, size=208, color=C_WHITE, font=F_BOLD, align="center", name="Mystery Sticker")
    b.rotate(7)
    b.stroke_fx(16, C_BLACK, position="outside", add=False)
    b.stroke_fx(30, C_WHITE, position="outside", add=True)
    b.shadow_fx(distance=14, size=34, opacity=90)

    if args.top_label:
        b.rect(445, 38, 390, 48, fill=C_BLACK, stroke_color=C_WHITE, stroke_w=4, radii=8, name="Top Kicker Box")
        b.text(640, 72, args.top_label, size=26, color=C_WHITE, font=F_BOLD, align="center", name="Top Kicker Text")

    b.white_frame(18)
    return b


def build_action_button(args, icon_dir, _tmp):
    b = BwThumbBuilder(os.path.basename(args.out))
    b.concentric_rings(640, 410, [580, 450, 330, 220], RINGS_DARK, prefix="Bg Ring")

    if args.left_icon:
        ico_l = fetch_simple_icon(args.left_icon, C_WHITE, icon_dir, size=230)
        b.place_png(ico_l, 225, 470, 100.0)
        b.rotate(-14)
        b.stroke_fx(8, C_BLACK, position="outside", add=False)
        b.stroke_fx(18, C_WHITE, position="outside", add=True)
        b.shadow_fx(distance=10, size=26, opacity=85)

    if args.right_icon:
        ico_r = fetch_simple_icon(args.right_icon, C_WHITE, icon_dir, size=210)
        b.place_png(ico_r, 1060, 470, 100.0)
        b.rotate(14)
        b.stroke_fx(8, C_BLACK, position="outside", add=False)
        b.stroke_fx(18, C_WHITE, position="outside", add=True)
        b.shadow_fx(distance=10, size=26, opacity=85)

    b.text(618, 256, args.title, size=138, color=C_WHITE, font=F_BOLD, align="center", name="Hero Wordmark")
    b.rotate(-3)
    b.glow_fx(C_WHITE, size=44, spread=12, opacity=45)
    b.shadow_fx(distance=10, size=28, opacity=90)

    if args.badge:
        b.rect(1042, 62, 158, 84, fill=C_WHITE, stroke_color=C_BLACK, stroke_w=6, radii=16, name="Corner Badge BG")
        b.rotate(10)
        b.stroke_fx(6, C_WHITE, position="outside", add=False)
        b.shadow_fx(distance=8, size=22, opacity=85)
        b.text(1121, 123, args.badge, size=56, color=C_BLACK, font=F_BOLD, align="center", name="Corner Badge Text")
        b.rotate(10)

    b.rect(355, 362, 570, 210, fill=C_WHITE, stroke_color=C_LIGHT, stroke_w=14, stroke_align="inside", radii=22, name="Hero Action Button")
    b.glow_fx(C_WHITE, size=40, spread=12, opacity=42)
    b.shadow_fx(distance=12, size=34, opacity=90)
    b.text(640, 500, args.button, size=96, color=C_BLACK, font=F_BOLD, align="center", name="Button Label")

    b.pointer_cursor(828, 488, scale=1.06, angle=-8, name="Action Cursor")
    b.white_frame(18)
    return b


def main():
    p = argparse.ArgumentParser(description="Build strictly Black & White @dacctal-style .psd + .png thumbnails")
    sub = p.add_subparsers(dest="archetype", required=True)

    def add_common(sp):
        sp.add_argument("--out", required=True, help="Output .psd path (matching .png is also exported)")
        sp.add_argument("--no-png", action="store_true", help="Skip exporting .png preview")

    sp = sub.add_parser("shock-banner")
    add_common(sp)
    sp.add_argument("--icon", required=True, help="Simple Icons slug (e.g. davinciresolve)")
    sp.add_argument("--headline", required=True)
    sp.add_argument("--kicker", default="")
    sp.add_argument("--tag", default="")

    sp = sub.add_parser("choice-dialog")
    add_common(sp)
    sp.add_argument("--line1", required=True)
    sp.add_argument("--line2", required=True)
    sp.add_argument("--left-btn", required=True)
    sp.add_argument("--right-btn", required=True)
    sp.add_argument("--icon", default="")

    sp = sub.add_parser("split-stamp")
    add_common(sp)
    sp.add_argument("--left-img", required=True)
    sp.add_argument("--right-img", required=True)
    sp.add_argument("--stamp", required=True)
    sp.add_argument("--left-label", default="BEFORE")
    sp.add_argument("--right-label", default="AFTER")
    sp.add_argument("--icon", default="")

    sp = sub.add_parser("tier-secret")
    add_common(sp)
    sp.add_argument("--a-icons", required=True, help="Comma-separated Simple Icons slugs for A tier (up to 3)")
    sp.add_argument("--b-icons", default="", help="Comma-separated Simple Icons slugs for B tier (up to 3)")
    sp.add_argument("--mystery", default="???")
    sp.add_argument("--top-label", default="")

    sp = sub.add_parser("action-button")
    add_common(sp)
    sp.add_argument("--title", required=True)
    sp.add_argument("--button", required=True)
    sp.add_argument("--badge", default="")
    sp.add_argument("--left-icon", default="")
    sp.add_argument("--right-icon", default="")

    args = p.parse_args()
    out_dir = os.path.dirname(os.path.abspath(args.out))
    icon_dir = os.path.join(out_dir, "_simpleicons")

    with tempfile.TemporaryDirectory(prefix="dacctal_bw_") as tmp:
        fn = {
            "shock-banner": build_shock_banner,
            "choice-dialog": build_choice_dialog,
            "split-stamp": build_split_stamp,
            "tier-secret": build_tier_secret,
            "action-button": build_action_button,
        }[args.archetype]
        builder = fn(args, icon_dir, tmp)
        res = builder.build(args.out, export_png=not args.no_png)
        print(json.dumps(res))


if __name__ == "__main__":
    main()
