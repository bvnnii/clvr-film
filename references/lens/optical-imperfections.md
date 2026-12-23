# Optical Imperfections & Capture Realism

ใช้คลังนี้เมื่อต้องการภาพสมจริง ลดความคมแบบ AI วิเคราะห์ลักษณะภาพจาก reference หรือเลือก texture/optical cues ในพรอมต์ภาพและวิดีโอ แยกความบกพร่องของเลนส์จากลักษณะการบันทึกภาพและ post-processing; ไม่ใช่ทุกข้อเป็น optical aberration และไม่ใช่ข้อบกพร่องทุกอย่างที่จำเป็นต่อความสมจริง

## 1. เลือกจากหลักฐาน ไม่ใช่ checklist

ให้เลือก **clean / restrained / expressive** ตามเจตนาและภาพอ้างอิง (เป็นระดับเชิงศิลป์ ไม่ใช่ค่าที่วัดได้) ปกติใช้เพียง 1–3 cue ที่ช่วยเรื่องและเห็นได้จริง หรือไม่ใช้เลยหากภาพต้องการความสะอาด ระบุ source, location, trigger, strength และ temporal behavior เฉพาะที่เกี่ยวข้องกับช็อต:
- แหล่งแสง/ความสว่าง → มีเงื่อนไขให้ flare, glow, halation หรือไม่?
- ระนาบโฟกัส, distance, aperture, format → blur, bokeh และ focus falloff จะปรากฏตรงไหน?
- การเคลื่อนที่ของตัวแบบ/กล้องและช่วงเวลาเปิดรับแสง → motion blur เป็นแนวใด?
- capture medium, exposure, processing, scan และ grade → texture และ motion artifacts แบบใดที่สมเหตุสมผล?
- แยกสิ่งที่มองเห็นได้, สมมติฐานเกี่ยวกับสาเหตุ, และลักษณะที่เสนอเพิ่ม ห้ามระบุ lens/stock/filter/strength จริงจากภาพล้วน เว้นแต่มีหลักฐานยืนยัน

## 2. Lens, focus and filtration

