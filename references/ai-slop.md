# AI Slop — ห้ามใช้ พร้อมตัวอย่างผิดและถูก

อ่านก่อนเขียน prompt ทุกครั้ง และอ่านซ้ำก่อนส่งคลิป คำและอาการในไฟล์นี้ **ห้ามใช้** ตาม [กฎข้อ 15](core-rules.md)

## 1. Slop คืออะไร

งานที่ดูสวยแวบแรก แต่ข้างในไม่มีใครตัดสินใจอะไร นักวิจัยเรียกลักษณะแรกของ slop ว่า superficial competence คือดูเหมือนมีฝีมือแต่ขาดเนื้อหา ฝีมือ หรือเจตนาจะสื่อ และบอกด้วยว่ายังไม่มีเส้นแบ่งที่ชัด [วิจัย 1]

**คำถามตัดสิน:** เปลี่ยนตัวละคร สถานที่ และเพลงเป็นของเรื่องอื่น แล้ว prompt นี้ยังใช้ได้เหมือนเดิมไหม ถ้าได้ แปลว่ายังไม่ได้กำกับ [เสนอ]

## 2. หลักฐานหนักแค่ไหน

| ป้าย | ความหมาย |
|---|---|
| **วิจัย** | มีคนทดสอบหรือสัมภาษณ์แบบมีวิธีการ |
| **ผู้กำกับ** | ผู้กำกับหนังที่ลองทำหนัง AI จริงพูดเอง |
| **วงการ** | แพลตฟอร์มหรือข่าวรายงานปฏิกิริยาคนดู |
| **คนทำงาน** | คำแนะนำจากบล็อกหรือสตูดิโอ ไม่มีผลทดสอบ |
| **เคสจริง** | เห็นในคลิป MV ที่ทำด้วย clvr-film 2 คลิป สาเหตุเป็นการอนุมาน |
| **เสนอ** | เราตั้งเอง |

**ทำไม AI ถึงไหลไปหา slop เอง** แหล่งจีนอธิบายว่าภาพ AI ไม่ได้แย่เพราะปลอม แต่เพราะ **กลางเกินไป** หน้า ท่า และเสียงวิ่งไปหาค่าที่พบบ่อยและพลาดยากที่สุด [จีน 1] คำแนะนำเพื่อกันหน้าเพี้ยน เช่น ยิ้มน้อยๆ อยู่นิ่ง ดันกล้องช้าๆ [ชุมชน 1] ก็คือสูตรเดียวกับ slop **ความปลอดภัยของโมเดลกับความมีชีวิตสวนทางกัน** ต้องเลือกว่าช็อตไหนยอมเสี่ยง แล้ว gen หลาย take แทนการสั่งให้ปลอดภัยทุกช็อต [เสนอ]

## 3. Slop สิบสองแบบ

ชื่อในวงเล็บคือชื่อช่องที่ต้องตอบใน `project.json`

### 1) ช็อตสวยแต่ว่าง (`empty_shot`) [วิจัย 2, วิจัย 4, คนทำงาน]

นักตัดต่ออาชีพ 6 คนดูโฆษณา AI 70 ชิ้น เรื่องที่วิจารณ์มากที่สุดคือการเดินเรื่อง เช่น ช็อตที่ไม่เกี่ยวกับช็อตรอบข้าง และลำดับเหตุการณ์สลับกัน งานวิจัยเกาหลี–จีนกับคนดู 408 คนพบว่า **เรื่องต่อกันสมเหตุสมผลมีผลต่อความเชื่อถือมากกว่าคุณภาพภาพ** [วิจัย 4]

```text
❌ A beautiful woman stands in a magical garden at night, her hair flowing.
✅ She counts the lit windows across the garden, reaches the dark one, and stops counting.
```
**แก้:** บอกให้ได้ว่าตัดช็อตนี้แล้วคนดูจะไม่รู้อะไร ตอบไม่ได้ให้ตัดทิ้ง

### 2) กล้องลอย (`camera_drift`) [คนทำงาน, เคสจริง]

ดันเข้าช้าๆ ทุกช็อต หมุนรอบตัวคน หรือลื่นจนไม่มีน้ำหนัก เพราะไม่มีใครสั่งว่าทำไมต้องขยับ แหล่งจีนบอกตรงกันว่าถ้าไม่เขียนเรื่องกล้อง โมเดลจะดันเข้าช้าๆ ให้เอง [จีน 2] **จึงต้องเขียนทุกครั้งแม้จะล็อกกล้อง**

