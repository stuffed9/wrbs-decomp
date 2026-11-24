# Loops

Unrolling and the counter type, strength reduction, constant hoisting, pointer advances.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

- **`s32` counter: an unrolled loop keeps its entry guard.** `for (s32 i = 0; i < 60; i++) tbl[i] = i;` unrolls by 8 and keeps `li rI, 0; cmpwi rI, 60; bge` before the loop, which is what the original has.
  With `int i` the guard is folded away (wrMusic `InitMusicStreamState`, `ShuffleMusicTracks`). Also seen here: the inner `for (k = 2; k <= 13; k++)` of `InitSinTable` kept its `cmpwi 0xd; bgt` guard once `k` was `s32` (13 wrong lines to 0).
  Seen here too: `for (i = 0; i < 24; i++)` over a table of joint index pairs kept `cmpwi 0x18; bge` with `s32 i` and lost it with `int i`, like the original; stepping a `link++` pointer instead unrolled by 6 instead of 8 (InitRiderJointLinks).
  Seen here too: `for (i = 0; i < 30; i++) samples[i] = 0.0f;` came out as 24 stores and a tail loop from 24 with no guard with `int i`, like the original, and kept a `cmpwi 0x1e; bge` guard with `s32 i` (ResetRiderPoseStateMaybe, 17 wrong lines to 0).
  Seen here too: `for (i = 0; i < 10; i++) { a[i] = 1; b[i] = 1; }` unrolled by 8 with no guard and its tail loop came from `int i`; `s32 i` added `cmpwi 0xa; bge` (RecordsSetupCourseListMaybe, 23 wrong lines to 0).
  Seen here too: `for (i = 0; i <= 10; i++) { values[i] = 0.0f; peaked[i] = 0; }` lost its `cmpwi 0xa; bgt` entry guard with `int i`, like the original (EnterInitialMenu, 29 wrong lines to 11, the rest are `.data` offsets; SwitchToNextMenu has the same loop).
- **A chained init makes the loop's start unknown.**
  `li rJ, 0; mulli rP, rJ, 0x14; subfic rC, rJ, 0xd2; cmpwi rJ, 0xd2; mtctr rC; ...; bge`, with no unrolling and a guard kept, is `for (j = total = ready = 0; ...)` (CreditsStateUpdate).
  Seen here: the outer loop's `li; mulli; ...; b cond` came from `for (i = active = 0; ...)`, while `i = 0, active = 0` and separate statements fold the guard.
  Seen here too: a count of `state[i] == 2` over 4 entries came out fully unrolled from `ready = 0; for (i = 0; i < 4; i++)`, and as the original's `li r6, 0; subfic; cmpwi r6, 4; mtctr; bge` ctr loop from `for (i = ready = 0; i < 4; i++)` (MultiplayerCharacterSelectWaitReady, 43 wrong lines to 0).
  The cause is in `detect_counting_loop` (`LoopDetection.c`): the counter's definition is a copy, not a `li`, so it becomes an `isUnknownCountingLoop`.
  A second loop in the same function with a plain `j = 0` was unrolled as usual.
  Seen here: a count loop after another loop, `pending = 0; for (i = 0; i < 8; i++)`, was unrolled 8 times, and `for (i = pending = 0; ...)` gave the original's `subfic; cmpwi; mtctr; bge` (PollAsyncTexPaletteLoadsMaybe_80011350, 77 wrong lines to 0).
  The same in GetWakeHeightAt: `li r9, 0; mulli r5, r9, 0x34` is `for (i = height = 0, left = NumWakes; ...)`.
  The kept loop also changed the pooling: the function addressed its `.bss` from the pool base only with the chained init.
  The order of the chain matters: in a sum loop, `for (row = size = 0; row < dim; row++) size += ...` gave the original's back-end unroll (`li r6, 0; slwi r0, r6, 3; cmpw r6, rN; ...; srwi. r0, rN, 3; mtctr`), while `size = row = 0` and a separate `size = 0;` were unrolled by the front end (`cmpwi rN, 8; ble`).
  Seen here: wavePatchCreateDL, 236 wrong lines to 0 (try_variants scale).
  Seen here: the original's `li rI, 0; slwi r0, rI, 2; ...; b cond` with one `x` induction variable from 0, and `addi rT, rX, 140` at each use, is `for (i = x = 0; i < 8; i++, x += 25)` with `x + 140` in the body; `i * 25 + 140` gave one induction variable per constant and no `b cond` (DrawChampionshipRaceEndClassificationHUD, 301 wrong lines to 49).
  Seen here too, with no chained init: `li rI, 0; slwi r0, rI, 1` for `&Frames[window][i]` came back once a `scale = Table[Frames[window][i]];` local was replaced by the expression in both arguments (DrawRetireHUD, 3 wrong lines to 0).
