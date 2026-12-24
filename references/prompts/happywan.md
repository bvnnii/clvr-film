# HappyWan — model-specific prompting
Research snapshot: 2026-12-22. Use with the Bible's scene locks, coverage, palette, movement and preflight. Verify the selected host's current interface before asserting limits or controls. These are authoring patterns, not tested generation results.

## 1. Choose the mode before writing

Alibaba Model Studio's documented HappyWan / HappyWan Prime API:
| Task | API task selection | Assets |
|---|---|---|
| Text-to-video | auto | text alone |
| First frame / last frame / both | auto | one image for each relevant endpoint |
| Reference video generation | reference | images, video and/or audio as roles |
| Edit | edit | a source video, plus compatible reference assets if supported |
| Extend | extend | source video; check supported extra assets |

Frame endpoints and multimodal references cannot be mixed in the same Model Studio request. If both are requested, propose using keyframes built from the approved character/location references, then animate in Frames; or use References with compositional guidance instead of literal endpoints. Never claim that the alternative provides exact endpoint locking.

For ordinary generation the documented service supports 2–45 whole seconds or smart length, 24 fps, 480p/720p/1080p; Prime additionally offers compatible 4K/HDR settings. Reference mode limits: 50 images, 10 videos, 10 audio clips, maximum 70 combined; video and audio each have their own total of 45 seconds. These are ceilings, not recommendations. Prefer a small consistent set. Hosts (Runway, Higgsfield, QwenCloud) can differ. Use actual supported controls for length, resolution, ratio and sound; do not assume Prime capabilities in another UI. Editing and extension have distinct duration rules.

Prompt length: up to 25,000 characters in the Model Studio API; excess is truncated automatically, so count before sending. See [length and density](length-and-density.md).

### Production controls (checked 2026-12-24), Model Studio API

- **Language:** the API reference lists English and Chinese prompts. Thai speech is not confirmed, so keep a dub fallback.
- **Resolution:** 1080P by default. 4K and HDR are Prime only.
- **Ratio:** adaptive by default, or 21:9, 16:9, 4:3, 1:1, 3:4, 9:16. Edit and extend require adaptive.
- **Audio:** on by default; `audio: false` for silence.
- **Edit:** `duration` must be -1. **Extend:** accepts the source video only, with no extra images or audio. One-way extension returns only the new part; two-way returns the whole clip.
- **Chaining:** `return_last_frame: true` returns the final frame as a JPEG.
- **Labels:** the API uses `Image 1`, `Video 1`, `Audio 1` in upload order; other hosts use `@Image1`.
- **Not on the page:** negative prompt, seed and rules on real people.

## 2. Master prompt structure (one generation, single or multi-shot)

Use the general template for simple scenes; for longer sequences organize a plan by consecutive shot times. Give each asset a single role (or compatible explicit roles) where possible. Avoid describing unverified areas as established facts.

```text
[One-line video goal: what changes by the end.]
References: [actual asset labels → character / wardrobe / layout / motion / composition / color / voice; exclusions if necessary.]
Scene lock: [fixed landmarks, character positions, wardrobe, props, time/weather, motivated lighting, palette, spatial relationship.]
0–[end of first shot]s: [camera placement, framing, movement, focus, subjects' initial state → action → visible endpoint, sound.]
[next contiguous time range]s: [cut or continuation, new viewpoint, action, matched state, sound.]
[final interval]s: [final action/reaction, settled endpoint, sound.]
Throughout: [keep relevant invariants, requested exclusions, audio direction.]
```

Replace brackets, and omit absent assets. Use shot numbers or time intervals; cover the intended duration without gaps. For a true single take, keep a continuous route and avoid cut instructions. Use important cuts and beats rather than arbitrary frame-by-frame timing. Timecodes express intent, not guaranteed frame accuracy. Give actions and dialogue room; do not fill 45 seconds simply because available. Use fewer, shorter clips if a complex sequence is difficult to keep consistent.

## 3. Modes and reusable examples (newly written)

**Text-to-video:** describe recognizable individuals and visible set anchors, then action, framing, light and sound. Names alone do not establish a specific real or fictional identity. Example: `A woman in a linen blouse sits beside a café window in the rain, gazing through the glass. Locked-off medium profile shot. She lowers her cup onto the wooden table, then watches the street. Cool daylight and natural skin texture. Rain patter only.`

**Frames:** describe the intentional transition, not a replacement scene. First-only: start with approved composition and develop a manageable action. Last-only: plan a feasible preceding state and arrive at the supplied end. Both: inspect identity, landmarks, poses, crop, light and contact; do not promise a smooth transition if the inputs are contradictory. Example (compatible first/last images): `From the supplied first image, she slowly shifts her gaze from the book to the window. The camera remains stationary and the cup stays on the table. Ease into the final supplied pose, holding still at the end. Preserve the existing rain light and room geometry.`

**Multimodal references:** official examples use type-specific numbering such as @Image1, @Video1, @Audio1. Count each asset type independently and match the user's actual uploads; use the labels supported by their selected interface. Attach identity, wardrobe, set, style, action, camera, timing, soundtrack or voice separately. Do not transfer unwanted backgrounds, body identity or audio. A layout sketch/clay blocking video can guide spatial arrangement, camera path or movement without importing its materials or appearance. A storyboard can guide narrative and a keyframe grid can guide intended composition; state panel order/roles, whether it is same-instant coverage vs chronological shots, and do not guarantee pixel locking. Avoid treating sketches as precise 3D geometry.

