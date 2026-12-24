# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

**Clover Film (clvr-film)** — a skill pack for AI cinematic production. Full pipeline from story to shootable AI video prompts: screenwriting → directing → cinematography. The `agents/openai.yaml` publishes the main skill to OpenAI products (ChatGPT, Codex, API, Atlas).

## Pack structure

```
SKILL.md                            ← Pack entry point (routes to skills below)
skills/
  clvr-mode/SKILL.md                ← Orchestrator: รับ brief แล้ววิ่ง pipeline ให้จบอัตโนมัติ (default)
  clvr-idea/SKILL.md                ← Idea: story, scene and shot ideas drawn at random from the library, before any script
  clvr-cinematography/SKILL.md      ← Main DP skill: routing, shot prompts, look bibles, continuity
  clvr-help/SKILL.md                ← Navigator: help, examples, troubleshooting
  clvr-screenwriter/SKILL.md        ← Screenwriter: story structure, characters, scenes, YAML handoff
  clvr-director/SKILL.md            ← Director: blocking, staging, performance, pacing
  prompt-slop-check/SKILL.md        ← Pre-production gate: every prompt, always, before generating
  video-slop-check/SKILL.md         ← Production gate: every clip, before editing
references/                         ← Shared knowledge base (all skills read from here)
  core-rules.md                     ← 17 rules + mandatory gate; every skill reads this first
  ai-slop.md                        ← Banned slop: twelve kinds, banned words, wrong/right examples, clip check
  catalog.json                      ← Camera, lens, filter, move, light menu read by the gate; keep in step with the profile files
  prompts/                          ← core.md + model adapters (veo, runway, seedance, happywan, muse-video, kling, gemini-omni, minimax-h3, grok-imagine, flux-video, ltx) + reference-sheets.md, length-and-density.md, model-matrix.md
  camera/                           ← profiles.md, movement.md, long-take.md, speed-and-time.md
  lens/                             ← profiles.md, focal-length.md, optical-imperfections.md, filters.md
  film/                             ← motion-picture.md, still-photography.md, print.md, digital-simulation.md, retro-formats.md
  lighting/                         ← techniques.md
  color/                            ← palette-extraction.md, color-lock.md
  composition/                      ← coverage.md
  continuity/                       ← shot-plan-validation.md, output-review.md
  screenwriting/                    ← story-structure.md, character-bible.md, idea-library.json (stories and devices for idea_draw.py; read it only through the script), idea-index.md (generated, for people to browse), idea-deck.json (four-card mode), location-prop-bible.md, scene-writing.md, handoff-format.md, dialogue-patterns.md, genre-conventions.md, twists-foreshadowing.md
  directing/                        ← scene-patterns.md, shot-patterns.md, scene-design.md, blocking-staging.md, performance-direction.md, pacing-transitions.md
  sound/                            ← sound-design.md
scripts/                            ← Shared tools (read-only)
  extract_palette.py                ← Palette extraction (requires Pillow + numpy)
  validate_shot_plan.py             ← Shot plan consistency checker (stdlib only)
  production_gate.py                ← Mandatory stage gate for 2+ clips (Pillow + numpy; ffmpeg for clips)
  idea_draw.py                      ← Random draw from idea-library.json or idea-deck.json; `index` rebuilds idea-index.md (stdlib only)
  slop_check.py                     ← Slop check for one prompt; frame sheet and motion hints for clips
tests/                              ← test_production_gate.py, test_idea_draw.py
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
python3 scripts/production_gate.py project.json            # exit 0=PASS 1=FAIL 2=error 3=HOLD
python3 scripts/production_gate.py project.json --board    # whole film as scenes and shots, before prompts exist
python3 scripts/production_gate.py project.json --post     # exit 0 only when every clip may go to editing
python3 scripts/slop_check.py prompt shot.txt --seconds 8 --proof proof.json   # exit 0=CLEAR 1=FAIL 3=HOLD
python3 tests/test_production_gate.py                      # run after any change to the gate
python3 scripts/idea_draw.py real --n 5 --mix --for mv      # candidate pairs; add --story "<scene>" --kind scene|shot when the story exists
python3 scripts/idea_draw.py index                         # rebuild idea-index.md after editing the library
python3 tests/test_idea_draw.py                            # run after any change to the library or the draw
python3 scripts/extract_palette.py image.png --colors 6 --region "skin:100,200,300,400"  # JSON to stdout
```

Scripts never change their inputs; `--sheet` writes one new image.

## Key design principles

- **Design before prompts**: the user picks a scene pattern and a shot sheet first; everything after that is filled in by the AI until the keyframes.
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
- Never loosen `production_gate.py` limits or `core-rules.md` to make a job pass; change them only when the repo owner asks.
- Film/lens/camera profiles cite external evidence. Don't add claims without sources.
