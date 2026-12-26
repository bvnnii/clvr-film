---
name: clvr-cinematography
description: Plan a cinematography bible, turn scenes or visual references into shootable AI video prompts, or check shot continuity. Use for กำหนดโทนภาพ, แตกช็อต, เปลี่ยนมุมกล้องโดยคงตำแหน่ง, แก้ภาพวิดีโอดูปลอม and เช็กความต่อเนื่อง across storyboards, series, films and MVs. Focus on camera, lighting, physical action and matching cuts. Use for camera or lens profiles, focal length and perspective comparisons, and evidence-based optical look selection. Use for film stocks, print looks, digital film simulations, and physically motivated optical imperfections or capture texture (halation, bloom, grain, aberrations, motion blur). Use for motivated lighting, light direction, quality, contrast, color temperature, shadow behavior, and matching light across camera angles. Use for color palette extraction, reference color analysis, shot color matching, look continuity, camera movement, camera trajectories, motion timing, model-specific prompts (HappyWan, Muse Video 2.0), storyboard panels, and shot-plan validation.
---

# Cinematography Bible

**Before anything else:** read [core rules](../../references/core-rules.md) and [banned AI slop](../../references/ai-slop.md). For two or more clips, deliver or generate only the clips that `../../scripts/production_gate.py` lists as READY. FAIL or HOLD means stop. If you cannot run it, stop and say why; never write PASS yourself. Pick one camera/lens/filter kit for the whole project and size, angle, move, rig, light and focal length for every shot from the [menu](../../references/catalog.json); the chosen wording must be in the prompt, except gear names and mm, which stay in `project.json`. Start only from a scene design and shot sheet the user has chosen ([director, design step](../clvr-director/SKILL.md)); if there is none, do that step first. Every shot needs a user-approved [keyframe](../../references/prompts/reference-sheets.md#keyframe-ภาพนิ่งของช็อต) before video. Do the one thing on the `NEXT` line, then rerun. Run [prompt-slop-check](../prompt-slop-check/SKILL.md) on every prompt, even a single shot or still, before delivering or generating; run [video-slop-check](../video-slop-check/SKILL.md) on every generated clip before editing.

Follow the user's language and format. For Thai briefs default to Thai notes and English generation prompts, preserving spoken lines verbatim in their original language.

## Route the request

Classify the brief before loading references or writing output. Resolve each fork in order; ask only when a choice materially changes the deliverable and cannot be defaulted.

### 1. Deliverable

| Signal in the brief | Workflow | What to produce |
|---|---|---|
| "look bible", "กำหนดโทนภาพ", "look guide", series visual identity | **Look bible** | Series-level color, contrast, skin, texture, lighting principles. No shot prompts. |
| "แตกช็อต", "เขียนพรอมต์", scene description, shot count, duration | **Shot prompt** | Scene lock, per-shot prompts, preflight. |
| "กลับมุม", "reverse angle", "เปลี่ยนมุมกล้อง", new camera on same instant | **Reverse angle** | Coverage check, re-project light, one or more new-angle prompts. |
| "เช็กความต่อเนื่อง", "ดูให้หน่อย", review existing prompts or footage | **Continuity review** | Locate mismatch, evidence, smallest correction. |
| "ตรวจคลิป", "ให้คะแนนคลิป", generated footage supplied | **Output review** | Score 0–2 per dimension with timestamps, usable range and one bounded fix, using [output review](../../references/continuity/output-review.md). |
| "แก้ตรงนี้", "fix", a single identified defect in an existing prompt or output | **Correction** | Targeted edit, preserve unaffected work. |
| "character sheet", "ภาพอ้างอิงตัวละคร", "ชุดภาพฉาก/พร็อพ" | **Reference sheets** | Still-image prompts for approved character, location or prop references. Prompt mode A or E. |
| "วิเคราะห์สี", "ดูโทนสี", color analysis of a reference image | **Color extraction** | Run `../../scripts/extract_palette.py`, interpret results as proposed palette. |
| "เช็ก shot plan", validate a structured JSON manifest | **Plan validation** | Run `../../scripts/validate_shot_plan.py`, report errors, review semantics. |

When the brief combines deliverables (e.g. "แตกช็อตแล้วเช็กความต่อเนื่องด้วย"), run the primary workflow and fold the secondary as its check step.

### 2. Input type → prompt mode

| Available input | Prompt mode | Key constraint |
|---|---|---|
| Text description only | **B** text-to-video (or **A** for stills) | Include full subject, set, light, action in each prompt. |
| Supplied first frame | **C** image-to-video | Don't redescribe the image; write only motion and changes. |
| First + last frame | **D** keyframe transition | Check both frames for identity, geography, feasibility before writing. |
| Multiple reference assets (face, set, pose, look) | **E** reference-to-video | Bind each asset to one role; exclude unwanted transfer. |
| Storyboard sheet or multi-shot request | **F** multi-shot | Verify tool supports multi-shot; otherwise give separate prompts + edit order. |
| Existing output + identified defect | **G** correction | Diagnose before rewriting; change minimum variables. |

For look bible and color extraction workflows, prompt mode does not apply.

### 3. Target model → adapter

| Named model | Load adapter | Key constraint |
|---|---|---|
| Veo, Google Flow | [Veo guide](../../references/prompts/veo.md) | Use model/host mode constraints and camera rules. |
| Runway (native models) | [Runway guide](../../references/prompts/runway.md) | Distinguish host platform from model. |
| Seedance 2.0 / 2.5 / 2.6 | [Seedance guide](../../references/prompts/seedance.md) | Check version/host duration limits and reference caps. |
| HappyWan, Prime, Wan 4.0 | [HappyWan guide](../../references/prompts/happywan.md) | Don't combine mutually exclusive frame and reference modes. |
| Muse Video 2.0 | [Muse Video guide](../../references/prompts/muse-video.md) | Separate edit from continuation; check speaker/audio rules. |
| Kling 4.0 / 3.0 | [Kling guide](../../references/prompts/kling.md) | Multi-shot is on by default in 4.0; Omni Reference and Keyframes are separate modes. |
| Gemini Omni, Omni Flash | [Gemini Omni guide](../../references/prompts/gemini-omni.md) | Not Veo. No audio references; first/last frame up to 10 s. |
| MiniMax H3, Hailuo H3 | [MiniMax H3 guide](../../references/prompts/minimax-h3.md) | Frame roles and reference roles cannot mix; check prompt expansion. |
| Grok Imagine 1.5 | [Grok Imagine guide](../../references/prompts/grok-imagine.md) | Image tags start at 0; a pinned first frame shifts numbering. |
| FLUX 3 / 3.1 Video | [FLUX Video guide](../../references/prompts/flux-video.md) | 3 and 3.1 take different inputs; 3.1 always has audio. |
| LTX-2.5 | [LTX guide](../../references/prompts/ltx.md) | One paragraph; 48/50 fps available; no reference-to-video listed. |
| Not specified or unknown | [Seedance standard format](../../references/prompts/seedance.md#0-โครงมาตรฐาน), assume Seedance 2.5 | Every model starts from this format, then its row in the [conversion table](../../references/prompts/model-matrix.md#4-แปลงจากมาตรฐาน-seedance). Suggest another model from the [matrix](../../references/prompts/model-matrix.md) only if asked or if the brief needs a specific capability. |

### 4. Load references selectively

After routing, load only the references the workflow needs. The table below maps common needs to files; do not load files outside the matched set.

| Need | Reference to load |
|---|---|
| Perspective, framing, FOV | [focal length](../../references/lens/focal-length.md) |
| Camera body, color science, sensor | [camera profiles](../../references/camera/profiles.md) |
| Named lenses, anamorphic, vintage and character lenses (Helios, K-35, Petzval) | [lens profiles](../../references/lens/profiles.md) |
| Camera path, dolly, pan, timing | [camera movement](../../references/camera/movement.md) |
| Glimmerglass, Pro-Mist, streak, split diopter | [lens filters](../../references/lens/filters.md) |
| VHS, MiniDV, Super 8, CCTV, home video, surveillance look | [retro formats](../../references/film/retro-formats.md) |
| Halation, bloom, grain, diffusion | [optical imperfections](../../references/lens/optical-imperfections.md) |
| Light design, motivated sources, multi-view light, day for night | [lighting techniques](../../references/lighting/techniques.md) |
| Cinema capture stocks | [motion picture film](../../references/film/motion-picture.md) |
| Still photography film looks, Kodachrome | [still photography film](../../references/film/still-photography.md) |
| Print looks, Technicolor | [print film](../../references/film/print.md) |
| Digital film simulations, ETERNA sim | [digital film simulation](../../references/film/digital-simulation.md) |
| Two or more clips that will be cut together (**mandatory**) | [color lock](../../references/color/color-lock.md) |
| People in frame, two or more characters, stiff or posed staging | [scene design](../../references/directing/scene-design.md), then [blocking and staging](../../references/directing/blocking-staging.md) |
| Color analysis, palette roles | [color palette extraction](../../references/color/palette-extraction.md) |
| Coverage, axis, reverse angles, continuity | [coverage and continuity](../../references/composition/coverage.md) |
| Which model fits, or a cross-model limit check | [model matrix](../../references/prompts/model-matrix.md) |
| Prompt length, action budget, model text caps (every shot prompt) | [length and density](../../references/prompts/length-and-density.md) |
| Prompt templates, preflight | [core prompt templates](../../references/prompts/core.md) |
| Slow motion, time-lapse, ramps, music-beat timing | [speed and time](../../references/camera/speed-and-time.md) |
| Native audio vs post, sound wording, Thai dialogue | [sound design](../../references/sound/sound-design.md) |
| Character, location, prop or color-look reference images | [reference sheets](../../references/prompts/reference-sheets.md) |
| Recurring place or hero prop facts | [location and prop bible](../../references/screenwriting/location-prop-bible.md) |
| Generated clip to score or repair | [output review](../../references/continuity/output-review.md) |
| Shot plan JSON validation | [shot plan validation](../../references/continuity/shot-plan-validation.md) |

Proceed to the matched workflow section below.

## Establish the evidence

- Read available inputs. Bind each reference to its intended role, such as face, body proportions, wardrobe, prop, location, pose, lighting or grade. Use the face reference for identity without importing its background or clothing. Respect the user's own labels and any approved first or last frame.
- Apply explicit revisions to the affected details. Distinguish confirmed details from suggested staging. For text alone propose a coherent setup. Ask only if a missing choice materially changes the requested result and cannot be handled by a labeled assumption. Avoid inventing precise measurements or unseen set details as facts.
- Honor the requested tool, format, duration and shot count. Use plain descriptive language by default. Keep reference mappings outside the copy block unless the target accepts the supplied identifiers. Never manufacture upload tokens or assume previous shots are available to the generator.

## Separate decisions by scope

1. **Series.** Define recurring framing and camera movement, contrast, shadow tint, mids, highlight behavior, skin rendering and texture. Derive palette roles from the supplied look reference when available. Label estimates or proposed colors. Preserve intended changes such as day to night. Keep a color swatch distinct from a calibrated LUT.
2. **Scene.** Fix geography, axis, blocking, wardrobe, contact points, recurring extras, props and motivated light sources. Record what can move. Tie light direction to the set, then work out how it falls on each face from each view.
3. **Shot.** Choose the story beat, camera location relative to a landmark and subject, height, angle, framing, visible depth layers, focus target, movement and ending pose. Vary a view to reveal information or an emotion. When changing only the camera, preserve the instant. When continuing, begin from the preceding exit.

For multiple views, action matches, reverse angles or continuity repairs, read [coverage and continuity](../../references/composition/coverage.md) and apply its set, projection and state checks.

## Camera and lens knowledge

- For camera-specific choices, color science, sensor formats, or motion rendering, read [camera profiles](../../references/camera/profiles.md). For named lenses, optical character, anamorphic looks, or coverage, read [lens profiles](../../references/lens/profiles.md). Read both when pairing gear; otherwise avoid loading unrelated profiles.
- For focal length selection, framing, camera-distance changes, perspective, compression or sensor equivalence, read [focal length guide](../../references/lens/focal-length.md). Fix viewpoint and geometry before choosing FOV; use its two comparison cases and label assumptions rather than moving scene objects to fit a lens.
- Verify exact variants, available focal lengths in named lens families, sensor modes, lens coverage and test conditions before giving technical claims. Distinguish manufacturer specifications, manufacturer-described appearance, independent measurements, observed footage and proposed artistic cues. Never invent a test result or claim a brand alone guarantees a look.
- Convert only the relevant optical features into visible prompt language; identify gear and exposure settings as stylistic cues unless the generator actually supports them. Prefer composition, perspective, motion, light and subject rendering over gear-name lists. Use the source links for unfamiliar models or when facts need verification. Label unknowns rather than guessing.

## Film and color knowledge

Prefer Kodak and Fujifilm as initial references when they fit the brief (user preference), but choose by intended appearance, lighting, and evidence, not by brand. Load only the relevant category:
- For cinema capture stocks (VISION3, analog ETERNA), read [motion picture film](../../references/film/motion-picture.md).
- For photographic still film looks (PORTRA, Fujicolor, CineStill), read [still photography film](../../references/film/still-photography.md).
- For release-print looks (2383, Fuji ETERNA-CP) and Technicolor dye transfer, read [print film](../../references/film/print.md).
- For VHS, MiniDV, Super 8 or CCTV as an in-story recording, read [retro formats](../../references/film/retro-formats.md).
- For Fujifilm ETERNA and other in-camera digital Film Simulations, creative film emulation, and the user's proposed rainy teal/olive/amber looks, read [digital film simulation](../../references/film/digital-simulation.md).

Separate actual film stock, gauge, processing, grade, print stage, and digital simulation. Never infer exact stock or gear from appearance alone. Identify manufacturer claims, observed evidence, and artistic cues; label uncertainty. If a prompt includes a film name, specify visible tonal, lighting, and texture choices that serve the scene; do not claim film/LUT settings or grain are applied unless the tool genuinely supports them.

## Optical imperfections and capture realism

- Read [optical imperfections](../../references/lens/optical-imperfections.md) for optical effects, diffusion, focus falloff, film texture, sensor artifacts, blur, halation vs bloom, and correction of artificial sharpness.
- Establish a cause or explicit artistic goal before adding an effect. Select only cues supported by the shot's light sources, capture medium, focus, motion and intended look. Default to clean or restrained rendering; use no effect when none is justified. Distinguish lens effects, film properties, sensor behavior and post-processing. Never mistake AI warping, texture flicker, broken contact or identity drift for cinematic imperfections.
- Use visible, localized and temporally consistent descriptions. Protect readable focus and geometry; avoid global RGB splitting, red outlines, indiscriminate blur or mandatory grain. Treat physical settings as proposed cues unless the generator actually supports them. Review the reference quality gate.

## Lighting knowledge and continuity

- Read [lighting techniques](../../references/lighting/techniques.md) for lighting design, motivated sources, hard/soft, source roles, portrait patterns, exposure/contrast, color temperature, diffusion/bounce, and light continuity. Start from real or proposed sources in the world of the scene; use its light record and quality gate when matching multiple angles. For reverse angles, read [coverage and continuity](../../references/composition/coverage.md) as well.
- Choose light motivation, direction, apparent source size, relative intensity, color and control with the intended exposure and scene story. Do not force three-point lighting, hard/soft rules by genre, or arbitrary rim, fog, or colored highlights. Treat film/grade and light as different stages; distinguish observed, inferred and proposed parameters.
- Anchor the key/fill/practical positions and state to landmarks, not screen sides. Re-project light on each face and into each view; screen direction may change across cuts while the source stays fixed. Check shadows, reflections, eye catchlights, occlusions, and time/weather. Adjust framing or explicitly motivate changes instead of mirroring the set. Use descriptive relative levels rather than invented lux, ratios or Kelvin values; measured values require evidence.

## Color palette extraction and continuity

- Read [color palette extraction](../../references/color/palette-extraction.md) for reference analysis, color spaces, extraction, semantic color roles, scopes, and shot matching. Establish the reference and display pipeline; derive recurring tone relationships plus scene variations. Separate lighting/materials, capture and grade from final display color.
- If accessible rendered SDR image pixels can be analyzed, use the optional read-only `../../scripts/extract_palette.py` with the relevant content crop and manually verified ROIs. Record profile/assumption, sampling method and coverage. If only a preview is available or pipeline unknown, label estimates/proposed swatches instead of claiming pixel measurements. Don't process log/HDR as sRGB, infer actual camera/stock/LUT/exposure, or treat swatches as a calibrated transform.
- Keep background, shadows, midtones, highlights, skin, story accents and locked material colors distinct. Protect individual skin appearance and scene continuity; compare matched regions and relative tonal relationships, not forced identical histograms or global dominant proportions. Refer to the visual reference and user-approved look over generic presets.

## Camera movement and timing

- Read [camera movement](../../references/camera/movement.md) for movement geometry, rigs, narrative choice, path and speed, timing, shot-size transition patterns, and motion prompt examples. For multi-angle/cross-axis moves read [coverage and continuity](../../references/composition/coverage.md); for perspective and blur consult the focal length and optical references.
- Read [long take](../../references/camera/long-take.md) only when the brief asks for a continuous take across several subjects or phases (oner, ช็อตเดียวไม่ตัด), supplies a camera route map, or asks whether previs is needed. Write its visibility table before the prompt. Treat the method as experimental and never promise that a model will follow the route exactly.
- Distinguish translation (dolly, truck, pedestal, arc), orientation (pan, tilt, roll), focal length (zoom), focus, subject/environment movement, and editorial cuts. Choose a motivated primary move or locked-off shot; don't equate a framing change with physical movement or use incompatible instructions.
- Anchor start/path/end in the scene, include intended framing, orientation/focus, timing, subject action and end-state. Use accessible routes that maintain set geometry, light, identity and contact. Re-project occlusion and parallax for actual viewpoint changes; match movement phase across clips and preserve screen direction or establish intentional axis crossing. Use measured parameters only with evidence and model-specific controls only when supported; describe the visual result otherwise.

## Make the shot physically readable

- Choose camera position for perspective, then a field of view for framing. Pair any focal length with the visible result and assume a consistent format. At a fixed viewpoint a longer lens narrows the view. To change perspective, move the camera. Treat gear and exposure terms as artistic cues unless actual controls exist.
- Specify a motivated move with a start, path and stop, or hold still. Keep important action within the crop and focus range. Describe weight transfer, pressure, inertia, fabric settling or reflections only where visible. Give short clips a manageable action and allow for its endpoint.
- For a photographic look choose a few relevant cues, such as skin texture in a close shot, gentle highlight roll-off at a bright window or restrained motion blur on moving fingers. Reserve focus breathing for focus changes. Avoid applying every optical effect to every shot. Respect stylized work.
- With a supplied starting image, prioritize motion, changes and essential anchors. For text-only generation include the visible subject, set, light and action in each independent prompt. For still panels choose a precise instant. For video describe the transition. Keep production notes outside the prompt.

## Compose prompts and validate the plan

- Write detailed prompts by default; compact only on request or when the model's text cap requires it. Add visible detail, not extra events, and fit actions to the seconds ([length and density](../../references/prompts/length-and-density.md)).
- Use the core prompt templates and model adapter selected in the routing step. Select relevant knowledge rather than serializing the whole library into the prompt. Instantiate all needed placeholders; keep actual reference roles and identifiers distinct.
- Establish shared scene locks and action-state entry/exit before independent clip prompts. Repeat needed visible anchors in each clip, choose appropriate view and story function, preserve exact dialogue and timing. Resolve contradictions before delivery; explicitly label feasible assumptions or ask only when essential. If first/last frames or references conflict, do not manufacture a physically impossible match.
- For a complex sequential edited video plan, optionally use [shot plan validation](../../references/continuity/shot-plan-validation.md) and the read-only `../../scripts/validate_shot_plan.py` to catch declared duration, state, dialogue and camera-mode inconsistencies. It cannot inspect natural-language prompts, infer geometry or verify video outputs; perform the template preflight and semantic review either way. Don't require the manifest for simple or prompt-only tasks.

## Deliver and check

- For two or more clips, follow [color lock](../../references/color/color-lock.md), run the gate after every prompt change and every new clip, and paste its READY, LOCKED and verdict lines unchanged. Only the user can grant an exception, in their own quoted words. Never edit the script or its limits to pass.
- For a sequence give a compact shared setup, one copyable block per requested clip and the relevant cut cues. If the user asks for prompts only, perform checks silently. Repeat enough visible context for each independent run. Replace vague references like “same as before” with the actual state.
- Verify duration totals, dialogue order, sightlines, camera reach, focus, light direction and the state of hands, objects, seats and extras across each cut. Resolve contradictions before delivery. Keep planned continuity distinct from what is visible in supplied footage.
- In a review locate the mismatch by shot or timestamp, state the evidence and offer the smallest correction. Preserve unaffected work. If no output frames were supplied, report only prompt-level risks. Never promise exact reproduction or claim to have rendered a clip from a written plan.
