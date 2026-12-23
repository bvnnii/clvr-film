# FLUX 3.1 / FLUX 3 Video — model-specific prompting

Research snapshot: 2026-12-24. Use the [core templates](core.md) for scene locks. The two versions take different inputs, so confirm which one the host runs. Examples are hypothetical prompt plans, not rendered results.

## 1. Version differences

| Item | FLUX 3.1 (`flux-3.1-video`) | FLUX 3 (`flux-3-video`) |
|---|---|---|
| Duration | 5–20 s or auto | 5–20 s |
| Resolution | hd native; fhd, qhd and uhd are **upsampled**; 24 fps | 720p or 1080p |
| Opening image | One `start_frame` | Keyframes, including first and last |
| References | 1–8 images, videos or audio clips | No reference-to-video |
| Audio | Always generated | `generate_audio` setting exists |

- **3.1:** `start_frame` and `references` cannot be sent together. No last-frame input is documented on its overview page.
- **Need both a first and a last frame:** use FLUX 3, or another adapter.
- Every 3.1 clip has audio, so strip the track in post when silence is required.

## 2. Prompt structure

BFL's schema runs: core summary → scene per shot → subject once → timed narrative with camera → audio per shot → style and color. Detailed is this pack's default; BFL also suggests starting short, so drop to compact when testing an idea. Overfilled beats reduce coherence.

```text
Summary: A woman alone in a rainy book café notices the empty chair opposite her.
Subject: Woman in her late twenties, shoulder-length black hair, ivory linen blouse.
Shot 1 [0.0s-4.0s]: Eye-level medium shot from the east aisle, locked camera. Overcast daylight from the west window. She reads and turns one page.
HARD CUT.
Shot 2 [4.0s-8.0s]: Close-up from the southeast aisle. She stops reading and lifts her gaze toward the chair; the west window stays on the same side of the room.
Audio: Rain on glass throughout; one page turn in shot 1; quiet room tone in shot 2. No music.
Style: Naturalistic, muted cyan-green surroundings, warm-neutral skin, fine grain.
```

For one take, add `Single continuous shot, no cuts.`

## 3. References (3.1)

- Labels are plain words counted from 1: `image 1`, `video 1`, `audio 1`. No `@`.
- One subject per image. For a character, use a 4-panel turnaround; for a product, 3–4 angles ([reference sheets](reference-sheets.md)).
- BFL suggests binding each person to a screen position such as `woman on the left from image 1`. In this pack, set world positions first and derive that screen side for each shot.
- Motion only: `Video 1 is the motion only, not its person, clothing or set.` Only the first 20 s are used.
- Edit: pass the clip as `video 1`, match its duration, state the change, then lock camera, framing, light and timing.

## 4. Audio and dialogue

- Exact reuse: `lip-sync to audio 1` or `play audio 1`. This is the route to test for a finished Thai vocal or MV track.
- New line in the same voice: `Same voice as audio 1` plus the quoted line. Authorized voices only.
- Keep a turn under about 12 words (roughly 2 words per second). That figure is not calibrated for Thai: time the Thai line aloud.
- Trim silence at the start of the audio file and say who speaks first.

## 5. Production controls (checked 2026-12-24)

- **Ratios (3.1):** 21:9, 2:1, 16:9, 4:3, 1:1, 3:4, 9:16, 9:21 or auto.
- **Set duration and ratio explicitly.** Both default to auto.
- **Negatives and seed:** no field in the 3.1 schema. Put exclusions in the prompt.
- **Extend:** FLUX 3 continues from up to 4 s of picture and sound. On 3.1, pass the clip as a reference; exact continuation is not documented on the pages read.
- **Prompt rewriting:** BFL's quickstart says prompts are interpreted and expanded before generation, so check that locked blocking survived.
- **Languages:** BFL says many languages and accents; the lists found do not name Thai. Test a line, or lip-sync to a finished Thai recording.
- **On-screen text risk:** a quoted line without a visible speaker or a voiceover cue may appear as text in the frame. Say who speaks.
- **Prompt length:** no maximum given in the 3.1 schema.

## 6. Quality gate

- [ ] Version confirmed; no mix of `start_frame` and `references` on 3.1
- [ ] First + last frame requests routed to FLUX 3
- [ ] Labels match upload order and have one role each
- [ ] Exact audio reuse and voice cloning not confused
- [ ] Shot timings add up; each beat achievable
- [ ] Output checked for identity blending, crop and speech

## Sources

- [BFL — FLUX 3.1 API reference](https://docs.bfl.ai/api-reference/utility/generate-a-video-with-flux-3-1), [audio and speech](https://docs.us.bfl.ai/guides/prompting_video_audio), [video quickstart](https://docs.bfl.ml/cookbook/video_quickstart), [FLUX 3 Video](https://bfl.ai/blog/flux-3-video)
- [BFL — FLUX 3.1 Video](https://docs.bfl.ai/flux_3_1/flux31_video_overview)
- [BFL — omni reference prompting](https://docs.bfl.ml/guides/prompting_video_omni_reference.md)
- [BFL — text-to-video prompting](https://docs.us.bfl.ai/guides/prompting_video_text_to_video)
- [BFL — FLUX 3 Video](https://docs.bfl.ml/flux_3/flux3_overview) and [Fuser guide](https://fuser.studio/articles/flux-3-video-prompt-guide) — FLUX 3 column, search extracts only
