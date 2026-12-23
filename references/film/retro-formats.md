# Retro Formats — VHS, MiniDV, Super 8, CCTV

ใช้เมื่อเรื่องต้องการภาพที่ดูเหมือนมาจากสื่อบันทึกเฉพาะ เช่น วิดีโอครอบครัว แฟลชแบ็ก หรือกล้องวงจรปิด เลือกจาก **ใครเป็นคนถ่ายและถ่ายเมื่อไหร่ในเรื่อง** ไม่ใช่แค่อยากให้ดูเก่า

ตรวจแหล่ง 2026-12-24 ข้อเทคนิคอ้างตามแหล่งท้ายไฟล์ ส่วน cue และการตีความเชิงเล่าเรื่องเป็นข้อเสนอ

## 1. แต่ละแบบต่างกันตรงไหน

| ฟอร์แมต | ข้อเท็จจริงหลัก | สิ่งที่ควรเห็น | ไม่ควรเห็น |
|---|---|---|---|
| **VHS** | วิดีโอ analog บนเทปสำหรับผู้บริโภค ปัญหาที่พบมี tracking error, สีซีด และ head switching noise ที่ขอบล่าง | ภาพนุ่ม สีอ่อนแรง แถบรบกวนขอบล่าง | เม็ดเกรนฟิล์ม, บล็อกดิจิทัล |
| **MiniDV** | ดิจิทัล SD 25 Mbps: 720×480 4:1:1 (NTSC) หรือ 720×576 4:2:0 (PAL) | ขอบแข็ง บล็อกและ noise รอบขอบ ชัดลึก | tracking error, เกรนฟิล์ม |
| **Super 8** | ฟิล์ม 8 mm เฟรม 5.79×4.01 mm (ราว 1.44:1) ใช้ 18 หรือ 24 fps ตลับ 50 ฟุตยาวราว 2:30 นาทีที่ 24 fps | เกรนชัด ขอบนุ่ม เฟรมไหวเล็กน้อย | เส้นสแกน, บล็อก, timecode |
| **CCTV** | ความละเอียดไม่สูง บีบอัดหนัก มุมกว้าง ติดตั้งสูง มักมี infrared ในที่มืด | มุมสูงนิ่ง คนเล็กในเฟรม ภาพกระตุก | กล้องเคลื่อนสวย, ชัดตื้น, แสงจัดหน้า |

ความผิดพลาดที่พบง่ายคือเอา artifact ของทุกฟอร์แมตมารวมกัน

## 2. ใน prompt หรือใน post

| ทำใน prompt | ทำใน post |
|---|---|
| มุมกล้อง การถือกล้อง ระยะชัด แสง เครื่องแต่งกาย พฤติกรรมคนถ่าย | ความละเอียด บล็อก แถบรบกวน เกรน วันที่ เวลา อัตราเฟรม |

**ค่าเริ่มต้น:** gen ภาพสะอาดที่มีมุมและแสงถูกยุค แล้วลดคุณภาพใน post เพราะคุมระดับได้ ใช้ค่าเดียวกันทุกช็อต และย้อนกลับมาแก้ได้ ตัวหนังสือวันที่และ timecode ให้วางใน post เสมอ

## 3. Prompt cues

**VHS (วิดีโอครอบครัว)**
```text
Home-video footage from a shoulder-held camcorder at eye level. The operator stands beside the dining table, reframes a little late when the child runs past, and zooms in slightly too far before settling. On-camera light flattens the nearest faces while the room behind falls darker. Soft low-resolution image, muted color, 4:3 frame.
```

**MiniDV (ดิบ สารคดี)**
```text
Handheld small-sensor digital camcorder look. Deep focus from the near railing to the far buildings, hard-edged detail, bright sky close to clipping, restless reframing on the running figure. Overcast street, plain natural light.
```
ช็อตกว้างที่รายละเอียดเยอะคือจุดอ่อนของฟอร์แมต ผู้กำกับภาพของ *28 Days Later* พบว่าฉากหลังในช็อตกว้างแตกเป็นพิกเซล จึงเลือกเส้นที่สะอาดและเลี่ยงฉากหลัง contrast จัด

**Super 8 (ความทรงจำ)**
```text
Small-gauge home-movie look. A handheld camera follows two friends along the beach at walking height, slightly unsteady, with brief glances into the lens. Low warm sun, visible organic grain, softened edges, gently lifted shadows, near-square frame. No sound of dialogue.
```

**CCTV (หลักฐาน การเฝ้าดู)**
```text
Fixed surveillance view from a high corner of the corridor, looking down at a wide angle. The figure is small in the frame, enters at the far door, stops beside the elevator and leaves. The camera never moves, everything is in focus, flat overhead fluorescent light, no close-ups.
```
กลางคืนแบบ infrared: `monochrome infrared night view, pale skin and clothing, bright falloff near the camera, dark distant corridor`

## 4. สูตร ffmpeg

