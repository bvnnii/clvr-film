# Screenwriter → Director/DP Handoff Format

Reference for the screenwriter skill. Defines the YAML structure the screenwriter produces as its final deliverable.

## Pipeline position

```
Screenwriter  →  Director  →  DP (cinematography skill)
(story+script)   (blocking)   (camera+prompts)
```

The screenwriter's output is the DP's input. This format must contain everything the DP needs without requiring the DP to ask story questions.

## Complete handoff structure

```yaml
project:
  title: "กลับบ้าน"
  title_en: "Coming Home"
  genre: drama
  tone: melancholic, intimate
  target_duration_seconds: 30
  target_platform: social  # social | web | broadcast | cinema

characters:
  # Full character profiles per character-bible.md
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

world:
  time_period: present day
  geography: "กรุงเทพ ย่านตลิ่งชัน ริมคลอง"
  geography_en: "Bangkok, Taling Chan canal district"
  mood_board_notes: "ชุมชนริมน้ำ แสงบ่ายผ่านต้นไม้ สีอุ่นแต่ซีดจาง"
  mood_board_notes_en: "Canal-side community, afternoon light through trees, warm but faded palette"

scenes:
  # Full scene descriptions per scene-writing.md
  - id: S1
    slug: cafe-reunion
    setting:
      location: "ร้านกาแฟเล็กๆ ริมคลอง"
      location_en: "Small canal-side café"
      time: "late afternoon, golden hour"
      weather: "overcast, humid"
      int_ext: interior
    characters_present:
      - nai-somchai
      - nong-ploy
    beats:
      - id: B1
        story_function: setup
        duration_seconds: 5
        visual_anchor: "สมชายนั่งคนเดียวที่โต๊ะริมหน้าต่าง"
        visual_anchor_en: "Somchai sits alone at a window table"
        emotional_target: loneliness
        dialogue: null
        sound: "เสียงเรือหางยาวแล่นผ่าน"
        sound_en: "Long-tail boat passing"
        evidence: proposed  # measured | inferred | proposed
    scene_purpose: "Establish the broken relationship"
    continuity_notes:
      - "แก้วกาแฟดำอยู่ในมือซ้าย"
    continuity_notes_en:
      - "Black coffee cup in left hand"

beat_sheet:
  # Flat list of all beats across scenes, in story order
  - {scene: S1, beat: B1, story_function: setup, duration_seconds: 5}
  - {scene: S1, beat: B2, story_function: turn, duration_seconds: 8}
  total_duration_seconds: 13
```

## Optional: `locations`, `props`, `time_treatment`, `audio_route`

All four are optional. Existing handoffs without them stay valid.

- `locations` and `props`: top-level lists for places and hero props seen in more than one shot. Point to a place with `scenes[].setting.location_id`; keep `location` / `location_en`. Fields: [location-prop-bible.md](location-prop-bible.md).
- `beats[].time_treatment`: slow motion, ramp, time-lapse and similar. `duration_seconds` always means screen time. Fields: [speed-and-time.md](../camera/speed-and-time.md).
- `project.audio_route`: `native`, `post` or `hybrid`. See [sound-design.md](../sound/sound-design.md).

## Optional: `reveal` block

Add a top-level `reveal` block only when the story has a twist. Omit it otherwise. Fields and example: [twists-foreshadowing.md](twists-foreshadowing.md).

- The director keeps the block unchanged and reads `truth` so performances hold up on a second viewing.
- Every `must_match_en` item is repeated in `scenes[].continuity_notes_en`, where the DP reads it.
- Never copy `truth_en` into the prompt of a shot before `reveal_beat`.

## What the DP reads from this

| DP needs | Found in |
|---|---|
| Character appearance for prompts | `characters[].appearance` + `default_wardrobe` |
| Visual continuity anchors | `characters[].defining_visual_trait` + `scenes[].continuity_notes_en` |
| What to show per clip | `beats[].visual_anchor_en` |
| Dialogue for audio/lip-sync | `beats[].dialogue[].line` |
| Lighting direction | `scenes[].setting.time` + `world.mood_board_notes` |
| Scene geography for world-space blocking | `scenes[].setting.location_en` |
| Sound design cues | `beats[].sound_en`, `project.audio_route` |
| Fixed landmarks and light positions | `locations[].landmarks` + `light_sources` |
| Hero prop state at each cut | `props[].state_by_beat` |
| Slow motion, ramps, time-lapse | `beats[].time_treatment` |
| Evidence provenance | `beats[].evidence` |
| Total duration for pacing | `beat_sheet.total_duration_seconds` |

## Rules

1. **The handoff is YAML, not prose.** The DP skill parses structured fields. No free-text scene descriptions outside the YAML.
2. **Both languages present.** Every Thai text field has an `_en` counterpart: `geography`/`geography_en`, `sound`/`sound_en`, `continuity_notes`/`continuity_notes_en`, `visual_anchor`/`visual_anchor_en`, `mood_board_notes`/`mood_board_notes_en`, `location`/`location_en`. Thai for the director; English for prompt generation.
3. **Beat sheet is redundant on purpose.** The flat `beat_sheet` lets the DP see the full story arc without walking nested scenes.
4. **Duration is a contract.** `target_duration_seconds` is what was requested. `beat_sheet.total_duration_seconds` is what the screenwriter proposes. If they differ, the screenwriter notes why.
5. **Evidence provenance.** Each beat has an `evidence` field: `measured` (from brief directly), `inferred` (derived from brief), or `proposed` (screenwriter's invention). The DP must know what is fact vs. proposal.

## Quality gate

- All character IDs in scenes match entries in `characters`.
- All `visual_anchor` fields are physically observable actions.
- Dialogue is verbatim in the character's language.
- `beat_sheet.total_duration_seconds` equals the sum of individual beat durations.
- `_en` fields exist for every Thai text field that the DP needs for prompts.
