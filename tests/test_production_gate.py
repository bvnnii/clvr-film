"""Behaviour tests for scripts/production_gate.py. Run: python3 tests/test_production_gate.py
Needs Pillow, numpy, ffmpeg. Footage is a generated scene, so this proves the gate's decisions,
not that the color limits suit real clips."""
import copy
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np
from PIL import Image

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "production_gate.py"
LOCK = ("Grade: coarse film grain, desaturated colour, deep green shadows, warm amber from the iron lanterns as the only bright accent, "
        "amber lantern bokeh, natural skin texture.")
KIT = ("Look: shot on ARRI ALEXA 35, Cooke S4/i S35 lens; gentle highlight roll-off with readable tonal detail in the shadows; "
       "natural facial detail and gentle tonal transitions.")
MALI = "Mali wears an ivory silk dress and a small jade hairpin."
SKIN, DRESS, WALL = (150, 110, 85), (170, 155, 125), (70, 52, 38)


def video(path, sky, gain=(1, 1, 1), size=(320, 180), seconds=8):
    """Skin, dress and wall patches stay put; the rest of the frame changes with the shot."""
    a = np.zeros((size[1], size[0], 3)) + sky
    a[40:80, 40:80], a[80:140, 40:80], a[40:140, 200:280] = SKIN, DRESS, WALL
    a = a * np.array(gain) + np.random.default_rng(0).normal(0, 4, a.shape)
    still = path.with_suffix(".png")
    Image.fromarray(a.clip(0, 255).astype("uint8")).save(still)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", still, "-t", str(seconds),
                    "-r", "24", "-pix_fmt", "yuv420p", path], check=True)


REGIONS = {"skin": [.15, .25, .23, .42], "dress": [.15, .50, .23, .75], "wall": [.65, .25, .85, .75]}
STATE = {"hood": "hood down", "gate": "gate closed"}
SAMPLES = [dict(at=1, regions=REGIONS)]


CLEAN = {k: dict(found=False, saw=f"00:02 checked {k} on the clip") for k in (
    "empty_shot", "camera_drift", "sourceless_light", "anywhere_place", "dead_people", "plastic", "morph", "sameness",
    "stock_face", "dead_cut", "flat_space", "vacuum_sound")}


PROOF = dict(empty_shot="until her hand stops", camera_drift="eases to a stop", sourceless_light="light comes from the iron lanterns",
             anywhere_place="three steps below the gate", dead_people="trails a hand on the rail", plastic="ivory silk dress",
             morph="hood down, gate closed", sameness="her sleeve still swaying", stock_face="a small jade hairpin",
             dead_cut="turned toward the gate she", flat_space="a wet rail in the foreground", vacuum_sound="her heel scrapes stone")
SLOP_CHECK = SCRIPT.parent / "slop_check.py"


SHEET = {"from": {"scene": "Panic in the Streets, first scene", "source": "https://www.davidbordwell.net/blog/?p=32808",
                  "take": "one body hides another until he steps aside"},
         "does": "she hurries the guest inside", "turn": "starts as a welcome, ends caught", "moves": "from the gate bar to half a step back",
         "seat": "beside the guest, outside the gate", "light": "gate lantern on her, the other in the dark", "cut": "none, we learn it with her"}


class GateTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.dir = Path(cls.tmp.name)
        video(cls.dir / "a.mp4", (200, 130, 60))                     # lantern fills the frame
        video(cls.dir / "b.mp4", (12, 14, 30))                       # dark sky, same grade
        video(cls.dir / "c.mp4", (14, 13, 28))
        video(cls.dir / "cold.mp4", (12, 14, 30), (.5, .6, .7))      # regraded cooler and darker
        video(cls.dir / "short.mp4", (12, 14, 30), seconds=3)
        video(cls.dir / "bright.mp4", (230, 220, 210), seconds=4)
        video(cls.dir / "cold4.mp4", (12, 14, 30), (.5, .6, .7), seconds=4)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", cls.dir / "bright.mp4", "-i", cls.dir / "cold4.mp4",
                        "-filter_complex", "[0:v][1:v]concat=n=2:v=1", cls.dir / "twoshots.mp4"], check=True)
        Image.new("RGB", (64, 64), (120, 90, 60)).save(cls.dir / "garden.png")
        Image.new("RGB", (64, 64), (90, 70, 50)).save(cls.dir / "key.png")
        Image.new("RGB", (64, 64), (60, 80, 120)).save(cls.dir / "blue.png")

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def setUp(self):
        def shot(size, words, move, how):
            return dict(seconds=8, mm=50, reveals="ใครอยู่หลังประตู", viewpoint="three steps below the gate",
                        cut=dict(pick="look", why=f"เธอมองไปที่ประตู แล้วตัดไป {size}"),
                        keyframe="key.png", keyframe_ok="เอาภาพนี้",
                        keyframe_prompt="Film still. Mali works the latch, jaw set, weight on her front knee, one lantern on her hands.",
                        size=dict(pick=size, cue=words), angle=dict(pick="eye", cue="eye-level"),
                        move=dict(pick=move, cue=how), rig=dict(pick="Dolly", cue="eases to a stop"),
                        light=dict(pick="Practical", cue="iron lanterns beside the gate"))

        looks = {"S01": ("WS", "wide shot", "Truck", "slides sideways"), "S02": ("MCU", "medium close-up", "Dolly in", "pushes in"),
                 "S03": ("MS", "medium shot", "Pan", "pans"), "S05": ("WS", "wide shot", "Dolly out", "pulls back")}

        def clip(cid, scene, link, extra, **more):
            size, words, move, how = looks[cid]
            return dict(id=cid, scene=scene, link=link, uses=["MALI"], seconds=8, actions=["one"], prompt_slop=dict(PROOF), design="D1",
                        staging={"MALI": dict(depth="midground", facing="toward the gate", doing="trails a hand on the rail",
                                              face="her jaw tightens", weight="her weight on the back heel",
                                              wants="เข้าไปก่อนมีคนเห็น")}, turn="her hand stops", tail="her sleeve still swaying",
                        start=dict(STATE), end=dict(STATE),
                        shots=[shot(size, words, move, how)], labels={"@Image1": "key.png"},
                        prompt=f"{LOCK} {KIT} {MALI} Opens on @Image1. An eye-level {words} from three steps below the gate; the camera {how} and eases to a stop. "
                               f"Light comes from the iron lanterns beside the gate. Hood down, gate closed. Turned toward the gate she trails a hand on the rail, her weight on the back heel, until her hand stops and her jaw tightens, her sleeve still swaying. A wet rail in the foreground is out of focus; her heel scrapes stone. {extra}", **more)
        self.p = dict(
            model="muse-video-2.0", can_continue=True, max_chars=10000, dominant="warm",
            look_approved="เอาโทนอุ่น", storyboard=dict(file="garden.png", ok="เอาแบบนี้"), designs={"D1": dict(SHEET, pattern="heard_first")}, color_lock=LOCK, locks={"MALI": MALI}, marks={"MALI": "small jade hairpin"},
            kit=dict(camera="ARRI ALEXA 35", lens="Cooke S4/i S35", filter="none"),
            lighting={"garden": "iron lanterns beside the gate", "gate": "iron lanterns beside the gate"},
            references=[dict(file="garden.png", role="location"), dict(file="key.png", role="keyframe")],
            clips=[clip("S01", "garden", "new", "She walks."),
                   clip("S02", "garden", "previous", "She turns.", **{"from": "S01"}),
                   clip("S03", "garden", "previous", "She sits.", **{"from": "S02"}),
                   clip("S05", "gate", "color_frame", "[Image 4] is a color reference only.")])

    def gate(self, *flags):
        (self.dir / "p.json").write_text(json.dumps(self.p, ensure_ascii=False), encoding="utf-8")
        r = subprocess.run([sys.executable, SCRIPT, self.dir / "p.json", *flags], capture_output=True, text=True)
        self.out = r.stdout + r.stderr
        self.ready = next((x for x in self.out.splitlines() if x.startswith("READY")), "")
        return r.returncode

    def made(self, i, name, **more):
        prompt = self.p["clips"][i]["prompt"]
        import hashlib
        planned = {k: self.p["clips"][i]["shots"][0][k]["pick"] for k in ("size", "angle", "move")}
        samples = [dict(s, seen=planned) for s in copy.deepcopy(SAMPLES)]
        self.p["clips"][i].update(dict(output=name, attempts=1, approved="ผ่าน", samples=samples,
                                       made_from=hashlib.sha256(prompt.encode()).hexdigest()[:8],
                                       slop=copy.deepcopy(CLEAN)), **more)

    def seen(self, i, n=0):
        return {k: self.p["clips"][i]["shots"][n][k]["pick"] for k in ("size", "angle", "move")}

    def two_shots(self):
        first = self.p["clips"][1]["shots"][0]
        second = copy.deepcopy(first)
        second.update(size=dict(pick="WS", cue="wide shot"))
        first["seconds"] = second["seconds"] = 4
        self.p["clips"][1]["shots"].append(second)
        self.add(1, "Then a wide shot.")

    def add(self, i, words):
        self.p["clips"][i]["prompt"] += " " + words

    def relock(self, words):
        for c in self.p["clips"]:
            c["prompt"] = c["prompt"].replace(self.p["color_lock"], words)
        self.p["color_lock"] = words

    # --- order of release
    def test_only_first_clip_opens(self):
        self.assertEqual(self.gate(), 0, self.out)
        self.assertIn("S01", self.ready)
        self.assertNotIn("S02", self.ready)

    def test_unapproved_first_clip_holds(self):
        self.made(0, "a.mp4", approved="")
        self.assertEqual(self.gate(), 3, self.out)

    def test_second_clip_opens_alone(self):
        self.made(0, "a.mp4")
        self.assertEqual(self.gate(), 0, self.out)
        self.assertIn("S02", self.ready)
        self.assertNotIn("S05", self.ready)

    def test_two_good_clips_open_the_rest(self):
        self.made(0, "a.mp4"), self.made(1, "b.mp4")
        self.assertEqual(self.gate(), 0, self.out)
        self.assertIn("S03", self.ready)
        self.assertIn("S05", self.ready)

    def test_skipping_ahead_fails(self):
        self.made(0, "a.mp4"), self.made(2, "c.mp4")
        self.assertEqual(self.gate(), 1, self.out)

    # --- color
    def test_same_grade_different_framing_passes(self):
        self.made(0, "a.mp4"), self.made(1, "b.mp4")
        self.assertEqual(self.gate(), 0, self.out)

    def test_regraded_clip_stops_everything(self):
        self.made(0, "a.mp4"), self.made(1, "cold.mp4")
        self.assertEqual(self.gate(), 1, self.out)
        self.assertEqual(self.ready, "READY: -")

    def test_third_miss_says_stop_repeating(self):
        self.made(0, "a.mp4"), self.made(1, "cold.mp4", attempts=3)
        self.gate()
        self.assertIn("หยุด gen ซ้ำ", self.out)

    def test_user_can_accept_color_and_is_quoted(self):
        self.made(0, "a.mp4"), self.made(1, "cold.mp4", color_waiver="สีนี้รับได้")
        self.assertEqual(self.gate(), 0, self.out)
        self.assertIn("สีนี้รับได้", self.out)

    def test_too_few_regions_asks_the_user(self):
        self.made(0, "a.mp4"), self.made(1, "b.mp4", samples=[dict(at=1, regions={"skin": REGIONS["skin"]}, seen=self.seen(1))])
        self.assertEqual(self.gate(), 3, self.out)

    def test_every_shot_must_be_sampled(self):
        self.made(0, "a.mp4"), self.made(1, "twoshots.mp4")
        self.assertEqual(self.gate(), 1, self.out)
        self.assertIn("ไม่มี samples", self.out)

    def test_bad_second_shot_is_caught(self):
        self.two_shots()
        both = [dict(at=1, regions=REGIONS, seen=self.seen(1)), dict(at=6, regions=REGIONS, seen=self.seen(1, 1))]
        self.made(0, "a.mp4"), self.made(1, "twoshots.mp4", samples=both)
        self.assertEqual(self.gate(), 1, self.out)
        self.assertIn("ช็อตที่ 6 วินาที", self.out)
        self.assertNotIn("ช็อตที่ 1 วินาที", self.out)

    def test_sheet_is_written(self):
        self.made(0, "a.mp4"), self.made(1, "b.mp4")
        self.gate("--sheet", str(self.dir / "s.png"))
        with Image.open(self.dir / "s.png") as im:
            self.assertGreater(im.width, 300)

    # --- ways around the gate
    def blocked(self, change):
        change()
        self.assertEqual(self.gate(), 1, self.out)

    def test_grade_must_name_every_part(self):
        for part in ("coarse film grain, ", "desaturated colour, ", "deep green shadows, ", " as the only bright accent", "Grade: "):
            self.setUp()
            self.blocked(lambda: self.relock(self.p["color_lock"].replace(part, "")))

    def test_grade_comes_first(self):
        c = self.p["clips"][0]
        self.blocked(lambda: c.update(prompt=c["prompt"].replace(LOCK + " ", "") + " " + LOCK))

    def test_second_color_named_in_the_light_line_is_fine(self):
        light = "warm lantern glow is the main light on faces, the moon only a cool blue light on the stone"
        self.p["lighting"]["garden"] = light
        for c in self.p["clips"][:3]:
            c["prompt"] += f" {light}."
        self.assertEqual(self.gate(), 0, self.out)

    def test_short_neighbours_belong_in_one_generation(self):
        self.p["max_seconds"] = 20
        self.assertEqual(self.gate(), 1, self.out)
        self.assertIn("ทำเป็น gen เดียว", self.out)
        for c in self.p["clips"][1:3]:
            c["split_why"] = "บทพูดต้องลองหลาย take"
        self.assertEqual(self.gate(), 0, self.out)

    def test_render_backfires_on_muse_only(self):
        self.add(0, "Not a polished render.")
        self.assertEqual(self.gate(), 1, self.out)
        self.p["model"] = "seedance-2.5"
        self.assertEqual(self.gate(), 0, self.out)

    def test_one_letter_color_lock(self): self.blocked(lambda: self.relock("a"))
    def test_one_letter_character_lock(self): self.blocked(lambda: self.p["locks"].update(MALI="M"))
    def test_cool_moonlight(self): self.blocked(lambda: self.add(1, "Her shoulder catching cool moonlight."))
    def test_moonlit_wording(self): self.blocked(lambda: self.add(1, "A moonlit garden."))
    def test_bathed_in_blue(self): self.blocked(lambda: self.add(1, "The path is bathed in icy blue."))
    def test_thai_outside_dialogue(self): self.blocked(lambda: self.add(1, "แสงจันทร์สีน้ำเงินเย็น"))
    def test_dot_is_not_approval(self): self.blocked(lambda: self.p.update(look_approved="."))
    def test_missing_scene(self): self.blocked(lambda: self.p["clips"][1].pop("scene"))
    def test_undeclared_reference(self): self.blocked(lambda: self.add(0, "@Image2"))
    def test_too_many_actions(self): self.blocked(lambda: self.p["clips"][0].update(actions=["a", "b", "c"]))
    def test_changed_character_text(self): self.blocked(lambda: self.p["clips"][2].update(
        prompt=self.p["clips"][2]["prompt"].replace(MALI, "Mali in ivory.")))
    def test_effect_stack(self): self.blocked(lambda: self.add(0, "Film grain, halation, bloom, lens flare."))
    def test_muse_audio_copy(self):
        self.p["clips"][1]["labels"]["@Audio1"] = "song.wav"
        self.blocked(lambda: self.add(1, "Copy the audio from @Audio1 as is."))

    def pair(self, a, b, words):
        one = dict(face="her jaw tightens", weight="her weight on the back heel", wants="ก")
        two = dict(face="one eyebrow lifts", weight="her hip against the wall", wants="ข")
        self.p["clips"][0]["staging"] = {"MALI": {**one, **a}, "FAH": {**two, **b}}
        self.add(0, words + " Her hip against the wall, one eyebrow lifts.")

    def test_two_people_in_depth_pass(self):
        self.pair(dict(depth="foreground", facing="over her shoulder", doing="holds the gate bar"),
                  dict(depth="background", facing="toward Mali", doing="stops mid-stride"),
                  "Mali holds the gate bar, looking over her shoulder. Fah stops mid-stride, turned toward Mali.")
        self.assertEqual(self.gate(), 0, self.out)

    def garden(self, name, seed):
        """A detailed backdrop: every seed is a different camera position."""
        rng = np.random.default_rng(seed)
        small = rng.integers(0, 255, (18, 32, 3)).astype("uint8")
        im = Image.fromarray(small).resize((640, 360), Image.BICUBIC)
        im.paste((150, 110, 85), (40 + 50 * len(name), 120, 160 + 50 * len(name), 360))     # someone, in a new spot
        im.save(self.dir / name)
        self.p["references"].append(dict(file=name, role="keyframe"))
        return name

    def stills(self, *names):
        for clip, name in zip(self.p["clips"], names):
            clip["shots"][0]["keyframe"], clip["labels"] = name, {"@Image1": name}

    def test_same_backdrop_from_another_angle(self):
        self.stills(self.garden("k1.png", 1), self.garden("k22.png", 1), self.garden("k333.png", 3), self.garden("k4444.png", 4))
        self.assertEqual(self.gate(), 1, self.out)
        self.assertIn("S02  กฎ 14  ช็อต 1: ฉากหลังเป็นภาพเดียวกับ S01/1", self.out)
        self.assertNotIn("S03  กฎ 14", self.out)

    def test_new_backdrop_for_each_angle(self):
        self.stills(*(self.garden(f"n{'x' * i}.png", 10 + i) for i in range(4)))
        self.assertEqual(self.gate(), 0, self.out)

    def test_returning_to_the_same_camera_is_allowed(self):
        self.stills(self.garden("a1.png", 5), self.garden("a22.png", 6), self.garden("a333.png", 5), self.garden("a4444.png", 7))
        one, three = self.p["clips"][0], self.p["clips"][2]
        three["shots"][0]["size"] = copy.deepcopy(one["shots"][0]["size"])
        three["prompt"] = three["prompt"].replace("medium shot", "wide shot")
        self.assertEqual(self.gate(), 0, self.out)

    def test_blank_face(self):
        self.p["clips"][0]["staging"]["MALI"]["face"] = "lips slightly parted"
        self.blocked(lambda: self.add(0, "Lips slightly parted."))

    def test_face_may_be_left_to_the_body(self):
        self.p["clips"][0]["staging"]["MALI"].pop("face")
        self.assertEqual(self.gate(), 0, self.out)

    def test_face_before_body(self):
        self.p["clips"][0]["prompt"] = self.p["clips"][0]["prompt"].replace("Turned toward the gate", "Her jaw tightens. Turned toward the gate")
        self.assertEqual(self.gate(), 1, self.out)
        self.assertIn("สั่งหน้าก่อนร่างกาย", self.out)

    def test_weight_missing(self): self.blocked(lambda: self.p["clips"][0]["staging"]["MALI"].pop("weight"))
    def test_body_not_in_shot(self):
        self.p["clips"][0]["staging"]["MALI"]["weight"] = "unseen"
        self.assertEqual(self.gate(), 0, self.out)

    def test_two_people_one_face(self):
        self.pair(dict(depth="foreground", facing="over her shoulder", doing="holds the gate bar"),
                  dict(depth="background", facing="toward Mali", doing="stops mid-stride", face="her jaw tightens"),
                  "Mali holds the gate bar, looking over her shoulder. Fah stops mid-stride, turned toward Mali.")
        self.assertEqual(self.gate(), 1, self.out)
        self.assertIn("ทำหน้าเดียวกัน", self.out)

    def test_even_movement(self): self.blocked(lambda: self.add(0, "She turns smoothly and calmly."))
    def test_still_prompt_without_a_body(self):
        self.gate_fails(14, lambda: self.p["clips"][0]["shots"][0].update(keyframe_prompt="Film still. Mali works the latch."))

    def cool_gate(self):
        lock = LOCK.replace("warm amber", "cool violet").replace("amber", "violet")
        self.p["looks"] = {"gate": dict(dominant="cool", color_lock=lock, look_approved="สวนนี้เอาม่วงเย็น")}
        self.p["clips"][3]["prompt"] = self.p["clips"][3]["prompt"].replace(LOCK, lock)

    def test_each_place_has_its_own_color(self):
        self.cool_gate()
        self.assertEqual(self.gate(), 0, self.out)

    def test_place_color_needs_the_user(self):
        self.cool_gate()
        self.p["looks"]["gate"]["look_approved"] = ""
        self.assertEqual(self.gate(), 1, self.out)

    def test_wrong_place_color(self):
        self.cool_gate()
        self.blocked(lambda: self.p["clips"][3].update(prompt=self.p["clips"][0]["prompt"]))

    def test_look_for_a_place_nobody_uses(self):
        self.p["looks"] = {"roof": dict(dominant="warm", color_lock=LOCK, look_approved="ได้")}
        self.assertEqual(self.gate(), 1, self.out)

    def test_cool_place_is_measured_against_its_own_first_clip(self):
        self.cool_gate()
        for i, name in enumerate(("a.mp4", "b.mp4", "c.mp4", "cold.mp4")):
            self.made(i, name)
        self.assertEqual(self.gate(), 0, self.out)

    def test_lineup_wording(self): self.blocked(lambda: self.add(0, "They stand side by side facing the camera."))

    def test_same_depth_and_facing(self):
        self.pair(dict(depth="midground", facing="toward the steps", doing="holds the gate bar"),
                  dict(depth="midground", facing="toward the steps", doing="stops mid-stride"),
                  "Both turned toward the steps, one holds the gate bar, one stops mid-stride.")
        self.assertEqual(self.gate(), 1, self.out)
        self.assertIn("ความลึกเดียวกัน", self.out)

    def test_nothing_changes(self): self.blocked(lambda: self.p["clips"][0].pop("turn"))
    def test_turn_repeats_the_task(self):
        self.blocked(lambda: self.p["clips"][0].update(turn="trails a hand on the rail"))
    def test_person_without_a_want(self): self.blocked(lambda: self.p["clips"][0]["staging"]["MALI"].pop("wants"))

    def test_dead_ending(self): self.blocked(lambda: self.p["clips"][0].pop("tail"))
    def test_told_to_freeze(self): self.blocked(lambda: self.add(0, "She holds the pose and remains still."))

    def test_camera_may_hold(self):
        self.add(0, "The camera settles and holds. The furniture never moves.")
        self.assertEqual(self.gate(), 0, self.out)

    def test_stillness_with_a_reason(self):
        c = self.p["clips"][0]
        self.add(0, "She remains still while red tail lights slide away behind her.")
        self.assertEqual(self.gate(), 1, self.out)
        c["still"] = dict(why="เธอตัดสินใจไม่ขึ้นรถ", moves="red tail lights slide away")
        self.assertEqual(self.gate(), 0, self.out)
        c["still"]["moves"] = "rain that nobody wrote"
        self.assertEqual(self.gate(), 1, self.out)

    def test_a_reason_never_excuses_a_stare(self):
        self.p["clips"][0]["still"] = dict(why="เธอตัดสินใจไม่ขึ้นรถ", moves="her sleeve still swaying")
        self.blocked(lambda: self.add(0, "Unblinking, she holds her gaze to the final frame."))

    def test_no_design_no_video(self):
        for change, step in ((lambda: self.p.pop("designs"), "เปิดดูซีนจริง"), (lambda: self.p["storyboard"].update(ok=""), "ให้ user ดู master storyboard"),
                             (lambda: self.p["clips"][0].pop("design"), "เปิดดูซีนจริง")):
            self.setUp()
            change()
            self.assertEqual(self.gate(), 3, self.out)
            self.assertEqual(self.ready, "READY: -")
            self.assertIn("NEXT: " + step, self.out)
        self.setUp()
        self.blocked(lambda: self.p["designs"]["D1"].update(pattern="pretty"))

    def test_scene_sheet_must_be_complete(self):
        for key in ("does", "turn", "moves", "seat", "light", "cut", "from"):
            self.setUp()
            self.p["designs"]["D1"].pop(key)
            self.assertEqual(self.gate(), 3, self.out)
            self.assertEqual(self.ready, "READY: -")
            self.assertIn("NEXT: เปิดดูซีนจริง", self.out)
            self.assertIn(key, self.out)

    def test_scene_sheet_needs_a_source_that_can_be_opened(self):
        for source, code in (("จำได้จากหนัง", 3), ("https://", 3), ("nothere.mp4", 3), ("garden.png", 0)):
            self.setUp()
            self.p["designs"]["D1"]["from"] = dict(SHEET["from"], source=source)
            self.assertEqual(self.gate(), code, source + self.out)

    def test_menu_choice_as_a_plain_word(self):
        s = self.p["clips"][0]["shots"][0]
        for part in ("size", "angle", "move", "rig", "light"):
            s[part] = s[part]["pick"]
        self.assertEqual(self.gate(), 0, self.out)
        s["move"] = "Crane"
        self.assertEqual(self.gate(), 1, self.out)

    def test_camera_rules_accept_what_directors_do(self):
        for c in self.p["clips"]:                                   # mostly locked off, two alike in a row
            s = c["shots"][0]
            c["prompt"] = c["prompt"].replace(f"the camera {s['move']['cue']}", "the camera stays locked")
            s["move"] = "Locked-off"
        a, b = self.p["clips"][:2]
        b["prompt"] = b["prompt"].replace("medium close-up", "wide shot")
        b["shots"][0]["size"] = "WS"
        self.assertEqual(self.gate(), 0, self.out)
        c = self.p["clips"][2]
        c["prompt"] = c["prompt"].replace("medium shot", "wide shot")
        c["shots"][0]["size"] = "WS"
        self.assertEqual(self.gate(), 1, self.out)
        self.assertIn("สามช็อตติด", self.out)

    def test_one_shot_clip_may_leave_room_to_trim(self):
        self.p["clips"][0]["shots"][0]["seconds"] = 3
        self.assertEqual(self.gate(), 0, self.out)
        self.p["clips"][0]["shots"][0]["seconds"] = 12
        self.assertEqual(self.gate(), 1, self.out)

    def early(self):
        """A plan with no video prompts yet."""
        for c in self.p["clips"]:
            c.pop("prompt")
            c.pop("staging")

    def test_no_choice_before_there_is_a_picture(self):
        self.early()
        self.p["storyboard"]["file"] = "nothere.png"
        self.assertEqual(self.gate(), 3, self.out)
        self.assertIn("NEXT: ทำ master storyboard แผ่นเดียว", self.out)

    def test_storyboard_needs_the_user(self):
        self.early()
        self.p["storyboard"]["ok"] = ""
        self.assertEqual(self.gate(), 3, self.out)
        self.assertIn("NEXT: ให้ user ดู master storyboard", self.out)

    def test_after_the_storyboard_comes_the_still(self):
        self.early()
        for c in self.p["clips"]:
            c["shots"][0].pop("keyframe")
        self.assertEqual(self.gate(), 3, self.out)
        self.assertIn("NEXT: ทำ S01 ช็อต 1 เป็นภาพนิ่ง", self.out)

    def test_video_prompt_is_written_from_the_chosen_still(self):
        self.early()
        self.assertEqual(self.gate(), 1, self.out)
        self.assertIn("เขียนจากภาพนิ่งที่ user เลือกแล้ว", self.out)

    def test_board_works_before_any_prompt(self):
        for c in self.p["clips"]:
            c.pop("prompt")
        self.assertEqual(self.gate("--board"), 0, self.out)
        self.assertIn("แบบซีน heard_first", self.out)
        self.assertIn("ทุกช็อตยาวใกล้กัน", self.out)
        self.assertNotIn("FAIL", self.out)

    def test_shapes(self):
        sys.path.insert(0, str(SCRIPT.parent))
        import production_gate as g
        for sizes, name in ((("WS", "MS", "CU"), "เข้าใกล้ทีละขั้น"), (("CU", "MS", "WS"), "ถอยออก"),
                            (("MCU", "CU", "MCU"), "ไปแล้วกลับ"), (("MCU", "MCU"), "ขนาดเท่ากัน"),
                            (("WS", "CU"), "กระโดด"), (("MS",), "ช็อตเดียว")):
            self.assertEqual(g.shape(sizes), name)

    def test_idle_person(self):
        self.p["clips"][0]["staging"]["MALI"]["doing"] = "stands still"
        self.blocked(lambda: self.add(0, "She stands still."))

    def test_user_may_ask_for_a_lineup(self):
        self.p["clips"][0]["lineup_ok"] = "อยากได้ภาพหมู่"
        self.add(0, "They stand side by side.")
        self.assertEqual(self.gate(), 0, self.out)

    # --- camera, lens and light really come from the menu
    def test_kit_sentence_missing(self):
        self.blocked(lambda: self.p["clips"][1].update(prompt=self.p["clips"][1]["prompt"].replace(KIT, "")))

    def test_lens_outside_the_menu(self): self.blocked(lambda: self.p["kit"].update(lens="Nice cinema lens"))
    def test_s35_lens_on_large_format(self):
        self.blocked(lambda: self.p["kit"].update(camera="ARRI ALEXA Mini LF"))
        self.assertIn("ไม่ครอบเซนเซอร์", self.out)

    def test_prompt_slop_check_is_always_required(self):
        for change in (lambda c: c.pop("prompt_slop"), lambda c: c["prompt_slop"].pop("vacuum_sound"),
                       lambda c: c["prompt_slop"].update(flat_space="words not in there"),
                       lambda c: c["prompt_slop"].update(flat_space=PROOF["plastic"])):
            with self.subTest():
                self.setUp()
                self.gate_fails(16, lambda: change(self.p["clips"][0]))

    def test_video_check_must_point_at_real_moments(self):
        self.made(0, "a.mp4")
        for saw in ("no time given here", "00:30 past the end of it"):
            with self.subTest(saw):
                self.p["clips"][0]["slop"] = {k: dict(found=False, saw=f"{saw} {k}") for k in CLEAN}
                self.assertEqual(self.gate(), 1)
                self.assertIn("กฎ 17 ", self.out)

    def test_video_check_must_cover_every_shot(self):
        self.made(0, "a.mp4"), self.two_shots(), self.made(1, "twoshots.mp4")
        self.gate()
        self.assertIn("ไม่มีข้อไหนพูดถึงช็อต 4.0-8.0", self.out)

    def test_editing_stays_locked_until_every_clip_clears(self):
        self.p["clips"] = self.p["clips"][:2]
        self.assertEqual(self.gate("--post"), 3, self.out)
        self.made(0, "a.mp4")
        self.assertEqual(self.gate("--post"), 3, self.out)
        self.assertIn("POST: BLOCKED ห้ามตัดต่อ ค้างที่ S02", self.out)
        self.made(1, "b.mp4")
        self.assertEqual(self.gate("--post"), 0, self.out)
        self.assertIn("POST: CLEAR", self.out)
        self.p["clips"][1]["slop"]["dead_people"]["found"] = True
        self.assertEqual(self.gate("--post"), 1, self.out)
        self.assertIn("POST: BLOCKED", self.out)

    def slop_check(self, *args):
        r = subprocess.run([sys.executable, SLOP_CHECK, *map(str, args)], capture_output=True, text=True)
        self.out = r.stdout + r.stderr
        return r.returncode

    def test_single_prompt_check(self):
        f, proof = self.dir / "one.txt", self.dir / "proof.json"
        f.write_text(self.p["clips"][0]["prompt"], encoding="utf-8")
        proof.write_text(json.dumps(PROOF), encoding="utf-8")
        self.assertEqual(self.slop_check("prompt", f, "--seconds", 8), 3, self.out)
        self.assertEqual(self.slop_check("prompt", f, "--seconds", 8, "--proof", proof), 0, self.out)
        self.assertIn("PROMPT-SLOP CLEAR", self.out)
        self.assertEqual(self.slop_check("prompt", f, "--proof", proof), 2, self.out)
        f.write_text(self.p["clips"][0]["prompt"] + " Hold her serene gaze.", encoding="utf-8")
        self.assertEqual(self.slop_check("prompt", f, "--seconds", 8, "--proof", proof), 1, self.out)
        self.assertNotIn("CLEAR", self.out)

    def test_video_script_never_clears_a_clip(self):
        self.assertEqual(self.slop_check("video", self.dir / "a.mp4", self.dir / "twoshots.mp4", "--sheet", self.dir / "sheet.png"), 0, self.out)
        self.assertNotIn("CLEAR", self.out)
        self.assertEqual(Image.open(self.dir / "sheet.png").size, (4 * 320, 3 * 180))
        self.assertEqual(self.slop_check("video", self.dir / "garden.png.mp4"), 2, self.out)

    def test_stock_faces(self):
        for change in (lambda: self.p.pop("marks"), lambda: self.p["marks"].update(MALI="scar on her chin"),
                       lambda: self.p["marks"].update(FAH="small jade hairpin"),
                       lambda: self.add(0, "She has almond-shaped eyes and a pointed chin.")):
            with self.subTest():
                self.setUp()
                self.gate_fails(15, change)

    def test_every_cut_needs_its_own_reason(self):
        for change in (lambda c: c[1]["shots"][0].pop("cut"),
                       lambda c: c[1]["shots"][0].update(cut=dict(pick="pretty", why="สวยดีเลยตัดมา")),
                       lambda c: c[2]["shots"][0].update(cut=dict(c[1]["shots"][0]["cut"]))):
            with self.subTest():
                self.setUp()
                self.gate_fails(15, lambda: change(self.p["clips"]))
        self.setUp()
        self.p["clips"][0]["shots"][0].pop("cut")                   # nothing comes before the first shot
        self.assertEqual(self.gate(), 0, self.out)

    def test_slop_words_are_blocked(self):
        for words in ("A stunning garden.", "Her serene face.", "A delicate knowing smile.", "She has quiet authority.",
                      "Dramatic lighting.", "Volumetric fog.", "God rays.", "An ultra-smooth move.", "Ethereal glow."):
            with self.subTest(words):
                self.setUp()
                self.gate_fails(15, lambda: self.add(0, words))

    def test_everything_soft_is_slop(self):
        self.gate_fails(15, lambda: self.add(0, "She softly, gently, slowly, calmly and quietly turns with a subtle, faint, "
                                                "delicate, restrained, slight motion."))

    def test_plain_visible_wording_is_not_slop(self):
        self.add(0, "She slowly lifts the latch. Low sun at golden hour, a neon sign behind her, soft shadow under the arch.")
        self.gate()
        self.assertNotIn("กฎ 15", self.out)

    def test_slop_words_inside_dialogue_are_the_writers(self):
        self.add(0, 'She says, "It was beautiful, just perfect."')
        self.gate()
        self.assertNotIn("กฎ 15", self.out)

    def test_generated_clip_needs_a_slop_review(self):
        self.made(0, "a.mp4")
        for change in (lambda c: c.pop("slop"), lambda c: c["slop"].pop("morph"),
                       lambda c: c["slop"]["morph"].update(found=True),
                       lambda c: [v.update(saw="looks fine to me") for v in c["slop"].values()]):
            with self.subTest():
                self.p["clips"][0]["slop"] = copy.deepcopy(CLEAN)
                change(self.p["clips"][0])
                self.gate()
                self.assertRegex(self.out, "กฎ 1[57] ")

    def test_slop_in_the_still_counts_too(self):
        self.gate_fails(15, lambda: self.p["clips"][0]["shots"][0].update(keyframe_prompt="A stunning portrait."))

    def test_the_guides_own_examples(self):
        """Every wrong example trips the lists, every right one is clean."""
        sys.path.insert(0, str(Path(SCRIPT).resolve().parent))
        import production_gate as g
        guide = (Path(SCRIPT).resolve().parent.parent / "references" / "ai-slop.md").read_text(encoding="utf-8")
        def hits(t):
            other = re.findall(rf"\\b(?:{g.EMPTY})\\b|{g.FROZEN}|{g.PLASTIC}|{g.LINEUP}", t, re.I)
            return g.slop_words(t) or other or len(re.findall(rf"\\b(?:{g.HEDGE})\\b", t, re.I)) > 4
        blocks = re.findall(r"```text\n(.*?)```", guide, re.S)
        lines = [x for b in blocks for x in b.splitlines()]
        good = [x for x in lines if x.startswith("✅")] + [blocks[-1]]
        self.assertGreater(len(good), 7)
        for t in good:
            with self.subTest(t[:40]):
                self.assertFalse(hits(t))
        self.assertTrue(hits(blocks[-2]))

    def gate_fails(self, rule, change):
        change()
        self.assertEqual(self.gate(), 1, self.out)
        self.assertIn(f"กฎ {rule} ", self.out)

    def test_real_prompt_wording_is_caught(self):
        for words in ("Hold her serene gaze to the final frame.", "Hold both still gazes.", "Her calm unblinking eyes.",
                      "Mali's dark eyes lock straight outward.", "Softened skin texture.",
                      "A clean smooth youthful face.", "Mali walks out frame-right."):
            with self.subTest(words):
                self.setUp()
                self.blocked(lambda: self.add(0, words))

    def test_ordinary_acting_is_not_called_frozen(self):
        self.add(0, "She holds the latch, looks up, blinks and smiles late. Natural skin texture on her face.")
        self.assertNotIn("กฎ 12", self.gate() and self.out or "")

    def test_one_image_given_two_jobs(self):
        self.blocked(lambda: self.add(0, "@Image1 is Mali. @Image1 is the iron gate."))

    def test_filename_tags_must_be_attached(self): self.blocked(lambda: self.add(0, "@bee.png is the gate."))

    def test_reference_shows_another_state(self):
        def change():
            name, words = next(iter(self.p["clips"][0]["start"].items()))
            self.p["references"][1]["shows"] = {name: "something else"}
        self.blocked(change)

    def test_our_own_examples_never_teach_a_freeze(self):
        sys.path.insert(0, str(Path(SCRIPT).resolve().parent))
        import production_gate
        root = Path(SCRIPT).resolve().parent.parent / "references" / "prompts"
        for f in root.glob("*.md"):
            with self.subTest(f.name):
                self.assertIsNone(re.search(production_gate.FROZEN, f.read_text(encoding="utf-8"), re.I))

    def test_other_gear_stays_out_of_the_prompt(self): self.blocked(lambda: self.add(0, "Shot on Sony VENICE 2."))

    def test_gear_must_be_named(self):
        c = self.p["clips"][0]
        self.blocked(lambda: c.update(prompt=c["prompt"].replace("shot on ARRI ALEXA 35, Cooke S4/i S35 lens; ", "")))
    def test_words_that_make_mannequins(self): self.blocked(lambda: self.add(0, "Not like a mannequin."))
    def test_viewpoint_missing(self): self.blocked(lambda: self.p["clips"][0]["shots"][0].pop("viewpoint"))

    def test_generated_clip_is_not_sent_back_for_a_keyframe(self):
        self.p["clips"][0]["output"] = "missing.mp4"
        self.p["clips"][0]["shots"][0].pop("keyframe")
        self.gate()
        self.assertNotIn("S01 ช็อต 1: ยังไม่มี keyframe", self.out)

    def test_same_move_twice_inside_one_scene_is_fine(self):
        for clip in self.p["clips"][:2]:
            clip["shots"][-1]["move"] = {"pick": "Dolly in", "cue": "pushes in"}
            clip["prompt"] += " The camera pushes in."
        self.gate()
        self.assertNotIn("จบด้วย Dolly in เหมือน", self.out)

    def test_two_clips_ending_on_the_same_move(self):
        self.p["designs"]["D2"] = dict(SHEET, pattern="let_go")
        self.p["clips"][1]["design"] = "D2"
        for clip, size in zip(self.p["clips"], ("a", "b")):
            clip["shots"][-1]["move"] = {"pick": "Dolly in", "cue": "pushes in"}
            clip["prompt"] += " The camera pushes in."
        self.gate()
        self.assertIn("จบด้วย Dolly in เหมือน", self.out)

    def test_no_keyframe_no_video(self):
        self.p["clips"][0]["shots"][0].pop("keyframe")
        self.assertEqual(self.gate(), 3, self.out)
        self.assertEqual(self.ready, "READY: -")

    def test_keyframe_needs_the_user(self):
        self.p["clips"][0]["shots"][0]["keyframe_ok"] = ""
        self.assertEqual(self.gate(), 3, self.out)

    def test_keyframe_not_attached(self): self.blocked(lambda: self.p["clips"][0].update(labels={"@Image1": "garden.png"}))

    def test_every_answer_names_the_next_step(self):
        for change in (lambda: None, lambda: self.p.update(look_approved="")):
            change()
            self.gate()
            self.assertRegex(self.out, r"(?m)^NEXT: \S")

    def test_move_chosen_but_not_written(self):
        self.p["clips"][0]["shots"][0]["move"] = dict(pick="Arc", cue="arcs around her")
        self.blocked(lambda: None)

    def test_move_mislabelled(self):
        self.p["clips"][0]["shots"][0]["move"] = dict(pick="Arc", cue="slides sideways")
        self.blocked(lambda: None)
        self.assertIn("ไม่ตรงกับ Arc", self.out)

    def test_key_light_ignored(self): self.blocked(lambda: self.p["lighting"].update(garden="moon above the dome"))
    def test_shot_adds_nothing(self): self.blocked(lambda: self.p["clips"][0]["shots"][0].update(reveals=""))
    def test_no_shot_plan(self): self.blocked(lambda: self.p["clips"][0].pop("shots"))

    def test_same_framing_twice(self):
        self.p["clips"][1]["shots"] = copy.deepcopy(self.p["clips"][0]["shots"])
        self.blocked(lambda: self.add(1, "A wide shot; the camera slides sideways."))

    def test_result_differs_from_plan(self):
        self.made(0, "a.mp4")
        self.p["clips"][0]["samples"][0]["seen"]["move"] = "Dolly in"
        self.assertEqual(self.gate(), 1, self.out)
        self.assertIn("ไม่ตรงแผน", self.out)

    def test_extra_cut_in_result(self):
        self.made(0, "a.mp4"), self.made(1, "twoshots.mp4")
        self.assertEqual(self.gate(), 1, self.out)
        self.assertIn("คลิปมี 2 ช็อต แต่สั่ง 1", self.out)

    def test_menu_names_exist_in_the_references(self):
        root = SCRIPT.parent.parent
        menu = json.loads((root / "references" / "catalog.json").read_text(encoding="utf-8"))
        for part in ("camera", "lens", "filter"):
            page = (root / menu[part]["source"]).read_text(encoding="utf-8")
            for name in menu[part]["items"]:
                self.assertTrue(name == "none" or name in page, name)

    def test_example_project_only_waits_for_keyframes(self):
        example = SCRIPT.parent.parent / "examples" / "production-project.json"
        r = subprocess.run([sys.executable, SCRIPT, example], capture_output=True, text=True)
        self.assertEqual(r.returncode, 3, r.stdout + r.stderr)      # clean, waiting for keyframes
        self.assertNotIn("FAIL", r.stdout)
        self.assertIn("NEXT: ทำ master storyboard", r.stdout)

    def test_hood_changes_between_clips(self):
        self.p["clips"][1]["start"]["hood"] = "hood up"
        self.blocked(lambda: self.add(1, "Hood up."))
        self.assertIn("สภาพไม่ต่อจาก S01", self.out)

    def test_start_state_missing_from_prompt(self):
        self.p["clips"][0]["start"]["lamp"] = "lamp lit"
        self.blocked(lambda: None)
        self.assertIn("lamp lit", self.out)

    def test_state_may_change_inside_a_clip(self):
        self.p["clips"][0]["end"]["gate"] = "gate open"
        self.p["clips"][1].update(start={"hood": "hood down", "gate": "gate open"})
        self.p["clips"][1]["prompt"] = self.p["clips"][1]["prompt"].replace("gate closed", "gate open")
        self.p["clips"][1]["end"]["gate"] = "gate open"
        self.p["clips"][2].update(start={"hood": "hood down", "gate": "gate open"})
        self.p["clips"][2]["prompt"] = self.p["clips"][2]["prompt"].replace("gate closed", "gate open")
        self.assertEqual(self.gate(), 0, self.out)

    def test_neutral_project_rejects_both_sides(self):
        self.relock(LOCK.replace("warm", "neutral")), self.p.update(dominant="neutral")
        self.blocked(lambda: self.add(1, "Catching cool moonlight."))

    def test_prompt_changed_after_generation(self):
        self.made(0, "a.mp4")
        self.blocked(lambda: self.add(0, "She dances."))

    def test_same_file_twice(self):
        self.made(0, "a.mp4")
        self.blocked(lambda: self.made(1, "a.mp4"))

    def test_still_image_as_clip(self): self.blocked(lambda: self.made(0, "garden.png"))
    def test_wrong_length(self): self.blocked(lambda: self.made(0, "short.mp4"))
    def test_first_clips_cannot_be_exceptions(self): self.blocked(lambda: self.p["clips"][1].update(look_exception="ได้"))

    def test_opposing_location_image_holds(self):
        self.p["references"][0]["file"] = "blue.png"
        self.assertEqual(self.gate(), 3, self.out)

    # --- must not block honest work
    def test_harmless_wording_passes(self):
        self.add(0, 'No cool light. A pale moon in the dark sky. A blue silk sash. She says, "คืนนี้หนาวจัง"')
        self.assertEqual(self.gate(), 0, self.out)

    def test_broken_input(self):
        self.p["clips"] = []
        self.assertEqual(self.gate(), 2, self.out)


if __name__ == "__main__":
    unittest.main()
