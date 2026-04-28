# image-template-create

Reverse-engineer competitor AI-generated portrait images into reproducible structured prompt templates.

## What it does

A Claude Code skill that analyzes competitor-generated AI portrait images across 7 dimensions and outputs 1:1 reproducible prompt templates in `image-gen-templates` TEMPLATES.md format.

### 7-Dimension Analysis

| # | Dimension | Description |
|---|-----------|-------------|
| 1 | Style Anchor | Camera/lens/film stock or render style (concrete, never abstract) |
| 2 | Subject | Pose, expression, clothing, identity signals |
| 3 | Composition | Layout, angle, aspect ratio, framing |
| 4 | Lighting | Source, direction, color temperature, shadow character |
| 5 | Overlay/Effects | Special effects, grain, filters, text |
| 6 | Atmosphere | Mood + concrete noun anchors |
| 7 | Negative Constraints | What to explicitly exclude |

### 5-Step Workflow

1. **ANALYZE** — 7-dimension reverse deconstruction of competitor image
2. **COMPOSE** — Assemble structured prompt in TEMPLATES.md format
3. **GENERATE** — Validate via GPT-Image-2 (FAL) with test portrait
4. **COMPARE** — Score fidelity across 5 dimensions (≥ 20/25 to pass)
5. **ITERATE** — Targeted refinement if needed (max 3 rounds)

## Structure

```
image-template-create/
├── SKILL.md                    # Skill entry point (workflow + protocol)
├── scripts/
│   └── generate_gpt2.py        # FAL GPT-Image-2 generation script
└── references/
    └── 7-dimensions.md         # 7-dimension criteria and prompt assembly rules
```

## Usage

Install as a Claude Code skill at `~/.claude/skills/image-template-create/`, then:

1. Provide a competitor AI-generated portrait image
2. Say "逆向这张图" / "拆解模板" / "复刻这个玩法"
3. The skill analyzes, generates a template, validates, and outputs a ready-to-use TEMPLATES.md entry

## Requirements

- Python 3.9+
- `fal-client`, `httpx` (pip install)
- FAL API key configured in `generate_gpt2.py`

## Validated Templates

| Test Image | Template | Score |
|------------|----------|-------|
| 古早自拍 (Retro Selfie Grid) | L49 — 3-panel Y2K bedroom selfie | 22/25 |
| 黑白大片 (B&W Fashion Editorial) | L50B — Studio power portrait | 25/25 |
| 红墙拍照 (Vermillion Wall Portrait) | L38B — Forbidden City red wall | 25/25 |
