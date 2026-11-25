# Register allocation: case log

Cases from single functions, grouped by the source change that fixed them.
The last five sections are in [regalloc-case-log-2.md](regalloc-case-log-2.md) and [regalloc-case-log-3.md](regalloc-case-log-3.md).
Find the section for your diff's symptom and skim its bold lead-ins.
Read [register-allocation.md](register-allocation.md) first: it has the method and how MWCC colours registers.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

Sections, in the order to try them:

- [Statement order and splitting](#statement-order-and-splitting): try this first when the instructions match but the registers or the load order differ: it is cheap.
- [Named locals: add, remove, reorder](#named-locals-add-remove-reorder): when a value's register is too high or too low: a named local ranks below every temp, and declaration order sets the rank among locals.
- [Pointer locals vs indexing](#pointer-locals-vs-indexing): when an address `addi`/`mr` differs, or a base or element pointer is in the wrong register: switch between `Array[i].field`, a pointer local and the global.
- [Parameters](#parameters): when a parameter's register or its entry copy differs.
- [Loop counters](regalloc-case-log-2.md#loop-counters): when later loops have the wrong registers, or counters spill to the stack.
- [Types](regalloc-case-log-2.md#types): when a `clrlwi`/`extsh`/`addc` appears or vanishes, or registers move with no other difference.
- [Expression spelling](regalloc-case-log-2.md#expression-spelling): when the same operation comes out with other steps or another operand order.
- [Clamps and ternaries](regalloc-case-log-3.md#clamps-and-ternaries): when the `mr`/`fmr` around a compare and a branch is in another place.
- [Assignment in a condition](regalloc-case-log-3.md#assignment-in-a-condition): when a value is compared right after it is stored, with no reload.

## Statement order and splitting

Try this first when the instructions match but the registers or the load order differ: it is cheap.

- **The asm's load order is not the source's.**
  The scheduler moves loads, but the colouring keeps the source order, so swapping two statements can fix the registers and leave the instructions in the same order.
  Seen here: `positions = ...; colors = ...;` matches although the asm loads `colors` first (UpdateSplashParticles), and `NumStuntRings++; total = ++NumBreakables;` matches although the asm stores `NumBreakables` first (LoadStuntRingsFromBlock).
  Try this before temps or aliases: it is cheap, and in UpdateSplashParticles it beat every spelling with extra pointer variables.
- **Loads for the next value scheduled above a store in the original: compute that value before the store.**
  Seen here: `cx = jetSki->position.x + ...; dx = -4.0f * jetSki->upDir.x + (...) - cx; slot->bones[18].pos.x = cx;` loaded `upDir.x` once for both, where storing `pos.x` first reloaded `upDir.x` and `pos.x` after the store (BuildHoldOnPose, 1057 wrong lines to 981 for three such pairs).
- **A pointer local whose address is computed before the first store in the original is an initializer.**
  Seen here: `CourseSelectDifficultyState* state = &CourseSelectStates[RecordsDifficulty];` matched, where `state = ...;` after the first `CurrentMenuSpritePtr->color1 = ...;` store scheduled the `lha`/`mulli` after it (RecordsDrawCourseTitle, 20 wrong lines to 0).
- **`x = ++x % n`**: a store of `x + 1` followed by a modulo of the same value without reloading it (wrBreakable `NextFragment`).
  `x++; x = x % n;` reloads, `x = (x + 1) % n` stores once.
- **Values computed before the statements that store them**: a `mulli` for `% 60` and `% 1000` ahead of the first `stb` means `secs = ...; ms = ...;` come first, followed by the stores (DrawOpeningRecordTime: 64 wrong lines to 0).
  Seen here too: `min = timeMs / 1000 / 60; sec = timeMs / 1000 % 60; frac = timeMs % 1000;` before the `str[i] = ...` stores matched DrawHudTotalTime (43 wrong lines to 0, where only `sec` and `frac` were locals), DrawHudLapTime and DrawLapSplitDiff; the divisions written in each store got 116 by try_variants, `sec` and `frac` alone 58, all three 34 (DrawClassificationRaceTime).
- **Stores out of source order**: two assignments in a row can come out in the other order.
  Independent stores of constants to globals can also be reordered by the scheduler: four settings stores in ResetGameDataToDefaults matched with six different source orders, so the first one that matches is not evidence of the original order.
- **A constant stored twice gets the lower register when its first store is later in the source.**
  `li r3, 4; li r5, 0xc; stw r3, A; lis r4, 0x6000; sth r5, B; stw r4, C; stw r3, D` (the asm stores `A` first) matched only with `B = 12; C = 0x60000000; A = 4; D = 4;`, where `A = 4; B = 12; C = ...; D = 4;` swapped r3 and r5.
  Seen here: the "back to the menu" transition (`TransitionStateMaybe`, `ScreenTransitionFlags`, `lbl_80690FF0`, `ScreenTransitionNextMenu`) in SaveGhostScreenUpdate, ResultStateUpdate and ChampionshipResultsUpdate (5 wrong lines to 0 each); try_variants over all 120 orders found two that match.
  The source order of such stores also picks the registers of the constants.
  Seen here: permuting the order brought UpdateSaveSlotSelect from 41 wrong lines to 0 and MemCardInit from 20 to 6: `li` registers rotate when a store of one constant is moved past another.
  When the registers of `x = Global; y = -1;` look swapped, try swapping the statements (IntroMovieUpdate: `NextGameState = lbl_80690FF0; TransitionStateMaybe = -1;` gives `sth` before `stw`).
- **`a[i] = c++;` vs `a[i] = c; ... c++;`**: an `mr r0, rC` before the store means the increment is a separate statement (PollPadsAndMapControllers).
- **A statement computed early shows in the `subfic` order**: `k = 2 - j;` at the top of a loop, before a clamp, with `k * 2` at the uses, matched where `(2 - j) * 2` at the uses did not (RewardStateInit).
- **One load used for a store and a later sum** is `x = a[i].x; p->x = x; ... p->v = x + v;`, with the sums computed before their stores (ApplyImpactVelocityToFragmentsMaybe).
- **Locals for values that are both computed before their stores**: `dx = a.x - b.x; dz = a.z - b.z; a.x = b.x; a.z = b.z;` is what the original's load order shows, where interleaving each store gave `lfsu` (CpuUpdateTargetNode).
- **`x++; x %= n;` on a local keeps `x` in one register** (`addi r5, r5, 1; divw r0, r5, r4`), where `x = (x + 1) % n;` puts `x + 1` in another (AssignRandomCpuProfiles).

## Named locals: add, remove, reorder

When a value's register is too high or too low: a named local ranks below every temp, and declaration order sets the rank among locals.

- **A random index in a local fixes the register of the table load.**
  Seen here: `SetRiderAnim(playerId, Table[rand() & 3], ...)` loaded the byte into `r0` and sign-extended it into `r4`, where the original loads into `r4`; `i = rand() & 3;` first matched (RiderUpdateRewardCeremony, 2 wrong lines to 0).
  A cast, `% 4`, `*(Table + ...)` and an `s8` local for the element didn't help; an `s32` local for the element did too.
- **A local for a derived value adds a truncation.**
  `s16 cx = fbWidth / 2; left = cx - w / 2; right = cx + w / 2;` gave an `extsh` that the original lacks; writing `fbWidth / 2` in both expressions matched (DrawFreeRoamCompass).
- **Flag locals tested in ternaries can swap their registers.**
  Seen here: `mirrorT = wrap & 8; scaleT = mirrorT ? 2.0f : 1.0f;` and the same for `mirrorS` had the two in swapped registers in every declaration order; writing `(wrap & 8) ? ...` at each use matched, with `wrap` an `s32` for the original's `cmpwi` (SetStaticMaterialTextures).
- **Locals for loop-invariant tests rotate the callee-saved registers.**
  Seen here: `hasClr0 = fmt & 4; hasClr1 = fmt & 8; numTex = (fmt >> 4) & 0xF;` before two loops gave the same instructions with rotated registers; writing `(fmt & 4)`, `(fmt & 8)` and `((fmt >> 4) & 0xF)` in the conditions matched SetupSubMeshVtxDesc and SetSubMeshVtxDescFmtAndArrays (18 and 50 wrong lines to 0).
  MWCC hoists the expressions out of the loops either way, but as temps they rank above the named locals.
  The permuter pointed at it by reusing one variable for two of these values.
- **A named local fixes a compare's operand order.**
  `a / n != next` always gave `cmpw next, a` in either order; `cur = a / n; next = ...; if (cur != next)` gave `cmpw cur, next`.
  Locals in an inner block moved the stack objects by 4 bytes, locals at the top of the function did not (CreditsStateUpdate).
- **Declaration order with initializers** moved callee-saved registers in wrStream's callbacks: `AudioStream* s; s32 size; int done; BOOL enabled;` matched where `int done = 0; AudioStream* s = ...` did not.
- **Locals for fields that are read twice can fix swapped float registers.**
  Seen here: `sx = wall->start.x; sz = wall->start.y;` used in both dot products matched `GetPointPenetrationInWalls`, where reading the fields in each expression swapped two FPRs; Ghidra's output had those locals too.
- **`j + i` vs `i + j` and the order of `int j; int i;`** together fixed swapped counters where neither did alone (FFTInitBitReverseTable), and `p` before `i` in the declarations together with the statement order fixed another (RespawnTumblingParticles).
  So when one change does nothing, try it in combination with the others.
- **A field read twice instead of a local, and an `s16` index.**
  Seen here: `u8 dive = field; if ((s8)dive != 0 ...) switch ((s8)dive)` became `if (field != 0 ...) switch (field)`, and `s8 id` became `s16 id` for an `s8` field used as an index; together 38 wrong lines to 0, each alone did not (CpuFullDrive).
- **Not solved: a value that gets a higher register than the temps around it.**
  Seen here: `committed = jetSki->committedCharacter;` before `c = NextGameState == 10 ? 0 : committed;` gives `committed` r6 and the temps r7 and r8, where the original has the temps in r6 and r7 and `committed` in r8 (UpdateJetSkiPhysicsParamsAndTricks).
  `c = jetSki->committedCharacter; committed = c; c = NextGameState == 10 ? 0 : c;` fixes every register (38 wrong lines to 2), but leaves one extra `addi r0, r8, 0` before the branch.
  Declaration order, `u32`/`int`, a chained assignment and an inner block didn't help.
- **A field of a global compared several times, in a higher register than a local gets: write the field each time, with no local.**
  The compiler keeps the byte in a CSE temp, and a temp is coloured differently from a named local.
  Seen here: `SkyFeatures[CurWeatherParams->skyId][24] != 0 && (CourseId != 1 || CurWeatherParams->skyId != 7) && ...` keeps the byte in `r5`, while `u8 skyId` shared `r4` with the pointer (DrawRace_Sky, 32 wrong lines to 0).
- **A float local for one step of an expression moves the registers around it.**
  Seen here: `fog = 1.0f - powf(...); a = 0.5f + 255.0f * fog;` took 10 lines off the same expression written inline, and `fog = powf(...)` or `fog = 255.0f * (1.0f - powf(...))` did not (DrawRace_Sky, 42 to 32).
- **A float that is updated in a loop (a running best) and gets a low register is declared last.**
  Seen here: `f32 bestT = 2.0f;` moved from the top of the declarations to below the loop's temps took UpdateCameraShotTriggers from 92 wrong lines to 40 in `try_variants.py`; the original has it in `f0`, below every temp.
- **A named temp for a common factor, declared after the value it multiplies, fixes two swapped FPRs.**
  Seen here: `u = 1.0f - t; threeT = 3.0f * t; b1 = threeT * u * u; b2 = threeT * t * u;` matched GetCubicBezier (16 wrong lines to 0), where `3.0f * t * u * u` written out, or `threeT` declared before `u`, swapped the registers of `u` and `3t`.

- **Declaration order of float locals moved every float register in a leaf loop.**
  Seen here: `f32 bestDistSq; f32 distSq; f32 dx; f32 dz;` matched the registers where `dx; dz; distSq; bestDistSq` had most of them wrong (FindRacingLineBuoyIndexAheadOfPlayer, 102 to 44 in `try_variants.py`, the rest was the frame).
  Every order with `bestDistSq` and `distSq` declared before `dx` and `dz` scored the same.
- **Declaration order decides which counters get the low volatile registers in a long function.**
  Seen here: `s32 found; s32 done; s32 seconds; s32 inAir; s32 i; s32 j; s32 total; s32 cleared;` took TutorialCheckSuccessConditionsMaybe_800e5298 from 41 wrong lines to 5, where `i` and `j` declared first swapped a loop's `found` and `i` and the counters of a nested loop.
  Six other orders did nothing.
- **Two loaded fields swapped between `f0` and `f1` in a chain of tests on them: drop the locals and read the fields in each test.**
  Seen here: `f32 x = animal->position.x; f32 z = animal->position.z;` used in ten circle tests put `x` in `f0` and `z` in `f1`, the reverse of the original, and so did declaring `z` first (8 wrong lines left); a macro on `animal->position` in each test matched, MWCC loads each field once anyway (IsTutDolphinInBlockedArea).

- **A loop written inside a small `static inline` helper, with its own local, vs the same loops written in the caller**: the helper's local gets its own rank, and the registers of the caller rotate.
  Seen here: SeqStop (seq.c) with two `for (n = ...; n != NULL; n = n->next) VoiceKillSound(n->id);` loops in the `case 1:` body had its offset, instance pointer and `n` one register too high (41 wrong lines); the same loops in `static inline void KillNotes(SEQ_INSTANCE* seq)`, as in the reference decomp, matched (SeqPause too).
- **A pointer kept in a callee-saved register through several calls (`lwz r26, 0x4(r27)`, then `lwz r4, 0x4(r26)` before each call) is a named local, where ours reloads it from the row each time.**
  Seen here: `anims = RiderAnimSets[skeleton]; anim = anims[1];` before three `JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[19]->frames, ...)` calls, then `anim = anims[0];` for the rest, took BuildHoldOnPose from 950 wrong lines to 750; with `anims[1]->tracks[...]` in each call the row pointer took the saved register instead.
- **An `fmr` before the inline `sqrtf`'s zero test, or in its `x <= 0` path, where the original has none: the argument's variable lives on after the call, or is shared with code where it does.**
  The original puts the result in the argument's register when that variable dies at the call.
  Seen here: BuildHoldOnPose tests two shoulder bones against their reach with the same code, and the original keeps the second length for a later (buggy) `sqrtf`; a separate variable for the second test (734 to 615 wrong lines), then `t = dx * dx + dy * dy + dz * dz; ... t = k / sqrtf(t);` for the first (615 to 516) removed the copies, while `lenSq` for the first, also used by the leg code, kept them.
  Not solved in the same function: the first leg test and the first clamp still have an `fmr`, and the other variable choices tried there moved more lines than they fixed.

## Pointer locals vs indexing

When an address `addi`/`mr` differs, or a base or element pointer is in the wrong register: switch between `Array[i].field`, a pointer local and the global.

- **A row pointer indexed by the loop counter, `row[x] = f(x, y);`, vs a pointer that walks, `out = row + 1; *out++ = f(x, y);`**: the same `stb; addi` loop, but the indexed form put the pointer in the register of the row's base, as in the original.
  Seen here: in AudioVisualizerCopyTextureToWork (inlined in AudioVisualizerInit and AudioVisualizerUpdate), 25 and 54 wrong lines to 19 and 36; it helped UpdateBlurWaveform's copy loop too (135 to 128).
- **An element pointer that steps by `sizeof` in a callee-saved register below the loop's other pointers can be assigned at the top of the loop body.**
  Seen here: `for (i = 0; i < 4; i++) { n = &StuntScoreNotifications[player][i]; ... }` gave the original's `addi r27, r27, 0x1c` with `n` in r27, where `n = StuntScoreNotifications[player]; for (...; i++, n++)` put `n` in r23 below four other values (DrawStuntScoreNotifications, 48 wrong lines to 0 on the try_variants scale; indexing every access was 92).
- **Float loads from a `Vec` field in another order can be a `Vec*` local to that field.**
  Seen here: `forward = &jetSki->forwardDir;` for the probe positions in ResetJetSki, 5 wrong lines to 4 and a permuter score of 220 to 20 (found by the permuter).

- **The same `addi rB, rJ, offset` twice in one function can be two pointer locals to the same array.**
  Seen here: ReseedHullIfMisoriented has `p = jetSki->hullPoints` for its tests and `q = jetSki->hullPoints` for the loop that follows, which took it from 23 wrong lines to 4 in two steps (two `lfs` scheduled one place off are left); indexing `jetSki->hullPoints` directly was worse (29).

- **`Array[i].field` vs a pointer local**: indexing a global array directly (`Fragments[i].pos.x`) lets MWCC strength-reduce it into a pointer in a saved register, set up with a single `addi`.
  A `frag = &Fragments[i]` or `frag++` local gives an extra `mr` and other registers (wrBreakable's UpdateBreakableFragments and BuildFallingChunkMatrices only matched with plain indexing).
- **`Array[Global] = v` instead of pointer locals**: `PlayerPadIdxMaybe[NumPads] = NumPads;` gave the original's registers in a conditional store loop, where `*p++` did not (PollPadsAndMapControllers).
- **`addi rA, rP, off` used only by a store, next to a load `off(rP)`**: the left side was written through an expression that MWCC keeps as an address, and the load is a separate statement.
  Seen here: `u16 timer = scene->objs[i]->t; scene->objs[i]->t = (timer + step) % n;` matches, where a `GeomStruct* obj` local has no `addi` and a single expression swaps the operands of the `add` (AdvanceQvTexAnim).
  The same shape is in `SpawnJetSkiSparkleParticles` (`alive`), not solved yet.
- **A pointer local to a field also gives `addi rA, rP, off` next to a load `off(rP)`**, because copy propagation folds the load back into `off(rP)`.
  Seen here: `timer = &obj->t; *timer = (*timer + 16) % n;` swapped two registers into place where a `u16 timer` value did not, and only with `u16* timer` declared second (UpdateCourseSceneAndCulling: 12 wrong lines to 0).
  A named local is coloured after the compiler's temps, so when an address temp takes the lower register in ours and the higher in the original, it may be a named pointer.
  This one is doubtful: the near-identical loop in `AdvanceQvTexAnim` gets 10 to 16 wrong lines with the pointer and only matches with the `u16` value, so the pointer may be matching by accident.
- **A field offset folded into a hoisted array base** (`addi rB, rArr, 0x2ff` once, then `lbzx r0, rB, rIdx` at each use) means two reads of the same field of `Array[i]` and `Array[j]`.
  The original's `add r3, rArr, rIdx; lbz r0, 0x2ff(r3)` came from a pointer to the element: `ctx = &RaceContexts[id]; if (ctx->raceFinished == 0)` fixed both reads (CpuUpdatePostFinishThrottle, 11 wrong lines to 2).
  `(&A[i])->f` and `(A + i)->f` don't change anything, only a separate statement does.
- **A temp vs a named pointer local**: a callee-saved register shared with a later temp means the value was a temp too.
  Seen here: `node = &CpuBuoyArray[idx]` took r30 where the original has r31; indexing `CpuBuoyArray[idx].field` each time, the way the rest of the file is written, matched (UpdateCpuRacingLineNodes).
- **A short-lived pointer local can be wrong even if every load matches.**
  Seen here: indexing `RaceContexts[racer].raceFinished` and `RaceContexts[racer].retireStatus` directly instead of through `RaceContext* ctx`, and writing `PadStatus[PlayerPadIdxMaybe[PlayerWindowToRender]].triggerRight` out at each use instead of through `status`, let the compiler share the address and took the function from 42 wrong lines to 11 (PlayerControlJetSki).
- **A loop pointer and counter in each other's registers, with the same setup (`addi rP, rB, off; li rI, 0`), can be `p = &Array[i];` at the top of the body instead of `p = Array;` and `p++`.**
  Seen here: three loops of NameEntryUpdate (`tile = &lbl_806568B4[i];`, `tile = &lbl_80656BFC[i];`), 543 masked wrong lines to 474 by try_variants.
  Seen here too: the stores of a grid loop written `lbl_806568B4[idx].targetX = ...` with no pointer local put the element pointer and the `x` counter in the original's registers (NameEntryUpdate, 444 to 364).
- **A loop pointer set up with no copy before the loop is `Array[i]`, even when the loop reads many fields.**
  Seen here: `Cameras[i].camPos.x` and `SunVisible[i]` matched, and `Camera* cam` with `cam++` added a `mr` and put the setup in another order (UpdateSunVisibility, 83 wrong lines to 0).
  Seen here too with a pointer parameter: `items[i].state`, `items[i].progress`... in every case of a `switch` matched, where `items->` with `items++` at the end of the loop gave the right instructions with the parameters and the pointer in other registers (MenuItemsHighlightUpdate, 98 wrong lines to 0 on the try_variants scale; its sibling MenuItemsHighlightInit matches with `items++`).

- **`add rT, rBase, rOff` then `addi rS, rT, 0` at entry, with the first field load through `rT`, is the first field read through the array, not the new pointer.**
  Seen here: `JetSki* jetSki = &JetSkis[playerId]; s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;` built the pointer straight into its saved register, where `skeleton = jetSki->e00_...` added the copy (BuildCowboyPose, BuildBulletPose, BuildFlipSubPose and BuildBackwardsPose of wrRiderStuntPose, 4 wrong lines to 0 each, found by try_variants).
- **A global's address in a callee-saved register for only part of a function is a pointer local used there, and the global everywhere else.**
  Seen here: the original keeps `&JetSkis[0]` in r31 through the lesson `switch`, reuses r31 for a constant 1 in one branch, and rebuilds the address with `lis`/`addi` after the `switch` and in a few branches.
  `JetSki* jetSki = &JetSkis[0];` for the `switch` and `JetSkis[0].field` in those branches and after it took the function from 280 wrong lines to 44; `JetSkis[0]` everywhere left the address out of r31, and `jetSki` everywhere used one more saved register (TutorialCheckSuccessConditionsMaybe_800e5298).
  Seen here too: `addi r30, r3, Cameras@l` in the prologue is `camera = &Cameras[0];` at the top, and `&JetSkis[0]` in r31 for one block is `player = &JetSkis[0];` there; without `player`, CSE kept `&JetSkis[0].position.x` and `.z` in two registers (UpdateRaceSfx, 393 to 244 wrong lines with both).
  Seen here too: `lis r7, Cameras@ha` as the first instruction and `addi r29, r7, Cameras@l` among the first loads, then `0x20(r29)`, `0x28(r29)`, `0x70(r29)`, `0x74(r29)` in two late blocks, is `Camera* camera = Cameras;`; `Cameras[0].camPos.x` and the others put each field address in its own saved register, r28 to r31 (UpdateTutDolphinAnimal, 352 to 55 wrong lines with symbol names masked, together with declaring `oldX` before `oldY`).

## Parameters

When a parameter's register or its entry copy differs.

- **Callee-saved registers in parameter order mean that a value lives in a parameter.**
  Seen here: the original has `s`, `dest`, `bytes`, `channel` in `r26` to `r29`, and `bytes` is the third parameter, reused: `samples *= 2;`, not `u32 bytes = samples * 2;` (StreamCopyChannelSamples, 32 wrong lines to 0).
  Named locals (`pos`, `n`) sit below those parameters.
- **Reassigning a parameter or naming a call's value also stops copy propagation and changes the order.**
  Seen here: `volume = (u8)volume;` before an inlined call gave the original's early `clrlwi`, and the store and the compare both use its result; `f(volume)` and `f(volume & 0xFF)` moved the `clrlwi` after the store.
  `size = sizeof(x); memset(p, 0, size);` gave `lwz r3; lis r4`, where a constant in the call gave `lwz r4; lis r3` (StreamOpen).
- **`addi rX, rY, 0` vs `mr rX, rY`**: MWCC uses `addi` to move a parameter into its saved register at entry and `mr` for an assignment.
  So `mr r30, r4` where the original has `addi r30, r4, 0` means our loop copies the parameter and theirs doesn't (or the other way round).
  The permuter scores the two as equal, so it can't help with this.
  SMS found the mechanism: a late peephole turns `mr` into `addi rD, rS, 0` only when the copy is not the first instruction of its basic block, so a dead instruction before it can also make the difference.
  The exact rule (`rewrite_as_addi` in `Peephole.c`): the instruction right before or right after the `mr` must be an integer ALU instruction (`(flags & 3) == 1` in `PCodeInfo.c`: `addi`, `li`, `mr`, `extsh`..., not loads, stores or branches).
  The peephole runs on the order of the first scheduling pass (before register colouring), and a second pass reorders again, so the final neighbours tell you nothing.
  Seen here: the parameter copy `addi r26, r4, 0` of AppendRecPipesToWorldOBBs only matched with a dead `if (block == NULL) {}` at the top, probably left by stripped debug code (found by 6 minutes of permuter).