| ลักษณะ | สาเหตุและหน้าตาที่สังเกตได้ | เงื่อนไขและ cue ในพรอมต์ |
|---|---|---|
| Lens flare / ghosting | แสงสะท้อนภายในระบบออปติก; อาจเป็นวง/รูปม่านรูรับแสง ตำแหน่งขึ้นกับแหล่งแสงและระบบเลนส์ | แสงแรงเข้าหรือเฉียดเลนส์; “a faint, source-linked lens ghost as the camera turns toward the window”; ห้ามใส่ flare ลอยทุกเฟรม |
| Veiling glare | แสงไม่พึงประสงค์กระจาย ทำให้ black level บางบริเวณสูงขึ้นและ contrast ลด | เหมาะกับย้อนแสง “subtle veiling glare near the bright window, readable dark areas elsewhere”; ไม่เท่ากับหมอกจริงหรือ fog ทั้งภาพ |
| Diffusion / highlight bloom | การกระจายแสงจาก filter, เลนส์, สื่อ หรือการจำลองใน post ทำให้ขอบแหล่งสว่างล้นนุ่ม; filter ต่างชนิดให้ผลไม่เหมือนกัน | “restrained soft glow around bright practicals, eyes remain clearly resolved”; ไม่ใช้ glow กับทุกขอบ/ทำหน้าเบลอทั้งหมด; Tiffen Black Pro-Mist เป็นตัวอย่าง diffusion ไม่ใช่ฟิล์ม |
| Chromatic aberration — lateral | ความต่างของ magnification ตามความยาวคลื่น; ขอบสีซ้อนมักเห็นบนเส้น contrast สูงที่อยู่ห่างแกนกลาง; ทิศและสีขึ้นกับเลนส์ | “barely perceptible color fringing at outer high-contrast edges”; ห้ามแยก RGB ทั้งภาพหรือรอบใบหน้าทุกขอบ |
| Chromatic aberration — longitudinal (LoCA) | ความยาวคลื่นโฟกัสคนละระยะ; สีเหลื่อมหน้าหรือหลังระนาบโฟกัส อาจเห็นใน bokeh แม้ใกล้กลางเฟรม | ใช้เมื่อเห็น foreground/background นอกโฟกัสจริง; สีม่วง/เขียวเป็นเพียงตัวอย่าง ไม่ใช่สูตรตายตัว |
| Spherical aberration | แสงจากส่วนต่าง ๆ ของผิวเลนส์โฟกัสไม่ตรงกัน ส่งผลต่อความคมและ transition/bokeh | เลนส์และ aperture มีผล; “subtle wide-open softness with a defined focus core”; ไม่ใช้แทน defocus ทั้งภาพ |
| Coma / astigmatism | จุดแสงนอกแกนอาจเป็นหางแบบดาวหาง หรือเกิดความต่างของแนวโฟกัส | เหมาะเฉพาะช็อตจุดแสงเล็กตามขอบ เช่น night exterior; ไม่ทำให้ตัวละครบิดรูป |
| Field curvature / edge softness | ระนาบโฟกัสอาจโค้ง หรือรายละเอียดนอกแกนลดลงจากหลายสาเหตุ | “mild peripheral softness, face in the intended focus region”; อย่าอนุมาน field curvature จากภาพขอบเบลออย่างเดียว |
| Optical distortion | magnification ไม่เท่ากันตามตำแหน่ง; เส้นตรงโค้งแบบ barrel, pincushion หรือแบบผสม | “mild barrel curvature near frame edges” เฉพาะเลนส์ที่เหมาะ; แยกจากมุมมองที่ทำให้จมูกใหญ่เมื่อกล้องอยู่ใกล้; อย่าใช้ warp เปลี่ยนพื้นที่ฉาก |
| Vignetting | ความสว่างลดลงทางขอบจากการฉายแสง/การบังแสง/การตอบสนองระบบหรือการ grading | “subtle smooth corner falloff”; ขึ้นกับ lens, aperture, coverage, filters; ไม่ใช้วงดำแข็งเป็น default |
| Focus falloff / bokeh | บริเวณใกล้หรือไกลจากระยะโฟกัสค่อย ๆ หลุดชัด; bokeh คือคุณภาพของพื้นที่นอกโฟกัส ไม่ใช่ปริมาณ blur | เลือก focus target + foreground/background distances + aperture ที่พอเหมาะ; “eyes in focus, nearby books softly blurred, distant shelves retain recognizable shapes”; หลีกเลี่ยง mask cutout หรือทุกอย่างหลังคนละลายเท่ากัน |
| Bokeh shape / cat-eye / anamorphic | pupil/aperture, optical vignetting และการออกแบบเลนส์กำหนดรูปร่าง; cat-eye อาจเห็นบริเวณขอบ; เลนส์ anamorphic บางรุ่นมี bokeh รีหรือ flare ยืด | อย่าใส่จุด bokeh หากไม่มี highlight นอกโฟกัส; ไม่รับประกัน flare สีน้ำเงินหรือ oval ทุก anamorphic; อ้างรุ่นจริงจาก lens-profiles เมื่อทราบ |
| Focus breathing | มุมรับภาพหรือ magnification เปลี่ยนเมื่อเลื่อน focus แม้กล้องอยู่กับที่ | เฉพาะ rack focus หรือ focus pull และเลนส์ที่มี breathing; “very slight framing shift as focus moves from the cup to her face”; ห้ามจำลองเป็น dolly/zoom หรือให้พื้นหลังไหลเมื่อ focus คงที่ |
| Diffraction | แสงกระจายที่ช่องรับแสง; aperture เล็กมากลด fine detail; จุดสว่างอาจเกิด diffraction star ขึ้นกับรูปม่านรูรับแสง | ใช้เมื่อแหล่งแสงและ aperture เหมาะสม; ห้ามเติม starburst ให้ทุกหลอดไฟหรือใช้เพื่อทำให้ใบหน้าชัดขึ้น |

