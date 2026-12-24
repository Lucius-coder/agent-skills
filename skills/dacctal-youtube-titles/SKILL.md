---
name: dacctal-youtube-titles
description: >-
  Generate blunt, minimalist, high-conviction YouTube titles in the exact voice of @dacctal
  (53 analyzed videos, up to 351K views). Use whenever the user asks for YouTube titles in
  Dacctal's style, open-source / Linux / CLI / contrarian tech video titles.
---

# `@dacctal` YouTube Title Style Skill

Craft punchy, deadpan, anti-bloat YouTube titles modeled strictly on **@dacctal** (53 videos analyzed — see [references/titles-catalog.md](./references/titles-catalog.md)).

## Core Voice & Title Mechanics

1. **Radical Brevity & Zero Fluff**
   - Most winners are **3–7 words**, no SEO filler, no emojis, no exclamation spam.
   - Examples:
     - `The only browser I'm happy using` (351K)
     - `This program can download almost anything` (335K)
     - `You only need 2 programming languages` (230K)
     - `Glibc vs. Musl` (112K)
     - `Init Systems` (84K)
2. **Sharp Contrarian Commands (`STOP ...`)**
   - Short ALL-CAPS imperative aimed straight at a sacred cow:
     - `STOP USING NEOVIM` (185K)
     - `STOP BEING A MEAT PROXY` (49K)
     - `STOP USING MATRIX` (34K)
     - `Stop Using Arch Linux` (22K)
3. **Absolute / "One Final Tool" Framing**
   - Promise an end to tool-hopping with total confidence:
     - `The only [category] I'm happy using` (351K)
     - `The last [category] you'll ever need` (50K)
     - `The greatest [category] | [Series]` (18K)
     - `The best [category]` (25K)
4. **Intriguing Unnamed Subject ("This / Someone")**
   - Deliberately withhold the tool name so the viewer *must* click:
     - `This program can download almost anything` (335K)
     - `Someone made a really fast & minimal metasearch engine` (108K)
     - `Will this replace the internet?` (100K)
     - `This is better than Tor` (74K)
     - `This is better than Discord.` (46K)
5. **Dry Meme / Ideology / Series Punchlines**
   - `We have GitHub at home` (71K)
   - `Checkmate, GUI users. | 4P` (68K)
   - `Linux distros ranked by FREEDOM` (56K)
   - `Your OS is illegal` (33K)
   - `They think we're stupid` (38K)

## Reusable Title Formulas

| Archetype | Template | Example Output |
|---|---|---|
| Definitive End | `The only [tool] I'm happy using` | `The only video editor I'm happy using` |
| Unnamed Power | `This program can [absurdly broad feat]` | `This script can automate almost anything` |
| Minimalist Cap | `You only need [N] [things]` | `You only need 2 editing tools` |
| Sacred Cow Attack | `STOP USING [POPULAR TOOL]` | `STOP USING ADOBE PREMIERE` |
| Mystery Upgrade | `This is better than [Famous App].` | `This is better than Notion.` |
| Dry Discovery | `Someone made a really fast & minimal [tool]` | `Someone made a really fast & minimal file browser` |
| Ideology Ranking | `[Category] ranked by [SINGLE ALL-CAPS VALUE]` | `Video editors ranked by FREEDOM` |
| Confrontational | `Checkmate, [Group].` | `Checkmate, cloud users.` |
| Scary Question | `Will this replace [huge thing]?` | `Will this replace Photoshop?` |

## Workflow When Asked for Titles

1. Strip away every buzzword, brand name (when withholding creates curiosity), and tutorial phrasing ("How to...", "Ultimate guide...").
2. Generate **8–12 ultra-short options** across: **unnamed curiosity**, **contrarian command**, **final-tool claim**, and **dry meme/ideology** buckets.
3. Keep most titles under **42 characters**. Use a trailing period (`.`) sparingly for deadpan confidence.

## Reference Data
- Full catalog (53 videos + view counts): [references/titles-catalog.md](./references/titles-catalog.md)
