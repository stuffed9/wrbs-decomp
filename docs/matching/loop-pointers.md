# Loop pointers

Strength reduction and induction variables: a table indexed or walked with a pointer, the start and order of the pointer steps, loads that a pointer keeps inside the loop.
Split from [loops.md](loops.md), which has unrolling, guards and counter types.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

- **Loads through a pointer are never hoisted out of a loop.**
  `move_instructions_to_preheader` (`CodeMotion.c`) skips instructions with `fIsPtrOp`, so `lha rX, off(rP)` staying inside a loop that has no stores means `rP` is a real pointer.
  `Array[i].field` with an index is hoisted.
  Seen here: `letter = &CreditsLetters[i];` at the top of the loop body, and the same for the inner loops, also fixed the compare's load order and the frame (CreditsStateUpdate).
  The other way round: `lfs` of a pointer parameter's fields before the loop, used in the loop, are locals read before it: `f32 x = probe->pos.x;` (and `y`, `z`) above the loop fixed CollideProbeWithBreakableSpheres (with the pointer loop below, 20 structural lines to 4), CollideProbeWithAnimalSpheres (121 to 99) and CollideProbeWithCourseOutBuoys (131 to 114).
  The reverse: fields loaded before a loop and reloaded in each iteration from the same address register, where ours keeps the first loads, were read as `Array[idx].x` at every use; a pointer local (`buoy->initPosition.x` before and in the loop) let MWCC reuse the loads (UpdateBirdAnimal, 291 asm lines to 231 with `LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.x` in the loops and before them).
- **`addi rT, rEnd, size; subf rT, rBase, rT; divwu rT, rT, size; cmplw rEnd, rBase; mtctr rT` before a loop is a pointer that walks an array backwards**: `for (p = &Array[n - 1]; p >= Array; p--)`, not `for (i = n - 1; i >= 0; i--)` with `p = &Array[i]` (that gives `subic.` and an `addi; mtctr` on the count).
  Seen here: CollideProbeWithBreakableSpheres.
  With the index still needed in the body, step both: `j = last; for (p = &hullPoints[j]; p >= hullPoints; p--, j--)` (CollideHullWithWorldOBBs).
- **The index type changes strength reduction** (SMS): `array[i]` in a loop normally becomes a pointer that advances by `sizeof` (`addi`), even with `-opt nostrength`.
  A `u16` index adds a `clrlwi` that breaks it, and the `mulli` stays in the loop.
  Seen here: `prev = &grid[z * 64]` at the top of an outer loop became a pointer that advances by 0x100, while `&grid[z << 6]` kept the original's byte-offset counter and `add rP, rBase, rOff; addi rP, rP, 0xc0` (UpdateOceanRippleSim, about 75 wrong lines).
- **`addi rN, rN, 1; extsh rT, rN; mulli rT, rT, size; add rP, rBase, rT` in a loop, where ours steps a pointer, is a pre-increment in the index**: `def = &defs[++n];` at the end of the body.
  `n++; def = &defs[n];` is strength-reduced to `addi rP, rP, size`, and so is `def = defs + n`, a `for` step, or `n = n + 1`; `&defs[n + 1]` before `n++` is close but not right.
  Seen here: LoadRaceBuoysFromBuiltinTables, 137 wrong lines to 0 (three copies of the loop).
- **`subi rJ, rI, 0x20; slwi rJ, rJ, 3; add rP, rBase, rJ` recomputed in a loop over an unsigned `i` is a signed index local `j = i - 32;`, not `Array[i - 32]`.**
  With `u32 i`, `Array[i - 32]` is strength-reduced to a stepped pointer; an `s32 j` is not.
  The `subi` lands where `j` is assigned, so it can sit before an `if` that the rest of the address follows.
  Seen here: `j = i - 32;` at the top of each loop, then `JsrtplusAramFiles[j]` (CopyJsrgeousToARAM, 94 wrong lines to 4, then 0 with `j` declared last).
