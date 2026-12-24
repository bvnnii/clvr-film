<p align="center">
  <img src="assets/clover-logo.svg" width="200" alt="Clover Film">
</p>

<h1 align="center">Clover Film</h1>

<p align="center">
  <strong>AI Cinematic Production Skill Pack</strong><br>
  หาไอเดีย &rarr; เขียนบท &rarr; กำกับ &rarr; ถ่ายทำ &rarr; ตรวจก่อนตัดต่อ
</p>

<p align="center">
  <img src="https://img.shields.io/badge/skills-8-2DD4A8?style=flat-square" alt="Skills">
  <img src="https://img.shields.io/badge/references-52-0F9B6E?style=flat-square" alt="References">
  <img src="https://img.shields.io/badge/models-Veo%20%7C%20Runway%20%7C%20Seedance%20%7C%20HappyWan%20%7C%20Muse%20Video%20%7C%20Kling%20%7C%20Omni%20%7C%20H3%20%7C%20Grok%20%7C%20FLUX%20%7C%20LTX-16213e?style=flat-square" alt="Models">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2DD4A8?style=flat-square" alt="License: MIT"></a>
</p>

---

## แค่บอกสิ่งที่อยากได้

```
อยากได้คลิปโฆษณากาแฟ 30 วินาที ผู้หญิงนั่งในร้านตอนฝนตก
```

ไม่ต้องรู้ pipeline ไม่ต้องเลือก skill — ระบบ route ให้อัตโนมัติ ถ้าข้อมูลไม่พอจะถามกลับ

## Pipeline

| ลำดับ | ขั้น | Skill | คุณต้องทำอะไร |
|---|---|---|---|
| 1 | หาไอเดีย (ข้ามได้ถ้ามีเรื่องที่พอใจแล้ว) | `clvr-idea` | **เลือกไอเดีย** |
| 2 | เขียนบท | `clvr-screenwriter` | |
| 3 | ออกแบบซีนและช็อต วาง blocking | `clvr-director` | **เลือกแบบซีนและใบช็อต** |
| 4 | เขียน shot prompt | `clvr-cinematography` | |
| 5 | ตรวจ prompt ก่อน gen | `prompt-slop-check` | |
| 6 | ทำภาพนิ่งของช็อต | `clvr-cinematography` | **เลือกภาพนิ่ง** |
| 7 | gen วิดีโอ แล้วตรวจคลิป | `video-slop-check` | |
| 8 | ตัดต่อ เมื่อทุกคลิปผ่าน | | |

> มี input พร้อมแล้ว เริ่มจากขั้นกลางได้ แต่ข้ามการเลือกแบบซีน ภาพนิ่ง และการตรวจ slop ไม่ได้

## Skills

| Skill | หน้าที่ |
|---|---|
| **clvr-mode** | **Orchestrator** — รับ brief แล้ววิ่ง pipeline ให้จบอัตโนมัติ (default entry point) |
| **clvr-idea** | หาไอเดียเรื่อง ซีน และช็อต สุ่มตัวเลือกจากคลัง 859 เรื่อง แล้วจับคู่ด้วยเหตุผล มี story แล้วก็ใช้ได้ โดยไม่แก้ story |
| **clvr-screenwriter** | เขียนบท สร้างตัวละคร แตก beat เขียนไดอะล็อก ส่ง YAML handoff |
| **clvr-director** | เสนอแบบซีน 3 แบบพร้อมใบช็อตให้เลือก แล้ววาง blocking staging performance และจังหวะ |
| **clvr-cinematography** | วางมุมกล้อง แสง สี แตกช็อต เขียน prompt เช็กความต่อเนื่อง |
| **prompt-slop-check** | **บังคับก่อน gen** ตรวจ prompt ภาพนิ่งและวิดีโอทุกครั้งไม่ให้เป็น AI slop |
| **video-slop-check** | **บังคับก่อนตัดต่อ** ตรวจคลิปทีละช็อต ทุกคลิปต้องผ่าน |
| **clvr-help** | ถามวิธีใช้ ขอตัวอย่าง prompt ดู route tree |

## ตัวอย่างการใช้งาน

### คิดไอเดียไม่ออก
```
คิดไอเดีย MV แนวอวกาศ เพลงเกี่ยวกับคนที่ไม่มีที่ให้กลับ
```

### มี story แล้ว แต่ซีนยังธรรมดา
```
ใช้ clvr-idea ทาง "มี story แล้ว" เสนอไอเดียซีนให้ครบทุกซีนในหน้าเดียว ห้ามเปลี่ยน story
[วางบทหรือรายการซีน]
```

### เขียนบทสั้น
```
เขียนบทโฆษณากาแฟ 30 วินาที
ตัวละคร: ผู้หญิงวัย 25 นั่งอ่านหนังสือในร้านกาแฟ
โทน: อบอุ่น เศร้านิดหน่อย ฝนตกข้างนอก
```

