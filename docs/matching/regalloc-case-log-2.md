# Register allocation: case log, part 2

Loop counters, types, expression spelling, clamps and ternaries, assignments in conditions and parameters.
The sections are listed at the top of [regalloc-case-log.md](regalloc-case-log.md); read [register-allocation.md](register-allocation.md) first.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

## Loop counters

By hand: `rewrite_search.py` doesn't merge or split counters.

- **One counter for every loop**: a long function often reuses one loop variable for all its loops, and a separate counter for a later loop moves the registers of all of them.
  Seen here: one `u32 i` for every loop of PollPadsAndMapControllers (228 to 34); one `s32 i` for the five loops of LoadCourseFilesAndRaceAssets; a gap-closing loop that starts from the search's `j` (`for (j = j + 1; ...)`, UpdatePositionalSounds), which also gave the original's unroll guard.
- **The counter of an earlier loop moves the registers of the counters in later loops**, even when its own register is right.
  Seen here: BuildCourseOutBuoyGrid's first loop counts with `k`, the counter of the innermost grid loop, and with `i` there the grid counters rotated (14 to 0); InitRaceSoundGroups swaps which of `i` and `j` is outer between its loops.
  No declaration order fixes this.
- **The reverse: a counter shared by several loops can rank too high**, and a separate counter for one loop fixes it (`charIdx` in CreditsStateUpdate).
- **Loop counters in lower volatile registers than the loop's strength-reduced pointers (the `add rP, rBase, r0` after a `mulli`) are the locals of an inlined helper; counters in higher registers than the pointers are the function's own.**
  Seen here: a code block that MultiplayerCharacterSelectUpdate repeats three times was a `static inline` helper with its own `i`, `j`, `n` in our draft; written out three times with the function's counters, and a block-scope `s32 state[4];` in each copy, it took the function from 117 wrong lines to 32 (frame only).
  One copy can swap the roles of two counters: the third copy had `i` and `n` exchanged in the original (`for (n = i = 0; n < 4 && i < ready; n++)`, 10 to 0).
- **The increments in a `for` header come out in source order**: `addi rP, rP, 0xa0` before `addi rI, rI, 1` is `for (...; ring++, i++)` (CheckPlayerTurboRings, UpdateBreakables).
- **`base + i` as a counter**: a value stored with `extsh` and incremented each iteration can be `base + i` turned into its own induction variable, not `base++` in the source.
- **A stepped value in a volatile register (`addi r10, r10, 0x1000` next to `addi r25, r25, 1`), where ours gets a saved one, is `n * step` in the source, not an accumulator**: the induction variable that MWCC makes is coloured before the locals.
  Seen here: `angle = spawned * 0x1000 / count;` in place of `angleAccum += 0x1000;` (WaveBG_SpawnSplashParticlesMaybe, 53 to 47, and it freed `r28` for the hoisted `amplitude << 6` like the original).
- **Loop counters on the stack mean register pressure**, not `volatile` or a taken address: eight `HullPointLeavesTrack(...) ? bit : 0` terms in one OR keep eight registers live and spill `i` (UpdateJetSkiGroundTracks); eight `mask |= ...` statements don't.
- **Not solved: DrawJetSkiGroundTracks** keeps `start` and `end` in different registers with `k = start; start += len; end = start; ... start = end;`; an `s32 firstVtx` local at the top of the player loop took it from 46 to 35.

## Types

`rewrite_search.py` tries every integer type of each local; check that the type fits what the variable holds before keeping one.

- **`int` and `s32` locals colour differently**: `s32` is `long`, so an `int` is another type to MWCC.
  Seen here: `int kind = CpuRaceStruct->targetNodeKind;` (CpuRefreshTargetNodeInfo); `int cx, cz;` for grid cells (GetPointPenetrationInTerrain and two more, 32 to 0 each, while the wall versions in the same file need `s32`); `int ahead = race->rank - 1;` (DrawLapTextMultiplayerHUD).
  `int` counters also keep the `li r5, 0; cmpw r5, r4` guard of a first loop that `s32` folds (AssignRandomCpuProfiles).
  wrJetSkiCpu's author seems to use `int`.
