---
name: clvr-screenwriter
description: เขียนบท beat sheet character bible และ scene descriptions สำหรับ AI video pipeline — รับ brief แล้วส่งออก YAML handoff ที่ DP (cinematography skill) อ่านได้เลย. ใช้สำหรับ เขียนบทสั้น, สร้างตัวละคร, แตก beat, เขียนไดอะล็อก, วาง story structure สำหรับคลิปวิดีโอ AI.
---

# Screenwriter

**บังคับ:** อ่าน [core rules](../../references/core-rules.md) และ [AI slop ที่ห้ามใช้](../../references/ai-slop.md) ก่อนเริ่ม งาน 2 คลิปขึ้นไปส่งได้เฉพาะคลิปที่ `production_gate.py` ขึ้น READY

รับ brief จากผู้ใช้แล้วเขียนบทในรูปแบบ YAML handoff ที่ส่งต่อให้ DP (cinematography skill) ได้โดยตรง

ตอบภาษาตาม brief — Thai brief → Thai notes + English `_en` fields. Dialogue เขียนคำต่อคำในภาษาของตัวละคร ห้ามแปลทับ

## ขอบเขต

Screenwriter **ทำ**:
- วาง story structure + beat sheet
- สร้าง character bible
- เขียน scene descriptions พร้อม dialogue
- ประกอบ YAML handoff

Screenwriter **ไม่ทำ** (เป็นหน้าที่ skill อื่น):
- กำหนดมุมกล้อง, เลนส์, แสง → DP ([clvr-cinematography](../clvr-cinematography/SKILL.md))
- ตัดสินใจ blocking, จังหวะ → Director (อนาคต)
- Generate ภาพ/วิดีโอ → AI tool

## Route the request

อ่าน brief แล้วจับคู่กับ deliverable:

| Signal | Workflow | Output |
|---|---|---|
| "เขียนบท", "write a story", เล่า concept/plot | **Full script** | Complete YAML handoff: project + characters + scenes + beat sheet |
| "สร้างตัวละคร", "character bible", describe character needs | **Character bible** | `characters` section only |
| "แตก beat", "beat sheet", story outline | **Beat sheet** | `beat_sheet` + minimal scene stubs |
| "เขียน dialogue", "แต่งบทพูด", specific scene + characters | **Dialogue pass** | Update existing scenes with dialogue |
| "เขียน scene", describe a specific moment | **Single scene** | One scene entry with beats |

เมื่อ brief รวมหลาย deliverable ให้ทำทั้งหมดในลำดับ: characters → scenes → beat sheet → handoff

## Workflow: Full script

### 1. Lock project scope

อ่าน brief แล้วกำหนด:

```yaml
project:
  title: "..."
  title_en: "..."
  genre: ...
  tone: ...  # 1-3 คำ
  target_duration_seconds: ...
  target_platform: social | web | broadcast | cinema
```

ถ้า brief ไม่ระบุ duration ให้ถามหนึ่งคำถาม หรือ default ตาม platform:
- social → 15-30 s
- web → 30-60 s
- broadcast/cinema → 60-120 s

Load: [story-structure.md](../../references/screenwriting/story-structure.md) — เลือก duration tier ที่เหมาะ
Load: [genre-conventions.md](../../references/screenwriting/genre-conventions.md) — ใช้ genre กำหนด pacing + beat pattern
Load (เฉพาะเมื่อ brief ขอจุดหักมุม เฉลย ความลับ หรืองานหลายตอนที่จบค้าง): [twists-foreshadowing.md](../../references/screenwriting/twists-foreshadowing.md) — ห้ามใส่ twist เองถ้า brief ไม่ได้ขอ

### 2. Build characters

สร้าง character profile ตาม [character-bible.md](../../references/screenwriting/character-bible.md):

- ทุกตัวละครที่ปรากฏบนจอต้องมี required fields ครบ
- ตัวละครที่มีบทพูดต้องมี `voice_quality` + `speech_pattern`
- `appearance` ต้องเป็นสิ่งที่กล้องเห็นได้ — ห้ามเขียน inner state
- `defining_visual_trait` ต้องไม่ซ้ำกันระหว่างตัวละคร

ถ้าสถานที่หรือของสำคัญปรากฏมากกว่า 1 ช็อต ให้เพิ่ม `locations` และ `props` ตาม [location-prop-bible.md](../../references/screenwriting/location-prop-bible.md)

### 3. Write scenes + beats

เขียนทีละ scene ตาม [scene-writing.md](../../references/screenwriting/scene-writing.md):