- **Loads through a pointer are never hoisted out of a loop.**
  `move_instructions_to_preheader` (`CodeMotion.c`) skips instructions with `fIsPtrOp`, so `lha rX, off(rP)` staying inside a loop that has no stores means `rP` is a real pointer.
  `Array[i].field` with an index is hoisted.
  Seen here: `letter = &CreditsLetters[i];` at the top of the loop body, and the same for the inner loops, also fixed the compare's load order and the frame (CreditsStateUpdate).
  The other way round: `lfs` of a pointer parameter's fields before the loop, used in the loop, are locals read before it: `f32 x = probe->pos.x;` (and `y`, `z`) above the loop fixed CollideProbeWithBreakableSpheres (with the pointer loop below, 20 structural lines to 4), CollideProbeWithAnimalSpheres (121 to 99) and CollideProbeWithCourseOutBuoys (131 to 114).
- **`addi rT, rEnd, size; subf rT, rBase, rT; divwu rT, rT, size; cmplw rEnd, rBase; mtctr rT` before a loop is a pointer that walks an array backwards**: `for (p = &Array[n - 1]; p >= Array; p--)`, not `for (i = n - 1; i >= 0; i--)` with `p = &Array[i]` (that gives `subic.` and an `addi; mtctr` on the count).
  Seen here: CollideProbeWithBreakableSpheres.
  Seen here too, with the index still needed in the body: a `cmplw rP, rBase; bge` at the loop end with a separate `subi rJ, rJ, 1` came from `j = last; for (p = &hullPoints[j]; p >= hullPoints; p--, j--)`, where `for (j = last; j >= 0; j--)` with `p = &hullPoints[j]` gave `cmpwi rJ, 0` and an `addi` in the body (CollideHullWithWorldOBBs, 243 to 237).
- **A float division of the outer counter before the inner loop starts (`fdivs` right before a call like `GXBegin`) is a local set per row: MWCC does not hoist it out of an inner loop that has calls or volatile stores.**
  Seen here: `t0 = (f32)y / 6144.0f; t1 = (f32)y1 / 6144.0f;` above `GXBegin`, used by the two vertices of each column, gave the original's two `fdivs` per row; `(f32)y / 6144.0f` written in the column loop was divided again at each vertex (WaveBGDrawVariantA, WaveBGDrawVariantB).
  The same locals did not help WaveBG_DrawWaterMeshMaybe (410 to 412 by `try_variants.py`), whose original divides per vertex.
- **An outer counter's int-to-float conversion inside an unrolled inner loop (only its `xoris` before the loop), then an `fmuls` by a power-of-two reciprocal, is a division by a power of two written in the inner loop.**
  MWCC turns `j / 16.0f` into `* 0.0625f` after loop-invariant motion, so the conversion stays in the loop; `j * (1.0f / 16)` was hoisted whole, with the `fmuls`, above the inner loop.
  Seen here: `GXTexCoord2f32(i / 15.0f, j / 16.0f)` in the column loop, where the `* (1.0f / 16)` spelling (with or without a `(f32)` cast, either operand order) left 230 lines wrong with registers masked and the division left 44, all of them stack offsets (DrawJetSkiShadow).