```text
❌ Slow gentle dolly push-in toward her face, gliding steadily.
✅ The camera is locked off. When she turns the key, it pushes in one step and stops at her hand.
```
**แก้:** ขยับเมื่อมีเหตุ มีจุดเริ่ม มีจุดหยุด และเห็นของใหม่ ถ้าไม่มีเหตุให้ล็อกกล้อง

### 3) แสงไม่มีต้นทาง (`sourceless_light`) [คนทำงาน]

สว่างเท่ากันทั้งภาพ หน้าใสทุกมุม ชี้โคมไม่ได้

```text
❌ Dramatic cinematic lighting with an ethereal glow.
✅ One paper lantern at knee height lights her chin and the underside of her hands. Her eyes stay in shadow until she kneels.
```
**แก้:** หนึ่งต้นแสง บอกว่าตกที่ไหน และ **ส่วนไหนมืด**

### 4) ฉากที่ไหนก็ได้ (`anywhere_place`) [คนทำงาน]

สวน ปราสาท คาเฟ่ ตรอกนีออน ที่ไม่มีอะไรของเรื่องนี้ หรือแปะของดังเข้ามาโดยไม่เกี่ยวกับเรื่อง MV เกมเรื่องหนึ่งโดนติเพราะใส่บะหมี่และพวงกุญแจยอดนิยมซ้ำๆ โดยไม่มีเหตุ [เกาหลี 1] ตรงข้ามกับซีรีส์จีนที่คนดูชม เพราะร้านดูมีคนใช้จริงและคนไม่ลอยจากฉาก [จีน 3]

```text
❌ A mysterious ancient garden with glowing lanterns and flowers.
✅ A garden gate repaired with one mismatched hinge. Jasmine has been cut back from the lock, and the petals are still on the step.
```
**แก้:** ใส่ร่องรอยการใช้งาน 1–2 อย่างที่บอกว่าใครอยู่ที่นี่ และใส่ทุกช็อตที่เห็นจุดเดิม

### 5) คนไม่มีชีวิต (`dead_people`) [เคสจริง, คนทำงาน]

จ้องนิ่ง ยิ้มค้าง ยืนเรียงหันเข้ากล้อง ทำท่าเดียวแล้วหยุด คนดูจีนบ่นซ้ำๆ ว่าตาว่างเปล่าและหน้าแข็ง [จีน 4] รวมถึงปากขยับแรงแต่ส่วนอื่นของหน้านิ่ง [จีน 1]

```text
❌ Both women stand side by side, calm unblinking eyes, serene faces, holding their gaze to the final frame.
✅ The older one is still walking when the younger one stops. The younger one starts to speak, sees her face, and shuts her mouth.
```
**แก้:** ให้คนหนึ่งทำก่อน อีกคนตอบ และยังมีอะไรขยับตอนตัด ([scene design](directing/scene-design.md)) คนนิ่งไม่ใช่ slop ถ้านิ่งเพราะมีเหตุและโลกรอบตัวยังเคลื่อน เช่น เธอไม่ขยับขณะไฟท้ายรถไฟเลื่อนห่างไป

### 6) ผิวและวัสดุพลาสติก (`plastic`) [คนทำงาน, เคสจริง]

```text
❌ Flawless smooth youthful skin, perfect hair, pristine white dress.
✅ Damp hair sticks to one temple. The hem of the white dress is grey from the wet steps. Pores show where the lantern hits her cheek.
```
**แก้:** บอกว่าของชิ้นนั้นผ่านอะไรมา เฉพาะที่ขนาดภาพมองเห็น ไม่ใช่สั่ง pores ในภาพกว้าง

### 7) ของเปลี่ยนเอง (`morph`) [วิจัย 2, วิจัย 3, เคสจริง]

ประตูเปลี่ยนลาย ฮู้ดขึ้นเอง หน้าเปลี่ยน แสงคนละเวลา งานวิจัยพบว่าความผิดพวกนี้มักดูปกติในช็อตเดียว แต่โผล่ตอนเอามาต่อกัน [วิจัย 3] MV ของเกมหนึ่งถูกคนดูจับผิดเรื่องตัวประกอบซ้ำ ป้ายอ่านไม่ออก และหน้าที่เปลี่ยนระหว่างช็อต [ข่าว]

