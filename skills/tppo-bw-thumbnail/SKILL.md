---
name: tppo-bw-thumbnail
description: >-
  Create editorial, graphic-design-style YouTube thumbnails in STRICT PURE BLACK & WHITE
  (zero color/hue/chroma — R == G == B only) modeled exclusively on the images/ directories
  of 3 @tppo reference folders (Mika Pikazo, pov tutorial, and Why ZZZ) as multi-layer
  editable .psd files via photocraft-cli (plus 1280x720 .png previews), using AllRoundGothic
  typography exclusively and monochrome icons from simpleicons.org. Compatible with
  Antigravity, OpenCode, Claude Code, Codex, and any CLI or MCP AI agent.
---

# tppo-Style Black & White Graphic-Design Thumbnail Builder (Editable `.psd` Pipeline)

Reproduce the **exact graphic-design visual grammar** extracted exclusively from the `images/` directories of these **3 `@tppo` reference folders** (566 analyzed scenes total) — translated strictly into **pure Black & White monochrome** so the user keeps complete control over accent color tweaks inside PhotoCraft or Photoshop:

1. **Mika Pikazo** — `/home/lucius-coder/Videos/tppo/Learn How To Make Your Art POP By Copying Mika Pikazo [AM69kS7y6Jc]/images/` (250 scenes)
2. **POV Tutorial** — `/home/lucius-coder/Videos/tppo/pov： you found a tutorial you didn’t know you needed ✨ [-Nj1QF0NE7Y]/images/` (137 scenes)
3. **Why ZZZ** — `/home/lucius-coder/Videos/tppo/Why ZZZ's Art Looks So Good… And How to Draw Like Them! [y08Wek1FgOU]/images/` (179 scenes)

Works with **any AI agent** (Antigravity, OpenCode, Claude Code, Codex) using `photocraft-cli` + `rsvg-convert` + `ffmpeg`.

---

## Non-Negotiable Rules

1. **STRICTLY Black & White ONLY — ZERO Color Anywhere (`R == G == B`)**
   - **NO red, NO yellow, NO orange, NO pink, NO blue, NO green, NO hue or chroma of any kind.**
   - Every layer color is validated by `check_monochrome()`:
     - Primary hero shapes, text, frames, close marks, badges, and icons: **pure `#000000` and `#FFFFFF`**.
     - Optional neutral achromatic grays (`#111111`–`#3A3A3A`, `#7A7A7A`, `#BDBDBD`, `#DCDCDC`) **only** for recessed borders, ghosted backdrops, muted secondary UI, or progress tracks.
   - **ALL embedded screenshots/images are desaturated** via FFmpeg (`format=gray`) so zero colored pixels survive anywhere.
   - Rendered `.png` outputs are verified pixel-by-pixel: `max(R, G, B) - min(R, G, B) <= 1`.
2. **Mimic ONLY the 3 Approved Reference Folders (12 Exact Templates)**
   - Do **not** pull layouts from outside the 3 target folders. Choose from the **12 folder-faithful templates** documented in [references/folder-styles.md](./references/folder-styles.md):
     - **Mika Pikazo (`[AM69kS7y6Jc]/images/`):**
       - `mika-chapter` — solid poster canvas, tiny corner indices, massive tight stacked ALL-CAPS title + tucked outlined pill or icon badge
       - `mika-quad-pill` — 2×2 full-bleed monochrome split grid separated by `4px` seams + centered solid capsule pill
       - `mika-window-compare` — clean OS windows (`28px` title bar + thin `×` + optional scrub bar) in `vs` (overlapping dual `VS`) or `pip` (main + zoomed inset window + bold bottom-left label/icon) mode
       - `mika-callout-notes` — monochrome artwork backdrop + rounded solid callout pills with thin leader lines / mini floating window
     - **POV Tutorial (`[-Nj1QF0NE7Y]/images/`):**
       - `pov-title-ghost` — high-contrast matte canvas with faint ghosted monochrome background art, tiny corner notes, `step N:` kicker, bold wide centered title, horizontal arrow + `Part X/5`
       - `pov-card-columns` — 2- or 3-column poster split with vertical hairlines, inverted top pill, bold 2-line title, bordered monochrome box, overlapping circular number badge (`1`, `2`, `3`)
       - `pov-framed-quote` — matte poster with tiny vertical side captions framing either bordered panel(s) + inverted quote bar, or `split-wrap` text wrapping left & right around a tilted center image
       - `pov-study-formula` — dark `#141414` editorial study screen with micro-label, top-right timer/tag, optional left-sidebar numbered formula, side-by-side monochrome plates w/ corner tags, bottom segmented progress bar
     - **Why ZZZ (`[y08Wek1FgOU]/images/`):**
       - `zzz-hud-window` — solid poster with ZZZ HUD registration marks (corner ticks, left/right centered vertical notches, hairline coords) framing a bordered media window w/ top header tag + `×` (or bottom cutout tab)
       - `zzz-chapter-block` — solid poster w/ ZZZ edge registration marks + massive punchy chapter headline + tucked inverted sub-badge (`level 1`, `level 2`)
       - `zzz-poster-strip` — 3–5 tall vertical monochrome poster panels w/ crisp `4px` borders + magazine top headers (or `collage` grid mode w/ giant centered headline punched across the middle)
       - `zzz-sidebar-venn` — `rail` mode (rotated vertical sidebar strip `1. EDGES` + optional rule-of-thirds overlay over monochrome media) or `venn` mode (pure `#000000` canvas, 3 overlapping `#FFFFFF`-stroked Venn circles + centered labels + ZZZ edge ticks)
