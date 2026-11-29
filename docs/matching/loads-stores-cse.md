# Loads, stores and CSE

No reordering, cache-killing calls and stores, reloads against values kept in a register, loads scheduled above an `if`.
How an address is built (index arithmetic, a base register, `sda21` against `lis; addi`) is in [addressing.md](addressing.md).
Locals on the stack and `volatile` are in [locals-in-memory.md](locals-in-memory.md).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

- **MWCC doesn't reorder** memory stores, loads and calls relative to each other.
  Write them in the target's order; this is a good first thing to fix.
  The scheduler can't help either: a load through a pointer always depends on an earlier store to a global (`add_memory_dependencies` in `Scheduler.c`).
  So loads through a pointer that come before stores to globals were written first in the source.
  Seen here, not solved: `InitWallCollisionGrid` reads all four offsets of its parameter before storing four globals, and `u32` locals for them only got close (13 to 9 wrong lines, and InitTerrainCollisionGrid 20 to 16); the locals are kept, and what is left is scheduling (ours loads `headerOffset` last).
  Also tried there, none better: the offsets read as `((u32*)grid)[0]`, `[2]`..., a `u8* base` local, `(u32)grid + offset` in either order, `s32` locals; every order of the four declarations gets 10 at best (`header lists prims cells`), still with `headerOffset` loaded after another offset.
  Pointer locals, separate declarations, `(u32)grid +` and a `u8* base` local were no better; declaring `lists` before `prims` scored 4 lower on the try_variants scale but still doesn't match, and no reason for that order is known.
  Not always for two `sda21` globals: `MenuJetSkiAlpha = MenuFadeInOutVar; lbl_80691760 = 15;` came out as `lha; li; stw lbl_80691760; stb MenuJetSkiAlpha`, the stores in the opposite order of the source, which is the original's; the source in the asm's order scored 8 lines worse (GoToCharacterSelectMenu).
- **Every write in the source is in the asm.** If the asm stores the same location twice, the source wrote it twice.
  MWCC can remove redundant reads, but not always.
- **A call removes all cached loads**, and so do most stores through a pointer.
  A store to a plain local does not.
  Use this to find where the original read a field again.
  Seen here: a table indexed by a global, read after `MessageSpritePtr->descriptor = 8;` as call arguments, reloaded the global; read into `f32` locals before that store, it reused the register of the earlier load like the original (DrawChampionshipRaceHUD).
  Not solved: in DrawTimeAttackRaceHUD and DrawChampionshipRaceHUD, `frames = BuoyMissSlideFrames[window]` is tested, then `BuoyMissSlideFrames[window] != 0` is loaded again for an `if`, and the original indexes a table inside with that second load where ours reuses `frames` (3 wrong lines each; without the `frames` local everything moves).
- **Fields loaded twice for one call, where ours loads them once for two arguments, can be float locals assigned before the call.**
  Seen here: `dx = buoy->position.x - buoy->linePoint1.x; ...` then `MTXLookAt2(buoy->matrix, dx, dy, dz, up.x, up.y, up.z, buoy->position.x, ...)` loaded `position` again for the last arguments like the original, where the differences written in the arguments shared the loads (UpdateBuoys, 27 wrong lines to 12, the rest r1 offsets).
  Not solved in PrepareBreakables, which already has the locals: its `TODO` lists what was tried.
- **An element address computed again after a call (`mulli; add` from the index in a saved register), where ours keeps `&table[index]` in a saved register across the call, can be an index set by a ternary that reads its source twice.**
  Seen here: `frame = GameOverLetterFrames[i] == -1 ? 0 : GameOverLetterFrames[i];` matched, where `if (frame == -1) frame = 0;` after `frame = GameOverLetterFrames[i];` (45 wrong lines) and `frame = frame == -1 ? 0 : frame;` (13) let MWCC reuse `&lbl_80335300[frame]` after `ShakeWaveBGWater` (DrawGameOverScreen).
