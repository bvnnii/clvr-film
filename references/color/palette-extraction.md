# Color Palette Extraction & Color Continuity

วิเคราะห์ visual reference เพื่อสร้าง Color Bible / palette / prompt ที่รักษา tone ของซีรีส์และยังยืดหยุ่นตามสภาพแสง สถานที่ และเวลา ไม่ใช่คัดลอกสีทุก pixel ไปฉากใหม่.

## Contents

1. Evidence and color pipeline
2. Extraction workflow
3. Role palette
4. Scopes and shot matching
5. Pixel extraction helper
6. Look recipes
7. Deliverable and prompt templates
8. Quality gate
9. Sources

## 1. Evidence and color pipeline

- ระบุ reference role (look / identity / wardrobe / environment), source/frame, crop และภาพเป็น original/graded still/screenshot/unknown. เลือกเฉพาะ look reference ที่ผู้ใช้ตั้งใจ; ไม่เอาสีพื้นหลังของ face reference ไปบังคับชุดหรือฉาก.
- แยก **scene contents** (วัสดุ ผิว เสื้อ ฉาก), **lighting/exposure/WB** (แสงที่ตกกระทบ), **capture/film** (response ของระบบบันทึก), **grade/look**, **display transform**. สีที่เห็นเป็นผลร่วม; ภาพเพียงใบเดียวไม่บอกว่าองค์ประกอบใดเป็นสาเหตุโดยแน่ชัด. ห้ามสรุปว่า teal shadows มาจากฟิล์ม/กล้อง/LUT รุ่นใดโดยไม่มี metadata.
- ใช้ rendered SDR frame ที่รู้ color space เพื่อวัด swatch. หากมี embedded ICC profile ให้แปลงเป็น sRGB สำหรับแสดงรหัส hex; ถ้าไม่มีให้ระบุสมมติฐาน sRGB พร้อมข้อจำกัด. อย่าป้อน log, raw, EXR scene-linear หรือ PQ/HLG HDR ตรง ๆ ให้ตัวอ่านสี SDR; ต้อง render ด้วย transform ที่ถูกต้องและรู้ input/output ก่อน. Rec.709 และ sRGB มี primaries/white point ที่สัมพันธ์กัน แต่ transfer/display pipeline ไม่เหมือนกัน; ไม่สลับฉลากโดยไม่ได้แปลง. เก็บ reference ต้นฉบับไม่เปลี่ยน.
- RGB/hex เป็นค่าของสีใน encoding ที่ระบุ; #3C605C ไม่ได้เป็นค่าความยาวคลื่น/อุณหภูมิไฟ/reflectance. HSL/HSV เป็นการจัดพิกัด RGB ที่สะดวกสื่อสาร ไม่ perceptually uniform; CIELAB/OKLab/OKLCH ช่วยประเมิน lightness/chroma/hue และความต่างเชิงรับรู้ได้เมื่อ white point และ conversion ถูกต้อง. หากใช้ Delta E ให้ระบุวิธี (เช่น CIEDE2000 ใน CIELAB), color space/white point, ROI และเงื่อนไข; ไม่ใช้เกณฑ์เดียวตัดสินทุกภาพ.
- Palette ไม่ใช่ 3D LUT, exposure mapping, IDT/ODT หรือ calibrated grade. ACES เป็นตัวอย่างกระบวนการแยก input/scene-referred และการ render ไป display target; ไม่สร้าง LUT จริงจาก swatch เพียง 5 สี. ต้องการ grading จริงให้ทราบ source encoding, transform, output, grade tools และดูภาพ/scopes.
- สร้างหรือส่งภาพโทนสีเข้าโมเดลวิดีโอ ดู [reference sheets](../prompts/reference-sheets.md).

## 2. Extraction workflow