### แตก shot prompt
```
แตก 3 ช็อต ฉากร้านกาแฟ 15 วินาที ใช้ Seedance
beat 1: establishing ร้านกาแฟยามฝนตก
beat 2: insert มือจับแก้วกาแฟ
beat 3: close-up หน้ายิ้มเบาๆ
```

### วาง blocking
```
วาง blocking ฉากจีบกันในร้านกาแฟ
Mali นั่งฝั่งหน้าต่าง Fah นั่งตรงข้าม
หน้าต่างทิศตะวันตก แสงบ่ายส่องเข้ามา
```

### Full pipeline
```
อยากได้คลิป MV 60 วินาที
เรื่องราว: สองคนเจอกันในร้านกาแฟ ฝนตก จากแปลกหน้ากลายเป็นคนรู้จัก
โทน: โรแมนติก สีอุ่น แสงธรรมชาติ
ใช้ Seedance 2.5
```

## Knowledge Base

Skill pack มี reference files 52 ไฟล์ ครอบคลุม:

| หมวด | เนื้อหา |
|---|---|
| **Camera** | โปรไฟล์กล้อง, camera movement, long take, camera weight & inertia, speed & time (slow motion, time-lapse, ramp, จังหวะเพลง) |
| **Lens** | โปรไฟล์เลนส์ (รวมวินเทจ), ฟิลเตอร์ (diffusion, streak, split diopter), focal length, optical imperfections, skin & material realism, anti-AI tells |
| **Film** | ฟิล์ม motion picture, still (รวม Kodachrome), print (รวม Technicolor), digital simulation, ฟอร์แมตย้อนยุค (VHS, MiniDV, Super 8, CCTV) |
| **Lighting** | เทคนิคแสง, day for night, atmospheric perspective (depth haze) |
| **Color** | วิเคราะห์ palette จากภาพ reference, ล็อกสีให้เหมือนกันทั้งเรื่อง |
| **Composition** | coverage patterns |
| **Continuity** | ตรวจสอบความต่อเนื่องระหว่างช็อต, แบบให้คะแนนคลิปที่ gen แล้ว |
| **Prompts** | core template + adapters (Veo, Runway, Seedance, HappyWan, Muse Video, Kling, Gemini Omni, MiniMax H3, Grok Imagine, FLUX Video, LTX) + reference sheets, length & density, model matrix |
| **Rules** | กฎกลาง 17 ข้อ, รายการ AI slop 12 แบบพร้อมตัวอย่างผิดและถูก |
| **Ideas** | คลัง 859 เรื่อง วิธีเล่า 34 แบบ แบ่ง 38 แนว พร้อม[สารบัญ](references/screenwriting/idea-index.md) |
| **Screenwriting** | story structure, character bible, location & prop bible, scene writing, dialogue, genre, twists & foreshadowing, handoff format |
| **Directing** | แบบซีน 9 แบบ, แบบช็อต 7 แบบ, scene design, blocking & staging patterns, performance direction (Weston + Laban), pacing & transitions |
| **Sound** | native audio vs post, sound design layers, foley matching, ambience, music, AI sound tools |

## Model Adapters

รองรับ AI video/image models:

- **Veo** (Google) — 3.1
- **Runway** — Gen-4.5 / Gen-4
- **Seedance** (ByteDance) — 2.6 / 2.5 / 2.0 / Fast
- **HappyWan** (Alibaba)
- **Muse Video** (Meta) — 2.0
- **Kling** (Kuaishou) — 4.0 / 3.0
- **Gemini Omni** (Google) — Flash 1.2
- **MiniMax H3**
- **Grok Imagine Video** (xAI) — 1.5
- **FLUX Video** (Black Forest Labs) — 3 / 3.1
- **LTX** (Lightricks) — 2.5

ไม่ระบุ model ก็ได้ — ระบบใช้ core template ที่ไม่ผูกกับ model ใดโดยเฉพาะ

## หลักการออกแบบ

- **Reasons over chance** — การสุ่มแค่หาตัวเลือก ไอเดียที่บอกเหตุผลไม่ได้ว่าคู่กันเพราะอะไร ทิ้ง
- **Design before prompts** — เลือกแบบซีนและใบช็อตก่อน แล้วค่อยเขียน prompt
- **Three-scope hierarchy** — series &rarr; scene &rarr; shot แต่ละ scope ล็อกข้อเท็จจริงของตัวเอง
- **World-space anchoring** — ระบุตำแหน่งจาก landmark ในฉาก ไม่ใช่ซ้าย/ขวาของจอ
- **Evidence over invention** — แยก measured / observed / inferred / proposed ไม่แต่งข้อเท็จจริง
- **Thai notes, English prompts** — โน้ตเป็นไทย prompt เป็นอังกฤษ (ค่าเริ่มต้น)
- **Detailed by default** — prompt ละเอียดเป็นค่าเริ่มต้น แต่จำนวน action ต้องพอดีกับเวลา บอก "ขอแบบสั้น" ได้
- **YAML handoff** — ส่งต่อระหว่าง skill ด้วย structured YAML ที่มีทั้ง Thai และ `_en` fields

