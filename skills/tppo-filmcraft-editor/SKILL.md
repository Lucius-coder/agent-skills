---
name: tppo-filmcraft-editor
description: >-
  Edit high-retention graphic-design-style videos in FilmCraft (via MCP or filmcraft-cli)
  with strict PURE BLACK & WHITE editable multi-layer PSD graphics built via photocraft-cli
  (taking inspiration from the entire /home/lucius-coder/Videos/tppo/ folder, with step-corner
  cards as the most common recurring element — zero PNGs on the timeline), AllRoundGothic
  typography, bottom-right subscribe/comment/comedic-ragebait reminder cards sliding
  Right-to-Left on Video 4, show-don't-tell monochrome web assets/icons (Simple Icons / Lucide),
  tight silence/filler/fluff removal, studio voiceover mastering + audio cross-dissolves on
  every cut, Slide-only transitions with motion_blur=0, and -25 dB SFX & memes from
  /home/lucius-coder/Videos/editing-videos/. Compatible with Antigravity, OpenCode, and any
  CLI or MCP AI agent.
---

# tppo-Style High-Retention FilmCraft Editor (Pure B&W Exact-Copy PSD Pipeline)

Build fast-paced, graphic-design-style edits in **FilmCraft** where every visual graphic is a **real multi-layer editable `.psd` file** placed directly on the timeline (never flattened `.png` graphics), using **strictly pure Black & White (`#000000` & `#FFFFFF`)**, drawing visual inspiration from the **entire `/home/lucius-coder/Videos/tppo/` reference library** — with **step-corner cards (`step-corner` & `step-corner-br`) as the primary, most frequent recurring element** (used almost like live kinetic captions).

Works with **any AI agent** (Antigravity, OpenCode, Claude Code, Codex): use MCP tools when connected, or `filmcraft-cli` + `photocraft-cli` in shell when MCP is unavailable.

---

## Non-Negotiable Rules

1. **Pure Black & White ONLY (`#000000` & `#FFFFFF`)**
   - Every graphic layer, shape, badge, window chrome, icon, and text layer MUST use **strictly `#000000` and `#FFFFFF` ONLY**.
   - **NO blue, NO red, NO orange, NO accent colors, NO gradients, NO drop shadows, NO glows.** The user applies their own color tweaks directly inside PhotoCraft/Photoshop using the separate live editable `Type` and `Shape` layers (for example, `Step N:` cards split the title into `Title Part 1` and `Title Part 2 (Recolor Here)`).
   - Desaturate embedded screenshots, memes, and icons to clean monochrome (`--desaturate-media`).
2. **Entire `/home/lucius-coder/Videos/tppo/` Reference Library — Steps as the Primary Recurring Element**
   - Draw design inspiration from **all reference folders inside `/home/lucius-coder/Videos/tppo/`** (copying exact clean graphic-design structures rather than inventing decorative clutter).
   - **Step-corner cards are the #1 most common element** on the timeline — use them liberally like visual captions over screen recordings/footage so the screen stays dynamic while keeping the underlying content visible:
     - **`step-corner`** (top-left step caption card on `V3`): flush to `(0, 0)`, borderless solid `#000000`, rounded bottom-right ONLY (`radii: [0, 0, 16, 0]`), small `Step N:` / caption kicker + bold ALL-CAPS title split into editable layers.
     - **`step-corner-br`** (bottom-right subscribe / comment / engagement card on `V4`): exact bottom-right mirror of `step-corner`, flush to bottom-right, borderless solid `#000000`, rounded top-left ONLY (`radii: [16, 0, 0, 0]`), height `96px`, `AllRoundGothic-Bold` `32pt` title + `16pt` setup line + monochrome icon.
   - Supporting full-screen & overlay reference layouts from `/home/lucius-coder/Videos/tppo/` (see [design-system.md](./references/design-system.md)):
     - **`corner-badge`** (bottom-left flush borderless card, `radii: [0, 16, 0, 0]`).
     - **`window-frame`** (thin `#000000` left vertical rail + `1px` `#FFFFFF` line + pure `#FFFFFF` top window bar with thin `#000000` `×` ONLY; optional `--player-bar` or `--image2`).
     - **`step-tracker`** (optional darkened monochrome screenshot bg + tiny top-left label + 5-circle tracker + tiny bottom-left 2-line note).
     - **`stacked-hero`** (pure `#000000` full canvas, 3–5 massive centered tight ALL-CAPS `#FFFFFF` lines).
     - **`arrow-poster`** (full-bleed `#000000` or `#FFFFFF`, tiny top → vertical arrow → giant headline → subtitle → vertical arrow → tiny bottom).
     - **`editorial-grid`**, **`three-col-split`**, **`pill-banner`**.
