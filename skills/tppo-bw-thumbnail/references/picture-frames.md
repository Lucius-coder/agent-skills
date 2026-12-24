# Official `@tppo` Picture Frames Library (`assets/picture-frames/`)

> **STRICT RULE:** Whenever a `@tppo` thumbnail requires **any** picture frame, OS window, video player window, hairline border, social card frame, gallery bevel frame, or transform bounding box, the LLM **MUST ONLY** use the PNG files inside `assets/picture-frames/` (from `Picture Frames-20261223T012608Z-1-001.zip`).
> **DO NOT** invent, substitute, or hand-draw custom frame chrome outside this library.

All **9 frame styles** exist in **3 aspect ratios** (**27 PNGs** total + editable vector source `Picture Frames.ai`):

| Style | Visual Description | Square-ish (~786×800) | Landscape (~1359×800) | Portrait (~786×1250) | Best Use |
|---|---|---|---|---|---|
| **1. Classic OS Window** | Crisp white top bar, thin `×` close button right, hard offset black drop shadow | `Picture Frames_1.png` (`786×828`) | `Picture Frames_2.png` (`1359×834`) | `Picture Frames_3.png` (`786×1226`) | Main app/screenshot showcase, before/after VS windows |
| **2. Video Player Window** | White top bar + `×`, bottom scrub bar (`|| ──○──`), hard offset black drop shadow | `Picture Frames_4.png` (`786×859`) | `Picture Frames_5.png` (`1359×865`) | `Picture Frames_6.png` (`786×1271`) | Video/timelapse clips, anatomy/editing study demos |
| **3. Minimal Black Hairline** | Clean flat black rectangle border, no chrome, no shadow | `Picture Frames_7.png` (`786×859`) | `Picture Frames_8.png` (`1359×765`) | `Picture Frames_9.png` (`786×1271`) | Editorial poster strips, grid comparisons, clean art plates |
| **4. Thin Flat OS Window** | Slim white top bar + tiny `×`, thin black border, no drop shadow | `Picture Frames_10.png` (`786×816`) | `Picture Frames_11.png` (`1359×805`) | `Picture Frames_12.png` (`786×1226`) | Recessed secondary windows, subtle layered UI comparisons |
| **5. Social Post Card Frame** | White outer border + thicker bottom white bar with `⇄ ♥ ||` icons | `Picture Frames_13.png` (`786×859`) | `Picture Frames_14.png` (`1359×865`) | `Picture Frames_15.png` (`786×1271`) | Featured artwork / social post / meme / quote showcase |
| **6. Minimal Dots Window** | Slim white top bar with `•••` left, thin black border, no shadow | `Picture Frames_16.png` (`786×813`) | `Picture Frames_17.png` (`1359×800`) | `Picture Frames_18.png` (`786×1243`) | Quiet browser/tool cards, step-by-step columns |
| **7. Thick White Gallery Frame** | Bold white picture frame with subtle inset shadow along top & left edges | `Picture Frames_19.png` (`786×779`) | `Picture Frames_20.png` (`1359×805`) | `Picture Frames_21.png` (`786×1226`) | Finished artwork spotlight, dark poster canvas hero |
| **8. Transform Bounding Box** | Ultra-thin black stroke with 8 crisp white-filled square anchor handles | `Picture Frames_22.png` (`786×793`) | `Picture Frames_23.png` (`1359×794`) | `Picture Frames_24.png` (`786×1271`) | Selected/editable object feel, "manipulate/design" graphics |
| **9. Double-Border Dots Window** | White top bar with `•••` left + crisp white outer mat + black border/shadow | `Picture Frames_25.png` (`786×813`) | `Picture Frames_26.png` (`1359×800`) | `Picture Frames_27.png` (`786×1243`) | High-contrast hero window over busy or textured backgrounds |

- **Vector master file:** `assets/picture-frames/Picture Frames.ai`
- **All frames are strictly monochrome (black/white/neutral gray)** — 100% compliant with `check_monochrome()`.
- When placing via `photocraft-cli` (`file.placeEmbedded`), always scale uniformly to match the target image's aspect ratio (**never squash or stretch** the frame chrome; pick the matching square / landscape / portrait file!).
