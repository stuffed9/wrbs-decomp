# Register allocation: case log, part 2

Loop counters, types and expression spelling.
The sections are listed at the top of [regalloc-case-log.md](regalloc-case-log.md); read [register-allocation.md](register-allocation.md) first.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

## Loop counters

By hand: `rewrite_search.py` doesn't merge or split counters.

- **One counter for every loop**: a long function often reuses one loop variable for all its loops, and a separate counter for a later loop moves the registers of all of them.
  Seen here: one `u32 i` for every loop of PollPadsAndMapControllers (228 to 34); one `s32 i` for the five loops of LoadCourseFilesAndRaceAssets; a gap-closing loop that starts from the search's `j` (`for (j = j + 1; ...)`, UpdatePositionalSounds), which also gave the original's unroll guard.
  A counter that starts from a global, `for (i = Last; ...)`, loaded into a temp and copied (`lwz rT; ...; mr rI, rT`) where the original loads straight into the counter, is the same: a counter used by an earlier loop is a later web inside the coalesce window, so the copy merges (`mwcc_whatif.py` names the coalesce).
  Seen here: GetWaveHeightAt_SingleZone with `i` counting the players' wake grids too, instead of a `j` (5 wrong lines to 0).
- **The counter of an earlier loop moves the registers of the counters in later loops**, even when its own register is right.
  Seen here: BuildCourseOutBuoyGrid's first loop counts with `k`, the counter of the innermost grid loop, and with `i` there the grid counters rotated (14 to 0); InitRaceSoundGroups swaps which of `i` and `j` is outer between its loops.
  Pointers too: UpdateWaveZones's last loop walks the cells with `cur`, the pointer of the loops before it, and with `cell`, the pointer of the wave pattern loop further up, its registers were swapped (45 to 33).
  No declaration order fixes this.
  Why: the later webs of reused variables are made in the order of the variables' first use (register-allocation.md), so the earlier loop's counter decides which variable's later webs come first.
  Seen here: DrawChampionshipRaceEndClassificationHUD's racer loop with a `player` of its own, so that the `x` of the rank loops (first used in `i = x = 0`) comes before `i` and its later web gets the original's register (24 wrong lines to 0, frame and code unchanged).
  Not solved: a loop's counter and strength-reduced pointers in a rotation that flips with the numbering of the webs alone, so that one web fewer of `dl` or one more named local used in the loop gives every register, but only through fakematches (DrawJetSkiCloseCam's loop of objects 2 to 4; its `TODO` lists what was tried).
  The function is committed with one of them, a `u32 size` local for one setup call, as a marked fakematch (`TODO: fakematch, kept to match`): a record of where the search stopped, not a spelling to copy.
- **One unrolled copy's `diff` or step pointer in another register (`r27` against `r28`) in a loop that walks a `prev`/`cur` pair: the loop had a pointer pair of its own, not the earlier loop's.**
  All the later webs of one variable are made together, in the order of the variables' first use, so a pair shared with an earlier loop numbers this loop's pointer webs before its other temps.
  `mwcc_explain.py`'s creation order search then asks to number one value among another variable's webs (one copy's `diff` next to that copy's `prev = cur`), which no statement or declaration order can do: rename that loop's pointers.
  Seen here: UpdateOceanRippleSim's row loop with `left`/`right` in place of the column loop's `prev`/`cur` (3 wrong lines to 0).
  It can need other changes that do nothing alone: WaveBGSimulateRippleGrid matched only with its row pass's own `left`/`right`, a `row = y * RIPPLE_GRID_W` local for the row's first cell, and counters named by axis (`x` the column, `y` the row, in all four loops), from 27 wrong lines; and UpdateJetSkiWake's 4-player loops with a pair apart from the single-player border loops went from 143 to 119 masked lines.
