---
name: tppo-bw-thumbnail
description: >-
  Create editorial, graphic-design-style YouTube thumbnails in STRICT PURE BLACK & WHITE
  (zero color/hue/chroma — R == G == B only) modeled on ALL 35 /images folders (19,992
  scenes) in /home/lucius-coder/Videos/tppo/ as multi-layer editable .psd files via
  photocraft-cli (plus 1280x720 .png previews). Includes ALL 27 official @tppo picture
  frame PNGs (+ Picture Frames.ai) in assets/picture-frames/ and strictly requires using
  ONLY those frames. Uses AllRoundGothic typography and monochrome simpleicons.org icons.
---

# `@tppo`-Style Black & White Graphic-Design Thumbnail Builder (All 35 Folders + Official Picture Frames)

Reproduce the **complete graphic-design visual grammar** extracted from **ALL 35 `/images` folders** (19,992 scenes) inside `/home/lucius-coder/Videos/tppo/` — translated strictly into **pure Black & White monochrome** so the user keeps complete control over accent color tweaks inside PhotoCraft or Photoshop.

Works with **any AI agent** (Antigravity, OpenCode, Claude Code, Codex) using `photocraft-cli` + `rsvg-convert` + `ffmpeg`.

---

## Non-Negotiable Rules

1. **STRICTLY Black & White ONLY — ZERO Color Anywhere (`R == G == B`)**
   - **NO red, NO yellow, NO orange, NO pink, NO blue, NO green, NO hue or chroma of any kind.**
   - Every layer color is validated by `check_monochrome()`:
     - Primary hero shapes, text, frames, close marks, badges, and icons: **pure `#000000` and `#FFFFFF`**.
     - Optional neutral achromatic grays (`#141414`, `#1F1F1F`, `#333333`, `#7A7A7A`, `#BDBDBD`, `#DCDCDC`) **only** for recessed borders, ghosted backdrops, muted secondary UI, or progress tracks.
   - **ALL embedded screenshots/images are desaturated** via FFmpeg (`format=gray`) so zero colored pixels survive anywhere.
   - Rendered `.png` outputs are verified pixel-by-pixel: `max(R, G, B) - min(R, G, B) <= 1`.
2. **ONLY Use the Official Picture Frames in `assets/picture-frames/`**
   - **NEVER** invent, substitute, or hand-draw custom OS window frames, borders, scrub bars, or picture frames!
   - **ONLY** place frames from [`assets/picture-frames/`](./assets/picture-frames/) (`Picture Frames_1.png` through `Picture Frames_27.png` — 9 styles × 3 aspect ratios: square, landscape, portrait — plus master vector file `Picture Frames.ai`).
   - Always pick the matching aspect-ratio PNG (`_1/_4/_7/...` square, `_2/_5/_8/...` landscape, `_3/_6/_9/...` portrait) and scale uniformly — never stretch frame chrome.
   - Full catalog: [references/picture-frames.md](./references/picture-frames.md).
3. **Draw Inspiration From ALL 35 `/images` Folders (19,992 Scenes)**
   - Use any of the **12 core templates** + **4 cross-folder extensions** documented in [references/folder-styles.md](./references/folder-styles.md):
     - **Mika Pikazo / Graphic Pop:** `mika-chapter`, `mika-quad-pill`, `mika-window-compare`, `mika-callout-notes`
     - **POV Tutorial / Study Formula:** `pov-title-ghost`, `pov-card-columns`, `pov-framed-quote`, `pov-study-formula`
     - **Why ZZZ / HUD Posters:** `zzz-hud-window`, `zzz-chapter-block`, `zzz-poster-strip`, `zzz-sidebar-venn`
     - **Cross-Folder Extensions (All Remaining 32 Folders):**
       - Split dual-plate comparison (`photograph` vs `3D` / `3D PRINTER` vs `UV PRINTER`) framed in `Picture Frames_8.png` / `_5.png`
       - Keycap shortcut callouts (`CTRL+N`, `ALT+CLICK`, `HOLD SHIFT`) + `Picture Frames_22/_23/_24.png` transform bounding boxes
       - Artist-study bottom step timeline (`1 Study -> 2 Line art -> 3 Color -> 4 Finish`) + floating PiP `tip:` card
       - Top-center chapter capsule (`1. TRACE WARM-UP`, `⑤ FINISHING TOUCHES`) & floating layer-stack diagram card
4. **Typography: `AllRoundGothic` Exclusively**
   - Use `AllRoundGothic-Bold`, `AllRoundGothic-Demi`, `AllRoundGothic-Medium`, `AllRoundGothic-Book`, and `AllRoundGothic-BoldOblique` exclusively on every text layer.
5. **Icons: Monochrome Simple Icons (`https://simpleicons.org/`)**
   - Pull official vector icons from `https://cdn.simpleicons.org/<slug>/FFFFFF` (or `000000`), rasterize with `rsvg-convert`, and embed as `SmartObject` layers.
6. **Always Deliver BOTH Editable Multi-Layer `.psd` + 1280×720 `.png` & Print Folder Path**
   - Build every thumbnail via `photocraft-cli` as separate live editable `Shape`, `Type`, and `SmartObject` layers, export a 1280×720 `.png` preview, visually inspect it, and print the exact output folder path.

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

## Assets & References
- **Official Picture Frames Library (27 PNGs + `.ai` — ONLY allowed frames):** [assets/picture-frames/](./assets/picture-frames/) & [references/picture-frames.md](./references/picture-frames.md)
- **Complete 35-Folder Style Taxonomy (19,992 scenes):** [references/folder-styles.md](./references/folder-styles.md)
- **Builder Script:** [scripts/build_tppo_bw_thumb.py](./scripts/build_tppo_bw_thumb.py)
