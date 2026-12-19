# Agent guide for the WRBS decomp

This is the decompilation of Wave Race: Blue Storm (GameCube, `GWRE01`), written in C and compiled with Metrowerks CodeWarrior (MWCC).
The project-wide guide (Ghidra, Dolphin, naming conventions) is `../CLAUDE.md`.
This file is about the decomp itself.

Write `.md` files with one sentence per line.
Markdown joins the lines into one paragraph, and a git diff of a reworded sentence then shows only that line.

## Contents

This file is longer than a first read shows: read all of it, every section below applies.

- [Goal](#goal): a matching decomp, but readable C that the developers could have written comes first.
- [Mindset](#mindset): doubt guesses, leave hard functions nonmatching with a `TODO`, report hard calls.
- [Evidence](#evidence): the ranked kinds of evidence for code, what doesn't count, and when to use a struct.
- [Fakematches](#fakematches): the policy on which spellings we accept, with the user's rulings: the frame, invented helpers, reused variables, dead prints, permuter output.
- [Workflow](#workflow): read `docs/matching-notes.md` first (it points to topic files in `docs/matching/`), how to build and which tools to use.
  - [Matching](#matching): m2c drafts, the order to fix diffs in, markers, reading the MWCC source.
  - [A high match % is not correct code](#a-high-match--is-not-correct-code): logic bugs that hide in the last few percent.
  - [Comments in source](#comments-in-source): `TODO`, `// fabricated` and the other markers, field offset comments.
- [Editing files on Windows](#editing-files-on-windows): shell and encoding traps that empty files or skip edits.

## Goal

We reconstruct C source that compiles to the same bytes as the original game, so the target is a matching decomp.
But the source is the real goal: human-readable C that the NST developers could plausibly have written in 2001.
A match that needs code no developer would write is worth less than an honest nonmatching function.

We can never recover the exact text that the developers wrote, so we aim for what a reasonable programmer would write.
When several spellings compile to the same bytes, pick the one that shows the meaning.
Constants are the common case: write them as the expression a person would think in, not as the decimal that the compiler folded them to.
`1.0f / 16` instead of `0.0625f`, `(f32)(M_PI / 180.0)` instead of `0.017453292f`, `4096 / 360.0f` instead of `11.377778f`.
The exception is values that people do write as decimals: `0.5f`, `0.1f`, `0.01f`, `2.7f`.
Constants that are not simple fractions or pi expressions stay literals.

## Mindset

Get into the heads of the original developers with the evidence that we have: the binary, the compiler's behavior, the SDK and the reference decomps.

When a function stalls on a hard choice and there is no strong evidence, leave it nonmatching, write a `TODO`, and move on.
Evidence often comes later: from a neighboring function, from another TU, from a reference decomp or from Dolphin.
A wrong commitment is harder to undo than a `TODO`.
Use judgment: don't give up early on a function that is still making progress either.

Tell the user about the hard calls (ambiguous structure, an uncertain name, a change to a shared header) at the end of the turn, rather than burying them.

## Evidence

WRBS has no linker map and almost no strings, so we rarely have hard proof of names.
In order of strength, our evidence is:

1. Names from the Dolphin SDK, MusyX and other libraries, matched to `refs/dolsdk2001` or another decomp.
2. Strings in the binary: OSPanic/OSReport messages with function names, and file names.
3. Code that matches a reference decomp's source (see the list in `../CLAUDE.md`).
   Melee and ac-decomp come first: they are launch-era titles with shipped maps.
   Luigi's Mansion has no map, so its names are its decompilers' guesses, not evidence.
4. Runtime behavior seen in Dolphin.
5. How the value is used: what it is passed to, what it is compared with, what sets it.

Our own names (Ghidra, `GWRE01.map`, `symbols.txt`, earlier source) are labels that we gave, often with good reason, but they are deductions.
Ghidra has fallen behind the decomp: the names in `src/`, `include/` and `config/GWRE01/symbols.txt` are usually newer than the names in Ghidra and `GWRE01.map`.
Look for a name in the decomp first, and when the two disagree, prefer the decomp's.
Reference decomps use other MWCC versions and C++: take source-level facts from them (names, field order, control flow), not register or frame details.
A compiler explanation (`mwcc_whatif.py` naming the decision, a search of `mwcc_explain.py`, a rule in refs/mwcc) shows why a spelling compiles as it does, not that the developers wrote it.
Use it to choose between spellings that a person would write as readily as each other, like `if (x)` and `if (x != 0)`, but not as the evidence for one that reads oddly.
When the binary can't decide where a helper or a TU boundary goes, how the code reads is soft evidence: assume that the developers grouped code sensibly (same kind of helper, shared tables), and say that it is soft evidence (ruled 2026-11-30).

**Structs and object boundaries.** Without a map, the data symbols that dtk found and their sizes are guesses too.
A struct is required when the code needs it: an index scaled by the element size, a pointer read at many offsets, a block copy or a pass by value, an allocation of its size, or a pointer that steps from one object into the next (see `docs/matching/pooling.md`).
Statics read at constant offsets from a pooled base usually compile the same as one struct, several arrays or separate variables, so there the choice is readability.
The exception is an address that the IR optimizer can reuse: `&a[2]` or `&s.b` after stores to its fields is a common subexpression, and the address of a separate object is not (see `docs/matching/pooling.md`).
A fabricated struct is fine there when its members belong together and the code reads better with it, like a table of per-course settings: mark it `// fabricated`, like an invented helper.
Don't make one only to cover an address range: a struct of unrelated members, or one that needs a member for padding or an unreferenced word, is worse than separate objects.
Check the data with `tools/check_unit_data.py`; a zero word at the end of a section can be alignment padding, not an object.

## Fakematches

A fakematch is code that compiles to the same bytes but is clearly not what the developers wrote: pointless casts, temporaries with no meaning, odd control flow, compiler tricks.
Don't commit fakematches.
If only a fakematch matches, leave the function nonmatching with a `TODO` that says what is left.
The few functions in `src/` with a marked fakematch (`// fakematch`, `TODO: fakematch, kept to match`) are records of where a search gave up, each kept by the user's decision; they are not precedents, so don't copy their spellings elsewhere, and don't commit a new one.

This section is the project's policy on which spellings we accept, including the user's rulings on cases that the general rules leave open (dated, so that a later ruling can replace one).
`docs/matching/` holds the compiler facts and techniques; when a note there seems to allow something that this section doesn't, this section wins.

- **The frame is not evidence.** A frame difference can be closed in many ways, so a frame match alone says nothing about the source.
  If every instruction matches and only the frame or the `r1` offsets differ, the function is "frame-only": say so, and don't add locals whose only job is the frame.
  A frame that is too small usually means a missing inlined `static` helper, not a missing local (see `docs/matching/stack-frame-inlines.md`).
  To fill frame space, best first (ruled 2026-11-29): a meaningful helper that explains the bytes; then, about tied, an unused local with a reason to think it existed (a copy-paste leftover, like `QvInitDynamicNODVDLOAD`'s `DVDFileInfo`, or one related to the variables that are used) or `PAD_STACK(n)` (from melee), which says "unknown" and is easy to grep; never an unused variable unrelated to anything.
  Near-duplicate helpers that differ only to fix one function's frame don't count as meaningful: use one helper, and `PAD_STACK` in the odd function.
- **When two spellings both match, choose the one that invents nothing.** A plain local beats a new helper, and an existing helper beats a new one.
- **Invented helpers are fine when they are plausible** in a C game codebase, even with one use: mark them `// fabricated` (ruled 2026-11-29).
  UpdateCameraMode13's `GetCubicBezierU(ctrl, out, t, u)`, GetCubicBezier's body with `1 - t` written both as `(1.0f - t)` and as the parameter `u`, was rejected (2026-12-08), then accepted (2026-12-17) once an agent showed that only one inlined body writing `1 - t` both ways gives the original's partial reuse of pos's weights; don't cite it as a precedent.
  Shared code is evidence for a helper: one for an expression that several functions repeat, which still matches in each, is welcome even when no match needs it; a copy that only matches written out rules it out for that copy.
- **A new local is fine when a developer could plausibly have written it, even one used only once**, like `JetSki* skis = JetSkis;` before a loop (UpdateCameraInputAndTargets, ruled 2026-12-07).
  It is suspect when it doesn't fit the rest of the function: it is never read; or it holds a value that the function's other statements still write out (the global or the expression read directly elsewhere); or it is a bare copy of a variable that stays in use (`n = name;`).
  A local that only the compiler's behaviour supports, with no other evidence, is a guess: say so in the function's `TODO`, so that later sessions don't build on it as settled.
  When the binary needs a pointer local but can't say which one, pick the one that the code around it suggests: BuildRegularPose's `leftAnkle` and `rightAnkle`, set next to `pelvisJoint` as wrAnim sets its ankle pointers next to its pelvis, were accepted although any joint pointer read in that block matches (2026-12-16).
- **A deduced `const` on a declaration is fine when another build shows it**: wrMain's `main` declares `extern const GameState NextGameState;` in its own body, which no other C gives, and the same source without the `const` compiles to the PAL build's `main` (accepted 2026-12-17).
- **A declaration placed differently in two builds** was accepted once, where only the register numbering tells them apart and nothing else tried changes it: CheckCollisionWithBreakables' `def`, declared after `breakable` in JP and after `right` from US on (2026-12-19); its `TODO` says it may be a fakematch, so don't cite it as a precedent.
- **Follow the file's own idioms.** A form that no other function in the file or the game uses is suspect.
- **Distrust spellings that the compiler rewards more often than developers wrote them.** Some spellings remove register copies or add a read, so they match far more often than they appear in real code, and a better score is not evidence for them.
  Try the plain spellings first (separate statements, a separate local, a macro), and keep one of these only when no plain spelling matches and it reads naturally:
  - An assignment nested in a ternary or a compound assignment is not a fakematch by itself: `x = (x += 0.01f) > 1.0f ? 1.0f : x;` (RaiseCrouchDip), `a -= (b = a * k);`.
    An assignment nested in other arithmetic is a fakematch, except where the function already stores that way: BuildHoldOnPose's steering base, `dx = ... - (slot->bones[BONE_STEERING_COLUMN].pos.x = base);`, next to its handlebar and hand stores of the same form, was accepted (2026-12-10).
    So was BuildHandstandPose's elbow stored inside each of `ex`, `ey`, `ez` in both arms, `ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = ...) - hand.x;` (2026-12-11): one statement per line puts the scheduler's block cut where the original has it, as `mwcc_explain.py --count` showed, and BuildHoldOnPose in the sibling unit stores the same way.
    The exception covers stores into fields, not a local assigned inside a store: BuildHoldOnPose's `pos.x = target.x + (sx = 5.0f * dir.x);` was rejected (2026-12-16), then accepted (2026-12-17) once an agent showed that only one expression per axis gives the original's load order, next to the function's own nested bone stores; don't cite it as a precedent.
  - Assigning in an `if` or loop condition is fine for a lookup or call tested against NULL or 0, and for arithmetic only where the file already shows the habit; `docs/matching/regalloc-case-log-3.md` (Assignment in a condition) labels each known case.
  - A variable reused for a second value (a "later web", which the compiler colours like a temp) is fine only when both values fit its name and role, like an `anim` holding two anim values or an index holding two indices; across unrelated meanings it is a fakematch (ruled 2026-12-06).
    A scratch `idx` holding a tile's column, its row, then a texel's index, three indices of different kinds, was accepted (WaveLinearizeTexData, 2026-12-17), where separate locals don't match and the new `x` and `y` lines mirror each other.
    Don't cite our own earlier source as evidence that a variable is "already" reused: we wrote it.
  - A dead read is written as `DEBUG_PRINT(...)`, and it is allowed when the message and the values read like something a developer would print at that place; a dead value with no meaning is a fakematch even when it matches (ruled 2026-12-06 and 2026-12-07; the rejected cases and the mechanism are in `docs/matching/dead-values.md`).
    A print of a value that the function itself uses, read at a constant index such as player 0 where the function loops over players, is allowed: a developer testing alone in one player mode would write that (UpdateCameraInputAndTargets' `JetSkis[0].turboFramesLeft`, accepted 2026-12-08).
    A trace placed one line early, which prints a variable before it is set, was accepted once where the function was visibly debugged (CourseSelectCycleCourse, next to its OSReport, 2026-12-08); its `TODO` says it may be a fakematch, so don't cite it as a precedent.
    A trace that copies the right-hand side of the line above it, and so would print the value scaled twice, was accepted once after every plain spelling had been tried (DrawMemCardMessageBox's `(textColor.a * alpha) >> 8`, 2026-12-09, first rejected 2026-12-07); its `TODO` says it may be a fakematch, so don't cite it as a precedent either.
    A print that repeats the right-hand side of the line above inside a larger expression, the foot's new x, was accepted once (BendLegForLeanMaybe's `end->pos.x + k * dx` after `e.x = k * dx;`, 2026-12-10); don't cite it as a precedent either.
    One rounding written three times with three types (the `OSRoundDown32B` macro's `u32`, `int` and `unsigned int`), so that the optimizer doesn't merge them, with a dead print of the arena top in KB, was accepted once (InitSound, 2026-12-11); its `TODO` says it may be a fakematch, so don't cite it as a precedent either.
    A print in a loop that the original's code has with only its counter and no body is accepted, when it prints what the loop's index reaches and fits the code around it: the stripped print explains why the loop exists (UpdateRaceLogic's `DEBUG_PRINT("racer %d rank %d\n", i, RaceContexts[i].rank)` after the loop that sets the ranks, 2026-12-11).
    A local that only a stripped print reads (a dead store, which the IR's expression propagation counts as a read before dead-store removal deletes it) was accepted once, where the print reads naturally (LoadMenuSprite's `pad`, the padding of each file in a loop over an archive's files, 2026-12-11); its `TODO` says it may be a fakematch.
    So was a table read into a local that only a print reads, in all three day-table functions, where the local fills the same unexplained 4-byte frame slot in each and the print is the Y the function draws at (`totalY = DayTableTotalY[GameKind.difficulty]; DEBUG_PRINT("total y %d\n", totalY + 5);`, 2026-12-17), although the functions read `DayTableTotalY[...]` directly further down; its `TODO`s say it may be a fakematch.
    So was a chained assignment before a loop with a print of the archive's header in LoadMenuSprite's inline (`rounded = size = HudDataHeaderSize;` and `DEBUG_PRINT("header: %d files, size %d, data at %p\n", file[0], size, (u8*)file + rounded);`, 2026-12-17), next to the loop's accepted print of each file; its `TODO` says it may be a fakematch.
    So was a dead `intensity >> 8`, the whole part of an 8.8 fixed-point value, printed with the grid cell just computed (UpdateJetSkiWake's `DEBUG_PRINT("wake %d at cell %d %d\n", intensity >> 8, cellX, cellZ)`, 2026-12-17), where only the registers support it; its `TODO` says it may be a fakematch.
    A per-channel trace with a local that only one of two symmetric channels uses was accepted once (AdpDecodeStereo's `DEBUG_PRINT("right data %02x header %02x pred %d\n", (u8)data, (u8)frame[1], header >> 4)` with `data = frame[i + 4]` in the right channel only, while the left reads `frame[i + 4]` directly, 2026-12-16); don't cite it as a precedent.
    A print of one component of a vector whose three components are computed together, only because the other components' prints break the match, was rejected (BuildHoldOnPose's `DEBUG_PRINT("shoulders x %f\n", (f64)sx)`, 2026-12-16).
    A cast print of a local right after its assignment, `DEBUG_PRINT("next %f\n", (f64)next);` before its clamp, was accepted (UpdateCameraMode13, 2026-12-17): the second read keeps the value out of a temp that is copied into the local, and it replaced two rejected spellings.
    Record a rejected find in the function's `TODO` as "matches with <spelling>; rejected by the user (<date>)", never as "awaiting ruling".
- **A loop that runs once, `for (i = 0; i < 1; i++)`, is fine when its index is used and it reads as a loop over several things cut down to the first** (accepted 2026-12-09): CourseSelectMultiplayerUpdate's loop over the pads (`ButtonDownBitfield[i]`) and SetAnimatedMaterialTextures's over a material's three colours (`colorIdx[j]`, `GX_TEVREG0 + j`), each with a comment that says why it stops at one.
  The compiler moves the loop's invariants out of it and then deletes the loop, so the sign is a value computed early with no loop left in the code (see `docs/matching/loops.md`).
- **Permuter output is a hint, not source.** Take the idea and write it the way a person would (see `docs/matching/permuter.md`).
- Temporary tricks (`volatile` pads, marker calls, `#pragma dont_inline`) are fine for diagnosis, but remove them before you finish.

## Workflow

Read `docs/matching-notes.md` before you decompile or match anything.
It is short, and its table says which topic file in `docs/matching/` to open for which symptom.
The topics hold the compiler facts, our tools (`func_diff.py`, `rewrite_search.py`, `try_variants.py`, `m2c.py`, `dump_data.py`, the permuter) and how to link a TU.
Open a topic file when your diff shows its symptom, not before.
Add to the matching topic file when you find a new pattern, and mark where the fact comes from.
If a file uses structs, look the type up in `../headers/types/<Name>.h`: one file per Ghidra struct, union and enum, with exact offsets, its size, and what it uses and is used by.
`../headers/types/INDEX.md` lists every type with its size and Ghidra's description, to find one by meaning or size.
The user regenerates both every few days with the Ghidra script `ExportTypesForDecomp.py`, so for a type that changed since then, or one that isn't there, ask Ghidra through the MCP.

Build with `../venv/Scripts/ninja.exe` and use `../venv/Scripts/python.exe` for the tools.
The user doesn't run objdiff or work in the tree at the same time, so you can use git freely, and you must run the diffs yourself.

### Matching

- Start from a draft: m2c (`tools/m2c.py`) gets branch order, switches and casts right more often than Ghidra.
  Use it for orientation only, never over the asm.
- Fix the differences in this order: control flow and call order, then the order of loads and stores, then instruction selection, then registers, then the frame.
  Registers and the frame often fix themselves once the rest is right.
- **The count is a guide, not the goal.** A change can be right and still raise the count, when it fixes a difference higher in the order above and the registers or the frame shift as a result.
  Keep it when the asm or the compiler explains it (an operand order, a load order, a branch shape), the count with registers masked doesn't go up, and the new source passes Fakematches (a new local or helper is fine when it reads like code a developer would write); write both counts in the `TODO`.
  Otherwise revert it, and note it in the `TODO` as a lead.
- **When only registers differ, prove it first.** Run `tools/asm_equiv.py <fn>`: `EQUIVALENT` means the code is logically right and only the register numbering is left, `NOT PROVEN` means some value comes from another instruction (the source's shape differs, or there is a bug: check it before any register work).
  For an `EQUIVALENT` function, run `tools/mwcc_explain.py <unit> <fn> --bands` before you change anything by hand.
  When it finds no exact order, don't shave the count with local tweaks (a declaration moved here, a temp added there): in Kero, such tweaks without an exact band order were noise every time.
  Write what `--bands` found in the `TODO` and move on.
- Make one change at a time and rebuild: small changes have non-local effects on registers and scheduling.
- Read the whole diff before you act, and work on the biggest cluster first.
- To map source to asm, `tools/mwcc_explain.py <unit> <fn> --diff` labels each instruction of the diff with its source line.
  Without `--diff` it says why each wrong register got its register and which declaration order would fix it (see "Asking the compiler" in `docs/matching/tools.md`).
  Where that isn't enough, call a temporary `extern void marker__(void);`, then remove it.
- When instructions differ (one too many or too few, another order, an extra copy), `tools/mwcc_whatif.py <unit> <fn>` reverses the compiler's decisions one at a time and names the one that the original made differently, such as a CSE it didn't do (see "Reversing the compiler's decisions" in `docs/matching/tools.md`).
  It names the decision, not the source: find a spelling that a person would write that makes the compiler decide that way, under the Fakematches rules.
- Use a tool (Python, a shell) for arithmetic: offsets, sizes, hex.
- For register or frame problems that resist guessing, read the compiler: a matching decompilation of `mwcceppc.exe` is in `../refs/mwcc` (it has 1.0, 1.1, 1.2.5 and others).
  `src/frontend/CInline.c` covers inlining, `src/optimizer/Iro*.c` covers CSE and copy propagation, and `src/backend/` covers register colouring (`Coloring.c`, `InterferenceGraph.c`), the stack frame (`StackFrameEABI.c`), scheduling and the peephole.
  Use it to explain a difference, then find a source spelling that a person would write.

### A high match % is not correct code

objdiff ignores register names and scores a different offset as a small difference, so a logic bug can hide in the last few percent.
In SMS, real bugs were found in functions at 97-99.8%:

- a field load at the wrong offset, or a wrong array index,
- a wrong bit in a mask, or a wrong constant in a compare,
- a `bl` to the wrong function,
- two values stored into swapped slots,
- a misplaced closing brace (only one branch target differs),
- a wrong stack local passed to a call, hidden because every `r1` offset differs,
- `MAX` written where the original has `MIN`.

For each operand difference in the diff, check the data flow: which offset feeds which store, which register goes to the call, which branch writes the result.
`tools/tree_diff.py <unit> <fn>` checks it for the whole function: it compares what the two listings compute, whatever the instruction order, registers and frame, and names each wrong offset, input or operand order.
Even 100% can hide one: objdiff doesn't score where a switch's jump table entries go, so a case label on the wrong case body passes (wrAnimal had `case SHARK:` for `case SWORDFISH:`); `tools/check_jump_tables.py` checks them.

### Comments in source

Keep comments short and use these markers:

- `// TODO: ...`: a known problem, a suspected inaccuracy, a guess that needs checking, or what is left to match.
  Keep a `TODO` until a change resolves it, and delete it when it is no longer true.
- `// fabricated`: the code has no evidence; it was invented to make things compile.
  A name alone doesn't need it: almost every name in the decomp is ours (ruled 2026-12-17).
- `// unused, needed for the stack frame size`: an unused local that we think existed.
- `PAD_STACK(n)` needs no comment.

Field offsets in structs go in comments, like `// 0xDB8`.
Explain reasoning and evidence in the commit message or in `docs/`, not in long comments in the source.

## Editing files on Windows

These traps have emptied files or silently skipped edits in other projects:

- Don't edit source files with a `python -c` one-liner. Write a script file.
- Don't create a large file with the shell, it can fail with a command-too-long error.
- PowerShell 5 removes embedded `"` from the arguments of native programs, so a replacement with quotes can silently fail to match.
- Git Bash `sed -i` and `awk`, and Python text mode with `newline=""`, can change CRLF files to LF.
  For a shell edit of a CRLF file use `perl -pi -e`, or `sed -b -i`, or `awk -v BINMODE=3`: they keep the `\r`.
  But the `\r` is then part of the line, so a `$` anchor doesn't match at the end of a line (write `\r?$`), and a line that you insert needs its own `\r\n`.
- `Set-Content -Encoding utf8` in PowerShell 5 adds a BOM.

After a scripted edit, check the result with `git diff --stat`.