- Loops only unroll when the counter is exactly `int` (not `s32`).
  (Not always: `StopAllRumble`'s 4-store loop unrolled with an `s32` counter too.)
  An unrolled loop can still grow the stack frame: 4 stores in a row with a frame 0x10 too big were a `for` loop.
- **An `s16` counter against a constant is fully unrolled too, and costs no frame space where `int` does.**
  Seen here: InitRaceTutorialHudState's small loops (4, 5, 7 and 8 stores, no counter left in the asm) matched with every counter `s16`; with `int j` for the unrolled ones, every instruction matched but the frame was 0x10 too big (and 0x18 with the 4-store loop on `int` too).
  The nesting still shows in the registers: InitRaceHudState's `for (j < 4) for (i < 4) Notifications[j][i].kind = 0;` matched, with the outer counter in a `li rX, 0` of its own, while the same loop with `i` outside and `j` inside copied the counter from another zero register (`addi r12, r7, 0`) and grew the frame by 8.
- A signed counter against an unsigned bound (`int i < u32 n`) gives a shorter unrolled body than a `u32` counter (SMS).
- **An `s16` counter against an `s16` bound is not a counting loop**: `for (s16 i = 0; i < NumHumanPlayers; i++)` compares with `extsh` each time, and `s32 i` gives `mtctr` and `bdnz`.
  Seen here: `UpdateAudio`.
- **The index type changes strength reduction** (SMS): `array[i]` in a loop normally becomes a pointer that advances by `sizeof` (`addi`), even with `-opt nostrength`.
  A `u16` index adds a `clrlwi` that breaks it, and the `mulli` stays in the loop.
  Seen here: `prev = &grid[z * 64]` at the top of an outer loop became a pointer that advances by 0x100, while `&grid[z << 6]` kept the original's byte-offset counter and `add rP, rBase, rOff; addi rP, rP, 0xc0` (UpdateOceanRippleSim, about 75 wrong lines).
- **An offset stepped by `addi rO, rO, 4` from a `slwi rO, rRow, 2` before the inner loop, next to `subf; slwi` recomputed each time, is `Array[rowExpr + x]` and `Array[rowExpr - x]` with the row written inline, not a local.**
  `match_induction_expression` (`IroLoop.c`) reduces `inv + i` only when `inv` is not a register-eligible variable, and never reduces `inv - i`.
  Seen here: `WaveBGRippleGrid[centerX + ((centerY - y) << 7) + x]` in the stores gave the original's two stepped offsets; `row0 = centerX + ((centerY - y) << 7);` before the loop reduced none of the four (WaveBGUpdateLoadingScreen, 170 wrong lines to 150).
  The `row0` and `row1` declarations left unused made the frame 8 bytes too big until they were deleted.
  Storing in another order, `x + row0`, chained assignments or `if` instead of `continue` did not change it.
- **A short unrolled loop with one base register per accessed field (`addi r4, r3, 0x16c; addi r5, r3, 0x174; addi r6, r3, 0x168`) and offsets `0`, `8`, `0x10` from each is a constant loop with a 16-bit or 8-bit counter.**
  With an `s32` counter, MWCC unrolled the same loop into fixed offsets from one base.
  Seen here: `for (i = 0; i < 3; i++) { v[i + 1].length = v[i].length; v[i + 1].addr = ...; }` with `s16 i` took SplitPlayer1JsrtplusVariants from 40 wrong lines to 12 (`u16`, `u8` and `s8` gave the same; `s32` and `u32` gave 40).
- **Constant hoisting** (SMS): MWCC hoists float constant loads out of loops.
  If the target hoists one and we don't, the loop body or an inline in it is different; don't try to move the load.
- **Loop-invariant bounds computed once per outer iteration, as `x + w` first and then `x - r` and `(x + w) + r`, are locals widened in place.**
  Seen here: `minX = AllCourseOutBuoysMinX + cellW * i; maxX = minX + cellW; minX -= CourseOutBuoyRadius; maxX += CourseOutBuoyRadius;` matched the original's order, where `cellX - R` and `cellX + cellW + R` written in the inner loop's condition were hoisted to the middle loop and computed as `R + (x + w)`, and named `minX = cellX - R; maxX = cellX + cellW + R;` got the operands in another order (BuildCourseOutBuoyGrid, 84 to 54 by `try_variants.py`).
- **A struct copied into a stack temp once before a loop, then from the temp in the loop, is a loop-invariant struct read written inside the loop.**
  MWCC hoists the source of `a[i] = table[sel];` into a temp of the struct's size, with the loop's pointer setup scheduled before the copy.
  Seen here: `CurrentShots[i] = lbl_80254870[ReplayCameraSelection];` in the loop matched, where a named `CameraShot shot` copied before the loop put the setup after the copy and added a second 0xD0 slot (RecordOrPlaybackReplayInput, 93 wrong lines to 0 with `if (++n >= count)`).
- **Two copies of an inner loop behind one `if`, with `beq copy2; b copy1` and a dead `b` after the first copy, are one loop with the `if` inside**: MWCC unswitches it, and hoists the invariants (and the `x = 0`) above the `if`.
  An expression of the outer counter that the original keeps inside the inner loop, like `srawi rT, rDy, 2` next to a global load, was a local of the inner loop (`s16 dy = y + 120;` after `s16 dx = x + 147;`), not of the outer one.
  Seen here: `for (x...) { if (restore) { d = s... } else { s = d... } }` with `dy` moved into the inner loop and a `u8* save = lbl_803997A0;` base local took SaveOrRestoreStrongwaterKeepOverlayTexPatch from 137 wrong lines to 1 (the frame); `dy` moved inward in ApplyStrongwaterKeepOverlayTexPatch took it from 46 to 35.
  The same with a ternary value: `li rV, 0` before one copy and `li rV, -1` before the other, each with its own `extsh; cmpwi 4` loop that isn't unrolled, is one loop that assigns `cond ? 0 : -1`.
  Seen here: `for (j = 0; j < 4; j++) animal->visibilityPerPlayer[j] = lbl_806913E0 >= i + 1 ? 0 : -1;` (InitTutDolphinAnimal, 57 wrong lines to 15), where two loops behind an `if` were fully unrolled into four `sth` each.
- **A range per player is `n * player`, not a running `first`.**
  Seen here: `first` is `li 0; add first, first, n` and `mulli rP, first, 0x28` stays inside the outer loop (RespawnRainParticles).
  With a source variable `first += n`, MWCC strength-reduces the `mulli` too and hoists `n * 0x28`.
  `for (i = n * player, p = &particles[i]; ...)` keeps the `mulli` in the loop.
- **`mr rP, rBase` before a loop is `Base[i]` with a local base.**
  Seen here: indexing `particles[i]`, `positions[i]` and `colors[i]` gave the original's copies, and pointer locals did not (wrParticleTypes: UpdatePSFireworks, InitSplashParticles).
- **A table with no `slwi`/`add` of the index, next to one that has them in the same loop, is walked with a pointer.**
  Seen here: `GXPosMtxIds[i]` has the `slwi`/`add`, and `SunFlareDists` and `SunFlareScales` have only their `addis`/`subi`, which `f32* dist` with `dist++` reproduces, while `SunFlareColors[i]` stays indexed (DrawSunLensFlare, 72 to 62; the registers are not solved).
- **A constant loop that is not unrolled, with its other induction variables stepped by `addi` at the end of the body (`extsh rK; cmpwi rK, 9; blt` at the bottom), has those steps in the `for` header.**
  Seen here: `for (k = 0; k < WAKE_WIDTH; k++, a++, b++)` with `s16 k` matched the original's loop of six `sth`, where the same `a++; b++` written in the body was unrolled by 8 with any counter type (DrawJetSkiWakes, 124 to 49 by `try_variants.py`).
- **Two unrolled shapes tell you which pass unrolled.**
  Seen here: `cmpwi rN, 8; ble; ...; srwi r0, rC, 3` is the front-end unroller (`IRO_LoopUnroller`), which gives a factor of 8 and a guard, while `srwi. r0, rN, 2; mtctr; beq` is the back-end `unroll_ctr_loop`.
  The front-end refuses loops of more than 100 IR nodes (`is_loop_unrollable`), so the back-end shape can mean a bigger source body, like an inline with locals, or a macro with more operators: writing `RGB565` with masks before the shifts changed the factor of a fill loop from 8 to 4 (wrAudioVisualizer).
  Seen here: a 129-iteration coupling loop whose body called an `inline` with two shift parameters came out of the back end unrolled by 3 (129 = 3 * 43, no guard), where the original has the front-end factor 8 with its guard; the same body as a macro with block-scoped temps gave the front-end shape (UpdateJetSkiWake: 928 instructions to the original's 1221).
  The parameter copies of the inline are enough to pass the node limit: with constant shifts the same inline was unrolled by the front end (UpdateOceanRippleSim).
  Seen here too: a copy loop indexed as `orig[j].x = src[j].x; ... sumX += src[j].x;` came out with the back-end factor 4 like the original, where the same body with pointer locals (`o->x = src->x; ... o++;`) was unrolled by 8 (InitDeformableObjects, 292 wrong lines to 68).
  Seen here: `for (i = 0, js = JetSkis; i < NumHumanPlayers; i++, js++) js->requestedAnimMaybe = 8;` gave the original's back-end shape (`srwi. r0, rN, 3; mtctr; beq` and stores at `0x1088`, `0x2224`... from one stepped pointer), where `JetSkis[i].requestedAnimMaybe = 8` with an `s32`, `int`, `s16` or a second counter was unrolled by the front end (PickFinishOrRetireAnimMaybe, 539 wrong lines to 331).
  The limit is `copts.fd1`, 100 IR nodes by default (`refs/mwcc` `is_loop_unrollable`), and a local assigned in the body adds nodes without changing the code.
  Seen here: WaveBGUpdateLoadingScreen's 126- and 512-iteration loops are back-end ctr loops unrolled by 3 and 2 in the original; both were front-end unrolled by 8 from one-expression bodies.
  `angle = ...; height = 512.0f * (amp * SinTable[angle & 0xFFF]); cell->height = height;` gave the original's first loop (754 wrong lines to 318; with `angle` alone it stayed at 754), and `x = (s32)(w * sin); y = (s32)(h * cos); index = cx + ((cy + y) << 7) + x;` the second (1108 to 754).
  `#pragma opt_unroll_loops off` gave the same shape before that, but WaveBGSimulateRippleGrid in the same file has front-end unrolled loops, so it is not the fix.
  A `while` loop compiled the same as the `for`, and a `do`/`while` was neither unrolled nor turned into a ctr loop; `int`, `s16` and `u32` counters didn't change the shape either.
- **A constant loop with a call in its body that counts down (`li rN, 3` ... `subic. rN, rN, 1; bne`) is `do { ... } while (--n != 0);`.**
  Seen here: `for (iter = 0; iter < 3; iter++)` and `for (iter = 3; iter != 0; iter--)` both counted up (`addi; cmpwi; blt`), with the counter unused in the body; `iter = 3; do { ... } while (--iter != 0);` gave the original's loop (BuildPoseFromAnimWithArmIK).
  Without a call the same `for` becomes `mtctr`/`bdnz` (BuildRegularPose).
- **The back-end shape with `addic. rN, rK, n; ...; srwi. r0, rN, 2; mtctr` and a remainder loop after `andi. rN, rN, 3` is a down-counting `while (n--)`.**
  Seen here: `u32 n = 128 * 128 * 2; while (n--) { *pd++ = ...; }` took BlendTexObjData from 113 wrong lines to a register rotation, which the declaration order then fixed (0); `for (i = 0; i < 0x8000; i++)` was unrolled by 8 by the front end, with an `s32`, `int` or `u32` counter.
  `for (i = 0x8000; i != 0; i--)` gives the same as the `while`.
- **A struct pointer that the original builds with `addi` right before the loop, where ours gets `addi r0; mr`, can be `p = &Array[i];` at the top of the body.**
  Seen here: `zone = &WaveZones[i];` instead of `zone = WaveZones; ... zone++` took LinkBreakablesToWaveZones from 53 wrong lines to 2, and gave the original's frame, 8 bytes bigger.
  The same change matched UpdateCourseOutBuoys (5 to 0), PrepareCourseOutBuoys (67 to 0) and CollideHullWithAnimalPrisms (137 to 5, then 0 with an assignment in the `if`), and took BuildTrackBuoyArray from 74 to 2 (its two loops both indexed), CheckPlayerStuntRings from 113 to 60 and UpdateBreakables from 26 to 21 (wrBuoy, wrCollision, counts from `try_variants.py`).
  It is not always the fix: CheckPlayerTurboRings went from 5 to 63 with it, and PrepareBuoys and PrepareBreakables didn't change.
  It also matched three loops over `Animals` in wrAnimal (PrepareAnimalsForRender 11 to 0, DrawAnimals and DrawAnimalReflections 4 to 0), where it also fixed the order of the two increments.
  Seen here too: `b = &BreakableArray[i];` in InitBreakables (wrSetCourse, 120 wrong lines to 107, and the pointer step was 40 lines worse once the rest matched).
  Seen here too: `jetSki = &JetSkis[i];` at the top of the body gave the original's `addi r30, r3, JetSkis@l`, where `jetSki = JetSkis;` before the loop and `jetSki++` gave `addi r0; mr r29, r0` (LoadRiderAnimsFromARAM, 23 to 0 by try_variants).
  In BuildCourseOutBuoyGrid, where the original has the same `addi rP, rBase, 0` and ours `mr`, the change did nothing: the `mr` went away when the grid loops that follow got their bounds right (see "Loop-invariant bounds" above).
  In BuildProgressGates the original's `mulli r3, r0, 0x168` multiplies the `0` of the counter, which is what the start of a strength-reduced `&TrackBuoyArray[i]` looks like.
- **Two pointer steps before the counter's `addi` are `p++; q++;` at the end of the body, with only `i++` in the `for`.**
  Seen here: `for (i = 0; i < n; i++, dst++, src++)` put the counter first; moving `dst++; src++;` to the end of the body matched (UpdateAnimalPrisms, 2 wrong lines to 0, and UpdateAnimalOBBs).
  The `addi`s of a `for` step come out in the order the step lists them, so `for (...; dst++, src++, j++)` is the same fix without moving them into the body.
  Seen here: UpdateBreakables (3 wrong lines to 1), IsCullCellInFrustum (`plane++, i++`, 8 to 6) and UpdateWavePatches (`patch++, i++`, 7 to 5).
- **An `extsh rV, rN` before an inner loop, then `rV` used as is and as the base of `addi rX, rV, k`, stepped by `addi rV, rV, 3`, is an `s16` index of its own that starts from the outer offset**: `for (j = 0, v = n; j < 9; j++, v += 3)` with `GXPosition1x16(v + 3)`, not `n + j * 3` at each use.
  Seen here: DrawJetSkiNozzleJet, 65 wrong lines to 4, with `s16 i, j` (the `extsh` before each compare) and an `s32 numStages` for `GXSetNumTevStages` (a `u8` gave an extra `clrlwi`).
- **A fully unrolled loop whose source pointer steps with `lbzu rX, 2(rP)` in one copy and `addi rP, rP, 2` in another is a pointer parameter stepped at the end of the body**, read as `p[0]` and `p[1]`.
  Seen here: `for (i = 0; i < 8; i += 2) { a[i] = params[0]; a[i + 1] = params[1]; if (a[i] >= 3) a[i] = 2; params += 2; }` matched, where `params[i]`, `*params++` or `params += 2` before the `if` did not, and the first pair written out before a loop from 2 was 29 wrong lines (SetWeatherSoundParams).
- **A loop that counts the entries of a terminated list into a global, with the original testing and walking the list in one register, is indexed by that global**: `while (List[Count].x != 0 && ...) Count++;`, not a pointer local that walks the list.
  Seen here: InitCourseCulling matched with both of its counting loops written that way and the `GameKind`/`CourseId` globals read at each use (24 wrong lines to 0); the pointer-walk version kept a copy of the list head.
  rewrite_search found the lead (its best candidate read the list head in the condition, which changes the logic, but scored 2).
- **A counter incremented after the strength-reduced pointer of an inner loop (`addi rP, rP, 1; addi rT, rT, 1; bdnz`), and the outer counter's `li 0` before the others, is a `for` that carries the counter in its step.**
  Seen here: `for (i = 0, total = 0, cleared = 0; i < 8; i++) { for (j = 0; j < n[i]; j++, total++) { if (a[i][j] == 1) cleared++; } }` matched, where `total = 0; cleared = 0;` before the loop and `total++` in the body put both pairs in the other order (MarkTutorialLessonCleared, 4 wrong lines to 0, and the same loop in TutorialCheckSuccessConditionsMaybe_800e5298 and InitTutorial).
- **A loop writing `a[j]` in a stack array keeps it in memory**, reloading after each store; straight-line `a[0]`, `a[1]` is scalarized into registers.
  Seen here: `for (j = 0; j < 3; j++) a[j] += ...` unrolled into `lwz; ...; stw` against fixed `r1` offsets (AudioVisualizerLerpPalette, 136 wrong lines to 0).
  In AudioSettingsComputeSpeakerLevels, clearing `sums` in a `for` loop has the same effect on every later access.
- **A 1-iteration `for (j = 0; j < 1; j++)` also stops the outer loop from being strength-reduced and unrolled**: the index stays `slwi; sthx` (AudioVisualizerRandomGradientPalette, which is the same template as its siblings with one segment).
- **A chained init also keeps `slwi rP, rI, 2` for the base of the first loop.**
  Seen here: `for (i = count = 0; ...)` gave `li rI, 0; slwi rP, rI, 2`, where `count = 0; for (i = 0; ...)` folds the shift (GetSizeOfSetupDLListP).
  Seen here too: `for (i = busy = 0; i < 42; i++) { tile = &lbl_806568B4[i]; ...` gave the original's `li r6, 0; mulli r3, r6, 0x14; subfic r0, r6, 0x2a; cmpwi r6, 0x2a; bge`, with `i` and `busy` sharing `r6`, and `for (row = idx = 0; ...)` the `mulli r3, r27, 0x38; mulli r30, r27, 5` of the row terms (NameEntryUpdate; 1577 to 1552 by try_variants for the first loop).
  Only the left variable of the chain keeps its `li 0`; the right one is folded.
- **A full `for (c = 0; c < 4; c++)` can stay in the code with its tests of a constant.**
  Seen here: `clrlwi. r0, r5, 31` on `li r5, 0`, then `li r5, 1`, and so on, comes from `(c & 1) ? a : b` in a loop that MWCC unrolled completely without propagating `c` (`IsCullCellInFrustum`).
- **`stb rI, 0(rP); addi rP, rP, 1; addi rN, rN, 1` in a conditional fill is `*p++ = i; n++;`, not `a[n++] = i`.**
  Seen here: `p = candidates; ... if (*forecast == table[i].weather) { *p++ = i; n++; }` (PickWeatherVariantPerCourse).
  The compared byte was loaded through an address computed once before the loop (`add r6, r0, rR` after the `lwz` of the global pointer, `lbz 0(r6)` inside), which is a pointer local, `forecast = &lbl_80690AA8[race];`: with `lbl_80690AA8[race]` in the condition, MWCC reloaded the global pointer in the loop because the `u8` stores may alias it.
  With declaration moves from rewrite_search on top, the function went from 60 wrong lines (17 with registers masked) to 51 (7).
- **Pointer advances merge** (SMS): `*p++ = a; *p++ = b;` and `p[0]`/`p[1]` plus `p += 2` all give one `addi`.
- **A statement after the loop body vs in the `for`**: `for (...; i *= 2, half >>= 1)` gives `slwi` before `srawi`, and `half >>= 1;` at the end of the body gives them in the other order (FFTInitBitReverseTable).
- **An `s32` bound keeps the loop guard as a compare of the counter; an `int` bound folds it.**
  Seen here: with `int i` and `s32 numColors`, the unrolled copy loop started with `cmpw rI, rN; bge`, and with `int numColors` it became the original's `cmpwi rN, 0; ble` (SetWeather; the same for the `numVerts` parameter of ComputeOneOverDistToVert).
  The other way around in UpdateStartCountdown: the original's `cmpw rI, rN; bge` before an unrolled byte clear up to the `s32` global `NumCharactersInRace` came from `int i`, while `s32 i` folded it to `cmpwi rN, 0; ble` (4 wrong lines to 0).
- **`subi rE, rC, 1; add rE, rN, rE; cmpw rN, rE; bgt` before an unrolled loop is `for (i = n; i <= n + count - 1; i++)` with `n` and `count` both locals.**
  Seen here: `count = Lessons[screen]; n = count * 2; for (i = n; i <= n + count - 1; i++)` matched UpdateRaceTutorial (120 wrong lines to 0).
  With the array read in the bound the loop was not unrolled, and `i < n * 2` or `i < n + n` lost the `subi`.
  Not solved: the same shape with `n` and `count` equal (`n + n - 1`) in SetupTutorialMenuScreenSprites has two registers swapped.
- **The start of a strength-reduced offset as a copy of the counter (`li rJ, 0; addi rO, rJ, 0`) where ours loads 0 (`li rO, 0`)** (not solved).
  The copy is what MWCC's `StrengthReduction.c` emits for a counter whose `li 0` reaches the loop, and in our source it happens to the counter's later loops but not to its first one.
  Seen here: in the inner sub-mesh loops of the jetski draw functions (DrawJetSkiLod0Menu and 12 others, 1 wrong line each), the permuter matched DrawJetSkiLod0Reward only by giving `j` a use before the loop (`j = GX_PNMTX0` passed as an argument); using `j` for the first loop fixes `j` and breaks `i`, `j = 0` at the top is dropped, and `i = j = 0` changes nothing.
  Seen here the other way round: the original starts the window offset of an inner loop with `li r26, 0` where ours copies the counter (`li r23, 0; addi r26, r23, 0`), in UpdateJetSkiSprayParticles' loop over the windows; not solved.
- **The strength-reduced pointer steps at the bottom of a loop come in the order of each array's first use in the body.**
  Seen here: the original steps `sJetSkiViewPosMtx[i]` (`+0x3C0`) before `JetSkiHorizSpeed[i]` (`+4`), and `mtx = sJetSkiViewPosMtx[i][19];` written before `speed = JetSkiHorizSpeed[i];` gave that order (UpdateJetSkiSprayParticles).
- **The step of a second induction variable comes right after the counter's `addi; cmpwi`, before the strength-reduced pointer steps.**
  Seen here: `x = 70; for (i = 0; i < 8; i++) { ...; x += 60; }` and `for (x = 70, i = 0; i < 8; x += 60, i++)` both matched, where `for (i = 0, x = 70; i < 8; i++, x += 60)` put `addi x` after the pointer steps (DrawCharacterSelectIconRowDimmed 2 wrong lines to 0, DrawCharacterSelectIconRow 20 to 0).
- **A bit mask stepped by `slwi rB, rB, 1` in an unrolled loop (the first iteration an `ori 1`) is a mask variable, not `1 << i`.**
  Seen here: `for (i = 0, bit = 1; i < 4; i++, bit <<= 1) { if (...) mask |= bit; }` matched (ExitMultiplayerCharacterSelectMenu); `1 << i` gave `slw` with a constant per iteration (29 wrong lines), and `bit <<= 1` at the end of the body left 2 lines in another order.
- **`mtctr` and a `cmplwi n, 0` guard before the loop mean the counter is a full-width int, not a `u8`.**
  A `u8 i` compared with a `u32 n` gives `clrlwi; cmplw` at the loop head and no `ctr`.
  The byte stores of `i` (a voice index) come from truncating the int.
  Seen here: `for (i = 0; i < numVoices; ++i)` with `u32 i` (SynthInit 303 wrong lines to 97).
- **A `u8` loop counter that is also a zero register elsewhere** belongs to an inlined helper: the original's `u8 i` of `SynthInitJobQueue` stayed in r14 as the shared 0 of SynthInit.
  Seen here: moving the 32-entry job table clear into `static void SynthInitJobQueue(void) { u8 i; ... }` took SynthInit from 97 to 26 wrong lines (frame 0x88 to 0x80, r30 to r14).
