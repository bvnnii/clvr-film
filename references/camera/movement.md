# Camera Movement Library — ภาษาการเคลื่อนกล้อง

เลือกจากเรื่องที่ต้องการให้คนดูเห็นและเข้าใจในแต่ละช็อต แล้วออกแบบเส้นทางที่สอดคล้องกับพื้นที่และการกระทำจริง. Movement names เป็นคำอธิบายภาพ ไม่ใช่คำสั่งที่รับประกันว่า AI ทุกโมเดลทำตาม. ศัพท์บางคำต่างกันระหว่างวงการ/เครื่องมือ ให้ระบุการเปลี่ยนจริงเสมอ.

## Contents

1. Coordinate system and motion categories
2. Camera movement dictionary
3. Rig and motion signature
4. Perspective, speed and timing
5. Narrative decision library
6. Motion plan and prompt structure
7. Worked examples
8. Camera movement vs edit patterns
9. Quality gate and sources

## 1. Coordinate system and categories

- **Position** (translation): กล้องเคลื่อนผ่านพื้นที่จริง — เข้า/ออก, ด้านข้าง, สูง/ต่ำ. การเปลี่ยนตำแหน่ง (baseline) ของจุดมองทำให้ foreground/background เหลื่อมกัน (motion parallax), occlusion และ perspective เปลี่ยน. ไม่ใช่การย้ายฉากหลังหรือตัวละคร.
- **Orientation** (rotation): pan/yaw ซ้ายขวา, tilt/pitch ขึ้นลง, roll แนวเอียงรอบแกนออปติก. กล้องหมุนที่จุดเดิมโดยประมาณ; หากอุดมคติหมุนรอบ projection center จะไม่มี translation parallax (rig จริงอาจขยับเล็กน้อย). FOV ไม่เปลี่ยนถ้าระยะเลนส์คงที่.
- **Optical framing**: optical zoom เปลี่ยน focal length, digital crop/stretch เปลี่ยนบริเวณ/สเกลภาพ; จุดมองเดิมโดยประมาณ ไม่มีการเปิดด้านข้างของวัตถุจากตำแหน่งใหม่. ถ้าเป็น prime lens ไม่เรียก optical zoom เว้นแต่เปลี่ยนเลนส์/ระบบรองรับ.
- **Focus**: rack focus / pull focus เปลี่ยนระนาบที่ชัด ไม่ใช่การเข้าใกล้หรือ zoom. Focus breathing อาจเปลี่ยน framing เล็กน้อยในเลนส์บางรุ่น แต่ไม่ใช่ dolly.
- **Subject/environment motion**: ตัวละครเดิน หายใจ หยดน้ำ หรือประตูเคลื่อนในกรอบภาพ; กล้องอาจนิ่ง. **Edit**: cut, dissolve, speed ramp, digital reframing หรือ transition ไม่ใช่การเคลื่อนกล้องจริง; ระบุแยกกัน. Tracking/follow เป็นความสัมพันธ์กับตัวละคร, rig เป็นวิธีสร้าง motion signature, shot size/angle เป็นผลการจัดเฟรม. ห้ามใช้แทนกันทั้งหมด.
- ระบุ world-space landmark, camera-relative direction, screen direction และ subject-relative direction ต่างหาก. เช่น “กล้องไถลไปตามชั้นหนังสือด้านตะวันออก จากช่อง A ไป B” ไม่คลุมเครือเท่า “ไปขวา”. ถ้ารู้เพียง screen direction ให้บอก assumptions ไม่แต่งผังห้อง.

## 2. Camera movement dictionary

