# Pacing & Transitions

จังหวะและการเชื่อมต่อระหว่างช็อต — Director ตัดสินใจจังหวะ, Editor (หรือ AI prompt) ใช้ transition ที่เหมาะสม.

## Pacing vs Rhythm

| Term | Definition |
|---|---|
| **Pacing** | Timing ของแต่ละ cut — เมื่อไหร่ตัดจาก clip หนึ่งไป clip ถัดไป |
| **Rhythm** | Pattern ที่ใหญ่กว่า — ลำดับของ scene, transition ระหว่าง scene, การควบคุมเวลาที่ผู้ชมใช้ย่อย |

Pacing เป็นส่วนหนึ่งของ rhythm. Rhythm ครอบคลุมทั้ง pacing, scene separation, และ audience digestion.

Sources: [StudioBinder — How Does an Editor Control Rhythm](https://studiobinder.com/blog/how-does-an-editor-control-the-rhythm-of-a-film), [Pearlman (2019) — Rhythm in Film Editing](https://link.springer.com/chapter/10.1007/978-3-030-19601-1_7).

## Music analogy

Shot duration = tempo. ตัดสั้น = เร็ว. ค้างนาน = ช้า.

| Tempo | Shot duration | ผล |
|---|---|---|
| **Presto** | < 2s | ตื่นเต้น, วุ่นวาย, montage |
| **Allegro** | 2-4s | action, chase, argument |
| **Moderato** | 4-7s | สนทนา, เล่าเรื่อง |
| **Adagio** | 7-12s | intimate, contemplative |
| **Largo** | > 12s | tension hold, landscape, grief |

เหมือนดนตรี — rhythm มาจากลำดับ beats หลายๆ ตัว ไม่ใช่จาก 1-2 cuts.

### Tension & release

Pacing สร้าง cycle ของ tension แล้ว release:

```
Slow → Slow → Slow → FAST → Slow (release)
```

ตัดเร็วขึ้นเรื่อยๆ = build tension. หยุดค้างนาน = release หรือ shock.

## Transition types

แต่ละ transition สื่ออารมณ์ต่างกัน.

### Cuts (ไม่มี transition effect)

| Type | วิธี | Emotional signal | ตัวอย่าง |
|---|---|---|---|
| **Hard cut** | ตัดตรง ไม่มี effect | ต่อเนื่อง, real-time, เป็นกลาง | ฉากสนทนา shot-reverse-shot |
| **Jump cut** | ตัดในช็อตเดียว ข้ามเวลา | กระชาก, disorientation, urgency | Godard's *Breathless* |
| **Smash cut** | ตัดจาก contrast สุดขั้ว | Shock, comedy, irony | เสียงกรีด → ความเงียบ |
| **Match cut** | ตัดจาก shape/movement ที่เหมือนกัน | Thematic link, time passage | *2001* bone → spacecraft |
| **Cut on action** | ตัดระหว่าง movement ต่อเนื่อง | Seamless, invisible edit | หมุนตัว: wide → close-up |
| **L-cut / J-cut** | เสียงนำ/ตามภาพ | Connection, anticipation | ได้ยินเสียงก่อนเห็นฉากใหม่ |

### Optical transitions

| Type | วิธี | Emotional signal | ระยะเวลาทั่วไป |
|---|---|---|---|
| **Dissolve** | ภาพผสมกัน | Time passage, dreamlike, link | 1-3s |
| **Fade to black** | ดำลง | Ending, finality, grief | 1-4s |
| **Fade from black** | ขึ้นจากดำ | Beginning, new chapter | 1-3s |
| **Fade to white** | ขาวออก | Transcendence, overwhelm, flash | 0.5-2s |
| **Wipe** | ภาพหนึ่งเลื่อนทับอีกภาพ | Location change, stylistic | 0.5-1.5s |
| **Iris** | วงกลมเปิด/ปิด | Retro, comedic, focus | 0.5-2s |

Sources: [Adobe — Types of Film Transitions](https://www.adobe.com/creativecloud/video/discover/types-of-film-transitions.html), [Backstage — Video Transitions Guide](https://www.backstage.com/magazine/article/video-transitions-75727/).

## Transition choices for AI video

โมเดล multi-shot บางตัวสร้าง hard cut ในคลิปเดียวได้ (ดู adapter) แต่ตำแหน่ง cut ไม่แม่นระดับเฟรม — Director วาง transition note ไว้ให้ DP หรือ editor ใช้ตอน edit.

### สิ่งที่ทำได้ใน prompt

| Technique | วิธีใช้ใน AI prompt |
|---|---|
| **Cut on action** | จบ clip A ตอนกำลังหมุนตัว, เริ่ม clip B จากท่าต่อเนื่อง |
| **Match cut** | จบ clip A ด้วย shape X, เริ่ม clip B ด้วย shape X ในบริบทใหม่ |
| **J-cut effect** | เพิ่มเสียงจากฉากถัดไปใน post — ไม่ใช่ใน prompt |

### สิ่งที่ทำไม่ได้ใน prompt (ต้อง post-production)

- Dissolve, fade, wipe — ต้องตัดต่อ
- L-cut / J-cut — ต้อง audio editing
- Speed ramp — ต้อง time remapping; วิธีทำ, slow motion และการลงจังหวะเพลงดู [speed & time](../camera/speed-and-time.md)

### การจบคลิป

- อย่าเขียน `fade out` ใน prompt ถ้าโมเดลทำตาม จะเสียภาพช่วงท้ายไปกับการมืดลง
- **ค่าเริ่มต้น:** ค้างที่ **กล้องและองค์ประกอบ** ไม่ใช่ที่คน ให้ร่างกายยังทำอะไรค้างอยู่จนเฟรมสุดท้าย เช่น `Her thumb is still moving along the bar as the shot ends.` แล้วใส่ fade ใน post ([ท้ายช็อตตาย](scene-design.md#ท้ายช็อตตาย))
- ต้องการจบกะทันหัน: `Hard cut to black on the sound of the door. No fade, no extra footage.`
- MV หรือคลิปมีจังหวะ: จบด้วย action ที่หยุดจริง เช่น ปิดหนังสือหรือไฟดับ ตรงโน้ตสุดท้าย
- เผื่อท้ายคลิปราว 0.5–1 วินาที (เสนอ) สำหรับ trim

แหล่ง: [awesome-seedance — cinematic narrative](https://github.com/LearnPrompt/awesome-seedance/blob/main/docs/templates/en/cinematic-narrative-short.md) และ [music beat sync](https://github.com/LearnPrompt/awesome-seedance/blob/main/docs/templates/en/music-beat-sync-mv.md) (awesome-seedance / goodcase.ai, CC BY 4.0; ดัดแปลงและเขียนใหม่)

### Transition note format

Director เขียน transition note ใน YAML handoff:

```yaml
beats:
  - id: B1
    duration_seconds: 5
    transition_to_next: "hard cut on phone buzz"
  - id: B2
    duration_seconds: 5
    transition_to_next: "match cut — phone down to coffee up"
  - id: B3
    duration_seconds: 5
    transition_to_next: null  # last beat
```

## Pacing for AI short-form

AI video สั้น (5-120s) ต้องจังหวะต่างจากหนังยาว.

### Duration tier → pacing strategy

| Duration | Beats | Pacing strategy |
|---|---|---|
| **5-10s** | 1 | Single moment — hold or punch. ไม่ตัด |
| **10-30s** | 2-3 | Setup → payoff. ตัด 1-2 ครั้ง |
| **30-60s** | 3-5 | Mini arc — beginning, middle, end. Tempo shift 1 ครั้ง |
| **60-120s** | 5-8 | Full arc — ใช้ tension/release cycle ได้ |

### Rules of thumb

1. **Hook ใน 1-3 วินาทีแรก.** ภาพหรือ action ที่ดึงความสนใจ — ไม่ใช่ establishing shot ยาว
2. **1 tempo shift minimum.** แม้คลิปสั้น ต้องมีจุดที่จังหวะเปลี่ยน — ไม่งั้น monotone
3. **Last beat ยาวกว่าเฉลี่ย.** Landing beat ต้องมีเวลาให้ผู้ชมย่อย
4. **Cut on new information.** ตัดเมื่อมีข้อมูลใหม่ — ไม่ตัดเพราะครบเวลา
5. **Silence = emphasis.** ช่วงเงียบ (ไม่มี action) ทำหน้าที่เน้นเท่ากับ action

### Pacing notation

Director ใช้ tempo marking ต่อ beat:

```yaml
beats:
  - id: B1
    tempo: slow          # adagio — establish, absorb
    duration_seconds: 6
  - id: B2
    tempo: medium-fast   # allegro — escalate
    duration_seconds: 4
  - id: B3
    tempo: slow          # adagio — release, land
    duration_seconds: 5
```

Tempo options: `slow` / `medium-slow` / `medium` / `medium-fast` / `fast`

## Quality gate

- [ ] ทุก beat มี `tempo` marking
- [ ] ทุก beat ยกเว้นสุดท้ายมี `transition_to_next`
- [ ] มี tempo shift อย่างน้อย 1 ครั้งใน clip > 10s
- [ ] Hook element อยู่ใน 1-3 วินาทีแรก
- [ ] Duration รวม ≈ target ± 10%
- [ ] Transition type เป็นไปได้ใน AI video workflow (ไม่ใส่ dissolve ใน prompt)
- [ ] ไม่มี fade ใน prompt; สภาพจบหรือ hard cut ระบุชัด และคนไม่หยุดนิ่งก่อนตัด
- [ ] Last beat duration ≥ average beat duration
