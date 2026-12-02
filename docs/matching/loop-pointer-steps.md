# Loop pointer steps

The start and the order of the induction steps in a loop: where a strength-reduced pointer starts (`li`, a copy of the counter, a `mulli`), and in which order the pointers and counters step at the bottom of the body.
Split from [loop-pointers.md](loop-pointers.md), which has whether a table is indexed or walked with a pointer.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

## Order of the steps

- **The strength-reduced pointer steps at the bottom of a loop come in the order of each array's first use in the body**, a stack array's step included; `ctx++, jetSki++` in the `for` puts those before the ones MWCC makes itself.
  Seen here: `inView[i] = 0;` then `RaceContexts[i].rank`, `JetSkis[i].position` and `RacerAheadFrames[w][i]`, with no `ctx`/`jetSki` pointers, gave the original's `inView, ctx, jetSki, frames, i` steps (PrepareRacerAheadIndicator); mixing `RaceContexts[i].rank` with a stepped `ctx->raceFinished` made two pointers into the same array.
  Seen here: `mtx = sJetSkiViewPosMtx[i][19];` written before `speed = JetSkiHorizSpeed[i];` stepped the matrices first, like the original (UpdateJetSkiSprayParticles).
  An inlined helper's pointer local counts from its declaration: SetTurboMeter's `RaceContext* ctx = &RaceContexts[player];` with its initializer, before the `JetSkis[player].turboMeter = value;` store, stepped the RaceContexts pointer before the JetSkis one in InitRaceProgressAndScores' loop, like the original (137 wrong lines to 129, and UpdatePlayerRaceProgress 428 to 422), where `ctx = &RaceContexts[player];` after the store stepped JetSkis first; SetTurboMeter itself matched either way.
- **A walked pair whose new pointer is built with the field offset left in it (`add rC, rBase, rT; lha rX, -0x5644(rC)`), fixed with `subi rC, rC, 0x5644` at the end of the body and copied with `addi rP, rC, 0` at its top, is `prev = cur;` as the first statement of the body.**
  `prev = cur;` at the end gave `lhau` on the new pointer and the copy at the bottom.
  Seen here: `cur = &cells[...(z0 - 1)]; for (...) { prev = cur; cur = &cells[...(z0 + i)]; COUPLE(prev, cur); }` (UpdateJetSkiWake, 984 masked wrong lines to 691).
- **Two pointer steps before the counter's `addi` are `p++; q++;` at the end of the body, with only `i++` in the `for`.**
  The `addi`s of a `for` step come out in the order the step lists them, so `for (...; dst++, src++, j++)` is the same fix (UpdateAnimalPrisms, UpdateAnimalOBBs).
  When that doesn't change the saved registers, the pointers can be strength-reduced from the counter: `v = &verts[col]; c = &colors[col * 4];` at the top of the body, with only `col++` in the `for`, matched the original's `v, c, col` steps and registers (WavePatch_ApplyWaveZones).
- **The step of a second induction variable comes right after the counter's `addi; cmpwi`, before the strength-reduced pointer steps.**
  Seen here: `x = 70; for (i = 0; i < 8; i++) { ...; x += 60; }` and `for (x = 70, i = 0; i < 8; x += 60, i++)` both matched, where `for (i = 0, x = 70; i < 8; i++, x += 60)` put `addi x` after the pointer steps (DrawCharacterSelectIconRowDimmed, DrawCharacterSelectIconRow).
- **A step by a constant (`addi rB, rB, 0x21c`) after the strength-reduced pointer steps but before the counter's `addi` is a product of the counter written in the body, not a variable that the `for` steps.**
  Seen here: `if (WakeStep[i] != -1) { base = i * MAX_WAKE_LENGTH * WAKE_WIDTH; ...` matched DrawJetSkiWakes, and `v = i * NUM_NOZZLE_SEGMENTS * 3` in the inner `for`'s init matched DrawJetSkiNozzleJet, where `base` stepped in the `for` came after `i` in every order.
  Written before the `if`, the product was stepped before the pointer too: put it at its first use.
  The same holds for a value accumulated with `+=`, and there the symptom is registers: `start = 0; ...; start += 10;` swapped `start` with the hoisted `numBatches - 1`, and `start = i * 10;` after the batch count fixed it (DrawAnimal, DrawAnimalModel).