- **An offset stepped by `addi rO, rO, 4` from a `slwi rO, rRow, 2` before the inner loop, next to `subf; slwi` recomputed each time, is `Array[rowExpr + x]` and `Array[rowExpr - x]` with the row written inline, not a local.**
  `match_induction_expression` (`IroLoop.c`) reduces `inv + i` only when `inv` is not a register-eligible variable, and never reduces `inv - i`.
  Seen here: `WaveBGRippleGrid[centerX + ((centerY - y) << 7) + x]` in the stores gave the original's two stepped offsets; `row0 = centerX + ((centerY - y) << 7);` before the loop reduced none of the four (WaveBGUpdateLoadingScreen, 170 wrong lines to 150).
  The `row0` and `row1` declarations left unused made the frame 8 bytes too big until they were deleted.
  Storing in another order, `x + row0`, chained assignments or `if` instead of `continue` did not change it.
- **A strength-reduced pointer that steps in the register of the array's base (`lwz r3, off(r3); addi r3, r3, 0x10` before the loop, `addi r3, r3, 8` in it) is `base[i]` with a base local, not a pointer stepped with `p++`.**
  Seen here: `frames = p->header->frames; for (i = 0; i < n; i++) { u32 size = frames[i].size; ...}` matched, where `frame++` in the `for` (in either order with `i++`) put the pointer in `r4` (MTHPCalcNeedMemory, 20 wrong lines to 0; MTHPSetBuffer, 52 to 11).
  The same as the row pointer in [regalloc-case-log.md](regalloc-case-log.md#pointer-locals-vs-indexing).
  When only registers differ, the sign is the pointer's register among the compiler's temps (the other strength-reduced steps) instead of with the named locals: the stepped pointer is a named local, the reduced `&base[j]` a temp.
  Seen here: `vtx = RetireSplashVerts[f & 1][i]; for (j = 0; j < 4; j++) { vtx[j].x = ...` matched UpdateRetireSplashParticles (46 wrong lines in `try_variants.py` to 0), where `vtx++` in the `for` coloured `vtx` below the counters; the base local then also took the 4-byte slot that a `u8 _[4]` had filled, so it is declared above `Vec v`.
- **A range per player with its end in its own register (`add rS, rS, n; add rE, rE, n` after the inner loop, `mr rE, n` before the outer one) is `start` and `end` locals stepped by `n`, with `particles[i]` indexed in the inner loop.**
  Seen here: `start = 0; end = perPlayer; for (player ...) { for (i = start; i < end; i++) { particles[i]... } start += perPlayer; end += perPlayer; }` matched RespawnRainParticles (19 wrong lines to 0), MoveRainParticles (175 to 0) and the two snow functions.
  The `mulli rP, start, 0x28` stays in the outer loop because the inner loop's pointer is a new induction variable of `particles[i]`.
  `perPlayer * player` bounds compute the end from the start in the loop, and `p = &particles[i]; ... p++` gives other registers.
  `s32` bounds against a `u32 i` (`cmplw`) mattered in MoveRainParticles: `u32` bounds scored 191 against 136 at that point.
- **`mr rP, rBase` before a loop is `Base[i]` with a local base.**
  Seen here: indexing `particles[i]`, `positions[i]` and `colors[i]` gave the original's copies, and pointer locals did not (wrParticleTypes: UpdatePSFireworks, InitSplashParticles).
- **A table with no `slwi`/`add` of the index, next to one that has them in the same loop, is walked with a pointer.**
  Seen here: `GXPosMtxIds[i]` has the `slwi`/`add`, and `SunFlareDists` and `SunFlareScales` have only their `addis`/`subi`, which `f32* dist` with `dist++` reproduces, while `SunFlareColors[i]` stays indexed (DrawSunLensFlare, 72 to 62; the registers are not solved).
  The same for byte rows: in a 3×3 blur, `addi rB, rWidth, 1; add rB, rRow, rB` before the inner loop and `addi rB, rB, 1` in it, with the other two rows rebuilt from `x` each time, is `u8* below = &row[width + 1];` stepped with `below++`, next to `&row[x]` and `&row[x - width]`.
  MWCC doesn't strength-reduce any of the three rows by itself, and no spelling of `&row[x + width]` changes that (UpdateZoomWaveform, 108 wrong lines to 99, and it gave the original's saved registers and frame; UpdateSpectrum 147 to 144).
