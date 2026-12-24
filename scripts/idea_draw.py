#!/usr/bin/env python3
"""จั่วไพ่ไอเดียแบบสุ่มจริง เพื่อไม่ให้ AI เลือกคู่ที่คุ้นมือ

  python3 scripts/idea_draw.py                      # 6 ชุด
  python3 scripts/idea_draw.py --n 3 --seed 42      # จั่วซ้ำชุดเดิมได้
  python3 scripts/idea_draw.py --known "ผึ้งงาน"     # ล็อกช่องที่ user ให้มา
"""
import argparse, json, random
from pathlib import Path

DECK = Path(__file__).resolve().parent.parent / "references/screenwriting/idea-deck.json"
PARTS = ("known", "world", "want", "but")


def draw(deck, n, seed, lock):
    if not 1 <= n <= 20:
        raise SystemExit("--n ต้องอยู่ระหว่าง 1 ถึง 20")
    rng = random.Random(seed)
    cols = {p: [lock[p]] * n if lock.get(p) else rng.sample(deck[p], n) for p in PARTS}
    eyes = rng.sample(deck["eyes"], n)
    return [{**{p: cols[p][i] for p in PARTS}, "eyes": eyes[i]} for i in range(n)]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--n", type=int, default=6)
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--json", action="store_true")
    for p in PARTS:
        ap.add_argument("--" + p)
    a = ap.parse_args()
    seed = a.seed if a.seed is not None else random.SystemRandom().randrange(10**6)
    hands = draw(json.loads(DECK.read_text(encoding="utf-8")), a.n, seed, {p: getattr(a, p) for p in PARTS})
    if a.json:
        return print(json.dumps({"seed": seed, "hands": hands}, ensure_ascii=False, indent=1))
    print(f"DRAW seed {seed}")
    for i, h in enumerate(hands, 1):
        print(f"{i}. {' '.join(h[p] for p in PARTS)}  [มองแบบ {h['eyes']}]")


if __name__ == "__main__":
    main()
