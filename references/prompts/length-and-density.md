# Prompt Length & Density — ละเอียดแค่ไหน และแน่นแค่ไหน

ใช้ทุกครั้งที่ส่ง shot prompt แยกสองเรื่องออกจากกัน:

- **ความละเอียด (detail)** คือบอกสิ่งที่อยู่ในช็อตให้ชัดแค่ไหน ยิ่งชัดยิ่งคุมได้
- **ความแน่น (density)** คือให้เกิดกี่อย่างในเวลาที่มี แน่นเกินไปโมเดลจะตัดทิ้งเอง

**ละเอียดได้เต็มที่ แต่ห้ามแน่นเกินเวลา**

ตรวจแหล่ง 2026-12-24 ตัวเลขที่ติดป้าย "เสนอ" เป็นจุดเริ่มต้น ยังไม่ได้ทดสอบเปรียบเทียบ

## 1. โหมด

| โหมด | ใช้เมื่อ | จุดเริ่มต้น (เสนอ) |
|---|---|---|
| **Detailed (ค่าเริ่มต้น)** | ทุกงาน ถ้า user ไม่ได้สั่งเป็นอื่น | ช็อตเดียว 150–350 คำ; หลายช็อต ใช้ส่วนกลาง 100–200 คำ บวกช็อตละ 80–150 คำ |
| **Compact** | user ขอแบบสั้น, เพดานโมเดลต่ำ, หรือทดสอบไอเดียเร็วๆ | ช็อตเดียว 60–120 คำ |

- ไม่ต้องถามว่าจะเอาแบบไหน ใช้ Detailed แล้วส่งเลย
- จำนวนคำเป็นผลลัพธ์ ไม่ใช่เป้า ห้ามเติมคำให้ครบ
- **Image-to-video, keyframe และ reference:** ละเอียดที่ motion, contact, จังหวะ, เสียง และท่าจบ ไม่บรรยายซ้ำสิ่งที่ภาพอ้างอิงให้ถูกต้องอยู่แล้ว
- Correction: แก้เฉพาะจุด ไม่ขยายทั้ง prompt

### หลักฐานเรื่องความยาว

โครงการ awesome-seedance เอา prompt ของ Seedance ไป gen ซ้ำบนโมเดลอื่นแล้วให้คะแนน เราคำนวณจากข้อมูลดิบวันที่ 2026-12-23 เฉพาะ prompt ภาษาอังกฤษที่มีคะแนน "ผ่าน" คือ 70 ขึ้นไป

| ความยาว (คำ) | MiniMax H3 Max | Grok Imagine | ใช้อย่างไร |
|---|---|---|---|
| 100–200 | 98% (n=48) | 91% (n=76) | ปลอดภัย |
| 200–350 | 89% (n=56) | 91% (n=58) | ปลอดภัย เป็นช่วงของ Detailed |
| 350–600 | 83% (n=60) | 83% (n=54) | ใช้ได้ เหมาะกับหลายช็อต |
| 600–1,000 | 96% (n=23) | 74% (n=27) | ผลไม่นิ่ง ใช้เมื่อจำเป็น |
| เกิน 1,000 | 58% (n=12) | 71% (n=7) | เตือน user และเสนอแยกคลิป |

ช่วง 150–350 คำที่ Detailed ใช้เป็นจุดเริ่มสำหรับช็อตเดียว ผ่าน 93% (n=82) และ 90% (n=96) ตามลำดับ

**อ่านแบบเผื่อใจ:** ไม่ได้ทดสอบบน Seedance เอง กลุ่มเกิน 1,000 คำมีน้อย และ prompt ยาวมักเป็นฉากที่ยากกว่า จึงบอกได้ว่าสัมพันธ์กัน ไม่ใช่ว่าความยาวทำให้พัง ตัวเลขนี้เป็นคำแนะนำ **ไม่ใช่ข้อจำกัด** ถ้า user ต้องการยาวกว่านี้ให้ทำตาม

## 2. ใส่ความละเอียดตรงไหน

ไล่จากบนลงล่าง:

1. **ตัวละคร:** รูปร่าง ผม ชุดพร้อมวัสดุและสี จุดสังเกต
2. **ตำแหน่งและ contact:** อยู่ตรงไหนเทียบ landmark มือแตะอะไร น้ำหนักลงตรงไหน
3. **Action:** ลำดับ จุดเริ่ม จุดจบ และสิ่งที่ตามมาทางกายภาพ เช่น ผ้ายุบ น้ำกระเพื่อม
4. **แสง:** มาจากไหนในฉาก นุ่มหรือแข็ง ตกบนหน้าอย่างไร
5. **กล้อง:** จุดยืน ขนาดภาพ เส้นทาง จุดหยุด จุดโฟกัส
6. **ฉาก 3 ชั้น:** หน้า กลาง หลัง ชั้นละ 1–2 อย่างที่มีผลกับเรื่อง
7. **ผิวและวัสดุ** เท่าที่ขนาดภาพเห็น
8. **สี** ของฉากหลัก และสีที่ต้องเด่น
9. **เสียง** ที่ผูกกับสิ่งที่เห็น
10. **ท่าจบ** ที่ช็อตถัดไปรับต่อได้

รายละเอียดที่แต่งเพิ่มต้องสอดคล้องกับ scene lock และติดป้าย `proposed` ในโน้ตนอก prompt เมื่อมีผลต่อเรื่อง

**คำที่ไม่นับเป็นรายละเอียด:** cinematic, beautiful, masterpiece, 8K, high quality หรือชื่ออุปกรณ์ที่ไม่มีผลที่มองเห็นกำกับ ให้แทนด้วยสิ่งที่กล้องเห็น

## 3. งบ action ต่อเวลา

| ความยาว | Action หลัก (เสนอ) | หมายเหตุ |
|---|---|---|
| 4–5 วิ | 1 | บวก reaction สั้น 1 อย่าง |
| 6–10 วิ | 1–2 | เหลือเวลาให้ท่าจบ |
| 11–15 วิ | 2–4 | ถึง 4 ได้เมื่อแยกเป็นช็อตละ 1 อย่าง |
| 16–30 วิ | 4–6 | ช่วงละราว 4–8 วิ |

- **Action หลัก** คือสิ่งที่เปลี่ยนเรื่องหรือเปลี่ยนตำแหน่ง ลมหายใจ ผมขยับ หรือฝนตกเป็นรายละเอียด ไม่นับ
- กล้องหนึ่งการเคลื่อนต่อช็อต
- บทพูดกินเวลา ให้อ่านออกเสียงจับเวลา แล้วเผื่อช่วงหายใจ
- **ทดสอบด้วยการเล่นจริง:** ทำท่าตามลำดับพร้อมจับเวลา ถ้าไม่ทัน ให้ตัด action เพิ่มความยาว หรือแยกช็อต **อย่าลดรายละเอียดเพื่อเก็บ action**
- **ตัวตนบอกครั้งเดียวต่อคลิป:** ใส่ชุด ผม และจุดสังเกตในส่วนกลาง แล้วเรียกชื่อหรือบทบาทสั้นๆ ในแต่ละช่วง awesome-seedance พบว่าการบรรยายซ้ำทุกช่วงทำให้หน้าตาเปลี่ยนระหว่างช่วง กฎนี้ใช้ **ภายในการ gen ครั้งเดียว** ส่วนคลิปที่ gen แยกกันยังต้องบอกตัวตนครบทุกคลิป
- **ส่งต่อสภาพ:** จบช่วงด้วยสภาพที่เห็น แล้วเปิดช่วงถัดไปจากสภาพเดียวกัน
- **เฟรมแรกไม่ว่าง:** เปิดด้วยท่าที่กำลังเกิดขึ้น เว้นแต่ความนิ่งเป็นเจตนา
- ใช้ช่วงเวลาอย่างต่ำราว 1 วินาทีและต่อเนื่องไม่มีช่องว่าง ไม่สั่งระดับเฟรมหรือทศนิยมหลายตำแหน่ง
- action เร็วถี่ เช่น รัวหมัด ให้บรรยายรวม ไม่ใส่ timestamp ทีละครั้ง

คู่มือ Seedance 2.5 เตือนทั้งสองด้าน: พล็อตน้อยเกินไปในช่วงเวลาหนึ่ง โมเดลอาจด้นเอง มากเกินไปอาจตัดภาพถี่หรือทิ้งบางส่วน

## 4. เพดานต่อโมเดล

