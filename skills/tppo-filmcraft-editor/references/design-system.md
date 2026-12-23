# tppo Exact Pure Black & White Reference System

All layout inspiration comes from the **entire `/home/lucius-coder/Videos/tppo/` folder** (spanning every graphic-design, illustration, and video-editing reference subfolder inside `/home/lucius-coder/Videos/tppo/`), with **step-corner cards (`step-corner` & `step-corner-br`) serving as the #1 most common recurring visual element** across the timeline (acting like kinetic captions).

## 1. Strict Pure Black & White Rule (Default)

Every `.psd` document and graphic layer is strictly **2-color monochrome**:

| Role | Hex | Notes |
|---|---|---|
| **Black** | `#000000` | Backgrounds, flush corner cards, window rails, text on white |
| **White** | `#FFFFFF` | Text on black, window bars, thin 1px structural rules, arrows, icons |

- **NO blue, NO red, NO orange, NO accent colors by default.** The user handles all color tweaks themselves directly on the live editable `Type` / `Shape` layers in PhotoCraft/Photoshop.
- **NO gradients, NO borders on corner cards, NO drop shadows, NO glows.**
- **Desaturate embedded media** (screenshots, memes, web icons) to clean monochrome so every frame stays cohesive.
- **Always place layered `.psd` files** on FilmCraft `V2`/`V3`/`V4` — never `.png`.

---

## 2. Primary Recurring Elements (Most Frequent) & Supporting Reference Layouts

Copy clean reference structures from `/home/lucius-coder/Videos/tppo/` without adding extra chrome, divider lines, colored dots, filenames, or caption boxes:

1. **`step-corner` — PRIMARY RECURRING ELEMENT** (exact copy of `Step 2: SCRIPT & BRAINSTORM` / `Scene-030-02` / `Scene-035-02` — Transparent RGBA `.psd` on `V3`):
   - Use frequently throughout the edit almost like live captions over screen recordings.
   - Flush top-left `(0, 0)`, solid `#000000`, **NO border**, rounded bottom-right corner ONLY (`radii: [0, 0, 16, 0]`), height `102px`.
   - `Step N:` (`AllRoundGothic-Demi`, `17pt`, `#FFFFFF`) at `(26, 33)`.
   - Bold ALL-CAPS title (`AllRoundGothic-Bold`, `38pt`, `#FFFFFF`) at `(26, 79)`. Splitting with `|` creates two adjacent live `Type` layers (`Title Part 1` and `Title Part 2 (Recolor Here)`) for 1-click user coloring.
2. **`step-corner-br` — BOTTOM-RIGHT SUBSCRIBE / ENGAGEMENT STEP CARD** (exact bottom-right mirror of `step-corner` — Transparent RGBA `.psd` on `V4`):
   - Flush bottom-right `(1280 - box_w, 624)`, solid `#000000`, **NO border**, rounded top-left corner ONLY (`radii: [16, 0, 0, 0]`), height `96px`, max width `720px`.
   - Setup line (`AllRoundGothic-Demi`, `16pt`, `#FFFFFF`) + bold ALL-CAPS hook (`AllRoundGothic-Bold`, `32pt`, `#FFFFFF`, pipe-split into 2 editable layers) + optional right-side monochrome icon (`36px`, e.g., Simple Icons YouTube / Lucide code, chat, flame).
   - **Motion Rule:** MUST ALWAYS slide **Right-to-Left** on `Video 4` (`slide`, `motion_blur: 0.0`, `frames: 10..12`, `direction: 1` `From East`; `reverse: false` on `in`, `reverse: true` on `out`). NEVER slide top-to-bottom!
   - **Copy Strategy:** Mix psychological subscribe triggers (ego-bait, FOMO, reverse psychology), creator intro/positioning (e.g. software dev & graphic designer), interactive viewer prompts (ask what content they want next; invite service/help requests in comments), and playful comedic ragebait to spark comments.
