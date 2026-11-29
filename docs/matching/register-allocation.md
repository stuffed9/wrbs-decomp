# Register allocation

What to try when only register numbers differ, how MWCC colours registers, and how it orders the instructions of a block.
The cases, grouped by the source change that fixed them, are in [regalloc-case-log.md](regalloc-case-log.md), [regalloc-case-log-2.md](regalloc-case-log-2.md) and [regalloc-case-log-3.md](regalloc-case-log-3.md).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

## Method

1. Make sure the code is equivalent: in objdiff, click a swapped register on each side, and the highlighted uses should line up.
   `tools/func_shape.py` prints the mapping of the original's registers to ours.
2. Ask the compiler why with `tools/mwcc_explain.py <unit> <function>` (see [tools.md](tools.md)).
   For each wrong register it names the virtual register and the local behind it, its place in the colouring order and why, and the registers its neighbours held when it was coloured; it also lists the copies that stay as `mr`/`fmr` and why.
   It also tries every declaration order of the named locals by replaying the colouring, and prints the orders that give the original's registers, or says that none does.
   Then it names the value that the original probably created at another time (earlier, later, in a named local or not), with the source lines around it: a lead for the rewrite, not a prediction.
   That tells you which value has to be coloured earlier or later, or which copy has to go, before you guess at spellings.
3. Run `tools/rewrite_search.py`: it tries declaration orders, integer types, statement swaps, a local replaced by its expression, a re-read instead of a local, chained and split assignments, ternary against `if`, an assignment moved into or out of an `if` condition, a chained initializer in a `for`, a sum done as a statement before its use, and their pairs.
4. Then try by hand what it doesn't: a temp for a sub-expression, an alias of a parameter or global (or removing one), a pointer local against indexing, a reused variable against a new one, an assignment inside a call argument, a `static inline` helper.
   The case logs list these by symptom.
5. Changes combine: when one does nothing, try it together with another (FFTInitBitReverseTable needed both `j + i` and the order of `int j; int i;`).
6. Then the permuter ([permuter.md](permuter.md)), or `Coloring.c` in `refs/mwcc`.

## How MWCC colours registers

From `CodeGen.c`, `Coloring.c`, `InterferenceGraph.c` and `ValueNumbering.c` in `refs/mwcc`, and SMS.

- **Virtual registers are numbered parameters first, then named locals in reverse declaration order, then compiler temps.**
  `Coloring_SimplifyGraph` pushes the nodes in virtual-register order and `Coloring_SelectColors` pops them, so the highest-numbered node is coloured first and takes the lowest free register (`r0`, then `r3` and up; callee-saved ones count down from `r31`).
- **A callee-saved register is claimed only when no claimed one is free, and a node takes the lowest-numbered free one among those already claimed** (`Coloring_SelectColors`).
  So a value in `r28` although nothing in `r31` lives beside it was coloured after `r28` was claimed: it is a named local declared after the value that claimed `r28`, not a later web of a reused variable (those are coloured early and take `r31`).
  Seen here: LoadSoundBanksToAram matched (2 to 0) once the last loop's file pointer and counter were their own locals (`file` declared after `offset`, and `j` for the earlier loop's counter so that `i` starts in the last loop), where reusing the first block's `file` and the first loop's `i` put both in `r31`.
  A loop that goes on from where an earlier loop stopped is the same: `for (group = i; group < SoundStackDepth; group++)` with its own `group`, not `for (; i < ...; i++)` (LoadSoundStateStack, 89 to 31 in `try_variants.py`; reusing `j` or `count` did nothing).
- **Nodes with as many neighbours as there are registers are ordered by spill cost / degree, not by number**: `Coloring_SimplifyGraph` pushes the cheapest first, so it is coloured last and gets the lowest callee-saved register.
  The spill cost counts each use twice and each definition once, times the block's execution weight (`SpillCode_ComputeSpillCosts`).
  In a long function, values that live across calls are such nodes, and declaration order then does nothing.
  Seen here: in BuildFallenPose no order of the five declarations changed a register; not solved, but the cause is a propagation (the `exprprop` note below), and its `TODO` lists what was tried.
