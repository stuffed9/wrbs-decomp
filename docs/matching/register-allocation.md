# Register allocation

What to try when only register numbers differ, and how MWCC colours registers.
How it orders the instructions of a block is in [scheduling.md](scheduling.md).
Which copies (`mr`, `fmr`, `addi rX, rY, 0`) stay or go, expression propagation and value numbering are in [copies-and-coalescing.md](copies-and-coalescing.md).
Values that the compiler deletes after colouring (dead reads, prints, carries, saved registers never used) are in [dead-values.md](dead-values.md).
The cases, grouped by the source change that fixed them, are in [regalloc-case-log.md](regalloc-case-log.md), [regalloc-named-locals.md](regalloc-named-locals.md), [pointer-locals.md](pointer-locals.md), [regalloc-case-log-2.md](regalloc-case-log-2.md), [regalloc-case-log-3.md](regalloc-case-log-3.md) and [regalloc-parameters.md](regalloc-parameters.md).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

## Method

1. Make sure the code is equivalent: in objdiff, click a swapped register on each side, and the highlighted uses should line up.
   `tools/func_shape.py` prints the mapping of the original's registers to ours.
   `tools/asm_equiv.py <function>` proves it when the masked diff is empty, or names the read that differs (see "Proving a register-only diff equivalent" in [tools.md](tools.md)).
   Then run `tools/colour_check.py <unit> <function>`: it says whether the original's registers can be a colouring of our graph at all, and when they can't, names the values whose live ranges differ, which no renumbering fixes (see [tools.md](tools.md)).
   When it is proven, run `tools/mwcc_explain.py <unit> <function> --bands` next: an exact band order is worth chasing, and without one a local tweak that lowers the count was noise every time in Kero (GC/1.3.2), so leave the function with a `TODO`.
2. Ask the compiler why with `tools/mwcc_explain.py <unit> <function>` (see [tools.md](tools.md)).
   For each wrong register it names the virtual register and the local behind it, its place in the colouring order and why, and the registers its neighbours held when it was coloured; it also lists the copies that stay as `mr`/`fmr` and why.
   It also tries every declaration order of the named locals by replaying the colouring, and prints the orders that give the original's registers, or says that none does.
   Then it names the value that the original probably created at another time (earlier, later, in a named local or not), with the source lines around it: a lead for the rewrite, not a prediction.
   That tells you which value has to be coloured earlier or later, or which copy has to go, before you guess at spellings.
3. Run `tools/rewrite_search.py`: it tries declaration orders, integer types, statement swaps, a local replaced by its expression, a re-read instead of a local, chained and split assignments, ternary against `if`, an assignment moved into or out of an `if` condition, a chained initializer in a `for`, a sum done as a statement before its use, and their pairs.
4. Then try by hand what it doesn't: a temp for a sub-expression, an alias of a parameter or global (or removing one), a pointer local against indexing, a reused variable against a new one, an assignment inside a call argument, a `static inline` helper.
   The case logs list these by symptom.
5. Changes combine: when one does nothing, try it together with another (FFTInitBitReverseTable needed both `j + i` and the order of `int j; int i;`); `tools/variant_ledger.py replay` retries the spellings already tried, in pairs.
6. Then the permuter ([permuter.md](permuter.md)), or `Coloring.c` in `refs/mwcc`.

## How MWCC colours registers

From `CodeGen.c`, `Coloring.c`, `InterferenceGraph.c`, `IROUseDef.c` and `TOC.c` in `refs/mwcc`, checked there; the examples are WRBS functions.
`mwcc_explain.py` replays all of this for one function, so use the rules to read its report, not to simulate by hand.

### Numbering

- **Virtual registers are numbered parameters first, then named locals in reverse declaration order, then compiler temps.**
  The parameters are bound first (`CodeGen_EnumerateArgumentRegisters`), then `allocate_object_registers` walks the local list, which `add_initial_object` (`TOC.c`) builds by prepending, so the last-declared local comes first and gets the lowest number.
  The named locals rank in the order of their declarations in the text, inner blocks included, so a local of an inner block ranks below the outer locals declared before it (WavePatch_SetJetSkiWakeHeights's two branch blocks, in `mwcc_explain.py`'s REGISTER NUMBERS).