## โครงสร้างโปรเจกต์

```
clvr-film/
├── SKILL.md                          ← จุดเข้า + routing
├── CLAUDE.md                         ← คู่มือสำหรับ Claude Code
├── skills/
│   ├── clvr-mode/                    ← Orchestrator: วิ่ง pipeline อัตโนมัติ
│   ├── clvr-cinematography/          ← DP: มุมกล้อง แสง สี shot prompts
│   ├── clvr-director/                ← กำกับ: blocking performance pacing
│   ├── clvr-idea/                    ← ไอเดียเรื่อง ซีน ช็อต สุ่มจากคลังแล้วจับคู่ด้วยเหตุผล ก่อนเขียนบท
│   ├── clvr-help/                    ← ถามวิธีใช้ ขอตัวอย่าง
│   ├── clvr-screenwriter/            ← เขียนบท: beats characters dialogue
│   ├── prompt-slop-check/            ← ด่านก่อน gen: ตรวจ prompt ทุกครั้ง
│   └── video-slop-check/             ← ด่านก่อนตัดต่อ: ตรวจคลิปทุกคลิป
├── examples/                         ← ตัวอย่าง output ครบ pipeline
├── references/                       ← ฐานความรู้ 52 ไฟล์
├── scripts/                          ← เครื่องมือ (idea draw, palette extraction, plan validation, production gate, slop check)
├── assets/                           ← SVG assets
├── agents/openai.yaml                ← OpenAI agent config
├── LICENSE                           ← MIT
└── THIRD_PARTY_NOTICES.md            ← เครดิตส่วนที่ดัดแปลงจากงานอื่น
```

## การใช้งาน

### Claude Code
Skill ถูก discover อัตโนมัติผ่าน `.claude/skills/` symlinks เรียกใช้ผ่าน slash commands:

```
/clvr-mode                ← orchestrator (default — รับ brief แล้วจัดการให้จบ)
/clvr-idea                ← คิดไอเดียไม่ออก หรือมี story แล้วแต่ซีนธรรมดา
/clvr-screenwriter
/clvr-director
/clvr-cinematography
/prompt-slop-check        ← บังคับก่อน gen
/video-slop-check         ← บังคับก่อนตัดต่อ
/clvr-help
```

### OpenAI (ChatGPT, Codex, API)
ใช้ผ่าน `agents/openai.yaml` — อ้าง `$clvr-film` ใน prompt

## Scripts

```bash
# หาไอเดีย: เรื่องตั้งต้นพร้อมตัวเลือกคู่และวิธีเล่า
python3 scripts/idea_draw.py real --n 5 --mix --for mv
python3 scripts/idea_draw.py real --tags          # แนว ประเทศ ยุค ที่กรองได้
python3 scripts/idea_draw.py real --mix --kind scene --story "มื้อแรกกับครอบครัว กลัวถูกจับได้"   # มีซีนแล้ว

# ตรวจ slop ใน prompt เดียว / เรียงภาพคลิปไว้ตรวจ
python3 scripts/slop_check.py prompt shot.txt --seconds 8 --proof proof.json
python3 scripts/slop_check.py video S01.mp4 S02.mp4 --sheet sheet.png

# เข้าตัดต่อได้หรือยัง
python3 scripts/production_gate.py project.json --post

# ตรวจสอบ shot plan
python3 scripts/validate_shot_plan.py plan.json

# ด่านบังคับก่อน gen งาน 2 คลิปขึ้นไป
python3 scripts/production_gate.py project.json   # เริ่มจาก examples/production-project.json

# ดูทั้งเรื่องในหน้าเดียว ใช้ได้ก่อนมี prompt
python3 scripts/production_gate.py project.json --board

# ภาพเทียบสีคลิปให้ดูด้วยตา
python3 scripts/production_gate.py project.json --sheet compare.png

# วิเคราะห์ palette จากภาพ
python3 scripts/extract_palette.py image.png --colors 6
```

## License

[MIT](LICENSE) © 2026 bvnnii ใช้ แก้ และแจกจ่ายต่อได้ โดยคงข้อความลิขสิทธิ์ไว้

บางส่วนดัดแปลงจากงานอื่นและยังอยู่ภายใต้ license เดิม ดูที่ [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)

---

<p align="center">
  <strong>Cinema Lover &rarr; Clover &rarr; clvr</strong><br>
  <sub>by <a href="https://github.com/bvnnii">bvnnii</a></sub>
</p>