3. **`corner-badge`** (exact copy of `Scene-070-02` — Transparent RGBA `.psd` on `V3`):
   - Flush bottom-left `(0, 618)`, solid `#000000`, **NO border**, rounded top-right corner ONLY (`radii: [0, 16, 0, 0]`), height `102px`.
   - Small kicker (`AllRoundGothic-Demi`, `17pt`, `#FFFFFF`) + bold ALL-CAPS headline (`AllRoundGothic-Bold`, `38pt`, `#FFFFFF`), optional monochrome icon.
4. **`window-frame`** (exact copy of `Scene-040-02` & `Scene-085-02` — Opaque `#000000` `.psd` on `V2`):
   - Thin `#000000` left vertical rail (`x=0..46`) + single `1px` `#FFFFFF` vertical line (`x=46`) with rotated top/center/bottom labels.
   - Pure `#FFFFFF` top window bar (`28px` tall) containing **ONLY** a thin `#000000` `×` on the far right (NO dot, NO filename, NO caption box underneath!).
   - Supports `--image2` for exact dual side-by-side windows (`Scene-040-02`).
   - Supports `--player-bar` for exact bottom playback scrub bar (`||` + line + circle playhead, `Scene-085-02`).
5. **`step-tracker`** (exact copy of `Scene-008-02` / `Scene-012-02` — Opaque `.psd` on `V2`):
   - Optional darkened monochrome background screenshot (`--bg-image`).
   - Tiny top-left chapter text `(42, 42)` and tiny bottom-left 2-line note `(42, 668/686)`.
   - **NO top/bottom divider lines, NO right footer.**
   - 5 circles (`r=30`) on a horizontal `#FFFFFF` line: inactive `#FFFFFF` w/ `#000000` number, active `#000000` w/ `4px` `#FFFFFF` stroke & `#FFFFFF` number.
6. **`stacked-hero`** (exact copy of `Scene-025-02` — Opaque `#000000` `.psd` on `V2`):
   - Pure `#000000` canvas, **NO hairlines, NO kicker boxes, NO footers**.
   - 3–5 huge tight centered ALL-CAPS `#FFFFFF` lines (`128pt`, `AllRoundGothic-Bold`), each its own live `Type` layer. Optional monochrome icon top/bottom.
7. **`arrow-poster`** (exact copy of `Scene-060-02` — Opaque `#000000` or `#FFFFFF` `.psd` on `V2`):
   - Tiny top annotation → thin vertical arrow down → massive headline → crisp subtitle → thin vertical arrow up → tiny bottom annotation. **NO pills, NO boxes.**
8. **`editorial-grid`** (exact copy of `Scene-015-02` & `Scene-020-02` — Opaque `.psd` on `V2`):
   - Top-left tiny outlined box, top-right bold title, edge-to-edge `1px` `#FFFFFF` horizontal rules (`x=0..1280` at `y=118` and `y=602`), numbered `01 / 02 / 03` media frames, tiny bottom-right caption.
9. **`three-col-split`** (exact copy of `Scene-055-02` — Opaque `#000000` `.psd` on `V2`):
   - 3 equal columns split by two `1px` `#FFFFFF` vertical lines (`x=426`, `x=853`).
10. **`pill-banner`** (exact copy of `Scene-045-02` — Transparent RGBA `.psd` on `V3`):
    - Centered borderless solid `#000000` capsule (`radii: 64`) with bold `#FFFFFF` text.

---

## 3. Typography (`AllRoundGothic` Exclusively)
- `AllRoundGothic-Bold`, `AllRoundGothic-Demi`, `AllRoundGothic-Medium`, `AllRoundGothic-Book` (from `~/.local/share/fonts/all-round-gothic/`).
- Scale font sizes proportionally (`×1.5` for `1920×1080` relative to `1280×720`).

---

## 4. Show-Don't-Tell Web Assets
Download clean official SVGs into `<psd_dir>/_web_assets/`, force `#FFFFFF` / `#000000` fill/stroke, rasterize via `rsvg-convert -w 256 -h 256`, and embed via `--icon <path>` as editable `SmartObject` layers inside `.psd` files.