- **A local of another width with the same instructions moves its rank**: `s32 mat` for an `s16` field that only feeds `s32` parameters (DrawAnimalPart, 16 to 0); `u8 v` for a voice index set with `(u8)` (VoiceSetPriority, 14 to 0).
  It works for a field read twice that the optimizer already keeps in one register: `s32 difficulty = GameKind.difficulty;` used as both indexes fixed the swap of that register with another, where an `s16 difficulty` changed nothing (DrawStuntModeCourseSelectWeatherFadeIn, 20 to 12).
- **A `(u8)` cast in a loop compare can be a `u8` local set before the loop, declared last** (`u8 weather = WeatherOrRaceIndex;`, HasUnlockedCourseVariantForWeatherMaybe and IsWeatherAvailableForCourse, 20 to 0).
- **A loop-invariant float cast in the loop body (`(s16)centerX`, converted before the loop by the optimizer) can be an `s16` local set before the loop**: the instructions are the same, the registers of the conversions differ.
  Seen here: `s16 centerX, centerY;` in place of `f32` locals cast at each use (UpdateRainDroplets, 29 masked wrong lines to 17).
- **A value that sits in `r3`/`f1` from its computation to the `blr` is probably the return value**, even when no caller reads it (`f32 SalNormalizeVector` returns the length, 38 to 0).
- **Values in `r3`-`r5` before a call with no arguments are not evidence of parameters**: they are free volatile registers (`void MacInit(void)`, 26 to 0).
- **A parameter's width shows at an inline site**: an `s16` parameter gives `extsh` on the argument, a `u8` gives `clrlwi`; a `u8` parameter folds `x < 0` away, an `s32` keeps `cmpwi` (SetStreamVolume).
- **A 64-bit expression added to a `u32` field gives `addc`**: store it in an `s32` local first (MTHPAdvanceFrameAndDecode).
- **`mulhwu` for `(x << 8) / 1000` means `x` is `u32`**; `s32` gives `mulhw`, `srawi` and a sign fix (HandleTrackEvents).
- **A wrong field width scores as one line** (`stb` vs `stw`), so it hides near 100%: `tools/func_shape.py` lists them.
- **Not solved: an `s16` counter passed to an `s32` parameter with no `extsh`** (UpdatePassiveTurboRecharge's `AddTurboMeter(i, 15)`).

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
- **The order of the terms of a sum recolours a whole unrolled loop, even when the instructions stay the same**: try every order of the big terms of an index.
  Seen here: the row term first in `data[row * width + col % 8 + tileCol * 8]` (WaveLinearizeTexData, 354 to 327 lines, registers only; not solved).
- **`y * 128 + x` and `(y << 7) + x` give the same `slwi`, but the `add` operands in opposite orders**: the multiply comes out as `add rT, x, y<<7`, the written shift as `add rT, y<<7, x`; `x + y * 128` and `128 * y + x` gave the first order too.
  Seen here: `WaveBGRippleGrid[(y << 7) + x]` (WaveBGSpawnSweepingWaveFront, 1 to 0).
- **`a & ~b` and `~b & a` give the same `andc`, but other registers and address temps around it.**
  Seen here: `ButtonUpBitfield[i] = ~ButtonPressedBitfield[i] & PreviousButtonBitfield[i];` in an unrolled loop removed an extra address temp and matched (UpdatePauseMenuAndInputsMaybe, 35 to 0 by try_variants); try both orders of each `andc`.
- **Two statements or one expression**: `t = (a * b) >> 3; t *= speed;` puts the shift result and `speed` in other registers than one expression (HandleTrackEvents, 7 to 0; UpdateSfxLoopGroup and PlaySfxGroupOneShot with a `>> 7` step, 6 to 0).
- **`(x & 0x7F00) >> 8` vs `(x >> 8) & 0x7F`, and `(c >> 16) & 0xFF` vs `c >> 16` into a `u8`**: the same `extrwi` after the peephole, but other steps before it, and other registers.
  Seen here: `(flags & 0x7F00) >> 8` (UpdateSoundQueue); `color.g = (sprite->color1 >> 16) & 0xFF;` (DrawSpriteDuotone, 26 to 0, and the four OnWater draws).
- **An assignment inside an expression, when a value is stored and used in the same statement.**
  Seen here: `pos.x = jet.x + (upX = 60.0f * up.x);` gave the `fadds` operands in the original's order (UpdateCameraMode9, 26 to 0); `slot->bones[17].pos.x = slot->bones[18].pos.x + k * (slot->bones[18].dir.x = t * vx);` stored both through one load of `slot->bones` (BuildHoldOnPose).
  Seen here: `old = probe->pos.x; probe->vel.x = (probe->pos.x = x + dist * fwd.x) - old;` fixed every float register of the four probe updates, where a `v` local for the new position (`d = v - pos; pos = v; vel = d;`) put the loaded position and the product in each other's registers (RecomputeJetSkiBasisFromHullPoints, 77 to 11).
- **A product of a local and a constant used several times, in a callee-saved register above the local's, is the expression written at each use**: the CSE temp outranks the named local.
  Seen here: `impulse.y - 0.5f * grav` in each of four calls (and `0.2f * grav`, `0.4f * grav`) gave the original's f31, f30, f29 above `grav` in f28, where `near = 0.5f * grav;` locals took the registers below it (ApplyForcesAndStepJetSkiPhysics, 285 to 239); `y - t` and `y + t` written at each use did the same for volatile registers (198 to 124).
- **A float constant loaded long before its multiply, into a high register, is a local set to the constant and scaled later** (`threshold = 0.21f; ... threshold *= level;`, UpdateRacerEngineAndImpactSfx).
- **A field loaded before a constant in a call argument can be a named local for the argument** (`level = s->impactVolume; PlaySfxGroupOneShot(group, 65535.0f * level / 127.0f);`, same function, 8 to 0).
- **A field saved in a local and read again from the global**: `alpha = Opacity.a; Opacity.a = Opacity.a * fade / 255; ... Opacity.a = alpha;` (DrawCharacterSelectFadeOut, 5 to 0).
- **`old = x; x += n; new = x;` keeps the loaded value in place, `x = old + n;` copies `old`** (AddTurboMeter).
- **`p->x += k * (t - p->x)` and `p->x = p->x + k * (t - p->x)` give the same instructions but other registers.**
  Seen here: four such lerps through a pointer, with constants shared by two statements, got the original's registers only as `s->unk_0x80 = s->unk_0x80 + 0.25f * (...)` (UpdateRacerSfxParamsMaybe, 32 masked wrong lines to 6).
- **A value computed in place across a ternary**: `plate = (flags >> 4) & 3; plate += c ? 5 : 1;` (CreditsStateDraw).
- **`x & ~(x >> 31)` (`srawi; andc`) is in the source, and its operand order recolours the clamp**: DrawCourseGeometry's clamp to 0..31 is `~(x >> 31) & x` (9 masked wrong lines to 3; the permuter found it).

## Clamps and ternaries

`rewrite_search.py` tries ternary against `if`; the variable choices are by hand.

- **A clamp with the `fmr` of the value into the result before the compare (`fdivs f2; fcmpo f2, f3; fmr f5, f2; bge L; fmr f5, f3`) is a second variable set before an `if`.**
  Seen here: `scale = scale / 1600.0f; bank = scale; if (scale < 0.3f) bank = 0.3f;` (UpdateGhostAnimal, 283 masked wrong lines to 25 with a declaration order from stack-layout.md); `scale = scale < 0.3f ? 0.3f : scale;` loaded the constant into the result and gave `bge; b`, `bank = scale < 0.3f ? 0.3f : scale;` the same, and an `if` on one variable dropped the `fmr`.
  With the `fmr` in a branch of its own: `scale = scale <= 0.0f ? 0.1f : scale;` (DrawTextScaled).
- **A float clamp computed into a scratch register and copied with `fmr` before the compare, where the original computes it straight into the variable's register, is an assignment in the condition**: `if ((div = 1.0f + 40.0f * turn) < 1.0f) { div = 1.0f; }` dropped the `fmr` that `div = ...; if (div < 1.0f) div = 1.0f;` had (UpdateJetSkiSprayParticles, 268 to 262).
  It didn't help `dy` in UpdateJetSkiNozzleJet; the same spelling is in wrAnim (`if ((lenSq = ...) != 0.0f)`).
- **A float maximum with an `fmr` of the first operand before the compare (`fsubs f2; fsubs f0; fmr f1, f2; fcmpo f2, f0; ble L; fmr f0, f1`) is a ternary on two named locals.**
  Seen here: `excessA = distA - limit; excessB = distB - limit; excess = excessA > excessB ? excessA : excessB;` (PullTorsoWhenArmsOverstretchedMaybe, 101 wrong lines to 48); the ternary on the expressions gave a `b` around the copy, and an `if` dropped the copy and made the frame 8 bytes short.
- **An abs ternary computed in the operand's register, with no `fmr` on the positive path, writes a new variable**: `dot = ...; sign = dot < 0.0f ? -1.0f : 1.0f; lean = dot >= 0.0f ? dot : -dot;`, where `lean = lean >= 0.0f ? lean : -lean;` put the result in a new register with an `fmr` on that path (UpdateRacerSfxParamsMaybe, 87 masked wrong lines to 48).
- **A clamp with `mr` between the compare and the branch is two variables**: `c = x; idx = c; if (c >= 8) idx = 0;` (OpeningStateInit).
- **A parameter clamped in `r3` and copied to a saved register after the clamp (`addi r31, r3, 0`) is a clamped parameter copied into a second local**: `if (index < 0) index = 0; else if (...) ...; window = index;` (DrawWater, 10 to 0); the clamp in place, as a ternary chain or as an inline `ClampWindow()` did not move it.
- **A branchless clamp in `r3` that feeds a multiply, while ours computes it in `r0`, is a clamped parameter assigned in place**: `fadeAlpha = CLAMP_256(fadeAlpha); color1.a = (color1.a * fadeAlpha) >> 8;`, not the clamp inside the product (DrawTexturedPanelWithOverlayMaybe_800d5574, 14 to 0; a new `alpha` local made it worse).
- **Two copies of one clamp that compile differently are two variables** (`scale` and `pointsScale` in DrawStuntScoreNotifications, 47 to 0).
- **A branchless clamp whose first `andc` result has its own register is two variables, raw and clamped** (`tx = MAX_ZERO(u); tx = w - 1 - MAX_ZERO(w - 1 - tx);`, SampleOverlayTexAlphaAt).
- **A branchless clamp where every step (`subfic`, `andc`, `subfic`, `andc`) writes a new register is one nested expression**, not one statement per step.
  Seen here: `x = MAX_ZERO(CLAMP_MAX(x, 31));` where `x = 31 - x; x = MAX_ZERO(x); x = 31 - x; x = MAX_ZERO(x);` wrote each step back into `x`'s register (DrawCourseGeometry, 14 wrong lines to 9).
- **Two clamps in one index, with the first one's steps scheduled before the second's but its result as the second operand of the `add`, mean their `ABS` steps were statements before the index.**
  Seen here: `ix = ABS(ix); iz = ABS(iz);` then `table[(63 - MAX_ZERO(63 - iz)) * 64 + (63 - MAX_ZERO(63 - ix))]` (WavePatch_ComputeNormals, 74 to 65, and 12 to 1 with registers masked); with `ABS` inside the index, either term order put the `add` operands or the steps in the wrong order.
- **A global clamped in a register and stored once after both bounds is a ternary chain**: `g = g < 0 ? 0 : (g > 17 ? 17 : g);` (UpdateCourseOutBuoys); `if`/`else if` stores in each branch.
- **A pointer chosen by an `if`/`else` with `addi r0; mr r29, r0` is a ternary**: `volTab = voltab_index == 0 ? VolTab : DspDLSVolTab;` (SalCalcVolume, 121 to 14).
- **A ternary on a field also saved in another local, with a copy (`mr`) of the local in ours, is the field read again in the ternary's arm**: `committed = jetSki->committedCharacter; c = NextGameState == 10 ? 0 : jetSki->committedCharacter;` (UpdateJetSkiPhysicsParamsAndTricks, 3 to 0).
  The test can still use the local: with `anim = jetSki->anim;`, `IS_TRACKED_RIDER_ANIM(anim) ? jetSki->anim : ANIM_JANKY` writes the result into `anim`'s register, where `? anim :` copies `anim` first and `jetSki->anim` in the test loads the field again (`JETSKI_ANIM_LAST_FRAME`: CheckJetSkiCrash 3 to 0 and nine rider state functions 4 to 0).
- **A clamp whose compare comes after the store of the new value is an assignment inside the ternary**: `x = (x += 0.01f) > 1.0f ? 1.0f : x;` (UpdateRiderPoseAndJoints).
- **A chained assignment also decides a copy**: `w = a[i] = expr;` computes straight into `w`'s register, `a[i] = w = expr;` copies (DoPanningSetup, confirmed by the debug copy).
- **A copy scaled in place (`fmr fB, fA; fmuls fB, fB, fK`), where ours multiplies straight from `fA`, is a chained assignment and a compound multiply**: copy propagation removes `b = a; b *= k;` but not the chain.
  Seen here: `lean = climb = dot >= 0.0f ? dot : -dot; climb *= 20.0f;` (UpdateRacerSfxParamsMaybe); `front = side = 1.0f / dist; side *= ...; front *= ...;`, where `front *= ...` before `side *= ...` was still propagated, and `f32 side; f32 front;` put the copy in the higher register (UpdateRaceSfx, 37 masked wrong lines to 25).
- **A float passed as two arguments, computed into `f0` and then `frsp`, is the expression written twice (CSE'd), not a local**, as a macro would expand (AudioSettingsDrawSpeakers).
- **An expression used twice, as an inline helper's argument and as a store, can need a named local when the constants load in the other order** (`q = 2.0f - p;` in SalCalcVolume, 14 to 0; the reference decomp has no `q`).

## Assignment in a condition

`rewrite_search.py` moves an assignment into the first operand of an `if` condition and back (`assign_in_cond`, `assign_out_cond`); loops, call arguments and `sqrtf` shapes are by hand.
The general shape: ours computes into a temp, compares, and copies (`mr`/`fmr`/`addi rX, rY, 0`) into the variable's register; the original computes straight into it.

- **Integers**: `if ((macId = Cseq->prgState[midi].macId) != 0xFFFF)` (HandleEvent); `if ((sl = adsr->data.linear.slevel << 3) > 0x7FFF) sl = 0x7FFF;` (HwSetADSR); `mr.` for `if ((sl = StartGroup[i].list) != NULL)` (AddStartingEmitter).
- **`lhz` then `cmpwi` in a loop over a `u16` list is the value assigned to an `s32` in the condition**: `for (; (n = *idx) != 0; idx++)` (wrCollision's grid lookups).
- **Floats compared with zero right after they are computed**: `if ((lenSq = x * x + y * y + z * z) != 0.0f) { scale = 1.0f / sqrtf(lenSq); ... }` (LerpBoneFrame, 49 to 0; Vec2ToAngleDeg; ComputeSegment2DDirAndLength; CollideHullWithAnimalPrisms with `<= 0.0f`).
- **A sum tested, extended and tested again in one register (`fadds f7, f2, f1`, then `fadds f7, f7, f1`), where ours gives the first sum its own register, is the first sum assigned in its test**: `if ((distSq = dx * dx + dz * dz) > rr) continue; dy = ...; distSq += dy * dy;` (CollideProbeWithBreakableSpheres, 15 to 12).
  Here there is no copy to see: the first sum lands in a low register, and only the second is in the variable's.
- **The same inside an expression statement**: `pen -= (push = pen * k);` computes `push` straight into its register, where `push = pen * k; pen -= push;` gave an `fmuls` into a temp and an `fmr` (CollideProbeWithBreakableSpheres, 12 to 11).
- **A search loop's result and a later loop's counter in each other's saved registers**: `if ((firstTrack = anim->tracks[i]) != NULL) break;` (SampleAnimFrameToPoseSlot, 8 to 0), where no declaration order helped.
- **Callee-saved locals rotated with every instruction the same can come from a local assigned inside a call argument**: `if ((result = cmp(key, element = (u8*)base + size * (mid - 1))) == 0)` (SndBSearch, 8 to 0).
  When all the permuter's matches add a copy of one value, look for an embedded assignment that makes that copy.
- **A call argument computed into a callee-saved FPR and moved with `fmr f1, fN` is a local updated before the call**: `weight *= ...; Lean(..., weight);` (BuildBackwardsPose, BuildCowboyPose).

The inline `sqrtf` has shapes of its own:

- **`frsqrte` on the register the sum went to, with no `fmr`, is the sum passed straight to `sqrtf`** (`dist = sqrtf(x * x + y * y + z * z);`, StartFallMaybe, 26 to 0); a root only past a limit reuses one variable, `if (dist > len * len) { dist = sqrtf(dist); }` (BuildHandstandPose).
- **`fcmpo; fmr fX, fSum; ble; ble` with a `b` after the inline is one variable for the sum and the root, with an `else`**: `dist = dx * dx + dz * dz; if (dist > 0.0f) { dist = sqrtf(dist); } else { dist = 0.0f; }` (CalcPositionalSfxParamsMaybe_8003b16c).
- **A sum tested with a folded constant but recomputed for `frsqrte` is a local set to the constant inside the argument**: `b = -1.0f; len = sqrtf(a * a + b * b);` (DistPointToLine2D, 47 to 0).
- **An `fmr` on the path that skips the root, after `if ((n = expr) != 0.0f) { n = sqrtf(n); }`, means the sum is a compiler temp, not a named local**: a temp coalesces with the root's register, a named local never does.
  When the root is used inside one expression, the sum is written twice: `if (x * x + z * z) { s = held / sqrtf(x * x + z * z); }` (ApplyForcesAndStepJetSkiPhysics) and `invLen = 1.0f / sqrtf(...)` (RecomputeJetSkiBasisFromHullPoints) matched like the reused locals they replaced.
  When the root is kept in a variable, it is a later web of a variable used earlier: the squared speed and the speed in the count's `n` (IntegrateHullPointsAndConstraints, 93 to 14 with other changes); a fresh `speed`, as one variable or with the sum written twice, kept the `fmr` (17 to 64 by try_variants).

## Parameters

By hand.

- **Callee-saved registers in parameter order mean that a value lives in a parameter**: `samples *= 2;`, not `u32 bytes = samples * 2;` (StreamCopyChannelSamples, 32 to 0).
- **A parameter that gets a lower saved register than its siblings, while its rewritten value takes the same register, can be a new local computed from the parameter**: `x = centerX - width * 0.5f;` with `s16 x` declared among the locals, not `x -= ...` on the parameter (DrawTextCenteredX 83 to 11, DrawTextRightAligned 82 to 4, DrawTextScaledRightAligned 127 to 3).
  Where `s16 x;` goes in the declarations still decides the registers: try each place.
  The same for a loop over a parameter range: `for (i = first; i < count; i++)` with `count = first + count;`, not `for (; first < count; first++)`, put `first` and `count` in the original's registers (DrawQvGeomSubMeshes, 24 to 17).
- **A copy of a parameter that the function changes: the original's spilled value can be the copy and the changed one the parameter.**
  Seen here: `void LoadSoundStateStack(u32 kind, s32 arg) { ... state = kind;` with `kind += ...` later and the later tests on `state`, reloaded from the stack as in the original, where `kind = state;` on a `state` parameter kept `state` in a register and spilled another local (276 to 263 in `try_variants.py`, then 231 with `u32 state;` declared after `needFreeBank`).
- **A parameter moved to a saved register at entry and later truncated in place is one variable**: `fxId &= 0xFFFF;`, not `u16 fx = fxId;` (QueueVoiceSfx).
- **`extsh r0, r4; mr r3, r0` before a `blr`: a `s16` local that a dead compare also reads**, where `return (s16)weather;` and `w = weather; return w;` give `extsh r3, r4`.
  Seen here: `w = weather; if (w < 0) {} return w;` (GetWeatherIndexForDifficulty), probably a stripped debug check; any compare of `w` matches, and so does `weather = (s16)weather; return weather;`.
- **Reassigning a parameter or naming a call's value stops copy propagation and changes the order**: `volume = (u8)volume;` gave the early `clrlwi` (StreamOpen); `size = sizeof(x); memset(p, 0, size);` swapped the argument loads.
- **`addi rX, rY, 0` vs `mr rX, rY`**: a late peephole (`rewrite_as_addi` in `Peephole.c`) turns `mr` into `addi` only when the instruction right before or after it, in the first scheduling order, is an integer ALU instruction (`addi`, `li`, `mr`, `extsh`..., not loads, stores or branches).
  The final neighbours don't tell, and the permuter scores both as equal.
  Seen here: AppendRecPipesToWorldOBBs's entry copy `addi r26, r4, 0` only matched with a dead `if (block == NULL) {}` at the top, probably left by stripped debug code.
