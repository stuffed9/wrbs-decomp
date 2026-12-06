# Register allocation

What to try when only register numbers differ, and how MWCC colours registers.
How it orders the instructions of a block is in [scheduling.md](scheduling.md).
Which copies (`mr`, `fmr`, `addi rX, rY, 0`) stay or go, expression propagation and value numbering are in [copies-and-coalescing.md](copies-and-coalescing.md).
The cases, grouped by the source change that fixed them, are in [regalloc-case-log.md](regalloc-case-log.md), [regalloc-named-locals.md](regalloc-named-locals.md), [pointer-locals.md](pointer-locals.md), [regalloc-case-log-2.md](regalloc-case-log-2.md), [regalloc-case-log-3.md](regalloc-case-log-3.md) and [regalloc-parameters.md](regalloc-parameters.md).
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
  Seen here: in BuildFallenPose no order of the five declarations changed a register; part of the cause was a propagation (the `exprprop` note in [copies-and-coalescing.md](copies-and-coalescing.md)), and its `TODO` lists what was tried.
- **A long-lived value (the pool base) in a lower callee-saved register than the original's `r31`, below loop-hoisted constants, can leave the simplify scans one pass too early: the original's value is the last node removed, so it is coloured first.**
  The scans run in virtual-register order, so of the nodes left for the last scan, the highest-numbered goes last and is coloured first; the pool base is the first value that code generation creates, numbered below every hoisted constant, so only a degree still at K when its scan comes keeps it for one scan more.
  The degree counts edges to nodes that coalesced into another (`SpillCode_MaterializeGraph`), and those are never removed, so each copy that merges beside the base raises its degree for good: a kept and merged copy, or a value read twice instead of shared, can be what the original has more of.
  `mwcc_explain.py --replay "degree rN +K"` tests it, and `--section "INTERFERENCE r"` lists the nodes and the colouring order.
  Seen here, not solved: UpdateRaceLogic's base had degree 25 where 29 keeps it (`degree +4` gives it `r31` and the three constants `r30`-`r28`); its `TODO` lists what was tried.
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
  In `fn_00459420` the web visited first is not split either (its `first` flag), so a variable's latest web in the code keeps the name too, and only the webs visited between the first and the last become `@` objects; `mwcc_explain.py`'s report prints each split ("Splitting range for variable") with the defs left (CollideProbeWithCourseOutBuoys before its match: only the impact, visited between two others, became `@617`).
  Seen here: values in distant parts of BuildHoldOnPose that share `f28`, `f27`, `f26` in the original were one variable reused (`mx`, `my`, `mz`).
  The later webs are new objects named `@...`, like CSE temps and an inline helper's parameters and locals: all of them get virtual registers after the named locals (`allocate_object_registers` in `CodeGen.c`), and only they can coalesce.
  Among the `@` objects the newest gets the lowest number: the later webs come first, then the IR common subexpressions, then an inline helper's objects (UpdateSoundSpatialization's OBJECT ORIGINS and REGISTER NUMBERS in `mwcc_explain.py`'s report).
  The IR common subexpressions are created in the order of their first reuse, not of their first computation: `IRO_CommonSubs` (`IroCSE.c`) makes a temp at the first statement that it replaces with it, so the temp of an expression reused only late in the function is newer, and numbered lower, than one reused right away.
  Seen here: in AddWaterClipTevStages with `GXTevStageID s = stage; u8 cur;`, `(int)stage` is computed at entry but reused only by `stage + 1`, so its temp is made after that of `(u8)s`, reused by the second call; the original needs the reverse ("Replacing common sub" in the report gives the order); not solved.
  Exactly: `CodeGen.c` opens the coalesce window after the function's own register locals get their numbers, and `SpillCode_CoalesceCopies` merges a copy only when the two don't interfere and either one is a physical register or both are inside the window.
  So a copy between two of the function's named locals, or between a named local and a temp, always stays as `mr`/`fmr`; `mwcc_explain.py` prints the window and each copy's verdict.
  Seen here: in CollideProbeWithCourseOutBuoys the local `dist` is `f44`, the window starts at `f45`, and both copies of `dist` into the inlined `sqrtf`'s results stay as `b; fmr` on its skip path (`return x`), where the original has the root in the sum's register.
  The sums written as expressions, `if (dx * dx + dz * dz > max) continue; ... dist = sqrtf(dx * dx + dz * dz);`, made them CSE temps and removed both (16 masked wrong lines to 0); with `dist = ...; dist += dy * dy;`, the sum is the first web of `dist` in the code, so it keeps the name.
  Measured there: a live assignment of `dist` before the loop made the sum a later web and gave every float register of the original, while a dead store before the loop, or one more web after the sum, changed nothing.
  Solved by moving the sum out of `dist` into the variable that is later reused for the inverse: `t = dx * dx + dz * dz; ... dist = sqrtf(t); t = 1.0f / dist;` in both branches, with `t += dy * dy` (30 wrong lines to 0).
  The copies into the results still don't coalesce, but `dist` then starts at the `sqrtf` result and the colouring gives the sum, the result and `dist` the same register, so each `fmr` is a no-op and goes; a fresh `distSq` for the sum (as CollideProbeWithAnimalSpheres has, 84), or the sum in `pen` (101), did not.
  So a match that seems to need an unrelated value in a reused variable can often keep its own name another way: the expression written at each use (a CSE temp), or an inline helper whose parameter takes the value.
  Seen here: CollideRacersWithEachOther matched with the closing speed as the `closing` parameter of a fabricated `RecordRacerImpact(a, b, closing, x, y, z)` instead of a second web of the normalizing `t`; a `closing` local in any place of the declarations scored 174, and the dot product written at each of its four uses fixed the registers but recomputed it.
  A named local declared first gets the highest named rank, which is enough when nothing has to coalesce: the probe offsets `x` and `z`, which were the second webs of the pair distance's locals, matched as their own locals declared before `otherScale` and `y`, with `dx` and `dz` for the pair (same function, 134 in any other place).
  The declaration order search of `mwcc_explain.py` only moves the locals that exist, so when it finds no order, add the local that a later web may have been and run it again.
  Seen here: EvalSfxCurve's `x -= x0` on the parameter found no order; with `dx = x - x0` the search predicted 1680 orders and `dx, x0, y0, x1, y1` matched (13 wrong lines to 0), while `dx` declared last or above `y0` alone did not.
