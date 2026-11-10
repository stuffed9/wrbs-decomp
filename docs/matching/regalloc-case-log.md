# Register allocation: case log

Cases from single functions, grouped by the source change that fixed them.
Find the section for your diff's symptom and skim its bold lead-ins.
Read [register-allocation.md](register-allocation.md) first: it has the method and how MWCC colours registers.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

Sections, in the order to try them:

- [Statement order and splitting](#statement-order-and-splitting): try this first when the instructions match but the registers or the load order differ: it is cheap.
- [Named locals: add, remove, reorder](#named-locals-add-remove-reorder): when a value's register is too high or too low: a named local ranks below every temp, and declaration order sets the rank among locals.
- [Pointer locals vs indexing](#pointer-locals-vs-indexing): when an address `addi`/`mr` differs, or a base or element pointer is in the wrong register: switch between `Array[i].field`, a pointer local and the global.
- [Parameters](#parameters): when a parameter's register or its entry copy differs.
- [Loop counters](#loop-counters): when later loops have the wrong registers, or counters spill to the stack.
- [Types](#types): when a `clrlwi`/`extsh`/`addc` appears or vanishes, or registers move with no other difference.
- [Expression spelling](#expression-spelling): when the same operation comes out with other steps or another operand order.
- [Clamps and ternaries](#clamps-and-ternaries): when the `mr`/`fmr` around a compare and a branch is in another place.
- [Assignment in a condition](#assignment-in-a-condition): when a value is compared right after it is stored, with no reload.

## Statement order and splitting

Try this first when the instructions match but the registers or the load order differ: it is cheap.

- **The asm's load order is not the source's.**
  The scheduler moves loads, but the colouring keeps the source order, so swapping two statements can fix the registers and leave the instructions in the same order.
  Seen here: `positions = ...; colors = ...;` matches although the asm loads `colors` first (UpdateSplashParticles), and `NumStuntRings++; total = ++NumBreakables;` matches although the asm stores `NumBreakables` first (LoadStuntRingsFromBlock).
  Try this before temps or aliases: it is cheap, and in UpdateSplashParticles it beat every spelling with extra pointer variables.
- **`x = ++x % n`**: a store of `x + 1` followed by a modulo of the same value without reloading it (wrBreakable `NextFragment`).
  `x++; x = x % n;` reloads, `x = (x + 1) % n` stores once.
- **Values computed before the statements that store them**: a `mulli` for `% 60` and `% 1000` ahead of the first `stb` means `secs = ...; ms = ...;` come first, followed by the stores (DrawOpeningRecordTime: 64 wrong lines to 0).
- **Stores out of source order**: two assignments in a row can come out in the other order.
  Independent stores of constants to globals can also be reordered by the scheduler: four settings stores in ResetGameDataToDefaults matched with six different source orders, so the first one that matches is not evidence of the original order.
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

## Pointer locals vs indexing

When an address `addi`/`mr` differs, or a base or element pointer is in the wrong register: switch between `Array[i].field`, a pointer local and the global.

- **Float loads from a `Vec` field in another order can be a `Vec*` local to that field.**
  Seen here: `forward = &jetSki->forwardDir;` for the probe positions in ResetJetSki, 5 wrong lines to 4 and a permuter score of 220 to 20 (found by the permuter).

- **The same `addi rB, rJ, offset` twice in one function can be two pointer locals to the same array.**
  Seen here: ReseedHullIfMisoriented has `p = jetSki->hullPoints` for its tests and `q = jetSki->hullPoints` for the loop that follows, which took it from 23 wrong lines to 0 in two steps; indexing `jetSki->hullPoints` directly was worse (29).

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
- **A loop pointer set up with no copy before the loop is `Array[i]`, even when the loop reads many fields.**
  Seen here: `Cameras[i].camPos.x` and `SunVisible[i]` matched, and `Camera* cam` with `cam++` added a `mr` and put the setup in another order (UpdateSunVisibility, 83 wrong lines to 0).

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

## Loop counters

When later loops have the wrong registers, or counters spill to the stack.

- **One counter for every loop**: a long function may reuse a single loop variable for all its loops.
  Seen again in UpdatePositionalSounds: the loop that closes a gap after a search loop starts from the search's `j` (`for (j = j + 1; j < N; j++)`).
  With a separate `u32 k` it unrolled with the wrong guard, with `j` it gave the original's signed `N - 1 > 8` guard.
- **`a + i` as a counter**: a value stored with `extsh` and incremented each iteration (`addi r4, r4, 1`) can be `base + i` that MWCC turned into its own induction variable, not a `base++` in the source.
- **Many live temps spill the loop counters.**
  Eight `HullPointLeavesTrack(...) ? bit : 0` terms in one OR expression keep eight registers live; together with the other loop state that uses all 18 callee-saved registers, and the compiler spills `i` and a `u8` flag to the stack (UpdateJetSkiGroundTracks).
  Eight `mask |= ...` statements do not.
  So "the original keeps its loop counter on the stack" means register pressure, not `volatile` or an address-taken local.
- **A reused counter plus a short-lived copy**: `k = start; start += len; end = start (clamped); ... start = end;` keeps `start` and `end` in different registers, while a single `start` does not (DrawJetSkiGroundTracks, not matched yet).
  In PollPadsAndMapControllers, a separate `int i` and `u32 n` gave other callee-saved registers in the later loops; one `u32 i` for all of them fixed it (228 to 34 wrong lines).
  Try it when the counters' registers are off in later loops.
- **A single counter for every loop can matter even when the other registers look right.**
  Seen here: two counters left `i` in r30 and the table in r31, with no declaration order or block scope changing it; one `s32 i` for all five loops plus `for (i = lbl_80690AB5 = 0; ...)` fixed it (LoadCourseFilesAndRaceAssets, found by 3 minutes of permuter).
- **A counter that is reused by other loops ranks too high.**
  Seen here: `i` shared by three loops took `r22` where the original has `r20`, below `x` and `timer`; a separate `charIdx` for the middle loop fixed it (CreditsStateUpdate).

## Types

When a `clrlwi`/`extsh`/`addc` appears or vanishes, or registers move with no other difference.

- **A param/arg width mismatch shows as `clrlwi`/`extsh` at the inline site**: an `s16` helper parameter gives `extsh` on the argument (`AdpDecodeNibble`'s nibble), a `u8` parameter gives `clrlwi`.
- **`s32` vs `u8` parameter and `x < 0`**: with a `u8` parameter MWCC folds `volume < 0` away, with `s32` it keeps `cmpwi r3, 0` (`SetStreamVolume`).
- **A 64-bit expression added to a `u32` field** gives `addc`; store it in an `s32` local first to get a plain `add` (MTHPAdvanceFrameAndDecode).
- **A wrong field width can hide**: `stb` vs `stw` counts as one line and the score stays near 100%; `PSParticle.unk1C` is one byte, not an `s32` (RespawnTumblingParticles).
  `tools/func_shape.py` lists these on their own.
- **`int` vs `s32` locals colour differently.** `s32` is `long`, so an `int` local is another type to MWCC, even where the code is the same.
  Seen here: `int kind = CpuRaceStruct->targetNodeKind;` (an `s32` field) swapped `kind` and the struct pointer into the original's registers, where `s32 kind` did not (CpuRefreshTargetNodeInfo).
  `int` counters kept `li r5, 0; cmpw r5, r4` as the guard of the first loop, where `s32` folded it to `cmpwi r4, 0` (AssignRandomCpuProfiles).
  wrJetSkiCpu's author seems to use `int`; try it on a file's locals when registers resist.

## Expression spelling

When the same operation comes out with other steps or another operand order.

- **`(x & 0x7F00) >> 8` vs `(x >> 8) & 0x7F`**: both end up as the same `extrwi`, but the steps before the peephole differ, and with them the registers.
  Seen here: `(flags & 0x7F00) >> 8` put `entry->flags` in `r4` as in the original, while the other spelling gave `r3` (UpdateSoundQueue, which 6 minutes of permuter did not fix).
- **`(c >> 16) & 0xFF` vs `c >> 16` stored to a `u8`**: the same `extrwi`, but with the mask the original's two extracts get registers of their own before the stores, and without it one register is reused between them.
  Seen here: `color.g = (sprite->color1 >> 16) & 0xFF;` for the bytes of a `GXColor` took DrawSpriteDuotone from 26 wrong lines to 0, and the four OnWater draws too; `(u8)(c >> 16)` and a `u32` local changed nothing.
  Functions that matched without the mask still match with it.
- **A pointer local vs repeating the access chain**: `header = pal->descriptorArray[d].textureHeader; w = s * header->width; header->wrapS = ...;` swapped two registers (`r6`/`r7`), and writing the whole chain at each use, which MWCC CSEs into one load, matched, 20 wrong lines to 0 (DrawSpriteScaledCentered).
  Removing the now unused `header` declaration didn't change the frame.
- **Reassociated sums**: `width + x + 6` gave the original's `addi r0, x, 6; add r0, width, r0`, while `x + 6 + width` gave `add; addi` (DrawOpeningStuntScore).
- **`x & ~(x >> 31)`** (`srawi rT, rX, 31; andc rD, rX, rT`) is in the source.
  Seen here: a clamp to 0..31 written as `x = 31 - x; x &= ~(x >> 31); x = 31 - x; x &= ~(x >> 31);` matches the instructions (`DrawCourseGeometry`).
  A ternary wasn't tried here, so this doesn't rule one out.
- **A value that is computed in place**: `add r0, r0, r3` after a ternary, with the first operand computed before the branch, is `plate = (flags >> 4) & 3; plate += c ? 5 : 1;` (CreditsStateDraw).

## Clamps and ternaries

When the `mr`/`fmr` around a compare and a branch is in another place.

- **A clamp with `mr` between the compare and the branch** (`cmplwi r0, 8; mr r4, r0; blt; li r4, 0`) is two variables: `c = x; idx = c; if (c >= 8) idx = 0;` (OpeningStateInit).
- **A clamp with the `fmr` before the compare is a ternary**: `scale = scale < 0.3f ? 0.3f : scale;` gave `fcmpo; fmr f5, f2; bge; fmr f5, f3` where `if (scale < 0.3f) scale = 0.3f;` did not (UpdateGhostAnimal).
  Seen here too with the `fmr` in a branch of its own: `bne a; lfs f29, 0.1; b end; a: fmr f29, f1` on a parameter is `scale = scale <= 0.0f ? 0.1f : scale;`, where the `if` gave `fmr f29, f1` before the compare (DrawTextScaled).

- **A pointer chosen by an `if`/`else` that gets `addi r0, ...; mr r29, r0`** is a ternary in the original: `addi r29, r3, lo` directly.
  Seen here: `volTab = voltab_index == 0 ? VolTab : DspDLSVolTab;` took SalCalcVolume from 121 wrong lines to 14.
- **An expression used twice as the argument of an inlined helper and as a store** can need a named local when the constants load in the other order.
  Seen here: the original loads `2.0f` into f1 and `1.0f` into f0 for `rpan_fm = fmodf(2.0f - p, 1.0f); rpan_im = 2.0f - p;`, and `q = 2.0f - p; rpan_fm = fmodf(q, 1.0f); rpan_im = q;` matches (SalCalcVolume, 14 wrong lines to 0).
  The reference decomp (refs/pkmn-colosseum) has no `q`, so this may be a compiler version difference: not proven to be in the original source.
## Assignment in a condition

When a value is compared right after it is stored, with no reload.

- **`lhz` then `cmpwi` in a loop over a `u16` list is the value assigned to an `s32` in the condition.**
  Seen here: `for (; (n = *idx) != 0; idx++) { wall = &WallSegments[n]; ...}` gave the original's `cmpwi`, where `*idx != 0` gives `cmplwi` (wrCollision's grid lookups).
- **`if ((x = expr) == 0.0f)` removes the `fmr` before an inlined `sqrtf`**, where `x = expr; if (x == 0.0f)` copies `x` into the inline's parameter (ApplySubmergedHullKeelDamping).
  Seen here too with `!= 0.0f`: `if ((lenSq = x * x + y * y + z * z) != 0.0f) { scale = 1.0f / sqrtf(lenSq); ... }` took LerpBoneFrame from 49 wrong lines to 0.
- **`frsqrte` on the same register that the sum went to, with no `fmr` and no `else` copy, is the sum passed straight to `sqrtf`.**
  Seen here: `dist = sqrtf(x * x + y * y + z * z);` matched, where `dist = x * x + y * y + z * z; dist = sqrtf(dist);` adds an `fmr` (StartFallMaybe, 26 wrong lines to 0).
  Seen here for the no-`else` shape after a zero check: `lenSq = sqrtf(lenSq); scale = 1.0f / lenSq;` inside `if ((lenSq = ...) != 0.0f)` (OrthonormalizeBoneFrame, 5 wrong lines to 0).
- **A float compared with zero right after it is stored, with no reload**, is an assignment in the condition: `if ((seg->length = dx * dx + dz * dz) != 0.0f)` (ComputeSegment2DDirAndLength, Normalize2D, CollideHullWithStaticWalls).
- **Not solved: a sum that must stay in f1 through an inlined `sqrtf` with a `volatile f32 y` result.**
  Seen here: `SalNormalizeVector`: the instructions match but ours keeps the sum in f4 (the `x` parameter copy stays), whatever the spelling: `sqrtf(a*a+b*b+c*c)` (27 wrong lines), a named sum local, or `x = y; return x;` at the end of the inline.
  The m2c draft reuses one variable for the sum and the root, so the original's `sqrtf` may have no separate parameter copy (a macro or a different inline).

- **Not solved: an `fmr` and a separate result register around an inlined `sqrtf` after a zero check.**
  `if ((n = expr) != 0.0f) { n = sqrtf(n); ... }` matches in wrAnim, but in RecomputeJetSkiBasisFromHullPoints, IntegrateHullPointsAndConstraints and ApplyForcesAndStepJetSkiPhysics the same spelling leaves `fmr` on the path that skips the root.
  In the first and the last of those the original also compares `fcmpu n, 0`, with the operands the other way round from ours.
  Neither `0.0f != n` nor using one variable for all the roots of the function made a difference.
