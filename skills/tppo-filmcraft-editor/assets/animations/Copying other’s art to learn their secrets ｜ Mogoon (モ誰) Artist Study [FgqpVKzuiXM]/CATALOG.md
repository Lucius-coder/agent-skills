# EffectCraft Animation Library — `Copying other’s art to learn their secrets ｜ Mogoon (モ誰) Artist Study [FgqpVKzuiXM]`

Scene-by-scene frame-accurate recreations of the reference video's animations in **EffectCraft** (1920×1080 @ 24 fps), true reference colors, true reference timing/easing.
Image/artwork areas are swappable placeholder shapes (`PLACEHOLDER_*`) — zero baked artwork.

| Scene | Frames | Source clip | Animation summary | Files |
|---|---:|---|---|---|
| [scene-001](./scene-001/) | 18 | Scene-001 | kinetic word hard-cut swap "THIS" → "IS" (#B505FF on #000000, cut f13) | `.ecproj`, `meta.json`, previews |
| [scene-002](./scene-002/) | 132 | Scene-002 | blurred/exposure cover-grid reveal → slow 3% zoom-out → 3-column X-profile feed panels enter from top/bottom and scroll (per-frame measured) | `.psd`, `.ecproj`, `animate-002.jsx`, `meta.json`, `SPEC.md`, previews |
| [scene-003](./scene-003/) | 26 | Scene-003 | 3-column continuous X feed wall; per-frame measured scroll of 3 nested feed strips (C1/C2/C3 incl. jump-cuts), wide cards, native placeholder cards + text | `.psd`, `.ecproj`, `animate-003.jsx`, `meta.json`, `SPEC.md`, previews |
| [scene-004](./scene-004/) | 55 | Scene-004 | 3-column X feed wall continued; independent per-frame measured scroll of 3 nested feed strips (C1/C2/C3, jump-cuts, rest states), wide card (36日目), 15 posts with native text/placeholder artwork | `.psd`, `.ecproj`, `animate-004.jsx`, `meta.json`, `SPEC.md`, previews |
| [scene-005-006](./scene-005-006/) | 137 | Scene-005 + Scene-006 | 3-column X feed wall continued across both clips as ONE animation: C2 scrolls down to 38日目..48日目, C1/C3 scroll up to 16日目/85日目, liked C3 94日目, "..." menu dots; kinetic overlay typography WHAT→KIND→OF→SUPER→OPTIMIZED→WORKFLOW→DID→HE→HAVE? (AllRoundGothic-Bold, one editable layer per word, hard cuts f26/f38/f43/f57/f69/f78/f89/f94/f98) with keyframed pink↔violet Gradient Overlay shimmer | `.psd`, `.ecproj`, `animate-005-006.jsx`, `meta.json`, `SPEC.md`, previews |

Each scene folder contains `meta.json` (layout/timing/placeholder slots/assumptions) and `SPEC.md` where noted. Rebuild scripts: `scripts/build_scene_animations.py` (scene-001), `scripts/build_scene_002.py` (scene-002), `scripts/build_scene_003.py` (scene-003), `scripts/build_scene_004.py` (scene-004), `scripts/build_scene_005_006.py` (scene-005-006).
