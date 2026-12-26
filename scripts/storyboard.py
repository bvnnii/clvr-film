#!/usr/bin/env python3
"""Master storyboard: the planned film as pictures on one page, before any video prompt is written.

Usage: storyboard.py project.json board.html [--scene NAME]
Reads clips[].shots[]: draft (or keyframe), reveals, seconds, size, angle, move, key (the picture people remember)
      designs[]: title, change (what is different by the end), poster, ok
draft is "S03-1.png", or {"file": "S03-sheet.png", "box": [x0, y0, x1, y1]} for one panel of a sheet (0-1 fractions).
Writes one self-contained HTML file. Needs Pillow and numpy. Never changes project files.
"""
import argparse
import base64
import io
import json
import sys
from html import escape
from pathlib import Path

from production_gate import SAME_BACKDROP, crop, pick, same_backdrop, text, tiles
from PIL import Image, ImageOps

CSS = """:root{color-scheme:dark}*{box-sizing:border-box}
body{margin:0;background:#0d0d0f;color:#f1ece3;font:16px/1.55 "IBM Plex Sans Thai","Noto Sans Thai",Thonburi,"Leelawadee UI",system-ui,sans-serif}
header,main{max-width:1500px;margin:auto;padding:0 16px}header{padding-top:28px;padding-bottom:18px;border-bottom:1px solid #6d5a35}
h1{font-size:clamp(28px,5vw,46px);line-height:1.2;margin:0 0 6px;text-wrap:balance}header p{margin:0;color:#c9c0b0}
section{padding:26px 0 10px}h2{font-size:22px;margin:0;color:#e6bd6c;line-height:1.35}h2 span{color:#c9c0b0;font-size:16px;font-weight:400;white-space:nowrap}
.change{margin:4px 0 14px;max-width:70ch}.grid{display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:12px}
figure{margin:0;background:#18181b;border:2px solid #34332f}figure.key{border-color:#e6bd6c}
.pic{aspect-ratio:var(--ratio);background:#232327;display:grid;place-items:center;color:#c9c0b0;overflow:hidden}
img{display:block;width:100%;height:100%;object-fit:cover}figcaption{padding:8px 12px 12px}
.top{display:flex;justify-content:space-between;gap:10px;font-variant-numeric:tabular-nums}.top b{color:#e6bd6c}.cam{color:#b5ad9f;font-size:14px}
.warn{color:#ffb09c;font-weight:600}.see{margin:2px 0}
@media(max-width:760px){.grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}figcaption{padding:7px 9px 10px}}
@media print{body{background:#fff;color:#111}figure{break-inside:avoid;background:#fff}h2,.top b{color:#6b4c0c}header p,h2 span,.cam{color:#444}}"""


def clock(at):
    return f"{int(at) // 60}:{at % 60:04.1f}".removesuffix(".0")


def picture(folder, value):
    """The still for a shot, or None when nobody has made one yet."""
    value = value if isinstance(value, dict) else {"file": value}
    if not text(value.get("file")):
        return None
    with Image.open(folder / value["file"]) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
    return crop(im, value["box"]) if value.get("box") else im


def embed(im):
    im = im.copy()
    im.thumbnail((800, 800))
    out = io.BytesIO()
    im.save(out, "JPEG", quality=76)
    return "data:image/jpeg;base64," + base64.b64encode(out.getvalue()).decode()