- **Every compiler temp outranks every named local.**
  So a value that is a CSE temp in the original and a named local in ours (or the reverse) gets another register with the same instructions.
- **The numbers form bands by kind: parameters, named locals, `@` objects, then the codegen temps in emission order** (`allocate_object_registers` in `CodeGen.c`, then `gUsedVirtualRegistersGPR++` in `InstrSelection.c`; a later round's spill temporaries come after them all).
  In 243 of our explain reports (418 colourings) every graph had its kinds in this order, each kind one contiguous run.
  So a source change that keeps every value's kind can only renumber a value inside its own band: a value needed in another band is a value of another kind (a named local where the original has an expression, or the reverse), which `mwcc_explain.py --bands` checks (see [tools.md](tools.md)).
- **Inside an inlined helper the order flips**: its last-declared local gets the highest register.
- **An inlined helper's locals are `@` objects numbered after the IR's CSE temps**, which the IR creates later and prepends to the local list, so they are coloured after the CSE temps and the named locals of their simplify pass.
  Seen here: WaveLinearizeTexData's loop moved into an inline helper took `i` from the named locals (coloured fifth, `r3`) to after the CSE temps (`r10`; the original's is `r23`), 354 to 309 wrong lines, registers only (the helper was rejected as source on 2026-12-09, since the count was its only evidence; the function matched without it, see the unrolled loop notes below).
- **A reused variable starts a new web at each assignment, and the later webs rank like temps** (`split_variable_range` in `IROUseDef.c`).
  To lower a value's priority, give it its own variable; to raise it, reuse one, but only when both values fit the variable's name (see Fakematches in `CLAUDE.md`).
  Two webs keep the name: the one read before any assignment (from the function's entry), if there is one, and the one visited last; webs are visited from the latest assignment in the code backwards, so that is usually the first web in the code (`fn_00459420` in `IROUseDef.c`).
  The web visited first is not split either (its `first` flag), but it is not the latest web in the code: in loadBinScene, `i` (one web per loop) and `size` (the rounded size, then the size read) each had their later web split and kept the name in the earlier one, so with two webs in the code the later one becomes an `@` object; `mwcc_explain.py`'s full report prints each split ("Splitting range for variable") with the defs left.
  Seen here: values in distant parts of BuildHoldOnPose that share `f28`, `f27`, `f26` in the original were one variable reused (`mx`, `my`, `mz`).
- **A variable set in a chained assignment before a loop (`rounded = size = x;`) makes every assignment to it in the loop a later web, the first one too.**
  The inner assignment of a chain is neither propagated nor removed as a dead store (`IROLF_Reffed`: `IroPropagate_PropagateExpressions` and `IRO_UseDef` skip it), even when only a stripped print reads the variable, so its definition is still there when `fn_00459420` splits the webs, and as the earliest in the code it is the one that keeps the name.
  The same assignments as separate statements are removed, and the first assignment in the loop keeps the name and the inline object's high number.
  Seen here: LoadMenuSprite's loop is unrolled by 8, and the first copy's rounded size has a saved register of its own in the original, coloured after the loop-long values, where the six copies after it share `r3`: with `rounded = size = HudDataHeaderSize;` before the loop the first copy is the lowest-numbered web (17 masked wrong lines to 0, with the print in [dead-values.md](dead-values.md) that makes `offset` and `file` CSE temps).
  `size` needs its earlier definition too: its first copy's web, numbered below the file pointer's CSE temp, leaves the simplifier's scan before it and brings its degree under 29 (with `rounded` alone, 15: `offset` and `file` exchanged).
- **In an unrolled loop, each copy's value of a variable is a later web, and of an expression written twice an IR common subexpression, which is numbered above every later web.**
  So which of the body's values are variables decides the order in which the copies' values are coloured, with the same instructions.
  Seen here: WaveLinearizeTexData needs the copies' `i % 32` coloured before their `i / 32`, which the code computes first: `tile = i / 32;` with `(i % 32) % 8` and `(i % 32) / 8` written out, where a `pixel` local's webs are numbered under tile's (83 masked wrong lines to 0).
  To find which values the original numbers as what, model it: give each value of the body a role, place each role as a variable (iteration 0 in the named band, the other copies as later webs in the order of first use) or as a codegen temp at a place in each copy's emission order, and replay the colouring (`mwcc_colouring.simulate(g, ren=...)`) over the placements; there one role moved (the tile's column as a variable) and the order of two groups gave every register, where `--bands` and the annealing, which move single values, found nothing.
