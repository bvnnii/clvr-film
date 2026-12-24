# Long Take — ช็อตยาวกล้องเคลื่อนต่อเนื่อง

Reference สำหรับ cinematography skill. ใช้วางช็อตเดียวไม่ตัด ที่กล้องเคลื่อนหลายช่วงและผ่านหลายจุดสนใจ โดยใช้ภาพนิ่ง + prompt ก่อนตัดสินใจทำ previs.

**สถานะ: เทคนิคทดลอง.** มาจากการทดลองของผู้ใช้งานจริงและ workflow ของชุมชน ไม่ใช่ความสามารถที่ผู้พัฒนาโมเดลรับประกัน. ตัวเลขในไฟล์เป็นจุดเริ่มต้นที่เสนอ (`proposed`) ให้ปรับจากผลจริง.

## โหลดเมื่อไหร่

| สัญญาณใน brief | โหลด? |
|---|---|
| "long take", "oner", "ช็อตเดียวไม่ตัด", "一镜到底" | โหลด |
| กล้องผ่านตัวละคร 2 คนขึ้นไปในช็อตเดียว | โหลด |
| มีผังเส้นทางกล้อง หรือถามว่าต้องทำ previs ไหม | โหลด |
| ช็อตสั้น กล้องเคลื่อนท่าเดียว | ไม่โหลด — ใช้ [movement.md](movement.md) |
| ฉากที่ตัดสลับได้โดยไม่เสียอารมณ์ | ไม่โหลด — ใช้ [coverage.md](../composition/coverage.md) |

[movement.md](movement.md) แนะนำหนึ่ง main move ต่อคลิปสั้น. ไฟล์นี้เป็นข้อยกเว้นเฉพาะ long take: หนึ่ง main move **ต่อหนึ่งช่วง** บนเส้นทางเดียวที่ต่อเนื่อง.

## ถามก่อน: ต้องเป็น long take ไหม

ใช้เมื่อความต่อเนื่อง **มีความหมาย** เช่น คนดูติดอยู่ในห้องกับตัวละคร, เวลาเดินจริง, หรือค่อยๆ พบว่าใครอยู่ในห้องบ้าง.

ถ้าเหตุผลมีแค่ "ดูเท่" ให้เสนอ 2-3 ช็อตที่ตัดได้. ควบคุมง่ายกว่าและ generate ซ้ำเฉพาะจุดได้.

