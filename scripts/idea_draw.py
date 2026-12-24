#!/usr/bin/env python3
"""สุ่มแรงบันดาลใจแบบสุ่มจริง เพื่อไม่ให้ AI หยิบแต่ของที่คุ้นมือ

  python3 scripts/idea_draw.py real --n 3                                # เรื่องจริง 1 + วิธีเล่า 1 ต่อชุด
  python3 scripts/idea_draw.py real --region jp,kr --genre gho,det       # กรองประเทศและแนว
  python3 scripts/idea_draw.py real --for ser --like gho,imp --less war   # รสนิยม: ออกบ่อยขึ้นหรือน้อยลง
  python3 scripts/idea_draw.py real --tags                               # ดูป้ายทั้งหมด
  python3 scripts/idea_draw.py real --mix                                # แถมตัวเลือกเรื่องที่สอง 6 เรื่อง วิธีเล่า 3 แบบ ให้เลือกคู่ที่มีเหตุผล
  python3 scripts/idea_draw.py real --mix --story <id หรือเรื่องของ user>   # ล็อกเรื่องตั้งต้น แล้วหาคู่
  python3 scripts/idea_draw.py index                                     # สร้างสารบัญ idea-index.md ใหม่
  python3 scripts/idea_draw.py cards --n 6                               # ไพ่สี่ช่อง ใคร ที่ไหน ต้องการ ติด
"""
import argparse, json, random, re
from collections import Counter
from pathlib import Path

REF = Path(__file__).resolve().parent.parent / "references/screenwriting"
LOVE = {"lov", "sen", "gl", "bl"}
YOUNG = re.compile("เด็ก|ลูก|หลาน|นักเรียน|โรงเรียน|ขวบ|กุมาร|ทารก|วัยรุ่น|มัธยม")
PARTS = ("known", "world", "want", "but")
load = lambda name: json.loads((REF / name).read_text(encoding="utf-8"))


def cards(deck, n, rng, lock):
    cols = {p: [lock[p]] * n if lock.get(p) else rng.sample(deck[p], n) for p in PARTS}
    eyes = rng.sample(deck["eyes"], n)
    return [{**{p: cols[p][i] for p in PARTS}, "eyes": eyes[i]} for i in range(n)]


def weight(story, like, less):
    tags = [story["r"], story["e"], *story["g"]]
    return 2.0 ** (sum(t in like for t in tags) - sum(t in less for t in tags))


def index(lib):
    """ทุกเรื่องอยู่ในสารบัญครั้งเดียว ใต้แนวแรกของมัน"""
    genres = Counter(g for s in lib["stories"] for g in s["g"])
    regions = Counter(s["r"] for s in lib["stories"])
    out = ["# สารบัญคลังไอเดีย", "",
           "สร้างจาก `python3 scripts/idea_draw.py index` อย่าแก้ด้วยมือ และ**อย่าโหลดทั้งไฟล์เข้า context** ใช้ตัวสุ่มแทน", "",
           f"{len(lib['stories'])} เรื่อง, วิธีเล่า {len(lib['devices'])} แบบ, ตรวจแหล่งล่าสุด {lib['checked']}", "",
           "| แนว | รหัส | จำนวน | ตัวอย่าง |", "|---|---|---|---|"]
    for g, name in lib["genres"].items():
        out.append(f"| {name} | `{g}` | {genres[g]} | {next(s['t'] for s in lib['stories'] if g in s['g'])} |")
    out += ["", "| ประเทศ | รหัส | จำนวน |", "|---|---|---|"]
    out += [f"| {v} | `{k}` | {regions[k]} |" for k, v in lib["regions"].items()]
    for g, name in lib["genres"].items():
        mine = [s for s in lib["stories"] if s["g"][0] == g]
        if mine:
            out += ["", f"## {name}", ""] + [f"- {s['t']} ({lib['regions'][s['r']]}, {lib['status'][s['s']]})" for s in mine]
    out += ["", "## วิธีเล่า", ""] + [f"- {d['t']} ({'ซีน' if d['k'] == 'scene' else 'ช็อต'}: {', '.join(lib['formats'][f] for f in d['f'])})" for d in lib["devices"]]
    return "\n".join(out) + "\n"


def can_mix(a, b):
    """คนละประเทศ คนละแนว และไม่จับเรื่องรักหรือเรื่องเย้ายวนไปชนกับเรื่องที่มีเด็ก"""
    if a["r"] == b["r"] or set(a["g"]) & set(b["g"]):
        return False
    return not any(LOVE & set(x["g"]) and YOUNG.search(y["t"]) for x, y in ((a, b), (b, a)))


def own_story(text):
    """เรื่องที่ user เล่าเอง ถ้าพูดถึงความรัก ให้ถือเป็นเรื่องรัก กันไปชนกับเรื่องที่มีเด็ก"""
    return {"id": "user", "t": text, "r": "", "e": "", "s": "", "src": "", "g": ["lov"] if re.search("รัก|จูบ|แฟน|จีบ", text) else []}