เลือกฟิลเตอร์จริง เช่น Glimmerglass, streak หรือ split diopter ดู [lens filters](filters.md)

## 3. Film and scan texture

| ลักษณะ | สาเหตุ / เงื่อนไข | ตัวอย่าง cue |
|---|---|---|
| Film halation | แสงสว่างมากทะลุ/กระจายในชั้นฟิล์มและสะท้อนกลับ; สีและขนาดขึ้นกับ emulsion, anti-halation, exposure, processing และ scan; บางฟิล์มสีให้ glow แดง/ส้ม | “very subtle warm halation at the brightest lamp edges only”; ห้าม red outlines รอบผม เสื้อ เงา หรือเส้นทุกเส้น; Kodak VISION3 รุ่น AHU ยังมีการลด halation; CineStill ที่ไม่มี remjet ไม่ใช่ตัวแทนฟิล์มทุกชนิด |
| Film grain | ลักษณะ stochastic จากโครงสร้างตะกอนเงิน/กลุ่มสีย้อมของฟิล์มที่พัฒนาแล้ว; visibility ขึ้นกับ stock, gauge, exposure, processing, enlargement, scan และ content | “fine, irregular, restrained film-like grain at delivery resolution”; video grain เปลี่ยนตามเฟรมอย่างเป็นธรรมชาติ ไม่ใช่ overlay ตายตัวหรือ noise วิบวับ; ไม่บังคับ grain หยาบกับ 35mm ทุกชนิด |
| Gate weave / registration | การเคลื่อนตำแหน่งเฟรมเล็ก ๆ ในกลไกฟิล์ม การพิมพ์ หรือสแกน; บางระบบแก้ด้วย stabilization | ใช้เฉพาะ archival/retro ที่ต้องการ “very slight frame registration drift”; ไม่ใช่ handheld, rolling shutter หรือ scene geometry หลุด |
| Dust / scratches / light leaks | ฝุ่น รอยทางกายภาพ หรือแสงรั่วจริงในการถ่าย/เก็บ/สแกน; ลักษณะขึ้นกับกระบวนการ | ใช้เฉพาะภาพเก่าหรือฟิล์มเสียที่ผู้ใช้ต้องการ; ไม่เติมอัตโนมัติให้ภาพยนตร์ร่วมสมัย |

Grain ไม่ใช่ digital noise และไม่แก้ปัญหาผิวพลาสติกด้วยการเติม grain ทับ; ต้องรักษารายละเอียดผิว แสง เงา และ contact เป็นอันดับแรก. Bloom ไม่เท่ากับ halation: ทั้งสองอาจเกิดร่วมกัน แต่คำว่า glow ใน reference ไม่ได้พิสูจน์ว่าเป็นฟิล์มจริง. สำหรับ stock ให้เปิดหมวด film ที่ตรงกับงาน.

## 4. Sensor, exposure, movement and processing

