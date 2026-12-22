# Motion Picture Film — ฟิล์มที่ใช้บันทึกภาพยนตร์

คลังตั้งต้นเน้น Kodak และ Fujifilm ตามความชอบของผู้ใช้; เลือกตาม scene และแสงก่อนยี่ห้อ ไม่จำกัดให้ทุกโปรเจกต์ใช้สองยี่ห้อนี้ ตรวจแหล่ง 2026-12-22

## หลักการ

- Capture stock คือวัสดุบันทึกแสง แยก negative, reversal, black-and-white ออกจาก print stock, digital film simulation และกล้องดิจิทัล
- D = daylight-balanced; T = tungsten-balanced; ตัวเลขเป็นความไวแสง nominal EI ภายใต้เงื่อนไขที่ระบุ ไม่ใช่ค่า Kelvin หรือปริมาณ grain คงที่ ตัวเลข 5207/7207 คือ product/type code (35mm/16mm) ไม่ใช่ ISO
- Stock ไม่ได้กำหนด palette, สีผิว, black level, highlight และ grain เพียงอย่างเดียว: film gauge, exposure, spectrum ของแสง, lens/filter, processing, scan, format/output transform และ grade มีผล ปริมาณแสงจริงและข้อจำกัดการถ่ายต้องมาก่อน prompt
- Grain ของ 16mm มักเห็นมากกว่า 35mm เมื่อขยายภาพให้เท่ากัน; ระบุ format และระดับ texture ที่ต้องการ อย่าใช้ fixed overlay หรือเรียก digital noise ว่า film grain
- แยกสเปก/คำอธิบายผู้ผลิตจากผลสังเกตภาพจริงและ prompt cue; ไม่อนุมาน stock จากภาพสวยเพียงภาพเดียว

## Kodak camera stocks

| Stock (type code) | ข้อเท็จจริง / ลักษณะที่ผู้ผลิตอธิบาย | แนวทางใช้และ prompt cue (ข้อเสนอ) |
|---|---|---|
| VISION3 50D (5203/7203) | EI 50 daylight; เน้นเกรนละเอียดและ detail | bright daylight, fine photochemical texture, subtle highlight gradation; ไม่รับประกันภาพสว่างหรือสีอิ่ม |
| VISION3 200T (5213/7213) | EI 200, 3200K tungsten; fine image structure, highlight latitude | controlled warm interior with delicate texture, preserve detail by windows; ต้อง color-correct เมื่อใช้แดดตามเจตนา |
| VISION3 250D (5207/7207) | EI 250 daylight; ผู้ผลิตเน้น skin reproduction, shadow texture และ highlight latitude | overcast day, soft windowlight, restrained grain, natural skin and smooth highlights |
| VISION3 500T (5219/7219) | EI 500, 3200K tungsten; ผู้ผลิตเน้น low-light performance, shadow detail | dim interiors, practical night light, restrained organic grain, smooth highlight gradation; ไม่ต้องบังคับ neon/halation |
| EKTACHROME 100D (5294/7294) | EI 100 daylight color reversal, ได้ positive ภายหลัง reversal processing | daylight direct-positive inspired look, intentional saturation, well-controlled exposure; อย่าถือว่า latitude เหมือน negative |
| EASTMAN DOUBLE-X (5222/7222) | panchromatic B&W camera negative | expressive monochrome, fine/visible grain ตาม gauge, controlled blacks and facial luminance |

