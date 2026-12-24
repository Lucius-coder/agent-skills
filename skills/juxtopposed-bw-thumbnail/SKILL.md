---
name: juxtopposed-bw-thumbnail
description: >-
  Create ultra-clean, playful, high-CTR YouTube thumbnails modeled on ALL 45 thumbnails
  from @juxtopposed (/home/lucius-coder/Videos/tppo/juxtopposed_thumbnails/) in STRICT
  PURE BLACK & WHITE (zero color/hue/chroma — R == G == B only) as multi-layer editable
  .psd files via photocraft-cli (plus 1280x720 .png previews), featuring Juxtopposed's
  signature top-center headline, spotlight hero icon, and diagonal pixel magic wand +
  sparkles. Uses AllRoundGothic typography (with optional pixel display styling notes)
  and monochrome icons from simpleicons.org.
---

# `@juxtopposed`-Style Black & White Thumbnail Builder (Editable `.psd` Pipeline)

Design crisp, iconic, high-CTR YouTube thumbnails inspired by **ALL 45 `@juxtopposed` thumbnails** downloaded into `/home/lucius-coder/Videos/tppo/juxtopposed_thumbnails/` — built strictly in **pure Black & White monochrome** so the user keeps complete control over accent color and glow tweaks inside PhotoCraft or Photoshop.

---

## Non-Negotiable Rules

1. **STRICTLY Black & White ONLY — ZERO Color Anywhere (`R == G == B`)**
   - Every layer color MUST be strictly achromatic (`R == G == B`):
     - Canvas: pure **`#000000`** or deep neutral dark **`#0A0A0A`–`#141414`** with crisp centered radial white/gray spotlight glow (`#2A2A2A`–`#6E6E6E`).
     - Hero icons, headlines, diagonal pixel magic wand, sparkles, toggle switches, and arrows: **pure `#FFFFFF`** and **`#000000`**.
     - Never bake colored glows or tinted gradients into the `.psd` (the user can tint any spotlight or icon layer in 1 click inside PhotoCraft/Photoshop!).
   - Desaturate ALL embedded screenshots/UI mockups (`format=gray`).
   - Verify rendered `.png` outputs mathematically: `max(R, G, B) - min(R, G, B) <= 1`.
2. **Use `@juxtopposed`'s 7 Signature Archetypes**
   - See [references/archetypes.md](./references/archetypes.md) for exact layout specs & proportions mapped to all 45 reference thumbnails:
     1. **`wand-hero`** — Top-center ALL-CAPS headline (2–3 words) + giant centered Simple Icon over radial spotlight + signature diagonal pixel **magic wand + 3–4 sparkle `+` marks** rising from the right edge (`VLC`, `Spotify`, `YouTube`, `Discord`, `Apple Music`, `Instagram`, `IMDb`, `Nothing`).
     2. **`vs-mashup`** — Top-center headline (`CHALLENGE ACCEPTED`, `WHAT'S HAPPENING???`) + two side-by-side icons joined by `+` or transformation arrow + diagonal pixel magic wand on the right (`Twitter -> X`, `Thunderbird + Skyrim`).
     3. **`its-time-browser`** — Top-center `IT'S [ICON] TIME` headline + clean dark rounded UI/app window rising from the bottom edge with crisp `#FFFFFF` rim highlight (`Framer`, `Figma`, `UI/UX course`).
     4. **`logo-crowd`** — Top-center verdict headline (`LET'S SETTLE THIS`, `YOU WEREN'T LYING...`, `BEST DESIGN ?`) + fan/cluster of crisp recognizable Simple Icons filling the lower two-thirds (`Browsers`, `Design Tools`, `Food Delivery`).
     5. **`meh-wow-split`** — Dual before/after cards separated by a bold curved arrow + punchy word badges (`MEH` -> `WOW`).
     6. **`toggle-statement`** — Oversized minimal pill toggle switch (left crossed-out `×` vs right crisp icon/badge) on dark spotlight canvas (`Rise of the Dark Mode`, `DEV MODE ???`).
     7. **`minimal-poster`** — Stark single-word or vector-handle typographic statement (`Design.` on flat `#EDEDED`, `HUGE TEXT` over radial glow, or anchor-point handles wrapping a headline).
3. **Typography: `AllRoundGothic` Exclusively (Pure B&W Pipeline)**
   - Use `AllRoundGothic-Bold` / `AllRoundGothic-Demi` for crisp geometric ALL-CAPS top headlines (`2–4` words max, wide clear spacing, dead-center horizontally).
   - *(Note: When intentionally recreating Juxtopposed's retro pixel aesthetic in a separate color/custom pass, swap only the top headline layer to a blocky pixel font — keep everything else identical!)*
4. **Icons: Monochrome Simple Icons (`https://simpleicons.org/`)**
   - Pull official vector logos from `https://cdn.simpleicons.org/<slug>/FFFFFF` (or `000000`), rasterize with `rsvg-convert`, and embed as `SmartObject` layers.
5. **Always Deliver BOTH Editable Multi-Layer `.psd` + 1280×720 `.png` & Print Folder Path**
   - Keep spotlight glow, hero icon, headline, magic wand, sparkles, and window frame on separate live editable layers.

---

## Signature Visual DNA (Measured Across All 45 Thumbnails)

- **Top-center headline zone:** `y = 40–130px`, dead-center, 2–4 punchy emotional/verdict words (`FINALLY`, `IT'S A MESS`, `WE ARE DONE`, `LET'S SETTLE THIS`, `IT'S TIME`, `I CAN FIX HIM`, `MEH` / `WOW`).
- **Hero object zone:** `y = 190–640px`, massive single focal mark (260–380px tall) centered on a soft radial spotlight halo.
- **Signature right-edge magic wand:** Crisp 45° rotated white pixel rod rising from bottom-right edge (`x ≈ 1010–1280`, `y ≈ 310–620`), flanked by 3–4 tiny white `+` sparkle crosses.
- **Zero clutter:** No corner logos, no tiny paragraphs, no borders (unlike `@dacctal`'s 18px outer frame — `@juxtopposed` uses **borderless edge-to-edge spotlight space**!).

---

## References
- **Complete 7-Archetype Taxonomy (All 45 Thumbnails):** [references/archetypes.md](./references/archetypes.md)
- **Downloaded Reference Library:** `/home/lucius-coder/Videos/tppo/juxtopposed_thumbnails/` (45 PNGs)
- **Companion Title Skill:** `juxtopposed-youtube-titles`
