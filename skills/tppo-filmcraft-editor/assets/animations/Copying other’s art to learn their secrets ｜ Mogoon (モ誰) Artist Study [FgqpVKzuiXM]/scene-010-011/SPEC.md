# scene-010-011 — SPEC (Mogoon Artist Study)

Reference: Scene-010.mp4 ending (f107-109) + Scene-011.mp4 (f1-107) -> ONE continuous fade animation
854x480 @ 24 fps. Combined: **110 frames** (F1..F110) = 4.583 s.
Frame map: F1-3 = Scene-010 f107-109 (the fade starts at Scene-010 f107; f106 has no diagram pixels yet),
F4-110 = Scene-011 f1-107. Comp frame (0-based) = F - 1.

## Palette (sampled from the reference)
- bg #000000
- diagram: label fill #B400FC · pill outline #5B2871 (1.2 ref px) · connectors #8C28BE (~1.25 ref px) · chrome captions #8A20C8
- app mock: workspace #272727 · dark gaps #111111 · course panel #262626 · layers pane #535054 ·
  scrollbar #6D6A6E · orange strip #8E6140 · red markers #8C4C52 · highlight row #696969 ·
  artwork placeholder #70696C (avg) · text #F2F2F2 · dim text #9A9A9A · timeline line #4A4A4A

## Reference behaviour (measured with OpenCV)
1. **App screen fades to a 4.65% ghost** over the first 10 frames, then holds as a faint ghost behind the
   diagram for the rest of Scene-011 (measured across clean regions in every final frame; it never reaches black).
   Opacity keys (F1..F10): 0.953, 0.905, 0.855, 0.776, 0.736, 0.664, 0.577, 0.482, 0.349, 0.0465.
