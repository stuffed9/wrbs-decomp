# Register allocation

What to try when only register numbers differ, how MWCC colours registers, and how it orders the instructions of a block.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

When only register numbers differ:

1. First make sure the code is equivalent.
   In objdiff, click a swapped register on each side: the highlighted uses should line up.
2. Shuffle local declaration order.
   Seen here: in QueueVoiceSfx it moved things a lot.
3. Add or remove temp variables, or split an expression over several lines.
   To swap the operands of `a * (b - c)`, put `b - c` in a temp.
4. Casts (even pointless ones) and `const` change regalloc.
5. Inlines: the exact inline matters, and so does how it's written.
6. Aliases: a local copy of a parameter or global (`VoiceQueue* queue = &VoiceSfxQueue;`, `u32 id = fxId;`) is a separate variable to MWCC and can get another register.
   Removing an alias can help just as much.
   Seen here: in QueueVoiceSfx, `queue->` and `VoiceSfxQueue.` give different regalloc.
7. If none of that works, use the permuter (below), or read `Coloring.c`.

How MWCC colours registers (SMS, from `CodeGen.c` and `Coloring.c`):

- Parameters are numbered first, then named locals in **reverse** declaration order, then compiler temps.
  Nodes are coloured roughly in reverse of that, and each new callee-saved register counts down from r31.
- **The first-declared local gets the highest callee-saved register**, and declaring a local earlier moves it towards r31.
  For a rotated callee-saved block, try moving each declaration to the front first.
- **Every compiler temp outranks every named local**, and a local in an inner block outranks the outer ones.
- **Inside an inlined helper the order flips**: its last-declared local gets the highest register.
- **A reused variable starts a new web at each assignment**, and later webs rank like temps.
  To lower a value's priority, give it its own variable; to raise it, reuse one.
  Seen here, the other way round: in a long function, values in distant parts that sit in the same callee-saved registers in the original (`f28`, `f27`, `f26`) were one variable reused; writing the centre of the hand targets and the hip centre with the `mx`, `my`, `mz` of the shoulder loop gave the original's registers there (BuildHoldOnPose).
- **A named local that feeds a call argument** moves its computation before the argument moves (`mr r3, ...`).
  If the target computes an argument in `r3` before setting `r3` up, the value was a local.
- **Constant locals**: `li rN, K` next to `slwi rM, rV, n` where `rV` also holds `K` is one variable used twice.
- **`mr rA, rB` where the source sets a constant comes from value numbering** (`ValueNumbering.c`): a `li` is replaced by a copy of a register that already holds the same constant.
  It only looks through chains of blocks with a single predecessor, only in the late passes (`options == 1`), and only for virtual registers made during code generation (`gGPRCoalesceFirst` to `gGPRCoalesceLast`).
  `Registers_BeginCoalesceWindow` (`CodeGen.c`) opens that range after the named locals and parameters get their registers, so it holds the temps, including the later live ranges of a reused local (see the next note), but not a named local's first live range.
  The locals of an inlined helper are in that range, so a `mr` for a constant that ours writes as `li` can mean that the code is an inline.
  Seen here: `onRamp = 1;` is `mr r5, r4` from `full = 1;` in the original and `li` in ours; with both locals and the code that sets them moved into a `static inline void` helper that writes `full` through a pointer, the `mr` appeared and CpuUpdatePostFinishThrottle matched (1 wrong line to 0).
  A helper that returned `full` gave the `mr` too, but cost 8 bytes of frame (see "An inlined function with a return value" in [stack-frame.md](stack-frame.md)), and its last-declared local gets the highest register, so `full` is declared last.
  The same helper with parameters gives GetCpuRubberBandSpeedFactor its `mr` (99 to 95).
  Not solved: the reverse in PrepareSceneObjectsMaybe, where the original keeps a separate `li` for the stored 0 and ours copies it from `j = 0`.
  The release compiler's debug listing (`#pragma debug_listing`) is stubbed out, so these passes can't be watched.