```text
❌ แนบภาพฮู้ดขึ้น แต่ไม่ได้เขียนสภาพฮู้ด / ใช้ภาพตัวละครแทนภาพประตู
✅ The gate is closed. Her hood is down. + ภาพประตูและภาพฮู้ดลงคนละไฟล์
```
**แก้:** หนึ่งภาพหนึ่งหน้าที่ และเขียนสภาพทุกคลิป

### 8) เหมือนกันหมด (`sameness`) [วิจัย 2, เสนอ]

ทุกช็อตยาวเท่ากัน ขนาดภาพเดิม ทุกอย่างเบาและช้าเท่ากัน นักตัดต่อติโฆษณาที่ 4 คัตใน 3 วินาทีใช้เฟรมแบบเดียวกันหมด

```text
❌ She softly turns, gently lifts her hand, a subtle faint smile, slow delicate movement.
✅ She turns too fast, and the lamp swings. Then nothing for two breaths. Then one finger touches the glass.
```
**แก้:** สลับเร็วกับช้า สั้นกับยาว ใน prompt เดียวต้องมีอย่างน้อยหนึ่งจังหวะที่ไม่นุ่มนวล

**เคสจริง:** prompt สองคลิปที่ภาพออกมาแข็ง มีคำกลุ่ม soft, gentle, slow, subtle 21 คำใน 10 วินาที และ 21 คำใน 7 วินาที

### 9) หน้าโหล (`stock_face`) [วงการ, จีน 1]

ตาโต จมูกโด่ง คางแหลม ผิวเรียบ ทุกคนหน้าเดียวกัน ต่างแค่ทรงผมกับชุด ในจีนเป็นเรื่องใหญ่จนแพลตฟอร์มซีรีส์สั้น Hongguo ออกประกาศปี 2026 ให้ตัวละครหลักแยกออกจากกันได้ชัด และเริ่มกวาดหน้า AI ที่ใช้ซ้ำ [จีน 5]

```text
❌ A beautiful young woman with big sparkling eyes, a high nose and a pointed chin.
✅ She has one eyelid heavier than the other, a mole under it, and a habit of biting the inside of her cheek.
```
**แก้:** ตัวละครทุกคนมีจุดจำที่ไม่ใช่เสื้อผ้าหรือทรงผมอย่างน้อยหนึ่งอย่าง ลองทำให้ทุกคนผมเหมือนกันในหัว ถ้าแยกไม่ออก ต้องออกแบบหน้าใหม่ ใส่วลีนั้นใน `marks`

### 10) คัตตาย (`dead_cut`) [ผู้กำกับ, วิจัย 4]

ภาพสวยเรียงต่อกันเหมือนสไลด์ คนดูจีนเรียก "PPT" [จีน 6] คิมซองซู ผู้กำกับ *12.12: The Day* เล่าว่าเอาภาพ AI สวยๆ สิบภาพมาต่อกันแล้วยังไม่เป็นหนัง เพราะหนังอยู่ **ระหว่างคัต** คือแรงที่เกิดตอนช็อตหนึ่งชนกับอีกช็อต [เกาหลี 2]

```text
❌ Shot 1: she stands by the gate. Shot 2: she walks in the garden. Shot 3: close-up of her face.
✅ Shot 1: she hears a key turn and looks down. Shot 2: her own hand is on the lock, and it is not moving.
```
**แก้:** ทุกคัตตอบได้ว่าต่อจากช็อตก่อนด้วยอะไร ใส่ใน `shots[].cut` เลือกแบบได้จาก [แบบช็อต](directing/shot-patterns.md)

| `pick` | ช็อตก่อนส่งอะไรมา |
|---|---|
| `action` | ท่าที่เริ่มแล้วไปจบในช็อตใหม่ |
| `look` | คนมองออกไป แล้วเห็นสิ่งที่มอง |
| `sound` | เสียงมาก่อนภาพ |
| `contrast` | เปลี่ยนขนาด ความเร็ว หรืออารมณ์ให้ชนกันโดยตั้งใจ |
| `answer` | ช็อตก่อนทิ้งคำถาม ช็อตนี้ตอบหรือทำให้สงสัยขึ้น |
| `time` | เวลากระโดด และเห็นว่าอะไรเปลี่ยน |

