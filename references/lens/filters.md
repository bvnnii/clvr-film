# Lens Filters — ฟิลเตอร์และชิ้นแก้วหน้าเลนส์

ใช้เมื่อ brief ขอ diffusion, เส้นแสงแบบ anamorphic หรือภาพชัดสองระยะในช็อตเดียว กลไกของ bloom, flare และ halation อยู่ใน [optical imperfections](optical-imperfections.md)

ตรวจแหล่ง 2026-12-24 ลักษณะฟิลเตอร์สรุปจากผู้ผลิต ผู้ขาย และบทความวิชาชีพ ส่วน prompt cue เป็นข้อเสนอที่ยังไม่ได้ทดสอบกับทุกโมเดล

## 1. เลือกจากสิ่งที่อยากให้เห็น

| อยากได้ | ใช้ | ต้องมีในฉาก |
|---|---|---|
| ผิวนุ่มลง ไฮไลต์เรืองเบาๆ | Glimmerglass | แหล่งแสงหรือไฮไลต์จริง |
| ไฮไลต์ฟุ้ง contrast ลด | Black Pro-Mist | แหล่งแสงหรือหน้าต่างสว่าง |
| เส้นแสงยาวจากหลอดไฟ | True-Streak | จุดแสงเล็กและสว่าง |
| ชัดทั้งหน้าใกล้และคนไกล | Split diopter | คนหรือของสองระยะ และรอยต่อที่ซ่อนได้ |

หนึ่งช็อตใช้หนึ่งฟิลเตอร์เป็นค่าเริ่มต้น ไม่มีแหล่งแสงที่เหมาะก็ไม่ต้องใส่

## 2. Diffusion

| ฟิลเตอร์ | แหล่งอธิบายว่า | Prompt cue ที่เสนอ |
|---|---|---|
| Tiffen Glimmerglass | ลดรายละเอียดเล็ก เพิ่ม glow อ่อนที่ไฮไลต์ และลด contrast เล็กน้อย | `fine skin texture gently softened, a mild clean glow around the lamp, slightly lowered contrast, eyes still clearly resolved` |
| Tiffen Black Pro-Mist | diffusion ที่มีผลต่อไฮไลต์และ contrast ดูหน้าผู้ผลิต | `restrained soft glow around the bright window, dark areas stay readable, eyes remain sharp` |

- เบอร์สูงขึ้นคือผลแรงขึ้นในตระกูลเดียวกัน อย่าเทียบเบอร์ข้ามตระกูลหรือแปลงเป็นเปอร์เซ็นต์
- ใช้ระดับเดิมทั้งซีน หน้าที่นุ่มเฉพาะ close-up ของคนเดียวจะสะดุดตอนตัดสลับ
- ห้ามใช้ diffusion กลบผิวพลาสติกจาก AI ให้แก้เนื้อผิวก่อน

## 3. Streak

Schneider True-Streak สร้างเส้นแบบ anamorphic จากจุดแสง ใช้ได้กับเลนส์แทบทุกแบบ มีระยะเส้น 1 mm (แรงสุด) ถึง 4 mm (เบาสุด) และสี clear, blue, gold

```text
A thin horizontal streak extends symmetrically from the single bare bulb behind her, fading before the edge of the frame. Only the bulb produces a streak; her face and the dim wall stay clean.
```

- เส้นต้องเกาะแหล่งแสง เมื่อกล้องหรือหลอดไฟขยับ เส้นขยับตาม เมื่อหลอดไฟถูกบัง เส้นหาย
- ทุกเส้นเอียงไปทางเดียวกันตามการหมุนฟิลเตอร์
- **Streak filter ไม่ใช่เลนส์ anamorphic** ไม่ได้ให้ bokeh รีหรือการบีบภาพ ถ้าต้องการชุดนั้นดู [lens profiles](profiles.md)

## 4. Split diopter

ชิ้นแก้วขยายปิดบางส่วนของเฟรม จึงมีระนาบโฟกัสสองระดับ: ฝั่งที่มีแก้วชัดใกล้ อีกฝั่งชัดไกล ต่างจาก deep focus ตรงที่ **พื้นที่ระหว่างสองระยะยังเบลอ** และมักเห็นแถบเบลอตรงรอยต่อ

**ใช้เล่าเรื่องเมื่อ:** สองคนอยู่คนละระยะแต่ความสัมพันธ์สำคัญเท่ากัน มีคนแอบฟัง หรืออยากให้ภาพรู้สึกไม่ปกติ

**วาง blocking**
1. แบ่งเฟรมเป็นฝั่งใกล้และฝั่งไกล ห้ามให้ใครอยู่คร่อมรอยต่อ
2. ซ่อนรอยต่อกับขอบประตู เสา ผนังมืด หรือแนวตั้งในฉาก
3. ล็อกกล้องและตำแหน่งคน ถ้าใครเดินข้ามรอยต่อ โฟกัสจะเปลี่ยนทันที
4. ถ้ากล้องต้องขยับ แบบหนึ่งที่ใช้ในหนังคือดึงชิ้นแก้วออกระหว่าง zoom เข้าหาอีกคน

```text
Locked-off split-focus shot. On the near side, Mali's profile fills the foreground in sharp focus. On the far side, Fah stands beside the bookshelf eight steps behind her, also in sharp focus. The floor and tables between them stay blurred, and a soft vertical blur along the dark door frame separates the two focus zones. Neither woman crosses the door frame.
```
ชื่อและฉากเป็นตัวอย่างสมมติ

**ถ้าโมเดลทำไม่ได้:** มักได้ deep focus ทั้งภาพ ให้ gen สองเวอร์ชันจากเฟรมเดียวกันโดยล็อกกล้อง ฉบับหนึ่งชัดใกล้ อีกฉบับชัดไกล แล้วต่อด้วย soft mask ตรงแนวตั้งของฉาก ต้องไม่มีมือ ผม หรือเงาข้ามรอย

## 5. Quality gate

- [ ] มีแหล่งแสงหรือ blocking ที่ทำให้ฟิลเตอร์มีเหตุผล
- [ ] Prompt บอกผลที่เห็น ไม่ใช่ชื่อฟิลเตอร์อย่างเดียว
- [ ] Streak เกาะแหล่งแสงและเอียงทางเดียวกัน
- [ ] Split diopter มีสองระยะ พื้นที่กลางเบลอ และรอยต่อไม่ผ่านตัวคน
- [ ] ระดับ diffusion คงที่ทั้งซีน และตายังชัด
- [ ] ไม่อ้างว่า AI จำลองฟิลเตอร์รุ่นจริงได้ตรง

## Sources

- [AbelCine — Tiffen Glimmerglass](https://www.abelcine.com/buy/lenses-accessories/filters/tiffen-glimmerglass-2-filter-6x6) — ผู้ขาย
- [Tiffen — Black Pro-Mist](https://tiffen.com/products/black-pro-mist-filter)
- [Schneider-Kreuznach — Streak Filters](https://schneiderkreuznach.com/en/cine-optics/filters/cine-filters/streak)
- [ASC — A Closer Look at Close-Up Attachments](https://theasc.com/post/shot-craft/a-closer-look-at-close-up-attachments/) — split-field และการดึงแก้วออกระหว่างช็อต
- [StudioBinder — Split Diopter](https://www.studiobinder.com/blog/split-diopter-lens/) และ [MasterClass](https://www.masterclass.com/articles/split-diopter-explained) — พื้นที่กลางและรอยต่อ