| โมเดล | เพดานข้อความ | ที่มา |
|---|---|---|
| Veo 3.1 | 1,024 token | Gemini API |
| Runway Gen-4 / Turbo | 1,000 ตัวอักษร | [adapter](runway.md) |
| Runway Gen-4.5 | 1,000 ตัวอักษรตามรูปแบบ API ของ Runway | บาง host ระบุ 2,000 หรือ 5,000 |
| Kling 4.0 | 8,000 token | คู่มือ Kling; Tencent Cloud ระบุ 26,000 ตัวอักษรอังกฤษ หรือ 11,000 ถ้าไม่ใช่อังกฤษ |
| Kling 3.0 | แนะนำไม่เกิน 2,500 ตัวอักษร สูงสุด 3,072; แบบแยกช็อต ช็อตละ 512 | Tencent Cloud (host) |
| MiniMax H3 | 7,000 ตัวอักษร; H3-Max 50,000 | MiniMax API |
| LTX-2.5 | 5,000 ตัวอักษร | LTX API |
| Gemini Omni | 131,072 token รวมภาพและวิดีโอ | Gemini API |
| Grok Imagine | 4,096 ตัวอักษร ส่วนที่เกินถูกปฏิเสธ | Krea และ Picsart (host) |
| HappyWan | 25,000 ตัวอักษร ส่วนเกินถูกตัดทิ้งอัตโนมัติ | Alibaba Model Studio |
| Muse Video 2.0 | 10,000 ตัวอักษรบน fal | host อื่นอาจต่ำกว่า พบ 4,000 บน APIMODELS |
| Seedance, FLUX | เอกสารที่อ่านไม่ระบุเพดาน | ตรวจกับ host |

**รับได้ไม่ได้แปลว่าทำตามครบ** เพดานใช้กันข้อความโดนตัด ไม่ใช่เป้าความยาว

- นับจริงด้วย `wc -m prompt.txt` อย่ากะด้วยตา ภาษาไทยใช้ token ต่อคำมากกว่าอังกฤษ ถ้าเพดานเป็น token ให้เผื่อไว้
- เหลือที่ว่างราว 10% และรวมบทพูด
- วางสิ่งสำคัญไว้ช่วงต้น เพราะถ้าถูกตัด ส่วนท้ายหายก่อน

**ถ้าเกินเพดาน ให้ตัดตามลำดับ:** คำขยายลอยๆ → texture ที่ขนาดภาพไม่เห็น → ฉากหลังที่ไม่มีผล → รวมคำสั่งกันเสียให้สั้น → แยกเป็นหลายช็อต

**ห้ามตัด:** ตัวตนและจุดสังเกต, บทพูด, ตำแหน่งและ contact, ทิศแสง, ท่าจบ

บอก user เมื่อโมเดลบังคับให้ใช้ Compact เช่น Veo และ Runway เพื่อให้เลือกเปลี่ยนโมเดลหรือใช้ภาพอ้างอิงช่วยได้

เทียบความสามารถอื่นของทุกโมเดลได้ที่ [model matrix](model-matrix.md)

## 5. ตัวอย่าง: ฉากเดียวกันสองโหมด

ฉากสมมติ ช็อตเดียว 8 วินาที มี action หลัก 2 อย่างเท่ากันทั้งคู่: ปิดหนังสือ แล้วเงยหน้า

**Compact**
```text
One continuous 8-second shot, no cuts. Eye-level medium shot from the east aisle of a small rainy book café. A woman in an ivory linen blouse sits at the north side of a wooden table with an open brown book. Overcast daylight from the west window, muted cyan-green room, natural skin. She slowly closes the book, rests her palm on the cover, then lifts her gaze to the empty chair opposite; a slow breath lowers her shoulders. Locked camera. Rain on glass, quiet room tone, no music.
```

**Detailed**
```text
One continuous 8-second shot, no cuts. Locked-off eye-level medium shot from the east aisle of a small, narrow book café on a rainy afternoon, framed from the tabletop to just above her head.

A woman in her late twenties sits at the north side of a worn walnut table, facing the empty chair on the south side. Shoulder-length black hair tucked behind her left ear, a small mole beneath her left eye, an ivory linen blouse with soft creases at the elbows and one cuff folded back. Both forearms rest on the table; her right hand lies flat on the page of an open brown clothbound book. A half-finished cup of black coffee stands untouched beyond the book.

0-4s: She stops reading. Her right hand slides beneath the cover and closes the book without hurry; the pages settle and the cover lands softly. Her palm stays on the cloth, fingers slightly spread.
4-8s: Her shoulders lower with a quiet breath. Her eyes rise first, then her chin, until she is looking at the empty chair. Her lips stay closed and the corners of her mouth do not move. She blinks slowly and her thumb rubs the edge of the cover as the shot ends.

Soft overcast daylight enters through the tall west window, brightest on the window-side cheek and the ridge of her knuckles, falling gently into shadow on the room side. Rain runs down the glass in uneven lines. Behind her, dark shelves stay softly out of focus with one small warm lamp near the counter. Focus rests on her eyes, with fine skin texture and visible linen weave. Muted cyan-green surroundings, natural warm-neutral skin, gentle contrast.

Sound: steady rain on glass, the soft thud of the cover closing, low room tone. No speech, no music, no on-screen text.
```

