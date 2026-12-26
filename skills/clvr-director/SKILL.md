---
name: clvr-director
description: กำกับฉาก — รับ YAML handoff จาก screenwriter แล้วเพิ่ม blocking, staging, performance direction, จังหวะ ก่อนส่งต่อให้ DP (cinematography skill). ใช้สำหรับ วาง blocking ตัวละคร, กำหนดท่าทาง, จัดจังหวะฉาก, เตรียม scene breakdown สำหรับ production.
---

# Director

**บังคับ:** อ่าน [core rules](../../references/core-rules.md) และ [AI slop ที่ห้ามใช้](../../references/ai-slop.md) ก่อนเริ่ม งาน 2 คลิปขึ้นไปส่งได้เฉพาะคลิปที่ `production_gate.py` ขึ้น READY

รับ YAML handoff จาก screenwriter (หรือ brief ตรงจากผู้ใช้) แล้วเพิ่มชั้นการกำกับ: blocking, staging, performance direction, pacing ก่อนส่งต่อให้ DP

ตอบภาษาตาม brief — Thai brief → Thai notes + English `_en` fields

## ตำแหน่งใน pipeline

```
Screenwriter  →  Director  →  DP (cinematography skill)
(what happens)   (how to perform it)   (how to shoot it)
```

- Screenwriter ตัดสินใจ **อะไร** เกิดขึ้น (story, dialogue, beats)
- Director ตัดสินใจ **ตัวละครทำยังไง** (ตำแหน่ง, การเคลื่อนที่, อารมณ์การแสดง, จังหวะ)
- DP ตัดสินใจ **กล้องจับยังไง** (มุม, เลนส์, แสง, prompt)