- **A global loaded once before a loop, where ours reloads it after each store, means the loop stores into a global array by index, not through a pointer.**
  MWCC knows that `Table[i].field = ...` can't change another global, but a store through a pointer local can.
  Seen here: `AnimalsAllEntryTable[i].length = ...; AnimalsAllEntryTable[i].addr = ...;` hoisted the `lwz` of the file size out of the loop, where `entry->length = ...; entry++;` reloaded it in each iteration; the strength-reduced pointer is the same both ways (ParseAnimalsAllHeader, 19 wrong lines to frame-only, written like its sibling ParseJsrtplusHeader).
  The reloads depend on the type too: in a loop storing `s16` fields through an indexed global pointer (`WaveBGRippleGrid[i]`), the pointer and a `u32` global were loaded once and the `s16` globals again in each iteration, in both builds.
  A `WaveCell* grid = WaveBGRippleGrid;` local instead turned the indexed `sthx` stores into `sth 0x0(rP)` through CSE'd element pointers, which the original doesn't have.
  The index doesn't always explain it: where the element index is itself loaded from a table (`TutorialControlSprites[hint->spriteIdx].x = ...`), writing the array by index was worse (20 wrong lines to 36), and `frame = TutorialMovieFrame; phase = TutorialPhase;` before the loop gave the original's loads (20 to 13; ShowTutorialControlHints).
- **Loads of a pointer chain scheduled above a compare and its branch, where the last load stays below, are a local assigned before the `if`.**
  Seen here: `AnimTrack* track = anims[animal->animIdx]->tracks[0]; if (animal->animIdx != animal->state && animal->animFrame >= track->numFrames - 1)` matched, where the whole chain inside the condition put every load after the branch (UpdateDefaultAnimal, 8 wrong lines to 0).
  The same above a store: `s16 courseWeather = ...;` before `IsGhostDataLoadedMaybe = 0;` (CourseSelectTimeAttackUpdate, 30 to 8).
- **A global index loaded once before an `if` (`lha r4, Global` above the compare), then multiplied again at each use, is an index local.**
  Seen here: `weather = WeatherOrRaceIndex;` before `if (t < 20.0) { if (...) items[weather].a = 1; items[weather].b = ...; }` matched, where `items[WeatherOrRaceIndex]` reloaded the global after the first store (CourseSelectTimeAttackUpdate, 8 wrong lines to 0).
  A global pointer works the same, even when the same statement also reloads it: the switch's `CpuJetSki` kept in `r4` across stores for `->character`, next to a fresh load for `->animFrame`, was `jetSki = CpuJetSki; switch (jetSki->anim)` and `CpuJetSki->animFrame >= table[jetSki->character][6]` (CpuUpdateRecoveryAndRacerProximity).
- **A loop bound global loaded once for several loops in a row, where ours loads it again in the guard of each later loop, is a local copy of the global, of the global's type.**
  MWCC's CSE keeps a global's first load for the first loop's `mtctr`, but the guards of later counted loops (after another loop) load it again, even with no store in between.
  Seen here: `s16 n;` with `} else if ((n = NumHumanPlayers) == 1) {` and `i < n` in the four loops after it (PickFinishOrRetireAnimMaybe, 174 wrong lines to 86); an `s32 n` was worse, and the original's line after a loop of `s16` stores, `rank = NumHumanPlayers - 1;`, reads the global again.
- **An inline accessor breaks load merging**: a read inside an inlined function is a separate load from a direct read of the same field.
  An extra `lwz` of a field that MWCC could have kept in a register is a hint of an inline.
  A `const` pointer parameter on an inline also stops the merge.
- **`slot->bones` loaded once for a run of stores into several of its elements, where ours loads it again after each store, is a pointer local per element (`bone8 = &slot->bones[8];`), with offsets from one base in the asm.**
  MWCC folds a pointer local that is only used for loads and stores into `0xNN(rBase)` addressing, so the asm shows no `addi` for it, and it keeps the base across the stores.
  Seen here: `bone9->pos.x = bone8->pos.x + t * bone8->dir.x; bone10->pos.x = bone9->pos.x + bone9->dir.x * DIMS.unk4;` with `bone8`, `bone9` and `bone10` locals (BuildRegularPoseDolphinMode, 180 to 133 in `try_variants.py`; BuildRegularPose, 1503 to 1474 masked lines); only `bone10` survives as a register, since it is used later.
