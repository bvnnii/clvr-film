# Color Lock — คุมสีข้ามคลิปให้เป็นหนังเรื่องเดียวกัน

ใช้เมื่อมีตั้งแต่ 2 คลิปขึ้นไปที่จะตัดต่อรวมกัน ทำ **ก่อน** gen คลิปแรก

ตัวเลขเกณฑ์ในไฟล์นี้เป็นข้อเสนอ ขอบเขตการทดสอบอยู่ในหัวข้อ 6

## 1. กรณีจริงที่เป็นที่มา

MV ฉากสวนกลางคืน gen แยกสองคลิปด้วย Muse Video 2.0 บรรทัด look เหมือนกันทุกตัวอักษร แต่สีออกมาคนละโทน (ค่าที่ผู้ใช้ส่งมา)

| | S01 | S02 |
|---|---|---|
| Mean RGB | 68, 54, 47 | 34, 32, 33 |
| Warmth (R−B)/mean | ประมาณ 0.38 | ประมาณ 0.03 |
| คำแสงในเนื้อช็อต | warm lantern light | cool moonlight |

ภาพสถานที่ติดส้มจัด (R−B +33 ถึง +48) แต่ข้อความสั่งทั้งอุ่นและเย็น **สาเหตุที่คาด** คือคำในเนื้อช็อตเป็นตัวตัดสินว่าจะเทไปฝั่งไหน ยังไม่ได้ทดสอบเปลี่ยนทีละตัวแปร

