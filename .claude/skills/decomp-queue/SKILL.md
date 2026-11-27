---
name: decomp-queue
description: Work through the persistent decompilation queue (decompilation_queue.md), so that each session takes the least-tried functions instead of the same hard ones.
disable-model-invocation: true
---

# Decompilation queue

`decompilation_queue.md` lists every nonmatching game function with its attempts, the date of the last one, a status and an optional group.
`tools/decomp_queue.py` writes it: never edit the table by hand.
Its docstring has the full usage; the commands below are all you need.
Run them from `wrbs-decomp` with `../venv/Scripts/python.exe`.

Statuses:

- `open`: not tried yet, or worth another try.
- `improved`: the last attempt lowered the count and there are ideas left.
- `stuck`: no new idea left; the source `TODO` says what was tried.
- `data-blocked`: only data differs (pool offsets from a `...bss.0`/`...data.0` base, `addis; subi` against `addi` for a pooled string, labels), so nothing in the code can fix it until the unit's data is split. These are never picked; `refresh` reopens them when their count changes.

A group is a family with one shared cause (`palettes`, `weather-fades`, `rider-anim-last-frame`): it is picked whole and counts as one pick.

## 1. Refresh and pick

1. `tools/decomp_queue.py refresh`: rebuilds the NonMatching units, updates the counts, drops what matches now and adds new nonmatching functions.
   Mention the functions it removed or put back to `open`.
2. `tools/decomp_queue.py pick N`, with N from the user's arguments, or 5.
   The order is fewest attempts, then `open` before `improved` before `stuck`, then the fewest lines left to fix.
   Take the picks in that order; don't swap in other functions.

## 2. Decompile

Invoke the `decompile` skill once, with the picked functions as its target, and follow its loop for each pick.
Before you work on a function, read the `TODO` above it: it records what was already tried, so don't repeat that.
Work on a group together: one fix usually applies to every member.
Give each function a fair try, but when it stalls with no new idea, write or update its `TODO` and go to the next pick.

When a fix shows a pattern that may also fix other functions of the same TU (the same snippet, the same kind of difference, a `TODO` that names the same symptom), try it on them too, even though they were not picked.
`tools/score_unit.py <unit>` shows which ones it changes.
Record each function that you tried this way as in step 3, and list them in the report apart from the picks.

## 3. Record each result

Right after each function, record it, so a session that ends early still leaves the queue right:

- Matched: `tools/decomp_queue.py record open <fn>`. The script sees the match and removes the function.
- Lower count, ideas left: `record improved <fn>`.
- Higher count from a change kept under "The count is a guide, not the goal" in `CLAUDE.md`: `record improved <fn> --note "<what it fixed>"`.
- No new idea: `record stuck <fn>`.
- Only data differs: `record data-blocked <fn> --note "<unit> .data not split"`.
- A family found: `record <status> <fn> <fn>... --group <name>`.

`--note` takes one short line (a pointer, like "registers only" or "frame 0x10 too small").
The reasons go in the `TODO` above the function, as `CLAUDE.md` says.
Use `<unit>:<fn>` when the script says that a name is in several units.

## 4. Finish

1. Run `tools/decomp_queue.py refresh` once more: fixes to shared headers or helpers can match or change other functions.
2. Commit `decompilation_queue.md` with the source and notes of the session, in the same commit.
3. Report as the `decompile` skill says, plus:
   - the picks, and the status each one got,
   - the functions that matched as a side effect (removed by the last refresh),
   - the queue's totals line (the line above the table).
