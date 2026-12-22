# Character Bible

Reference for the screenwriter skill. Defines character profiles that the DP and AI generation pipeline can use.

## Purpose

A character bible locks visual identity, behavior, and voice so every shot stays consistent. For AI video, visual consistency is the hardest constraint — the character bible is the single source of truth for what a character looks like, moves like, and sounds like.

Sources: [Celtx — How to Create a Character Bible](https://blog.celtx.com/how-to-create-a-character-bible/), [No Film School — Character Bio Template](https://nofilmschool.com/character-bio-template), [StudioBinder — Character Breakdown Template](https://www.studiobinder.com/blog/character-breakdown-template/).

## Character profile fields

### Required for every character

| Field | Description | Example |
|---|---|---|
| `id` | Unique slug | `nai-somchai` |
| `name` | Display name | สมชาย |
| `name_en` | Romanized name for prompts | Somchai |
| `role` | Story role | protagonist, antagonist, supporting, extra |
| `age_range` | Approximate | 30-35 |
| `gender` | As presented on screen | male |
| `appearance` | Physical traits visible on camera | Lean build, 175 cm, short black hair, angular jaw, light brown skin |
| `default_wardrobe` | What they usually wear | White linen shirt untucked, dark jeans, leather watch |
| `defining_visual_trait` | One detail the DP always preserves | Thin scar across left eyebrow |

### Required for speaking characters

| Field | Description |
|---|---|
| `voice_quality` | Pitch, texture, pace |
| `speech_pattern` | Formal/casual, filler words, dialect |
| `language` | Primary language for dialogue |

### Optional (add when story needs them)

| Field | Description |
|---|---|
| `occupation` | Job or role in the world |
| `desire` | What they want in this story |
| `flaw` | What gets in their way |
| `backstory_seed` | One line — only what affects on-screen behavior |
| `relationships` | List of `{character_id, relationship_type, dynamic}` |
| `alternate_wardrobe` | Named outfits for specific scenes |
| `reference_images` | Paths or URLs to visual references |

## Format

```yaml
characters:
  - id: nai-somchai
    name: สมชาย
    name_en: Somchai
    role: protagonist
    age_range: "30-35"
    gender: male
    appearance: "Lean build, 175 cm, short black hair, angular jaw, light brown skin"
    default_wardrobe: "White linen shirt untucked, dark jeans, leather watch"
    defining_visual_trait: "Thin scar across left eyebrow"
    voice_quality: "Mid-range, calm, measured pace"
    speech_pattern: "Formal Thai with occasional Central dialect softening"
    language: th
    occupation: "Architect"
    desire: "Reconnect with estranged daughter"
    flaw: "Avoids confrontation by retreating into work"
```

## Rules for AI pipeline

1. **Appearance goes into every prompt** that features the character. The DP copies `appearance` + `default_wardrobe` (or scene-specific wardrobe) into the visual description.
2. **Defining visual trait is the continuity anchor.** If the trait disappears between shots, the shot fails continuity.
3. **Dialogue is verbatim.** The screenwriter writes exact words; the DP preserves them in the prompt. No paraphrasing.
4. **Voice fields feed TTS / audio generation.** If the pipeline includes voice, `voice_quality` and `speech_pattern` are non-negotiable inputs.

## Quality gate

- Every on-screen character has at least the required fields.
- `appearance` is camera-observable (no "she thinks deeply" — that's not visible).
- `defining_visual_trait` is unique per character (no two characters share it).
- Dialogue language matches the character's `language` field.
