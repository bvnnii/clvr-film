# Lighting Techniques — แสงภาพยนตร์

ใช้เมื่อวิเคราะห์ภาพอ้างอิง, ออกแบบ scene lighting, เลือกเทคนิคแสงให้สัมพันธ์กับอารมณ์/เวลา/สถานที่, เขียน AI image/video prompt หรือซ่อม continuity ของแสง. เริ่มจากภาพที่ต้องการและ physics ของฉาก ไม่เริ่มจากรายชื่ออุปกรณ์. แนวทางและตัวอย่างในคลังนี้เป็น proposed setup ไม่ใช่ค่าไฟที่วัดจริง.

## Contents

1. Workflow and light record
2. Physical fundamentals
3. Source roles, modifiers and control
4. Direction and facial patterns
5. Contrast, exposure and color
6. Scene recipe library
7. Multi-view continuity and YAML example
8. Atmospheric perspective; day for night (8.1)
9. Quality gate; evidence and visual references

## 1. Workflow: ทำแผนแสงก่อนแตกช็อต

1. **Story + environment**: ระบุเหตุการณ์ อารมณ์ เวลา สภาพอากาศ ฉากใน/นอก และ reference role; แสงไม่ต้องตรง stereotype ของอารมณ์ถ้าสถานการณ์ไม่รองรับ.
2. **Motivation**: หาแหล่งกำเนิดที่มีเหตุผลในโลกของฉาก เช่น หน้าต่าง โคมไฟ ดวงอาทิตย์ แสงฟ้าครึ้ม ป้ายไฟ หรือจอ. แหล่งที่เห็นในเฟรมเรียก practical เมื่อเป็นดวงไฟ/อุปกรณ์จริงในฉาก; อาจใช้แสงเสริมจากนอกเฟรมตามทิศ คุณภาพ และสีที่สอดคล้องกัน. ไม่จำเป็นต้องเห็นแหล่งแสงทุกดวง. Unmotivated/stylized light ทำได้เมื่อเป็นเจตนาชัดเจน.
3. **World-space light record**: ตั้งชื่อ landmark และแหล่งแสง; ระบุตำแหน่งสัมพันธ์กับฉาก/ตัวละคร, ความสูง/ทิศ, ขนาดที่เห็นจากตัวแบบ, direct/bounced/diffused, color, ระดับ relative, สิ่งกีดขวาง และการเปลี่ยนตามเวลา. Anchor to set, not camera.
4. **Shape**: เลือกด้านของใบหน้าที่รับ key, fill หรือ negative fill, contrast ของใบหน้าและ background, rim/catchlight เฉพาะที่สมเหตุผล, เงาและ reflection. ไม่บังคับ three-point setup ในทุกฉาก.
5. **Exposure + color**: ตัดสินว่าอะไรควรอ่านรายละเอียด, อะไรยอมให้มืด/clip, WB/tint และความสัมพันธ์แสงหลายสี; แยก look/grade จากแสงจริง. ห้าม invent lux, CCT, ratio จากภาพอย่างเดียว.
6. **Project each shot**: เมื่อเปลี่ยนกล้อง ให้คำนวณว่าแหล่งไฟอยู่หน้า/หลัง/ข้างกล้อง, ด้านใบหน้าที่ชัดเปลี่ยนหรือไม่, เงาและ reflection เปลี่ยนตาม viewpoint อย่างไร. ถ้าเคลื่อนตัวละครจริง ให้คำนวณแสงตามพื้นที่ใหม่. ถ้ามี relight เพื่อ coverage ให้รักษาแรงจูงใจและภาพรวมเดิม เว้นแต่ตั้งใจเปลี่ยน.
7. **Prompt**: แปลงแผนให้เป็นสิ่งที่เห็นได้จริงในเฟรม เขียนทิศ relative to landmarks + quality + fill/contrast + exposure + motivated changes. แยก lighting plot และ camera-specific instruction จาก generation prompt เมื่อจำเป็น. ใช้ค่าตัวเลขเป็นแผนถ่ายหรือ cue เท่านั้น ถ้า generator ไม่รองรับ.

## 2. Physical fundamentals

