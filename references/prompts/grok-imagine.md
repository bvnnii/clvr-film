# Grok Imagine Video 1.5 — model-specific prompting

Research snapshot: 2026-12-24. Use the [core templates](core.md) for scene locks. The Grok app, the API and other hosts differ. Examples are hypothetical prompt plans, not rendered results.

## 1. Limits (`grok-imagine-video-1.5`, API)

| Mode | Documented |
|---|---|
| Text or image to video | 1–15 s, native up to 1080p |
| Reference to video | Up to 15 s, **up to 720p**; up to 14 images and 3 voices |
| Pinned frames | First frame, last frame and up to 4 keyframes |
| Edit / extend | Listed under the older `grok-imagine-video`, not 1.5 |

- Pinned frames can be combined with reference images and voices. Several other models forbid this, so do not copy the rule across.
- Keyframe times must fall after 0 and before the end, at least 1/3 s apart.
- API voices are presets chosen by ID. Custom voice files are limited to trusted partners.
- The clip comes with generated audio. An audio-off switch was not confirmed; replace the sound in post when needed.

## 2. Reference tags

Images are numbered from zero: `<IMAGE_0>`, `<IMAGE_1>`. Voices: `<AUDIO_0>`. **If a first frame is pinned, it becomes `<IMAGE_0>` and references start at `<IMAGE_1>`.** Check numbering again whenever a pinned frame is added or removed.

```text
The woman from <IMAGE_0> sits at the north side of the table in the café from <IMAGE_1>. The brown clothbound book from <IMAGE_2> lies open in front of her and stays there.
Eye-level medium shot from the east aisle, camera locked. Overcast daylight from the west window, muted cyan-green room, natural skin.
She turns one page, stops, and looks up toward the empty chair opposite. Hold on her gaze.
Rain on glass and soft room tone. No speech, no music.
```

- With many references, give each a single role and a fixed place, keep the cast small and keep props still.
- For dialogue, name each speaker and bind the voice: `Mali, speaking with the voice from <AUDIO_0>, says: "…"`.
- An identity reference does not lock the opening composition. Pin the first frame when the opening must match.

## 3. Thai

Thai speech quality was not confirmed in the pages read. Test one line and keep a dub fallback.

## 4. Quality gate

- [ ] Image numbering starts at 0 and accounts for a pinned first frame
- [ ] 1080p not promised for reference-to-video
- [ ] Keyframe times valid
- [ ] No custom voice file assumed
- [ ] Output checked for identity, prop position, speaker and ending

## Sources

- [xAI — reference to video](https://docs.grok.com/developers/model-capabilities/video/reference-to-video)
- [xAI — video overview](https://docs.x.ai/developers/model-capabilities/video/overview) — seen as a search extract only