- **A variable's value stays a later web in every unrolled copy only when the variable is read twice after that assignment in the body**; read once, the IR's expression propagation folds it into its use in the last copy and in the remainder loop (and in every copy when nothing else reads the variable), and the value is a codegen temp there, coloured in another order (see "A propagation in the last unrolled copy only" in [dead-values.md](dead-values.md)).
  The count is of reads of the variable after the assignment, whatever was assigned in between, so a scratch variable assigned three times keeps its first two values.
  Seen here: WaveLinearizeTexData's `idx = tile % (width / 8); x += idx * 8; ... idx = tile / (width / 8); y += idx * 4; idx = y * width + x; data[idx] = tmp[i];` (matched); with the index written in the store, the row is read once and propagated, and then the column in the last copy (95 registers wrong, one value's degree one too high), and with `col`, `row` and `offset` locals all three are propagated.
- **The later webs are made in the order of their variables' first use in the function** (`IroVars_BuildVarRecords`, then the split loop in `IROUseDef.c`), so a later web can need the variable that was used first.
  Seen here: CheckCollisionWithBreakables's thin wall needed its face normal numbered after the cylinder's `px`/`py`/`pz` webs; in `ex`/`ez`, which the CPU racers' branch above it uses first for its offset, it matched (19 masked wrong lines to 0).
  The order can also be changed from the other variable's side: a scalar first used above a vector makes its later webs before the vector's.
  Seen here: BuildHoldOnPose's pelvis direction needed its `vx`, `vy`, `vz` webs made after the pelvis `t`; the steering column's clamped forward component in `t` instead of `fwd` puts the first use of `t` above that of `vx` (150 masked wrong lines to 106).
- **Among the `@` objects the newest gets the lowest number: the later webs come first, then the IR common subexpressions, then an inline helper's objects** (`allocate_object_registers` in `CodeGen.c`; UpdateSoundSpatialization's OBJECT ORIGINS and REGISTER NUMBERS in `mwcc_explain.py`'s report).
  The IR common subexpressions are created in the order of their first reuse, not of their first computation: `IRO_CommonSubs` (`IroCSE.c`) makes a temp at the first statement that it replaces with it, so the temp of an expression reused only late in the function is newer, and numbered lower, than one reused right away.
  Within one statement they are made in the reverse order of its IR tree, in which a sum's last term comes first (`a + b + c` becomes `c + (a + b)`).
  Seen here: BuildHoldOnPose's shoulder test, `sx * l.x + sy * l.y + sz * l.z` with `sx = cx - ...`, made the temp of the `cy` load before that of `cx`; its terms written y, x, z reversed the two, and the products' order with them.
- **A small local array or a `Vec` local is scalarized into temps numbered after the IR common subexpressions** ("struct member split into a variable" in `mwcc_explain.py`), apart from the named locals.
  Seen here: `u8 pan[2];` in place of `pan` and `rearPan` locals, as in the game's `NearestRivalSfxPan[2]` (UpdateSoundSpatialization, 16 wrong lines to 0).
  The other way round: the pelvis offset in the function's `dx`, `dy`, `dz` instead of `Vec off` (SolveKneesMaybe, 13 wrong lines to 0).
  The members are split in the order of their first appearance in the code, member by member, not struct by struct, and the first split gets the highest number (`IRO_ScalarizeClassDataMembers` walks the parts in the order `record_var_part_use` found them, `IroVars.c`).
  Seen here: in FFTStereo, `w.re = 1.0f;` above `FFTTwiddle(&step, ...)`, an inline that sets `step.re` and `step.im`, and `w.im = 0.0f;` below it numbered `w.re` above both of step's members and `w.im` below them, as the original (matched; `mwcc_explain.py`).
