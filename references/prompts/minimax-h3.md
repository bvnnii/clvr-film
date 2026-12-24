# MiniMax H3 — model-specific prompting

Research snapshot: 2026-12-24. Use the [core templates](core.md) for scene locks. H3 is offered by MiniMax and by many hosts with different limits. Examples are hypothetical prompt plans, not rendered results.

## 1. Variants and limits (MiniMax API)

| Variant | Resolution | Duration |
|---|---|---|
| MiniMax-H3 | 480P / 768P / 2K | 4–15 s |
| H3-Highspeed | 480P / 768P | 4–15 s |
| H3-Max, H3-Max-Turbo | 480P / 768P / 1080P | 5–15 s |

- Ratios: 21:9, 16:9, 4:3, 1:1, 3:4, 9:16 or adaptive. Text-to-video needs a concrete ratio; image-to-video always follows the input image.
- References: up to 9 images, 3 videos and 3 audio clips, 12 files combined. Videos total ≤15 s and audio totals ≤15 s.
- Audio needs an image or video reference beside it.
- Prompt length: 7,000 characters, or 50,000 for H3-Max.
- `generate_audio` is on by default; set it to false for a silent clip.

**Mode exclusion:** first/last frame roles cannot be mixed with reference images, videos or audio in one request. If both are needed, build an approved start frame from the references, then animate that frame.

**Prompt expansion:** H3-Max and Max-Turbo rewrite prompts by default (`balanced`). For a locked shot plan, set `prompt_expansion_mode` to `disabled` so blocking and dialogue are not rewritten.

## 2. Prompt pattern

MiniMax's reference page shows no formal tag syntax; its example uses plain numbering such as `reference audio 1`. Some hosts use tokens such as `<Picture 1>`. Use the form the selected host documents.

```text
[Reference image 1: identity and wardrobe. Reference image 2: café layout. Reference video 1: camera path only.]
[Viewpoint, shot size, focus, motivated light and texture.]
[Ordered action with contact and end state.]
Sound: [speaker and exact line, ambience, SFX, music or no music.]
```

Example, first-frame mode:
```text
The camera stays locked. The seated woman slowly closes the open book with her right hand, rests her palm on the cover, then looks toward the window. Rain moves down the glass and her sleeve settles after the movement. She blinks and her fingers shift on the cover as the shot ends.
Sound: soft rain on glass, the book closing on wood, quiet room tone. No music, no speech.
```

## 3. Voice and Thai

An audio reference can guide voice timbre. Use only authorized voices and bind each one to a named speaker. Thai support was not confirmed in the pages read: test one line before planning a full scene.

## 4. Production controls (checked 2026-12-24)

- **Camera tags:** MiniMax's guide suggests tags such as `[pan]`, `[zoom]` or `[static]` right after the description they apply to. Use one per shot and still describe the path and stop.
- **Multi-shot:** no dedicated setting found. Describe cuts with contiguous times, or generate separate clips.
- **Edit:** supported through reference video. **Extend:** not found; continue from an approved last frame.
- **Negatives and seed:** no field in MiniMax's API pages. Exclusions go in the prompt. One hosted variant offers a seed.
- **Not stated:** output fps, speech languages and rules on real people. Check the host before promising any of them.

## 5. Quality gate

- [ ] Variant and resolution match (2K is not available on Max)
- [ ] Frame roles and reference roles not mixed
- [ ] Prompt expansion disabled when wording must be exact
- [ ] Reference totals within limits, one role each
- [ ] Audio deliberately on or off
- [ ] Output checked for identity, contact, speaker and end state

## Sources

- [MiniMax — create video task](https://platform.minimax.io/docs/api-reference/video-generation-v2-create)
- [MiniMax — video generation guide](https://platform.minimax.io/docs/guides/video-generation)
- [WaveSpeed — H3 references](https://wavespeed.ai/docs/docs-api/wavespeed-ai/minimax-h3-reference-to-video) — host-specific token syntax
