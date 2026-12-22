# Blocking & Staging

ตำแหน่งและการเคลื่อนที่ของตัวละครในฉาก — Director ตัดสินใจ, DP ใช้ข้อมูลนี้วางกล้อง.

## Blocking vs Staging

| Term | หมายถึง | ใครตัดสินใจ |
|---|---|---|
| **Blocking** | การเคลื่อนที่ของนักแสดง — เดินจากไหนไปไหน | Director |
| **Staging** | ตำแหน่งของวัตถุ, props, และกล้องสัมพันธ์กับ blocking | Director + DP |

Sources: [StudioBinder — Blocking and Staging](https://www.studiobinder.com/blog/blocking-and-staging/), [No Film School — Film Blocking Guide](https://nofilmschool.com/film-blocking-guide).

## Geometric patterns

รูปทรงที่ตัวละครสร้างในเฟรม — แต่ละแบบสื่อความหมายต่างกัน.

### 1. Triangle

ตัวละคร 3 คน (หรือ 2 คน + 1 จุดสนใจ) จัดเป็นสามเหลี่ยม.

| Element | Meaning |
|---|---|
| Apex (จุดยอด) | ดึงสายตา — ตัวละครสำคัญที่สุดอยู่ตรงนี้ |
| Breaking formation | ตัวละครที่ออกจากสามเหลี่ยม = signal conflict หรือ change |
| Default for dialogue | สามเหลี่ยมเป็น default ที่ปลอดภัยที่สุดสำหรับฉากคุยกัน |

Example: *A Clockwork Orange* — the droogs sit in a triangle until Alex descends the stairs and breaks the formation.

### 2. Diagonal

ตัวละครจัดแนวทแยงมุมข้ามเฟรม.

| Element | Meaning |
|---|---|
| Depth | สร้าง depth ใน 2D frame — foreground กับ background เชื่อมกัน |
| Tension | เส้นทแยงสร้างความไม่สมดุล — dynamic กว่าแนวนอน |
| Movement | ตัวละครเดินตามแนวทแยงเข้าหากล้อง = intense, ออกจากกล้อง = retreat |

### 3. Lateral (แนวนอน)

ตัวละครเรียงแถว side by side.

| Element | Meaning |
|---|---|
| Equality | ทุกคนอยู่ระดับเดียว — ไม่มีใครเด่นกว่า |
| Confrontation | หันหน้าเข้าหากัน = face-off |
| March / unity | เดินคู่กัน = partnership หรือ solidarity |

### 4. Circle

ตัวละครเคลื่อนที่เป็นวงกลม.

| Element | Meaning |
|---|---|
| Ritual / ceremony | วนรอบกัน = standoff, negotiation, or ritual |
| Closed loop | ไม่มีทางออก — ตัวละครถูกขังอยู่ในสถานการณ์ |
| Power balance | ไม่มีใครได้เปรียบ — ทั้งคู่เท่ากัน |

Example: *Kill Bill Vol. 1* — the Bride and O-Ren Ishii circle each other in the snowy garden.

### 5. V-shape / Funnel

ตัวละครหนึ่งอยู่ด้านหน้า อีกกลุ่มกระจายด้านหลัง.

| Element | Meaning |
|---|---|
| Leadership | คนนำอยู่ apex ของ V |
| Power projection | ยิ่ง V กว้าง ยิ่ง dominant |
| Isolation | กลับ V — คนเดียวถูกล้อม |

## Movement patterns

การเคลื่อนที่ของตัวละครสื่อความหมาย.

| Pattern | Description | Emotional signal |
|---|---|---|
| **Cross** | เดินตัดจากฝั่งหนึ่งไปอีกฝั่ง | เปลี่ยนสถานะ, ตัดสินใจ |
| **Counter-cross** | สองคนเดินสวนกัน | ขัดแย้ง, แยกทาง |
| **Advance** | เดินเข้าหาอีกคน | กดดัน, ลุกล้ำ, intimate |
| **Retreat** | ถอยออก | หลีกเลี่ยง, ยอมแพ้, กลัว |
| **Circuitous** | เดินอ้อม ไม่ตรง | ลังเล, หลีกเลี่ยงการเผชิญหน้า |
| **Stand-rise** | ลุกจากที่นั่ง | อำนาจเปลี่ยนมือ, escalation |
| **Sit-down** | นั่งลง | ยอมรับ, submission, หมดแรง |
| **Turn-away** | หันหลังให้ | ปฏิเสธ, dismissal, ซ่อนอารมณ์ |

Sources: [No Film School — Blocking a Conversation](https://nofilmschool.com/blocking-a-conversation), [Videomaker — Everything You Need to Know About Blocking](https://www.videomaker.com/article/15091-blocking-people).

## Spatial relationship = power

ระยะห่างและระดับสูง-ต่ำสื่ออำนาจ.

| Relationship | Signal |
|---|---|
| ใกล้ (< 1 arm's length) | Intimate — รัก, คุกคาม, ลับ |
| กลาง (1-2 arm's length) | Personal — สนทนาปกติ |
| ไกล (> 2 arm's length) | Social/formal — ห่างเหิน, เป็นทางการ |
| สูงกว่า (ยืน vs นั่ง, บันได, เวที) | Dominant — มีอำนาจ |
| ต่ำกว่า | Submissive — ด้อยอำนาจ |
| เท่ากัน | Equal footing |

Example: *Django Unchained* — Django begins shackled and seated (powerless) while traders move freely around him. As his power grows, his physical position rises.

## Rules for AI video

Blocking สำหรับ AI video ต่างจาก live-action:

1. **หนึ่ง action ต่อ clip.** AI video 4-10 วินาทีรับได้แค่ 1 movement pattern ต่อคลิป — ซ้อน 2 patterns จะได้ morphing
2. **World-space เท่านั้น.** ใช้ landmark (โต๊ะริมหน้าต่าง, ประตู, เคาน์เตอร์) ไม่ใช่ screen direction
3. **Contact points.** ระบุจุดสัมผัสกับพื้นผิว (เท้าบนพื้นหิน, มือจับราวเหล็ก) ป้องกัน "floating" problem
4. **Start + end position ชัดเจน.** AI ต้องการ keyframe — ถ้าไม่บอกจุดจบ จะ interpolate แบบสุ่ม
5. **ระยะห่างระหว่างตัวละครคงที่ภายใน beat.** ถ้าไม่มี movement ที่ตั้งใจให้เปลี่ยน อย่าเปลี่ยน

## Quality gate

- [ ] ทุก beat มี geometric pattern ระบุ (implicit ก็ได้ ถ้า 1 คนในฉาก)
- [ ] Movement pattern ไม่เกิน 1 ต่อ 4-10s clip
- [ ] ใช้ world-space landmarks ไม่ใช่ screen direction
- [ ] ตัวละครที่เคลื่อนที่มี start + end position
- [ ] Spatial relationship สอดคล้องกับ power dynamic ของ beat
- [ ] Contact points ระบุเมื่อเสี่ยง floating (ยืน, เดิน, พิงผนัง)
