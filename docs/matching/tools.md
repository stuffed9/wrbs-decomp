# Tools

Which tool to use for what, and the traps in reading their output.
Every script in `tools/` has its full usage and options in its docstring: read it before using an option that isn't shown here.
Run them from `wrbs-decomp` with `../venv/Scripts/python.exe tools/<name>.py`.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

Contents (read the first six sections in full; the last three are reference for when you run those tools):

- [Choosing what to work on](#choosing-what-to-work-on): the queue, near misses, link cost, TU briefs.
- [Diffing and scoring](#diffing-and-scoring): `func_diff.py`, `func_shape.py`, `operand_flow.py`, `tree_diff.py`, `memorder.py`, `asm_equiv.py`, `score_unit.py`, `check_unit_data.py`.
- [Searching for the source](#searching-for-the-source): m2c, `rewrite_search.py`, `try_variants.py`, the permuter.
- [Reading the output](#reading-the-output): traps that make a wrong function look matched, or a tool's result mean less than it seems.
- [Data and libraries](#data-and-libraries): `dump_data.py`, data splits, generated tables, MusyX and 1080 tools.
- [Compiler warnings](#compiler-warnings): how to see every warning, and which ones find bugs.
- [Asking the compiler](#asking-the-compiler): `mwcc_explain.py`, why each register, copy and frame slot is what it is.
- [Reversing the compiler's decisions](#reversing-the-compilers-decisions): `mwcc_whatif.py`, from a reversal to a source spelling, and `fix_history.py`, the past fixes of the same decision.
- [Explaining an instruction order](#explaining-an-instruction-order): `mwcc_sched.py`, why a block's instructions come in another order, and which statement orders give the original's.

## Choosing what to work on

| Tool | What it does | Command |
|---|---|---|
| `decomp_queue.py` | Keeps `decompilation_queue.md`, the queue of nonmatching functions; `pick` returns only open (with a lead) and improved ones, stuck ones stay parked until `reopen`; the `decomp-queue` skill is the workflow | `refresh`, `pick N`, `record <status> <fn>... [--lead TEXT]`, `reopen <fn>... --lead TEXT`, `show` |
| `near_misses.py` | Scores every function of the NonMatching units in about 12 s, with the kind of difference (`regs`, `frame`, `regs+fr`, `struct N`), the missing functions, and the units with 3 or fewer left | `near_misses.py [--max N] [--kind struct] [<unit>...]` |
| `link_cost.py` | Ranks the TUs by what is left before they link, and which data sections have no split | `ninja progress` first, then `link_cost.py [--top N]` |
| `tu_brief.py` | Writes `build/brief/<unit>.md` (functions, status, callees, data) and `build/brief/<unit>.m2c.c` (m2c drafts) | `tu_brief.py <unit> [--all]` |
| `show_todos.py` | Prints the comment block above each function, where its `TODO` lives | see its docstring |
| `xcalls.py` | Counts how often each TU is called by other TUs | see its docstring |
| `setup_worktree.py` | Creates or removes a worktree (`wrbs-decomp-wtN`) for an agent working in parallel; the `decomp-parallel` skill is the workflow | see its docstring |
| `fresh_start.py` | Prepares a worktree for writing stuck functions again from the asm: removes each body (an empty stub stays), its `TODO`, its variant ledger and, with `--helper`, a static helper only they use, clears the worktree's caches of the old source, rebuilds and commits; the agent's prompt must still rule out git history, the queue's notes and the docs' passages that name the function | `fresh_start.py wt1 UNIT:FUNCTION [--helper UNIT:HELPER]`, see its docstring |

## Diffing and scoring

| Tool | What it does | Command |
|---|---|---|
| `func_diff.py` | Rebuilds and diffs one function; the last line counts the wrong lines, with symbol names masked in parentheses | `func_diff.py <unit> <fn> [context] [--mask] [--no-build]` |
| `func_shape.py` | Diffs with registers masked and prints the register mapping (`r25 -> r28`), to tell structure from colouring | `func_shape.py <unit> <fn>` |
| `operand_flow.py` | In a registers-only diff, the instructions whose operands come from other instructions than in the original: operands of a commutative operation in the other order (`swapped`, see [compiler-facts.md](compiler-facts.md)) or independent instructions in another order (`other`), which the masked text hides; a label doesn't reset what it tracks, so in a loop a value from the back edge can show as `other` | `operand_flow.py <unit> <fn> [--no-build]` |
| `tree_diff.py` | Compares the expression trees of what the two listings store, pass to calls, compare and return, whatever the instruction order, registers and stack offsets: operands of a commutative operation in the other order (`swapped`), values computed from other inputs (`differs`) and uses without a counterpart (`only`), with the first instruction that uses each; for the diffs that `operand_flow.py` refuses (see [compiler-facts.md](compiler-facts.md)) | `tree_diff.py <unit> <fn> [--no-build] [--depth N] [--names] [--all]` |
| `memorder.py` | `tree_diff.py` with memory order: a load's tree also holds the earlier stores that may alias it (back to the last call), and a call's the stores since the previous call, so a load moved past a store it could read, or a value reused where the original reloads it, shows as `differs`; the alias test is conservative (two pointers may alias), so read the listings for a reported difference. For an `Equivalent` TU (see [linking-a-tu.md](linking-a-tu.md)) | `memorder.py <unit> <fn> [--no-build] [--depth N] [--names]` |
| `colour_check.py` | For a register-only diff, checks whether the original's registers are a possible colouring of our interference graph: a contradiction (two neighbours in one register, or a value above a lower volatile register that no neighbour holds) means a live range differs, and names the values; none means only the numbering is left | `colour_check.py <unit> <fn>` |
| `asm_equiv.py` | Proves that a function whose diff is registers only does the same as the original, or names the first read that differs (see [Proving a register-only diff equivalent](#proving-a-register-only-diff-equivalent)) | `asm_equiv.py <fn>...`, `asm_equiv.py --unit <unit>` |
| `score_unit.py` | Masked wrong lines of every function of some units | `score_unit.py <unit>...` |
| `func_diff_nolabels.py` | `func_diff.py --mask` that ignores labels, for a jump table in a unit whose `.data` isn't split | `func_diff_nolabels.py <unit> <fn>` |
| `check_unit_data.py` | Compares a unit's data sections and literals with the DOL | `check_unit_data.py <unit>` |
| `check_jump_tables.py` | Compares where each switch jump table entry goes with the original's: objdiff scores a function at 100% with a case label on the wrong case body | `check_jump_tables.py [unit...]` |
| `sdata2_order.py` | Lists a unit's `.sdata2` constants and the original's side by side, aligned by value, with the functions that use each: the first difference points to the function compiled elsewhere, and a value difference to a wrong literal that objdiff scores as matched (see "`.sdata2` constants and compile order" in [data-and-sections.md](data-and-sections.md)) | `sdata2_order.py <unit> [--all]` |
| `data_survey.py`, `locate_data_splits.py`, `import_unit_symbols.py` | Splitting a unit's data, before or during its link: see "Splitting data" in [linking-a-tu.md](linking-a-tu.md#splitting-data) | |
| objdiff | The same in a GUI; for data, set "Function relocation diffs" to "Name or Address" | |

### Proving a register-only diff equivalent

"0 wrong lines with registers masked" says that the instructions have the same shape, not that they compute the same values: `add r3, r4, r5` against `add r3, r4, r6` masks to the same line even when `r6` holds another value.
`tools/asm_equiv.py` (ported from Kero, the Ribbit King decomp) turns that state into a proof or a counterexample.
It reads the objects as they are, so build first.

- It needs the same instructions in the same order, with the same immediates and data targets; only GPR, FPR and CR field numbers may differ, the two inputs of a commutative integer instruction may come in either order, and a register copy may be spelled `mr`, `addi rD, rA, 0` or `ori`.
- It then proves, by reaching definitions over the control flow graph, that every register read (explicit, or implicit: call arguments, the return value, `r1`, and the callee-saved registers at a return) is fed by the same instructions in both functions; by induction both then compute the same values, access the same memory and branch the same way.
- Callee-saved registers may differ (the original saves `r31` where we save `r30`), when each function restores every one it touches.
- `IDENTICAL`: same words and data targets. `EQUIVALENT`: proven, with the count of instructions that differ in registers. `NOT PROVEN`: the first reads that differ, with the instructions each side's value comes from. `UNSUPPORTED`: an opcode it doesn't model (hand-written system code).
- The proof uses prototypes from `include/` and `src/` (the unit's own `.c` first) for which registers a callee reads and returns in; a prototype with fewer parameters than the callee reads would hide a difference in the others.
- Anything it assumed is printed in brackets after the verdict: callees with no prototype (or variadic ones) ignoring registers neither side set; registers read after a call clobbered them on some path, the same register after the same call in both (an impossible path or an uninitialized variable in the original too); and data compared by bytes.
- Data targets compare by name or by place in the unit's data, pool constants and the compiler's literals (`@N`) by their bytes, sized by our object (dtk's sizes include padding or several arrays); where the unit's data isn't split, the original's `lbl_` address must hold the same bytes in `main.dol`.
- WRBS differences from Kero's version (MWCC 1.3.2): the second paired-single halves of `f14`-`f31` are scratch, because 1.2.5 saves those registers with `stfd` alone; `r1`, `r2` and `r13` are checked at each return (Kero's accepted an epilogue that didn't restore `r1`); a clobbered register never counts as the same value on both sides unless flagged as above; `f()` prototypes give the return type with unknown parameters.
- Tested by `tools/test_asm_equiv.py` (about 10 minutes): the decoder against dtk on every instruction of the game, every byte-identical function accepted, and some 20,000 single-register mutations, operand swaps and consistent renames of the matching functions, where each accepted mutation must be harmless by a separate liveness analysis.
- Seen here: its first run found two constants that objdiff scores as 100%, because it compares pool constants by label: TutorialCheckSuccessConditionsMaybe_800e5298 compares `crouchBlend` with 1.75 where the original has 0.5, and CourseSelectTimeAttackUpdate compares with 20.0 where the original has 30.0.
  `sdata2_order.py` shows such values too, by unit.
- `decomp_queue.py` runs it on every queued function whose instructions match with registers or `r1` offsets masked, and writes the verdict in the queue's `proof` column; proven functions are picked last (see [register-allocation.md](register-allocation.md), Method).
  Of the 15 such functions on 2026-12-08, 11 were proven, and none of the 4 `NOT PROVEN` was a bug: WavePatch_ComputeNormals pairs its index `add`s differently and SolveHandlebarPoleJointsMaybe its six `fsubs` (another evaluation order), DrawJetSkiShadow uses another stack slot, and CourseSelectCycleCourse passes `OSReport` a dead `r6` that its format string doesn't read (the value of `inDifficulty` that the original keeps live across the loop).
  So `NOT PROVEN` is not a bug by itself: read the reads that it names.

## Searching for the source

| Tool | What it does | Command |
|---|---|---|
| `m2c.py` | m2c draft of one function, with `src/<unit>.c` as context | `m2c.py <unit> <fn>` |
| `m2c_jumptable.py` | m2c draft of a function with a jump table while the unit's `.data` isn't split (plain m2c fails with `Cannot find jtbl target`) | `m2c_jumptable.py <unit> <fn> <table symbol>` |
| `version_diff.py` | Finds a function's copies in the Japanese and PAL builds (`orig/GWRJ01`, `orig/GWRP01`, not configured; in a worktree without them it reads the main tree's) with addresses masked: most are the same code, and one that differs was compiled from other source there, a second target that can show which spelling or dead code ours had. `--show` prints the differing instructions numbered like `func_diff.py`'s orig lines, to see whether the change falls on the lines still wrong; it masks `r1` offsets and the frame, so compare those by hand. `--against` scores a source against the other copy: write the function as that build has it (kept as `variants/<unit>/<fn>.<version>.c`), and it replaces the function in `src/<unit>.c`, compiles outside `src/` and prints the wrong lines with and without registers (`--diff` the diff, `--variants F [--pairs]` a variants file); for declaration orders and block permutations against it, `try_variants.py --version`. A difference that both copies share comes from the code they share (BuildStandingPose's pelvis block); the copy without the version's change can settle a spelling that no US search finds (RenderP1JetSkiShadowTexture's loop counter). Its registers are not always a target for ours: CheckCollisionWithBreakables compiled without the kind 4 that the JP copy lacks gave JP's instructions exactly but other registers (one saved GPR and the float colouring order), and the US match didn't change them, so its source likely differs beyond kind 4 (declarations, variable reuse) | `version_diff.py [<fn>...]` (default: the queue), `version_diff.py --show <fn>`, `version_diff.py --against <unit> <fn> <file.c> [--version GWRP01]` |
| `rewrite_search.py` | Tries the source rewrites from these notes and their combinations, about a minute | `rewrite_search.py <unit> <fn>`, then `--apply <id>`; `--list` names the note behind each kind |
| `rewrite_batch.py` | `rewrite_search.py` on every function 1 to 40 lines off, about 25 minutes for all units | `rewrite_batch.py [<unit>...]` |
| `try_variants.py` | Scores your own text replacements, every declaration order, or every legal order of a block of statements, compiled in parallel outside `src/`; see [Trying variants](#trying-variants) | `try_variants.py <unit> <fn> (<variants.py> \| --decl-orders \| --permute-block A B) [--src FILE] [--region A-B] [--gen-count A B] [--keep] [--mw-version GC/1.2.5n] [--version GWRJ01]` |
| `print_probe.py` | Tries `DEBUG_PRINT("...", <read>);` (`include/wr/debugprint.h`) for each memory read of the function (globals, fields, array elements, casts of locals) at each statement boundary, through `try_variants.py`'s compiler and cache, and lists the ones that lower the masked count; it leaves out volatile reads, empty blocks, and reads of a local before its first use, and keeps each read near its uses when there are more than 6000 pairs. What it finds is a mechanism, not source: a print is kept only when a developer would plausibly print that value there (the dead values bullet of Fakematches in `CLAUDE.md`; the mechanism is in [dead-values.md](dead-values.md)). `--early` also tries reads of a local above its first appearance, which in a loop read the previous iteration's value (results in `build/print_probe_early/`). `--arith` tries signed `/ 2`, `/ 10`, `/ 1000` and `% 10` of integer locals and `(s32)<read> / 2`, `/ 10` of memory reads instead: dead carry instructions that hold a register until after colouring ([dead-values.md](dead-values.md)); results in `build/print_probe_arith/`. `--casts` tries `(int)`, `(u8)`, `(s16)` and own-type casts of the reads that start at a global instead, since the front end drops a plain global read in a dead expression but keeps a cast one (DrawCharacterSelect, [dead-values.md](dead-values.md)), and `--more-globals` adds the unit's scalar globals that the function doesn't read; results in `build/print_probe_casts/` | `print_probe.py <unit> <fn> [-j N] [--src FILE]`, or `--queue [--resume] [--status S]` for `decompilation_queue.md` (results in `build/print_probe/`) |
| `explain_sweep.py` | Runs `mwcc_explain.py`'s register searches (declaration order, force, creation order, graph edits, annealing) on every queued function and tabulates what each found, grouped by finding (what a cause group should come from), with draft `decomp_queue.py reopen` leads to review; a finding is a hypothesis about the graph, not a source change | `explain_sweep.py [--status S] [-j N]` or `UNIT:FN ...` (results in `build/explain_sweep/summary.md`) |
| `variant_ledger.py` | Keeps the spellings tried on each function in `variants/` and scores them again on today's source, alone and in pairs; see [The variant ledger](#the-variant-ledger) | `variant_ledger.py replay <unit> <fn> [--with <variants.py>]`, `variant_ledger.py add <unit> <fn> <variants.py> [--fakematch]` |
| decomp-permuter | Random rewrites, for registers; setup and reading in [permuter.md](permuter.md) | `permuter_setup.py <unit> <fn>`, then `tools/permuter.sh <fn> -j24 --best-only` |
| `permuter_sweep.py` | Runs the permuter on every queued function for a fixed time each, unattended (CPU only, no agent), and collects each best diff in one summary; its output is a hint (see [permuter.md](permuter.md)) | `permuter_sweep.py [--minutes M] [-j N] [--status S] [--resume]` or `UNIT:FN ...` (results in `build/permuter_sweep/summary.md`) |
| `fix_history.py` | The past commits that fixed a function by changing the same kind of compiler decision that `mwcc_whatif.py` names for yours; see [Past fixes of the same decision](#past-fixes-of-the-same-decision) | `fix_history.py query <unit> <fn>`, `query --kind K [--grep TEXT]`, `show <commit> <fn>`, `scan` |
| `refs/mwcc` | The compiler's source, see "Where to start" in [matching-notes.md](../matching-notes.md) | |

### Trying variants

Use `try_variants.py` for any search over source spellings, instead of writing a scratch evaluator.
It compiles each variant with the unit's flags from `build.ninja` in a temp dir of its own (in `build/permuter/tmp/try_variants`, with its cache), so `src/` is never touched and several runs can go at once, in one tree or in several.

- **Variants file**: `VARIANTS = {"name": [(old, new), ...]}`, as the docstring shows; an old text inside the function is replaced there, otherwise at its first place in the file.
  An old text that was in the function before the variant's edits, and that an earlier replacement changed, is an error, not looked for elsewhere: in a unit with duplicated code it would land in another function.
- **`--decl-orders`**: every order of the declarations at the top of the function, up to 7.
- **`--permute-block A B`**: every order of the statements from line A to before line B that keeps the meaning; A and B are line numbers or a text on one line of the function.
  It prints each statement's reads and writes, the constraints between them with the reason, and the number of legal orders before compiling anything; `--show-deps` stops there.
  The analysis is conservative: control flow, blocks, declarations, preprocessor lines, function-like macros and accesses through a cast or a call's result are barriers that nothing crosses, a call is ordered against every other call and every access to memory, to a global or to a local whose address is taken, and two different pointer expressions may alias.
  Fields of one base (`p->a`, `p->b`) and constant indices (`a[0]`, `a[1]`) don't alias, and a store through a pointer is assumed not to change that pointer itself (`p->arr[0]` and `p->arr`); a union would break the first rule.
  Tell it about a call or macro that only reads its arguments with `--pure F,G` (`sqrtf`, `fabs`, `fabsf`, `__fabs` already are).
  With more orders than `--max-orders` (20000), pass `--sample N` for N of them chosen uniformly at random.
  `tools/test_try_variants.py` tests the analysis: run it after changing it.
- **`--src FILE`** takes the variants of another file, compiled as if it were `src/<unit>.c`: an old version from `git show HASH:src/<unit>.c > build/scratchpad/old.c`, or a copy to experiment on.
- **`--region A-B`** scores the original's instructions A to B too (indices from 0, or byte offsets as `0x...`), and `--region-lines A-B` the ones that our code for those source lines lines up with (through `mwcc_explain.py`'s compiler); a long function's search then ranks by the block it changes, not by noise elsewhere.
  Use it for any variant that changes what fills the frame: when the frame's filler (ternaries, `PAD_STACK`, unused locals) was fitted to the current structure, a right structure scores worse on the whole function, since every `r1` offset moves.
  Seen here: UpdateJetSkiNozzleJet's widenings computed first into `Vec`s straight from the vertices scored 102 on the function (86 before) and was left out twice; on the widening block alone it scored 0 (86 before), and the function matched once the frame was filled again around it.
- **`--gen-count A B`** adds two columns, `gen` and `kept`: the instructions that code generation produced from line A to before line B and how many of them the final code keeps (`mwcc_explain.py --count`, compiled with the explain compiler, cached); `--sort gen` ranks by `gen`.
  It is for a block that the original cuts at another statement (see "Blocks" in [scheduling.md](scheduling.md)): a block is cut at a statement once it holds over 100 generated instructions.
  Seen here: BuildHandstandPose's spellings of its first elbow block, ranked by `gen` to the `ey` line, found the nested stores that bring it from 106 to 100.
- **`--keep`** writes the best variant into the source file.
- **`--version GWRJ01`** (or `GWRP01`) scores against the function's copy in that build instead of the original asm, as `version_diff.py --against` does.
It compiles with that build's `VERSION` define and include directory, so the source's `#if VERSION` blocks are that build's, with `build.ninja` configured for GWRE01; `mwcc_explain.py`, `mwcc_whatif.py` and `mwcc_sched.py` `--against-version` and `version_diff.py --against` do too (before 2026-12-19 they compiled the US blocks, so a variant inside a PAL-only block scored the same as the source).
A function that the source doesn't write for that build yet can go in a file with `--src` (a file without an `#include` is the function alone, put in place of the one in `src/<unit>.c`).
  The lines are `version_diff.py`'s, with offsets, branch targets and the frame size masked, so `masked` counts the registers and `left` doesn't.
- **`--mw-version GC/1.2.5n`** compiles with another compiler from `build/compilers`, to check whether a spelling that doesn't match would with a nearby version.
  Seen here: the 15 spellings of RaiseCrouchDip's clamp rank the same with GC/1.0, 1.1, 1.2.5 and 1.2.5n; 1.2.5n adds only its 2-line epilogue difference (`mtlr` after the `addi r1`).
  The version and flags are settled (see [compiler-facts.md](compiler-facts.md)): this option is for the SDK and library units, not a lead for a stuck game function.

It prints the best variants with two counts and the rank of the current source among them:
`masked` is `func_diff.py`'s count with symbol names masked, and `left` is `near_misses.py`'s `left`, with registers and `r1` offsets masked too (`addi rX, r1, N` is not masked, so a frame that is off still counts there).
Both hide stores to two globals in swapped order, since the symbol names are masked: `--sort raw` ranks by the count with nothing masked (`func_diff.py`'s first count) and prints it as a third column.
Seen here: InitTerrainCollisionGrid's variants with `left` 0 had its four `stw`s in another order, which only the raw count showed.
Results are cached by the hash of the compiled text, the flags and the headers, so a rerun or an overlapping search compiles only what is new.

How it is fast: it leaves out the bodies of the functions that the target doesn't call (after checking that the target's code stays the same, and compiling the best three again with the whole unit at the end), compiles up to 16 variants in one compiler call (the compiler's start is most of a small unit's time), and diffs each distinct output once.
Measured on this 12-core machine: about 165 variants a second for AwardStuntTurboMaybe (wrRaceLogic, 0x7DC bytes), and 40 for BuildRegularPose (wrRiderPose, 0x319C bytes), where the old one-at-a-time ninja loop did about 6 and 4.
The 11340 orders of a block of BuildRegularPose took 5 minutes, and 20 seconds again from the cache.
`-j` defaults to half the logical CPUs, to leave room for other agents: on a free machine `-j 24` is about a third faster on a large function, and no faster on a small one, because the compiler's start doesn't scale past about 4 processes (one small unit per call: 100 compiles a second at `-j 4`, 73 at `-j 24`).
Until 2026-12 it ran ninja on `src/` for each variant and counted a changed line twice (`+` and `-`): the counts "on the try_variants scale" in older notes are on that scale.

### The variant ledger

`variants/<unit>/<function>.py` keeps the spellings tried on a function that doesn't match yet, in the variants file format, with a note on each (`TRIED`: the date, and its score against the source of that day).
A `TODO`'s "tried, no effect" was measured one change at a time on the source of that day, and many matches needed two changes that did nothing alone: MoveTumblingParticles (a statement order and the removal of a pointer local), ResetJetSki (both foldable `addi`s removed), DrawChampionshipResultsVariant (`+=` in both shift blocks), SolveKneesMaybe (a pointer local and the offset in `dx`/`dy`/`dz`).
The ledger lets a later session try those again in combination without retyping them.

- **`replay <unit> <fn>`** scores every entry that still applies, alone and in pairs, on today's source; a pair marked `+` beats both of its entries alone.
  With more than `--max-pairs` (3000) pairs, it pairs only the entries that change the code, best first.
  `--with <variants.py>` adds your new variants: each alone, with every entry, and with each other.
  Results that use an entry noted as a fakematch are marked `[fakematch]` and left out of the "better" count.
  Entries whose old text is no longer in the source are listed as stale and skipped.
  When the first entry of a pair changes a text of the function that the second replaces, the pair is applied in the other order, and counted as colliding if that fails too: the text is not looked for elsewhere in the file.
  Until 2026-12-05 the second entry's text was then replaced at its first place in the file, which in a unit with duplicated code is another function: wrStatus's DrawTurboHUD scored "meter pointer local" + "pips pointer local first decl" with the pips edit in DrawTurboMultiplayerHUD and an uninitialised `pips`.
  Pair scores in older notes can rest on such a pair.
- **`add <unit> <fn> <variants.py>`** scores the file's variants and adds them; `--only a,b` picks entries, `--fakematch` notes them as fakematches.
  An entry that gives the same source as one already there is left out.
  Add your variants before you leave a function nonmatching, and commit the file with its `TODO`.
- **`show <unit> <fn> NAME [NAME2]`** prints the source diff of entries applied together.
- **`list [<unit> [<fn>]]`** lists the ledgers, or one function's entries with their notes.

The ledger was seeded on 2026-12-04 from the variants files that earlier agents left in `build/scratchpad` (matched to their function through the transcripts), keeping only entries whose old texts are all inside the function today and replace at most 400 characters (whole-body rewrites collide with every other entry).
Seeded entries aren't noted as fakematches: check the function's `TODO` before keeping one.
A replay result is a candidate like a `rewrite_search` one: check it against Fakematches in `CLAUDE.md`, and read its diff, since a pair can score well by changing a type's width (RegisterAnimalPrisms: an `s8` copy of an `s16` field).

## Reading the output

- **The masked count hides a wrong global of the same kind.**
  `func_diff.py --mask` and every score hide symbol names, so a load of the wrong global, or a wrong `.sdata2` constant, scores 0.
  Read the unmasked diff before calling a function done, and run `check_unit_data.py` once the unit's data is defined.
  Seen here: StuntResultsScreenInit matched with a black `GXColor` where the original's is white, and only `check_unit_data.py` showed it.
- **A lower masked count with `left` unchanged can be register names lining up by chance, not a better order.**
  When only registers differ, read the diff of a candidate that reorders instructions: the masked count compares register names, so a wrong order whose names happen to fall on the original's scores lower.
  Seen here: `for (...; i++, scl++, dist++)` scored 13 against 17 for `dist++, scl++, i++`, with `left` 0 for both, but it stepped the pointers in another order than the original (DrawSunLensFlare).
- **Two counts that differ mean only symbol names are left**: pooled `...bss.0`/`...data.0` against the original's names, or `"@92"` strings, the normal state of a unit whose data isn't split.
- **A jump table scores as a difference until the TU has a `.data` range in `splits.txt`**: the original asm has no labels for the targets.
  Use `func_diff_nolabels.py` until then.
- **`missing` in `score_unit.py` can be a name mismatch with `symbols.txt`**, for example a `static` function that needs `scope:local`.
- **`try_variants.py` replaces the text in the function when it is there, otherwise at its first place in the file** (unless the function had it before an earlier replacement of the variant changed it: that is an error).
  To change a callee whose text also appears in the function, give a longer anchor: when every variant gets the same score, check that the edit landed in the right function.
- **`--no-build` diffs whatever `.o` is there**, which can be the last candidate of a tool that restored the source but didn't rebuild.
- **`dump_data.py` without `--fmt` reads a `double` as two words** (`0.1` came out as `1.4499999f, 0x9999999A`): check `.sdata2` constants with `check_unit_data.py`.
- **A `rewrite_search.py` candidate is a spelling a developer could write, not proof.**
  `regs` is the score with registers masked too: when it goes up (STRUCTURE WORSE), the rewrite changed the code, not the colouring.
  `net` sums the change over every function that inlines a changed callee.
  STYLE RISK marks a candidate that uses `assign_in_cond`: Fakematches in `CLAUDE.md` says when an assignment in a condition is kept (a lookup or call tested against NULL or 0; arithmetic only where the file already shows the habit), and [regalloc-case-log-3.md](regalloc-case-log-3.md) (Assignment in a condition) labels each known case.
  Its leads are often better than its candidates: write the spelling a candidate points to (`Array[i].x`, not `(&Array[i])->x`) and check that one.
  Reject: a re-read in a loop condition or across a call that can change the value (InitCourseCulling, PasswordEntryUpdate), a split initializer that leaves the variable read before it is set (InitRiderJointLinks), `x = cond ? a : x`, and a narrower integer type that what the variable holds doesn't support (`u8 n` for an `s16` count).
  It rarely helps where only registers differ and the declarations are already right.
- **`propose_sdk_data_splits.py` can't see a TU with no code**, so a data-only TU's data goes to a neighbour: check a reference decomp's splits.
  Seen here: musyx/synth_adsr.c had been given the dB tables of the data-only `synth_dbtab.c` (as in refs/pkmn-colosseum).
  `OVERRIDES` in the script lists symbols defined by a later TU than the one that uses them (`GXNtsc480IntDf`).
- **`musyx_debug_diff.py` compares with a slightly newer MusyX**, so some differences are real: check the asm before changing a function that matches.
- **`link_cost.py` estimates size times (100 - match %)**, so a one-register difference looks cheap: open the diff before trusting it.

## Data and libraries

| Tool | What it does |
|---|---|
| `dump_data.py` | C initializers for the objects in an address range of the DOL (`--fmt` for the fields of an element), or `--strings` for packed string literals with their offsets |
| `propose_sdk_data_splits.py` | Proposes data ranges for library TUs from the symbols their code references (`--write dolphin/` writes them) |
| `gen_*_data.py` | Generate the `src/wr*Data.h` tables from the DOL (one script per table: animals, buoys, courses, jetskis, results, replays and others) |
| `find_tu_boundaries.py`, `score_tu_boundaries.py` | Find where a translation unit can start in game code, and score the candidates |
| `propose_game_data_splits.py`, `propose_lib_splits.py` | Propose data ranges for game TUs that have a `.text` split, and `.text` splits for the libraries |
| `align_scan.py`, `shift_lis_scan.py` | For the shifted build (code moved from the original addresses): data that is 32-byte aligned only by luck, and address high halves that dtk didn't relocate |
| `tpl.py` | Lists and decodes TPL textures to PNG (`list`, `png`, `sheet`), from a `.tpl`, at an `--offset` in an archive or at an `--addr` in the DOL; `scan` finds the TPLs inside files. To name a table of sprite descriptors, `sheet` its values in order: `tpl.py sheet Menu1Chr.tpl 32 15 11 26 -o out.png`. Decodes every texture in the game; `test_tpl.py` checks the decoders |
| `cross_game_match.py` | Finds WRBS functions in another DOL, built for 1080 Avalanche (see [1080-avalanche.md](../1080-avalanche.md)) |
| `extract_ar.py` | Extracts a CodeWarrior `.a` (GNU ar can't read `musyxD.a`) |
| `lib_diff.py` | Diffs our `.o` against the same functions in a library object (MusyX) |
| `musyx_asserts.py`, `musyx_dwarf_diff.py`, `musyx_debug_diff.py` | Compare a MusyX unit with the debug library: its asserts, its DWARF types, and its `-O0` code (see [headers-and-sdk.md](headers-and-sdk.md)) |

## Compiler warnings

Ninja shows only the warnings of the files it recompiles.
To see them all, touch the sources and rebuild: `find src -name '*.c' -exec touch {} +` then `../venv/Scripts/ninja.exe`.
The useful one at the default level is an uninitialized local (it found a dropped `buoy = RacingLineLap1BuoyArray;` in LoadRaceBuoysFromBuiltinTables).
For more, run `configure.py --warn all`, touch, `ninja -k 0`, then `configure.py` again to restore the flags.
Most of `-W all` is noise; the useful ones are `function has no prototype` on a call, `not initialized`, `return value expected`, and unused locals (but see "Locals that keep a slot" in [stack-frame.md](stack-frame.md) before deleting one).

## Asking the compiler

`tools/mwcc_explain.py` compiles a unit with our instrumented GC/1.2.5 (`../refs/mwcc-stuffed9`, branch `explain`) and summarises why the compiler generated one function's code.
Its objects are byte-identical to the real compiler's (`--verify` checks all units).

| Command | What it prints |
|---|---|
| `mwcc_explain.py <unit> <fn>` | Each wrong register traced to its virtual register and local, its place in the colouring order and why, and the registers its neighbours held; the named locals with our register and the original's; the declaration orders that would give the original's registers (or that none does), and then the value that the original probably created at another time (the creation order search); the `mr`/`fmr` copies that stayed and why; our frame against the original's, slot by slot |
| `mwcc_explain.py <unit> <fn> --diff [N]` | The asm diff with registers, symbols and `r1` offsets masked, each of our instructions labelled with the source line of the statement that generated it and each hunk headed by the text of those lines; then the differing instructions counted by line, the instructions that only moved, and the original's extra ones by the lines around them. N lines of context (default 2); `--frame` keeps the `r1` offsets |
| `mwcc_explain.py <unit> <fn> --blocks` | The basic blocks: why code generation started each one (after a call or a branch, at a label, or at a statement once a block holds over 100 instructions) with its lines and instruction count, then why the merge passes joined or kept apart each pair of neighbours, then the source lines where our code differs; for differences on the statements around a block boundary (see [scheduling.md](scheduling.md)) |
| `mwcc_explain.py <unit> <fn> --count A B` | The instructions generated (before any pass removes one) from line A to before line B, how many of them the final code keeps, and the blocks that start in between; A and B are line numbers or a text on a line of the function. A block is cut at a statement once it holds over 100 generated instructions, so this says how far a spelling is from moving a cut |
| `mwcc_explain.py <unit> <fn> --exhaustive` | The declaration order search tries every order up to 10 locals (default 9, about 13 s), instead of moving one declaration at a time from the current order |
| `mwcc_explain.py <unit> <fn> --edits drop,degree,unlink,neighbours,link` | The graph edit search also tries a longer live range for each node (`neighbours`) and the edges that a wrong node doesn't have (`link`); the default is `drop,degree,unlink` |
| `mwcc_explain.py <unit> <fn> --replay "unlink r243 r252; move r97 after r33"` | Replays the colouring with these graph edits instead of searching, and lists each register they change, right or wrong against the original's; the kinds are `move V before\|after W`, `order V W ...`, `drop V`, `degree V D`, `neighbours V D`, `unlink A B`, `link A B` |
| `mwcc_explain.py <unit> <fn> --degree-search` | Instead of the searches, finds values that the original's simplifier removes in another scan: it adds degree edits greedily, several nodes together (pairs when no single one helps), that put a node in the first scan (a shorter live range, so it is coloured later) or colour it early (a weaker hint, like a renumbering), and prints the best set with its `--replay`. On LoadMenuSprite four values in the first scan together leave 6 of 30 registers wrong, where no single edit helps; on WaveBGDrawVariantA, `a` with 5 fewer neighbours leaves 1 of 7 |
| `mwcc_explain.py <unit> <fn> --bands [N]` | Instead of the searches, the band search: renumberings of the values that matter that keep each value in its band (parameters, named locals, `@` objects, codegen temps; see Numbering in [register-allocation.md](register-allocation.md)), with up to N replays per stage (default 20000), each move with its `--replay`; when none gives every register, the link sets that do |
| `mwcc_explain.py <unit> <fn> --anneal 60000 --seed 2` | The annealing search with more iterations (default 20000; 0 skips it) or another seed, which can find other solutions |
| `mwcc_explain.py <unit> <fn> --against-version GWRJ01 --src FILE` | Any of the above against the function's copy in another build (`GWRJ01`, `GWRP01`, `WR0925KUS`), compiling FILE, the function as that build had it (as `version_diff.py --against` does, e.g. `variants/<unit>/<fn>.GWRJ01.c`); both sides are then objdump text with `version_diff.py`'s masks, so `--diff` shows no symbols or offsets. `mwcc_whatif.py` takes the same two options |
| `mwcc_explain.py <unit> <fn> --no-solve` | The summary without the declaration order, force, creation order, graph edit and annealing searches, which take up to about 50 s on a large function |
| `mwcc_explain.py <unit> <fn> --sections` | The sections of the full report: statement trees before and after the IR optimizer, the IR optimizer's messages (CSE, loop invariants, strength reduction), the instruction listing after every pass, the coalesce decisions, the interference graphs, the frame |
| `mwcc_explain.py <unit> <fn> --section <text>` | The sections whose title contains the text, e.g. `"AFTER IR"`, `"INTERFERENCE f"`, `"REGISTER COLORING"` |
| `mwcc_explain.py <unit> <fn> --ir 2` | Also the IR after every IR optimizer pass (large) |
| `mwcc_explain.py --build` | Builds the compiler in WSL and puts it in `build/tools/mwcc_explain/`; in a worktree, `mwcc_explain.py` and `mwcc_whatif.py` copy the main tree's compiler when theirs is missing or differs |
| `mwcc_explain.py --verify` | Compiles every unit with both compilers, reporting every function, and compares the objects; run it after any change to the fork, also with `MWCC_WHATIF_OUT` set to a file, which runs the what-if log in every function |
| `MWCC_EXPLAIN_DIR=<dir>` | Both tools run the compiler in that directory instead, as it is: to try a build of the fork under development (from a git worktree of it, built with `MWCC_BUILD_DIR=~/<own dir> tools/wsl_build.sh <dir>`) without changing the one that the worktrees copy |

Reading it:

- Registers 32 and up are virtual, and `@1234` names are compiler objects: CSE temps, later webs of a reused variable, an inlined function's parameters and locals.
  The summary labels each with what made it (`[@1464 = later web of slot]`, `@1334 size 4 (inlined ComputeSaveChecksum's result)` in the frame), from the report's `OBJECT ORIGINS` section; spill slots are labelled in the frame only.
  `[-]` is a temp with no object; the summary shows the instruction that first sets it.
- A frame slot labelled "loop unrolling" belongs to a temp that the unroller made and that stays in the frame even when the code no longer uses it: the unroller makes two for every loop it unrolls, so the original has them too when its code has the same unrolled loops.
- A node is coloured with the lowest free register of the class mask (`r0`, `r3`-`r12` for GPRs), and once none is free it claims a callee-saved one from `r31` down.
  "Taken" lists the registers its neighbours already held: to move a value to another register, change what is coloured before it or what lives beside it.
- The colouring order is the reverse of the order in which the simplifier removed the nodes; in one simplify pass it removes them by ascending virtual register, so the highest number is coloured first.
  "simplify pass 2" means the node still had too many neighbours in pass 1: it is coloured before every node of pass 1.
  A "spill candidate" was removed when no node had few enough neighbours: the one with the lowest spill cost / degree goes first (on a tie, the highest-numbered), so it is coloured late.
  These rules, with their source in `Coloring.c`, are in [register-allocation.md](register-allocation.md).
- The declaration order search doesn't compile: reordering declarations only renumbers the named locals, so it replays the colouring (`tools/mwcc_colouring.py`) on the dumped graph with the new numbers.
  `mwcc_colouring.py` has no command line: import it in a script to replay a report's graphs (`rounds`, `simulate`) with other numbers or with graph edits (`simulate(g, edits=...)`).
  The replay reproduces the compiler on every colouring round of every unit, and its predictions held on all 32 orders compiled to check it, but compile the order it proposes before you keep it.
  It moves each local only among the declarations of its own block, read from the source; if the source's declarations can't be matched to the locals, it says so and lets every local move anywhere.
- When the compiler spilled (several colouring rounds), the summary, the searches and `--replay` work on the last round, which the replay reproduces too.
  A candidate counts only if every earlier round, renumbered or edited the same way, spills the same values (`spill_change` in `mwcc_colouring.py`): other spilled values mean other spill code and another last-round graph, so the output says how many candidates it left out and why, instead of predicting their registers.
  The wrong registers of spill temporaries are listed too, as `(spill code for r60)`; the creation order search doesn't move them, since the spill code numbers them after every other value.
- When no declaration order works, the creation order search names the one value that, numbered elsewhere, would give every register: temporaries are numbered in the order the compiler creates them, so it says which value the original created earlier or later ("created after X and before Y"), or kept in a named local, or computed as an expression instead of a named local.
  When no single value does, it tries exchanging two values' numbers; a named local and a temp exchanged mean the original had the local's value as an expression and the temp's in a local.
  It is a lead, not a prediction like the declaration order search: the rewrite that creates the values in that order can change the code too.
- A creation order answer can also be read as a live range: a value numbered after some short temps sees them removed before it in the first simplify scan, which does the same to its degree as the value not living beside them.
  When the order it asks for is impossible (a value numbered after the instruction that reads it), `--replay "unlink V A; unlink V B"` with those temps tests the live range instead.
  Seen here: BuildFallenPose's `skeleton`, asked for after the anim lookup's `mulli`, gave every register just as well unlinked from the lookup's `lis`, `addi` and `mulli`; the source that matched kept `skeleton` a named local, declared first, with a `track` local beside it (copies-and-coalescing.md), so the impossible order was a lead to the graph, not to the numbering.
- Force, printed before the creation order search, keeps the colouring order and puts the nodes that claim each callee-saved register of the original in it by that register, highest first.
  EXACT means the graph can give the original's registers and only the order is wrong: a renumbering (a declaration or creation order, or a degree that changes a node's simplify pass) is what to look for.
  Not exact means the graph itself probably differs; it says how many of the registers left are callee-saved, since the claims don't decide the volatile ones.
- The graph edits, printed after it, try one change of the graph at a time and list those that leave fewer registers wrong: a merged copy's value next to a wrong node dropped (`drop`: the original has no such value, like `x ? 1 : 0` written where we compute `x != 0`), a degree one higher or lower (`degree`: one value more or less live beside it), an edge between a wrong node and a callee-saved one removed (`unlink`: the two values not live at the same time).
  Like the creation order, an edit is a hypothesis about the graph, not about the source; `--replay` shows every register an edit or a set of edits changes, to combine them before looking for a rewrite.
- The annealing search, printed last, renumbers the values that matter (the claimers of the callee-saved registers, the wrong values, and the values in callee-saved registers that the original has no register for) together with the graph edits and the single moves that helped, by simulated annealing from the best single change.
  It first lowers the registers wrong, then the claims coloured out of order; once every register is right, it lowers the size of the change, then tightens each solution (moved values put back and edits removed while every register stays right).
  It prints the smallest solutions, each move as "numbered just after X" (a named local declared there, or a temp created there: read it like the creation order search), with the `--replay` that reproduces it; when none is exact, the best it found.
  The parameters keep their numbers, as anchors for the others: the source can't create them at another time.
  It is randomised: try another `--seed` or more `--anneal` iterations when it finds nothing.
  In WavePatchInit, where no declaration order, single value or single edit did, it found six values numbered elsewhere (`j` after `i`, `row` and four temps) that give all 15 wrong registers.
  Taken literally it didn't work (`j` declared before `i` went from 81 to 84 wrong lines), but the moves that all five seeds shared did lead somewhere: they numbered the IR common subexpressions `half - w` and `w * 2` after the codegen temps of their loop, as values that the IR optimizer never made, and the mirrored stores written as chained assignments (`a[row].start = a[dim - 1 - row].start = half - w;`) took it from 81 to 77.
  `j` declared before `i` did help later, once another difference was gone (39 to 10): a move that makes things worse alone can still be half of the answer.
  Read a solution for what its moves share, and for the kind of value each one moves (an IR temp numbered among the codegen temps, a temp numbered among the named locals), not as a list of declarations to move.
  When the moves are codegen temps of neighbouring statements, replay whole emission orders instead of single moves: split each statement's temps into parts (operand loads, the sub-expression, the product, the sum), renumber them as if the parts were emitted in another order (`mwcc_colouring.simulate(g, ren=...)`), and try the orders a source could give.
  Seen here: UpdateJetSkiNozzleJet (nine `verts[k].c += spread * (...) + ...` statements, 29 wrong lines left) gave every register only with the products of statements 2, 3 and 4 numbered as objects and computed before statement 1's product; that is what the nine products assigned to locals before the first store compile to, because expression propagation folds the others into their stores.
  To learn which kinds a move allows, replay it at many places: a loop over N of `--replay "move V after rN; <the solution's other moves>"` prints the range of N that gives every register, often a whole band, and the kinds of value in that range are the candidates.
  Seen here: WaveBGUpdateLoadingScreen's solution put the named locals `dy` and `angle` just after two clamp CSE temps; the scan showed `angle` right anywhere in the CSE band and `dy` anywhere above the clamps' CSE temps, the inline objects included, and `angle` written out at its two uses (a CSE temp) with `dy` as an inline helper's result matched (44 wrong lines to 0).
- The band search (`--bands`, from Kero's `tools/oracle/band_search.py` in `../refs/Kero`, a decomp built with GC/1.3.2) keeps the annealing search's values each in its own band: a source change that keeps every value's kind can only renumber a value among the values of its kind.
  It first permutes the values of each band among their own numbers (every permutation when there are at most N, else N sampled), then places each anywhere in its band (every placement, or an annealing of N replays), and puts moved values back while every register stays right.
  An answer is a renumbering that a declaration order, a temp created at another time or a codegen temp emitted elsewhere would give; compile it to check.
  None means no renumbering within the bands gives the registers, up to the sampling: then a value has another kind in the original (a named local where it has an expression, or the reverse), or the graph differs; it then tries Kero's link sets, each wrong value linked to the same one to three other values (one of them lives longer, or another value lives beside them).
  Kero's version says that no band order means the graph differs; a change of kind does it too, and that is what the annealing search's moves across a band ask for (WavePatchInit's IR temps numbered among the codegen temps, above).
  Checked on 40 colourings of our reports renumbered within a band, with 3000 replays per stage: it found an exact renumbering for 39, and every edit list that it prints reproduces its renumbering.
  On the queue's register-only functions it found DrawMultiplayerCharSelectPickPanel's `labelY[port]` load as emitted before the `labelX[port]` one (2 registers), and BendLegForLeanMaybe's two CSE temps (`@494`, `@491`) as created in another order (2 registers); for seven others it found none.
- Force, the graph edits, the annealing search and `--replay` are ported from mwcc-tools (`../refs/mwcc-tools`, `trace.force`, `trace.search` and `trace.replay`), whose oracle has no GC/1.2.5 and so can't trace our units.
  Its force reorders every node with a callee-saved target, which on the compiler's own colours of six of our units was not exact in 33 of 312 colourings.
  Reordering only the first node to hold each register is exact on all 312, but on wrong orders it is exact less often than the other order, so ours tries both and keeps the better (see `force` in `mwcc_colouring.py`).
  Force is still exact on only a quarter of the renumbered copies of those colourings, all of which a renumbering would fix: when it isn't exact, run the search before concluding that the graph differs.
  Not ported: `trace.realize`, which writes source variants for an edit.
  Our annealing search runs its restarts in parallel, each with its own seed, so its solutions differ from mwcc-tools' for the same seed; and it keeps the parameters in place, which mwcc-tools can only do by leaving them out of the search.
  Its leads are about values, not spellings: in LoadSoundVolumeTables it named the hoisted load of `SfxVolFileData` as kept in a local, and a new local changed other code (22 wrong lines to 31), but the lead was right: the function matched once `SfxVolFileData` became a `void*` (a `LoadSndFile` result, like `BgmVolFileData`) copied into the existing `file` local through a cast, which keeps the copy.
  In DrawStuntModeCourseSelectWeatherFadeIn it named the inner index of the weather lookup as computed first, which a `variant` local didn't give; the function matched with the lookup in the `GetStuntModeCourseEnv` inline.
  A renumbering can stand in for a smaller degree: in WavePatchInit it numbered the OSPanic message's address (hoisted out of the loop by the backend's code motion, with the register that codegen gave it at the call) after the memsets that follow the call, which no source can do.
  That number only lets the simplifier remove a few short temps before the address, so that the address is removed in the first scan; the original has the same effect with fewer neighbours: ours had five parameter variables of an allocation inline holding the byte sizes, which the original doesn't (see the last note of [regalloc-parameters.md](regalloc-parameters.md)).
  So when the value it moves can't be created anywhere else, look for neighbours that the original lacks.
- `;@N` after an instruction in a listing is the source line of the statement that generated it, and the summary shows it after "first set by"; values made by later passes (hoisted, CSE) have none.
- `--diff` is for structural differences: it says which statement to rewrite, without `marker__` calls.
  Our instructions carry their line from the compiler; an instruction that a later pass made (spill code, a peephole rewrite) gets the line of the instruction next to it in that pass's listing, marked `~`.
  The original's instructions have no lines: an extra one is placed by the lines of the paired instructions around it.
  Inlined code has the line of the call, and the prologue and epilogue have none.
  Unlike `func_diff.py`, it pairs a bare address in the original (`lis r0, 0x800c`, where dtk found no relocation) with our symbol at that address, and compares branches by where they go, not by label number, so one extra label doesn't make every later branch differ; a branch to another place is marked "goes elsewhere".
  The `structure` count of the summary pairs them the same way, so it can be much lower than `func_diff.py`'s: wrMain's main once had 56 wrong lines in the queue and 4 here.
  The scheduler interleaves statements, so one statement can show up in several hunks, and a hunk can hold several statements.
- The full report is in `build/GWRE01/explain/<unit>.<fn>.txt`.
- `--version V` (GWRJ01, GWRP01, WR0925KUS) explains the unit as built for V, against V's asm, after `configure.py --version V`, as `func_diff.py --version V` does; `mwcc_whatif.py` takes it too.
  The report is then in `build/V/explain/`.
  The register mapping works only where the structure matches; with structural differences, fix those first (`--diff` says where they are).

## Reversing the compiler's decisions

`tools/mwcc_whatif.py <unit> <fn>` finds the compiler decision where our code and the original's part ways.
The explain compiler logs the decisions it makes in the function, then the tool compiles once per decision with that one reversed (in parallel, a few seconds for most functions) and lists the reversals that bring the diff closer to the original.
Every reversal keeps the code correct, so one that matches says what the original compiler did differently; it doesn't give the source.

| Kind | The compiler's decision | Reversed |
|---|---|---|
| `cse` | IR optimizer: an expression reuses the value of an earlier identical one | computed again |
| `copyprop`, `exprprop` | IR optimizer: a read of a variable replaced by the value or expression last assigned to it | the variable is read |
| `vn` | backend value numbering: an instruction removed because its value is already in a register (an `mr` may replace it) | kept |
| `bcopy` | backend copy propagation: the uses of an `mr` read its source, and the `mr` goes | kept |
| `hoist` | loop code motion: a loop-invariant instruction moved before the loop | left in the loop |
| `coalesce` | register allocation: a copy merged, or kept because it is outside the coalesce window | the other way |
| `sched` | the scheduler issues one ready instruction before the others | the runner-up first (`--alts`: each other one) |

| Command | What it does |
|---|---|
| `mwcc_whatif.py <unit> <fn>` | Tries every reversal, lists the ones that lower the count, `MATCH` for one that matches |
| `--greedy` | Keeps the best reversal and searches again, until it matches or nothing helps: for two or more decisions |
| `--show <kind>#<n>,...` | Compiles with those reversals and prints the diff, like `func_diff.py` |
| `--list` | Lists the decisions only, each with its reason, then the near misses |
| `--near` | Lists every near miss (by default the first 20) |
| `--kinds cse,vn` | Only these kinds |
| `--with <kind>#<n>,...` | Applies these reversals in every run (numbers after a reversal can shift: list them again with `--list --with`) |

Reading it:

- Each reversal has these lines: `ours:` is the decision as our compile made it, `why:` the conditions that made the compiler decide so, and `original:` is what the compiler does instead when it is reversed (for a `sched`, the instruction it issues first).
  The output ends with a summary line (the counts and the best reversal; with `--greedy`, the kept reversals), so `| tail` keeps it.
- `why:` is there for `cse`, `copyprop`, `exprprop`, `vn` and `bcopy`, and it names what the original's source needs for the other choice:
  - `cse`: the value is available on every path from the first line, and nothing in between writes the variables it reads (nor calls or stores through a pointer, when it reads memory).
    So the original had a write, a call or a store in between, or a path that doesn't compute it, or another expression (a cast, another type).
    An expression that reads no variable (an address like `&table + 12`) is killed by nothing: only another path, or another expression, recomputes it.
  - `exprprop`: a variable assigned an expression is replaced by it when it is read only once in its block: a second read of it in the block keeps the value in the variable.
  - `copyprop`: a copy or constant reaches the read on every path, and the read is in no deeper loop.
  - `vn`: the same instruction computed or loaded the value in the same extended block, and nothing in between changed its inputs or wrote that memory.
  - `bcopy`: the copy reaches each use with nothing writing its source in between, and no use is itself a copy.
    Its "the destination is a temporary, not a variable's register" is always true in C (see the table below): a copy into a named local is removed too.
- Then the near misses: what a pass found again but didn't reuse, and what stopped it.
  They answer the other direction, when the original reuses a value that ours computes again (or removes a copy that ours keeps): look for its line there.
  A near miss on a line where our code differs from the original's comes first, marked `*`.
  - `cse`: an expression computed again, the earlier one it matches, and what killed it ("the call to f at line 12 may write g", "the assignment at line 12 writes i", "on the path through lines 10-11, ...", or "the path through lines 10-11 doesn't compute it", for another branch or a loop entry).
  - `exprprop`: a read not replaced by the assigned expression, because the variable is read several times in its block, the types differ, or a write killed it.
    "The types differ" is usually an `s32` read in `int` arithmetic or a compare, which the front end retypes to `int` (the type note under "read exactly once" in [copies-and-coalescing.md](copies-and-coalescing.md)).
  - `copyprop`: not replaced because the read is in a deeper loop, or the types differ.
    A read in a call's arguments is never replaced and is not listed: the compiler marks those reads before it looks for candidates (see "Start of the pointer" in [loop-pointer-steps.md](loop-pointer-steps.md)).
  - `vn`: a load of the same address as an earlier one, after a store or call that may write it, or once no register holds the value any more.
  - `bcopy`: a copy kept, because a use is itself a copy, the source is written before a use, a use is in a block the copy doesn't reach on every path, or its source is a machine register (an argument).
    The colouring can still merge such a copy (`mwcc_explain.py` says which copies it kept); those merged are left out.
  Near misses are not decisions: they can't be reversed, only explained.
- Decisions are numbered per kind in the order the compiler makes them; lines are source lines of `src/<unit>.c` (or of the header an inlined function comes from).
  Registers in the descriptions are virtual (32 and up) before colouring.
- The numbers (`sched#71`) and the virtual registers change with any edit to the unit, so don't write them in a `TODO` or a note: describe the decision in words ("the original issues the reload of `NumReplayCameraShots` before the load of `numTriggers`").
- A reversal is a target, not a fix: find a source spelling that makes the compiler decide that way by itself.
  The table below covers only the kinds whose conditions we read in the compiler's source and whose spellings fixed more than one function here; for the other kinds, read the solved cases.
  Add yours to the solved cases when a reversal leads you to a source change that matches or lowers the count.
  For a `cse` or `vn`, what makes the second computation differ from the first (a cast, another type, an assignment in between; its `why:` lists what would kill it); for a `sched`, the reason given is the test of `select_ready_coloring_node` (`Scheduler.c`) that decided, and "tie: it came first before scheduling" means the order of the instructions before scheduling, which follows the source.
- A reversal that matches only with registers masked (the second count is 0) shows the structure; the registers then follow from colouring (`mwcc_explain.py`).
- A `cse` reversal that changes only registers (the count with registers masked is the same with and without it) doesn't show that the original made that decision: undoing a CSE adds a value and renumbers the values after it, and other source changes renumber them too.
  Seen here: UpdateCameraShotsAndProjection matched with the CSE of its window index undone, and also with `CurWindowViewports[(int)PlayerWindowToRender]` in its two projection calls, which adds a conversion there and leaves that CSE alone; it is committed with that cast inside the fabricated `WINDOW_ASPECT` macro, with a `TODO` (see [loads-stores-cse.md](loads-stores-cse.md)).
  For such a function, look for any change that renumbers, not only for one that undoes the named CSE.
- A reversal can be a stand-in: when it only changes the dependences that the scheduler sees, another source change that adds the same dependences gives the same code with no such decision.
  Seen here: keeping the value-numbering copies of two 255s of a `GXColor4u8` took DrawScreenSpaceWaterOverlay from 69 lines to 28 (4 with registers masked), but the original keeps no copy: its alpha is an `int` variable, whose `clrlwi` before the `stb` sits in the block when the scheduler runs and is removed after it.
  When no spelling a person would write gives the reversed decision, look at what else in that block would order its instructions the same way.

From a reversal to the source, for the kinds we can explain:

| Reversal | When the compiler makes the decision (refs/mwcc) | So in the original, one of these held | Spellings that fixed a function here |
|---|---|---|---|
| `exprprop`: the original reads the variable | `IroPropagate_PropagateExpressions` forwards an assignment's expression into a later read of the variable only when, among other conditions: both are in one block; the variable is a non-volatile local whose address isn't taken; the assignment's value isn't used, as it is in a test or a chain; the right side doesn't read the variable itself; the read has the assignment's type; the variable is read only once in the rest of the block; and no call or assignment in between changes the variable or what the right side reads | The variable was rewritten in place, assigned in a test, read twice, or another type at the read, or a call or store came in between | The variable rewritten in place: `idx = Music.trackToFileIdx[idx];` (PlayMusicStream), `ref += i;` (SpriteInit). The assignment in the test, `if ((k = ...) < 0.0f)` (UpdateRiderJointSpringsMaybe), but only where [regalloc-case-log-3.md](regalloc-case-log-3.md) (Assignment in a condition) allows it |
| `bcopy`: the original keeps the copy | `can_propagate_copy_to_use` keeps a copy when a use is itself a copy or an `rlwimi` into it, when the source register is written again between the copy and a use, or when a use is in a block that the copy doesn't reach on every path; `CopyPropagation_ReplaceRegisterUses` also keeps a copy out of a machine register (an argument, a call's result) in the pass right after the first value numbering. Its other test, a destination at or below `gInitialObjectGPRLast`, never holds in C: that range holds only the objects allocated before the parameters, the C++ exception objects. A copy into a named local is removed like any other (`next = nearest;` in GetFallenCamBehindDirMaybe) | The copied value went on into another copy, came from an argument or a call's result, or the code around the copy differs; or no copy was kept, and another instruction in the block gave the scheduler the same dependences (DrawScreenSpaceWaterOverlay, in the solved cases) | A call's result in a named local, `nearest = FindNearestBuoy(...);` (GetFallenCamBehindDirMaybe). An `int` parameter, so that the CSE shares `(int)player` between the call and the shift (CheckPlayerStuntRings) |

Solved cases, from a reversal to the source (measured only; one line each, with the note that has the details):

- `exprprop` of a variable into the test that follows its assignment: the original assigned the variable in the test, `if ((k = ...) < 0.0f)` (UpdateRiderJointSpringsMaybe, 86 to 10; [regalloc-case-log-3.md](regalloc-case-log-3.md), Assignment in a condition).
- `hoist` of a constant `li` out of two loops behind an `if`: the original had one loop that assigns a ternary of the two constants, which MWCC unswitches after code motion (PickFinishOrRetireAnimMaybe, 52 to 28; [loops.md](loops.md), Loop-invariant code).
- `cse` of a field's address in a `switch` from the `if` that tests it just before: the original wrote the test bare, `if (s.f)`, not `if (s.f != 0)` (UpdateGhostAnimal, 25 to 0; [switches-and-ternaries.md](switches-and-ternaries.md), Switches).
- `coalesce` of a copy into a named pointer before a loop, kept outside the window: the original indexed the array, `Array[i].field`, so the pointer was a strength-reduced temp (PickFinishOrRetireAnimMaybe, 28 to 0; [loop-pointers.md](loop-pointers.md)).
- `cse` of an array element's address (`&a + 56`) from the stores to its fields into the call that takes it: the elements were separate statics (CpuUpdateNodeLineDistancesAndDirections, 4 to 0; [pooling.md](pooling.md)).
- `exprprop` of a local into the test after its assignment: the original rewrote the parameter in place, `idx = Music.trackToFileIdx[idx];`, which the IR optimizer doesn't propagate (PlayMusicStream, 12 to 0; [regalloc-parameters.md](regalloc-parameters.md)).
- `exprprop` of a row pointer `rec = table[c]` into the one read left after the CSE shared `rec + j * 16` between three stores, which folded the pooled table's offset into their displacements: the original stepped the pointer in place, `rec = StuntRecordsNormal[CourseId]; rec += j;` (UpdateRaceLogic, 260 to 251, the structure right; [addressing.md](addressing.md)).
- `exprprop` of a pointer local `ref = &refs[i]` into the test that reads `*ref`, only registers wrong: the original stepped the array pointer in place, `u32* ref = scene->textureRefArray;` then `ref += i;` (SpriteInit, 7 to 0; [regalloc-parameters.md](regalloc-parameters.md)).
- `bcopy` of the copy of an `s16` parameter's `extsh` into the shift amount of a hoisted `1 << player`: the original called `StartTurboRumble(int player)` in the loop, so the CSE shared `(int)player` as an object, whose copy stays (CheckPlayerStuntRings, 2 to 0; [types-and-arguments.md](types-and-arguments.md)).
- `sched` of a counted loop's `li` (for `mtctr`) issued first before colouring, with `--greedy` stuck after it: the loop stepped a pointer at the end of its body, `link++;`, instead of indexing `links[i]` (InitRiderJointLinks, 9 to 0; [loop-pointer-steps.md](loop-pointer-steps.md)).
- `cse` of an inlined `s8` parameter's conversion to `int` (`(s32)@232`), shared by its two uses, with the original computing it again: the helper took the byte as an `int` parameter, so the conversion happens once at the call (AdpDecodeStereo's `AdpDecodeNibble(..., int header, ...)`, 79 to 43, registers only).
- `bcopy` of the copy of a call's result (`MR rN, r3`), which the original keeps, only registers wrong: the result was a named local, `nearest = FindNearestBuoy(...); next = nearest; next++;` (GetFallenCamBehindDirMaybe, 36 to 15 and to 0 with the float fix; [regalloc-parameters.md](regalloc-parameters.md)).
- `bcopy` of the copies of the second and third 255 of a `GXColor4u8` in a mesh loop, with no spelling that keeps them: no copy is kept in the original, whose alpha is an `int` scaled in place, `a *= refraction;` then `GXColor4u8(255, 255, 255, a)`, not `(f32)a * refraction` passed to the `u8` parameter (DrawScreenSpaceWaterOverlay and four siblings, 69 to 12; [types-and-arguments.md](types-and-arguments.md)).
- `sched` ties among loop-hoisted index sums, with no statement order that fixes them: the original named the sums, `cell0 = ((cellZ & mask) << shift) + (cellX & mask);`, not their operands (WavePatch_SetJetSkiWakeHeights, 15 to 0; [regalloc-named-locals.md](regalloc-named-locals.md)).
- `coalesce` of a loop counter's copy from a global's load, kept outside the window: the counter had counted an earlier loop, so it was a later web (GetWaveHeightAt_SingleZone, 5 to 0; [regalloc-case-log-2.md](regalloc-case-log-2.md), Loop counters).
- `exprprop` of a local copied from a pointer's fields (`pos.x = v->x;`) into its one read in the block, with the other reads, in later blocks, kept on the local: the original read through the pointer at each use, `view.x = v->x - cam.x;` and `d.x = cam.x - v->x;`, and the IR CSE'd the loads (WavePatch_ComputeWaterReflectionTexCoords, 121 to 93, registers only).
- `cse` of a global's mask (`WaveBGStateFlags & 0xFF00`) from an `if` into the `switch` after it, with the original computing it again: the original read the global into a local once, `flags = WaveBGStateFlags;`, and masked the local in both (WaveBGUpdateProgressiveScanPrompt, 4 to 0; [loads-stores-cse.md](loads-stores-cse.md), What MWCC keeps).
- `bcopy` reversal as a stand-in, keeping a copy that only adds a live value: the original had two dead values live across a `memset` (saved registers it never uses), which a print of the weather's name after the loop gives, `DEBUG_PRINT("weather %s\n", WeatherDebugNames[weather]);`, kept as a guess in its `TODO` (14 to 2; [dead-values.md](dead-values.md)); the last 2 lines were a scheduler tie, fixed by indexing `candidates[n]` and `WeatherForecast[race]` instead of stepping two pointer locals (PickWeatherVariantPerCourse, 2 to 0; [loop-pointers.md](loop-pointers.md)).
- A value-numbering copy kept by the reversal, standing in for a renumbering: the count that the lesson loop's test loads again in each pass had to be numbered before the loop body, and only `for (i = 0; i < (n = TutorialLessonsPerGroup[group]); i++)` does it, which the user accepted because a later loop reads `n` (SetupTutorialMenuScreenSprites, 14 to 0; [regalloc-case-log-3.md](regalloc-case-log-3.md), Assignment in a condition).
- Several unrelated reversals (copy propagations, a CSE) that each match: they only renumbered the virtual registers, and the original had one float local fewer, `len = sqrtf(len);` reusing the sum's variable, which moved a stored float's number off the base's number that stops the peephole's `addi` sinking (BuildProgressGates, 3 to 0; [addressing.md](addressing.md)).
  When unrelated reversals each match, look for a renumbering, not for a spelling of each.

Not solved yet, from a reversal (one line each, with the function whose `TODO` has the details):

- `bcopy` reversals as stand-ins: in InitSound and RecordsCycleCourse the original's code has none of the conditions that keep a copy, and the copy that the reversal keeps only adds a value that claims a register; look for the extra live value, not for a spelling that keeps the copy (their `TODO`s; PickWeatherVariantPerCourse, solved above, was one: its extra values were dead; in InitSound it is the rounded `arenaHi` as a codegen temp, see [copies-and-coalescing.md](copies-and-coalescing.md)).
  A kept value-numbering copy into a temp also renumbers: the copy coalesces, and the value then has the temp's number, which is low, since the IR's objects are numbered before the code's values.
  Try `mwcc_explain.py --replay "move rV after rT"`, with `rV` the copied value and `rT` the copy's destination: if that gives every register, the original created the value early, in a variable (SetupTutorialMenuScreenSprites, solved above).

### Past fixes of the same decision

`tools/fix_history.py` turns the git history into solved cases like the ones above.
`scan` compiles each commit's changed `src/*.c` before and after (with that commit's `include/`), scores every function against the original, and for each function that got better records the decisions that the old source made and the new one doesn't (removed), the reverse (added), and the source diff.
Results are cached per commit in `build/fix_history/commits/`, so a scan after new commits only does those.

- **`query <unit> <fn>`** runs `mwcc_whatif.py` and, for each reversal that helps, lists the past fixes that removed a decision of the same kind, best text match first, each with its commit, function, score change and source diff.
  When no reversal helps, it matches the near misses against the fixes' added decisions instead.
- **`query --kind K [--grep TEXT]`** lists the fixes of a kind without running whatif; **`show <commit> <fn>`** prints one fix; **`stats`** counts them.

Reading it:

- A past fix is a spelling that changed that kind of decision once, not one for your function: check it against Fakematches in `CLAUDE.md` like a `rewrite_search.py` candidate, since the history also holds spellings that were later rejected.
- Decisions are compared by their text with line numbers, cycles and register numbers masked; `bcopy` and `vn` texts are in register terms, so their text matches are weak, and `sched` picks aren't recorded.
- Sources that no longer compile with today's generated headers, and functions renamed since, are skipped and counted.

## Explaining an instruction order

`tools/mwcc_sched.py <unit> <fn>` explains why a block's instructions come in another order than the original's (the same instructions, registers masked), and which statement orders of the source give the original's.
Run it before you search statement orders by compiling them (by hand, `try_variants.py`, a permutation script): in a few seconds it tries them all in its model, with the registers that each order gives, and its best orders are the ones to compile.
It runs the explain compiler of `mwcc_explain.py` (`build/tools/mwcc_explain`), which has the scheduler log from `refs/mwcc-stuffed9` 96723fc on.
If yours is older, the tool says so: run `tools/mwcc_explain.py --build`.

| Command | What it does |
|---|---|
| `mwcc_sched.py <unit> <fn>` | Explains every reordered block and searches its statement orders (BuildRegularPose: about 25 s) |
| `--block N` | Only final block `B<N>`, as the output numbers them |
| `--compile K` | Compiles the best K orders of each block with the real compiler and gives their wrong line counts: the proof |
| `--verify K` | Compiles K random statement orders of each block with the explain compiler and checks that the model predicts the compiler's block, instructions and registers |
| `--no-search` | The explanations only (under a second) |
| `--check` | The fidelity check only: exit 1 if the model doesn't reproduce the compiler on some block or graph |
| `--src FILE` | A scratch copy of the unit's source instead (its includes still resolve) |
| `--against-version GWRJ01 --src FILE` | Against the function's copy in another build (`GWRJ01`, `GWRP01`, `WR0925KUS`), compiling FILE, the function as that build had it, spliced into the unit (as `mwcc_explain.py --against-version` does, e.g. `variants/<unit>/<fn>.GWRJ01.c`); both sides are objdump text with `version_diff.py`'s masks, and `--compile` scores the orders against that copy |
| `--orig-input` | Replays the second run on the original's final order instead of our first run's: a pick where it leaves that order says the original's block holds an instruction that ours doesn't (a block cut elsewhere, see [scheduling.md](scheduling.md)) |
| `--picks N`, `--search N`, `-j N` | Picks explained per block (6), orders tried per block before a local search (5000), parallel compiles (8) |

Reading the output, in its order:

1. The first lines say whether the replay reproduces the compiler on every block of the function, and whether the interference graph and the colouring are rebuilt as the compiler's.
   A block or class where they aren't gets no advice: it says so instead.
2. Each reordered final block starts with its `VERDICT`, one per block of the first run in it.
   This is the answer; read it first:
   - `FIXABLE by a statement order, in the model`: the order named gives the original's order, every instruction in its place, and with predicted registers the original's registers too.
   - `PARTLY`: the best order takes the block closer (the counts given) but not all the way.
   - `NOT FIXABLE by a statement order of this block, in the model`: none of the orders tried beats the current one.
     The rest comes from the expression's shape, the registers or code outside this block.
   - `CAN'T TELL`, with the reason, and no order proposed:
     - the block holds code hoisted out of loops, a loop that the compiler unrolled, statements of different branches or loop bodies, or statements generated in another order than the source's.
       Its input order then follows the IR, not the statements, and a statement order can't express it.
     - the model can't follow the original's order (a `NOT READY` pick in the detail), and no order tried gives it.
     - only the registers differ and they can't be predicted (temporaries not numbered in statement order, an instruction whose spilled operands don't line up).
     - the block holds one statement: only its operands' order can change.
   "In the model" means a candidate: `--compile K` gives the real counts.
   The verdict also says how the order works: through the first run's order, or with that order unchanged, through the temporaries that it renumbers and the registers the colouring then gives.
3. Then the search: the constraints, how many orders, whose registers scored them, the current order's counts, and the best orders.
   "Line 583 before line 588" moves the statement of line 583 right before that of line 588.
   For the best it says why it wins: how many temporaries it renumbers, which values the colouring then gives other registers, and the second run's result.
   When nothing is better, it lists the first instructions whose registers differ: they come from outside this block's statement order (`mwcc_explain.py`).
4. Last, the detail: the scheduler's picks where ours parts from the original, which explain the verdict but don't replace it.
   - The second run (after colouring), replayed with the original's registers on our first run's order, against the original's actual order.
     When that gives the original's order, the difference is in the registers: "REGISTERS" says so.
   - The first run (before colouring), against a PROXY when the block is scheduled again after colouring.
     The original's first-run order isn't known, so the proxy is its final order, one order that the second run would keep.
     A `PRIORITY` or `NOT READY` against the proxy says only that the first run can't give the proxy, not that no statement order helps; its conclusions are marked "(against the proxy)".
     On BuildRegularPose before 35a6dec, the proxy picks were all `PRIORITY`, and the search still found "rest before gain", which works through the registers.

   The pick verdicts:
   - `TIE`: equal in everything the scheduler compares, so the instruction generated first wins.
   - `PRIORITY`: ours wins by the critical path, by the number of dependents for which it is the last input, by its height (the longest chain of latencies to the block's end, both chains given), or before colouring by its opcode's rank.
     No statement order fixes that pick against that target: the dependence graph would have to change.
   - `NOT READY`: the original's instruction waits in our graph for an input (with what makes the dependence: a register, memory that may alias, a barrier), a latency or a busy unit.

How it works:

- The explain compiler logs every block the scheduler orders: the instructions as the scheduler gets them, their operands and memory, the dependence graph, each pick, and what the colouring reads (`INTERFERENCE INPUT`).
  `mwcc_schedmodel.py` rebuilds the graph and replays `Scheduler.c` with the 603 machine model: `Scheduler_Schedule` has no case for `-proc gekko`, so it falls to the default, `machine603`, not the 750's (see [scheduling.md](scheduling.md)).
- The scheduler runs twice: before colouring on virtual registers, and after it on the blocks that a later pass changed (the peephole folding an `addi` into its loads, for one), starting from the first run's order.
  Real registers add dependences in the second run (a register read, then written again), so its order depends on the colouring.
- Before searching a block it checks that the block's statements are one straight run of simple statements of the source, generated in the source's order (a control statement's code may come first or last, where it stays).
  A statement with no code of its own (its value computed where it is used, like `z = ...;` before `a.x = z;`) may lie between them: it moves with the statement that uses it.
- The search moves whole statements (the instructions of a source line), keeps every dependence between statements (a value or memory that one writes and another reads, a value one computes and others reuse, a load and a store through pointers that may alias), and for each order it predicts:
  - the first run's order, by the replay;
  - the numbers of the temporaries: codegen numbers its temporaries in statement order, so each statement keeps its range of numbers and the ranges are dealt out in the new order; the IR's own values (a struct's fields made into locals, like `rest.x`, numbered where they are first assigned; a value kept for a later statement, like `dx = @734 = ...` read by `rel.x`, numbered where it is first reused) are numbered down in the order the IR made them;
    a value that the IR names `@n` counts as the IR's even when no earlier block holds a float, and a kept value is numbered where it is first reused whatever the order of the statements that define it (BuildStandingPose's position loads in dx, dy and dz, which the pelvis reuses: before, its block was `CAN'T TELL`);
  - the interference graph, rebuilt with the block's instructions in the new order (the other blocks' edges stay), and the coalescing of copies again;
  - the colouring, replayed on that graph with the new numbers (`mwcc_colouring.py`), which can give values other registers even when the first run's order is the same;
  - the second run, on those registers.
- It scores each order by the wrong lines of the block with registers masked (as `func_diff.py` counts them, against the original), then the instructions whose registers differ from the original's.
  That count doesn't see alike instructions in another order (two constant loads, registers and symbols masked), so `FIXABLE` also needs every instruction in its place.

Limits:

- On BuildRegularPose the predicted block (instructions and registers) was the compiler's for every order compiled: 30 of 30 random orders before the call (35a6dec^), 30 of 30 after it, 30 of 30 of the hips.
  On BuildStandingPose's JP copy, 10 of 20: an order that moves a statement far (lean before the first statement) renumbers the IR's values of later blocks, which the model keeps, so its registers there are a guess; check its best orders with `--compile`.
- The model doesn't see what a new order changes before code generation, so it leaves those orders out: a value that another statement would compute first (a common subexpression that moves: the model allows 2 of the 720 orders of the hips' bases and offsets that a brute force compiled), and a load moved across a store through another pointer, which changes what the IR optimizer reuses.
  Search those by compiling (with the model's best as the starting point).
- No register prediction when the block's temporaries aren't numbered in statement order, or when a pass after colouring rewrote an instruction's registers (`mr` into `addi`): the search then scores with our registers or the original's, and says whose.
- Where a class spilled, the header says `round 2 replay EXACT` and the registers come from the last colouring round, with the spill code's operands as that round numbers them; an order is predicted only if it keeps the first run's order and every earlier round's spill set, and the others are scored with ours (following a changed first-run order through the spill rounds would need each earlier round's graph rebuilt, its spill code placed again and the spill temporaries renumbered).
  `--verify` then compiles only the predicted orders: 3 of 6, 1 of 7 and 1 of 1 matched on three spilling blocks (WavePatch_ComputeWaterReflectionTexCoords B30, WavePatch_ComputeRefractionTexCoordsAndTangents B16, main B33), and the misses checked were orders that the model renumbers otherwise than the compiler (temporaries numbered below a value that an earlier block defines, two kept IR values), not the spill rounds.
- The second run is reconstructed only for the block it explains; an order can change the registers of other blocks too, which the score doesn't count (the function's count from `--compile` does).
- `--compile` and `--verify` rewrite only runs of simple statements.
- The block-shape check reads braces and keywords, not C: a macro that expands to several statements or an unusual layout can make it refuse a block, or accept one it shouldn't.
- TRK units use `-proc 603e`, whose model the replay doesn't have: their blocks are reported as disagreeing.
- Seen here: before 35a6dec, BuildRegularPose's statements before ApplyRiderBobMaybe gave the same first-run order in every statement order; "rest before gain" won only through the registers: it renumbers 22 temporaries, the colouring gives 14 values other registers, and the second run then issues the block as the original (35 masked wrong lines in the block to 4; 621 to 570 in the function).
  After the call, `rel.z` before `rel.y` is the best of 2008 orders (38 to 31 in the block; 569 to 564 compiled), as the 8400-order brute force found, at the cost of 11 more wrong registers.
- Also seen: UpdateDeformableObjVertHeights' entry block holds the loop-invariant constants of its loops; its input order follows the code motion, and the tool says so instead of proposing orders.
