# Loop pointers

Strength reduction: a table indexed or walked with a pointer, and loads that a pointer keeps inside the loop.
The start and the order of the pointer steps are in [loop-pointer-steps.md](loop-pointer-steps.md).
Split from [loops.md](loops.md), which has unrolling, guards and counter types.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

## Hoisted loads

- **Loads through a pointer are never hoisted out of a loop.**
  `move_instructions_to_preheader` (`CodeMotion.c`) skips instructions with `fIsPtrOp`, so `lha rX, off(rP)` staying inside a loop that has no stores means `rP` is a real pointer.
  `Array[i].field` with an index is hoisted.
  Seen here: `letter = &CreditsLetters[i];` at the top of the loop body, and the same for the inner loops, also fixed the compare's load order and the frame (CreditsStateUpdate).
  The other way round: `lfs` of a pointer parameter's fields before the loop, used in the loop, are locals read before it: `f32 x = probe->pos.x;` (and `y`, `z`) above the loop (CollideProbeWithBreakableSpheres, CollideProbeWithAnimalSpheres, CollideProbeWithCourseOutBuoys).
  The reverse: fields loaded before a loop and reloaded in each iteration from the same address register, where ours keeps the first loads, were read as `Array[idx].x` at every use, before the loop and in it; a pointer local let MWCC reuse the loads (UpdateBirdAnimal, `LoadedAnimalBuoys[animal->curBuoyIdx].initPosition.x`).

## Indexed or walked

- **A struct pointer that the original builds with `addi` right before the loop, where ours gets `addi r0; mr`, can be `p = &Array[i];` at the top of the body, or `Array[i].field` with no pointer.**
  The `mr` is the copy into a named pointer in its first live range, which never coalesces (see [copies-and-coalescing.md](copies-and-coalescing.md)); the strength-reduced pointer is a temp.
  This is the most common loop fix: `zone = &WaveZones[i];` instead of `zone = WaveZones; ... zone++` matched LinkBreakablesToWaveZones and gave the original's frame, 8 bytes bigger; the same change matched UpdateCourseOutBuoys, PrepareCourseOutBuoys, CollideHullWithAnimalPrisms, CheckPlayerTurboRings and three loops over `Animals` in wrAnimal (PrepareAnimalsForRender, DrawAnimals, DrawAnimalReflections), and `JetSkis[i].requestedAnimMaybe = ...;` matched PickFinishOrRetireAnimMaybe.
  The 8 bytes it adds to the frame can be a pad you already have: TriggerRivalBumpDodgeMaybe had a `u8 _[8]` that had to go.
  It is not always the whole fix: PrepareBuoys matched only with `TrackBuoyArray[i].field` and no pointer (its frame then 8 bytes short until an unused `Buoy* buoy` was declared), and PrepareBreakables also needed `PAD_STACK(4)` and `Camera* cam = &Cameras[PlayerWindowToRender];` as an initializer.
  Retry it when the function has changed since: CheckPlayerTurboRings got worse with it once, and later matched with the same change.
  When one pointer local walks two loops in a row and only the first has the `mr`, change both loops: the stepped `p = Array; ... p++` coalesces in a later live range, so fixing only the first loop moves the `mr` to the second (CpuCheckNearRampOBB, `obb = &WorldOBBs[i];` and `obb = &AnimalOBBs[i];`).
  In BuildCourseOutBuoyGrid the change did nothing: the `mr` went away when the grid loops that follow got their bounds right (see "Loop-invariant bounds" in [loops.md](loops.md)).
- **A strength-reduced pointer that steps in the register of the array's base (`lwz r3, off(r3); addi r3, r3, 0x10` before the loop, `addi r3, r3, 8` in it) is `base[i]` with a base local, not a pointer stepped with `p++`.**
  Seen here: `frames = p->header->frames; for (i = 0; i < n; i++) { u32 size = frames[i].size; ...}` (MTHPCalcNeedMemory, MTHPSetBuffer).
  The same as the row pointer in [pointer-locals.md](pointer-locals.md).
  When only registers differ, the sign is the pointer's register among the compiler's temps (the other strength-reduced steps) instead of with the named locals: the stepped pointer is a named local, the reduced `&base[j]` a temp.
  Seen here: `vtx = RetireSplashVerts[f & 1][i]; for (j = 0; j < 4; j++) { vtx[j].x = ...` matched UpdateRetireSplashParticles, where `vtx++` coloured `vtx` below the counters; the base local also took the 4-byte slot that a `u8 _[4]` had filled.