- **Quality (hard / soft)**: ความกว้างของ penumbra ขึ้นกับ apparent angular size ของแหล่งแสงที่ตัวแบบเห็น และระยะระหว่างตัวแบบกับพื้นรับเงา. ดวงอาทิตย์มีขนาดจริงใหญ่มากแต่มี angular size เล็ก จึงให้เงาชัดในวันที่ฟ้าเปิด. หน้าต่างใหญ่ใกล้ตัวแบบหรือฟ้าครึ้มทำให้เงานุ่ม. Soft ไม่ได้แปลว่ามืด/flat และ hard ไม่ได้แปลว่าสว่าง/contrast สูงเสมอ.
- **Intensity vs falloff**: ideal point source, E = I cos(theta)/d²; theta คือมุมจาก normal ของพื้นรับแสง. ที่มุมเดิม เพิ่มระยะ 2 เท่า → illuminance เหลือ 1/4 (−2 stops). แหล่งใหญ่ระยะใกล้, reflectors, optics และ ambient หลายดวงไม่ใช้สูตรนี้แบบตรง ๆ. แสงใกล้ตัวแบบอาจมี relative falloff เร็วระหว่างตัวแบบกับฉากหลัง; แหล่งไกลอาจให้ illumination สม่ำเสมอขึ้นในพื้นที่เล็ก. ความนุ่มไม่เท่ากับ falloff.
- **Interaction**: เงาทอดออกจากแหล่งกำเนิดบนพื้นผิวที่รับเงา; contact shadow สัมพันธ์กับระยะสัมผัส; occlusion ต้องสอดคล้องกับร่างกายและวัตถุจริง. Specular highlight/catchlight/reflection ขึ้นกับตำแหน่ง source, orientation ของพื้นผิว, roughness และ viewpoint; จึงเปลี่ยนในภาพสะท้อนได้เมื่อกล้องเปลี่ยน แม้ source ไม่ขยับ. อย่าล็อก highlight ให้ติดพิกเซลเดิม.
- **Ambient and bounce**: แสงจากฟ้า ผนัง พื้น หรือวัตถุอื่นเติมเงา/ส่งสีสะท้อนเข้าผิว. ตัวอย่างผนังไม้หรือผ้ามัสลินออกอุ่นอาจเติมโทนอบอุ่นให้เงาใกล้ ๆ; ไม่จำเป็นต้องมี fill lamp. คุมสีไม่ให้ใบหน้าเขียว/ส้มเกินเหตุ.
- **Air and atmosphere**: ลำแสงที่มองเห็นในอากาศต้องมีการกระเจิง (ฝุ่น ละอองหมอก/ควัน ฯลฯ) และแสงเข้ม/มุมมองเหมาะ; ไม่เติม god rays ทุกครั้งที่มีหน้าต่าง. ฝนเปลี่ยนผิวสะท้อนและบรรยากาศ แต่ไม่บังคับให้มีหมอกหรือแสงแข็ง.

## 3. Light roles, control and source types

