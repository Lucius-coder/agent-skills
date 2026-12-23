---
name: dacctal-bw-thumbnail
description: >-
  Create ultra-clickbaity, wide-audience YouTube thumbnails modeled on @dacctal's iconic
  graphic-design compositions (/home/lucius-coder/Videos/tppo/dacctal_thumbnails/) in STRICT
  PURE BLACK & WHITE (zero color/hue/chroma — monochrome #000000, #FFFFFF, and neutral dark
  grayscale depth steps only) as multi-layer editable .psd files via photocraft-cli (plus
  1280x720 .png exports), using AllRoundGothic typography exclusively and monochrome icons
  from simpleicons.org. Compatible with Antigravity, OpenCode, Claude Code, Codex, and any
  CLI or MCP AI agent.
---

# @dacctal-Style Black & White Clickbait Thumbnail Builder (Editable `.psd` Pipeline)

Design high-CTR, wide-audience YouTube thumbnails inspired by **@dacctal** (`/home/lucius-coder/Videos/tppo/dacctal_thumbnails/`) built strictly in **pure Black & White monochrome** so the user keeps full artistic control over color grading and accent tweaks inside PhotoCraft or Photoshop.

Works with **any AI agent** (Antigravity, OpenCode, Claude Code, Codex) using `photocraft-cli` + `rsvg-convert` + `ffmpeg`.

---

## Non-Negotiable Rules

1. **STRICTLY Black & White ONLY — ZERO Color Anywhere (`R == G == B`)**
   - **NO orange, NO red, NO blue, NO green, NO pink, NO gold, NO colored borders, NO colored glows.**
   - Every layer color MUST be strictly achromatic (`R == G == B`):
     - Primary hero elements, outer border frame, active buttons, banners, icons, pointer outlines, and hero text: **pure `#000000` and `#FFFFFF`**.
     - Optional subtle neutral grays (`#0E0E0E`–`#3E3E3E`, `#7A7A7A`, `#BDBDBD`, `#DCDCDC`) may be used **only** for recessed atmospheric concentric backdrop rings, muted secondary buttons, or tier-list board structure so contrast stays razor-sharp without introducing any hue.
   - **Desaturate ALL embedded photos/screenshots** (`format=gray`) so zero colored pixels survive anywhere in the output.
   - Verify rendered `.png` outputs mathematically: `max(R, G, B) - min(R, G, B) <= 1` across the entire 1280×720 canvas.
2. **Copy `@dacctal`'s Exact Graphic-Design Compositions**
   - Always frame the 1280×720 canvas with `@dacctal`'s signature **18px solid outer border** (`#FFFFFF` on `#000000` canvas, cleanly placed as top layers so nothing bleeds over the frame).
   - Use the 5 proven `@dacctal` high-CTR archetypes (see [references/archetypes.md](./references/archetypes.md)):
     1. **`shock-banner`** — Giant tilted icon + concentric rings + full-width `#FFFFFF` shock banner (`#000000` text) + italic `*kicker`.
     2. **`choice-dialog`** — Sparkle cluster + bold 2-line curiosity question + two chunky side-by-side buttons (dark muted vs glowing `#FFFFFF`) + bold outlined black pointer cursor clicking the punchline button.
     3. **`split-stamp`** — Tilted monochrome before/after cards + top-center Simple Icon sticker + giant tilted `#000000` center stamp with glowing `#FFFFFF` border.
     4. **`tier-secret`** — Concentric corner arcs + dark tier-list grid (`S / A / B`) with crisp `#FFFFFF` Simple Icons in A/B + massive tilted double-stroked `???` sticker over S-tier.
     5. **`action-button`** — Glowing tilted wordmark + tilted corner price/hook sticker + massive `#FFFFFF` action button flanked by double-stroked Simple Icons + bold pointer cursor clicking the button.
3. **Typography: `AllRoundGothic` Exclusively**
   - Use `AllRoundGothic-Bold`, `AllRoundGothic-BoldOblique`, and `AllRoundGothic-Demi` exclusively on every `type.create` layer.
