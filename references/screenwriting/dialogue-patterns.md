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
- No character says another character's name more than once per scene.
- No line restates what the visual anchor already shows.
- `line_en` exists for every non-English `line`.