- **A chained assignment reuses the value without a reload**: `stw r4, 4(r8); stw r4, 0(r7)` comes from `a[i] = b[i][1] = f(...)`.
  Seen here: two statements, with the second reading `b[i][1]` back, added a `lwz` (CreateCardSaveFile).
  Seen here the other way: `VelX = VelY = VelZ = 0.0f;` stores Z, Y, X and then reloads `VelX` for a later read, while `VelZ` is propagated as 0; three statements folded everything to a constant (InitAnimals, 37 wrong lines to 0).
- **A global stored and loaded right back (`li r0, 1; stw r0, G; ...; lwz r0, G`), where ours uses the stored value, can be a global of another type than the value: an enum, or a `char` given an `s8`.**
  The IR copy propagation (`fn_004592e0` in `refs/mwcc/src/optimizer/IroPropagate.c`) only forwards an assignment whose type is exactly the left side's type and whose right side is a constant or a plain variable; an `s8` stored to a `char` gets a conversion, so it isn't forwarded.
  Seen here: `static enum TutorialMenuScreenId TutorialMenuScreen;` instead of `s32` reloaded it after `TutorialMenuScreen = 1;`, and `static char lbl_80691C21;` instead of `s8` reloaded it after `lbl_80691C21 = stickY;` (UpdateTutorialMenu 128 wrong lines to 45, SetupTutorialMenuScreenSprites 19 to 14).
  The enum also gave the original's r0 for the screen kept across the menu's conditions; `int` gave that too but not the reload, and `volatile` gave the reload but broke other functions.
  Named enumerators in the assignments (`= TUTORIAL_SCREEN_GROUPS`) score the same as literals.
- **A value computed into a saved register before some calls and tested after them, where ours computes it after the calls, is a local of the full width.**
  Seen here: `s32 stream = (u32)arg >> 16;` before `SndSilence(); StopSongSeqs(); FadeOutMusic(0); if (stream != 0)` (LoadSoundStateStack, 5 fewer wrong lines with registers and `r1` offsets masked); with `u16 stream` MWCC moved the shift down to the test, and the local kept a frame slot.
- **`pos += vel = expr` computes the sum before it stores `vel`**: `fmuls f1, ...; fadds f0, f2, f1; stfs f1, vel; stfs f0, pos`, with `pos` loaded before the product.
  Seen here: `animal->position.x += animal->velocity.x = lbl_806913F8 * SinTable[...]`; two statements (`vel = ...; pos += vel;`) stored `vel` first and reloaded it (UpdateOrcaAnimal 38 wrong lines to 14, then UpdateFishAnimal).
  On a local in a saved FPR, the two statements give the product in a temp and an extra `fmr fN, f1` after the `fadds` where the original computes it straight into `fN`; the nested form removes it but is a fakematch there, and no plain spelling was found (WavePatch_ApplyWaveZones, see "Two conversions where the original has one" in [compiler-facts.md](compiler-facts.md)).
- **A value stored by `+=` and then used from its register, where ours loads it back, is the value of the assignment.**
  Seen here: `dx = (positions[particles[i].vtxIdx].x += RainVelocity.x + WeatherWind.x + particles[i].velocity.x - moveX) - camX;` (MoveRainParticles, MoveSnowParticles); `+=` then `dx = positions[...].x - camX;` reloaded `x` (27 wrong lines against 0), and a temp stored then used scored 31.
- **An expression written out twice is computed once across a store to a named global**: a store to `glob` doesn't kill a load of another named global like `SinTable[k]`, so the repeated `(400.0f + 200.0f * SinTable[k])` is one CSE.
  Seen here: `glob1 = x + SinTable[a] * (400.0f + 200.0f * SinTable[k]); glob2 = z + SinTable[b] * (400.0f + 200.0f * SinTable[k]);` matched, where a `radius` local set before both scheduled the loads in another order (UpdateOrcaAnimal, 142 wrong lines to 38).
  The IR CSE drops a global's value only at a call or a store through a pointer (`mark_dependent_exprs` in `IroCSE.c`), so a reload of a global where ours reuses it, with neither in between, has another cause (not solved: main in wrMain.c, see its `TODO`).