3. **Bottom-Right Subscribe & Engagement Reminders on `Video 4` (STRICTLY Right-to-Left Slide!)**
   - Scatter recurring `step-corner-br` `.psd` cards across open screen-recording gaps on a dedicated **`Video 4`** track (never overlapping `V2` full-screen cards).
   - **Slide direction MUST ALWAYS be Right-to-Left** (NEVER top-to-bottom!):
     - **Entrance (`edge: "in"`, `align: "start"`):** `effect: "slide"`, `frames: 10..12`, `reverse: false`, `params: {"direction": 1, "motion_blur": 0.0}` (`Choice: 1` = `From East`, slides Right → Left into the bottom-right corner).
     - **Exit (`edge: "out"`, `align: "end"`):** `effect: "slide"`, `frames: 10..12`, `reverse: true`, `params: {"direction": 1, "motion_blur": 0.0}` (`reverse: true` cleanly slides the card back off the right edge instead of freezing until cut!).
   - **High-conversion copy mix** (psychological + personal + interactive + comedic ragebait):
     - Psychological hooks (ego-bait, FOMO, reverse psychology, identity framing like *"PROS SUBSCRIBE / NOOBS SCROLL"*).
     - Creator personal positioning (e.g., introduce the creator's skills — software developer, graphic designer, tool builder).
     - Direct viewer conversation & CTA (ask what content they want next; invite anyone needing dev, VFX, or graphic design services/help to comment below).
     - Playful comedic ragebait / hot takes (e.g., anime/fandom debates to playfully bait viewers into arguing in the comments and subscribing).
4. **Always Put Editable `.psd` Files on the Timeline (Never `.png`)**
   - Build every graphic as a multi-layer `.psd` via [build_tppo_psd.py](./scripts/build_tppo_psd.py) (`photocraft-cli`).
   - FilmCraft natively imports and renders `.psd` files including RGBA alpha transparency (`background: "transparent"`).
   - Never pass `--no-maximize-compatibility`.
   - **Always print the exact folder path containing the `.psd` files** in your final message so the user can open it directly in their file manager and tweak layers.
5. **Show, Don't Tell — Import Clean Web Assets**
   - When representing common concepts (software logos like DaVinci Resolve, YouTube, workflow icons, mouse click, code/chat/flame icons), fetch clean official SVGs from **[Simple Icons](https://simpleicons.org/)** (`https://cdn.simpleicons.org/<slug>/FFFFFF`) or **Lucide Static**, force pure `#FFFFFF` / `#000000`, rasterize to transparent PNG, and embed as editable `SmartObject` layers inside `.psd` files.
6. **Typography: `AllRoundGothic` Only**
   - Use `AllRoundGothic-Bold`, `AllRoundGothic-Demi`, `AllRoundGothic-Medium`, and `AllRoundGothic-Book` exclusively on every text layer.
7. **Transitions: FilmCraft `slide` with ZERO Motion Blur (`motion_blur: 0.0`)**
   - Every video transition on `V1`/`V2`/`V3`/`V4` MUST use `effect: "slide"` with **`motion_blur: 0.0`** (STRICTLY zero motion blur!).
   - **CRITICAL:** Always follow `sequence.applyVideoTransition` with `sequence.setTransition` to lock exact `direction`, `reverse`, and `motion_blur: 0.0` (and on `V4` subscribe reminders, ALWAYS use `direction: 1` Right-to-Left!).
   - Never use dissolves, wipes, or any non-zero motion blur.
8. **Voiceover Audio Mastering + Cross-Dissolves on Every Cut**
   - Master cheap-mic voiceover audio with a 2-pass FFmpeg studio DSP chain (`highpass` → `afftdn` → surgical mud cut & presence/air EQ → `deesser` → `agate` → `acompressor` → 2-pass EBU R128 `loudnorm` to `-14 LUFS`, `-1.5 dBTP`).
   - Add a non-destructive FilmCraft live mixer rack on `A1` (`dereverb`, `parametric_eq`, `deesser`, `hard_limiter`) and `Mix` (`hard_limiter`).
   - Apply **`constant_power` audio cross-dissolves** (`sequence.applyAudioTransition`, `frames: 2..3`, `align: "center"`) on **every** cut junction on `A1` so cuts never click or pop.
9. **SFX & Memes at `-25 dB`**
   - Pull SFX and memes from `/home/lucius-coder/Videos/editing-videos/` (`MarksSoundFX/`, `Memes templates -HD-/`).
   - Place SFX on dedicated track `A3` with track `volumeDb: -25` and clip `volume.level: 0.0` (exact `-25 dB`, never double-attenuated) and keep SFX non-overlapping.
   - Keep background music on `A2` around `-18` to `-20 dB`.
10. **Maximum Retention Editing**
    - Remove all dead silences (`>0.22s`), filler words (`um`, `uh`, `mm`, `so yeah`), false starts, stumbles, boring/indirect sentences, and repeated points.

---

## Step-by-Step Workflow

### 1. Back Up & Connect to FilmCraft
- Back up `<project>.fcproj` before editing.
- Inspect via MCP (`project_inspect`, `sequence_inspect`) or CLI (`filmcraft-cli --project <p.fcproj> inspect` / `--bridge 127.0.0.1:9876`).
- Check exact `width`, `height`, `fps`, and any `sourceIn` offset between `V1` and `A1`. See [filmcraft-photocraft-cli.md](./references/filmcraft-photocraft-cli.md).

### 2. Master the Voiceover Audio (2-Pass FFmpeg Studio DSP)
1. Measure raw loudness and spectral bands (`sub 20-80`, `mud 180-400`, `presence 2.5-5k`, `air 9-16k`).
2. Run 2-pass FFmpeg processing to 48kHz 24-bit stereo WAV preserving exact duration sync (do NOT include single-threaded `adeclick` on long files; use FilmCraft's live mixer rack if needed).
3. Verify master WAV is `-14.0 ± 0.5 LUFS`, true peak ≤ `-1.4 dBTP`, mud tamed, presence lifted, and exact duration matches source.

### 3. Transcribe & Build Frame-Locked Retention Cuts
1. Run Whisper `transcribe_words` on the mastered WAV.
2. Run [detect_cuts.py](./scripts/detect_cuts.py) to snap speech segments to integer sequence frames (`ticks_per_frame = 254016000000 // fps`).
3. Remove all fillers, false starts, stumbles, and repeated/rambling loops, verifying cuts sit inside `<-35 dB` acoustic valleys.
4. Rebuild `V1` and `A1` using **exact integer ticks** (never `{seconds: ...}` nested inside `time`).

### 4. Fetch Monochrome Web Assets & Generate Pure B&W Exact-Copy `.psd`s
1. Download clean official SVGs (Simple Icons / Lucide Static) into `<psd_dir>/_web_assets/`, rewrite fills/strokes to `#FFFFFF` and `#000000`, and rasterize with `rsvg-convert -w 256 -h 256`.
2. Build all designs strictly in `#000000` & `#FFFFFF` via [build_tppo_psd.py](./scripts/build_tppo_psd.py):
   ```bash
   python3 scripts/build_tppo_psd.py step-corner --out designs/G08_step1.psd --label "Step 1:" --title "SELECT |ALL NODES"
   python3 scripts/build_tppo_psd.py step-corner-br --out designs/SUB01_hook.psd --label "About Me:" --title "SOFTWARE DEV |& DESIGNER" --icon _web_assets/youtube_white.png
   python3 scripts/build_tppo_psd.py corner-badge --out designs/G02_badge.psd --kicker "Built for VFX:" --headline "DAVINCI RESOLVE" --icon _web_assets/davinciresolve_white.png
   python3 scripts/build_tppo_psd.py window-frame --out designs/G05_meme.psd --image meme.png --rail "THE REALITY" --player-bar
   python3 scripts/build_tppo_psd.py step-tracker --out designs/G03_ch1.psd --steps "THE MESS|THE TOOL|VERTICAL|HORIZONTAL|PRICE" --active 1 --bg-image bg.jpg
   python3 scripts/build_tppo_psd.py stacked-hero --out designs/G01_hook.psd --lines "VFX|ARTISTS|NEED|THIS TOOL" --icon _web_assets/davinciresolve_white.png
   python3 scripts/build_tppo_psd.py arrow-poster --out designs/G07_reveal.psd --bg "#FFFFFF" --top "1-Click Script" --headline "ARRANGE NODES" --subtitle "Zero dragging" --bottom "Vertical & Horizontal"
   python3 scripts/build_tppo_psd.py editorial-grid --out designs/G09_grid.psd --kicker "CHAPTER 3 : OPTIONS" --title "TWO MODES*" --images "v.jpg|h.jpg"
   python3 scripts/build_tppo_psd.py pill-banner --out designs/G11_cook.psd --text "LET IT COOK"
   ```
3. Visually inspect temporary QA PNG conversions (never imported into FilmCraft!) before assembling.

### 5. Assemble Timeline, Live Mixer Rack, `slide` (`motion_blur: 0`), VO Cross-Dissolves & `-25 dB` SFX
1. Import mastered WAV, all `.psd`s, and SFX.
2. Tracks: `V1` cut video (`110%–120%` punch-ins on emphasis clips), `V2` opaque `.psd`s, `V3` transparent RGBA step-caption `.psd`s (`step-corner`, `corner-badge`, `pill-banner`), `V4` bottom-right subscribe/comment/ragebait `.psd`s (`step-corner-br`), `A1` mastered VO (`0 dB` + live rack), `A2` music (`-18` to `-20 dB`), `A3` SFX (`volumeDb: -25`, clips `0.0 dB`).
3. Apply **`slide`** transitions (`motion_blur: 0.0` ONLY!) on `in`/`out` edges of `V2`, `V3`, and `V4` `.psd` clips (skip `in` at `0.00s` and `out` at final frame).
   - On **`V4` (`step-corner-br` subscribe reminders)**, ALWAYS slide **Right-to-Left**: `in` uses `direction: 1, reverse: false, frames: 10..12, motion_blur: 0.0`; `out` uses `direction: 1, reverse: true, frames: 10..12, motion_blur: 0.0`. Always verify/lock via `sequence.setTransition`.
4. Apply **`constant_power`** audio cross-dissolves (`frames: 3`, `align: "center"`, `edge: "in"`) on every cut junction on `A1`.
5. Save (`file.save`).

### 6. Verify & Share PSD Folder Path
1. Audit saved `.fcproj`:
   - `V2`/`V3`/`V4` graphics contain **only `.psd` files** (zero `.png`).
   - All video transitions are `effect == "slide"` with **`motion_blur == 0.0`**, and all `V4` transitions use `direction == 1` (`From East`, Right-to-Left, `reverse: false` on `in`, `reverse: true` on `out`).
   - All `A1` cut junctions have `constant_power` audio cross-dissolves.
   - `A3` track is `-25.0 dB` and SFX clips are `0.0 dB`.
2. Render key timeline frames (`filmcraft-cli render --seconds <t> --out check.png`) and inspect with `read_file`.
3. **Always give the user the exact folder path** where the editable `.psd` files are stored so they can open and tweak them in their file manager / PhotoCraft.

---

## Bundled Fonts (`assets/fonts/`)

All **10 unique `AllRoundGothic` font weights/obliques** are bundled directly inside [`assets/fonts/`](./assets/fonts/) so any machine or agent can render identical typography without hunting for fonts:
- `AllRoundGothic-Bold.ttf`, `AllRoundGothic-BoldOblique.ttf`
- `AllRoundGothic-Demi.ttf`, `AllRoundGothic-DemiOblique.ttf`
- `AllRoundGothic-Medium.ttf`, `AllRoundGothic-MediumOblique.ttf`
- `AllRoundGothic-Book.ttf`, `AllRoundGothic-BookOblique.ttf`
- `AllRoundGothic-XLig.ttf`, `AllRoundGothic-XLigOblique.ttf`

---

## EffectCraft Frame-by-Frame Animation Library (`assets/animations/`)

Reusable **`.psd` → EffectCraft `.ecproj`** animations reverse-engineered **frame by frame** (`1920×1080 @ 24 fps`) following the free local open-source **`kelano86/reverse-video`** methodology (NOT HeyGen). These recreations match the reference's **true colors** (the pure-B&W rule applies to the thumbnail / FilmCraft-editor workflows, not to reference recreations). Typography: `AllRoundGothic` (Latin, UI, kinetic overlay) + `Noto Sans CJK JP` (Japanese); fonts bundled in `assets/fonts/`. Scene-by-scene recreations live in `assets/animations/<Video>/scene-NNN/` (`scene-NNN.psd`, `scene-NNN.ecproj`, `animate-NNN.jsx`, `meta.json`, `SPEC.md`, `preview_fNN.png`), built by `scripts/build_scene_NNN.py`; progress is tracked with `scripts/set_progress.py` (see `CATALOG.md` for the scene list and status).

- **Source Video Folder:** [`assets/animations/Copying other’s art to learn their secrets ｜ Mogoon (モ誰) Artist Study [FgqpVKzuiXM]/`](./assets/animations/Copying%20other%E2%80%99s%20art%20to%20learn%20their%20secrets%20%EF%BD%9C%20Mogoon%20%28%E3%83%A2%E8%AA%B0%29%20Artist%20Study%20%5BFgqpVKzuiXM%5D/CATALOG.md)
- **Zero Baked Images (Placeholder-Only Contract):** Every image/video slot is a clean swappable shape layer named `PLACEHOLDER_01`, `PLACEHOLDER_02`, … (with separate `_GuideA`, `_GuideB`, `_Label` helper layers). To customize any animation inside EffectCraft, **replace only the placeholder shape/box** with your own footage/image and hide/delete the guide layers.
- **Organization Rule:** Each scene lives in its own numbered subfolder (`scene-NNN/`) containing:
  - `scene-NNN.psd` — editable multi-layer design source (frame-1 visible placeholder shapes)
  - `scene-NNN.ecproj` — EffectCraft project (native layers + per-frame keyframes, 24 fps)
  - `animate-NNN.jsx` — reproducible ExtendScript keyframe builder
  - `preview_fNN.png` — rendered QA frames (960 px max side)
  - `meta.json` — layout/timing/placeholder slots/assumptions; `SPEC.md` — detailed spec for complex scenes
- **Builder Scripts:** `scripts/build_scene_animations.py` (scene-001), `scripts/build_scene_002.py` … `scripts/build_scene_005_006.py` (one per completed scene; each rebuilds its `.psd`, `.ecproj` and `.jsx` deterministically; scene-005 and scene-006 are one combined asset `scene-005-006`)

---

## References & Helpers
- **Exact tppo B&W Templates**: [references/design-system.md](./references/design-system.md)
- **FilmCraft + PhotoCraft CLI/MCP Reference**: [references/filmcraft-photocraft-cli.md](./references/filmcraft-photocraft-cli.md)
- **EffectCraft Animation Catalog (Mogoon Study)**: [CATALOG.md](./assets/animations/Copying%20other%E2%80%99s%20art%20to%20learn%20their%20secrets%20%EF%BD%9C%20Mogoon%20%28%E3%83%A2%E8%AA%B0%29%20Artist%20Study%20%5BFgqpVKzuiXM%5D/CATALOG.md)
- **Bundled `AllRoundGothic` Fonts**: [assets/fonts/](./assets/fonts/)
- **Exact B&W PSD Builder**: [scripts/build_tppo_psd.py](./scripts/build_tppo_psd.py)
- **EffectCraft Animation Builder**: [scripts/build_mogoon_effectcraft_animations.py](./scripts/build_mogoon_effectcraft_animations.py)
- **Audio Silence/Cut Detector**: [scripts/detect_cuts.py](./scripts/detect_cuts.py)
- **Live Progress Monitor**: [scripts/progress.sh](./scripts/progress.sh) & [scripts/set_progress.py](./scripts/set_progress.py)