- **An outer loop's row offset set up last before the loop (`slwi rR, rG, 9` after the inner loop's hoisted `slwi rX, rL, 2`) but stepped first (`addi rR, rR, 0x200` before the other steps) is a row address written with a shift as the first statement of the body.**
  Seen here: `row = &WaveBGRippleGrid[gy << 7]; below = row + RIPPLE_GRID_W; ys0 = gy << 6; ys1 = ys0 + 0x40; tA = ...` (DrawScreenSpaceWaterOverlay and four siblings), the shift as in WaveBGDrawVariantB's `&WaveBGRippleGrid[row << 7]`.
  From 12 wrong lines: `ys0`/`ys1` computed from `gy` in the body, not stepped with `+= 0x40` at its end, gave 4; `gy << 7` for `gy * RIPPLE_GRID_W` set the offset up after the inner loop's and gave 2; the row first gave 0.
  With `gy * RIPPLE_GRID_W`, the row written first stepped first but changed the registers (18).
- **Two induction variables for one product of the counter written twice in a ternary (`li rA, 8; mr rB, rA` before the loop, two `addi 4` at the bottom), where the original has one, stepped before the strength-reduced pointers: a variable stepped by the same amount at the end of the body.**
  Seen here: `for (j = 2, rise = 8; ...; j++) { ... (rise >= n ? n : rise) ... rise += 4; }` matched where `(j * 4 >= n ? n : j * 4)` got two (UpdateJetSkiWakes); `rise += 4` in the `for`'s step stepped it after the pointers.
- **A counter incremented after the strength-reduced pointer of an inner loop (`addi rP, rP, 1; addi rT, rT, 1; bdnz`), and the outer counter's `li 0` before the others, is a `for` that carries the counter in its step.**
  Seen here: `for (i = 0, total = 0, cleared = 0; i < 8; i++) { for (j = 0; j < n[i]; j++, total++) { if (a[i][j] == 1) cleared++; } }` (MarkTutorialLessonCleared, and the same loop in TutorialCheckSuccessConditionsMaybe_800e5298 and InitTutorial).
- **A copy `addi rP, rRow, 0` right after the row's base is computed at the top of the outer body, where ours copies it just before the inner loop, is a pointer local assigned at the top and stepped by the inner loop's `for`, with the row's fixed elements read through the array (`verts[row][0]`), not through that pointer.**
  Its step then comes after the counter's (`k++, state++, v++`), where a strength-reduced `v[k]` steps before it.
  Seen here: `v = verts[row]; state = WakeVtxStates[i][row]; ... for (k = 0; k < WAKE_WIDTH; k++, state++, v++) { v->x = verts[row][0].x + ...` in UpdateJetSkiWakes's trailing rows, and in its head rows `for (k = 0, vtx = v; ...; k++, state++, vtx++)` with the state written after the loop as `WakeVtxStates[i][row][0]`.
- **An `extsh rV, rN` before an inner loop, then `rV` used as is and as the base of `addi rX, rV, k`, stepped by `addi rV, rV, 3`, is an `s16` index of its own that starts from the outer offset**: `for (j = 0, v = n; j < 9; j++, v += 3)` with `GXPosition1x16(v + 3)`, not `n + j * 3` at each use.
  Seen here: DrawJetSkiNozzleJet, with `s16 i, j` (the `extsh` before each compare) and an `s32 numStages` for `GXSetNumTevStages`.
- **A constant counted loop whose `li r0, N; mtctr r0` is scheduled first, above the prologue's `stwu`, with the base address built after it, is a pointer stepped at the end of the body**: `link = jetSki->riderLinks; for (i = 0; i < 24; i++) { link->a = ...; link->b = ...; link++; }`.
  Seen here: InitRiderJointLinks, where `links[i].a` set the counter up after the address (`mwcc_whatif.py` named the pre-colouring pick of the `li` as the difference); the step in the `for` header or as `link++->b` gave other code.