def real(lib, n, rng, region, era, genre, fmt, like, less, mix=False, kind=None, story=None):
    pool = [s for s in lib["stories"] if (not region or s["r"] in region) and (not era or s["e"] in era)
            and (not genre or set(genre) & set(s["g"]))]
    devices = [d for d in lib["devices"] if (not fmt or fmt in d["f"]) and (not kind or d["k"] == kind)]
    if story:
        pool, n = [next((s for s in lib["stories"] if s["id"] == story), None) or own_story(story)], 1
    if len(pool) < n:
        raise SystemExit(f"กรองแล้วเหลือ {len(pool)} เรื่อง ไม่พอ {n} ลองเอาตัวกรองออกบ้าง")
    if not mix and len(devices) < n:
        raise SystemExit(f"วิธีเล่าที่ตรงเงื่อนไขมี {len(devices)} แบบ ไม่พอ {n}")
    out = []
    for i in range(n):
        wild = i % 4 == 3                       # ทุกใบที่ 4 ไม่สนรสนิยม กันวนอยู่ที่เดิม
        s = rng.choices(pool, [1 if wild else weight(x, like, less) for x in pool])[0]
        pool.remove(s)
        if mix:                                 # ให้ตัวเลือก ไม่ใช่คำตอบ คนหรือ AI ต้องหาเหตุผลก่อนจับคู่
            out.append({"story": s, "seconds": rng.sample([x for x in lib["stories"] if can_mix(s, x)], 6), "devices": rng.sample(devices, 3)})
        else:
            d = rng.choice(devices); devices.remove(d)
            out.append({"story": s, "device": d})
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", nargs="?", choices=("cards", "real", "index"), default="real")
    ap.add_argument("--n", type=int, default=None)
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--tags", action="store_true")
    ap.add_argument("--mix", action="store_true")
    ap.add_argument("--kind", choices=("scene", "shot"))
    ap.add_argument("--story", default="")
    for p in PARTS + ("region", "era", "genre", "like", "less"):
        ap.add_argument("--" + p, default="")
    ap.add_argument("--for", dest="fmt", choices=("mv", "ser", "cin"))
    a = ap.parse_args()
    if a.mode == "index":
        (REF / "idea-index.md").write_text(index(load("idea-library.json")), encoding="utf-8")
        return print("เขียน references/screenwriting/idea-index.md แล้ว")
    n = a.n if a.n is not None else (3 if a.mode == "real" else 6)
    if not 1 <= n <= 20:
        ap.error("--n ต้องอยู่ระหว่าง 1 ถึง 20")
    seed = a.seed if a.seed is not None else random.SystemRandom().randrange(10**6)
    rng = random.Random(seed)
    if a.mode == "cards":
        hands = cards(load("idea-deck.json"), n, rng, {p: getattr(a, p) for p in PARTS})
        show = [f"{' '.join(h[p] for p in PARTS)}  [มองแบบ {h['eyes']}]" for h in hands]
    else:
        lib = load("idea-library.json")
        if a.tags:
            for title, key, count in (("--region", "regions", Counter(s["r"] for s in lib["stories"])), ("--era", "eras", Counter(s["e"] for s in lib["stories"])),
                                      ("--genre", "genres", Counter(g for s in lib["stories"] for g in s["g"]))):
                print(title, "  ".join(f"{k}={v}({count[k]})" for k, v in lib[key].items()))
            return
        names = {"region": lib["regions"], "era": lib["eras"], "genre": lib["genres"]}
        names["like"] = names["less"] = {**lib["regions"], **lib["eras"], **lib["genres"]}
        want = {}
        for k, known in names.items():
            want[k] = [x for x in getattr(a, k).split(",") if x]
            for x in want[k]:
                if x not in known:
                    ap.error(f"--{k} ไม่รู้จัก {x} ดูป้ายด้วย --tags")
        hands = real(lib, n, rng, want["region"], want["era"], want["genre"], a.fmt, want["like"], want["less"], a.mix, a.kind, a.story)
        show = []
        kind = {"scene": "ไอเดียซีน", "shot": "ไอเดียช็อต"}
        for h in hands:
            s = h["story"]
            line = f"[{s['id']}] {s['t']}"
            if s["r"]:
                line += (f"\n   {lib['status'][s['s']]} / {lib['regions'][s['r']]} / {lib['eras'][s['e']]} / {', '.join(lib['genres'][g] for g in s['g'])}"
                         f" / {lib['sources'][s['src']][1] or lib['sources'][s['src']][0]}")
            for d in h.get("devices") or [h["device"]]:
                line += f"\n   วิธีเล่า ({kind[d['k']]}): {d['t']}"
            for x in h.get("seconds", []):
                line += f"\n   ตัวเลือกคู่ [{x['id']}] {x['t']} ({lib['status'][x['s']]}, {lib['regions'][x['r']]})"
            show.append(line)
    if a.json:
        return print(json.dumps({"seed": seed, "hands": hands}, ensure_ascii=False, indent=1))
    print(f"DRAW seed {seed}")
    for i, line in enumerate(show, 1):
        print(f"{i}. {line}")


if __name__ == "__main__":
    main()
