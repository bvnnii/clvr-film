# LTX-2.5 — model-specific prompting

Research snapshot: 2026-12-24. Use the [core templates](core.md) for scene locks. Hosts expose different subsets of LTX. Examples are hypothetical prompt plans, not rendered results.

## 1. Limits (LTX API)

| Model | Setting | Duration |
|---|---|---|
| ltx-2-5-fast | 720p/1080p at 24/25 fps | 6–20 s, even numbers |
| ltx-2-5-fast | 48/50 fps, or 1440p/4K | 6, 8, 10 s |
| ltx-2-5-pro | 24/25/48/50 fps | 6, 8, 10 s |

- LTX's current page lists Pro up to 4K; several hosts still cap Pro at 1080p. Check the host.
- Modes: text, image and **audio-to-video**, where the clip length follows the audio.
- Image-to-video can take a last frame, which needs a fixed duration. Duration `null` lets the model choose the length.
- Ratios: 16:9, 9:16, 1:1, 3:2, 2:3. No 21:9 listed.
- Prompt length: 5,000 characters.
- Reference-to-video is not listed. For recurring characters, build an approved start frame for each shot.

## 2. Prompt pattern

Write **one flowing present-tense paragraph**, not a list: shot, scene, action, character, camera, audio.

- Keep camera motion and subject motion in separate clauses.
- One main action arc per clip. Show emotion physically: `her shoulders drop and she exhales`.
- The tighter the shot, the more concrete the texture nouns.
- Avoid conflicting light sources and chaotic motion.
- Add important text in post.

```text
An eye-level medium shot looks across a small rainy book café from the east aisle, where a woman in an ivory linen blouse sits at the north side of a wooden table with a brown clothbound book open in front of her. She turns one page, stops, and lifts her eyes toward the empty chair opposite as her shoulders settle. The camera pushes in slowly and stops at a medium close-up. Overcast daylight from the west window falls softly across her cheek, and the room behind stays muted cyan-green. The audio is steady rain on glass, a single page turn and quiet room tone, with no music.
```

## 3. Real slow motion

48/50 fps is LTX's practical advantage. A 10 s clip at 48 fps, conformed to 24 fps, plays for 20 s at half speed without invented frames. See [speed and time](../camera/speed-and-time.md).

## 4. MV use

Audio-to-video is worth testing for performance shots driven by a finished vocal. Check mouth timing and Thai pronunciation shapes on a short phrase first. Input length limits were not on the page read.

## 5. Production controls (checked 2026-12-24)

- **Audio:** on by default; `generate_audio: false` gives a silent clip.
- **Multi-shot:** 2–4 shots, written as one chronological paragraph. Name every transition, such as `hard cut`, and introduce each new shot again. No numbered shot lists.
- **Detail:** LTX suggests about 4–8 descriptive sentences for a simple single shot. Write this pack's detailed mode as dense sentences, not labelled blocks.
- **Do not paste prompts written for Kling or Seedance.** Their tags and shot lists underperform here.
- **Pauses:** write them in (`a beat of silence`), because automatic duration times the action as written.
- **Camera setting:** the API has an optional `camera_motion`. Leave it empty when the move is in the prompt, or when shots need different moves.
- **Speech:** put lines in quotation marks and name the language. Languages validated for LTX's dubbing feature are English, French, Spanish, German and Russian, not Thai.
- **Retake and extend:** offered by the LTX API, but one developer check in November 2026 reported they were not available on 2.5. Confirm first.
- **Not found:** negative prompt, seed and rules on real people.

## 6. Quality gate

- [ ] Duration, fps and resolution are a listed combination
- [ ] Single paragraph; camera and subject motion separate
- [ ] No reference-to-video promised
- [ ] High-fps clips labelled with their conform speed
- [ ] Output checked for smear, text and end pose

## Sources

- [LTX — prompting guide](https://docs.ltx.io/api-documentation/implementation-guides/prompting-guide) and [text-to-video API](https://docs.ltx.io/api-documentation/api-reference/async-video-generation/submit-text-to-video)
- [Developer check of 2.5 features](https://github.com/creativeghq/material-kai-vision-platform/issues/540) — third party
- [LTX — LTX-2.5](https://docs.ltx.io/models/ltx-2-5)
- [Runware — LTX-2.5 Pro prompting](https://runware.ai/docs/models/lightricks-ltx-2-5-pro/guides/prompting) — host guide