| Move | Geometry / visible change | Narrative uses (not fixed emotion) and prompt cue |
|---|---|---|
| Locked-off / static | position, orientation, framing คงที่; movement อยู่ในเฟรมเท่านั้น | observe quiet life, tension, stillness or performance; “locked-off medium shot, only her fingers turn the page.” ถ้าต้องการ tripod-stable อย่าใส่ handheld drift หรือ push-in พร้อมกัน |
| Pan left/right | กล้องหมุน yaw ณ จุดตั้งเดิม; มุมมองกวาดผ่านพื้นที่ | follow gaze/action, reveal person/landmark; “fixed-position slow pan left to right from the empty chair to Mali, settle on her face.” ไม่สร้าง side translation |
| Tilt up/down | กล้องหมุน pitch; ตำแหน่งสูงจริงเดิม | reveal height, action from hands to face; “fixed-height tilt up from the open book to her eyes.” ไม่กล่าวว่า camera rises ถ้าเป็น tilt ล้วน |
| Roll | หมุนรอบแกนออปติก; horizon เอียงอย่างต่อเนื่อง | imbalance, stylized transition; “a controlled clockwise roll while the center framing stays on the subject.” ต่างจาก Dutch angle ที่เป็นมุมเอียงคงที่ |
| Whip / swish pan | pan เร็ว ภาพเคลื่อนตามทิศ, มักเกิด directional motion blur | rapid attention shift/transition; “quick pan from Mali to Fah, ease to a stop on Fah.” Blur ขึ้นกับ exposure/speed; ไม่ teleport ตัวละคร หรือหมุนทั้งฉาก |
| Dolly in / push-in | กล้อง translate เข้าใกล้ตัวแบบ, focal length คงที่เมื่อเป็น pure dolly; near/far scale relationship เปลี่ยน | attention, recognition, tension/intimacy เมื่อเหมาะกับ beat; “slow physical push-in from medium to medium close-up, same lens, subtle parallax.” |
| Dolly out / pull-back | translate ออกจากตัวแบบ; เผยพื้นที่/foreground มากขึ้นถ้า framing รองรับ | reveal context, release, distance; “pull back along the aisle to reveal the empty chair beside her.” ไม่ให้ prop โผล่เอง |
| Truck / track sideways / crab | translation ซ้าย/ขวา; orientation อาจคงที่หรือ counter-pan ตามแผน; depth planes shift differently | measure space, reveal behind foreground, follow parallel walk; “short lateral slide along the shelf, foreground spines pass faster than the far wall.” |
| Slider move | translation ระยะสั้นจาก slider เป็น rig-specific description; ระบุทิศ, path และ stop | deliberate restrained movement/reveal; “a short, steady lateral move past the near table edge.” อย่าเรียก slider แล้วสมมติเป็น pan |
| Pedestal / lift / drop | translation แนวดิ่งค่อนข้างตรง; head orientation อาจคงที่หรือปรับตาม target | reveal above/below occluder; “camera rises vertically from tabletop height to eye level, with a gentle tilt to keep her in frame.” แยก tilt ที่ใช้ชดเชยจาก rise จริง |
| Crane / jib / boom | หัวกล้องยก/ลด/กวาดผ่านเส้นทางที่อาจเป็น arc; จุดมองเปลี่ยน | scale, spatial transition, reveal from close to environment; “jib up and gently tilt down to reveal the courtyard.” ระบุพื้นที่/เพดาน/สิ่งกีดขวาง; ไม่บังคับเส้นทางแนวดิ่งอย่างเดียว |
| Arc / partial orbit | translate โค้งรอบ subject, มัก counter-pan toward target, กำหนดทิศ/มุม/รัศมีโดยประมาณ | change relationship between figures/background or reveal a face; “a gentle 30-degree arc around her accessible front side, keeping her seated position fixed.” ไม่มีการหมุนตัวละครแทนกล้อง |
| Full orbit / 360° | ครบรอบหรือโค้งมากตามที่ระบุ; ต้องรู้พื้นที่รอบ subject และการ crossing axis | stylized MV/ spatial reveal; ระบุ path, height, anchor, completion, background views. ไม่สั่ง 360° ด้วยภาพเดียวแล้วอ้าง continuity แน่นอน; เสนอ partial arc หรือขอ view เพิ่มเมื่อความถูกต้องสำคัญ |
| Follow from behind | translate ตามหลัง subject, speed/spacingสัมพันธ์กับก้าว | discovery, accompany, mystery; “steady following shot behind her as she walks to shelf B, maintaining a consistent gap.” |
| Lead / backward tracking | กล้องอยู่ข้างหน้าเคลื่อนถอยตามตัวแบบที่เดินเข้าหา; มองย้อน subject ถ้าเป็น head-on | capture face while moving; “camera recedes along the aisle, matching Mali’s slow walking pace, keeping her medium-framed.” ตรวจเส้นทางไม่ชนโต๊ะ/คน |
| Side tracking / parallel | translate คู่ขนานกับเส้นทาง subject, matching speed (not necessarily perfect) | companionship, travel, conversation; “parallel side track, preserve her profile while shelves pass behind.” Pan only follow ไม่เท่ากับ track |
| Approach / overtake / pass-by | camera speed ต่างจาก subject; จึงลด/เพิ่ม gap, อาจผ่านกัน | transition, urgency, reveal behind moving person; ระบุ start/end relative geometry และใครเดินจริง |
| Reveal behind foreground / doorway | truck, arc หรือ dolly เพื่อเปลี่ยน occlusion; เป็น combination/composition ไม่ใช่แกนใหม่ | curiosity, withheld information; “slide from behind a bookcase until Fah is revealed, the bookcase remains in place.” วัตถุ foreground ต้องอยู่จริงและเลื่อนออกโดย parallax |
| Optical zoom in/out | focal length เปลี่ยนที่ position เดิม; magnification/FOV เปลี่ยน แต่ viewpoint ไม่เปลี่ยนอย่างมีนัยสำคัญใน ideal model | emphasis, documentary or retro grammar; “stationary camera, gradual optical zoom from medium to tighter framing; fixed viewpoint.” ไม่อ้าง parallax เหมือน push-in |
| Crash / snap zoom | zoom เปลี่ยนรวดเร็ว; focal/framing change ไม่ใช่กล้องพุ่ง | punctuation/comedy/surprise stylization; “a brief snap zoom to her surprised expression, then hold.” ไม่ใช้เป็น default romance |
| Dolly zoom (Vertigo effect) | translate in + zoom out หรือ translate out + zoom in เพื่อคงขนาด subject โดยประมาณ; background scale/perspective change | altered perception, revelation or stylized unease; “dolly backward while zooming in to preserve her head size; background appears to crowd closer.” ไม่สั่ง pure dolly และ pure zoom เข้าเดียวกันแล้วเรียก dolly zoom |
| Aerial / drone travel | viewpoint elevated; translate or rotate along defined route; aerial อย่างเดียวเป็น angle/support ไม่ใช่ motion | establish geography, expand scale, landscape transitions; “elevated camera drifts backward above the open garden path, gradually revealing its layout.” อย่าสั่งบินทะลุกระจก/เพดาน |
| POV movement | viewpoint associated with a character's vision; may pan/track with head/body | subjective discovery; specify height, body/head rhythm and hands only where visible. POV เป็น narrative viewpoint ไม่ใช่ synonym handheld |
| Rack focus | position/framing usually hold; focus transfers from one distance to another | shift attention within depth; “static camera, focus moves from the foreground book to Fah’s eyes in the background, then holds.” A→B ต้องอยู่ในเฟรมและคนละระยะ, ไม่ invent zoom/scene movement |