- **The later webs are made in the order of their variables' first use in the function** (`IroVars_BuildVarRecords`, then the split loop in `IROUseDef.c`), so a later web can need the variable that was used first.
  Seen here: in ApplyForcesAndStepJetSkiPhysics the trick block's half gravity must be a later web of the thrust's `t`, the only float variable used before `x`: in `grav`, `s`, `rollScale`, a fresh local or an inline helper, its volatile registers rotate (18 masked wrong lines to 50).
  Not solved: UpdateJetSkiLodsAndViewMatrices's frame puts `m` and `t` under its inline slots, as an inline's locals, but the loop that reads `m` needs its counter numbered after the loop's induction values, as a later web is and an inline's local or parameter is not (its `TODO` lists what was tried).
- **A short-lived value in `r4` means something in `r0` and `r3` interferes with it before scheduling**, even if the final asm doesn't show why: look for a statement with one more step, or the steps in another order.
- **An extra value in the original's graph can come from an instruction that the peephole deletes after colouring**, so the final asm has no trace of it (`Peephole_OptimizeBlocks` runs after colouring, `Peephole.c`).
  It deletes a definition that is dead by then (`fn_004cc040`), a store of a value just loaded from the same address (`eliminate_redundant_store`), a copy whose two sides got one register, and it writes a load straight into the register of an `mr` that copies it (`retarget_reaching_def_register`).
  Each of them still had neighbours when the registers were chosen.
  Seen here: the permuter matched CourseSelectCycleCourse with `course = (ll = CourseMenuOrder[...]);` and a `long long ll` (fakematch): the dead high word's `srawi` lives beside `inDifficulty`, takes `r6` and sends it to `r12`, then the peephole deletes it; `CourseInDifficulty[course] = inDifficulty;` after the load also vanishes from the output (0 wrong lines with registers masked) but changes the IR's numbering.
  In RecordsCycleCourse, `mwcc_whatif.py --greedy` keeps the copy of `start` for the compare, which gets `start`'s register and so leaves no `mr` (9 wrong lines, 0 masked).
  So when `--replay "link"` or a kept copy gives every register but no visible instruction explains it, look for source that leaves such an instruction until after colouring, like the dead carry below.
