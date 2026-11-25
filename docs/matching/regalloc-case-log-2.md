# Register allocation: case log, part 2

The sections of [regalloc-case-log.md](regalloc-case-log.md) on loop counters, types, expression spelling, clamps and assignments in conditions; its top lists every section.
Read [register-allocation.md](register-allocation.md) first: it has the method and how MWCC colours registers.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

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
  In the same function an `s32 firstVtx = player * MAX_POINTS * 2;` at the top of the player loop, used by every `GXPosition1x16`, took it from 46 to 35; an `s16 firstVtx` (the original has an `extsh` of it) costs one more register and is much worse, and an `s16 end` local was worse too (not solved).
  In PollPadsAndMapControllers, a separate `int i` and `u32 n` gave other callee-saved registers in the later loops; one `u32 i` for all of them fixed it (228 to 34 wrong lines).
  Try it when the counters' registers are off in later loops.
- **The counter of an earlier loop moves the registers of the counters in later loops**, even when its own register is right.
  Seen here: BuildCourseOutBuoyGrid's first loop over the buoys (counter in `r27`) uses `k`, the counter of the innermost grid loop; with `i` there, `i`, `j` and `k` of the grid loops were rotated (`r10`, `r11`, `r12` against the original's `r11`, `r12`, `r10`), and no declaration order fixed it (14 wrong lines to 0).
  Seen here too: in InitRaceSoundGroups the two nested loops are `i` outer, `j` inner over the course groups, then `j` outer, `i` inner over the racers' groups, and the reset loop over the racers uses `j` (13 wrong lines to 0, by try_variants; no declaration order helped).
- **A single counter for every loop can matter even when the other registers look right.**
  Seen here: two counters left `i` in r30 and the table in r31, with no declaration order or block scope changing it; one `s32 i` for all five loops plus `for (i = lbl_80690AB5 = 0; ...)` fixed it (LoadCourseFilesAndRaceAssets, found by 3 minutes of permuter).
- **A counter that is reused by other loops ranks too high.**
  Seen here: `i` shared by three loops took `r22` where the original has `r20`, below `x` and `timer`; a separate `charIdx` for the middle loop fixed it (CreditsStateUpdate).
- **The increments in a `for` header come out in source order**, and the order moves the registers of the loop variables.
  Seen here: an `addi rP, rP, 0xa0` before `addi rI, rI, 1` in the original is `for (...; ring++, i++)`, which took CheckPlayerTurboRings from 7 wrong lines to 5 and UpdateBreakables from 28 to 26; `i++, ring++` gives the other order.

## Types

When a `clrlwi`/`extsh`/`addc` appears or vanishes, or registers move with no other difference.

