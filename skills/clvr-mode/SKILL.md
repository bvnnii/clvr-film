---
name: clvr-mode
description: "Clover Film orchestrator — รับ brief ภาษาคนแล้ววิ่ง pipeline ให้จบ: screenwriter → director → cinematography. ไม่ต้องเลือก skill เอง ไม่ต้องรู้จัก pipeline. ใช้สำหรับทุก request ที่ต้องการ output เป็น shot prompt, beat sheet, หรือ production-ready YAML."
---

# Clover Film Mode

**บังคับ:** อ่าน [core rules](../../references/core-rules.md) และ [AI slop ที่ห้ามใช้](../../references/ai-slop.md) ก่อนเริ่ม งาน 2 คลิปขึ้นไปส่งได้เฉพาะคลิปที่ `production_gate.py` ขึ้น READY

Orchestrator ของ clvr-film skill pack. รับ brief จาก user แล้วจัดการ pipeline ให้จบโดยอัตโนมัติ.

## หลักการ

1. **User ไม่ต้องรู้จัก pipeline** — แค่บอกสิ่งที่อยากได้
2. **ถามเท่าที่จำเป็น** — default ได้ก็ default ถามเฉพาะสิ่งที่กระทบ output จริงๆ
3. **ข้ามขั้นได้** — ถ้า user มี input พร้อมแล้ว ไม่ต้องเริ่มจากต้น
4. **Output สุดท้ายคือสิ่งที่ user ใช้ได้เลย** — shot prompts, YAML handoff, หรือ look bible

## Classify the brief

อ่าน brief แล้วจัดประเภทก่อนทำอะไร:

### Step 1: มี input อะไรแล้ว?