จุดเริ่มต้นสำหรับไฟล์ที่ gen มาแล้ว ปรับค่าตามภาพจริง ทดสอบคำสั่งแล้วบน ffmpeg 6.1 กับภาพทดสอบแนวนอนและแนวตั้ง ยังไม่ได้ปรับกับฟุตเทจคนจริง สูตร MiniDV, VHS และ Super 8 จะ crop กลางภาพ คลิป 9:16 จึงเสียส่วนบนและล่าง

**MiniDV PAL:** ผ่าน DV codec จริง จึงได้การบีบอัดของฟอร์แมต
```bash
ffmpeg -i in.mp4 -vf "crop='min(iw,ih*4/3)':'min(ih,iw*3/4)',scale=720:576,setsar=16/15" -r 25 -c:v dvvideo -pix_fmt yuv420p -ar 48000 -ac 2 minidv.avi
```

**VHS:** ลดรายละเอียดแนวนอน เบลอและเลื่อนสี ลดความอิ่มสี ใส่ noise
```bash
ffmpeg -i in.mp4 -vf "crop='min(iw,ih*4/3)':'min(ih,iw*3/4)',scale=320:480,scale=640:480,setsar=1,format=yuv420p,boxblur=lr=0:cr=3:cp=1,chromashift=cbh=3:crh=3,eq=saturation=0.75:contrast=0.92,noise=alls=9:allf=t" -c:v libx264 -crf 20 -c:a copy vhs.mp4
```
ยังไม่มี tracking error หรือแถบขอบล่าง ใส่เฉพาะจังหวะที่เรื่องต้องการ

**CCTV:** ขาวดำ 8 fps บีบอัดหนัก ตัดเสียง
```bash
ffmpeg -i in.mp4 -vf "fps=8,scale=640:-2,format=gray,noise=alls=12:allf=t,format=yuv420p" -an -c:v libx264 -b:v 150k -maxrate 150k -bufsize 300k cctv.mp4
```

**Super 8:** เฟรม 1.44:1 และเกรน
```bash
ffmpeg -i in.mp4 -vf "crop='min(iw,ih*1.44)':'min(ih,iw/1.44)',scale=1036:720,gblur=sigma=1.2,eq=saturation=0.9:contrast=1.05,noise=alls=16:allf=t,format=yuv420p" -r 24 -c:v libx264 -crf 18 -c:a copy super8.mp4
```
`noise` ของ ffmpeg เป็นตัวแทนอย่างง่าย ไม่ใช่เกรนฟิล์ม ถ้าต้องเห็นชัดให้ใช้ film grain scan ที่มีสิทธิ์

ฟุตเทจ 18 fps ที่เล่นที่ 24 fps จะเร็วขึ้นเป็น 133% ดู [speed & time](../camera/speed-and-time.md)

## 5. Continuity

- ล็อกฟอร์แมต อัตราส่วนภาพ และค่า post ต่อหนึ่ง "กล้องในเรื่อง"
- ตัดจากภาพหลักไปภาพย้อนยุคควรมีเหตุ เช่น มีคนยกกล้อง เปิดเทป หรือมองจอ
- คง screen direction และตำแหน่งตามฉากเดิม ฟอร์แมตเปลี่ยน แต่ห้องไม่เปลี่ยน
- เสียงควรเปลี่ยนตาม เช่น เสียงไมค์ติดกล้อง หรือไม่มีเสียงเลย ดู [sound design](../sound/sound-design.md)

## 6. Quality gate

- [ ] รู้ว่าใครถ่าย ด้วยอะไร และเพราะอะไร
- [ ] Artifact มาจากฟอร์แมตเดียว
- [ ] วันที่ timecode และข้อความวางใน post
- [ ] อัตราส่วนภาพ อัตราเฟรม และค่า post คงที่ต่อกล้องในเรื่อง
- [ ] หน้าและ action สำคัญยังอ่านออก
- [ ] ภาพสไตล์ CCTV หรือวิดีโอบ้านที่เผยแพร่นอกบริบทหนัง ไม่ถูกนำเสนอเป็นหลักฐานหรือเหตุการณ์จริง

## Sources

- AV Artifact Atlas: [VHS](https://www.avartifactatlas.com/formats/vhs.html), [Head Switching Noise](https://www.avartifactatlas.com/artifacts/head_switching_noise.html), [Tracking Error](https://www.avartifactatlas.com/artifacts/tracking_error.html)
- [KTH mirror — DV format table](https://people.kth.se/~eskil/DV/dvformt.html) — sampling และ bitrate
- [American Cinematographer — 28 Days Later](https://theasc.com/magazine/july03/sub/page2.html)
- Kodak: [Super 8 vs 8mm](https://kodakassist.freshdesk.com/support/solutions/articles/48001069050-what-s-the-difference-between-super-8-and-8mm-film-), [Super 8 Camera datasheet](https://www.kodak.com/content/pdfs/KODAK-SUPER-8-Camera-datasheet.pdf)
- [Science ABC — CCTV quality](https://www.scienceabc.com/eyeopeners/why-is-the-quality-of-cctv-footage-still-so-low.html) และ [UTS — CCTV distortion and artefacts](https://opus.lib.uts.edu.au/bitstream/10453/122280/3/distortion+paper+with+authors+review+comments+addressed.pdf)