| ลักษณะ | สาเหตุ / เงื่อนไข | ตัวอย่าง cue หรือข้อห้าม |
|---|---|---|
| Motion blur | ภาพฉายเคลื่อนระหว่างช่วงเปิดรับแสง; สัมพันธ์กับ projected speed, exposure duration และทิศทาง | “natural directional blur only on the moving hand, face and static furniture remain resolved”; ถ้ากล้องเคลื่อน พื้นที่ฉากนิ่งอาจ blur ด้วย; ห้าม global Gaussian blur |
| Rolling shutter | แต่ละแถว sensor เปิดรับภาพต่างเวลา ทำให้วัตถุที่เคลื่อนไหวเร็วหรือกล้อง pan เร็วเอียง/บิดในบางระบบ | Default ไม่จงใจเติม; หากต้องการ phone/action-camera artifact ระบุเงื่อนไข; ไม่จำลองเป็นเฟรมละ morph หรือ geometry เปลี่ยนถาวร |
| Digital noise | ความผันผวนจากการรับโฟตอนและ electronics/processing; อาจเห็น luminance/chroma noise หรือ pattern โดยเฉพาะเมื่อ signal ต่ำหรือยกเงา | “restrained natural low-light noise in the dim areas” เมื่อเหมาะ; ไม่เหมารวมว่า ISO สูงทำให้ noise แบบเดียวกันทุกกล้อง |
| Highlight clipping / roll-off | clipping คือข้อมูลไฮไลต์ชนขีดจำกัด ส่วน roll-off เป็น tonal mapping/response ของ capture และ grade ก่อนถึงขาวสุด | “gentle highlight transition, retain curtain detail, only the brightest specular points may clip”; อย่าสั่งให้ทุกหน้าต่างขาวโพลนหรือรับประกัน latitude จากชื่อกล้อง |
| Oversharpening / denoise artifacts | edge enhancement อาจสร้าง ringing/halo; denoise แรงอาจทำให้รายละเอียดผิวหรือผ้าหายและ temporal smearing; compression อาจมี block/banding | ใช้เป็นข้อสังเกตแก้ภาพ ไม่ใช่ effect สำหรับ cinematic default: “natural microtexture of skin and linen, moderate edge contrast, no sharpening halos or waxy smoothing” |

Shutter guide: exposure time = shutter angle / (360 × fps), เช่น 24fps / 180° ≈ 1/48s, 24fps / 90° ≈ 1/96s, 25fps / 180° = 1/50s. ไม่กำหนดว่า 180° ถูกเสมอ; shorter exposure เน้น crisp/staccato, longer เน้น smear ตามการเคลื่อน. ระบุเป็น capture plan หรือ aesthetic cue หากเครื่องมือ AI ไม่รับค่าดังกล่าว. Rolling shutter เป็นความคลาดตามเวลาอ่าน/เปิดรับแถว ไม่ใช่ motion blur.

## 5. Prompt decision examples (proposed cues, not measured presets)

- Rainy café / มะลิ × ฟ้า: soft overcast window light, realistic skin, gradual focus falloff, readable dark wood, fine film-like grain (optional); bloom เฉพาะหน้าต่างที่สว่างจริง หรือไม่ใช้เลย. ห้าม red halo ทั้งตัวและ anamorphic flare แบบสุ่ม.
- Library through shelves: focus on the subject's eyes with soft near books and legible distant shelving; subtle highlight diffusion only if backlit; maintain shelf alignment, not optical warping. ถ้า locked-off และอ่านหนังสือช้า ไม่ต้องเพิ่ม breathing หรือ rolling shutter.
- Nostalgic morning interior: retain linen, hair and wood microtexture; delicate warm glow around sunlit curtain highlights; restrained grain if desired; no permanent haze covering the room.
- Night practicals: optional restrained warm film-like halation localized to intense lamps, or distinct flare linked to a motivated camera path; don't conflate the two. For a clean digital look, omit both if scene conditions don't justify them.
- Moving hand across table: one visible action, natural directional exposure blur following the motion; preserve focus and hand-object contact. Camera remains stationary unless motivated. A clean lens can be cinematic.

## 6. Skin & material physical realism

ผิวหนังจริงและวัสดุจริงมีความซับซ้อนที่ AI มักทำให้หายไป ทำให้ดู "สะอาดเกินไป" หรือเหมือนพลาสติก.

### 6.1 ผิวหนัง (skin)

**Subsurface scattering (SSS):**
- ผิวหนังมีความโปร่งแสงเล็กน้อย แสงทะลุผ่านชั้นผิวแล้วกระจายภายใน ทำให้ผิวดู "นุ่ม" ตามธรรมชาติ
- เห็นชัดที่สุดเมื่อ backlight ส่องผ่านหู ใบหน้า หรือนิ้วมือ — เกิดโทนแดง/ส้มอุ่น
- ถ้าไม่มี SSS ผิวจะดูเหมือนพลาสติกหรือโลหะ

