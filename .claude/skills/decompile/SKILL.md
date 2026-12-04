---
name: decompile
description: Decompile and match a WRBS translation unit or function in wrbs-decomp, then record any new MWCC pattern in docs/matching/. Use when asked to decompile, match, or keep working on a TU or function.
---

# Decompile a WRBS TU or function

Target: $ARGUMENTS

`CLAUDE.md` in wrbs-decomp (goal, evidence, fakematches, comment markers) applies throughout; this skill is the working loop.

## Before you start

1. Read `docs/matching-notes.md` (the core) and `docs/matching/tools.md`.
   Always read `tools.md`: it lists the useful tools that already exist (`func_diff.py`, `rewrite_search.py`, `try_variants.py`, `score_unit.py`, `dump_data.py`...)
   Don't open the other topic files in `docs/matching/` yet: open one when your diff shows its symptom.
2. Find the TU in `configure.py` and `config/GWRE01/splits.txt`, and check `todo.md` for notes on it.
   When the target is not one TU (low hanging fruit, near-misses), start with `tools/near_misses.py`: it ranks every function of the nonmatching units by its wrong lines and kind of difference, and lists the missing functions; check the source's `TODO` on each before you work on it, since many record what was already tried.
   For a function that was tried before, also run `tools/variant_ledger.py replay <unit> <function>`: it scores the spellings earlier sessions tried, alone and in pairs, on today's source.
   What a `TODO` lists as tried was measured one change at a time on the source of that day, so a change it says did nothing can still be half of a match: combine it with your new changes (`replay --with <variants.py>`) rather than ruling it out.
