---
name: image-template-create
description: >-
  Reverse-engineer competitor AI-generated portrait images into reproducible
  structured prompt templates for the image-gen-templates skill. Analyzes
  reference images across 7 dimensions (style anchor, subject, composition,
  lighting, overlay/effects, atmosphere, negative constraints), outputs
  TEMPLATES.md-compatible template entries, and validates via GPT-Image-2
  generation to ensure 1:1 reproduction fidelity.
  ALWAYS use this skill when user mentions:
  逆向模板 / 拆解模板 / 竞品图逆向 / 反推模板 / 复刻玩法 / 竞品分析 /
  reverse-engineer template / decode template / competitor image analysis.
  Also trigger when user provides AI-generated portrait images and says
  "这个玩法怎么做" / "逆向出 prompt" / "加到模板库".
---

# Image Template Create — Competitor Portrait Reverse Engineering

Reverse-engineer competitor AI-generated portrait images into 1:1 reproducible
prompt templates, formatted for direct insertion into `image-gen-templates` TEMPLATES.md.

## When to Use

- User provides one or more **competitor-generated AI portrait images** and wants to
  replicate the exact same visual effect as a reusable template
- User wants to add a new "玩法" (play style) to the template library by analyzing
  competitor output
- User says "逆向这张图" / "这个效果怎么做" / "做成模板"

## When NOT to Use

- User wants to generate images directly (use `image-gen` or `image-gen-templates`)
- User wants to analyze non-AI-generated photos (use general vision analysis)
- User wants to edit/modify an existing template (edit TEMPLATES.md directly)

## Image Generation — GPT-Image-2 via FAL

This skill uses GPT-Image-2 via FAL API for validation generation.

```bash
python3 <SKILL_DIR>/scripts/generate_gpt2.py "<prompt>" --image <reference_photo> --output <output_path>
```

## Master Workflow

```
INPUT: Competitor AI-generated portrait image(s)
│
├─ Step 1: ANALYZE — 7-Dimension Reverse Deconstruction
│  Read references/7-dimensions.md for detailed criteria.
│  Analyze the competitor image across all 7 dimensions:
│  ① Style Anchor — camera/lens/film stock OR render style (never abstract adjectives)
│  ② Subject — pose, expression, clothing, identity signals
│  ③ Composition — layout (grid/single/split), angle, aspect ratio, framing
│  ④ Lighting — source direction, type, color temperature, shadow character
│  ⑤ Overlay/Effects — special effects (hearts, bokeh, grain), text, watermarks
│  ⑥ Atmosphere — mood + concrete noun anchors (red wall → Forbidden City)
│  ⑦ Negative Constraints — what to explicitly exclude
│
│  OUTPUT: Structured 7-dimension analysis table
│
├─ Step 2: COMPOSE — Assemble Structured Prompt & Template Entry
│  Convert the 7-dimension analysis into a TEMPLATES.md-format entry:
│  - Determine template category and suggest next available ID
│  - Write English prompt with {placeholder} slots for user customization
│  - Add Keywords, Input type, Aspect Ratio, Quality Checklist
│  - Apply image-gen-templates prompt rules:
│    · Always English prompt
│    · Identity preservation clause for photo-based templates
│    · Explicit aspect ratio in prompt
│    · Style anchoring sentence (≤20 words) at the end
│    · 2-5 negative constraints at the end
│
│  OUTPUT: Complete TEMPLATES.md entry (ready to copy-paste)
│
├─ Step 3: GENERATE — Validation Generation
│  Use the composed prompt + a test portrait photo → GPT-Image-2 via FAL
│  Default test photo: Asian_girl.jpg
│  Command:
│    python3 <SKILL_DIR>/scripts/generate_gpt2.py "<filled_prompt>" \
│      --image "/Users/yufei/Claude_Code/Image-Template-V2 test/Asian_girl.jpg" \
│      --output <SKILL_DIR>/output/<template_name>_v1.png
│
├─ Step 4: COMPARE — Fidelity Assessment
│  Compare the generated result against the competitor original.
│  Score across 5 fidelity dimensions (1-5 each, 25 total):
│
│  | Dimension          | What to check                                    |
│  |--------------------|--------------------------------------------------|
│  | Style Fidelity     | Color grading, render style, post-processing     |
│  | Composition Match  | Layout, angle, framing, aspect ratio              |
│  | Lighting Match     | Source direction, color temp, shadow quality       |
│  | Atmosphere Match   | Mood, scene context, emotional tone               |
│  | Overall Impression | "Same template" feel at first glance              |
│
│  PASS threshold: total ≥ 20/25
│  Show the generated image to the user alongside the competitor original.
│
├─ Step 5: ITERATE — Targeted Refinement (if score < 20)
│  Identify the lowest-scoring dimension → surgically adjust that part of the prompt
│  → re-generate → re-compare. Maximum 3 iterations.
│  Common fixes:
│  - Style off → sharpen style anchor (add specific film stock, lens, processing)
│  - Composition off → add explicit layout instructions (grid count, panel split)
│  - Lighting off → specify light source position, color temp in Kelvin
│  - Atmosphere off → add concrete scene nouns, season/time-of-day markers
│
END → Present final template entry + show comparison (competitor vs generated)
```

## Output Format

The final output MUST be a complete TEMPLATES.md-compatible entry. Example:

```markdown
### L70 — Template Name

**Keywords:** keyword1, keyword2, keyword3
**Input:** User photo (selfie / portrait)
**Aspect Ratio:** 4:5

**Prompt Pattern:**

\`\`\`
Transform the uploaded photo into [description of the style/effect].
Preserve the subject's exact facial identity...

{placeholder, default: "default value"}

Background: ...
Lighting: ...

The overall style is [≤20 word style summary]. No text, no watermark.
Negative: no [list], no [list].
\`\`\`

**Quality Checklist:**
- [ ] Check item 1
- [ ] Check item 2
- [ ] Check item 3
- [ ] Check item 4
```

## Template ID Assignment

Read the current TEMPLATES.md to find the highest ID in each category:
- L01-L29 (Stylization), L30-L48 (Portrait Scenes), L50-L54 (Pets), L60-L65 (Editing)
- M01-M08 (Media), P01-P08 (Professional)

New portrait templates typically go into:
- **L30-L48 range** for photo scene templates → next available after L48
- **L01-L29 range** for stylization templates → next available after L29

## Batch Processing

When multiple competitor images are provided:
1. Analyze each image independently (Step 1-2)
2. If images share a common style/theme, consider grouping into a single template
   with variants as {placeholder} options
3. If images represent distinct styles, create separate template entries
4. Validate each template independently (Step 3-5)

## Key Paths

| Resource | Path |
|----------|------|
| This skill | `/Users/yufei/Claude_Code/image-template-create/` |
| GPT-Image-2 script | `<SKILL_DIR>/scripts/generate_gpt2.py` |
| 7-dimensions reference | `<SKILL_DIR>/references/7-dimensions.md` |
| Test portraits | `/Users/yufei/Claude_Code/Image-Template-V2 test/` |
| Output directory | `<SKILL_DIR>/output/` |
| Target template library | `/Users/yufei/Claude_Code/image-gen-templates/TEMPLATES.md` |