4. **Icons: Monochrome Simple Icons (`https://simpleicons.org/`)**
   - Pull official vector icons from `https://cdn.simpleicons.org/<slug>/FFFFFF` (or `000000`), rasterize with `rsvg-convert`, and embed as `SmartObject` layers via `file.placeEmbedded`.
5. **Wide-Audience Curiosity Copy (Never Niche Jargon)**
   - Keep thumbnail text to **2–5 punchy words** that trigger instant curiosity for *any* viewer (avoid dense technical titles). Pair visual contrast (mess vs clean, `Waste 2hrs` vs `Fix It.`, `???` in S-tier, `STOP DOING THIS` + `*1 click fix`) with recognizable software icons.
6. **Always Deliver BOTH Multi-Layer `.psd` + `.png` & Print Folder Path**
   - Build every thumbnail via `photocraft-cli` as a real editable multi-layer `.psd` (separate live `Type`, `Shape`, `SmartObject`, and `Frame` layers so the user can recolor any single layer in 1 click!), export a 1280×720 `.png` preview, visually inspect every `.png`, and print the exact output folder path.

---

## CLI Usage

Use [scripts/build_dacctal_bw_thumb.py](./scripts/build_dacctal_bw_thumb.py) directly to generate any archetype:

```bash
SCRIPT="/home/lucius-coder/.agents/skills/dacctal-bw-thumbnail/scripts/build_dacctal_bw_thumb.py"

# 1. Shock Banner (Arch "COMPROMISED" archetype)
python3 "$SCRIPT" shock-banner \
  --out /path/to/T01_stop_doing_this.psd \
  --icon davinciresolve --tag "VFX SECRET" --headline "STOP DOING THIS" --kicker "*1 click fix"

# 2. Choice Dialog ("Would you like some money?" archetype)
python3 "$SCRIPT" choice-dialog \
  --out /path/to/T02_fix_in_1_click.psd \
  --line1 "Fix your mess" --line2 "in 1 click?" --left-btn "Waste 2hrs" --right-btn "Fix It." --icon davinciresolve

# 3. Split Before/After + Glowing Center Stamp ("C vs Lua" archetype)
python3 "$SCRIPT" split-stamp \
  --out /path/to/T03_chaos_vs_1click.psd \
  --left-img messy.jpg --right-img clean.jpg --icon davinciresolve --stamp "1 CLICK!"

# 4. S-Tier Secret ("Linux distros ranked by FREEDOM" archetype)
python3 "$SCRIPT" tier-secret \
  --out /path/to/T04_s_tier_secret.psd \
  --top-label "SECRET S-TIER TOOL" --a-icons "davinciresolve,blender,lua" --b-icons "ffmpeg" --mystery "???"

# 5. Glowing Wordmark + Action Button ("aria2" + "Open Source Video" archetype)
python3 "$SCRIPT" action-button \
  --out /path/to/T05_cheat_code_button.psd \
  --title "CHEAT CODE" --badge '$5' --button "AUTO FIX" --left-icon davinciresolve --right-icon lua
```

Each invocation automatically:
1. Enforces `check_monochrome` (`R == G == B` on every hex color).
2. Fetches pure monochrome Simple Icons (`#FFFFFF` / `#000000`) into `<out_dir>/_simpleicons/`.
3. Desaturates any embedded media (`format=gray`).
4. Saves both `<stem>.psd` (multi-layer editable) and `<stem>.png` (1280×720).
5. Verifies mathematically that **0 pixels have chroma (`max(R,G,B) - min(R,G,B) <= 1`)**.

---

## References
- **Archetype Visual Specs**: [references/archetypes.md](./references/archetypes.md)
- **Builder Script**: [scripts/build_dacctal_bw_thumb.py](./scripts/build_dacctal_bw_thumb.py)
- **Reference Library**: `/home/lucius-coder/Videos/tppo/dacctal_thumbnails/`
