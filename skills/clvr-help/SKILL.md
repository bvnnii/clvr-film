---
name: clvr-help
description: แนะนำวิธีใช้ Clover Film (clvr-film) — ช่วยเลือก use case ที่ถูกต้อง, ให้ตัวอย่าง prompt พร้อมส่ง, อธิบาย route tree และ pipeline. พิมพ์ /clvr-help ตามด้วยคำถาม.
---

# Clover Film Help

ตอบคำถามเกี่ยวกับ Clover Film (clvr-film) skill pack แล้วให้ prompt พร้อมส่ง ไม่ทำงานแทน ผู้ใช้ถามว่า "ยังไง" ไม่ได้ถามว่า "ทำให้"

ถ้าข้อความเป็นการขอให้ทำงาน เช่น "แตก 3 ช็อตฉากกาแฟ" ให้อ่าน [clvr-cinematography](../clvr-cinematography/SKILL.md) แล้วทำงานตาม routing ไม่ใช่ตอบ help

## หาว่าต้องการอะไร

อ่านข้อความแล้วจับคู่กับหัวข้อด้านล่าง ถ้าไม่ชัด ถามหนึ่งคำถาม multiple-choice:

- เริ่มต้นใช้งาน
- เลือก use case ที่ถูกต้อง
- ดูตัวอย่าง prompt
- แก้ปัญหาที่เจอ

## เริ่มต้นใช้งาน

Skill นี้ทำหน้าที่ DP (Director of Photography) รับ brief แล้วแปลงเป็นพรอมต์สำหรับ AI video/image generation ไม่ได้เขียนบท ไม่ได้กำกับ ไม่ได้ generate ภาพ/วิดีโอเอง

เข้าถึงได้โดยอ้าง skill ชื่อ `clvr-film` ใน prompt หรือให้ agent โหลดเอง

ทุก request ผ่าน route tree 4 จุดตัดสิน:
1. **Deliverable** — ต้องส่งอะไร (look bible / shot prompt / reverse angle / review / correction / color extraction / plan validation)
2. **Input type** — มี input อะไร → เลือก prompt mode (A–G)
3. **Target model** — ใช้ tool อะไร generate → โหลด adapter
4. **References** — โหลดเฉพาะไฟล์ที่ต้องใช้

## เลือก use case

| ต้องการ | Use case | Prompt ตัวอย่าง |
|---|---|---|
| กำหนดโทนภาพทั้งซีรีส์ | Look bible | `กำหนด look bible ซีรีส์รักโรแมนติก กรุงเทพ ฤดูฝน โทน ETERNA` |
| แบ่งฉากเป็นหลายช็อต | Shot prompt | `แตก 3 ช็อต ฉากร้านกาแฟ ผู้หญิงมองฝน รวม 15 วิ ใช้ Seedance` |
| ให้ภาพนิ่งขยับ | Shot prompt (I2V) | `[แนบภาพ] ให้เธอค่อยๆ หันมายิ้ม 5 วินาที ใช้ Veo` |
| กลับมุมกล้อง | Reverse angle | `ช็อตก่อนถ่ายจากหลัง Mali กลับมุมให้เห็นหน้า Mali` |
| เช็กว่าช็อตต่อกันถูกไหม | Continuity review | `เช็กความต่อเนื่อง 5 ช็อตนี้ให้หน่อย [วาง prompts]` |
| แก้จุดเดียวที่ผิด | Correction | `ช็อต B แก้วเปลี่ยนมือ แก้พรอมต์ให้หน่อย` |
| วิเคราะห์สีจาก reference | Color extraction | `วิเคราะห์โทนสีจากภาพนี้ เอาไปเป็น look reference [แนบภาพ]` |
| เช็ก shot plan JSON | Plan validation | `เช็ก shot plan manifest นี้ให้หน่อย [วาง JSON]` |
| ถ่ายด้วย reference หลายภาพ | Shot prompt (ref) | `[แนบ 3 ภาพ] ภาพ 1 เป็นหน้า ภาพ 2 เป็นฉาก ภาพ 3 เป็นท่า ใช้ Runway` |
| Storyboard หลายช็อตต่อกัน | Shot prompt (multi) | `ทำ storyboard 4 ช็อต ฉากจีบกันในร้านกาแฟ 20 วิ Seedance 2.6` |

