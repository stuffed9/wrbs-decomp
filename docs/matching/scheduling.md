# Instruction order (scheduling)

How MWCC orders the instructions of a block, and how to tell a tie that the source can fix from a graph that differs.
The source spellings that gave the original's order in our functions are in [scheduling-spellings.md](scheduling-spellings.md).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

`tools/mwcc_sched.py <unit> <fn>` tries every statement order of a block in its model, with the registers each gives, says first whether one gives the original's order, then explains the picks: run it before any search over statement orders (see "Explaining an instruction order" in [tools.md](tools.md)).
`mwcc_explain.py --section "SCHEDULE before colouring"` lists the first pass with each node's height (`h`), latest start cycle (`lc`) and dependents (`succ`), and the cycle of each instruction (`S` lines).

- [The model and the pick rule](#the-model-and-the-pick-rule)
- [Dependences](#dependences)
- [When the original's pick seems impossible](#when-the-originals-pick-seems-impossible)
- [Blocks](#blocks)
- [What moves instructions after scheduling](#what-moves-instructions-after-scheduling)
- [inspiredrobot's scheduler notes](#inspiredrobots-scheduler-notes)
- [Open cases](#open-cases)

## The model and the pick rule

From `Scheduler.c`, `MachineSimulation603.c` and `PCodeInfo.c` in refs/mwcc, checked there.

- **The 603 machine model**: `Scheduler_Schedule` has no case for `-proc gekko`, so it takes the default, `machine603`.
  It issues up to two instructions per cycle, with one unit of each kind (one integer unit: a `mullw` holds it for 5 cycles), and a completion queue of five entries that retires in order.
  So after an `fdivs` (18 cycles) only four more instructions issue until it completes, and a block of float divisions issues in bursts: in WavePatch_ComputeWaterReflectionTexCoords' setup nothing issues from cycle 4 to 18 behind the `fdivs` of `sinf / cosf`.
  `mulli` has a latency of 3, so an independent instruction normally fills the slot after it.
- **Each block is scheduled once**: blocks without `flags & 3` before register allocation, the others after it (`Scheduler_Schedule` skips a block with the scheduled flag 8).
  A block scheduled before register allocation is scheduled again after it when a later pass inserts or removes one of its instructions (`PCode.c` clears its scheduled flag), as when the peephole folds an `addi` base into the loads that use it; that second pass sees the real registers, so a value waits for the earlier reader of its register.
  So when the order before colouring is the original's and only the second pass loses it, take the foldable `addi` out of the block: a block with nothing for the peephole to fold is scheduled once.
  Seen here: ResetJetSki's probe block lost the original's load order in the second pass (4 lines) until both `addi`s were gone: the fields read directly instead of through `forward = &jetSki->forwardDir`, and the velocity loop over the 4 probes written out as 4 statements.
- **The pick** (`select_ready_coloring_node`): among the instructions that are ready this cycle, scanned in generation order, a later one replaces the best so far only by a strict win, in this order:
  1. urgency: it has reached its latest start cycle (it is on the critical path) and the best hasn't; an urgent best is never replaced by one that isn't;
  2. more dependents for which it is the last unscheduled input (`CountScheduled`);
  3. the greater height (longest latency path to the block's end);
  4. only in the pass before register allocation, the lower opcode rank (`gPCodeOpcodeDescriptors[].rank`): copies `mr`, `fmr` 0; stores and compares 1; arithmetic, shifts, conversions and `extsh` 2; loads 3; `li`, `lis` 4;
  5. otherwise the one generated first keeps the slot.

  So two loads a slot apart at a full tie were generated in the other order, and a copy beats an independent `add` at a tie unless the `add` has more height or dependents.
- **A statement order can change the second pass without changing the first**: it renumbers the temporaries, the colouring gives them other registers, and the second pass sees other dependences (BuildRegularPose's "rest before gain", in [tools.md](tools.md)).
  A pick before colouring can change only the registers, since the second run gives the original's final order either way; `mwcc_sched.py` then reports no block in another order and has nothing to search, and only `mwcc_whatif.py` finds the pick (DrawMemCardMessageBox).
- **`#pragma scheduling off` before a function shows the order the instructions were generated in**, which is the order the scheduler starts from and keeps at a tie.
  Remove it after: the registers change too, since the other blocks are no longer scheduled before the colouring.
  Seen here: it showed that DrawMiniMap generates `HudMapTexHeight * 0.5f` before the product it is added to, though ours schedules it after.
  `#pragma debug_listing` is accepted but prints nothing: the listing functions are empty in the release compiler (`PCodeListing.c`).

## Dependences

- **A load or store through a computed address depends on every access to a global, and to a local struct or array, around it in the block; only an access at a constant offset from a named object is told apart from accesses to other objects** (`build_sched_dependencies` in `Scheduler.c`: the first has `fIsPtrOp`, listed as `fl=48` for a load).
  An indexed element of a named array is such an access too: `ReplayCamFileSlots[i].numTriggers` still kept the store to the global `ReplayCamShots` after the load (InitReplayCameraShotsMaybe_800253d4).
  The node is per object, not per field: every access to a local struct is ordered after an earlier store to it whatever the offsets.
  A field read and written in one statement (`h.g = f(h.g)`) at a nonzero offset gets its address CSE'd, and its load and store become pointer operations, which wait on every earlier store to a struct local (DrawMemCardMessageBox's `.g` and `.b` lines, while the `.r` line at offset 0 stays direct).
- **An access to a `volatile` object is ordered against every other `volatile` access in the block**, whatever their objects (`fn_004cd650`, which tests `fIsVolatile` on each earlier access), so `volatile` only adds edges.
- **Every instruction that writes `XER[CA]` depends on the one before it** (`s0` in `mwcc_sched.py`'s log), so `srawi` and `subfic` stay in source order: in a run of `MAX_ZERO` clamps, their order in the original is the order of the clamp statements.
  Seen here: the original's `srawi`, `subfic`, `srawi`, `srawi`, `subfic`, `srawi` were the X minimum, the X maximum, then the Y pair, where ours interleaved X and Y (WaveBGUpdateLoadingScreen, 67 masked wrong lines to 22).
- **In a loop's preheader, the IR puts the starts of the strength-reduced pointers before the invariants it hoists out of the same loop**: `reduce_strength_and_move_loop_invariants` (`IroLoop.c`) does the reductions first, and moves each invariant before the preheader's last statement afterwards.
  So at a tie of generation order in the first pass, a pointer start always wins against a hoisted invariant of its loop; an invariant computed in the source before the loop comes before both.
  Seen here: DrawChampionshipDayWeatherTableFadeIn's `STATEMENTS BEFORE CODE GENERATION` (`mwcc_explain.py`) has the starts of `DayTableRaceDescriptors[i]` and `ChampionshipRaceCourse[i]` before `x + iconX`, `x + frameX`, `x + labelX`.
- **The backend's code motion appends each invariant to the preheader in the order it walks the loop's blocks, so the first scheduling breaks ties among them by that walk** (`move_instructions_to_preheader` in `CodeMotion.c` walks `loop->blocks`, which `compute_loop_block_sets` in `LoopDetection.c` builds; each instruction goes in before the preheader's branch).
  Seen here: SetAnimatedMaterialTextures's preheader gets the invariants of the loop's `if` then-blocks first, the last one in the source first, then those of the blocks every iteration runs, in source order (`PCODE AFTER CODE MOTION` in `mwcc_explain.py`, each instruction tagged with its line).
- **One hoisted value issued earlier than in ours, with the values around it in our order, comes from an inner loop's preheader or from a height difference**: another order of the loop's `if` blocks would move all the values of a block together.
  An inner loop's preheader is walked before every other block of the outer loop, so look first for a loop of one iteration around the value's statement, with the rest of its block outside the loop (see the one-iteration loop note in [loops.md](loops.md#loop-invariant-code)).
  Seen here: SetAnimatedMaterialTextures issues the u8-to-float magic before the degrees-to-radians factor and the double 1.0 of the magic's own block after it; the colour lerp was in `for (j = 0; j < 1; j++)`, whose `1.0 - frac` the IR moved out of the loop.
  `mwcc_whatif.py` had matched it only by keeping a copy of the magic, which no C gives: value numbering copies every later load from the first load's register (`copy_value_signature` in `ValueNumbering.c`), the copies' only uses are the conversions' `fsub`s, so `can_propagate_copy_to_use` removes them all, and a dead conversion keeps its two stack stores (`SpillCode_IsDeadInstruction` never deletes a store).
  Otherwise read the heights (`h`) in `SCHEDULE before colouring` of the merged preheader block: the original's value had a dependent there that the final code doesn't show, a copy that the colouring coalesced or a dead value (see [dead-values.md](dead-values.md)).
  In UpdateWaveZones the `andc` of a clamp before the loop, generated before every hoisted instruction, loses to two hoisted `lis` on height (2 against 3); a dead read of the clamped value that survives until the scheduling (`NumLaps - lap`) gives the `andc` a second dependent, and it then wins on the count of dependents, which comes before height, with its own height still 2.
- **A copy (`addi rC, rA, 0x0`) after an independent `add rB` in the original, where ours issues the copy first, means the `add` had a dependent in the block that later went away**: at a tie the copy wins by its opcode rank, and a dependent gives the `add` more height.
  The dependent can be a copy that register allocation coalesced: the `add`'s value read again elsewhere in the function, so that the named pointer became a copy of a CSE temp.
- **A pointer local's `addi` before an argument copy in the original, after it in ours, with the pointer in the copied parameter's register, can be the pointer read by the block's own loads.**
  The loads give the `addi` dependents, so the first scheduling issues it before the copy, and the peephole then folds the loads back onto the base (`lfs 0x7f4(r30)`), so the final asm doesn't show the pointer in them.
  Seen here: `pelvisJoint = &jetSki->riderJoints[JOINT_PELVIS].pos;` read as `pelvisJoint->x` in the `rest` statements right after it gave the original's `addi r25, r30, 0x7f4` before `mr r3, r24` (BuildRegularPose, 58 masked wrong lines to 55).
- **The size and layout of the stack frame can change the order of the instructions, so get the frame to the original's before working on an order.**
  In a long function with many int-float conversions, the same code with frames of other sizes scheduled differently all over the function, and no statement order could fix it.
  Seen here: BuildWavePatchGrid went from 178 to 46 lines with registers masked when its frame became the original's 0xF0.

## When the original's pick seems impossible

- **Before looking for a source order that gives a pick before colouring that `mwcc_whatif.py` names, check that our dependence graph allows it at all**: walk the pick rule with the first pass's listing.
  If the original's pick loses on every priority whatever is issued before it (its dependents also wait on the other candidate, or on a node that can only issue later), no statement or declaration order gives it: the original's graph had another node, edge or height, and it was not a tie (unless the colouring spilled: see the next note).
  Such a reversal still names what to look for: a value that the original computes in another block, a copy that later coalesced (one cycle more on a path), a memory access that doesn't depend on another.
  Test a guessed node before looking for its spelling: a no-op conversion such as `(s16)(s32)x` on an `s16` read adds an `extsh` that the scheduler sees and the peephole removes after colouring, one node more on that path (a lone `(s16)` or `(s32)` is folded by the front end and adds nothing).
  It is a probe, a fakematch to keep out of the source: when it matches, it says where the original's extra node was.
  Seen here: in InitReplayCameraShotsMaybe_800253d4 the `NumReplayCameraShots` reload could beat the `numTriggers` load only if the block's longest path were one cycle longer, and `(s16)(s32)NumReplayCameraShots` in the size matched it; the plain spelling was a rounding up written `(n + 31) / 32 * 32` instead of `OSRoundUp32B(n)` (see [scheduling-spellings.md](scheduling-spellings.md)), so look for such arithmetic before a cast.
- **When a register difference needs a value to live a shorter or longer time in the first pass than any pick of ours allows, replay the block's first pass on random legal input orders before searching statements.**
  `mwcc_explain.py --replay` finds the interference that the original had (`degree V -N`, or `link V rN` tried for every N), and `mwcc_schedmodel.py` (`build_graph` and `Run` on the block of `blocks(read_report(...))`) replays the first pass for any input order that keeps each value's definition before its uses, a store to a stack temporary before its load, and the order of the `XER[CA]` writers and of the volatile accesses, which the final code fixes.
  When no order gives the live range, the statement order is not the cause: the original's block had another node or edge before colouring.
  The other graph can have a node fewer, not more: a temp of ours that the original's source wrote into a variable's web.
  Seen here: WaveBGDrawVariantA's dyA value needed 4 fewer neighbours, or an edge to the zero of `GXPosition3s16(x, 0, y)`, and none of 5000 random orders gave either; no extra node or edge in the model (a copy, a load, a float op or a dead dependent after, before or beside any instruction) gave every register either, only an edge from the zero's `li` into the mask scale's chain.
  It matched with the mask's shift in a statement of its own, `m = mask >> shift; m &= 0xF;`, which writes the `sraw` into `m` and leaves one temp fewer beside the slope (see [regalloc-case-log.md](regalloc-case-log.md)).
- **When `mwcc_whatif.py` names a pick before colouring that our graph can't make, but `mwcc_sched.py` says the original's registers alone give the original's order, the difference is in the colouring after a spill round**, where only 11 colours are free and `Coloring_SimplifyGraph` pushes nodes in scans by number (see [register-allocation.md](register-allocation.md)).
  Two small nodes with the same large neighbours drop below 11 together when one of those is pushed, and the next scan pushes the lower-numbered one first, so the higher one is coloured first and takes the lower register: one interference more or less on either decides which gets `r3`.
  A replay of the simplify and select passes from `mwcc_explain.py`'s round-2 `INTERFERENCE` dump reproduces the compiler exactly, and with one edge added or removed tells which interference the original had.
- **Where the colouring spills, `mwcc_sched.py` predicts registers only for the orders that keep the first run's order and the spill sets, but a statement order can still fix the block: sample the orders by compiling them.**
  `try_variants.py --permute-block A B --sample 3000 --region ...` found it in a minute, where `mwcc_whatif.py` had only named one load of the block taken before another.
  Seen here: UpdateJetSkiSprayParticles' screen box block matched with registers masked once the view `x` was computed between `halfW` and `halfH`, and the projected `y` before `sx` (108 masked wrong lines to 64, 71 to 27 with registers masked).
- **A real tie is fixable from the source**: in DrawMiniMap the pick is by generation order, but the front end puts the cheaper operand of `+` on the left and code generation evaluates the left operand first, so the half size always comes before the product in one expression (see [compiler-facts.md](compiler-facts.md)); its match put the subtraction into the target variable in an earlier statement (see [scheduling-spellings.md](scheduling-spellings.md)).
  The test: when a tie went to the right operand of a product in the original but the instruction still reads the left one first, the left operand was a variable set before, not an expression.
  Seen in SolveHandlebarPoleJointsMaybe, where each `fmuls` reads the handlebar offset first but the original issues the cross-product term's `fsubs` first: both were locals set before the `if`, the cross product first, and a print that read both kept them out of the test (the first pass of expression propagation skips a local read twice in its block, see [regalloc-named-locals.md](regalloc-named-locals.md)).
  The exception is `emit_binary_fpr_instruction`'s: it evaluates the right operand first when that holds a call.
  An inline helper with the right operands as its arguments and the left ones in its body does generate the right ones first, but each expression argument leaves a frame slot (see [stack-frame-inlines.md](stack-frame-inlines.md)): 0x18 more frame for two dot products in SolveHandlebarPoleJointsMaybe.
- **A store's address can't be generated before its value's load in one statement**: `generate_assignment` (`InstrSelection.c`) generates the right side of an integer store first.
  Seen in WaveLinearizeTexData, where `tmp + i` went 3 lines early in the unrolled body, and its remainder loop coloured the loaded value before every address temp, as if emitted last.
  The fix there was the address's parts in statements of their own before the store: `x = tile % (width / 8); x = pixel % 8 + x * 8;` and the same for `y`, then `data[y * width + x] = tmp[i];` (4 to 0 with registers masked, 354 to 339 wrong lines).
  A single statement per coordinate is propagated back into the store and changes nothing, so it is the reassigned variable that keeps the parts apart.
  The exception is a struct copy: its generic path generates both addresses and then the copy, so the load comes after the destination's address; a one-byte struct `((Texel*)data)[...] = ((Texel*)tmp)[i]` did that there (354 to 303 wrong lines), but the IR no longer reused `tmp + i` and the back end walked a pointer instead (4 to 7 with registers masked).
  A compiler patched to generate an integer store's address first gave that function the original's instructions exactly (0 with registers masked, 304 wrong lines), so the order of the load is only part of what differs there.
  The game's compiler doesn't do that in general: the patched compiler breaks 325 of the 2545 matched functions and fixes none (measured 2026-12-17), so a load after the address is a source shape.

## Blocks

**The scheduler never moves an instruction across a block boundary, so where the blocks are cut shapes the order** (`CodeGen.c`, `PCodeUtilities.c`, `Peephole.c`; `mwcc_explain.py <unit> <fn> --blocks` shows both steps for a function).

- Code generation starts a block after each call and each branch, at each label (a loop head, the join after an `if`, a `case`, a `goto` target), and at the start of a statement once the current block holds over 100 instructions.
  That count is of the instructions as first generated, before any optimization, so it depends on how much code the statements before produce, inlined functions included; an instruction that a later pass removes still counts (a named local assigned from a common subexpression is generated as a copy).
  To count them, `mwcc_explain.py <unit> <fn> --count A B` prints the instructions generated from line A to before line B, how many the final code keeps, and the blocks that start in between; `try_variants.py --gen-count A B` adds that count to each variant, to search for spellings that bring a block under 100.
  How many are removed later depends on the spelling, so a spelling can keep the original's instructions and still generate too many: the duplicate loads of a `double` constant (one per statement), the copy into a local whose expression the IR propagated, the address of a pointer local that CSE replaces.
- Before scheduling, `Peephole_MergeAdjacentBlocks` joins a block with the next one only when the first has no call or instruction with side effects, doesn't end with a conditional branch or a jump elsewhere, goes only to the next one, the next one has no other predecessor and isn't the epilogue, and together they hold 100 instructions or fewer (counted after the optimizer).
  So the statement cuts of a long straight-line function stay: two blocks of 95 and 87 instructions can't merge.
- A cut in another place than the original's shows as differing code on the statements just before and after it, in an otherwise matching function; `mwcc_sched.py` then says `CAN'T TELL`.
  Seen here: ComputeRiderRestOffsets's second foot was cut after its `y`, where the original cuts after its `x`; `skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;` after `jetSki = &JetSkis[playerId];`, instead of `jetSki->e00_...`, generates the address again (the optimizer removes it later), and the extra instructions moved the cut one statement earlier (87 masked wrong lines to 0).
  Seen here: BuildWavePatchGrid's first vertex came to exactly 100 before the `minZ` statement; `end = WavePatchRowSpans[row].start + WavePatchRowSpans[row].width;` after `col = WavePatchRowSpans[row].start;`, instead of `end = col + ...`, makes the start a CSE temp and `col` a copy of it, one instruction more, and moved the cut (57 to 48 lines with registers masked).
- An inlined function's body is one statement per line of it, and an argument that reads no memory is written into its use, so computing an argument in a local before the call or in the call itself moves instructions across those statements.
  Seen here: WaveBGDrawVariantA's loop held 102 instructions at the second store of `GXTexCoord2s16(16384.0f * s, 16384.0f * tA)`, with `s` and `tA` set in statements before it; the subtractions written in the call put each in the statement of its store, so the cut fell after the call as in the original (44 lines with registers masked to 4).
- Moving statements inside a block doesn't move a cut, so a placement that doesn't change the count scores the same whatever it is.
  Joining two statements into one does: a cut falls only at a statement start, so `y = a[i].pos.y = expr;` keeps the store in the block of its computation, where `y = expr; a[i].pos.y = y;` can be cut between them (BuildHandstandPose's first elbow block, 106 to 89 wrong lines with registers masked).
  An assignment nested in a larger expression stays one statement too, and a comma expression doesn't: the IR splits `a = x, b = y;` into two statements, so it can be cut between them like two lines.
  A chain `y = a[i].pos.y = expr;` costs a copy per link in the generated count, where `ey = (a[i].pos.y = expr) - h.y;` stores the value and uses it with no copy.
- **To find where the original cut a block, replay the second run on the original's final order (`mwcc_sched.py --orig-input`):** with the original's registers and instructions it should keep that order, so a pick where it doesn't, near the block's end, says that a later instruction in the original's block waits on the original's pick, an instruction that our block doesn't have.
  Seen here: BuildHandstandPose's first elbow block kept the original's order up to the last pick, the store of `y` before `ex`'s `fsubs`, so the original's block also held `ey`'s load of the hand's `y`; joining `ey` to the `y` statement then gave the next block the original's order exactly.
  The elbow stored inside the expressions for `ex`, `ey` and `ez`, `ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + ...) - slot->bones[BONE_LEFT_HAND].pos.x;`, as BuildHoldOnPose stores its steering base, generates 100 instructions to the `ey` line where the separate stores generated 106, and gives the original's block (96 instructions kept) and every block in order (296 to 163 wrong lines, 67 to 34 with registers masked).
- Seen here: `state = WakeVtxStates[i][row]; v = verts[row];` with `PSMTXMultVec(..., &verts[row][0])` in the `else` instead of `&v[0]` (UpdateJetSkiWakes, 2 wrong lines to 0); `mwcc_whatif.py` named the scheduler pick, and the `else` spelling came from trying the other reads of `v`.

## What moves instructions after scheduling

- **The peephole runs between the first scheduling and register allocation, and can move an instruction after it was scheduled.**
  When it folds two `rlwinm` (`srwi`, `clrlwi`, `extrwi`...) into one, it keeps the later one's position, so a shift that comes later than ours can be a shift and a truncation that were folded.
  Seen here: `if (key > (oKey = (svoice->sInfo >> 24) & 0xFF))` matched DoSetPitch, where `oKey = (u8)(svoice->sInfo >> 24);` put the `srwi` in the `mulli` slot.
- **An instruction that the peephole removes still delayed its dependents in the scheduling**: a store issued one slot later than ours, behind an independent store, can wait for a mask that is gone from the final code.
  Seen here: `lbz; sth PasswordCourse; sth PasswordWeather` matched as `PasswordWeather = PasswordData[1] & 0xFF; PasswordCourse = 0;` with an `s8` array (its `extsb` and `clrlwi` vanish after the `lbz`), where the plain `u8` read stored `PasswordWeather` first (PasswordEntryUpdate).
- Dead instructions that the colouring or the peephole delete after scheduling still shaped the schedule: see [dead-values.md](dead-values.md).

## inspiredrobot's scheduler notes

`refs/mwcc-inspiredrobot/docs/SCHEDULER.md` models the same scheduler from the binary and a melee function (checked against refs/mwcc 2026-12-07).

- **Agrees**: the default model for `-proc gekko` (its "model at 0x574d70" is `machine603`), two issues per cycle, one unit per kind, the five-entry in-order completion queue, the `fdivs` latency of 18, the pick rule with the same four levels and the same opcode ranks, and WAR/WAW edges of latency 0 for GPRs and FPRs.
- **Adds, not yet checked in refs/mwcc**: dependences are built walking the block backwards and keep every later access to a register, not only the nearest, so edges are conservative; a call or branch is a barrier against every instruction of the block.
- **Its case** (grStadium's last unrolled iteration) is the same kind as ours above: two loads tie on all levels because a dependent present in the other iterations is missing in the last one, and no C reaches the one graph edit that fixes it.

## Open cases

Each function's `TODO` lists what was tried.

- SetMaterialTevStages: the original's graph needs the `env` chain one longer, without giving the `subfe` a dependent that is ready before the test's `cmpwi`; a node after the `subfe` (a dead `(u8)env` measured; a copy that coalesces would make the same graph) gives the bit its register but makes the `subfe` win over the `cmpwi` by its count of dependents, and the `lhz` after it then loses `r0`.
  So the lost node must also wait on something issued after the `cmpwi` (two inputs, which a copy or a cast doesn't have), or the original instead had a cr0 writer before the test's `cmpwi`, which leaves the test with no dependent to make ready at the pick.
- DrawChampionshipDayWeatherTableFadeIn and FadeOut: the address of the three `DayTableFirst*Y` entries needs one more neighbour after the spill round; `mwcc_whatif.py --greedy` gives every register with two first-pass picks reversed, one over the 9-cycle `GameKind` chain of the merged preheader, so the original's first pass had a node or edge that the final code doesn't show.
- WaveLinearizeTexData: a store's address before its value's load (above).
