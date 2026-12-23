# Print Film — ฟิล์มพิมพ์สำหรับการฉาย

ตรวจแหล่ง 2026-12-22. Print stock เป็นขั้นปลายทางของ photochemical image chain ไม่ใช่กล้องและไม่ใช่ camera negative. แยก positive print film ออกจาก reversal camera film, intermediate, recording film และ digital print emulation

## Kodak / Fujifilm

| Stock (type code) | ประเภท / ลักษณะข้อมูลผู้ผลิต | การใช้ |
|---|---|---|
| Kodak VISION Color Print 2383/3383 | color print film; ผู้ผลิตอธิบายว่า black density ลึกขึ้นและ highlights ค่อนข้าง neutral เทียบกับ 2386/3386 | visual cue: controlled rich blacks, neutral highlights, deliberate print tonal scale; ไม่ใช่ teal-orange look อัตโนมัติ |
| Kodak B&W Print 2302/3302 | low-speed high-resolution print film | monochrome release-print reference; คงรายละเอียดในเงาตามที่สต็อกต้นฉบับและ grade รองรับ |
| Fuji ETERNA-CP 3512 (16mm 3612) | archived color positive print film | visual print-film reference; หากไม่มีการทดสอบให้คงลักษณะเฉพาะเป็น unknown |
| Fuji ETERNA-CP 3514DI | archived color positive print film | reference สำหรับ DI/print workflow ไม่ใช่ camera stock; สูตรสีของ LUT ภายนอกไม่ยืนยันผลของม้วนจริง |
| Fuji ETERNA-CP 3523XD | archived color positive print film | reference สำหรับ print workflow; ตรวจ curves จากคู่มือก่อนสรุป contrast หรือ saturation |

แหล่ง:
- [Kodak Print Films](https://www.kodak.com/en/motion/products/post/print-films/)
- [Kodak VISION 2383/3383](https://www.kodak.com/en/motion/product/post/print-films/vision-color-2383-3383/)
- [Fujifilm Motion Picture Film Manual, print types](https://vfxcamdb.com/wp-content/uploads/2015/06/fujifilm_motion_picture_film_manual.pdf#page=29) (3512, 3514DI, 3523XD ตามสารบัญ PDF หน้า 2; legacy)

## Technicolor three-strip (dye transfer, legacy)

ระบบกล้องและการพิมพ์ ไม่ใช่ฟิล์มม้วนเดียวหรือ LUT กล้องแยกแสงเป็น negative ขาวดำ 3 ม้วน แล้วถ่ายสี magenta, yellow และ cyan ลงฟิล์มฉายทีละสี FilmColors ให้ช่วงปี 1932–1953

- **ภาพพิมพ์:** สีสดและคงทน แต่อาจดูนุ่มกว่าฟิล์มพิมพ์สมัยใหม่ ถ้าสามชั้นเหลื่อมกันจะเห็นขอบสี ซึ่งเป็นความผิดพลาด ไม่ใช่ลุคมาตรฐาน
- **แสง:** ฟิล์มไวแสงต่ำมาก ต้องใช้ไฟแรง โดยเฉพาะ carbon arc สมดุล daylight
- **การออกแบบสี:** ทีมที่ปรึกษาสีของ Technicolor คุมฉาก ชุด พร็อพ เมกอัป และแสง โดยเน้นความยับยั้งให้สีรับใช้เรื่อง

**วิธีใช้กับ AI:** เริ่มที่ฉากและชุด ไม่ใช่ saturation

1. เลือกสีเด่น 1–2 สีให้ตัวละครหรือของสำคัญ
2. ให้ฉากหลังเป็นกลางหรืออ่อนกว่า
3. ใช้แสงจัดเต็ม มีทิศทาง เงามีสีสะอาด

```text
Classic three-strip Technicolor-inspired studio scene. She wears a saturated emerald dress against muted cream walls and dark polished wood; a single red lacquered box is the only other strong color. Bright, shaped studio light with a clear key, clean colored shadows, dense separated hues, natural skin. Slightly soft detail, no color fringing.
```

แหล่ง: [Timeline of Historical Film Colors — Technicolor No. IV](https://filmcolors.org/timeline-entry/1301/), [FilmCare — Technicolor](https://filmcare.org/id_technicolor.php)

## Pipeline และการใช้กับ AI

Camera negative → development → optical print หรือ digital scan + grade → print/release/output. ตัวกลาง/scan/color timing และแหล่ง projection เปลี่ยนผลได้. Film negative 5219 และ print 2383 ใช้ร่วมในห่วงโซ่เดียวได้ แต่ไม่ใช่ "camera film 2383". Digital LUT ชื่อ 2383 เป็น **การจำลอง** print response ตาม implementation ไม่ใช่ตัวฟิล์มจริง.

- ใน workflow color managed จริง ตรวจ input color space/gamma, LUT ที่ระบุ input/output, transform order และ target display; ห้ามซ้อน output transform ซ้ำหรืออ้างว่า LUT ทุกตัวชื่อเดียวกันเท่ากัน. ถ้าไม่มี pipeline ให้ถามหรือระบุข้อสมมติ ไม่แต่งค่าที่ตรวจไม่ได้.
- ถ้า AI generation เป็น text-only ให้เลือก cue ที่เห็นจริง: "rich but readable blacks, smooth tonal transition, restrained saturation, controlled neutral highlights, natural texture." ระบุว่าเป็น print-inspired look ไม่ใช่การ apply LUT หรือผลงานถ่ายจริง.
- ไม่บังคับ crush blacks หรือเพิ่ม grain เพียงเพราะเป็น print look. Grain มีผลมาจาก capture gauge, exposure, development, printing, scan/output; เพิ่มเฉพาะที่เหมาะกับ scale และศิลปะภาพ
- หากโจทย์ต้องการเอฟเฟกต์ Fuji ETERNA Bleach Bypass ให้แยก digital simulation / กระบวนการ bleach bypass / print film ออกจากกัน

## Quality gate

- แยก camera negative, print stock, digital LUT simulation — ไม่ปนกัน
- Technicolor-inspired คุมด้วยสีของฉากและชุดก่อน saturation
- ไม่อ้างว่า LUT ชื่อ 2383 ทุกตัวเท่ากัน — ระบุ implementation
- ไม่บังคับ crush blacks หรือ grain เพียงเพราะเป็น print look
- Color pipeline ระบุ input/output color space — ไม่ซ้อน transform โดยไม่รู้ตัว
