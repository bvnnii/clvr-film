# Kling 4.0 / 3.0 — model-specific prompting

Research snapshot: 2026-12-24. Use the [core templates](core.md) for scene locks and physical staging. Kling runs on its own site, its API and many hosts, and limits differ between them: confirm version, host and mode first. Examples are hypothetical prompt plans, not rendered results.

## 1. Choose version and mode

| Item | Kling 4.0 (Kling's own guide) | Kling 3.0 (host documentation) |
|---|---|---|
| Duration | 3–30 s, default 10 s; Flash 3–20 s | 3–15 s |
| Resolution | 720p / 1080p / 4K; Flash 720p. Some hosts expose only 720p/1080p | 720p / 1080p / 4K |
| Multi-shot | On by default; the model splits shots itself | Up to 6 shots, at least 1 s each; one host lists 5. The default for `multi_shot` differs by host |
| Frames | First, last and up to 10 keyframes | Start, end or both |
| References | Max 15 combined: 10 images, 5 videos (30 s total), 3 voice profiles, 7 elements | Elements tagged with @ |
| Prompt length | Up to 8,000 tokens. Tencent Cloud lists 26,000 English or 11,000 non-English characters | 2,500 characters recommended, 3,072 maximum |
| Ratio | 21:9, 16:9, 1:1, 9:16, Auto | 16:9, 9:16, 1:1 |
| Audio | Stereo, on by default, no toggle in the app guide. Subtitles and background music may be added | Native audio on/off; off by default on Tencent Cloud and Wiro |

**Mode exclusion (4.0 consumer guide):** Omni Reference and Keyframes cannot be combined in one task. The API manual describes a separate omni endpoint that accepts keyframes together with elements, voices and an action video. Do not assume the app has it.

**Thai dialogue:** the languages listed in Kling's 4.0 guide are Chinese, English, Japanese, Korean, Spanish, Portuguese, German, French and Hindi. Thai was not among them. Default for Thai lines: generate without speech, or treat native Thai as a test take, and plan a dub or lip-sync pass ([sound design](../sound/sound-design.md)).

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

## 5. Production controls (checked 2026-12-24)

- **Negatives:** no separate field on Tencent Cloud for either version; exclusions go inside the prompt. Several 3.0 hosts expose a `negative_prompt` of up to 2,500 characters.
- **Seed:** none found in the pages read.
- **fps:** output listed as 24 fps for 4.0 reference video.
- **HDR (4.0):** Kling's guide marks 10-bit HDR as coming soon, while Tencent Cloud already exposes `dynamic_range: hdr` at 1080p or 4K. It is a setting, not a prompt word.
- **Last frame:** needs a first frame too. Kling 4.0 Flash has neither last frame nor multiple keyframes.
- **Extension (4.0):** announced as coming soon. Plan a new clip from an approved last frame instead.
- **3.0 shot template on Tencent Cloud:** `shot 1, 4, [description]; shot 2, 4, [description];` with at most 512 characters per shot, and durations that add up to the clip length. Use it only on hosts that document it.
- **3.0 elements:** up to 3 in image-to-video on Tencent Cloud.

## 6. Quality gate

- [ ] Version, host and mode named; no mix of Omni Reference and Keyframes in the app
- [ ] Every asset has exactly one stated role
- [ ] One-take requests say no cuts; multi-shot timings add up to the clip length
- [ ] Subtitles and music explicitly allowed or excluded
- [ ] Thai dialogue has a dub or lip-sync fallback
- [ ] Output checked for identity, contact, unplanned cuts and unwanted text

## Sources

- [Kling 4.0 User Guide](https://kling.ai/quickstart/kling-4-model-user-guide) — no keyframe cap per duration was found
- [Kling 4.0 API manual](https://kling.ai/document-api/api/usage-guide/kling-4-0) — omni endpoint, seen as a search extract only
- [Tencent Cloud — Kling API guide](https://www.tencentcloud.com/document/product/1300/83714) — host limits for V4 and V3
- [Wiro — Kling V3](https://wiro.ai/models/klingai/kling-v3) and [Atlas Cloud — Kling 3.0](https://www.atlascloud.ai/models/kwaivgi/kling-v3.0-std/text-to-video) — host limits
- [Higgsfield — Kling 4.0 and 3.0 guide](https://higgsfield.ai/blog/Kling-3.0-is-on-Higgsfield-User-Guide-AI-Video-Generation) — host-specific, basis for the 3.0 column