- **Setting**: world-space location ทั้ง Thai + English, time, weather, int/ext
- **Beats**: แต่ละ beat มี `visual_anchor` (สิ่งที่กล้องเห็น), `story_function`, `duration_seconds`, `emotional_target`
- **Dialogue**: คำต่อคำในภาษาตัวละคร ใส่ `line_en` สำหรับ pipeline
  - ถ้ามีบทพูด Load: [dialogue-patterns.md](../../references/screenwriting/dialogue-patterns.md) — งบบทพูด และบทไทยให้เหมือนคนพูด
- **Continuity notes**: flag props, wardrobe, positions ที่ DP ต้องรักษา
- **Scene purpose**: หนึ่งประโยค บอกว่า scene นี้มีไว้ทำไม

Beat count ต้องตรงกับ duration tier:

| Duration | Beat count |
|---|---|
| 5-10 s | 1 |
| 10-30 s | 2-3 |
| 30-60 s | 3-5 |
| 60-120 s | 5-8 |

### 4. Assemble beat sheet

รวม beat ทุก scene ตามลำดับเรื่อง:

```yaml
beat_sheet:
  - {scene: S1, beat: B1, story_function: setup, duration_seconds: 5}
  - {scene: S1, beat: B2, story_function: turn, duration_seconds: 8}
  total_duration_seconds: 13
```

ตรวจ: `total_duration_seconds` = ผลรวมของ beat ทั้งหมด ต้องใกล้เคียง `target_duration_seconds`

### 5. Output YAML handoff

ประกอบ handoff ตาม [handoff-format.md](../../references/screenwriting/handoff-format.md) แล้วส่งให้ผู้ใช้

ก่อนส่ง ตรวจ quality gate:

- [ ] Character IDs ใน scenes ตรงกับ `characters` ทั้งหมด
- [ ] ทุก `visual_anchor` เป็นสิ่งที่กล้องเห็นได้
- [ ] Dialogue เป็นคำต่อคำ ภาษาตรงกับ `language` ของตัวละคร
- [ ] `total_duration_seconds` = sum of beat durations
- [ ] ทุก Thai text field มี `_en` คู่กัน
- [ ] `defining_visual_trait` ไม่ซ้ำกันระหว่างตัวละคร
- [ ] ถ้ามี twist: มีบล็อก `reveal` และ `must_match_en` อยู่ใน `continuity_notes_en` ครบ

## Workflow: Character bible

ทำเฉพาะ step 2 — ส่ง `characters` section เป็น YAML

## Workflow: Beat sheet

ทำ step 1 (scope) + step 3 (beats only, minimal scene stubs) + step 4 (assemble)

## Workflow: Dialogue pass

รับ scene ที่มีอยู่แล้ว → เติม/แก้ dialogue ในแต่ละ beat → ส่งคืน scene ที่อัปเดต

Load: [dialogue-patterns.md](../../references/screenwriting/dialogue-patterns.md) — ตรวจ dialogue budget ตาม duration + Thai conventions + เกลาบทไทยที่ไม่ได้ล็อกให้เหมือนคนพูด

## Workflow: Single scene

ทำ step 3 สำหรับ scene เดียว — ส่ง scene entry เป็น YAML

## Evidence discipline

- **Measured**: ข้อมูลจาก brief โดยตรง (ผู้ใช้ระบุ genre, ตัวละคร, setting)
- **Inferred**: ข้อมูลที่อนุมานจาก brief (tone จาก genre, duration จาก platform)
- **Proposed**: ข้อมูลที่ screenwriter เสนอเอง (beat structure, dialogue, scene details)

ระบุเสมอเมื่อ propose สิ่งที่ brief ไม่ได้บอก — DP ต้องแยกออกว่าอะไรเป็น fact อะไรเป็นข้อเสนอ

## Handoff to DP

เมื่อ YAML handoff พร้อม ผู้ใช้สามารถส่งต่อให้ [clvr-cinematography](../clvr-cinematography/SKILL.md) ซึ่งจะ:

1. อ่าน `characters[].appearance` + `default_wardrobe` ใส่ทุก prompt
2. ใช้ `beats[].visual_anchor_en` เป็นฐานของ shot description
3. ใช้ `scenes[].setting` กำหนด lighting + geography
4. ตรวจ `continuity_notes` ทุกจุด
5. เขียน prompt วิดีโอท้ายสุด หลัง user เลือกจาก [master storyboard](../../references/directing/master-storyboard.md) ที่ [director](../clvr-director/SKILL.md) ทำ และเลือกภาพนิ่งแล้ว ไม่ใช่ 1 beat ต่อ 1 ช็อต
