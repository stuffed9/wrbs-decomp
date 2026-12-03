# Register allocation

What to try when only register numbers differ, and how MWCC colours registers.
How it orders the instructions of a block is in [scheduling.md](scheduling.md).
The cases, grouped by the source change that fixed them, are in [regalloc-case-log.md](regalloc-case-log.md), [pointer-locals.md](pointer-locals.md), [regalloc-case-log-2.md](regalloc-case-log-2.md), [regalloc-case-log-3.md](regalloc-case-log-3.md) and [regalloc-parameters.md](regalloc-parameters.md).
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
  Seen here: in BuildFallenPose no order of the five declarations changed a register; part of the cause was a propagation (the `exprprop` note below), and its `TODO` lists what was tried.
- **When a class runs out of registers, the compiler spills and colours it again, with 11 GPR colours (14 FPR) in every round after the first** (`Coloring.c`, `Registers.c`).
  The simplifier gets `Registers_AvailableGPRs()`, the registers not yet claimed, and a round spills only after it has claimed every callee-saved one, so the later rounds count only `r0`, `r3`-`r12` (`f0`-`f13`); `SelectColors` still claims `r31` down to `r14` again.
  The new round's graph is the first one's plus the spill temporaries, numbered after every other value in instruction order; `mwcc_explain.py` replays every round and searches the last.
  A declaration order that spills other values in round 1 changes the spill code, so its last round is unknown: in WavePatch_ComputeWaterReflectionTexCoords' FPRs, 977 of 1000 random orders spill other values (by the replay).