| Input ที่ user ให้มา | เริ่มที่ขั้น |
|---|---|
| ไม่มีไอเดีย หรือมีแค่เพลง ตัวละคร หรือ lore | **[Idea](../clvr-idea/SKILL.md)** (ก่อนขั้น 1) |
| มี story หรือบทแล้ว แต่ซีนหรือช็อตธรรมดา หรือขอไอเดียซีน/ช็อต | **[Idea](../clvr-idea/SKILL.md#มี-story-แล้ว)** ทาง "มี story แล้ว" (ก่อนขั้น 2 และ story ถูกล็อก) |
| ไอเดีย / brief ภาษาคน | **Screenwriter** (ขั้น 1) |
| Beat sheet / script / YAML handoff จาก screenwriter | **Director** (ขั้น 2) |
| Script + blocking / YAML handoff จาก director | **Cinematography** (ขั้น 3) |
| Shot prompts ที่เขียนแล้ว + ต้องการ review/แก้ | **Cinematography** (ขั้น 3) ตรง |
| โปรเจกต์ที่มีซีนอยู่แล้ว เช่น MV 25 ซีน หรือมีคลิปที่ gen แล้ว | **งานค้าง** (ด้านล่าง) ไม่วิ่ง pipeline |

### Step 2: ต้องการ output อะไร?

| สัญญาณใน brief | Output ที่ต้องการ | จบที่ขั้น |
|---|---|---|
| "เขียนบท", "สร้างตัวละคร", "แตก beat" | YAML handoff (script) | ขั้น 1 |
| "วาง blocking", "กำกับฉาก" | YAML handoff (script + direction) | ขั้น 2 |
| "แตกช็อต", "เขียน prompt", "look bible", ไม่ระบุ | Shot prompts พร้อมใช้ | ขั้น 3 |
| "ครบ pipeline", "ทำให้หมด", ไม่ระบุ + brief เป็น idea | Shot prompts พร้อมใช้ | ขั้น 3 |

**Default:** ถ้าไม่ชัดว่าจบที่ขั้นไหน → วิ่งจนถึงขั้น 3 (shot prompts)

### Step 3: ต้องถามอะไร?

ถามเฉพาะสิ่งที่ default ไม่ได้:

| ข้อมูล | Default ได้? | ถาม? |
|---|---|---|
| Duration | ไม่ได้ — กระทบจำนวน beat | ถามถ้าไม่ระบุ |
| AI model (Veo/Runway/Seedance/...) | ได้ — ใช้ core template | ไม่ถาม |
| จำนวนช็อต | ได้ — คำนวณจาก duration | ไม่ถาม |
| ความละเอียดของ prompt | ได้ — แบบละเอียด ([กติกา](../../references/prompts/length-and-density.md)) | ไม่ถาม; ใช้แบบสั้นเมื่อ user ขอหรือเพดานโมเดลบังคับ |
| โทนภาพ / mood | ได้ — infer จากเนื้อเรื่อง | ไม่ถาม |
| ตัวละคร | ถ้า brief มีแค่ "ผู้หญิงคนหนึ่ง" ก็พอ | ไม่ถาม ยกเว้นต้องการ identity ชัด |
| ภาษา output | ได้ — Thai brief → Thai notes, English prompts | ไม่ถาม |

## Run the pipeline

เมื่อ classify แล้ว อ่าน skill ที่เกี่ยวข้องและทำงานตามลำดับ:

### ขั้น 1: Screenwriter

อ่าน [clvr-screenwriter](../clvr-screenwriter/SKILL.md) แล้วทำตาม workflow ที่ตรง:

- รับ brief → เลือก workflow (full script / beat sheet / character bible / dialogue pass / single scene)
- โหลด references ที่จำเป็น: `../../references/screenwriting/story-structure.md`, `character-bible.md`, `scene-writing.md`, `handoff-format.md`
- Output: YAML handoff ที่มี world, characters, scenes, beats

### ขั้น 2: Director

อ่าน [clvr-director](../clvr-director/SKILL.md) เริ่มที่ **ขั้นออกแบบ**: เสนอแบบซีน 3 แบบพร้อมใบช็อต ให้ user เลือก เป็นจุดหยุดถามจุดเดียวก่อนถึงภาพนิ่ง แล้วเพิ่มชั้นการกำกับลงใน YAML:

- เพิ่ม blocking — ตำแหน่ง world-space, ทิศหัน, spatial relationship
- เพิ่ม performance — emotional note, delivery, tempo, physicality
- เพิ่ม pacing — transitions ระหว่าง beat
- Output: YAML handoff + direction layer

### ขั้น 3: Cinematography

อ่าน [clvr-cinematography](../clvr-cinematography/SKILL.md) แล้วทำตาม 4-fork routing:

1. **Deliverable** — shot prompt / look bible / reverse angle / review / correction
2. **Input type → prompt mode** — text-to-video / image-to-video / keyframe / etc.
3. **Target model → adapter** — Veo / Runway / Seedance / HappyWan / Muse Video / Kling / Gemini Omni / MiniMax H3 / Grok Imagine / FLUX Video / LTX / core
4. **Selective reference loading** — โหลดเฉพาะ reference ที่ต้องใช้

Output: shot prompts, continuity checked

### ขั้น 4: prompt-slop-check (บังคับ ข้ามไม่ได้)

อ่าน [prompt-slop-check](../prompt-slop-check/SKILL.md) แล้วตรวจทุก prompt รวมภาพนิ่ง ยังไม่ CLEAR ห้ามส่งให้ user เส้นทางลัดทุกแบบก็ต้องผ่านขั้นนี้

### ขั้น 5: video-slop-check (เมื่อมีคลิปแล้ว)

อ่าน [video-slop-check](../video-slop-check/SKILL.md) ตรวจทุกคลิปที่ได้มา ก่อนตัดต่อต้องได้ `POST: CLEAR`

## Pipeline flow summary

```
User brief
    │
    ▼
[Classify] ─── มี script แล้ว? ──▶ ข้ามขั้น 1
    │                                    │
    ▼                                    │
[1. Screenwriter]                        │
  beat sheet + characters                │
  YAML handoff                           │
    │                                    │
    ▼                                    ◀
[Classify] ─── มี blocking แล้ว? ──▶ ข้ามขั้น 2
    │                                    │
    ▼                                    │
[2. Director]                            │
  scene design → shot design ★ user เลือก │
  blocking + performance                 │
  pacing + transitions                   │
    │                                    │
    ▼                                    ◀
[3. Cinematography]
  camera + lens + lighting
  shot prompts + continuity
    │
    ▼
[4. prompt-slop-check] ─── ไม่ผ่าน ──▶ เขียนใหม่
    │
    ▼
Output: shot prompts ที่ CLEAR → keyframe → gen
    │
    ▼
[5. video-slop-check] ─── ไม่ผ่าน ──▶ แก้แล้ว gen ใหม่
    │
    ▼
POST: CLEAR → ตัดต่อ
```

## งานค้าง (มีซีนหรือคลิปแล้ว)

ไม่เขียนบทใหม่ ไม่สร้าง YAML handoff ไม่เปลี่ยนเลขซีนหรือเนื้อเรื่อง

1. อ่านซีน ภาพอ้างอิง และคลิปที่มี แล้วอ่าน adapter ของโมเดลที่ใช้
2. สร้าง `project.json` ตาม [color lock](../../references/color/color-lock.md) ให้ user เลือกโทนหลักถ้ายังไม่เลือก
3. ใส่คลิปที่ gen แล้วเป็น `output` ด้วย คลิปที่สีไม่ตรงต้องแก้หรือให้ user รับก่อน
4. **ห้ามข้ามขั้นผู้กำกับ** ช็อตที่มีคน ให้ทำขั้นออกแบบของ [ผู้กำกับ](../clvr-director/SKILL.md) ก่อน แล้วใส่ `design`, `turn` และ `staging` จากนั้นเลือกกล้อง เลนส์ และแสงของทุกช็อตจาก [เมนู](../../references/catalog.json) โดยไม่เปลี่ยนเนื้อเรื่อง
5. รัน `production_gate.py` ทำตามบรรทัด `NEXT` ทีละข้อ ช็อตที่ยังไม่มี keyframe ต้องทำภาพนิ่งให้ user เลือกก่อน แล้วส่งเฉพาะคลิป READY
6. ได้คลิปใหม่ทุกครั้ง ให้รันใหม่ก่อนไปต่อ

## Partial pipeline

ไม่จำเป็นต้องวิ่งครบทุกขั้น:

| สถานการณ์ | ทำอะไร |
|---|---|
| User ต้องการแค่ beat sheet | ขั้น 1 แล้วจบ |
| User ต้องการ blocking อย่างเดียว | ขั้น 2 แล้วจบ |
| User มี script ต้องการ prompt | ข้ามขั้น 1 → ขั้น 2 → ขั้น 3 |
| User มี brief สั้นๆ ต้องการ prompt เร็ว | ขั้นออกแบบแบบย่อ (3 แบบ แบบละบรรทัด) → ขั้น 3 |
| User ต้องการ look bible | ขั้น 3 ตรง (look bible workflow) |
| User ต้องการ review/แก้ prompt | ขั้น 3 ตรง (correction workflow) |

**Brief สั้นๆ ที่ไม่ต้องวิ่ง pipeline เต็ม:**
ถ้า brief สั้นพอที่ cinematography skill จัดการได้เอง (เช่น "แตก 3 ช็อต ฉากกาแฟ 15 วิ") ให้ user เลือกแบบซีนก่อน แล้วส่งตรงไป cinematography ไม่ต้องทำ YAML ของ screenwriter/director

## Output format

- ทุกขั้นส่งต่อด้วย **YAML handoff** (ดู `../../references/screenwriting/handoff-format.md`)
- Output สุดท้ายที่ user เห็น: shot prompts ในรูปแบบที่ copy ไปใช้กับ AI tool ได้เลย
- ถ้า user ขอ YAML ทั้งก้อน ส่งให้ได้
- ถ้า user ขอแค่ prompts สรุปให้สั้น

## Help

ถ้า user ถามวิธีใช้ ขอตัวอย่าง หรือสับสน → อ่าน [clvr-help](../clvr-help/SKILL.md) แทน

## Quality gate

1. ทุก brief ต้องผ่าน classify ก่อนเริ่มทำงาน — ไม่เดาว่า user ต้องการอะไร
2. ถามไม่เกิน 1 คำถามก่อนเริ่มทำงาน — ถ้า default ได้ ทำเลย ไม่นับการให้เลือกแบบซีนและภาพนิ่ง ซึ่งต้องถามเสมอ
3. ทุกขั้นอ่าน SKILL.md ของ skill นั้นก่อนทำงาน — ไม่ลัดขั้นตอน
4. งาน 2 คลิปขึ้นไปส่งเฉพาะคลิป READY และแนบบรรทัด READY, LOCKED และผลที่มีรหัสจริง
5. YAML handoff ระหว่างขั้นต้องผ่าน quality gate ของแต่ละ skill
6. Output สุดท้ายต้องมี evidence tag (measured/inferred/proposed) ทุก beat
7. Continuity check ต้องรันก่อนส่ง output สุดท้าย (ถ้ามีมากกว่า 1 ช็อต)