- **A distance computed before an `&&` chain is a local set before the `if`**: the `fsubs`/`fmuls` of `dx*dx + dz*dz` are scheduled among the `lha`/`cmpwi` of the first tests.
  Seen here: `distSq = ...; if (state > 2 && state < 6 && distSq < 4000.0f * 4000.0f)`; with the sum inside the condition, it was computed after the integer tests (UpdateOrcaAnimal, 14 wrong lines to 0).
- **Fields loaded before the first test of an `||` chain are locals set before the `if`.**
  Seen here: the original loads both racers' `character` before it tests `RaceControlModeMaybe`; `s32 character = jetSki->character; s32 otherCharacter = other->character;` at the top matched, where the fields read inside the condition were loaded after the first branch (TriggerOvertakeWaveMaybe, 4 wrong lines to 0).
- **A value used in both branches of an `if` is computed before it, ahead of a call or `sqrtf`**: `fsubs f0, f28, f2` (reusing the `position.y` loaded for the test) at the top of a branch that calls the inline `sqrtf`.
  Seen here: `dy = targetY - animal->position.y;` before `if (type == PIGEON) { ... sqrtf ...; y += d != 0.0f ? dy * ... : 0.05f * dy; } else { y += 0.05f * dy; }`; with `targetY - animal->position.y` written in each use, `position.y` was loaded again after the `sqrtf` (UpdateBirdAnimal).
- **A float constant loaded once above an `if` whose two arms each pass it to a call is a local assigned before the `if`.**
  The literal written in both calls is loaded in each arm; the assignment's place in the statements sets where the `lfs` lands, even above an unrelated store.
  Seen here: `blend = 0.2f; jetSki->someCommandMaybe_0xedc = 0; if (...) SetRiderAnim(playerId, A, 1, 1, blend); else SetRiderAnim(playerId, B, 1, 1, blend);` matched (RiderUpdateNormalCpu, 6 wrong lines to 0); a two-way inline helper with an `f32` parameter didn't.
- **An `extrwi` of a global scheduled above a branch whose arms only set a constant is a read written before the `if`.**
  Seen here: `level = (WaveBGStateFlags >> 8) & 0xFF; if (WaveBGStateFlags & 2) step = 0x20; else step = -0x20; level += step;`, and the same for the substick step, where `level = ((WaveBGStateFlags >> 8) & 0xFF) + step;` after the `if` loaded the flags below the branch (WaveBGUpdateTitleScreen, 167 wrong lines to 152).
- **A step toward a target that loads the target before the current value (`lwz target; lwzu cur; subf r, cur, target`) and adds `step + cur` can start the result from the current value.**
  Seen here: `shown = Hud[player]; diff = meter - shown; ... shown += step;` fixed the load order and the `fadds` operands, where `diff = meter - Hud[player]; ... shown = Hud[player] + step;` loaded `Hud` first (DrawTurboMultiplayerHUD 15 wrong lines to 7, DrawTurboHUD 31 to 24).
