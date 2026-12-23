# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

**Clover Film (clvr-film)** — a skill pack for AI cinematic production. Full pipeline from story to shootable AI video prompts: screenwriting → directing → cinematography. The `agents/openai.yaml` publishes the main skill to OpenAI products (ChatGPT, Codex, API, Atlas).

## Pack structure

```
SKILL.md                            ← Pack entry point (routes to skills below)
skills/
  clvr-mode/SKILL.md                ← Orchestrator: รับ brief แล้ววิ่ง pipeline ให้จบอัตโนมัติ (default)
  clvr-cinematography/SKILL.md      ← Main DP skill: routing, shot prompts, look bibles, continuity
  clvr-help/SKILL.md                ← Navigator: help, examples, troubleshooting
  clvr-screenwriter/SKILL.md        ← Screenwriter: story structure, characters, scenes, YAML handoff
  clvr-director/SKILL.md            ← Director: blocking, staging, performance, pacing
references/                         ← Shared knowledge base (all skills read from here)
  prompts/                          ← core.md + model adapters (veo, runway, seedance, happywan, muse-video, kling, gemini-omni, minimax-h3, grok-imagine, flux-video, ltx) + reference-sheets.md, length-and-density.md, model-matrix.md
  camera/                           ← profiles.md, movement.md, long-take.md, speed-and-time.md
  lens/                             ← profiles.md, focal-length.md, optical-imperfections.md, filters.md
  film/                             ← motion-picture.md, still-photography.md, print.md, digital-simulation.md, retro-formats.md
  lighting/                         ← techniques.md
  color/                            ← palette-extraction.md
  composition/                      ← coverage.md
  continuity/                       ← shot-plan-validation.md, output-review.md
  screenwriting/                    ← story-structure.md, character-bible.md, location-prop-bible.md, scene-writing.md, handoff-format.md, dialogue-patterns.md, genre-conventions.md, twists-foreshadowing.md
  directing/                        ← blocking-staging.md, performance-direction.md, pacing-transitions.md
  sound/                            ← sound-design.md
scripts/                            ← Shared tools (read-only)
  extract_palette.py                ← Palette extraction (requires Pillow + numpy)
  validate_shot_plan.py             ← Shot plan consistency checker (stdlib only)
assets/                             ← SVG assets
agents/openai.yaml                  ← OpenAI agent config
.claude/skills/                     ← Symlinks to skills/ for Claude Code auto-discovery
```

## Adding a new skill

1. Create `skills/<skill-name>/SKILL.md` with frontmatter (`name`, `description`).
2. Reference shared resources via relative paths: `../../references/`, `../../scripts/`.
3. Add a symlink: `ln -sf ../../skills/<skill-name> .claude/skills/<skill-name>`.
4. Add the skill to the table in root `SKILL.md`.

## Routing

The main skill (`skills/clvr-cinematography/SKILL.md`) classifies every brief through 4 forks: (1) deliverable type, (2) input type → prompt mode, (3) target model → adapter, (4) selective reference loading. Look bible, color extraction, and plan validation resolve at fork 1 without entering prompt mode selection.

## Running the scripts

```bash
python3 scripts/validate_shot_plan.py /path/to/plan.json   # stdlib only, exit 0=PASS 1=FAIL
python3 scripts/extract_palette.py image.png --colors 6 --region "skin:100,200,300,400"  # JSON to stdout
```

Both scripts are read-only.

## Key design principles

- **Three-scope hierarchy**: series → scene → shot. Each scope has distinct locked facts.
- **World-space anchoring**: positions relative to set landmarks, not screen-left/right.
- **Evidence over invention**: distinguish measured/observed/inferred/proposed. Never invent facts.
- **Thai notes, English prompts**: default for Thai briefs. Dialogue verbatim in original language.
- **Detailed by default**: shot prompts are detailed unless the user asks for compact or the model's text cap forces it. Detail never means more events than the seconds allow.
- **Selective reference loading**: each workflow loads only the files it needs.

## When editing

- Skills reference shared resources via `../../references/` and `../../scripts/`. Keep paths correct when moving files.
- Each reference file has a **quality gate** section. Preserve it.
- Cross-references use relative markdown links. Validate after edits.
- Mixed Thai/English: Thai for prose, English for technical terms and prompts.
- Film/lens/camera profiles cite external evidence. Don't add claims without sources.
