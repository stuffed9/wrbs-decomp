# Loops

Unrolling and the counter type, entry guards, loop forms (`do`/`while`, `while (n--)`, unswitching), loop-invariant code.
Strength reduction, pointer steps and tables indexed against walked with a pointer are in [loop-pointers.md](loop-pointers.md) and [loop-pointer-steps.md](loop-pointer-steps.md); counters and registers are in [regalloc-case-log-2.md](regalloc-case-log-2.md#loop-counters).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

## Counter types and the entry guard

- **The entry guard of an unrolled loop folds when the counter and the bound have the same type, and stays as a compare when they differ**; a constant bound is an `int`.
  So with a constant bound, `int i` folds the guard and `s32 i` (a `long`) keeps `li rI, 0; cmpwi rI, 60; bge`; with a variable bound, `int i` against an `s32 n` keeps `cmpw rI, rN; bge`, and the same types fold it to `cmpwi rN, 0; ble`.
  Seen here: `s32` kept the guard in InitMusicStreamState, InitSinTable and InitRiderJointLinks, `int` dropped it in ResetRiderPoseStateMaybe, RecordsSetupCourseListMaybe and EnterInitialMenu; for variable bounds, SetWeather (`int numColors`) and UpdateStartCountdown (`int i` against the `s32` global `NumCharactersInRace`, 4 to 0).
- **An unrolled constant loop with no entry guard but a `li rI, 8; cmpwi rI, 16; bgt` between the first two blocks of 8 is two loops: a first one of exactly 8, then the rest with its own guard.**
  The first loop is unrolled whole with no guard, and the second one's guard compares the counter that the first left behind.
  Seen here: `for (i = 0; i < 8; i++)` then `for (i = 8; i <= 16; i++)` with `s32 i` (NewRecordScreenInit, 7 to 0), where one `for (i = 0; i <= 16; i++)` kept the guard at the entry and `int i` folded both; each loop also costs its unrolling temps in the frame.
- **An `s16` counter against a constant is fully unrolled too, and costs no frame space where `int` does** (InitRaceTutorialHudState: every instruction matched with `int`, but the frame was 0x10 too big).
  The nesting still shows: InitRaceHudState's `for (j < 4) for (i < 4)` gives the outer counter a `li rX, 0` of its own, the other nesting copies it (`addi r12, r7, 0`) and grows the frame by 8.
- **A fully unrolled loop's counter keeps a frame slot when it is a variable of its own, even with no use left; when the original's frame is 8 bytes smaller and every other local sits at its offset, the counter is a variable that the function uses elsewhere.**
  Seen here: one `s32 i` for both the save slot index of the earlier states and the `for (i = 0; i < 8; i++)` over `CARDSetIconFormat`, where a separate `slot` and `i` gave the extra slot; `register`, `u32` and every declaration order didn't (VerifyAndRepairCardSaveFile, 5 wrong lines to 0).
- **An `s16` counter against an `s16` bound is not a counting loop**: it compares with `extsh` each time, and `s32 i` gives `mtctr` and `bdnz` (UpdateAudio).
- **A short unrolled loop with one base register per accessed field (`addi r4, r3, 0x16c; addi r5, r3, 0x174`) and offsets `0`, `8`, `0x10` from each has a 16-bit or 8-bit counter**; an `s32` counter gives fixed offsets from one base (SplitPlayer1JsrtplusVariants, `s16 i`, 40 to 12).
  On a local array the element addresses can outlive the loop: `addi r3, r1, 0x28; addi r27, r3, 0x2; addi r26, r3, 0x4` around three `sth` to the array, then `sth r0, 0x0(r27)` and `lha r0, 0x0(r26)` far below, is `for (i = 0; i < 3; i++) visible[i] = 1;` with `s16 i`, and the later 3-element stores are loops too; the statements written out store to `0x2a(r1)` directly (PrepareRedYellowBuoyArrows, 128 wrong lines to 65).
- **`cmpwi rN, 0; mtctr rN; beq` is `for (i = 0; i != n; i++)` or `while (n--)`; `mr. rC, rN; mtctr rC; beq` is `for (i = n; i != 0; i--)`**: the down-counter is a named local set from another named local, a copy outside the coalesce window, and `i < n` gives `ble` for the guard (AudioVisualizerDrawLine, 2 lines a loop).
- **A loop that steps a value and also `x << k` of it, with the shifted step made before the loop (`slwi rA, rC, 14; slwi rB, rS, 14` and two `add`s in the body), uses `x << k` inside the loop**: strength reduction keeps the original counter beside the new one; `c <<= 14; step <<= 14;` before the loop steps only one (AudioVisualizerDrawLine, 90 to 79).
- **The count of a `mtctr` loop holding its register through the loop, with no instruction in the body reading it (temps take a callee-saved register while the count's volatile one stays free), is the variable itself counted down: `while (n--)`.**
  With a counter `i` the count dies at the `mtctr`; with `while (n--)` it stays live beside the loop's values, though its decrement is removed.
  An invariant that reads the count, like Bresenham's `(dx - dy) * 2`, then has to be a named local set before the loop, since `n` changes in it.
  Seen here: `inc = dx * 2; err = inc - dy; inc2 = (dx - dy) * 2; while (dy--) { ... err += inc2; ... }` with `dx, dy, stepX, stepY, c` declared in that order matched AudioVisualizerDrawLine (79 wrong lines to 0), where `for (i = 0; i != dy; i++)` with `(dx - dy) * 2` in the body gave the right instructions and the wrong registers; `inc2` set before `err` gave 57.
- **`mtctr` and a `cmplwi n, 0` guard mean a full-width counter, not a `u8`**: a `u8 i` against a `u32 n` gives `clrlwi; cmplw` at the head and no `ctr`, and the byte stores of `i` come from truncating the int (SynthInit, `u32 i`, 303 to 97).
- **A `u8` loop counter that is also a zero register elsewhere belongs to an inlined helper** (`static void SynthInitJobQueue(void) { u8 i; ... }` in SynthInit, 97 to 26).
- A signed counter against an unsigned bound (`int i < u32 n`) gives a shorter unrolled body than a `u32` counter (SMS).
- **The same value stored to every element of a local array, written out where the original has a `for` loop, gives the right stores with other registers, another schedule and a frame too small.**
  The unrolled loop still costs its counter's slot, and its constant is set up first (`li r7, -1` before the call's arguments), so the loads of the next call's arguments are scheduled above the stores.
  Seen here: `s32 i; s32 lines[8];` then `for (i = 0; i < 8; i++) lines[i] = -1;` matched SaveConfirmPopupDraw (26 to 0), MemCardDraw, DrawSaveSlotSelect and DrawSaveMenuScreen, each of which had a `PAD_STACK(8)`; with `i` declared after the array, the array sat 4 bytes lower.
  4 stores in a row with a frame 0x10 too big were a `for` loop too.
  For a global array the stores and registers are the same, and only the loop's two unrolling temps at the bottom of the frame are missing, so every local sits 8 bytes low: `for (i = 0; i < SAVE_FILE_COUNT; i++) CardSaveFileChecksums[i] = 0;` in place of three stores (CreateCardSaveFile, 51 masked wrong lines to 0 with a `u8 _[0x30]` declared first for the rest of the frame).
- **A copy into a local array written out element by element, where the original has a `for` loop, leaves the array's address unshared and the frame 8 bytes short per copy.**
  With the loop, a later loop over the array keeps one `addi rB, r1, off` and builds its pointers from it (`add rP, rB, r0`, `addi rQ, rB, 0`), where the written-out copy gave a new `addi rX, r1, off` at each use.
  Seen here: `for (i = 0; i < 4; i++) state[i] = MultiplayerCharSelectPlayerState[i];` in each of MultiplayerCharacterSelectUpdate's three copies of its compaction code (part of 196 wrong lines to 0).

## Chained initializers

`rewrite_search.py` tries these as `for_chain_init` (both orders) and `for_chain_split`.

- **A chained init in the `for`, `for (i = count = 0; ...)`, makes the loop's start unknown**: the counter's definition is a copy, not a `li`, so `detect_counting_loop` (`LoopDetection.c`) makes it an unknown counting loop.
  It isn't unrolled, keeps its guard and a `li rI, 0; mulli rP, rI, size` or `slwi rP, rI, 2` for the base (`subfic; cmpwi; mtctr; bge`), where a separate `count = 0;` gives an unrolled loop with the shift folded.
  Seen here: MultiplayerCharacterSelectWaitReady (`for (i = ready = 0; i < 4; i++)`, 43 to 0), PollAsyncTexPaletteLoadsMaybe_80011350 (77 to 0), CreditsStateUpdate, GetWakeHeightAt, GetSizeOfSetupDLListP; the pooling of the function's `.bss` changed with it too.
  Only the left variable of the chain keeps its `li 0`, so the order matters: `for (row = size = 0; ...)` gave wavePatchCreateDL's back-end unroll where `size = row = 0` was unrolled by the front end (236 to 0).
- **One induction variable from 0 with `addi rT, rX, 140` at each use is a second variable stepped in the header**: `for (i = x = 0; i < 8; i++, x += 25)` with `x + 140` in the body, where `i * 25 + 140` gave one induction variable per constant (DrawChampionshipRaceEndClassificationHUD, 301 to 49).

## Which pass unrolled

- **`cmpwi rN, 8; ble; ...; srwi r0, rC, 3` is the front-end unroller (`IRO_LoopUnroller`), factor 8 with a guard; `srwi. r0, rN, 2; mtctr; beq` is the back-end `unroll_ctr_loop`.**
  The front end refuses loops of more than 100 IR nodes (`copts.fd1`, `is_loop_unrollable`), so the back-end shape means a bigger source body: an inline with parameter copies, a macro with more operators, a pointer that steps, or a local assigned in the body (more nodes, the same code).
  Seen here: indexing `orig[j].x = src[j].x` gave the back-end factor 4 where pointer locals gave 8 (InitDeformableObjects, 292 to 68); `js->requestedAnimMaybe = 8` with a stepped `js` gave the back-end shape where `JetSkis[i].field` didn't (PickFinishOrRetireAnimMaybe, 539 to 331); locals for the steps of a one-expression body gave WaveBGUpdateLoadingScreen's back-end loops (754 to 318); `RGB565` with masks before the shifts changed a fill loop from 8 to 4 (wrAudioVisualizer).
  The other way: a body that called an `inline` with two shift parameters went to the back end where the original has factor 8; the same body as a macro with block-scoped temps matched the shape (UpdateJetSkiWake).
- **A constant loop of 3 rows that is not unrolled, with the 3 stores of a row in its body, is two nested loops: only the inner one is unrolled.**
  Seen here: `for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) dst[i][j] = src[i][j];` for the 3x3 part of a matrix, where the 3 stores written out in a row loop were unrolled into 9 (UpdateMenuJetSki, 187 to 68).
- **A constant loop that is not unrolled, with its other induction variables stepped by `addi` at the end of the body, has those steps in the `for` header**: `for (k = 0; k < WAKE_WIDTH; k++, a++, b++)` with `s16 k`, where `a++; b++` in the body was unrolled (DrawJetSkiWakes, 124 to 49).
- **A constant inner loop unrolled by a factor that divides its count, with no guard and no remainder (`li r0, 14; mtctr` for 126 iterations of 9), also has its pointer step in the `for` header.**
  With `cell++` in the body, the count was a register (`li r0, 0x7e; cmpwi r0, 8; ble`) and the loop was unrolled by 8 with a remainder.
  Seen here: `for (x = 0; x < RIPPLE_GRID_W - 2; x++, cell++)` gave the original's factors 9 and 7 in WaveBGSimulateRippleGrid's two damping loops (427 wrong lines to 65).
- **A constant loop with a call in its body that counts down (`li rN, 3` ... `subic. rN, rN, 1; bne`) is `do { ... } while (--n != 0);`**; `for` loops counted up (BuildPoseFromAnimWithArmIK), and without a call the `for` becomes `mtctr`/`bdnz` (BuildRegularPose).
- **The back-end shape with `addic. rN, rK, n` and a remainder loop after `andi. rN, rN, 3` is a down-counting `while (n--)`** (BlendTexObjData, 113 to 0, where `for (i = 0; i < 0x8000; i++)` was unrolled by 8); `for (i = 0x8000; i != 0; i--)` gives the same.
- **A full `for (c = 0; c < 4; c++)` can stay in the code with its tests of a constant**: `clrlwi. r0, r5, 31` on `li r5, 0`, then `li r5, 1`, comes from `(c & 1) ? a : b` in a loop unrolled without propagating `c` (IsCullCellInFrustum).
- **A 1-iteration `for (j = 0; j < 1; j++)` stops the outer loop from being strength-reduced and unrolled** (AudioVisualizerRandomGradientPalette, the same template as its siblings with one segment).
- **A second pointer `addi rB, rA, 8` from a strength-reduced pointer, used with offsets 0 and 4 for the second half of an element, is a 2-iteration loop over the halves that the front end unrolled**: `for (c = 0; c < 2; c++) FFTButterfly(&data[j][c], &data[j + le][c], ...)`, where two calls written out read the second half as `8(rA)`; it also freed two saved registers (FFTStereo, with `FFTComplex data[][2]`).

## Loop-invariant code

- **Constant hoisting** (SMS): MWCC hoists float constant loads out of loops; if the original hoists one and we don't, the loop body or an inline in it is different, so don't try to move the load.
- **Hoisted constants come out in the order code motion visits the loop's blocks, so their order in the prologue (and the order of the spilled ones' stores) follows the shape of the branches that use them.**
  Code motion (`move_instructions_to_preheader` in `CodeMotion.c`) walks the loop's block list, which `compute_loop_block_sets` (`LoopDetection.c`) builds by a backward walk from the loop's end, newest first, so a then-block is visited before the block that its `if` joins into.
  Seen here: in UpdateJetSkiSprayParticles the original loads 3.0f between 0.8f and 0.25f, ours near the end; `t = CLAMP(800.0f * turn, 0.0f, 3.0f);` (a ternary, like the function's other clamps) instead of `if (t < 0.0f) t = 0.0f; else if (t > 3.0f) t = 3.0f;` gave the same body and the original's prologue (116 masked wrong lines to 108).
- **A value computed before a loop can be an expression in a branch of its body: the order of the `.sdata2` literals says where the source first used it.**
  The literals are emitted in the order the source text first uses them, whatever code motion does later, so a literal of a value computed before the loop that comes after the literals of the loop body was written in the body.
  Seen here: UpdateJetSkiSprayParticles's 15.0, 40.0 and 30.0 come after the body's 10.0 in the original, and `t = CLAMP(speed / 15.0f, 1.0f, 1.5f);`, `spread = ...` and `grow = ...` in the spawn branch gave its `.sdata2` order and were still computed before the loop (74 wrong lines with registers and `r1` offsets masked to 72).
  Written in place (a macro), the expression lands in its register with no copy; a local assigned in the branch, read more than once, got a copy in the preheader (`widen`).
- **MWCC doesn't hoist out of an inner loop that has calls or volatile stores**, so a division of the outer counter right before `GXBegin` is a local set per row (`t0 = (f32)y / 6144.0f;`, WaveBGDrawVariantA and B).
- **An outer counter's conversion left inside an unrolled inner loop, then an `fmuls` by a power-of-two reciprocal, is a division written in the inner loop**: MWCC turns `j / 16.0f` into `* 0.0625f` after loop-invariant motion, while `j * (1.0f / 16)` is hoisted whole (DrawJetSkiShadow).
- **A copy of a value made before a nested loop (`addi r7, r27, 0` above the outer loop), used for the inner loop's count and a counter's start while the value itself stays live for a later loop, is an `s16` parameter used directly in the loops**: the conversion of the parameter is hoisted out of the outer loop as a temp, and value numbering makes it a copy of the conversion done at entry.
  Seen here: `i < numBuoys` and `k = numBuoys` with `int i, j, k;` in every loop, in place of `s32 n = numBuoys;` (InitBuoyArray, 58 masked wrong lines to 34); with `s32` counters the copy did not appear (50).
- **A bound `n + n - 1` comes out as `subi rT, rN, 1; add rT, rN, rT`, and `n + (n - 1)`, `n - 1 + n` or `n * 2 - 1` as `add rT, rN, rN; subi rT, rT, 1`**, the reverse of what the parentheses suggest.
  Seen here: `for (i = n; i <= n + n - 1; i++)` in SetupTutorialMenuScreenSprites gives the original's `subi; add` (the other spellings also changed the registers of the loop before it).
- **Loop-invariant bounds computed as `x + w` first and then `x - r` and `(x + w) + r` are locals widened in place**: `minX = ...; maxX = minX + cellW; minX -= R; maxX += R;` (BuildCourseOutBuoyGrid, 84 to 54).
- **A struct copied into a stack temp once before a loop is a loop-invariant struct read written inside the loop**: `CurrentShots[i] = ReplayCStickCamShots[ReplayCameraSelection];` (RecordOrPlaybackReplayInput, 93 to 0), where a named copy before the loop put the setup after it and added a slot.
- **Two copies of an inner loop behind one `if`, with `beq copy2; b copy1`, are one loop with the `if` inside**: MWCC unswitches it and hoists the invariants above the `if`.
  An expression of the outer counter kept inside the inner loop is a local of the inner loop (`s16 dy = y + 120;`, SaveOrRestoreStrongwaterKeepOverlayTexPatch, 137 to 1).
  `li rV, 0` before one copy and `li rV, -1` before the other is one loop that assigns `cond ? 0 : -1` (InitTutDolphinAnimal, 57 to 15).
  In copies that are unrolled with `ctr`, the constant of such a ternary is loaded in the preheader of the unrolled loop and again in that of its remainder (`srwi.; mtctr; beq; li r0, 8` and `mtctr; li r0, 8`), where two loops written behind the `if` load it once before the guard: code motion runs before unswitching, and the two `li` of the ternary define one register, so neither is hoisted (`is_only_definition_in_loop` in `CodeMotion.c`).
  Seen here: `for (i = 0; i < n; i++) JetSkis[i].requestedAnimMaybe = still ? ANIM_CELEBRATE : ANIM_CELEBRATE_SMALL;` (PickFinishOrRetireAnimMaybe, 52 wrong lines to 28).
- **A local computed into `r0` before the loop setup and copied to its saved register after it (`add r0, r25, r29; li r28, 0; addi r30, r28, 0; mr r22, r0`) is an invariant assignment written inside the loop**, even in an `if` of the body: MWCC hoists it to the preheader as a temp and a copy.
  Seen here: `records2End = (DisplayList*)((u8*)recordsEnd + recordsSize);` next to its `record2` in the `QV_MODE_TWO_SETUP_DLS` block of BinViewMakeObjSetupDL (2 masked wrong lines to 0), where the same line before the loop adds into the register directly.
- **An invariant `x + c` added into its saved register before the loop (`addi r31, r31, 0x1b`, then `mr r4, r31` in the body), where ours adds into the argument register inside the loop, is the expression written at each use, not a local stepped before the loop.**
  `x += c;` before the loop is folded into its only use by the inc/dec propagation (`propagate_inc_dec` in `IROUseDef.c`), so the `addi` lands in the body; written as `slot * 205 + 27` in the call, the sum is hoisted like any invariant.
  Seen here: `slot * 205 + 16`, `+ 23` and `+ 27` written in each call of DrawSaveSlotPanel (13 masked wrong lines to 0), where `s32 x = slot * 205;` and `x += 0x1B;` also numbered the CSE temp of `slot * 205` after that of `slot * 4` and swapped their registers.
  The same holds for sums that only feed calls in the loop and are kept in locals set before it: written at each use, code motion puts them in the preheader with the other invariants, and the preheader is scheduled another way.
  Seen here: `iconX = 136;` with `x + iconX` in each call, where `iconX = x + 136;` before the loop had the sums in other registers and the preheader in another order (DrawChampionshipDayWeatherTableFadeIn and FadeOut, 42 masked wrong lines to 28 each; the rest of the preheader's order not solved).
- **A chain of element stores with the sum carried in one register (`lwz r0, len(r31); add r3, r3, r0; stw r3, addr(r31)`), where ours keeps each element's address in a saved register and loads every stored value back, is a running local in a loop.**
  Seen here: `aramAddr = Files[0].aramAddr + ...; for (i = 1; i < 7; i++) { Files[i].aramAddr = aramAddr; aramAddr += Files[i].length; }` matched once unrolled, where `Files[k].aramAddr = Files[k - 1].aramAddr + Files[k - 1].length;` written out (or as a loop) CSE'd the addresses, hoisted them out of the enclosing loop and grew the frame by 8 (WaveRaceHWInit, 445 to 124 in try_variants).
- **In a fully unrolled loop that walks a table with `lhau r0, -2(rP)`, a first load from the table's base (`lha r0, 0xe(rB)`) with a separate `addi rP, rB, 0xe`, where ours starts with `lhau r0, 0xe(rP)`, is a compare operand held in a named local set before the loop.**
  Seen here: `qual = ChampionshipQualifyingPoints[CourseDifficulty][WeatherOrRaceIndex]; score = ChampionshipScore[0]; for (rank = 7; rank > 0; rank--) { if (score + ChampionshipPointsPerRank[rank] >= qual) break; }` (UpdateRaceSfx, 25 masked wrong lines to 0), where both read in the condition gave the `lhau` start; `qual` alone fixed the instructions and `score` the registers of the hoisted invariants, and `score` set before `qual` scored 33 on the try_variants scale.
- **A loop writing `a[j]` in a stack array keeps it in memory**, reloading after each store, where straight-line `a[0]`, `a[1]` is scalarized (AudioVisualizerLerpPalette, 136 to 0).

## Other forms

- **A statement after the loop body vs in the `for` header**: `for (...; i *= 2, half >>= 1)` gives `slwi` before `srawi`, and `half >>= 1;` in the body the other order (FFTInitBitReverseTable).
- **`subi rE, rC, 1; add rE, rN, rE; cmpw rN, rE; bgt` before an unrolled loop is `for (i = n; i <= n + count - 1; i++)` with both locals** (UpdateRaceTutorial, 120 to 0).
  Not solved: the same with `n` and `count` equal in SetupTutorialMenuScreenSprites.
- **`for (i = 3; i != 0; i--)` and `i = 3; do { ... } while (--i != 0);` give the same `subic.` loop, but only after the `for` does the next block load its constants again**: after the `do`, the block that follows the loop reused the loop's hoisted `0.5` (`fmul f0, f30, f0`) and CSE'd the argument addresses with the loads of the call after it.
  Seen here: the shoulder loop of BuildPoseFromAnimWithArmIK (the left arm's IK call right after it, 154 to 119 in try_variants; `i > 0` scored 121, `for (i = 0; i < 3; i++)` 128).
- **A bit mask stepped by `slwi rB, rB, 1` (the first iteration an `ori 1`) is a mask variable, not `1 << i`**: `for (i = 0, bit = 1; i < 4; i++, bit <<= 1)` (ExitMultiplayerCharacterSelectMenu).
- **A local replaced by its expression can bring back an index shift**: `li rI, 0; slwi r0, rI, 1` for `&Frames[window][i]` came back once `scale = Table[Frames[window][i]];` was written in both arguments (DrawRetireHUD, 3 to 0).
- **A saved register that a loop reads with no write before it (no `li`, kept by the `stmw`) is a local the original never initializes.**
  Seen here: RespawnSnowParticles steps `start` by `perPlayer` like RespawnRainParticles but has no `start = 0;`, and matched only without it (3 wrong lines to 0); `../docs/maybe bugs.md` has the effect.