- **Spill slots are allocated by ascending virtual register, round by round** (`InterferenceGraph_SpillRegisters` walks the nodes from 32 up), so the frame offsets of spilled values say how the original numbered them (see [stack-layout.md](stack-layout.md)).

### Simplify and select

- **`Coloring_SimplifyGraph` scans the nodes in ascending virtual-register order, again and again, and removes every node with fewer neighbours than there are colours; `Coloring_SelectColors` pops them in reverse, so of the nodes removed in one scan the highest-numbered is coloured first.**
  A node skipped in a scan waits for the next full scan, so a node whose degree is still at K when its scan comes stays one scan longer, is removed later, and is coloured earlier.
  Locals numbered below a node and removed before it in the same scan lower its degree in time, so where the original colours a loop's pointers before the loop's temps, the locals beside them (a macro's block locals) are numbered above them in the original.
  Seen here: UpdateWaveZones's column coupling loop matched with `diff` and `sum` declared at the top above its pointers instead of in the coupling's block, and with pointers of its own, `prev` and `cur` (UpdateOceanRippleSim's names), instead of a later web of the pattern loop's `cell`; the row loop then needed `left` and `right` of its own, since as later webs its first copy coalesced (33 wrong lines to 5).
  `mwcc_explain.py --replay` with the pointers and `diff`, `sum` moved together predicted it, where the declaration order, band and degree searches, one value at a time, found nothing.
  Seen here, partly: in UpdateJetSkiWake the 4-player row loop's `diff` needed to be a later web of a function local, but one of the two 1-player coupling loops had to keep block locals of its own; with all six couplings on the function's `diff` and `sum` it got worse (95 masked wrong lines with block locals everywhere, 86 with the mix, 102 with all six).
  In a version that lacks a block of code, values that the block kept for a later scan can fall into an earlier one and be coloured after the hoisted constants instead of before them.
  Seen here: JP's CheckCollisionWithBreakables lacks the US build's kind 4 case, whose long-lived webs and merged copies left `x`, `y` and `z` at degree 32 in the second scan; without it they had 25 to 27, and 28 to 30 with `dx`, `dy` and `dz` declared before `x`.
  The last two came from the `ABS` macro written as a value inline: `AbsF(expr)` copies the expression's temp into the parameter and the parameter into the result, and both copies merge, where the macro's ternary merges one (104 masked wrong lines to 38 in JP, the FPRs all right, with the US build still matching).
  The inline needs two `return`s (`if (x >= 0.0f) { return x; } return -x;`): one `return` of a ternary gives the same registers and two dead words of frame per call ("Return values" in [stack-frame-inlines.md](stack-frame-inlines.md)).
  So when a long-lived value needs a few more neighbours and no local or print gives them, try the function's ternary macros as value inlines.
- **When a scan removes nothing, the node with the lowest spill cost divided by degree is removed** (the loop after the scans in `Coloring_SimplifyGraph`), so it is coloured last and gets the lowest callee-saved register.
  The spill cost counts each use twice and each definition once, times the block's execution weight (`SpillCode_ComputeSpillCosts`).
  Ties keep the first node of the `remaining` list, which the scan builds by prepending, so the highest-numbered.
  In a long function, values that live across calls are such nodes, and declaration order then does nothing.
- **The degree counts edges to nodes that coalesced into another (`SpillCode_MaterializeGraph`), and those are never removed**, so each copy that merges beside a value raises its degree for good.
  Seen here, partly: UpdateRaceLogic's pool base had degree 27 where 29 keeps it for one scan more (`mwcc_explain.py --replay "degree rN +2"` gave every register), after its loops got counters of their own and a dead print's merged copy added one (86 wrong lines); two more dead prints, each adding a node beside it, gave it `r31` (8 wrong lines left, see [dead-values.md](dead-values.md)).
- **A callee-saved register is claimed only when no claimed one is free, and a node takes the lowest-numbered free one among those already claimed** (`Coloring_SelectColors`).
  So a value in `r28` although nothing in `r31` lives beside it was coloured after `r28` was claimed: it is a named local declared after the value that claimed `r28`, not a later web of a reused variable (those are coloured early and take `r31`).
  Seen here: LoadSoundBanksToAram matched (2 to 0) once the last loop's file pointer and counter were their own locals (`file` declared after `offset`, and `j` for the earlier loop's counter so that `i` starts in the last loop).
- **When a class runs out of registers, the compiler spills and colours it again, with 11 GPR colours (14 FPR) in every round after the first** (`Coloring.c`, `Registers.c`).
  The simplifier gets `Registers_AvailableGPRs()`, the registers not yet claimed, and a round spills only after it has claimed every callee-saved one, so the later rounds count only `r0`, `r3`-`r12` (`f0`-`f13`); `SelectColors` still claims `r31` down to `r14` again.
  The new round's graph is the first one's plus the spill temporaries, numbered after every other value in instruction order; `mwcc_explain.py` replays every round and searches the last.
  A declaration order that spills other values in round 1 changes the spill code, so its last round is unknown.

### Coalescing

- **Only `@` objects can coalesce with each other**: `CodeGen.c` opens the coalesce window after the function's own register locals get their numbers, and `SpillCode_CoalesceCopies` merges a copy only when the two don't interfere and either one is a physical register or both are inside the window.
  So a copy between two of the function's named locals, or between a named local and a temp, always stays as `mr`/`fmr`, unless the colouring happens to give both one register, when the peephole deletes it; `mwcc_explain.py` prints the window and each copy's verdict.
  Seen here: CollideProbeWithCourseOutBuoys kept two `fmr` of the local `dist` into the inlined `sqrtf`'s results; writing the sums as expressions at their uses made them CSE temps (16 masked wrong lines to 0), and the final match put the sum in the variable later reused for the inverse, `t = dx * dx + dz * dz; ... dist = sqrtf(t); t = 1.0f / dist;`, so that the colouring gave the sum, the result and `dist` one register.
- So a match that seems to need an unrelated value in a reused variable can often keep its own name another way: the expression written at each use (a CSE temp), or an inline helper whose parameter takes the value.
  Seen here: CollideRacersWithEachOther matched with the closing speed as the `closing` parameter of a fabricated `RecordRacerImpact(a, b, closing, x, y, z)` instead of a second web of the normalizing `t`.
- The declaration order search of `mwcc_explain.py` only moves the locals that exist, so when it finds no order, add the local that a later web may have been and run it again.
  Seen here: EvalSfxCurve's `x -= x0` on the parameter found no order; with `dx = x - x0` the search predicted 1680 orders and `dx, x0, y0, x1, y1` matched (13 wrong lines to 0).

### Reading the asm

- **A short-lived value in `r4` means something in `r0` and `r3` interferes with it before scheduling**, even if the final asm doesn't show why: look for a statement with one more step, or the steps in another order.
- **An extra value in the original's graph can come from an instruction deleted after colouring**, so the final asm has no trace of it: see [dead-values.md](dead-values.md).
- **A named local that feeds a call argument moves its computation before the argument moves**: if the original computes an argument in `r3` before setting up `r3`, the value was a local.
- **A constant used twice from one register (`li rN, K` next to a use of `rV` that also holds `K`) is one variable.**
- **The store order of a chained assignment names the inner target**, and the chain changes the colouring of the whole function.
  Seen here: `progressNodeIdx = ctx.cpuLaneNodeIdx = idx;` stores the `s16` field first (CpuUpdateTargetNode); `scene = CurScenePtr = x;` instead of two statements took RenderP1JetSkiShadowTexture from 166 to 28.
- **One value written twice into one variable is one node**: `u32 v = s->x; v <<= 16; r |= v;` uses one register, `r |= s->x << 16;` two.
- **A rotation of float temporaries** means their virtual registers were made in another order, which the order of the expressions controls.
  Single-use locals for a sub-expression don't change it, since they are propagated away, and neither do the operands of `+` swapped, which the front end puts back by cost.
  A sub-expression written into a variable that is assigned again later is not propagated, so its computation is made first.
  Seen here: in DrawMiniMap, `arrowX = JetSkis[0].position.x - centerX;` before `arrowX = x + (HudMapTexWidth / 2.0f + arrowX * (HudMapTexWidth / sizeX));` gave every register and the scheduler's order (17 wrong lines to 0).
- **A later web of a loop counter that needs one more neighbour (`degree rN +1` in `mwcc_explain.py`'s annealing) can come from a small inline getter in that loop**: the inline's result is an object of its own, live beside the counter when the counter is set.
  Seen here: RenderP1JetSkiShadowTexture's last loop matched with `obj = GetSceneObject(scene, first);`, a fabricated `static inline` returning `scene->objectPtrArray[i]` (10 masked wrong lines to 0); the Japanese copy (`version_diff.py --show`) confirmed the loop's other half.
- **Two copies of a block whose floats are coloured differently in the original are not one inline**: expansions of one inline colour alike (GetFallenCamBehindDirMaybe).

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
  Most long-lived values there go through the spill-cost removal of `Coloring_SimplifyGraph`, not the plain virtual-register order.
  Seen here: `s16 left; s16 right; s16 bottom;` moved from the top of 20 declarations to after the other `s16` screen coordinates took them from `r22`-`r20` to the original's `r31`-`r29` (DrawFreeRoamMap, 88 masked wrong lines to 11).
- **A swap of claimed saved registers can need two declarations moved at once, which `rewrite_search.py`'s moves miss.**
  Locals removed in the same simplify scan are coloured highest virtual register first, and each takes the lowest free claimed register, else claims the next one down, so fixing one pair can rotate the next.
  `mwcc_explain.py`'s search finds these, with the "declared before" constraints that every matching order shares.
  Seen here: in UpdateDolphinModeAnim `s32 i;` then `AnimFrame* frame;` declared before `dolphin` fixed a swap of `dolphin` and `i` (28 to 0), where `i` alone moved to the top gave 44.
- **Declaration order also decides which values get the low volatile registers, and which get a saved register at all.**
  Seen here: a counter in a volatile `r11`, where the original has a saved register, was `i` declared after the nested loop counters (UpdateWaterRadialGradientTexIncremental, 85 to 21).
- **A float updated in a loop (a running best) that gets a low register is declared last** (UpdateCameraShotTriggers, `f32 bestT = 2.0f;`, 92 to 40).
- **A declaration with an initializer counts by its place in the declarations**: `AudioStream* s; s32 size; int done; BOOL enabled;` matched wrStream's callbacks where `int done = 0; AudioStream* s = ...` did not.
  When the saved registers follow another order than the computations, declare the locals without initializers in the register order and assign them in the computation order (UpdateBirdAnimal, six saved float registers).
- **When that assignment must come before an array's initializer copy, declare the array in a block that starts after it.**
  Initializers run before the first statement, and the scheduler doesn't move a load through a pointer above a store to a local array or struct (`add_memory_dependencies` in `Scheduler.c`), so an assignment after the initialized arrays loads late.
  A block's locals are numbered after the outer ones in text order, so the registers stay; its locals go below the outer ones in the frame, so a scalar whose slot sits between the arrays goes into the block with them.
  Seen here: BuildHandstandPose needs `skeleton, handstand, animData, jetSki` in that order and the load of skeleton before the copies of its two track arrays; `jetSki` initialized, `skeleton = JetSkis[playerId].e00...;` as the first statement, then a block declaring `fullTracks`, `dist` and `yawOnlyTracks` over the tracks and the elbows matched (72 wrong lines to 0, registers only), where `skeleton = jetSki->...` keeps a copy of the address (5).
- **The order of declarations also moves the stack locals**, even of locals that live in registers: see [stack-layout.md](stack-layout.md).
- When no order works, the value is probably not a named local in the original (a temp, a reused variable, a parameter, an inline's local): see the case logs.

## inspiredrobot's allocator notes

`refs/mwcc-inspiredrobot/docs/ALLOCATOR_CASEBOOK.md` models the same allocator from melee captures.
Where it agrees with the rules above, both are confirmed; where it differs, `refs/mwcc` decides (checked 2026-12-07).

- **Agrees**: the ascending scans with removal below K (29 GPRs), the select that takes the lowest free claimed register and claims new ones down from `r31`, named locals numbered in reverse declaration order, later webs after the declaration slots, and degree that edges to coalesced nodes keep for good (its "permanent degree").
- **Differs, ours is right**: it says that a jam removes the lowest-numbered node; `Coloring_SimplifyGraph` removes the lowest spill cost / degree, and on a tie the highest-numbered.
  Its own grCastle case also writes "named locals in declaration order" for its cluster 0, against its earlier reverse order; `add_initial_object` settles it as reverse.
- **Its levers, in our terms**: "move the variable across the inline boundary" and "name the walker" are the inline-local and named-pointer cases of our case logs; staging a load in a call-argument local to add degree is the named-argument case of [regalloc-named-locals.md](regalloc-named-locals.md).
  Its one-field carrier (`struct { int i; } idx;`) promotes a counter into the scalarized-aggregate numbering; it is a fakematch by our rules unless the struct means something, like `pan[2]` above.
- **Its process lessons apply here too**: decode which object a web is (named local, `@` temp, inline object) before ruling a register difference unreachable, and make sure a sweep rebuilds the object it scores.

## Open cases

Unsolved register problems with a mechanism worth knowing; each function's `TODO` has what was tried.

- AddCourseOutBuoys_ByDifficulty: two IR CSE temps of globals coloured after the named locals beside them, first in the original; `--replay` with the two temps moved last gives every register.
- UpdateJetSkiLodsAndViewMatrices: the frame puts `m` and `t` under the inline slots, but the loop reading `m` needs its counter numbered after the loop's induction values.
- UpdateRaceLogic: the pool base's degree (above), solved with prints that may be fakematches; two IR CSE temps of its first rank loop are left swapped.
- WaveBGInit (PAL): a `0` stored before a call and kept in a saved register for ten stores after it is coloured before the two pool bases in ours, after them in the original; it needs a number below the pool bases, which only an object (named local or `@` object) gets, since `allocate_object_registers` numbers every object, pool bases last, before any codegen temp.
  A local read by the ten stores and set as the inner target of a chain (`P = wrap = 0;`, not propagated) gives every register but the first store's, which keeps its own `li` for its `s16` conversion; plain locals of any type, ternaries, `&&` and inlines are propagated away.
  The stores can stay constants if the first `li 0` is an `@` object's: value numbering then merges every later zero into it, since it takes an `li` only inside the coalesce window ([copies-and-coalescing.md](copies-and-coalescing.md)).
  An inline's `s16` local or parameter set in a chain with the prompt (`ProgressiveScanPrompt = prompt = 0;`) does it and matches, a fakematch since the local means nothing; `u8` and `s32` add a conversion whose `li` the backend makes, and the object's own `li` is then deleted as dead.

Solved since they were listed here (2026-12-07 audit): SetupTutorialMenuScreenSprites (the count assigned in the loop test, [regalloc-case-log-3.md](regalloc-case-log-3.md)), ComputeRiderRestOffsets (a block cut, [scheduling.md](scheduling.md)), DrawTurboHUD (a print, [dead-values.md](dead-values.md)), and GetFallenCamBehindDirMaybe below.
AddWaterClipTevStages was solved on 2026-12-08 by a `u8` local initialised from an `int` expression ([regalloc-parameters.md](regalloc-parameters.md)).

- **A pointer parameter coloured before the named locals (`out` in `r31`) can be pushed there by a call result kept in a named local**: GetFallenCamBehindDirMaybe matched once FindNearestBuoy's result was copied into a local, which the original keeps.
