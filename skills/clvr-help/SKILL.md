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

Clover Film เป็น skill pack สำหรับ AI cinematic production — ครบ pipeline จาก idea สู่ shot prompt พร้อมใช้.

### วิธีง่ายที่สุด: ใช้ clvr-mode

```
/clvr-mode
อยากได้คลิปโฆษณากาแฟ 30 วิ ผู้หญิงนั่งในร้านตอนฝนตก
```

**clvr-mode** เป็น orchestrator — รับ brief ภาษาคนแล้ววิ่ง pipeline ให้จบอัตโนมัติ ไม่ต้องเลือก skill เอง. ถ้าข้อมูลไม่พอจะถามกลับ (ไม่เกิน 1 คำถาม).

### Pipeline

```
clvr-idea → clvr-screenwriter → clvr-director → clvr-cinematography → prompt-slop-check → gen → video-slop-check → ตัดต่อ
```

| ขั้น | Skill | ทำอะไร |
|---|---|---|
| 0 | **clvr-idea** | หาไอเดียเรื่อง ซีน หรือช็อต ข้ามได้ถ้ามีเรื่องที่พอใจแล้ว |
| 1 | **clvr-screenwriter** | เขียนบท สร้างตัวละคร แตก beat sheet ส่ง YAML handoff |
| 2 | **clvr-director** | เสนอแบบซีน 3 แบบกับใบช็อตให้เลือก แล้ววาง blocking, staging, performance direction, จังหวะ, เสียง |
| 3 | **clvr-cinematography** | วางมุมกล้อง แสง สี เขียน shot prompt เช็ก continuity |

ใช้ครบ pipeline หรือข้ามไปขั้นที่ต้องการก็ได้:
- ไม่มี idea → เริ่มขั้น 0
- มี story แล้วแต่ซีนธรรมดา → ขั้น 0 ทาง "มี story แล้ว" (ไม่แก้ story)
- มี idea → เริ่มขั้น 1
- มี script/beat sheet แล้ว → เริ่มขั้น 2
- มี blocking แล้ว → เริ่มขั้น 3
- brief สั้นๆ ไม่ซับซ้อน → ขั้น 3 ตรง

### เรียกใช้ skill ตรง

```
/clvr-idea            ← หาไอเดียเรื่อง ซีน ช็อต
/clvr-screenwriter    ← เขียนบท
/clvr-director        ← กำกับ
/clvr-cinematography  ← ถ่ายทำ
/prompt-slop-check    ← ตรวจ prompt ก่อน gen (บังคับ)
/video-slop-check     ← ตรวจคลิปก่อนตัดต่อ (บังคับ)
/clvr-help            ← ถามวิธีใช้ (ตัวนี้)
```

### Cinematography route tree

เมื่อ request ถึงขั้น cinematography จะผ่าน 4 จุดตัดสิน:
1. **Deliverable** — ต้องส่งอะไร (look bible / shot prompt / reverse angle / review / correction / color extraction / plan validation)
2. **Input type** — มี input อะไร → เลือก prompt mode (A–G)
3. **Target model** — ใช้ tool อะไร generate → โหลด adapter
4. **References** — โหลดเฉพาะไฟล์ที่ต้องใช้

## เลือก use case

### Full pipeline (ใช้ clvr-mode)

| ต้องการ | Prompt ตัวอย่าง |
|---|---|
| ทำทุกอย่างจาก idea สู่ shot prompt | `อยากได้คลิปโฆษณากาแฟ 30 วิ ผู้หญิงนั่งในร้านตอนฝนตก` |
| ทำทุกอย่าง + ระบุ model | `อยากได้ MV 60 วิ เรื่องรักในร้านกาแฟ ใช้ Seedance 2.5` |

### Idea (ขั้น 0)

| ต้องการ | Prompt ตัวอย่าง |
|---|---|
| คิดเรื่องใหม่ | `คิดไอเดีย MV แนวอวกาศ เพลงเกี่ยวกับคนที่ไม่มีที่ให้กลับ` |
| มี story แล้ว หาไอเดียซีน | `ใช้ clvr-idea ทาง "มี story แล้ว" เสนอครบทุกซีนในหน้าเดียว ห้ามเปลี่ยน story [วางบท]` |
| หาภาพจำของซีนสำคัญ | `หาไอเดียช็อตให้ซีน 3 กับ 7 ซีนละ 1 ภาพจำ [วางซีน]` |

