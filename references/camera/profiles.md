# Camera profiles — คลังกล้องภาพยนตร์

ชุดข้อมูลเริ่มต้น ตรวจแหล่งอ้างอิงเมื่อ 2026-12-22 ใช้เฉพาะรุ่นและโหมดที่เกี่ยวข้องกับโจทย์ ไม่ใช่รายการจัดอันดับ

## วิธีอ่านและตรวจสอบ

- **Specification:** ข้อเท็จจริงจากเอกสารผู้ผลิต ระบุรุ่นและ sensor mode; ค่า dynamic range ที่ผู้ผลิตระบุไม่ใช่ผลแล็บที่เปรียบเทียบกันได้โดยตรง
- **Evidence:** ตัวอย่างภาพจากกล้องจริงและเงื่อนไขการถ่ายทำ; แยก sensor/color pipeline, เลนส์, แสง, exposure, LUT และ grading ก่อนสรุปลักษณะภาพ
- **Prompt cue:** ข้อเสนอภาษาภาพที่อิงโจทย์ ไม่ใช่ข้ออ้างว่ารุ่นกล้องทำให้ภาพเป็นเช่นนั้นเสมอหรือ AI จำลองได้แม่นยำ
- หากยังไม่ได้ดูฟุตเทจจริง อย่ารายงานว่าตรวจสอบลักษณะภาพจากฟุตเทจแล้ว ชุดนี้เป็นข้อมูลตั้งต้นจากเอกสาร ไม่ใช่ผลการวิเคราะห์ภาพทดสอบของเราเอง

## 1. กล้องตั้งต้น

| รุ่น | Specification (ผู้ผลิต) | Prompt cue ที่เสนอและมีเงื่อนไข |
|---|---|---|
| ARRI ALEXA 35 | Super 35, ALEV4, REVEAL Color Science; ผู้ผลิตระบุ DR 17 stops | ภาพที่เก็บรายละเอียดหน้าต่างสว่างและเงาอย่างมีมิติ: gentle highlight roll-off, tonal detail in shadows, natural skin texture |
| ARRI ALEXA Mini LF | Large Format, ALEV3 A2X | ภาพบุคคลที่แยกฉากหลังอย่างนุ่มนวลเมื่อเลือก FOV, ระยะกล้องและรูรับแสงเหมาะสม: gentle focus transition, dimensional portrait |
| ARRI ALEXA 65 | ALEV3 A3X, 6560 × 3100 photosites; sensor class 65 | ภาพสิ่งแวดล้อมที่ยังรักษารายละเอียดตัวละคร: expansive environmental framing, controlled subject separation. ต้องตรวจ image circle ของเลนส์ |
| Sony VENICE 2 | Full-frame, รุ่นเซนเซอร์ 8.6K หรือ 6K; dual base ISO | ภาพในฉากแสงน้อยที่มีประโยชน์จากการออกแบบแสงจริง: soft practical light, natural shadow detail, controlled highlights. แยกโหมด/เซนเซอร์ก่อนอ้าง ISO |
| RED V-RAPTOR [X] 8K VV | 35.4 MP global-shutter CMOS; แยกรุ่น [X] ออกจาก V-RAPTOR รุ่นอื่น | มุมเคลื่อนไหวที่ต้องการให้เส้นตั้งและวัตถุเคลื่อนที่มีรูปทรงคงที่: stable geometry during motion, believable shutter blur. Global shutter ไม่ได้กำจัด motion blur |
| Blackmagic URSA Cine 12K LF | Large Format RGBW, effective sensor 35.64 × 23.32 mm; ผู้ผลิตระบุ DR 16 stops | ภาพที่ต้องการรายละเอียดผิว/วัสดุโดยไม่ oversharpen: fine tactile detail, controlled microcontrast |
| ARRIFLEX 435 | กล้องฟิล์ม 35 mm MOS, 3/4-perf, สูงสุด 150 fps ตามผู้ผลิต | เมื่อเลือก film stock, exposure, processing และ scan จึงกำหนด grain/halation; restrained photochemical texture, subtle organic grain. ไม่ถือว่าตัวกล้องสร้าง grain หรือสีของฟิล์ม |

## 2. แหล่งอ้างอิงข้อมูลรุ่น

