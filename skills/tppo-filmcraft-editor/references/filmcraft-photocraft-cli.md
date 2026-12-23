# FilmCraft & PhotoCraft CLI / MCP Reference

Works identically whether your agent uses **MCP tools** (Antigravity) or **shell CLI** (OpenCode, Claude Code, Codex, bash).

---

## 1. PhotoCraft CLI (`photocraft-cli`) — Editable Layered `.psd`s

- **New document (`--new`)**: `width`, `height`, `background`: `"#000000"` | `"#FFFFFF"` | `"transparent"` (RGBA 8-bit PSD with `has_alpha: true`).
- **Shapes (`shape.create`)**: `rect`, `roundedRect` (supports 4-corner `radii: [tl, tr, br, bl]` for flush corner cards!), `ellipse`, `line` (supports `arrowEnd`, `arrowWidth`, `arrowLength`).
- **Live Text (`type.create`)**: `x`, `y`, `text`, `font` (`AllRoundGothic-Bold|Demi|Medium|Book`), `size`, `color` (`#000000` or `#FFFFFF`), `align`, `orientation` (`horizontal|vertical`), `name`.
- **Embedded Media / Web Icons (`file.placeEmbedded`)**: `path`, `center: [cx, cy]`, `scale: 100.0`, `fit: false`, `smartObject: true`.
- **Verify**: `photocraft-cli info <file.psd>` (lists live layers) & `filmcraft-cli probe <file.psd>` (`codec: "PSD"`, `has_alpha`).

---

## 2. FilmCraft CLI (`filmcraft-cli`) & MCP

### Exact Integer Tick Math (CRITICAL)
- `1 second = 254016000000 ticks` (`30 fps` → `8467200000 ticks/frame`).
- Always pass **integer ticks** for `time`, `sourceIn`, `duration` in `timeline.place` (NEVER `{seconds: ...}` nested inside `time`).

### Video Transitions: `slide` ONLY with `motion_blur: 0.0`
```json
{"id": "sequence.applyVideoTransition", "params": {"clip": 412, "edge": "in", "align": "start", "effect": "slide", "frames": 8, "params": {"direction": 1, "motion_blur": 0.0}}}
```
Always follow with `sequence.setTransition` to lock `direction`, `reverse`, and `motion_blur: 0.0`:
```json
{"id": "sequence.setTransition", "params": {"transition": 452, "reverse": false, "params": {"direction": 1, "motion_blur": 0.0}}}
```
- **Empirically verified `direction` enum:** `0` = From North (Top → Bottom), **`1` = From East (Right → Left)**, `2` = From South (Bottom → Top), `3` = From West (Left → Right).
- **Bottom-right `V4` subscribe reminders (`step-corner-br`):** MUST ALWAYS slide **Right-to-Left**:
  - `edge: "in"` (`StartAtCut`): `frames: 12`, `reverse: false`, `params: {"direction": 1, "motion_blur": 0.0}` (slides Right → Left into bottom-right).
  - `edge: "out"` (`EndAtCut`): `frames: 12`, `reverse: true`, `params: {"direction": 1, "motion_blur": 0.0}` (`reverse: true` cleanly retracts the card back off the right edge; without `reverse: true`, transparent slides over the clip and leaves it frozen until cut!).
- **`motion_blur` MUST ALWAYS be `0.0`.**

### Voiceover Audio Cross-Dissolves (`A1` Cut Junctions)
Apply `constant_power` on every adjacent cut junction (`clips[1:]`) of `A1` so edits never pop/click:
```json
{"id": "sequence.applyAudioTransition", "params": {"clip": 383, "edge": "in", "align": "center", "effect": "constant_power", "frames": 3}}
```

### Live Studio Audio Rack (`mixer.addInsert` / `mixer.setInsert`)
- `A1`: slot 0 `dereverb` (`amount: 16, rt60: 0.4`), slot 1 `parametric_eq` (`hp_on: true, hp_freq: 80, b1_freq: 250, b1_gain: -1, b5_freq: 3800, b5_gain: 1, high_freq: 10000, high_gain: 1`), slot 2 `deesser` (`frequency: 6500, threshold: -15, reduction: 4`), slot 3 `hard_limiter` (`max: -1, boost: 0, lookahead: 7, release: 80`).
- `Mix`: slot 0 `hard_limiter` (`max: -1, boost: 0, lookahead: 7, release: 80`).
- `A3` (SFX): `timeline.setTrack` with `volumeDb: -25`; keep individual SFX clip `volume.level` at `0.0`.
- `A2` (Music): clip `volume.level` at `-18.0` to `-20.0`.

### Offline 2-Pass FFmpeg Voiceover Mastering (Cheap Mic → Clean Broadcast)
```bash
CHAIN="highpass=f=85:poles=2,afftdn=nr=14:nf=-34:tn=1,equalizer=f=115:t=q:w=1.2:g=1.5,equalizer=f=260:t=q:w=1.1:g=-4.5,equalizer=f=420:t=q:w=1.4:g=-2.0,equalizer=f=3200:t=q:w=1.0:g=3.5,treble=g=2.5:f=9500:t=s:w=0.7,deesser=i=0.35:m=0.5:f=0.55:s=o,agate=threshold=-34dB:ratio=3:attack=6:release=160:knee=4,acompressor=threshold=-18dB:ratio=2.4:attack=12:release=110:knee=4:makeup=1.5"
# Pass 1: measure loudnorm JSON (-af "$CHAIN,loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json")
# Pass 2: apply measured_i/tp/lra/thresh/offset with linear=true -> 48kHz 24-bit WAV
```
*(Skip `adeclick` on long files in single-threaded FFmpeg as it can stall.)*

### Always Share the Editable `.psd` Folder Path
Print the exact folder path containing all generated `.psd` files at the end of every run so the user can open and tweak layers in their file manager / PhotoCraft.
