# Speed & Time — ความเร็วภาพและเวลา

ใช้เมื่อ brief มี slow motion, fast motion, time-lapse, hyperlapse, speed ramp, freeze หรือ reverse และเมื่อทำ MV ที่ต้องลงจังหวะเพลง ความเร็วของ **กล้อง** อยู่ใน [movement.md](movement.md) ส่วนจังหวะการตัดอยู่ใน [pacing & transitions](../directing/pacing-transitions.md)

Prompt cue ในไฟล์นี้เป็นข้อเสนอ ยังไม่ใช่ผลทดสอบ

## 1. แยก 3 อย่างก่อนเลือก

| ชั้น | คำถาม | ตัวอย่าง |
|---|---|---|
| Action speed | ตัวละครขยับช้าหรือเร็วจริงไหม | เธอยกมือช้าๆ |
| Time rate | เวลาในภาพเดินช้าหรือเร็วกว่าจริงไหม | หยดน้ำลอยช้า |
| Edit pace | ช็อตยาวหรือสั้นแค่ไหน | ตัดทุก 2 วินาที |

`moves slowly` คือคนขยับช้า ส่วน `slow motion` คือทุกอย่างช้าพร้อมกัน ทั้งผม ผ้า ฝน และฝุ่น เขียนให้ตรงกับที่ต้องการ

## 2. สองทางในการทำ

| ทาง | เมื่อไหร่ | ข้อควรระวัง |
|---|---|---|
| **In-prompt** | ต้องการความรู้สึกช้า ไม่ต้องคุมตัวเลข | โมเดลอาจแค่ทำให้คนขยับช้า และเปอร์เซ็นต์ความเร็วไม่แน่นอน |
| **Post / conform** | ต้องคุมความเร็วหรือจุด ramp แม่นๆ | ต้องมีเฟรมพอ ถ้าไม่พอจะเป็นการเดาเฟรม |

**ค่าเริ่มต้น:** ถ้าต้องลงจังหวะเพลงหรือ ramp ให้ gen แบบ real-time แล้วทำความเร็วใน post

### สูตร conform

```
ความเร็ว (%) = timeline fps ÷ source fps × 100
ความยาวใหม่ = ความยาวเดิม × source fps ÷ timeline fps
```

| Source → timeline | ความเร็ว | คลิป 10 วิ กลายเป็น |
|---|---|---|
| 48 → 24 fps | 50% | 20 วิ |
| 50 → 25 fps | 50% | 20 วิ |
| 50 → 24 fps | 48% | 20.8 วิ |
| 24 → 24 fps | 100% | 10 วิ (ช้ากว่านี้ต้องเติมเฟรม) |

LTX-2.5 มีตัวเลือก 48/50 fps ([adapter](../prompts/ltx.md)) โมเดลที่ออก 24 fps ต้องใช้ frame interpolation ซึ่งพังง่ายตรงนิ้ว ผม น้ำกระเซ็น และของที่บังกัน อย่าเรียก interpolation ว่าเป็น high-frame-rate จริง

## 3. คลังเทคนิค

| เทคนิค | ใช้เล่าอะไร | Prompt cue | ตรวจ |
|---|---|---|---|
| Slow motion | ขยายวินาทีสำคัญ | `Filmed in slow motion: hair, fabric and raindrops all drift at the same reduced rate` | ทุกอย่างช้าเท่ากัน |
| Fast motion | เร่ง ตลก วุ่นวาย | `Fast-motion footage; pedestrians move in quick, clipped steps` | ไม่ใช่กล้องวิ่งเร็ว |
| Time-lapse | เวลาผ่านไป | `Locked camera time-lapse; cloud shadows sweep across the street as daylight fades to night` | กล้องนิ่ง แสงเปลี่ยนต่อเนื่อง |
| Hyperlapse | เดินทางผ่านเวลา | `Hyperlapse moving forward along the avenue; the landmark stays centered while traffic streaks past` | landmark ไม่ morph |
| Speed ramp | เน้นจังหวะปะทะ | gen real-time แล้ว ramp ใน post | จุด ramp ตรง action หรือ beat |
| Freeze | หยุดคิด หรือเปิดตัวละคร | ทำใน post จากเฟรมที่คม | เสียงหยุดหรือไปต่อ เลือกอย่างตั้งใจ |
| โลกหยุด กล้องขยับ | เหนือจริง | `Everyone and every droplet is suspended motionless while the camera arcs slowly around them` | คนไม่กะพริบตา |
| Reverse | ย้อนเวลา | gen ปกติแล้ว reverse ใน post | ทิศควัน น้ำ และการเดิน |