- ARRI ALEXA 35: https://www.arri.com/en/company/press/press-releases-2022/arri-launches-new-alexa-35-camera
- ARRI Mini LF: https://www.arri.com/en/learn/camera-systems/frequently-asked-questions/alexa-mini-lf-faq
- ARRI ALEV sensor families (รวม 65): https://www.arri.com/en/learn/arri-camera-technology/alev-sensors
- Sony VENICE 2: https://sony-cinematography.com/venice2/
- RED V-RAPTOR [X]: https://docs.red.com/955-0225/955-0225_V2.1%20Rev-A%20RED%20PS%2C%20V-RAPTOR%20%5BX%5D%208K%20VV%20Operation%20Guide%20HTML/Content/B_TechSpecs/Specs_V-RAPTOR%20%5BX%5D.htm
- Blackmagic URSA Cine: https://www.blackmagicdesign.com/products/blackmagicursacine/techspecs
- ARRIFLEX 435: https://www.arri.com/en/learn/legacy-analog-cameras/arriflex-435-series

## 3. แหล่งค้นคว้าและภาพทดสอบ

| แหล่ง | วิธีใช้ |
|---|---|
| [CineD Camera Database](https://www.cined.com/camera-database/) | ค้นรุ่นและ sensor mode; สำหรับรุ่นที่มี LAB ใช้ผลทดสอบ DR/rolling shutter โดยรักษาเงื่อนไขและ methodology เดิม |
| [ARRI Sample Footage](https://www.arri.com/en/learn/camera-systems/camera-sample-footage-reference-image) | เทียบการแปลง LogC, exposure, textures และ metadata โดยอ้างไฟล์และโหมดจริง |
| [Sony Cine Test Footage](https://sony-cinematography.com/testfootage/) | เทียบเงื่อนไข interior/exterior, sensor, ISO, codec และเลนส์จาก metadata |
| [RED Sample R3D](https://support.reddigitalcinema.com/hc/en-us/articles/360021857073-Sample-R3D-Files) | ใช้ทดสอบภายในตามเงื่อนไขของ RED; ห้ามนำคลิปไปแจกจ่ายหรือใช้ผิดเงื่อนไข |
| [ShotOnWhat](https://shotonwhat.com/) | ค้นกล้อง/เลนส์ในงานจริงจากฐานข้อมูลชุมชน; ตรวจทานกับเครดิตหรือบทสัมภาษณ์ DP ก่อนสรุป |
| [ShotDeck](https://shotdeck.com/) | ศึกษา framing, lighting และ grade จากภาพงานที่ผ่าน post แล้ว ไม่ใช้เป็นหลักฐานแยกผลของตัวกล้องเพียงอย่างเดียว |

## 4. แบบบันทึกเมื่อขยาย profile

- Model / variant / digital or film / sensor format / active imaging area / sensor mode
- Manufacturer spec + document URL + checked date; color encoding, readout, DR/ISO เฉพาะที่ตรวจแล้ว
- Independent lab: metric, test conditions, source; unknown ถ้าไม่มี
- Visual test: clip URL/ID, focal length, aperture, exposure, lighting, color pipeline, timestamp; แยกสิ่งที่สังเกตจริงจากข้อเสนอ
- Visible behavior (skin, highlight, shadow, noise, movement), suitable shots, limits, prompt cues, confidence
- Rights: บันทึกลิงก์และเงื่อนไข; เก็บไฟล์ภาพหรือคลิปเฉพาะเมื่อได้รับสิทธิ์

## 5. การแปลงเป็น prompt

เลือก sensor format เพื่อกำหนด FOV ร่วมกับเลนส์และระยะกล้อง ไม่เลือกจากจำนวน K หรือยี่ห้อเพียงอย่างเดียว ระบุคุณสมบัติที่มองเห็น 2–3 อย่างตามซีน ชื่อรุ่นใช้เลือกและจดในแผน ไม่ใส่ใน prompt

ตัวอย่าง: "Eye-level intimate close-up, soft window highlights rolling into midtones, warm natural skin texture, moderate depth of field and softly separated background." งาน 2 คลิปขึ้นไปให้เลือกชุดกล้อง-เลนส์เดียวจาก [เมนู](../catalog.json) และใส่ประโยค `Look:` ที่ด่านกำหนดทุกคลิป เหตุผล: คู่มือภาพของ Meta แนะนำให้เลี่ยงรายการสเปกกล้อง แล้วบอกมุม ระยะ เฟรม แสง และผลที่เห็น ([Meta image guide](https://dev.meta.ai/docs/skills/image-generation), ตรวจ 2026-12-24)

## Quality gate

- ทุก profile อ้างอิง manufacturer spec หรือ independent test — ไม่มีคุณสมบัติที่แต่งขึ้น
- แยก manufacturer-described, independently observed, และ proposed prompt cues ออกจากกัน
- ระบุ format/sensor size เมื่ออ้าง FOV — ไม่ใช้ค่า focal length โดยไม่บอก format
- ไม่ใช้ภาพทดสอบที่ไม่มีสิทธิ์