**อ่านตัวเลขนี้แบบเผื่อใจ** เป็นค่าเฉลี่ยทั้งเฟรม ซึ่งปนสิ่งที่อยู่ในภาพด้วย ช็อตโคมกับช็อตท้องฟ้าย่อมต่างกันแม้สีตรง ดู [เกณฑ์สี](#6-เกณฑ์สี)

## 2. ขั้นตอน

1. **วัดภาพอ้างอิงทุกภาพ** ด่านจะวัดภาพสถานที่และภาพ look ให้ จดว่าภาพไหนอุ่น เย็น หรือมืดกว่าเพื่อน
2. **ให้ user เลือกโทนของแต่ละสถานที่** ถามครั้งเดียว มีภาพให้เทียบ ถ้าทั้งเรื่องโทนเดียวก็ใช้โทนเดียว
3. **แก้ภาพที่สวนโทน** ปรับสีภาพสถานที่ให้เข้าโทนหลักที่ภาพนั้นใช้ก่อน ถูกกว่าแก้ทุกคลิป แต่**อย่าปรับสถานที่ที่ตั้งใจให้ต่าง**
4. **เขียนประโยค color lock หนึ่งประโยคต่อโทน** ใช้คำต่อคำทุกคลิปในสถานที่นั้น
5. **ลบคำสีและแสงที่สวนกัน** ออกจากเนื้อช็อต
6. **gen คลิปแรกคลิปเดียว** user อนุมัติแล้วใช้เฟรมจากคลิปนี้เป็นเฟรมล็อกสี ([Look](../prompts/reference-sheets.md))
7. **gen คลิปที่สองคลิปเดียว** ผ่านทั้งสีและ user จึงทำที่เหลือ

## 3. ประโยค color lock

ใช้ประโยค `Grade:` ตาม[โครงมาตรฐาน](../prompts/seedance.md#0-โครงมาตรฐาน) บอก 5 อย่าง: **เกรน, ความสด, สีเงา, สีสว่างสีเดียวและมาจากไฟอะไร, ผิว** อยู่ต่อจากประโยค `Look:` ใน**บรรทัดแรกๆ** ของ prompt

```text
Grade: [coarse / fine] film grain, [desaturated / muted / rich] colour, [hue] shadows, [hue] from [real source] as the only bright accent, [hue] [source] bokeh, natural skin texture, not a polished render.
```

**ตัวอย่าง: กลางคืนโทนอุ่น**
```text
Grade: coarse film grain, desaturated colour, emerald-green shadows, warm gold from the hanging lanterns as the only bright accent, creamy gold lantern bokeh, natural skin texture, not a polished render.
```

- **เงากับแสงคนละสี** สีเดียวทั้งภาพ เช่น เงาน้ำตาลกับไฮไลต์อำพัน ออกมาแบนและตีความได้กว้าง
- บอกลำดับแสงใน `lighting` ของสถานที่ ใส่ใน prompt คำต่อคำ เช่น `warm gold lantern glow is the main light on faces, the moon only a cool edge on hair and stone` สีรองที่อยู่ในประโยคนี้ไม่นับว่าสวนโทน
- **Muse Video** ตัด `not a polished render` ออก

มีพระจันทร์ในโทนอุ่นได้ แต่ให้เป็นวัตถุ ไม่ใช่แหล่งแสงหลัก:

| สวนโทน | เข้าโทน |
|---|---|
| `bare shoulder catching cool moonlight` | `bare shoulder catching the lantern glow, a pale moon small in the dark sky` |

### เรื่องที่มีหลายสถานที่

ถ้า MV เปลี่ยนโลกตามฉาก ให้แต่ละที่มีโทนของตัวเอง ใส่ใน `looks` ชื่อตรงกับ `scene` ของคลิป ที่ไหนไม่ใส่จะใช้โทนกลางของเรื่อง

```json
"looks": {
  "fire_garden": {"dominant": "warm", "look_approved": "คำพูดของ user", "color_lock": "Grade: ... ember-red shadows, warm fire orange from the braziers as the only bright accent ..."},
  "mirror_pond": {"dominant": "cool", "look_approved": "คำพูดของ user", "color_lock": "Grade: ... ink-violet shadows, cool silver from the moon as the only bright accent ..."}
}
```

- ภาพสถานที่ใน `references` ใส่ `"place": "mirror_pond"` ด่านจะเทียบกับโทนของที่นั้น
- ผิวและหน้าตัวละครยังต้องเป็นคนเดิมทุกโทน
- โทนเปลี่ยนตรงที่เปลี่ยนสถานที่ ไม่ใช่กลางฉาก ถ้าเปลี่ยนกลางฉาก เช่น ความทรงจำ ให้ user ยืนยัน แล้วใส่ `look_exception`

**เคสจริง (2026-12-26):** MV 54 ช็อตมีสวนแดง สวนทอง และสวนม่วงในภาพอ้างอิง แต่กฎโทนเดียวทั้งเรื่องทำให้ผลตรวจนับแสงจันทร์สีฟ้าเป็นข้อเสีย ภาพส่วนใหญ่จึงออกมาเป็นกลางคืนสีส้มคล้ายกัน

## 4. เลือกวิธีต่อคลิป

| สถานการณ์ | วิธี |
|---|---|
| ฉากเดิม เหตุการณ์ต่อกัน และโมเดลต่อคลิปได้ | ต่อจากคลิปที่อนุมัติแล้ว |
| เปลี่ยนสถานที่ หรือเริ่มช่วงใหม่ | เฟรมล็อกสี + ประโยค color lock |
| โมเดลไม่รับทั้งสองแบบ | start frame ที่ปรับสีแล้ว |

- **ต่อได้เฉพาะคลิปที่ผ่านแล้ว** ถ้าคลิปต้นทางสีเพี้ยน คลิปถัดไปอาจเพี้ยนตาม
- **อย่าต่อยาวโดยไม่เช็ก** เทียบทุกคลิปกับเฟรมล็อกสี ไม่ใช่กับคลิปก่อนหน้า เพราะสีอาจค่อยๆ ไหล
- การต่อคลิป **ไม่ได้รับประกันสี** ยังต้องวัด
- **Muse Video 2.0:** `previous_video` ใช้ร่วมกับคำสั่งคัดลอกเสียงจาก `@Audio1` ไม่ได้ ถ้าเอาเสียงออกแล้ว ให้กลับมาพิจารณา `previous_video` ใหม่ ([muse-video](../prompts/muse-video.md))

คำสั่งเมื่อใช้เฟรมล็อกสี:
```text
[Image N] is a color reference only: match its white balance, exposure and shadow tint. Do not copy its people, objects, layout or framing.
```

## 5. ไฟล์ project.json

ที่อยู่ไฟล์นับจากโฟลเดอร์ของ `project.json` สคริปต์วัดไฟล์เอง ไม่รับค่าสีที่พิมพ์มา

```json
{
  "model": "seedance-2.5",
  "can_continue": true,
  "max_chars": null,
  "max_seconds": 15,
  "dominant": "warm",
  "look_approved": "คำพูดจริงของ user ตอนเลือกโทน",
  "color_lock": "Grade: coarse film grain, desaturated colour, ...",
  "kit": {"camera": "ARRI ALEXA 35", "lens": "Cooke Panchro/i Classic S35", "filter": "Black Pro-Mist"},
  "lighting": {"garden": "iron lanterns beside the gate"},
  "locks": {"MALI": "Mali from @Image1, ivory silk dress, small mole beneath her left eye."},
  "references": [
    {"file": "mali_face.png", "role": "face"},
    {"file": "garden.png", "role": "location"}
  ],
  "clips": [
    {"id": "S01", "scene": "garden", "link": "new", "seconds": 10, "actions": ["walks to the gate"], "shots": ["..."],
     "start": {"hood": "hood down", "gate": "gate closed"}, "end": {"hood": "hood down", "gate": "gate closed"},
     "staging": {"MALI": {"depth": "midground", "facing": "toward the gate", "doing": "runs her hand along the rail", "face": "her jaw tightens", "weight": "her weight on the back heel", "wants": "ให้ประตูเปิดก่อนมีคนเห็น"}},
     "turn": "her hand stops on the rail", "tail": "her breath still uneven",
     "uses": ["MALI"], "labels": {"@Image1": "mali_face.png", "@Image2": "garden.png"}, "prompt": "...",
     "output": "S01.mp4", "attempts": 1, "made_from": "ab12cd34", "approved": "คำพูดจริงของ user",
     "samples": [{"at": 2.0, "seen": {"size": "WS", "angle": "eye", "move": "Truck"}, "regions": {}},
                 {"at": 8.0, "seen": {"size": "MCU", "angle": "low", "move": "Dolly in"}, "regions": {"skin": [0.42, 0.20, 0.50, 0.32], "dress": [0.40, 0.55, 0.52, 0.75]}}]},
    {"id": "S02", "scene": "garden", "link": "previous", "from": "S01", "seconds": 7, "actions": ["turns to the moon"], "shots": ["..."],
     "start": {"hood": "hood down", "gate": "gate closed"}, "end": {"hood": "hood down", "gate": "gate closed"},
     "staging": {"MALI": {"depth": "foreground", "facing": "over her shoulder", "doing": "holds the gate bar", "face": "her smile slips", "weight": "her hip against the gate", "wants": "ไม่ให้แขกเปลี่ยนใจ"}},
     "turn": "her smile slips", "tail": "her thumb still moving along the bar",
     "uses": ["MALI"], "labels": {"@Image1": "mali_face.png"}, "prompt": "..."}
  ]
}
```

ไฟล์เต็มที่ไม่ผิดกฎ รอแค่ keyframe รวม `shots`: [production-project.json](../../examples/production-project.json)

| ช่อง | กติกา |
|---|---|
| `max_seconds` | ความยาวต่อ gen ที่ใช้ได้ผล ไม่ใส่ถือว่า 15 คลิปติดกันในสถานที่เดียวกันที่รวมแล้วไม่เกินนี้ต้องเป็น gen เดียว ยกเว้นใส่เหตุใน `clips[].split_why` ([รวมช็อต](../prompts/seedance.md#รวมช็อตไว้ใน-gen-เดียว)) |
| `kit` | กล้อง เลนส์ ฟิลเตอร์ ชุดเดียวทั้งเรื่อง เลือกจาก [เมนู](../catalog.json) ด่านแปลงเป็นประโยค `Look:` ที่มีชื่อรุ่น ต้องอยู่ในทุก prompt เหมือนกันคำต่อคำ ห้ามปนรุ่นอื่น ชื่อกล้องช่วยบอกลักษณะภาพ **ยังไม่มีผลทดสอบว่าทำให้โทนตรงกันข้ามคลิป** จึงยังต้องมี `color_lock` |
| `lighting` | แหล่งแสงหลักของแต่ละฉาก วลีนี้ต้องอยู่ในทุก prompt ของฉากนั้น |
| `shots` | ทุกช็อต: `size`, `angle`, `move`, `rig`, `light` เขียนสั้นเป็นคำเดียวได้ เช่น `"size": "WS"` ด่านจะหาคำใน prompt เอง หรือเป็น `{pick, cue}` โดย `pick` มาจากเมนูและ `cue` คือคำที่ใช้จริงใน prompt บวก `mm`, `seconds`, `reveals`, `viewpoint` (วลีใน prompt ว่ากล้องอยู่ตรงไหน ไกลแค่ไหน), `keyframe` (ไฟล์ภาพนิ่งที่แนบใน `labels`), `keyframe_prompt` (prompt ของภาพนั้น) และ `keyframe_ok` (คำพูดของ user ตอนเลือก) |
| `can_continue`, `max_chars` | เอาจาก adapter ของโมเดลและ host ที่ใช้ เอกสารไม่ระบุเพดานให้ใส่ `null` |
| `locks` / `uses` | ข้อความที่ต้องเหมือนเดิมคำต่อคำ / อันไหนอยู่ในช็อตนี้ |
| `marks` | จุดจำเฉพาะตัวของตัวละครแต่ละคน วลีต้องอยู่ใน `locks` และไม่ซ้ำกัน เช่น `{"MALI": "small mole beneath her left eye"}` |
| `shots[].cut` | `{pick, why}` ช็อตนี้ต่อจากช็อตก่อนด้วยอะไร ทุกช็อตยกเว้นช็อตแรกของเรื่อง เหตุผลห้ามซ้ำ ([AI slop ข้อ 10](../ai-slop.md)) |
| `looks` | โทนของแต่ละสถานที่ ดูหัวข้อ 3 |
| `storyboard` | `{"file", "ok"}` ภาพ master storyboard แผ่นเดียวของทั้งเรื่อง และคำพูดของ user ตอนเลือก |
| `labels` | ไฟล์ที่แนบกับคลิปนี้จริง ใช้ได้ทั้ง `@Image1` และ `@ชื่อไฟล์.png` หนึ่งภาพมีหนึ่งหน้าที่ |
| `references[].shows` | สภาพที่เห็นในภาพ เช่น `{"hood": "hood down"}` ต้องตรงกับ `start` ของคลิปที่แนบ |
| `link` | `new` คลิปแรกเท่านั้น / `previous` / `color_frame` |
| `actions` | เหตุการณ์หลักทุกอย่างในช็อต ไม่นับลมหายใจหรือผมปลิว |
| `staging` | ทุกคนในเฟรม: `depth` (foreground / midground / background), `facing`, `doing`, `face`, `weight`, `wants` ทุกวลียกเว้น `wants` ต้องอยู่ใน prompt `weight` คือน้ำหนักลงที่ไหน ไม่เห็นตัวในคลิปใส่ `unseen` `face` ไม่บังคับ ถ้าใส่ต้องมาหลัง `weight` ใน prompt และห้าม neutral, calm หรือ lips parted ไม่มีคนใส่ `{}` |
| `turn` | สิ่งที่เปลี่ยนให้เห็นในช็อต วลีนี้ต้องอยู่ใน prompt ส่วน `wants` ห้ามอยู่ ([scene design](../directing/scene-design.md)) |
| `tail` | สิ่งที่ยังขยับในวินาทีสุดท้าย วลีนี้ต้องอยู่ใน prompt |
| `lineup_ok` | user ต้องการให้ยืนเรียงแถวจริง ใส่คำพูดของ user |
| `attempts` | รอบที่ gen ด้วย prompt คนละแบบ 3 takes จาก prompt เดิมนับเป็น 1 |
| `made_from` | รหัสที่ด่านพิมพ์ในบรรทัด READY ตอนสั่ง gen แก้ prompt ทีหลังแล้วรหัสจะไม่ตรง |
| `start` / `end` | สภาพที่ต้องต่อกัน วลีใน `start` ต้องอยู่ใน prompt และต้องตรงกับ `end` ของคลิปก่อนในฉากเดียวกัน |
| `camera_waiver` | user รับช็อตที่กล้องไม่ตรงแผนได้ ใส่คำพูดของ user |
| `samples` | `seen` คือสิ่งที่ดูจากคลิปจริงแล้วเห็น ห้ามลอกจากแผน; หนึ่งรายการต่อหนึ่งช็อต ด่านหาจุดตัดเองและ FAIL ถ้าขาดช็อตไหน `regions` คือจุดเทียบสี `[x0, y0, x1, y1]` สัดส่วน 0-1 ใช้ชื่อเดียวกันทุกคลิป ช็อตที่ไม่มีจุดเทียบใส่ `{}` |
| `designs` / `clips[].design` | [ใบออกแบบซีน](../directing/scene-design.md#ใบออกแบบซีน) ต้องมี `pattern`, `from` (`scene`, `source`, `take`), `does`, `turn`, `moves`, `seat`, `light`, `cut` หลายคลิปใช้ร่วมกันได้ `pattern` มาจาก [แบบซีน](../directing/scene-patterns.md) หรือ `custom: เหตุผล` |
| `still` | มีคนยืนนิ่งโดยตั้งใจ `{"why": "เหตุ", "moves": "วลีใน prompt ว่าอะไรยังขยับ"}` |
| `prompt_slop` | 4 ข้อที่ต้องตอบเอง: `anywhere_place`, `plastic`, `flat_space`, `vacuum_sound` เป็นวลีจริงจาก prompt ไม่ซ้ำกัน ([prompt-slop-check](../../skills/prompt-slop-check/SKILL.md)) |
| `slop` | ผลเช็ก [AI slop](../ai-slop.md) 12 ข้อของคลิปที่ gen แล้ว แต่ละข้อเป็น `{found, saw}` เจอข้อเดียวคือ FAIL |
| `approved`, `look_approved` | คำพูดจริงของ user เท่านั้น |
| `look_exception`, `color_waiver`, `color_ok` | ข้อยกเว้นเรื่องโทน / สีคลิป / สีภาพอ้างอิง ใส่คำพูดของ user |

```bash
python3 scripts/production_gate.py project.json
```

## 6. เกณฑ์สี

เทียบ **จุดเดียวกัน** ระหว่างคลิปกับคลิปแรกของโทนเดียวกัน ไม่เทียบทั้งเฟรม

**เลือกจุด:** อย่างน้อย 2 จุดที่มีในทุกคลิป เช่น แก้มของตัวละครคนเดิมและชุดเดิม เลือกพื้นที่เรียบ เลี่ยงเงาแข็ง ไฮไลต์จ้า และขอบวัตถุ เปิดเฟรมดูก่อนใส่พิกัด ห้ามเดา

| ผล | แปลว่า | ทำอะไร |
|---|---|---|
| ทุกจุดอยู่ในเกณฑ์ | สีตรงพอ | ไปต่อ |
| บางจุดเกิน หรือมีจุดเทียบไม่ถึง 2 | ตัดสินด้วยตัวเลขไม่ได้ | HOLD ส่งภาพ `--sheet` ให้ user เทียบ |
| ทุกจุดเกิน | สีหลุด | FAIL หยุดสาย |

เกณฑ์คือ warmth ต่างไม่เกิน 0.10 และความสว่างไม่เกิน 1.25 เท่า เป็นค่าที่เสนอ

**ทดสอบแล้วแค่ไหน (2026-12-24)** ใช้ภาพถ่ายจริง 8 ภาพ สุ่มจุดเทียบ 1,600 ชุด

| | ทั้งเฟรม (เลิกใช้) | เทียบ 2 จุด |
|---|---|---|
| สีเดียวกัน แต่ถูกตัดสินว่าหลุด | 60% | 3.5% และส่งให้ user ดูอีก 28% |
| สีหลุดระดับ S01/S02 แต่จับไม่ได้ | 1% | 0% |

**คลิป AI จริง 1 คู่** (S01/S02 ในหัวข้อ 1) ด่านตีตก S02 ทั้งสองช็อต ผิว อก และเสื้อไหมพรมเย็นลง 0.21–0.43 พอเกรดสีแล้วเปลี่ยนเป็น HOLD ให้ user ดู

ที่ตัวเลขไม่เห็น แต่ตาเห็น: S01 ฮู้ดลงผมยาวโผล่ S02 สวมฮู้ด และประตูที่ปิดอยู่เปิดเองระหว่างคัต จึงต้องมี `start` / `end`

ยังไม่ได้ทดสอบกับคลิปจริงมากกว่านี้ หรือกับสีที่ไหลทีละน้อย

## 7. แก้คลิปที่ gen แล้ว

1. **เกรดสีใน post ก่อน** ปรับ exposure แล้วค่อย white balance เทียบที่ผิวตัวละคร
2. เกรดแล้วเงาแตก สีผิวเพี้ยน หรือทิศแสงผิด จึง gen ใหม่
3. gen ใหม่ให้แก้ทีละอย่าง: คำแสงในช็อต → ภาพอ้างอิง → วิธีต่อคลิป

## Quality gate

- [ ] `production_gate.py` ได้ PASS ก่อน gen
- [ ] วัดภาพอ้างอิงก่อนเขียน prompt
- [ ] user เลือกโทนของทุกสถานที่แล้ว และสถานที่ที่ตั้งใจให้ต่างยังดูต่าง
- [ ] ประโยค color lock เหมือนกันคำต่อคำทุกคลิปในสถานที่เดียวกัน
- [ ] ไม่มีคำแสงในช็อตที่สวนโทน
- [ ] ทุกคลิปมีวิธีต่อ และตรงกับข้อห้ามของโมเดล
- [ ] gen เฉพาะคลิปในบรรทัด READY
- [ ] ทุกข้อยกเว้นเป็นคำพูดจริงของ user
