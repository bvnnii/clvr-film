# Story Structure for Short-Form Video

Reference for the screenwriter skill. Covers beat-based structure scaled for AI video clips (5-120 s).

## Why not a 15-beat sheet?

Feature beat sheets (Save the Cat, Syd Field) assume 90-120 min runtime. A 15-30 s clip has no room for B-story, midpoint, or dark night of the soul. Compress to 3-5 core beats.

Sources: [HackerNoon — Your Five-Minute AI Film Does Not Need a 15 Beat Structure](https://hackernoon.com/your-five-minute-ai-film-does-not-need-a-15-beat-structure), [No Film School — Beat Sheet Template](https://nofilmschool.com/beat-sheet-template).

## Duration tiers

| Tier | Duration | Beat count | Typical use |
|---|---|---|---|
| Micro | 5-10 s | 1 (single moment) | Product shot, mood loop, social clip |
| Short | 10-30 s | 2-3 (hook → turn → payoff) | Ad, teaser, TikTok, Reel |
| Medium | 30-60 s | 3-5 (setup → escalation → climax → resolve) | Short story, MV section |
| Long | 60-120 s | 5-8 (mini three-act) | Short film, scene, MV full |

## Beat anatomy

Each beat is a **single visual moment** that maps to one or more AI video clips.

```
beat:
  id: B1
  name: descriptive-slug
  duration_seconds: 5
  story_function: hook | setup | escalation | turn | climax | resolve | tag
  visual_anchor: one sentence — what the audience sees
  emotional_target: one word — what the audience feels
  dialogue: verbatim line or null
  sound: key audio element or null
  sound_en: English translation of sound or null
  evidence: measured | inferred | proposed
```

## Three-beat minimum (hook → turn → payoff)

For a 10-30 s clip, three beats cover the essential arc:

1. **Hook** (the attention-grabbing element should land within the first 1-3 s, but the beat itself can run longer): grab attention. The subject, the world, one striking detail.
2. **Turn**: something changes. An action, a reveal, a shift in mood.
3. **Payoff**: the emotional landing. Resolution, punchline, or cliffhanger.

Sources: [StudioBinder — How to Write a Script for a Short Video](https://www.studiobinder.com/blog/how-to-write-a-script-for-a-short-video/).

## Five-beat structure (medium)

1. **Hook**: establish world + subject.
2. **Setup**: the situation or desire.
3. **Escalation**: complication or rising action.
4. **Climax**: peak moment.
5. **Resolve**: new state, emotional landing, or open question.

## Adapting feature structure

When the brief calls for longer content or episodic work, use the full three-act shape but keep beats visual. Each beat should answer: "What does the camera see?" and "What changes?"

| Act | % of runtime | Story job |
|---|---|---|
| I — Setup | ~25% | World, character, desire, inciting incident |
| II — Confrontation | ~50% | Obstacles, escalation, midpoint shift |
| III — Resolution | ~25% | Climax, resolution, new equilibrium |

## Quality gate

- Every beat has a `visual_anchor` a DP can shoot.
- Dialogue is verbatim, not summarized.
- Beat count matches the duration tier table above.
- Story function labels use only the allowed set: hook, setup, escalation, turn, climax, resolve, tag.
