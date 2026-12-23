# Exact 3-Folder `@tppo` Visual Style Taxonomy (Pure Black & White)

All 12 templates in `scripts/build_tppo_bw_thumb.py` map directly to the **566 analyzed scenes** inside the `images/` directories of the 3 approved `@tppo` reference folders — strictly translated to **achromatic Black & White (`R == G == B`)**.

## Achromatic Value System (`check_monochrome` Enforced)

| Token | Hex | Role |
|---|---|---|
| Pure Black | `#000000` | Dark poster canvases, strokes, window seams, inverted pills, hero text on white |
| Pure White | `#FFFFFF` | Light poster canvases, OS window chrome, hairlines, registration marks, hero text on black |
| Dark Matte | `#141414` | POV study/editor background canvas |
| Recessed Well | `#1F1F1F` / `#333333` | Subtle muted UI fills, progress track backgrounds |
| Neutral Grays | `#7A7A7A`, `#BDBDBD`, `#DCDCDC` | Ghosted artwork attenuation, inactive tags, secondary micro-labels |

---

## Folder 1 — Mika Pikazo (`Learn How To Make Your Art POP By Copying Mika Pikazo [AM69kS7y6Jc]/images/`, 250 scenes)

Originally bold saturated red + white + black editorial design; translated to pure **`#000000` / `#FFFFFF`**.

1. **`mika-chapter`** *(Scenes 008, 026, 072, 149)*
   - Solid `#FFFFFF` or `#000000` full canvas with tiny corner editorial index labels (`0.1 / STUDY`, bottom-left note).
   - Massive tight stacked ALL-CAPS `AllRoundGothic-Bold` headline (`130pt` range).
   - Tucked bordered capsule pill (`& Resources`) and/or monochrome Simple Icon badge right beside the headline.
2. **`mika-quad-pill`** *(Scenes 001, 006, 185–198)*
   - Full-bleed 2×2 grid of 4 cropped monochrome-desaturated images separated by crisp `4px` `#000000` seams.
   - Bold centered borderless solid `#000000` rounded capsule pill (`radii: 44`) with `#FFFFFF` ALL-CAPS title anchored dead-center over the cross-seam.
3. **`mika-window-compare`** *(Scenes 007, 029–031, 064, 097–105)*
   - Clean OS windows (`28px` solid bar with tiny left title + thin `×` far right, `3px` crisp border, optional bottom `|| ──○──` scrub bar).
   - **`vs` mode:** Dual overlapping left/right comparison windows with a bold solid `#000000` (white-stroked) `VS` circular/diamond badge in the center overlap, plus bold bottom-left label & Simple Icon.
   - **`pip` mode:** Large main showcase window + overlapping zoomed PiP inset window bottom-right + bold bottom-left ALL-CAPS title & Simple Icon.
4. **`mika-callout-notes`** *(Scenes 015, 021, 065)*
   - Darkened monochrome background artwork + optional crisp floating inset window.
   - 2–3 bold rounded solid capsule callout pills (`#000000` fill w/ `#FFFFFF` stroke or solid `#FFFFFF` w/ `#000000` text) joined to focal points with thin leader lines and dot anchors.

---

## Folder 2 — POV Tutorial (`pov： you found a tutorial you didn’t know you needed ✨ [-Nj1QF0NE7Y]/images/`, 137 scenes)

Originally bold yellow + black + dark charcoal value-study editorial design; translated to pure **`#000000` / `#FFFFFF` / `#141414`**.

5. **`pov-title-ghost`** *(Scenes 014, 030–031, 062–063, 086, 121)*
   - High-contrast `#FFFFFF` (or `#000000`) canvas layered over a very faint, low-contrast ghosted monochrome background artwork (`format=gray`, lifted brightness / reduced contrast).
   - Tiny corner editorial notes, small left-aligned kicker (`step 1:`), wide bold centered headline, and centered thin horizontal arrow leading into `Part X/5` underneath.
6. **`pov-card-columns`** *(Scenes 027–029)*
   - 2- or 3-column poster split divided by `2px` vertical hairline rules.
   - Each column: top inverted pill (`step 1`), bold 2-line title, crisp bordered monochrome artwork frame, and an overlapping circular number badge (`1`, `2`, `3`) on the bottom corner.
7. **`pov-framed-quote`** *(Scenes 015, 017–018, 035, 064, 114–115)*
   - Matte `#FFFFFF` (or `#000000`) poster with tiny rotated vertical side captions along left & right edges.
   - **Standard mode:** Crisp bordered 1/2/3-panel monochrome image showcase above an inverted solid quote bar (`#000000` bar w/ `#FFFFFF` text on white canvas, or vice versa).
   - **`split-wrap` mode:** Huge stacked headline text wrapped on left & right flanking a tilted central framed monochrome image.
8. **`pov-study-formula`** *(Scenes 032–048, 089–110, 125–127)*
   - Dark matte `#141414` canvas with top-left micro-label, top-right bold timer/tag (`3mins`, `15mins`), optional left-sidebar numbered formula (`[1] ... [2] ... [3] ...`) or `level X/3` indicator.
   - Side-by-side monochrome plates with tiny inverted corner caption tags (`before` / `after`) and a crisp bottom segmented progress bar.

---

## Folder 3 — Why ZZZ (`Why ZZZ's Art Looks So Good… And How to Draw Like Them! [y08Wek1FgOU]/images/`, 179 scenes)

Originally bold orange + pure black + stark white HUD design; translated to pure **`#000000` / `#FFFFFF`**.

9. **`zzz-hud-window`** *(Scenes 001–009, 069–075, 088, 099)*
   - Solid `#FFFFFF` or `#000000` poster carrying signature ZZZ HUD registration marks (tiny corner tick lines, vertical pill notches centered on left & right margins, hairline micro-coordinates).
   - Bold bordered central window with top header label (`RETRO THEME`, `1-CLICK AUTO FIX`) + thin `×` close mark, and optional bold bottom cutout tab (`CLEAN?` / `ANIMATION?`).
10. **`zzz-chapter-block`** *(Scenes 019, 025, 033, 077, 097, 100, 106)*
    - Solid high-contrast poster with ZZZ edge registration ticks & micro-labels.
    - Massive punchy centered ALL-CAPS chapter headline (`136pt`) with a tucked inverted sub-badge (`level 1`, `level 2`) nestled cleanly against the headline corner.
11. **`zzz-poster-strip`** *(Scenes 002, 004, 017, 122–129, 172)*
    - **`strip` mode:** 3–5 tall vertical monochrome poster panels with crisp `4px` borders and bold magazine header bars above each panel.
    - **`collage` mode:** Darkened 3×2 monochrome collage grid behind a massive bold headline punched right across the horizontal center band.
12. **`zzz-sidebar-venn`** *(Scenes 011, 027–029, 060–068, 101–107)*
    - **`rail` mode:** High-contrast vertical sidebar strip (`68px`) with rotated bold section label (`1. EDGES` / `COMPOSITION`), crisp media canvas, and optional rule-of-thirds overlay grid lines.
    - **`venn` mode:** Pure `#000000` canvas with 3 crisp overlapping `#FFFFFF`-stroked Venn circles + centered labels + ZZZ edge registration ticks.
