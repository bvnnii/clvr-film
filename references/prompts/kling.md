# Kling 4.0 / 3.0 — model-specific prompting

Research snapshot: 2026-12-24. Use the [core templates](core.md) for scene locks and physical staging. Kling runs on its own site, its API and many hosts, and limits differ between them: confirm version, host and mode first. Examples are hypothetical prompt plans, not rendered results.

## 1. Choose version and mode

| Item | Kling 4.0 (Kling's own guide) | Kling 3.0 (host documentation) |
|---|---|---|
| Duration | 3–30 s, default 10 s; Flash 3–20 s | 3–15 s |
| Resolution | 720p / 1080p / 4K; Flash 720p. Some hosts expose only 720p/1080p | 720p / 1080p / 4K |
| Multi-shot | On by default; the model splits shots itself | Auto or Custom; sources disagree on 5 or 6 shots, so check the host |
| Frames | First, last and up to 10 keyframes | Start, end or both |
| References | Max 15 combined: 10 images, 5 videos (30 s total), 3 voice profiles, 7 elements | Elements tagged with @ |
| Prompt length | Up to 8,000 tokens | Not confirmed |
| Audio | Stereo. The guide warns that subtitles and background music may be added by default | Native audio on/off |

**Mode exclusion (4.0 consumer guide):** Omni Reference and Keyframes cannot be combined in one task. The API manual describes a separate omni endpoint that accepts keyframes together with elements, voices and an action video. Do not assume the app has it.

**Thai dialogue:** the languages listed in the part of the guide that was read are Chinese, English, Japanese, Korean, Spanish, Portuguese, German, French and Hindi. Thai was not among them. Default for Thai lines: generate without speech, or treat native Thai as a test take, and plan a dub or lip-sync pass ([sound design](../sound/sound-design.md)).

## 2. Prompt order

Kling's guide orders a prompt as asset roles → overall settings → timed events → audio.

```text
[@Image1 defines (one role). @Video1 supplies (camera path only / action only).]
[Scene, visual texture, light source in world space, camera character.]
0–[t1]s: [framing, one camera move, action, end state.]
[t1]–[t2]s: [cut or continuation, new view, carried state, action.]
[Dialogue with speaker and voice; ambience; SFX. No subtitles. No background music.]
```

- Give every uploaded asset a role. Unassigned assets make the result less predictable.
- Use concrete visible detail, not "premium look" or "cinematic feel".
- Avoid stacks of negatives, which Kling says can increase errors. The exception is subtitles and music: exclude them explicitly when unwanted.
- **One continuous take:** multi-shot is on by default in 4.0, so write `one uninterrupted shot, no cuts`. This is prompt wording, not a guaranteed switch.
- Kling 3.0 Custom Multi-Shot: one framing, one action and one duration per shot; durations must add up to the clip length. Repeat the element tag in every shot where it appears and describe its action, not its appearance.

## 3. Mode recipes

**Omni Reference**
```text
@Image1 defines the woman's face and ivory linen blouse. @Image2 defines the café layout and furniture. @Video1 supplies the camera path and pacing only; ignore its people, set and lighting.
One uninterrupted 8-second shot, no cuts. Overcast daylight enters from the west window, muted cyan-green surroundings, natural warm-neutral skin.
0–5s: The camera slides along the east aisle and settles on an eye-level medium shot of the woman seated at the north side of the table.
5–8s: The camera holds. She lifts her gaze from the open book toward the empty chair opposite.
Rain on glass and quiet room tone. No subtitles. No background music.
```

**Keyframes:** the images fix the moments; the prompt explains the action and camera between them. Check identity, light, contact and geography across all keyframes first. Fewer consistent frames beat ten conflicting ones.

**Edit:** write `Edit @Video1`. `Reference @Video1` is treated as reference generation, not editing. Name the change, then add `Keep everything else unchanged.`

## 4. Speed

Kling's guide shows no dedicated slow-motion control. Describe the pace inside the timed beats, or conform in post: [speed and time](../camera/speed-and-time.md).

## 5. Quality gate

- [ ] Version, host and mode named; no mix of Omni Reference and Keyframes in the app
- [ ] Every asset has exactly one stated role
- [ ] One-take requests say no cuts; multi-shot timings add up to the clip length
- [ ] Subtitles and music explicitly allowed or excluded
- [ ] Thai dialogue has a dub or lip-sync fallback
- [ ] Output checked for identity, contact, unplanned cuts and unwanted text

## Sources

- [Kling 4.0 User Guide](https://kling.ai/quickstart/kling-4-model-user-guide) — first part of a long page was read; recheck keyframe allowance per duration and the audio toggle
- [Kling 4.0 API manual](https://kling.ai/document-api/api/usage-guide/kling-4-0) — omni endpoint, seen as a search extract only
- [Higgsfield — Kling 4.0 and 3.0 guide](https://higgsfield.ai/blog/Kling-3.0-is-on-Higgsfield-User-Guide-AI-Video-Generation) — host-specific, basis for the 3.0 column