- **A dead instruction that writes the carry stays until after colouring**: the dead code removal before colouring (`SpillCode_IsDeadInstruction`, `LiveVariables.c`) keeps any instruction that defines a special register, so a dead `srawi`, `addic`, `subfc` or `subfe` (each writes XER's carry) stays, and its definition interferes with every value live at that point; the peephole after colouring then deletes it, while a dead `neg`, `cntlzw` or `rlwinm` is gone before colouring and changes nothing.
  It comes from a signed `/`, `%` or `>>` by a power of two, a constant minus a value (`subfic`), a `long long` sign extension, or `x != 0` computed as a value (`addic; subfe`), which the IR keeps only where it doesn't see the value as dead: an empty `if` in a loop and a dead store are removed by the IR ("Removing If/IfNot_Goto next", "Nop out with side-effects checking"), but an empty `if` at a function's top level reaches the IR as an expression statement and stays, and so do an assignment nested in another (`course = (ll = x)`) and a `DEBUG_PRINT` argument, in a loop too.
  The colouring order still matters: a named local's definition is coloured among the named locals, a temp's among the temps, before every named local.
  Seen here: InitWallCollisionGrid goes from 2 wrong lines to 0 with the empty check written `if ((s32)prims / 4 == 0) {}`, `if ((s32)grid % 32 == 0) {}`, or `s32` locals and `if (prims % 4 == 0) {}` (or `!(prims % 4 == 0)`); `prims % 4 != 0` leaves two dead values (4), a check on `header` or `lists` doesn't do it, and a named local `x = (s32)header / 4` checked by `if (x == 0) {}` only does when declared first or second.
  None kept: the game's other empty checks test the error case (`block == NULL`, `result < 0`), which is the form that doesn't match, and InitTerrainCollisionGrid, the same code, gets worse with the same check (15 to 16).
  A dead `mulhw` chain changes the first scheduling run too: it makes its load the head of the longest chain, and so moves an independent `lis` from cycle 0 to later in the block.
  Seen here: InitTerrainCollisionGrid (InitWallCollisionGrid plus a table lookup at the end) needs two dead values to match (15 wrong lines to 0): `DEBUG_PRINT("%d", prims / 1000);` at the top (or `prims / 68`, `(s32)grid / 1000`, `if (prims / 3 == 0) {}`) gets the original's instruction order, and an empty `if (lists % 4 != 0) {}` (or `cells`, `/ 2`, `>> 1`) after the last grid store and before the lookup frees `r3` for the lookup's `lis`; a print there instead of the `if`, or `(s32)grid / 4` in the top print, leaves the `lis` and `slwi` registers swapped (4).
  Not kept: no meaning was found for either value (see its `TODO`).
  In CourseSelectCycleCourse's loop, `DEBUG_PRINT("course %d", 8 - course);` (or `course >> 1`, `7 - course`, `course >> 2`) after the course load fixes `inDifficulty` but swaps the registers of course and inDifficulty, and with an empty `if (course < 0 || course >= 10) {}` before it (which turns the course load into an IR common subexpression) gives 0; `course / 2`, `course != 0` and `course` alone don't (not kept: nothing calls for the arithmetic).
  A signed `/` or `%` by a constant that is not a power of two does it too: its magic-number division ends with a `srawi`.
  Seen here: RaceResultsScreenInit's `totalTimeMs` was `r3` where the original has `r5`, with no visible value beside it; `DEBUG_PRINT("time %d.%03d\n", totalTimeMs / 1000, totalTimeMs % 1000);` before `PasswordTotalTimeMs += totalTimeMs;` matched (3 wrong lines to 0), and so did `totalTimeMs % 1000 / 10` or `totalTimeMs != 0` as the second argument, while `totalTimeMs / 10 % 100`, the print after the add, and the plain value did not.
  An `s64 totalTimeMs` was the clue: its dead high word gave `r5` too, with extra instructions.
  It explains CourseSelectCycleCourse's `long long` fakematch too: the dead high word is a `srawi`.
  The dead instruction's source can be the hidden value too: the first scheduling run puts a `srawi` with no consumer last in its block, so the load that feeds it lives across everything scheduled before it, even a spill reload inserted later.
  Seen here: InitCourseNST's spilled `k` was reloaded into `r0` for the loop's compare where the original has `r3`; `DEBUG_PRINT("%d", scene->numObjects / 2);` at the end of the loop body put the `lhz` of `numObjects` in `r0` across the reload (4 wrong lines to 0 masked); a power of two or `>> 1` works there, a divisor that is not a power of two doesn't (25: its constant loads stay), and InitWallCollisionGrid is the reverse (`prims / 1000` with `s32` locals gives 0, `prims / 32` 10).
  Not kept in either: no meaning was found for the printed value.
- **A named local that feeds a call argument moves its computation before the argument moves**: if the original computes an argument in `r3` before setting up `r3`, the value was a local.
- **A constant used twice from one register (`li rN, K` next to a use of `rV` that also holds `K`) is one variable.**
- **The store order of a chained assignment names the inner target**, and the chain changes the colouring of the whole function.
  Seen here: `progressNodeIdx = ctx.cpuLaneNodeIdx = idx;` stores the `s16` field first (CpuUpdateTargetNode); `scene = CurScenePtr = x;` instead of two statements took RenderP1JetSkiShadowTexture from 166 to 28.
- **One value written twice into one variable is one node**: `u32 v = s->x; v <<= 16; r |= v;` uses one register, `r |= s->x << 16;` two.
- **A rotation of float temporaries** means their virtual registers were made in another order, which the order of the expressions controls.
  Single-use locals for a sub-expression don't change it, since they are propagated away, and neither do the operands of `+` swapped, which the front end puts back by cost.
  A sub-expression written into a variable that is assigned again later is not propagated, so its computation is made first.
  Seen here: in DrawMiniMap, `arrowX = JetSkis[0].position.x - centerX;` and the same for `arrowY`, before `arrowX = x + (HudMapTexWidth / 2.0f + arrowX * (HudMapTexWidth / sizeX));`, gave every register and the scheduler's order (17 wrong lines to 0), after 20 reorderings and `offsetX` locals (propagated) had failed.
  Not solved in ComputeRiderRestOffsets, where the original gives a CSE'd field and constant the registers below a float local and ours gives the local the lowest; its `TODO` lists what was tried.
- **A named local coloured between a parameter and another local, the other way round in the original, can be one element of a small local array**: the array is scalarized into temps that are numbered after the IR common subexpressions, so an element with as many neighbours as colours drops to the first simplify pass once a CSE temp beside it is removed.
  `mwcc_explain.py`'s creation order search asks for this as "numbered after" a CSE temp (an `@` object); a later web is no help there, since it is numbered before the CSE temps.
  Seen here: `u8 pan[2];` with `pan[0]` for the pan and `pan[1]` for the surround pan, as in the game's `NearestRivalSfxPan[2]`, in place of `pan` and `rearPan` locals (UpdateSoundSpatialization, 16 wrong lines to 0); a struct of the two did the same, while an inline helper that owned the pan moved every float register too.
  Not solved in BuildStandingPose: a diagnostic `s32 track[1]` drops `track` to the first pass (152 wrong lines to 94) but colours it after its own CSE `track * 36`, which the original colours first, and no real array in the function holds it; its `TODO` lists what was tried.
- **The other way round: float temps of a computed vector coloured in another order than the original's can be named float locals where ours has a `Vec`**: a `Vec` local's components are split into temps of their own ("struct member split into a variable" in `mwcc_explain.py`), numbered apart from the named locals.
  Seen here: the pelvis offset held in the function's `dx`, `dy`, `dz` (reused later for a leg's direction) instead of `Vec off` (SolveKneesMaybe, 13 wrong lines to 0, together with a `pelvis` pointer local that fixed the load order); the `Vec` had also kept a frame slot, which a second `Vec` for the other leg's hint filled.
- **Not solved: two IR CSE temps of globals coloured after the named locals beside them, first in the original** (CourseDifficulty and CourseId in AddCourseOutBuoys_ByDifficulty, `r7`/`r8` against `r3`/`r4`, every other value two registers up).
  The named locals `def`, `buoy` and `type` are numbered below the temps and leave the first simplify scan before them, so the temps' degree drops below K before the scan reaches them; `--replay` with the two temps moved last gives every register.
  The locals `difficulty` and `course` are always propagated into the temps, in any declaration order; its `TODO` lists what was tried.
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
