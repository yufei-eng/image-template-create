# 7-Dimension Reverse Deconstruction Protocol

When analyzing a competitor AI-generated portrait image, extract information along
these 7 dimensions. Each dimension has specific rules for what to look for and how
to translate observations into prompt language.

---

## Dimension 1: Style Anchor

**Rule:** Use the most specific, concrete anchor possible. Never use abstract
adjectives like "professional", "high-quality", "beautiful".

**Priority order:**
1. **Camera + Lens + Film stock** (most stable anchor)
   - Example: "Shot on Canon EOS R5, 85mm f/1.4, Kodak Portra 400 film"
   - Example: "Fujifilm X-T5, 23mm f/2, Fuji Classic Chrome profile"
2. **Specific render style** (for non-photographic)
   - Example: "Unreal Engine 5 cinematic render"
   - Example: "Studio Ghibli watercolor animation cel"
3. **Named post-processing** (for heavily edited looks)
   - Example: "VSCO A6 preset, lifted blacks, teal-and-orange grade"
   - Example: "High-contrast black and white, Tri-X 400 push-processed grain"

**Common anchors for portrait AI images:**

| Visual cue | Anchor phrase |
|------------|---------------|
| Warm skin, soft grain | Kodak Portra 400/800 |
| Cool tones, sharp | Fujifilm Pro 400H |
| High contrast B&W | Ilford HP5 / Tri-X 400 |
| Muted pastels | Kodak Ektar 100 |
| Vintage warm | Kodak Gold 200 |
| Harsh flash, 2000s feel | Compact camera flash, Fuji Superia |
| Cinema look | Arri Alexa, anamorphic lens |
| Clean studio | Phase One IQ4, 120mm, strobe |

---

## Dimension 2: Subject

**Extract:**
- Who: gender, approximate age, ethnicity (if relevant to style)
- Pose: specific body position, hand placement, head angle
- Expression: precise emotion (not just "smiling" — "slight knowing smirk",
  "soft neutral gaze", "looking away wistfully")
- Clothing: specific garments, colors, textures, style era
- Accessories: jewelry, glasses, hat, phone, props

**Prompt pattern:**
```
A [age-range] [gender] [pose description]. Expression: [specific expression].
Wearing [clothing details]. [Props/accessories if any].
```

**For templates:** Replace subject-specific details with `{placeholder}` slots:
```
{pose, default: "sitting on a metal folding chair, one hand resting under chin"}
{outfit, default: "all-black ensemble — oversized blazer over black shirt, tailored trousers"}
```

---

## Dimension 3: Composition

**Extract:**
- **Layout type:** single frame / multi-panel grid / triptych / diptych / filmstrip
- **Aspect ratio:** 1:1 / 4:5 / 3:4 / 9:16 / 16:9 / custom
- **Camera angle:** eye level / low angle / high angle / bird's eye / Dutch angle
- **Framing:** extreme close-up / close-up / medium / medium-full / full body / wide
- **Rule of thirds:** subject placement (center / left-third / right-third)
- **Negative space:** how much, where

**For grid layouts:** specify panel count, arrangement, divider style:
```
3-panel vertical filmstrip layout with thin black dividers between panels.
Top panel: [scene 1]. Middle panel: [scene 2]. Bottom panel: [scene 3].
```

---

## Dimension 4: Lighting

**Extract:**
- **Source:** natural (window / golden hour / overcast) or artificial (strobe / ring / neon)
- **Direction:** front / side (left/right) / back / top / bottom / Rembrandt / butterfly
- **Quality:** hard (sharp shadows) / soft (diffused) / mixed
- **Color temperature:** warm (3000K) / neutral (5500K) / cool (7000K+) / mixed
- **Key-to-fill ratio:** low contrast (1:2) / medium (1:4) / high contrast (1:8+)
- **Special:** rim light, hair light, colored gels, practical lights in scene

**Prompt pattern:**
```
Lighting: [source] from [direction], [quality] with [color temp].
[Shadow description]. [Special lighting if any].
```

