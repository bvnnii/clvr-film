# Runway native video models — Gen-4.5, Gen-4/Turbo, Edit Studio and tools

Research snapshot: 2026-12-22. Runway hosts third-party models as well as its own models. If user selects Seedance, HappyWan or Muse Video on Runway, read the corresponding model guide, not this Gen-4.5 recipe. Use [core prompts](core.md) and relevant scene/continuity knowledge. Examples are unrendered original prompts.

## 1. Choose task and version, not just the platform
| Native model/tool | Typical role and documented controls |
|---|---|
| Gen-4.5 | Text-to-video or image-to-video; 2–10 seconds, 24/25 fps options in Runway UI |
| Gen-4 / Gen-4 Turbo | Legacy image + text video, requires opening image; 5 or 10 seconds, 24 fps, text prompt up to 1000 characters; Turbo useful for lower-cost iteration |
| Animate Frames / Animate with Keyframes app | Opening/ending frames; check live app/model and available duration |
| Aleph 2.0 / Edit Studio | Existing video adjustment, single or multi-shot source up to 30s; can use an edited still to guide the change |
| Act-Two | Performance transfer using actual driving performance and character image/video; not a text-only motion generator |

Prompt length: 1,000 characters for Gen-4/Turbo and for Gen-4.5 in Runway's API format. Some hosts list 2,000 or 5,000 for Gen-4.5. See [length and density](length-and-density.md).

### Production controls (checked 2026-12-24), Gen-4.5

- **Output:** 720p, 24 or 25 fps.
- **Ratio:** text-to-video is 16:9 only in the app, and hosts of the API also list 9:16. Image-to-video adds 1:1, 4:3, 3:4, 9:16 and 21:9.
- **Frames:** start image only. **References:** none yet; Runway says more inputs are coming.
- **Seed:** exposed by API hosts, not described on Runway's help page.
- **Audio:** unresolved. Runway's help page does not mention it, while one unofficial API lists it as on. Plan sound in post and check the clip.
- **Multi-shot and extend:** not described for Gen-4.5.

Do not invent negative fields, seed parameters, reference token syntax, end-frame slots, native speech synthesis or extension controls for Gen-4.5. Use task-specific apps for other controls; read current host docs. The image composition, actual model and UI settings constrain aspect, generation duration and output. Do not confuse third-party model support with native Gen-4.5 capabilities.

## 2. Native prompting

### Gen-4.5 text-to-video
Build scene from visual description plus motion. Camera, subject, action, environment, layer/focus, lighting and grade can be expressed in any clear order. Choose a few physically motivated controls rather than a stack of cinematic keywords.
```text
[Shot type, angle or reachable world-space viewpoint].
[Subject's visible appearance, blocking and environment].
[Subject action and endpoint; camera movement with pace and stop].
[Lighting, color, textures, focus and temporal behavior].
```
Example:
```text
Eye-level medium-wide shot from the east aisle of a small rainy Bangkok café. Two women in muted ivory and dark blue sit across a wooden table beside a west-facing window. One open book and two cups sit on the table. The woman in ivory looks up from the pages toward her companion. Fixed camera; both remain seated, hands resting on their own sides. Soft cool window light, neutral-warm individual skin, gentle contrast, natural fabric texture and rain outside. A quiet, unhurried moment.
```
Names alone will not lock identity if image references are absent. Use approved first frames for more visual consistency where practical.

### Gen-4.5 / Gen-4 image-to-video
Treat image as composition and look. Write a short motion prompt: what moves, in what direction, its pace, and final state. Identify the visible person/prop by role or placement. Add relevant visual details only when intentionally introducing/changing an element.
```text
The woman nearest the window slowly raises her eyes from the book and makes a small smile. Her left hand stays relaxed beside the open pages. The camera is locked off and holds its framing. Raindrops trickle down the glass; movement is gentle and natural.
```
For Gen-4 legacy specifically use positive phrasing (it does not support negative prompting as a separate technique). Prefer "fixed camera; uninterrupted shot" to a list such as "don't move, no cuts". In Gen-4.5 start with essential motion, then refine only where actual result fails. Do not generate camera/speed/focus changes merely because there is room.

### Timing and camera examples
Use then/after/before for natural beats or sparse time windows for sequential motion when helpful. Prompted timing, path or ending composition is not exact.
- Dolly: `The camera gently moves toward the seated woman along the clear aisle, holding its lens angle and level horizon, then stops on a medium close-up.`
- Pan: `From a stationary tripod, pan slowly from the open book to her face and settle there while she keeps reading.` (choose framing compatible with rotation; no translational parallax claimed).
- Rack focus: `The camera holds the framing; focus shifts gently from the cup in the foreground to her eyes farther behind it.`
- Ambient hold: `The camera stays locked while the curtain lifts slightly in the breeze and rain beads on the glass.`
If unwanted cuts appear, check for contradictory shot changes or excessive action, use a continuous take description, choose longer supported length or simplify. For a nearly still shot describe desired small movement and fixed camera; stabilize in post if appropriate. Do not equate dolly with optical zoom.