- **A stepped pointer whose register is the one ours gives the loaded values, and the reverse, with every instruction matching, is `Base[j]` with an index of its own, not `p++`**: the strength-reduced pointer is made after the loop body's loads, so it is coloured after them.
  Seen here: `for (i = 0, j = 0; i < n; i += 2, j++) { ... samples[j].l ... }` (AudioSettingsComputeSpeakerLevels, 10 to 0), where `s = samples; ... s++` swapped r3 and r6 and its other cases matched both ways.
  Also with an inlined call in the body: `*out++ = AudioVisualizerGetTexelFx(u, v)` to `out[i] = ...` took AudioVisualizerDrawTexturedSpan from 69 wrong lines to 2.
  When the base is a named pointer set just before the loop, its copy into the reduced pointer stays (`mr`), where the original adds straight into it: the index was a second variable stepped in the `for` (AudioVisualizerDrawTexturedSpan, "Start of the pointer" in [loop-pointer-steps.md](loop-pointer-steps.md)).
- **`mr rP, rBase` before a loop is `Base[i]` with a local base.**
  Seen here: indexing `particles[i]`, `positions[i]` and `colors[i]` gave the original's copies, and pointer locals did not (wrParticleTypes: UpdatePSFireworks, InitSplashParticles).
  The reverse also gives it: a pointer to an array at offset 0 of a struct pointer, set before the loop and stepped at the end of the body, is `mr rP, rStruct`, where `s->arr[n]` gives `addi rP, rStruct, 0`.
  Seen here: `region = cfg->regions; for (n = 0; region->angle1 != -1 && n < 12; n++) { ... region++; }` (WaveGenInit, 96 to 91 wrong lines, 4 to 1 with registers masked); `region++` in the `for` header gave 94.
- **`addi rT, rEnd, size; subf rT, rBase, rT; divwu rT, rT, size; cmplw rEnd, rBase; mtctr rT` before a loop is a pointer that walks an array backwards**: `for (p = &Array[n - 1]; p >= Array; p--)`, not `for (i = n - 1; i >= 0; i--)` with `p = &Array[i]` (that gives `subic.` and an `addi; mtctr` on the count).
  Seen here: CollideProbeWithBreakableSpheres.
  With the index still needed in the body, step both: `j = last; for (p = &hullPoints[j]; p >= hullPoints; p--, j--)` (CollideHullWithWorldOBBs).
- **A table with no `slwi`/`add` of the index, next to one that has them in the same loop, is walked with a pointer, or indexed outside a call's arguments.**
  The IR's strength reduction keeps the counter in the start of a table first indexed in a call's arguments and folds `i = 0` for the others (loop-pointer-steps.md), so both spellings give the bare `addis`/`subi`; the registers tell them apart.
  The IR's pointers are `@` objects, numbered above the named locals and coloured before them, and a named `p++` pointer is coloured after the IR's pointers of the same loop.
  Seen here: DrawSunLensFlare's `dist = SunFlareDists[i];` before `MTXTrans` and `scl = SunFlareScales[i];` before `MTXScale`, next to `GXLoadPosMtxImm(mtx, GXPosMtxIds[i])` (the `slwi`/`add`), matched (17 wrong lines to 0, with the alpha written in the loop), where `f32* dist` and `f32* scl` stepped with `dist++` gave the same instructions in other registers.
  Both reads before `MTXTrans` kept the scale across the call in `f31` (9 wrong lines).
  The same for byte rows: in a 3×3 blur, `addi rB, rWidth, 1; add rB, rRow, rB` before the inner loop and `addi rB, rB, 1` in it, with the other two rows rebuilt from `x` each time, is `u8* below = &row[width + 1];` stepped with `below++`, next to `&row[x]` and `&row[x - width]`.
  MWCC doesn't strength-reduce any of the three rows by itself (UpdateZoomWaveform, UpdateSpectrum).
- **`addi rN, rN, 1; extsh rT, rN; mulli rT, rT, size; add rP, rBase, rT` in a loop, where ours steps a pointer, is a pre-increment in the index**: `def = &defs[++n];` at the end of the body.
  `n++; def = &defs[n];` is strength-reduced to `addi rP, rP, size`, and so is `def = defs + n`, a `for` step, or `n = n + 1` (LoadRaceBuoysFromBuiltinTables, three copies of the loop).
- **A loop that counts the entries of a terminated list into a global, with the original testing and walking the list in one register, is indexed by that global**: `while (List[Count].x != 0 && ...) Count++;`, not a pointer local that walks the list.
  Seen here: InitCourseCulling, with both of its counting loops written that way and the `GameKind`/`CourseId` globals read at each use; the pointer-walk version kept a copy of the list head.