1. อ่านภาพเต็มก่อน; แยกแต่ละเฟรมของ storyboard/contact sheet; ตัด border, letterbox, UI, subtitle, watermark ออกจาก sampling area. ไม่แก้ต้นฉบับ; ทำ crop สำหรับวิเคราะห์เท่านั้น. ถ้ามี letterbox ที่เป็นส่วนหนึ่งของ composition ให้บันทึก aspect ratio แยก ไม่ให้ดำของแถบภาพชนะการจัดอันดับ.
2. ใช้การวัด pixels เมื่อไฟล์ต้นฉบับหรือภาพที่ decode ได้อยู่ในขอบเขต. สำหรับวิดีโอเลือกหลายเฟรมที่แทน scene/master/CU และช่วงเปลี่ยนแสง; ไม่อ้างว่าได้อ่านทุกเฟรมถ้ายังไม่ได้ทำ. ถ้าเห็นภาพผ่าน preview อย่างเดียว ให้รายงาน visual estimate; ห้ามใส่ hex/percentage ที่อ้างว่า measured.
3. สกัด dominant palette แบบ clustering หรือ quantization ใน color space ที่แจ้ง. ตัวอย่าง algorithm: median-cut ใน encoded RGB สำหรับเครื่องมือที่แนบ, k-means ใน Lab/OKLab เมื่อต้องการกลุ่มที่สัมพันธ์กับ perceptual difference; cluster center เป็น representative swatch ไม่จำเป็นต้องเป็น pixel จริง. เริ่มราว 5–8 กลุ่มตามความซับซ้อน (ไม่ใช่กฎ), ลดเฉพาะกลุ่มซ้ำที่หน้าที่ใกล้กัน. Report sample share, not exact area unless all relevant pixels were analyzed.
4. จัด semantic region อย่างมีเหตุผล: sample neutral/skin/wardrobe/foliage/window/accent ที่อ่านได้จริง ไม่ใช้ฝุ่น ขอบ anti-aliased, reflection จัด หรือ specular แทนสีพื้นผิว; อาจเลือกหลาย ROI บนหน้าคนที่อยู่ใต้แสงเดียวกัน. ห้ามใช้ heuristic ว่า pixel hue ส้ม/ชมพูเท่ากับ skin; ต้องมี visual/region evidence. สีสำคัญต่อเรื่องอาจมีพื้นที่น้อยมากและไม่ติดอันดับ dominant.
5. แยก **low / mid / high tonal distribution** ออกจาก semantic ROIs; ดูความเข้ม black floor, shadow detail, middle-tone density, highlight compression/clip cues, chroma, warm/cool relationships และสี neutral. อย่าอ่าน decoded 8-bit JPEG เป็น IRE, scene exposure stops หรือ proof of sensor clipping. สีดำ/ขาวสุดอาจมาจาก grade หรือ transform; ดูรายละเอียดที่มองเห็นด้วย.
6. สรุป role palette + tonal recipe + guardrails. ระบุ status measured/estimated/proposed ในแต่ละค่า. ถ้า reference หลายช็อต ให้จับ common relationships ก่อนสร้าง per-scene variants; ไม่เฉลี่ยสีเฟรมที่มีสัดส่วนตัวละคร/ฉากต่างกันจนแบน.

## 3. Role palette (ไม่ใช่แค่ dominant colors)

| Role | สิ่งที่ต้องเก็บ | สิ่งที่ไม่ควรทำ |
|---|---|---|
| Shadow floor / deep tones | hue bias, density, readability, neutral vs tinted darks | ย้อมดำทุกวัสดุ, crush เงาจนหน้าหาย |
| Midtone / dominant environment | กลุ่มสีฉากหลัง, material color, saturation distribution | บังคับทุกพื้นผิวให้กลายเป็นสีเดียวกัน |
| Skin / character tones | appearance ของคนเดียวกันใต้แสงแต่ละแบบ, undertone, texture, highlight/shadow transition | ใช้ universal skin hex หรือบังคับผิวทุกคนให้ขาว/ส้มเหมือนกัน |
| Highlight / white reference | สี/ความนุ่มบริเวณสว่าง, white objects ที่ทราบ, source tint | บังคับ white balance neutral ทุกฉากหรือ clip ทุกหน้าต่าง |
| Supporting material | ไม้ กระดาษ ผ้า โลหะ พืช ฯลฯ | ถ่ายโอน palette โดยเปลี่ยนสี prop/wardrobe ที่ล็อกไว้ |
| Accent / story color | สิ่งที่ควรดึงสายตา, สีเล็กที่ meaningful | ตัดทิ้งเพราะ area น้อย หรือกระจาย accent ทุกส่วน |

Capture hue relationship ด้วยชื่อสีและลักษณะ (muted cyan-green vs neutral-warm skin, lower chroma backgrounds vs selective saturated accent), ไม่กำหนดเปอร์เซ็นต์สีตายตัวข้าม wide และ close-up. เลือกเพียง role ที่ relevant; แบ่ง series anchors (คง character/material), scene variation (lighting/time, contrast), shot variation (composition, exposure, specular) และ explicit exceptions.

## 4. Scope interpretation for grading and matching

