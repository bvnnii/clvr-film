# Scene Writing for AI Video Pipeline

Reference for the screenwriter skill. Covers scene structure and the handoff format from screenwriter to director/DP.

## Scene vs. shot

| Unit | Owner | Contains |
|---|---|---|
| Scene | Screenwriter | Setting, characters present, what happens, dialogue, emotional arc |
| Shot | DP (cinematography skill) | Camera angle, lens, movement, lighting, prompt text |

The screenwriter describes **what happens**. The DP decides **how to show it**. The screenwriter never specifies camera angles, lens choices, or lighting — those belong to the DP.

## Scene description format

```yaml
scenes:
  - id: S1
    slug: cafe-reunion
    setting:
      location: "ร้านกาแฟเล็กๆ ริมคลอง ย่านตลิ่งชัน"
      location_en: "Small canal-side café, Taling Chan district"
      time: "late afternoon, golden hour"
      weather: "overcast, humid"
      int_ext: interior
    characters_present:
      - nai-somchai
      - nong-ploy
    beats:
      - id: B1
        story_function: setup
        duration_seconds: 5
        visual_anchor: "สมชายนั่งคนเดียวที่โต๊ะริมหน้าต่าง จิบกาแฟดำ มองออกไปที่คลอง"
        visual_anchor_en: "Somchai sits alone at a window table, sips black coffee, gazes at the canal"
        emotional_target: loneliness
        dialogue: null
        sound: "เสียงเรือหางยาวแล่นผ่าน"
      - id: B2
        story_function: turn
        duration_seconds: 8
        visual_anchor: "พลอยเดินเข้ามาในร้าน หยุดชะงักเมื่อเห็นสมชาย ทั้งสองสบตา"
        visual_anchor_en: "Ploy walks in, stops short when she sees Somchai, they lock eyes"
        emotional_target: surprise
        dialogue:
          - character: nong-ploy
            line: "พ่อ..."
            line_en: null
        sound: "เสียงกาแฟบดหยุด"
        sound_en: "Coffee grinder stops"
        evidence: proposed
    scene_purpose: "Establish the broken relationship and set up the emotional stakes"
    continuity_notes:
      - "สมชายใส่เสื้อเชิ้ตขาว + นาฬิกาหนัง (default wardrobe)"
      - "แก้วกาแฟดำอยู่ในมือซ้าย — ต้องคงที่ทุกช็อต"
    continuity_notes_en:
      - "Somchai wears white shirt + leather watch (default wardrobe)"
      - "Black coffee cup in left hand — must stay consistent across shots"
```

## Writing rules

1. **Setting is world-space.** Name real or fictional landmarks, not "left side of frame." The DP converts world-space to camera-space.
2. **Visual anchor = what the camera sees.** Write concrete physical action, not emotion or theme. "สมชายกำมือ" not "สมชายรู้สึกโกรธ."
3. **Dialogue is exact.** Write the words the character says. Thai dialogue stays Thai. Translation goes in `line_en` only for pipeline use — it is not a substitute.
4. **Sound cues are diegetic.** Describe sounds that exist in the story world. Music direction is separate.
5. **Continuity notes are for the DP.** Flag anything the DP must preserve across shots: hand positions, wardrobe, props, screen direction.
6. **Scene purpose is for the director.** One sentence explaining why this scene exists in the story.

## Scene breakdown for the director

After writing scenes, the screenwriter produces a scene breakdown — a production-oriented summary.

Sources: [Wikipedia — Script Breakdown](https://www.wikipedia.org/wiki/Script_breakdown), [StudioBinder — Script Breakdown](https://studiobinder.com/blog/how-to-break-down-script/), [No Film School — What Directors Need From Writers](https://nofilmschool.com/what-directors-need-from-writers).

| Field | Content |
|---|---|
| Scene ID | S1 |
| INT/EXT | INT |
| Time of day | Late afternoon |
| Characters | สมชาย, พลอย |
| Props | แก้วกาแฟดำ, โทรศัพท์บนโต๊ะ |
| Wardrobe notes | สมชาย default wardrobe; พลอย เสื้อยืดสีเขียวเข้ม กางเกงยีนส์ |
| Special requirements | Golden hour lighting, canal visible through window |
| Estimated duration | 13 s (sum of beats) |
| Emotional arc | loneliness → surprise |

## Quality gate

- Every scene has a setting with both Thai and English descriptions.
- Every beat has a `visual_anchor` that is physically observable.
- Every beat has `sound` / `sound_en` and `evidence` fields.
- Dialogue is verbatim, never summarized.
- Continuity notes have both Thai (`continuity_notes`) and English (`continuity_notes_en`).
- Scene purpose is one sentence, not a paragraph.
