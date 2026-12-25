# scene-005 — SPEC (Mogoon Artist Study)

Reference: Scene-005.mp4 · 854×480 · 24 fps · 68 frames · 2.833 s · scale ×2.24824 / ×2.25
Canvas: 1920×1080 · 24 fps · duration 2.8333 s · bg #000000
This scene is the first half of one continuous animation (scene-006 continues the same feed scroll + overlay).

## Structure
Same three-column dark-mode X feed wall as scene-003/004: nested comps `FEED_C1/2/3` (full 1080 height,
widths 624 / 659 / 627 comp px = 277.5 / 293 / 279 ref px) at x0 0 / 282 / 575 ref px, 1-px separators at
x=281 (#272727) and x=574 (#262626) on top. Every card is a child of content null `CNT_Cn`; the null is keyed
per frame (linear, tables OFF1/2/3 in `scripts/build_scene_005.py`). Card image top = offset + 314·k.
All cards are regular (pitch 314, image 189×250, radius 10); C2 includes negative slots (k = −5..1) because it
scrolls down revealing cards above the fold (44日目..38日目).
C1 comp is 277.5 ref wide so only the 1st "..." menu dot of each header is visible (reference clips the others);
C3 comp is 279 ref wide so only a sliver of the 1st dot shows at the right edge — same as the reference.

## New in scene-005 (vs scene-004)
- "..." menu dots on every card header: 3 circles d=1.9 ref px, #A8A8A8, rel y top−32.2, spacing 3 ref px,
  col-local x C1 275.5/278.5/281.5, C2 277.5/280.5/283.5, C3 278.2/281.2/284.2 (children of CNT).
- C3 94日目,芹沢あさひ is liked: filled heart ♥ #FA317D + heart count in pink #C25577 (all other cards gray ♡).
- Kinetic overlay typography on top of the feed (hard-cut appearance, static positions, no easing):
  | word | appears | ref ink bbox (x / y) | cap height |
  |---|---|---|---|
  | WHAT | f26 | x 138–381 · y 52–139 | 88 |
  | KIND | f38 | x 402–597 · y 52–139 | 88 |
  | OF | f43 | x 620–716 · y 50–141 | 88 (O overshoot) |
  | SUPER | f57 | x 68–329 · y 148–237 | 88 |
  Font: AllRoundGothic-Bold, one text layer per letter (`OV_{WORD}_{LETTER}`), size 297–305 px,
  hScale 51–110 % calibrated so each letter's ink box equals the reference letter bbox (measured per-letter
  reference bboxes, e.g. W 138–227, H 230–281, A 284–345, T 346–381, K 402–455, I 458–481, N 488–537,
  D 545–597, O 620–671, F 678–716, S 68–119, U 124–177, P 184–231, E 236–275, R 280–329).
  Fill: the reference overlay has a two-tone hot-pink / violet texture; each letter uses its measured median RGB:
  W #F009FF · H #9F01FE · A #A203FE · T #FC0CFD · K #D607FE · I #FF0CFD · N #A101FF · D #A101FE ·
  O #A603FE · F #A201FE · S #A303FE · U #A101FE · P #9F01FE · E #9F01FE · R #A101FE.
  Timing is implemented as layer in-points in `animate-005.jsx` (T(f) = (f−1)/24).

## Layout (ref px, 854×480)
- Columns: C1 x 0..282 (comp clip 277.5), C2 x 282..575, C3 x 575..854 (comp width 279).
- Image left x: C1 35, C2 319 (local 37), C3 614 (local 39); 189×250, radius 10.
- Header row (relative to image top): avatar circle center (x0+17.5 / +18.5 / +21, top−25.5), d=24 white + dark inner dot.
  Name "モ誰" Noto Sans CJK JP Bold 26.5 px vScale 68 % at image-left−1, baseline top−28.5 (C1) / top−27.5 (C2/3).
  Handle "@jeonghee1414 · <date>" AGR-Medium 14.5 px #71767B at image-left+23, same baseline.
  Caption Noto Sans CJK JP Medium 16.5 px #E7E9EA baseline top−17.8 / −16.8.
  Hash "#100日チャレンジ" AGR-Medium 16.7 px #8B98A5 baseline top−8.0 / −7.0.
  Menu dots "..." at col-local x (above), rel y top−32.2.
- Action row: DejaVu Sans icons ○ ↻ ♡/♥ ↗ (sizes 22/27/24/27) baseline top+265.3, counts AGR-Medium 14.5 px
  baseline top+263.2. Icon x offsets from text_x: C1 0.93/60/128.3/197.5, C2 0.93/62/132.3/201.5,
  C3 0.93/59/127.3/197.5. Count x offsets: C1 15.5/75.5/143.5, C2 16.5/76.5/148.5, C3 14.5/74.5/142.5.
- Divider under each card: 1 ref px at top+271.5, colors C1 #242424 (x 5..272), C2 #191919 (local 3..289),
  C3 #1E1E1E (local 4..277.5).