### 11) ภาพแบน (`flat_space`) [คนทำงานจีน]

คนเหมือนถูกตัดแปะบนฉาก เพราะไม่มีอะไรอยู่ระหว่างกล้องกับคน แหล่งจีนเสนอให้ถามก่อนเขียนว่า **กล้องแอบอยู่หลังอะไร** [จีน 7]

```text
❌ A woman in front of a garden, blurred background.
✅ Seen past the edge of a wet stone pillar that covers a third of the frame. She is on the path; behind her the lamp smoke drifts across the arch.
```
**แก้:** มีอย่างน้อยสองระยะที่บอกได้ว่าอยู่ตรงไหน ใช้เมื่อช่วยเล่าเรื่อง ไม่ใช่เอาของเบลอมาบังทุกช็อต

### 12) เสียงสุญญากาศ (`vacuum_sound`) [คนทำงาน, จีน 1]

ไม่มีเสียงเท้า ผ้า ประตู คนเลยเหมือนลอย หรือใช้เพลงกลบทั้งเรื่อง

```text
❌ Ambient sound, atmospheric.
✅ Her heel scrapes wet stone. The latch clicks once and the chain keeps swinging against the bar.
```
**แก้:** ช็อตละอย่างน้อยหนึ่งเสียงที่เกิดจากสิ่งที่เห็น MV ก็ต้องจดไว้ทำ foley ใน post แม้ใช้เพลง master

## 4. คำต้องห้าม

ด่านตรวจนอกบทพูด เจอคือ FAIL

| กลุ่ม | ตัวอย่างคำ | เขียนแทนด้วย |
|---|---|---|
| คำชมลอยๆ | stunning, beautiful, breathtaking, ethereal, magical, epic, flawless, perfect, pristine | สิ่งที่ทำให้มันสวย เช่น วัสดุ แสง ร่องรอย |
| อารมณ์ที่กล้องไม่เห็น | serene, mysterious, knowing smile, disarming, quiet authority, calm eyes, emotional | การกระทำ เช่น `she lets the other woman finish, then answers a different question` |
| แสงไม่มีต้นทาง | cinematic lighting, dramatic lighting, volumetric fog, god rays, ethereal glow | ต้นแสง ทิศ จุดที่ตก จุดที่มืด |
| กล้องลอย | floating camera, ultra-smooth, sweeping shot, drone-like | จุดยืน เหตุที่ขยับ จุดหยุด |
| หน้าโหล | big sparkling eyes, high nose, pointed chin, sharp jawline, doll-like, idol-like | จุดจำที่มีคนเดียว เช่น ไฝ แผล เปลือกตาไม่เท่ากัน |
| คนค้าง | unblinking, hold her gaze, to the final frame, motionless | สิ่งที่ยังขยับตอนตัด |
| ผิวพลาสติก | smooth skin, flawless face, softened skin texture | เนื้อผิวเท่าที่ขนาดภาพเห็น |
| เบาไปหมด | soft, gentle, slow, subtle, delicate, quiet รวมกันเกิน 1 คำต่อวินาที (ยอมให้ 4 คำเสมอ) | ตัดออก เหลือเฉพาะจุดที่ต้องเบาจริง |

**ลบคำอย่างเดียวไม่พอ** ถ้าลบ `stunning` แล้วไม่ใส่สิ่งที่กล้องเห็นแทน ยังเป็น slop ส่วนคำพ้องที่ไม่อยู่ในตารางแต่ทำหน้าที่เดียวกัน ก็ห้ามเหมือนกัน

## 5. ตัวอย่างเต็ม

**❌ Slop** แต่ละคำดูดี แต่ไม่มีใครทำอะไร
```text
A mysterious woman holds an unhurried disarming gaze behind iron bars, calm unblinking eyes, a delicate knowing smile lingering softly. Another woman walks calmly out and halts beside her in quiet authority. Slow restrained push-in, moonlight, softened skin texture. Both hold their gaze to the final frame.
```

