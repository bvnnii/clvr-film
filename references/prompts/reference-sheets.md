# Reference Sheets — ภาพอ้างอิงตัวละคร สถานที่ พร็อพ และโทนสี

ใช้สร้างภาพนิ่งชุดอ้างอิงก่อน gen วิดีโอ เพื่อให้หน้า ชุด ฉาก และของสำคัญตรงกันทุกช็อต ข้อมูลต้นทางมาจาก [character bible](../screenwriting/character-bible.md) และ [location & prop bible](../screenwriting/location-prop-bible.md)

Template ในไฟล์นี้เป็นรูปแบบที่เสนอ ยังไม่ได้ทดสอบกับทุกโมเดล

## 1. เลือกชุดภาพ

| ต้องล็อกอะไร | ชุดเริ่มต้น | เพิ่มเมื่อ |
|---|---|---|
| ตัวละคร | หน้าตรง + turnaround 4 มุม | มีหลายชุด หรือมีช็อต close-up สำคัญ |
| สถานที่ | ภาพกว้าง 1 + มุมกลับ 1 | ใช้หลายมุมหรือหลายซีน |
| พร็อพ | 3–4 มุม พื้นหลังเรียบ | พร็อพเปลี่ยนสภาพ เช่น แก้วแตก |
| Look (โทนสี) | ภาพนิ่ง 1 ภาพจากฉากจริง ดู [Look](#look-ภาพโทนสี) | กลางวันกับกลางคืนใช้ look ต่างกัน |

ใช้ภาพน้อยแต่ตรงกัน ดีกว่าเยอะแล้วขัดกัน หนึ่งภาพมีหนึ่งหน้าที่

## 2. ลำดับงาน

1. สร้าง **ภาพต้นแบบภาพเดียว** แล้วให้ user อนุมัติ
2. ใช้ภาพต้นแบบเป็น reference สร้างมุมอื่น ไม่เริ่มจากข้อความใหม่ทุกครั้ง
3. ตรวจ `defining_visual_trait` ว่าอยู่ครบและอยู่ถูกข้าง
4. ตัดเป็นภาพเดี่ยวถ้าโมเดลอ่านแผ่นรวมไม่ดี
5. ตั้งชื่อและเวอร์ชัน เช่น `mali_v02_front` แล้วบันทึกใน `reference_images`

## 3. Prompt templates

### Character: ภาพต้นแบบ
```text
Neutral reference photograph of [age range, build, face shape, skin tone, hair]. [Defining visual trait, on the character's own left or right]. Wearing [exact garments, material, color, fastening]. Standing upright, arms relaxed, neutral expression, looking at the camera. Full body with feet visible, camera at chest height. Plain light-gray background, soft even light, accurate skin and fabric color. No props, no text.
```

### Character: turnaround 4 มุม
```text
Four-panel character reference sheet of the same person from the supplied image: front, three-quarter, side profile, back. Same height, same scale and same neutral standing pose in every panel. Identical face, hairstyle, wardrobe and [defining visual trait]. Plain light-gray background, soft even light. No labels, no extra people.
```

### Character: expression
```text
Four head-and-shoulders photographs of the same person from the supplied image, same camera, same light: neutral; [specific visible expression]; [specific visible expression]; [specific visible expression]. Identity, hair and wardrobe unchanged. Plain background.
```
บรรยายกล้ามเนื้อที่เห็น เช่น `lips pressed together, eyes lowered` ไม่ใช่ `sad`

### Location: ภาพหลัก
```text
Wide photograph of [location], empty of people. Camera at [height] beside [landmark], looking toward [landmark]. [Fixed landmarks and their positions relative to each other]. [Floor, wall and furniture materials]. Light enters from [world-space source], [time and weather]. Straight vertical lines, deep focus, all main landmarks readable.
```

### Location: มุมกลับ
```text
The same empty location as the supplied image, photographed from beside [opposite landmark] looking back toward [first camera position]. Preserve [landmark list], their distances and materials. The light source stays at [world-space position]. Newly visible area: [approved details].
```
พื้นที่ที่ไม่เคยเห็นในภาพแรกต้องติดป้าย `proposed` และให้ user ยืนยัน ห้ามใช้ภาพ mirror แทนมุมกลับ

### Prop: 3–4 มุม
```text
Reference photographs of one [prop]: front, three-quarter, side, and [detail or underside]. [Dimensions relative to a hand], [material], [color], [distinctive mark and its exact position]. Same object and scale in every view. Plain background, soft even light, no hands, no added text.
```

### ภาพร่างสำหรับ storyboard

ใช้ตอนวางแผน ก่อนเขียน prompt วิดีโอ ให้ user เห็นว่าเรื่องเล่าอย่างไร **ภาพร่างไม่ใช่ภาพจริง** หน้า มือ และชุดเพี้ยนได้ แต่ฉาก มุม ระยะ และสิ่งที่กำลังเกิดต้องอ่านออก

ทำซีนละ 1 แผ่น แล้วตัดเป็นช่อง ประหยัดกว่าทำทีละภาพ และคนกับฉากมีโอกาสเข้าชุดกันมากกว่า [เสนอ ยังไม่ได้ทดสอบเทียบ]

```text
A storyboard sheet of [N] film frames in a [rows x columns] grid, thin black gaps, every frame [16:9]. The same [people] and the same [place] in all frames. Every frame is photographed from a different camera position, so the background changes each time.
Frame 1: [size, where the camera stands]. [Who is caught halfway through what, which foot, hip or hand carries the weight].
Frame 2: ...
Light: [source]. No text, numbers, arrows or labels.
```

- ใส่ใน `shots[].draft` เป็น `{"file": "S03-sheet.png", "box": [0, 0, 0.5, 0.5]}` ชื่อช็อต เวลา และคำอธิบายให้ `storyboard.py` ใส่เอง อย่าให้โมเดลภาพเขียนตัวหนังสือ
- ทำเครื่องหมาย `"key": true` ให้ภาพจำของซีน 1 ช็อต ถ้าทั้งซีนไม่มีภาพไหนน่าจำ ให้กลับไปแก้ซีน
- `reveals` เขียนไม่เกิน 1 บรรทัด บอกสิ่งที่เห็น ไม่ใช่ความหมาย
- ทดสอบก่อนส่ง: ปิดข้อความทั้งหมด ดูภาพเรียงกันแล้วยังเล่าเรื่องได้
- **ห้ามใช้แผ่น storyboard เป็นภาพตั้งต้นของวิดีโอ** ภาพร่างที่ user ชอบให้ใช้เป็นแนวองค์ประกอบ แล้วทำ keyframe จริงตามหัวข้อถัดไป

### Keyframe ภาพนิ่งของช็อต

หนึ่งภาพต่อหนึ่งช็อต เป็น**วินาทีที่กำลังเกิดเรื่อง** ไม่ใช่ท่าก่อนเริ่ม ทำ 3–5 แบบ ให้ user เลือกหนึ่ง

**1. ทำฉากเปล่าของมุมนั้นก่อน** เปลี่ยนตำแหน่งกล้องเมื่อไร ทำใหม่ทุกครั้ง

```text
The same place as the supplied image, empty of people, photographed from a different position: [where the camera stands, height, which way it points]. From here [landmark A] is close and cut by the frame edge, [landmark B] is behind it, and [what the first image showed] is out of frame. Keep the materials and layout. Do not reuse the framing of the supplied image.
```

ถ้าแนบภาพสถานที่ภาพเดิมกับทุกช็อต โมเดลมักลอกมาเป็นฉากหลังทั้งแผ่นแล้ววางคนทับ คนจะลอย และมุมกล้องไม่เปลี่ยนเลย (**เคสจริง 2026-12-26:** 21 จาก 54 ช็อตใช้ฉากหลังแค่ 5 ภาพ) ช็อตใกล้ที่เห็นฉากน้อย ใช้พื้นหลังเบลอหรือผิววัสดุของที่นั้นแทนได้

**2. ใส่คนลงในฉากเปล่าของมุมนั้น** แผ่นตัวละครคุมหน้าและชุดเท่านั้น


```text
[Photographic genre, e.g. film still of a night scene]. [Viewpoint: where the camera stands and how far], [shot size], [angle].
[Setting and landmarks]. [Who is where, caught halfway through what, what each hand is touching, where each person looks].
[Each body first: which foot, hip or hand carries the weight, what it is pulling toward or away from]. [Only then, if needed, what the face does because of it].
Take only face, hair and clothes from the character sheets, not their upright studio pose or blank expression.
[One named light source, what it hits, what stays dark, where highlights lose detail].
[Material and skin texture visible at this distance only].
```

ตรวจตามลำดับนี้ **ตกข้อไหนทำใหม่ ห้ามจดเป็นข้อติแล้วปล่อยผ่าน** นิ้ว แหวน และชุดตรวจทีหลังสุด:

- [ ] **วางทุกภาพของซีนเรียงกันในแผ่นเดียว** ฉากหลังต่างกันตามมุมที่สั่ง ดูพระจันทร์ โคม และเสา ถ้าอยู่จุดเดิมแปลว่ามุมไม่เปลี่ยน
- [ ] ปิดชื่อซีนแล้วยังบอกได้ว่ากำลังเกิดอะไร
- [ ] ปิดภาพแล้วยังนึกออกหนึ่งอย่าง
- [ ] หน้าของแต่ละคนต่างกัน และมาจากสิ่งที่ร่างกายกำลังทำ ไม่ใช่หน้าว่างปากเผยอ
- [ ] ทุกคนกำลังทำอะไรอยู่ มือแตะของจริง น้ำหนักตัวลงที่เท้าหรือสิ่งที่พิง ไม่ใช่สองเท้าเท่ากันแขนห้อย
- [ ] ไม่ยืนเรียงแถวหันเข้ากล้อง และไม่มีใครมองเลนส์โดยไม่ตั้งใจ
- [ ] ชี้ได้ว่าแสงมาจากไหน และมีส่วนที่มืดจริง
- [ ] มุมและขนาดภาพตรงกับที่เลือกใน `shots`
- [ ] ฉากหลังตรงกับภาพสถานที่ ไม่ใช่ที่ไหนก็ได้
- [ ] วางเรียงกับ keyframe ช็อตก่อนและหลังแล้วต่อกัน

ใช้กับวิดีโอ: `Opens on @Image3.` แล้วบรรยายเฉพาะสิ่งที่ขยับ ภาพมืดต้องใช้ keyframe เพราะ Muse Video 2.0 มักเติมแสงให้ฉากมืด ([คู่มือ Muse](https://dev.meta.ai/docs/skills/muse-video-2-guide.md)) แนวโครงภาพมาจาก [Meta image guide](https://dev.meta.ai/docs/skills/image-generation) รายการตรวจเป็นข้อเสนอของเรา

### Look: ภาพโทนสี

ใช้คุมสี contrast และความนุ่มของไฮไลต์ให้ตรงกันทุกช็อต **ไม่ใช้คุมหน้า ชุด หรือผังฉาก**

เลือกที่มาอย่างใดอย่างหนึ่ง:

1. **ช็อตของเราที่อนุมัติแล้ว** ดีที่สุด เพราะสีผิว ชุด และฉากเป็นของเรื่องจริง
2. **สร้างใหม่** จากภาพสถานที่ ด้วย template ด้านล่าง
3. **ภาพจากงานอื่น** ใช้วิเคราะห์สีตาม [palette extraction](../color/palette-extraction.md) แล้วสร้างภาพของเราเอง ไม่ส่งเข้าโมเดลตรงๆ เพราะหน้า ฉาก และองค์ประกอบอาจติดมา

```text
The same location as the supplied image, empty of people, same camera position. Light from [world-space source], [time and weather]. Shadows: [hue and depth, still readable]. Midtones: [environment color and saturation]. Highlights: [tint and softness]. Contrast: [low / moderate / high]. Preserve the original color of [locked props and materials]. No text, no color chart.
```

- เก็บค่าสีจากภาพที่อนุมัติไว้ใน color bible ด้วย `scripts/extract_palette.py` เพื่อใช้**ตรวจ**ช็อตถัดไป
- **แถบสีหรือ swatch ไว้ให้คนดู ไม่ใช่ให้โมเดล** เพราะอาจถูกวาดลงในวิดีโอ
- ฉากหรือเวลาเปลี่ยน ให้ทำ look ใหม่จากภาพเดิม ไม่เริ่มจากศูนย์

## 4. ส่งต่อให้โมเดลวิดีโอ

- ใช้ label ตาม adapter ของโมเดล เช่น Kling `@Image1`, FLUX 3.1 `image 1`, Grok `<IMAGE_0>`
- บอกสิ่งที่ห้ามติดมา เช่น พื้นหลังสีเทาและท่ายืนตรง
- **แยกหน้าที่เป็น 4 ภาพ** เมื่อโมเดลรับได้:

  | ภาพ | คุม | ห้ามคุม |
  |---|---|---|
  | หน้า (close-up) | ใบหน้า ผม จุดสังเกต | ชุด พื้นหลัง สีของช็อต |
  | เต็มตัว | ชุด รูปร่าง สัดส่วน | ท่า พื้นหลัง |
  | สถานที่ | ผัง landmark วัสดุ | ตัวละคร |
  | Look | สี contrast ไฮไลต์ | คน ชุด ผังฉาก องค์ประกอบภาพ |

  ```text
  [Image 1] is her face and hair only. [Image 2] is her wardrobe and body proportions only. [Image 3] is the room layout and materials. [Image 4] is a color reference only: take its shadow tint, contrast and highlight softness, not its objects, layout or framing. Keep her natural skin tone and the original wardrobe colors.
  ```
- **ช่องไม่พอ (เสนอ):** ตัดภาพ look ก่อน แล้วเขียนสีเป็นข้อความแทน เก็บหน้าไว้หลังสุด
- **ภาพขัดกัน:** ถ้าภาพสถานที่กับ look มีทิศแสงหรือเวลาต่างกัน ให้แก้ภาพก่อน ไม่ให้โมเดลเลือกเอง
- **แผ่น storyboard:** อย่าใส่ timecode บนภาพ เพราะอาจติดมาในวิดีโอ ให้บอกเวลาใน prompt และบอกว่าแผ่นไหนคุมหน้า แผ่นไหนคุมลำดับกับท่า ([awesome-seedance](https://github.com/LearnPrompt/awesome-seedance/blob/main/docs/templates/en/storyboard-grid-to-video.md), CC BY 4.0)
- แผ่น turnaround คือตัวตนหลายมุม **ไม่ใช่ลำดับช็อต** ต้องบอกถ้าโมเดลอาจอ่านเป็น storyboard
- โมเดลที่ไม่รับ reference เช่น LTX ให้สร้าง start frame ต่อช็อตจากชุดนี้แทน
- ภาพคนจริงและเสียงจริงต้องได้รับอนุญาต

## 5. Quality gate

- [ ] ทุกภาพเป็นคน สถานที่ หรือของชิ้นเดียวกันจริง ไม่ใช่แค่คล้าย
- [ ] จุดสังเกตอยู่ข้างเดิมของตัวละคร ไม่สลับซ้ายขวา
- [ ] ชุด สี วัสดุ และขนาดตรงกับ bible
- [ ] มุมกลับของสถานที่รักษา landmark และทิศแสง
- [ ] รายละเอียดที่แต่งเพิ่มติดป้าย `proposed`
- [ ] หนึ่งภาพมีหนึ่งหน้าที่ และมีเวอร์ชัน
- [ ] ภาพ look ไม่มีคน ข้อความ หรือแถบสี เว้นแต่ใช้ช็อตที่อนุมัติแล้ว และ prompt บอกว่าใช้เฉพาะสี
- [ ] ผิวและสีชุดของตัวละครไม่ถูกย้อมตาม look

## Sources

- [BFL — omni reference prompting](https://docs.bfl.ml/guides/prompting_video_omni_reference.md) — 4-panel turnaround, 3–4 มุมสำหรับสินค้า, หนึ่งคนต่อหนึ่งภาพ
- [Kling 4.0 User Guide](https://kling.ai/quickstart/kling-4-model-user-guide) — กำหนดหน้าที่ให้ทุก asset
- [Gemini API — Omni Flash](https://aistudio.google.com/docs/omni) — จำนวนภาพต่อหนึ่งตัวละคร
- การแยกภาพหน้า เต็มตัว ฉาก และสี: แนวคิดจากโพสต์ภาษาเกาหลีที่ผู้ใช้ส่งมาเป็นข้อความ (ไม่มี URL); template และตารางเขียนใหม่ เป็นข้อเสนอที่ยังไม่ได้ทดสอบ