- **Every compiler temp outranks every named local**, and a local in an inner block outranks the outer ones.
  So a value that is a CSE temp in the original and a named local in ours (or the reverse) gets another register with the same instructions.
- **Inside an inlined helper the order flips**: its last-declared local gets the highest register.
- **A reused variable starts a new web at each assignment, and the later webs rank like temps** (`split_variable_range` in `IROUseDef.c`).
  To lower a value's priority, give it its own variable; to raise it, reuse one.
  Seen here: values in distant parts of BuildHoldOnPose that share `f28`, `f27`, `f26` in the original were one variable reused (`mx`, `my`, `mz`).
  The later webs are new objects named `@...`, like CSE temps and an inline helper's parameters and locals: all of them get virtual registers after the named locals (`allocate_object_registers` in `CodeGen.c`), and only they can coalesce.
  Exactly: `CodeGen.c` opens the coalesce window after the function's own register locals get their numbers, and `SpillCode_CoalesceCopies` merges a copy only when the two don't interfere and either one is a physical register or both are inside the window.
  So a copy between two of the function's named locals, or between a named local and a temp, always stays as `mr`/`fmr`; `mwcc_explain.py` prints the window and each copy's verdict.
  Seen here: in CollideProbeWithCourseOutBuoys the local `dist` is `f44`, the window starts at `f45`, and both copies of `dist` into the inlined `sqrtf`'s results stay as `b; fmr` on its skip path (`return x`), where the original has the root in the sum's register.
  The sums written as expressions, `if (dx * dx + dz * dz > max) continue; ... dist = sqrtf(dx * dx + dz * dz);`, made them CSE temps and removed both (16 masked wrong lines to 0); with `dist = ...; dist += dy * dy;`, `dist` had no later webs at all (probably because the `+=` reads and writes it in one node).
  So a match that seems to need an unrelated value in a reused variable can often keep its own name another way: the expression written at each use (a CSE temp), or an inline helper whose parameter takes the value.
  Seen here: CollideRacersWithEachOther matched with the closing speed as the `closing` parameter of a fabricated `RecordRacerImpact(a, b, closing, x, y, z)` instead of a second web of the normalizing `t`; a `closing` local in any place of the declarations scored 174, and the dot product written at each of its four uses fixed the registers but recomputed it.
  A named local declared first gets the highest named rank, which is enough when nothing has to coalesce: the probe offsets `x` and `z`, which were the second webs of the pair distance's locals, matched as their own locals declared before `otherScale` and `y`, with `dx` and `dz` for the pair (same function, 134 in any other place).
- **The later webs are made in the order of their variables' first use in the function** (`IroVars_BuildVarRecords`, then the split loop in `IROUseDef.c`), so a later web can need the variable that was used first.
  Seen here: in ApplyForcesAndStepJetSkiPhysics the trick block's half gravity must be a later web of the thrust's `t`, the only float variable used before `x`: in `grav`, `s`, `rollScale`, a fresh local or an inline helper, its volatile registers rotate (18 masked wrong lines to 50).
- **A short-lived value in `r4` means something in `r0` and `r3` interferes with it before scheduling**, even if the final asm doesn't show why: look for a statement with one more step, or the steps in another order.
- **A move between two named locals never coalesces, and neither does a move between a local in its first live range and a temp** (`SpillCode_CoalesceCopies` merges two virtual registers only when both are in the coalesce window or one is physical).
  So `mr rT, rA` in ours where the original writes straight into the value's register means the original's value was a temp there: a CSE result, a later live range, or an inline helper's parameter.
  A dead `fmr f1, f0` before the epilogue means two variables: an inner one feeding the returned one.
  Seen here both ways: the legs' own pointer locals (`hip`, `knee`, `foot`, in their first live range) gave the original's `mr r22, r24; mr r21, r23` copies of the address temps, where reusing the arms' `root`, `mid`, `end` coalesced them (LeanRiderPoseBySlipMaybe, about 124 wrong lines to 99, registers only left).
  And `k = ex * ex + ...; k = sqrtf(k);` reusing an earlier variable removed the `fmr` on the inline `sqrtf`'s early-return path that a fresh `dist` gave (BuildHandstandPose, 606 to 527).
  A dead store doesn't start a live range: `impact = 0.0f;` before the loop left the copy of the first `impact` in CheckCollisionWithBreakables, where the same value in `dist` (dead after its last use) removed it.