**✅ กำกับแล้ว** เหตุการณ์เดียวกัน
```text
Close-up at eye-level from outside the closed gate, an arm's length from the bars. The camera is locked off. The pillar lantern lights one side of her face; the other side is dark. She is smiling at someone outside, her fingers hooked around a bar. A heel strikes stone behind her. The smile goes before she turns. Her hand comes off the bar and wipes itself on her skirt.
Cut to a medium-wide from a low angle outside the bars. Focus shifts past her to an older woman already halfway down the wet path, walking at her own pace. The first woman steps out of her way before being asked. The satin over the older woman's shoulder is still swinging at the cut.
```

**ต่างกันตรงไหน:** มีเสียงเป็นเหตุ มีคนกลัว มีคนที่ไม่ต้องสั่ง แสงมีที่มา กล้องขยับโฟกัสเพราะมีของใหม่ และไม่มีคำบอกอารมณ์เลย

ตัวอย่างเป็น prompt ที่เสนอ **ยังไม่ได้ gen เทียบกัน** ห้ามลอกประโยคไปใช้ซ้ำ ใช้ดูวิธีคิดเท่านั้น

## 6. เช็กคลิปที่ gen แล้ว

ขั้นตอนเต็ม: [prompt-slop-check](../skills/prompt-slop-check/SKILL.md) ก่อน gen และ [video-slop-check](../skills/video-slop-check/SKILL.md) ก่อนตัดต่อ

ดูคลิปโดย **ไม่เปิด prompt** รอบแรกเปิดเสียง รอบสองปิดเสียง รอบสามหยุดดูทีละช็อต แล้วใส่คำตอบครบ 12 ข้อ ถ้าฟังเสียงไม่ได้ ให้เขียนตรงๆ ใน `vacuum_sound` ว่ายังไม่ได้ฟัง แล้วบอก user

```json
"slop": {
  "empty_shot": {"found": false, "saw": "00:02 เห็นว่ามีคนรออยู่หลังประตูก่อนเธอถึง"},
  "camera_drift": {"found": true, "saw": "00:06-00:10 ดันเข้าหน้าเฉยๆ ไม่ได้เห็นอะไรเพิ่ม"}
}
```

- `saw` ต้องบอกเวลาและสิ่งที่เห็นจริง ห้ามตอบซ้ำกันทุกข้อ
- เจอข้อเดียวคือ FAIL แก้ prompt หรือภาพนิ่งก่อน ห้าม gen ซ้ำด้วยความหวัง
- ถ้าทำได้ ให้คนหรือ AI อีกตัวที่ไม่ได้เขียน prompt เป็นคนตอบ

## Quality gate

- [ ] ไม่มีคำในหัวข้อ 4 และไม่มีคำพ้องที่ทำหน้าที่เดียวกัน
- [ ] ผ่านคำถามตัดสินในหัวข้อ 1 ทุกช็อต
- [ ] คลิปที่ gen แล้วตอบครบ 12 ข้อ พร้อมเวลา
- [ ] ไม่ได้บอก user ว่า "ไม่ slop" เพียงเพราะด่านผ่าน ด่านรู้จักแค่คำในรายการ ส่วนภาพต้องดูด้วยตา

## Sources

ตรวจเมื่อ 2026-12-25 แหล่งจีนและเกาหลีอ่านผ่านการแปล