| Technique / role | วิธีเลือกและผลที่มองเห็น | Cue ตัวอย่าง |
|---|---|---|
| Key | source หลักที่สร้างรูปทรงบนตัวแบบ; อาจมาจากแสงจริง, bounce หรือ diffusion | broad soft window key from the room's west side |
| Fill | เพิ่มรายละเอียดด้านเงา; มักใช้แหล่งนุ่ม/ambient เพื่อลดเงาซ้อนที่ไม่ต้องการ | restrained neutral bounced fill, readable shadow cheek |
| Negative fill | ใช้พื้นมืด/วัสดุดำดูดหรือลดแสงสะท้อนด้านเงา, ไม่ใช่ปล่อยแสงดำ | deeper shadow on the interior-facing cheek, with retained skin detail |
| Backlight / rim / kicker | แสงจากด้านหลังหรือด้านหลังเฉียงสร้างขอบหรือ separation เฉพาะเมื่อโดนจริง | soft rim along the window-facing edge of the hair |
| Background / accent | คุมความสว่างและชั้นระยะของฉากแยกจากหน้า; accent เน้นรายละเอียดที่เล่าเรื่อง | a pool of warm light on the rear bookshelf, dim elsewhere |
| Practical | fixture ในโลกของฉาก เช่น desk lamp, pendant, TV | warm desk lamp illuminates the nearby tabletop, with subtle spill |
| Three-point | key + fill + back/rim เป็นกรอบเรียนรู้สำหรับควบคุมรูปทรง; ไม่ได้กำหนดว่าต้องมี 3 โคมจริง | directional key, restrained fill, justified separation |
| Bounce | สะท้อนกับผนัง/บอร์ด/reflector; ผิวด้านให้ broad source, ผิว mirror-like อาจยังให้แสงค่อนข้างแข็ง | soft light bounced from the pale wall |
| Diffusion | ทำให้พื้นที่วัสดุที่ถูกส่องกลายเป็น emitting area ที่กว้างขึ้น; ต้องคุมขนาดและระยะ | broad daylight diffused through sheer linen curtains |
| Book light | bounce แล้วผ่าน diffusion อีกชั้น; large soft controlled key, มี loss จากทั้งสองขั้น | broad gentle side key with a gradual shadow edge |
| Flag / cutter / grid / snoot | จำกัด spill หรือทิศลำแสง; flag บัง, grid คุมมุมกระจาย | window key shapes only the seated subject, background remains dim |
| Gobo / cookie | สร้างรูปเงาด้วยสิ่งกีดขวาง เช่น มู่ลี่ กิ่งไม้; edge softness ขึ้นกับ geometry | a narrow stripe of sunlight through blinds across the wall |
| Scrim / ND | ลด intensity; ผลขึ้นกับชนิดและ spectral neutrality; ไม่เท่ากับการเพิ่ม diffusion | restrained window exposure, preserve curtain detail |
| Available light | daylight/สภาพแสงที่มีอยู่จริง; ยังสามารถ shape ด้วย bounce/negative fill | soft overcast skylight, natural ambient fill |

ไฟ tungsten, HMI, LED, fluorescent และแสงธรรมชาติอาจให้ spectrum, output, flicker, beam และความหนาแน่นสีต่างกัน; อย่าทึกทักจากชื่อประเภทว่ามีรูปร่างแสงหรือ CCT เดียว. Fresnel/spot, soft panel, tube, bounce และ modifier เป็นมิติการออกแบบคนละอย่างกับแหล่งกำเนิด. ถ้าโจทย์เป็นอุปกรณ์จริง ตรวจรุ่น/photometric chart/ระยะ/beam/modifier และแหล่งจ่ายตามคู่มือก่อนอ้างค่าจริง; เวลาจัด rig ไฟ/ความร้อน/ฝนและไฟฟ้าให้ใช้ทีมและอุปกรณ์ที่เหมาะสม ไม่ให้คำสั่งติดตั้งเสี่ยงหรือกำหนด power load จากสมมติฐาน.

## 4. Direction and facial patterns

Direction ต้องระบุทั้ง relative to subject, world source และ camera. Broad/short เป็นการมองจากกล้อง ไม่ใช่แหล่งไฟคนละชนิด. Portrait pattern เป็นผลที่เห็นจริงบนใบหน้า; รูปจมูก มุมหน้า และขนาด source มีผล ไม่ควรสั่งมุมองศาตายตัวแล้วถือว่าได้ผลเสมอ.

