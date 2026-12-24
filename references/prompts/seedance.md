# Seedance 2.x — ByteDance model-specific prompts

Research snapshot: 2026-12-22. Read the [core templates](core.md) for scene locks and physical shot planning. Distinguish direct ModelArk/Volcengine from a host such as Runway; their settings, accepted assets, modes, and token labels can differ. The examples below are original planning examples, not rendered results.

## 1. Choose model, host and mode
| Version / host | Documented ordinary generation duration | Distinctive settings |
|---|---|---|
| Seedance 2.0 / Volcengine | 4–15 s, or smart duration | text, image, video and audio conditioning |
| Seedance 2.0 / Runway | 5–15 s | 480p/720p/1080p; up to 9 image, 3 video, 3 audio refs; video and audio have separate totals under 15s |
| Seedance 2.5 / 2.6 direct | 4–30 s, or smart duration | 2.5/2.6 standard up to 30 image, 10 video, 10 audio refs; video/audio have separate total 30s limits; 2.5-flash has smaller limits |
| Seedance 2.6 / Runway | 4–30 s or Auto | 720p/1080p/4K, 6 ratios or Auto, up to 50 references (30 images/10 videos/10 audio), optional audio/HDR/seed controls |

Direct 2.5/2.6 support Thai prompt input; do not infer dialect/voice fidelity from language support. Use English visual direction and preserve original Thai lines. Not all capabilities are available at every resolution/region/account. Direct API limits for real human faces may differ from host UI and version; respect restrictions and user-authorized media. Use verified actual references; don't treat maximum asset counts as optimal.

Runway 2.6 exposes References, Keyframes, Edit and Extend. References without attachments is text-to-video. Keyframes can take additional references on that host; do not assume this mix on other endpoints. Direct edit/extend task selection and duration semantics differ from new video: Volcengine 2.5/2.6 edit uses adaptive ratio and automatic source-matching duration; choose edit with the target source clip. Consult the current direct API combination table before giving an invocation.

### Production controls (checked 2026-12-24), direct BytePlus API

- **Thai is officially supported** for prompts and audio on 2.5 and 2.6, together with ten other languages. It is the strongest documented choice here for Thai dialogue, but still listen to a test line.
- **Real faces:** reference images or videos containing real human faces cannot be uploaded directly. BytePlus points to trusted model outputs, preset digital characters and authorized real-person assets. AI-made cast sheets are the simpler route; confirm how the host treats them.
- **Resolution:** 2.6 at 720p, 1080p, 4K; 2.6-flash up to 1080p; 2.5 from 480p to 4K; 2.5-flash up to 720p. **24 fps** for all.
- **Ratio:** 21:9, 16:9, 4:3, 1:1, 3:4, 9:16 or adaptive. First-frame, edit and extend tasks accept only `adaptive`, so crop the start frame to the intended ratio first.
- **Audio:** `generate_audio` is a true/false setting.
- **Edit:** `duration` must be -1. **Extend:** 4–30 s. **Last frame:** `return_last_frame` helps chain clips.
- **Draft mode:** 2.5 only, 480p preview before a 1080p or 4K final.
- **Stability:** 1–5 subjects and 1–8 subject images work best; storyboards of 15 panels or fewer.
- **Not stated:** negative prompt field and maximum prompt length.

## 2. Prompt patterns
Use plain natural language with concrete detail ([length and density](length-and-density.md)); time the plot in intervals of about one second or longer, without gaps, and avoid timestamps for rapid repeated actions; choose reference roles, global scene facts and a chronological action plan. The exact label syntax depends on the confirmed host: on Runway use selected labels like @Image 1 and @Video 1. On other hosts use the supplied token or numbered references per documented syntax, never fabricate attachments. Keep notes to the editor outside the prompt.

**Text-to-video**
```text
[Subject, wardrobe, fixed position and clear environment.]
[Viewpoint, shot size, focus, motivated light, color and texture.]
[Camera movement and subject action in chronological order, ending state.]
[Speaker and verbatim dialogue; sound or silence if supported.]
```
**Reference-to-video / multi-shot**
```text
[Goal and duration.]
[Actual image/video/audio labels and roles: appearance only, set layout, movement only, voice, etc.]
[Global continuity: positions, wardrobe, props, world-space light, grade.]
0–[t1]s: [framing, camera path, action, dialogue, contact end.]
[t1]–[t2]s: [cut or continuation, next view, correct entry and end states.]
[End interval: action settles, sound and relevant invariants.]
```
Time intervals and exact cut cues are planned timing, not frame guarantees. Maintain total time and realistic dialogue/action pacing; use shorter clips if the sequence is overloaded.

## 3. Referencing and keyframes
- Character sheets: choose consistent faces, wardrobe, proportions and views. Assign each intended character an actual image, exclude irrelevant backgrounds.
- Environment: assign a layout/location image as the set, with named landmarks and consistent seats. If a composition grid represents simultaneous alternate views, do not accidentally tell the model they are chronological beats.
- First-frame only: start at supplied composition; describe the motion and final hold, not a replacement setup. First/last: match identity and spatial state, choose a feasible transition rather than a geometry morph. Example: `Begin in the provided seated pose. The woman slowly raises her eyes from her open book, then rests her left hand next to it, settling into the final image. The camera remains locked.`
- Camera blockout/previs: bind a real reference video to path/timing only (or layout/blocking when desired), a separate image to identity/wardrobe, another to location if applicable. Explicitly decline importing the preview's appearance; specify real visual look. Do not promise frame-exact path, scale or occlusion. When using a moving camera, carry the actual local geometry and physical direction of light.
- Motion transfer: state whether to copy the subject action, framing, timing or all three. If using multiple refs, define which asset provides what; remove conflicting instructions or additional actors.
- Audio reference: specify whether it supplies delivery, voice, effects, ambience or rhythm; do not reuse words, music or identity inadvertently. Use only authorized voices. Thai line pronunciation and sync must be checked.

