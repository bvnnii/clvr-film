# Master storyboard — ทั้งเรื่องในภาพเดียว

ทำหลังได้บท และ**ก่อนภาพนิ่งจริงกับ prompt วิดีโอ** เป็นภาพเดียว gen ครั้งเดียว เพื่อให้ user เห็นเรื่องเป็นรูปธรรมแล้วตัดสินใจจากภาพ

รูปแบบแผ่นถอดจากตัวอย่างที่ user ส่งมา (2026-12-26) วิธีคิดภาพมาจาก [scene design](scene-design.md) ยังไม่ได้ทดสอบเทียบ

**ต้องมี[ใบออกแบบซีน](scene-design.md#ใบออกแบบซีน)ครบทุกซีนก่อน** แผ่นนี้แปลใบนั้นเป็นภาพ ไม่ใช่ที่คิดใหม่

## 1. แผ่นเดียวเก็บอะไร

| งาน | หนึ่งช่องคือ |
|---|---|
| สั้น ไม่เกิน 30 วินาที | หนึ่งช็อต หรือหนึ่งช่วงของเรื่อง |
| ยาว เช่น MV หรือตอนซีรี่ย์ | หนึ่งซีน ใช้ภาพที่คนจะจำของซีนนั้น |

- หัวกระดาษ: ชื่อเรื่อง ความยาว โมเดล สัดส่วนภาพ
- แต่ละช่อง: เลข ชื่อสั้นภาษาอังกฤษ 1–2 คำ ช่วงเวลา และหนึ่งบรรทัดว่าเกิดอะไร
- ช่องสำคัญใหญ่กว่าช่องอื่น ช่องไม่ต้องเท่ากัน
- ตัวหนังสือบนภาพใช้อังกฤษสั้นๆ คำอธิบายไทยเขียนในข้อความที่ส่งคู่กัน ถ้าโมเดลเขียนตัวหนังสือเพี้ยน ไม่ต้อง gen ใหม่เพราะเรื่องนั้น

## 2. แปลใบออกแบบเป็นภาพ

| ในใบ | กลายเป็นอะไรในช่อง |
|---|---|
| `does` | ร่างกายกำลังทำอะไรใส่อีกคน: ดึง โน้ม กั้น หันหนี หน้าเปลี่ยนเพราะสิ่งนั้น |
| `turn` | ช่องที่ใหญ่ที่สุดของซีน หยิบวินาทีหัก ไม่ใช่ก่อนหรือหลัง |
| `moves` | ระยะระหว่างคน และตำแหน่งที่เปลี่ยนจากช่องก่อน |
| `seat` | มองจากตรงไหน ผ่านอะไร เห็นฉากหลังส่วนไหน |
| `light` | แสงมาจากของชิ้นไหน เงากินอะไร |

- เขียนรวมเป็น**ภาพเดียว** ไม่แยกท่าทีละคน
- **ขนาดภาพเขียนเป็นคำอย่างเดียวเอาไม่อยู่** ในงาน [PACE](https://arxiv.org/html/2609.19853v2) สั่งด้วยข้อความล้วนได้หัวคนใหญ่กว่าที่ผู้กำกับวางไว้ราว 1.9 เท่า ให้บอกสิ่งที่อยู่ขอบเฟรมและสิ่งที่เห็นรอบตัวคน [เสนอ] ยังใกล้เกินไป ให้แนบภาพร่างตำแหน่งคน

## 3. ดูทั้งแผ่น

- **ปิดตัวหนังสือแล้วยังเล่าเรื่องได้** จากคนที่ย้ายที่และแสงที่เปลี่ยน
- ทุกช่องบอกได้ว่าอยู่ข้างใคร ฉากหลังตรงกับที่นั่งนั้น
- เห็นการทำใส่กัน ไม่ใช่คนยืนตัวตรงกลางภาพ แขนห้อย หน้าว่าง
- ไม่ใช่ทุกช่องโชว์ของหนึ่งชิ้น

## 4. Prompt

```text
A master storyboard page for "[TITLE]", landscape 16:9, dark page with thin borders. [N] photographic film frames of different sizes; frame [n] is the largest. Header: "[TITLE]", [length], [model], [aspect ratio]. Above each frame its number, a one-word title and time range; below it one short line.
The same people in every frame: [fixed marks, hair, clothes]. Take only face, hair and clothes from the reference images, never their upright pose, blank expression or background.
Every frame is seen from a different place in the room, so the background changes each time.

01 [TITLE] [time]: [the two bodies as one picture, how far apart, who leans or pulls away]. Seen [from where, past what]. [Where the light comes from, what the shadow hides]. [What the face does because of it, or that we cannot see it].
02 ...
```

ตัวอย่างหนึ่งช่อง (สมมติ):

❌ `03 REFUSAL: medium shot, low angle, side light. The daughter stands holding the letter. The father stands beside her, looking sad.`

✅ `03 REFUSAL 00:14–00:19: The daughter has already turned to leave, her sleeve stretched tight because her father, still seated, has not let go of the cuff. Seen from the dark hallway past the edge of the door, so only his hand and her back are visible. One kitchen bulb behind them; his face is lost in her shadow.`

## Quality gate

- [ ] เป็นภาพเดียว เห็นทั้งเรื่อง gen ครั้งเดียว
- [ ] ทุกช่องแปลมาจากใบออกแบบซีนที่ครบ และตรงกับใบจริงเมื่อดูภาพ
- [ ] ผ่านหัวข้อ 3 ทุกข้อ โดยเปิดดูภาพจริง ไม่ใช่ดูจาก prompt
- [ ] user ดูแล้วเลือก คัดคำพูดจริงลง `storyboard.ok`
- [ ] ยังไม่มี prompt วิดีโอในขั้นนี้
