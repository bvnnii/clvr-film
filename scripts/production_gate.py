#!/usr/bin/env python3
"""Production gate for multi-clip work. It decides which clips may be generated now.

Usage: production_gate.py project.json [--sheet compare.png] [--post]
Format: references/color/color-lock.md

Exit 0 = PASS (READY clips may be generated, or everything is done)
     1 = FAIL (a rule is broken: generate nothing)
     2 = unreadable input
     3 = HOLD (the user must decide: generate nothing)
--post  answers whether editing may start: exit 0 only when every clip is generated, checked and approved.
--board prints every scene and shot on one page, usable before prompts are written.
--sheet writes an image of the first clip beside each other clip, for the user to judge by eye.
Needs Pillow and numpy; ffmpeg and ffprobe for clips. Never changes project files.
PASS means the rules were followed, not that the picture is good.
"""
import argparse
import hashlib
import io
import json
import re
import subprocess
import sys
from pathlib import Path

try:
    import numpy as np
    from PIL import Image, ImageDraw, ImageOps
except ImportError as e:
    print(f"error: {e} (ติดตั้ง Pillow และ numpy ก่อน)", file=sys.stderr)
    sys.exit(2)

# Proposed limits. Change only when the repo owner asks, with new evidence.
MAX_WARMTH_DIFF, MAX_BRIGHTNESS_RATIO = 0.10, 1.25
MAX_EFFECTS, MAX_ATTEMPTS, MIN_SHARED_REGIONS, MIN_REGION = 3, 3, 2, 0.03
SAME_BACKDROP, MAX_SAME_SETUP = 0.08, 3   # share of picture tiles that match; stills per camera position
MAX_EVEN = 1       # words like smoothly and calmly per clip (proposed)
SCENE_CUT = 0.25   # ffmpeg scene score that counts as a cut
MAX_SECONDS = 15   # one generation; clips of the same place that fit together belong in one
ACTIONS = ((5, 1), (10, 2), (15, 4), (30, 6))   # seconds up to -> main actions allowed

COLOR = {"warm": r"warm|golden|gold|amber|orange|tungsten",
         "cool": r"cool|cold|icy|blue|bluish|teal|cyan|silver|silvery"}
SOURCE = {"warm": r"candlelight|candlelit|firelight|golden hour",
          "cool": r"moonlight|moonlit|moonbeams?"}
LIGHT = (r"light|lights|lighting|sunlight|daylight|lantern|lanterns|glow|shadow|shadows|"
         r"highlight|highlights|tone|tones|tint|cast|grade|image|palette|ambience|ambient|rim|haze")
EMPTY = (r"cinematic|masterpiece|8k|4k quality|ultra[- ]?hd|hyper[- ]?realistic|best quality|high quality|award[- ]winning|"
         r"make it realistic")
MUSE_BACKFIRES = r"mannequins?|placeholder|blender|render"   # Meta: these make people look like mannequins
GRADE = (("เกรน", r"\bgrain\b"), ("ความสด", r"saturat|\bmuted\b|\brich colou?r"), ("สีเงา", r"\w shadows?\b"),
         ("สีสว่างสีเดียว", r"only bright accent"), ("ผิว", r"\bskin\b"))   # references/prompts/seedance.md
EFFECTS = {
    "film grain": r"\bgrain\b", "halation": r"halation", "bloom": r"\bbloom\b",
    "chromatic aberration": r"chromatic aberration|optical aberration|color fringing",
    "lens flare": r"\bflares?\b", "focus breathing": r"focus breathing",
    "vignette": r"vignett", "light leak": r"light leaks?", "gate weave": r"gate weave",
    "diffusion filter": r"pro-?mist|diffusion filter|optical diffusion",
    "blown highlights": r"overexpos|blown[- ]out",
}
IDLE = r"(?:just |simply )?(?:stands?|standing|poses?|posing|waits?|looks?|looking|stares?|staring|faces?|facing)\b(?: (?:still|there|quietly|calmly|silently|motionless|at|the|toward|into|camera|lens|viewer))*"
LINEUP = (r"side[- ]by[- ]side|in a (?:line|row)|lined up|shoulder to shoulder|"
          r"(?:facing|faces?|looking (?:at|into)|looks? (?:at|into)|staring (?:at|into)|posing for) the (?:camera|lens)")
POSE = (r"(?:holds?|holding|keeps?) (?:the|her|his|their|that|this) (?:pose|position)|holds? still|(?:stays?|remains?|stands?|standing) "
        r"(?:completely |perfectly )?(?:still|motionless|frozen)|motionless|frozen in place")
STARE = (r"unblinking|without blinking|holds? (?:[\w'-]+ ){0,4}(?:gazes?|stares?|smiles?|expressions?|looks?)\b|"
         r"(?:gazes?|stares?|eyes) (?:hold|held|lock(?:ed|s)?)\b|to the final frame")
FROZEN = f"{POSE}|{STARE}"
PLASTIC = (r"(?:soft(?:ened)?|smooth|clean|flawless|perfect|porcelain|poreless|glowing)(?:[ ,]+(?:clean|smooth|soft|youthful|even))* "
           r"(?:skin|face|complexion)|softened skin texture")
# references/ai-slop.md: words that ask for a mood instead of something the camera can see.
SLOP = {
    "คำชมลอยๆ": r"stunning|breathtaking|mesmeri[sz]ing|gorgeous|beautiful(?:ly)?|majestic|captivating|enchanting|magical|"
               r"otherworldly|ethereal|dreamy|dreamlike|epic|iconic|timeless|flawless(?:ly)?|perfect(?:ly)?|immaculate|"
               r"pristine|visually striking",
    "อารมณ์ที่กล้องไม่เห็น": r"serene(?:ly)?|enigmatic|mysterious(?:ly)?|alluring|seductive(?:ly)?|knowing (?:smile|look)|"
                          r"disarming|piercing (?:eyes|gaze)|intense (?:eyes|gaze|look)|emotional(?:ly)?|"
                          r"(?:quiet|silent|calm) (?:authority|power|confidence|intensity|strength|eyes)",
    "แสงไม่มีต้นทาง": r"(?:dramatic|moody|magical|perfect|studio-quality) light(?:ing)?|volumetric (?:light|lighting|fog|rays)|"
                    r"god rays|(?:ethereal|heavenly|magical) glow",
    "กล้องลอย": r"floating camera|camera floats|drone-like|ultra[- ]smooth|buttery|(?:perfectly|silky) (?:smooth|stable)|"
               r"sweeping (?:camera|shot|move)",
    "หน้าโหล": r"(?:sharp|chiseled|v-shaped|v-line) (?:jaw(?:line)?|chin|face)|pointed chin|almond[- ](?:shaped )?eyes|"
               r"(?:big|large|sparkling|doe) eyes|high nose(?: bridge)?|doll-like|idol-like|model-like|handsome|attractive|"
               r"pretty (?:girl|woman|face|lady)|(?:ideal|delicate|refined) (?:features|face)",
}
HEDGE = (r"soft(?:ly|ened)?|gent(?:le|ly)|subt(?:le|ly)|delicate(?:ly)?|faint(?:ly)?|slight(?:ly)?|mild(?:ly)?|"
         r"quiet(?:ly)?|calm(?:ly)?|slow(?:ly)?|restrained|unhurried")
MAX_HEDGE = 1.0   # softening words per second of clip (proposed)
EVEN = r"smooth(?:ly)?|clean(?:ly)?|calm(?:ly)?|stead(?:y|ily)|even(?:ly)|graceful(?:ly)?|mechanically"
BODY = (r"weight|hips?|knees?|heels?|toes|feet|foot|spine|back|shoulders?|torso|ribs|leans?|leaning|slumps?|crouch(?:es|ed)?|kneels?|"
        r"twists?|recoils?|stumbles?|sits?|sitting|mid-?step|elbows?|bends?|bent|braced?|sways?|lunges?")
BLANK = (r"neutral|blank|expressionless|emotionless|composed|impassive|calm|"
         r"(?:slightly |softly |gently )?parted lips|lips (?:slightly |softly |gently |just )?(?:ap)?part(?:ed)?")
SLOP_CHECKS = ("empty_shot", "camera_drift", "sourceless_light", "anywhere_place",
               "dead_people", "plastic", "morph", "sameness", "stock_face", "dead_cut", "flat_space", "vacuum_sound")
