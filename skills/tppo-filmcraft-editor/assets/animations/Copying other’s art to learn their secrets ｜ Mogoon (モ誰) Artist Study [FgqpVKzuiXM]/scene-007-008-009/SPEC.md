# scene-007-008-009 — SPEC (Mogoon Artist Study)

Reference: Scene-007.mp4 (f1–20) + Scene-008.mp4 (f1–20) + Scene-009.mp4 (f1–46) → one continuous **86-frame** animation · 854×480 · 24 fps · 3.583 s
Canvas: 1920×1080 · 24 fps · duration 86/24 · bg #FFFFFF
Scale: ×2.24824 (x) / ×2.25 (y)

## Reference behaviour (measured)
- Five full-screen illustration cards, each on a pure white page with a 4-ref-px white frame around the artwork
  (illustration area ref x 4..850, y 4..476 → comp x 8.99, y 9.00, w 1902.01, h 1062.00).
- Every card enters with a **3-frame Gaussian blur-in** while the artwork content itself does not move (no
  exposure/brightness change, no zoom):

| card | frames (combined, 1-based) | source | placeholder fill (avg of ref card) | blur σ at local f0, f1, f2 (ref px) | after settle |
|---|---|---|---|---|---|
| CARD_A | 1–10 | Scene-007 f1–10 | #D6BDC4 | 3.25 → 1.40 → 0 | static |
| CARD_B | 11–20 | Scene-007 f11–20 | #8E787E | 2.75 → 1.00 → 0 | static |
| CARD_C | 21–30 | Scene-008 f1–10 | #A2AEB0 | 3.25 → 1.40 → 0 | static |
| CARD_D | 31–40 | Scene-008 f11–20 | #B68D8E | 2.75 → 1.20 → 0 | static |
| CARD_E | 41–86 | Scene-009 f1–46 | #B19BB1 | 2.75 → 1.20 → 0 | slow linear zoom-in |

- **Card E zoom** (Scene-009): linear per frame, `scale(k) = 1 + 0.000402·(k−3)` with k = 0-based frame within
  Scene-009 (k=0 → 99.879 %, k=45 → 101.688 %). Zoom centre is ref (427, 558) = comp (960.0, 1255.5)
  (i.e. purely centred scale about an off-canvas-bottom point; dx = 0).
- **Subtitles** are static overlays with hard cuts; they do NOT zoom with Card E. Yellow fill, black outline,
  rounded geometric face (the bundled AllRoundGothic-Demi is the closest installed match; calibrated to ink bbox):

| layer | text | frames | size px | hScale | pos comp (left/baseline) | ref ink bbox |
|---|---|---|---|---|---|---|
| SUB_1 | `So in order to figure that out,` | 38–72 | 35.0 | 100.0 % | 702.0, 1007.0 | x 312–539, y 435–450 |
| SUB_2 | `I've watched over 15 hrs of Mogoon's online course on Coloso` | 73–86 | 40.7 | 90.0 % | 407.3, 1006.9 | x 181–666, y 434–452 |

  Fill #FCFC94, stroke #000000 2.8 px, strokeOverFill false, round joins. SUB_1 appears at combined f38
  (Scene-008 f18) and is replaced by SUB_2 at f73 (Scene-009 f33).

## EffectCraft structure
- Main comp `scene-007-008-009` (1920×1080, #FFFFFF). Native nested comps `CARD_A` … `CARD_E`, each = white
  `BG_PAGE_*` solid + one swappable `PLACEHOLDER_CARD_*` rect (comp x 8.99, y 9.0, 1902.01×1062.0) filled with the
  card's average colour. No baked artwork.
- On the main comp the card layers (`CARD_A`…`CARD_E`, comp-name layers) are hard-cut via in/out points; each
  carries an `ec.blur.gaussian` effect whose Blurriness property(1) is keyed at local f0/f1/f2 with hold to the
  layer out-point. `CARD_E` has Anchor Point + Position = (960.0, 1255.5) and Scale keyed at f41, f86, f87
  (99.879 %, 101.688 %, 101.729 %).
- Two native text layers `SUB_1`, `SUB_2` sit on top; visibility is in/out points only.
- All animation lives in `animate-007-008-009.jsx` (T(f) = (f−1)/24, comp time = 1-based frame).
- `scene-007-008-009.psd` is the frame-1 design asset (white page + `PLACEHOLDER_CARD_A`); the native
  `.ecproj` is built directly with `scripts/build_scene_007_008_009.py` (no PSD import needed).