**Micro-detail ที่ต้องมี:**
- รูขุมขน (pores) — เห็นได้ในระยะใกล้ โดยเฉพาะ close-up
- ขนอ่อน (vellus hair / peach fuzz) — เห็นชัดเมื่อมี backlight หรือ rim light สร้าง "velvety" rim รอบใบหน้า (SIGGRAPH 2017, USC ICT)
- สีเลือด (blood color variation) — แก้ม จมูก หู มีโทนแดงมากกว่าหน้าผาก
- ริ้วรอย เส้นผิว (fine lines, texture) — ไม่ใช่ผิวเรียบเป็นกระเบื้อง

**Prompt cues:**
- `realistic skin texture with visible pores` — ใช้ใน close-up
- `subtle subsurface scattering on backlit skin` — ใช้เมื่อมี backlight
- `natural skin imperfections` — ป้องกันผิว airbrushed

### 6.2 ผ้าและผม (fabric & hair)

**น้ำหนักและแรงเฉื่อย (weight & inertia):**
- ผ้าจริงมีน้ำหนัก — ผ้าหนักห้อยตรง ผ้าบางพลิ้วตามลม
- ผมมีน้ำหนักและแรงเฉื่อย — เมื่อหัวหยุด ผมยังแกว่งต่อ
- AI มักทำให้ผ้าและผมเคลื่อนไหวแบบไม่มีน้ำหนัก (floaty) หรือสั่นกระพือโดยไม่มีลม

**AI tells ที่พบบ่อย:**
- ผ้าเปลี่ยนรูปร่างทีละเฟรม (frame-by-frame warping/shimmering)
- ผมปลิวในลมที่ไม่มีอยู่จริง
- เนื้อผ้าหายไปเมื่อซูมออก — ควรยังเห็น weave pattern

**Prompt cues:**
- `physically accurate fabric draping with natural weight`
- `hair with realistic inertia and gravity`
- `clothing fabric texture visible at close range`

### 6.3 Anti-AI tells checklist

เมื่อต้องการภาพสมจริงสูงสุด ตรวจว่า prompt มี cue ต่อต้าน AI tells เหล่านี้:

| AI tell | สาเหตุ | Prompt counter |
|---|---|---|
| ผิวเรียบเกินไป | model upscale ลบ high-frequency detail | `realistic skin pores and texture` |
| ตาไม่นิ่ง / eye-line wobble | frame-by-frame generation | ระบุ eye direction ชัดเจนใน prompt |
| ผ้า/ผมลอย | ไม่มี physics simulation | `physically grounded motion` |
| แสงเงาไม่สอดคล้อง | ไม่มี scene-wide lighting model | ระบุ light source position + direction |
| ความคมเกินจริง | digital sharpening | `restrained digital sharpness` |
| ไม่มี depth haze | ไม่มี atmospheric model | `atmospheric perspective` (ดู lighting/techniques) |

## 7. Quality gate

ก่อนส่งพรอมต์หรือรีวิว output ตรวจ:
1. ทุก imperfection มีสาเหตุหรือความตั้งใจในช็อตจริง; ไม่มีการยัด effect stack ทุกข้อเพื่ออ้าง realism.
2. Blur แยก defocus, motion และ diffusion; focus target กับสถานะกล้องไม่ขัดกัน; ไม่มี breathing เมื่อ focus คงที่.
3. Highlight-dependent effect อยู่ในตำแหน่งที่สอดคล้องกับแสง; CA ไม่ใช่ RGB glitch; grain ไม่ติดวัตถุหรือ flicker รุนแรง; เนื้อผิว หนังสือ ผ้า และฉากคงตัว.
4. คง identity, anatomy, contact, geography, light direction และ continuity ก่อน optical styling; ไม่ใช้คำว่า cinematic defects เพื่อรับรอง AI morph, missing props หรือ spatial drift.
5. หากไม่มีภาพ/คลิปผลลัพธ์ ตรวจได้แค่ prompt; ไม่อ้างว่าจำลอง filter/film/camera แม่นยำหรือวัดผลได้. ค่าฟิลเตอร์/เลนส์/texture จริงต้องทดสอบในเงื่อนไข shoot หรือ simulator ที่รองรับ.

