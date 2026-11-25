# Loads, stores and CSE

No reordering, cache-killing calls and stores, global vs local base.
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
- **`mulli rT, rI, size; addi rT, rT, k * size; add rT, rBase, rT` is `p + k + i`, not `&p[k + i]`.**
  The index form adds first (`addi rT, rI, k; mulli rT, rT, size; add`).
  Seen here: `DrawTexturedQuad(ResultSpriteTable + 9 + JetSkis[i].character)` (and `+ 8 + rank`, `+ 47 + winner`) in DrawMultiplayerResultsScreen and DrawChampionshipResultsScreen; `&(ResultSpriteTable + 9)[i]` and `&ResultSpriteTable[i] + 9` compile the same, `&ResultSpriteTable[i + 9]` doesn't.
  A store like `ResultSpriteTable[8 + i].color = c` folds the constant into the offset either way.
- **`addi rT, rI4, 8; stwx rV, rBase, rT` is a byte offset `*(T**)(base + 8 + i * 4)`, not `((T**)(base + 8))[i]`** (which keeps `base + 8` in a register).
  Seen here: `*(AnimTrack**)(data + sizeof(AnimData) + i * sizeof(AnimTrack*)) = track;` in a function that computes every other address in bytes too (LoadAnimalAnimation, 115 wrong lines to 39 by try_variants).
- **A pointer to the element, not its field**: `add rE, rBase, rJ8; lwz r0, 0x4(rE)` is `entry = &list->entries[j]; entry->data = ...`, while `list->entries[j].data` folds the field offset into the index first (`addi r6, rJ8, 0x4; add r6, rBase, r6; lwz r0, 0x0(r6)`).
  Seen here: 71 wrong lines to 38 in `LoadSongBank`.
- **Every write in the source is in the asm.** If the asm stores the same location twice, the source wrote it twice.
  MWCC can remove redundant reads, but not always.
- **A call removes all cached loads**, and so do most stores through a pointer.
  A store to a plain local does not.
  Use this to find where the original read a field again.
  Seen here: a table indexed by a global, read after `MessageSpritePtr->descriptor = 8;` as call arguments, reloaded the global; read into `f32` locals before that store, it reused the register of the earlier load like the original (DrawChampionshipRaceHUD).
  Not solved: in DrawTimeAttackRaceHUD and DrawChampionshipRaceHUD, `frames = BuoyMissSlideFrames[window]` is tested, then `BuoyMissSlideFrames[window] != 0` is loaded again for an `if`, and the original indexes a table inside with that second load where ours reuses `frames` (3 wrong lines each; without the `frames` local everything moves).
- **A register set to `rowPointer + offset` once per outer iteration, with small displacements off it, is a pointer local to a sub-array.**
  Seen here: `addi r24, rM, 0x390` from the strength-reduced `sJetSkiViewPosMtx[i]`, then `0x0(r24)` to `0x28(r24)`, is `mtx = sJetSkiViewPosMtx[i][19];`, where `sJetSkiViewPosMtx[i][19][r][c]` at each use folded `0x390` into every displacement (UpdateJetSkiSprayParticles, 875 masked wrong lines to 660).
- **A global loaded once before a loop, where ours reloads it after each store, means the loop stores into a global array by index, not through a pointer.**
  MWCC knows that `Table[i].field = ...` can't change another global, but a store through a pointer local can.
  Seen here: `AnimalsAllEntryTable[i].length = ...; AnimalsAllEntryTable[i].addr = ...;` hoisted the `lwz` of the file size out of the loop, where `entry->length = ...; entry++;` reloaded it in each iteration; the strength-reduced pointer is the same both ways (ParseAnimalsAllHeader, 19 wrong lines to frame-only, written like its sibling ParseJsrtplusHeader).
  Seen here too, with a global as the index: `lbl_80656BFC[lbl_80691B16].x = ...; ...; lbl_80691B16++;` in a loop let MWCC keep the bound `lbl_80691B14` in a register and strength-reduce `lbl_80691B16` itself (element pointer `addi rP, rP, 0x14`, an `x` position `addi rX, rX, 50`), while still storing the global in each iteration; a `tile` pointer local, assigned elsewhere in the function, reloaded both globals and rebuilt the address in each iteration (NameEntryUpdate, 180 lines with registers masked to 92).
  Seen here too, by type: in a loop that stores `s16` fields through `WaveBGRippleGrid[i]` (a global pointer, indexed), the pointer and a `u32` flags global were loaded once before the loop, while the `s16` globals read in the loop were loaded again in each iteration, in ours and in the original; so a global the original reads once, next to `s16` globals it reloads, can still be written as a global read in the loop (WaveBGUpdateTitleScreen).
  A `WaveCell* grid = WaveBGRippleGrid;` local instead turned the indexed `sthx` stores into `sth 0x0(rP)` through CSE'd element pointers, which the original doesn't have.