- **A loop's step register copied from its counter (`li r26, 0; addi r29, r26, 0`, where ours has `li r29, 0`) means the counter variable was used before that loop.**
  The IR optimizer splits a local into its separate live ranges (`split_variable_range` in `IROUseDef.c`, after copy propagation and dead-store removal): the first keeps the local, and each later one becomes a compiler temp.
  Strength reduction puts the step's `li 0` right after the counter's `li 0`, and value numbering turns it into a copy only when the counter is a temp, so only in a later live range.
  Seen here: the submesh loops of DrawJetSkiLod0Menu, DrawJetSkiLod0Reward and DrawJetSkiLod0Night matched with the matrix base in `j` (`j = DrawJetSkiCharIdx * 20;`) instead of a `firstMtx` local, and DrawJetSkiLod3Unlit with the base in `i` and its matrix loops counting with `j` (1 wrong line to 0 each).
  In DrawJetSkiLod3Unlit this also explains why the base is computed again after the first submesh loop: that loop overwrote it.
  The same change matched ten more functions of wrjetskidraw (DrawJetSkiLod0, DrawJetSkiLod1Or2, the CloseCam and translucent-part variants, DrawRiderOnDolphin), two of them from 8 and 13 wrong lines of registers; in those that recompute the base, several mixes of the two forms match equally, so the matches don't tell which variable held the base.
  It also matched DrawRiderOnDolphinNight, which had been left at 34 wrong lines of registers with no submesh-offset difference at all.
  The other spelling that makes the counter a temp, the submesh loop in an inlined `static` helper with its own `s16 j` and a `firstMtx` local for the base, gave the copy too but wrong registers in every function tried (12 to 50 lines, registers only), so the reuse is the better fit.
  In DrawJetSkiLod0 the helper left only `j` and its step register swapped (6 lines); rewrite_search found nothing, a helper that draws a whole object scored the same, and the permuter got nothing below its base score in 3 minutes with our weights and 5 minutes (70,000 iterations) with `--all-passes`.
  Not explained.
  In a minimal scratch function (one matrix loop, one draw loop), no helper spelling gave the reuse's code: with or without a `dl` local in the helper, its declaration order, a `first` local or a second helper for the matrix loop, and there the helper even computed the step as `mulli rD, rJ, 0xc` instead of a copy.
  So the order of temps in the `locals` list (`CParser_NewLocalDataObject` prepends each new local, `NewInlineVar` makes inlined locals during parsing) is not the whole story.
  The base is computed again only right after a submesh loop, never with no loop in between, which fits the reuse too (but also fits copy-pasted blocks).
  An earlier assignment whose value is propagated away doesn't count: `j = lod % 4;` used once as an index changed nothing, and holding `JetSkiLod0ObjBoneIdx[i]` in `j` changed the loads (2 to 53).
  The other way round, a separate counter `k` for a later loop gave that loop `li` again.
- **The store order of a chained assignment names the inner target**: `progressNodeIdx = ctx.cpuLaneNodeIdx = idx;` stores the `s16` field first and gives both the `extsh` value; the other order stored the `s32` first (CpuUpdateTargetNode).
- **Chained assignment**: `f32 y; f32 g = y = p->y;` gives one load and one `fmr`; `f32 y = p->y; f32 g = y;` gives a temp and two copies.
  Seen here: `scene = CurScenePtr = x;` instead of `scene = x; CurScenePtr = scene;` changed the colouring of the whole function (RenderP1JetSkiShadowTexture: 166 to 28 wrong lines).
- **One value written twice into one variable is one node**: `u32 v = s->x; v <<= 16; r |= v;` uses one register, `r |= s->x << 16;` two.
- **A move between two named locals never coalesces.** A dead `fmr f1, f0` before the epilogue means two variables: an inner one feeding an outer one that the function returns.
  Nor does a move between a named local (or a parameter) in its first live range and a temp: `SpillCode_CoalesceCopies` (`InterferenceGraph.c`) merges two virtual registers only when both are in the coalesce window or one is physical.
  So `beq L1; mr rT, rA; b L2; L1: li rT, 0` in ours, where the original has no `mr` and writes `li rA, 0` into the value's own register, means the original's value was a temp there: a CSE result, a later live range, or an inline helper's parameter.
  Seen here (the `rider-anim-last-frame` group): `RIDER_ANIM_LAST_FRAME(skeleton, anim)` with `anim = jetSki->anim;` keeps the `mr`, and so do `anim = IS_TRACKED_RIDER_ANIM(anim) ? anim : ANIM_JANKY;`, a dead earlier `anim = jetSki->anim;`, and an inline helper called with `anim`.
  The macro with `jetSki->anim` loads it again in the arm (earlier attempts: "A field read once and then kept across a macro's ternary" in [loads-stores-cse.md](loads-stores-cse.md)).
  A `static inline s32 RiderAnimLastFrame(s32 skeleton, s32 anim)` called with `jetSki->anim` matched RiderLoopingAnimFrameReward (4 wrong lines to 0), but as the macro's body it broke RiderUpdateRetireMaybe and ProcessJetSkiInput_800948e0 (0 to 7 and 8), which match with the macro and a local, and it didn't fix AwardStuntTurboMaybe (8 to 14), so it was not applied.
  Not solved.
- **Colouring takes the lowest free register** (`Coloring_SelectColors` in `Coloring.c`), `r0` first, then `r3` and up.
  So a short-lived value in `r4` means that something in `r0` and `r3` interferes with it before scheduling and the peephole, even if nothing in the final asm shows why.
  Look for a statement that makes one more step or changes the order of the steps.

Seen here (QueueVoiceSfx, all three needed to match):