## 7. Evidence and visual references

แหล่งต่อไปนี้ใช้ยืนยันกลไกและตัวอย่างภาพ; คำแนะนำในตารางและ prompt เป็น synthesis ไม่ใช่ค่าคาลิเบรตสำเร็จรูป
- ZEISS, [Depth of Field and Bokeh](https://lenspire.zeiss.com/photo/app/uploads/2022/02/technical-article-depth-of-field-and-bokeh.pdf) — aperture, focus transition, blur circles, axial color, optical rendering; มีภาพและแผนภูมิเปรียบเทียบ.
- ZEISS, [Curved Images of Straight Lines](https://www.zeiss.com/photonics-and-optics/en/photography/blog/curved-images-of-straight-lines--what-is-distortion.html) — distortion vs camera perspective.
- ZEISS, [About the Reduction of Reflections for Camera Lenses](https://lenspire.zeiss.com/photo/app/uploads/2022/02/technical-article-about-the-reduction-of-reflections-for-camera-lenses.pdf) — ghosting, coatings, contrast; ภาพเปรียบเทียบ coated/uncoated.
- Edmund Optics, [How Aberrations Affect Machine Vision Lenses](https://www.edmundoptics.com/knowledge-center/application-notes/imaging/how-aberrations-affect-machine-vision-lenses/) — optical aberrations and imaging; ใช้หลักฟิสิกส์ ไม่อนุมานบุคลิก cinema lens รุ่นใด.
- Tiffen, [Black Pro-Mist](https://tiffen.com/products/black-pro-mist-filter) — manufacturer-described diffusion, highlight behavior and contrast. Filter grade is not a standardized percent reduction or guarantee of the same look across lenses.
- CineStill, [What is Halation?](https://help.cinestillfilm.com/hc/en-us/articles/360029185291-What-is-Halation) and [FAQ](https://cinestillfilm.com/pages/frequently-asked-questions) — remjet and halation.
- Kodak, [VISION3 50D technical data](https://www.kodak.com/content/pdfs/KODAK-VISION3-50D-5203-7203-technical-information.pdf) (2025) and [VISION3 250D technical data](https://www.kodak.com/content/products-brochures/motion-picture/KODAK-VISION3-250D-5207-7207-technical-information.pdf) (2026) — grain, exposure latitude, anti-halation undercoat.
- Kodak, [VERITA 200D brochure](https://www.kodak.com/content/pdfs/motion/KODAK-VERITA-200D-5206-7206-brochure.pdf) — measured vs perceived grain and sharpness.
- Sony, [Four advantages of Sony's lenses in video shooting](https://www.sony.com/et/lenses/products/sel1635gm2/four-advantages-of-sony-s-lenses-in-video-shooting---sony---lens) — visual breathing and compensation comparisons.
- ARRI, [Electronic and Mirror Shutter white paper](https://www.arri.com/resource/blob/178016/ad23969317dafff402f0902d47bb4ab7/alexa-studio-electronic-and-mirror-shutter-white-paper-data.pdf) — exposure timing, blur and strobing.
- ARRI, [ALEXA 35 manual, SUP 5.2](https://www.arri.com/resource/blob/401824/823cd1114755dc134ff9ee3c98be6e15/alexa-35-sup-5-2-0-user-manual-en-data.pdf) — texture affects perceived sharpness and grain character; not literal film grain.
- Basler, [CMOS Rolling Shutter Cameras](https://www.baslerweb.com/en-us/learning/cmos-rolling-shutter-cameras/) — visual distortion examples and row timing.
