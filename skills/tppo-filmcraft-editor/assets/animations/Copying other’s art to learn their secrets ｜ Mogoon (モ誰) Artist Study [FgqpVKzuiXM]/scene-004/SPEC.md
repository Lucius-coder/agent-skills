# scene-004 — SPEC (Mogoon Artist Study)

Reference: Scene-004.mp4 · 854×480 · 24 fps · 55 frames · 2.292 s · scale ×2.24824 / ×2.25
Canvas: 1920×1080 · 24 fps · duration 2.2917 s · bg #000000

## Structure
Three-column dark-mode X feed (no header bar, no chrome), continuation of the scene-003 feed wall.
Each column is a nested comp `FEED_C1/2/3` (full 1080 height, widths 634 / 659 / 627 comp px =
282 / 293 / 279 ref px) placed at x0 0 / 282 / 575 ref px, with 1-px vertical separators at
x=281 (#272727) and x=574 (#262626) on top.
Inside each column every card is a child of a single content null `CNT_Cn`; the null's position is keyed
per frame (linear, measured: see `scripts/build_scene_004.py` OFF1/OFF2/OFF3 tables).
Offset = screen y (ref px) of the first card's image top; card image top = offset + card top_ref_px.
Standard card pitch 314 ref px, image 189×250; C2 36日目 is a wide special (247×245, its action row /
divider shift up 5 px and the next card starts 310 px below its top).

## Layout (ref px, 854×480)
- Columns: C1 x 0..282, C2 x 282..575, C3 x 575..854.
- Image left x: C1 35, C2 319 (local 37), C3 614 (local 39). Regular width 189, height 250, radius 10.
  Wide special C2 36日目: 247×245 at x 319..565.
- Header row (relative to image top): avatar circle center (x0+17.5 / +18.5 / +21, top−25.5), d=24 white with dark inner dot.
  Name "モ誰" Noto Sans CJK JP Bold 26.5px vScale 68% at image-left−1, baseline top−28.5 (C1) / top−27.5 (C2/3).
  Handle "@jeonghee1414 · <date>" AGR-Medium 14.5px #71767B at image-left+23, same baseline.
  Caption Noto Sans CJK JP Medium 16.5px #E7E9EA baseline top−17.8 / −16.8.
  Hash "#100日チャレンジ" AGR-Medium 16.7px #8B98A5 baseline top−8.0 / −7.0.
- Action row: DejaVu Sans glyph icons ○ ↻ ♡ ↗ (sizes 22/27/24/27) baseline top+265.3, counts AGR-Medium 14.5px baseline top+263.2
  (wide C2 36日目: both −5 px).
  Icon x offsets from text_x: C1 0.93/60/128.3/197.5, C2 0.93/62/132.3/201.5, C3 0.93/59/127.3/197.5.
  Count x offsets: C1 15.5/75.5/143.5, C2 16.5/76.5/148.5, C3 14.5/74.5/142.5.
- Divider under each card: 1 ref px high at top+271.5 (wide 36日目 −5), colors C1 #242424 (x 5..272),
  C2 #191919 (local 3..289), C3 #1E1E1E (local 4..277.5).

## Cards (slot → caption · date · counts)
C1: S0 "27日目,空崎ヒナ" May 14 (54 / 14.4K / 95.2K) · S1 "26日目,一之瀬アスナ" May 13 (94 / 20.7K / 143.7K) ·
    S2 "25日目,角楯カリン" May 12 (67 / 12.6K / 88.6K) · S3 "24日目,ゴールドシップ" May 11 (101 / 20.2K / 111.2K) ·
    S4 "23日目,ダイワスカーレット" May 10 (58 / 13.8K / 98.2K — counts never visible, placeholder)
C2: S0 "39日目,赤城" May 26 (62 / 13K / 83K — caption assumed, only caption bottom fragments visible) ·
    S1 "38日目,大鳳" May 25 (110 / 16.8K / 128.6K) · S2 "37日目,セントルイス" May 24 (169 / 19.3K / 148.2K) ·
    S3 "36日目,フォーミダブル" May 23 (60 / 12.8K / 90.6K) wide 247×245 · S4 "35日目,マシュ・キリエライト" May 22 (41 / 11.8K / 77K — from scene-003, action row never visible)
C3: S0 "99日目,砂塚あきら" Jul 25 (79 / 14.7K / 113.2K — from scene-003) · S1 "98日目,燐々崎美露" Jul 24 (90 / 20.2K / 143.0K) ·
    S2 "97日目,有栖川夏葉" Jul 23 (65 / 16.2K / 116.4K) · S3 "96日目,風野灯織" Jul 22 (35 / 10.3K / 76.6K) ·
    S4 "95日目,樋口円香" Jul 21 (69 / 15.9K / 107.3K) · S5 "94日目,芹沢あさひ" Jul 20 (52 / 14.8K / 101.5K — counts never visible, placeholder)

## Beat map — independent column scroll (offset of first card image top, ref px, 1-based frame)
| frames | column | offset sequence |
|---|---|---|
| 1–55 | C1 | −102×3, −118×2, −124, −128, −130, −131×8, −148, −185, −240, −350, −387, −408, −417, −421, −424×8, −425, −433, −674.5×3, −720×2, −747, −762×2, −765×9, −783, −844.5×2, −889 |
| 1–55 | C2 | −822×3, −622×9, −619×3, −592.5, −559×2, −507×2, −444×3, −329×6, −328×2, −311×2, −240×2, −51×2, 11×2, 13×10, 14×2, 16, 23×3 |
| 1–55 | C3 | −271×2, −271.5, −14×2, −76, −145.5, −255×2, −283, −610.5, −612.5, −613×7, −616, −637, −681, −811×2, −869.5, −914.5, −948, −952, −954, −955×9, −976, −1093.5×2, −1167, −1270, −1289, −1294, −1296, −1296.5×8, −1307 |

All linear per-frame keys; recording jump-cuts preserved as content discontinuities (e.g. C2 f3→f4, C3 f25→f26, C1 f19→f20 & f34→f35).
QA: all 55 rendered frames match the reference card image edge positions within 2 ref px in every column.
Placeholder artwork fills are the sampled average colours: C1 #777291 #7E7D7E #948890 #533D3C #746A73 /
C2 #6A484A #848F9C #786F6A #B5B2B6 #CCCACC / C3 #48334C #4C3751 #A498B1 #929AA4 #725B65 #C5BDCA.
