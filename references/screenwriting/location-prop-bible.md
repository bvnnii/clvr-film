# Location & Prop Bible

คู่กับ [character bible](character-bible.md): ล็อกสถานที่และของสำคัญให้เหมือนเดิมทุกช็อต ใช้เมื่อฉากหรือพร็อพปรากฏมากกว่า 1 ช็อต งานช็อตเดียวไม่ต้องทำ

## หลักการ

1. **Landmark ก่อนบรรยากาศ** ระบุสิ่งที่ยึดตำแหน่งได้ เช่น ประตู หน้าต่าง เคาน์เตอร์
2. **World-space เท่านั้น** ใช้ทิศหรือความสัมพันธ์ระหว่าง landmark ไม่ใช้ซ้าย/ขวาของจอ
3. **Fixed แยกจาก mutable** สิ่งที่ห้ามเปลี่ยนกับสิ่งที่เปลี่ยนตามเรื่อง
4. **ไม่แต่งพื้นที่ที่ไม่เคยเห็นเป็นข้อเท็จจริง** ใช้ `evidence: proposed`

## Location fields

| Field | บังคับ | คืออะไร |
|---|---|---|
| `id` | ใช่ | slug ไม่ซ้ำ |
| `name` / `name_en` | ใช่ | ชื่อสถานที่ |
| `description_en` | ใช่ | ประโยคที่ DP ใช้ใน prompt ได้เลย |
| `landmarks` | ใช่ อย่างน้อย 3 | ของที่ไม่ขยับ พร้อมตำแหน่ง |
| `light_sources` | ใช่ | แหล่งแสงและตำแหน่งในฉาก |
| `materials_en` | ใช่ | พื้น ผนัง เฟอร์นิเจอร์ |
| `camera_access` | แนะนำ | จุดที่กล้องยืนได้จริง |
| `ambience_en` | แนะนำ | เสียงพื้นของสถานที่ |
| `mutable` | แนะนำ | สิ่งที่เปลี่ยนได้ เช่น ฝน ไฟ คนเดินผ่าน |
| `reference_images` | ถ้ามี | ภาพที่อนุมัติแล้ว |
| `evidence` | ใช่ | measured / inferred / proposed |

## Prop fields

ทำเฉพาะ **hero prop**: ของที่ตัวละครจับ ของที่เรื่องหมุนรอบ หรือของที่คนดูจะสังเกตถ้าเปลี่ยน

| Field | บังคับ | คืออะไร |
|---|---|---|
| `id`, `name`, `name_en` | ใช่ | ตัวตน |
| `appearance_en` | ใช่ | รูปทรง วัสดุ สี ขนาดเทียบมือ |
| `distinctive_mark_en` | ใช่ | จุดสังเกตพร้อมตำแหน่ง |
| `owner` | ถ้ามี | character id |
| `states` | ใช่ | สภาพทั้งหมดที่เกิดได้ เช่น closed, open |
| `state_by_beat` | ถ้าเปลี่ยน | สภาพ ตำแหน่ง และผู้ถือ เมื่อ **จบ** แต่ละ beat |
| `evidence` | ใช่ | measured / inferred / proposed |

## Format

ตัวอย่างสมมติ ไม่ใช่ canon ของ MAYBEE

```yaml
locations:
  - id: book-cafe
    name: "ร้านกาแฟหนังสือ"
    name_en: "Book café"
    description_en: "Small rainy-day book café with a wooden table between a tall window and an open aisle"
    landmarks:
      - {id: window, position_en: "center of the west wall, floor to ceiling"}
      - {id: table, position_en: "beside the window, long side running north to south"}
      - {id: counter, position_en: "along the north wall"}
      - {id: entrance, position_en: "south end of the east wall"}
    light_sources:
      - {id: daylight, position_en: "west window", quality_en: "soft overcast daylight"}
      - {id: lamp, position_en: "above the counter", quality_en: "small warm practical"}
    materials_en: "dark oak floor, off-white plaster, worn walnut table"
    camera_access: ["east aisle", "south of the table", "in front of the counter"]
    ambience_en: "rain on glass, distant cups, low room hum"
    mutable: ["rain intensity", "background customers", "lamp on or off"]
    reference_images: []
    evidence: proposed

props:
  - id: brown-book
    name: "หนังสือปกน้ำตาล"
    name_en: "Brown clothbound book"
    appearance_en: "Hand-sized hardcover, faded brown cloth, cream pages"
    distinctive_mark_en: "Small tear at the top of the spine"
    owner: mali
    states: [open, closed]
    state_by_beat:
      - {beat: B1, state: open, position_en: "on the table in front of the north seat", held_by: null}
      - {beat: B2, state: closed, position_en: "same place on the table", held_by: mali}
    evidence: proposed
```

ใน `scenes[].setting` เพิ่ม `location_id: book-cafe` เพื่อชี้มาที่นี่ และคง `location` / `location_en` ไว้ตามเดิม

## ใครใช้อะไร

| ขั้น | ใช้ |
|---|---|
| Screenwriter | สร้าง `locations` และ `props` |
| Director | วาง blocking จาก `landmarks`; อัปเดต `state_by_beat` |
| DP | ใส่ `description_en`, landmark และแสงที่อยู่ในเฟรมลง prompt; เช็ก `state_by_beat` ทุก cut |
| ภาพอ้างอิง | [reference sheets](../prompts/reference-sheets.md) |

DP ใส่เฉพาะ landmark ที่มุมนั้นมองเห็น ไม่ลอกทั้ง bible ลง prompt

## Quality gate

- [ ] สถานที่ที่ใช้ซ้ำมี landmark อย่างน้อย 3 จุด และตำแหน่งไม่ขัดกัน
- [ ] แสงทุกแหล่งมีตำแหน่งในฉาก
- [ ] ไม่มีซ้าย/ขวาของจอ
- [ ] `location_id` และ `owner` ชี้ไป id ที่มีจริง
- [ ] `state_by_beat` ใช้เฉพาะค่าใน `states` และไม่กระโดดโดยไม่มี action
- [ ] รายละเอียดที่แต่งเพิ่มเป็น `proposed`
