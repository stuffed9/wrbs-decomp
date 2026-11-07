---
name: decompile
description: Decompile and match a WRBS translation unit or function in wrbs-decomp, then record any new MWCC pattern in docs/matching/. Use when asked to decompile, match, or keep working on a TU or function.
---

# Decompile a WRBS TU or function

Target: $ARGUMENTS

`CLAUDE.md` in wrbs-decomp (goal, evidence, fakematches, comment markers) applies throughout; this skill is the working loop.

## Before you start

1. Read `docs/matching-notes.md` (the core, about 4 KB).
   Don't open the topic files in `docs/matching/` yet: open one when your diff shows its symptom.
2. Find the TU in `configure.py` and `config/GWRE01/splits.txt`, and check `todo.md` for notes on it.
3. For structs, look in `include/wr/` first, then in `../headers/types/<Name>.h` (Ghidra's layout with exact offsets; `INDEX.md` there to find a type by description or size), before writing a new one.
   For a type that's missing there or changed since the last export, ask Ghidra through the MCP.
   Turning a Ghidra struct into a project header is in the Headers section of `docs/matching/headers-and-sdk.md`.

## The loop, per function

1. Draft with `../venv/Scripts/python.exe tools/m2c.py <unit> <function>`, then read the asm, not just the draft.
2. Build with `../venv/Scripts/ninja.exe`.
3. Diff with `tools/func_diff.py`; when only registers differ, use `tools/func_shape.py`.
   `tools/score_unit.py <unit>` scores the whole TU.
4. Fix in the order of "Where to start" in the core, one change per rebuild.
   Open the topic file that the core's table names for the symptom.
5. When guesses run out: `tools/try_variants.py` first, then the permuter (`docs/matching/permuter.md` for how long to run it), then `refs/mwcc`.
6. Stop when a function stalls with no new evidence: leave it nonmatching with a `TODO` that says what is left, and move on.

Before you call a function done, remove probes, markers and pads that you added for diagnosis, and check it against Fakematches and "A high match % is not correct code" in `CLAUDE.md`.

## Record what you learn

Add a note to the matching topic file when a change in this session showed a compiler or tool behaviour that would help on another function.
Before you add one, grep `docs/matching/` for it: if a note covers it, add your function as another case, or fix the note if your result contradicts it.

- Only measured results: a spelling that changed the asm, with the before and after wrong-line count when you have it.
  Not guesses, and not facts about this TU's data (those belong in commit messages or `todo.md`).
- Put it where someone with the same symptom would look, using the core's table, even if you found it while fixing something else.
  Register cases go in the section of `docs/matching/regalloc-case-log.md` for the source change that fixed them.
- Write it like the existing notes: a bold lead-in that names the asm shape, then `Seen here:` with the source that matched and the function in parentheses.
  One sentence per line.
- A result that was not solved is worth a note too, marked "not solved".
- If a topic file passes about 25 KB, split it by symptom and update the core's table.

## End of turn

Report:

- the functions that match, and those left nonmatching with what is left,
- the hard calls (ambiguous structure, uncertain names, shared header changes),
- each note added or changed in `docs/matching/`, one line each, so the user can review them,
- Ghidra renames, in the format of the project `CLAUDE.md`.
