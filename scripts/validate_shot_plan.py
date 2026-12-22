#!/usr/bin/env python3
"""Read-only consistency checks for a declared sequential video shot plan."""
import argparse
import json
import math
import sys
from pathlib import Path

CAM_FIELDS = {"position", "orientation", "focal", "focus"}
MODES = {
    "static": (set(), set()),
    "pan_tilt": ({"orientation"}, {"orientation"}),
    "translation": ({"position"}, {"position"}),
    "translation_rotation": ({"position", "orientation"}, {"position", "orientation"}),
    "zoom": ({"focal"}, {"focal"}),
    "rack_focus": ({"focus"}, {"focus"}),
    "dolly_zoom": ({"position", "focal"}, {"position", "focal"}),
    "combined": (set(), CAM_FIELDS),
}


def nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def same(a, b):
    # Preserve JSON types (including bool vs number).
    return json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)


def duration(value):
    return type(value) in (int, float) and math.isfinite(value) and value > 0


def validate(plan):
    errors = []

    def check(ok, message):
        if not ok:
            errors.append(message)
        return ok

    def changes(before, after, reasons, label):
        if not isinstance(before, dict) or not isinstance(after, dict):
            return
        diff = {k for k in before.keys() | after.keys()
                if k not in before or k not in after or not same(before[k], after[k])}
        check(isinstance(reasons, dict) and set(reasons) == diff
              and all(nonblank(v) for v in reasons.values()),
              f"{label}: reasons must match every changed state key: {sorted(diff)}")

    def dialogue_ok(lines):
        return isinstance(lines, list) and all(
            isinstance(line, dict) and set(line) == {"speaker", "line"}
            and nonblank(line["speaker"]) and nonblank(line["line"]) for line in lines
        )

    if not isinstance(plan, dict):
        return ["plan must be an object"]
    check(nonblank(plan.get("scene_id")), "scene_id missing")
    locks = plan.get("locks")
    check(isinstance(locks, dict) and bool(locks), "locks must be a nonempty object")
    keys = plan.get("state_keys")
    if not check(isinstance(keys, list) and bool(keys) and all(nonblank(k) for k in keys)
                 and len(set(keys)) == len(keys), "state_keys must be unique nonempty strings"):
        return errors
    keys = set(keys)
    expected = plan.get("dialogue")
    check(dialogue_ok(expected), "dialogue must be an array of speaker/line objects")
    total = plan.get("total_duration_s")
    check(duration(total), "total_duration_s must be positive and finite")
    shots = plan.get("shots")
    if not check(isinstance(shots, list) and bool(shots), "shots must be a nonempty array"):
        return errors
    prev_exit, prev_cam = None, None
    sum_s, ids, lines = 0, set(), []
    for idx, shot in enumerate(shots):
        label = f"shot[{idx}]"
        if not isinstance(shot, dict):
            errors.append(f"{label}: must be an object")
            prev_exit, prev_cam = None, None
            continue
        sid = shot.get("id")
        if check(nonblank(sid) and sid not in ids, f"{label}: invalid or duplicate id"):
            ids.add(sid)
            label = sid
        d = shot.get("duration_s")
        if check(duration(d), f"{label}: invalid duration"):
            sum_s += d
        check(nonblank(shot.get("prompt")), f"{label}: empty prompt")
        check(same(shot.get("lock_snapshot"), locks), f"{label}: lock snapshot differs")
        entry, end = shot.get("entry"), shot.get("exit")
        for field, state in (("entry", entry), ("exit", end)):
            check(isinstance(state, dict) and set(state) == keys,
                  f"{label}: {field} must contain exactly state_keys")
        changes(entry, end, shot.get("changes"), f"{label}: within-shot changes")
        boundary = shot.get("boundary")
        bchanges = shot.get("boundary_changes")
        if idx == 0:
            check(boundary == "start" and bchanges == {}, f"{label}: first boundary must be start")
        elif boundary in ("cut", "continue"):
            check(bchanges == {}, f"{label}: unexpected boundary_changes")
            check(same(prev_exit, entry), f"{label}: entry differs from preceding exit")
        elif boundary == "time_jump":
            check(nonblank(shot.get("jump_reason")), f"{label}: time jump needs jump_reason")
            changes(prev_exit, entry, bchanges, f"{label}: time jump")
        else:
            errors.append(f"{label}: invalid boundary")
        shot_lines = shot.get("dialogue")
        if check(dialogue_ok(shot_lines), f"{label}: invalid dialogue"):
            lines.extend(shot_lines)
        camera = shot.get("camera")
        valid_camera = isinstance(camera, dict)
        if valid_camera:
            start, stop = camera.get("start"), camera.get("end")
            mode = camera.get("mode")
            valid_camera = (isinstance(mode, str) and mode in MODES
                            and all(isinstance(p, dict) and set(p) == CAM_FIELDS
                                    and all(nonblank(v) for v in p.values()) for p in (start, stop)))
        if check(valid_camera, f"{label}: invalid camera fields or mode"):
            diff = {k for k in CAM_FIELDS if start[k] != stop[k]}
            required, allowed = MODES[mode]
            check(required <= diff <= allowed and (mode != "combined" or bool(diff)),
                  f"{label}: camera changes {sorted(diff)} contradict mode {mode}")
            if boundary == "continue":
                check(same(prev_cam, start), f"{label}: continuing camera does not match preceding end")
            prev_cam = stop
        else:
            prev_cam = None
        prev_exit = end
    if duration(total):
        check(math.isclose(sum_s, total, rel_tol=0, abs_tol=1e-6),
              f"duration mismatch: shots={sum_s:g}, expected={total:g}")
    check(same(lines, expected), "dialogue order, text or speaker differs from plan")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    args = parser.parse_args()
    try:
        def reject_constant(value):
            raise ValueError(f"invalid JSON constant: {value}")
        def unique_object(pairs):
            obj = {}
            for key, value in pairs:
                if key in obj:
                    raise ValueError(f"duplicate JSON key: {key}")
                obj[key] = value
            return obj
        plan = json.loads(args.plan.read_text(encoding="utf-8"),
                          parse_constant=reject_constant, object_pairs_hook=unique_object)
        errors = validate(plan)
    except (OSError, ValueError, UnicodeError, OverflowError, RecursionError) as exc:
        errors = [str(exc)]
    if errors:
        print(f"FAIL ({len(errors)}):")
        for error in errors:
            print(f"- {error}")
        return 1
    print("PASS: declared sequence consistency only; visual/semantic review still required.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