| Pattern | Visible result / use |
|---|---|
| Front light | ด้านหน้ารับแสงมาก เงาซ่อนหลังตัวแบบ; ใช้เพื่อความเรียบ/อ่านหน้า ไม่จำเป็นต้อง flat หาก source และ fill แตกต่าง |
| 3/4 / side key | แสงเฉียงเข้าด้านหน้าและด้านข้าง สร้างมิติแก้ม/จมูก; เหมาะกับบทสนทนาที่เน้นอารมณ์ |
| Side / split | แสงด้านข้าง; split แบบคลาสสิกมีครึ่งหน้าสว่างครึ่งหน้าเงาเมื่อ head/source align; fill ปรับให้อ่านรายละเอียดได้ |
| Backlight / silhouette | แสงด้านหลังทำให้ขอบและฉากหลังเด่น; silhouette ต้องให้ด้านหน้ามืดเมื่อเทียบกับ background และ exposure ที่เลือก; backlight ไม่ได้แปลว่า silhouette เสมอ |
| Top light | แสงจากด้านบน; เบ้าตา เงาจมูก คางขึ้นกับขนาดและมุม; overcast เป็นแสงบนกว้างไม่ใช่ spotlight แข็ง |
| Underlight | แสงจากล่างทำให้เงาหันขึ้น; ใช้ motivated ด้วยจอหรือแหล่งต่ำ/เจตนา stylized ไม่ใช่ default horror |
| Loop | เงาจมูกเล็กตกเฉียงลงแก้ม ไม่เชื่อมกับเงาแก้มโดยสมบูรณ์ |
| Rembrandt | เงาจมูกเชื่อมกับเงาแก้มเหลือ patch สว่างทรงสามเหลี่ยมบนด้านเงา |
| Butterfly / Paramount | source สูงใกล้แกนหน้าเกิดเงากลางใต้จมูก; ใช้ portrait/glamour เมื่อเหมาะ |
| Short / far-side key | ด้านใบหน้าที่เห็นแคบกว่า (ไกลกล้อง) รับ key; ด้านใกล้กล้องอยู่เงามากกว่า |
| Broad / near-side key | ด้านใบหน้าที่เห็นกว้างกว่า (ใกล้กล้อง) รับ key; อาจเห็นด้านสว่างมากกว่า |
| Cross-key | แต่ละตัวละครมี key ที่สัมพันธ์กับ blocking และ source ของอีกด้าน/ฉาก; ไม่จำเป็นต้องใช้ไฟสามจุดครบทั้งสองคน; รักษาแรงจูงใจในมุม reverse |

## 5. Contrast, exposure, and color of light

- High key = ภาพโดยรวมเน้นโทนสว่าง เงาที่เข้มมักถูกลดด้วย fill/การจัดฉาก/grade; low key = เน้นพื้นที่มืดและ contrast/selective illumination. ไม่ใช่เพียงตำแหน่งไฟสูง/ต่ำ และ low key ไม่ใช่ underexpose ทั้งเฟรม. Chiaroscuro = การใช้ความต่างสว่าง-มืดจัดองค์ประกอบและรูปทรง; hard/soft เป็นอีกมิติ.
- Ratio ต้องบอก convention: key:fill (แสงที่วัดแยกดวง) ไม่เหมือน illuminated side:shadow side (แสงรวม). ในแบบง่าย key K + fill F ทางสว่าง และ F ทางเงา, ถ้า K:F = 2:1 จะได้ (K+F):F = 3:1. Difference n stops ของค่า exposure/illuminance ที่วัดด้วยวิธีเดียวกัน = 2^n:1 (1 stop→2:1; 2→4:1; 3→8:1). ไม่เอา pixel ratio จากภาพ log/graded/gamma มาตีความว่าเป็น source ratio; reflectance, geometry และ ambient มีผล. วางแผน AI ด้วยคำว่า soft/open, defined, deep but readable หรือ silhouette; ค่าตัวเลขเป็น proposed targets ไม่ใช่ measurement.
- CCT หน่วย Kelvin บอกสีของแสงใกล้แนว blackbody/daylight ไม่ได้บอก spectrum, green-magenta tint, color rendition หรือความสว่างทั้งหมด. 3200 K tungsten-balanced และ 5500/5600 K daylight-balanced เป็นจุดอ้างอิงทั่วไป ไม่ใช่ค่าแสงฟ้าจริงทุกเวลา. Warm source CCT ต่ำกว่า cool source เมื่อเทียบภายใต้ WB เดียวกัน; WB ที่สูงขึ้นโดยทั่วไปทำให้ภาพอุ่นขึ้นเมื่อแหล่งแสงคงที่, ต่ำลงทำให้ภาพเย็นลง. แยก camera WB กับ physical illuminant; mixed light ไม่แก้ทุกสีด้วย WB เดียว.
- CTO อุ่นแสง, CTB ทำให้อุณหภูมิสีสูงขึ้น, plusgreen/minusgreen เปลี่ยนแกน green-magenta; ไม่เทียบกับ grading LUT. สีจริงขึ้นกับ spectrum, filter strength, fixture, surface และ camera. CRI/TLCI/SSI มีวิธีประเมินต่างกัน; SSI เปรียบเทียบ spectrum กับ reference ที่ต้องระบุ. ห้ามรับประกัน skin tones จาก Kelvin หรือคะแนน CRI อย่างเดียว.
- Exposure: เลือกรักษาหน้าหรือหน้าต่าง/ฉากหลังตามเรื่อง; ใช้ fill, control daylight/ND หรือเลือก exposure balance จริงเมื่อจำเป็น. Highlight roll-off/clip ขึ้นกับ capture/processing; ไม่สามารถระบุ IRE หรือ stops จาก JPEG reference โดยไม่ทราบ transform. หลีกเลี่ยง auto-exposure/WB pumping ในช็อตต่อเนื่องถ้าแสงไม่ได้เปลี่ยนจริง.
- Time/temporal: sunlight angle, cloud cover, practical state, flicker/pulse และ moving occlusion เปลี่ยนได้ตามเหตุ; ความเปลี่ยนต้องต่อเนื่อง. LED/discharge flicker อาจสัมพันธ์กับ modulation และ shutter/frame rate; อย่าใช้เป็น texture default. ถ้าเป็น shoot จริงให้ทดสอบที่ fps/shutter และ dimming จริง.