- **A struct pointer that the original builds with `addi` right before the loop, where ours gets `addi r0; mr`, can be `p = &Array[i];` at the top of the body.**
  Seen here: `zone = &WaveZones[i];` instead of `zone = WaveZones; ... zone++` took LinkBreakablesToWaveZones from 53 wrong lines to 2, and gave the original's frame, 8 bytes bigger.
  The same change matched UpdateCourseOutBuoys (5 to 0), PrepareCourseOutBuoys (67 to 0) and CollideHullWithAnimalPrisms (137 to 5, then 0 with an assignment in the `if`), and took BuildTrackBuoyArray from 74 to 2 (its two loops both indexed), CheckPlayerStuntRings from 113 to 60 and UpdateBreakables from 26 to 21 (wrBuoy, wrCollision, counts from `try_variants.py`).
  The 8 bytes it adds to the frame can be a pad you already have: TriggerRivalBumpDodgeMaybe had a `u8 _[8]` above its `Vec`s and the frame came out 8 too big with the change until that pad went, then `jetSki` declared after `rival` fixed an r30/r31 swap (2 wrong lines to 0).
  It is not always the fix: CheckPlayerTurboRings went from 5 to 63 with it, and PrepareBuoys and PrepareBreakables didn't change.
  When one pointer local walks two loops in a row and only the first has the `mr`, change both loops: the stepped `p = Array; ... p++` coalesces in a later live range, so fixing only the first loop moves the `mr` to the second.
  Seen here: CpuCheckNearRampOBB stayed at 10 wrong lines with `obb = &WorldOBBs[i];` alone, and went to 0 with `obb = &AnimalOBBs[i];` in the second loop too.
  It also matched three loops over `Animals` in wrAnimal (PrepareAnimalsForRender 11 to 0, DrawAnimals and DrawAnimalReflections 4 to 0), where it also fixed the order of the two increments.
  In BuildCourseOutBuoyGrid, where the original has the same `addi rP, rBase, 0` and ours `mr`, the change did nothing: the `mr` went away when the grid loops that follow got their bounds right (see "Loop-invariant bounds" in [loops.md](loops.md)).
- **Steps at the bottom of a loop in the order the arrays are first used in the body, a stack array's step first, are all strength-reduced from `Array[i]` with no pointer locals.**
  MWCC steps the pointers it makes itself in the order of their first use; `ctx++, jetSki++` in the `for` puts those two before the ones it makes.
  Seen here: `inView[i] = 0;` then `RaceContexts[i].rank`, `JetSkis[i].position` and `RacerAheadFrames[w][i]`, with no `ctx`/`jetSki` pointers, gave the original's `inView, ctx, jetSki, frames, i` steps (PrepareRacerAheadIndicator, 150 wrong lines to 29, together with a dot product hoisted into a local, worth 4 of them); mixing `RaceContexts[i].rank` with a stepped `ctx->raceFinished` made two pointers into the same array.
- **The start of a strength-reduced pointer as `mulli rP, rZ, size` on a zero that was just stored to a global (`li r0, 0; sth r0, Count`) is a counter started in a chained assignment with that global.**
  Seen here: `for (i = NumProgressGates = 0; i < NumBuoys; ...)` gave the original's `mulli r3, r0, 0x168` for `&TrackBuoyArray[i]`, where `NumProgressGates = 0;` before `for (i = 0; ...)` folded it away (BuildProgressGates, 78 wrong lines to 59 in `try_variants.py`).
- **Not solved: `li rI, 0; mulli rT, rI, size; add rP, rBase, rT` for one array while the other arrays of the same loop start folded (`addi rP, rBase, off`).**
  That `mulli` is the pcode-level strength reduction (`initialize_candidate_register` in `refs/mwcc` `src/optimizer/StrengthReduction.c`): it clones the `mulli` into the preheader when the counter's reaching definition there is not a `li`, so in the original that one array's index was a copy of the counter that coalesced into it later.
  Seen here: in DrawChampionshipResultsVariant, `for (j = i = 0; ...; i++, j++)` with `JetSkis[j]` gives the `mulli` and keeps the `s32` arrays folded (25 masked wrong lines to 23), but the redundant counter is not source; its `TODO` lists what was tried.
- **Two pointer steps before the counter's `addi` are `p++; q++;` at the end of the body, with only `i++` in the `for`.**
  Seen here: `for (i = 0; i < n; i++, dst++, src++)` put the counter first; moving `dst++; src++;` to the end of the body matched (UpdateAnimalPrisms, 2 wrong lines to 0, and UpdateAnimalOBBs).
  The `addi`s of a `for` step come out in the order the step lists them, so `for (...; dst++, src++, j++)` is the same fix without moving them into the body.
