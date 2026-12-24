# Pure Black & White Editable PSD & YouTube Title Agent Skills

Universal AI agent skills (compatible with Antigravity, OpenCode, Claude Code, Codex, and any CLI/MCP agent) built around:
- **Strict pure Black & White monochrome (`R == G == B`)** editable multi-layer `.psd` thumbnails & graphics (`photocraft-cli` + `filmcraft-cli` + `AllRoundGothic` + monochrome [Simple Icons](https://simpleicons.org/))
- **High-CTR YouTube title engines** modeled directly on `@juxtopposed`, `@dacctal`, `@bogxd`, `@tppo`, and the 18 viral retention tactics from [`ooWMvH3341k`](https://www.youtube.com/watch?v=ooWMvH3341k)

## Thumbnail & Editing Skills

### 1. [`tppo-filmcraft-editor`](./skills/tppo-filmcraft-editor/SKILL.md)
High-retention graphic-design-style video editing pipeline for **FilmCraft**:
- Pure Black & White (`#000000` / `#FFFFFF`) multi-layer editable `.psd` timeline graphics
- `step-corner` & `step-corner-br` cards, Right-to-Left `Video 4` cards, studio voiceover mastering, `-25 dB` SFX

### 2. [`tppo-bw-thumbnail`](./skills/tppo-bw-thumbnail/SKILL.md)
Editorial graphic-design YouTube thumbnails in **strict pure Black & White** modeled on **ALL 35 `/images` folders** (19,992 analyzed scenes) in `/home/lucius-coder/Videos/tppo/`:
- Includes **ALL 27 official `@tppo` picture frame PNGs + `Picture Frames.ai`** in `assets/picture-frames/`
- **Strict rule:** only use frames from `assets/picture-frames/` (9 styles × 3 aspect ratios: square, landscape, portrait)
- Outputs both multi-layer editable `.psd` and ready-to-upload 1280×720 `.png`

### 3. [`dacctal-bw-thumbnail`](./skills/dacctal-bw-thumbnail/SKILL.md)
Ultra-clickbaity YouTube thumbnails modeled on **@dacctal**'s graphic-design compositions in **strict pure Black & White**:
- 5 archetypes: `shock-banner`, `choice-dialog`, `split-stamp`, `tier-secret`, `action-button`
- 18px solid `#FFFFFF` outer border frame, `AllRoundGothic`, monochrome Simple Icons

### 4. [`juxtopposed-bw-thumbnail`](./skills/juxtopposed-bw-thumbnail/SKILL.md)
Clean, playful UI/UX YouTube thumbnails modeled on **ALL 45 `@juxtopposed` thumbnails** in **strict pure Black & White**:
- 7 archetypes: `wand-hero`, `vs-mashup`, `its-time-browser`, `logo-crowd`, `meh-wow-split`, `toggle-statement`, `minimal-poster`
- Signature top-center ALL-CAPS headline, spotlight hero Simple Icon, and diagonal pixel magic wand + sparkles

## YouTube Title & Clickbait Skills

### 5. [`juxtopposed-youtube-titles`](./skills/juxtopposed-youtube-titles/SKILL.md)
Complete catalog of **45 `@juxtopposed` video titles** (up to 2.4M views) + reusable UI redesign, exhaustive testing, identity-swap, and deadpan course title formulas.

### 6. [`dacctal-youtube-titles`](./skills/dacctal-youtube-titles/SKILL.md)
Complete catalog of **53 `@dacctal` video titles** (up to 351K views) + blunt contrarian, unnamed-subject curiosity, and final-tool formulas.

### 7. [`bog-youtube-titles`](./skills/bog-youtube-titles/SKILL.md)
Complete catalog of **230 `@bogxd` video titles** (up to 11M views) + `Experience`, chaos-test, villain-alternative, outsider-tries, and parenthetical punchline formulas.

### 8. [`tppo-youtube-titles`](./skills/tppo-youtube-titles/SKILL.md)
Complete catalog of **35 `@tppo` local video titles** + artist-study, humble-twist, shortcut-method, time-limit, and pain-point transformation formulas.

### 9. [`viral-clickbait-titles`](./skills/viral-clickbait-titles/SKILL.md)
Maximum-CTR clickbait title generator built from the full transcript of [`Every viral RETENTION TACTIC explained (with examples)`](https://www.youtube.com/watch?v=ooWMvH3341k) (Learn By Leo) — all **18 viral tactics** mapped into transcript-mining workflows, clickbait formulas, and CTR scoring.

## Quick Install

```bash
git clone https://github.com/Lucius-coder/agent-skills.git ~/.local/share/agent-skills
mkdir -p ~/.agents/skills ~/.gemini/config/skills ~/.config/opencode/skills

for s in \
  tppo-filmcraft-editor \
  tppo-bw-thumbnail \
  dacctal-bw-thumbnail \
  juxtopposed-bw-thumbnail \
  juxtopposed-youtube-titles \
  dacctal-youtube-titles \
  bog-youtube-titles \
  tppo-youtube-titles \
  viral-clickbait-titles; do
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
