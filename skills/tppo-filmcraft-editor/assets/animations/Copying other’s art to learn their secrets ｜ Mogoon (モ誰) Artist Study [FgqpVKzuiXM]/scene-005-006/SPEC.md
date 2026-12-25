# scene-005-006 — SPEC (Mogoon Artist Study)

Reference: Scene-005.mp4 (f1–68) + Scene-006.mp4 (f1–69) → one continuous 137-frame animation · 854×480 · 24 fps · 5.708 s · scale ×2.24824 / ×2.25
Canvas: 1920×1080 · 24 fps · duration 137/24 = 5.708333 s · bg #000000
This combined asset replaces the earlier separate `scene-005` (68 f). Scene-005.mp4 and Scene-006.mp4 are two halves of ONE
animation: same 3-column X feed wall scrolling, same kinetic overlay typography growing word by word.

## Structure
Same three-column dark-mode X feed wall as scene-003/004/005: nested comps `FEED_C1/2/3` (full 1080 height,
widths 624 / 659 / 627 comp px = 277.5 / 293 / 279 ref px) at x0 0 / 282 / 575 ref px, 1-px separators at
x=281 (#272727) and x=574 (#262626) on top. Every card is a child of content null `CNT_Cn`; the null is keyed
per frame (linear, 137 values OFF1/2/3 in `scripts/build_scene_005_006.py`). Card image top = offset + 314·k.
All cards are regular (pitch 314, image 189×250, radius 10).
C1 comp is 277.5 ref wide so only the 1st "..." menu dot of each header is visible (reference clips the others);
C3 comp is 279 ref wide so only a sliver of the 1st dot shows at the right edge — same as the reference.

## New in scene-005-006 (vs scene-004 / old scene-005)
- "..." menu dots on every card header: 3 circles d=1.9 ref px, #A8A8A8, rel y top−32.2, spacing 3 ref px,
  col-local x C1 275.5/278.5/281.5, C2 277.5/280.5/283.5, C3 278.2/281.2/284.2 (children of CNT).
- C3 94日目,芹沢あさひ is liked: filled heart ♥ #FA317D + heart count in pink #C25577 (all other cards gray ♡).
- Feed extends as it scrolls: C2 scrolls down revealing k=−9..−6 (48日目..45日目); C1 scrolls up revealing
  k=5..8 (19日目..16日目); C3 scrolls up revealing k=7..10 (88日目..85日目).
- Kinetic overlay typography on top of the feed — 9 words, ONE editable AllRoundGothic-Bold text layer per WORD
  (uniform per-word horizontal scale, no per-letter distortion). Hard-cut appearance = layer in-points, static
  positions, no motion:
  | word | layer | appears (1-based f) | size px | hScale % | position comp px | ref ink bbox (x / y) |
  |---|---|---|---|---|---|---|
  | WHAT | OV_WHAT | f26 | 292.04 | 67.25 | 300.44, 311.79 | x 138–381 · y 52–139 |
  | KIND | OV_KIND | f38 | 296.00 | 68.00 | 890.80, 315.00 | x 402–597 · y 52–139 |
  | OF | OV_OF | f43 | 303.842 | 56.754 | 1388.33, 316.14 | x 620–717 · y 50–141 |
  | SUPER | OV_SUPER | f57 | 303.842 | 64.833 | 146.72, 531.14 | x 68–329 · y 148–237 |
  | OPTIMIZED | OV_OPTIMIZED | f69 | 303.842 | 60.713 | 785.40, 531.14 | x 352–785 · y 146–237 |
  | WORKFLOW | OV_WORKFLOW | f78 | 301.99 | 64.11 | 404.00, 750.43 | x 184–671 · y 244–334 |
  | DID | OV_DID | f89 | 302.743 | 66.596 | 341.93, 967.29 | x 158–297 · y 342–429 |
  | HE | OV_HE | f94 | 302.743 | 62.497 | 707.02, 967.29 | x 320–419 · y 342–429 |
  | HAVE? | OV_HAVE? | f98 | 297.934 | 65.699 | 976.41, 963.96 | x 440–699 · y 340–429 |
  Fill: each word carries an EffectCraft **Gradient Overlay** layer style (Linear, angle 0, scale 100, align with
  layer, opacity 100, normal blend). `layerStyles/gradientOverlay/colors` is keyframed every visible frame
  (prop.toggleAnimation + prop.addKey at T(f)=(f−1)/24) with 3 stops (0 / 0.5 / 1 across the word = left / mid /
  right thirds of the ink) sampled per frame from the reference: hot pink R≈230–255 (#FF0CFD), violet
  R≈158–166 (#9F01FE), G≈0–12, B≈250–254. The reference's shimmer is an animated pink↔violet gradient; in the
  reference it also shows per-letter vertical structure and abrupt per-frame colour switches, which a 3-stop linear
  gradient approximates (per-frame colour plateaus/switches are preserved by the per-frame keys).
  Timing is implemented as layer in-points in `animate-005-006.jsx` (T(f) = (f−1)/24).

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
C1: S0 k0 "24日目,ゴールドシップ" May 11 (101 / 20.2K / 111.2K) #4C3633 ·
    S1 k1 "23日目,ダイワスカーレット" May 10 (77 / 19.2K / 111.5K) #89858C ·
    S2 k2 "22日目,ライスシャワー" May 9 (74 / 17.3K / 112.9K) #5F4E58 ·
    S3 k3 "21日目,メジロマックイーン" May 8 (42 / 13.6K / 80.8K) #A29098 ·
    S4 k4 "20日目,猫(lumine)" May 7 (75 / 19.3K / 126.8K) #80AECB ·
    S5 k5 "19日目,タルタリヤ" May 6 (56 / 13.6K / 78.5K) #7E8BA3 ·
    S6 k6 "18日目,雑談" May 5 (89 / 23.7K / 131.7K) #725337 ·
    S7 k7 "17日目,神里綾華" May 4 (101 / 24.1K / 158.4K — heart count mostly under WORKFLOW) #AAB7C6 ·
    S8 k8 "16日目,八重神子" May 3 (99 / 24K / 140.2K) #7F5E8A
C2: M9 k−9 "48日目,？" Jun 4 (hidden header/action; only bottom sliver shows) #490B11 ·
    M8 k−8 "47日目,Avi" Jun 3 (33 / 7,816 / 67K — counts mostly occluded by overlay) #534B73 ·
    M7 k−7 "46日目,Jinx" Jun 2 (36 / 7,837 / 65K) #302734 ·
    M6 k−6 "45日目,ニーア オートマタ" Jun 1 (48 / 11.9K / 72.0K) #787878 ·
    M5 k−5 "44日目,ライザ" May 31 (32 / 7,713 / 65.6K) #5D514D ·
    S0 k−4 "43日目,メイ" May 30 (37 / 10.2K / 81.4K) #D3D0CF ·
    S1 k−3 "42日目,ルリナ" May 29 (61 / 10.9K / 78.1K) #6D6872 ·
    S2 k−2 "41日目,マリィ" May 28 (48 / 10.3K / 77.3K) #4E2D51 ·
    S3 k−1 "40日目,シュヴァルツ" May 27 (52 / 10K / 70.3K) #4A515B ·
    S4 k0 "39日目,スルト" May 26 (62 / 13K / 83K) #6E5054 ·
    S5 k1 "38日目,大鳳" May 25 (110 / 16.8K / 128.6K) #909CA9
C3: S0 k0 "95日目,樋口円香" Jul 21 (69 / 16.3K / 107.3K) #625260 ·
    S1 k1 "94日目,芹沢あさひ" Jul 20 (60 / 20.5K / 132.2K) #C3BBC7 · LIKED ·
    S2 k2 "93日目,ヴァンパイア" Jul 19 (51 / 20.1K / 152.5K) #B27A7B ·
    S3 k3 "92日目,Tell Your World" Jul 18 (64 / 21.6K / 140.3K) #B2B8CA ·
    S4 k4 "91日目,レーシングミク2022" Jul 17 (71 / 24.4K / 165.6K) #7F8687 ·
    S5 k5 "90日目,World is Mine" Jul 16 (74 / 21.5K / 137.2K) #725D68 ·
    S6 k6 "89日目,炉心融解" Jul 15 (58 / 14.2K / 96.5K) #7A8D93 ·
    S7 k7 "88日目,藤切蛍子" Jul 14 (39 / 10.7K / 62.7K) #7A576D ·
    S8 k8 "87日目,セレスティア・ルーデンベルク" Jul 13 (63 / 10.7K / 101.3K) #574951 ·
    S9 k9 "86日目,江ノ島盾子" Jul 12 (55 / 12.3K / 83.1K — reply guess) #4C3841 ·
    S10 k10 "85日目,アナーキー・ストッキング" Jul 11 (action row never visible) #4B3945

## Beat map — independent column scroll (offset = k=0 slot image top, ref px, 1-based frame)
| frames | column | offset sequence (run-length) |
|---|---|---|
| 1–68 | C1 | -37, -93.1×2, -104.3, -113.5, -116.5×11, -134.5, -218.5×2, -278.2, -391.5, -445.4×2, -452.3, -458.5×9, -473.3, -669.8×3, -709.5×3, -744.6, -751.8×12, -753.8×2, -769.6, -852.6, -958.3×2, -999.8, -1024.7, -1044.7×2, -1045×5 |
| 69–137 | C1 | -1045×6, -1056.83, -1089.98, -1142.94, -1253.39, -1291.09, -1313.58, -1325.67, -1337.8×2, -1338.13×10, -1355.67×2, -1388.48, -1497.48, -1613.23×2, -1647.94, -1674.06, -1677.26, -1680.19×11, -1712.46, -1760.86, -2049.21×2, -2063.96×3, -2069.12, -2071.07×12, -2078.26, -2288.18×2, -2330.62 |
| 1–68 | C2 | 40×3, 78.1, 354.2×7, 357.2, 366.4, 380.5, 412.4, 461.6, 585.7, 628.4, 646.4, 647.4×11, 647.8, 650.3, 674.5, 710.3, 763.5×2, 956.6, 984.5, 989.5×12, 992.5×2, 997.4×3, 1227.4, 1320.7, 1331.5×10, 1331.9 |
| 69–137 | C2 | 1336.98, 1346.95, 1366.97, 1402.96, 1522.65, 1579.97, 1614.03, 1623.89×9, 1626.79, 1629.84, 1640, 1668.02, 1784, 1850.68, 1896.95, 1916.03, 1916.98×12, 1925.98×2, 1976.91×3, 2032.97×2, 2240.97×9, 2244.03, 2247.34, 2255.31×2, 2346, 2414.95, 2481.97, 2559.03, 2584×9 |
| 1–68 | C3 | -140×2, -207.47, -271.48, -325.39, -360.2, -375.3, -383, -382.9×9, -386.2, -403.3, -673.2×3, -704.4×2, -717.5, -721.8, -724.2, -724.6×9, -726.5, -748.9, -800.8, -955.8, -1024.8, -1077, -1104.3, -1115.1, -1115.5×8, -1120.7, -1357.7×2, -1409.6×3, -1439.8, -1456.8, -1457.2×8 |
| 69–137 | C3 | -1457.19×2, -1461.55, -1543.96, -1613.41, -1676.47, -1719.46, -1747.3, -1749.71, -1750.05×8, -1759.18, -1792.02, -1917.22×2, -1981.79, -2034.73, -2084.06, -2088.99, -2091.29, -2091.64×7, -2092.93, -2109.54, -2208.95, -2275.74×2, -2336.62, -2416.68, -2426.77, -2430.71, -2433.13, -2433.48×5, -2592.76×3, -2664.99×2, -2728.98×2, -2778.96, -2820.53×2, -2824.41×9, -2826.36, -2906.45 |

All linear per-frame keys; recording jump-cuts / rest states preserved as measured (frames 1–68 reuse the verified
scene-005 tables; frames 69–137 measured from Scene-006 frame-by-frame via column edge tracking with C2 correction).

## QA (all 137 frames rendered with effectcraft-cli at 854×480, compared against reference frames)
- Overlay word presence/timing: 0 mismatches across 137 frames × 9 words (WHAT f26+, KIND f38+, OF f43+, SUPER f57+,
  OPTIMIZED f69+, WORKFLOW f78+, DID f89+, HE f94+, HAVE? f98+).
- Overlay ink bboxes in render match reference boxes within ~1 ref px on all words
  (e.g. frame 105: WHAT x 139.2–380.7 / y 52.0–138.7, KIND 403.0–596.5 / 53.3–138.7, OF 620.9–715.7 / 51.1–140.4,
  SUPER 68.9–327.8 / 147.1–236.4, OPTIMIZED 353.2–784.2 / 147.1–236.4, WORKFLOW 185.0–670.7 / 244.0–333.3,
  DID 159.2–296.7 / 341.8–428.4, HE 321.1–418.5 / 341.8–428.4, HAVE? 441.2–698.8 / 340.0–428.0).
- Gradient colours at three thirds track the reference per frame (pink/violet R range ~160–230 in render vs 158–255
  reference; G 3–12; B 247–252).
- Feed/headers/overlay alignment visually verified at frames 1, 30, 58, 69, 78, 89, 98, 105, 121, 137 against
  the reference (card tops and headers aligned within ~1–2 ref px).
- Previews: preview_f00, f09, f25 (WHAT), f37 (KIND), f42 (OF), f56 (SUPER), f67 (f68 end of Scene-005 part),
  f68 (f69 OPTIMIZED, start of Scene-006 part), f77 (WORKFLOW), f88 (DID), f97 (HAVE?), f136 (final).
Placeholder artwork fills are sampled average colours listed per card above.
