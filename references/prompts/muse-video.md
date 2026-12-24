# Muse Video 2.0 — model-specific prompting
Research snapshot: 2026-12-22. Meta's model-specific developer documentation and prompting guide are linked below. Use them with the Bible's physical staging, optics, coverage and continuity. Examples here are hypothetical prompt recipes, not rendered or benchmarked results.

## 1. Select task and check host

Meta Model API model: `muse-video-2.0`. Clips: 4–30 whole seconds (default 10), 720p, 24 fps, with an audio track. Ratios: 16:9, 9:16, 4:3, 3:4, 1:1, 21:9. Set via actual generation controls. Verify host/version rather than transplanting another engine's controls.

| Desired task | Meta API inputs |
|---|---|
| New scene | prompt alone |
| Character, look, props or setting | reference_images (up to 20) |
| Opening, closing or mid-shot composition | reference_images plus textual assignment to moments; not dedicated hard keyframe parameters |
| Transfer action, camera path, previs | reference_videos (up to 5), applicable image refs |
| Edit / restyle | reference_videos, describe edit, optional image/audio refs |
| Continue | previous_video, relevant reusable character/scene refs |
| Voice or music guidance | reference_audios (up to 5), label speaker or musical role |

Input clips must satisfy Meta's format constraints: MP4/MOV, exact supported output-ratio size, 24 fps, baked-in orientation, at least 4s each, total video input <=30s. Preserve aspect via fitting/padding or appropriate cropping rather than stretching. Documented reference-audio total 128 MiB. Check external host controls; do not invent a seed, audio disable switch, keyframe API field, or 4K support. On Mage, e.g., extension is an explicit UI toggle.

Prompt length: up to 10,000 characters on fal; another host lists 4,000. Check the host. See [length and density](length-and-density.md).

### Production controls (checked 2026-12-24), Meta API

- **People:** A-list celebrities, national politicians and iconic film characters are blocked, whether named or shown. So are sexual or humiliating content about real people and realistic deceptive endorsements.
- **Audio:** no off switch. Ask for the sounds you want, or remove the track in post.
- **Edit:** length and ratio come from your settings, not the source. Sound is regenerated unless you write `Keep @Video1's original audio unchanged.`
- **Dark scenes:** the model tends to add fill light. Make a keyframe with the darkness you want and open on it.
- **Words that backfire:** render, mannequin, placeholder and Blender make people look like mannequins. Naming an unwanted item can make it appear.
- **Not stated by Meta:** maximum prompt length, languages, negative prompt and seed. Test Thai speech before planning a scene around it.

## 2. Model-adapted core prompt

Use natural descriptions of visible actions and audible sounds. Identify inputs with case-sensitive labels @Image1, @Video1, @Audio1, numbered separately per attachment type, only when actually present on the selected host. API rejects unknown tags. Prefer named characters linked to tags at first mention; specify roles and what remains coherent. Keep editing instructions such as future trims or dubbing outside generation prompt. Dialogue is quoted exactly with speaker's name.

```text
[Single shot or sequential shot goal + setting, including cast positions, time, weather.]
[Actual reference mapping and visual anchors.]
[Camera position/framing and movement, focus, visible lighting and texture.]
[Chronological action, expression, physical interaction, ending state.]
[Named speaker + quoted verbatim line, specific ambience/music or silence.]
```

Choose a short clip for precise multi-beat or speaking performance; longer uncluttered takes may reduce seams. Meta's guide recommends roughly 10s for detailed prompt adherence. For longer scenes, planned timing/cuts are intent, not frame guarantees; review all beats, then repair only an unsuccessful portion. Do not add negative lists indiscriminately, but specify no unintended speech or music when required; native audio may still need post correction.

## 3. Mode-specific recipes (original)

- **Text-only:** include visible appearance, geography and action. Example: `A woman in an ivory shirt sits on the north bench of a wooden table by a west-facing café window. Eye-level medium profile from the south aisle. She places a cup on the table and listens to rain. Diffuse overcast window light, muted olive surroundings, natural skin. No speech or music.`
- **Image/character/location:** assign one purpose per image where feasible. Use internally consistent multi-view sheets and matched scene anchors. Repair conflicting frames/sheets before generating. Name small important accessories separately. Bind location as the environment of the relevant shots, not an object to display.
- **Image opening / endpoint / intermediate targets:** specify the uploaded picture as the opening, expected ending or target moment and state the feasible action between. Use wording like `Begin on @Image1. Keep the camera fixed while she slowly shuts the book, reaching the closed-book pose in @Image2 at the end.` The inputs are image references; do not advertise dedicated exact first/last slots. For storyboard sequences, assign actual panel images to shot starts; distinguish an illustrative panel from an approved composition to match. Resolve contradictory reference poses and light first.
- **Motion or 3D blockout:** identify what the source video supplies (camera path, timing, body pose, staging) and what character, place or look refs supply. For an abstract layout assign shapes to people/props rather than copying their texture into the scene. Provide a clear, matched blockout; use photorealistic keyframes to clarify identity and composition when needed. Do not overdescribe competing choreography. Inspect action, depth and contact; motion match can vary across takes.
- **Edit:** lead with requested edit, explicit source clip, and needed retention, rather than dozens of constraints. If asked to preserve duration/ratio, set both to match. Example: `Restyle @Video1 with restrained cool rainy cyan-green shadows and warm-neutral skin. Keep its camera movement and action; do not extend the clip.` If visual edit fails, use a checked representative still with the requested change, then animate/edit from that reference and inspect. Reuse original sound in post if necessary.
- **Continue:** supply actual approved clip through `previous_video`, not `reference_videos`, to follow its end. Refer to it as "the previous video", NOT @Video1. Reattach consistent identity/wardrobe references even for visible characters. For a continuous take use the previous footage rather than substituting only a frozen frame. Say whether the continuation is a seamless move or opens with a deliberately specified new angle/cut. Describe the next event only, not already completed action. Example: `Continue seamlessly from the previous video. Mali keeps her left hand on the book while Fah's hand settles beside it. Mali lifts her eyes; her thumb moves once along the page edge. Same window light and seating. Keep the rain audible; no music.` New response contains only the new footage; join separately. Color can still drift: compare each clip with the first approved clip, not only with the one before it ([color lock](../color/color-lock.md)).