### Screenwriter (ขั้น 1)

| ต้องการ | Prompt ตัวอย่าง |
|---|---|
| เขียนบทสั้น | `เขียนบทโฆษณากาแฟ 30 วิ ตัวละคร: ผู้หญิงวัย 25 โทน: อบอุ่น ฝนตก` |
| สร้างตัวละคร | `สร้างตัวละคร 2 คนสำหรับ MV รักโรแมนติก` |
| แตก beat sheet | `แตก beat sheet คลิป 45 วิ เรื่อง: สองคนเจอกันในร้านกาแฟ` |

### Director (ขั้น 2)

| ต้องการ | Prompt ตัวอย่าง |
|---|---|
| วาง blocking | `วาง blocking ฉากจีบในร้านกาแฟ Mali นั่งฝั่งหน้าต่าง Fah ตรงข้าม` |
| กำกับการแสดง | `กำกับฉากนี้ — Mali ตกใจแต่พยายามไม่แสดงออก` |
| จัดจังหวะ | `ปรับจังหวะ beat sheet นี้ให้ build tension ช่วงกลาง [วาง YAML]` |

### Cinematography (ขั้น 3)

| ต้องการ | Prompt ตัวอย่าง |
|---|---|
| กำหนดโทนภาพทั้งซีรีส์ | `กำหนด look bible ซีรีส์รักโรแมนติก กรุงเทพ ฤดูฝน โทน ETERNA` |
| แบ่งฉากเป็นหลายช็อต | `แตก 3 ช็อต ฉากร้านกาแฟ ผู้หญิงมองฝน รวม 15 วิ ใช้ Seedance` |
| ให้ภาพนิ่งขยับ | `[แนบภาพ] ให้เธอค่อยๆ หันมายิ้ม 5 วินาที ใช้ Veo` |
| กลับมุมกล้อง | `ช็อตก่อนถ่ายจากหลัง Mali กลับมุมให้เห็นหน้า Mali` |
| เช็กความต่อเนื่อง | `เช็กความต่อเนื่อง 5 ช็อตนี้ให้หน่อย [วาง prompts]` |
| แก้จุดที่ผิด | `ช็อต B แก้วเปลี่ยนมือ แก้พรอมต์ให้หน่อย` |
| วิเคราะห์สีจาก reference | `วิเคราะห์โทนสีจากภาพนี้ เอาไปเป็น look reference [แนบภาพ]` |
| เช็ก shot plan JSON | `เช็ก shot plan manifest นี้ให้หน่อย [วาง JSON]` |
| ถ่ายด้วย reference หลายภาพ | `[แนบ 3 ภาพ] ภาพ 1 เป็นหน้า ภาพ 2 เป็นฉาก ภาพ 3 เป็นท่า ใช้ Runway` |
| Storyboard หลายช็อต | `ทำ storyboard 4 ช็อต ฉากจีบกันในร้านกาแฟ 20 วิ Seedance 2.6` |

### Close calls

- **Look bible vs Shot prompt**: ถ้าต้องการแค่ "โทนภาพ" โดยไม่ต้องมีช็อต → look bible. ถ้าบอกจำนวนช็อตหรือวินาที → shot prompt.
- **Continuity review vs Correction**: review ตรวจทั้งหมดหาจุดผิด. correction รู้จุดผิดแล้ว แก้ให้.
- **Shot prompt vs Reverse angle**: ถ้าขอมุมใหม่ของ instant เดียวกันโดยไม่มีเวลาผ่าน → reverse angle (ต้องโหลด coverage + re-project แสง). ถ้าเป็นช็อตถัดไปที่เวลาเดินต่อ → shot prompt ธรรมดา.

## ตัวอย่าง prompt ตามระดับความซับซ้อน

