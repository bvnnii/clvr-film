# Google Veo 3.1 / Flow — model-specific prompting

Research snapshot: 2026-12-22. Use the [core templates](core.md) for scene locks and physical staging. Google Flow is a product with multiple models, not synonymous with Veo. Do not silently substitute Omni for Veo. Confirm active model, mode, region and subscription. Examples are original prompt plans, not actual generated output.

## 1. Model/host distinction
| Context | Supported length and features (check current docs) |
|---|---|
| Google Flow Veo 3.1 Lite | Text, first frame, first/last frames: 4/6/8s. Ingredients: 8s only. Standard 720p. Flow does not offer video edit or extend for Lite. |
| Google Cloud Veo 3.1 Generate | 4/6/8s; reference-image generation only 8s; text, first image, first/last frames, supported asset references, native sound and video extension. Up to 4K subject to mode/parameters. |
| Google Cloud Veo 3.1 Fast | 4/6/8s; 720p/1080p. Text/frames, asset reference and extension supported; verify duration restrictions for reference mode. |
| Google Cloud Veo 3.1 Lite preview | 4/6/8s; 720p/1080p; text/frames and extension supported in Cloud spec, asset reference not supported in that spec. This differs from Flow features. |
| Google Flow Omni Flash 1.2 | Different model. Docs list lengths 3–10s without subscription, 3–15s with subscription, mode and plan dependent; supports editing and paid extension. Use the [Gemini Omni guide](gemini-omni.md) if user selects it. |

Cloud Veo 3.1 lists 16:9 and 9:16, 24 fps, English prompt language. Thai dialogue should be preserved verbatim as a creative instruction; language accuracy is not guaranteed. Cloud subject reference mode supports up to three images of a single subject, not necessarily three separate identities. Do not invent UI controls or assume an API mode supports Flow ingredients; check official mode-specific docs.

Prompt length: 1,024 tokens in the Gemini API. Compact is often required here; keep identity, dialogue, contact, light direction and end state. See [length and density](length-and-density.md).

### Production controls (checked 2026-12-24)

- **Resolution and duration are linked:** 1080p, 4K and reference images need 8 s; extension runs at 720p. Third-party guides quoting Google's docs; confirm in the interface.
- **Audio:** guides to the Gemini API describe it as always on; other gateways expose `generateAudio`.
- **Negatives:** a `negativePrompt` appears in Google Cloud examples but not in the Gemini API parameters. Use the field only where it exists.
- **Seed:** optional where exposed; it helps similarity but does not guarantee the same result.
- **People:** a `personGeneration` setting controls whether people, or only adults, may be generated, and allowed values vary by mode.
- **Extending speech:** a voice that is not present in the last second of the clip does not extend well.
- **Multi-shot:** no shot list setting. Generate separate clips and edit.

## 2. Core prompt model

### Text-to-video
```text
[Shot size, reachable viewpoint, height, camera path or lock.]
[Subject's visible characteristics, wardrobe, starting position, gaze and setting.]
[Specific action and its endpoint, with motivated direction and pace.]
[Focus/optical rendering, world-space light, tone, texture and ambiance.]
[Speaker says: Exact original-language words. Sound and listener behavior.]
```
Prefer an uncluttered story beat per 4–8s clip. Use the same stable character and voice descriptors across separately generated scenes; if the actual endpoint supports seed, reuse it as an optional consistency cue, never promise identical identity. Re-use approved reference assets when mode permits.

### Image-to-video (first frame)
Let the image provide the composition/appearance. Describe the subject action, scene motion and camera motion the viewer needs to see, not repeat the entire still. Identify subjects by a simple visible role where ambiguous.
```text
The seated woman lifts her gaze from the book toward the person opposite. She stays in her seat, fingers relaxed beside the open book. The camera remains locked at the original angle. Rain trickles down the window; her hair moves slightly as she breathes. The final expression settles into a quiet smile.
```
Avoid inserting new angle, costume or time-of-day unless explicitly intended; if the still already depicts a mid-action pose, plan continuation instead of restarting it.

### Frames (first/last)
Supply actual endpoint images in supported Frames UI/API, not fabricated prompt tags. Identify what changes; ensure positions and occlusions allow a feasible path to the last image.
```text
Starting with the supplied opening frame, she lowers the cup back onto the wooden tabletop, maintaining a natural finger grip until it touches the surface. Let her hand release it and rest beside the cup. Ease into the supplied final frame. Fixed camera and consistent soft window illumination throughout.
```
If end frame is a different camera viewpoint, choose a real camera move or a deliberate cut if exactly requested, rather than invent a spatial morph. Exact matching is not guaranteed.

### Ingredients / reference mode
Use the user's selected Flow project asset names (type @ then choose actual existing character/asset). Explain each role: face/identity, apparel, location, prop or look. Cloud Veo subject-reference images differ: assign compatible views of a single subject per documented limit. Do not apply arbitrary @Image1 or video-reference syntax to raw Cloud Veo. Reuse approved identity assets or generate compatible start frames first. Do not promise multiple independent subjects from a single-subject API.