- **Loads of a pointer chain scheduled above a compare and its branch, where the last load stays below, are a local assigned before the `if`.**
  Seen here: `AnimTrack* track = anims[animal->animIdx]->tracks[0]; if (animal->animIdx != animal->state && animal->animFrame >= track->numFrames - 1)` matched, where the whole chain inside the condition put every load after the branch (UpdateDefaultAnimal, 8 wrong lines to 0).
  Seen here too, above a store: the original loads `lbl_80632A70[course][weather]` before `IsGhostDataLoadedMaybe = 0;` and the `&&` chain that compares it last; `s16 courseWeather = ...;` before the store matched (CourseSelectTimeAttackUpdate, 30 wrong lines to 8; DrawWeatherSelector likewise).
- **A global index loaded once before an `if` (`lha r4, Global` above the compare), then multiplied again at each use, is an index local.**
  Seen here: `weather = WeatherOrRaceIndex;` before `if (t < 20.0) { if (...) items[weather].a = 1; items[weather].b = ...; }` matched, where `items[WeatherOrRaceIndex]` reloaded the global after the first store (CourseSelectTimeAttackUpdate, 8 wrong lines to 0).
- **`lwz a; lwz b; slwi a, 2; add b, a; slwi 1; add base` (the index summed before the base is added) is a flat `table[a * 4 + b]`.**
  A 2D `table[a][b]` adds `a * 8` to the base first, then `b * 2`.
  Seen here: `CustomColorDescriptors[character * 4 + customColorIdx]` gave the original's order, and `[character][customColorIdx]` did not (DrawMultiplayerCharSelectPickPanel, 118 wrong lines to 116; the rest was registers).
  Seen here the other way: `add base, a*6; add b*3; add c; add d` is a 3D `u8 table[2][2][3]` indexed `[dy > 0][dx < 0][(s > 0.4142f) + (s > 4.511f)]`; the flat `table[(dy > 0) * 6 + (dx < 0) * 3 + ...]` added the last two terms first (UpdateRainDroplets, 399 wrong lines to 244).
- **An inline accessor breaks load merging**: a read inside an inlined function is a separate load from a direct read of the same field.
  An extra `lwz` of a field that MWCC could have kept in a register is a hint of an inline.
  A `const` pointer parameter on an inline also stops the merge.
- **A global base vs a local base**: `lwz rX, 0xNN(rBase)` everywhere in the target, but `addi rT, rBase, 0xNN; lwz rX, 0(rT)` in ours, means the target's base was a local or a parameter and ours is the global.
  The reverse means we added a local that the original didn't have.
- **`slot->bones` loaded once for a run of stores into several of its elements, where ours loads it again after each store, is a pointer local per element (`bone8 = &slot->bones[8];`), with offsets from one base in the asm.**
  MWCC folds a pointer local that is only used for loads and stores into `0xNN(rBase)` addressing, so the asm shows no `addi` for it, and it keeps the base across the stores.
  Seen here: `bone9->pos.x = bone8->pos.x + t * bone8->dir.x; bone10->pos.x = bone9->pos.x + bone9->dir.x * DIMS.unk4;` with `bone8`, `bone9` and `bone10` locals (BuildRegularPoseDolphinMode, 180 to 133 in `try_variants.py`; BuildRegularPose, 1503 to 1474 masked lines); only `bone10` survives as a register, since it is used later.