## 6. Scene recipe library (เลือกใช้ ไม่ใช่สูตรตายตัว)

| Scene / intention | Light plan | Visible AI cue / pitfalls |
|---|---|---|
| Rainy Teal café, quiet intimacy | key: broad overcast window; room-side fill restrained or negative fill if flat; warm practical only if present | cool window-side daylight, natural skin, softly modeled shadow cheek, damp reflections; no hard sun or random teal rim |
| Muted Olive library, contemplative | diffuse window side/back key; ambient overhead if present; darker shelves act as negative fill | soft window-oriented light, subdued green-grey surroundings, face readable between shelves; foreground occlusion and floor shadows stay plausible |
| Warm Nostalgic bedroom | one motivated morning window; diffuse curtain or directional sun patch if weather supports; warm bounce from wood | warm sunlit curtain edges or broad soft morning light (choose), dark wood detail, gentle skin warmth; no unexplained second sun or light beams without atmosphere |
| Outdoor cloudy / umbrella | broad sky as source; umbrella blocks portions of sky; ground/greenery bounce | soft top-side light, shadows under umbrella with realistic transmitted/reflected light depending on material; rain affects wet surfaces |
| Sunny golden hour exterior | low sun direction fixed in geography; sky/ground ambient; bounce/negative fill as needed | warm angled key or backlight, consistent elongated cast shadows; no sun direction jump |
| Night street / café interior | motivated lamps, streetlights, signs; distinct localized pools of different colors, dark gaps | selectively lit pavement/face, highlights reflect in wet surfaces by viewpoint; not uniform neon everywhere |
| Blue hour / moonlit interior | cool sky/window direction with restrained warm practical spill if present; night exposure/grade | cool soft exterior ambient, warm near-lamp skin, readable deep shadows; blue is a convention, not literal lunar spectral color |
| Dialogue / two-shot and reverse | shared world landmarks and source map; allow coverage adjustments that match master; preserve character-side direction and practical brightness | key stays at window rather than camera-left; project each view before describing screen direction |
| Dramatic tension / low key | selective directional source and controlled negative space; use harder edge or negative fill if motivated | deeper shadow side, unlit background, retain necessary eye/skin details; not blanket crushed blacks |
| Dreamy beauty / MV | large near-front/side diffusion, optional reflector; deliberately stylized rim/gobo when brief allows | gentle specular reflections with real skin texture; not plastic blur or arbitrary glowing outlines |
| Practical candle / lamp | local warm low/side source; small flicker only if flame; plausible supplemental source from same direction | light falls off with distance; nearby surfaces warm; preserve flame brightness and shadow response |
| Silhouette through doorway | brighter space behind subject, low front fill, exposure for outline/background | readable outline with real occlusion; do not simultaneously demand fully lit frontal face unless adding a motivated change |

## 7. Continuity: worked example for AI multi-view