3. **Typography: `AllRoundGothic` Exclusively**
   - Use `AllRoundGothic-Bold`, `AllRoundGothic-Demi`, `AllRoundGothic-Medium`, `AllRoundGothic-Book`, and `AllRoundGothic-BoldOblique` exclusively on every text layer.
4. **Icons: Monochrome Simple Icons (`https://simpleicons.org/`)**
   - Pull official vector icons from `https://cdn.simpleicons.org/<slug>/FFFFFF` (or `000000`), rasterize with `rsvg-convert`, and embed as `SmartObject` layers.
5. **Always Deliver BOTH Editable Multi-Layer `.psd` + 1280×720 `.png` & Print Folder Path**
   - Build every thumbnail via `photocraft-cli` as separate live editable `Shape`, `Type`, and `SmartObject` layers (so the user can recolor any single focal layer in 1 click!), export a 1280×720 `.png` preview, visually inspect it, and print the exact output folder path.

---

## CLI Usage

Use [scripts/build_tppo_bw_thumb.py](./scripts/build_tppo_bw_thumb.py):

```bash
SCRIPT="/home/lucius-coder/.agents/skills/tppo-bw-thumbnail/scripts/build_tppo_bw_thumb.py"

# --- Mika Pikazo styles ---
python3 "$SCRIPT" mika-chapter --out out/M01_chapter.psd --top-left "0.1 / STUDY" --lines "ARRANGE|NODES" --pill "& Setup" --icon davinciresolve --bg "#FFFFFF"
python3 "$SCRIPT" mika-quad-pill --out out/M02_quad.psd --images "a.jpg|b.jpg|c.jpg|d.jpg" --pill "AUTO ARRANGE"
python3 "$SCRIPT" mika-window-compare --out out/M03_vs.psd --mode vs --img1 messy.jpg --img2 clean.jpg --title1 "Messy Graph" --title2 "1-Click Clean" --label "ARRANGE NODES" --icon davinciresolve
python3 "$SCRIPT" mika-callout-notes --out out/M04_notes.psd --bg-img messy.jpg --inset-img clean.jpg --notes "Q. Manual drag?|1-CLICK FIX|Zero overlap"

# --- POV Tutorial styles ---
python3 "$SCRIPT" pov-title-ghost --out out/P01_title.psd --kicker "step 1:" --title "arrange nodes" --part "Part 1/5" --bg-img messy.jpg --bg "#FFFFFF"
python3 "$SCRIPT" pov-card-columns --out out/P02_cols.psd --pills "step 1|step 2" --titles "messy|graph|1-click|clean" --images "messy.jpg|clean.jpg"
python3 "$SCRIPT" pov-framed-quote --out out/P03_quote.psd --images "messy.jpg|clean.jpg" --quote "This took 1 click instead of 20 minutes." --side-label "before / after"
python3 "$SCRIPT" pov-study-formula --out out/P04_study.psd --top-left "arrange study" --timer "1click" --img1 messy.jpg --img2 clean.jpg --tag1 "before" --tag2 "after" --formula "Select all|Run script|Done"

# --- Why ZZZ styles ---
python3 "$SCRIPT" zzz-hud-window --out out/Z01_hud.psd --header "1-CLICK AUTO FIX" --image clean.jpg --bg "#FFFFFF" --tab "CLEAN?"
python3 "$SCRIPT" zzz-chapter-block --out out/Z02_chap.psd --title "AUTO FIX" --badge "level 1" --bg "#000000"
python3 "$SCRIPT" zzz-poster-strip --out out/Z03_strip.psd --images "messy.jpg|clean.jpg|horiz.jpg" --headers "BEFORE|VERTICAL|HORIZONTAL"
python3 "$SCRIPT" zzz-sidebar-venn --out out/Z04_venn.psd --mode venn --labels "Speed|Cleanliness|1-Click"
```

---

## References
- **Complete 3-Folder Style Taxonomy**: [references/folder-styles.md](./references/folder-styles.md)
- **Builder Script (All 12 Templates)**: [scripts/build_tppo_bw_thumb.py](./scripts/build_tppo_bw_thumb.py)
