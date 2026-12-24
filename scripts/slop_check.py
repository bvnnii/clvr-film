#!/usr/bin/env python3
"""AI-slop checks for one prompt or for finished clips.

  slop_check.py prompt shot.txt --seconds 8 --proof proof.json      before generating
  slop_check.py prompt still.txt --still --proof proof.json         before making a keyframe
  slop_check.py video S01.mp4 S02.mp4 --sheet sheet.png             before editing

prompt: exit 0 CLEAR, 1 FAIL, 2 unreadable, 3 HOLD (proof missing).
video:  measures and lays frames out for a reviewer; it never says a clip is clean. Exit 0, or 2 if unreadable.
Projects of two or more clips use production_gate.py, which runs the same prompt checks.
Guide: references/ai-slop.md
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import production_gate as gate
from production_gate import Image, ImageDraw, np

FPS = 12


def check_prompt(args):
    prompt = args.file.read_text(encoding="utf-8").strip()
    if not prompt:
        raise ValueError("prompt ว่าง")
    if not args.still and not args.seconds:
        raise ValueError("ใส่ --seconds ความยาวคลิป หรือ --still ถ้าเป็นภาพนิ่ง")
    bare = re.sub(r"Color lock:.*?(?=Look:|\n|$)|Look: [^\n.]*\.", " ", prompt)
    fails = gate.slop_in(bare, args.seconds)
    keys = gate.STILL_CHECKS if args.still else gate.SLOP_CHECKS
    proof = json.loads(args.proof.read_text(encoding="utf-8")) if args.proof else None
    todo = [] if proof is None else gate.proof_gaps(proof, prompt, keys, not args.no_people)
    for m in [*fails, *todo]:
        print(f"FAIL  {m}")
    if proof is None:
        print("HOLD  ยังไม่มี --proof: คัดวลีจาก prompt มาตอบทีละข้อ " + ", ".join(keys))
    verdict = "FAIL" if fails or todo else "HOLD" if proof is None else "CLEAR"
    print(f"PROMPT-SLOP {verdict} [{gate.code(prompt)}]")
    return {"CLEAR": 0, "FAIL": 1, "HOLD": 3}[verdict]


def motion(path):
    """Mean change between frames, 12 a second."""
    raw = gate.run("ffmpeg", "-v", "error", "-i", str(path), "-vf", f"fps={FPS},scale=160:90,format=gray",
                   "-f", "rawvideo", "-")
    a = np.frombuffer(raw, np.uint8).reshape(-1, 90, 160).astype(np.int16)
    return np.abs(np.diff(a, axis=0)).mean(axis=(1, 2))


def check_video(args):
    tiles, lengths = [], []
    for path in args.clips:
        total = gate.seconds_of(path)
        moves = motion(path)
        for n, (a, b) in enumerate(gate.shots_of(path, total), 1):
            part = moves[int(a * FPS) + 2:max(int(b * FPS) - 2, int(a * FPS) + 3)]
            peak, tail = (float(np.percentile(part, 90)), float(part[-9:].mean())) if len(part) else (0, 0)
            lengths.append(b - a)
            note = "  ดูท้ายช็อต: การขยับเหลือน้อย" if b - a > 1.5 and tail < 0.35 * peak else ""
            print(f"{path.name}  ช็อต {n}  {a:.1f}-{b:.1f}s  ยาว {b - a:.1f}s  ท้ายช็อตขยับ {tail / max(peak, .05):.0%} ของช่วงที่แรงสุด{note}")
            for at in (a + .1, a + (b - a) / 3, a + (b - a) * 2 / 3, max(b - .15, a)):
                im = gate.frame(path, min(at, total - .1))
                im.thumbnail((420, 420))
                ImageDraw.Draw(im).text((8, 8), f"{path.stem} {n}  {at:.1f}s", fill="white", stroke_width=2, stroke_fill="black")
                tiles.append(im)
    if len(lengths) >= 4 and np.std(lengths) < 0.2 * np.mean(lengths):
        print(f"ดูจังหวะ: ทุกช็อตยาวใกล้กัน เฉลี่ย {np.mean(lengths):.1f}s")
    if args.sheet:
        w, h = max(t.width for t in tiles), max(t.height for t in tiles)
        page = Image.new("RGB", (w * 4, h * (len(tiles) // 4)), (40, 40, 40))
        for i, t in enumerate(tiles):
            page.paste(t, (w * (i % 4), h * (i // 4)))
        page.save(args.sheet)
        print(f"ภาพเรียงทุกช็อต: {args.sheet}")
    print(f"ตัวเลขใช้ชี้จุดที่ต้องดูเท่านั้น ยังไม่ใช่ผลตรวจ ต้องดูคลิปแล้วตอบ slop ครบ {len(gate.SLOP_CHECKS)} ข้อ")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(required=True)
    p = sub.add_parser("prompt")
    p.add_argument("file", type=Path)
    p.add_argument("--seconds", type=float)
    p.add_argument("--still", action="store_true")
    p.add_argument("--proof", type=Path)
    p.add_argument("--no-people", action="store_true")
    p.set_defaults(go=check_prompt)
    v = sub.add_parser("video")
    v.add_argument("clips", type=Path, nargs="+")
    v.add_argument("--sheet", type=Path)
    v.set_defaults(go=check_video)
    args = ap.parse_args()
    try:
        return args.go(args)
    except (OSError, ValueError, TypeError, IndexError, subprocess.CalledProcessError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
