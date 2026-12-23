# Pure Black & White Editable PSD Agent Skills

Universal AI agent skills (compatible with Antigravity, OpenCode, Claude Code, Codex, and any CLI/MCP agent) built around **strict pure Black & White monochrome (`R == G == B`)**, **`AllRoundGothic` typography**, **monochrome [Simple Icons](https://simpleicons.org/)**, and **editable multi-layer `.psd` files** powered by `photocraft-cli` and `filmcraft-cli`.

## Included Skills

### 1. [`tppo-filmcraft-editor`](./skills/tppo-filmcraft-editor/SKILL.md)
High-retention graphic-design-style video editing pipeline for **FilmCraft**:
- Pure Black & White (`#000000` / `#FFFFFF`) multi-layer editable `.psd` timeline graphics (zero flattened PNGs on the timeline)
- Inspiration from `/home/lucius-coder/Videos/tppo/` with `step-corner` & `step-corner-br` cards as the primary recurring caption-style elements
- Bottom-right subscribe / engagement / comedic-ragebait cards on `Video 4` sliding **Right-to-Left** (`direction: 1`, `motion_blur: 0.0`, `reverse: false` on `in` / `reverse: true` on `out`)
- 2-pass FFmpeg studio voiceover mastering + `constant_power` audio cross-dissolves on every cut + `-25 dB` SFX track

### 2. [`dacctal-bw-thumbnail`](./skills/dacctal-bw-thumbnail/SKILL.md)
Ultra-clickbaity, wide-audience YouTube thumbnails modeled on **@dacctal**'s graphic-design compositions in **strict pure Black & White** (zero hue/chroma, verified pixel-by-pixel `max_chroma <= 1`):
- 5 archetypes: `shock-banner`, `choice-dialog`, `split-stamp`, `tier-secret`, `action-button`
- 18px solid `#FFFFFF` outer border frame, `AllRoundGothic` typography, monochrome `simpleicons.org` SVGs
- Outputs both multi-layer editable `.psd` and ready-to-upload 1280×720 `.png`

### 3. [`tppo-bw-thumbnail`](./skills/tppo-bw-thumbnail/SKILL.md)
Editorial graphic-design YouTube thumbnails in **strict pure Black & White** (zero hue/chroma) modeled exclusively on the `images/` directories of 3 `@tppo` reference folders (566 analyzed scenes):
- **Mika Pikazo** (`[AM69kS7y6Jc]/images/`): `mika-chapter`, `mika-quad-pill`, `mika-window-compare`, `mika-callout-notes`
- **POV Tutorial** (`[-Nj1QF0NE7Y]/images/`): `pov-title-ghost`, `pov-card-columns`, `pov-framed-quote`, `pov-study-formula`
- **Why ZZZ** (`[y08Wek1FgOU]/images/`): `zzz-hud-window`, `zzz-chapter-block`, `zzz-poster-strip`, `zzz-sidebar-venn`
- Outputs both multi-layer editable `.psd` and ready-to-upload 1280×720 `.png`

## Quick Install

Clone this repo and symlink the skills into your agent's skills directory:

```bash
git clone https://github.com/Lucius-coder/agent-skills.git ~/.local/share/agent-skills
mkdir -p ~/.agents/skills ~/.gemini/config/skills ~/.config/opencode/skills

for s in tppo-filmcraft-editor dacctal-bw-thumbnail tppo-bw-thumbnail; do
  ln -sfn ~/.local/share/agent-skills/skills/$s ~/.agents/skills/$s
  ln -sfn ~/.local/share/agent-skills/skills/$s ~/.gemini/config/skills/$s
  ln -sfn ~/.local/share/agent-skills/skills/$s ~/.config/opencode/skills/$s
done
```

## Dependencies
- `photocraft-cli` (multi-layer `.psd` creation & PNG conversion)
- `filmcraft-cli` (for `tppo-filmcraft-editor`)
- `ffmpeg`, `rsvg-convert`, Python 3
- `AllRoundGothic` font family installed locally
