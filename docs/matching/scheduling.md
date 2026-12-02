# Instruction order (scheduling)

Split from [register-allocation.md](register-allocation.md).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

`tools/mwcc_sched.py <unit> <fn>` explains a block's order pick by pick and tries every statement order in its model, with the registers each gives: run it before any search over statement orders (see "Explaining an instruction order" in [tools.md](tools.md)).

How MWCC orders the instructions of a block (`Scheduler.c`, `MachineSimulation603.c`, `CodeGen.c`, `Peephole.c`):

- **Each block is scheduled once**: blocks without `flags & 3` before register allocation, the others after it.
  A block scheduled before register allocation is scheduled again after it when a later pass inserts or removes one of its instructions (`PCode.c` clears its scheduled flag), as when the peephole folds an `addi` base into the loads that use it; that second pass sees the real registers, so a value waits for the earlier reader of its register.
  Seen here: ResetJetSki's probe block has the original's load order after the first pass and loses it in the second.
  `-proc gekko` selects the 603 machine model (`MachineSimulation603.c`), not the 750's: it issues up to two instructions per cycle; among ready ones it picks the one on the critical path (its latest start cycle reached), then the one with more unscheduled dependents, then the greater height (longest latency path), then, in the pass before register allocation, the lower opcode rank (a copy before an `add`), then the source order.
  A statement order can change the second pass without changing the first: it renumbers the temporaries, the colouring gives them other registers, and the second pass sees other dependences (BuildRegularPose's "rest before gain", in [tools.md](tools.md)).
  `mulli` has a latency of 3, so an independent instruction normally fills the slot after it.
  "More unscheduled dependents" counts the dependents for which it is the last unscheduled input (`CountScheduled` in `select_ready_coloring_node`), and a tie on all of these keeps the one generated first, so two loads a slot apart at such a tie were generated in the other order.
  Not solved: in ReseedHullIfMisoriented one load is a slot away from the original's at such a tie, and in ResetJetSki one load is a slot away by its count of dependents; their `TODO`s list what was tried.
  Not solved either: in UpdateJetSkiSprayParticles' screen box block, one load taken by height before the other in the scheduling before colouring changes every spill after it (`mwcc_whatif.py` reversing it alone: 116 masked wrong lines to 77).
- **A copy (`addi rC, rA, 0x0`) after an independent `add rB` in the original, where ours issues the copy first, means the `add` had a dependent in the block that later went away**: at a tie the copy wins by its opcode rank, and a dependent gives the `add` more height.
  The dependent can be a copy that register allocation coalesced: the `add`'s value read again elsewhere in the function, so that the named pointer became a copy of a CSE temp.
- **A pointer local's `addi` before an argument copy in the original, after it in ours, with the pointer in the copied parameter's register, can be the pointer read by the block's own loads.**
  The loads give the `addi` dependents, so the first scheduling issues it before the copy, and the pointer is live beside the parameter and gets a register of its own; the peephole then folds the loads back onto the base (`lfs 0x7f4(r30)`), so the final asm doesn't show the pointer in them.
  Seen here: `pelvisJoint = &jetSki->riderJoints[JOINT_PELVIS].pos;` read as `pelvisJoint->x` in the `rest` statements right after it gave the original's `addi r25, r30, 0x7f4` before `mr r3, r24` (BuildRegularPose, 58 masked wrong lines to 55), where `jetSki->riderJoints[JOINT_PELVIS].pos.x` there left the pointer in `r24`, after the copy.
- **The scheduler never moves an instruction across a block boundary, so where the blocks are cut shapes the order** (`CodeGen.c`, `PCodeUtilities.c`, `Peephole.c` in refs/mwcc; `mwcc_explain.py <unit> <fn> --blocks` shows both steps for a function):
  - Code generation starts a block after each call and each branch, at each label (a loop head, the join after an `if`, a `case`, a `goto` target), and at the start of a statement once the current block holds over 100 instructions.
    That count is of the instructions as first generated, before any optimization, so it depends on how much code the statements before produce, inlined functions included.
  - Before scheduling, `Peephole_MergeAdjacentBlocks` joins a block with the next one only when the first has no call or instruction with side effects, doesn't end with a conditional branch or a jump elsewhere, goes only to the next one, the next one has no other predecessor and isn't the epilogue, and together they hold 100 instructions or fewer (counted after the optimizer, which removes many).
    So the statement cuts of a long straight-line function stay: two blocks of 95 and 87 instructions can't merge.
  - A cut in another place than the original's shows as differing code on the statements just before and after it, in an otherwise matching function.
    Seen here: ComputeRiderRestOffsetsMaybe is cut at lines 213 and 228 by the 100-instruction rule, and its differences are on lines 211-215 and 225-232; the original's cuts were probably at other statements, because the code before them generated another count of instructions.
    To count them, `mwcc_explain.py <unit> <fn> --section "PCODE INITIAL CODE"` tags each instruction with its line (`;@2212`): sum the tags from the block's first line.
    Not solved: BuildWavePatchGrid's first vertex comes to exactly 100 before the `minZ` statement, so the cut falls one statement later, at `maxZ`, where the original mixes `col++` into `minZ`; any one instruction more there moves the cut (`mwcc_whatif.py` finds three CSE reversals that do), but no spelling tried adds one (see its `TODO`).
  Seen here: `state = WakeVtxStates[i][row]; v = verts[row];` with `PSMTXMultVec(..., &verts[row][0])` in the `else` instead of `&v[0]` (UpdateJetSkiWakes, 2 wrong lines to 0); `mwcc_whatif.py` named the scheduler pick, and the `else` spelling came from trying the other reads of `v`.
- **The peephole runs between the first scheduling and register allocation, and can move an instruction after it was scheduled.**
  When it folds two `rlwinm` (`srwi`, `clrlwi`, `extrwi`...) into one, it keeps the later one's position, so a shift that comes later than ours can be a shift and a truncation that were folded.
  Seen here: `if (key > (oKey = (svoice->sInfo >> 24) & 0xFF))` matched DoSetPitch, where `oKey = (u8)(svoice->sInfo >> 24);` put the `srwi` in the `mulli` slot.
  An instruction that the peephole removes still delayed its dependents in the scheduling: a store issued one slot later than ours, behind an independent store, can wait for a mask that is gone from the final code.
  Seen here: `lbz; sth lbl_80691B56; sth lbl_80691B54` matched as `lbl_80691B54 = lbl_80691B20[1] & 0xFF; lbl_80691B56 = 0;` with an `s8` array (its `extsb` and `clrlwi` vanish after the `lbz`), where the plain `u8` read stored `lbl_80691B54` first (PasswordEntryUpdate; `mwcc_whatif.py` named the tie of the two stores).
  No compiler version or flag gave the original's order.
- **Two independent chains interleaved in another order can be steps that the original wrote as separate statements.**
  Seen here: `x = CLAMP_MAX(x, 31); z = CLAMP_MAX(z, 31); x = MAX_ZERO(x); z = MAX_ZERO(z);` gave the original's interleaving of the two cell clamps, where `x = MAX_ZERO(CLAMP_MAX(x, 31));` for each cell didn't (DrawCourseGeometry, 11 masked wrong lines to 9).
- **Two `li` of loop initial values follow the order of the statements that set them, and a declaration's initializer comes before the `for`'s own.**
  Seen here: `s32 j = 0; s32 nearest = -1;` with `for (; j < NumBreakables; ...)` gave the original's `li r5, 0; li r6, -1` (LinkBreakablesToWaveZones).
  The `for` initializer can list the counter first too: `for (i = 0, best = -1, bestRank = -1; ...)` gave `li r6, 0; li r0, -1; li r9, -1`, where `best = -1; bestRank = -1;` before `for (i = 0; ...)` put the counter's `li` last (PrepareRacerAheadIndicator, 2 to 0).
- **An argument's `li` after the `addi` of a sum in the original, before it in ours, can be the sum done as a statement before the call.**
  Seen here: `row += col; DrawNameEntrySpriteDuotone(0x33 + row, 0x64, ...)` (PasswordEntryDraw, 2 to 0); no order of the three terms in the argument did it (`rewrite_search.py` tries this as `sum_stmt`).
- **Float stack arguments all computed before the first of their `stfs`, where ours computes and stores each in turn, were `f32` locals assigned before the call.**
  Seen here: `hintx = ...; hinty = ...; hintz = ...;` then `SolveTwoBoneIkMaybe(..., hintx, hinty, hintz)` in both arm calls took BuildRegularPoseDolphinMode from 87 wrong lines to 16, where a `Vec hint` got 53; the same locals in BuildPoseFromAnimWithArmIK's leg calls took it from 308 to 236.
  The idiom is already in wrRiderPose.c and wrRiderStuntPose.c (`hint0x`...).
- **An `(s16)` cast on an index written in place (`verts[(s16)((a + b) % n)]`) can be an `s16` local reused for each index, and the scheduling of the whole block follows it.**
  Seen here: `row = (...) % n; verts = ...; x0 = verts[row][4].x; z0 = verts[row][4].z; row = (...) % n; x1 = ...` reusing the function's `row` took UpdateJetSkiWakes from 52 wrong lines to 2 in `try_variants.py`, where the cast in place, or the same with `verts = ...` before the first `row`, kept the divisions in another order.
- **The `li` of a constant assigned to a local before a loop, issued earlier than the original's among the loop's hoisted constants, can be a local of a narrower type.**
  Seen here: `iconX = 118; frameX = 42;` before the second loop, converted to float in it, with `s16 iconX, frameX` like the function's `s16` y coordinates, put the hoisted `lis` of a color constant before them as in the original (DrawChampionshipDayWeatherTable, 5 wrong lines to 0); no order of the setup statements and no `mwcc_whatif.py` reversal did.
- **Loads of one block in another order, with the registers of a pointer local off too, can be a pointer local to a struct member that the block reads several times.**
  Seen here: `up = &bones[BONE_JETSKI].up;` read as `up->x`, `up->y`, `up->z` in the test of PinLeftFootToPoseAtLowSpeedMaybe moved its toe loads ahead of the target's last load and gave the toe pointer the original's `r7` (19 wrong lines to 6), where `bones[BONE_JETSKI].up.x` in place did not; `up` had to be declared before `toe` (16).
- **`#pragma scheduling off` before a function shows the order the instructions were generated in**, which is the order the scheduler starts from and keeps at a tie.
  Remove it after: the registers change too, since the other blocks are no longer scheduled before the colouring.
  Seen here: it showed that DrawMiniMap generates `HudMapTexHeight * 0.5f` before the product it is added to, though ours schedules it after.
  `#pragma debug_listing` is accepted but prints nothing: the listing functions are empty in the release compiler (`PCodeListing.c` in refs/mwcc).
- **Independent stores of constants can be reordered freely**: four stores in ResetGameDataToDefaults matched in six source orders, so the first order that matches is not evidence.
- **Independent loads and subtracts before a loop don't come out in source order: permute the statements with `try_variants.py`.**
  Seen here: the original computes five color deltas as dg, range, dr, da, db, and that source order put dg last; `range, dr, dg, db, da` followed by `span = ...` (of 240 orders) gave the original's order, 99 wrong lines to 61 by try_variants (WavePatch_ApplyFoamAndSprayColorsMaybe_80023734).
- **Not solved: a parameter's copy scheduled after the other parameters' copies in the prologue, where ours has it in argument order, is copied at an inline call site**: the inliner gives an inline's parameter a temp and an assignment when its body writes the parameter or takes its address (`setup_inline_locals_and_arguments` in `CInline.c`), and the assignment comes after the entry copies.
  Seen here: LoadSndFileAsync matched only with a junk `char* n = name;` passed to the inlined FindSndFileOffset, and only when `n` is declared after the other locals (declared first: 14 wrong lines), where inliner temps also go; its `TODO` lists what was tried.
