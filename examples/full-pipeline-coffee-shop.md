# Full Pipeline Example: Coffee Shop Rain

ตัวอย่าง output ครบ pipeline จาก brief สู่ shot prompts.

## Brief (input จาก user)

```
อยากได้คลิปโฆษณากาแฟ 30 วินาที
ผู้หญิงนั่งอ่านหนังสือในร้านกาแฟ ฝนตกข้างนอก
โทน: อบอุ่น เศร้านิดหน่อย
ใช้ Seedance 2.5
```

---

## ขั้น 1: Screenwriter output

### Characters

```yaml
characters:
  - id: mali
    name: Mali
    name_en: Mali
    age: 25
    appearance: "ผมยาวสีน้ำตาล เสื้อถักสีครีม"
    appearance_en: "Long brown hair, cream knit sweater"
    personality: "เงียบ ชอบอ่านหนังสือ ซ่อนความเหงาไว้ข้างใน"
    personality_en: "Quiet, bookish, hides loneliness within"
```

### Beat sheet

```yaml
target_duration_seconds: 30
beat_sheet:
  - id: B1
    scene: S1
    beat: "HOOK — ฝนตกบนกระจกร้านกาแฟ เห็นร้านจากข้างนอก"
    beat_en: "HOOK — Rain on coffee shop window, exterior view"
    duration_seconds: 6
    sound: "เสียงฝนหนัก หยดน้ำบนกระจก"
    sound_en: "Heavy rain, water droplets on glass"
    evidence: inferred

  - id: B2
    scene: S1
    beat: "Mali นั่งอ่านหนังสือ เงยขึ้นมองฝน"
    beat_en: "Mali reads book, looks up at rain"
    duration_seconds: 8
    sound: "เสียงร้านกาแฟเบาๆ เสียงหน้ากระดาษ"
    sound_en: "Soft coffee shop ambience, page rustle"
    evidence: inferred

  - id: B3
    scene: S1
    beat: "INSERT — มือจับแก้วกาแฟ ไอน้ำลอย"
    beat_en: "INSERT — Hand cradles coffee cup, steam rises"
    duration_seconds: 5
    sound: "เสียงเซรามิกแตะจานรอง"
    sound_en: "Ceramic cup on saucer"
    evidence: inferred

  - id: B4
    scene: S1
    beat: "Mali ยิ้มเบาๆ กลับไปอ่านหนังสือ"
    beat_en: "Mali smiles gently, returns to book"
    duration_seconds: 6
    sound: "เสียงฝนเบาลง เปียโนเบาๆ เข้า"
    sound_en: "Rain softens, gentle piano enters"
    evidence: inferred

  - id: B5
    scene: S1
    beat: "LOGO — กาแฟบนโต๊ะ โลโก้แบรนด์"
    beat_en: "LOGO — Coffee on table, brand logo"
    duration_seconds: 5
    sound: "เปียโน resolve + tagline VO"
    sound_en: "Piano resolve + tagline voiceover"
    evidence: proposed
```

---

## ขั้น 2: Director output

### Blocking + Performance