STILL_CHECKS = ("empty_shot", "sourceless_light", "anywhere_place", "dead_people", "plastic", "stock_face", "flat_space")
OWN_PROOF = ("anywhere_place", "plastic", "flat_space", "vacuum_sound")   # the rest is read from other fields
PEOPLE_CHECKS = ("dead_people", "plastic", "stock_face")
SHEET = ("does", "turn", "moves", "seat", "light", "cut")     # scene-design.md, in the order they are decided
SCENES = ("object", "traces", "heard_first", "looks", "two_sides", "watcher", "unsure_hand", "hide_in_sight",
          "let_go")   # references/directing/scene-patterns.md
SIZE_ORDER = dict(ECU=0, CU=1, INSERT=1, MCU=2, MS=3, MWS=4, WS=5, EWS=6)
CUTS = ("action", "look", "sound", "contrast", "answer", "time")   # what the cut hands over
MEDIA = r"@[\w.-]+\.(?:png|jpe?g|webp|mp4|mov|wav|mp3)|@(?:Image|Video|Audio)\d+"
DEPTHS = ("foreground", "midground", "background")
LINKS, ROLES = ("new", "previous", "color_frame"), ("face", "body", "location", "prop", "look", "keyframe")
MENU = json.loads((Path(__file__).resolve().parent.parent / "references" / "catalog.json").read_text(encoding="utf-8"))
VIDEO = {".mp4", ".mov", ".mkv", ".webm", ".m4v"}


def text(value):
    return value.strip() if isinstance(value, str) else ""


def quote(value):
    """The user's own words; punctuation alone is not an approval."""
    return text(value) if re.search(r"\w", text(value)) else ""


def code(prompt):
    return hashlib.sha256(prompt.encode()).hexdigest()[:8]


def clash(prompt, dominant):
    """Light wording that pulls against the dominant tone, ignoring 'no cool light'."""
    found = []
    for side in {"warm": ["cool"], "cool": ["warm"], "neutral": ["warm", "cool"]}.get(dominant, []):
        for pattern in (rf"\b(?:{SOURCE[side]})\b",
                        rf"\b(?:{COLOR[side]})\b(?:[ -]\w+){{0,2}}?[ -](?:{LIGHT})\b",
                        rf"\b(?:{LIGHT})(?:,| is| turns| looks| feels) (?:\w+ )?(?:{COLOR[side]})\b",
                        rf"\b(?:bathed|washed|drenched|soaked) in (?:\w+ ){{0,2}}?(?:{COLOR[side]})\b"):
            found += [m.group(0) for m in re.finditer(pattern, prompt, re.I)
                      if not re.search(r"\b(?:no|not|without|never|avoid)\s+(?:any\s+)?$", prompt[:m.start()], re.I)]
    return sorted(set(found))


def slop_words(prompt):
    return [(kind, m) for kind, pat in SLOP.items()
            for m in sorted({m.lower() for m in re.findall(rf"\b(?:{pat})\b", prompt, re.I)})]


def tone_free(prompt):
    """The prompt without the lines that set the tone; soft and gentle are normal there."""
    return re.sub(r"(?m)^(?:LIGHT|FINAL TONE)\b[^\n]*|\b(?:Look|Grade): [^\n.]*\.", " ", prompt)


def even_words(prompt):
    """Movement with no effort in it, the wording that makes people move like puppets."""
    return [m.lower() for m in re.findall(rf"\b(?:{EVEN})\b", prompt, re.I)]