- **`addi rT, rBase, 0xNN` for a field of a table entry, kept across statements, means the source indexes the table every time.**
  Seen here: `lbl_805A4640.dims[skeleton].unk28` in each statement gave the original's `addi` bases for 0x28, 0x34 and 0x3C, where a `dims` pointer local loads `0x28(r3)` directly (InitRiderJointsFromPoseMaybe, 132 wrong lines to 0; FillRiderJointsFromPoseMaybe with `JetSkis[playerId]` in place of a `jetSki` local, 140 to 8).
  `T* p = &Global;` propagates back into the global, so it doesn't help.
- **`addi rT, rS, 0x10; lwz 0x4(rT); lwz 0x0(rT)` for two fields of a struct embedded in another is a pointer local to the embedded struct.**
  Seen here: `dl = &DrawJetSkiCurGeom->setup; GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);` matched, where `DrawJetSkiCurGeom->setup.setupDL` folds the offsets into `0x10(r3)` and `0x14(r3)` (DrawJetSkiLod0Menu, 8 wrong lines to 2; the same `dl` for the sub-mesh lists in the loop took the last one).
  A `static inline` taking a `DisplayList*` also gives the `addi`, but rotated the registers (33 lines).
- **The original computes `(i + 1) * 4 + 4` and `(i - 32) * 8` from `i` in each iteration, where ours folds them into a strength-reduced pointer** (not solved).
  Seen here: in CopyJsrgeousToARAM, `*(u32*)((u8*)file->addr + (i + 1) * 4 + 4)` gave the original's loads of the header where `offsets[i + 1]` of a struct (or `((u32*)addr)[i + 2]`) folded them (156 to 138), and `JsrtplusAramFiles[(s32)(i - 32)]` gave the rest (138 to 6), but `i` is unsigned (`cmplwi`), and an `s32` or `int` `i` is worse (140).
- **A chained assignment reuses the value without a reload**: `stw r4, 4(r8); stw r4, 0(r7)` comes from `a[i] = b[i][1] = f(...)`.
  Seen here: two statements, with the second reading `b[i][1]` back, added a `lwz` (CreateCardSaveFile).
  Seen here the other way: `VelX = VelY = VelZ = 0.0f;` stores Z, Y, X and then reloads `VelX` for a later read, while `VelZ` is propagated as 0; three statements folded everything to a constant (InitAnimals, 37 wrong lines to 0).
- **`pos += vel = expr` computes the sum before it stores `vel`**: `fmuls f1, ...; fadds f0, f2, f1; stfs f1, vel; stfs f0, pos`, with `pos` loaded before the product.
  Seen here: `animal->position.x += animal->velocity.x = lbl_806913F8 * SinTable[...]`; two statements (`vel = ...; pos += vel;`) stored `vel` first and reloaded it (UpdateOrcaAnimal 38 wrong lines to 14, then UpdateFishAnimal).
- **An expression written out twice is computed once across a store to a named global**: a store to `glob` doesn't kill a load of another named global like `SinTable[k]`, so the repeated `(400.0f + 200.0f * SinTable[k])` is one CSE.
  Seen here: `glob1 = x + SinTable[a] * (400.0f + 200.0f * SinTable[k]); glob2 = z + SinTable[b] * (400.0f + 200.0f * SinTable[k]);` matched, where a `radius` local set before both scheduled the loads in another order (UpdateOrcaAnimal, 142 wrong lines to 38).
- **A distance computed before an `&&` chain is a local set before the `if`**: the `fsubs`/`fmuls` of `dx*dx + dz*dz` are scheduled among the `lha`/`cmpwi` of the first tests.
  Seen here: `distSq = ...; if (state > 2 && state < 6 && distSq < 4000.0f * 4000.0f)`; with the sum inside the condition, it was computed after the integer tests (UpdateOrcaAnimal, 14 wrong lines to 0).
- **Fields loaded before the first test of an `||` chain are locals set before the `if`.**
  Seen here: the original loads both racers' `character` before it tests `RaceControlModeMaybe`; `s32 character = jetSki->character; s32 otherCharacter = other->character;` at the top matched, where the fields read inside the condition were loaded after the first branch (TriggerOvertakeWaveMaybe, 4 wrong lines to 0).
  Seen here: `speedDiff = fabsf(a->curSpeed - b->curSpeed);` set before a `dot` local, both used in the next `||` condition, gave the original's load order (`curSpeed` first); with `fabsf(...)` in the condition, the dot product's loads came first (TriggerRivalBumpDodgeMaybe, 77 wrong lines to 53).
