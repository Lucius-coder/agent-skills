# scene-002 — SPEC (Mogoon Artist Study)

Reference: Scene-002.mp4 · 854×480 · 24 fps · 132 frames · 5.5 s · scale ×2.24824 / ×2.25
Canvas: 1920×1080 · 24 fps · duration 5.5 s · bg #000000

## Palette
- bg #000000 · brand purple #B505FF · chrome-pill text #000000
- Cover grid placeholder fills: #773840 #778DB2 #563E39 #8B7C79 #685C72 #634849 #423336 #57596D #746681
- X dark-mode feed: text #E7E9EA · secondary #71767B · hashtag #8B98A5 · divider #2F3336

## Layout (reference px, 854×480)
- Cover grid (9 cells): x edges [0,154.5,302.5,511.5,681.5,854], row split y=241.5; col5 is full-height.
- Chrome pills (purple rounded): TL [9,16,117,16] r8 · BL [8,450,78,16] r8 · B2 [216,451,68,14] r7.
  Text (black, AllRoundGothic-Medium): "Artist Study: Mogoon (モ誰)" · "@jeonghee1414" · "件数: 18795052".
- Title pill (black r35): [241,205,371,70].
  Title "Mogoon [も誰]" purple #B505FF, cap top y=221, baseline y≈259.5:
  "Mogoon" AGR-Bold 129px/71.5% hScale · "[" 100px/105% · "も誰" Noto Sans CJK JP Bold 105.5px/104.3% · "]" 100px/105% (brackets baseline 250.8).
  Micro labels above pill: "mo" @x481.5, "dare" @x534, baseline 213.5, 12px purple.
- Feed panels (nested comps, opaque black): col1 x0..298 (content img x=35, 189×251, pitch 314);
  col2 296..580 (img x=23, 189×225, pitch 289); col3 580..854 (img x=34, 212×250, pitch 314, 1.12× type).
  Sticky header bar h=25: "←" x10 · "モ誰" x30 (28px Bold) · "687 Photos & videos" @y23 (17px #71767B) · [Following] outline pill x233..291 h13.
  Post rows relative to image top: avatar d19 @x=img_x-30, y=-32 · name "モ誰" baseline -22 · handle "@jeonghee1414 · <date>" baseline -22 gray ·
  caption baseline -9 · "#100日チャレンジ" baseline -1 · image · action row baseline +img_h+17 · divider +25.

## Beat map
| frames | element | property | from → to | ease |
|---|---|---|---|---|
| 1–10 | COLLAGE | Gaussian blur | 54→27→15.7→11.2→9→6.7→4.5→2.25→0.9→0 px | per-frame keys |
| 1–10 | COLLAGE | brightness | +22→14.5→15.5→13.6→11.4→8.8→6.5→4.1→1.6→0 | per-frame keys |
| 10–132 | COLLAGE | scale | 100% → 97.1% @f93 → 95.74% @f132 | linear (center) |
| 94–132 | FEED_C1 | panel top | 462→421→355→290→241→201→167→144→120→102→86→72→58→47→36→26→16→13→6→0, then header drift −2.5/f | decel measured |
| 94–132 | CNT_C1 | content offset | measured per-frame O1 (jumps at f126) | linear per frame |
| 103–132 | FEED_C2 | panel bottom | 243→282→314→339→361→379→396→410→422→433→443→451→459→466→472→477→480 | decel measured |
| 103–132 | CNT_C2 | content offset | O2 table (content slides down; jump f126) | linear per frame |
| 103–132 | FEED_C3 | panel top | 464→428→367→299→250→209→175→148→122→106→92→75→62→51→41→32→24→19→11→6→0, header drift −5/f | decel measured |
| 103–132 | CNT_C3 | content offset | O3 table (jump f130) | linear per frame |

Tables live in scripts/build_scene_002.py (P1/B2/P3/O1/O2/O3/BLUR/BRIGHT).