- **Two fields of one struct added together load in the order of the source's operands.**
  Seen here: `&ResultTexObjs[sprite->frame + sprite->texIdx]` loaded `0x8` before `0x4` like the original, where `sprite->texIdx + sprite->frame` loaded them the other way (DrawChampionshipResultsScreen, 2 wrong lines; wrTutorial's sprite drawer writes the same order).
- **A conversion and divide scheduled among the tests of an `if` that doesn't use them is a local set before the `if`.**
  Seen here: the original converts `MusicVolSetting` and divides by `127.0f` before the `cmpwi` that picks the bar sprite, then multiplies by `12.0f` after it; `level = MusicVolSetting / 127.0f;` before the `if`, with `i < 12.0f * level` in the loop, matched, where the whole expression in the loop condition was computed after the `if` (AudioSettingsDrawValues, 187 wrong lines to 85, then 0 with the frame).
- **A chained store of one value stores the rightmost target first.**
  Seen here: `li r0, 0x30; stb r0, 0x17(r1); stb r0, 0x16(r1)` is `str[6] = str[7] = '0';`, and `str[7] = str[6] = '0';` swapped the two `stb`s (DrawHudTotalTime, DrawHudLapTime, DrawClassificationRaceTime).
  Seen here with parameters: `stfs f28, [3][0]; stfs f28, [0][0]; stfs f29, [1][1]; stfs f29, [0][1]...` is `maskUv[0][0] = maskUv[3][0] = u0; maskUv[0][1] = maskUv[1][1] = v0; ...`, one chain per value, where eight plain stores in array order kept the source's order (AudioVisualizerDraw).
- **`addi; cmpw; stw` with no load back is a compound assignment inside the condition.**
  Seen here: `if ((ctx->currentLapTimeMs += 33) >= MAX)` keeps the sum in a register, and `ctx->currentLapTimeMs += 33; if (ctx->currentLapTimeMs >= MAX)` stores it and loads it back (`stw; lwz; cmpw`); `-=` compared with 0 gives `subic.` (UpdatePlayerStuntModeProgress, UpdatePlayerRaceProgress).
  Seen here with a float: `if ((jetSki->animBlendFactor += jetSki->animBlendStep) >= 1.0f)` gave `fadds f1; stfs f1; lfs f0, 1.0f; fcmpo f1, f0` with no load back (UpdateRiderAnimation).
- **A field read once and then kept across a macro's ternary can be a parameter reused as a local.**
  Seen here: `anim = jetSki->anim;` into the unused `anim` parameter kept the anim in `r3` for the `IS_TRACKED_RIDER_ANIM(anim) ? anim : ...` of `RIDER_ANIM_LAST_FRAME`, where `jetSki->anim` in the macro loaded the field again in the ternary's arm (AwardStuntTurboMaybe, 15 wrong lines to 12).
- **A ternary that tests a local and writes its result into the local's register, with no `mr`, reads the field again in its arm.**
  Seen here: with `anim = jetSki->anim;`, `IS_TRACKED_RIDER_ANIM(anim) ? jetSki->anim : ANIM_JANKY` (the macro `JETSKI_ANIM_LAST_FRAME`) matched CheckJetSkiCrash and nine rider state functions in wrRiderPlayer, wrRiderCpu and wrRiderReward.
  The field in the arm is CSE'd to `anim`'s register, where `? anim :` copies `anim` first (`mr`, and every register of the case moves), and `jetSki->anim` in the test loads the field again.
  `RIDER_ANIM_LAST_FRAME` with `anim` in both places still matches after a call, with `anim = jetSki->anim;` again before it (RiderUpdateRetireMaybe, RiderHeelClickerAnimFrame), and AwardStuntTurboMaybe needs it.
- **The outer index of `Table[a][cond ? x : y]` loaded among the ternary's tests, before its branch, is a local assigned before the statement.**
  MWCC lowers a ternary inside an expression to statements ahead of the rest of the expression, so an index written in place loads after the ternary.
  Seen here: `s32 skeleton = JetSkis[playerId].e00_...;` with `RIDER_ANIM_LAST_FRAME(skeleton, jetSki->anim)` (UpdateRiderJointSpringsMaybe, 10 wrong lines to 0).
  `jetSki->e00_...` there read `jetSki` twice in the first block, which stopped its expression propagation (register-allocation.md), so the ternary's test load of `jetSki->anim` was CSE'd with every later one (89 wrong lines in `try_variants.py`, against 42 that were all the frame).
- **One index load and one `mulli` for several fields of `Table[p->idx]`, after stores through `p`, is a pointer local to the element.**
  Seen here: `def = &BreakableDefinitions[b->type]; b->sphereRadius = def->unk0; ...` where `BreakableDefinitions[b->type].unk0` reloaded `b->type` after each store to `b` (InitBreakables, 32 wrong lines to 3); in the same function the jump table `lbl_8033C1CC[b->type]` is reloaded each time in the original too.
- **A global index reloaded after a float store into a struct array, where ours keeps it, is a store through a cast pointer.**
  MWCC knows a store to a member of a global array can't change another global, but a store through `(f32*)` may alias anything.
  Seen here: `((f32*)CurrentShots[PlayerWindowToRender].nextShots)[0] = ...` reloads `PlayerWindowToRender` and rebuilds `Cameras[...]` before the next line like the original; the same store to an `f32` member of an anonymous union over `nextShots` didn't (UpdateCameraMode12, 29 wrong lines to 12, the rest frame-only).
  So two types at one offset, written like this, is not evidence for a union.
- **A global reloaded after a loop that fills a global array, where ours reuses the local stored into it, with the array base kept in a register and walked by a copy (`addi r5, r4, 0`), is a pointer local to the array.**
  Stores through `buoys[i]` may change the global where stores to `Array[i]` can't, and `buoys[n - 1]` after the loop reuses the base register.
  Seen here: `buoys = RacingLineLap1BuoyArray;` before the loop, then `buoys[i].field = ...` and `buoys[RacingLineLap1NumBuoys - 1].rawNextIdx = 0;` (LoadRaceBuoysFromBlock, 228 masked wrong lines to 65, then registers only); a pointer that walks the array or `&Array[i]` in the loop was worse.
- **A field of an array element loaded twice around a store to a global, where ours keeps the first load, is read through a pointer local to the element.**
  A store to a global can't change `Array[i].field`, but it may change `p->field`.
  Seen here: `qv = &AnimalQvStructArray[animalIdx]; scene = qv->scenePtr; CurTexPalette = qv->texPalette; CurScenePtr = qv->scenePtr;` loaded `scenePtr` again for `CurScenePtr` like the original, where `AnimalQvStructArray[animalIdx].scenePtr` reused the register of `scene` (DrawAnimalModel, 13 wrong lines to 8, registers only left).
  The same goes for a global array read through a pointer: `lwz r3, 0(r31)` with `&Global` in a saved register, again after each store to a scalar global, is a pointer local to the array.
  Seen here: `s32* buttons = ButtonDownBitfield;` and `*buttons & PAD_BUTTON_LEFT` gave the reloads and the frame, where `ButtonDownBitfield[0]` kept the loaded value (CourseSelectMultiplayerUpdate, 102 masked wrong lines to 35).
- **A global loaded again for one compare, while the uses around it reuse the register that holds it, is a compare with a global of the other 32-bit type (`int` against `s32`, which is `long`).**
  Seen here: `DrawJetSkiCharIdx != ReplayTargetPlayer` loads the `s32` `DrawJetSkiCharIdx` again for the `cmpw`, and indexes `CurrentShots[DrawJetSkiCharIdx]` right after with the old register, once `ReplayTargetPlayer` is declared `int` (DrawJetSkisAllWindows and DrawJetSkis, 2 wrong lines to 0 each).
  `(int)DrawJetSkiCharIdx` and `(u32)DrawJetSkiCharIdx` in the compare didn't change it; `(int)ReplayTargetPlayer` did, like the declaration.
  Check the other units that declare the global: wrReplay and wrRace scored the same with `int`.
- **A global read once before a loop with a call in it, where ours reads it in each iteration, is a pointer local assigned before the loop.**
  MWCC can't move a load of a global across a `bl`, so the original's `GameStateFrameCounter & 1` before the loop was in the source there.
  Seen here: `verts = NozzleVerts[GameStateFrameCounter & 1][i][0];` and the same for the colours and texture coordinates, before a loop that calls `PSMTXMultVec`, where `NozzleVerts[GameStateFrameCounter & 1][i][0][k]` in the loop reloaded the counter for each store (UpdateJetSkiNozzleJet, 702 asm lines to the original's 572 together with the next note).
- **Nine floats loaded into registers before nine `+=` stores through the same pointer are `f32` locals, not `Vec` copies.**
  Seen here: `x0 = verts[0].x; ... z2 = verts[2].z;` then `verts[0].x += spread * (x2 + (x1 - x0) - x0) + ...`; `Vec p0 = verts[0]` copied each `Vec` to the stack with `lwz`/`stw`, and `Vec p[3]` did the same (UpdateJetSkiNozzleJet).
- **A bit test kept in a register (`rlwinm. rX` then later `cmpwi rX, 0`) for a second `if` comes from reading the field directly in both conditions, not from a local copy.**
  MWCC reused the first `held & X` across the two `if`s only when each test read `jetSki->input.held`; with `u16 held = jetSki->input.held;` (or `s32`, `u32`, `s16`) it recomputed the `rlwinm.` in the second `if`.
  Seen here: `if ((jetSki->input.held & PAD_BUTTON_X) && ... ) { ... return; } if ((jetSki->input.held & PAD_BUTTON_X) && ...)` (UpdateLookAtNearestRacerMaybe, 9 wrong lines to 5; the same in ComputeRiderLeanPoseBlendMaybe for `PAD_BUTTON_B`).
  When the original keeps one bit in a register and tests the other bits of the same `held` register again (`rlwinm. r3, r0, 0, 22, 22` once, then `cmpwi r3, 0` in every later `else if`, but a fresh `rlwinm.` for `PAD_BUTTON_A`), the kept bit was a local of its own: `held = jetSki->input.held; pressedB = held & PAD_BUTTON_B;`, with `held & PAD_BUTTON_B` written in each test the compiler recomputed it (RiderUpdateNormal, 135 masked wrong lines to 88; a `u16 pressedB` was worse, and a local for `PAD_BUTTON_A` too gave 105).
- **Loads through pointers that come before stores to an address-taken local in the original were written before those stores.**
  MWCC doesn't move a load through a pointer above a store to a local whose address was passed to a call, since they may alias.
  Seen here: in BuildRegularPose the chest midpoint `mid0x = bone6->pos.x - 0.5 * (bone0->pos.x + bone3->pos.x);` goes before `extraKey = 9; extraBlend = 1.0f; blend = 0.0f;` (those locals were passed to ComputeRiderLeanPoseBlendMaybe); with the stores first, the constants loaded and stored before the bone loads (structural diff 578 lines to 480 for three such blocks).
- **A multiply done before a `bl` in the original, after it in ours, belongs to the call before it.**
  MWCC doesn't move float work across a call, and in `x * f() + y * g()` it calls `g()` first and multiplies by `y` before calling `f()`.
  So `rand()` calls whose order looks backwards, each followed by its product, are one expression, not locals set in that order.
  Seen here: `x = forward.x * ((f32)(s32)(rand() & 0x3FF) + 1024.0f) + side.x * ((f32)(s32)(rand() & 0x3FF) - 512.0f);` matched LaunchPSFireworkShells (20 wrong lines to 0, frame included), where `a = side.x * (...); b = ...; x = forward.x * b + a;` had the right calls but other float registers; the same in RespawnRainParticles and RespawnSnowParticles.
- **The order that stack locals are loaded in for a call's arguments can follow pointer locals assigned before the call.**
  Seen here: `frameA = &frames[keyA]; frameExtra = &frames[extraKey]; frameB = &frames[keyB];` then `BlendThreeKeyPosesToBoneMaybe(jetSki, bone, frameA, frameExtra, frameB, ...)` gave the original's `lwz keyA; lwz keyB; mulli; lwz extraKey`, while the same `&frames[...]` written as arguments loaded `keyA, extraKey, keyB` (BuildRegularPose, about 20 calls, 3659 wrong lines to 2710; assigning them in the order a, b, extra scored 2870).
- **Values stored from the registers of an earlier load, where ours reloads them from a stack `Vec`, were read from the global again, not from the local copy.**
  MWCC reuses the loads of `JetSkis[w].position.x` for a second read of the same expression, but reloads `origin.x` after a struct copy, since `origin` is address-taken.
  Seen here: `origin.x = JetSkis[w].position.x; ...` then `startPos[w].x = JetSkis[w].position.x;` stored `f1` to `f3` like the original, where `startPos[w].x = origin.x;` reloaded each one (UpdateCameraMode17 and UpdateCameraMode16).
- **A field loaded once for two stores to address-taken locals, where ours loads it again after the first store, is a local copy of the field.**
  MWCC reloads `node->halfWidthMaybe` after `edgeX = ...` since `edgeX` is passed to `Normalize2D` and may alias it.
  Seen here: `halfWidth = node->halfWidthMaybe; edgeX = node->position.x - halfWidth * node->gateDirX; edgeZ = ...` (CheckCpuLookaheadOutsideCorridorMaybe, 12 wrong lines to 0).
- **The stack slots that a call's float arguments are loaded from tell the argument order.**
  Seen here: the original loaded the `aheadX`/`aheadZ` slots into `f5`/`f6`, so the call was `CheckPointOrientation(edgeX, edgeZ, prevX, prevZ, aheadX, aheadZ)`, a rotation of the three points that keeps the orientation's sign; with the point first it was 91 wrong lines (CheckCpuLookaheadOutsideCorridorMaybe).
- **A float expression used by two texture coordinates can be written out in both, not kept in a local: CSE gives it one register either way, but the local changes the scheduling and the float registers.**
  Seen here: `GXTexCoord2s16(16384.0f * (fx - dx * lbl_806910E0), ...)` and `16384.0f * ((fx - dx * lbl_806910E0) + 0.04f * ...)`, with no `s` and `t` locals, plus `rewrite_search.py`'s declaration moves, took WaveBGDrawVariantB from 303 wrong lines to 114; `rewrite_search.py` found it as "read the expression again instead of `s`" (its candidate left the dead `s = ...;` assignments in place).
  Not general: the same spelling in WaveBGDrawVariantA, where a `wobbleT` local is shared by the two vertices, changed nothing (527 with `t` locals kept, 540 with none).
- **Loads of stack structs scheduled above stores into a local array in the original, where ours keeps them below, mean the array's element addresses were not CSE'd: the later reads of the array were a loop.**
  An address like `&corners + 4` used by a store and again by a read after a call is CSE'd into a register, which makes every store through it a pointer store that later loads can't pass; a constant loop over the reads is unrolled after CSE, so its addresses don't match the stores' and the stores stay direct.
  Seen here: `for (i = 0; i < 4; i++) { LightningBoltVerts[i].x = 0.5f + corners[i].x; ... }` after twelve `corners[k].x = ...` stores and a `PSMTXMultVecArray`, where the twelve reads written out kept `right.z`, `up.y` and `dir.x` below the stores; the unrolled loop's slots also filled the frame of a `PAD_STACK(0xC)` (DrawLightningBolt, 51 masked wrong lines to 34; `mwcc_whatif.py` reversing the eleven address CSEs also gave 34).
  The products in it then matched only with `LightningBoltSizes[LightningBoltType].x` written in each, not in `w`/`h` locals (34 to 0), though the locals are propagated into the same expressions.
- **An int converted to float twice (two `xoris`/`stw`/`lfd` for one value), where the original converts it once and reuses the FPR, is an `f32` local assigned the int expression.**
  `(f32)dxA` written at each use of an `s32 dxA` is not CSEd across the conversion slots.
  Seen here: `f32 dxA = (row[gx - 1].height - row[gx + 1].height) >> 1;` in waveBG's screen-space water loops (DrawScreenSpaceWaterOverlay 426 wrong lines to 293, and its four siblings).
- **Not solved: an element address that the original doesn't CSE** (`lfs 0x8ac(r3)` in the test, `lfs 0x8b4(r3)` in its arm, `addi r3, r3, 0x8ac` for a pointer in the other arm, and offset 0 loaded again), where ours makes `&Table[p][c]` one temp and the peephole turns its first load into `lfsu`.
  Seen in UpdateCameraInputAndTargets; every spelling tried (pointer before the `if`, full expressions, inline helpers, casts) gave the `lfsu`, and its `TODO` lists them.
