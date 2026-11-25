# Register allocation: case log, part 2

The sections of [regalloc-case-log.md](regalloc-case-log.md) on loop counters, types and expression spelling; its top lists every section, and clamps and assignments in conditions are in [regalloc-case-log-3.md](regalloc-case-log-3.md).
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
- **A `(u8)` cast in a loop compare can be a `u8` local set before the loop.**
  Seen here: `u8 weather = WeatherOrRaceIndex;` before the loop and `weather == table[i].weatherType` in it put the `clrlwi` result, the counter, the end and the table pointer in the original's registers, where `(u8)WeatherOrRaceIndex == ...` in the compare did not (HasUnlockedCourseVariantForWeatherMaybe and IsWeatherAvailableForCourse, 20 wrong lines to 0 by try_variants; for the second, a `u8` copy of its `s16` parameter).
  Declaring the `u8` first scored 10, last 0.
- **Values in `r3`-`r5` just before a call with no arguments are not evidence of parameters**: they are free volatile registers.
  Seen here: SynthInit kept three array addresses in `r3`-`r5` through a loop before `MacInit()`, and an earlier session had given MacInit three unused parameters for them, which put the addresses in `r6`-`r8`; `void MacInit(void)`, as in refs/pkmn-colosseum, matched both functions (26 wrong lines to 0).

## Expression spelling

When the same operation comes out with other steps or another operand order.

- **A result built in the register of an input that dies there is that variable reassigned.**
  Seen here: `t = t * (t * (t * (t * t))); inv = 1.0f - t;` kept the fifth power in `t`'s `f6` like the original, where `f32 p = t * (...)` gave it another register and swapped `f3` and `f6` (NameEntryUpdate, 555 masked wrong lines to 543).
  Seen here too: `fadds f6, f3, f2; fmuls f6, f6, f6` (a sum squared in place) is `rr = JETSKI_SPHERE_RADIUS + breakable->sphereRadius; rr *= rr;`, where `rr = (a + b) * (a + b)` put the sum in its own register (CollideProbeWithBreakableSpheres, 33 to 29 in `try_variants.py`).
  Seen here too: `fdivs f7, f4, f7; fmuls f9, f3, f7` (`1.0f / len`, then `0.1f *` it) is `scale = 1.0f / sqrtf(...); scale = 0.1f * scale;`, where `0.1f * scale * v.x` at each use left 7 wrong lines and `scale *= 0.1f` left 4, with the operands of the `fmuls` swapped (LevelBasisRollWhenSlow, 7 to 0).
- **A difference used once, whose `fsubs` lands in the register that ours gives to the next load, is a local.**
  Seen here: `delta = target - jetSki->riderForeAftSway; sway += delta * table[c] + ...;`, reusing the `delta` of the vertical sway above it, matched where `(target - sway) * table[c]` swapped `f4` and `f5` (UpdateRiderSwayAndLeanMaybe, 2 to 0); `table[c] * (target - sway)` changed nothing.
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