หนึ่งช็อตใช้หนึ่งเทคนิค และต้องตอบได้ว่าคนดูควรเห็นหรือรู้สึกอะไรเพิ่ม

## 4. Continuity

- **Slow motion:** action ใช้เวลาบนจอนานขึ้น ลดจำนวน action ต่อคลิป
- **Time-lapse / hyperlapse:** การล็อกแสงของฉากถูกยกเว้น ให้ระบุแสงเริ่มและแสงจบเป็น state ใหม่
- **Cut ระหว่างความเร็ว:** match ท่าและทิศการเคลื่อนที่ ไม่ใช่แค่ตำแหน่ง
- **Motion blur:** real-time ที่ยืดใน post ยังมี blur ของความเร็วเดิม ดู [optical imperfections](../lens/optical-imperfections.md)

## 5. เสียงและบทพูด

- ห้ามวางบทพูดแบบ lip-sync ในช็อต slow motion เว้นแต่ตั้งใจให้เสียงยืดหรือเป็น voice-over
- native audio จะไม่ตรงหลัง conform ให้วางเสียงใหม่ตาม [sound design](../sound/sound-design.md)

## 6. MV: ลงจังหวะเพลง

```
1 beat (วินาที) = 60 ÷ BPM
1 ห้อง 4/4 (วินาที) = 240 ÷ BPM
```

ตัวอย่าง 120 BPM: 1 beat = 0.5 วิ, 1 ห้อง = 2 วิ, 4 ห้อง = 8 วิ

1. ทำตารางเพลงก่อน: ท่อน, เวลาเริ่ม, จำนวนห้อง
2. เลือก beat ที่ภาพต้องลง แล้ว gen คลิปยาวกว่าช่วงใช้จริงเพื่อมีที่ trim
3. วาง ramp หรือ cut ใน post ให้ตรง beat เพราะ timecode ใน prompt ไม่แม่นระดับเฟรม
4. ช็อตร้อง: gen ที่ความเร็วปกติ ถ้าอยากได้ภาพช้าแต่ปากตรงเพลง ต้องใช้การร้องที่เร่งเท่ากับอัตราที่จะยืด (ยืดเหลือ 50% ต้องร้องกับเพลงเร็ว 2 เท่า)

## 7. YAML

```yaml
beats:
  - id: B4
    duration_seconds: 4        # เวลาบนจอหลังปรับความเร็ว
    time_treatment:
      type: slow_motion        # real_time | slow_motion | fast_motion | time_lapse | hyperlapse | speed_ramp | freeze | reverse
      method: post             # in_prompt | post
      playback_percent: 50     # ใส่เมื่อ method เป็น post
      source_seconds: 2        # ความยาว footage ที่ใช้
      reason_en: "Stretch the moment their hands first touch"
      sync_to: null            # เช่น "chorus 1, bar 1, beat 1"
```

สำหรับความเร็วคงที่: `source_seconds = duration_seconds × playback_percent ÷ 100` ไม่ใส่ `time_treatment` หมายถึง real-time

## Quality gate

- [ ] แยก action speed, time rate และ edit pace แล้ว
- [ ] บอกว่าทำใน prompt หรือ post
- [ ] `duration_seconds` คือเวลาบนจอ และ `source_seconds` คำนวณตรง
- [ ] ไม่มี lip-sync ในช็อตที่ถูกยืดโดยไม่ตั้งใจ
- [ ] Time-lapse มีแสงเริ่มและแสงจบ
- [ ] ไม่อ้าง interpolation เป็น high-frame-rate จริง
- [ ] เทคนิคมีเหตุผลทางเรื่อง

## Sources

- [LTX — LTX-2.5](https://docs.ltx.io/models/ltx-2-5) — ตัวเลือก 48/50 fps
- [Kling 4.0 User Guide](https://kling.ai/quickstart/kling-4-model-user-guide) — คุมจังหวะผ่าน timestamp
- สูตร conform และ BPM เป็นการคำนวณตรง ไม่ใช่ค่าจากผู้ผลิต
