# EffectCraft Animation Library — `Copying other’s art to learn their secrets ｜ Mogoon (モ誰) Artist Study [FgqpVKzuiXM]`

Scene-by-scene frame-accurate recreations of the reference video's animations in **EffectCraft** (1920×1080 @ 24 fps), true reference colors, true reference timing/easing.
Image/artwork areas are swappable placeholder shapes (`PLACEHOLDER_*`) — zero baked artwork.

| Scene | Frames | Source clip | Animation summary | Files |
|---|---:|---|---|---|
| [scene-001](./scene-001/) | 18 | Scene-001 | kinetic word hard-cut swap "THIS" → "IS" (#B505FF on #000000, cut f13) | `.ecproj`, `meta.json`, previews |
| [scene-002](./scene-002/) | 132 | Scene-002 | blurred/exposure cover-grid reveal → slow 3% zoom-out → 3-column X-profile feed panels enter from top/bottom and scroll (per-frame measured) | `.psd`, `.ecproj`, `animate-002.jsx`, `meta.json`, `SPEC.md`, previews |
| [scene-003](./scene-003/) | 26 | Scene-003 | 3-column continuous X feed wall; per-frame measured scroll of 3 nested feed strips (C1/C2/C3 incl. jump-cuts), wide cards, native placeholder cards + text | `.psd`, `.ecproj`, `animate-003.jsx`, `meta.json`, `SPEC.md`, previews |
| [scene-004](./scene-004/) | 55 | Scene-004 | 3-column X feed wall continued; independent per-frame measured scroll of 3 nested feed strips (C1/C2/C3, jump-cuts, rest states), wide card (36日目), 15 posts with native text/placeholder artwork | `.psd`, `.ecproj`, `animate-004.jsx`, `meta.json`, `SPEC.md`, previews |
| [scene-005](./scene-005/) | 68 | Scene-005 | 3-column X feed wall continued (same feed, 18 posts incl. C2 slots above the fold 44日目..38日目, liked state, "..." menu dots) + kinetic overlay typography WHAT→KIND→OF→SUPER (AllRoundGothic-Bold, hard cuts f26/f38/f43/f57, two-tone pink/violet); part 1 of a 2-scene animation continued in scene-006 | `.psd`, `.ecproj`, `animate-005.jsx`, `meta.json`, `SPEC.md`, previews |

Each scene folder contains `meta.json` (layout/timing/placeholder slots/assumptions) and `SPEC.md` where noted. Rebuild scripts: `scripts/build_scene_animations.py` (scene-001), `scripts/build_scene_002.py` (scene-002), `scripts/build_scene_003.py` (scene-003), `scripts/build_scene_004.py` (scene-004), `scripts/build_scene_005.py` (scene-005).