## 3. Dialogue, audio and negatives
For Veo use the Google documentation convention: speaker action followed by colon, no quotation marks, to reduce unwanted on-screen text. Example:
```text
Mali looks quietly at Fah and says in Thai: อยู่ต่ออีกหน่อยได้ไหม
Fah listens silently. The only other sound is rain on the window and soft room ambience.
```
Allow enough time for speech and reaction; split a long utterance rather than changing the script. Do not imply a voice recording reference is supported merely because Veo generates sound. Separate native speech and post-production voice where necessary, with authorized assets. Visible text is a different requirement.

If a selected API exposes a separate negative prompt field, use concise unwanted elements rather than commands e.g. `captions, watermark, extra cups`; positively word desired output in the main prompt. Do not invent a negative field for Flow or add a universal negative list. Keep prompt scope tight rather than stacking every camera/film term.

## 4. Worked example — MAYBEE scene, 3 independent 6s clips
Assume Veo 3.1 text-to-video or compatible first-frame mode (for first-frame, adapt to motion only). Choose 6s per clip, 16:9; if using Flow Lite Ingredients choose supported 8s clips and adjust/trim according to edit. Hypothetical staging: Mali north, Fah south, window west, aisle east. Proposed wardrobe, scene and lighting only; replace with actual canon and approved references. Each independent prompt repeats necessary anchors.

**A — dialogue, medium close-up**
```text
Eye-level medium close-up from the southeast aisle of a quiet Bangkok book café. Mali in an ivory linen blouse sits on the north side of a wooden table facing Fah on the south side. An open book lies beside Mali's left hand; their hands are separate. Diffuse rainy daylight from the west window, muted blue-green surroundings, natural warm-neutral skin. Locked camera. Mali looks at Fah, hesitates, then says softly in Thai: อยู่ต่ออีกหน่อยได้ไหม
She waits for the answer, blinks once and swallows. Fah stays silent, hands separate. Rain on glass and faint room ambience.
```
**B — tabletop insert, contact**
```text
Locked angled tabletop close-up from the east aisle of the rainy café. Mali's left hand rests beside the open book on the north side of the table. From the south side, Fah's right hand slowly crosses the table, settles gently over Mali's left with natural physical contact, then holds. Both women stay seated. Soft light from the fixed west window, muted cool background and readable skin texture. Quiet rain, no dialogue.
```
**C — Fah reaction**
```text
Eye-level close-up from the northeast aisle, east of the conversation axis. Fah remains seated on the south side of the same wooden table facing Mali off-camera. Her right hand remains resting over Mali's left below the crop. Fah breathes quietly and allows a subtle affectionate smile, then holds. Diffuse daylight from the same west-facing window lights the window-facing side of her face; natural warm-neutral skin, muted green surroundings, gentle contrast. Locked camera. Rain and quiet room sound; she remains silent.
```
Times: 18s total at 6s each. Cut state: only B establishes contact. Re-projected light may change screen side; the window does not move. With no actual attachments, names are not an identity guarantee.

## 5. Extension / multi-clip workflow
For Cloud Veo where extension is available, current docs describe a 7s addition to a 1–30s input (up to 37s output); verify model-specific shape/resolution/audio rules. Flow Lite does not expose Extend in the cited Flow matrix; use compatible model only with user agreement or an accepted last frame as a new clip. Do not call the latter a true context continuation. Describe the next action, camera state and sound seam, preserving the prior visible endpoint. Review the actual resulting content and determine whether trimming/assembly is required.
For many shots, independently select supported durations, scene reference and coverage, then assemble in an editor rather than forcing frame-accurate multicuts into one short clip. On revision use the least necessary change; for actual generated frames, inspect identity, hand contact, geometry, speaker, audio and cut. No generated video is implied by a prompt plan.

## Sources
- [ScreenWeaver — Veo 3.1 settings](https://www.screenweaver.ai/blog/prompting-veo-guide), [Prompt Architects — Veo audio](https://prompt-architects.com/blog/150-prompting-audio-in-veo-3-1-sound-music-ambience) and [Vercel — Veo 3.1 parameters](https://vercel.com/ai-gateway/models/google/veo-3.1-generate-001) — third-party, used for production controls
- [Google Flow — create video](https://support.google.com/flow/answer/16353334)
- [Google Flow — models and supported features](https://support.google.com/flow/answer/16352836)
- [Google Cloud — Veo 3.1 model specifications](https://docs.cloud.google.com/gemini/platform/models/veo/3-1-generate)
- [Google Cloud — video generation prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide)
- [Google Cloud — best practices](https://docs.cloud.google.com/gemini/platform/models/video/best-practice)
- [Google Cloud — reference generation](https://docs.cloud.google.com/gemini/platform/models/video/generate-videos-from-references)
- [Google Cloud — extend videos](https://docs.cloud.google.com/gemini/platform/models/video/extend-videos)

## Quality gate

- ตรวจ host/model mode ก่อนใช้ — Flow Lite, Cloud Veo, Flow Full มี feature ต่างกัน
- ไม่ force frame-accurate multicut ใน clip เดียว — assemble ใน editor
- Extension ตรวจ duration/resolution/audio rules ของ model version ที่ใช้จริง
- ไม่อ้างว่า prompt plan = ผลจริง — inspect actual generated output