- **The reverse: a counter shared by several loops can rank too high**, and a separate counter for one loop fixes it (`charIdx` in CreditsStateUpdate).
  The same when the original has a `li rN, 0` before a loop that ours lacks, its counter in a saved register that already held an earlier constant 0 (`mwcc_whatif.py` names a `vn` of the loop's `li`): value numbering reuses the zero for a later live range of a shared counter, not for a counter of its own.
  Seen here: WaveBGDrawVariantC's cloud loop as `for (j = 0; j < 4; j++)` beside `i` for the other loops, which had shared the zero of `color.r = 0;` (56 masked wrong lines to 34).
  The other way round, a loop-hoisted constant 0 copied from the counter (`li r12, 0; addi r5, r12, 0` before the loop) where the original has two `li`, is the same: the counter had an earlier use, and a counter of its own for that loop keeps both `li`.
  Seen here: PrepareSceneObjectsMaybe's two sub-mesh loops (the first stores `dlSize32 = 0`) with their own `n`, where `j` had counted the object shift loop above (3 wrong lines to 0); moving `j` off the shift loop also fixed the `li` but left `k` a later web in the sort and swapped registers there.
- **A counter one register above the original's, which gives the lowest saved register (`r21`) to a reused variable in a later loop, means that variable was two variables.**
  The reused variable's later web ranks like a temp, so it is coloured before the counter (a named local) and claims the lowest saved register, which the counter then takes too; as a named variable of its own it is coloured after the counter, which takes the next register up.
  `mwcc_explain.py`'s creation order search names the counter as the value to move, not the other variable, and an inline helper for the counter's loop only moves the problem to the next loop.
  Seen here: DrawHeadIconGridHUD's finish flag text color as `finishColor`, beside `color` for the rank slot's text (4 wrong lines to 0; a ternary in the rank slot's `DrawText`, or `color` declared in each block, match too).
  The same in a loop body with no other loop: one `vx`, `vz` pair for a row's first vertex, its reload for the bounds and the inner loop's vertices gave later webs that were coloured before the row's named locals and took `col`'s and `verts`' registers, and the inner loop's `x` came too early with them.
  `mwcc_explain.py`'s creation order search numbered the inner loop's `x` among the temps; what matched was three pairs, the inner loop's declared in the loop's block, where locals are numbered below every local of the function (as the report's REGISTER NUMBERS show).
  Seen here: BuildWavePatchGrid's row loop with `ix`, `iz` for the bounds and `offX`, `offZ` in the inner loop's block (76 wrong lines, 15 masked, to 11/0: every GPR; the pair declared last in the function does the same).
- **Loop counters in lower volatile registers than the loop's strength-reduced pointers (the `add rP, rBase, r0` after a `mulli`) are the locals of an inlined helper; counters in higher registers than the pointers are the function's own.**
  Seen here: a code block that MultiplayerCharacterSelectUpdate repeats three times was a `static inline` helper with its own `i`, `j`, `n` in our draft; written out three times with the function's counters, and a block-scope `s32 state[4];` in each copy, it took the function from 117 wrong lines to 32 (frame only).
  One copy can swap the roles of two counters: the third copy had `i` and `n` exchanged in the original (`for (n = i = 0; n < 4 && i < ready; n++)`, 10 to 0).
  Why: the later webs of a reused variable are made by `split_variable_range` (`IROUseDef.c`), which runs once after every optimizer pass, so after strength reduction has made the loop's induction values; an inline's own counter is made at the expansion, before them, and is coloured after them.
  A counter is a later web only when its variable has an earlier def-use range that the loop's doesn't connect to, so a helper's counter passed in as a parameter, or initialised from one, stays a first web.
  Not solved: UpdateJetSkiLodsAndViewMatrices needs its reflection `m` and `t` under its inlines' result slots (locals of an inline) and its counter after the induction values (a later web of the function's `i`); its `TODO` lists what was tried.
- **The increments in a `for` header come out in source order**: `addi rP, rP, 0xa0` before `addi rI, rI, 1` is `for (...; ring++, i++)` (CheckPlayerTurboRings, UpdateBreakables).
- **Two `li rN, 0` before a loop in the other order, with the two registers swapped, can be a second counter set in the `for` header**: `for (col = 0, x = 0; col < RIPPLE_GRID_W; col++, x += 0x40)` gave the original's `li r17, 0; li r16, 0`, where `x = 0;` before the loop and `x += 0x40;` at the end of its body gave them the other way (WaveBGDrawVariantB, 2 to 0).
- **`base + i` as a counter**: a value stored with `extsh` and incremented each iteration can be `base + i` turned into its own induction variable, not `base++` in the source.
- **A stepped value in a volatile register (`addi r10, r10, 0x1000` next to `addi r25, r25, 1`), where ours gets a saved one, is `n * step` in the source, not an accumulator**: the induction variable that MWCC makes is coloured before the locals.
  Seen here: `angle = spawned * 0x1000 / count;` in place of `angleAccum += 0x1000;` (WaveBG_SpawnSplashParticlesMaybe, 53 to 47, and it freed `r28` for the hoisted `amplitude << 6` like the original).
- **Loop counters on the stack mean register pressure**, not `volatile` or a taken address: eight `HullPointLeavesTrack(...) ? bit : 0` terms in one OR keep eight registers live and spill `i` (UpdateJetSkiGroundTracks); eight `mask |= ...` statements don't.
- **DrawJetSkiGroundTracks** kept `start` and `end` in different registers with `k = start; start += len; end = start; ... start = end;`; it matched with an `s16 firstVtx` local, the start clamp as a ternary, and the declaration order `k, player, head, firstVtx`.

## Types

`rewrite_search.py` tries every integer type of each local; check that the type fits what the variable holds before keeping one.

- **`int` and `s32` locals colour differently**: `s32` is `long`, so an `int` is another type to MWCC.
  Seen here: `int kind = CpuRaceStruct->targetNodeKind;` (CpuRefreshTargetNodeInfo); `int cx, cz;` for grid cells (GetPointPenetrationInTerrain and two more, 32 to 0 each, while the wall versions in the same file need `s32`); `int ahead = race->rank - 1;` (DrawLapTextMultiplayerHUD).
  `int` counters also keep the `li r5, 0; cmpw r5, r4` guard of a first loop that `s32` folds (AssignRandomCpuProfiles).
  wrJetSkiCpu's author seems to use `int`.
  It can change instructions too: a running maximum of three `s16` array elements as `s32 max` let the backend reuse one `extsh` and one address for two elements, where `int max` gave the original's `lhau` and separate `lis`/`addi` (LoadReplayCameraFiles, 74 to 57 on the try_variants scale).
  It decides what the IR CSE shares: an `int` copy of a `u16` counter, `n = i;`, converts with the same `(int)` as `i + 1` elsewhere in the body, so the copy becomes the CSE temp of `(int)i`, numbered among the temps in source order instead of below them; `s32` converts to `long` and stays a named local.
  Seen here: `int n;` and the next entry's offset as `(i + 1) * 4` (ParseJsrtplusHeader, 6 wrong lines to 0, where `mwcc_explain.py` had named `n` as a temp created after the `file->addr` CSE).
- **A local of another width with the same instructions moves its rank**: `s32 mat` for an `s16` field that only feeds `s32` parameters (DrawAnimalPart, 16 to 0); `u8 v` for a voice index set with `(u8)` (VoiceSetPriority, 14 to 0).
  It works for a field read twice that the optimizer already keeps in one register: `s32 difficulty = GameKind.difficulty;` used as both indexes fixed the swap of that register with another, where an `s16 difficulty` changed nothing (DrawStuntModeCourseSelectWeatherFadeIn, 20 to 12).
- **A `(u8)` cast in a loop compare can be a `u8` local set before the loop, declared last** (`u8 weather = WeatherOrRaceIndex;`, HasUnlockedCourseVariantForWeatherMaybe and IsWeatherAvailableForCourse, 20 to 0).
- **A loop-invariant float cast in the loop body (`(s16)centerX`, converted before the loop by the optimizer) can be an `s16` local set before the loop**: the instructions are the same, the registers of the conversions differ.
  Seen here: `s16 centerX, centerY;` in place of `f32` locals cast at each use (UpdateRainDroplets, 29 masked wrong lines to 17).
- **An inline helper's return type moves its result's rank**: `static BOOL IsBeached(...)` returning a `BOOL` local, assigned to an `s16`, swapped the saved registers of the result and of the `||` temp that followed it, against `static s16` (UpdateCourseOutCountdown, 6 wrong lines to 0).
- **A struct pointer local set from a global, with the local and a CSE temp of the global load in swapped registers: the global may be a `void*`, read through a cast.**
  `mwcc_whatif.py` shows it as the original keeping the copy of the load into the local, where ours removes it; the explicit cast keeps the copy, an implicit `void*` conversion doesn't.
  Seen here: `void* SfxVolFileData;` (a `LoadSndFile` result, like `BgmVolFileData` beside it) and `file = (SfxVolFile*)SfxVolFileData;` (LoadSoundVolumeTables, 11 wrong lines to 0; declaration orders and inlines had not helped).
- **A value that sits in `r3`/`f1` from its computation to the `blr` is probably the return value**, even when no caller reads it (`f32 SalNormalizeVector` returns the length, 38 to 0).
- **Values in `r3`-`r5` before a call with no arguments are not evidence of parameters**: they are free volatile registers (`void MacInit(void)`, 26 to 0).
- **A parameter's width shows at an inline site**: an `s16` parameter gives `extsh` on the argument, a `u8` gives `clrlwi`; a `u8` parameter folds `x < 0` away, an `s32` keeps `cmpwi` (SetStreamVolume).
- **A 64-bit expression added to a `u32` field gives `addc`**: store it in an `s32` local first (MTHPAdvanceFrameAndDecode).
- **`mulhwu` for `(x << 8) / 1000` means `x` is `u32`**; `s32` gives `mulhw`, `srawi` and a sign fix (HandleTrackEvents).
- **A wrong field width scores as one line** (`stb` vs `stw`), so it hides near 100%: `tools/func_shape.py` lists them.
- **An `s16` counter passed to an `int` parameter needs no `extsh`**: UpdatePassiveTurboRecharge matches with `s16 i` and `AddTurboMeter(i, 15)`; what fixed the `extsh` is not recorded.

## Expression spelling

By hand.

- **A result built in the register of an input that dies there is that variable reassigned.**
  Seen here: `t = t * (t * (t * (t * t)));` kept the power in `t`'s register (NameEntryUpdate); `rr = a + b; rr *= rr;` (CollideProbeWithBreakableSpheres); `scale = 1.0f / sqrtf(...); scale = 0.1f * scale;` (LevelBasisRollWhenSlow, 7 to 0).
  It can show only as the loop-hoisted constants in swapped registers: `level = 2.0f - level; pulse += 0.95f * (level - pulse);` gave `2.0f` and `0.95f` the original's registers in an unrolled loop, where `0.95f * ((2.0f - level) - pulse)` swapped them (AudioSettingsDrawSpeakers, 42 to 0).
- **Swapped operand registers of `a * b`, or of `a * (b - c)`: compute one operand into a temp on its own line**, declared at the top of the function (an inner-block declaration didn't work in QueueVoiceSfx).
  Seen here: `delta = target - jetSki->riderForeAftSway; sway += delta * table[c] + ...;` (UpdateRiderSwayAndLeanMaybe, 2 to 0).
- **Reassociated sums follow the source order of the terms, with the constant moved**: the original's `add rT, a, b; addi rT, rT, k` came from `k + a + b` or `a + k + b`, and `a + b + k` adds `k` to `b` first.
  Seen here: `y + 200 + yOffset` (DrawBuoyMissMarkersMultiplayerHUD, 44 to 0), `117 + a + b` (DrawRetireHUD, 32 to 3), `width + x + 6` (DrawOpeningStuntScore).
  Parentheses don't keep the order: `x + (half + 1)` gave `add; addi`, and `x + half + 1` gave the original's `addi rT, half, 1; add rT, x, rT` (DrawOceanWaterMeshStrip_800156f8).
  A flat sum of eight terms comes out as `t0 + (t1 + ... + t7)`, with `t0` added last; the same terms written with those parentheses moved `t1` last instead (PasswordEntryUpdate's parity check, 8 lines).
  A sum that the original adds in the source order, first term first, is one accumulated in statements: `v = p[-1]; v += p[1]; p += width; v += p[-1]; v += p[1]; v += p[0]; v /= 5; v--;` matched the order and the registers, where `(p[-1] + p[1] + below[-1] + below[1] + below[0]) / 5 - 1` added `p[-1]` last (AudioVisualizerUpdateFire, 61 wrong lines to 35; ending with `v = v / 5 - 1;` instead of `v /= 5; v--;` was worse).
  The division needs its own statement when the sum is passed to an inline: `sum /= 10; AudioVisualizerSetTexel(x, y, sum);` matched, where `AudioVisualizerSetTexel(x, y, sum / 10)` moved the division inside the inline's range test (AudioVisualizerUpdateZoomWaveform, 86 to 32 by try_variants, then 0 with the first term on its own line, `sum = row[x]; sum += row[x - width];`, and `x` declared before `y`; UpdateBlurWaveform and UpdateSpectrum matched the same way).
- **The order of the terms of a sum recolours a whole unrolled loop, even when the instructions stay the same**: try every order of the big terms of an index.
  Seen here: the row term first in `data[row * width + col % 8 + tileCol * 8]` (WaveLinearizeTexData, 354 to 327 lines, registers only; not solved).
- **`y * 128 + x` and `(y << 7) + x` give the same `slwi`, but the `add` operands in opposite orders**: the multiply comes out as `add rT, x, y<<7`, the written shift as `add rT, y<<7, x`; `x + y * 128` and `128 * y + x` gave the first order too.
  Seen here: `WaveBGRippleGrid[(y << 7) + x]` (WaveBGSpawnSweepingWaveFront, 1 to 0).
  The written shift can also recolour a loop whose index is strength-reduced, with every instruction the same: `cell = &WaveBGRippleGrid[row << 7];` moved the row's byte offset from `r14` to the original's `r31` and every other saved register back by one, where `row * RIPPLE_GRID_W` and `WaveBGRippleGrid + row * RIPPLE_GRID_W` did not (WaveBGDrawVariantB, 188 to 2 by try_variants; no declaration order had moved it).
- **`a & ~b` and `~b & a` give the same `andc`, but other registers and address temps around it.**
  Seen here: `ButtonUpBitfield[i] = ~ButtonPressedBitfield[i] & PreviousButtonBitfield[i];` in an unrolled loop removed an extra address temp and matched (UpdatePauseMenuAndInputsMaybe, 35 to 0 by try_variants); try both orders of each `andc`.
- **A value stored to several places in a saved register where the original has a volatile one, with `mwcc_explain.py` saying it had no named local, is a chained assignment.**
  Seen here: `grid[r].height = grid[l].height = grid[u].height = grid[d].height = grid[c].height = particle->peak;` matched, where an `s16 peak` local stored in the order c, d, u, l, r got a saved register; the chain stores from its right end (WaveBGUpdateRippleEmitters, 38 to 0 in try_variants; the chain in the other order was 42).
  A chain that ends in the local, `... = grid[d].height = height;`, works too, since the local is then read once: the dome's four mirrored stores in the order of the title screen's `SetBrushCells` took WaveBGUpdateLoadingScreen from 82 wrong lines to 44, the structure unchanged; the chain in the order of the four statements it replaced was 52 (2 masked).
- **An integer offset added in the register of the variable, before a float term, is two compound assignments.**
  Seen here: `gx += 0x40; gx += (f32)wobble * (...);` on an `int gx` kept `addi rGx, rGx, 0x40` like the original, where `gx = (f32)(gx + 0x40) + ...` and `gx += 0x40; gx = (f32)gx + ...` put the sum in a new register (WaveBGUpdateRippleEmitters, 116 to 38 in try_variants).
- **Two statements or one expression**: `t = (a * b) >> 3; t *= speed;` puts the shift result and `speed` in other registers than one expression (HandleTrackEvents, 7 to 0; UpdateSfxLoopGroup and PlaySfxGroupOneShot with a `>> 7` step, 6 to 0).
- **`(x & 0x7F00) >> 8` vs `(x >> 8) & 0x7F`, and `(c >> 16) & 0xFF` vs `c >> 16` into a `u8`**: the same `extrwi` after the peephole, but other steps before it, and other registers.
  Seen here: `(flags & 0x7F00) >> 8` (UpdateSoundQueue); `color.g = (sprite->color1 >> 16) & 0xFF;` (DrawSpriteDuotone, 26 to 0, and the four OnWater draws).
  The mask makes one `rlwinm` where `c >> 16` into a `u8` makes two (a shift, then a truncation) until the peephole merges them, so the first scheduling pass, which runs before colouring, orders the code differently and the bytes get other registers.
  Mask every byte of a colour at once: in DrawTextCenteredX and DrawTextScaledCentered, masking `color.g` or `color.b` alone changed nothing, and `color.r = (rgba >> 24) & 0xFF; color.g = (rgba >> 16) & 0xFF; color.b = (rgba >> 8) & 0xFF;` matched both (11 and 26 wrong lines to 0); the four sibling functions with the same lines matched either way.
  `tools/rewrite_search.py` tries it as `byte_mask`.
- **An assignment inside an expression, when a value is stored and used in the same statement.**
  Seen here: `pos.x = jet.x + (upX = 60.0f * up.x);` gave the `fadds` operands in the original's order (UpdateCameraMode9, 26 to 0); `slot->bones[17].pos.x = slot->bones[18].pos.x + k * (slot->bones[18].dir.x = t * vx);` stored both through one load of `slot->bones` (BuildHoldOnPose).
  Seen here: `old = probe->pos.x; probe->vel.x = (probe->pos.x = x + dist * fwd.x) - old;` fixed every float register of the four probe updates, where a `v` local for the new position (`d = v - pos; pos = v; vel = d;`) put the loaded position and the product in each other's registers (RecomputeJetSkiBasisFromHullPoints, 77 to 11).
- **A cross product whose six differences are loaded y and z first, x last (`a.y - c.y`, `b.y - c.y`, `b.z - c.z`, `a.z - c.z`, then the x pair), is the differences written in the products, not in locals**: the CSE temps come out in the order of their first use in `rx = (b.z - c.z) * (a.y - c.y) - ...`.
  Seen here: the chest's up in BuildPoseFromAnimWithArmIK, `dx = (right->pos.z - chest->pos.z) * (left->pos.y - chest->pos.y) - (right->pos.y - chest->pos.y) * (left->pos.z - chest->pos.z);` and so on, where six difference locals in any order loaded x first (64 masked wrong lines to 53, registers only).
  The products also had to go into the reused `dx`, `dy`, `dz` (later webs, which rank like temps): fresh `rx`, `ry`, `rz` were coloured first and took `f0` to `f2` (53 to 0, once the unused `rx`, `ry`, `rz` were removed for the frame).
- **A point rotated twice whose sums and loads sit in other volatile registers than the original's can be one pair of variables rotated in place, between the stores of each point**: the later webs of `x` and `z` rank like temps, and temps are numbered in source order, though the scheduler moves the products above the stores either way.
  Seen here: `t = x; x = -0.5f * t - 0.8660254f * z; z = 0.8660254f * t + -0.5f * z;` after the stores of the first point and again after the second, in place of `x1`, `z1`, `x2`, `z2` locals computed before all the stores (InitBuoyArray: computing `x2`, `z2` after the first point's stores took 69 masked wrong lines to 58; the rotation in place 19 to 12).
- **A product of a local and a constant used several times, in a callee-saved register above the local's, is the expression written at each use**: the CSE temp outranks the named local.
  Seen here: `impulse.y - 0.5f * grav` in each of four calls (and `0.2f * grav`, `0.4f * grav`) gave the original's f31, f30, f29 above `grav` in f28, where `near = 0.5f * grav;` locals took the registers below it (ApplyForcesAndStepJetSkiPhysics, 285 to 239); `y - t` and `y + t` written at each use did the same for volatile registers (198 to 124).
- **A float constant loaded long before its multiply, into a high register, is a local set to the constant and scaled later** (`threshold = 0.21f; ... threshold *= level;`, UpdateRacerEngineAndImpactSfx).
- **A field loaded before a constant in a call argument can be a named local for the argument** (`level = s->impactVolume; PlaySfxGroupOneShot(group, 65535.0f * level / 127.0f);`, same function, 8 to 0).
- **A field saved in a local and read again from the global**: `alpha = Opacity.a; Opacity.a = Opacity.a * fade / 255; ... Opacity.a = alpha;` (DrawCharacterSelectFadeOut, 5 to 0).
  An array element's field shifted and restored around a draw is `x = t[k].x; t[k].x += offset; ... t[k].x = x;`: with `t[k].x = x + offset;` the load is propagated into the sum and its CSE temp is made before the one of `k * size`, which swaps their saved registers.
  Seen here: DrawChampionshipResultsVariant's two sprite shifts (20 wrong lines to 0, with the second loop's swap of `i` and `offset` fixed too); `+=` in only one of them moved the swap to the other.
- **`old = x; x += n; new = x;` keeps the loaded value in place, `x = old + n;` copies `old`** (AddTurboMeter).
- **`p->x += k * (t - p->x)` and `p->x = p->x + k * (t - p->x)` give the same instructions but other registers.**
  Seen here: four such lerps through a pointer, with constants shared by two statements, got the original's registers only as `s->unk_0x80 = s->unk_0x80 + 0.25f * (...)` (UpdateRacerSfxParamsMaybe, 32 masked wrong lines to 6).
- **A value computed in place across a ternary**: `plate = (flags >> 4) & 3; plate += c ? 5 : 1;` (CreditsStateDraw).
- **`x & ~(x >> 31)` (`srawi; andc`) is in the source, and its operand order recolours the clamp**: DrawCourseGeometry's clamp to 0..31 is `~(x >> 31) & x` (9 masked wrong lines to 3; the permuter found it).
- **Two CSE temps of one comparison in swapped registers can mean that one operand was an inline helper's parameter.**
  IR CSE temps get virtual registers in the reverse order of their creation, which is at each operand's second use in evaluation order, so the radius in `dx * dx + dz * dz < r * r` is created last and coloured first; an inline's parameters are created by the front end, before every CSE temp.
  `mwcc_explain.py`'s creation order search names such a value as created later in the original, "an inline's parameter or local" among its guesses.
  The second use is counted where the IR has it, after propagation: a single-use local's read sits in the statement it was moved into, and an `int` copy of the index (`Cameras[window]`) is another expression than `Cameras[PlayerWindowToRender]`, merged only by the backend; in WavePatch_ComputeRefractionTexCoordsAndTangents the `Cameras` index product came after the `WavePatchProjMtx` base until `offsetX` (where `nearLeft` is propagated) moved before the `p00 = WavePatchProjMtx[0][0];` loads with `nearLeft` reading `Cameras[PlayerWindowToRender]` (34 masked wrong lines to 26; each change alone gave the same code).
  The evaluation order is `linearize_expression`'s (`refs/mwcc/src/optimizer/IrOptimizer.c`): it walks a binary node's right operand first when its cost is at least the left's, so the terms of `dx * up->x + dy * up->y`, of equal cost, are walked y first.
  Seen here: `IsPlayerWithin(animal, animal->triggerRadius)`, with the distance test in the helper and the radius as its parameter (AnimalFollowBuoyPath, 4 masked wrong lines to 0); UpdateObjectAnimal's copy of the test still matches with the helper, and swapping the sides of the `<` or the terms of the sum was worse.
  The swapped temps need not be the helper's operands: in LoadCourseSrmData two CSE temps of `CourseSrmData` loads came out swapped until a call's argument `end - offset` became a one-line inline `SizeBetween(end, offset)` (7 masked wrong lines to 0); the permuter found it in 3 minutes, after declaration orders, casts, prints and the creation order search had not helped, and a `size` local was worse (6, with 2 more structural).
  PinLeftFootToPoseAtLowSpeedMaybe's `x` and `y` CSE temps came out y first through its test `dx * up->x + dy * up->y + dz * up->z >= 0.0`; `dy * up->y + dx * up->x + ...` gives the original's x then y, but loads the test's operands in another order; it matched with a print of the dot product ([dead-values.md](dead-values.md)).
- **Not solved: a load that the original colours before the code generation temps of its own statement is not an IR CSE temp there.**
  IR temps and named locals get lower virtual registers than every code generation temp, so they are coloured after them.
  RegisterAnimalPrisms keeps `type = animal->type` in a CSE temp (`lha r3`, then `lwz r0, AnimalDefinitions`), where the original has `lha r0` and `lwz r3`; RegisterAnimalOBBs, written the same way, matches with the CSE temp.
  Only an extra copy of the type matched (a second local, or a one-use inline returning `animal->type`); its `TODO` lists what else was tried.