| Tool | อ่านอะไร | ข้อจำกัด |
|---|---|---|
| Histogram | distribution code values/intensity หรือ channels ตาม setting | ไม่มีตำแหน่งวัตถุในเฟรม; สัดส่วนเปลี่ยนตาม crop |
| Waveform | bright/dark distribution ตามแนวนอนของภาพ, scale ตาม mode/transform | เทียบตำแหน่งที่สอดคล้องเนื้อภาพ; ไม่ทำให้ waveform ทั้งสองช็อตเหมือนกัน |
| RGB Parade | channel level relationships, color casts, blacks/whites | ไม่แปลความต่างของ channel เป็น illuminant จริงถ้ายังไม่รู้ material/grade |
| Vectorscope | distribution ของ hue angle และ chroma/saturation ตาม space/scale | skin-tone line เป็น guide ของบาง system ไม่ใช่ universal skin target; ตรวจ ROI และคนจริง, ไม่บังคับให้ทุกใบหน้าอยู่บนเส้น |
| False color / exposure tools | level ranges ตาม camera/monitor transform | ต้องทราบ scale/profile; ไม่อนุมาน scene stops จาก SDR swatch |
| Perceptual color difference | difference ของ matching regions ใน space/whitepoint ที่ระบุ | ไม่ให้ threshold ตายตัวเพื่อชี้คุณภาพ look; ต้องดู light, material, tone และ intention |

Matching shots: เริ่ม color-managed same output; เปรียบเทียบช็อตที่มี shared subject/material และ lighting state. ตรวจ black floor, natural skin range, midtone hue relationship, highlight behavior, hue/sat เฉพาะ ROI. อย่า match histogram/global average แบบ forced: CU ที่มีหน้ามากย่อมมี distribution ต่างจาก wide ที่มีฉากหลังมาก. Preserve intentional day/night, warm/cool sources, head turns, camera specular, scene transitions. Grade ที่คง character ไม่จำเป็นต้อง RGB เท่ากันทุกมุม.

## 5. Optional pixel extraction helper (read-only)

Use `scripts/extract_palette.py` relative to skill root when actual pixels are accessible and the input is a rendered SDR still. Requires Python 3, Pillow with ImageCms, numpy. Do not install dependencies without relevant permission; if unavailable, use visual estimates. Helper reads local files and prints JSON to stdout, no output image, no network or modifications. It **does not** detect log/HDR reliably, segment skin, detect letterbox, reconstruct camera settings, or provide a LUT. Caller confirms valid rendered SDR content.

```bash
python3 scripts/extract_palette.py frame.png --colors 6 --crop 0,60,1920,1020 \
  --region skin:825,370,900,470 --region background:100,150,500,650
```

These coordinates are illustrative only; select bounds from the actual oriented image. All rectangles use pixel x0,y0,x1,y1 (end exclusive), are within content crop, and refer to EXIF-oriented original dimensions. Use --region for manually chosen role areas; multiple regions may share a role via distinct names. Do not fabricate crop/ROI coordinates. Full opacity pixels only; partially transparent pixels are excluded rather than composited against an unknown background. Helper samples an evenly spaced original-pixel grid (default up to 384×384), reports sample counts, approximate sRGB cluster color and share, linearized sRGB relative luminance percentiles, code value extremes (not proof of clipping), and rank-based lower/middle/upper swatches. Rank bands use below p20, p20–p80 inclusive, above p80; uniform/tied groups may be empty. ROI percentages describe that ROI's samples, not full image. Re-run using larger sample grid for small salient details or choose dedicated ROI. Source color profile status is reported; never use untagged assumption on known HDR/log. Inspect source visually before assigning roles.

Representative clustering procedure is deterministic for same input/dependencies/settings, not guaranteed colorimetrically perceptual or invariant across different renders; use cluster values as estimates derived from measured samples. Do not call proposed swatches exact authorial palette.

## 6. Look recipes (proposed swatches; not extracted from user's images)

Use only when fitting the brief. Values below are illustrative display-referred sRGB anchors designed from the described look preferences, **not measured pixel values**, film profiles, skin color targets or LUTs. Skin depends on individual and illumination; label its swatch as an optional illustrative warm accent only, not a required color cast on faces.

| User-inspired look | Deep tones | Environment | Supporting | Light / neutral | Accent |
|---|---|---|---|---|---|
| Rainy Teal Cinema | #263D3C | #577A72 | #A0B1A7 | #DCE0D4 | #B28F77 |
| Muted Olive Cinema | #303A30 | #6C785D | #9C9D86 | #DAD6C8 | #A98B72 |
| Warm Nostalgic Cinema | #393B35 | #8D6B50 | #B8A082 | #EAD9B8 | #BB8969 |