- **Spill slots are allocated by ascending virtual register, round by round** (`InterferenceGraph_SpillRegisters` walks the nodes from 32 up), so the frame offsets of spilled values say how the original numbered them: the declaration order of spilled named locals (see [stack-layout.md](stack-layout.md)), and for temps, the order the compiler created them.
- **Every compiler temp outranks every named local**, and the named locals rank in the order of their declarations in the text, inner blocks included, so a local of an inner block ranks below the outer locals declared before it.
  Seen here: the locals of the two branch blocks of WavePatch_SetJetSkiWakeHeights are numbered after `n` and `i`, the second block's after the first's (`mwcc_explain.py`'s REGISTER NUMBERS).
  So a value that is a CSE temp in the original and a named local in ours (or the reverse) gets another register with the same instructions.
- **Inside an inlined helper the order flips**: its last-declared local gets the highest register.
- **A reused variable starts a new web at each assignment, and the later webs rank like temps** (`split_variable_range` in `IROUseDef.c`).
  To lower a value's priority, give it its own variable; to raise it, reuse one.
  Two webs keep the name: the one read before any assignment (from the function's entry), if there is one, and the one visited last; webs are visited from the latest assignment in the code backwards, so that is usually the first web in the code (`fn_00459420` in `IROUseDef.c`).
  Seen here: values in distant parts of BuildHoldOnPose that share `f28`, `f27`, `f26` in the original were one variable reused (`mx`, `my`, `mz`).
  The later webs are new objects named `@...`, like CSE temps and an inline helper's parameters and locals: all of them get virtual registers after the named locals (`allocate_object_registers` in `CodeGen.c`), and only they can coalesce.
  Exactly: `CodeGen.c` opens the coalesce window after the function's own register locals get their numbers, and `SpillCode_CoalesceCopies` merges a copy only when the two don't interfere and either one is a physical register or both are inside the window.
  So a copy between two of the function's named locals, or between a named local and a temp, always stays as `mr`/`fmr`; `mwcc_explain.py` prints the window and each copy's verdict.
  Seen here: in CollideProbeWithCourseOutBuoys the local `dist` is `f44`, the window starts at `f45`, and both copies of `dist` into the inlined `sqrtf`'s results stay as `b; fmr` on its skip path (`return x`), where the original has the root in the sum's register.
  The sums written as expressions, `if (dx * dx + dz * dz > max) continue; ... dist = sqrtf(dx * dx + dz * dz);`, made them CSE temps and removed both (16 masked wrong lines to 0); with `dist = ...; dist += dy * dy;`, the sum is the first web of `dist` in the code, so it keeps the name.
  Measured there: a live assignment of `dist` before the loop made the sum a later web and gave every float register of the original, while a dead store before the loop, or one more web after the sum, changed nothing; not solved, since the asm has no such code.
  So a match that seems to need an unrelated value in a reused variable can often keep its own name another way: the expression written at each use (a CSE temp), or an inline helper whose parameter takes the value.
  Seen here: CollideRacersWithEachOther matched with the closing speed as the `closing` parameter of a fabricated `RecordRacerImpact(a, b, closing, x, y, z)` instead of a second web of the normalizing `t`; a `closing` local in any place of the declarations scored 174, and the dot product written at each of its four uses fixed the registers but recomputed it.
  A named local declared first gets the highest named rank, which is enough when nothing has to coalesce: the probe offsets `x` and `z`, which were the second webs of the pair distance's locals, matched as their own locals declared before `otherScale` and `y`, with `dx` and `dz` for the pair (same function, 134 in any other place).
- **The later webs are made in the order of their variables' first use in the function** (`IroVars_BuildVarRecords`, then the split loop in `IROUseDef.c`), so a later web can need the variable that was used first.
  Seen here: in ApplyForcesAndStepJetSkiPhysics the trick block's half gravity must be a later web of the thrust's `t`, the only float variable used before `x`: in `grav`, `s`, `rollScale`, a fresh local or an inline helper, its volatile registers rotate (18 masked wrong lines to 50).
- **A short-lived value in `r4` means something in `r0` and `r3` interferes with it before scheduling**, even if the final asm doesn't show why: look for a statement with one more step, or the steps in another order.
- **A move between two named locals never coalesces, and neither does a move between a local in its first live range and a temp** (`SpillCode_CoalesceCopies` merges two virtual registers only when both are in the coalesce window or one is physical).
  So `mr rT, rA` in ours where the original writes straight into the value's register means the original's value was a temp there: a CSE result, a later live range, or an inline helper's parameter.
  A member of a struct local split into a variable (`Vec v; v.x = ...`) is a temp too, so the other way, a copy that the original keeps and ours merges can be a plain local where ours has a struct member (the sign clamp in [switches-and-ternaries.md](switches-and-ternaries.md)).
  A dead `fmr f1, f0` before the epilogue means two variables: an inner one feeding the returned one.
  Seen here both ways: the legs' own pointer locals (`hip`, `knee`, `foot`, in their first live range) gave the original's `mr r22, r24; mr r21, r23` copies of the address temps, where reusing the arms' `root`, `mid`, `end` coalesced them (LeanRiderPoseBySlipMaybe, about 124 wrong lines to 99, registers only left).
  And `k = ex * ex + ...; k = sqrtf(k);` reusing an earlier variable removed the `fmr` on the inline `sqrtf`'s early-return path that a fresh `dist` gave (BuildHandstandPose, 606 to 527).
  A dead store doesn't start a live range: `impact = 0.0f;` before the loop left the copy of the first `impact` in CheckCollisionWithBreakables, where the same value in `dist` (dead after its last use) removed it.
  Seen here: the copy of an inline helper's result into `track` (`addi r0, r3, 0x10; li r0, 0xf; mr r3, r0`) merged when `track` already held an earlier value, `track = GetPlayingMusicFileIdx(); if (track != 0x28 || ...)`, so that the helper's result went into a later live range (InitCourseMenu, 3 to 0; `mwcc_whatif.py` named the coalesce).
- **A value computed into a temp, tested, then copied into the variable before the branch (`fdivs f0; fcmpo f0, f2; fmr f1, f0`), with the `else if` testing the copy, is a named local in its first live range whose expression the IR optimizer propagated into the first test.**
  Expression propagation works only inside one block, on an expression with no call in it, for a variable read once in that block (`IroPropagate_PropagateExpressions`); the test then reads the expression's temp, and the copy into the local stays because a named local's first live range is outside the coalesce window.
  So a call inside the expression blocks it: put the call in its own statement.
  Seen here: `speed = 30.0f * VECMag(&v) / 36.0f; period = zone->periodNumeratorMaybe / (0.01f + speed); if (period < lo) ... else if (period > hi) ...` gave the copy, where the call inside the division computed straight into `period` (UpdateWaveZones); the speed statement also put the constant `30.0f` before `0.01f` in `.sdata2`, as in the original.
  The second such clamp needed its own variable (`target`): in a later live range of `period` the copy coalesced.
  The other way round, to remove the copy, put the value in a later web of a variable used earlier in the function: the copy into a temp coalesces, and a scratch variable like `t` or `dist` reads naturally (CollideProbeWithBreakableSpheres, CheckCollisionWithBreakables, in regalloc-case-log-3.md).
  Seen here: `dy = JetSkis[i].forwardDir.y; if (dy < 0.0f) { dy = 4.0f * dy; }` gave `lfs f0; fcmpo f0; fmr f1, f0`, and the ternary in place, `NozzleVels[i][head].y -= JetSkis[i].forwardDir.y < 0.0f ? 4.0f * JetSkis[i].forwardDir.y : JetSkis[i].forwardDir.y;`, loaded straight into `f1` like the original (UpdateJetSkiNozzleJet); reusing an earlier `f32` local for `dy` did the same.
- **A named local computed into a scratch register and then copied (`add r3, r0, r10; ...; addi r20, r3, 0x0`) was read exactly once in the rest of its block.**
  The IR optimizer replaces such a read by the assigned expression (`IroPropagate_PropagateExpressions` only does it when the block reads the variable once), the two copies of the expression become a CSE temp, and the local is assigned from the temp with a copy that never coalesces (the note above).
  A second read in the block, or none, keeps the value straight in the local; `mwcc_whatif.py` lists the propagation as an `exprprop`.
  The local's type matters too, as for float conversions (compiler-facts.md): an `int` is propagated into a test against 0 where an `s32` is not.
  Seen here: `int leftHeight` gave the original's `srawi. r5, r0, 14; ...; addi r27, r5, 0x0` before `if (leftHeight != 0)`, where `s32 leftHeight` computed straight into `r27` (AudioVisualizerDrawTexturedQuad).
  Seen here both ways: `skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;` (wrAnim.c's form) instead of `jetSki->e00...` left `jetSki` unread in BuildPoseFromAnimWithArmIK's first block, which ends at `if (animIdx >= 26)`, and removed our copy; in BuildHoldOnPose it left `jetSki` read once, by `if (jetSki->fallOntoGroundMaybe)`, and gave the original's copy.
  When the propagated expression is a load that the local's own assignment also made, the CSE then shares it, and the local's value becomes a CSE temp, which is coloured before every named local and claims `r31`.
  Seen here: `skeleton = jetSki->e00...; anim = RiderAnimSets[skeleton][1];` as the only read of `skeleton` in BuildFallenPose's first block put the skeleton in `r31`; `skeleton = JetSkis[playerId].e00...;` with the lookup through `jetSki->e00...` left `skeleton` unread there and gave `jetSki` and the slot their registers (696 wrong lines to 150, 2 with registers masked either way), the same as `mwcc_whatif.py` reversing the propagation; not solved, `skeleton` itself still rotates (its `TODO`).
  And `track = anim->tracks[13]; animFrame = &track->frames[frame]; F(jetSki, animFrame, ...);` gave the original's `addi r27, r6, 0x0` after the frames load, where the read in the call's arguments, `F(jetSki, &track->frames[frame], ...)`, was not propagated (BuildPoseFromAnimWithArmIK, 227 wrong lines to 99 with the find loop's `track` assigned in its test).
  Not solved, the other way: in IsCullCellInFrustum the original reads `minX` in `maxX = minX + 2048.0f + 128.0f`, where ours propagates `minX`'s expression and copies the CSE temp into `minX` (`mwcc_whatif.py` matches with the two propagations reversed); its `TODO` lists the spellings tried.
- **`mr rA, rB` where the source sets a constant comes from value numbering**: a `li` is replaced by a copy of a register that holds the same constant, only for temps (the coalesce window opens after the named locals and parameters), in chains of single-predecessor blocks.
  So a `mr` for a constant that ours writes as `li` can mean the flag temps of an `&&`/`||` chain, a later live range of a reused local, or an inline.
  Seen here: `li r0, 1; mr r5, r0`, then a `li 0` for each group, was `flag = a != 0.0f || b != 0.0f || c != 0.0f;`, where the same logic as two hand-written flags (`hit = flag = 1; if (...) hit = 0; ...`) gave `li r5, 1` (CpuUpdateRecoveryAndRacerProximity).
  And `li r6, 1; li r8, 0; ...; mr r8, r6` was `full = (a != 0 && b != 0) || ABS(stick) > 56.0;`, which a `static inline void` helper with hand-written `full` and `onRamp` flags had faked (CpuUpdatePostFinishThrottle, GetCpuRubberBandSpeedFactor).
  The reverse, two `li` of one constant in the original where ours has `li; addi rB, rA, 0`, means the second variable was a named local in its first web, not a later web of a reused one.
  Seen here: the `switch` path of SetMaterialTevStages counting its TEV stages and texgens in the first path's `numLayers` and `tex` gave the copies; its own `numStages` and `numTexGens` gave the two `li` (32 masked wrong lines to 2, with the declaration order from `mwcc_explain.py`).
  Not solved: the reverse in PrepareSceneObjectsMaybe.
  Not solved either: InitSound's original sets a local to 0 with no `li` of its own, in the register of earlier zero stores; the local as an inline's parameter (`SetDefaultOutputMode(SND_OUTPUTMODE_MONO)`) shares it, but moves the other saved registers (its `TODO`).
- **A loop's step register or a constant 0 in the loop copied from its counter (`li r26, 0; addi r29, r26, 0`, where ours has `li r29, 0`) means the counter variable was used before that loop**, so the loop is its later live range (a temp in the coalesce window, whose `li` value numbering can reuse).
  Seen here: the submesh loops of wrjetskidraw matched with the matrix base held in `j` (`j = DrawJetSkiCharIdx * 20;`) instead of a `firstMtx` local, in about fifteen functions (DrawJetSkiLod0Menu, DrawRiderOnDolphinNight...).
  The same loop in an inlined helper gave the copy too, but wrong registers everywhere.
  The earlier use can be unrelated: the `NULL` stored in each pass of a free loop was copied from `i`, which had held the draw sync token (`do { i = GXReadDrawSync(); } while (...)`), and the same as a separate `token` local gave `li` (FreePlayer1RiderModel, 3 to 0).
  The copy can hide in the start of a strength-reduced index: `li rK, 0; mulli r3, rK, 0xc` where ours has `li r0, 0; mulli r3, r0, 0xc`, or, for a spilled counter, two `lha` of its slot right after the `sth` of its 0, where ours has `li`.
  Seen here: the vertex loop of UpdateJetSkiNozzleJet reusing the segment loop's `j` (`for (j = 0; j < 3; j++, verts++)`, 136 wrong lines to 130), and UpdateJetSkiSprayParticles's corner loop counting with `j` before the particle loop, like UpdateRetireSplashParticles's (262 to 257).
- **A named local that feeds a call argument moves its computation before the argument moves**: if the original computes an argument in `r3` before setting up `r3`, the value was a local.
- **A constant used twice from one register (`li rN, K` next to a use of `rV` that also holds `K`) is one variable.**
- **The store order of a chained assignment names the inner target**, and the chain changes the colouring of the whole function.
  Seen here: `progressNodeIdx = ctx.cpuLaneNodeIdx = idx;` stores the `s16` field first (CpuUpdateTargetNode); `scene = CurScenePtr = x;` instead of two statements took RenderP1JetSkiShadowTexture from 166 to 28.
- **One value written twice into one variable is one node**: `u32 v = s->x; v <<= 16; r |= v;` uses one register, `r |= s->x << 16;` two.
- **Not solved: a rotation of float temporaries** means their virtual registers were made in another order, which the order of the expressions controls; 20 reorderings of DrawMiniMap's arrow math all scored the same or worse.
  There, `a / 2.0f + b * c` and `b * c + a / 2.0f` gave the same asm, and so did single-use locals for any sub-expression (they are propagated away), while `c * b` for `b * c` changed it; its `TODO` lists the rest.
  Also not solved in ComputeRiderRestOffsetsMaybe, where the original gives a CSE'd field and constant the registers below a float local and ours gives the local the lowest; its `TODO` lists what was tried.
- **Not solved: a named local coloured between a parameter and another local, the other way round in the original** (`pan` and `inst` in UpdateSoundSpatialization).
  `mwcc_explain.py` shows `pan` with exactly as many neighbours as colours, so it is simplified in pass 2 with the other two; numbered after any temp that lives beside it (an `@` object), it would go in pass 1 and be coloured after `inst`, but a helper taking it and the body as an inline didn't do it (its `TODO`).
- **Not solved: a loop-condition load that value numbering reuses after the loop for `n = <same load>;`, in the original's register only when the backend keeps the copy into the CSE temp** (SetupTutorialMenuScreenSprites, `mwcc_whatif.py` matches with that one `bcopy` reversed).
  Ours removes the copy in the second copy propagation pass, once the temp's copies into `n` and the next loop's `i` are gone (`COpt_CopyPropagation` never propagates into a use that is a move); its `TODO` lists the spellings tried.
- **Not solved: a pointer parameter coloured before the named locals** (`out` in `r31` above `cam` and `follow` in GetFallenCamBehindDirMaybe), although parameters get the lowest virtual registers.
  A local copy of the parameter (`Vec2* out = dir;`) and an inline helper that takes it as a parameter were both folded back into the parameter by copy propagation, with the same registers; its `TODO` lists what was tried.
  Lead: a local cast from a parameter of another pointer type solved the same symptom in editMesh.c ([regalloc-parameters.md](regalloc-parameters.md)).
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