ศัพท์ track, dolly, push, slider, orbit และ arc มีการใช้ซ้อนกัน; ระบุ physical move + final composition จะชัดกว่าการใช้ keyword หลายคำพร้อมกัน. ตัวย่อ “CU, MCU, MS, WS” คือขนาดภาพ ไม่ใช่การเคลื่อน. Shot size ที่เปลี่ยนใน cut ไม่ใช่ zoom. เรียก handheld/gimbal/drone เมื่อจำเป็นต้องสื่อ motion signature ไม่ใช่เพื่อรับประกัน optics.

## 3. Rig and motion signature

| Support / behavior | เหมาะเมื่อ | Avoid |
|---|---|---|
| Tripod / geared head | stable locked shot or repeatable controlled rotation | random drift; tilt ไม่ได้ทำให้ขาตั้งสูงขึ้น |
| Dolly / slider | controlled translations with visible depth parallax | track through barriers; floating camera with no anchor |
| Shoulder / handheld | human-operated nuance, restrained breathing/stance correction or energetic documentary | shake ทุกเฟรมแบบสุ่ม, digital warp, automatic “authentic” look; locked framing only if deliberately held, not contradictory rigid static |
| Mechanical stabilizer / Steadicam-style | fluid operator-follow movement, some body-level/step rhythm may remain | assuming no vertical bob ever; unnatural frictionless float if not intended |
| Motorized gimbal | rotation stabilization and flowing turns; translation from walking/support, motors don't eliminate physical vertical displacement | automatically orbiting, drone-like flight, or no body inertia |
| Jib/crane/remote head | reach over/around subject or arc in open space with controlled orientation | translating through solid matter; unsafe real-set rigging instructions |
| Vehicle-mounted / drone / cable / motion control | proposed controlled aerial/follow paths or repeated programmed movement; exact real equipment/path and safety need verification | treating device as permission to fly anywhere, actual load/clearance estimates without data |
| Virtual motion / simulation | deliberately generated impossible/abstract transitions or known 3D camera controls | disguising impossible spatial morph as physically realistic movement |