### Close calls

- **Look bible vs Shot prompt**: ถ้าต้องการแค่ "โทนภาพ" โดยไม่ต้องมีช็อต → look bible. ถ้าบอกจำนวนช็อตหรือวินาที → shot prompt.
- **Continuity review vs Correction**: review ตรวจทั้งหมดหาจุดผิด. correction รู้จุดผิดแล้ว แก้ให้.
- **Shot prompt vs Reverse angle**: ถ้าขอมุมใหม่ของ instant เดียวกันโดยไม่มีเวลาผ่าน → reverse angle (ต้องโหลด coverage + re-project แสง). ถ้าเป็นช็อตถัดไปที่เวลาเดินต่อ → shot prompt ธรรมดา.

## ตัวอย่าง prompt ตามสถานการณ์

### ง่าย — ช็อตเดียว ไม่มี reference
```
ฉากร้านกาแฟ ผู้หญิงนั่งอ่านหนังสือเงยหน้ามองฝน 5 วินาที ใช้ Seedance
```

### กลาง — หลายช็อต มี reference
```
[แนบภาพหน้าตัวละคร + ภาพร้านกาแฟ]
แตก 3 ช็อต ฉากร้านกาแฟ 15 วินาที ใช้ Runway
ภาพ 1 เป็น identity ภาพ 2 เป็น location
ช็อต 1: establishing ร้าน
ช็อต 2: insert มือจับแก้ว  
ช็อต 3: close-up หน้ายิ้ม
```

### ซับซ้อน — full pipeline
```
ทำ look bible + แตก 5 ช็อต ฉากจีบในร้านกาแฟยามฝนตก
ตัวละคร: Mali กับ Fah นั่งคนละฝั่งโต๊ะ
โทน: ETERNA rainy teal, ผิวอุ่นธรรมชาติ
รวม 25 วินาที ใช้ Seedance 2.6
เช็กความต่อเนื่องด้วย
```

### เสริม — ระบุ beat ให้ชัด
brief ที่บอก beat ชัดจะได้ผลดีกว่า:
```
แตก 3 ช็อต ฉากร้านกาแฟ 15 วิ ใช้ Seedance
beat 1: Mali ก้มอ่านหนังสือ เงยขึ้นมองฝน
beat 2: insert มือ Fah วางทับมือ Mali
beat 3: reaction Mali ยิ้มเบาๆ
```

## แก้ปัญหา

| ปัญหา | วิธีแก้ |
|---|---|
| Skill โหลด reference ไม่ครบ | ระบุ use case ให้ชัด เช่น "กลับมุมกล้อง" ไม่ใช่แค่ "เขียนพรอมต์" |
| Prompt ยาวเกินไป/ใส่ทุกอย่าง | Skill ควรเลือกเฉพาะ cue ที่เกี่ยว — ถ้ายังยาว บอก "เขียนสั้น เอาแค่ที่เห็นในเฟรม" |
| แสงกลับมุมแล้วผิด | ต้องระบุ landmark แสงให้ชัด เช่น "หน้าต่างทิศตะวันตก" ไม่ใช่ "แสงจากซ้าย" |
| Continuity ไม่จับ state ข้ามช็อต | ระบุ entry/exit state ที่สำคัญ เช่น "แก้วอยู่มือขวา" "หนังสือเปิด" |
| ไม่รู้จะใช้ model ไหน | ไม่ระบุก็ได้ — skill จะใช้ core template ที่ไม่ผูก model |
| Prompt ภาษาผสมไม่ลงตัว | ค่าเริ่มต้นคือโน้ตไทย พรอมต์อังกฤษ — บอก "ทั้งหมดภาษาไทย" หรือ "ทั้งหมดอังกฤษ" ถ้าต้องการเปลี่ยน |
| Shot plan validation FAIL | แก้ manifest JSON ตาม error ที่รายงาน ไม่ใช่แก้ prompt |

## ตอบ

นำด้วยคำตอบ ให้ prompt ตัวอย่างในโค้ดบล็อกไม่เกิน 1 อัน สั้น เว้นแต่ผู้ใช้ขอรายละเอียดทั้งหมด
