# @dacctal Black & White Thumbnail Archetypes

All 5 compositions translate `/home/lucius-coder/Videos/tppo/dacctal_thumbnails/` directly into **strict monochrome Black & White (`R == G == B`, zero color/hue)** with `AllRoundGothic` typography and `simpleicons.org` icons.

## Monochrome Value System (`check_monochrome` Enforced)

| Token | Hex | Role |
|---|---|---|
| Pure Black | `#000000` | Canvas background, hero text on white, inner sticker outlines, pointer fill |
| Deep Charcoal | `#0B0B0B` | Secondary dark shadows / card wells |
| Pure White | `#FFFFFF` | 18px outer frame, active buttons, shock banner, icons, outer sticker outlines, glow, hero text on black |
| Subtle Dark Rings | `#111111`–`#3E3E3E` | Atmospheric concentric backdrop rings (zero hue, pure achromatic steps) |
| Recessed UI Gray | `#161616` fill / `#4A4A4A` stroke | Muted inactive button & dark tier-board panel |
| Tier Contrast Grays | `#BDBDBD` (`A` tier), `#7A7A7A` (`B` tier) | Monochrome hierarchy while keeping `S` tier pure `#FFFFFF` |

> **Why zero hue?** Every shape, frame, banner, button, icon, and text block sits on its own live editable PhotoCraft `.psd` layer. Keeping the base 100% pure Black & White ensures razor-sharp value hierarchy out of the box and lets the user tint any single focal element with 1 click in PhotoCraft/Photoshop.

---

## The 5 Archetypes

### 1. `shock-banner` (Ref: `24_Stop Using Arch Linux.png`)
- **Canvas:** `#000000` + subtle dark monochrome concentric rings (`#111111`, `#1B1B1B`, `#262626`, `#333333`) centered right `(950, 360)`.
- **Hero Icon:** Giant `480px` `#FFFFFF` Simple Icon tilted `+10°` on the right with thick `12px #000000` stroke + heavy drop shadow.
- **Center Banner:** Full-width solid `#FFFFFF` bar (`y=290..438`) with huge `#000000` `AllRoundGothic-Bold` (`112pt`) headline.
- **Kicker & Tag:** Bottom-left `#FFFFFF` `AllRoundGothic-BoldOblique` (`72pt`) kicker (e.g., `*1 click fix`) + top-left subtle `#FFFFFF`-stroked tag pill.
- **Frame:** 18px solid `#FFFFFF` outer border.

### 2. `choice-dialog` (Ref: `15_They think we're stupid.png`)
- **Canvas:** `#000000`.
- **Top Row:** 3 crisp `#FFFFFF`/`#DCDCDC` 4-point sparkle stars on top-left + bold 2-line `#FFFFFF` `AllRoundGothic-Bold` (`96pt`) curiosity question + tilted `110px #FFFFFF` Simple Icon in top-right corner `(1152, 124)`.
- **Bottom Buttons:** Two chunky flat rectangles (`475×198`) side by side:
  - Left (recessed): `#161616` fill, `14px #4A4A4A` inside stroke, `#DCDCDC` text.
  - Right (focal CTA): pure `#FFFFFF` fill, `14px #DCDCDC` inside stroke, soft `#FFFFFF` outer glow, `#000000` `AllRoundGothic-Bold` text.
- **Cursor:** Iconic `@dacctal` vector pointer (`#000000` fill, thick `#FFFFFF` outside stroke, drop shadow) hovering/clicking the right button at `(960, 492, scale=1.06, angle=-6)` — kept cleanly inside the 18px `#FFFFFF` border.

### 3. `split-stamp` (Ref: `13_You only need 2 programming languages.png`)
- **Canvas:** `#000000` + subtle dark monochrome concentric rings in center.
- **Left / Right Cards:** Two tilted (`-4°` / `+4°`) high-contrast monochrome-desaturated (`format=gray`) screenshots:
  - Left (`BEFORE`): `#7A7A7A` outer frame + `#000000` pill with `4px #FFFFFF` stroke & `#FFFFFF` text.
  - Right (`AFTER`): pure `#FFFFFF` outer frame + solid `#FFFFFF` pill with `#000000` text.
- **Top Center Icon:** `140px #FFFFFF` Simple Icon with double stroke (`10px #000000` inner + `18px #FFFFFF` outer) + drop shadow.
- **Center Hero Stamp:** Tilted (`-4°`) `#000000` rounded box (`544×168`) with `14px #FFFFFF` inside stroke + `#FFFFFF` outer glow + huge `104pt #FFFFFF` headline.

### 4. `tier-secret` (Ref: `06_Linux distros ranked by FREEDOM.png`)
- **Canvas:** `#000000` + dark monochrome concentric arcs (`#141414`, `#202020`, `#2E2E2E`, `#3E3E3E`) bottom-left `(70, 680)` and top-right `(1230, 50)`.
- **Tier Board:** Centered dark `#161616` panel (`#303030` border) with 3 rows:
  - `S` tier block: pure `#FFFFFF` fill, `#000000` letter, 3 dark `#0E0E0E` slots.
  - `A` tier block: `#BDBDBD` fill, `#000000` letter, 3 `#FFFFFF`-bordered slots holding `#FFFFFF` Simple Icons.
  - `B` tier block: `#7A7A7A` fill, `#000000` letter, `#BDBDBD`-bordered slot(s) holding `#DCDCDC` Simple Icons.
- **Focal Sticker:** Massive tilted (`+7°`) `208pt` `???` at `(650, 294)` in `#FFFFFF` with double stroke (`16px #000000` inner + `30px #FFFFFF` outer sticker rim) + drop shadow overlapping S-tier.

### 5. `action-button` (Ref: `14_This program can download almost anything.png` + `05_How I make videos.png`)
- **Canvas:** `#000000` + dark monochrome concentric rings centered at `(640, 410)`.
- **Flanking Icons:** Left (`-14°`) & right (`+14°`) tilted `#FFFFFF` Simple Icons with double sticker stroke (`8px #000000` inner + `18px #FFFFFF` outer) + drop shadow.
- **Top Hero Wordmark:** Tilted (`-3°`) `138pt #FFFFFF` `AllRoundGothic-Bold` with soft `#FFFFFF` outer glow at `(618, 256)`.
- **Corner Price/Hook Badge:** Tilted (`+10°`) `#FFFFFF` pill top-right at `(1042, 62)` with `6px #000000` inside stroke + `6px #FFFFFF` outer stroke and bold `#000000` text.
- **Giant Action Button:** Solid `#FFFFFF` rounded rectangle (`570×210`, `14px #DCDCDC` inside stroke, `#FFFFFF` outer glow) with `#000000` `96pt` headline + bold black pointer cursor (`#FFFFFF` outline) at `(828, 488, scale=1.06, angle=-8)` clicking the button.
