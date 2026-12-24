---
name: clvr-film
description: "Clover Film — AI cinematic production skill pack. Full pipeline: screenwriting (เขียนบท, สร้างตัวละคร, แตก beat, dialogue) → directing (blocking, staging, performance, pacing) → cinematography (มุมกล้อง, แสง, สี, shot prompts, continuity). From story to shootable AI video prompts. Use for กำหนดโทนภาพ, แตกช็อต, เปลี่ยนมุมกล้องโดยคงตำแหน่ง, แก้ภาพวิดีโอดูปลอม, เช็กความต่อเนื่อง, เขียนบทสั้น, วาง blocking, จัดจังหวะฉาก across storyboards, series, films and MVs. Camera, lens, film, lighting profiles. Color palette extraction, shot-plan validation, model-specific prompts (Veo, Runway, Seedance, HappyWan, Muse Video, Kling, Gemini Omni, MiniMax H3, Grok Imagine, FLUX Video, LTX)."
---

# Clover Film (clvr-film)

**ก่อนเริ่มทุกครั้ง:** อ่าน [core rules](references/core-rules.md) และ [AI slop ที่ห้ามใช้](references/ai-slop.md)

บอกสิ่งที่อยากได้เป็นภาษาคน ระบบจัดการให้เอง.

```
"อยากได้คลิปโฆษณากาแฟ 30 วิ ผู้หญิงนั่งในร้านตอนฝนตก"
```

ไม่ต้องรู้ pipeline ไม่ต้องเลือก skill — ระบบ route ให้อัตโนมัติ. ถ้าข้อมูลไม่พอจะถามกลับ.

## Skills

| Skill | Use when |
|---|---|
| [clvr-mode](skills/clvr-mode/SKILL.md) | **Orchestrator** — รับ brief แล้ววิ่ง pipeline ให้จบอัตโนมัติ (default) |
| [clvr-cinematography](skills/clvr-cinematography/SKILL.md) | วางมุมกล้อง แสง สี แตกช็อต เขียนพรอมต์ เช็กความต่อเนื่อง |
| [prompt-slop-check](skills/prompt-slop-check/SKILL.md) | **บังคับก่อน gen** ตรวจ prompt ภาพนิ่งและวิดีโอไม่ให้เป็น AI slop |
| [video-slop-check](skills/video-slop-check/SKILL.md) | **บังคับก่อนตัดต่อ** ตรวจคลิปจริงทีละช็อต ทุกคลิปต้องผ่าน |
| [clvr-idea](skills/clvr-idea/SKILL.md) | **เริ่มที่นี่ถ้ายังไม่มีไอเดีย หรือมี story แล้วแต่ซีนธรรมดา** สุ่มตัวเลือกจาก[คลัง](references/screenwriting/idea-index.md) แล้วจับคู่ด้วยเหตุผล |
| [clvr-help](skills/clvr-help/SKILL.md) | ถามวิธีใช้ ขอตัวอย่าง prompt ดู route tree |
| [clvr-screenwriter](skills/clvr-screenwriter/SKILL.md) | เขียนบท สร้างตัวละคร แตก beat เขียนไดอะล็อก ส่ง YAML handoff |
| [clvr-director](skills/clvr-director/SKILL.md) | วาง blocking staging performance direction จัดจังหวะ |

## Pipeline

```
Idea ★ → Brief → Screenwriter → scene design ★ → shot design ★ → Cinematography
      → prompt-slop-check → keyframe ★ → gen → video-slop-check → ตัดต่อ
```

★ คือจุดที่ user เลือก นอกนั้นระบบทำเอง ใช้ครบ pipeline หรือข้ามไปขั้นที่ต้องการก็ได้ แต่ข้าม ★ ไม่ได้

## Shared resources

- `references/` — knowledge base (camera, lens, film, lighting, color, composition, prompts, screenwriting)
- `scripts/` — read-only tools (`idea_draw.py`, `extract_palette.py`, `validate_shot_plan.py`, `production_gate.py`, `slop_check.py`)
- `assets/` — SVG assets

## Routing

บอกสิ่งที่ต้องการ แล้วระบบจะ route ไปยัง skill ที่ถูกต้อง:

- brief ภาษาคนไม่ระบุขั้น / ต้องการครบ pipeline → [clvr-mode](skills/clvr-mode/SKILL.md) **(default)**
- คิดไอเดียไม่ออก / หาคอนเซปต์ / มีแต่ lore / มี story แล้วแต่ซีนธรรมดา → [clvr-idea](skills/clvr-idea/SKILL.md)
- เขียนบท / สร้างตัวละคร / แตก beat → [clvr-screenwriter](skills/clvr-screenwriter/SKILL.md)
- วาง blocking / กำกับฉาก / จัดจังหวะ → [clvr-director](skills/clvr-director/SKILL.md)
- แตกช็อต / เขียน prompt / เช็กความต่อเนื่อง / look bible → [clvr-cinematography](skills/clvr-cinematography/SKILL.md)
- เช็ก slop ใน prompt / prompt ดูเป็น AI → [prompt-slop-check](skills/prompt-slop-check/SKILL.md)
- เช็กคลิป / ก่อนตัดต่อ → [video-slop-check](skills/video-slop-check/SKILL.md)
- ถามวิธีใช้ / ขอตัวอย่าง → [clvr-help](skills/clvr-help/SKILL.md)