- **A value used in both branches of an `if` is computed before it, ahead of a call or `sqrtf`**: `fsubs f0, f28, f2` (reusing the `position.y` loaded for the test) at the top of a branch that calls the inline `sqrtf`.
  Seen here: `dy = targetY - animal->position.y;` before `if (type == PIGEON) { ... sqrtf ...; y += d != 0.0f ? dy * ... : 0.05f * dy; } else { y += 0.05f * dy; }`; with `targetY - animal->position.y` written in each use, `position.y` was loaded again after the `sqrtf` (UpdateBirdAnimal).
- **An `extrwi` of a global scheduled above a branch whose arms only set a constant is a read written before the `if`.**
  Seen here: `level = (WaveBGStateFlags >> 8) & 0xFF; if (WaveBGStateFlags & 2) step = 0x20; else step = -0x20; level += step;`, and the same for the substick step, where `level = ((WaveBGStateFlags >> 8) & 0xFF) + step;` after the `if` loaded the flags below the branch (WaveBGUpdateTitleScreen, 167 wrong lines to 152).
- **A conversion and divide scheduled among the tests of an `if` that doesn't use them is a local set before the `if`.**
  Seen here: the original converts `MusicVolSetting` and divides by `127.0f` before the `cmpwi` that picks the bar sprite, then multiplies by `12.0f` after it; `level = MusicVolSetting / 127.0f;` before the `if`, with `i < 12.0f * level` in the loop, matched, where the whole expression in the loop condition was computed after the `if` (AudioSettingsDrawValues, 187 wrong lines to 85, then 0 with the frame).
- **A chained store of one constant stores the rightmost target first.**
  Seen here: `li r0, 0x30; stb r0, 0x17(r1); stb r0, 0x16(r1)` is `str[6] = str[7] = '0';`, and `str[7] = str[6] = '0';` swapped the two `stb`s (DrawHudTotalTime, DrawHudLapTime, DrawClassificationRaceTime).
- **`addi rZ, rA, 8` kept for a later `lfs 0x0(rZ)`, while an earlier load uses `0x8(rA)`, is a repeated array expression with no pointer local.**
  The address stays CSE'd across a store that kills the CSE of the loaded value, so `x` is reused from its register and `z` is loaded again.
  Seen here: `Table[CourseId][i][2]` written out each time matched, and a pointer local dropped the `addi` (DrawAspenLakeMistMaybe, 3 wrong lines to 0).
- **`addi; cmpw; stw` with no load back is a compound assignment inside the condition.**
  Seen here: `if ((ctx->currentLapTimeMs += 33) >= MAX)` keeps the sum in a register, and `ctx->currentLapTimeMs += 33; if (ctx->currentLapTimeMs >= MAX)` stores it and loads it back (`stw; lwz; cmpw`); `-=` compared with 0 gives `subic.` (UpdatePlayerStuntModeProgress, UpdatePlayerRaceProgress).
  Seen here with a float: `if ((jetSki->animBlendFactor += jetSki->animBlendStep) >= 1.0f)` gave `fadds f1; stfs f1; lfs f0, 1.0f; fcmpo f1, f0` with no load back (UpdateRiderAnimation).
- **A field read once and then kept across a macro's ternary can be a parameter reused as a local.**
  Seen here: `anim = jetSki->anim;` into the unused `anim` parameter kept the anim in `r3` for the `IS_TRACKED_RIDER_ANIM(anim) ? anim : ...` of `RIDER_ANIM_LAST_FRAME`, where `jetSki->anim` in the macro loaded the field again in the ternary's arm (AwardStuntTurboMaybe, 15 wrong lines to 12).
  Not solved in wrRiderAnim: the original tests `anim` in a register for the `IS_TRACKED_RIDER_ANIM(anim) ? anim : 0` of `RIDER_ANIM_LAST_FRAME` and writes the ternary's result back into that same register.
  With the local `anim` in the macro, ours copies it to another register first (`mr r7, r5`, and every register of the case differs); with `jetSki->anim` in the macro, the registers match but the first operand loads the field again (SmthAnim_8007153c, CheckJetSkiCrash).
  A `static inline` that reassigns its parameter, `if (!tracked) anim = 0;`, an `s32` local, and `(anim = jetSki->anim)` inside the `||` chain with `anim` in the macro didn't fix it.
  Solved where `anim` has an earlier definition: `anim = jetSki->anim;` at the top for a first test, then `anim = jetSki->anim;` again before the macro, wrote the ternary back into `anim`'s register with no `mr` (RiderUpdateRetireMaybe, 5 wrong lines to 0; RiderHeelClickerAnimFrame with `anim` passed to a call first).
  A dead earlier assignment doesn't count; in functions with no earlier use (RiderOvertakeWaveAnimFrame) only a fabricated copy of `frame` into `anim` matched.
