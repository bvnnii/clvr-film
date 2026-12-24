import json, subprocess, sys, unittest
from pathlib import Path
R = Path(__file__).resolve().parent.parent
def run(*a): return subprocess.run([sys.executable, "-B", str(R/"scripts/idea_draw.py"), *a], capture_output=True, text=True)
class Draw(unittest.TestCase):
    def test_seed_repeats(self): self.assertEqual(run("--seed", "7").stdout, run("--seed", "7").stdout)
    def test_no_card_twice(self):
        h = json.loads(run("--n", "20", "--json").stdout)["hands"]
        for p in ("known", "world", "want", "but", "eyes"): self.assertEqual(len({x[p] for x in h}), 20)
    def test_lock(self): self.assertTrue(all(x["known"] == "ผึ้ง" for x in json.loads(run("--known", "ผึ้ง", "--json").stdout)["hands"]))
    def test_bad_n(self): self.assertNotEqual(run("--n", "0").returncode, 0)
if __name__ == "__main__": unittest.main()