- **A value that sits in `r3`/`f1` from its computation to the `blr` is probably the return value**, even when no caller reads it: a `void` function gives it another register, with the same instructions.
  Seen here: `f32 SalNormalizeVector(...)` with `return l;` kept the length in `f1` through the inlined `sqrtf` and the three divides, where the `void` version put it in `f4` and moved the `addi r1` (38 wrong lines to 0; refs/pkmn-colosseum's `salNormalizeVector` returns it too).
- **A param/arg width mismatch shows as `clrlwi`/`extsh` at the inline site**: an `s16` helper parameter gives `extsh` on the argument (`AdpDecodeNibble`'s nibble), a `u8` parameter gives `clrlwi`.
- **`s32` vs `u8` parameter and `x < 0`**: with a `u8` parameter MWCC folds `volume < 0` away, with `s32` it keeps `cmpwi r3, 0` (`SetStreamVolume`).
- **A 64-bit expression added to a `u32` field** gives `addc`; store it in an `s32` local first to get a plain `add` (MTHPAdvanceFrameAndDecode).
- **A wrong field width can hide**: `stb` vs `stw` counts as one line and the score stays near 100%; `PSParticle.unk1C` is one byte, not an `s32` (RespawnTumblingParticles).
  `tools/func_shape.py` lists these on their own.
- **Not solved: an `s16` loop counter passed to an `s32` parameter with no `extsh`**, while the loop compare does `extsh` it (UpdatePassiveTurboRecharge's call to `AddTurboMeter(i, 15)`).
  An `s16` parameter on AddTurboMeter removes the `extsh` but breaks AddTurboMeter itself and wrjetski, and an `s32` counter scored worse; another caller in the same file (UpdatePlayerRaceProgress) passes its `s16` parameter with an `extsh`.
- **`int` vs `s32` locals colour differently.** `s32` is `long`, so an `int` local is another type to MWCC, even where the code is the same.
  Seen here: `int kind = CpuRaceStruct->targetNodeKind;` (an `s32` field) swapped `kind` and the struct pointer into the original's registers, where `s32 kind` did not (CpuRefreshTargetNodeInfo).
  Seen here too with grid cell coordinates: `int cx, cz;` for `cx = (s32)x - TerrainGrid->minX` swapped `cx` and the `TerrainGrid` pointer into place (GetPointPenetrationInTerrain, ProbeTerrainTriangle and CollideHullWithStaticTerrain, 32 wrong lines to 0 each); the wall versions in the same file match with `s32` and break with `int`.
  `if (0 > cx || ...)` with `s32` also matched GetPointPenetrationInTerrain; `int` was kept as the plainer spelling.
  Seen here too for a temp register: `int ahead = race->rank - 1;` loads the rank into `r4` like the original, `s32 ahead` into `r0` (DrawLapTextMultiplayerHUD and DrawLapBannerAndRivalSplit, 2 and 5 wrong lines to 0; `ahead` in the sibling was a re-read of `RaceContexts[0].rank - 1` before).
- **One array read through a pointer local, where the original indexes the global, can leave a copy of the pointer (`addi rX, rY, 0`).**
  Seen here: `mine += race->lapTimes[lap];` next to `rival += RaceContexts[i].lapTimes[lap];` copied `race` to another register; `mine += RaceContexts[player].lapTimes[lap];` removed the copy, and `race` stays in one register for its other uses (DrawLapTextMultiplayerHUD, 63 wrong lines to 25, then 2 with the declarations reordered so that `lap` comes before `rival`).
- **An `s16` field read into a local that only feeds `s32` parameters can be an `s32` local**: the `lha` is the same, but the local's rank changes.
  Seen here: `s32 mat = part->subMeshes[i].materialIdx;` swapped `mat` and the `s16` loop counter into the original's registers, where `s16 mat` did not (DrawAnimalPart, 16 wrong lines to 0; editMesh.c's copy of the same code also has `s32 mat`).
  `int` counters kept `li r5, 0; cmpw r5, r4` as the guard of the first loop, where `s32` folded it to `cmpwi r4, 0` (AssignRandomCpuProfiles).
  wrJetSkiCpu's author seems to use `int`; try it on a file's locals when registers resist.
- **A `u32` local that holds a byte-sized index can be a `u8`**, even when it is set with a cast like `(u8)svoice->id`: the code is the same, but the local's rank changes.
  Seen here: `u8 v` instead of the reference's `u32 v` (a voice index that is stored into `u8` list fields) swapped `v` and the pool base into the original's registers (VoiceSetPriority, 14 wrong lines to 6, and to 0 with `v` declared after `vps` and `i`; found by `rewrite_search.py`).
  Not DoPanningSetup after all: `s8 mstime = (s8)cstep->para[1];` matched the game (7 wrong lines to 0, by `rewrite_search.py`), but our `width` and `mstime` were swapped; the debug copy matched only with the DWARF's `u32 mstime` for the time and `s32 width = (s8)cstep->para[1];`, which match the game too (see the chained assignment below).
- **Values in `r3`-`r5` just before a call with no arguments are not evidence of parameters**: they are free volatile registers.
  Seen here: SynthInit kept three array addresses in `r3`-`r5` through a loop before `MacInit()`, and an earlier session had given MacInit three unused parameters for them, which put the addresses in `r6`-`r8`; `void MacInit(void)`, as in refs/pkmn-colosseum, matched both functions (26 wrong lines to 0).

## Expression spelling

When the same operation comes out with other steps or another operand order.

- **A result built in the register of an input that dies there is that variable reassigned.**
  Seen here: `t = t * (t * (t * (t * t))); inv = 1.0f - t;` kept the fifth power in `t`'s `f6` like the original, where `f32 p = t * (...)` gave it another register and swapped `f3` and `f6` (NameEntryUpdate, 555 masked wrong lines to 543).
  Seen here too: `fadds f6, f3, f2; fmuls f6, f6, f6` (a sum squared in place) is `rr = JETSKI_SPHERE_RADIUS + breakable->sphereRadius; rr *= rr;`, where `rr = (a + b) * (a + b)` put the sum in its own register (CollideProbeWithBreakableSpheres, 33 to 29 in `try_variants.py`).
- **`(x & 0x7F00) >> 8` vs `(x >> 8) & 0x7F`**: both end up as the same `extrwi`, but the steps before the peephole differ, and with them the registers.
  Seen here: `(flags & 0x7F00) >> 8` put `entry->flags` in `r4` as in the original, while the other spelling gave `r3` (UpdateSoundQueue, which 6 minutes of permuter did not fix).
- **`(c >> 16) & 0xFF` vs `c >> 16` stored to a `u8`**: the same `extrwi`, but with the mask the original's two extracts get registers of their own before the stores, and without it one register is reused between them.
  Seen here: `color.g = (sprite->color1 >> 16) & 0xFF;` for the bytes of a `GXColor` took DrawSpriteDuotone from 26 wrong lines to 0, and the four OnWater draws too; `(u8)(c >> 16)` and a `u32` local changed nothing.
  Functions that matched without the mask still match with it.
- **A pointer local vs repeating the access chain**: `header = pal->descriptorArray[d].textureHeader; w = s * header->width; header->wrapS = ...;` swapped two registers (`r6`/`r7`), and writing the whole chain at each use, which MWCC CSEs into one load, matched, 20 wrong lines to 0 (DrawSpriteScaledCentered).
  Removing the now unused `header` declaration didn't change the frame.
- **A field saved in a local and read again from the global, not from the local**: `alpha = Opacity.a; Opacity.a = Opacity.a * fade / 255; ...; Opacity.a = alpha;` swapped the address and value registers when the middle line read `alpha * fade` instead (DrawCharacterSelectFadeOut, 5 wrong lines to 0; its other branch already read the field again).
- **`JetSkis[playerIdx].field` at each use vs a `JetSki*` local**: with the local, the pointer got `r28` and the loop's offsets the registers above it; writing `JetSkis[playerIdx]` out, which MWCC CSEs into one `r31` base, matched (SkinRiderVertsToViewSpace, 40 wrong lines to 0, after the counter and its bound were declared first: 174 to 40).
- **Reassociated sums**: `width + x + 6` gave the original's `addi r0, x, 6; add r0, width, r0`, while `x + 6 + width` gave `add; addi` (DrawOpeningStuntScore).
  Seen here too: `IconY[i] + 10 + BobOffsets[frame]` gave the original's `add; addi`, where `IconY[i] + BobOffsets[frame] + 10` added the 10 to the offset first (DrawWeatherSelector, 87 wrong lines to 83).
  Seen here the other way: the original's `add rT, y, yOffset; addi rT, rT, 200` before each loop is `y + 200 + yOffset`; `y + yOffset + 200` gave `addi` on `yOffset` first, or one shared `y + yOffset` for all the loops (DrawBuoyMissMarkersMultiplayerHUD, 44 wrong lines to 0; DrawTurboMultiplayerHUD, 121 to 97; DrawPlayerMultiplayerHUD, 177 to 117 with `y + 19 + yOffset` and `y + 44 + yOffset`).
  Seen here too: the original's `add rT, a, b; addi rT, rT, k` for three terms came from `k + a + b`, with the constant first: `117 + lbl_8069194C + lbl_80633088[6]`, `227 + lbl_80633088[6] + rand() % 4` and `160 + RetireLetterDropY[i][frame] + lbl_806330D8[i]`, where `a + b + k` added `k` to `b` first (DrawRetireHUD, 32 wrong lines to 3).
- **`x & ~(x >> 31)`** (`srawi rT, rX, 31; andc rD, rX, rT`) is in the source.
  Seen here: a clamp to 0..31 written as `x = 31 - x; x &= ~(x >> 31); x = 31 - x; x &= ~(x >> 31);` matches the instructions (`DrawCourseGeometry`).
  A ternary wasn't tried here, so this doesn't rule one out.
- **`old = x; x += n; new = x;` vs `old = x; x = old + n; new = x;`**: the second copies `old` into another register (`mr r7, r3`) after the add, the first keeps the loaded value where it is (AddTurboMeter, 78 to 64 in `try_variants.py`).
- **A value that is computed in place**: `add r0, r0, r3` after a ternary, with the first operand computed before the branch, is `plate = (flags >> 4) & 3; plate += c ? 5 : 1;` (CreditsStateDraw).
- **`fadds fD, fA, fB` with the product second, where ours has it first, can be an assignment inside the sum.**
  Seen here: `pos.x = jet.x + (upX = 60.0f * up.x);` (with `upX` subtracted again later) matched UpdateCameraMode9, 26 wrong lines to 0; `upX = 60.0f * up.x; pos.x = jet.x + upX;` loaded `up.x` after `jet.x` and swapped the `fadds` operands, and a `Vec` local made it worse.
- **Two stores through one load of a base pointer, with the second store's other operand loaded before the first store, is an assignment inside the second statement.**
  Seen here: `slot->bones[17].pos.x = slot->bones[18].pos.x + DIMS.unk38 * (slot->bones[18].dir.x = t * vx);` stored `dir.x` and `pos.x` through one `lwz` of `slot->bones` (BuildHoldOnPose, 967 wrong lines to 950, and the block then differed only in registers), and `slot->bones[11].pos.x = target.x - (slot->bones[11].dir.x = t * vx);` did the same for the hands (516 to 469).
  Two statements reload `slot->bones` after the first store, in either order.
- **A float constant loaded long before its multiply, into a high register (`lfs f6, 0.21` among other loads), is a local initialized to the constant and scaled later.**
  Seen here: `threshold = 0.21f;` at the top of the block and `threshold *= level;` after `level` is computed matched; `threshold = 0.21f * level;` loaded the constant just before the `fmuls` (UpdateRacerEngineAndImpactSfx, 194 to 182 by `try_variants.py`).
- **A field loaded before a constant in a call argument (`lfs f2, field; lfs f1, 65535.0f`) can be a named local for the argument.**
  Seen here: `level = s->impactVolume; PlaySfxGroupOneShot(group, 65535.0f * level / 127.0f);` matched, like the other branch's `level = 127.0f * speed / k; ResumeSfxLoopGroup(group, 65535.0f * level / 127.0f);`, which also needed the local (UpdateRacerEngineAndImpactSfx, 166 to 152, then 8 to 0).

- **`t = (a * b) >> 3; t *= speed;` in two statements vs `t = ((a * b) >> 3) * speed;`**: the same instructions, but the two statements put the shift result in the register of `b` and `speed` in `r0`, and the one expression swaps them.
  Seen here: the tick delta of a sequencer section, `t = ((dt << 8) / 1000 * ((bpm * 0xC00) / 60)) >> 3; t *= section->speed;` (HandleTrackEvents in seq.c, 7 wrong lines to 0; three statements matched too).
  Seen here too with a `u8` truncation: `volume = (volume * Curve[g->volume]) >> 7; scaled = (volume * g->masterVolume) >> 7;` matched, where `scaled = (g->masterVolume * (u8)((volume * Curve[g->volume]) >> 7)) >> 7;` swapped `r3` and `r4` and the operands in either order gave the same (UpdateSfxLoopGroup and PlaySfxGroupOneShot, 6 wrong lines to 0).
- **`mulhwu` for `(x << 8) / 1000` means `x` is `u32`**, where `s32` gives `mulhw`, `srawi` and a sign fix (the `deltaTime` parameter of HandleTrackEvents and SeqHandle).

## Clamps and ternaries

When the `mr`/`fmr` around a compare and a branch is in another place.

- **A clamp with `mr` between the compare and the branch** (`cmplwi r0, 8; mr r4, r0; blt; li r4, 0`) is two variables: `c = x; idx = c; if (c >= 8) idx = 0;` (OpeningStateInit).
- **A clamp with the `fmr` before the compare is a ternary**: `scale = scale < 0.3f ? 0.3f : scale;` gave `fcmpo; fmr f5, f2; bge; fmr f5, f3` where `if (scale < 0.3f) scale = 0.3f;` did not (UpdateGhostAnimal).
  Seen here too with the `fmr` in a branch of its own: `bne a; lfs f29, 0.1; b end; a: fmr f29, f1` on a parameter is `scale = scale <= 0.0f ? 0.1f : scale;`, where the `if` gave `fmr f29, f1` before the compare (DrawTextScaled).
- **Two copies of one clamp that compile differently are two variables.**
  Seen here: DrawStuntScoreNotifications clamps the same scale twice (`x = 1.2f - 0.2f * (age - 17); x = x < 0.1f ? 0.1f : x;`), and the original has `fsubs f0; fcmpo f0; bge; fmr f1, f29; b; fmr f1, f0` both times.
  With one `scale` for both, the second copy came out coalesced (`fsubs f1; ...; bge; fmr f1, f29`); with `scale` for the first call and `pointsScale` for the second, both matched (47 wrong lines to 0, try_variants scale).
- **A global clamped in a register and stored once after both bounds (`extsh.; bge; li r3, 0; b end; cmpwi r3, 17; ble end; li r3, 17; end: sth`) is a ternary chain.**
  Seen here: `lbl_806914A0 = lbl_806914A0 < 0 ? 0 : (lbl_806914A0 > 17 ? 17 : lbl_806914A0);` (UpdateCourseOutBuoys, 13 wrong lines to 5), where `if`/`else if` stores the global in each branch.
- **A branchless clamp to `0..max` whose first `andc` result goes to its own register is two variables, the raw value and the clamped one.**
  Seen here: `u = (k * (x + minX)) >> 12; tx = MAX_ZERO(u); tx = w - 1 - MAX_ZERO(w - 1 - tx);` matched, where reassigning one `tx` (`tx = MAX_ZERO(tx); ...`) kept the original's instructions but reused one register for every step (SampleOverlayTexAlphaAt, 4 wrong lines to 0).
  The permuter found it first, as a no-op wrapper around the first step.
- **The reverse: a clamp computed straight into the stored register (`slwi r4, r0, 3; cmplwi r4; ble; li r4`) where ours computes into `r0` and copies (`slwi r0; cmplwi r0; mr r4, r0`) is the value assigned in the condition.**
  Seen here: `if ((sl = adsr->data.linear.slevel << 3) > 0x7FFF) sl = 0x7FFF;` matched HwSetADSR (3 wrong lines to 0), where `sl = ...; if (sl > 0x7FFF)` gave the copy.
  Seen here too with `srawi`: `if ((sl = (adsr.data.dls.slevel >> 2)) > 0x3ff)` with a `u32 sl` (McmdSetPitchADSR, 5 to 0 by try_variants; `s32 sl` gave `cmpwi` for the original's `cmplwi`).
  Before that, a ternary, a block-local `sl`, `u16`/`s32` types, `* 8` and `sl <<= 3` as its own statement didn't help, and the permuter only matched with a dead earlier assignment to `sl`.
- **The same copy from a chained assignment**: `a[i] = w = expr;` gave `srwi r0; mr rW, r0; stwu rW`, and `w = expr; a[i] = w;` computed straight into `rW` (DoPanningSetup, 15 wrong lines to 7).
  The other order, `w = a[i] = expr;`, also computes straight into `rW`, and it was the source: `mstime = svoice->panTime[pi] = (u16)(cstep->para[0] >> 16);` matched the game and musyxD.a's debug copy, where `mstime = ...; svoice->panTime[pi] = mstime;` reads `mstime` once more and takes another register (see [headers-and-sdk.md](headers-and-sdk.md)).

- **A pointer chosen by an `if`/`else` that gets `addi r0, ...; mr r29, r0`** is a ternary in the original: `addi r29, r3, lo` directly.
  Seen here: `volTab = voltab_index == 0 ? VolTab : DspDLSVolTab;` took SalCalcVolume from 121 wrong lines to 14.
- **A float passed as two arguments, computed into `f0` and then `frsp f3, f0`, is the expression written twice in the call (CSE'd), not a local.**
  Seen here: `DrawSpriteScaledCentered(sprite, x, y, 1.85 + 0.1f * (1.0f - pulse[i]), 1.85 + 0.1f * (1.0f - pulse[i]))` (as a macro would expand) matched those lines, where `scale = ...; Draw...(sprite, x, y, scale, scale)` gave `fadd f3, f3, f0; frsp f3, f3` (AudioSettingsDrawSpeakers, 56 wrong lines to 40; rewrite_search found it).
- **An expression used twice as the argument of an inlined helper and as a store** can need a named local when the constants load in the other order.
  Seen here: the original loads `2.0f` into f1 and `1.0f` into f0 for `rpan_fm = fmodf(2.0f - p, 1.0f); rpan_im = 2.0f - p;`, and `q = 2.0f - p; rpan_fm = fmodf(q, 1.0f); rpan_im = q;` matches (SalCalcVolume, 14 wrong lines to 0).
  The reference decomp (refs/pkmn-colosseum) has no `q`, so this may be a compiler version difference: not proven to be in the original source.
## Assignment in a condition

When a value is compared right after it is stored, with no reload.

- **`lhz r5, off(r5); cmplwi r5, 0xFFFF; addi r25, r5, 0` (a copy into the register that lives across a call) vs `lhz r25, off(r5); cmplwi r25, 0xFFFF`** is the value assigned in the condition.
  Seen here: `if ((macId = Cseq->prgState[midi].macId) != 0xFFFF) {` instead of `macId = ...; if (macId != 0xFFFF) {` (HandleEvent in seq.c, 3 wrong lines to 0).
- **`lhz` then `cmpwi` in a loop over a `u16` list is the value assigned to an `s32` in the condition.**
  Seen here: `for (; (n = *idx) != 0; idx++) { wall = &WallSegments[n]; ...}` gave the original's `cmpwi`, where `*idx != 0` gives `cmplwi` (wrCollision's grid lookups).
- **`if ((x = expr) == 0.0f)` removes the `fmr` before an inlined `sqrtf`**, where `x = expr; if (x == 0.0f)` copies `x` into the inline's parameter (ApplySubmergedHullKeelDamping).
  Not always: in RecomputeJetSkiBasisFromHullPoints, `n = expr; if (n != 0.0f) { scale = 1.0f / sqrtf(n);` gave the original's `fadds` into the compare register where `if (0.0f != (n = expr))` didn't (95 wrong lines to 89, registers masked), but an `fmr` is left there too (not solved).
  Seen here too with `!= 0.0f`: `if ((lenSq = x * x + y * y + z * z) != 0.0f) { scale = 1.0f / sqrtf(lenSq); ... }` took LerpBoneFrame from 49 wrong lines to 0, and the same with `x * x + z * z` took Vec2ToAngleDeg from 8 to 0.
  Seen here too with no `sqrtf`: `fsubs f3; fcmpo f3; fmr f5, f3` became `fsubs f5; fcmpo f5` with `if ((impact = -p->vel.x * n.x - ...) <= 0.0f) continue;` (CollideHullWithAnimalPrisms, 5 wrong lines to 0).
- **The inline `sqrtf` tests `x > 0` on a sum with a folded constant (`fadds f9, f8, 1.0`) but recomputes the sum for `frsqrte` (`fmuls f4, f10, f10; fadds f4, f8, f4` with `f10 = -1.0f`): a local set to the constant inside the argument.**
  Seen here: the line `a * x + b * z + c` with `b = -1.0f; len = sqrtf(a * a + b * b);` matched, where `sqrtf(a * a + -1.0f * -1.0f)` folds the constant everywhere (DistPointToLine2D, 47 wrong lines to 0 with the `ABS` macro for the two absolute values).
- **`frsqrte` on the same register that the sum went to, with no `fmr` and no `else` copy, is the sum passed straight to `sqrtf`.**
  Seen here: `dist = sqrtf(x * x + y * y + z * z);` matched, where `dist = x * x + y * y + z * z; dist = sqrtf(dist);` adds an `fmr` (StartFallMaybe, 26 wrong lines to 0).
  Seen here for a root that only runs past a limit: `dist = ex * ex + ey * ey + ez * ez; if (dist > len * len) { dist = sqrtf(dist); ... }` with one variable removed a `fmr; b; fmr` diamond around the inline that `dist = sqrtf(distSq)` gave (BuildHandstandPose, 585 wrong lines to 579).
  Seen here for the no-`else` shape after a zero check: `lenSq = sqrtf(lenSq); scale = 1.0f / lenSq;` inside `if ((lenSq = ...) != 0.0f)` (OrthonormalizeBoneFrame, 5 wrong lines to 0).
- **`fcmpo; fmr fX, fSum; ble; ble` with a `b` after the inline's `stfs`/`lfs`, and `fmr f0, fX` at the inner `ble`'s target, is one variable that holds the sum and then the root, with an `else`.**
  Seen here: `dist = dx * dx + dz * dz; if (dist > 0.0f) { dist = sqrtf(dist); } else { dist = 0.0f; }` gave the original's shape, where `dist = 0.0f; if (dx * dx + dz * dz > 0.0f) { dist = sqrtf(dx * dx + dz * dz); }` had no `fmr` and no `b`, and a ternary or a separate `d` local were worse (CalcPositionalSfxParamsMaybe_8003b16c, 69 to 61 by try_variants with the rest of the function still off; with the velocity delta computed before the first `if` and `dist -= 360.0f` before the volume branches, the function went from 40 wrong lines to 9).
- **A call argument computed into a callee-saved FPR and then moved with `fmr f1, fN` is a local updated before the call**, not an expression in the argument list.
  Seen here: `weight *= jetSki->sideSlipMaybe * table[character]; Lean(..., weight);` matched, where `Lean(..., weight * (...))` computed straight into f1 (BuildBackwardsPose, 7 wrong lines to 4); the clamped versions `weight *= ...; if (weight > 4.0f) weight = 4.0f; ...` matched the same way (BuildCowboyPose, 10 to 4).
- **`mr. rX, rY` before a NULL check, where ours has `cmplwi rY, 0x0; addi rX, rY, 0x0`, is a pointer assigned in the condition.**
  Seen here: `if ((sl = StartGroup[i].list) != NULL)` matched, where `sl = StartGroup[i].list; if (sl != NULL)` gave the `cmplwi` pair (AddStartingEmitter, 3 wrong lines to 0).
- **Callee-saved locals rotated, with every instruction the same, can come from a local assigned inside a call argument.**
  The original coloured the loop locals in declaration order (`lo` r30, `hi` r29, `mid` r28), where ours ranked `mid` above `lo` and `hi`, and no declaration order or block scope fixed it.
  Seen here: `if ((result = cmp(key, element = (u8*)base + size * (mid - 1))) == 0)` matched, where `element = ...; result = cmp(key, element); if (result == 0)` did not (SndBSearch, 8 wrong lines to 0).
  `result = cmp(key, element = ...);` and `element = ... ((mid = (lo + hi) >> 1) - 1);` matched too, but assigning only `result` in the condition did not.
  GC/1.0 to 1.3.2, at `-O2` to `-O4,p`, all gave the same wrong colouring for the old spelling, so the compiler version was not the cause.
  The permuter's 328 matches (10 minutes) all added a copy of `mid` (`new_var = mid`): when its matches all add a copy of one value, look for an embedded assignment that makes that copy.
- **A float compared with zero right after it is stored, with no reload**, is an assignment in the condition: `if ((seg->length = dx * dx + dz * dz) != 0.0f)` (ComputeSegment2DDirAndLength, Normalize2D, CollideHullWithStaticWalls).
- **A clamp whose compare comes after the store of the new value (`fadds f0; fcmpo f0, f2; stfs f0, x; ble L; b M; L: lfs f2, x; M: stfs f2, x`) is an assignment inside the ternary.**
  Seen here: `jetSki->crouchDipFactor = (jetSki->crouchDipFactor += 0.01f) > 1.0f ? 1.0f : jetSki->crouchDipFactor;` matched UpdateRiderPoseAndJoints (5 wrong lines to 0 in `try_variants.py`); `x += 0.01f; x = x > 1.0f ? 1.0f : x;` reloaded `x` before the compare and put `fmr f2, f0` in the branch.
- **Not solved: a sum that must stay in f1 through an inlined `sqrtf` with a `volatile f32 y` result.**
  Seen here: `SalNormalizeVector`: the instructions match but ours keeps the sum in f4 (the `x` parameter copy stays), whatever the spelling: `sqrtf(a*a+b*b+c*c)` (27 wrong lines), a named sum local, or `x = y; return x;` at the end of the inline.
  The m2c draft reuses one variable for the sum and the root, so the original's `sqrtf` may have no separate parameter copy (a macro or a different inline).

- **Not solved: an `fmr` and a separate result register around an inlined `sqrtf` after a zero check.**
  `if ((n = expr) != 0.0f) { n = sqrtf(n); ... }` matches in wrAnim, but in RecomputeJetSkiBasisFromHullPoints, IntegrateHullPointsAndConstraints and ApplyForcesAndStepJetSkiPhysics the same spelling leaves `fmr` on the path that skips the root.
  In the first and the last of those the original also compares `fcmpu n, 0`, with the operands the other way round from ours.
  Neither `0.0f != n` nor using one variable for all the roots of the function made a difference.
