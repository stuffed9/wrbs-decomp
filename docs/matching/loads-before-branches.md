# Loads and arithmetic before a branch or a call

Loads, conversions or arithmetic that the original schedules above an `if`, among the tests of a condition, or before a call, where ours puts them after.
The scheduler never moves code across a branch, and MWCC doesn't move loads of globals or float work across a call, so such work was written before the branch or call in the source: almost always as a local assigned there.
Split from [loads-stores-cse.md](loads-stores-cse.md); register cases of the same kind are in "Statement order and splitting" in [regalloc-case-log.md](regalloc-case-log.md#statement-order-and-splitting).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

## Before an `if`

- **Loads of a pointer chain scheduled above a compare and its branch, where the last load stays below, are a local assigned before the `if`.**
  Seen here: `AnimTrack* track = anims[animal->animIdx]->tracks[0]; if (animal->animIdx != animal->state && animal->animFrame >= track->numFrames - 1)` matched, where the whole chain inside the condition put every load after the branch (UpdateDefaultAnimal).
  The same above a store: `s16 courseWeather = ...;` before `IsGhostDataLoadedMaybe = 0;` (CourseSelectTimeAttackUpdate).
- **A global index loaded once before an `if` (`lha r4, Global` above the compare), then multiplied again at each use, is an index local.**
  Seen here: `weather = WeatherOrRaceIndex;` before `if (t < 20.0) { if (...) items[weather].a = 1; items[weather].b = ...; }` matched, where `items[WeatherOrRaceIndex]` reloaded the global after the first store (CourseSelectTimeAttackUpdate).
  A global pointer works the same, even when the same statement also reloads it: `jetSki = CpuJetSki; switch (jetSki->anim)` kept `CpuJetSki` in `r4` for `->character`, next to a fresh load for `CpuJetSki->animFrame` (CpuUpdateRecoveryAndRacerProximity).
- **A distance computed before an `&&` chain is a local set before the `if`**: the `fsubs`/`fmuls` of `dx*dx + dz*dz` are scheduled among the `lha`/`cmpwi` of the first tests.
  Seen here: `distSq = ...; if (state > 2 && state < 6 && distSq < 4000.0f * 4000.0f)`; with the sum inside the condition, it was computed after the integer tests (UpdateOrcaAnimal).
- **Fields loaded before the first test of an `||` chain are locals set before the `if`.**
  Seen here: `s32 character = jetSki->character; s32 otherCharacter = other->character;` at the top, loaded before the test of `RaceControlModeMaybe` (TriggerOvertakeWaveMaybe).
- **A conversion and divide scheduled among the tests of an `if` that doesn't use them is a local set before the `if`.**
  Seen here: `level = MusicVolSetting / 127.0f;` before the `if` that picks the bar sprite, with `i < 12.0f * level` in the loop after it (AudioSettingsDrawValues).
- **An `extrwi` of a global scheduled above a branch whose arms only set a constant is a read written before the `if`.**
  Seen here: `level = (WaveBGStateFlags >> 8) & 0xFF; if (WaveBGStateFlags & 2) step = 0x20; else step = -0x20; level += step;`, and the same for the substick step, where the sum after the `if` loaded the flags below the branch (WaveBGUpdateTitleScreen).
- **A value used in both branches of an `if` is computed before it, ahead of a call or `sqrtf`**: `fsubs f0, f28, f2` (reusing the `position.y` loaded for the test) at the top of a branch that calls the inline `sqrtf`.
  Seen here: `dy = targetY - animal->position.y;` before `if (type == PIGEON) { ... sqrtf ...; y += d != 0.0f ? dy * ... : 0.05f * dy; } else { y += 0.05f * dy; }`; written at each use, `position.y` was loaded again after the `sqrtf` (UpdateBirdAnimal).
- **A float constant loaded once above an `if` whose two arms each pass it to a call is a local assigned before the `if`.**
  The literal written in both calls is loaded in each arm; the assignment's place in the statements sets where the `lfs` lands, even above an unrelated store.
  Seen here: `blend = 0.2f; jetSki->someCommandMaybe_0xedc = 0; if (...) SetRiderAnim(playerId, A, 1, 1, blend); else SetRiderAnim(playerId, B, 1, 1, blend);` (RiderUpdateNormalCpu).
- **A constant loaded above the tests of an `if` chain and kept in a register to its one use deep in a branch, with no loop in the function, is a `for (i = 0; i < 1; i++)` loop around the chain.**
  The back end's code motion hoists the loop's invariants (a float literal's `lfs`, a global array's address, a stack array's `addi rX, r1, N`) into the preheader, and then its loop transformations delete a loop of one iteration (`dispatch_counting_loop_transforms` in `refs/mwcc` `LoopOptimization.c`), so the final code has no backward branch.
  The IR's unroller left this loop, whose body is large and has calls.
  A float local can't do it: the IR's copy propagation (`IRO_CopyAndConstantPropagation`) puts the constant back at the use and leaves an empty frame slot.
  Seen here: `for (i = 0; i < 1; i++)` around the course select's A, B and left/right tests, with `ButtonDownBitfield[i]` (not `[0]`) for the pad reads, loads the `0.0f` stored when the course changes right after `THPMovieUpdate` (CourseSelectMultiplayerUpdate, 2 wrong lines to 0; it also dropped the `GameKindInfo*` and `s32*` pointer locals that the earlier source needed).
  The WR0925KUS prototype's copy of that function hoists two local arrays' addresses the same way.
- **The outer index of `Table[a][cond ? x : y]` loaded among the ternary's tests, before its branch, is a local assigned before the statement.**
  MWCC lowers a ternary inside an expression to statements ahead of the rest of the expression, so an index written in place loads after the ternary.
  Seen here: `s32 skeleton = JetSkis[playerId].e00_...;` with `RIDER_ANIM_LAST_FRAME(skeleton, jetSki->anim)` (UpdateRiderJointSpringsMaybe).
  `jetSki->e00_...` there read `jetSki` twice in the first block, which stopped its expression propagation ([copies-and-coalescing.md](copies-and-coalescing.md)), so the ternary's test load of `jetSki->anim` was CSE'd with every later one.

## Before a call

- **A call's float arguments loaded among the tests of an inlined helper called before it are locals assigned before the helper's call.**
  Seen here: `x = jetSki->position.x; z = jetSki->position.z; beached = IsBeached(jetSki); outside = CheckPosIsOutOfCourse(x, z) || beached;` put the two `lfs` among the `CourseId` tests of the inline, where the fields read in the call's arguments were loaded just before the `bl` (UpdateCourseOutCountdown, 11 wrong lines to 7).
- **A value computed into a saved register before some calls and tested after them, where ours computes it after the calls, is a local of the full width.**
  Seen here: `s32 stream = (u32)arg >> 16;` before `SndSilence(); StopSongSeqs(); FadeOutMusic(0); if (stream != 0)` (LoadSoundStateStack); with `u16 stream` MWCC moved the shift down to the test.
- **A global read once before a loop with a call in it, where ours reads it in each iteration, is a pointer local assigned before the loop.**
  MWCC can't move a load of a global across a `bl`.
  Seen here: `verts = NozzleVerts[GameStateFrameCounter & 1][i][0];` and the same for the colours and texture coordinates, before a loop that calls `PSMTXMultVec`, where the full index in the loop reloaded the counter for each store (UpdateJetSkiNozzleJet).
- **A multiply done before a `bl` in the original, after it in ours, belongs to the call before it.**
  MWCC doesn't move float work across a call, and in `x * f() + y * g()` it calls `g()` first and multiplies by `y` before calling `f()`.
  So `rand()` calls whose order looks backwards, each followed by its product, are one expression, not locals set in that order.
  Seen here: `x = forward.x * ((f32)(s32)(rand() & 0x3FF) + 1024.0f) + side.x * ((f32)(s32)(rand() & 0x3FF) - 512.0f);` (LaunchPSFireworkShells, RespawnRainParticles, RespawnSnowParticles).
- **The order that stack locals are loaded in for a call's arguments can follow pointer locals assigned before the call.**
  Seen here: `frameA = &frames[keyA]; frameExtra = &frames[extraKey]; frameB = &frames[keyB];` then `BlendThreeKeyPosesToBoneMaybe(jetSki, bone, frameA, frameExtra, frameB, ...)` gave the original's `lwz keyA; lwz keyB; mulli; lwz extraKey`, while the same `&frames[...]` written as arguments loaded them in argument order (BuildRegularPose, about 20 calls).
