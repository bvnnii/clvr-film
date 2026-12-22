# Optional deterministic shot-plan check

Use only for a sequential edited video plan where continuity bookkeeping is complex. This script reads a separate JSON manifest and does not generate or edit prompts, inspect images, verify dialogue time feasibility, or prove the physical correctness of any movement. A PASS means the declared data agree, not that the generator will obey the plan. Always review the actual text and visual evidence as well. Alternative still views of the same instant are not sequential shots.

## Manifest contract

- `scene_id`: unique scene label. `total_duration_s`: intended final edited duration (seconds, not generation length before trimming).
- `locks`: nonempty object of invariant scene facts; each shot copies it into `lock_snapshot`. Store variable facts in state instead.
- `state_keys`: unique labels of relevant mutable facts (e.g. hand contact, seating, cup placement, weather, extra locations). Every `entry` and `exit` must have exactly these keys. Use JSON values; use the same spelling/types throughout. Track only relevant known/planned facts.
- `dialogue`: expected ordered array of exact `{"speaker":"…","line":"…"}` entries, empty for none. Each shot supplies its own contiguous portion in order. Unspoken actions do not count.
- Each shot: `id`, positive `duration_s`, nonblank `prompt`, `lock_snapshot`, `entry`, `exit`, `changes` (changed state key → visible cause/reason), `boundary`, `boundary_changes`, `dialogue`, `camera`.
- Boundaries: first `start`; `cut` matches previous exit state but permits another camera setup; `continue` also matches previous camera end; `time_jump` includes a nonblank `jump_reason` and `boundary_changes` for each changed state. Otherwise boundary_changes is empty.
- Camera start/end are four nonblank consistent **labels**: `position`, `orientation`, `focal`, `focus`. Describe labels in real scene terms, not left/right of screen. Modes and endpoint changes: `static` none; `pan_tilt` orientation only; `translation` position only; `translation_rotation` both position and orientation; `zoom` focal only; `rack_focus` focus only; `dolly_zoom` position and focal; `combined` one or more with separately reviewed motion. Endpoint-returning moves are not represented by this simplified checker: use manual path review rather than falsify endpoints. A fixed focal length is not proof of physical translation, and reciprocal scale in a dolly zoom requires manual checks.

## Minimal example

```json
{
  "scene_id": "cafe-example",
  "total_duration_s": 10,
  "locks": {"seat_map":"Mali west seat, Fah east seat", "key_source":"north window"},
  "state_keys": ["contact"],
  "dialogue": [{"speaker":"Mali","line":"อยู่ต่ออีกหน่อยได้ไหม"}],
  "shots": [
    {
      "id":"A", "duration_s":5, "boundary":"start", "boundary_changes":{},
      "lock_snapshot":{"seat_map":"Mali west seat, Fah east seat","key_source":"north window"},
      "entry":{"contact":"separate hands"}, "exit":{"contact":"separate hands"}, "changes":{},
      "dialogue":[{"speaker":"Mali","line":"อยู่ต่ออีกหน่อยได้ไหม"}],
      "camera":{"mode":"static","start":{"position":"south two-shot","orientation":"north","focal":"normal","focus":"Mali"},"end":{"position":"south two-shot","orientation":"north","focal":"normal","focus":"Mali"}},
      "prompt":"Static two-shot from south of the table, Mali asks Fah to stay; both hands remain separate."
    },
    {
      "id":"B", "duration_s":5, "boundary":"cut", "boundary_changes":{},
      "lock_snapshot":{"seat_map":"Mali west seat, Fah east seat","key_source":"north window"},
      "entry":{"contact":"separate hands"}, "exit":{"contact":"Fah right hand rests on Mali left"}, "changes":{"contact":"Fah reaches across the table and gently rests her right hand on Mali's left."},
      "dialogue":[],
      "camera":{"mode":"static","start":{"position":"south table insert","orientation":"tabletop","focal":"close","focus":"hands"},"end":{"position":"south table insert","orientation":"tabletop","focal":"close","focus":"hands"}},
      "prompt":"Tight static insert of tabletop; Fah gently places her right hand over Mali's left, then both stay still."
    }
  ]
}
```

Run from the skill root, using Python 3 (standard library only):

```sh
python3 scripts/validate_shot_plan.py /path/to/plan.json
```

Exit 0: declared consistency passes. Exit 1: mismatch or malformed input. Fix the actual plan, not just the manifest. If the images or dialogue are unavailable, do not invent a claim of visual validation. No output file is written.

## Quality gate

- Manifest JSON ผ่าน validate_shot_plan.py exit 0 ก่อนถือว่า consistent
- แก้ plan จริง ไม่ใช่แค่แก้ manifest ให้ผ่าน
- ไม่อ้างว่าตรวจ visual consistency จริงถ้าไม่ได้ดูภาพ/คลิป
- ไม่เขียน output file — script รายงาน stdout เท่านั้น