## 3. First/last keyframes, edit and performance
- **Animate Frames**: select verified app, provide actual compatible start/end images. Describe a plausible motion between approved poses with fixed anchors. Example: `She slowly closes the book, leaves her hand resting on its cover and relaxes into the supplied final pose. Steady side-view camera and unchanged window light.` For two identical frames, a restrained ambient loop is plausible, not guaranteed frame identity. Compare rendered endpoints before accepting.
- **Aleph 2.0 / Edit Studio**: use existing source video; select a representative keyframe showing the target clearly, preview the edited still, supply a genuine optional reference if needed and generate video. Use short edits, and extra motion only if change requires motion absent in the source. Example: `Replace the white cup with the matte dark-green ceramic mug; retain its position and the actual hand grip.` Verify the edit in other angles too, not just selected still. If the intended target moves or is occluded, inspect all intervals. Do not claim lossless unchanged pixels.
- **Act-Two**: provide authorized driving performance (acting, facial expression, gestures and audio) and the actual character image/video. With an image, gesture/body performance and environmental motion can be generated; with character video, it primarily controls facial motion/expressions while retaining the existing shot and motion; gesture control is not available in the cited native workflow. Use clear face visibility and appropriate framing; check dialogue, hands and identity. Do not tell Gen-4.5 to lip-sync an arbitrary attached audio track as if this were Act-Two.
- **Continuation**: if a native app supports extension, verify it explicitly. Otherwise export the accepted ending frame and animate the next planned action; this preserves a still pose, not full prior motion/audio context. For a new reverse angle, use a correctly designed opening frame for that angle instead of morphing the previous composition.

## 4. Worked example — MAYBEE / Gen-4.5 I2V
Assume three separately supplied, approved opening stills, each designed with the same real café geometry, Mali north and Fah south, west window, east aisle. No actual references are attached in this example. Set each clip to 5s, matching aspect. Design frame poses to match edit-state continuity. The plan ends with hand contact; dialogue is a separate production instruction rather than claimed native Gen-4.5 audio.

| Shot | Opening still requirement | Motion prompt |
|---|---|---|
| A, MCU Mali | Mali seated; hands separate; gaze toward Fah | The seated woman raises her eyes toward the person opposite, pauses, and her expression softens. Her hand rests beside the book. Locked camera, gentle breathing. |
| B, tabletop insert | Both hands separate, book in unchanged position | The right hand from the south side reaches across the tabletop, gently rests on the left hand beside the book and settles. Both hands hold contact. Still camera, realistic finger movement. |
| C, reaction Fah | Fah looking toward Mali; joined hands offscreen or already visible | The woman continues looking at her companion. A small smile appears and settles. She remains seated and her right hand continues resting on her companion's left. Camera holds the original composition. |

If A needs Mali's exact Thai speech "อยู่ต่ออีกหน่อยได้ไหม", plan an authorized driving performance or compatible speech/lip-sync tool, and match shot A's duration. If silent, don't add mouth movement. Rain ambience and score should be coherent across the final assembled edit. Do not imply these example prompts created audio or video.

## 5. Troubleshooting loop
- **Wrong look/identity:** repair approved opening still first, ensure wardrobe, face and setting are correct. Avoid adding unnecessary style directives to animation.
- **Camera drift:** choose one primary move or explicit locked framing; specify camera path relative to scene and the subject's small independent movement.
- **Unintended cut or sped-up action:** simplify beats, increase supported duration if appropriate, or split shots at intended cut points.
- **Hand/object morphing:** plan physically visible contact and consistent object geometry; inspect the input and end-state, isolate an insert for a separate generation if needed.
- **Lip-sync/voice mismatch:** use an appropriate performance or audio workflow, don't claim an unsupported Gen-4.5 argument; inspect the produced result.
- **Revisions:** isolate the failed behavior and assess the result before changing several factors. Compare the actual footage rather than judging a prompt by length. Paid generation is not necessary for a prompt-only request.

## Sources
- [CometAPI — Runway text-to-video](https://apidoc.cometapi.com/api/video/runway/official-format/generate-a-video-from-text) and [useapi.net — Runway](https://useapi.net/docs/api-runwayml-v1/post-runwayml-videos-create) — third-party hosts, used for prompt length, seed and audio notes
- [Runway — Creating with Gen-4.5](https://help.runwayml.com/hc/en-us/articles/46974685288467-Creating-with-Gen-4-5/)
- [Runway — Text-to-Video Prompting Guide](https://help.runwayml.com/hc/en-us/articles/47313737321107-Text-to-Video-Prompting-Guide)
- [Runway — Image-to-Video Prompting Guide](https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide)
- [Runway — camera terms & examples](https://help.runwayml.com/hc/en-us/articles/46749315925395-Camera-Terms-Prompts-Examples)
- [Runway — Gen-4 legacy prompting](https://help.runwayml.com/hc/en-us/articles/39789879462419-Gen-4-Video-Prompting-Guide)
- [Runway — Gen-4 specs and legacy model notice](https://help.runwayml.com/hc/en-us/articles/37327109429011-Creating-with-Gen-4-Video)
- [Runway — Edit Studio / Aleph 2.0](https://help.runwayml.com/hc/en-us/articles/51683104370451-Creating-with-Edit-Studio)
- [Runway — Act-Two](https://help.runwayml.com/hc/en-us/articles/42311337895827-Performance-Capture-with-Act-Two)
- [Runway — Apps](https://help.runwayml.com/hc/en-us/articles/45570040112531-Creating-with-Apps)

## Quality gate

- แยก Gen-4.5, Gen-4 (legacy), Edit Studio/Aleph, Act-Two — ไม่ปน feature ข้าม model
- Duration/resolution ตรวจจาก model ที่ใช้จริง ไม่ default จาก model อื่น
- ไม่ claim unsupported argument (เช่น lip-sync ใน Gen-4.5) — ตรวจ docs
- Inspect actual footage ก่อน revise — ไม่แก้หลายตัวแปรพร้อมกัน
