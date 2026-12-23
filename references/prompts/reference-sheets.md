# Reference Sheets — ภาพอ้างอิงตัวละคร สถานที่ และพร็อพ

ใช้สร้างภาพนิ่งชุดอ้างอิงก่อน gen วิดีโอ เพื่อให้หน้า ชุด ฉาก และของสำคัญตรงกันทุกช็อต ข้อมูลต้นทางมาจาก [character bible](../screenwriting/character-bible.md) และ [location & prop bible](../screenwriting/location-prop-bible.md)

Template ในไฟล์นี้เป็นรูปแบบที่เสนอ ยังไม่ได้ทดสอบกับทุกโมเดล

## 1. เลือกชุดภาพ

| ต้องล็อกอะไร | ชุดเริ่มต้น | เพิ่มเมื่อ |
|---|---|---|
| ตัวละคร | หน้าตรง + turnaround 4 มุม | มีหลายชุด หรือมีช็อต close-up สำคัญ |
| สถานที่ | ภาพกว้าง 1 + มุมกลับ 1 | ใช้หลายมุมหรือหลายซีน |
| พร็อพ | 3–4 มุม พื้นหลังเรียบ | พร็อพเปลี่ยนสภาพ เช่น แก้วแตก |
| Look | ภาพนิ่ง 1 ภาพจากฉากจริง | กลางวันกับกลางคืนใช้ look ต่างกัน |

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

## 4. ส่งต่อให้โมเดลวิดีโอ

- ใช้ label ตาม adapter ของโมเดล เช่น Kling `@Image1`, FLUX 3.1 `image 1`, Grok `<IMAGE_0>`
- บอกสิ่งที่ห้ามติดมา เช่น พื้นหลังสีเทาและท่ายืนตรง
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

## Sources

- [BFL — omni reference prompting](https://docs.bfl.ml/guides/prompting_video_omni_reference.md) — 4-panel turnaround, 3–4 มุมสำหรับสินค้า, หนึ่งคนต่อหนึ่งภาพ
- [Kling 4.0 User Guide](https://kling.ai/quickstart/kling-4-model-user-guide) — กำหนดหน้าที่ให้ทุก asset
- [Gemini API — Omni Flash](https://aistudio.google.com/docs/omni) — จำนวนภาพต่อหนึ่งตัวละคร