แบบละเอียดไม่ได้เพิ่มเหตุการณ์ แต่ล็อกตัวตน contact ลำดับการขยับ แสง ฉากหลัง และท่าจบ

## Quality gate

- [ ] ใช้[โครงมาตรฐาน](seedance.md#0-โครงมาตรฐาน) และโทนอยู่บรรทัดแรก
- [ ] ใช้ Detailed เว้นแต่ user ขอสั้นหรือเพดานโมเดลบังคับ
- [ ] จำนวน action หลักเล่นจริงทันในเวลา และกล้องเคลื่อนหนึ่งอย่างต่อช็อต
- [ ] ทุกประโยคบอกสิ่งที่เห็นหรือได้ยิน ไม่มีคำขยายลอย
- [ ] เกิน 1,000 คำ ต้องมีเหตุผล หรือเสนอแยกคลิป
- [ ] ภายในคลิปเดียว ตัวตนบอกครั้งเดียวและสภาพส่งต่อระหว่างช่วง
- [ ] ไม่มีคำสั่งขัดกัน และช่วงเวลาต่อเนื่องรวมเท่าความยาวคลิป
- [ ] นับความยาวแล้ว ต่ำกว่าเพดานของ host ที่ใช้
- [ ] ไม่บรรยายซ้ำสิ่งที่ภาพอ้างอิงให้อยู่แล้ว
- [ ] ตัวตน บทพูด contact ทิศแสง และท่าจบยังอยู่ครบหลังตัด

## Sources

- [BytePlus — Seedance 2.5 prompt guide](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md) — ความแน่นของพล็อต, หน่วย 1 วินาที, action ถี่, การไม่บรรยายซ้ำ reference
- [BFL — text-to-video prompting](https://docs.us.bfl.ai/guides/prompting_video_text_to_video) — prompt ยาวคุมได้มากกว่า แต่ยัดแน่นทำให้ motion ปะติดปะต่อน้อยลง
- [fal — Muse Video 2 guide](https://fal.ai/learn/tools/meta-muse-video-2-ugc-realism-prompting-guide) — 10,000 ตัวอักษร, 5 ช่วงใน 30 วินาที
- [awesome-seedance — cases.json](https://github.com/LearnPrompt/awesome-seedance/blob/main/data/cases.json) (ผล retest, คำนวณเอง) และ [timeline](https://github.com/LearnPrompt/awesome-seedance/blob/main/docs/templates/en/timeline-shot-script.md), [continuous take](https://github.com/LearnPrompt/awesome-seedance/blob/main/docs/templates/en/pov-continuous-take.md) — awesome-seedance / goodcase.ai, CC BY 4.0; ดัดแปลงและเขียนใหม่
- เพดาน: [Veo 3.1](https://ai.google.dev/gemini-api/docs/models/veo-3.1-generate-preview), [Kling 4.0](https://kling.ai/quickstart/kling-4-model-user-guide), [MiniMax](https://platform.minimax.io/docs/api-reference/video-generation-v2-create), [HappyWan](https://help.aliyun.com/en/model-studio/happywan-video-generation-api-reference), [LTX](https://docs.ltx.io/api-documentation/api-reference/async-video-generation/submit-text-to-video), [Gemini Omni](https://aistudio.google.com/docs/models/gemini-omni-flash), [Kling บน Tencent Cloud](https://www.tencentcloud.com/document/product/1300/83714), [Grok บน Krea](https://docs.krea.ai/api-reference/video/grok-imagine.md), Runway Gen-4.5: [API spec](https://apis.io/apis/runway/runway-text-to-video-api/) และ [Magnific](https://docs.magnific.com/api-reference/video/runway-gen-4-5/overview), [Muse บน APIMODELS](https://apimodels.app/docs/muse-video)