## 4. Blockout example (one shot)
Hypothetical mapping: @Video 1 = approved gray camera blockout; @Image 1 = character; @Image 2 = book café. On Runway 2.6 References mode select actual assets, 8s, 16:9.
```text
@Video 1 guides only the camera path and timing; use @Image 1 for the woman's identity and wardrobe, and @Image 2 for the actual café layout and materials. One continuous 8-second shot. The camera slides gently along the open aisle to reveal the woman beside the rain-streaked window. Follow the movement in the blockout without inheriting its gray shapes or lighting. She remains seated, resting her hands beside an open book, then raises her gaze and holds. Soft west-window daylight, muted cyan-green surroundings, warm-neutral skin, subtle lens falloff. Rain and quiet room ambience.
```
Check whether the blockout route is physically playable with the café assets; if not reconcile inputs before using.

## 5. Multi-shot example — MAYBEE café, 15 seconds
Hypothetical approved mapping: @Image 1 Mali, @Image 2 Fah, @Image 3 café layout. These names are sample labels, not evidence of uploads. North/south seats, east aisle and west rainy window are staging assumptions; adapt to actual layout. Runway 2.6 References, 15s.
```text
A restrained Bangkok romance scene. Use @Image 1 for Mali's identity and wardrobe; @Image 2 for Fah's; @Image 3 for the café geometry and furniture. Mali sits north, Fah south, facing each other. Both hands rest apart beside the open book. Camera viewpoints remain east of the conversation axis. Diffuse rainy daylight comes from the west window, natural skin, muted cool green background and soft contrast.

0–5s: Eye-level medium close-up of Mali from the southeast aisle. She looks at Fah and says softly in Thai: "อยู่ต่ออีกหน่อยได้ไหม". She waits, blinks once and draws a small breath; hands stay apart.
5–10s: Cut to a close tabletop insert from the east. Fah reaches gently with her right hand and rests it over Mali's left. Natural touch and settling fingers; the book stays open.
10–15s: Cut to an eye-level close-up of Fah from the northeast aisle. She looks toward Mali and smiles faintly, silent. Their joined hands remain together below frame.

Rain and soft room tone; no extra speech, music or subtitles. Keep the same world-space window position and contact state between cuts.
```
Inspect whether it actually keeps all three cuts, uses the correct speaker and preserves hand contact.

## 6. Editing and extension
- Select correct Edit mode and the source video. Explicitly request a local change rather than a new clip. Example: `In the tabletop insert of @Video 1, replace only the mug with the ceramic mug from @Image 1. Keep the hand contact, book, existing framing and dialogue.` Set source-matching length/ratio per actual API or UI; check geometry and original audio after editing.
- For extension, identify whether to append after the final frame or prepend before the opening; state the initial/end state and camera phase, not ambiguous "forward" terminology. Example: `Append a 5-second continuation after @Video 1 ends. The woman remains seated, holding her partner's hand. She glances down at their hands and then back up; the same rain ambience and fixed light continue.`
- Extend may return a different structure/duration depending on host; inspect whether response contains only new footage or joined source before assembly.
- For exact words on printed props, check every frame or use a verified reference/overlay later. Do not confuse visible subtitles with spoken dialogue.

## 7. Preflight and correction
Check version/host, mode compatibility and actual labels, duration/input limits, world locks, screen direction, speaker/time, physical camera movement and cut continuity. For incorrect identity, repair conflicting reference images first; for movement drift, simplify path and isolate motion source; for cut errors, split into a shorter controlled sequence; for hand morphing, simplify contacts and test the insert separately. No guaranteed matching or audio fidelity; review generated footage before using. Reference limits and price vary; don't request redundant paid takes without need.

## Sources
- [BytePlus Seedance 2.6 tutorial (markdown)](https://docs.byteplus.com/docs/en/modelark/seedance-2-6.md) and [2.5 prompt guide](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md)
- [BytePlus Seedance 2.0 prompt guide](https://docs.byteplus.com/en/docs/modelark/seedance-2-0-prompt-guide)
- [BytePlus Seedance 2.0 tutorial](https://docs.byteplus.com/en/docs/ModelArk/seedance-2-0)
- [BytePlus Seedance 2.5/2.6 tutorial](https://docs.byteplus.com/en/docs/modelark/seedance-2-6)
- [Volcengine video generation tutorial](https://docs.volcengine.com/docs/ark/video-generation-tutorial?lang=zh)
- [Volcengine Seedance 2.5 and 2.6](https://docs.volcengine.com/docs/ark/seedance-2-5-and-2-6?lang=zh)
- [Runway Seedance 2.0 guide](https://help.runwayml.com/hc/en-us/articles/50488490233363-Creating-with-Seedance-2-0)
- [Runway Seedance 2.6 guide](https://help.runwayml.com/hc/en-us/articles/58708917159315-Creating-videos-with-Seedance-2-6)