```yaml
beats:
  - id: B1
    blocking:
      positions: []  # ไม่มีตัวละครในเฟรม — establishing shot
      spatial_relationship: null
    performance: null
    tempo: slow
    transition_to_next: "dissolve through glass → interior"

  - id: B2
    blocking:
      positions:
        - character: mali
          start: "นั่งที่โต๊ะริมหน้าต่าง ฝั่งใกล้ผนัง"
          start_en: "Seated at window table, wall side"
          end: null
          facing: "ก้มมองหนังสือ → เงยขึ้นมองกระจก"
          facing_en: "Looking down at book → lifts gaze to window"
      spatial_relationship: null
      key_gesture: "นิ้วชี้แตะขอบหน้ากระดาษค้างไว้"
      key_gesture_en: "Index finger rests on page edge"
    performance:
      emotional_note: "สงบแต่เหงา — ไม่ใช่เศร้า ไม่ใช่สุข แค่อยู่คนเดียว"
      delivery: null
      tempo: medium-slow
      physicality: "ร่างกายนิ่ง เบา ไหล่ผ่อน ตาค่อยๆ เลื่อนขึ้น"
      physicality_en: "Still, light body, relaxed shoulders, eyes slowly drift upward"
    tempo: medium-slow
    transition_to_next: "cut on action — สายตาเลื่อนลง → insert มือ"

  - id: B3
    blocking:
      positions:
        - character: mali
          start: "มือขวาจับหูแก้ว"
          start_en: "Right hand on cup handle"
          end: "ยกแก้วขึ้นเล็กน้อย"
          end_en: "Lifts cup slightly"
          facing: null  # insert shot ไม่เห็นหน้า
      spatial_relationship: null
      key_gesture: "นิ้วโอบรอบแก้วเซรามิก สัมผัสอุ่น"
      key_gesture_en: "Fingers wrap around ceramic cup, feeling warmth"
    performance:
      emotional_note: "ความอุ่นจากแก้ว = comfort เล็กๆ ในวันฝนตก"
      tempo: slow
      physicality: "มือเคลื่อนช้า press quality — strong, sustained, direct"
      physicality_en: "Slow hand movement, press quality — strong, sustained, direct"
    tempo: slow
    transition_to_next: "match cut — steam rising → eyes lifting"

  - id: B4
    blocking:
      positions:
        - character: mali
          start: "นั่งเหมือนเดิม มือกลับมาวางบนหนังสือ"
          start_en: "Same seated position, hand returns to book"
          end: null
          facing: "มองกระจก → ยิ้ม → ก้มกลับมาอ่าน"
          facing_en: "Looking at window → smiles → returns gaze to book"
      spatial_relationship: null
      key_gesture: "มุมปากยกขึ้นเบาๆ ไม่ยิ้มกว้าง"
      key_gesture_en: "Corners of mouth lift gently, not a wide smile"
    performance:
      emotional_note: "ยอมรับ — finding peace in solitude ไม่ใช่ happy ending ตื๊ด"
      tempo: medium-slow
      physicality: "glide quality — light, sustained, direct ไหล่ผ่อนลงอีกนิด"
      physicality_en: "Glide quality — light, sustained, direct, shoulders settle slightly"
    tempo: medium-slow
    transition_to_next: "slow dissolve 2s → product shot"

  - id: B5
    blocking:
      positions: []  # product shot ไม่มีตัวละคร
    performance: null
    tempo: slow
    transition_to_next: null

scene_breakdown:
  - scene_id: S1
    int_ext: INT
    time_of_day: "Late afternoon"
    characters: [mali]
    props: ["แก้วกาแฟเซรามิกสีขาว", "หนังสือปกน้ำตาล", "โต๊ะไม้"]
    wardrobe:
      - character: mali
        outfit: "เสื้อถักสีครีม กางเกงผ้ายีนส์สีเข้ม"
    special_requirements:
      - "Golden hour ผ่านกระจกที่มีหยดฝน"
      - "Warm interior lighting (tungsten)"
      - "Rain visible on glass"
    estimated_duration_seconds: 30
    emotional_arc: "solitude → small comfort → acceptance"
    blocking_complexity: simple
```

---

## ขั้น 3: Cinematography output (shot prompts)

### Look bible (ถ้าขอ)

```yaml
look:
  film_stock: "FUJI ETERNA 500T"
  color_temperature: "3200K interior, 5600K daylight through rain"
  palette:
    primary: "warm amber #C4956A"
    secondary: "rain teal #6B9EA0"
    accent: "cream knit #E8DCC8"
  grain: "medium, organic"
  contrast: "low-medium, soft shadows"
```

### Shot prompts (Seedance 2.5)

**Shot 1 / B1 — Establishing (6s)**

```
Cinematic exterior of a small coffee shop on a rainy late afternoon.
Heavy rain streams down the glass storefront. Warm tungsten light
glows from inside, casting amber reflections on wet pavement.
Camera holds static, 35mm lens, eye level.
FUJI ETERNA 500T look, medium grain, teal rain against warm interior.
Rain droplets visible on glass surface in sharp focus.
```

