# scene-012 — SPEC (Mogoon Artist Study)

Reference: Scene-012.mp4 · 854x480 · 24 fps · 122 frames (5.083 s) — **static design, no motion** (user note:
"just a design which a placeholder video so no animation but do it").

## Layout (ref px 854x480)
- Background #000000 with 27 very faint purple speed-line rays radiating from the video-rect centre
  (center 426.5,239 · r0 62 · width 2.0 ref px · peak excess ~13/255, static).
- `PLACEHOLDER_VIDEO`: vertical b-roll video, ref [316, 8, 221, 462], swappable, average fill #644266.
- Chrome captions (AllRoundGothic-Medium, #8A20C8, auto-calibrated to ink boxes):
  - TL: bullet [28,28,4,4] + "Artist Study: Mogoon (モ誰)" ink [36,127,26,34]
  - BL: "Illustration Copy Practice" ink [27,111,448,455]
  - BR: "12日目, 蕾電将軍 (Raiden Shogun)" ink [720,827,448,455]
- Subtitle `SUB_1`: "Along the video, I'll be showing you what I've learned from this study"
  AllRoundGothic-Demi 36.6 comp px, hScale 99.1 %, fill #FCFC94, black stroke 2.8 px, ink [158,694,435,452],
  **hard cut in at f98**, stays to f122 (opacity 0 -> 100 at t = 97/24 s).

## Beat map
| frames | element | property | change |
|---|---|---|---|
| 1-97 | SUB_1 | opacity | 0 |
| 98-122 | SUB_1 | opacity | 100 (hard cut) |

## QA (qa.sh 854x480 vs reference)
f1 0.3214 (reference b-roll starts on a white canvas frame) · f61 0.1165 · f98 0.1345 · f122 0.1345.
Background excess mean 0.255 vs 0.213 reference.

## EffectCraft structure
Main comp `scene-012`: RAY_01..27 (2-point stroked shape paths) → PLACEHOLDER_VIDEO → CHROME_BULLET →
CHROME_TL/BL/BR → SUB_1 (opacity keyframed). Rebuild: `python3 scripts/build_scene_012.py`.