Hypothetical book café (not a factual reconstruction of the user's set). World west = large rainy window; east = aisle/room; north = short end of table; south = other end. Mali sits north facing south. Fah sits south facing north. The table and subjects stay fixed. Window daylight enters eastward; room-side ambient is weaker. No other active key; no sun/weather change. Proposed source-relative appearance: Mali's subject-right (west) cheek is brighter; Fah's subject-left (west) cheek is brighter. Faces may turn naturally if blocked; recompute when they rotate.

- Master from east (camera in aisle): west window behind actors in depth, both faces have a brighter west-facing edge/cheek, east-facing sides darker; window may be visible behind them.
- Mali close-up from southeast looking northwest: west source appears toward camera-left for this heading, subject-right receives the key; shadow-side cheek can be more visible from this angle. The window need not be visible in crop.
- Fah reverse from northeast looking southwest: west source appears toward camera-right for this heading, subject-left receives the key. Keep the camera on east side of their north–south conversation axis.
- Do not require both reverse images to have screen-left key just to look matched. A reference image left-to-right flip is not a reverse shot. Never mirror set or move the window to satisfy a face pattern.
- When the chosen close-ups hide the source, restate “soft daylight from the fixed west-facing window” in both prompts, then describe subject face/foreground/background projected for that view. Preserve color, relative contrast and weather; specular reflections and visible geometry may evolve with angle. If actual scene uses different positions, replace this plan, do not import it.

Reusable light continuity record (use exact inputs where available; proposed facts labeled):
```yaml
scene: rainy_book_cafe
time_weather: overcast afternoon, steady rain
world_anchor: west window, east aisle
sources:
  - id: WIN_W
    position: west wall
    role: key
    quality: large diffuse daylight
    color: cool-neutral relative to room
    state: steady
  - id: ROOM_AMB
    position: interior/east (indirect)
    role: fill
    relative_level: restrained
face_light: Mali right cheek brighter; Fah left cheek brighter (while facing opposite ends)
contrast: visible texture on shadow side
exposure_wb: stable; retain window/skin detail where feasible
allowed_change: projected direction/reflections by camera; occlusion by moving actors
locked: source position/weather/practical state, actor blocking and set
```
For shot-only request don't force YAML; keep the source record internally and repeat necessary anchors for independent generations. For actual images, report evidence vs inferred off-camera lights.

## 8. Atmospheric perspective (depth haze)

Atmospheric perspective คือ depth cue ที่เกิดจากอากาศระหว่างกล้องกับวัตถุ ยิ่งไกลยิ่งเห็นผลชัด เป็นสิ่งที่ภาพจริงมีเสมอแต่ AI มักละเลย.

**ผลที่เกิดขึ้นตามระยะทาง:**

| ระยะ | Contrast | Saturation | Color shift | Detail |
|---|---|---|---|---|
| ใกล้ (foreground) | สูง | สูง | ตามจริง | คมชัด |
| กลาง (midground) | ลดลง | ลดลงเล็กน้อย | เริ่มซีด | เริ่มนุ่ม |
| ไกล (background) | ต่ำ | ต่ำ | เลื่อนไปน้ำเงิน/เทา | หายไป |

**หลักฟิสิกส์:**
- Rayleigh scattering ทำให้วัตถุไกลเลื่อนไปโทนน้ำเงิน (ท้องฟ้าแจ่มใส)
- ในเมืองหรือพื้นที่มีมลพิษ haze อาจเป็นสีเหลือง น้ำตาล หรือส้ม — ไม่ใช่น้ำเงินเสมอไป
- ความชื้นสูงเพิ่ม scatter ทำให้เอฟเฟกต์ชัดขึ้น

**ใช้ใน prompt:**
- ระบุ `atmospheric perspective` หรือ `depth haze` เมื่อฉากมี background ไกล
- ระบุสภาพอากาศ (clear, humid, hazy, misty) เพราะส่งผลต่อระดับ haze
- ภาพ interior ไม่จำเป็นต้องมี atmospheric perspective ยกเว้นมี smoke/haze ในฉาก

**ข้อควรระวัง:**
- Haze มากเกินจะลบ depth แทนที่จะสร้าง depth — ใช้พอประมาณ
- Outdoor haze machine ไม่ค่อยได้ผล ใช้ได้ดีกว่าใน interior
- แยก atmospheric perspective (depth cue ทั้งฉาก) จาก fog/mist (weather element เฉพาะจุด)

## 8.1 Day for night — กลางคืนที่ถ่ายตอนกลางวัน

เลือกก่อนว่าต้องการแบบไหน:

| เป้าหมาย | วิธี |
|---|---|
| ฉากกลางคืนที่ดูจริง | สั่งเป็นกลางคืนตรงๆ พร้อมแหล่งแสงที่มีเหตุผล (ตาราง section 6) นี่คือค่าเริ่มต้นของงาน AI |
| ลุคหนังเก่า ทะเลทราย หรือกลางคืนเหนือจริงที่เห็นรายละเอียดไกล | Day for night |

**สิ่งที่ทำให้เชื่อ**
- ดวงอาทิตย์ทำหน้าที่เป็นดวงจันทร์ ให้อยู่เฉียงหลังหรือด้านข้างตัวละคร และอยู่นอกเฟรม
- เลี่ยงท้องฟ้า เพราะกลางวันฟ้าสว่างกว่าพื้นมาก ถ้าต้องเห็นให้แยก grade หรือเปลี่ยนฟ้า
- เลี่ยงชุดขาว ผนังขาว และไฮไลต์จัด
- เก็บแสงบนหน้าให้พออ่านอารมณ์ได้
- หน้าต่าง โคมไฟ และไฟรถที่เปิดอยู่ช่วยยืนยันว่าเป็นกลางคืน แต่ต้องสว่างกว่ารอบข้าง

**Exposure:** วิธีดั้งเดิมคือ underexpose ราว 2 stop แต่ Simon Duggan ผู้กำกับภาพ *Furiosa* บอกว่าถ่ายสว่างขึ้นราว 2 stop แล้วกดลงตอน grade เก็บรายละเอียดเงาได้ดีกว่า สำหรับ AI ให้ gen ภาพที่ยังมีรายละเอียดเงา แล้วกดใน post ไม่ใช่สั่งให้มืดตั้งแต่แรก

```text
Plate for a day-for-night grade: a rider crosses open scrubland, seen from a slightly raised camera angled down so the horizon and sky stay out of frame. Hard sunlight from behind and to one side outlines the horse and shoulders, long shadows fall toward the camera, the face holds soft readable fill. Dark clothing, no white objects, no clipped highlights.
```

**Post:** ลด exposure และความอิ่มสี ปรับไปทางเย็นเล็กน้อย รักษาหน้าให้อ่านได้ แล้วใช้ grade เดียวกันทุกช็อต

**Continuity:** ทิศของ "ดวงจันทร์" ต้องคงที่เหมือนดวงอาทิตย์ทั่วไป เงาคมกว่ากลางคืนจริง จึงไม่ควรตัดสลับกับช็อตกลางคืนที่แสงนุ่มโดยไม่มีเหตุ

## 9. Quality gate

- Day for night: sun out of frame and behind or beside the subject; sky avoided or treated separately; no white or clipped areas; faces readable; one grade and one "moon" direction across the scene.

- Motivation: source exists or is explicitly proposed; position, color and quality do not contradict time/weather or reference. Soft lighting not confused with flat/uniform lighting. No mandatory rim/fill or arbitrary RGB light.
- Physics: shadows fall away from relevant source, contact and occlusion plausible, reflection/catchlight consistent with viewpoint and material; no unexplained double shadows, independent sun directions or moving light that is neither motivated nor camera-relative reflection.
- Continuity: source map before camera directions; check face rotation, reverse angle and 180-degree axis; preserve source state and intended contrast/color; allow visible screen-side changes. For deliberate experiential changes (dream, flicker, time jump), describe transition and preserve other scene details.
- Realistic tone: do not bury skin texture in smoothing or crush all shadows, clip all windows, add fog/rays or overwhelm skin with grade; follow requested aesthetic when deliberately high-key/low-key/abstract. Distinguish lighting from film simulation and post-processing (read optical/film library as needed).
- Atmospheric perspective: ใช้เมื่อฉากมี background ไกลจริง ไม่ยัดใส่ interior ที่ไม่มี haze. ระดับ haze สอดคล้องกับสภาพอากาศที่ระบุ. แยก atmospheric perspective จาก fog/mist effect.
- Exposure claims: use measured data only if available; otherwise mark relative/estimated/planned. If no rendered outputs, test prompt logic only. Do not promise lighting consistency in actual AI output without examining frames.

## 9. Evidence and visual references

- ARRI, [Lighting Handbook](https://www.arri.com/en/learn/lighting/lighting-handbook) and [English handbook PDF](https://www.arri.com/resource/blob/83996/409091c612f371b0c68b41d9dcb636db/arri-lighting-handbook-english-data.pdf) — source quality, practical key/fill roles, diagrams, visual setups.
- American Society of Cinematographers, [Lighting a Set with Stephen H. Burum, ASC](https://theasc.com/article/lighting-a-set/) — motivated sources, cross-keys, fill and inside/reverse coverage; [Elements of Lighting – Typical Daytime Interior](https://theasc.com/video/elements-of-lighting-typical-daytime-interior/) — Michael Goi's demonstration of color/intensity/angle/quality; [Basic Lighting Techniques – Russell Carpenter, ASC](https://theasc.com/video/mole-baby-5k-with-diffusion-russell-carpenter-asc/) — hard/soft, top/bounce/portrait demonstration.
- ASC, [Remote-Location Lighting with Jon Joffin, ASC](https://theasc.com/article/shot-craft-remote-location-lighting-with-jon-joffin-asc/) — negative fill, daylight, bounce and location examples; [A Look Back at Out of the Past](https://theasc.com/article/out-of-the-past/) — lighting style should serve scene logic.
- Definition, [Technique: Day for night](https://definitionmagazine.com/features/technique-day-for-night/) — Duggan on exposure and light direction, sky handling; B&H, [Basics of Day for Night](https://www.bhphotovideo.com/explora/node/103581) — avoid sky and white; Wikipedia, [Day for night](https://en.wikipedia.org/wiki/Day_for_night) — conventional two-stop underexposure.
- Aputure, [Capturing Authenticity on Bad Influence](https://aputure.com/en-US/case-studies/lighting-bad-influence) — book light, soft key and practicals with BTS/plots; [Videography Lighting with Tom Shaw](https://aputure.com/en-US/articles/a-guide-to-videography-lighting-with-tom-shaw) — location prep and natural source motivation. Manufacturer case studies are examples, not universal presets.
- Kalloniatis & Luu, [Psychophysics of Vision, Webvision / NCBI](https://www.ncbi.nlm.nih.gov/books/NBK11513/) — point-source illuminance and cosine relationship.
- Sekonic, [Lighting Ratios for Small Flash Photography](https://sekonic.com/classroom/lighting-ratios-for-small-flash-photography/) — illuminated/shadow side ratios; [Studio Lighting: Understanding Ratios](https://global.sekonic.com/classroom/studio-lighting-understanding-ratios/) — practical metering and examples.
- University of Tennessee Extension, [Photography Project Area Guide](https://solutions.tennessee.edu/?view_pub_pdf=1385) — split/loop/Rembrandt/butterfly with visual examples.
- Rosco, [Color Correction Filter Kit](https://emea.rosco.com/en/product/color-correction-filter-kit) — CTO, CTB, plusgreen and minusgreen.
- Academy of Motion Picture Arts and Sciences, [Spectral Similarity Index (SSI)](https://www.oscars.org/science-technology/projects/spectral-similarity-index-ssi) — limits of CCT/CRI/TLCI alone for digital cinema, reference spectral comparison.
- ARRI, [ALEXA 35 manual SUP 2.2](https://www.arri.com/resource/blob/389818/48d2bda8601cfe36f7e90df39b869e69/alexa-35-user-manual-sup-2-2-0-data.pdf) appendix — flicker and rolling-shutter considerations; [SkyPanel X technical data](https://www.arri.com/en/lighting/led-panel-lights/skypanel-x/tech-data) — model-dependent photometric data, not a universal light recipe.