def tiles(im, side=20):
    """Small patches of a still, flattened and with their own brightness removed."""
    a = np.asarray(im.convert("L").resize((320, 180), Image.BILINEAR), dtype=float)
    a = a.reshape(180 // side, side, 320 // side, side).swapaxes(1, 2).reshape(-1, side * side)
    a = a - a.mean(axis=1, keepdims=True)
    return a, a.std(axis=1)


def same_backdrop(one, two):
    """Share of detailed patches that are the same picture in the same place."""
    (a, sa), (b, sb) = one, two
    rich, both = (sa > 6) | (sb > 6), (sa > 6) & (sb > 6)
    match = (a * b).mean(axis=1) / np.maximum(sa * sb, 1e-6) > 0.9
    return (match & both).sum() / max(rich.sum(), 1)


def slop_in(prompt, seconds=None):
    """Every banned phrase in a prompt, dialogue left out. Used by scripts/slop_check.py."""
    prompt = re.sub(r"\"[^\"]*\"|“[^”]*”", " ", prompt)
    out = [f"{kind}: \"{word}\"" for kind, word in slop_words(prompt)]
    for kind, pat in (("คำลอย", rf"\b(?:{EMPTY})\b"), ("ผิวพลาสติก", PLASTIC), ("สั่งให้คนค้าง", FROZEN),
                      ("ยืนเหมือนหุ่น", LINEUP)):
        out += [f"{kind}: \"{m}\"" for m in sorted({m.group(0).lower() for m in re.finditer(pat, prompt, re.I)})]
    prompt = tone_free(prompt)
    if len(even := even_words(prompt)) > MAX_EVEN:
        out.append(f"เรียบเหมือนเครื่อง: {', '.join(even)}")
    hedges = len(re.findall(rf"\b(?:{HEDGE})\b", prompt, re.I))
    if hedges > max(4, (seconds or 0) * MAX_HEDGE):
        out.append(f"เบาไปหมดทุกอย่าง: คำอย่าง soft, gentle, slow {hedges} คำ")
    return out


def proof_gaps(proof, prompt, keys, people=True):
    """Each check is answered with words that really are in the prompt, a different phrase each time."""
    if not isinstance(proof, dict):
        return ["proof ต้องเป็น object ที่ตอบทีละข้อ"]
    out, used = [], []
    for key in keys:
        words = text(proof.get(key))
        if not people and key in PEOPLE_CHECKS and not words:
            continue
        if len(words.split()) < 3 or words.lower() not in prompt.lower():
            out.append(f"{key}: ต้องคัดวลีจาก prompt อย่างน้อย 3 คำที่แสดงว่าแก้ข้อนี้แล้ว")
        elif words.lower() in used:
            out.append(f"{key}: ใช้วลีซ้ำกับข้ออื่น")
        used.append(words.lower())
    return out


def pick(shot, part):
    """A menu choice, written as "WS" or as {"pick": "WS", "cue": "words used in the prompt"}."""
    value = shot.get(part) if isinstance(shot, dict) else None
    return text(value.get("pick")) if isinstance(value, dict) else text(value)


def shape(sizes):
    """Name the size pattern of a run of shots."""
    n = [SIZE_ORDER[s] for s in sizes if s in SIZE_ORDER]
    if len(n) < 2:
        return "ช็อตเดียว" if n else "-"
    steps = [b - a for a, b in zip(n, n[1:])]
    if not any(steps):
        return "ขนาดเท่ากัน"
    if len(n) > 2 and n[0] == n[-1]:
        return "ไปแล้วกลับ"
    if len(n) > 2 and (all(s < 0 for s in steps) or all(s > 0 for s in steps)):
        return "เข้าใกล้ทีละขั้น" if steps[0] < 0 else "ถอยออก"
    return "กระโดด" if any(abs(s) >= 3 for s in steps) else "ผสม"


def board(data):
    """The whole film on one page, readable before any prompt exists. Notes are for a person, not failures."""
    groups = []
    for clip in data["clips"]:
        key = (text(clip.get("scene")), text(clip.get("design")))
        if not groups or groups[-1][0] != key:
            groups.append((key, []))
        groups[-1][1].append(clip)
    rows, lengths, notes = [], [], []
    for (scene, design), clips in groups:
        shots = [s for c in clips for s in c.get("shots") or [] if isinstance(s, dict)]
        pattern = text(((data.get("designs") or {}).get(design) or {}).get("pattern")) or "ยังไม่เลือก"
        name = shape([pick(s, "size") for s in shots])
        rows.append((pattern, name))
        print(f"{clips[0].get('id')}-{clips[-1].get('id')}  ฉาก {scene or '-'}  แบบซีน {pattern}  แบบช็อต {name}")
        sheet = (data.get("designs") or {}).get(design) or {}
        if isinstance(sheet.get("from"), dict):
            print(f"   จาก {text(sheet['from'].get('scene')) or '-'}: {text(sheet['from'].get('take')) or '-'}")
        for key in SHEET:
            if text(sheet.get(key)):
                print(f"   {key:5} {text(sheet[key])}")
        for n, s in enumerate(shots, 1):
            lengths.append(s.get("seconds") or 0)
            why = text((s.get("cut") or {}).get("why")) if isinstance(s.get("cut"), dict) else ""
            print(f"   {n}. {pick(s, 'size') or '-':6} {s.get('seconds', '-')}s  {text(s.get('reveals')) or '-'}"
                  + (f"  | ตัดมาเพราะ {why}" if why else ""))
    for at in range(len(rows) - 2):
        for i, label in ((0, "แบบซีน"), (1, "แบบช็อต")):
            if len({r[i] for r in rows[at:at + 3]}) == 1 and rows[at][i] not in ("ยังไม่เลือก", "-"):
                notes.append(f"{label} {rows[at][i]} ซ้ำสามซีนติด เริ่มที่ลำดับ {at + 1}")
    if len(lengths) >= 4 and min(lengths) > 0 and np.std(lengths) < 0.2 * np.mean(lengths):
        notes.append(f"ทุกช็อตยาวใกล้กัน เฉลี่ย {np.mean(lengths):.1f} วินาที")
    for note in notes:
        print(f"ดู: {note}")


def run(*cmd):
    return subprocess.run(cmd, capture_output=True, check=True).stdout


def seconds_of(path):
    return float(run("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)))


def frame(path, at):
    png = run("ffmpeg", "-v", "error", "-ss", f"{at:.3f}", "-i", str(path),
              "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-")
    return Image.open(io.BytesIO(png)).convert("RGB")


def shots_of(path, length):
    """[start, end) of every shot, from detected cuts."""
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-vf", f"select='gt(scene,{SCENE_CUT})',showinfo",
                          "-an", "-f", "null", "-"], capture_output=True, text=True, check=True).stderr
    cuts = [0.0, *map(float, re.findall(r"pts_time:([\d.]+)", log)), length]
    return [(a, b) for a, b in zip(cuts, cuts[1:]) if b - a > 0.2]


def color(im):
    im = im.copy()
    im.thumbnail((320, 320))
    rgb = np.asarray(im, dtype=float).reshape(-1, 3).mean(axis=0)
    return (rgb[0] - rgb[2]) / max(rgb.mean(), 1e-6), max(rgb @ [0.2126, 0.7152, 0.0722], 1e-6)


def crop(im, box):
    w, h = im.size
    return im.crop((int(box[0] * w), int(box[1] * h), int(box[2] * w), int(box[3] * h)))


class Gate:
    def __init__(self, data, folder):
        self.data, self.folder, self.clips = data, folder, data["clips"]
        self.fails, self.holds, self.claims, self.states = [], [], [], {}
        self.patches, self.hashes, self.kit, self.plan = {}, {}, "", []
        self.stills, self.cuts, self.undesigned = [], [], []
        self.pictures, self.setups, self.unseen, self.blank = [], {}, False, []

    def look(self, clip):
        """Color rule of this place, or the one for the whole film."""
        looks = self.data.get("looks")
        own = looks.get(text(clip.get("scene"))) if isinstance(looks, dict) else None
        return own if isinstance(own, dict) else self.data

    def first_of(self, clip):
        """The clip that sets the color of this look."""
        return next(c for c in self.clips if self.look(c) is self.look(clip))

    def fail(self, where, rule, message):
        self.fails.append((where, rule, message))

    def claim(self, where, what, words):
        self.claims.append((where, what, words))

    def project(self):
        d = self.data
        for key, ok, need in (
                ("model", bool(text(d.get("model"))), "ชื่อโมเดล"),
                ("can_continue", isinstance(d.get("can_continue"), bool), "true/false จาก adapter ของโมเดล"),
                ("max_chars", "max_chars" in d and (d["max_chars"] is None or type(d["max_chars"]) is int),
                 "ตัวเลข หรือ null ถ้าเอกสารไม่ระบุ")):
            if not ok:
                self.fail("project", 9, f"ขาด {key}: {need}")
        looks = d.get("looks") or {}
        if not isinstance(looks, dict) or not all(isinstance(v, dict) for v in looks.values()):
            raise ValueError("looks ต้องเป็น object ของแต่ละสถานที่")
        places = {text(c.get("scene")) for c in self.clips}
        for name in looks:
            if name not in places:
                self.fail(name, 4, "looks มีสถานที่ที่ไม่มีคลิปไหนใช้: ชื่อต้องตรงกับ scene ของคลิป")
        for where, own in [*looks.items(), *([] if places <= set(looks) else [("project", d)])]:
            self.tone(where, own)
        limit = d.get("max_seconds", MAX_SECONDS)
        for a, b in zip(self.clips, self.clips[1:]):
            both = [c.get("seconds") for c in (a, b)]
            if (text(a.get("scene")) and a.get("scene") == b.get("scene") and all(type(n) in (int, float) for n in both)
                    and type(limit) in (int, float) and sum(both) <= limit
                    and not (text(a.get("output")) or text(b.get("output"))) and len(text(b.get("split_why"))) < 8):
                self.fail(b.get("id"), 4, f"อยู่ที่เดียวกับ {a.get('id')} และรวมกันแค่ {sum(both):g} วินาที: "
                                          "ทำเป็น gen เดียวเพื่อให้โทนตรงกัน หรือใส่เหตุใน split_why")
        self.kit = self.kit_line(d.get("kit"))
        if not isinstance(d.get("lighting"), dict):
            self.fail("project", 5, "ไม่มี lighting: ระบุแหล่งแสงหลักของแต่ละฉาก")
        for name, words in (d.get("locks") or {}).items():
            if len(text(words).split()) < 6:
                self.fail(name, 9, "ข้อความล็อกสั้นเกินไป: ต้องบอกชุดและจุดสังเกต")
        if not isinstance(d.get("references"), list):
            self.fail("project", 3, "ไม่มี references: ใส่ภาพที่ใช้ทุกภาพ หรือ [] ถ้าไม่ใช้")
        for ref in d.get("references") or []:
            name, role = text(ref.get("file")) or "?", ref.get("role")
            dominant = looks.get(ref.get("place"), d).get("dominant")
            if role not in ROLES:
                self.fail(name, 3, f"role ต้องเป็นหนึ่งใน {', '.join(ROLES)}")
            try:
                with Image.open(self.folder / name) as im:
                    warmth = color(ImageOps.exif_transpose(im).convert("RGB"))[0]
            except (OSError, ValueError):
                self.fail(name, 3, "เปิดภาพอ้างอิงไม่ได้")
                continue
            if role in ("location", "look") and (
                    (dominant == "warm" and warmth < 0) or (dominant == "cool" and warmth > 0.10)):
                if quote(ref.get("color_ok")):
                    self.claim(name, "รับสีภาพอ้างอิง", ref["color_ok"])
                else:
                    self.holds.append(f"{name}: warmth {warmth:+.2f} ดูสวนกับโทน {dominant} "
                                      "ให้ปรับสีภาพ หรือให้ user ดูแล้วยืนยัน")

    def tone(self, where, own):
        """One place, one color sentence, chosen by the user."""
        dominant, lock = own.get("dominant"), text(own.get("color_lock"))
        if dominant not in ("warm", "neutral", "cool"):
            self.fail(where, 5, "dominant ต้องเป็น warm, neutral หรือ cool")
        missing = [name for name, pat in GRADE if not re.search(pat, lock, re.I)]
        if missing or not lock.startswith("Grade: "):
            self.fail(where, 4, f"color_lock ต้องเป็นประโยค Grade: ตาม references/prompts/seedance.md ขาด {', '.join(missing) or 'คำว่า Grade:'}")
        if dominant in COLOR and not re.search(rf"\b(?:{COLOR[dominant]})\b", lock, re.I):
            self.fail(where, 5, f"color_lock ไม่มีสีฝั่ง {dominant} ที่ user เลือก")
        if quote(own.get("look_approved")):
            self.claim(where, "เลือกโทน", own["look_approved"])
        else:
            self.fail(where, 4, "ไม่มี look_approved: user ต้องเป็นคนเลือกโทนหลัก")

    def kit_line(self, kit):
        """The one look sentence every prompt must contain: the kit by name, then what it does."""
        kit = kit if isinstance(kit, dict) else {}
        picked = {}
        for part in ("camera", "lens", "filter"):
            menu = MENU[part]["items"]
            if kit.get(part) not in menu:
                self.fail("project", 13, f"kit.{part} ต้องเลือกจากเมนู: {', '.join(menu)}")
                return ""
            picked[part] = menu[kit[part]]
        body, glass = picked["camera"]["format"], picked["lens"]["format"]
        if glass == "S35" and body in ("LF", "FF", "65"):
            self.fail("project", 13, f"{kit['lens']} เป็นเลนส์ S35 ไม่ครอบเซนเซอร์ของ {kit['camera']}")
        cues = [picked[part]["cue"] for part in ("camera", "lens", "filter") if picked[part]["cue"]]
        gear = f"shot on {kit['camera']}, {kit['lens']} lens" + (f", {kit['filter']} filter" if kit["filter"] != "none" else "")
        return f"Look: {'; '.join([gear, *cues])}."

    def shots(self, i, clip, cid):
        """Every planned shot picks from the menu, and its wording is really in the prompt."""
        shots, prompt = clip.get("shots"), text(clip.get("prompt"))
        for part in ("camera", "lens", "filter"):
            for name in MENU[part]["items"]:
                if name not in ("none", (self.data.get("kit") or {}).get(part)) and name.lower() in prompt.lower():
                    self.fail(cid, 13, f"prompt มีอุปกรณ์คนละชุดกับ kit: {name}")
        if self.kit and self.kit not in prompt:
            self.fail(cid, 13, f"ไม่มีประโยคกล้อง-เลนส์ใน prompt: \"{self.kit}\"")
        key = text((self.data.get("lighting") or {}).get(clip.get("scene")))
        if not key or key.lower() not in prompt.lower():
            self.fail(cid, 5, f"prompt ไม่ได้ใช้แหล่งแสงหลักของฉาก {clip.get('scene')}: \"{key or 'ยังไม่ได้ระบุ'}\"")
        if not isinstance(shots, list) or not shots or not all(isinstance(s, dict) for s in shots):
            return self.fail(cid, 13, "ไม่มี shots: ระบุ size, angle, move, rig, light, mm, reveals ของทุกช็อต")
        lengths = [s.get("seconds") for s in shots]
        if not all(type(n) in (int, float) and n > 0 for n in lengths) or \
                type(clip.get("seconds")) in (int, float) and (
                    sum(lengths) > clip["seconds"] + 0.5 or len(shots) > 1 and sum(lengths) < clip["seconds"] - 0.5):
            self.fail(cid, 7, "seconds ของ shots รวมกันไม่เท่าความยาวคลิป (ช็อตเดียวใช้สั้นกว่าคลิปได้ เพื่อเผื่อตัด)")
        for n, shot in enumerate(shots, 1):
            for part in ("size", "angle", "move", "rig", "light"):
                menu, name = MENU[part]["items"], pick(shot, part)
                if isinstance(shot.get(part), str) and name in menu:
                    if not re.search(menu[name], prompt, re.I):
                        self.fail(cid, 13, f"ช็อต {n}: เลือก {name} แต่ prompt ไม่มีคำที่ตรงกัน")
                    continue
                cue = text(shot[part].get("cue")) if isinstance(shot.get(part), dict) else ""
                if name not in menu:
                    self.fail(cid, 13, f"ช็อต {n}: {part} ต้องเลือกจาก {', '.join(menu)}")
                elif not cue or cue.lower() not in prompt.lower():
                    self.fail(cid, 13, f"ช็อต {n}: เลือก {name} แต่ไม่มีคำนี้ใน prompt: \"{cue}\"")
                elif not re.search(menu[name], cue, re.I):
                    self.fail(cid, 13, f"ช็อต {n}: คำว่า \"{cue}\" ไม่ตรงกับ {name}")
            if shot.get("mm") not in MENU["focal_mm"]:
                self.fail(cid, 13, f"ช็อต {n}: mm ต้องเลือกจาก {MENU['focal_mm']}")
            view = text(shot.get("viewpoint"))
            if not view or view.lower() not in prompt.lower():
                self.fail(cid, 13, f"ช็อต {n}: ไม่มี viewpoint ใน prompt ว่ากล้องอยู่ตรงไหนและไกลแค่ไหน")
            self.keyframe(clip, cid, n, shot, prompt)
            cut = shot.get("cut") if isinstance(shot.get("cut"), dict) else {}
            if i or n > 1:
                if cut.get("pick") not in CUTS or len(text(cut.get("why"))) < 8:
                    self.fail(cid, 15, f"slop (คัตตาย) ช็อต {n}: ใส่ cut ว่าต่อจากช็อตก่อนด้วยอะไร ({', '.join(CUTS)}) และ why")
                elif text(cut["why"]) in self.cuts:
                    self.fail(cid, 15, f"slop (คัตตาย) ช็อต {n}: เหตุผลของคัตซ้ำกับช็อตอื่น")
                self.cuts.append(text(cut.get("why")))
            if not text(shot.get("reveals")):
                self.fail(cid, 13, f"ช็อต {n}: ไม่มี reveals ว่าช็อตนี้ให้คนดูเห็นอะไรใหม่")
        self.plan += [(f"{cid}/{n}", *(pick(s, p) for p in ("size", "angle", "move"))) for n, s in enumerate(shots, 1)]

    def keyframe(self, clip, cid, n, shot, prompt):
        """An approved still decides angle, light and blocking; text alone rarely does."""
        name = text(shot.get("keyframe"))
        if not name and text(clip.get("output")):
            return None      # already generated: judged on the clip itself
        if not name:
            return self.stills.append(f"{cid} ช็อต {n}: ยังไม่มี keyframe")
        try:
            with Image.open(self.folder / name) as im:
                self.pictures.append((f"{cid}/{n}", cid, n, shot, tiles(im)))
        except (OSError, ValueError, SyntaxError):
            return self.fail(cid, 14, f"ช็อต {n}: เปิด keyframe ไม่ได้: {name}")
        still = text(shot.get("keyframe_prompt"))
        if not still:
            self.fail(cid, 14, f"ช็อต {n}: ไม่มี keyframe_prompt ภาพที่ user ให้มาเองใส่ user supplied")
        for word in [w for _, w in slop_words(still)] + re.findall(rf"\b(?:{PLASTIC}|{EMPTY})\b", still, re.I):
            self.fail(cid, 15, f"ช็อต {n}: slop ใน keyframe_prompt: \"{word}\"")
        seen = [p for p in (clip.get("staging") or {}).values() if isinstance(p, dict)]
        if still and still != "user supplied" and any(text(p.get("weight")) not in ("", "unseen") for p in seen) \
                and pick(shot, "size") not in ("ECU", "INSERT") and not re.search(rf"\b(?:{BODY})\b", still, re.I):
            self.fail(cid, 14, f"ช็อต {n}: keyframe_prompt ไม่ได้บอกว่าน้ำหนักตัวอยู่ตรงไหน จะได้ท่ายืนของภาพอ้างอิงแทน")
        if not prompt:
            tag = None      # the still is chosen first; the video prompt is written from it
        else:
            tag = next((t for t, f in (clip.get("labels") or {}).items() if f == name), None)
        if prompt and (not tag or tag not in prompt):
            self.fail(cid, 14, f"ช็อต {n}: {name} ไม่ได้แนบใน labels หรือไม่ได้อ้างใน prompt")
        if quote(shot.get("keyframe_ok")):
            self.claim(cid, f"อนุมัติ keyframe ช็อต {n}", shot["keyframe_ok"])
        else:
            self.stills.append(f"{cid} ช็อต {n}: รอ user อนุมัติ {name}")

    def backdrops(self):
        """Two camera positions cannot see the same picture behind the people."""
        for i, (name, cid, n, shot, now) in enumerate(self.pictures):
            twin = next((p for p in self.pictures[:i] if same_backdrop(p[4], now) > SAME_BACKDROP), None)
            if not twin:
                continue
            home = self.setups[name] = self.setups.get(twin[0], twin[0])
            plan = [tuple([pick(s, "size"), pick(s, "angle"), s.get("mm"), text(s.get("viewpoint"))]) for s in (twin[3], shot)]
            if plan[0] != plan[1]:
                self.fail(cid, 14, f"ช็อต {n}: ฉากหลังเป็นภาพเดียวกับ {twin[0]} ทั้งที่แผนบอกคนละมุม "
                                   "ทำภาพฉากเปล่าของมุมนี้ก่อน แล้วค่อยใส่คน")
            elif list(self.setups.values()).count(home) >= MAX_SAME_SETUP:
                self.fail(cid, 14, f"ช็อต {n}: ใช้มุมเดียวกับ {home} เกิน {MAX_SAME_SETUP} ช็อต")

    def variety(self):
        for a, b, c in zip(self.plan, self.plan[1:], self.plan[2:]):
            if a[1:] == b[1:] == c[1:]:
                self.fail(c[0], 13, f"ขนาดภาพ มุม และการเคลื่อนเหมือนกันสามช็อตติด ตั้งแต่ {a[0]}")
        place = {text(c.get("id")): (text(c.get("scene")), text(c.get("design"))) for c in self.clips}
        ends = []                                                  # last move of each scene, not of each clip
        for name, _, _, move in self.plan:
            cid = name.split("/")[0]
            if ends and place.get(ends[-1][0]) == place.get(cid):
                ends.pop()
            ends.append((cid, move))
        for (a, x), (b, y) in zip(ends, ends[1:]):
            if x == y != "Locked-off" and x:
                self.fail(b, 13, f"จบด้วย {y} เหมือน {a} ให้จบคนละแบบ")
        for move in {p[3] for p in self.plan}:
            used = sum(p[3] == move for p in self.plan)
            if len(self.plan) >= 5 and move and move != "Locked-off" and used > len(self.plan) / 2:
                self.fail("project", 13, f"ใช้ {move} {used} จาก {len(self.plan)} ช็อต มากเกินครึ่ง")

    def prompt(self, i, clip, cid, seen):
        d, prompt = self.data, text(clip.get("prompt"))
        own, link = self.look(clip), clip.get("link")
        lock, dominant = text(own.get("color_lock")), own.get("dominant")
        if not prompt:
            return self.fail(cid, 7, "ไม่มี prompt: เขียนจากภาพนิ่งที่ user เลือกแล้ว")
        if not text(clip.get("scene")):
            self.fail(cid, 9, "ไม่มี scene")
        excused = quote(clip.get("look_exception"))
        if excused and i > 1:
            self.claim(cid, "เปลี่ยนโทน", excused)
        else:
            if excused:
                self.fail(cid, 4, "สองคลิปแรกเป็นตัวตั้งโทน ใช้ look_exception ไม่ได้")
            if lock and lock not in prompt:
                self.fail(cid, 4, "ประโยค color_lock ไม่ตรงคำต่อคำ หรือไม่มี")
            elif lock and prompt.find(lock) > len(prompt) / 3:
                self.fail(cid, 4, "ประโยค Grade อยู่ท้ายเกินไป: ย้ายไปบรรทัดแรกๆ ของ prompt")
            key = text((d.get("lighting") or {}).get(clip.get("scene")))
            shots_only = prompt.replace(lock or "\0", " ").replace(key or "\0", " ")
            named = {w.lower() for side in COLOR.values() for w in re.findall(rf"\b(?:{side})\b", lock, re.I)}
            for phrase in clash(shots_only, dominant):
                if named & set(re.findall(r"\w+", phrase.lower())):      # the grade itself names this color
                    continue
                self.fail(cid, 5, f"คำแสงสวนโทน {dominant}: \"{phrase}\"")

        locks, uses = d.get("locks") or {}, clip.get("uses")
        if not isinstance(uses, list):
            self.fail(cid, 9, "ไม่มี uses: ระบุตัวละคร/ฉากที่อยู่ในช็อต หรือ []")
        for name in uses if isinstance(uses, list) else []:
            if not text(locks.get(name)):
                self.fail(cid, 9, f"ไม่มี locks สำหรับ {name}")
            elif text(locks[name]) not in prompt:
                self.fail(cid, 9, f"ข้อความล็อกของ {name} ไม่ตรงคำต่อคำ")
        start, end = clip.get("start"), clip.get("end")
        if not (isinstance(start, dict) and isinstance(end, dict) and start):
            self.fail(cid, 9, "ต้องมี start และ end: สภาพที่ต้องต่อกัน เช่น ฮู้ด ประตู ของในมือ")
        else:
            for name, words in start.items():
                if not text(words) or text(words).lower() not in prompt.lower():
                    self.fail(cid, 9, f"prompt ไม่ได้บอกสภาพเริ่ม {name}: \"{words}\"")
            last = next((c for c in reversed(self.clips[:i]) if c.get("scene") == clip.get("scene")), None)
            for name, words in ((last or {}).get("end") or {}).items():
                if start.get(name) != words:
                    self.fail(cid, 9, f"สภาพไม่ต่อจาก {last.get('id')}: {name} จบที่ \"{words}\" "
                                      f"แต่เริ่มที่ \"{start.get(name, 'ไม่ได้ระบุ')}\"")
        labels = clip.get("labels") if isinstance(clip.get("labels"), dict) else {}
        for tag in sorted(set(re.findall(MEDIA, prompt, re.I)) - set(labels)):
            self.fail(cid, 9, f"อ้าง {tag} แต่ไม่ได้ผูกกับไฟล์ใน labels")
        known = {text(r.get("file")) for r in d.get("references") or []}
        for tag, name in labels.items():
            if Path(text(name)).suffix.lower() in (".png", ".jpg", ".jpeg", ".webp") and name not in known:
                self.fail(cid, 3, f"{tag} = {name} ไม่อยู่ใน references")
        roles = [m.lower() for m in re.findall(rf"({MEDIA}) (?:is|are|shows)\b", prompt, re.I)]
        for tag in sorted({t for t in roles if roles.count(t) > 1}):
            self.fail(cid, 3, f"{tag} ถูกบอกว่าเป็นสองอย่าง: หนึ่งภาพมีหนึ่งหน้าที่ ตรวจว่าแนบผิดไฟล์ไหม")
        for ref in d.get("references") or []:
            for name, words in (ref.get("shows") or {}).items() if ref.get("file") in labels.values() else []:
                if isinstance(start, dict) and name in start and start[name] != words:
                    self.fail(cid, 9, f"{ref['file']} เป็นภาพ \"{words}\" แต่คลิปต้องการ \"{start[name]}\"")

        secs, actions = clip.get("seconds"), clip.get("actions")
        if type(secs) not in (int, float) or secs <= 0 or not isinstance(actions, list) or not actions:
            self.fail(cid, 7, "ต้องมี seconds และ actions (รายการเหตุการณ์หลัก)")
        else:
            room = next((n for top, n in ACTIONS if secs <= top), None)
            if room is None or len(actions) > room:
                self.fail(cid, 7, f"{len(actions)} เหตุการณ์ใน {secs:g} วินาที เกินที่เล่นทัน ({room or 'ไม่เกิน 30 วินาที'})")
        if re.search(r"[\u0E00-\u0E7F]", re.sub(r"\"[^\"]*\"|“[^”]*”", "", prompt)):
            self.fail(cid, 7, "มีภาษาไทยนอกเครื่องหมายคำพูด: prompt ใช้อังกฤษ บทพูดอยู่ในเครื่องหมายคำพูด")
        for word in sorted({m.lower() for m in re.findall(rf"\b(?:{EMPTY})\b", prompt, re.I)}):
            self.fail(cid, 7, f"คำลอย: \"{word}\"")
        if "muse" in text(d.get("model")).lower() and (bad := re.search(rf"\b(?:{MUSE_BACKFIRES})\b", prompt, re.I)):
            self.fail(cid, 7, f"Muse ทำให้คนเหมือนหุ่นโชว์เมื่อเจอคำว่า \"{bad.group(0)}\" ลบออก")
        for hole in re.findall(r"\[[^\]\n]+\]", prompt):
            if not re.fullmatch(r"\[(?:Image|Video|Audio) ?\d+\]", hole, re.I):
                self.fail(cid, 7, f"ยังไม่ได้เติมช่อง {hole}")
        bare = re.sub(r"\"[^\"]*\"|“[^”]*”", " ", prompt)
        for fixed in (lock, self.kit):
            bare = bare.replace(fixed, " ") if fixed else bare
        for kind, word in slop_words(bare):
            self.fail(cid, 15, f"slop ({kind}): \"{word}\" เขียนสิ่งที่กล้องเห็นแทน")
        bare = tone_free(bare)
        if len(even := even_words(bare)) > MAX_EVEN:
            self.fail(cid, 12, f"ขยับเรียบเหมือนเครื่อง: {', '.join(even)} เกิน {MAX_EVEN} คำ บอกแรงหรือจุดสะดุดแทน")
        hedges = len(re.findall(rf"\b(?:{HEDGE})\b", bare, re.I))
        if type(secs) in (int, float) and secs > 0 and hedges > max(4, secs * MAX_HEDGE):
            self.fail(cid, 15, f"slop (เบาไปหมดทุกอย่าง): คำอย่าง soft, gentle, slow {hedges} คำใน {secs:g} วินาที")
        people = bool(clip.get("staging"))
        for gap in proof_gaps(clip.get("prompt_slop") or {}, prompt, OWN_PROOF, people):
            self.fail(cid, 16, f"prompt-slop-check ยังไม่ครบ: {gap}")
        cap = d.get("max_chars")
        if type(cap) is int and len(prompt) > cap:
            self.fail(cid, 7, f"ยาว {len(prompt)} ตัวอักษร เกิน {cap}")
        effects = [name for name, pat in EFFECTS.items() if re.search(pat, prompt, re.I)]
        if len(effects) > MAX_EFFECTS:
            self.fail(cid, 8, f"ตำหนิภาพ {len(effects)} อย่าง เกิน {MAX_EFFECTS}: {', '.join(effects)}")
        for m in sorted({m.group(0).lower() for m in re.finditer(PLASTIC, prompt, re.I)}):
            self.fail(cid, 8, f"สั่งให้ผิวเรียบเป็นพลาสติก: \"{m}\"")
        for m in sorted({m.group(0).lower() for m in re.finditer(STARE if self.calm(clip) else FROZEN, prompt, re.I)}):
            self.fail(cid, 12, f"สั่งให้คนค้าง: \"{m}\"")
        if re.search(r"\b(?:screen|frame)[- ](?:left|right)\b", prompt, re.I):
            self.fail(cid, 6, "บอกตำแหน่งเป็นซ้าย/ขวาของจอ")

        if link not in LINKS:
            self.fail(cid, 9, f"link ต้องเป็นหนึ่งใน {', '.join(LINKS)}")
        elif link == "previous":
            if d.get("can_continue") is False:
                self.fail(cid, 9, "โมเดลนี้ต่อคลิปไม่ได้ ใช้ color_frame")
            if clip.get("from") not in seen:
                self.fail(cid, 9, "from ต้องเป็น id ของคลิปที่มาก่อน")
            if "muse" in text(d.get("model")).lower() and re.search(r"copy the audio from", prompt, re.I):
                self.fail(cid, 9, "Muse: previous_video ใช้กับคำสั่งคัดลอกเสียงไม่ได้")
        elif link == "color_frame":
            if "color reference only" not in prompt.lower():
                self.fail(cid, 9, "ใช้เฟรมล็อกสี แต่ prompt ไม่ได้บอก \"color reference only\"")
            if i and d.get("can_continue") is True and clip.get("scene") == self.clips[i - 1].get("scene"):
                self.fail(cid, 9, "ฉากเดียวกับคลิปก่อนและโมเดลต่อคลิปได้ ต้องใช้ previous")
        elif i:
            self.fail(cid, 9, "คลิปหลังคลิปแรกต้องใช้ previous หรือ color_frame")

    @staticmethod
    def calm(clip):
        """Someone may stand still when there is a reason and something else in the frame keeps moving."""
        still = clip.get("still") if isinstance(clip.get("still"), dict) else {}
        moves = text(still.get("moves"))
        return len(text(still.get("why"))) >= 8 and len(moves.split()) >= 3 and \
            moves.lower() in text(clip.get("prompt")).lower()

    def design(self, clip, cid):
        """The user picks the scene idea and its shot sheet before anyone writes a prompt."""
        if text(clip.get("output")):
            return
        chosen = (self.data.get("designs") or {}).get(text(clip.get("design")))
        chosen = chosen if isinstance(chosen, dict) else {}
        pattern = text(chosen.get("pattern"))
        if pattern and pattern not in SCENES and not re.match(r"custom: *\S.{7,}", pattern):
            self.fail(cid, 12, f"แบบซีนต้องเป็น {', '.join(SCENES)} หรือ \"custom: เหตุผล\"")
        real = chosen.get("from") if isinstance(chosen.get("from"), dict) else {}
        source = text(real.get("source"))
        found = re.match(r"https?://[^\s/]+\.[^\s/]+/\S", source) or source and (self.folder / source).is_file()
        blank = [f"from.{k}" for k in ("scene", "take") if len(text(real.get(k))) < 8] + ([] if found else ["from.source"]) + \
            [k for k in SHEET if len(text(chosen.get(k))) < 8]
        if not pattern or blank:
            self.blank.append(f"{cid} ({text(clip.get('design')) or 'ไม่มี design'}): {', '.join(blank) or 'pattern'}")
        master = self.data.get("storyboard") if isinstance(self.data.get("storyboard"), dict) else {}
        try:
            with Image.open(self.folder / text(master.get("file"))) as im:
                im.verify()
        except (OSError, ValueError, SyntaxError):
            self.unseen = True
        if self.unseen or blank or not pattern or not quote(master.get("ok")):
            self.undesigned.append(cid)
        else:
            self.claim(cid, "เลือกจาก master storyboard", master["ok"])

    def staging(self, clip, cid):
        people, prompt = clip.get("staging"), text(clip.get("prompt")).lower()
        if not isinstance(people, dict) or not all(isinstance(p, dict) for p in people.values()):
            return self.fail(cid, 12, "ไม่มี staging: ทุกคนต้องมี depth, facing, doing หรือ {} ถ้าไม่มีคน")
        for name, p in people.items():
            if p.get("depth") not in DEPTHS:
                self.fail(cid, 12, f"{name}: depth ต้องเป็น {', '.join(DEPTHS)}")
            for key in ("facing", "doing"):
                if not text(p.get(key)) or text(p[key]).lower() not in prompt:
                    self.fail(cid, 12, f"{name}: {key} ว่าง หรือไม่ได้อยู่ใน prompt")
            weight, face = text(p.get("weight")).lower(), text(p.get("face")).lower()
            if weight != "unseen" and (not weight or weight not in prompt or not re.search(rf"\b(?:{BODY})\b", weight)):
                self.fail(cid, 12, f"{name}: weight ต้องบอกว่าน้ำหนักตัวอยู่ตรงไหน และอยู่ใน prompt (ไม่เห็นตัวใส่ unseen)")
            if face and face not in prompt:
                self.fail(cid, 12, f"{name}: face ไม่ได้อยู่ใน prompt")
            elif face and re.search(rf"\b(?:{BLANK})\b", face):
                self.fail(cid, 12, f"{name}: \"{p['face']}\" คือหน้าว่าง ลบออก แล้วให้ร่างกายพาไป")
            elif face and weight in prompt and prompt.index(face) < prompt.index(weight):
                self.fail(cid, 12, f"{name}: สั่งหน้าก่อนร่างกาย ให้ร่างกายขยับก่อน แล้วหน้าตามทีหลัง")
            if not text(p.get("wants")):
                self.fail(cid, 12, f"{name}: ไม่มี wants ว่าต้องการอะไรในช็อตนี้")
            if re.fullmatch(IDLE, text(p.get("doing")), re.I) and not self.calm(clip):
                self.fail(cid, 12, f"{name}: \"{p['doing']}\" คือยืนเฉย ต้องมีสิ่งที่กำลังทำ")
        marks, locks = self.data.get("marks") or {}, self.data.get("locks") or {}
        for name in people:
            mark = text(marks.get(name))
            if name in locks and (len(mark.split()) < 2 or mark.lower() not in text(locks[name]).lower()):
                self.fail(cid, 15, f"slop (หน้าโหล): {name} ไม่มี marks จุดจำเฉพาะตัวที่อยู่ใน locks")
            elif mark and [text(m).lower() for m in marks.values()].count(mark.lower()) > 1:
                self.fail(cid, 15, f"slop (หน้าโหล): จุดจำของ {name} ซ้ำกับตัวละครอื่น")
        turn = text(clip.get("turn"))
        if people and (not turn or turn.lower() not in prompt):
            self.fail(cid, 12, "ไม่มี turn หรือไม่ได้อยู่ใน prompt: ช็อตที่มีคนต้องมีบางอย่างเปลี่ยน")
        tail = text(clip.get("tail"))
        if people and (not tail or tail.lower() not in prompt):
            self.fail(cid, 12, "ไม่มี tail หรือไม่ได้อยู่ใน prompt: ระบุสิ่งที่ยังขยับในวินาทีสุดท้าย")
        if turn and turn.lower() in {text(p.get("doing")).lower() for p in people.values()}:
            self.fail(cid, 12, "turn ซ้ำกับ doing: ต้องเป็นสิ่งที่เปลี่ยนไปจากเดิม")
        if quote(clip.get("lineup_ok")):
            return self.claim(cid, "ให้ยืนเรียงแถว", clip["lineup_ok"])
        for m in sorted({m.group(0).lower() for m in re.finditer(LINEUP, prompt, re.I)}):
            self.fail(cid, 12, f"คำที่ทำให้ยืนเหมือนหุ่น: \"{m}\"")
        if len(people) > 1:
            for key, label in (("facing", "หันทางเดียวกัน"), ("doing", "ทำอย่างเดียวกัน"), ("face", "ทำหน้าเดียวกัน")):
                same = {text(p.get(key)).lower() for p in people.values()}
                if len(same) == 1 and same != {""} and (key != "facing" or len({p.get("depth") for p in people.values()}) == 1):
                    self.fail(cid, 12, f"ทุกคน{label}" + ("และอยู่ความลึกเดียวกัน" if key == "facing" else ""))

    def output(self, clip, cid):
        """State of a generated clip: 'ok' or 'wait'. A bad clip is a FAIL, which stops the line."""
        path, before = self.folder / clip["output"], len(self.fails)
        if type(clip.get("attempts")) is not int or clip["attempts"] < 1:
            self.fail(cid, 11, "มี output แต่ไม่ได้จด attempts")
        review = clip.get("slop") if isinstance(clip.get("slop"), dict) else {}
        notes = [text((review.get(k) or {}).get("saw")) if isinstance(review.get(k), dict) else "" for k in SLOP_CHECKS]
        for key, saw in zip(SLOP_CHECKS, notes):
            if len(saw) < 8 or not isinstance(review[key].get("found"), bool):
                self.fail(cid, 17, f"video-slop-check ยังไม่ได้ตอบข้อ {key}: ใส่ found และ saw ว่าเห็นอะไร วินาทีไหน")
            elif review[key]["found"]:
                self.fail(cid, 15, f"คลิปเป็น slop ข้อ {key}: {saw}")
        if all(notes) and len(set(notes)) < len(notes):
            self.fail(cid, 15, "คำตอบเช็ก slop ซ้ำกัน ต้องดูคลิปแล้วตอบทีละข้อ")
        if clip.get("made_from") != code(text(clip.get("prompt"))):
            self.fail(cid, 11, "made_from ไม่ตรงกับ prompt: prompt ถูกแก้หลัง gen หรือไม่ได้จดรหัส")
        try:
            if path.suffix.lower() not in VIDEO:
                raise ValueError
            digest, length = hashlib.sha256(path.read_bytes()).hexdigest(), seconds_of(path)
            self.patches[cid] = []
            samples, found = clip.get("samples") or [], shots_of(path, length)
            planned = clip.get("shots") if isinstance(clip.get("shots"), list) else []
            if len(found) != len(planned):
                self.fail(cid, 13, f"คลิปมี {len(found)} ช็อต แต่สั่ง {len(planned)}")
            for n, (a, b) in enumerate(found):
                sample = next((s for s in samples if a <= s["at"] < b), None)
                if sample is None:
                    self.fail(cid, 4, f"ช็อต {a:.1f}-{b:.1f} วินาที ไม่มี samples: ต้องตรวจทุกช็อต")
                    continue
                want = {p: pick(planned[n], p) for p in ("size", "angle", "move")} if n < len(planned) else {}
                off = [f"{p} สั่ง {v} ได้ {(sample.get('seen') or {}).get(p, 'ยังไม่ได้จด')}"
                       for p, v in want.items() if (sample.get("seen") or {}).get(p) != v]
                if off and not quote(clip.get("camera_waiver")):
                    self.fail(cid, 13, f"ช็อตที่ {sample['at']:g} วินาที ไม่ตรงแผน: {', '.join(off)}")
                im, got = frame(path, sample["at"]), {}
                for name, box in sample.get("regions", {}).items():
                    if len(box) != 4 or not all(0 <= v <= 1 for v in box) or \
                            min(box[2] - box[0], box[3] - box[1]) < MIN_REGION:
                        self.fail(cid, 4, f"regions \"{name}\" ต้องเป็น [x0, y0, x1, y1] แบบสัดส่วน 0-1")
                    else:
                        got[name] = color(crop(im, box))
                self.patches[cid].append((sample["at"], got))
        except (OSError, ValueError, TypeError, KeyError, AttributeError, subprocess.CalledProcessError):
            self.fail(cid, 11, f"อ่านคลิปหรือ samples ไม่ได้: {clip['output']}")
            return "wait"
        times = [int(m) * 60 + float(s) for saw in notes for m, s in re.findall(r"(\d\d):(\d\d(?:\.\d+)?)", saw)]
        if all(notes) and not all(re.search(r"\d\d:\d\d", saw) for saw in notes):
            self.fail(cid, 17, "video-slop-check: saw ทุกข้อต้องมีเวลาแบบ 00:03")
        for a, b in found:
            if all(notes) and not any(a <= t <= b for t in times):
                self.fail(cid, 17, f"video-slop-check: ไม่มีข้อไหนพูดถึงช็อต {a:.1f}-{b:.1f} วินาที")
        if any(t > length for t in times):
            self.fail(cid, 17, f"video-slop-check: อ้างเวลาที่เกินคลิป ({length:.1f} วินาที)")
        if digest in self.hashes:
            self.fail(cid, 11, f"เป็นไฟล์เดียวกับ {self.hashes[digest]}")
        self.hashes[digest] = cid
        if type(clip.get("seconds")) in (int, float) and abs(length - clip["seconds"]) > 1:
            self.fail(cid, 11, f"ยาวจริง {length:.1f} วินาที แต่สั่ง {clip['seconds']:g}")
        first = text(self.first_of(clip).get("id"))
        if cid != first and not quote(clip.get("look_exception")):
            self.compare(clip, cid, first)
        elif cid == first and len({n for _, got in self.patches[cid] for n in got}) < MIN_SHARED_REGIONS:
            self.fail(cid, 4, f"คลิปแรกของโทนนี้ต้องมี regions อย่างน้อย {MIN_SHARED_REGIONS} จุด เช่น ผิวและชุด")
        if quote(clip.get("camera_waiver")):
            self.claim(cid, "รับกล้องที่ไม่ตรงแผน", clip["camera_waiver"])
        if len(self.fails) > before:
            return "wait"
        if not quote(clip.get("approved")):
            self.holds.append(f"{cid}: รอ user ดูคลิปและอนุมัติ")
            return "wait"
        self.claim(cid, "อนุมัติคลิป", clip["approved"])
        return "wait" if any(h.startswith(f"{cid}:") for h in self.holds) else "ok"

    def compare(self, clip, cid, first):
        base = {}
        for _, got in self.patches.get(first, []):
            for name, value in got.items():
                base.setdefault(name, value)
        if quote(clip.get("color_waiver")):
            return self.claim(cid, "ดูสีแล้วรับได้", clip["color_waiver"])
        for at, mine in self.patches[cid]:
            shared, off = sorted(set(base) & set(mine)), []
            for name in shared:
                warmth, ratio = mine[name][0] - base[name][0], mine[name][1] / base[name][1]
                if abs(warmth) > MAX_WARMTH_DIFF or max(ratio, 1 / ratio) > MAX_BRIGHTNESS_RATIO:
                    off.append(f"{name} (warmth {warmth:+.2f}, สว่าง {ratio:.2f} เท่า)")
            if len(shared) < MIN_SHARED_REGIONS:
                self.holds.append(f"{cid}: ช็อตที่ {at:g} วินาที เทียบกับ {first} ได้แค่ {len(shared)} จุด ให้ user เทียบด้วยตา")
            elif len(off) == len(shared):
                self.fail(cid, 4, f"ช็อตที่ {at:g} วินาที สีไม่ตรง {first} ทุกจุด: {', '.join(off)}")
            elif off:
                self.holds.append(f"{cid}: ช็อตที่ {at:g} วินาที สีต่างบางจุด {', '.join(off)} ให้ user เทียบด้วยตา")
        if any(w == cid and r == 4 for w, r, _ in self.fails) and type(clip.get("attempts")) is int \
                and clip["attempts"] >= MAX_ATTEMPTS:
            self.fail(cid, 11, f"พลาดครบ {clip['attempts']} ครั้ง: หยุด gen ซ้ำ ทดสอบสมมติฐานหรือเกรดสีแทน")

    def run(self):
        self.project()
        seen = []
        for i, clip in enumerate(self.clips):
            cid = text(clip.get("id")) or f"clip-{i + 1}"
            if not text(clip.get("id")) or cid in seen:
                self.fail(cid, 9, "id ว่างหรือซ้ำ")
            self.design(clip, cid)
            if not text(clip.get("prompt")) and not text(clip.get("output")):
                waiting = len(self.stills)
                for n, shot in enumerate(clip.get("shots") or [], 1):
                    if isinstance(shot, dict):
                        self.keyframe(clip, cid, n, shot, "")
                if cid in self.undesigned or len(self.stills) > waiting:
                    seen.append(cid)
                    continue
            self.prompt(i, clip, cid, seen)
            self.staging(clip, cid)
            self.shots(i, clip, cid)
            seen.append(cid)
        self.variety()
        self.backdrops()
        for clip, cid in zip(self.clips, seen):
            self.states[cid] = self.output(clip, cid) if text(clip.get("output")) else "todo"
        for i, (clip, cid) in enumerate(zip(self.clips, seen)):
            opened = all(self.states[c] == "ok" for c in seen[:min(i, 2)])
            opened = opened and cid not in self.undesigned and not any(s.startswith(f"{cid} ") for s in self.stills)
            lead = text(self.first_of(clip).get("id"))
            opened = opened and (lead == cid or self.states.get(lead) == "ok")
            if clip.get("link") == "previous":
                opened = opened and self.states.get(clip.get("from")) == "ok"
            if self.states[cid] == "todo":
                self.states[cid] = "ready" if opened else "locked"
            elif not opened and not self.fails and self.states[cid] == "ok":
                self.fail(cid, 11, "gen ไปก่อนด่านเปิด: คลิปก่อนหน้ายังไม่ผ่าน")

    def sheet(self, target):
        tiles = []
        for clip in self.clips:
            for s in (clip.get("samples") or []) if text(clip.get("output")) else []:
                im = frame(self.folder / clip["output"], s["at"])
                draw = ImageDraw.Draw(im)
                for b in s.get("regions", {}).values():
                    draw.rectangle([b[0] * im.width, b[1] * im.height, b[2] * im.width, b[3] * im.height],
                                   outline="white", width=max(2, im.width // 300))
                im.thumbnail((640, 640))
                tile = Image.new("RGB", (im.width, im.height + 28), "black")
                tile.paste(im, (0, 28))
                ImageDraw.Draw(tile).text((8, 8), f"{clip['id']}  {s['at']:g}s", fill="white")
                tiles.append(tile)
        if not tiles:
            raise ValueError("ยังไม่มีคลิปที่มี samples ให้เทียบ")
        w, h = max(t.width for t in tiles), max(t.height for t in tiles)
        page = Image.new("RGB", (w * 2, h * ((len(tiles) + 1) // 2)), (40, 40, 40))
        for i, tile in enumerate(tiles):
            page.paste(tile, (w * (i % 2), h * (i // 2)))
        page.save(target)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("project", type=Path)
    ap.add_argument("--sheet", type=Path)
    ap.add_argument("--post", action="store_true", help="may this project go to editing?")
    ap.add_argument("--board", action="store_true", help="print the whole film as scenes and shots; checks nothing")
    args = ap.parse_args()
    try:
        raw = args.project.read_bytes()
        data = json.loads(raw)
        if not isinstance(data, dict) or not isinstance(data.get("clips"), list) or not data["clips"]:
            raise ValueError("ต้องมี clips อย่างน้อย 1 คลิป")
        if not all(isinstance(x, dict) for x in [*data["clips"], *(data.get("references") or [])]):
            raise ValueError("clips และ references ต้องเป็นรายการของ object")
        if not isinstance(data.get("locks") or {}, dict):
            raise ValueError("locks ต้องเป็น object")
        if args.board:
            board(data)
            return 0
        gate = Gate(data, args.project.resolve().parent)
        gate.run()
        if args.sheet:
            gate.sheet(args.sheet)
    except (OSError, ValueError, TypeError, KeyError, subprocess.CalledProcessError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    group = {s: [c for c, v in gate.states.items() if v == s] for s in ("ok", "wait", "ready", "locked")}
    if gate.fails or gate.holds:
        group["locked"], group["ready"] = group["ready"] + group["locked"], []
    for where, rule, message in gate.fails:
        print(f"FAIL  {where}  กฎ {rule}  {message}")
    for reason in gate.holds:
        print(f"HOLD  {reason}")
    if gate.claims:
        print("AI อ้างว่า user พูดไว้ (user ตรวจได้):")
        for where, what, words in gate.claims:
            print(f"  {where}  {what}: \"{words}\"")
    codes = {text(c.get("id")): code(text(c.get("prompt"))) for c in data["clips"]}
    if gate.undesigned:
        print(f"DESIGN ที่ยังขาด: {', '.join(gate.undesigned)}")
    if gate.stills:
        print("KEYFRAME ที่ยังขาด:")
        for still in gate.stills:
            print(f"  {still}")
    print(f"READY: {', '.join(f'{c} (made_from {codes[c]})' for c in group['ready']) or '-'}")
    print(f"LOCKED: {', '.join(group['locked']) or '-'}")
    waiting = bool(gate.holds) or not group["ready"] and len(group["ok"]) < len(gate.states)
    verdict, exit_code = ("FAIL", 1) if gate.fails else ("HOLD", 3) if waiting else ("PASS", 0)
    if gate.blank:
        step = (f"เปิดดูซีนจริงที่เป็นแบบ แล้วกรอกใบออกแบบซีนตาม references/directing/scene-design.md ขาด {gate.blank[0]} "
                "ห้ามเขียน prompt ก่อน")
    elif gate.unseen:
        step = "ทำ master storyboard แผ่นเดียวเห็นทั้งเรื่อง ใส่ใน storyboard.file แล้วส่งให้ user ดู ห้ามเขียน prompt วิดีโอก่อน"
    elif gate.undesigned:
        step = "ให้ user ดู master storyboard แล้วเลือก ใส่คำพูดจริงใน storyboard.ok และแบบซีนใน designs ห้ามเขียน prompt วิดีโอก่อน"
    elif gate.fails:
        step = f"แก้ {gate.fails[0][0]} กฎ {gate.fails[0][1]} ก่อน แล้วรันใหม่ ห้าม gen และห้ามส่ง prompt"
    elif gate.holds:
        step = "ถาม user เรื่องในบรรทัด HOLD แล้วรอคำตอบ"
    elif group["ready"]:
        step = f"gen {group['ready'][0]} 3 takes ด้วย prompt เดิม เลือกตัวที่ดีสุด ใส่ output, attempts, made_from, samples, slop แล้วรันใหม่"
    elif gate.stills:
        step = f"ทำ {gate.stills[0].split(': ')[0]} เป็นภาพนิ่ง 3-5 แบบ ให้ user เลือก ใส่ keyframe, keyframe_prompt, keyframe_ok แล้วรันใหม่"
    else:
        step = "ครบทุกคลิป" + (" เริ่มตัดต่อได้" if args.post else " รันอีกครั้งด้วย --post ก่อนตัดต่อ")
    if args.post:
        left = [c for c, v in gate.states.items() if v != "ok"]
        cleared = not left and verdict == "PASS"
        verdict, exit_code = ("PASS", 0) if cleared else (verdict, exit_code) if exit_code else ("HOLD", 3)
        print("POST: CLEAR" if cleared else f"POST: BLOCKED ห้ามตัดต่อ ค้างที่ {', '.join(left) or 'ข้อผิดกฎด้านบน'}")
    print(f"NEXT: {step}")
    stamp = hashlib.sha256(raw + Path(__file__).read_bytes()).hexdigest()[:8]
    print(f"{verdict} [{stamp}] {len(gate.states)} คลิป | อนุมัติ {len(group['ok'])} | "
          f"gen ได้ {len(group['ready'])} | ล็อก {len(group['locked'])} | ผิดกฎ {len(gate.fails)}")
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