If real shooting requested, describe the desired move, recommend qualified operator/grip and verified rig limits/location safety. Do not infer payload, rig clearance, travel permissions or safe aerial operations from a text brief. AI use: describe visible stability and path first, gear as stylistic cue; tool-specific controls (camera trajectory, first/last frames, motion intensity) only when documented and available.

## 4. Perspective, speed and timing

- **Dolly vs zoom**: for a stationary subject projected height is proportional to focal length / distance in a simple far-field pinhole approximation. Dolly in at fixed focal length makes subject larger and changes relative apparent scale of layers (closer things change more). Zoom in from a fixed viewpoint enlarges crop/optical magnification without that viewpoint change; it cannot see a hidden side simply by zooming. If holding subject size during dolly zoom, coordinate focal length with distance (roughly f/d constant; closer = shorter focal length, farther = longer). Avoid exact values unless camera format, actual geometry and lens range known; see focal-length-guide.md.
- **Trucking vs pan**: a pure sideways truck at fixed orientation changes occlusion and horizontal relative layer positions. Pan on fixed point reveals adjacent directions; in ideal center-rotation model there is no depth-dependent translational parallax. Near and far things can still enter/leave frame at different apparent image positions due to projection; do not call this actual lateral travel.
- **Pedestal vs tilt**: higher viewpoint can see tabletop/behind occluders and change horizon relative to subject geometry; tilt from fixed height reorients view without gaining elevation.
- **Screen speed** depends on camera translation/rotation speed, distance, focal length/FOV, subject's own motion, sampling fps and exposure. Same path looks different at different lens/viewpoints. Foreground objects often sweep faster in projection. Keep near objects close only if clearances permit and visual result intended.
- **Temporal arc**: decide when movement begins, when information becomes visible, when it ends; physically plausible acceleration/deceleration, travel path, posture/body inertia. Gentle ease-in / steady motion / ease-out / hold are useful descriptions, not a mandatory animation curve. Documentary abrupt starts/stops or whips may be intentional. For measured/CG plan use path length, travel time and speed = distance/time; e.g. 0.5 m / 3 s ≈ 0.17 m/s average for moving segment, not actual peak or camera measured speed. Rotation average deg/s likewise. Avoid over-prescribing numeric keyframes when generation model lacks duration/trajectory controls.
- **Motion blur and cadence**: link blur to image velocity and exposure time; shutter duration = angle / (360 × fps) in shutter-angle model. e.g. 24 fps/180° ≈ 1/48s. Slow pan might barely blur; faster pan may smear background and strobe with shorter exposure. Moving camera can blur stationary scene; subject being tracked may stay relatively sharp. Defocus, lens breathing, rolling shutter and motion blur are separate; see optical-imperfections.md. Do not require sharp all pixels and strong global blur simultaneously.
- **Composition in motion**: choose initial frame, action corridor, headroom/lead room/eyeline and destination crop; plan focus separately. If an actor walks toward stationary camera subject grows without dolly. If camera retreats to match their pace, projected size can remain similar. A move can stop with the action or continue after a reaction if deliberate. Preserve spatial anchors and lighting source geometry.