- **A value computed into a temp, tested, then copied into the variable before the branch (`fdivs f0; fcmpo f0, f2; fmr f1, f0`), with the `else if` testing the copy, is a named local in its first live range whose expression the IR optimizer propagated into the first test.**
  Expression propagation works only inside one block, on an expression with no call in it, for a variable read once in that block (`IroPropagate_PropagateExpressions`); the test then reads the expression's temp, and the copy into the local stays because a named local's first live range is outside the coalesce window.
  So a call inside the expression blocks it: put the call in its own statement.
  Seen here: `speed = 30.0f * VECMag(&v) / 36.0f; period = zone->periodNumeratorMaybe / (0.01f + speed); if (period < lo) ... else if (period > hi) ...` gave the copy, where the call inside the division computed straight into `period` (UpdateWaveZones); the speed statement also put the constant `30.0f` before `0.01f` in `.sdata2`, as in the original.
  The second such clamp needed its own variable (`target`): in a later live range of `period` the copy coalesced.
- **A named local computed into a scratch register and then copied (`add r3, r0, r10; ...; addi r20, r3, 0x0`) was read exactly once in the rest of its block.**
  The IR optimizer replaces such a read by the assigned expression (`IroPropagate_PropagateExpressions` only does it when the block reads the variable once), the two copies of the expression become a CSE temp, and the local is assigned from the temp with a copy that never coalesces (the note above).
  A second read in the block, or none, keeps the value straight in the local; `mwcc_whatif.py` lists the propagation as an `exprprop`.
  The local's type matters too, as for float conversions (compiler-facts.md): an `int` is propagated into a test against 0 where an `s32` is not.
  Seen here: `int leftHeight` gave the original's `srawi. r5, r0, 14; ...; addi r27, r5, 0x0` before `if (leftHeight != 0)`, where `s32 leftHeight` computed straight into `r27` (AudioVisualizerDrawTexturedQuad).
  Seen here both ways: `skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;` (wrAnim.c's form) instead of `jetSki->e00...` left `jetSki` unread in BuildPoseFromAnimWithArmIK's first block, which ends at `if (animIdx >= 26)`, and removed our copy; in BuildHoldOnPose it left `jetSki` read once, by `if (jetSki->fallOntoGroundMaybe)`, and gave the original's copy.
  And `track = anim->tracks[13]; animFrame = &track->frames[frame]; F(jetSki, animFrame, ...);` gave the original's `addi r27, r6, 0x0` after the frames load, where the read in the call's arguments, `F(jetSki, &track->frames[frame], ...)`, was not propagated (BuildPoseFromAnimWithArmIK, 227 wrong lines to 99 with the find loop's `track` assigned in its test).
  Not solved, the other way: in IsCullCellInFrustum the original reads `minX` in `maxX = minX + 2048.0f + 128.0f`, where ours propagates `minX`'s expression and copies the CSE temp into `minX` (`mwcc_whatif.py` matches with the two propagations reversed); its `TODO` lists the spellings tried.
- **`mr rA, rB` where the source sets a constant comes from value numbering**: a `li` is replaced by a copy of a register that holds the same constant, only for temps (the coalesce window opens after the named locals and parameters), in chains of single-predecessor blocks.
  So a `mr` for a constant that ours writes as `li` can mean the flag temps of an `&&`/`||` chain, a later live range of a reused local, or an inline.
  Seen here: `li r0, 1; mr r5, r0`, then a `li 0` for each group, was `flag = a != 0.0f || b != 0.0f || c != 0.0f;`, where the same logic as two hand-written flags (`hit = flag = 1; if (...) hit = 0; ...`) gave `li r5, 1` (CpuUpdateRecoveryAndRacerProximity).
  And `li r6, 1; li r8, 0; ...; mr r8, r6` was `full = (a != 0 && b != 0) || ABS(stick) > 56.0;`, which a `static inline void` helper with hand-written `full` and `onRamp` flags had faked (CpuUpdatePostFinishThrottle, GetCpuRubberBandSpeedFactor).
  Not solved: the reverse in PrepareSceneObjectsMaybe.
  Not solved either: InitSound's original sets a local to 0 with no `li` of its own, in the register of earlier zero stores; the local as an inline's parameter (`SetDefaultOutputMode(SND_OUTPUTMODE_MONO)`) shares it, but moves the other saved registers (its `TODO`).
- **A loop's step register or a constant 0 in the loop copied from its counter (`li r26, 0; addi r29, r26, 0`, where ours has `li r29, 0`) means the counter variable was used before that loop**, so the loop is its later live range (a temp in the coalesce window, whose `li` value numbering can reuse).
  Seen here: the submesh loops of wrjetskidraw matched with the matrix base held in `j` (`j = DrawJetSkiCharIdx * 20;`) instead of a `firstMtx` local, in about fifteen functions (DrawJetSkiLod0Menu, DrawRiderOnDolphinNight...).
  The same loop in an inlined helper gave the copy too, but wrong registers everywhere.
  The earlier use can be unrelated: the `NULL` stored in each pass of a free loop was copied from `i`, which had held the draw sync token (`do { i = GXReadDrawSync(); } while (...)`), and the same as a separate `token` local gave `li` (FreePlayer1RiderModel, 3 to 0).
- **A named local that feeds a call argument moves its computation before the argument moves**: if the original computes an argument in `r3` before setting up `r3`, the value was a local.
- **A constant used twice from one register (`li rN, K` next to a use of `rV` that also holds `K`) is one variable.**
- **The store order of a chained assignment names the inner target**, and the chain changes the colouring of the whole function.
  Seen here: `progressNodeIdx = ctx.cpuLaneNodeIdx = idx;` stores the `s16` field first (CpuUpdateTargetNode); `scene = CurScenePtr = x;` instead of two statements took RenderP1JetSkiShadowTexture from 166 to 28.
- **One value written twice into one variable is one node**: `u32 v = s->x; v <<= 16; r |= v;` uses one register, `r |= s->x << 16;` two.
- **Not solved: a rotation of float temporaries** means their virtual registers were made in another order, which the order of the expressions controls; 20 reorderings of DrawMiniMap's arrow math all scored the same or worse.
  There, `a / 2.0f + b * c` and `b * c + a / 2.0f` gave the same asm, and so did single-use locals for any sub-expression (they are propagated away), while `c * b` for `b * c` changed it; its `TODO` lists the rest.
  Also not solved in ComputeRiderRestOffsetsMaybe, where the original gives a CSE'd field and constant the registers below a float local and ours gives the local the lowest; its `TODO` lists what was tried.
- **Not solved: a pointer parameter coloured before the named locals** (`out` in `r31` above `cam` and `follow` in GetFallenCamBehindDirMaybe), although parameters get the lowest virtual registers.
  A local copy of the parameter (`Vec2* out = dir;`) and an inline helper that takes it as a parameter were both folded back into the parameter by copy propagation, with the same registers; its `TODO` lists what was tried.
  Lead: a local cast from a parameter of another pointer type solved the same symptom in editMesh.c (Parameters in [regalloc-case-log-3.md](regalloc-case-log-3.md#parameters)).
- **Two copies of a block whose floats are coloured differently in the original are not one inline**: expansions of one inline colour alike.
  In GetFallenCamBehindDirMaybe the fabricated helper gave 41 lines; written out twice with locals declared in each branch it gave 36, and the first copy's floats then matched.

## Declaration order

The cheapest thing to try, and `mwcc_explain.py` searches it for you: it replays the compiler's colouring for every order of the named locals, each moving only among the declarations of its own block, without compiling (up to 9 locals, a beam search above that).
When it says that no order gives the original's registers, don't try more orders: the registers depend on temporaries, on what lives beside them, or on code that differs.
When it finds orders, compile the closest one; "across blocks" means a local needs a number among another block's locals.
When the local it moves is used before that block, declare every local of the function at the top in the order it gives: a C89-style list, with a variable reused where our source had one per block.
Seen here: `p` among the loop's `vt` and `invVt` (UpdateWeatherByLapProgress, 118 wrong lines to 2, after `p` declared last or in a block had failed).
`rewrite_search.py` also tries orders (every order of a block of up to 5, single moves and moves of a run of 2 or 3 locals of one type above that), and `try_variants.py --decl-orders` compiles every order of up to 6.

- **The first-declared local gets the highest callee-saved register, and declaring a local earlier moves it towards `r31`.**
  For a rotated callee-saved block, try moving each declaration to the front first.
- **In a long function the rule can run backwards: locals declared later can take the highest saved registers.**
  Most long-lived values there go through the passes and the spill-cost phase of `Coloring_SimplifyGraph`, not the plain virtual-register order.
  Seen here: `s16 left; s16 right; s16 bottom;` moved from the top of 20 declarations to after the other `s16` screen coordinates took them from `r22`-`r20` to the original's `r31`-`r29`, and every other saved register with them (DrawFreeRoamMap, 88 masked wrong lines to 11); moving them to the top, or any one of them alone, made it worse.
- **A swap of claimed saved registers can need two declarations moved at once, which `rewrite_search.py`'s moves miss.**
  Locals removed in the same simplify pass are coloured highest virtual register first, and each takes the lowest free claimed register, else claims the next one down, so fixing one pair can rotate the next.
  `mwcc_explain.py`'s search finds these, with the "declared before" constraints that every matching order shares.
  Seen here: in DrawChampionshipResultsScreen `color` (claimed `r19`) and `rank` (`r18`) were swapped; the original needs `rank`, then `sprite` and `texObj`, then `color` in the colouring order (11 masked wrong lines to 0), and `rank` alone moved up rotated `sprite` and `texObj` instead (32).
  In UpdateDolphinModeAnim `s32 i;` then `AnimFrame* frame;` declared before `dolphin` fixed a swap of `dolphin` and `i` (28 to 0), where `i` alone moved to the top gave 44.
- **Declaration order also decides which values get the low volatile registers, and which get a saved register at all.**
  Seen here: a counter in a volatile `r11`, with its `li 0` scheduled up into the prologue, where the original has a saved register, was `i` declared after the nested loop counters (`s16 bx; s16 y; s16 n; s16 i; s16 x;`, UpdateWaterRadialGradientTexIncremental, 85 to 21).
- **Float locals too**: in a leaf loop, `f32 bestDistSq; f32 distSq; f32 dx; f32 dz;` fixed every float register (FindRacingLineBuoyIndexAheadOfPlayer, 102 to 44).
- **A float updated in a loop (a running best) that gets a low register is declared last** (UpdateCameraShotTriggers, `f32 bestT = 2.0f;`, 92 to 40).
- **A declaration with an initializer counts by its place in the declarations**: `AudioStream* s; s32 size; int done; BOOL enabled;` matched wrStream's callbacks where `int done = 0; AudioStream* s = ...` did not.
  When the saved registers follow another order than the computations, declare the locals without initializers in the register order and assign them in the computation order: `f32 speed; f32 playerDistSq; f32 targetX; ...` then `targetX = ...; ...; speed = sqrtf(...); ...; playerDistSq = ...;` fixed six saved float registers (UpdateBirdAnimal, 231 asm lines to 175).
- **The order of declarations also moves the stack locals**, even of locals that live in registers: see [stack-layout.md](stack-layout.md).
- When no order works, the value is probably not a named local in the original (a temp, a reused variable, a parameter, an inline's local): see the case logs.

## Instruction order (scheduling)

How MWCC orders the instructions of a block (`Scheduler.c`, `MachineSimulation750.c`, `CodeGen.c`, `Peephole.c`):

- **Each block is scheduled once**: blocks without `flags & 3` before register allocation, the others after it.
  The 750 model issues up to two instructions per cycle; among ready ones it picks the one with more unscheduled dependents, then the greater height (longest latency path), then the source order.
  `mulli` has a latency of 3, so an independent instruction normally fills the slot after it.
  "More unscheduled dependents" counts the dependents for which it is the last unscheduled input (`CountScheduled` in `select_ready_coloring_node`), and a tie on all three keeps the one generated first, so two loads a slot apart at such a tie were generated in the other order.
  Not solved: in ReseedHullIfMisoriented and ResetJetSki one load is a slot away from the original's at such a tie; their `TODO`s list what was tried.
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
