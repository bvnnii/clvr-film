# Master storyboard — ทั้งเรื่องในภาพเดียว

ทำหลังได้บท และ**ก่อนภาพนิ่งจริงกับ prompt วิดีโอ** เป็นภาพเดียว gen ครั้งเดียว เพื่อให้ user เห็นเรื่องเป็นรูปธรรมแล้วตัดสินใจจากภาพ

วิธีในไฟล์นี้ถอดจากตัวอย่างที่ user ส่งมา 1 แผ่น (2026-12-26) เป็น [เสนอ] ยังไม่ได้ทดสอบเทียบ

## 1. แผ่นเดียวเก็บอะไร

| งาน | หนึ่งช่องคือ |
|---|---|
| สั้น ไม่เกิน 30 วินาที | หนึ่งช็อต หรือหนึ่งช่วงของเรื่อง |
| ยาว เช่น MV หรือตอนซีรี่ย์ | หนึ่งซีน ใช้ภาพที่คนจะจำของซีนนั้น |

- หัวกระดาษ: ชื่อเรื่อง ความยาว โมเดล สัดส่วนภาพ
- แต่ละช่อง: เลข ชื่อสั้นภาษาอังกฤษ 1–2 คำ ช่วงเวลา และหนึ่งบรรทัดว่าเกิดอะไร
- ช่องสำคัญใหญ่กว่าช่องอื่น ช่องไม่ต้องเท่ากัน
- ตัวหนังสือบนภาพใช้อังกฤษสั้นๆ คำอธิบายไทยเขียนในข้อความที่ส่งคู่กัน ถ้าโมเดลเขียนตัวหนังสือเพี้ยน ไม่ต้อง gen ใหม่เพราะเรื่องนั้น

## 2. คิดแต่ละช่อง: อารมณ์ก่อน กล้องทีหลัง

ตอบตามลำดับ แล้วเขียนรวมเป็น**ภาพเดียว** ไม่แยกท่าทีละคน และไม่เริ่มจากชื่อมุมหรือเลนส์

1. **คนดูต้องรู้สึกอะไร** และรู้สึกจากอะไรที่ตาเห็น
2. **ระยะระหว่างคน** ห่าง ชิด บังกัน สูงต่ำ เปลี่ยนจากช่องก่อนอย่างไร
3. **ร่างกายเกี่ยวกันตรงไหน** โน้ม พิง โอบ ดึง หันหนี ใครเริ่ม ใครยอม
4. **กล้องแอบอยู่ฝั่งใคร มองผ่านอะไร** ไหล่ ม่าน กระจก ช่องประตู ของบนโต๊ะ
5. **แสงมาจากไหน เงากินส่วนไหน** เงาต้องซ่อนหรือบอกอะไร ไม่ใช่แค่สวย
6. **หน้า** เปลี่ยนเพราะสิ่งที่ร่างกายเพิ่งทำ หรือเลือกไม่ให้เห็นหน้า

## 3. ดูทั้งแผ่น

- **ปิดตัวหนังสือแล้วยังเล่าเรื่องได้** จากระยะห่างของคนที่เปลี่ยนไป
- ช่องติดกันต้องต่างกันจริงอย่างน้อย 2 อย่าง: ระยะคน ฝั่งของกล้อง สิ่งที่บัง หรือแสง **ชื่อมุมต่างกันไม่นับ**
- มีช่องที่ไม่เห็นหน้า และช่องที่ไม่มีคน เมื่อเรื่องพูดแทนได้
- ไม่มีใครยืนตัวตรงกลางภาพ แขนห้อย หน้าว่าง ถ้าไม่ได้ตั้งใจให้โดดเดี่ยว
- ไม่ใช่ทุกช่องโชว์ของหนึ่งชิ้น
- จำนวนช็อตมาจากเพลงและการแสดง **ไม่ใช่ 1 beat ต่อ 1 ช็อต** บาง beat ใช้หลายช็อต บางช็อตเก็บหลาย beat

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
- [ ] ทุกช่องตอบครบ 6 ข้อในหัวข้อ 2 โดยเริ่มจากอารมณ์
- [ ] ผ่านหัวข้อ 3 ทุกข้อ โดยเปิดดูภาพจริง ไม่ใช่ดูจาก prompt
- [ ] user ดูแล้วเลือก คัดคำพูดจริงลง `storyboard.ok`
- [ ] ยังไม่มี prompt วิดีโอในขั้นนี้