## 5. Narrative decision library (recommended, not rigid)

Start with “What should the viewer see now, and what should they understand by the end?” choose the least complicated move that does the job.

| Intent / story beat | Options | Reason and tradeoff |
|---|---|---|
| Quiet observation / withheld feeling | locked-off, very subtle short push-in after reaction | stillness gives micro-expression room; movement may overstate moment |
| Discovery / concealed information | pan toward reveal, side slide past foreground, pull-back | viewer sees new information in sequence; ensure object actually exists beyond crop |
| Intimate conversation | locked opposing coverage, subtle far-side arc or creeping dolly at earned beat | reserve move for meaningful emotional change; not repeated push-ins by default |
| Accompany walking / shared journey | matching parallel track, follow behind, lead track | maintains rhythm and position; check route and gait, preserve consistent spacing |
| Space / scale / isolation | wide still, pull-back, crane rise, aerial reveal | shows relationship with environment without changing set |
| Power / perspective shift | tilt/low/high endpoint, slow arc | apparent spatial relationship changes; not mandatory symbolism |
| Urgency / destabilization | handheld with motivated stride, whip pan, faster track, selective dolly zoom | use proportionate intensity; avoid visually unreadable or incoherent shake |
| Transition between places | match cut, occlusion cut, whip pan across edit, cutaway | editorial action not impossible camera teleport; use separate prompts if clip boundary |
| Rhythm for MV | distinct movement motifs, reserve orbit/lift/fast moves for musical beats | count duration/beat positions, vary static inserts and moving wides; no random motion on every beat |

## 6. Motion record and prompt structure

For independent generation, restate relevant locked anchors compactly. Keep planning record separate from copy-ready prompt if generator doesn't accept YAML. Mark confirmed/proposed dimensions, use relative references when measurements absent.

```yaml
shot: library_02
duration_s: 5
story_beat: reveal Fah watching Mali
start_state:
  camera: aisle east of reading table, eye-level medium framing through book edge
  subjects: Mali seated, Fah seated opposite
  foreground: fixed shelf edge
motion:
  type: short_lateral_slide
  world_path: along east-side aisle from behind shelf edge to open aisle
  orientation: restrained counter-pan toward Fah as needed
  framing: partially obscured -> medium close framing of Fah
  pace: slow steady, soften stop, no overshoot
  timing: brief hold, slide, camera settles while she keeps breathing and moving
  focus: maintain Fah at her eye distance; foreground remains soft
end_state:
  camera: open aisle same side of conversation axis
  subjects: both remain seated; Fah's gaze toward Mali
  set: shelf/table/window remain fixed
constraints: preserve identity, hand-object contact, geography, light and screen direction
```

Default AI prompt order (adapt to target; no universal token syntax):
- **One-shot image-to-video:** describe camera motion + subject action + environmental movement + timing/end state; reference starting frame for appearance, restate only essential anchors where helpful. Keep a manageable main move and no conflicts.
- **Text-to-video:** include enough visual context, initial framing / landmarks, motivated action, primary path, speed/direction, focus, endpoint and continuity/specific visible look.
- **Multi-shot:** each shot has a clear movement or locked-off decision, entry state and exit cue. Use separate independent prompt blocks if model cannot generate planned cuts. Don't ask separate rig/camera instructions to fight each other. If using approved first/last frames, geometry and action must be compatible; don't force generator to move through unseen or inconsistent spatial layouts.
- **Continuation:** inherit actual exit frame (if supplied), motion direction, phase, camera path end, subject blocking, focus/light. If previous action already ended, don't repeat it; match velocity/pose for direct continuation or intentionally cut to a new static viewpoint. Reconstruct only requested changes.
- Tools may interpret terms differently; check current official documentation for the exact model/version or controls when requested. Explicit text describes intent, not guaranteed tracking. Do not claim output actually executed unless rendered and viewed.