3. For structs, look in `include/wr/` first, then in `../headers/types/<Name>.h` (Ghidra's layout with exact offsets; `INDEX.md` there to find a type by description or size), before writing a new one.
   For a type that's missing there or changed since the last export, ask Ghidra through the MCP.
   Turning a Ghidra struct into a project header is in the Headers section of `docs/matching/headers-and-sdk.md`.

## Precompute the brief

Run `../venv/Scripts/python.exe tools/tu_brief.py <unit>` at the start of the session, before anything else.
It writes `build/brief/<unit>.md` (functions smallest first, with address, size, match status, callees, data symbols, `todo.md` mentions) and `build/brief/<unit>.m2c.c` (m2c drafts of the functions that don't match yet, with `src/<unit>.c` as context; `--all` drafts every function).
Status is `no` (not in `src/`), `match`, or how many asm lines differ: a function that is in `src/` may still need work.
Rerun it to refresh the status after a batch of functions, not after each one.
Read the table, then read the drafts a few functions at a time.
Do the functions in the table's order, but do a unit-local callee before its callers (the bold names).
Don't explore the unit with Ghidra or one-off greps: the brief replaces that, and every big tool result is paid for again on each later call.

## Keep Ghidra decompiles out of the loop

The m2c draft plus the asm are the working material.
Use Ghidra only for what they can't answer: a struct layout missing from `../headers/types`, the xrefs of a global, or a rename.
Don't call `decompile_function*` to compare against m2c or to read a function that m2c already drafted.

## The loop, per function

1. Take the draft from `build/brief/<unit>.m2c.c`.
   For one function again after the source changed, use `tools/m2c.py <unit> <function>`.
   Read the asm, not just the draft.
2. Build and diff with `tools/func_diff.py <unit> <function>`: it runs ninja itself and prints the compiler error if the build fails.
   Its last line counts the wrong lines, and the count in parentheses ignores symbol names, which is what is left in a unit whose data isn't split yet.
   To find which statement a structural difference comes from, `tools/mwcc_explain.py <unit> <function> --diff` labels each instruction of the diff with its source line and counts the differences by line.
3. When only registers differ, use `tools/func_shape.py`.
   `tools/score_unit.py <unit>` scores the whole TU.
   When the structure matches but registers, an extra `mr`/`fmr` or the frame don't, run `tools/mwcc_explain.py <unit> <function>` before guessing: it says which local each wrong register belongs to and why the compiler gave it that register, which declaration orders would give the original's registers (or that none does, so stop trying orders), why a copy stayed, and what fills our frame (see "Asking the compiler" in `docs/matching/tools.md`).
   When instructions differ (one too many or too few, another order, an extra copy), run `tools/mwcc_whatif.py <unit> <function>`: it reverses the compiler's decisions one at a time and names the one the original made differently, such as a CSE it didn't do (see "Reversing the compiler's decisions" in `docs/matching/tools.md`).
   Read its `why:` lines and its near misses before trying spellings: they say what the compiler checked (a write, a call or another path in between; how often a variable is read; a type), so they tell which source change can give the original's choice, and the near misses cover a value that the original reuses and ours computes again.
   When the differences bunch on the statements around one place (a long straight-line function, a call, a label), run `tools/mwcc_explain.py <unit> <function> --blocks`: the scheduler never crosses a block boundary, and it says where code generation cut the blocks and why the merge pass kept them apart.
   When the instructions are the original's in another order, run `tools/mwcc_sched.py <unit> <function>` before any search over statement orders.
   Read each block's `VERDICT` first: from every statement order tried in its model, with the registers each gives, it says whether an order fixes the block (`FIXABLE`, `PARTLY`), none does (`NOT FIXABLE`), or it `CAN'T TELL` and why (code hoisted out of loops, for one).
   The scheduler picks after it are the detail behind the verdict, not a verdict: a `PRIORITY` against the proxy doesn't mean no order helps.
   Compile only its best orders (`--compile K`; see "Explaining an instruction order" in `docs/matching/tools.md`).
   Base your next change on what they report, and say in the `TODO` what they showed when the function stays nonmatching.
   Say it in words, without the decision numbers (`sched#71`, `bcopy#5`) or virtual registers: those change with any edit and mean nothing to a reader.
4. Fix in the order of "Where to start" in the core, one change per rebuild.
   Open the topic file that the core's table names for the symptom.
5. When guesses run out: `tools/rewrite_search.py <unit> <function>` first (about a minute; it tries the source rewrites from `docs/matching/` and their combinations, and ranks what lowers the score), then `tools/try_variants.py` for your own ideas (a VARIANTS file of text replacements, every declaration order, or every legal order of a block of statements with `--permute-block`; see "Trying variants" in `docs/matching/tools.md`) instead of a scratch script of your own, then the permuter (`docs/matching/permuter.md` for how long to run it), then `refs/mwcc` to understand a decision that `mwcc_explain.py` reports.
   A rewrite_search result is a candidate, not proof: check its `check:` caveats and the Fakematches section before you keep it, and see `docs/matching/tools.md` for how to read its output.
6. Stop when a function stalls with no new evidence: leave it nonmatching with a `TODO` that says what is left, and move on.
   Add the spellings you tried to its ledger, so a later session can combine them: `tools/variant_ledger.py add <unit> <function> <variants.py>` for each variants file you used (`--fakematch` for the ones left out as fakematches), and commit the `variants/` file with the `TODO`.

Before you call a function done, remove probes, markers and pads that you added for diagnosis, and check it against Fakematches and "A high match % is not correct code" in `CLAUDE.md`.

## Record what you learn

Add a note to the matching topic file when a change in this session showed a compiler or tool behaviour that would help on another function.
Before you add one, grep `docs/matching/` for it.
If a note already covers it, don't add your function as another case: a second example only helps when it shows a variant that the rule doesn't cover, and then reword the rule (or swap in your example if it is clearer).
If your result contradicts the note, fix the note.

- Only measured results: a spelling that changed the asm, with the before and after wrong-line count when you have it.
  Not guesses, and not facts about this TU's data (those belong in commit messages or `todo.md`).
- Put it where someone with the same symptom would look, using the core's table, even if you found it while fixing something else.
  Register cases go in the section of the register case log for the source change that fixed them (`docs/matching/regalloc-case-log.md` lists the sections and their files).
- Write it like the existing notes: a bold lead-in that names the asm shape, then `Seen here:` with the source that matched and the function in parentheses.
  One sentence per line.
- A result that was not solved is worth a note too, marked "not solved", in one or two lines: the shape, the function, and that its `TODO` lists what was tried.
- A rewrite that `tools/rewrite_search.py` already tries needs no new note; a new source-level fix that it doesn't try is worth adding to it as a kind (see its docstring).
- If a topic file passes about 25 KB, split it by symptom and update the core's table.

## End of turn

Report:

- the functions that match, and those left nonmatching with what is left,
- the hard calls (ambiguous structure, uncertain names, shared header changes),
- every spelling kept mainly because it lowered the count (an assignment in a condition, a new local or helper, an order or cast with no other reason, `PAD_STACK`): the line as committed, the plain spelling you would write without the score, the count with each, and its evidence beyond the score (or "none"),
- each note added or changed in `docs/matching/`, one line each, so the user can review them,
- Ghidra renames, in the format of the project `CLAUDE.md`.