Sources: [StudioBinder — Long Take](https://www.studiobinder.com/blog/long-take-sequence-shot/).

## หลักคิด: เขียนสิ่งที่คนดูเห็น

ชื่อท่ากล้องบอกว่ากล้อง **ทำอะไร**. Long take ต้องบอกด้วยว่าภาพ **เปลี่ยนเป็นอะไร**: ใครเข้าเฟรม ใครออก อะไรบัง และใครเป็นจุดสนใจ.

| บอกแค่ท่ากล้อง | บอกท่ากล้อง + ผลบนจอ |
|---|---|
| "Truck right along the table" | "The camera glides right along the table; Dao slides out of frame left as Pom moves into the center" |
| "Crane up and back" | "The camera pulls back and rises until all three people and the empty chair are visible" |
| "Arc around him" | "The camera curves past his shoulder; his back briefly covers the frame, then her face appears beyond it" |

เขียนทั้งสองส่วนเสมอ. ผลบนจออย่างเดียวอาจทำให้โมเดลขยับตัวละครหรือฉากแทนกล้อง.

## เลือกวิธีคุมกล้อง

เริ่มจากวิธีเบาที่สุดที่พอสำหรับงาน.

| วิธี | ใช้เมื่อ | จุดอ่อน |
|---|---|---|
| **A. Prompt อย่างเดียว** | 1-2 ช่วง, ตัวละครน้อย, เส้นทางตรง | ตำแหน่งในฉากอาจลอย |
| **B. ภาพฉาก + ผังเส้นทาง + prompt** | 2-4 ช่วง, ต้องคุมลำดับว่าเจอใครก่อน | จังหวะและเส้นทางเพี้ยนได้ |
| **C. Previs video** (โมเดลเทา 3D) | ต้องตรงจังหวะเพลง/VFX, การบังซับซ้อน, หลายช็อตต้องใช้พื้นที่เดียวกันเป๊ะ | ใช้เวลาทำ, ผลยังไม่รับประกันว่าตรงทุกเฟรม |

ยกระดับจาก B ไป C เมื่อแก้ prompt แล้ว 2-3 รอบยังพลาดที่ **จุดเดิม**. ถ้าพลาดคนละจุดทุกครั้ง ให้ลดจำนวนช่วงก่อน.

วิธี C ดูการผูก reference ใน [seedance.md](../prompts/seedance.md), [muse-video.md](../prompts/muse-video.md) หรือ adapter ของโมเดลที่ใช้.

## Workflow วิธี B

### 1. ล็อกตัวละคร

ภาพอ้างอิงต่อคน: หน้าใกล้ + เต็มตัวหลายมุม. ชุดและทรงผมต่างกันพอให้แยกออกแม้เห็นจากด้านข้าง.

### 2. ล็อกพื้นที่

- ภาพฉากเปล่ามุมเฉียงจากด้านบน เห็นเฟอร์นิเจอร์และทางเดินครบ
- ภาพเดิมที่วางตัวละครลงตำแหน่งแล้ว
- ตั้งชื่อ landmark และทิศของห้องตาม [coverage.md](../composition/coverage.md)

Long take ทำง่ายขึ้นมากเมื่อ **ตัวละครอยู่กับที่และกล้องเคลื่อน**. ถ้าใครต้องเดิน ให้มีคนเดียวและเดินช่วงเดียว.

### 3. วาดผังเส้นทางกล้อง

ใช้ผังมุมบน ใส่เฉพาะ:

- ตำแหน่งตัวละครและทิศที่หันหน้า
- เส้นทางกล้องหนึ่งเส้น พร้อมจุด A, B, C
- ลูกศรทิศที่กล้องมองในแต่ละจุด

ตรวจก่อนใช้:

- กล้องไม่ทะลุคน โต๊ะ หรือกำแพง
- ทุกจุดมองเห็นใบหน้าที่ต้องเห็นจริง
- กล้องอยู่ฝั่งเดียวของเส้นสนทนา หรือข้ามให้เห็นอย่างตั้งใจ

ผังมุมบนยังช่วยผู้กำกับตรวจแผนเอง แม้สุดท้ายไม่ได้ส่งให้โมเดล.

### 4. เขียนตาราง visibility

ขั้นที่สำคัญที่สุด. เขียนก่อน prompt เสมอ.

| ช่วง | เวลา | กล้อง | ออกจากเฟรม | บัง/foreground | เข้าเฟรม | จุดสนใจ + ขนาดภาพ | บทพูด/ท่าทาง |
|---|---|---|---|---|---|---|---|

กติกา:

1. **จุดสนใจหนึ่งจุดต่อช่วง.**
2. **คนพูดต้องอยู่ในเฟรม** เว้นแต่ตั้งใจใช้เสียงนอกจอ.
3. **พูดตอนกล้องช้าหรือเกือบนิ่ง** เคลื่อนย้ายจุดสนใจระหว่างประโยค.
4. **ภาพจบของช่วงหนึ่งคือภาพเริ่มของช่วงถัดไป.** ห้ามกระโดด.
5. **ช่วงสุดท้ายกล้องหยุดค้าง** อย่างน้อย 1-2 s โดยคนยังมีชีวิต ([ท้ายช็อตตาย](../directing/scene-design.md#ท้ายช็อตตาย)).

### 5. รวมเป็น prompt

ลำดับ: บทบาทของภาพอ้างอิง → ข้อเท็จจริงคงที่ของฉาก → timeline ต่อเนื่อง → แสง เสียง และสิ่งที่ต้องคงที่.

- ใช้คำเชื่อมที่บอกความต่อเนื่อง: "without cutting", "continuing the same move"
- อย่าใช้ "cut to", "next shot", "scene 2"
- ถ้าส่งภาพที่มีเส้น ให้บอกว่าเส้นใช้บอกทิศเท่านั้นและห้ามปรากฏในภาพ และส่งภาพฉากสะอาดคู่กัน

## จำนวนช่วงตามความยาว

| Duration | ช่วง | คนที่เห็นหน้า | บทพูด |
|---|---|---|---|
| 5-8 s | 1-2 | 1-2 | 0-1 ประโยคสั้น |
| 8-15 s | 2-3 | 2-3 | 1-3 ประโยคสั้น |
| 15-30 s | 3-4 | 2-4 | 2-5 ประโยคสั้น |

ตรวจความยาวสูงสุดและจำนวน reference จาก adapter ของโมเดล. เกินนี้ให้แบ่งเป็นหลายคลิป แล้วซ่อนรอยต่อที่จังหวะ foreground บังเต็มเฟรมหรือภาพเกือบนิ่ง.

## ปัญหาที่พบบ่อย

| อาการ | สาเหตุที่เป็นไปได้ | แก้ทีละอย่าง |
|---|---|---|
| กล้องหลุดเส้นทาง | จุดเยอะ, landmark ไม่ชัด | ลดเหลือ 3-4 จุด ผูกกับวัตถุที่เห็นชัด |
| เส้นหรือลูกศรโผล่ในวิดีโอ | โมเดลอ่านผังเป็นภาพฉาก | เพิ่มภาพฉากสะอาด ระบุว่าไม่ render เส้น หรือเอาผังออก |
| โมเดลใส่ cut เอง | เหตุการณ์แน่นเกิน | ลดช่วง ย้ำ one continuous take |
| ห้องหรือขนาดของเปลี่ยน | กล้องครอบคลุมพื้นที่มากเกิน | จำกัดไว้โซนเดียว |
| ภาพจบหายไป | ช่วงต้นกินเวลา | ย่อช่วงกลาง เผื่อเวลาค้าง |
| ตัวละครหมุนแทนกล้อง | บอกแค่ผลบนจอ | ระบุว่าใครอยู่กับที่ และกล้องเป็นฝ่ายเคลื่อน |
| หน้าคนสลับกัน | ตัวละครคล้ายกัน | แยกชุด/ทรงผม ผูกภาพอ้างอิงคนละบทบาท |
| คนผิดคนขยับปาก | บทพูดทับช่วงเปลี่ยนจุดสนใจ | ย้ายบทพูดไปตอนมีคนเดียวเด่นในเฟรม |

Sources: [ClipDance — Path Control workflow](https://clipdance.ai/blog/seedance-2-path-control-ai-quidditch-fpv) สำหรับ 5 แถวแรก (workflow ชุมชนของ Seedance 2.0 และเว็บระบุว่าไม่ได้สังกัด ByteDance). แถวที่เหลือเป็นข้อเสนอ.

## ตัวอย่าง: "คืนสุดท้ายของร้าน" (15 s)

ดาว ป้อม และยายเล็กนั่งรอบโต๊ะในร้านที่ปิดแล้ว. Long take มีเหตุผลเพราะคนดูค่อยๆ พบว่าใครเป็นคนถือคำตอบ.

**ผังฉาก** (ทิศเหนืออยู่ด้านบน)

```text
                     N
                  [POM v]
             +----------------+
   [DAO >]   |  table + lamp  |   [< LEK]
             +----------------+
               [empty chair]

          A --------> B --------> C
       look NW     look N      look NE
```

สัญลักษณ์ `>` `<` `v` คือทิศที่หันหน้า. กล้องเคลื่อนจากตะวันตกไปตะวันออก อยู่ฝั่งใต้ของเก้าอี้ว่างตลอด.

**ตาราง visibility**

| ช่วง | เวลา | กล้อง | ออก | บัง | เข้า | จุดสนใจ | บทพูด/ท่าทาง |
|---|---|---|---|---|---|---|---|
| A | 0-5 s | เกือบนิ่ง ขยับเข้าเล็กน้อย | — | — | ดาว | ดาว, MCU | ดาว: "พรุ่งนี้ร้านเราปิดจริงเหรอ" |
| A→B | 5-9 s | เลื่อนไปทางตะวันออก หันตามไปทางเหนือ แล้วช้าลง | ดาว ทางซ้าย | พนักเก้าอี้ว่าง | ป้อม จากขวา | ป้อม, MS | ป้อมหลบตา แล้วพูด "ถามยายสิ" ตอนกล้องช้าลง |
| B→C | 9-15 s | เลื่อนต่อ แล้วเคลื่อนเข้าหายาย หยุดค้าง 2 s | ป้อม ทางซ้าย | — | ยายเล็ก จากขวา | ยายเล็ก, MS → CU | ยายวางกุญแจร้านลงบนโต๊ะ ไม่พูด |

**Prompt** (`proposed` — เปลี่ยนชื่อ label ตามเครื่องมือที่ใช้จริง)

```text
Reference roles: Image 1 is Dao's identity and wardrobe. Image 2 is Pom's. Image 3 is Grandma Lek's. Image 4 is the clean restaurant interior and seating layout. Image 5 is an overhead route map: use it only for the camera's direction and order. Never render its lines, arrows or letters.

One continuous 15-second take with no cuts. A small Thai restaurant after closing, lit by one warm lamp hanging above a wooden table. Dao sits at the west end, Pom on the north side, Grandma Lek at the east end. An empty chair stands on the south side. All three stay seated and the furniture never moves; only the camera travels, always on the south side of the table, at seated eye level.

0–5s: Medium close-up of Dao in three-quarter view. The camera eases in very slightly. She looks across the table and asks quietly in Thai: "พรุ่งนี้ร้านเราปิดจริงเหรอ"

5–9s: Without cutting, the camera glides east along the table and turns gently north. Dao slides out of frame on the left. The back of the empty chair passes close in the foreground, and Pom comes into the center in a medium shot. He lowers his eyes. As the camera slows, he says in Thai: "ถามยายสิ"

9–15s: Continuing the same move, the camera drifts further east and turns toward Grandma Lek. Pom leaves frame on the left as she enters from the right. The camera moves in from a medium shot to a close-up while she sets an old brass key on the table and rests her fingertips on it. The camera settles and holds on her face for the final two seconds.

Steady, weighted camera movement with gentle starts and stops. Natural skin, soft falloff into the dark room. Quiet refrigerator hum, the small sound of brass on wood. No music, no extra speech, no subtitles.
```

**ตรวจผล:** ลำดับคน ดาว → ป้อม → ยายเล็ก, ไม่มี cut, ปากตรงคน, เก้าอี้อยู่ที่เดิม, กุญแจถูกวางก่อนภาพค้าง.

ถ้าพลาด ให้เอาบทพูดออกก่อนแล้วทดสอบเฉพาะเส้นทางกล้อง. เส้นทางผ่านแล้วค่อยใส่บทพูดกลับ.

## บันทึกผลทดสอบ

เก็บทุกครั้ง เพื่อเปลี่ยนตัวเลขในไฟล์นี้จาก `proposed` เป็นข้อมูลที่วัดได้:

```yaml
long_take_test:
  model: "..."            # ชื่อ + เวอร์ชัน + host
  method: B               # A | B | C
  duration_seconds: 15
  phases: 3
  faces_shown: 3
  dialogue_lines: 2
  takes_generated: 4
  takes_usable: 1
  first_failure: "..."    # จุดแรกที่พลาด
  evidence: observed
```

ใส่ `observed` ได้เฉพาะเมื่อ generate และดูผลแล้วจริง.

## Quality gate

- [ ] มีเหตุผลทางเรื่องที่ไม่ตัด
- [ ] ทุกช่วงมีหนึ่ง main move และหนึ่งจุดสนใจ
- [ ] ทุกช่วงบอกทั้งการเคลื่อนกล้องและผลบนจอ
- [ ] ทิศเข้า-ออกเฟรมตรงกับทิศที่กล้องเคลื่อนและหัน
- [ ] ภาพจบของแต่ละช่วงต่อกับภาพเริ่มของช่วงถัดไป
- [ ] เส้นทางไม่ทะลุวัตถุ และไม่ข้ามเส้นสนทนาโดยไม่ตั้งใจ
- [ ] คนพูดเห็นหน้า และกล้องช้าลงระหว่างพูด
- [ ] เวลารวมตรงกับ duration และมีเวลาค้างตอนจบ
- [ ] บอกว่าใครและอะไรอยู่กับที่
- [ ] ถ้าส่งผังที่มีเส้น มีคำสั่งห้าม render เส้น
- [ ] ไม่อ้างว่าโมเดลจะเดินกล้องตรงตามผังทุกเฟรม

## Sources

- [No Film School — Overhead blocking](https://nofilmschool.com/2016/11/pre-blocking-movies-orson-welles): การวางกล้องและตัวละครล่วงหน้าด้วยผังมุมบน
- [StudioBinder — Long Take](https://www.studiobinder.com/blog/long-take-sequence-shot/): นิยาม long take
- [ClipDance — Path Control workflow](https://clipdance.ai/blog/seedance-2-path-control-ai-quidditch-fpv): เส้นทางบนภาพ + waypoint และปัญหาที่พบ
- โพสต์ทดลองภาษาจีน (ผู้ใช้ส่งมาเป็นข้อความ ไม่มี URL): long take 15 s, 4 คน, 5 บทพูด โดยไม่ใช้ 3D previs. ผู้เขียนรายงานเองว่าจังหวะและเส้นทางยังคลาดเคลื่อน เป็นการทดลองครั้งเดียวและไม่มีกลุ่มเปรียบเทียบ