---

## Dimension 5: Overlay / Effects

**Extract:**
- **Graphic overlays:** hearts, stars, sparkles, emojis, stickers
- **Film effects:** grain intensity, light leaks, lens flare, vignette
- **Color effects:** duotone, split-toning, color wash, selective desaturation
- **Text:** any visible text, font style, placement
- **Borders/frames:** Polaroid frame, film sprocket holes, rounded corners
- **Watermark:** note but do NOT reproduce competitor watermarks

**Important:** If the competitor image has overlays (like floating hearts, sticker
effects), these are part of the template's visual identity and MUST be included
in the prompt.

---

## Dimension 6: Atmosphere

**Rule:** Never use standalone abstract words ("cozy", "moody", "dreamy").
Always pair with a concrete noun anchor.

**Pattern:** `[abstract mood] + [concrete anchor]`

| Abstract word | Add concrete anchor |
|---------------|-------------------|
| Cozy | + "dimly lit bedroom, rumpled bedsheets" |
| Moody | + "overcast day, wet pavement reflections" |
| Dreamy | + "cherry blossom petals falling, soft backlight" |
| Vintage | + "1990s dorm room, CRT TV glow" |
| Elegant | + "marble hall, crystal chandelier light" |
| Romantic | + "candlelit dinner table, red roses" |
| Powerful | + "concrete brutalist architecture, dramatic sky" |

**Scene-specific anchors (Chinese cultural contexts):**

| Scene | Anchor phrase |
|-------|---------------|
| 故宫/红墙 | ancient Chinese vermillion palace wall, dappled tree shadow |
| 胡同 | old Beijing hutong alley, gray brick walls |
| 江南 | Jiangnan water town, white walls and dark roof tiles |
| 国潮 | Chinese contemporary pop, traditional motifs + neon |
| 古风 | Tang/Song dynasty-inspired, flowing silk hanfu |

---

## Dimension 7: Negative Constraints

**Rule:** Collect at the end of the prompt. Be specific about what to exclude.

**Standard negatives for portrait templates:**
```
No text, no watermark, no logo.
```

**Style-specific negatives:**

| Style | Add negatives |
|-------|---------------|
| Realistic photo | no plastic skin, no over-smoothing, no airbrushing |
| Black & white | no color bleed, no sepia tint, no color cast |
| Vintage/retro | no modern elements, no smartphones, no LED lighting |
| Studio portrait | no busy background, no distracting elements |
| Grid/multi-panel | no inconsistent lighting between panels, no misaligned borders |

---

## Prompt Assembly Order

Combine the 7 dimensions in this order for maximum model comprehension:

```
[Composition/Layout instruction]
[Subject description with {placeholders}]
[Clothing/outfit details]
[Scene/background/atmosphere with concrete anchors]
[Lighting specification]
[Overlay/effects if any]
[Style anchor sentence (≤20 words)]
[Negative constraints]
```

---

## TEMPLATES.md Output Specification

Every reverse-engineered template MUST output in this exact format:

```markdown
### [ID] — [Template Name]

**Keywords:** [3-6 English keywords, comma-separated]
**Input:** User photo (selfie / portrait)
**Aspect Ratio:** [ratio]

**Prompt Pattern:**

\`\`\`
[Full prompt with {placeholder, default: "value"} slots]
\`\`\`

**Quality Checklist:**
- [ ] [Check 1 — always include identity preservation for portrait templates]
- [ ] [Check 2 — style-specific quality gate]
- [ ] [Check 3 — composition/layout accuracy]
- [ ] [Check 4 — overall aesthetic quality]
```

### Placeholder Rules

- Use `{name, default: "value"}` syntax
- Common placeholders:
  - `{pose, default: "..."}`
  - `{outfit, default: "..."}`
  - `{expression, default: "..."}`
  - `{background, default: "..."}`
  - `{bg_color, default: "..."}`
- The default value should match the competitor original's specific look
- Keep 3-5 customizable slots per template (not too many, not too few)
