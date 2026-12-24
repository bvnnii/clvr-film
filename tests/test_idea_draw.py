import json, subprocess, sys, unittest
from collections import Counter
from pathlib import Path

R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / "scripts"))
LIB = json.loads((R / "references/screenwriting/idea-library.json").read_text(encoding="utf-8"))


def run(*a):
    return subprocess.run([sys.executable, "-B", str(R / "scripts/idea_draw.py"), *a], capture_output=True, text=True)


def hands(*a):
    return json.loads(run(*a, "--json").stdout)["hands"]


class Draw(unittest.TestCase):
    def test_seed_repeats(self):
        for mode in ("cards", "real"):
            self.assertEqual(run(mode, "--seed", "7").stdout, run(mode, "--seed", "7").stdout)

    def test_no_card_twice(self):
        h = hands("cards", "--n", "20")
        for p in ("known", "world", "want", "but", "eyes"):
            self.assertEqual(len({x[p] for x in h}), 20)
        self.assertEqual(len({x["story"]["id"] for x in hands("real", "--n", "20")}), 20)

    def test_lock(self):
        self.assertTrue(all(x["known"] == "ผึ้ง" for x in hands("cards", "--known", "ผึ้ง")))

    def test_filters(self):
        for x in hands("real", "--n", "10", "--region", "jp,kr", "--genre", "gho,det", "--for", "ser"):
            self.assertIn(x["story"]["r"], ("jp", "kr"))
            self.assertTrue({"gho", "det"} & set(x["story"]["g"]))
            self.assertIn("ser", x["device"]["f"])

    def test_taste_shifts_but_does_not_lock(self):
        c = Counter("gho" in x["story"]["g"] for s in range(15) for x in hands("real", "--n", "8", "--seed", str(s), "--like", "gho", "--less", "war,con"))
        base = sum("gho" in s["g"] for s in LIB["stories"]) / len(LIB["stories"])
        self.assertGreater(c[True] / 120, base + .08)
        self.assertGreater(c[False], 20)

    def test_mix_is_far_apart(self):
        for h in hands("real", "--n", "10", "--mix"):
            self.assertEqual((len({x["id"] for x in h["seconds"]}), len(h["devices"])), (6, 3))
            for x in h["seconds"]:
                self.assertNotEqual(h["story"]["r"], x["r"])
                self.assertFalse(set(h["story"]["g"]) & set(x["g"]))

    def test_fixed_story_and_kind(self):
        s = LIB["stories"][5]
        h = hands("real", "--mix", "--story", s["id"], "--kind", "shot")
        self.assertEqual([x["story"]["t"] for x in h], [s["t"]])
        self.assertEqual({d["k"] for d in h[0]["devices"]}, {"shot"})
        import idea_draw as d
        for seed in range(15):
            h = hands("real", "--mix", "--story", "แอบรักลูกค้าที่จองคิวแล้วไม่มา", "--seed", str(seed))[0]
            self.assertFalse([x["t"] for x in h["seconds"] if d.YOUNG.search(x["t"])])

    def test_love_never_meets_children(self):
        import idea_draw as d
        love = [s for s in LIB["stories"] if d.LOVE & set(s["g"])]
        young = [s for s in LIB["stories"] if d.YOUNG.search(s["t"])]
        self.assertFalse(any(d.can_mix(a, b) or d.can_mix(b, a) for a in love for b in young))
        self.assertFalse([s["t"] for s in young if "sen" in s["g"]])

    def test_index_is_current(self):
        import idea_draw
        text = (R / "references/screenwriting/idea-index.md").read_text(encoding="utf-8")
        self.assertEqual(text, idea_draw.index(LIB))
        for s in LIB["stories"]:
            self.assertIn(s["t"], text)

    def test_bad_input(self):
        for bad in (("--n", "0"), ("--genre", "zzz"), ("--region", "kr", "--era", "f")):
            self.assertNotEqual(run("real", *bad).returncode, 0)

    def test_library_is_sourced_and_tagged(self):
        self.assertGreaterEqual(len(LIB["stories"]), 850)
        for x in LIB["stories"] + LIB["devices"]:
            self.assertTrue(x["src"] == "own" or LIB["sources"][x["src"]][1].startswith("https://"), x)
            self.assertFalse(x["src"] == "own" and x["s"] != "T", "เรื่องที่เขียนเองต้องติดป้ายพล็อตตั้งต้น")
        for s in LIB["stories"]:
            self.assertTrue(s["r"] in LIB["regions"] and s["e"] in LIB["eras"] and s["s"] in LIB["status"] and all(g in LIB["genres"] for g in s["g"]), s)
        self.assertEqual(len({x["id"] for x in LIB["stories"] + LIB["devices"]}), len(LIB["stories"] + LIB["devices"]))


if __name__ == "__main__":
    unittest.main()
