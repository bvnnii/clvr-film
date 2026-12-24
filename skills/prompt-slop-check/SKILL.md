---
name: prompt-slop-check
description: ด่านก่อน gen (pre-production) — ตรวจ prompt ภาพนิ่งและวิดีโอว่าเป็น AI slop ไหม แล้วเขียนใหม่จนผ่าน บังคับใช้ทุกครั้งก่อนส่งหรือ gen prompt แม้มีช็อตเดียว. Use for เช็ก slop ใน prompt, prompt ดูเป็น AI, prompt ลอยๆ, ตรวจ prompt ก่อน gen.
---

# Prompt Slop Check — ก่อน gen

**บังคับทุก prompt** ([กฎข้อ 16](../../references/core-rules.md)) ทั้งภาพนิ่งและวิดีโอ ทั้งช็อตเดียวและทั้งเรื่อง ผู้ใช้ไม่ต้องสั่ง ยังไม่ CLEAR ห้าม gen และห้ามส่ง prompt ให้ user

อ่าน [AI slop](../../references/ai-slop.md) ทั้งไฟล์ก่อนเริ่ม

## ขั้นตอน

1. **รันตัวตรวจคำ** แก้ทุกข้อที่ FAIL โดย **เขียนสิ่งที่กล้องเห็นแทน** ห้ามแค่ลบคำหรือเปลี่ยนเป็นคำพ้อง
2. **ตอบ 12 ข้อด้วยหลักฐานจาก prompt** (งานที่มี `project.json` ตอบเอง 4 ข้อ) คัดวลีจริงมาข้อละหนึ่งวลี ห้ามซ้ำ หาวลีไม่ได้ แปลว่า prompt ยังไม่ได้กำกับข้อนั้น ให้กลับไปเขียน
3. **ลองสลับเรื่อง** เปลี่ยนชื่อตัวละครและสถานที่เป็นของเรื่องอื่น ถ้ายังใช้ได้ทั้งประโยค ให้เขียนใหม่
4. **รันซ้ำ** จนได้ `PROMPT-SLOP CLEAR [รหัส]` แล้วแนบบรรทัดนั้นกับ prompt

แก้ 3 รอบแล้วยังไม่ผ่าน ให้หยุด ปัญหาอยู่ที่ซีน ไม่ใช่คำ กลับไป [scene design](../../references/directing/scene-design.md) แล้วบอก user ว่าช็อตนี้ขาดอะไร

## สิบสองข้อ: วลีที่ต้องหาให้เจอ

| ข้อ | วลีต้องแสดงว่า | ตัวอย่าง |
|---|---|---|
| `empty_shot` | มีบางอย่างเปลี่ยนในช็อต | `the smile goes before she turns` |
| `camera_drift` | กล้องล็อก หรือขยับเพราะอะไรและหยุดตรงไหน | `focus shifts past her to an older woman` |
| `sourceless_light` | แสงมาจากไหน ตกตรงไหน หรือส่วนไหนมืด | `the other side is dark` |
| `anywhere_place` | รายละเอียดที่มีเฉพาะเรื่องนี้ | `repaired with one mismatched hinge` |
| `dead_people` | คนทำหรือตอบสนองอะไร | `steps out of her way before being asked` |
| `plastic` | เนื้อผิว ผ้า หรือร่องรอยใช้งาน | `the hem is grey from the wet steps` |
| `morph` | สภาพที่ต้องคงเดิม | `the gate is closed` |
| `sameness` | จังหวะที่ต่างจากส่วนอื่น | `she turns too fast, and the lamp swings` |
| `stock_face` | จุดจำของคนนี้ที่ไม่ใช่ชุดหรือทรงผม | `a mole under her left eye` |
| `dead_cut` | สิ่งที่ช็อตนี้ส่งต่อให้ช็อตถัดไป | `she hears a key turn and looks down` |
| `flat_space` | ของที่อยู่ระหว่างกล้องกับคน หรือระยะที่ต่างกัน | `past the edge of a wet stone pillar` |
| `vacuum_sound` | เสียงจากสิ่งที่เห็น | `her heel scrapes wet stone` |

งานหลายช็อตต้องมี `marks` ของตัวละครทุกคน และ `cut` ของทุกช็อตหลังช็อตแรก ([AI slop ข้อ 9–10](../../references/ai-slop.md#3-slop-สิบสองแบบ))

ภาพนิ่งตอบ 7 ข้อ: `empty_shot` (อะไรกำลังเกิด), `sourceless_light`, `anywhere_place`, `dead_people`, `plastic`, `stock_face`, `flat_space` ช็อตที่ไม่มีคนข้าม `dead_people`, `plastic` และ `stock_face` ได้

## คำสั่ง

ช็อตเดียวหรือภาพนิ่ง:
```bash
python3 scripts/slop_check.py prompt shot.txt --seconds 8 --proof proof.json
python3 scripts/slop_check.py prompt still.txt --still --proof proof.json      # เพิ่ม --no-people ถ้าไม่มีคน
```

งาน 2 คลิปขึ้นไป รัน `production_gate.py` ตัวเดียวพอ ตอบเองแค่ **4 ข้อ** ในช่อง `prompt_slop` อีก 8 ข้อด่านอ่านจากช่องที่กรอกไว้แล้ว:
```json
"prompt_slop": {"anywhere_place": "repaired with one mismatched hinge", "plastic": "the hem is grey from the wet steps",
                "flat_space": "past the edge of a wet stone pillar", "vacuum_sound": "her heel scrapes wet stone"}
```

| ข้อ | ด่านอ่านจาก |
|---|---|
| `empty_shot` | `turn`, `shots[].reveals` |
| `camera_drift` | `shots[].move`, `shots[].viewpoint` |
| `sourceless_light` | `lighting`, `shots[].light` |
| `dead_people` | `staging[].doing`, `tail` |
| `morph` | `start`, `end` |
| `stock_face` | `marks` |
| `dead_cut` | `shots[].cut` |
| `sameness` | ความซ้ำของช็อต และจำนวนคำกลุ่ม soft, gentle, slow |

ถ้ารันสคริปต์ไม่ได้ ให้ส่งได้แค่ร่างที่ขึ้นหัวว่า `ร่าง — ยังไม่ผ่าน prompt-slop-check ห้าม gen`

## Quality gate

- [ ] ได้บรรทัด CLEAR จากสคริปต์จริง ไม่ได้พิมพ์เอง
- [ ] แก้ prompt หลังผ่านแล้ว ต้องตรวจใหม่ รหัสจะเปลี่ยน
- [ ] วลีที่ตอบตรงกับความหมายของข้อนั้น **สคริปต์ตรวจได้แค่ว่ามีวลีอยู่จริง ไม่รู้ว่าตอบถูกความหมายไหม**
- [ ] ไม่ได้บอก user ว่า CLEAR แปลว่าภาพจะดี ภาพจริงตรวจด้วย [video-slop-check](../video-slop-check/SKILL.md)