continuity_notes_en: "Rain intensity: heavy. Window: clean glass with water streams. Interior light: warm amber tungsten."

**Shot 2 / B2 — Mali reads, looks up (8s)**

```
Interior coffee shop, golden hour. A young woman with long brown hair
in a cream knit sweater sits at a wooden table by the rain-streaked
window. She reads a book, index finger resting on page edge.
Relaxed shoulders, still body. She slowly lifts her gaze from the
book to the rain on the glass. Medium shot, 50mm lens, slight
camera push in. Warm tungsten interior light, soft shadows.
Rain-streaked window in background, teal daylight filtering through.
```

continuity_notes_en: "Mali: cream knit sweater, long brown hair. Book: brown cover, open. Cup: white ceramic, right side of table. Right hand on book."

**Shot 3 / B3 — Insert: hand on cup (5s)**

```
Extreme close-up of a woman's right hand wrapping around a white
ceramic coffee cup on a wooden table. Steam rises gently from the
cup. Fingers slowly press around the cup, feeling its warmth.
Strong, sustained movement — press quality. 85mm macro lens,
shallow depth of field. Warm amber light from above, soft.
Book spine visible at frame edge, out of focus.
```

continuity_notes_en: "Cup: white ceramic, right hand. Steam: visible. Table: wood. Book at edge of frame."

**Shot 4 / B4 — Mali smiles, returns to book (6s)**

```
Medium close-up of a young woman with long brown hair in a cream
knit sweater. She gazes at a rain-streaked window, then the corners
of her mouth lift gently — not a wide smile, a quiet acceptance.
She lowers her gaze back to an open book. Light, sustained movement
— glide quality. Shoulders settle slightly. 50mm lens, eye level.
Warm tungsten key light, rain-teal fill from window.
```

continuity_notes_en: "Same cream sweater, same table, same window. Book now back in focus. Cup at right edge."

**Shot 5 / B5 — Product/logo (5s)**

```
Top-down close-up of a white ceramic coffee cup on a wooden table,
steam curling upward. An open brown-covered book beside it.
Rain-streaked window light casts soft teal-amber patterns on the
table surface. Static camera, 35mm lens. Clean composition with
space for logo overlay at center-bottom. FUJI ETERNA 500T grain.
```

continuity_notes_en: "Cup: same white ceramic. Book: same brown cover. Table: same wood. Logo space: center-bottom third."

---

## Sound recipe

```yaml
sound_design:
  ambience_bed: "Coffee shop interior: espresso machine hum (distant),
    soft patron murmur, ceramic clinks, rain on glass (constant)"

  foley:
    - shot: B2
      action: "page rustle"
      sync: 1.5s
      surface: paper
    - shot: B3
      action: "ceramic cup lifted from wooden table"
      sync: 2.0s
      surface: ceramic on wood
    - shot: B3
      action: "cup set down gently"
      sync: 4.0s
      surface: ceramic on wood

  music:
    style: "Sparse piano, melancholic but warm, single melody line"
    enters: "B4 at 2.0s"
    duration: "11s (through B4 and B5)"
    exits: "Resolve on B5 logo beat"

  mix_notes: "Rain ambience constant but dips -3dB when piano enters.
    Foley ceramic sounds clear above ambience. Piano underneath everything."
```

---

## สรุป

| ขั้น | Input | Output | Duration |
|---|---|---|---|
| Brief | "คลิปโฆษณากาแฟ 30 วิ..." | — | — |
| Screenwriter | Brief | 5 beats + 1 character + YAML | — |
| Director | YAML | Blocking + performance + pacing + scene breakdown | — |
| Cinematography | Enriched YAML | 5 shot prompts + look bible + continuity notes | 30s |
| Sound | Shot prompts | Sound recipe (ambience + 3 foley + 1 music cue) | — |

Total: จาก 2 บรรทัด brief → 5 shot prompts พร้อม copy ไปใช้กับ Seedance 2.5 + sound recipe.