- **An `extsh rV, rN` before an inner loop, then `rV` used as is and as the base of `addi rX, rV, k`, stepped by `addi rV, rV, 3`, is an `s16` index of its own that starts from the outer offset**: `for (j = 0, v = n; j < 9; j++, v += 3)` with `GXPosition1x16(v + 3)`, not `n + j * 3` at each use.
  Seen here: DrawJetSkiNozzleJet, 65 wrong lines to 4, with `s16 i, j` (the `extsh` before each compare) and an `s32 numStages` for `GXSetNumTevStages` (a `u8` gave an extra `clrlwi`).
- **A fully unrolled loop whose source pointer steps with `lbzu rX, 2(rP)` in one copy and `addi rP, rP, 2` in another is a pointer parameter stepped at the end of the body**, read as `p[0]` and `p[1]`.
  Seen here: `for (i = 0; i < 8; i += 2) { a[i] = params[0]; a[i + 1] = params[1]; if (a[i] >= 3) a[i] = 2; params += 2; }` matched, where `params[i]`, `*params++` or `params += 2` before the `if` did not, and the first pair written out before a loop from 2 was 29 wrong lines (SetWeatherSoundParams).
- **A fully unrolled loop whose first copy stores to every array from one base (`stwu r0, lo(r3)`, then `0x20(r3)` and `0x40(r3)`), and whose later copies use one base register per array (`addi r4, r3, 0x20; addi r5, r3, 0x40`, a second `stwu r0, 4(r3)`), is one pointer local per array stepped in the `for` header.**
  Seen here: `counter = Ring.frameCounters; idx = Ring.writeIdx; sample = Ring.samples[0]; for (i = 0; i < 8; i++, counter++, idx++, sample += 5) { *counter = 0; *idx = 0; for (j = 0; j < 5; j++) sample[j] = 0.0f; }` matched ResetAvgSpeedRingBuffer (53 wrong lines to 0), where `Ring.frameCounters[i]` gave fixed offsets from one base, `*counter++ = 0` in the body was not unrolled the same way, and an `s16 i` was not unrolled at all.
- **A loop that counts the entries of a terminated list into a global, with the original testing and walking the list in one register, is indexed by that global**: `while (List[Count].x != 0 && ...) Count++;`, not a pointer local that walks the list.
  Seen here: InitCourseCulling matched with both of its counting loops written that way and the `GameKind`/`CourseId` globals read at each use (24 wrong lines to 0); the pointer-walk version kept a copy of the list head.
  rewrite_search found the lead (its best candidate read the list head in the condition, which changes the logic, but scored 2).
- **A counter incremented after the strength-reduced pointer of an inner loop (`addi rP, rP, 1; addi rT, rT, 1; bdnz`), and the outer counter's `li 0` before the others, is a `for` that carries the counter in its step.**
  Seen here: `for (i = 0, total = 0, cleared = 0; i < 8; i++) { for (j = 0; j < n[i]; j++, total++) { if (a[i][j] == 1) cleared++; } }` matched, where `total = 0; cleared = 0;` before the loop and `total++` in the body put both pairs in the other order (MarkTutorialLessonCleared, 4 wrong lines to 0, and the same loop in TutorialCheckSuccessConditionsMaybe_800e5298 and InitTutorial).
- **Two pointers to the same output stepped together in an inner loop, one copied from the other before it (`addi r28, r26, 0` per outer iteration, then `addi r28, r28, 2` and `addi r26, r26, 2`), are `out[count]` with a running count that both loops share**: the outer pointer is the strength-reduced `&out[count]`, the inner one its copy.
  Seen here: `outL[count] = ...; outR[count] = ...; count++;` in AdpDecodeStereo, where `l = outL;` per frame with `*l = ...; l++;` stepped only the copies.
- **`stb rI, 0(rP); addi rP, rP, 1; addi rN, rN, 1` in a conditional fill is `*p++ = i; n++;`, not `a[n++] = i`.**
  Seen here: `p = candidates; ... if (*forecast == table[i].weather) { *p++ = i; n++; }` (PickWeatherVariantPerCourse).
  The compared byte was loaded through an address computed once before the loop (`add r6, r0, rR` after the `lwz` of the global pointer, `lbz 0(r6)` inside), which is a pointer local, `forecast = &lbl_80690AA8[race];`: with `lbl_80690AA8[race]` in the condition, MWCC reloaded the global pointer in the loop because the `u8` stores may alias it.
  With declaration moves from rewrite_search on top, the function went from 60 wrong lines (17 with registers masked) to 51 (7).
