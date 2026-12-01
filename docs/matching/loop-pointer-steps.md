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

`initialize_candidate_register` in `refs/mwcc` `src/optimizer/StrengthReduction.c` decides how a strength-reduced pointer starts: it clones the computation from the counter (`mulli`, `slwi`) into the preheader when the counter's reaching definition there is not a `li`, and emits a copy of the base (or of the counter) when it is.
The IR optimizer's own strength reduction (`IroLoop.c`) and copy propagation change what reaches it, so the spelling that gives each start is found case by case.

- **A strength-reduced pointer started from its counter (`li rJ, 0; slwi rT, rJ, 5; add rP, rBase, rT`) where ours copies the base (`addi rP, rBase, 0`).**
  Two spellings gave the clone:
  - The address written as a call argument, not assigned to a pointer local: `if (strcmp(names0 + j * 0x20, name1) == 0)` matched the name loop of InitCourseNST, where `name0 = names0 + j * 0x20;` gave the copy; the unused `name0` declaration had to go too, since its slot moved the frame by 8.
  - A counter used by an earlier loop of the same body: in UpdateDeformableObjVertHeights, `j` as the counter of the player loop too, instead of its own `p`, gave the first vertex loop the original's `li r23, 0; mulli r0, r23, 12; add`; its last vertex loop still gets the copy (not solved).
  `j = 0` before the outer loop and again at the end of its body had given the clone but hoisted the `li` (InitCourseNST).
- **The start of a strength-reduced pointer as `mulli rP, rZ, size` on a zero that was just stored to a global (`li r0, 0; sth r0, Count`) is a counter started in a chained assignment with that global.**
  Seen here: `for (i = NumProgressGates = 0; i < NumBuoys; ...)` gave the original's `mulli r3, r0, 0x168` for `&TrackBuoyArray[i]`, where `NumProgressGates = 0;` before `for (i = 0; ...)` folded it away (BuildProgressGates).
- **The start of a strength-reduced offset as a copy of the counter (`li rI, 0; addi rO, rI, 0`) where ours shifts it (`li rI, 0; slwi rO, rI, 2`): the element read into a local before the call, not written as the call argument.**
  The IR optimizer's strength reduction starts the offset at `(long)i << 2`; with the local, its copy propagation folds the `i = 0` into it, and the back end's value numbering turns that `li 0` into the copy of the counter.
  Seen here: `part = (GeomStruct*)scene->objectPtrArray[i]; DrawAnimalPart(part);` in DrawAnimalModel's second loop; DrawAnimal in wrAnimal.c has the same shape with the global `ObjectPointer`.
  With a counter that starts above 0, the folded start is the constant itself (`li r25, 6; mulli r26, r25, 0x24; li r27, 0x18`), and the array still indexed in the call keeps its `mulli` clone.
  Seen here: `track = anim->tracks[i]; JetSkiLocalToWorldForAnimation(jetSki, &track->frames[12], &slot->bones[i]);` in BuildHoldOnPose's `for (i = 6; ...)` loop, where `&anim->tracks[i]->frames[12]` in the call cloned both starts (`mulli` and `slwi`).
- **Not solved: the start as a copy of the counter (`li rJ, 0; addi rO, rJ, 0`) where ours loads 0 (`li rO, 0`).**
  In our source it happens to the counter's later loops but not to its first one.
  Seen here: in the inner sub-mesh loops of the jetski draw functions (DrawJetSkiLod0Menu and 12 others, 1 wrong line each), the permuter matched DrawJetSkiLod0Reward only by giving `j` a use before the loop (`j = GX_PNMTX0` passed as an argument), which is not source.
  The other way round, the original's `li` where ours copies the counter, is a counter in its first live range, so give the loops before it other variables: InitCourseNST's texture-name block with its own `s32 i; s32 j;`, and its object sort with its own counter, gave the later loops the original's `li`.
  Not solved in UpdateJetSkiSprayParticles' loop over the windows.
- **`li rI, 0; mulli rT, rI, size; add rP, rBase, rT` for one array while another of the same loop starts folded (`addi rP, rBase, off`) can be that array indexed at its use, where the other is a pointer local set at the top of the body.**
  Seen here: `QueueVoiceSfx(lbl_8016DD08[JetSkis[i].character], ...)` in a branch gave the original's `mulli` start, next to the folded `ctx = &RaceContexts[i];`, where a `jetSki = &JetSkis[i];` beside `ctx` folded both (UpdateRaceLogic's last loop, 266 wrong lines to 256).
- **Not solved: `li rI, 0; mulli rT, rI, size; add rP, rBase, rT` for one array while the other arrays of the same loop start folded (`addi rP, rBase, off`).**
  In the original that one array's index was a copy of the counter that coalesced into it later.
  Seen here: in DrawChampionshipResultsVariant, `for (j = i = 0; ...; i++, j++)` with `JetSkis[j]` gives the `mulli` and keeps the `s32` arrays folded, but the redundant counter is not source; its `TODO` lists what was tried.
- **Not solved: a loop value `a[k] + i * c` that starts as `mulli rT, rI, c; add` on the counter's `li 0`, where the original starts it with the plain load of `a[k]`, while an `i * 4` offset of the same loop starts at `li 0`.**
  The IR optimizer's strength reduction makes both, and its propagation of `i = 0` reached the first one's start and not the second's (`Found propagation at` in `mwcc_explain.py`'s IR OPTIMIZER section).
  Seen here: in DrawMultiplayerCustomColorSwatches, `x = xs[port] + i * 20;` at the top of the body made the value first and folded its start, but the two steps swapped and the named `x` kept its copy; its `TODO` lists what was tried.