## 7. Worked examples (proposed, not MAYBEE canon)

1. **Rainy cafe, held emotion, 5 s.** “Locked-off medium profile of Mali seated beside the rainy window. She waits quietly, glances outside, then relaxes her fingers around the cup; soft rainfall moves on the glass. The camera remains stationary and keeps her eyes in focus.” Static is valid. Optional alternative if beat demands: slowly push in from MS to MCU as she hears Fah, stop on the reaction; don't combine both.
2. **Library, reveal a person, 5 s.** “A slow short lateral camera slide to the right along the clear aisle, past the near fixed shelf edge, revealing Fah looking up at Mali. The foreground shifts across the frame with depth parallax; shelves, character positions and window light stay fixed. Ease to a stop.” Confirm which shelf is near and what is behind it. Avoid movement through shelving.
3. **Dialogue between seats, 3 × 5s.** Master fixed to establish both seats; Mali medium close-up holds as she smiles; Fah matching reverse angle on same side of axis holds, then her response. Move only if motivated by the beat, not to compensate for monotonous framing. For reverse-angle corrections, see [coverage and continuity](../composition/coverage.md) and lighting-techniques.md.
4. **Walk down aisle, 5 s.** “The camera follows behind at walking pace with smooth human-operated stabilization. Maintain a consistent gap as Mali walks from the entrance toward the nearest shelf; a tiny step rhythm remains. She slows and stops near the shelf, the camera settles without passing her.” If she stops earlier than camera, update gap; don't slide feet or lose hand/prop.
5. **Garden scale reveal, 6 s.** “Begin on a medium rear view of Mali standing at the garden path. The camera pulls backward along the clear path and gradually rises above shoulder height with a slight downward tilt, revealing the greenhouse beyond. Mali remains in place and the landmarks keep their positions; settle in a wider elevated frame.” Only if that layout and clearance are established/proposed; no drone needed for modest rise.
6. **Focus shift, 4 s.** “Static close framing with the butterfly-shaped prop in the near foreground and Fah in the deeper plane. Focus transfers gradually from the prop to Fah’s eyes; camera position, angle and composition hold.” No breathing unless lens/style supports subtle breathing.
7. **Dolly zoom, deliberate tension, 5 s.** “Camera moves backward along a clear axis while lens zooms in, keeping Mali's face approximately the same size; the background appears to draw closer relative to her. Smooth stop on her reaction.” If model lacks simultaneous lens/position control, label approximation and test or use a simple push-in instead; no actual guarantee of maintained head size.

## 8. Movement vs shot-size editing

Camera motion is within a take; a sequence of intentionally different shot sizes is editing. Do not describe WS→MS→CU as a zoom unless the brief explicitly requests a continuous optical move. For separate still storyboard panels, draw/describe start and end camera placements only where relevant, not motion blur everywhere. Six usable cut patterns (descriptive heuristics, not a claim of standard taxonomy from one source):
- **Progressive in**: wide→medium→detail/CU; reveal emotion after context.
- **Progressive out**: detail/CU→medium→wide; reveal circumstance after detail.
- **Return / loop**: establish→detail/reaction→return to similar composition with meaningful changed state.
- **Intercut**: alternate action and insert/reaction/context; maintain time/action and location.
- **Equal-scale reverse**: comparable shot sizes on opposing viewpoints, matched eyelines/axis; tension or conversational rhythm comes from interaction.
- **Abrupt size jump**: big scale difference at motivated beat for emphasis; avoid accidental jump cut when changes too small. This is editorial punctuation, not crash zoom.
When asked a specific montage pattern, preserve the cut plan, change perspective/size meaningfully, and track state. Use [coverage and continuity](../composition/coverage.md) for spatial continuity and match cuts.

