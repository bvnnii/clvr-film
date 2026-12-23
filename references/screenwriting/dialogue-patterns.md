# Dialogue Patterns for Short-Form Video

Reference for the screenwriter skill. Covers dialogue writing conventions for AI video pipeline.

Sources: [No Film School — 10 Tips for Writing Dialogue](https://nofilmschool.com/10-tips-for-writing-dialogue), [StudioBinder — How to Write Dialogue](https://www.studiobinder.com/blog/how-to-write-dialogue/), [Final Draft — How to Write Good Dialogue](https://www.finaldraft.com/learn/how-to-write-good-dialogue/).

## Core principle

Film dialogue is **the best version of how people talk**, not a transcript. Real speech has too much filler, repetition, and dead air. Screen dialogue sounds natural but every word earns its place.

## Rules for short-form

Short clips (5-30 s) have room for 1-3 lines at most. Every word costs runtime.

| Duration | Dialogue budget | Guideline |
|---|---|---|
| 5-10 s | 0-1 line | Prefer silence or a single word/phrase |
| 10-20 s | 1-2 lines | One exchange max |
| 20-30 s | 2-4 lines | Short back-and-forth |
| 30-60 s | 4-8 lines | Full scene dialogue |
| 60-120 s | 8-15 lines | Multiple exchanges |

### งบบทพูดต่อช่วง

- ช่วงละ **คนพูดคนเดียว** อีกคนมีแค่ปฏิกิริยา
- ภาษาอังกฤษ: ราว 8 คำเป็นเพดานของช่วง 3 วินาที เกินนั้นปากมักไม่ตรง
- **ภาษาไทยนับคำแบบอังกฤษไม่ได้** ให้อ่านออกเสียงตามจังหวะตัวละครแล้วจับเวลา เหลือช่วงหายใจก่อนและหลังประโยค
- ถ้าไม่ทัน เสนอแยกประโยคหรือเพิ่มเวลา **ห้ามแก้คำพูดที่ user ล็อกไว้เอง**
- ชื่อเฉพาะ ตัวเลข และชื่อแบรนด์พลาดง่าย ให้ทดสอบเสียงก่อน หรือวางเป็นตัวหนังสือใน post
- บอกภาษาก่อนบทพูด และบอกว่าใครเงียบ

แหล่ง: [awesome-seedance — dialogue performance](https://github.com/LearnPrompt/awesome-seedance/blob/main/docs/templates/en/dialogue-performance-beats.md) (awesome-seedance / goodcase.ai, CC BY 4.0; ดัดแปลงและเขียนใหม่)

## Dialogue checklist

1. **Read aloud.** If it sounds wrong spoken, rewrite it.
2. **Cut names.** People rarely say each other's names in conversation. "สมชาย พ่อ..." is fine. "สมชาย ทำไมสมชายถึง..." is not.
3. **No exposition dumps.** Don't explain backstory through dialogue. Show it.
4. **Vary rhythm.** Mix short punchy lines with longer ones. Monotone length = monotone energy.
5. **Show > tell.** If the image already shows it, the character doesn't need to say it.
6. **Write dialogue last.** Build the visual beats first, add dialogue only where silence can't carry the moment.

## Thai dialogue conventions

- **Register matters.** Thai has distinct formal/informal registers. Match the character's `speech_pattern`:
  - Formal: ครับ/ค่ะ endings, full pronouns (ผม/ดิฉัน)
  - Casual: dropped particles, nicknames, เอ่อ/อ้า fillers
  - Intimate: shortened forms, เธอ/เรา, shared references
- **Particles carry emotion.** นะ (softening), สิ (urging), ล่ะ (casual questioning), เหรอ (surprise) — these are performance cues, not filler. Preserve them.
- **Code-switching.** Thai speakers naturally mix English words. Use sparingly and only when the character would ("deadline", "meeting", "โอเค").
- **Age and status.** Thai pronouns and particles shift based on social hierarchy. A child speaking to a parent uses different language than peers.

### บทพูดไทยให้เหมือนคนพูด

ใช้กับบทที่ยังแก้ได้เท่านั้น **บทที่ user ล็อกหรือขอให้ใช้ตรงตัว ห้ามเกลา** ถ้าเห็นว่าแข็ง ให้เสนอเป็นทางเลือกแยก

| อาการ | ก่อน | หลัง |
|---|---|---|
| ภาษาเขียนในปาก: เป็นอย่างมาก, ทำการ, มีความ... | "ฉันรู้สึกเสียใจเป็นอย่างมาก" | "ฉันเสียใจมาก" |
| คำเชื่อมแบบเรียงความ: นอกจากนี้, ดังนั้น, อย่างไรก็ตาม | "ฝนตก ดังนั้นเราควรกลับ" | "ฝนตกแล้ว กลับกันเถอะ" |
| แปลตรงจากอังกฤษ | "มันคือสิ่งที่ฉันต้องทำ" | "ฉันต้องทำ" |
| สรรพนามครบทุกประโยค | "ฉันรอเธอ เพราะฉันคิดว่าเธอจะมา" | "รอตั้งนาน นึกว่าจะมา" |
| เล่าสิ่งที่อีกฝ่ายรู้อยู่แล้ว | "พ่อ เราไม่ได้เจอกันมาห้าปีแล้วนะ" | "พ่อ... ผอมลงนะ" |

- **ละประธานได้เมื่อรู้ว่าใครพูดกับใคร** ถ้าตัดแล้วกำกวมให้เก็บไว้
- **ล็อกคู่สรรพนามต่อความสัมพันธ์** เช่น ฉัน/เธอ หรือ ผม/พี่ เปลี่ยนกลางเรื่องได้เมื่อความสัมพันธ์หรืออารมณ์เปลี่ยนจริง เพราะคนดูจะอ่านเป็นความหมาย
- **ให้แต่ละคนพูดไม่เหมือนกัน** ยึด `speech_pattern` ปิดชื่อแล้วอ่าน ควรพอเดาได้ว่าใครพูด ตัวละครที่เป็นทางการพูดเต็มประโยคได้ ไม่ต้องทำให้ทุกคนกันเอง
- **คำลงท้ายไม่ใช่เครื่องปรุง** อย่าเติม นะ/สิ/ล่ะ ทุกประโยคเพื่อให้ดูเป็นธรรมชาติ
- **ไม่ต้องจบด้วยคำคมทุกฉาก** จบด้วยประโยคธรรมดา การกระทำ หรือความเงียบก็ได้
- **เกลาแล้วต้องไม่ยาวกว่าเดิมเมื่ออ่านออกเสียง** ถ้ายาวขึ้นให้จับเวลาใหม่ และตรวจว่า `line_en` ยังตรงความหมาย
- **ใช้กับ `line` เท่านั้น** ไม่ใช้กับ `visual_anchor`, shot prompt หรือ timecode ซึ่งต้องละเอียดและตรงตัว

ตารางนี้แก้คำได้ แต่ห้ามเปลี่ยนข้อเท็จจริงของเรื่อง แถวสุดท้ายตัดข้อมูล "ห้าปี" ออก จึงใช้ได้เมื่อภาพหรือ beat อื่นบอกแล้ว ไม่อย่างนั้นให้คงไว้

แหล่ง: กลุ่มอาการคำเชื่อม ภาษาเขียน และสำนวนแปล ดัดแปลงจาก [thai-humanizer](https://github.com/citelogics-th/thai-humanizer) (MIT, © 2026 thai-humanizer contributors) ส่วนตัวอย่างและกฎบทพูดเป็นข้อเสนอของ clvr ยังไม่ได้ทดสอบกับเสียงที่ generate จริง

## Dialogue in YAML

```yaml
dialogue:
  - character: nong-ploy
    line: "พ่อ..."
    line_en: "Dad..."
    delivery_note: "เสียงเบา ลังเล"
  - character: nai-somchai
    line: "นั่งสิ"
    line_en: "Sit down."
    delivery_note: "สั้น ไม่มองหน้า"
```

- `line`: verbatim, in the character's language
- `line_en`: translation for pipeline use only, never a substitute
- `delivery_note`: optional, for the director — how to say it, not what to feel

## Quality gate

- One speaker per timed segment; Thai lines timed aloud.
- Dialogue word count fits the duration budget table above.
- Thai particles are intentional, not filler.
- บทไทยที่ไม่ได้ล็อก: อ่านออกเสียงแล้วไม่ใช่ภาษาเขียนหรือสำนวนแปล และคู่สรรพนามคงที่ตามความสัมพันธ์
- บทที่ user ล็อกตรงตัวทุกตัวอักษร
- No character says another character's name more than once per scene.
- No line restates what the visual anchor already shows.
- `line_en` exists for every non-English `line`.