- **A `lis; addi` per element where ours adds offsets to one base are separate objects, not one array.**
  Seen here: `&lbl_8033C3B8[2]`, `[1]`, `[0]` and `[3]` came out as `addi rN, rBase, 0x80`... from one base, and four `extern WorldOBB` objects (dtk had already split them, 0x40 bytes each) gave the original's four addresses (InitBreakables, 107 wrong lines to 32).
  Check `symbols.txt` for a symbol at each element's address before writing an array of another TU's data.
- **The address of the second element kept in a register across a call, where the original recomputes it from the pool base, is two objects, not a 2-element array.**
  Seen here: with `Vec JetSkiLightPos[2]`, `&JetSkiLightPos[1]` passed to `PSMTXMultVec` stayed in a callee-saved register and `[1].x` was read through it; two globals `Vec JetSkiLight0Pos, JetSkiLight1Pos` (like the weather's `jetSkiLight0Pos`/`jetSkiLight1Pos` fields) matched, 14 wrong lines to 0, in the same pool (SetupJetSkiLighting).
- **One index load and one `mulli` for several fields of `Table[p->idx]`, after stores through `p`, is a pointer local to the element.**
  Seen here: `def = &BreakableDefinitions[b->type]; b->sphereRadius = def->unk0; ...` where `BreakableDefinitions[b->type].unk0` reloaded `b->type` after each store to `b` (InitBreakables, 32 wrong lines to 3); in the same function the jump table `lbl_8033C1CC[b->type]` is reloaded each time in the original too.
- **A global index reloaded after a float store into a struct array, where ours keeps it, is a store through a cast pointer.**
  MWCC knows a store to a member of a global array can't change another global, but a store through `(f32*)` may alias anything.
  Seen here: `((f32*)CurrentShots[PlayerWindowToRender].nextShots)[0] = ...` reloads `PlayerWindowToRender` and rebuilds `Cameras[...]` before the next line like the original; the same store to an `f32` member of an anonymous union over `nextShots` didn't (UpdateCameraMode12, 29 wrong lines to 12, the rest frame-only).
  So two types at one offset, written like this, is not evidence for a union.
- **A global loaded again for one compare, while the uses around it reuse the register that holds it, is a compare with a global of the other 32-bit type (`int` against `s32`, which is `long`).**
  Seen here: `DrawJetSkiCharIdx != ReplayTargetPlayer` loads the `s32` `DrawJetSkiCharIdx` again for the `cmpw`, and indexes `CurrentShots[DrawJetSkiCharIdx]` right after with the old register, once `ReplayTargetPlayer` is declared `int` (DrawJetSkisAllWindows and DrawJetSkis, 2 wrong lines to 0 each).
  `(int)DrawJetSkiCharIdx` and `(u32)DrawJetSkiCharIdx` in the compare didn't change it; `(int)ReplayTargetPlayer` did, like the declaration.
  Check the other units that declare the global: wrReplay and wrRace scored the same with `int`.
- **An `sda21` `lwz` of a table's base where ours builds it with `lis; addi` is a pointer global, not an array.**
  Seen here: `AnimalDefinitions` is a 4-byte `.sbss` pointer, which wrGhost declared right and wrCollision as `AnimalDefinition[]` (CollideProbeWithAnimalSpheres); `symbols.txt` gives the size.
- **`li rX, Sym@sda21` (or an `sda21` load) where ours builds `lis; addi` can be a small array declared without a size.**
  `extern s8 CameraCutFlag[];` is addressed with `lis; addi`, since MWCC can't know it fits in `.sdata`; `extern s8 CameraCutFlag[4];` gives the original's `li r3, CameraCutFlag@sda21; stbx` (SetEndOfRaceCameraShot, 5 wrong lines to 0).
- **A global read once before a loop with a call in it, where ours reads it in each iteration, is a pointer local assigned before the loop.**
  MWCC can't move a load of a global across a `bl`, so the original's `GameStateFrameCounter & 1` before the loop was in the source there.
  Seen here: `verts = NozzleVerts[GameStateFrameCounter & 1][i][0];` and the same for the colours and texture coordinates, before a loop that calls `PSMTXMultVec`, where `NozzleVerts[GameStateFrameCounter & 1][i][0][k]` in the loop reloaded the counter for each store (UpdateJetSkiNozzleJet, 702 asm lines to the original's 572 together with the next note).
- **Nine floats loaded into registers before nine `+=` stores through the same pointer are `f32` locals, not `Vec` copies.**
  Seen here: `x0 = verts[0].x; ... z2 = verts[2].z;` then `verts[0].x += spread * (x2 + (x1 - x0) - x0) + ...`; `Vec p0 = verts[0]` copied each `Vec` to the stack with `lwz`/`stw`, and `Vec p[3]` did the same (UpdateJetSkiNozzleJet).
- **A bit test kept in a register (`rlwinm. rX` then later `cmpwi rX, 0`) for a second `if` comes from reading the field directly in both conditions, not from a local copy.**
  MWCC reused the first `held & X` across the two `if`s only when each test read `jetSki->input.held`; with `u16 held = jetSki->input.held;` (or `s32`, `u32`, `s16`) it recomputed the `rlwinm.` in the second `if`.
  Seen here: `if ((jetSki->input.held & PAD_BUTTON_X) && ... ) { ... return; } if ((jetSki->input.held & PAD_BUTTON_X) && ...)` (UpdateLookAtNearestRacerMaybe, 9 wrong lines to 5; the same in ComputeRiderLeanPoseBlendMaybe for `PAD_BUTTON_B`).
- **Loads through pointers that come before stores to an address-taken local in the original were written before those stores.**
  MWCC doesn't move a load through a pointer above a store to a local whose address was passed to a call, since they may alias.
  Seen here: in BuildRegularPose the chest midpoint `mid0x = bone6->pos.x - 0.5 * (bone0->pos.x + bone3->pos.x);` goes before `extraKey = 9; extraBlend = 1.0f; blend = 0.0f;` (those locals were passed to ComputeRiderLeanPoseBlendMaybe); with the stores first, the constants loaded and stored before the bone loads (structural diff 578 lines to 480 for three such blocks).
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
- **`lis rH; lwz rX, Sym@l(rH)` for the first field of a global, where ours builds `lis; addi` and loads `0x0(rT)`, can be a local copy of that field that the original uses less than ours.**
  Seen here: with `offsets = courseEnvFileContents[0].addr` read for two offsets, passing `(u8*)courseEnvFileContents[0].addr + buoysOffset` to the call matched, where `(u8*)offsets + buoysOffset` built the address with `addi` (InitRaceLayoutFromEnvFile, 6 wrong lines to 0; the next call already re-read the global).
- **`add rT, rBase, rIdx; lwz rX, 0(rT)` where ours has `lwzx rX, rBase, rIdx` can come from the spelling of the constant: `!= 0xFFFFFFFF` against a `u32` field, not `!= (u32)-1`.**
  Seen here: the "next stream" test in SndStreamFree (6 wrong lines to 0) and SndStreamDeactivate (21 to 0, with `u32 i`; `s32 i` was a worse lead from rewrite_search).
  SndStreamActivate in the same file matches with `(u32)-1`, so the original mixed both spellings.
  Not solved: SndStreamFrq still rotates its registers with either spelling.
- **Stores at small offsets from a second register (`addi r9, r10, 0x750` then `stw r0, 0x1E0(r9)`) next to stores at full offsets from the struct (`stw r0, 0x930(r10)`) are a pointer local to an array member, used for some of the accesses only.**
  Seen here: `RiderJoint* joints = jetSki->riderJoints;`, with the first four stores through `jetSki->riderJoints[N]` and the rest through `joints[N]` (SetRiderJointModesForAnimFrame); with `jetSki->riderJoints[N]` everywhere, MWCC used one base register for all and 49 lines were wrong instead of 2.
