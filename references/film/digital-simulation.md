# Digital Film Simulation — การจำลองโทนภาพดิจิทัล

เน้น Fujifilm simulation และ film-emulation workflow สำหรับ Kodak/Fujifilm; ตรวจแหล่ง 2026-12-22. Digital Film Simulation เป็น image rendering ไม่ใช่ physical film stock, ไม่เท่ากับฟิล์ม analog ที่ชื่อคล้ายกัน และไม่ใช่ LUT ที่ใช้ได้กับทุก color space. ผู้ใช้ชอบ Kodak และ Fujifilm; ให้เป็นตัวเลือกแรกเมื่อเหมาะกับ visual brief ไม่ใช่ข้อบังคับแบรนด์

## Fujifilm Film Simulation profiles

คำอธิบายผู้ผลิตเป็นฐาน; งาน/คำ cue เป็นตัวเลือกเชิงสร้างสรรค์ ไม่ได้ยืนยันว่าเคยทดสอบกับ AI หรือม้วนฟิล์มจริง

| Simulation | ผู้ผลิตอธิบาย | Prompt cue ที่เสนอ |
|---|---|---|
| ETERNA | presentation เน้นสีที่ไม่จัด โทนค่อนข้างนุ่มและเงามีมิติ | muted color, gentle tonal transitions, readable shadows; เหมาะกับ intimate narrative |
| ETERNA BLEACH BYPASS | saturation ต่ำ contrast สูง | austere low saturation, harder blacks, stark visual tension; ไม่เหมารวมกับ ETERNA ปกติ |
| CLASSIC CHROME | subdued color, cool shadows, shadow contrast ชัด; ไม่ได้อิง analog stock รุ่นเดียว | restrained documentary color, cool shadow tone, composed mood |
| CLASSIC Neg. | contrast แข็งขึ้น, color contrast และ consumer-film inspired | nostalgic street photo, cyan-green shadow cue เมื่อเหมาะกับ reference; รักษาสีผิวแยกจากฉาก |
| NOSTALGIC Neg. | amber highlights, rich shadow tone | warm sunlit highlights, textured shadow tones, nostalgic interior |
| ASTIA | color และ contrast นุ่ม | soft portrait transitions and natural skin color |
| PRO Neg. Std | การไล่โทนและสีผิวที่นุ่ม | understated portrait palette, restrained contrast |
| PRO Neg. Hi | portrait contrast เพิ่ม | defined but natural facial tonality |
| REALA ACE | สีค่อนข้าง faithful, tonality หนักแน่น | balanced faithful color, clear contrast |
| PROVIA | การใช้งานทั่วไป | neutral balanced color |
| Velvia | vivid color, landscape and nature | lush, rich saturation เมื่อผู้ใช้ต้องการ |
| ACROS | B&W พร้อมรายละเอียด | fine monochrome tonality and readable contrast |

อ้างอิง [Fujifilm Film Simulation global catalog](https://www.fujifilm-x.com/global/products/film-simulation/), [ETERNA (movies)](https://www.fujifilm-x.com/global/stories/why-you-should-use-eterna-for-movies/), [CLASSIC CHROME](https://www.fujifilm-x.com/th-th/products/film-simulation/classic-chrome/), [CLASSIC Neg.](https://www.fujifilm-x.com/id-id/products/film-simulation/classic-neg/), [NOSTALGIC Neg.](https://www.fujifilm-x.com/en-sg/products/film-simulation/nostalgic-neg/), [ASTIA](https://www.fujifilm-x.com/th-th/products/film-simulation/astia/), [ETERNA BLEACH BYPASS](https://www.fujifilm-x.com/en-sg/products/film-simulation/eterna-bleach-bypass/). Simulator availability และ feature เช่น grain/white balance shift ขึ้นกับรุ่นกล้องและ firmware; ตรวจรุ่นก่อนแนะนำเมนูจริง

## Kodak/Fuji emulation (ไม่ใช่ preset ที่ยืนยันการใช้จริง)

Digital grading tools อาจมี Vision3 50D/200T/250D/500T, PORTRA, ETERNA หรือ 2383 print-inspired profiles. ระบุซอฟต์แวร์และ exact profile/version, input/output, transform และ grain/halation separately หาก workflow รองรับ ตรวจ official documentation ของซอฟต์แวร์ก่อนแนะนำค่าหรือชื่อ LUT; ไม่อ้างว่าสิ่งเหล่านี้เป็น Fujifilm in-camera simulations หรือ Kodak official presets ที่มีอยู่เสมอ

สำหรับ AI text prompt: คำว่า “Vision3 250D-inspired” หรือ “ETERNA-inspired” เป็น stylistic cue เท่านั้น. ระบุรายละเอียดสี/แสงที่เห็นจริง และใช้ชื่อ simulation เมื่อช่วยสื่อสาร ไม่ผูกความสมจริงทั้งหมดกับชื่อ brand. LUT ที่เป็นตัวเลข RGB/สี swatch ไม่ใช่ color-calibrated film transform

## ตัวอย่างจาก visual reference ที่ผู้ใช้ชอบ (artistic cues ไม่ใช่ stock attribution)

ใช้เมื่อโจทย์ต้องการภาพ Japanese-style quiet romance, ไม่ตั้งเป็น default ให้ทุกงาน. ถ้า reference ใหม่ต่างไป ให้ตาม reference ใหม่

- **Rainy Teal Cinema** — ETERNA-inspired base; cool cyan-green shadows, desaturated green background, warm-neutral skin, soft overcast window light, restrained contrast, bright window gently transitions into soft mids. ใช้กับคาเฟ่วันฝนตกและความคิดถึง. อย่าเขียวผิวหรือเติม fog ทั้งห้อง
- **Muted Olive Cinema** — ETERNA-inspired with olive-green color grade; deep but readable neutral-green shadows, subdued whites, warm wood and paper, softly diffused daylight. ใช้กับห้องสมุด/สวนฝนที่อารมณ์เงียบ. อย่าบังคับ cyan/olive ทุกวัสดุ
- **Warm Nostalgic Cinema** — NOSTALGIC Neg.-inspired; amber sunlit highlights, warm skin, cooler shadows as an artistic split-tone, modest textured midtones. ใช้กับห้องนอนยามเช้า. ห้ามอ้างว่า simulation ให้ teal shadows แบบเดียวกันโดยธรรมชาติ

ตัวอย่าง prompt ร่วมกับ visual brief: "Muted cinematic teal-green grade, soft overcast daylight entering through the cafe window, warm-neutral natural skin, subdued saturation in background greenery, gently rolled highlights, readable shadow detail, restrained organic texture." ชื่อ ETERNA เพิ่มได้หากมีประโยชน์; ไม่อ้างว่าถ่ายบน ETERNA 250D film จากภาพอ้างอิงเพียงอย่างเดียว

ให้มี 3 ระดับ: palette/contrast (color grade), lighting/materials (scene), texture/optical choices (shot). ไม่ผสม analog stock + print LUT + digital simulation หลายชื่อซ้ำซ้อนจนขัดกัน. หากผู้ใช้ให้ reference ให้แยกสิ่งที่เห็นจริงกับข้อเสนอและ provenance ที่ยังไม่ยืนยัน

## Quality gate

- แยก in-camera simulation, third-party LUT, และ AI stylistic cue — ไม่ใช้แทนกัน
- ไม่อ้างว่า AI prompt reproduce exact film look — ระบุว่าเป็น inspired
- ไม่ผสมหลายชื่อ stock/simulation ซ้ำซ้อนจนขัดกันใน prompt เดียว
- Distinguish measured pixel จาก interpreted tone จาก proposed grade
