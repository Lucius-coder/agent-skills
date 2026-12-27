# scene-015 — SPEC (Mogoon Artist Study)

Reference: Scene-015.mp4 · 854x480 · 24 fps · 97 frames (4.042 s). User note: "no animation just create the
effectcraft design the video is just broll just do the design of how the shape of the video is and the link
in the description text".

## Design (native mock, ref px 854x480)
- White page. Header: bilibili logo (#00A1D6), nav row (首页…下载客户端), search box #F1F3F3 + query text,
  login circle / top icons, pink 投稿 button (#FB7299).
- Title "【毛誰】12日目.雷电将军 绘画录屏" (bold #18191C) + meta row "3.3万 14 2022-05-06 13:31:41" (#9499A0).
- `PLACEHOLDER_VIDEO` (64, 88, 522, 292) — swappable vertical-free b-roll player (the reference shows a drawing
  app recording: white canvas + dark tool panel + Korean caption bar — all inside the placeholder).
- Danmaku strip #F1F1F1 (1人正在看… + 请先 登录 或 注册) and action row (like 1634 · coin 377 · star 4049 · share 160).
- Right column: uploader card (avatar placeholder, 油_摸鱼画画, sub text, blue 关注 1.6万 button),
  弹幕列表 bar, ad card (thumb placeholder + 彼此的守护的约定不要忘记哦!), 接下来播放 + 自动连播 toggle,
  recommendation cards 1-4 (thumbnail placeholders + titles + counts + durations), floating 新版反馈 / 回到旧版.
- Bottom black wedges (0,450)-(450,480)-(854,449) and pink "Link in description" at ink (393..460, 459..472).

## Motion (measured ECC affine about frame centre)
| frames | element | property | change |
|---|---|---|---|
| 1-97 | PAGE (whole page) | Scale | 100% → 102.105% (x) / 100.856% (y) |
| 1-97 | PAGE | Rotate Z | 0 → +0.1153° |
| 1-97 | PAGE | Position | centre → centre (−0.04, −1.09) ref px |
Keys every 6 frames (table in meta.json / builder AFFINE).

## QA
f1 0.2500 · f49 0.2966 · f97 0.2758 (vs reference frames; residual dominated by the placeholder video).

## EffectCraft structure
Main comp `scene-015` (white) containing nested `PAGE` (all design layers) animated by measured keys.
Rebuild: `python3 scripts/build_scene_015.py`.