## 9. Quality gate

- Does motion serve the story and correspond to a plausible path? If stillness is stronger, choose locked-off. One main move for short clip (for a multi-phase continuous take, see [long take](long-take.md)); secondary adjustment only to maintain framing or intentionally reveal. No contradictory locks, directions, unsupported complex maneuvers or unmotivated changes.
- Distinguish camera position vs orientation vs focal length vs focus vs subject movement vs edit. If move says dolly, visible parallax is expected with meaningful depth/displacement; if zoom, fixed viewpoint; if rack focus, no geometric push. Verify start/end shot size fits physical path without invented focal lengths.
- Verify route through known set; characters, furniture, walls and landmarks must not shift to accommodate camera. No trajectory through people/table/walls/glass/ceiling unless explicitly abstract. For uncertain unseen view don't invent precise geometry; use conservative partial moves, ask for more reference if accuracy requires it.
- Maintain character blocking, hand/object contact, direction of travel, focus target, exposure, light source, shadow direction and consistent set state. Reproject the background and reflections with viewpoint. For conversation arcs, track 180-degree axis and show crossing/reestablish when intentional; don't mirror the scene. Match entry/exit frame and movement phase at cuts.
- Check motion timing, screen speed, blur and hold. Don't add arbitrary shake, focus hunting, rubbery morph or flicker as “cinematic”; avoid overcomplicating short clips. Assess actual video only if available; otherwise state prompt-level risk; don't promise model obedience or measured movement.

## Camera weight & inertia

กล้องจริงมีน้ำหนัก การเคลื่อนที่ของกล้องจึงมี "ความรู้สึก" ที่แตกต่างตามวิธีรองรับ. AI มักสร้างการเคลื่อนที่กล้องแบบ "ลอยน้ำ" (floaty) ไม่มีน้ำหนัก ซึ่งเป็นหนึ่งใน AI tells ที่สังเกตได้ง่าย.

### ลักษณะตาม stabilization method

| วิธี | ความรู้สึก | ลักษณะเฉพาะ |
|---|---|---|
| **Handheld** | มนุษย์ถือ มีน้ำหนัก | high-frequency micro-shake, breathing rhythm, operator response lag |
| **Steadicam** | ลอยนุ่มแต่มี inertia | น้ำหนักอยู่ห่างจากกล้อง ดูด bobbing ขณะเดิน แต่ยังมี low-frequency sway |
| **Gimbal** | เรียบเกือบสมบูรณ์ | มอเตอร์ชดเชยหลายร้อยครั้ง/วินาที ขาด organic micro-movement |
| **Tripod/dolly** | นิ่งสนิท / เคลื่อนที่สม่ำเสมอ | มี start/stop inertia, ไม่มี shake |

### หลักสำคัญ

- **น้ำหนักกล้อง = natural damping** — กล้องหนักกว่าดูดซับ high-frequency vibration ได้ดีกว่า กล้องเบามี jitter มากกว่า
- **Inertia ปลอมไม่ได้** — กล้องจริงไม่สามารถเปลี่ยนทิศทางทันที มี acceleration/deceleration
- **Low-frequency sway = human** — ร่างกายมนุษย์เป็น pendulum ธรรมชาติ สร้าง gentle sway ที่มอเตอร์ไม่จำลอง
- **AI ไม่มี physics ของ operator** — กล้อง AI มักเคลื่อนที่เหมือน drone ที่ไม่มีมวล

### Prompt cues ตามความต้องการ

| ต้องการ | Prompt cue |
|---|---|
| สมจริงแบบ documentary | `handheld camera with natural weight and micro-movements` |
| ลอยนุ่มแบบหนัง | `Steadicam with subtle inertia and low-frequency sway` |
| เรียบแต่ยังมีชีวิต | `stabilized camera with slight organic drift` |
| ป้องกัน AI float | `physically grounded camera movement, no weightless drift` |