- **Pointer advances merge** (SMS): `*p++ = a; *p++ = b;` and `p[0]`/`p[1]` plus `p += 2` all give one `addi`.
- **The start of a strength-reduced offset as a copy of the counter (`li rJ, 0; addi rO, rJ, 0`) where ours loads 0 (`li rO, 0`)** (not solved).
  The copy is what MWCC's `StrengthReduction.c` emits for a counter whose `li 0` reaches the loop, and in our source it happens to the counter's later loops but not to its first one.
  Seen here: in the inner sub-mesh loops of the jetski draw functions (DrawJetSkiLod0Menu and 12 others, 1 wrong line each), the permuter matched DrawJetSkiLod0Reward only by giving `j` a use before the loop (`j = GX_PNMTX0` passed as an argument); using `j` for the first loop fixes `j` and breaks `i`, `j = 0` at the top is dropped, and `i = j = 0` changes nothing.
  Seen here the other way round: the original starts the window offset of an inner loop with `li r26, 0` where ours copies the counter (`li r23, 0; addi r26, r23, 0`), in UpdateJetSkiSprayParticles' loop over the windows; not solved.
  The other way round is a counter in its first live range, so give the loops before it other variables: InitCourseNST's texture-name block with its own `s32 i; s32 j;`, and its object sort with its own counter, gave the later loops the original's `li` (68 masked wrong lines to 58).
- **A strength-reduced pointer started from its counter (`li rJ, 0; slwi rT, rJ, 5; add rP, rBase, rT`) where ours copies the base (`addi rP, rBase, 0`)** (not solved).
  `initialize_candidate_register` in `StrengthReduction.c` clones the computation when the counter's reaching definition is not a `li` in the loop's preheader, and emits the copy when it is.
  Seen here: the name loop of InitCourseNST (`name0 = names0 + j * 0x20;` in a `for (j = 0; ...)` inside another loop); `j = 0` before the outer loop and again at the end of its body gave the clone but hoisted the `li`; its `TODO` lists the rest.
- **The strength-reduced pointer steps at the bottom of a loop come in the order of each array's first use in the body.**
  Seen here: the original steps `sJetSkiViewPosMtx[i]` (`+0x3C0`) before `JetSkiHorizSpeed[i]` (`+4`), and `mtx = sJetSkiViewPosMtx[i][19];` written before `speed = JetSkiHorizSpeed[i];` gave that order (UpdateJetSkiSprayParticles).
- **The step of a second induction variable comes right after the counter's `addi; cmpwi`, before the strength-reduced pointer steps.**
  Seen here: `x = 70; for (i = 0; i < 8; i++) { ...; x += 60; }` and `for (x = 70, i = 0; i < 8; x += 60, i++)` both matched, where `for (i = 0, x = 70; i < 8; i++, x += 60)` put `addi x` after the pointer steps (DrawCharacterSelectIconRowDimmed 2 wrong lines to 0, DrawCharacterSelectIconRow 20 to 0).
- **A step by a constant (`addi rB, rB, 0x21c`) after the strength-reduced pointer steps but before the counter's `addi` is a product of the counter written in the body, not a variable that the `for` steps.**
  Seen here: `if (WakeStep[i] != -1) { base = i * MAX_WAKE_LENGTH * WAKE_WIDTH; ...` matched DrawJetSkiWakes, and `v = i * NUM_NOZZLE_SEGMENTS * 3` in the inner `for`'s init matched DrawJetSkiNozzleJet, where `for (i = 0, base = 0; ...; i++, base += ...)` stepped `base` after `i` in every order of the `for`'s expressions.
  Written before the `if`, the product was stepped before the pointer too: put it at its first use.
  The same holds for a value accumulated with `+=`, and there the symptom is registers: `start = 0; ...; start += 10;` swapped `start` with the hoisted `numBatches - 1`, and `start = i * 10;` after the batch count fixed it (DrawAnimal 22 wrong lines to 0, DrawAnimalModel 8 to 1).