## Cards (slot → k → caption · date · counts · average fill)
C1: S0 k0 "24日目,ゴールドシップ" May 11 (101 / 20.2K / 111.2K) #4C3633 — header never visible (from scene-004 S3) ·
    S1 k1 "23日目,ダイワスカーレット" May 10 (77 / 19.2K / 111.5K) #89858C ·
    S2 k2 "22日目,ライスシャワー" May 9 (74 / 17.3K / 112.9K) #5F4E58 ·
    S3 k3 "21日目,メジロマックイーン" May 8 (42 / 13.6K / 80.8K) #B59EA6 ·
    S4 k4 "20日目,猫(lumine)" May 7 (75 / 19.3K / 126.8K) #8AB9D7
C2: S0 k−4 "43日目,メイ" May 30 (37 / 10.2K / 81.4K) #C7C6C7 (f57 shows "May 29" — take discontinuity) ·
    S1 k−3 "42日目,ルリナ" May 29 (61 / 10.9K / 78.1K) #6D6872 ·
    S2 k−2 "41日目,マリィ" May 28 (48 / 10.3K / 77.3K) #4E2D51 ·
    S3 k−1 "40日目,シュヴァルツ" May 27 (52 / 10K / 70.3K) #4A515B ·
    S4 k0 "39日目,スルト" May 26 (62 / 13K / 83K) #6E5054 ·
    S5 k1 "38日目,大鳳" May 25 (110 / 16.8K / 128.6K — counts from scene-004) #909CA9 ·
    S6 k−5 "44日目,?" (68 / 7.7K / 55.0K) #1D1A1B — only bottom sliver + action row show in f57–68
C3: S0 k0 "95日目,樋口円香" Jul 21 (69 / 16.3K / 107.3K) #625260 — header never visible (from scene-004 S4) ·
    S1 k1 "94日目,芹沢あさひ" Jul 20 (60 / 20.5K / 132.2K) #C3BBC7 · LIKED ·
    S2 k2 "93日目,ヴァンパイア" Jul 19 (51 / 20.1K / 152.5K) #B27A7B ·
    S3 k3 "92日目,Tell Your World" Jul 18 (64 / 21.6K / 140.3K) #B2B8CA ·
    S4 k4 "91日目,レーシングミク2022" Jul 17 (71 / 24.4K / 165.6K) #7F8687 ·
    S5 k5 "90日目,World is Mine" Jul 16 (74 / 21.5K / 137.2K) #564B56 ·
    S6 k6 "89日目,炉心融解" Jul 15 (58 / 14.2K / 96.5K — placeholder counts, never visible) #A7BBB8

## Beat map — independent column scroll (offset = k=0 slot image top, ref px, 1-based frame)
| frames | column | offset sequence (run-length) |
|---|---|---|
| 1–68 | C1 | -37, -93.1×3, -104.3×2, -113.5×2, -116.5×12, -134.5×2, -218.5×3, -278.2×2, -391.5×2, -445.4×3, -452.3×2, -458.5×10, -473.3×2, -669.8×4, -709.5×4, -744.6×2, -751.8×13, -753.8×3, -769.6×2, -852.6×2, -958.3×3, -999.8×2, -1024.7×2, -1044.7×3, -1045×6 |
| 1–68 | C2 | 40×3, 78.1×2, 354.2×8, 357.2×2, 366.4×2, 380.5×2, 412.4×2, 461.6×2, 585.7×2, 628.4×2, 646.4×2, 647.4×12, 647.8×2, 650.3×2, 674.5×2, 710.3×2, 763.5×3, 956.6×2, 984.5×2, 989.5×13, 992.5×3, 997.4×4, 1227.4×2, 1320.7×2, 1331.5×11 |
| 1–68 | C3 | -140×2, -207.47×2, -271.48×2, -325.39×2, -360.2×2, -375.3×2, -383×2, -382.9×10, -386.2×2, -403.3×2, -673.2×4, -704.4×3, -717.5×2, -721.8×2, -724.2×2, -724.6×10, -726.5×2, -748.9×2, -800.8×2, -955.8×2, -1024.8×2, -1077×2, -1104.3×2, -1115.1×2, -1115.5×9, -1120.7×2, -1357.7×3, -1409.6×4, -1439.8×2, -1456.8×2, -1457.2×9 |

All linear per-frame keys; recording jump-cuts preserved as content discontinuities. Known source-take
discontinuities kept: C2 43日目 date "May 29"→"May 30" at f57→f58; C3 scroll step shift at f36→f37.

## QA (all 68 frames rendered with effectcraft-cli, compared against reference frames)
- Overlay word presence/timing: 0 mismatches across 68 frames (WHAT f26+, KIND f38+, OF f43+, SUPER f57+);
  overall overlay bboxes equal reference (e.g. f68 x 68–716 · y 50–237).
- Card image tops: 296 expected tops checked in render → 276 within 2.0 ref px (max |err| 1.40); 20 are hidden
  under the overlay bands. Reference side: 231/231 non-hidden tops within 2.5 ref px.
- Mean abs diff (16×16 cells, placeholder artwork vs real art): avg 22.0, max 27.1.
- Previews: preview_f00, f09, f25 (WHAT), f37 (KIND), f42 (OF), f56 (SUPER), f67 (final).
Placeholder artwork fills are sampled average colours listed per card above.
