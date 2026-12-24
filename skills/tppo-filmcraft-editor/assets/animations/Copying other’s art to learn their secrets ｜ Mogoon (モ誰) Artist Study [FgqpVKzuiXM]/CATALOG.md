# EffectCraft Animation Library — `Copying other’s art to learn their secrets ｜ Mogoon (モ誰) Artist Study [FgqpVKzuiXM]`

All animations built as **multi-layer editable `.psd` → EffectCraft `.ecproj`** (1920×1080 @ **24 fps**, pure B&W `#000000`/`#FFFFFF`, **`AllRoundGothic`** bundled in `../../fonts/`).

> **Zero baked images:** Every media area is a swappable placeholder shape (`PLACEHOLDER_01`, `PLACEHOLDER_02`, …). Swap the placeholder shape in EffectCraft to drop in any clip/image.

| # | Animation | Scenes | Duration | Placeholders | Easing / Motion |
|---:|---|---|---:|---:|---|
| 01 | [`animation_01_kinetic-word-pop`](./animation_01_kinetic-word-pop/) | S001, S005, S006, S050, S123 | 2.5s (60f) | 0 | Pop overshoot (122% -> 97% -> 100% in 8f @ 24fps, 6f stagger per line) |
| 02 | [`animation_02_collage-pill-reveal`](./animation_02_collage-pill-reveal/) | S002, S003, S004, S163 | 3.0s (72f) | 8 | Staggered vertical slide-in (2f offset, 10f glide) + center pill pop (14f..26f) |
| 03 | [`animation_03_workflow-loop-diagram`](./animation_03_workflow-loop-diagram/) | S011 | 3.5s (84f) | 0 | Loop fade-in (10f) + 7 staggered node pops (5f interval, 60%->107%->100%) |
| 04 | [`animation_04_chapter-card-slide`](./animation_04_chapter-card-slide/) | S014, S021, S044, S048, S063, S108, S127 | 2.0s (48f) | 0 | Full-screen horizontal slide transition (10f in, 28f hold, 10f out, zero blur) |
| 05 | [`animation_05_callout-arrow-lock`](./animation_05_callout-arrow-lock/) | S033, S101 | 2.5s (60f) | 1 | Arrow reveal (6f..12f) + callout pill slide-left (8f..16f) |
| 06 | [`animation_06_without-with-compare`](./animation_06_without-with-compare/) | S034, S035 | 2.8s (67f) | 2 | Opposing horizontal slides (left 0..12f, right 6..18f) |
| 07 | [`animation_07_pip-light-ref-card`](./animation_07_pip-light-ref-card/) | S090, S091, S092, S124, S125, S126 | 3.0s (72f) | 3 | Staggered main + 2 stacked ref cards sliding from right + bottom pill rise |
| 08 | [`animation_08_copy-original-split`](./animation_08_copy-original-split/) | S107, S160 | 2.8s (67f) | 2 | Opposite vertical slide-ins (COPY down 0..14f, ORIGINAL up 4..18f) + ±90° side labels |
| 09 | [`animation_09_checklist-sidebar-reveal`](./animation_09_checklist-sidebar-reveal/) | S115 | 3.0s (72f) | 0 | Staggered left-to-right bullet slide-ins (8f interval, 80px glide) |
| 10 | [`animation_10_blend-mode-rail-showcase`](./animation_10_blend-mode-rail-showcase/) | S142, S143, S144, S145 | 3.0s (72f) | 1 | Dual rail pill cascades (left 5f stagger, right 5f stagger, 8f slide) |
| 11 | [`animation_11_filmstrip-diagonal-wipe`](./animation_11_filmstrip-diagonal-wipe/) | S158 | 2.5s (60f) | 9 | 3x3 grid diagonal sweep-in (2f stagger, -240/+240px vector glide) |
| 12 | [`animation_12_diagonal-split-wipe`](./animation_12_diagonal-split-wipe/) | S078, S112, S128 | 1.5s (36f) | 2 | Corner-to-corner diagonal slide wipe (14f @ 24fps, zero blur) |