## Sources and visual examples

- Columbia University, [Film Language Glossary: Camera Movement](https://filmglossary.ccnmtl.columbia.edu/term/camera-movement/), [Dolly](https://filmglossary.ccnmtl.columbia.edu/term/dolly-dolly-shot/), [Pan Shot](https://filmglossary.ccnmtl.columbia.edu/term/pan-shot/), [Zoom Shot](https://filmglossary.ccnmtl.columbia.edu/term/zoom-shot/) — film terminology and excerpts.
- American Society of Cinematographers, [Shot Craft: Tools for Camera Movement](https://theasc.com/article/shot-craft-camera-movement/) — motion design and physical tools; [Shot Craft: The Dolly Grip](https://theasc.com/article/shot-craft-the-dolly-grip/) — rig and production factors.
- ASC, [Pop-Up Horror: Production on The Babadook](https://theasc.com/article/pop-up-horror-production-on-the-babadook/) — a production example of evolving static, handheld and stabilized camera grammar tied to emotion; not a universal horror formula.
- Adobe, [Camera shots and angles](https://www.adobe.com/uk/creativecloud/video/production/cinematography/camera-shots-and-angles.html), [Pan Shot](https://www.adobe.com/creativecloud/video/production/cinematography/camera-shots-and-angles/pan-shot.html) — movement definitions and creative examples.
- ARRI, [TRINITY](https://www.arri.com/en/cine-systems/camera-stabilizer-systems/legacy/trinity) and [TRINITY on 1917](https://www.arri.com/news-en/roger-deakins-cbe-asc-bsc-on-his-journey-to-arri-large-format/arri-trinity-on-1917--177696) — example hybrid stabilization and cinematographer-described motion. Do not extrapolate its exact capabilities to all gimbals or Steadicams.
- ZEISS, [Depth of Field and Bokeh](https://lenspire.zeiss.com/photo/app/uploads/2022/02/technical-article-depth-of-field-and-bokeh.pdf) — focal length, imaging scale and distance comparisons.
- ARRI, [Electronic and Mirror Shutter white paper](https://www.arri.com/resource/blob/178016/ad23969317dafff402f0902d47bb4ab7/alexa-studio-electronic-and-mirror-shutter-white-paper-data.pdf) — exposure time, strobing, motion rendering.
- Runway, [Camera Terms, Prompts, & Examples](https://help.runwayml.com/hc/en-us/articles/46749315925395-Camera-Terms-Prompts-Examples) — animated examples of pan, tilt, dolly, push/pull, truck, pedestal, orbit/arc, zoom, whip pan, handheld, stabilized movement and rack focus. These are vendor examples, not proof of identical output across models. Some examples are stylized; use physical definitions above for realistic work.
- Runway, [Image-to-Video Prompting Guide](https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide) and [Text-to-Video Prompting Guide](https://help.runwayml.com/hc/en-us/articles/47313737321107-Text-to-Video-Prompting-Guide) — motion-oriented prompts and iterative refinement; check model-specific controls separately.
- Film Education, [Sequence Analysis – key filmic terms](https://www.filmeducation.org/pdf/resources/secondary/Sequence_Analysis_key_terms.pdf) — distinctions between movement, framing, angle and editing.

## Quality gate

- ทุกชื่อ movement ตรงกับ physical definition — ไม่สับสน dolly/zoom, pan/truck
- Camera weight/inertia cues สอดคล้องกับ stabilization method ที่ระบุ — handheld ไม่ smooth เท่า gimbal, Steadicam มี sway
- ตัวอย่างจาก vendor (Runway, etc.) ระบุว่าเป็น vendor example ไม่ใช่ universal behavior
- ไม่อ้างว่า AI model จะ reproduce exact camera movement ที่อธิบายในพรอมต์
- แหล่งอ้างอิงมี URL ที่ตรวจสอบได้
