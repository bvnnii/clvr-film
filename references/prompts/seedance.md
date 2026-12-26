# Seedance 2.x — โครง prompt มาตรฐานของ skill pack

**ทุก prompt วิดีโอเขียนด้วยโครงนี้ก่อน** ไม่ระบุโมเดลให้ใช้ Seedance 2.5 โมเดลอื่นใช้โครงเดียวกัน แล้วปรับตาม[ตารางแปลง](model-matrix.md#4-แปลงจากมาตรฐาน-seedance) (เจ้าของงานเลือกเป็นมาตรฐาน 2026-12-26)

## 0. โครงมาตรฐาน

```text
[N]-second [live-action / animated] [kind of film] sequence, [ratio], in [place] at [time]: [n] shots joined by hard cuts at exactly [t1] s, [t2] s and [t3] s.
Look: shot on [camera], [lens] lens, [filter] filter; [cues]. Grade: [coarse / fine] film grain, [desaturated / muted / rich] colour, [hue] shadows, [hue] from [real source] as the only bright accent, [hue] [source] bokeh, natural skin texture, not a polished render.

REFERENCES: [label] controls [one job only]; if it disagrees with [other label], follow [which]. [location label] controls the setting in every shot: [fixed things in it].
STATE LOCK: [what stays the same in every shot: hood, door, props, outfit, who may appear]. Hard cuts only.
LIGHT: [main source] is the main light on faces; [second source] is only [what it touches].
DIRECTION: [what each person is doing to the other, as behaviour the camera can see].

SHOT FLOW
0-[t1]s - SHOT A, [size]: First frame: [seat of the viewer, height, distance, mm], [bodies as one picture], [the accent colour where it falls]. Camera: [one move, where it stops]. [0-2s] [action and what it causes]. [2-4s] [reaction]. Ending state: [what the next shot must match, what is still moving].
[t1]-[t2]s - SHOT B, [size]: Hard cut. First frame: ...

SOUND: [sounds tied to what is seen]. [music / speech rule].
CONSTRAINTS: [only what really goes wrong: no text, one crown only, no extra people].
FINAL TONE: [the two colours and the feeling again, one line].
```

| ส่วน | ทำไมต้องมี | มาจาก |
|---|---|---|
| โทนอยู่บรรทัดแรก แล้วย้ำบรรทัดท้าย | คู่มือให้บอกสไตล์ตอนเปิดและย้ำในโน้ตท้าย | [คู่มือ 2.5](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md) |
| **หลายช็อตใน gen เดียว** | gen เดียวคิดโทนครั้งเดียว | prompt 15 วินาที 4 ช็อตของเจ้าของงาน ซึ่งเจ้าของบอกว่าโทนดีมาก (เรายังไม่ได้ดูคลิป) |
| สองสี สองหน้าที่: เงาสีหนึ่ง สว่างอีกสีเดียว | "warm" อย่างเดียวตีความได้กว้าง | prompt เดียวกัน |
| แสงมีตัวหลักตัวเดียว ตัวรองบอกว่าแตะตรงไหน | กันแสงแย่งกันบนหน้า | prompt เดียวกัน |
| `Ending state` | ช็อตถัดไปรับต่อได้ | prompt เดียวกัน |

- **ย้ำสีในช็อต** บอกว่าสีเด่นตกตรงไหน เช่น `emerald shadow on one side of her face, gold bokeh behind` ไม่ใช่แค่ `lit from one side`
- **ภาพสถานที่หนึ่งใบ** คุมฉากทุกช็อตใน gen และสีในภาพต้องตรงกับที่เขียน
- **แนบสตอรี่บอร์ดได้** ไม่เกิน 15 ช่อง เขียนว่า `Use it only as a guide for the order of the shots and the framing: panels 01-04 are shot A. The video never shows the sheet, its grid or its numbers.` ใช้แผ่นที่มีเฉพาะช็อตของ gen นั้น
- **`DIRECTION`** มาจาก `does` ใน[ใบออกแบบซีน](../directing/scene-design.md#ใบออกแบบซีน) เขียนเป็นพฤติกรรมที่เห็น อย่าสั่งให้จ้องกล้อง ค้างสายตา หรือไม่กะพริบตา
- อย่าเขียนอารมณ์เป็นเอฟเฟกต์ที่ตา คู่มือเตือนว่าอาจได้ตาเรืองแสง
- โครงนี้ยังไม่ได้ทดสอบเทียบทีละส่วน จึงยังไม่รู้ว่าส่วนไหนช่วยมากสุด

### รวมช็อตไว้ใน gen เดียว

ช็อตที่ต่อกันและอยู่สถานที่เดียวกัน **รวมเป็น gen เดียว** จนเต็มความยาวที่ใช้ได้ผล เริ่มที่ 15 วินาที ใส่ใน `max_seconds` ของ `project.json` ช็อตละ 1 เหตุการณ์หลัก

- การทดสอบ Muse Video 2.0 ของ [OpenArt](https://openart.ai/blog/muse-video-2-prompt-guide/): 3 ช่วงใน 20 วินาทีและ 5 ช่วงใน 30 วินาทีมาครบตามลำดับ แต่พอแยกคลิป เสื้อเปลี่ยนสีทั้งที่ข้อความเหมือนกัน
- แยก gen ได้เมื่อมีเหตุ เช่น บทพูดต้องลองหลาย take หรือท่ายากที่ทำคลิปทั้งก้อนเสีย เขียนเหตุใน `split_why`
- ช็อตหนึ่งเสีย ให้ตัดช็อตที่ดีไปใช้ แล้ว gen เฉพาะช่วงนั้นใหม่โดยใช้คลิปเดิมเป็นตัวตั้งสี

Research snapshot: 2026-12-22. The sections below are Seedance-specific facts. Read the [core templates](core.md) for other modes (stills, first/last frame, corrections). Distinguish direct ModelArk/Volcengine from a host such as Runway; their settings, accepted assets, modes, and token labels can differ. The examples below are original planning examples, not rendered results.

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
**Reference-to-video / multi-shot:** use the [standard format](#0-โครงมาตรฐาน).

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

## 5. Worked example in the standard format — café, 15 seconds

Hypothetical mapping, not rendered: @Image 1 Mali, @Image 2 Fah, @Image 3 the café. What they do: Mali stalls so Fah will stay; Fah hides that she has already decided.

```text
15-second live-action drama sequence, 16:9, in a narrow book café on a rainy evening: three shots joined by hard cuts at exactly 6 s and 10 s.
Look: shot on ARRI ALEXA 35, Cooke S4/i S35 lens; gentle highlight roll-off with readable tonal detail in the shadows; natural facial detail and gentle tonal transitions. Grade: fine film grain, muted colour, deep green shadows, amber from the one table lamp as the only bright accent, amber lamp bokeh, natural skin texture, not a polished render.

REFERENCES: @Image 1 controls Mali's face, hair and clothes only. @Image 2 controls Fah's face, hair and clothes only. @Image 3 controls the setting in every shot: walnut table, one brass lamp, tall window with rain, dark shelves.
STATE LOCK: Fah's coat stays on. The book stays open under Mali's hand until shot C. Only Mali and Fah appear. Hard cuts only.
LIGHT: the brass lamp is the main light on faces; the window is only a dim edge on hair and glass.
DIRECTION: Mali keeps finding reasons for the table to need two people; Fah answers with her body already turned to the door.

SHOT FLOW
0-6s - SHOT A, MEDIUM TWO-SHOT: First frame: from behind Fah's coat at seated height, two metres away, 50mm; Mali leans across the table into the lamplight while Fah sits sideways on her chair, one boot out in the aisle. Camera: locked. [0-3s] Mali slides the open book toward Fah and turns it to face her; the page corner catches on a cup and she frees it with her thumb. [3-6s] Fah's knee swings back under the table before she looks down, and her hand comes out of her coat pocket. Ending state: Fah half turned in, one hand on the table edge, coffee still rocking in the cup.
6-10s - SHOT B, INSERT: Hard cut. First frame: 85mm across the page at table height, amber on the paper, green dark behind. Camera: one short push along the page, stopping at the hands. [6-8s] Fah's finger follows a line of print, slows and leaves it. [8-10s] Mali's hand arrives at the same line a beat late and flattens the page instead of touching her. Ending state: two hands a finger's width apart, the page lifting at its corner.
10-15s - SHOT C, WIDE: Hard cut. First frame: 35mm from outside the wet window, both small behind running water, the lamp the one bright shape. Camera: locked. [10-12s] Fah stands, and Mali shuts the book on her own hand. [12-15s] Fah stops with her sleeve on the chair back, her weight still toward the door; Mali has not let go of the book. Ending state: one standing, one seated, rain crossing them, Fah's sleeve sliding slowly off the chair.

SOUND: rain on glass, the scrape of the cup, the thud of the cover, chair legs on boards. No music, no speech.
CONSTRAINTS: no on-screen text, no other customers.
FINAL TONE: green dark, one amber lamp, a goodbye that keeps finding something to do.
```
Inspect whether it keeps all three cuts, the hands stay separate in shot B, and the coat stays on.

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