## 4. Dialogue and audio

- Associate each exact line with its speaker; use original language and avoid two people speaking at once unless requested. Example: `Mali from @Image1 says in Thai, "อยู่ต่ออีกหน่อยได้ไหม" while Fah listens quietly.` Do not guarantee Thai accent, pronunciation, lip timing or identity.
- Authorized voice refs can guide a person's voice. Bind the person, specific audio label and line; use the reference for vocal qualities rather than contradictory adjectives. Similar voices can blend; consider separate speaker shots or a clean edited voice track, preserving shot-state continuity. If no speech expected, request it; ambient sound is different from full silence.
- Use actual source labels for audio. Distinguish using a voice for a new line, generating ambient sounds, and preserving an existing track. For a new clip or edit, Meta documents an exact-audio-copy instruction: `Copy the audio from @Audio1 as is.` Use only when a matching authorized attachment is present. **Audio-copy instructions must not be used with previous_video**; the API rejects that combination. Continue ambient/voice guidance instead and assemble the intended soundtrack after generation. For highest exact audio fidelity, use the approved original track in post.
- If source audio leaks the wrong speaker into a continuation, consider a silent copy of the source clip for that request, then edit the desired audio separately. Plan background music centrally; repeated generations may drift in tone, voices, music or color.

## 5. Worked example — MAYBEE café, two 8s clips (16s total)

Hypothetical mapping; do not fabricate uploads: @Image1 Mali identity, @Image2 Fah identity, @Image3 café layout. Assume north/south seating, west window, east aisle, book on table; replace these with supplied canon. Same 16:9 ratio and 8s duration control per clip. Use refs on both.

**A: new clip using Reference Images**
```text
Quiet Bangkok romance in the rainy book café from @Image3. Mali from @Image1 sits on the north side of the table facing Fah from @Image2 on the south side. Their hands rest apart beside Mali's open book. Soft west-window daylight, muted cyan-green background, warm-neutral skin, natural fabric texture.
Eye-level medium shot of Mali from the southeast aisle, camera fixed. She looks at Fah, pauses and asks in Thai, "อยู่ต่ออีกหน่อยได้ไหม". Fah listens in silence. Mali waits, blinks once and draws a small breath; both hands stay separate. Light rain and room tone, no music.
```
Review ending, character, gaze, dialogue and hand state before continuing. If the generated state differs materially, correct or revise it; do not assume the requested last pose occurred.

**B: continue from accepted A using previous_video plus same image refs**
```text
Hard cut from the previous video to a medium-wide reaction shot of Fah from @Image2 at the south end of the same table in @Image3, camera northeast of Fah, east of their conversation axis. Mali from @Image1 remains on the north seat. Both are still seated and their hands are separate at the start. Soft west-window daylight stays in the same world position, with muted cyan-green surroundings and natural skin.
Fah looks toward Mali, then gently reaches her right hand across the tabletop to rest on Mali's left; include both hands in the lower portion of the frame. Let the fingers settle naturally. She gives a small smile without speaking. Keep that contact in the closing moment. Rain and room tone, no music.
```
Exit: first dialogue spoken once, Fah silent, contact changes once in B. The new camera is a deliberate cut; camera-continuity state is not forced to match A's ending viewpoint. The two clips need actual inspection and editing; these prompts alone do not establish consistent identity or perfect continuity.

## 6. Output review & planning

Plan recurring actors and future prop states before generating an opening. Evaluate accepted output frames rather than assuming the plan was followed; reconcile source colors before assembly rather than merely relabeling metadata. Review speech, hands, eye-lines, lighting, small text and details, shot order and seams. Quote exact in-scene text and name its surface when required. If the end of a long clip fails, retain the usable opening, choose a cut at a natural visual/audio pause, then extend with remaining action; compare against full original before replacing. Consider latency and paid repeat generation; do not initiate rendering or retries solely because a request asked for prompts.

Sources (verify current interfaces):
- [Meta Model API – Muse Video 2](https://dev.meta.ai/docs/muse-video.md): modes, IDs, inputs, video constraints, continuation and audio-copy restriction.
- [Meta model team's guide](https://dev.meta.ai/docs/skills/muse-video-2-guide.md): practical prompt patterns, keyframe guidance, performance, edit, blockout, voice and long sequence workflow.
- [Meta launch and recipes](https://dev.meta.ai/resources/blog/build-with-muse-image-2-and-muse-video-2): official examples and supporting workflows.
- [Mage hosted prompt guide](https://www.mage.space/models/muse-video-2-0/prompting-guide): host-specific UI and generation examples.

## Quality gate

- แยก edit mode จาก continuation mode — ไม่ปน workflow
- ตรวจ speaker/audio rules ก่อน generate — Muse Video มี audio-copy restriction
- Inspect actual output: identity, hand contact, eye-line, lighting, speech, cut seam
- ไม่ initiate rendering เพียงเพราะ request ขอแค่ prompts — plan ≠ generate