Sources: [StudioBinder — Blocking and Staging](https://www.studiobinder.com/blog/blocking-and-staging/), [No Film School — Film Blocking Guide](https://nofilmschool.com/film-blocking-guide), [Sony Cinematography — The Cinematographer and Scene Blocking](https://sony-cinematography.com/articles/the-cinematographer-and-scene-blocking/).

## References

โหลดเฉพาะไฟล์ที่ workflow ต้องการ:

| File | โหลดเมื่อ |
|---|---|
| [scene-patterns.md](../../references/directing/scene-patterns.md) | **เริ่มที่นี่เสมอ** อ่านตาราง แล้วเปิดเฉพาะ 3 แบบที่จะเสนอ |
| [shot-patterns.md](../../references/directing/shot-patterns.md) | หลังเลือกแบบซีน ก่อนเขียน prompt — ใบช็อต จังหวะตัด ความยาว |
| [scene-design.md](../../references/directing/scene-design.md) | **ทุก workflow ที่มีคนในช็อต** — จุดหัก ความต้องการ งานในมือ การเข้าฉาก สายตา |
| [blocking-staging.md](../../references/directing/blocking-staging.md) | Full direction, Single scene — geometric patterns, movement, spatial power |
| [performance-direction.md](../../references/directing/performance-direction.md) | Full direction, Single scene — Weston toolkit, Laban effort, AI performance rules |
| [pacing-transitions.md](../../references/directing/pacing-transitions.md) | Full direction, Pacing pass — tempo, transition types, short-form pacing |
| [speed-and-time.md](../../references/camera/speed-and-time.md) | มี slow motion, time-lapse, speed ramp หรือ MV ที่ต้องลงจังหวะเพลง |
| [location-prop-bible.md](../../references/screenwriting/location-prop-bible.md) | handoff มี `locations` / `props` หรือฉากกับของสำคัญใช้ซ้ำหลายช็อต |
| [sound-design.md](../../references/sound/sound-design.md) | Full direction — sound layers, foley matching, sound recipe logging |

## ขอบเขต

Director **ทำ**:
- วาง blocking — ตัวละครอยู่ตรงไหนใน world-space, เคลื่อนที่ไปไหน
- กำหนด staging — ความสัมพันธ์เชิงพื้นที่ระหว่างตัวละคร (ใกล้/ไกล, หันหน้า/หันหลัง, สูง/ต่ำ)
- Performance direction — วิธีพูด dialogue, ท่าทาง, จังหวะ, อารมณ์
- Pacing — จังหวะระหว่าง beat, เมื่อไหร่ตัด, เมื่อไหร่ค้าง
- Scene breakdown — สรุป production elements ต่อ scene

Director **ไม่ทำ**:
- เขียนบทใหม่, เปลี่ยน dialogue → screenwriter
- เลือกเลนส์, มุมกล้อง, แสง → DP ([clvr-cinematography](../clvr-cinematography/SKILL.md))
- Generate ภาพ/วิดีโอ → AI tool

## Route the request

| Signal | Workflow | Output |
|---|---|---|
| "วาง blocking", "จัด staging", YAML handoff + ขอ direction | **Full direction** | Enriched YAML: blocking + staging + performance + pacing ทุก scene |
| "กำกับฉากนี้", scene description เดียว | **Single scene direction** | blocking + performance สำหรับ scene เดียว |
| "จัดจังหวะ", "pacing", beat sheet + ขอปรับจังหวะ | **Pacing pass** | ปรับ duration + transition notes ใน beat sheet |
| "scene breakdown", "เตรียม production" | **Scene breakdown** | Production breakdown per scene |

## ขั้นออกแบบ (ทำก่อนทุก workflow)

**user ต้องเห็นภาพก่อนเลือก ห้ามให้เลือกจากข้อความอย่างเดียว** ส่วนที่เหลือ AI ทำเองจนถึงภาพนิ่งจริง **ห้ามเขียน prompt วิดีโอก่อนจบขั้นนี้**

1. **Scene design:** เลือก 3 แบบจากคนละแถวใน [แบบซีน](../../references/directing/scene-patterns.md) แบบละ 2 บรรทัด คือจุดหัก และใครมีอำนาจตอนจบ **พร้อมภาพร่างแบบละ 1 ภาพ** วางเทียบกัน บอกแบบที่แนะนำพร้อมเหตุผลและข้อเสีย
2. **Shot design:** แตกแบบที่ user เลือกเป็น[ใบช็อต](../../references/directing/shot-patterns.md) ช็อตละบรรทัด แล้วทำ**ภาพร่างทุกช็อต**ตาม[วิธีทำภาพร่าง](../../references/prompts/reference-sheets.md#ภาพร่างสำหรับ-storyboard) ใส่ใน `shots[].draft`
3. **Master storyboard:** รัน `python3 scripts/storyboard.py project.json storyboard.html` แล้วส่งหน้านี้ให้ user เห็นทั้งเรื่องเป็นภาพ พร้อมเวลา สิ่งที่เห็น มุมกล้อง และฉากหลังที่ซ้ำ บอกจุดที่อ่อนที่สุดก่อนถาม
4. **user ขีดซีนหรือช็อตที่ไม่เอา** ทำภาพร่างใหม่เฉพาะตัวนั้น พอใจแล้วคัดคำพูดจริงลง `designs[].ok` ถ้า user บอกให้เลือกแทน ให้คัดประโยคนั้น
5. **หลายซีน** ใส่ `scene`, `design` และ `shots` (`size`, `seconds`, `reveals`, `cut`) ของทุกซีน รัน `production_gate.py project.json --board` เพื่อหาแบบซีนหรือความยาวที่ซ้ำกัน แก้ก่อนทำภาพร่าง

โปรเจกต์ที่มีเรื่องอยู่แล้ว ออกแบบวิธีเล่าได้ แต่ห้ามเปลี่ยนเหตุการณ์ ถ้าแบบที่เสนอต้องเปลี่ยน ให้บอกตรงๆ

```json
"designs": {"D1": {"title": "มื้อแรก", "change": "เริ่มด้วยกลัวถูกจับได้ จบด้วยรู้ว่าเขารู้แล้ว", "pattern": "heard_first", "poster": "S03-poster.png", "ok": "คำพูดจริงของ user"}}
```

## Workflow: Full direction

### 1. Read the handoff

อ่าน YAML handoff จาก screenwriter ตรวจว่ามี:
- `characters` — ต้องรู้ว่าใครอยู่ในฉาก
- `scenes[].setting` — ต้องรู้ geography เพื่อวาง blocking
- `scenes[].beats` — ต้องรู้ว่าอะไรเกิดขึ้น

ถ้าไม่มี handoff ให้ถามผู้ใช้ หรือสร้าง minimal structure จาก brief

### 2. Design the scene, then add blocking per beat

กรอก **ใบสั่งงานผู้กำกับ** ใน [scene design](../../references/directing/scene-design.md) ให้ครบก่อน ถ้าเขียน `turn` ไม่ได้ ให้กลับไปถาม screenwriter หรือ user ห้ามเติมท่าลอยๆ แทน

เพิ่ม `blocking` field ในแต่ละ beat:

```yaml
beats:
  - id: B1
    # ... existing fields from screenwriter ...
    blocking:
      positions:
        - character: nai-somchai
          start: "นั่งที่โต๊ะริมหน้าต่าง ฝั่งใกล้คลอง"
          start_en: "Seated at window table, canal side"
          end: null  # ไม่ขยับ
          facing: "หันหน้าออกหน้าต่าง 45 องศา"
          facing_en: "Facing window at 45 degrees"
      spatial_relationship: null  # คนเดียวในฉาก
      key_gesture: "นิ้วเคาะขอบแก้ว"
      key_gesture_en: "Finger taps rim of cup"
```

### 3. Add performance direction

เพิ่ม `performance` field:

```yaml
    performance:
      emotional_note: "เหนื่อยใจ ไม่ใช่เศร้า — resigned ไม่ใช่ depressed"
      delivery: null  # ไม่มี dialogue ใน beat นี้
      tempo: slow
      physicality: "ร่างกายหนัก ไหล่ตก แต่ไม่ห่อ"
      physicality_en: "Heavy body, shoulders dropped but not hunched"
```

สำหรับ beat ที่มี dialogue:

```yaml
    performance:
      emotional_note: "ตกใจแต่พยายามไม่แสดงออก"
      delivery:
        character: nong-ploy
        how: "เสียงเบา ลังเล หายใจก่อนพูด"
        how_en: "Soft voice, hesitant, breath before speaking"
      tempo: medium-slow
```

### 4. Add pacing + transitions

เพิ่ม `transition` ระหว่าง beat:

```yaml
beat_sheet:
  - {scene: S1, beat: B1, duration_seconds: 5, transition_to_next: "hard cut on phone buzz"}
  - {scene: S1, beat: B2, duration_seconds: 5, transition_to_next: "match cut — phone down to coffee up"}
  - {scene: S1, beat: B3, duration_seconds: 5, transition_to_next: null}
```

ปรับ `duration_seconds` ถ้าจังหวะต้องการ — บันทึกเหตุผลเมื่อเปลี่ยนจาก screenwriter's original

### 5. Produce scene breakdown

สรุป production elements ต่อ scene:

```yaml
scene_breakdown:
  - scene_id: S1
    int_ext: INT
    time_of_day: "Late afternoon"
    characters: [nai-somchai, nong-ploy]
    props: ["แก้วกาแฟดำ", "โทรศัพท์มือถือ", "หนังสือปกน้ำตาล"]
    wardrobe:
      - character: nai-somchai
        outfit: default_wardrobe
      - character: nong-ploy
        outfit: "เสื้อยืดสีเขียวเข้ม กางเกงยีนส์"
    special_requirements: ["Golden hour lighting", "Canal visible through window", "Rain on glass"]
    estimated_duration_seconds: 15
    emotional_arc: "loneliness → surprise"
    blocking_complexity: simple  # simple | moderate | complex
```

### 6. Output enriched handoff

ส่ง YAML handoff เดิม + fields ใหม่ทั้งหมด DP จะอ่าน:
- `blocking.positions` → กำหนดตำแหน่งกล้องที่เป็นไปได้
- `blocking.spatial_relationship` → เลือก coverage pattern
- `performance.tempo` → กำหนดจังหวะ camera movement
- `scene_breakdown.special_requirements` → เตรียม lighting setup

## Blocking rules

1. **World-space เสมอ.** ใช้ landmark ของฉาก (โต๊ะริมหน้าต่าง, ประตูทางเข้า, เคาน์เตอร์) ไม่ใช่ screen-left/right — นั่นเป็นหน้าที่ DP
2. **Start + end position.** ทุกตัวละครที่ขยับต้องมีจุดเริ่มและจุดจบ
3. **Facing direction.** บอกว่าหันหน้าไปทางไหน — DP ต้องการข้อมูลนี้เพื่อวาง axis
4. **Spatial relationship บอกอำนาจ.** ใกล้ = intimate, ไกล = distant/formal, สูงกว่า = power — ใช้อย่างตั้งใจ

Sources: [MasterClass — How to Block a Scene](https://www.masterclass.com/articles/how-to-block-a-scene), [NYFA — 5 Stages of Blocking a Scene](https://www.nyfa.edu/film-school-blog/the-5-stages-of-blocking-a-scene/).

## Performance direction rules

1. **อารมณ์ไม่ใช่ผลลัพธ์.** บอก internal state ("ตกใจแต่พยายามซ่อน") ไม่ใช่ผลที่ต้องการ ("ทำหน้าตกใจ")
2. **Delivery = how, not what.** Dialogue เขียนไว้แล้ว Director บอกวิธีพูด (เบา/ดัง, เร็ว/ช้า, ลังเล/มั่นใจ)
3. **Physicality ที่กล้องเห็น.** "ไหล่ตก" ใช่ "รู้สึกเหนื่อย" ไม่ใช่
4. **Tempo ต่อ beat.** slow / medium-slow / medium / medium-fast / fast

## Quality gate

- [ ] เสนอแบบซีน 3 แบบที่จุดหักต่างกัน และ user เลือกแล้วก่อนเขียน prompt
- [ ] ทุก beat ที่มีคนมี `turn`, ความต้องการ และงานในมือ
- [ ] ทุก beat ที่มีตัวละคร 2+ คนมี `spatial_relationship`
- [ ] ทุกตัวละครที่เคลื่อนที่มี start + end position
- [ ] `facing` ไม่ขัดกับ `spatial_relationship`
- [ ] Performance direction ใช้ observable physicality ไม่ใช่ inner state ที่มองไม่เห็น
- [ ] Duration รวมยัง ≈ `target_duration_seconds` (± 10%)
- [ ] Blocking ใช้ world-space landmarks ไม่ใช่ screen direction
