# Prompt Templates & Preflight — ใช้ความรู้ทั้ง Bible

**Video prompts start from the [Seedance standard format](seedance.md#0-โครงมาตรฐาน), whatever the model.** This file covers what it does not: stills, first/last frame, corrections and shot clauses.

Use for shot prompts, still frames, storyboard panels, text/image/reference-to-video, first/last frame transitions, scene coverage, and targeted corrections. These templates are working structures, not universal special syntax, and are not mandatory word-for-word. Write **detailed prompts by default**; use compact ones only on request or when the model's text cap requires it. Detail describes what is in the shot, not extra events: follow [length and density](length-and-density.md) for the action budget, model caps and cut order. Never fill missing facts just to satisfy a field.

## Contents
1. Workflow and selective reference loading
2. Scene lock and shot card
3. Base template by generation mode
4. Shot-type templates
5. Sequence / panel / continuity
6. Tool adapters and dialogue
7. Worked scene example
8. Preflight and output review
9. Sources

## 1. Workflow

1. Establish deliverable: still image, storyboard grid, single video, separate clips for edit, model-supported multi-shot, correction, or reusable look bible; decide duration, shot count, aspect ratio, actual attached references and desired language. Keep dialogue unchanged. If missing, assume only what can safely be proposed and label it, otherwise ask concise question when needed. Do not invent attachment references or previous output.
2. Identify each story beat and what the audience needs to see or understand. Pick useful shot size, angle, reachable camera position, focus and movement. Do not equate a list of beautiful shots with a sequence that tells a story.
3. Lock scene/world anchors before drafting independent prompts; preserve approved source images. When images conflict, prefer explicit role/time and user-approved frame; if conflict materially prevents exact matching, surface it and resolve rather than averaging identities or mirroring set.
4. Open only needed knowledge: camera/lens/focal guides for perspective or gear; film profiles/simulation for a named film or look; lighting and palette for source direction and grade; optical imperfections for subtle physically motivated texture; camera movement and coverage for path/angles/continuity. Do not paste the library into every prompt or select named gear/film simply because it exists.
5. Build entry/exit state and cut plan; use one main action and one primary camera decision for a short clip, with a meaningful reaction/hold as appropriate. Give sufficient time for action and speech. Confirm model duration and input features if named. Choose one of the modes below and a shot template; instantiate concrete supported values and remove unused tokens. Use natural, visible descriptions and avoid contradictions.
6. Check [length and density](length-and-density.md): enough visible detail, actions that fit the seconds, and total length under the host's cap. Run preflight before delivery; for complex video sequences optionally use the structured checker described below. If output exists, review actual frames/clips after generation and use only necessary changes. Passing a plan check does not prove generated footage continuity.

## 2. Scene lock and shot card

Use only relevant fields, distinguish confirmed/proposed/unknown. For one-shot prompt-only requests keep records internally or compact. For a sequence, provide shared lock outside prompt blocks plus all visible anchors repeated in each independent clip.

```yaml
scene_id: user_scene_id
beat: what changes emotionally or narratively
reference_bindings: actual IDs/attachments and exclusive role (identity / wardrobe / set / prop / look / blocking / motion / first frame / last frame)
confirmed_scene:
  set: fixed landmark names, layout, accessible camera areas
  cast: identity, wardrobe, body scale, position, facing, eyeline, contact
  props: exact owner, location, orientation and states
  world: time/weather, light sources relative to set, background extras
  look: contrast, skin rendering, palette roles, texture exceptions
assumptions: only consequential proposed choices, no false claims
shot_id: stable ID
shot_purpose: visible new information
camera_entry: viewpoint relative to landmarks, height, angle/size, focus and framing
camera_motion: locked or named path, direction, pace, stop, focal/focus change only if motivated
action_entry: prior approved pose / gaze / hand contacts / prop / movement phase
action_beats: ordered events within duration
action_exit: precise last state for matching cut or continuation
audio: exact speaker lines if provided; diegetic ambiance/music only if requested/supported
cut: next entry cue, new angle vs time progression vs continuation
```

Camera placement and projection must serve the composition, not the other way round. State in world coordinates first; derive screen-left/right separately for each view. Protect offscreen residents and props too. Don't imply every scene detail belongs in every crop; e.g. don't describe face in an insert if it would pull frame away from hand.

## 3. Base templates by generation mode

Fields in square brackets below are authoring placeholders, not literal generator syntax. Replace all required fields; omit unneeded optional clauses. Do not insert fictional timestamps, physical measurements, tool tokens or exact controls.

### A — Text-to-image / independent still
```text
[Shot size and reachable camera viewpoint], [subject identity/wardrobe as relevant] at [fixed set landmark], [single exact frozen pose, contact, gaze and prop state]. [Visible foreground, subject and background layers relative to this view]. [Focus subject and depth rendering], [motivated light direction/quality], [specific color/contrast and texture cues]. [Composition/aspect ratio if relevant].
```
No temporal sequencing (“then walks…”) in a single still. A moment of ongoing motion may show pose/appropriate directional blur, not multiple states. Preserve character and set reference roles; if exact composition of a first frame is locked, don't describe conflicting framing.

### B — Text-to-video, one continuous shot
```text
[One continuous shot, duration if relevant]. Begin with [camera framing/viewpoint and subject's entry state at named landmark]. [Visible environment, light, look and focus]. [Primary camera path or locked-off decision, pace and framing endpoint]. [Subject action in chronological order, visible contact and reaction]. As it finishes, [exact exit state, and what is still moving at the cut]. [Spoken line or sound only if specified and supported].
```
Order can change to suit target model. Choose actions readable in duration; don't force full movement and complicated spoken paragraph inside a few seconds. Repeat subject/scene/look anchors when generated independently.

### C — Image-to-video (first frame)
```text
[Primary camera move or stationary view]. [Identify existing subject by position/actual reference name], [one visible action and physical contact]. [Optional environmental motion, focus pull or sound]. [End pose/hold]. [Only essential stable anchors or modifications not obvious from the image].
```
Do not redescribe every pixel or recast wardrobe/environment. Source image defines initial composition and look. Some tools focus on positive motion descriptions; use positive constraints and avoid redundant negative-keyword stacks. If asked to change view substantially, prepare a view-specific frame or describe camera path consistent with geometry; never call a mirrored crop an opposite angle.

### D — First + last frame / keyframes
```text
Starting at the supplied first frame, [single coherent camera/subject transition]. [Sequence of physical changes that explains the final frame]. Finish at the supplied last-frame pose and composition with [matching contact / prop placement / eye direction / settled motion]. [Preserved lighting, set or character anchors when needed].
```
Review both frames for identity, wardrobe, geography, object contact, time, viewpoint, lighting, aspect ratio and action feasibility before writing. If impossible (e.g. fixed camera but opposite view, cup teleports hands, unexplained seating change), propose a corrected compatible frame, a cut between clips, or an explicitly stylized transition if user wants it. Never promise frame-exact model adherence; tool support and source quality matter.

### E — Reference-to-video / ingredients
```text
[Actual supported reference bindings if available: one role per asset, e.g. subject identity and wardrobe; other reference defines location; another defines pose only; another defines look only; video defines motion/path/timing only]. [New shot framing and world placement]. [Ordered action, camera motion, end state, light and visible style consistent with roles].
```
If binding uses @ names, use only token format and actual asset names chosen by user/tool. Otherwise put the mapping outside copy block with descriptive labels. Explicitly exclude unwanted role transfer (identity reference background; camera-blockout grey geometry; motion-reference clothes/people) with concise positive target or necessary restriction. Never pretend to have an attachment or feed a visual reference to a text-only tool.

### F — Multi-shot generation / storyboard video
Use only if the selected tool really supports the mode; otherwise give separate shot prompts and edit order. Specify planned timestamps using contiguous intervals, not unsupported command syntax. Each shot gets distinct camera angle/size, subject action, artifact continuity and cut type. Do not insert implicit edits in a requested one-take.
Write it in the [Seedance standard format](seedance.md#0-โครงมาตรฐาน), then apply the target model's [conversion](model-matrix.md#4-แปลงจากมาตรฐาน-seedance).

If source storyboard grid attached as one reference, distinguish layout/panel order from actual single clip first frame. Don't animate all panels on a sheet simultaneously unless explicitly requested; extract/supply individual frames when needed.

### G — Correction / targeted edit
```text
[Keep the approved shot, exact identity, set/pose/contact/light/look that must remain]. Correct only [concrete visible issue] by [desired physically plausible change]. [Restate affected camera/prop/face state and final pose, if necessary].
```
Diagnose before rewriting. If output is visible, cite shot/timestamp and actual mismatch; otherwise state a prompt-level risk. Change minimum variables (one issue or coherent set of dependent changes), never rework approved material by default. If image tool accepts targeted region edit, use actual selection/reference only. No claims of an applied edit without result.

## 4. Shot-type template library

Pair these visual clauses with mode A–G as appropriate. Examples use English skeletons with descriptive anatomy/geometry rather than lens-name stacks. Choose actual story action; use distance/format/focal length as proposed when relevant and supported. If no context, use relative viewpoint plus intended framing. Avoid inventing exact equipment settings.

| Shot type | Specific template clause / purpose | Preflight |
|---|---|---|
| Establishing / extreme wide (EWS) | “Wide establishing view from [reachable landmark], [character small or absent], [entrance/window/table geography clearly readable], [light/time].” | Establish actual geography; don't invent unseen areas or extra people |
| Wide / full (WS/FS) | “Full body shot, [camera position], [feet on floor and distance to furniture], [visible context].” | Preserve human scale/floor contact; clear action/sightline |
| Master / two-shot | “Eye-level medium-wide two-shot from [side of axis], [both occupants and named seats], [relationship/eyelines/table contacts].” | Lock positions and source light before reverse shots; not always required in every sequence |
| Medium (MS) | “Waist-up [subject] from [viewpoint], [hands/torso action], [recognizable background].” | Hand action and supporting props within crop |
| Medium close (MCU) | “Chest-up [subject], [gaze/expression and any visible touch], [subtle depth falloff].” | If hand or object action matters, choose wider crop or additional insert rather than promise invisible detail |
| Close-up (CU) | “Tight face framing from [angle], focus on [eye], [specific micro-expression], [directional key and skin texture].” | Maintain head orientation/eyeline; no universal exaggerated pore/beauty smoothing |
| Extreme close-up (ECU) | “Extreme close-up of [eye/finger/object detail], [exact focus and texture], [minimal supporting context].” | If showing contact, preserve anatomy and scale; not substitute for unrelated face |
| Over-the-shoulder (OTS) | “Over [foreground person's named shoulder], angled toward [other person's face], matching their established eyeline, [near shoulder soft if appropriate].” | Choose correct foreground shoulder and visible side before prompt; opposite camera positions on same side of axis for standard coverage |
| Shot/reverse shot | “Single on [speaker/listener] from [known point on same side of conversation axis], looking toward [partner] off camera.” | Opposite matched eyelines, projected left/right and light direction, no scene mirror |
| Profile / 3/4 profile | “Camera from [subject-side relative to set], [visible profile or three-quarter face], gaze toward [landmark].” | Subject-facing direction fixed unless action says turn; camera position changes, not subject by accident |
| POV | “View from [character eye position and direction], seeing [actual object or person], [occluding foreground if real].” | View must match preceding gaze; hands shown only if physically visible from POV |
| Insert | “Tight insert of [specific prop/contact], [left/right hand by subject], [surface and relation to relevant landmark].” | Focus object and hand state; no full-face or location expansion |
| Cutaway | “Brief [view] of [environment or secondary action], [time/weather/state], [intended story link].” | Cuts away without losing state of main action; return at correct phase |
| Reaction | “Close/medium view on [listener], [specific visible reaction to preceding beat], [gaze toward off-screen speaker].” | Listener reaction not wrong speaker/lip-sync; avoid forced facial change beyond story |
| Low / high / overhead | “Camera [relative position/height], looks [up/down], [visible relation to floor/ceiling/landmarks].” | Distinguish tilt from change of height; check occlusions and safe physical viewpoint |
| Silhouette / backlit | “[Subject outline] against [motivated brighter background], [restrained front fill or deliberate silhouette].” | Don't simultaneously demand full face detail from pure silhouette |
| Moving reveal | “Begin partially occluded by [real nearby object], [one slide/arc/pan appropriate to desired geometry], reveal [actual target], settle.” | Preserve near object; translation parallax not prop morph; reachable path |
| Walk / follow / lead | “[Appropriate position] moves at the subject's pace along [clear route], [distance, direction and final stop].” | Keep gait, screen direction and contact; no foot sliding or passing through furniture |
| Rack focus | “Camera holds view; shift focus from [near subject/prop] to [far subject], then hold.” | Both subjects remain in frame, distinct depths; no invented zoom |
| Atmospheric hold | “Static view of [story-relevant environment], only [rain/curtain/light/action] moves naturally.” | Motion motivated, time and weather match; no decorative unnecessary shake |

Use lens/film/lighting/texture clauses only where they help describe visible output. For the user's favored rainy ETERNA-inspired look, typical cues are subtle cool teal-gray environment, natural warm-neutral skin, readable shadows and diffused window light; not mandatory default for all work. If user requests physical exposure cues, choose compatible format/lens/focus/shutter and label artistic equivalent unless actual model controls exist.

## 5. Sequence and storyboard

- **Storyboard sheet:** validate rows/columns, panel count/ordering, aspect ratios per panel vs whole sheet, clean gutters/labels per user, one still state per panel. Each panel has distinct view or narrative change; preserve fixed references. Don't add decorative text if not requested. For video generation use single panel as a starting frame if tool expects one; a storyboard sheet is not automatically a reference-to-video timeline. If text labels are needed, use exact requested language and content; when possible add labels separately to retain legibility.
- **Independent clip pack:** plan exact shot count and sum of durations; name each shot, purpose, camera, clip duration, entry/exit state, copy-ready prompt, and cut cue. Keep actual dialogue order. Provide one block per clip, not a paragraph containing mutually incompatible alternatives. If asked prompts only, do these checks silently and deliver blocks.
- **Same instant, multiple view reference:** freeze all positions and actions, update only camera projection; no new actions, new objects or relight not justified. These are alternative views, not a video sequence advancing time. Mark unseen architecture inferred. Do not automatically use an old frame as the first frame of a reverse shot; use a confirmed new view if exactness required.
- **Match on action / direct continuation:** start from actual approved exit frame (if supplied), preserve objects, grips, positions, gaze, focus and motion velocity/phase. New camera angle may be cut; don't force camera teleport inside single shot. If actual exit differs from plan, correct prior take or explicitly update plan; don't invent successful output.
- **Deliberate time jump / montage:** state what changed in elapsed time and why. Preserve the rest; avoid unintended continuity changes. Cut pattern (progressive in/out, loop, intercut, equal scale, size jump) selected by story. Refer to coverage and movement libraries.
- **Handoff:** return a compact last state + unresolved assumptions when future prompts depend on them. A new tool/session has no guaranteed memory; attach references as permitted and repeat the specific anchors, not “same as previous shot.”

## 6. Target tool adapters and dialogue

- **Google Flow / Veo:** read [Google Veo / Flow guide](veo.md).
- **Runway:** read [Runway native model guide](runway.md).
- **Seedance through Runway/other hosts:** read [Seedance model guide](seedance.md).
- **HappyWan:** see [HappyWan model guide](happywan.md) for explicit reference bindings, timed multi-shot prompts, audio, mutually exclusive frame/reference modes, edits and extension; check host limits.
- **Muse Video 2.0:** see [Muse Video 2.0 model guide](muse-video.md) for reference role tags, visual targets, voice and previous-video continuation. Use quoted exact dialogue; distinguish edit sources from continuation and check host controls.
- **Kling 4.0 / 3.0:** read [Kling guide](kling.md).
- **Gemini Omni Flash:** read [Gemini Omni guide](gemini-omni.md); do not apply Veo rules.
- **MiniMax H3:** read [MiniMax H3 guide](minimax-h3.md).
- **Grok Imagine Video:** read [Grok Imagine guide](grok-imagine.md).
- **FLUX 3 / 3.1 Video:** read [FLUX Video guide](flux-video.md).
- **LTX-2.5:** read [LTX guide](ltx.md).
- **Choosing or comparing models:** see the [model matrix](model-matrix.md).
- **Unknown model:** deliver plain English (or requested language) rather than imaginary controls, no special syntax. Check current official docs for named model and version when needed. Never silently exceed supported duration; if exact run length cannot be selected, state and propose generating supported clips and trimming/editing with user's desired time.
- **Dialogue/audio:** record speaker and exact utterance, ordered turn, delivery/emotion/silence, timing and visible mouth only when appropriate. Leave reaction shot listener without speaking unless script says otherwise. Specify diegetic ambiance, music or silence only if desired; don't fabricate dialogue, overdub, subtitles, voice reference, matching lip sync, or audio controls. If spoken line won't fit estimated duration, suggest cut split/longer clip instead of rewriting words; don't claim timing measured if not timed. Apply model-supported audio syntax; otherwise offer separate dialogue track instructions. Thai notes, English prompts by default unless user requests Thai or another format.

## 7. Worked example (hypothetical staging, not project canon)

Goal: 3 x 5 s independent clips, quiet rainy book café conversation; no new dialogue. Assume a west window, aisle east, Mali seated north facing south and Fah seated south facing north; both remain seated. Book open on table before Mali, hands resting beside it. Fah right hand rests on own side of table, then reaches across in shot B. Use same identity/wardrobe/location references only if provided. If a supplied scene differs, replace assumptions. Window-fill direction stays world west, colours based on proposed ETERNA-inspired rainy teal look.

**A — Establish relationship (5s)**
```text
5-second locked-off eye-level medium-wide two-shot from the east aisle. Mali sits at the north end of the wooden table facing Fah on the south end; an open book lies in front of Mali, her left hand resting beside it, Fah's right hand resting on her own side of the table. Mali lifts her gaze from the book toward Fah; her fingertips slide off the page edge as she breathes in. Steady overcast daylight from the fixed west window, restrained room-side fill, muted cyan-green surroundings, natural warm-neutral individual skin tones, readable shadows, soft highlight transition. Both remain seated, the book and hands stay in their original positions.
```
Exit: Mali looking at Fah; hands/book unchanged.

**B — Insert contact (5s)**
```text
5-second locked-off angled tabletop insert from the east aisle, showing the open book in front of the north-seated woman and her left hand resting beside it. The south-seated woman's right hand moves gently across the table from her own side and comes to rest over the north-seated woman's left hand. Fingers make natural contact and settle. Same soft daylight from the west window, muted cool surroundings, natural skin texture, focus on their joined hands with the book still open and unmoved.
```
Exit: Fah right hand resting over Mali left; both seated, book stays open.

**C — Reaction (5s)**
```text
5-second eye-level close-up of Mali from the southeast aisle, looking toward Fah off camera while remaining seated north of the table. Her left hand stays held by Fah below the crop, neither woman moves seats. She breathes softly, a small restrained smile develops, then holds. Diffuse daylight from the fixed west window lights the window-facing cheek, with restrained room-side fill; natural skin texture, cool muted background, gentle contrast and shallow focus on her nearer eye. Locked camera.
```
The camera changes only at edits; small visible motion is within each clip. Exit hand state retained even though offscreen. No claim of exact faces/locations without sources. Prompt-level check: duration 15 s, same seating/axis/window/book, hand state changes once in B and carries into C.

## 8. Preflight and actual-output review

When real footage is available, score it with [output review](../continuity/output-review.md): 0–2 per dimension, a timestamp for each failure, one bounded fix at a time.

Mandatory semantic checklist (perform silently if prompt-only requested):
- **Length and density:** detailed unless compact was requested or the cap forces it; main actions playable in the duration; characters counted against the host's cap; no filler adjectives.
- **Deliverable:** exact requested shot/panel count, clip lengths/timeline, input mode, ratio, language and dialogue. No placeholder, unsupported model control, invented token, conflicting action or accidental multiple cuts in one-take.
- **Identity and world:** approved role mapping, wardrobe/object and space scale, scene fixed landmarks, seats/axis/contact, extras, weather/time and lighting world direction. Do not infer unseen settings as fact.
- **Story & staging:** each shot does a specific job; shot size + perspective + visible hands/gaze/props fit story. Camera path does not pass through physical furniture/people; moving subject and camera stay physically consistent. Reproject reverse light/screen direction, preserve depth/occlusion.
- **Optics and look:** focal length paired with intended field of view assuming known format or labeled suggested cue. Distinguish camera/lens/film/grade stages; choose only justified visual imperfections. Skin tone/texture and costume/prop color preserve identity; no blanket grade or artifact stack. Match relative look not impossible exact RGB ratios.
- **Temporal continuity:** all entry and exit states checked, action/props/contact carried across adjacent clips. No repeating completed action, jump in pose, overlapping/missing time, contradictory lock vs movement. Check offscreen facts even if not visible. Deliberate jump or axis crossing explicit; every changed lock requires new scene/explicit revision. Check duration dialogue feasibility, not numeric timing claim without actual speech.
- **Evidence and honesty:** prompt validated ≠ video generated. If user requested impossible combination, point out minimal conflict, offer feasible interpretation or clarify material missing choice; don't agree to contradictory real-world claims. Stylization allowed when explicitly intentional. Distinguish measured, observed, inferred and proposed.

Optional deterministic checker for complex edited video sequences (not alternate still views). Use [shot plan validation](../continuity/shot-plan-validation.md) and `scripts/validate_shot_plan.py` if structured bookkeeping is useful. Only checks declared state equality, sequence timing, lock snapshots, dialogue and camera-mode fields; still inspect geometry, action feasibility, visual references and actual output manually. Never fabricate manifest evidence or force it on a single-shot request.

## 9. Evidence and examples

- ASC, [Where Do You Put the Camera?](https://theasc.com/article/shot-craft-where-do-you-put-the-camera/) and [Analyzing a Script](https://theasc.com/article/shot-craft-analyzing-a-script/) — select cinematic choices to communicate story and character.
- Columbia, [Editing](https://filmglossary.ccnmtl.columbia.edu/term/editing/) and [Eye-Line Match](https://filmglossary.ccnmtl.columbia.edu/term/eye-line-match/) — editorial continuity and eyeline.