- **`stb rI, 0(rP); addi rP, rP, 1; addi rN, rN, 1` in a conditional fill can be `a[n] = i; n++;` as well as `*p++ = i; n++;`: MWCC strength-reduces `a[n]` with a `u8` `n` to the same stepped pointer, and the two differ only in where the pointer's start is generated.**
  A pointer local's start (`addi rP, r1, a`) is generated at its statement, before the loop's other strength-reduced starts; the start of the reduced `a[n]` comes after them, with the starts the IR puts before the loop's `goto`, and an invariant read in the condition (`Table[race]`) is hoisted after those.
  So when the original issues another loop pointer's start (`add rR, rRow, rFirst`) before the `addi` at a scheduler tie, write the index and read the invariant in the loop.
  Seen here: `if (WeatherForecast[race] == CourseVariantFiles[course][i].weatherType) { candidates[n] = i; n++; }` (PickWeatherVariantPerCourse, 2 wrong lines to 0), where `p = candidates;` and `forecast = &WeatherForecast[race];` before the loop issued `p`'s start first whatever their order.
  With `*p++`, `WeatherForecast[race]` in the condition reloaded the global pointer in the loop, since a store through a `u8*` may alias it; a store into the local array can't, so the address is hoisted.
  Without the two pointer locals the frame also shrank by 8 bytes: declared but unused, they each kept a slot (see [stack-frame.md](stack-frame.md)).
- **Two pointers to the same output stepped together in an inner loop, one copied from the other before it (`addi r28, r26, 0` per outer iteration, then `addi r28, r28, 2` and `addi r26, r26, 2`), are `out[count]` with a running count that both loops share**: the outer pointer is the strength-reduced `&out[count]`, the inner one its copy.
  Seen here: `outL[count] = ...; outR[count] = ...; count++;` in AdpDecodeStereo, where `l = outL;` per frame with `*l = ...; l++;` stepped only the copies.
- **Two pointers into the same array stepped by the same size, one copied from an earlier loop's base (`mr r8, r29`) and one built afresh (`addi r9, rPool, 0x20`), where ours builds one and copies it (`addi r3, r3, 0x20; mr r10, r3`): `ctx = &RaceContexts[i];` at the top of the body, next to an inline that indexes the array with the counter.**
  The indexed `&RaceContexts[i]` shares its base with an earlier loop that indexes the same array, which keeps that base live across the loops in between; the inline's `RaceContext* ctx = &RaceContexts[player];` is a tree of its own (see the next note) and gets the fresh pointer.
  A walked `ctx = RaceContexts` with `ctx++` builds the base again, and the inline's pointer copies it.
  Seen here: in InitRaceProgressAndScores' last loop, with `SetTurboMeter(i, 0)` inlined, `for (i = 0; i < NumCharactersInRace; i++) { ctx = &RaceContexts[i];` in place of `for (i = 0, ctx = RaceContexts; ...; ctx++, i++)` took it from 129 wrong lines to 8; UpdateRaceLogic's loops index `RaceContexts[i]` with no `ctx`.
- **Two strength-reduced pointers with the same start and step (`add rA, rBase, r0; add rB, rBase, r0` before the loop) that split the uses of one `&a[i]` differently from ours: each pointer is one address tree, and an inline's local built from its parameters is a tree of its own.**
  The address written in the caller, or in the inline's body at its use, joins the caller's other uses of it; assigned to a local of the inline, it does not.
  Seen here: `LoadSoundGroupAsync(name, stack, group)` with `StackFileEntry* entry = &stack->entries[idx];` declared after its other locals put the async `memcpy` source with `.groupId`, as in the original, where `LoadSoundGroupAsync(name, &stack->entries[group], group)` put it with the two `strcpy` of `.name` (LoadSoundStateStack).
- **A fully unrolled loop whose source pointer steps with `lbzu rX, 2(rP)` in one copy and `addi rP, rP, 2` in another is a pointer parameter stepped at the end of the body**, read as `p[0]` and `p[1]`.
  Seen here: `for (i = 0; i < 8; i += 2) { a[i] = params[0]; a[i + 1] = params[1]; if (a[i] >= 3) a[i] = 2; params += 2; }` (SetWeatherSoundParams), where `params[i]`, `*params++` or `params += 2` before the `if` did not match.
- **A fully unrolled loop whose first copy stores to every array from one base (`stwu r0, lo(r3)`, then `0x20(r3)` and `0x40(r3)`), and whose later copies use one base register per array (`addi r4, r3, 0x20; addi r5, r3, 0x40`, a second `stwu r0, 4(r3)`), is one pointer local per array stepped in the `for` header.**
  Seen here: `counter = Ring.frameCounters; idx = Ring.writeIdx; sample = Ring.samples[0]; for (i = 0; i < 8; i++, counter++, idx++, sample += 5) { *counter = 0; *idx = 0; for (j = 0; j < 5; j++) sample[j] = 0.0f; }` (ResetAvgSpeedRingBuffer), where `Ring.frameCounters[i]` gave fixed offsets from one base, and an `s16 i` was not unrolled at all.
