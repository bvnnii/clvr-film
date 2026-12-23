# Sound Design for AI Video

โมเดลวิดีโอรุ่นปัจจุบันหลายตัวสร้างเสียงพร้อมภาพได้. ไฟล์นี้ช่วยเลือกว่าจะใช้เสียงจากโมเดล ทำเสียงทีหลัง หรือผสม แล้วครอบคลุม layer order, เทคนิค, และ workflow.

## ทำไมต้อง sound design

ฉากที่ดูสมจริงแต่ไม่มีเสียงจะรู้สึก "ลอย" — เสียงเป็นตัวยึดฉากให้อยู่ในโลกจริง. เสียงจากโมเดลช่วยได้ แต่แต่ละคลิป gen แยกกัน ambience, เสียงพูด และดนตรีจึงอาจไม่ต่อเนื่องเมื่อนำมาตัดต่อ.

Sources: [HackerNoon — Sound Design Workflow for AI Video](https://hackernoon.com/ai-video-comes-out-silent-here-is-the-sound-design-workflow-i-run-on-every-shot), [InVideo — Sound Design for AI Generated Footage](https://invideo.io/faq/does-sound-design-make-ai-generated-footage-feel-more/).

## เลือกเส้นทางเสียงก่อนเขียน prompt

| เส้นทาง | ใช้เมื่อ | ทำอย่างไร |
|---|---|---|
| **Native** | คลิปเดี่ยว, SFX ที่ sync กับ action, บทพูดในภาษาที่โมเดลรองรับ | เขียนเสียงใน prompt แล้วตรวจผล |
| **Post** | MV, เพลงจริง, บทไทยที่ต้องเป๊ะ, หลายคลิปที่เสียงต้องต่อเนื่อง | ปิดเสียงหรือทิ้ง track เดิม แล้วทำตาม workflow ด้านล่าง |
| **Hybrid** (default สำหรับหลายช็อต) | อยากได้ foley ที่ sync แต่ ambience และดนตรีต้องต่อเนื่อง | ขอเฉพาะเสียง action กับ room tone, ไม่เอาดนตรี; วาง ambience, ดนตรี และเสียงพูดหลักใน post |

Workflow 6 ขั้นด้านล่างใช้กับ **Post** และ **Hybrid**.

### ความสามารถต่อโมเดล (ตรวจ 2026-12-24 — ยืนยันกับ host ก่อนใช้)

| โมเดล | เสียงในตัว | ปิดได้ไหม | Reference เสียง |
|---|---|---|---|
| [Kling 4.0](../prompts/kling.md) | มีเป็นค่าเริ่มต้น | คู่มือแอปไม่มีสวิตช์; สั่งใน prompt | voice profile |
| [Gemini Omni](../prompts/gemini-omni.md) | มีเป็นค่าเริ่มต้น | ไม่พบสวิตช์; สั่งใน prompt | ไม่รองรับ |
| [MiniMax H3](../prompts/minimax-h3.md) | มีเป็นค่าเริ่มต้น | ได้ | ได้ ต้องมีภาพหรือวิดีโอร่วม |
| [Grok Imagine 1.5](../prompts/grok-imagine.md) | มีเป็นค่าเริ่มต้น | ได้ใน API | preset voice |
| [FLUX 3.1](../prompts/flux-video.md) | มีเสมอ | ไม่ได้ | ใช้ไฟล์ตรง หรือ clone เสียง |
| [LTX-2.5](../prompts/ltx.md) | มีเป็นค่าเริ่มต้น | ได้ | audio-to-video |
| [Seedance 2.5 / 2.6](../prompts/seedance.md) | มี | ได้ | ได้ |
| [HappyWan](../prompts/happywan.md) | มีเป็นค่าเริ่มต้น | ได้ | ได้ |
| [Muse Video 2.0](../prompts/muse-video.md) | มี | ไม่มีสวิตช์ | ได้ |
| [Veo 3.1](../prompts/veo.md) | มี | ขึ้นกับ host | ไม่พบ |
| [Runway Gen-4.5](../prompts/runway.md) | แหล่งขัดกัน ให้วางเสียงใน post | ไม่ยืนยัน | ไม่มี |

**บทพูดไทย:** ในเอกสารที่ตรวจ มีเพียง Seedance 2.5/2.6 ที่ระบุภาษาไทยไว้ชัดทั้ง prompt และเสียง ตัวอื่นให้ถือว่ายังไม่ยืนยัน.

### เขียนเสียงใน prompt

```text
Sound: [ambience of this location]. [One or two SFX tied to visible actions]. [Speaker] says: [exact line]. [No music / specified music].
```

- ใช้เครื่องหมายคำพูดและ tag ตาม adapter — Veo ใช้ colon ไม่ใส่ quote
- ระบุ `No music` ถ้าจะใส่เพลงเอง ดนตรีที่ติดมากับคลิปแยกออกยาก
- บอกว่าใครพูด และใครฟังเงียบๆ
- **บทไทย:** อย่าสรุปว่าออกเสียงถูกเพียงเพราะโมเดลมี native audio. ทดสอบ 1 ประโยค ฟังวรรณยุกต์และคำควบกล้ำ แล้วเตรียม dub + lip-sync สำรอง
- **MV:** เพลง master เป็นหลักเสมอ ห้ามให้โมเดลแต่งเพลงทับ
- ช็อตที่ปรับความเร็ว: เสียงในตัวจะไม่ตรง ดู [speed & time](../camera/speed-and-time.md)

## 4 Audio layers

เรียงจาก priority สูงสุดไปต่ำสุด:

| Layer | คืออะไร | Priority | สร้างเมื่อ |
|---|---|---|---|
| **1. Dialogue / Voiceover** | เสียงพูด, narration | สูงสุด — ทุกอย่างหลบให้ | แยก workflow (TTS / voice clone) |
| **2. Room tone / Ambience** | เสียงพื้นฐานของสถานที่ — ลม, traffic, เสียงจิ้งหรีด, hum ของแอร์ | สูง — ฐานของทุกอย่าง | สร้างก่อน foley |
| **3. Foley / Hard SFX** | เสียงที่ sync กับ action — ฝีเท้า, ประตู, แก้ว, ผ้า | กลาง — ต้อง match ภาพ | สร้างหลัง ambience |
| **4. Music** | ดนตรีประกอบ — set อารมณ์ | ต่ำสุด — อยู่ใต้ทุกอย่าง | สร้างสุดท้าย |

**Build order: Ambience → Foley → Music → Mix.** ใส่ music ก่อน ambience = "scoring emotion onto a scene that doesn't have a physical presence yet."

## Per-shot workflow

### 1. Watch muted, write the brief

ดู clip เงียบ แล้วจดว่า **ขาดอะไร** (เสียงที่ไม่มี ไม่ใช่เสียงที่ผิด):

```
Shot B2: ร้านกาแฟ ฝนตก
- ขาด: เสียงฝนบนกระจก, ambient ร้านกาแฟ (จานกระทบ, เสียงคนพูดเบาๆ ไกลๆ)
- ขาด: foley มือหยิบแก้ว, เสียงกาแฟจิบ
- อาจต้อง: music เบาๆ ตอน beat สุดท้าย
```

### 2. Build ambience bed

สร้าง 1 continuous track ที่ match สถานที่ — ไม่ใช่ preset generic.

| Setting | Ambience components |
|---|---|
| ร้านกาแฟ | เครื่องชงกาแฟ (ไกล), เสียงจานช้อน, คนพูดเบาๆ, เพลงเบาๆ จากลำโพง |
| ถนนกลางคืน | traffic ไกลๆ, neon hum, ลมเบา, จิ้งหรีด (ถ้าชานเมือง) |
| ห้องนอน | นาฬิกา, แอร์/พัดลม, เสียงจากนอกหน้าต่าง (muffled) |
| ป่า | นก, ใบไม้, ลม, น้ำ (ถ้ามี), แมลง |
| ออฟฟิศ | keyboard, เก้าอี้เลื่อน, แอร์, โทรศัพท์ดังไกลๆ |

**Rule:** ฉากที่ไม่มี room tone จะฟังดูเหมือนอยู่ใน void.

### 3. Layer foley on visible action beats

เฉพาะสิ่งที่กล้องเห็น — ไม่ต้องใส่ foley ให้สิ่งที่อยู่นอกเฟรม (ยกเว้นตั้งใจ).

| Action ที่เห็น | Foley ที่ต้องใส่ | Surface match |
|---|---|---|
| เดิน | footsteps | หิน / ไม้ / พรม / คอนกรีต |
| หยิบแก้ว | glass clink | ceramic / glass / paper cup |
| เปิดประตู | door creak/click | ไม้ / เหล็ก / กระจก |
| วางของ | thud/tap | โต๊ะไม้ / หิน / ผ้า |
| ผ้า / เสื้อผ้า | rustle | ผ้าไหม / cotton / leather |

**Surface matching สำคัญ.** เสียงฝีเท้าบนหินต้องฟังเป็นหิน ไม่ใช่ไม้ — mismatch ทำลาย immersion.

### 4. Add music last

| Principle | Description |
|---|---|
| **Match the moment** | Music ตาม beat ที่สำคัญ ไม่ใช่ cover ทั้ง clip |
| **Breathe with the scene** | Music ขึ้นตอน build tension, ลงตอน release |
| **Short cues** | สำหรับ AI short (5-30s) — music cue 4-8 วินาทีก็พอ |
| **Don't mask foley** | ถ้า music ดังช่วงเดียวกับ foley สำคัญ → ลด music |
| **Stems** | ถ้าเป็นไปได้ ขอ separate stems (melody, bass, drums, pads) เพื่อ mix ง่ายกว่า |

### 5. Mix for hierarchy

ลำดับ volume:

```
Dialogue (loudest)
  ↓
Foley / SFX (clear but below dialogue)
  ↓
Ambience (constant bed, below foley)
  ↓
Music (underneath everything)
```

**Rule:** ถ้า 2 layers ชนกันที่ frequency เดียวกัน ตรง moment เดียวกัน → ตัว่หนึ่งต้องลด. ไม่มี draw.

### 6. Log the recipe

บันทึกทุก sound element ข้างๆ shot:

```yaml
shot_id: B2
sound_recipe:
  ambience:
    tool: "ElevenLabs SFX"
    prompt: "quiet coffee shop interior, gentle rain on glass, distant chatter"
    duration: 5s
  foley:
    - action: "hand picks up ceramic cup"
      tool: "ElevenLabs SFX"
      prompt: "ceramic cup lifted from wooden table"
      sync_to: 2.1s
    - action: "coffee sip"
      tool: "ElevenLabs SFX"
      prompt: "quiet coffee sip"
      sync_to: 3.0s
  music:
    tool: "Eleven Music"
    prompt: "gentle piano, melancholic, sparse, 8 seconds"
    start_at: 3.0s
    duration: 5s
```

เหตุผล: ถ้า re-render ภาพหรือเปลี่ยน model → ต้อง match audio ใหม่.

## AI Sound tools landscape

| Tool | ประเภท | จุดแข็ง | ข้อจำกัด |
|---|---|---|---|
| **ElevenLabs SFX** | Foley + Ambience | Video-to-sound foley, หลายตัวเลือก | ต้อง curate — ไม่ทุกตัวเลือก match |
| **Eleven Music** | Music | Short cue generation, iterate ง่าย | Stem separation ต้อง post-process |
| **Stable Audio** | Music + Ambient | Ambient beds, background music | ไม่เหมาะกับ foley ตรงๆ |
| **Seed Audio 1.5** | SFX + Ambient | Integrated กับ Seedance ecosystem | ยังใหม่ ตัวเลือกจำกัด |
| **Freesound.org** | SFX library (free) | ห้องสมุดใหญ่ ฟรี | ต้องเช็ก license ต่อไฟล์ |

**Note:** landscape เปลี่ยนเร็ว — ตรวจสอบ tool ปัจจุบันก่อนใช้.

Sources: [Higgsfield — Foley Sound Effects for AI VFX](https://geo.higgsfield.ai/blog/best-tool-adding-realistic-foley-sound-effects-ai-vfx), [Atlas Cloud — Seed Audio 1.5 Review](https://www.atlascloud.ai/blog/tips/seed-audio-1-5-review).

## Sound design ใน YAML handoff

Director เพิ่ม sound notes ใน beat sheet:

```yaml
beats:
  - id: B1
    # ... existing fields ...
    sound: "เสียงฝนบนกระจก เบาๆ"
    sound_en: "Gentle rain on glass window"
    sound_layers:
      ambience: "Coffee shop interior, rain on glass, distant chatter"
      foley: ["ceramic cup lifted from wood table at 2.1s"]
      music: null
  - id: B2
    sound: "เสียงโทรศัพท์สั่น + เพลงเปียโนเบาๆ"
    sound_en: "Phone buzz on wood table + gentle piano"
    sound_layers:
      ambience: "Same coffee shop bed"
      foley: ["phone vibration on wooden surface at 0.5s"]
      music: "Sparse piano, starts at 2.0s, melancholic"
```

เพิ่ม `audio_route: native | post | hybrid` ระดับ `project` ได้ และ override ต่อ beat เมื่อจำเป็น.

**sound_layers เป็น optional.** ถ้า Director ระบุแค่ `sound` / `sound_en` → DP หรือ sound designer ตัดสินใจ layers เอง.

## Common mistakes

| Mistake | Fix |
|---|---|
| ไม่มี room tone | ใส่ ambience bed ทุกฉาก แม้ "เงียบ" |
| Music ดังเกินไป mask foley | ลด music -6dB ตรงจุดที่มี foley สำคัญ |
| Foley ไม่ match surface | ระบุ material ใน prompt: "wood", "stone", "ceramic" |
| เสียงเดียวกันทุกฉาก | ambience ต้องเปลี่ยนตาม setting — ร้านกาแฟ ≠ ถนน |
| Music cover ทั้ง clip | ใช้ short cue ตรงจุดที่ต้องการ ไม่ใช่ loop |
| ไม่ log recipe | บันทึก tool + prompt + timing ทุกครั้ง |

## Quality gate

- [ ] เลือกเส้นทาง Native / Post / Hybrid แล้ว และ prompt ตรงกับเส้นทาง
- [ ] บทไทยผ่านการฟังจริง หรือมีแผน dub
- [ ] ทุก beat มี `sound` / `sound_en` field
- [ ] Ambience match setting ของฉาก (ไม่ใช่ generic)
- [ ] Foley ใส่เฉพาะ action ที่กล้องเห็น
- [ ] Music ไม่ mask dialogue หรือ foley สำคัญ
- [ ] Surface material match ระหว่าง foley กับภาพ
- [ ] Sound recipe logged ต่อ shot (tool + prompt + timing)
- [ ] Room tone ไม่ขาดในฉากที่ตั้งใจให้ "เงียบ"