def page(data, folder, only=""):
    ratio = text(data.get("format")) or "16:9"
    title, at, body, seen, missing, total, repeats = text(data.get("title")) or "Storyboard", 0, [], [], 0, 0, 0
    groups = []
    for clip in data["clips"]:
        key = (text(clip.get("scene")), text(clip.get("design")))
        if not groups or groups[-1][0] != key:
            groups.append((key, []))
        groups[-1][1].append(clip)
    for (scene, design), clips in groups:
        chosen = (data.get("designs") or {}).get(design) or {}
        begin, cells = at, []
        for clip in clips:
            for n, shot in enumerate(clip.get("shots") or [], 1):
                name, length = f"{clip.get('id')}/{n}", shot.get("seconds") or 0
                im = picture(folder, shot.get("draft") or shot.get("keyframe"))
                start, at = at, at + length
                if only and scene != only:
                    continue
                total += 1
                note = ""
                if im:
                    now = tiles(im)
                    twin = next((t for t, old in seen if same_backdrop(old, now) > SAME_BACKDROP), None)
                    seen.append((name, now))
                    if twin:
                        repeats += 1
                        note = f'<p class="see warn">ฉากหลังซ้ำกับ {escape(twin)}</p>'
                missing += im is None
                look = f'<img src="{embed(im)}" alt="{escape(text(shot.get("reveals")) or name)}">' if im else "ยังไม่มีภาพร่าง"
                camera = " · ".join(filter(None, (pick(shot, p) for p in ("size", "angle", "move"))))
                cells.append(f'<figure{" class=key" if shot.get("key") else ""}><div class="pic">{look}</div><figcaption>'
                             f'<div class="top"><b>{escape(name)}</b><span>{clock(start)}–{clock(at)}</span></div>'
                             f'<p class="see">{escape(text(shot.get("reveals")) or "ยังไม่ได้บอกว่าเห็นอะไร")}</p>{note}'
                             f'<div class="cam">{"ภาพจำของซีน · " if shot.get("key") else ""}{escape(camera)}</div></figcaption></figure>')
        if not cells:
            continue
        poster = picture(folder, chosen.get("poster"))
        if poster:
            cells.append(f'<figure class="key"><div class="pic"><img src="{embed(poster)}" alt="ภาพจำของซีน"></div>'
                         '<figcaption><b>ภาพจำของซีน</b></figcaption></figure>')
        state = "เลือกแล้ว" if text(chosen.get("ok")) else "รอคุณเลือก"
        body.append(f'<section><h2>{escape(text(chosen.get("title")) or scene or "-")} <span>{clock(begin)}–{clock(at)} · {state}</span></h2>'
                    f'<p class="change">{escape(text(chosen.get("change")) or "ยังไม่ได้บอกว่าซีนนี้เปลี่ยนจากอะไรเป็นอะไร")}</p>'
                    f'<div class="grid" style="--n:{4 if len(cells) in (4, 7, 8) or len(cells) > 9 else min(len(cells), 3)}">{"".join(cells)}</div></section>')
    if not body:
        raise ValueError(f"ไม่พบซีน {only}" if only else "ยังไม่มี shots ในแผน")
    facts = [f"{len(body)} ซีน", f"{total} ช็อต", clock(at), text(data.get("model")), ratio, f"มีภาพแล้ว {total - missing}/{total}"]
    facts += [f"ฉากหลังซ้ำ {repeats}"] if repeats else []
    html = (f'<!DOCTYPE html><html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{escape(title)}</title><style>{CSS}</style></head><body style="--ratio:{escape(ratio.replace(":", "/"))}">'
            f'<header><h1>{escape(title)}</h1><p>{escape(" · ".join(filter(None, facts)))}</p></header><main>{"".join(body)}</main></body></html>')
    return html, total, missing, repeats


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("project", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--scene", default="", help="one scene only")
    args = ap.parse_args()
    try:
        if args.out.suffix.lower() not in (".html", ".htm"):
            raise ValueError("ไฟล์ปลายทางต้องลงท้าย .html")
        data = json.loads(args.project.read_text(encoding="utf-8"))
        html, total, missing, repeats = page(data, args.project.resolve().parent, args.scene)
        args.out.write_text(html, encoding="utf-8")
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    print(f"STORYBOARD {args.out}  {total} ช็อต | ยังไม่มีภาพ {missing} | ฉากหลังซ้ำ {repeats}")
    print("NEXT: " + ("ทำภาพร่างที่ขาดก่อนส่งให้ user" if missing else "ส่งหน้านี้ให้ user ดูและเลือก"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