### ง่ายสุด — brief สั้น ให้ clvr-mode จัดการ
```
อยากได้คลิปกาแฟ 15 วิ ผู้หญิงนั่งอ่านหนังสือเงยหน้ามองฝน
```
clvr-mode จะ classify → ส่งตรง cinematography (brief สั้น ไม่ต้องวิ่ง pipeline เต็ม)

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
อยากได้ MV 60 วิ
เรื่อง: สองคนเจอกันในร้านกาแฟ ฝนตก จากแปลกหน้ากลายเป็นคนรู้จัก
โทน: โรแมนติก สีอุ่น แสงธรรมชาติ
ใช้ Seedance 2.5
```
clvr-mode จะวิ่ง: screenwriter (เขียนบท + beat sheet) → director (blocking + performance) → cinematography (shot prompts)

### เสริม — ระบุ beat ให้ชัด
brief ที่บอก beat ชัดจะได้ผลดีกว่า:
```
แตก 3 ช็อต ฉากร้านกาแฟ 15 วิ ใช้ Seedance
beat 1: Mali ก้มอ่านหนังสือ เงยขึ้นมองฝน
beat 2: insert มือ Fah วางทับมือ Mali
beat 3: reaction Mali ยิ้มเบาๆ
```

### Pipeline example (ดูตัวอย่าง output จริง)
ดู `examples/full-pipeline-coffee-shop.md` สำหรับตัวอย่าง output ครบ pipeline

## แก้ปัญหา

| ปัญหา | วิธีแก้ |
|---|---|
| คิดไอเดียไม่ออก | ใช้ `/clvr-idea` บอกว่าเพลงหรือเรื่องเกี่ยวกับอะไร |
| ไม่รู้จะเริ่มยังไง | ใช้ `/clvr-mode` แล้วบอก brief ภาษาคน — ระบบจัดการให้ |
| อยากข้ามขั้น | บอกตรงๆ: "ไม่ต้องเขียนบท มี script แล้ว" หรือ "แตกช็อตเลย" |
| Pipeline ยาวเกินไป | brief สั้น ≤ 30 วิ ที่ไม่ต้องตัวละครซับซ้อน → clvr-mode จะส่งตรง cinematography |
| Skill โหลด reference ไม่ครบ | ระบุ use case ให้ชัด เช่น "กลับมุมกล้อง" ไม่ใช่แค่ "เขียนพรอมต์" |
| gen แล้วไม่แน่ใจว่าผ่านไหม | ส่งคลิปพร้อม prompt แล้วบอก "ตรวจคลิปให้หน่อย" — ได้คะแนนรายด้านและจุดที่ต้องแก้ |
| อยากได้ prompt สั้นลง | ค่าเริ่มต้นคือแบบละเอียด — บอก "ขอแบบสั้น" ได้เลย |
| โมเดลทำไม่ครบตาม prompt | มักเป็นเพราะ action แน่นเกินเวลา — บอก "เช็กงบ action" หรือเพิ่มความยาวคลิป |
| แสงกลับมุมแล้วผิด | ต้องระบุ landmark แสงให้ชัด เช่น "หน้าต่างทิศตะวันตก" ไม่ใช่ "แสงจากซ้าย" |
| ตัวละครลอย (floating) | ระบุ contact points: "เท้าบนพื้นหิน" ไม่ใช่แค่ "ยืนอยู่" |
| AI แสดงอารมณ์ไม่ออก | ใช้ action ไม่ใช่ emotion: "ไหล่ตก หน้าก้มมองมือ" ไม่ใช่ "เศร้า" |
| Continuity ไม่จับ state ข้ามช็อต | ระบุ entry/exit state ที่สำคัญ เช่น "แก้วอยู่มือขวา" "หนังสือเปิด" |
| ไม่รู้จะใช้ model ไหน | ไม่ระบุก็ได้ — skill จะใช้ core template ที่ไม่ผูก model |
| Prompt ภาษาผสมไม่ลงตัว | ค่าเริ่มต้นคือโน้ตไทย พรอมต์อังกฤษ — บอก "ทั้งหมดภาษาไทย" หรือ "ทั้งหมดอังกฤษ" ถ้าต้องการเปลี่ยน |
| Shot plan validation FAIL | แก้ manifest JSON ตาม error ที่รายงาน ไม่ใช่แก้ prompt |

## ตอบ

นำด้วยคำตอบ ให้ prompt ตัวอย่างในโค้ดบล็อกไม่เกิน 1 อัน สั้น เว้นแต่ผู้ใช้ขอรายละเอียดทั้งหมด