แหล่งผู้ผลิต:
- [Kodak VISION3 catalog](https://www.kodak.com/en/motion/products/camera-films/?product-family=vision3)
- 50D: https://www.kodak.com/content/products-brochures/motion-picture/KODAK-VISION3-50D-5203-7203-technical-information.pdf
- 200T: https://www.kodak.com/content/products-brochures/motion-picture/KODAK-VISION3-200T-5213-7213-technical-information.pdf
- 250D: https://www.kodak.com/content/products-brochures/motion-picture/KODAK-VISION3-250D-5207-7207-technical-information.pdf
- 500T: https://www.kodak.com/en/motion/product/camera-films/500t-5219-7219/features/
- EKTACHROME: https://www.kodak.com/en/motion/product/camera-films/ektachrome/
- DOUBLE-X: https://www.kodak.com/content/products-brochures/motion-picture/EASTMAN-DOUBLE-X-technical-information.pdf

**หมายเหตุเรื่อง Remjet:** Kodak ประกาศในเดือนสิงหาคม 2025 ว่าทยอยเปลี่ยน VISION3 เป็นโครงสร้าง AHU (Anti-Halation Undercoat) แทน remjet; datasheets มีนาคม 2026 ระบุโครงสร้างใหม่ ตรวจ catalog/ล็อตจริงก่อนสรุป อย่าถือว่า VISION3 ทุกรุ่นหรือทุกล็อตมี remjet เดิม และอย่าถือว่าการไม่มี remjet ทำให้เกิด red halo แบบ CineStill โดยอัตโนมัติ เนื่องจาก AHU ยังช่วยควบคุม halation.
[ประกาศผู้ผลิต](https://www.kodak.com/content/pdfs/motion/PCN082225-AHU-Cat-Number-Changes-WW.pdf)

## Fujifilm analog cinema stocks (legacy)

อ้างอิงคู่มือผู้ผลิตฉบับเก็บถาวร (ไม่ใช่สินค้าปัจจุบัน): Fujifilm หยุดผลิตฟิล์มภาพยนตร์ส่วนใหญ่ในเดือนมีนาคม 2013; อย่าอ้างว่ายังซื้อของใหม่ได้โดยไม่ตรวจสอบ

| Stock (35mm / 16mm) | Balance / EI | คำแนะนำสำหรับ visual look (ไม่ใช่ผลวัดของเรา) |
|---|---|---|
| ETERNA 250 (8553/8653) | Tungsten / 250 | Controlled interiors, smooth tonal layering |
| ETERNA 250D (8563/8663) | Daylight / 250 | Soft daylight, gentle gradation, muted color เมื่อ grade ตามโจทย์ |
| ETERNA 400 (8583/8683) | Tungsten / 400 | Lower light, retain visual texture and natural skin |
| ETERNA 500 (8573/8673) | Tungsten / 500 | Dim interiors, gentle gradation, restrained deep shadows |
| ETERNA Vivid 160 (8543/8643) | Tungsten / 160 | Rich color contrast and stronger saturation |
| ETERNA Vivid 250D (8546/8646) | Daylight / 250 | Rich daylight color, pronounced contrast |
| ETERNA Vivid 500 (8547/8647) | Tungsten / 500 | Stronger color contrast in practical-lit interiors |
| F-64D (8522/8622) | Daylight / 64 | Detail-rich daylight, subtle grain cue |
| REALA 500D (8592/8692) | Daylight / 500 | Flexible daylight exposure, intentional skin/color rendering |

ผู้ผลิตอธิบาย Vivid 160/250D/500 ว่ามุ่ง saturation และ contrast สูง; อย่าเหมารวมกับ muted ETERNA look. ETERNA Film Simulation ของกล้องดิจิทัลและ film emulation ไม่ใช่ analog 250D หรือ 500T รุ่นใดโดยตรง. ห้ามสรุปว่าสต็อก ETERNA เท่ากับ cyan-green grade โดยธรรมชาติ

แหล่ง: [Fujifilm Motion Picture Film Manual](https://vfxcamdb.com/wp-content/uploads/2015/06/fujifilm_motion_picture_film_manual.pdf#page=2), รายการรุ่นและ EI ที่ PDF หน้า 2; ข้อมูลรุ่นอยู่ตามสารบัญ. [ประกาศหยุดผลิตจากผู้ผลิตฉบับสำเนา เมษายน 2013](https://www.cinefotografo.com/wp-content/uploads/2018/10/2398fpsNo23.pdf#page=37)

## Visual research — ภาพและฟุตเทจต้นทาง

- [Kodak 16mm Stock & Filtration Test](https://vimeo.com/352603168): เปรียบเทียบ 250D/500T, exposure และ filtration ใน daylight; ดูเฟรมจริงพร้อมค่าที่กำกับก่อนอธิบายผล
- [Kodak: Sing Sing](https://www.kodak.com/en/motion/blog-post/sing-sing/): 16mm 250D เป็นหลัก; บางซีนใช้ 500T ตามความต้องการแสง ไม่เหมารวมทุกภาพในเรื่องเป็น 250D
- [Kodak: Licorice Pizza](https://www.kodak.com/en/motion/blog-post/licorice-pizza/): ตัวอย่าง workflow ที่แยก 500T กลางคืน, 200T วันใน/นอก, 50D กลางแจ้งตามที่ DP อธิบาย และผลของเลนส์ vintage
- [Kodak: Enys Men](https://www.kodak.com/en/motion/blog-post/enys-men/): 16mm หลายสต็อก จงใจ underexpose และรักษา texture จากการฉาย/สแกน; ไม่ถือว่าสต็อกเองทำให้เกิด dust/gate weave

บันทึกเป็น source URL + shot/timecode + stock code/gauge + light, EI, processing, scan/grade + observed highlight, shadow, color, texture + confidence. ไม่มี metadata ให้ติดป้าย unknown; หากไม่ได้เปิดดูภาพจริง อย่ารายงานว่าทดสอบแล้ว. เก็บลิงก์ไม่ดาวน์โหลด/แจกจ่ายภาพโดยไม่มีสิทธิ์.

## Quality gate

- ทุก stock อ้าง manufacturer data sheet หรือ independent test — ไม่แต่ง EI, color response
- แยก daylight/tungsten balance ชัด — ไม่สลับ D/T โดยไม่บอก
- ไม่สรุปว่า stock หนึ่งให้ look เดียวกันทุก exposure/development/scan — ระบุเงื่อนไข
- Visual reference มี source URL + stock code + gauge + เงื่อนไข — ไม่อ้างภาพที่ยังไม่ได้ดู
