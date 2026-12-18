---
name: decomp-queue
description: Work through the persistent decompilation queue (decompilation_queue.md), taking only functions with something new to try (open with a lead, or improved) and leaving stuck ones parked.
disable-model-invocation: true
---

# Decompilation queue

`decompilation_queue.md` lists every nonmatching function, in every version of the game, with its attempts, the date of the last one, a status, an optional group and an optional lead.
`tools/decomp_queue.py` writes it: never edit the table by hand.
Its docstring has the full usage; the commands below are all you need.
Run them from `wrbs-decomp` with `../venv/Scripts/python.exe`.

Statuses:

- `open`: not tried yet, or reopened with a lead.
- `improved`: the last attempt lowered the count and there are ideas left.
- `stuck`: no new idea left; the source `TODO` says what was tried.
  Stuck functions are parked: `pick` never returns them.
- `data-blocked`: only data differs (pool offsets from a `...bss.0`/`...data.0` base, `addis; subi` against `addi` for a pooled string, labels), so nothing in the code can fix it until the unit's data is split. These are never picked; `refresh` reopens them when their count changes.

The `proof` column is `tools/asm_equiv.py`'s verdict for the functions whose instructions match with registers masked.
`equiv` means the code is proven to compute the same as the original, and only the register numbering is left.
`differs` means some value comes from another instruction: the source's shape differs, or it is a bug.

## Versions

Each row is one function in one version: `GWRE01` (US), `GWRJ01` (Japan), `WR0925KUS` (the US kiosk demo) or `GWRP01` (Europe).
In `GWRE01` the queue takes the units marked NonMatching or Equivalent; in the other versions, every unit that the version doesn't link from source yet (`MatchingFor()` in `configure.py`), SDK and libraries included.
Read `docs/versions.md` before working on another version: one source builds every version, and what changed between builds goes in `#if VERSION` blocks, written as ranges when later builds kept the change.

- A function queued in several versions comes out of `pick` as one pick with all its rows: fix it once, for all of them.
- `build.ninja` holds one version at a time: `configure.py --version V` before `tools/func_diff.py <unit> <fn> --version V`, and `configure.py` again to go back to `GWRE01`.
  `tools/near_misses.py --version V [<unit>...]` configures, scans and restores by itself.
- A `missing` row named `fn_<address>` is a function that the port couldn't name: name it in `config/<V>/symbols.txt` (from the SDK, PAL's names, or the US function it replaced) before writing it.
- A `(unit)` row of kind `data` is a unit whose functions all match there but which isn't linked: check it and link it as "Matching status" in `docs/versions.md` says; `nocompile` means its source doesn't compile for that version.
- Before committing a change to shared source, run `tools/check_versions.py`: every version must still build its original DOL.

A group is a family with one shared cause (`palettes`, `weather-fades`, `rider-anim-last-frame`): it is picked whole and counts as one pick.

A lead is a one-line reason to try a function again that its last attempt didn't have: a rule recorded in `docs/matching/`, a new tool, a sweep hit (such as `print_probe.py`), a fix in another function with the same symptom, or a change of its count.
It is the only way a stuck function goes back to `open`, and the next attempt uses it up.
Every function in the queue has had many attempts, and retrying stuck ones with nothing new stopped paying off: the matches since came from sweeps and from rules that applied to several functions at once.

## 1. Refresh and pick

1. `tools/decomp_queue.py refresh`: rebuilds the queued units of every version (configuring for each, then restoring), updates the counts, drops what matches now and adds new nonmatching functions.
   A stuck function whose count changed goes back to `open`, with the change as its lead.
   Mention the functions it removed or put back to `open`.
2. `tools/decomp_queue.py pick N`, with N from the user's arguments, or 5 (`--version V` when the user names a version).
   The order is `open` before `improved`, then proven functions (`equiv`) last, then the fewest lines left to fix, then the fewest attempts.
   Take the picks in that order; don't swap in other functions.
3. When `pick` returns fewer than N, work on fewer: never fill the session with stuck functions.
   When it returns nothing, say so, and stop, with the parked count from its last line.

## 2. Decompile

Invoke the `decompile` skill once, with the picked functions as its target, and follow its loop for each pick.
Before you work on a function, read the `TODO` above it: it records what was already tried, so don't repeat that.
When it has a lead (in `pick`'s output), start with the lead.
For a proven function (`proven equivalent` in `pick`'s output), start with `tools/mwcc_explain.py <unit> <fn> --bands`: when it finds no exact order, write that in the `TODO` and `record stuck` it, without trying local tweaks (see "When only registers differ, prove it first" in `CLAUDE.md`).
Work on a group together: one fix usually applies to every member.
Give each function a fair try, but when it stalls with no new idea, write or update its `TODO` and go to the next pick.

When a fix shows a pattern that may also fix other functions of the same TU (the same snippet, the same kind of difference, a `TODO` that names the same symptom), try it on them too, even though they were not picked.
`tools/score_unit.py <unit>` shows which ones it changes.
Record each function that you tried this way as in step 3, and list them in the report apart from the picks.

When a finding may apply to a queued function that you won't try this session, in any unit, reopen it so the next session takes it: `tools/decomp_queue.py reopen <unit>:<fn> --lead "<what to try, and where it comes from>"`.
A lead says what is new, like "pointer-cast store stops the load CSE (wrMain main, scheduling.md)"; "might work now" is not a lead.

## 3. Record each result

Right after each function, record it, so a session that ends early still leaves the queue right:

- Matched: `tools/decomp_queue.py record keep <fn>`. The script sees the match and removes the function.
- Lower count, ideas left: `record improved <fn>`.
- Higher count from a change kept under "The count is a guide, not the goal" in `CLAUDE.md`: `record improved <fn> --note "<what it fixed>"`.
- No new idea: `record stuck <fn>`.
- Not finished, but a concrete next step left untried (for example a session that ends early): `record open <fn> --lead "<the next step>"`.
- Only data differs: `record data-blocked <fn> --note "<unit> .data not split"`.
- A family found: `record <status> <fn> <fn>... --group <name>`.

`--note` takes one short line (a pointer, like "registers only" or "frame 0x10 too small").
The reasons go in the `TODO` above the function, as `CLAUDE.md` says.
Use `<unit>:<fn>` when the script says that a name is in several units.
A name without a version records every version's row of the function; prefix it with the version (`GWRP01:<unit>:<fn>`) to record one.

## 4. Finish

1. Run `tools/decomp_queue.py refresh` once more: fixes to shared headers or helpers can match or change other functions.
   Run `tools/check_versions.py` too.
2. Commit `decompilation_queue.md` with the source and notes of the session, in the same commit.
3. Report as the `decompile` skill says, plus:
   - the picks, and the status each one got,
   - the functions that matched as a side effect (removed by the last refresh),
   - the functions you reopened, with their leads,
   - the queue's totals line (the line above the table).