2. The app keeps a tiny slow zoom (tail of Scene-010's zoom): scale 100.016% at F1, +0.028%/frame to 100.268% at F10
   (ECC affine estimate), anchored at comp centre.
3. **Diagram fades in** over the same 10 frames. Opacity keys (F1..F10): 0.31, 0.51, 0.57, 0.82, 0.86, 0.89,
   0.94, 0.97, 1.0, 1.0 (median over dark-app glyph interiors; reference diagram geometry is static - ECC shows scale 1.000,
   translation < 0.3 px during the whole fade).

## App mock (nested comp APP_SCREEN, 1920x1080)
Native editable shapes + text, no baked imagery:
- BG_WORKSPACE #272727; APP_GAP ref [552,0,20,480]; APP_BAND_R [828,0,26,480] #111111.
- PANE_COURSE1 ref [571,0,255,327] and PANE_COURSE2 [571,338,255,142] #262626.
- PLACEHOLDER_APP_ARTWORK ref [0,0,190,458] — swappable artwork canvas placeholder (avg fill #70696C).
- PS_UI (nested comp, gaussian blur 9.0): layers pane #535054 [296..552], scrollbar [544..552],
  highlight row [347,226,197,26], orange strip [333,4,15,476], 3 red markers, 2x20 tool icons,
  17 thumbnail rows (x 364, w 34) + layer-name bars + eye icons.
- Course panel (crisp): timeline lines at x=601, check icon (row 12), 7 play triangles, circular "5" badge,
  caret chevron, white cursor arrow, and 28 auto-calibrated text layers (see meta.json course_text_lines):
  heading "Fundamentals 3: Light and Color" (clipped at top), "1 / 6", lessons 12-17 with durations,
  Section 05 block ("Section 05. Why Do We Draw This Way?", "Fundamentals 4: Integral Thinking", "0 / 2"),
  lessons 18-19 ("19.Adding the Finishing / Touches" clipped at frame bottom).

## Diagram (main comp, behind APP_SCREEN)
- 7 pill outlines (stadium radius = h/2), ref rects in meta.json.
- 9 editable label text lines (AllRoundGothic-Bold; multi-line labels split per line: LBL_5A/5B, LBL_7A/7B).
  Every line is auto-solved (size, hScale, stroke width, position) so its ink box AND ink area match the
  reference measurement: stroke 8 comp px, hScale 68-133 %, ink boxes within a few px.
- 5 curved connectors: full-comp solids with ribbon masks along quadratic Beziers (meta.json).
- Chrome captions (AllRoundGothic-Medium, #8A20C8): "Artist Study: Mogoon (モ誰)" + 3.5 px bullet, bottom-left
  "Illustration Copy Practice", bottom-right "Mogoon's Workshop".

## Connector line animation (draw-on)
The 7 connector lines forming the ring pill 1->2->3->4->5->6->7->1 are **not** part of the F1-F10 fade:
they are absent until combined F19 (Scene-011 f16) and then draw on sequentially through F49
(Scene-011 f46) via **Trim Paths End** keyframes on 7 shape layers (each from its "from" pill
toward its "to" pill). CONN_7 ends with a small arrowhead toward pill 1 that reveals over
Scene-011 f39-f50 (arrow opacity keys). Measured region-integral progress per frame (Scene-011 frame -> %) is
in meta.json `animations[connector-draw-on]` and in the builder's CONN_TRIM_KEYS / CONN_ARROW_KEYS.

## Beat map
| frames | element | property | from -> to | ease |
|---|---|---|---|---|
| F1-F10 | APP_SCREEN | opacity | 0.953 -> ... -> 0.0465 (per-frame measured) | measured keys |
| F1-F10 | APP_SCREEN | scale | 100.016% -> 100.268% | linear (+0.028%/f) |
| F1-F10 | pills + labels + chrome (20 layers) | opacity | 0.31, 0.51, 0.57, 0.82, 0.86, 0.89, 0.94, 0.97, 1.0, 1.0 | measured keys |
| F19-F26 | CONN_1 | Trim End | 0 -> 6 -> 16 -> 54 -> 75 -> 86 -> 93 -> 99 -> 100 % | measured keys |
| F22-F28 | CONN_2 | Trim End | 0 -> 4 -> 10 -> 52 -> 73 -> 86 -> 94 -> 100 % | measured keys |
| F25-F32 | CONN_3 | Trim End | 0 -> 3 -> 10 -> 51 -> 71 -> 82 -> 92 -> 98 -> 100 % | measured keys |
| F29-F36 | CONN_4 | Trim End | 0 -> 11 -> 37 -> 57 -> 83 -> 91 -> 97 -> 98 -> 99 -> 100 % | measured keys |
| F32-F38 | CONN_5 | Trim End | 0 -> 11 -> 46 -> 68 -> 79 -> 84 -> 94 -> 100 % | measured keys |
| F35-F40 | CONN_6 | Trim End | 0 -> 10 -> 53 -> 74 -> 87 -> 99 -> 100 % | measured keys |
| F37-F49 | CONN_7 | Trim End | 0 -> 2 -> 11 -> 47 -> 65 -> 77 -> 85 -> 89 -> 90.5 -> 91.5 -> 92 -> 94 -> 98 -> 100 % | measured keys |
| F42-F53 | CONN_7_ARROW | opacity | 0 -> 1 -> 21 -> 39 -> 40 -> 41 -> 60 -> 77 -> 85 -> 90 -> 100 % | measured keys |
| F50-F110 | everything | — | static hold (diagram 100%, app ghost 4.65%) | — |

## QA (qa.sh: render 854x480 vs reference frames, RGB RMSE)
F1 0.1367 · F2 0.1332 · F3 0.1270 · F4 0.1257 · F5 0.1213 · F6 0.1173 · F7 0.1124 · F8 0.1091 ·
F9 0.1073 · F10 0.1124 · F40 0.1145 · F110 0.1148 (fade frames); connector draw-on frames F22-F110
0.1115-0.1129. Connector ink: 0.90-0.97 of reference region-integral; label ink areas within 0-8%;
text ink boxes within 1-2 px.

## EffectCraft structure
- Main comp `scene-010-011`: diagram fade layers (pills, labels, chrome) + 7 connector shape layers
  (`CONN_1..7`, stroke #B836F5 2.05 ref px, Trim Paths) + `CONN_7_ARROW` (filled triangle) + `APP_SCREEN` (top).
- `APP_SCREEN` contains `PS_UI` (nested, gaussian blur 9.0) and all app UI layers.
- Rebuild: `python3 scripts/build_scene_010_011.py` (auto-calibrates every text layer + label stroke via a
  scratch render; requires opencv-python + numpy).