- **Two strength-reduced pointers whose starts the original adds in the other order at the end of the preheader (`add rN, rNbt, rN` before `add rV, rRow, rV`), with the first one's `n[col * 3]` stored last in the body, is that one walked by hand**: `nrm = &n[start * 3];` before the loop and `nrm += 3` in the `for`.
  The IR creates the reduced pointers in the order of their first use in the body, and puts each start at the end of the preheader; a walked pointer's start stays at its statement, before them.
  Its colouring changes too: a named pointer is numbered below every `@` object, so it and the counter are coloured after the IR's pointers.
  Seen here: WavePatch_ComputeNormals, with `verts[col - 1]` and `verts[col + 1]` still indexed (reduced to one pointer), matched from 63 wrong lines (all registers) once the walked `nrm` replaced `n[col * 3]` and a fabricated row inline was removed; `nrm = &n[col * 3]` at the top of the body did give the order of the starts, but kept one more dead slot in the frame (an object whose every reference the IR removes still gets a slot).
- **Pointer advances merge** (SMS): `*p++ = a; *p++ = b;` and `p[0]`/`p[1]` plus `p += 2` all give one `addi`.

## Index arithmetic

- **The index type changes strength reduction** (SMS): `array[i]` in a loop normally becomes a pointer that advances by `sizeof` (`addi`), even with `-opt nostrength`.
  A `u16` index adds a `clrlwi` that breaks it, and the `mulli` stays in the loop.
  Seen here: `prev = &grid[z * 64]` at the top of an outer loop became a pointer that advances by 0x100, while `&grid[z << 6]` kept the original's byte-offset counter and `add rP, rBase, rOff; addi rP, rP, 0xc0` (UpdateOceanRippleSim).
- **`subi rJ, rI, 0x20; slwi rJ, rJ, 3; add rP, rBase, rJ` recomputed in a loop over an unsigned `i` is a signed index local `j = i - 32;`, not `Array[i - 32]`.**
  With `u32 i`, `Array[i - 32]` is strength-reduced to a stepped pointer; an `s32 j` is not.
  The `subi` lands where `j` is assigned, so it can sit before an `if` that the rest of the address follows.
  Seen here: `j = i - 32;` at the top of each loop, then `JsrtplusAramFiles[j]` (CopyJsrgeousToARAM, with `j` declared last).
- **`add rT, rInv, rK` recomputed from a loop invariant and the counter in each iteration, where ours steps an induction variable started at `rInv - 1`, is an invariant in an `s32` local, not a `u8`.**
  `match_induction_expression` (`IroLoop.c`) strength-reduces `inv + k` only when the invariant is not a register variable: a `u8` local is read through a cast to `int`, which passes, and an `s32` local does not.
  Seen here: `s32 x0 = ((wakeX >> 5) - 64) & 0xFF;` with `WAKE_CELL(x0 + k, z0 - 1)` (which masks again) in UpdateJetSkiWake's border and coupling loops, where `u8 x0` stepped `x0 + k` and `z0 + k` (1826 masked wrong lines to 984).
- **An offset stepped by `addi rO, rO, 4` from a `slwi rO, rRow, 2` before the inner loop, next to `subf; slwi` recomputed each time, is `Array[rowExpr + x]` and `Array[rowExpr - x]` with the row written inline, not a local.**
  `match_induction_expression` (`IroLoop.c`) reduces `inv + i` only when `inv` is not a register-eligible variable, and never reduces `inv - i`.
  Seen here: `WaveBGRippleGrid[centerX + ((centerY - y) << 7) + x]` in the stores gave the original's two stepped offsets; a `row0` local before the loop reduced none of the four (WaveBGUpdateLoadingScreen).
- **A range per player with its end in its own register (`add rS, rS, n; add rE, rE, n` after the inner loop, `mr rE, n` before the outer one) is `start` and `end` locals stepped by `n`, with `particles[i]` indexed in the inner loop.**
  Seen here: `start = 0; end = perPlayer; for (player ...) { for (i = start; i < end; i++) { particles[i]... } start += perPlayer; end += perPlayer; }` matched RespawnRainParticles, MoveRainParticles and the two snow functions.
  The `mulli rP, start, 0x28` stays in the outer loop because the inner loop's pointer is a new induction variable of `particles[i]`.
  `perPlayer * player` bounds compute the end from the start in the loop, and `p = &particles[i]; ... p++` gives other registers.
  `s32` bounds against a `u32 i` (`cmplw`) mattered in MoveRainParticles.
