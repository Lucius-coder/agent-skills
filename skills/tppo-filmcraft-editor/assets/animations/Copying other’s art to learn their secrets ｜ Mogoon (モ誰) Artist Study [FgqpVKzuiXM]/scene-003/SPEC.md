# scene-003 — SPEC (Mogoon Artist Study)

Reference: Scene-003.mp4 · 854×480 · 24 fps · 26 frames · 1.083 s · scale ×2.24824 / ×2.25
Canvas: 1920×1080 · 24 fps · duration 1.0833 s · bg #000000

## Structure
Three-column dark-mode X feed (no header bar, no chrome). Each column is a nested comp `FEED_C1/2/3`
(full 1080 height, widths 634 / 659 / 627 comp px = 282 / 293 / 279 ref px) placed at x0 0 / 282 / 575 ref px,
with 1-px vertical separators at x=281 (#272727) and x=574 (#252525) on top.
Inside each column every card is a child of a single content null `CNT_Cn`; the null's position is keyed
per frame (linear, measured: see `scripts/build_scene_003.py` OFF1/OFF2/OFF3 tables).
Card slot k (may be negative) sits at content y = offset + 314·k (ref px), image height 251, pitch 314.

## Layout (ref px, 854×480)
- Columns: C1 x 0..282, C2 282..575, C3 575..854.
- Image left x: C1 35, C2 319 (local 37), C3 614 (local 39). Regular width 189. Wide specials: C2 slot −1 = 247w (x 319..565), C3 slot −1 = 212w (x 614..825). Radius 10.
- Header row (relative to image top): avatar circle center (x0+17.5 / +18.5 / +21, top−25.5), d=24 white with dark inner dot.
  Name "モ誰" Noto Sans CJK JP Bold 26.5px vScale 68% at image-left−1, baseline top−28.5 (C1) / top−27.5 (C2/3).
  Handle "@jeonghee1414 · <date>" AGR-Medium 14.5px #71767B at image-left+23, same baseline.
  Caption Noto Sans CJK JP Medium 16.5px #E7E9EA baseline top−17.8 / −16.8.
  Hash "#100日チャレンジ" AGR-Medium 16.7px #8B98A5 baseline top−8.0 / −7.0.
- Action row: DejaVu Sans glyph icons ○ ↻ ♡ ↗ (sizes 22/27/24/27) baseline top+265.3, counts AGR-Medium 14.5px baseline top+263.2.
  Icon x offsets from text_x: 0.93, 60 (C2 62, C3 59), 128.3 (C2 132.3, C3 127.3), 197.5 (C2 201.5).
  Count x offsets: 15.5, 75.5, 143.5 (C2 16.5/76.5/148.5; C3 14.5/74.5/142.5).
- Divider under each card: 2 ref px high at top+271.5, color C1 #101010 (x 0..276), C2 #1F1F1F (x 0..291.5 local), C3 #18181A (local 4..278.5).

## Cards (slot → caption · date · counts)
C1: −1 "25日目,天童アリス" May 16 (85 / 21.3K / 137.5K) · 0 "28日目,天童アリス" May 15 (52 / 11.2K / 80.3K) · 1 "27日目,空崎ヒナ" May 14 (54 / 14.4K / 95.2K) · 2 "26日目,一之瀬アスナ" May 13 (63 / 12.1K / 88.4K)
C2: −1 "36日目,フォーミダブル" May 22 (60 / 12.8K / 90.6K) wide · 0 "35日目,マシュ・キリエライト" May 22 (41 / 11.8K / 77K) · 1 "34日目,風雲桜" May 21 (33 / 9.2K / 61K)
C3: −1 "100日目,双葉杏" Jul 26 (186 / 6,202 / 41.1K) wide · 0 "99日目,砂塚あきら" Jul 25 (79 / 14.7K / 113.2K) · 1 "98日目,燐々崎美露" Jul 24 (90 / 20.2K / 143.0K) · 2 "97日目,有栖川夏葉" Jul 23 (71 / 16.4K / 121.6K)

## Beat map — continuous column scroll (offset of slot 0 top, ref px, 1-based frame)
| frames | column | offset sequence |
|---|---|---|
| 1–26 | C1 | 92×8, 90, 71, −15, −64, −103, −127, −147, −150, −152, −153×8, −168 |
| 1–26 | C2 | −7×5, −1, 28, 70, 126, 191, 304, 330, 336×10, 344, 355, 382, 382 |
| 1–26 | C3 | 127, 78, 78, 73, 70×9, 36, 36, −94, −162, −250, −250, −265, −272×6 |

All linear per-frame keys (recording jump-cuts preserved as content discontinuities; e.g. C3 jump f16→f18 via the 36→36→−94 keys).
Placeholder artwork fills are the sampled average colours (#73818A #4B5F74 #6D6F90 #718188 / #B7B5B8 #68636A #8B838B / #F9F9F9 #B8A1BC #4E3853 #AD95AB).