- Rainy Teal (cafe): muted cyan-green shadow/environment, cooler broad overcast window light, skin natural warm-neutral relative to environment, readable dark wood, clean white linens, gentle highlights. Avoid green faces or saturation wash.
- Muted Olive (library): slightly olive-biased environment and shadows; warm wood/paper and restrained neutral highlights, preserve red/yellow book spines only where present. Diffuse window light. No forced olive skin; if color role matches concrete prop, preserve actual reference prop color.
- Warm Nostalgic (morning): amber-warm lit wood/curtain highlights, natural warm skin relative to cooler or neutral shadows, subtle tonal depth; don’t use day look to override overnight clothes or props.
- Choose compatible film-inspired cue if helpful (see [digital film simulation](../film/digital-simulation.md)). Do not infer exact Kodak/Fuji stock from palette alone. Do not combine several simulation names indiscriminately.

## 7. Deliverable and prompt templates

Example color bible fields (keep compact, include only what's justified):
```yaml
reference: user look image A (graded still, provenance unknown)
measurement: visual estimate OR sampled SDR sRGB (profile status)
roles:
  shadows: dark muted teal-gray, readable texture
  environment: desaturated green and cool gray
  highlights: soft off-white with cool daylight tint
  skin: natural tones, slightly warm relative to scene, no green cast
  material_anchors: preserve ivory blouse and dark wood
  story_accent: actual defined prop color only
contrast: restrained, darks retain detail, gentle bright-window transition
lighting: west rainy window, soft diffuse light (if geometry confirmed/proposed)
allowed_variation: close-up includes more skin; day/night changes by scene
avoid: uniform cyan overlay, waxy skin, crushed blacks, clipped whites by default
```
English AI cue: "Muted cyan-green environment with cool teal-gray shadow undertones, natural warm-neutral skin, ivory fabric remains ivory, gentle midtone contrast and readable deep tones, soft off-white highlight transition near the rainy window, restrained saturation with original prop colors intact." If generator accepts a color reference, use that reference role explicitly; don't promise exact swatch matching or invent attachment identifiers. Provide hex when useful for art direction, not force every code into video prompt.

## 8. Quality gate

- Actual image access and color pipeline validated? If not, label visual estimates or proposed palette; no fake measured codes or weights. Crop bars and UI, analyze distinct frames separately, sample regions appropriate to reference role.
- Dominant vs semantic/accent roles separated? Does skin, wardrobe, prop, lighting and location still match approved references? Color of clothes/furniture not changed unintentionally by grade? Avoid blanket tint.
- Same series look need consistent relationships, not identical frame histogram or color ratios. Match actual reference skin/material for matching conditions; do not force same exact color across changed light/mood.
- Distinguish measured pixel values from interpreted tone and proposed grade; don't recover actual illuminant, LUT, film, exposure or camera from RGB alone. No real output evaluated if only prompt tested.
- Deliver sample shares/method/ROI when giving numerical extraction. No literal claim of live calibration, LUT application or exact render without evidence.

## 9. Sources and worked visual references

- ICC, [Embedding ICC profiles in image file formats](https://www.color.org/profile_embedding/) — encoding metadata and interpretation.
- W3C, [CSS Color Module Level 4](https://www.w3.org/TR/css-color-4/) — sRGB, linear light, Lab/OKLab/OKLCH, gamut; sRGB values are display-referred.
- ACES, [Input Transforms](https://docs.acescentral.com/system-components/input-transforms/) and [Output Transforms](https://docs.acescentral.com/system-components/output-transforms/) — scene and delivered display stages; useful for distinguishing palette from transform.
- Blackmagic Design, [The Colorist Guide to DaVinci Resolve 18](https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-18-Colorist-Guide.pdf?_v=1679295612000) — Creating Color Continuity and clip-specific adjustment lessons, waveform/parade comparison screenshots. Use for principles; verify UI/features by software version.
- Adobe, [Available Lumetri Scopes](https://helpx.adobe.com/uk/premiere/desktop/correct-color/add-color-effects/available-lumetri-scopes.html) — definitions of histogram, scopes, parade, vectorscope.
- scikit-learn, [Color Quantization using K-Means](https://scikit-learn.org/0.24/auto_examples/cluster/plot_color_quantization.html) — example image compared against clustered palette; illustrates representative colors, not semantic labeling.
- Pillow, [ImageCms](https://pillow.readthedocs.io/en/stable/reference/ImageCms.html), [ImageOps](https://pillow.readthedocs.io/en/stable/reference/ImageOps.html), [Image](https://pillow.readthedocs.io/en/stable/reference/Image.html) — ICC conversion, EXIF orientation, quantization.