## Start of the pointer

`initialize_candidate_register` in `refs/mwcc` `src/optimizer/StrengthReduction.c` decides how the back end's strength-reduced pointer starts: it clones the computation from the counter (`mulli`, `slwi`) into the preheader when the counter's reaching definition there is not a `li`, and emits a copy of the base (or of the counter) when it is.
Most loop pointers are made earlier, by the IR optimizer's strength reduction (`IroLoop.c`): it puts `base + i * size` (or `i * size`) before the loop, copied from the first use of that expression in the loop, and its second copy propagation pass then folds `i = 0` into it, which gives `addi rP, rBase, 0` or `li rO, 0`.
A start left as `li rI, 0; mulli rT, rI, size; add rP, rBase, rT` is one where that propagation didn't happen.
`IRO_CopyAndConstantPropagation` (`IroPropagate.c`) skips a read of a variable that has flag `0x4000`, or that is in a deeper loop than the assignment, or that another assignment of the variable reaches.
`linearize_expression` (`IrOptimizer.c`) sets `0x4000` on every node of a call's arguments, and the strength reduction's copy keeps it; inlined calls don't count, since the front end has already replaced them.

- **The IR's strength-reduced start keeps the counter (`li rI, 0; mulli; add`) when the first use of the indexed array in the loop is in a call's arguments, and folds `i = 0` (`addi rP, rBase, 0`) when it is anywhere else.**
  First means first in the order the IR lists the loop's code: statement by statement, the right side of an assignment before its left, a call's arguments last to first.
  Measured on a test file: `H(a[i].x)`, `G(&a[i])` and `b[i].y = F(a[i].x, a[i].z)` start `a` with the `mulli` and `b` folded; `x = a[i].x; z = a[i].z; b[i].y = F(x, z);` and `b[i].y = a[i].x; H(a[i].z);` fold both.
  Seen here: `WaveBG_AddRippleRect(offset + ResultSpriteTable[JetSkis[i].character].x, ResultSpriteTable[JetSkis[i].character].y, ...)` gave the original's start of `&JetSkis[i]`, where a `sprite = &ResultSpriteTable[JetSkis[i].character];` local before the call folded it (DrawChampionshipResultsVariant, 25 to 20 wrong lines, registers only); its second loop's `sprintf(..., StandingsSortedScores[i])` and `DrawText(offset + StandingsScoreDigitPos[i].tensX, ...)` keep the `mulli` in the same way.
  Seen here too: `if (strcmp(names0 + j * 0x20, name1) == 0)` (InitCourseNST), `QueueVoiceSfx(CharacterNameVoices[JetSkis[i].character], ...)` next to a folded `ctx = &RaceContexts[i];` (UpdateRaceLogic's last loop), and `&anim->tracks[i]->frames[12]` as an argument in BuildHoldOnPose's `for (i = 6; ...)` loop, which cloned both its starts.
  When the original also keeps a value read in the arguments in a register after the call (loaded before the call, its register used after it), the variable was assigned in the argument: `GetWaveHeightAt(x = update[j].x, z = update[j].z)` then `dx = x - playerX;` (UpdateDeformableObjVertHeights' last loop, 14 to 2 wrong lines with its declaration order, where `x = update[j].x;` before the call folded the start and kept `orig` in a copy).
  `OSSetArenaLo(arenaLo = arenaHi);` in wrMain.c, from the SDK's demo code, is the same spelling.
  The other way round, a start folded in the original where ours has the `mulli` is a first use outside a call: the element read into a local before the call (DrawAnimalModel, below).
- **A start `li rZ, 0; mulli rP, rZ, size` on a zero of its own, not the counter's, while another array of the same loop starts from the counter: the index is `base + i`, with `base = 0;` assigned before the loop.**
  The reads of `base` are in a deeper loop than its assignment, so they are never propagated: `base` stays a variable that holds 0, the IR strength reduction steps `(base + i) * size` from a start that the back end can't fold, and the same index used in an inner loop is computed again in each pass of the outer loop (`extsh; mulli` before the inner loop) instead of sharing that step.
  Seen here: `s16 base; base = 0;` before the bone loop, with `PSMTXConcat(..., JetSkiPartModelViewMtxsPerWindow[0][base + i])` and `JetSkiPartNrmMtxsPerWindow[0][base + i][j][k] = JetSkiPartModelViewMtxsPerWindow[0][base + i][j][k];`, matched UpdateMenuJetSki (68 wrong lines to 0 with symbol names masked), whose race sibling UpdateJetSkiLodsAndViewMatrices indexes the same arrays with `base + j`; an `s32 base` gave 191.
- **The start of a strength-reduced pointer as `mulli rP, rZ, size` on a zero that was just stored to a global (`li r0, 0; sth r0, Count`) is a counter started in a chained assignment with that global.**
  Seen here: `for (i = NumProgressGates = 0; i < NumBuoys; ...)` gave the original's `mulli r3, r0, 0x168` for `&TrackBuoyArray[i]`, where `NumProgressGates = 0;` before `for (i = 0; ...)` folded it away (BuildProgressGates).
  `i = NumProgressGates = 0` assigns the value of an assignment, which copy propagation doesn't take as a constant.
  `j = 0` before the outer loop and again at the end of its body had also given the clone, but hoisted the `li` (InitCourseNST).
- **The start of a strength-reduced offset as a copy of the counter (`li rI, 0; addi rO, rI, 0`) where ours shifts it (`li rI, 0; slwi rO, rI, 2`): the element read into a local before the call, not written as the call argument.**
  The IR optimizer's strength reduction starts the offset at `(long)i << 2`; with the local, its copy propagation folds the `i = 0` into it, and the back end's value numbering turns that `li 0` into the copy of the counter.
  Seen here: `part = (GeomStruct*)scene->objectPtrArray[i]; DrawAnimalPart(part);` in DrawAnimalModel's second loop; DrawAnimal in wrAnimal.c has the same shape with the global `ObjectPointer`.
  With a counter that starts above 0, the folded start is the constant itself (`li r25, 6; mulli r26, r25, 0x24; li r27, 0x18`): `track = anim->tracks[i]; JetSkiLocalToWorldForAnimation(jetSki, &track->frames[12], &slot->bones[i]);` (BuildHoldOnPose).
- **Not solved: the start as a copy of the counter (`li rJ, 0; addi rO, rJ, 0`) where ours loads 0 (`li rO, 0`).**
  In our source it happens to the counter's later loops but not to its first one.
  Seen here: in the inner sub-mesh loops of the jetski draw functions (DrawJetSkiLod0Menu and 12 others, 1 wrong line each), the permuter matched DrawJetSkiLod0Reward only by giving `j` a use before the loop (`j = GX_PNMTX0` passed as an argument), which is not source.
  The other way round, the original's `li` where ours copies the counter, is a counter in its first live range, so give the loops before it other variables: InitCourseNST's texture-name block with its own `s32 i; s32 j;`, and its object sort with its own counter, gave the later loops the original's `li`.
  Not solved in UpdateJetSkiSprayParticles' loop over the windows.
- **Not solved: the start of a loop value `xs[port] + i * 20` as `mulli` on the counter's `li 0`, where the original starts it with the plain load of `xs[port]`.**
  Every use of it is in a call's arguments, so the original's first use was not (the first rule): in DrawMultiplayerCustomColorSwatches, an `x` assigned before the first call gives the start but keeps a copy into `x`; its `TODO` lists what was tried.
- **Not solved: the `mulli` start of a loop whose body starts with an `if` that the original keeps without its body (DrawTumblingParticles).**
  The original read `particles[i]` first in `MTXRotRad`'s argument, so our stand-in body `p = &particles[i];` can't be what it had; its `TODO` has the details.