- **[วิจัย 1]** Kommers และคณะ, [Why Slop Matters](https://arxiv.org/pdf/2601.06060), ACM AI Letters 2026: นิยามและลักษณะร่วมของ slop (ผู้เขียนมองว่า slop มีคุณค่าบางด้านด้วย)
- **[วิจัย 2]** [How Do Professional Editors Evaluate the Editing Quality of AI-Generated Cinematic Video Ads?](https://arxiv.org/html/2608.24329): นักตัดต่อ 6 คน โฆษณา 70 ชิ้น เป็นโฆษณา ไม่ใช่ MV
- **[วิจัย 3]** [PersonaShot](https://arxiv.org/pdf/2608.16717): ความต่อเนื่องของคนและสิ่งของข้ามช็อต อ่านเฉพาะส่วนวิเคราะห์ความผิดพลาด
- **[วิจัย 4]** งานใน Frontiers in Psychology (มีนาคม 2026) ผู้ร่วมทดลอง 408 คน อ่านจาก [บทความ designdb](https://designdb.com/?act=view&bbsno=1861&menuno=1434&siteno=15) ที่สรุปไว้ **ยังไม่ได้อ่านตัวงานวิจัยเอง**
- **[ข่าว]** [Dexerto](https://www.dexerto.com/gaming/stellar-blade-fans-dumbfounded-by-ai-slop-music-video-for-blood-rain-3393628/): สิ่งที่คนดูจับผิดใน MV ที่ทำด้วย AI
- **[คนทำงาน]** [ScreenWeaver](https://www.screenweaver.ai/academy/courses/ai-filmmaking-course/ai-slop-vs-ai-cinema-five-signatures), [Flick](https://flick.art/blog/how-to-make-realistic-ai-videos), [8Frame](https://www.8frame.co/blog/why-ai-video-looks-fake) (ประกาศเองว่าหลายข้อไม่เคยวัด), [Elser](https://www.elser.ai/blog/how-to-make-ai-videos-look-more-cinematic-and-less-ai-generated), [VideosPrompt](https://videosprompt.org/blogs/ai-video-prompts-that-dont-look-like-ai)

**จีน**
- **[จีน 1]** [什么值得买: AI漫剧的塑料感，不是假，是太平均](https://post.smzdm.com/p/ak83mg68/)
- **[จีน 2]** [百度云: 去掉AI视频「AI味」的10个实用技巧](https://cloud.baidu.com/article/11466554) (อ่านบางส่วน)
- **[จีน 3]** [新浪: ความเห็นคนดูต่อ 《卿本红尘》](https://k.sina.cn/article_7879776328_1d5abd84806802lyo1.html) (อ่านบางส่วน)
- **[จีน 4]** [新华网: "AI脸"惹人厌责任不在AI](http://www.news.cn/tech/20260820/0ad9b27ad4bd4df58dcfce81f666677d/c.html) (อ่านบางส่วน)
- **[จีน 5]** [ประกาศของ 红果短剧 เรื่องตัวละครในซีรีส์ AI](https://www.yzwb.net/news/wy/202607/t20260726_376159.html) บางเว็บอ้างเกณฑ์หน้าเหมือนเกิน 65% แต่ [อีกแหล่ง](https://www.byerisk.com/blog/hongguo-ai-drama-character-creation-rules) บอกว่าประกาศไม่มีตัวเลขนี้ เราจึงไม่ใช้
- **[จีน 6]** [界面新闻: AI短剧 看起来很美，拍起来很难](https://www.jiemian.com/article/12792896.html) (2025 เครื่องมือเปลี่ยนไปมากแล้ว)
- **[จีน 7]** [找到AI: 从"一眼假"到"电影感"](https://zhaod.com/2026/06/08/%E3%80%90%E6%8F%90%E7%A4%BA%E8%AF%8D%E7%AC%AC9%E8%8A%82%E3%80%91%E4%BB%8E%E4%B8%80%E7%9C%BC%E5%81%87%E5%88%B0%E7%94%B5%E5%BD%B1%E6%84%9F/) (อ่านได้เฉพาะส่วนที่ผลค้นหาแสดง)

**เกาหลีใต้**
- **[เกาหลี 1]** [designdb: ข้อถกเถียง AI slop ของ MV Stellar Blade](https://designdb.com/?act=view&bbsno=1861&menuno=1434&siteno=15)
- **[เกาหลี 2]** [아시아경제: AI가 아직 못 채우는 컷과 컷 사이](https://view.asiae.co.kr/article/2026101223190962225) ผู้กำกับ Kim Sung-soo

**ชุมชนและคนทำงานอื่น**
- **[ชุมชน 1]** [Imageat](https://imageat.com/blog/how-to-stop-faces-changing-in-ai-videos) เป็นคำแนะนำเพื่อกันหน้าเปลี่ยน ไม่ใช่ตัวอย่างที่ควรทำตามเรื่องการแสดง
- [Rend](https://rend.ai/blog/make-ai-videos-not-look-like-ai) (ไม่มีผลทดสอบ และขายเครื่องมือตัดต่อ)
- ยังเข้าอ่านกระทู้ตรงๆ ใน Weibo, theqoo และ Reddit ไม่ได้

- ความเห็นที่ขัดกัน: บางแหล่งแนะนำ slow push-in ว่าดู cinematic เราจึงไม่ได้ห้าม push-in แต่ห้ามใช้โดยไม่มีเหตุและห้ามใช้ซ้ำ