- **Reassigning a truncated parameter**: `extsh r0, r4; mr r3, r0` before a `blr`, with other paths using `r4` without `extsh`, is `s32 weather` with `weather = (s16)weather; return weather;`; `return (s16)weather;` gives `extsh r3, r4` (GetWeatherIndexForDifficulty).
- **Reused parameter**: a param moved to a saved register at entry (`addi r24, r3, 0`) and later truncated in place (`clrlwi r24, r24, 16`) is one variable: `fxId &= 0xFFFF;`, not `u16 fx = fxId;`.
  (`fxId = (u16)fxId;` was worse.)
- **Spilled address registers mean no pointer locals.**
  Seen here: `InitCourseNST` keeps `&CourseSceneQvStruct` at `0xB4(r1)` and has `addi r14, r4, 0x8`, `addi r3, r18, 0x14; lwz r3, 0(r3)`.
  Writing the globals directly instead of through `qv` and `courseQv` locals gave all of those, and about 70 wrong lines went away.
- **No local pointer to a global**: a saved register holding `&Global` from the prologue is usually the compiler caching the address, not a `Foo* p = &Global;` in the source.
  Write `Global.field`.
  Not always: `JetSki* player = &JetSkis[0];` kept the array in a saved register across a `sqrtf` and a call, where `JetSkis[0].field` computed it again and took two saved registers for `&JetSkis[0].position.x` and `.z` (CpuAdjustAimToAvoidPlayer, 66 wrong lines to 0).
- **Operand registers of `a * b` swapped**: compute one operand into a temp on its own line, with the temp declared at the top of the function (declaring it in the inner block did not work).
- **How the colouring picks registers** (read in `refs/mwcc/src/backend/Coloring.c`, `Coloring_SimplifyGraph` and `Coloring_SelectColors`): nodes with fewer neighbours than registers are pushed on a stack in virtual-register order, and the stack is popped from the top.
  So the highest-numbered virtual register is coloured first and takes the lowest free physical register.
  A rotation of float temporaries means their virtual registers were created in another order, which the source order of the expressions controls.
  Not solved: DrawMiniMap's arrow math (f1/f2/f3/f5/f6 rotated); 20 reorderings of the statements and sub-expressions all scored the same or worse.

## Instruction order (scheduling)

How MWCC orders the instructions of a block (read in `refs/mwcc/src/backend/Scheduler.c`, `MachineSimulation750.c`, `CodeGen.c` and `Peephole.c`):

- **Each block is scheduled once**: blocks without `flags & 3` before register allocation (with virtual registers), the others after it.
  The 750 model issues up to two instructions per cycle; among ready ones it picks the one with more unscheduled dependents, then the greater height (longest latency path), then the original order.
  `mulli` has a latency of 3, so an independent instruction normally fills the slot after it.
- **The peephole pass runs between the first scheduling and register allocation, and can move an instruction after it was scheduled.**
  When it folds two `rlwinm` (`srwi`, `clrlwi`, `extrwi`...) into one, it keeps the later instruction's position and deletes the earlier one.
  So a shift that comes later than ours, where ours fills a latency slot, can be a shift and a truncation (`clrlwi`) in the original that were folded into one.
  Seen here: DoSetPitch's `srwi r4, r7, 24` came after `add` in the original and filled the `mulli` slot in ours, with `oKey = (u8)(svoice->sInfo >> 24); if (key > oKey)`.
  `if (key > (oKey = (svoice->sInfo >> 24) & 0xFF))` matched (2 wrong lines to 0, and the unit linked); the debug copy found it (see [headers-and-sdk.md](headers-and-sdk.md)).
  On the way: no compiler version (1.0 to 1.3.2), `-proc 750` or `-O` flag gave the original's order, and the permuter's 10-minute match, `oKey = (frq = (u8)(svoice->sInfo >> 24));`, was a dead store that the debug copy ruled out.
- **Two `li` of loop initial values in the other order follow the order of the statements that set them, and an initializer in a declaration comes before the `for`'s own.**
  Seen here: `s32 j = 0; s32 nearest = -1;` with `for (; j < NumBreakables; breakable++, j++)` gave the original's `li r5, 0; li r6, -1`, where `s32 nearest = -1;` with `for (j = 0; ...)` set `nearest` first (LinkBreakablesToWaveZones, 2 wrong lines to 0).
  `for (j = 0, nearest = -1; ...)` matched too; the declaration was kept because the loop's other variable, `Breakable* breakable = BreakableArray;`, is initialized there as well.
- **An argument `li` scheduled after the `addi` of a sum in the original, before it in ours, can be the sum done as a statement before the call.**
  Seen here: `row += col; DrawNameEntrySpriteDuotone(0x33 + row, 0x64, ...)` put `addi r3, r3, 0x33` before `li r4, 0x64` like the original, where `DrawNameEntrySpriteDuotone(0x33 + row + col, 0x64, ...)` put it after (PasswordEntryDraw, 2 wrong lines to 0; rewrite_search and the other orders of the three terms didn't find it).