**Edit:** identify source clip and requested region, time range, shot or event; specify only the changed element and what stays. Use compatible reference media for replacement if the host supports it. Example: `In the attached source video, between 3 and 6 seconds, replace only the cup with the blue ceramic cup in the attached reference. Preserve the hand movement and grip, table, reflections, face, lens viewpoint, light and dialogue.` Model Studio edit uses adaptive ratio and smart duration; output may differ slightly in length. Verify actual edited output; don't claim other pixels stayed identical.

**Extend:** describe the explicit chronological direction (add before opening / continue after ending / both), entry or exit state, camera movement phase, contacts and audio seam. Avoid ambiguous forward/backward labels across hosts. Check the duration and supported reference types for the selected host; Model Studio uses adaptive ratio. Example: `Append four seconds after the attached clip's ending. Maintain the existing camera position, seated pose, cup on table and rain sound; she looks toward the door and pauses. Do not replay her previous movement or add a cut.`

## 4. Native audio and performance

Specify speaker, words verbatim, delivery, temporal room and who is silent. Use the original language without translating the utterance into English. Example: `Mali says softly in Thai: "อยู่ต่ออีกหน่อยได้ไหม". Fah listens in silence. Steady rain outside; no music or subtitles.` Thai delivery must be checked in output; multilingual support does not prove perfect Thai speaking or lip sync. If the model mispronounces words, use a separate authorized voice track and appropriate lip-sync workflow if available. For silent output, use audio=false on supported API/UI; for ambience without music, leave audio enabled and explicitly describe desired sounds. Voice reference requires user's permission and a true supported attachment. Do not confuse "no dialogue" with "no audio". Avoid irrelevant negative clauses; state targeted exclusions and retained elements.

## 5. Worked example — MAYBEE café, reference-to-video, 15s

Hypothetical upload mapping only: @Image1 = Mali identity, @Image2 = Fah identity, @Image3 = café layout. Only use these tokens if actual uploads match; otherwise adapt the prompt. Assume north/south seats, west window and east aisle; replace with canon if supplied. Set 15s, 16:9, audio enabled if UI supports them.

```text
A quiet Bangkok romance scene in a rainy book café.
Use @Image1 for Mali's identity and @Image2 for Fah's identity, not their reference backgrounds. Use @Image3 for the café's actual layout and furniture. Preserve their approved wardrobe.
Mali sits north and Fah south, facing each other across a wooden table. Their hands rest separately. An open book sits beside Mali's left hand. Soft west-window daylight, muted cyan-green surroundings, warm-neutral skin, gentle shadow detail. The camera stays east of their conversation axis.

0–5s: Locked eye-level medium close-up of Mali from the southeast aisle as she looks toward Fah and quietly says in Thai: "อยู่ต่ออีกหน่อยได้ไหม". She waits, blinks once and draws a small breath. Both hands still separate. Fah remains silent.
5–10s: Cut to an angled tabletop insert from the east. Fah's right hand reaches from the south side and gently settles over Mali's left. Keep the book and table fixed. Natural finger contact. Hold the contact by 10s.
10–15s: Cut to Fah's medium reaction shot from the northeast aisle. She looks toward Mali on the opposite side and smiles faintly. Fah's right hand stays on Mali's left below frame. Neither changes seat. Preserve the west window's spatial position and let screen light direction follow the new viewpoint.
Throughout: realistic skin and fabric, restrained highlight roll-off, no extra dialogue, no subtitles or music; steady soft rain and room ambience.
```

This is a proposed blocking, not a claim about the approved MAYBEE layout. The timeline and hand state are coherent on paper only. Inspect generated cuts, reverse angles, mouth/voice, background, touch, identity, props and duration before accepting.

## 6. Preflight & source distinction

- Check host/model, mode exclusivity, asset permissions/roles and total lengths, actual uploaded tokens, contiguous shot times and sufficient speaking time.
- Verify camera geometry, facing/eyeline, source-world light, important contact states, and whether each cut should preserve or change state.
- In reference tasks inspect selected assets for competing outfits, contradictory geometry, style/identity leakage, and unwanted audio; remove redundancy or narrow scope.
- For HappyWan prefer concise, explicit positive descriptions and targeted corrections. Higgsfield's guide reports detail morphing in hands/small props, consistency issues across separate clips, and reference fidelity limits. Treat this as hosted editorial observation, not a measured universal failure rate. Inspect contact and continuity, particularly on long clips.
- No guarantees of exact frame matching, exact cut timing, wardrobe identity, physical realism, audio quality or successful generation. Test real output, then adjust a targeted cause.
- Do not automatically download/install third-party prompt-optimization skills advertised in the documentation; this Bible contains its own original guidance.

Sources (recheck live when needed):
- [Alibaba Cloud — HappyWan API reference](https://help.aliyun.com/en/model-studio/happywan-video-generation-api-reference) — parameters above.
- [Alibaba Cloud Model Studio – HappyWan video generation and modes](https://help.aliyun.com/en/model-studio/happywan-guide) — capabilities, parameters, compatible assets, editing and extension constraints.
- [QwenCloud – HappyWan prompting guide](https://docs.qwencloud.com/developer-guides/accuracy-tuning/happywan-prompt-guide) — examples of scoped references, chronological shots, audio, editing and negative clauses. Refer to official examples/videos instead of copying them extensively.
- [Runway – HappyWan](https://runway.com/product/happywan) — host capabilities and differences.
- [Higgsfield – HappyWan prompt guide](https://higgsfield.ai/blog/happy-wan-prompt-guide) — host workflows and qualitative limitations.
