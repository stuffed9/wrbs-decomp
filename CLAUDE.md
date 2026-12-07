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
- [Fakematches](#fakematches): what not to commit, the frame is not evidence, `PAD_STACK`, permuter output.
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

- **The frame is not evidence.** A frame difference can be closed in many ways, so a frame match alone says nothing about the source.
  If every instruction matches and only the frame or the `r1` offsets differ, the function is "frame-only": say so, and don't add locals whose only job is the frame.
  A frame that is too small usually means a missing inlined `static` helper, not a missing local (see `docs/matching/stack-frame-inlines.md`).
  `PAD_STACK(n)` (from melee) is our placeholder for frame space that we can't explain: it says "unknown" and is easy to grep, so prefer it to an invented local.
  Name an unused local only when there is a reason to think it existed (a copy-paste leftover, like `QvInitDynamicNODVDLOAD`'s `DVDFileInfo`).
- **When two spellings both match, choose the one that invents nothing.** A plain local beats a new helper, and an existing helper beats a new one.
- **A local that holds a global's value or address is fine when it is used**, even once, like `JetSki* skis = JetSkis;` before a loop (UpdateCameraInputAndTargets).
  It is suspect when it goes unused, or when the function's other uses of the same global go through the global.
- **Follow the file's own idioms.** A form that no other function in the file or the game uses is suspect.
- **An assignment nested in a ternary or in a compound assignment is not a fakematch by itself, but keep it only when no plain spelling matches**: `x = (x += 0.01f) > 1.0f ? 1.0f : x;` (RaiseCrouchDip), `a -= (b = a * k);`.
  These spellings remove register copies, so they match far more often than the developers wrote them, and a better score is not evidence for them: try the plain spellings first (statements, a later web of a variable, a macro).
  An assignment nested in other arithmetic is a fakematch.
  Assigning in an `if` or loop condition is fine for a lookup or call tested against NULL or 0, and for arithmetic only where the file already shows the habit; `docs/matching/regalloc-case-log-3.md` (Assignment in a condition) labels each known case.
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
To turn a Ghidra struct into a project header in `include/wr/`, run `tools/ghidra_header_to_c.py` on `../headers/all_USE_GREP.h` (see `docs/matching/headers-and-sdk.md`).

Build with `../venv/Scripts/ninja.exe` and use `../venv/Scripts/python.exe` for the tools.
The user doesn't run objdiff or work in the tree at the same time, so you can use git freely, and you must run the diffs yourself.

### Matching

- Start from a draft: m2c (`tools/m2c.py`) gets branch order, switches and casts right more often than Ghidra.
  Use it for orientation only, never over the asm.
- Fix the differences in this order: control flow and call order, then the order of loads and stores, then instruction selection, then registers, then the frame.
  Registers and the frame often fix themselves once the rest is right.
- **The count is a guide, not the goal.** A change can be right and still raise the count, when it fixes a difference higher in the order above and the registers or the frame shift as a result.
  Keep it when the asm or the compiler explains it (an operand order, a load order, a branch shape), the count with registers masked doesn't go up, and it invents nothing (no helper or local without other evidence); write both counts in the `TODO`.
  Otherwise revert it, and note it in the `TODO` as a lead.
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
Even 100% can hide one: objdiff doesn't score where a switch's jump table entries go, so a case label on the wrong case body passes (wrAnimal had `case SHARK:` for `case SWORDFISH:`); `tools/check_jump_tables.py` checks them.

### Comments in source

Keep comments short and use these markers:

- `// TODO: ...`: a known problem, a suspected inaccuracy, a guess that needs checking, or what is left to match.
  Keep a `TODO` until a change resolves it, and delete it when it is no longer true.
- `// fabricated`: the code or name has no evidence; it was invented to make things compile.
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
