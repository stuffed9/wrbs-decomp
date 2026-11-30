# Register allocation: case log, part 3

Clamps and ternaries, assignments in conditions and parameters.
The sections are listed at the top of [regalloc-case-log.md](regalloc-case-log.md); read [register-allocation.md](register-allocation.md) first.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

## Clamps and ternaries

`rewrite_search.py` tries ternary against `if`; the variable choices are by hand.

- **A clamp with the `fmr` of the value into the result before the compare (`fdivs f2; fcmpo f2, f3; fmr f5, f2; bge L; fmr f5, f3`) is a second variable set before an `if`.**
  Seen here: `scale = scale / 1600.0f; bank = scale; if (scale < 0.3f) bank = 0.3f;` (UpdateGhostAnimal, 283 masked wrong lines to 25 with a declaration order from stack-layout.md); `scale = scale < 0.3f ? 0.3f : scale;` loaded the constant into the result and gave `bge; b`, `bank = scale < 0.3f ? 0.3f : scale;` the same, and an `if` on one variable dropped the `fmr`.
  With the `fmr` in a branch of its own: `scale = scale <= 0.0f ? 0.1f : scale;` (DrawTextScaled).
- **A float clamp computed into a scratch register and copied with `fmr` before the compare, where the original computes it straight into the variable's register, is an assignment in the condition**: `if ((div = 1.0f + 40.0f * turn) < 1.0f) { div = 1.0f; }` dropped the `fmr` that `div = ...; if (div < 1.0f) div = 1.0f;` had (UpdateJetSkiSprayParticles, 268 to 262).
  It didn't help `dy` in UpdateJetSkiNozzleJet; the same spelling is in wrAnim (`if ((lenSq = ...) != 0.0f)`).
- **A float maximum with an `fmr` of the first operand before the compare (`fsubs f2; fsubs f0; fmr f1, f2; fcmpo f2, f0; ble L; fmr f0, f1`) is a ternary on two named locals.**
  Seen here: `excessA = distA - limit; excessB = distB - limit; excess = excessA > excessB ? excessA : excessB;` (LowerTorsoWhenLegsOverstretchedMaybe, 101 wrong lines to 48); the ternary on the expressions gave a `b` around the copy, and an `if` dropped the copy and made the frame 8 bytes short.
- **An abs ternary computed in the operand's register, with no `fmr` on the positive path, writes a new variable**: `dot = ...; sign = dot < 0.0f ? -1.0f : 1.0f; lean = dot >= 0.0f ? dot : -dot;`, where `lean = lean >= 0.0f ? lean : -lean;` put the result in a new register with an `fmr` on that path (UpdateRacerSfxParamsMaybe, 87 masked wrong lines to 48).
- **An abs ternary with `mr rT, rX` on its positive path in only the first of several identical copies is the variable's first live range**: the copy into a named local's first web never coalesces, and the later webs, which are temps, do (register-allocation.md).
  Seen here: the camera angle at the top of UpdateFishAnimal in the same `s32 angle` that its three `angle = angle >= 0.0f ? angle : -angle;` reuse (3 masked wrong lines to 0), where a separate `camAngle` local left the first copy's `mr r0, r28`.
- **A clamp with `mr` between the compare and the branch is two variables**: `c = x; idx = c; if (c >= 8) idx = 0;` (OpeningStateInit).
- **A parameter clamped in `r3` and copied to a saved register after the clamp (`addi r31, r3, 0`) is a clamped parameter copied into a second local**: `if (index < 0) index = 0; else if (...) ...; window = index;` (DrawWater, 10 to 0); the clamp in place, as a ternary chain or as an inline `ClampWindow()` did not move it.
- **A rounded quotient clamped in place where the original rounds it into a new register is a lower-bound clamp written on the raw value**: `left = (x << 7) / 640; left = 1 + MAX_ZERO(left - 1);`, where `left = (x << 7) / 640 - 1; left = MAX_ZERO(left) + 1;` gave the same instructions with the `- 1` scheduled elsewhere and other registers (WaveBG_AddRippleRect, 24 to 1; WaveBG_AddRippleCircle too).
- **A branchless clamp in `r3` that feeds a multiply, while ours computes it in `r0`, is a clamped parameter assigned in place**: `fadeAlpha = CLAMP_256(fadeAlpha); color1.a = (color1.a * fadeAlpha) >> 8;`, not the clamp inside the product (DrawTexturedPanelWithOverlayMaybe_800d5574, 14 to 0; a new `alpha` local made it worse).
- **Two copies of one clamp that compile differently are two variables** (`scale` and `pointsScale` in DrawStuntScoreNotifications, 47 to 0).
- **A branchless clamp whose first `andc` result has its own register is two variables, raw and clamped** (`tx = MAX_ZERO(u); tx = w - 1 - MAX_ZERO(w - 1 - tx);`, SampleOverlayTexAlphaAt), **or one variable with the macro's operands the other way**.
  `x = x & ~(x >> 31)` is turned into the compound `x &= ~(x >> 31)`, which keeps the raw and clamped values in one web and one register; `x = ~(x >> 31) & x` is a plain assignment and gives the clamped value a new web.
  Seen here: `#define MAX_ZERO(x) (~((x) >> 31) & (x))` with `x0 = MAX_ZERO(x0);` gave the original's `andc r4, r5, r0` (DrawJetSkiShadow, 6 masked wrong lines to 2; also WavePatch_ApplyFoamAndSprayColorsMaybe_80023734, 42 to 38), where a raw `u` and `x0 = MAX_ZERO(u)` let the IR fold the clamp into the next statement (`x0` then read once in its block).
- **A branchless clamp where every step (`subfic`, `andc`, `subfic`, `andc`) writes a new register is one nested expression**, not one statement per step.
  Seen here: `x = MAX_ZERO(CLAMP_MAX(x, 31));` where `x = 31 - x; x = MAX_ZERO(x); x = 31 - x; x = MAX_ZERO(x);` wrote each step back into `x`'s register (DrawCourseGeometry, 14 wrong lines to 9).
- **Two clamps in one index, with the first one's steps scheduled before the second's but its result as the second operand of the `add`, mean their `ABS` steps were statements before the index.**
  Seen here: `ix = ABS(ix); iz = ABS(iz);` then `table[(63 - MAX_ZERO(63 - iz)) * 64 + (63 - MAX_ZERO(63 - ix))]` (WavePatch_ComputeNormals, 74 to 65, and 12 to 1 with registers masked); with `ABS` inside the index, either term order put the `add` operands or the steps in the wrong order.
- **A global clamped in a register and stored once after both bounds is a ternary chain**: `g = g < 0 ? 0 : (g > 17 ? 17 : g);` (UpdateCourseOutBuoys); `if`/`else if` stores in each branch.
  On a float in a loop it shows only as the order of the two hoisted bound constants: the ternary hoists the upper bound's `lfs` first, `if`/`else if` the lower bound's, with the same compares and `fmr`s (`amount = amount < 0.0f ? 0.0f : (amount > 1.0f ? 1.0f : amount);`, UpdateWeatherByLapProgress, 2 to 0; `mwcc_whatif.py` named it as a scheduler tie).
- **A pointer chosen by an `if`/`else` with `addi r0; mr r29, r0` is a ternary**: `volTab = voltab_index == 0 ? VolTab : DspDLSVolTab;` (SalCalcVolume, 121 to 14).
- **A ternary on a field also saved in another local, with a copy (`mr`) of the local in ours, is the field read again in the ternary's arm**: `committed = jetSki->committedCharacter; c = NextGameState == 10 ? 0 : jetSki->committedCharacter;` (UpdateJetSkiPhysicsParamsAndTricks, 3 to 0).
  The test can still use the local: with `anim = jetSki->anim;`, `IS_TRACKED_RIDER_ANIM(anim) ? jetSki->anim : ANIM_JANKY` writes the result into `anim`'s register, where `? anim :` copies `anim` first and `jetSki->anim` in the test loads the field again (`JETSKI_ANIM_LAST_FRAME`: CheckJetSkiCrash 3 to 0 and nine rider state functions 4 to 0).
- **A clamp whose compare comes after the store of the new value is an assignment inside the ternary**: `x = (x += 0.01f) > 1.0f ? 1.0f : x;` (UpdateRiderPoseAndJoints).
- **A chained assignment also decides a copy**: `w = a[i] = expr;` computes straight into `w`'s register, `a[i] = w = expr;` copies (DoPanningSetup, confirmed by the debug copy).
- **A copy scaled in place (`fmr fB, fA; fmuls fB, fB, fK`), where ours multiplies straight from `fA`, is a chained assignment and a compound multiply**: copy propagation removes `b = a; b *= k;` but not the chain.
- **A quotient divided straight into a local's saved register and doubled in place (`divw r29, r0, r4; slwi r29, r29, 1`), where ours divides into a temp and shifts into the local, is a compound assignment**: `count = ps->numToDraw / NumHumanPlayers; count *= 2;`, not `count = ps->numToDraw / NumHumanPlayers * 2;` (DrawRainParticles, 20 masked wrong lines to 14; the same for `perPlayer` and the statement order finished it).
  Seen here: `lean = climb = dot >= 0.0f ? dot : -dot; climb *= 20.0f;` (UpdateRacerSfxParamsMaybe); `front = side = 1.0f / dist; side *= ...; front *= ...;`, where `front *= ...` before `side *= ...` was still propagated, and `f32 side; f32 front;` put the copy in the higher register (UpdateRaceSfx, 37 masked wrong lines to 25).
- **A float passed as two arguments, computed into `f0` and then `frsp`, is the expression written twice (CSE'd), not a local**, as a macro would expand (AudioSettingsDrawSpeakers).
- **A product computed into a volatile register, then copied to one local (`addi r29, r5, 0`) and shifted into another, where ours computes straight into the first, is the expression written out in both assignments (CSE'd)**: `ySize = p->width * p->height; uvSize = p->width * p->height / 4;` together before any store (MTHPSetBuffer, 3 to 0), where `uvSize = ySize / 4;` gave no copy; the second line after a store of a field recomputed the product.
- **An expression used twice, as an inline helper's argument and as a store, can need a named local when the constants load in the other order** (`q = 2.0f - p;` in SalCalcVolume, 14 to 0; the reference decomp has no `q`).

## Assignment in a condition

`rewrite_search.py` moves an assignment into the first operand of an `if` condition and back (`assign_in_cond`, `assign_out_cond`); loops, call arguments and `sqrtf` shapes are by hand.
The general shape: ours computes into a temp, compares, and copies (`mr`/`fmr`/`addi rX, rY, 0`) into the variable's register; the original computes straight into it.

This spelling removes a copy far more often than a person would write it, so a removed copy alone is not evidence (CLAUDE.md: Fakematches).
Each entry below is labelled:

- **[idiomatic]**: a lookup, a call result or a loop variable tested against NULL, 0 or a sentinel, or library code that matches a reference decomp's source. Use it freely.
- **[file habit]**: arithmetic assigned in an `if` test, kept because the same file does it in several independently matched functions (wrCollision's `impact` and distance tests, the `lenSq != 0.0f` guard before a division in wrAnim and mathUnk_80099F88). Use it in those files, or where a file already shows the habit; a one-off elsewhere is diagnosis only.
- **[diagnosis only]**: an assignment nested in a ternary, in arithmetic or in a compound assignment. It shows where the copy comes from, but don't commit it: find another spelling or leave the function nonmatching with a `TODO`.

- **[idiomatic] Integers**: `if ((macId = Cseq->prgState[midi].macId) != 0xFFFF)` (HandleEvent, as in refs/SFA-Decomp's musyx `seq.c`); `if ((sl = adsr->data.linear.slevel << 3) > 0x7FFF) sl = 0x7FFF;` (HwSetADSR, MusyX); `mr.` for `if ((sl = StartGroup[i].list) != NULL)` (AddStartingEmitter).
- **[idiomatic] `lhz` then `cmpwi` in a loop over a `u16` list is the value assigned to an `s32` in the condition**: `for (; (n = *idx) != 0; idx++)` (wrCollision's grid lookups).
- **[file habit] Floats compared with zero right after they are computed**: `if ((lenSq = x * x + y * y + z * z) != 0.0f) { scale = 1.0f / sqrtf(lenSq); ... }` (LerpBoneFrame, 49 to 0; Vec2ToAngleDeg; ComputeSegment2DDirAndLength; CollideHullWithAnimalPrisms with `<= 0.0f`).
  `mwcc_whatif.py` points at it when the best reversal is an `exprprop` of the variable into the test (`line N: k replaced by (...), from the assignment at line M`): the IR optimizer replaces a variable read once in the block by its expression, and the original read the assigned value instead.
  Seen here: `if ((k = upX * joint->delta.x + upY * joint->delta.y + upZ * joint->delta.z) < 0.0f)` after `dx`, `dy`, `dz`, as in its wrRider sibling SolveHandlebarPoleJointsMaybe (UpdateRiderJointSpringsMaybe, 86 to 10).
- **[accepted by the user] A one-off float test in wrjetski**: `if ((s = jetSki->input.stickY / 70.0f) < 0.0f) { s *= s; ...` (ApplyForcesAndStepJetSkiPhysics, 4 to 0). Not the file's habit, but every plain spelling left the later values of `s` in another register, and the user chose it over a nonmatching function; the `TODO` in the source lists what was tried.
- **[file habit] A sum tested, extended and tested again in one register (`fadds f7, f2, f1`, then `fadds f7, f7, f1`), where ours gives the first sum its own register, is the first sum assigned in its test**: `if ((distSq = dx * dx + dz * dz) > rr) continue; dy = ...; distSq += dy * dy;` (CollideProbeWithBreakableSpheres, 15 to 12).
  Here there is no copy to see: the first sum lands in a low register, and only the second is in the variable's.
- **[file habit] The same test where the extended sum gets a new register (`fadds f2, f2, f1` tested, then `fadds f8, f2, f1` tested and passed to `sqrtf`) is two variables, each assigned in its test**: `if ((dist = dx * dx + dz * dz) > rr) continue; dy = ...; if ((distSq = dist + dy * dy) >= rr) continue; dist = sqrtf(distSq);` (CollideProbeWithAnimalSpheres).
  `distSq = dist + dy * dy;` as a statement before the `if` gave an `fadds` into a temp and an `fmr` after the compare, and `distSq += dy * dy;` kept both sums in one register; `f32 distSq;` also had to be declared before the `x`, `y`, `z` locals, which take the next registers.
- **[diagnosis only] An abs ternary on a value computed just before it, with the value in a temp and an `fmr` after the compare**: `absSide = ((side = ...) >= 0.0f) ? side : -side;` removes the `fmr` (CheckCollisionWithBreakables), but the user rejected it as source no one would write, so it is not committed and the function stays nonmatching.
  In the same function, `if ((impact = -p->vel.x * dx - p->vel.z * dz) < 0.0f) continue;` [file habit] dropped another `fmr` and is kept, but `across = ((across = ...) >= 0.0f) ? across : -across;` on one variable did not: not solved, its `TODO` lists what was tried.
- **[accepted by the user] A field assigned inside a compound assignment to another field, in wrAnimal**: `animal->position.x += animal->velocity.x = speed * SinTable[...];` (and `.z`), the same two lines in 7 functions.
  The original adds the product from its register; as separate statements the store to `velocity.x` is loaded back, and an inline helper with `vx`/`vz` locals or a chained `velocity.x = v = ...` did not match either (UpdateTutDolphinAnimal, UpdateFishAnimal and UpdateOrcaAnimal, 0 to 24-57 wrong lines each).
  Kept with a `TODO` at each use; the repetition suggests a copy-pasted line or a macro.
- **[diagnosis only] The same inside an expression statement**: `pen -= (push = pen * k);` computes `push` straight into its register, where `push = pen * k; pen -= push;` gave an `fmuls` into a temp and an `fmr` (CollideProbeWithBreakableSpheres, 12 to 11).
- **[idiomatic] A search loop's result and a later loop's counter in each other's saved registers**: `if ((firstTrack = anim->tracks[i]) != NULL) break;` (SampleAnimFrameToPoseSlot, 8 to 0), where no declaration order helped.
- **The reverse: a field read again in each test of a loop condition, in place of a variable assigned in the first test**: the CSE temp of the load is created later than the variable's later web, so it is coloured earlier.
  Seen here: `buoys[idx].chainGroup != 0 && buoys[idx].chainGroup != 2 && j + 3 != buoys[idx].chainGroup && --k > 0` in place of `(group = buoys[idx].chainGroup) != 0 && group != 2 && ...` (InitBuoys_800c0688, 34 masked wrong lines to 19).
- **[idiomatic] Callee-saved locals rotated with every instruction the same can come from a local assigned inside a call argument**: `if ((result = cmp(key, element = (u8*)base + size * (mid - 1))) == 0)` (SndBSearch, 8 to 0).
  This one is MusyX and matches refs/SFA-Decomp's `snd_service.c`, which is the evidence; in game code, an assignment inside a call argument is diagnosis only.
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
  The same for a loop over a parameter range: `end = first + count;` then `for (i = first; i < end; i++)`, with `s32 end;` declared right after `i`, not `for (; first < count; first++)` or `count = first + count;` (DrawQvGeomSubMeshes and DrawQvGeomSubMeshRangeSorted, 30 to 4 and 14 to 0 in `try_variants.py`, with the cast local of the next note).
- **A pointer parameter coloured like a named local (out of parameter order, between the locals) can be a local cast from a parameter of another type.**
  Seen here: `GeomStruct* obj = (GeomStruct*)binObj;` on a `BinObj* binObj` parameter, declared where the register says (first, or after `dl`), matched EditMeshMakeObjSetupDL (32 to 0), GetSetupDLSizeForObject (12 to 0) and the two Draw functions of editMesh.c.
  A copy of the same type (`GeomStruct* obj = geom;`) gave the same registers but left the entry copy as `mr r28, r4` in another slot (2 lines), where the cast gave the original's `addi r28, r4, 0` after the other parameter copies.
- **A value loaded right after a bounds check and read by the next test, where `mwcc_whatif.py` says the original reads the variable instead of propagating its expression (`exprprop`), can be the parameter rewritten in place**: `idx = Music.trackToFileIdx[idx];` on an `int idx` parameter, where a `fileIdx` local swapped two volatile registers (PlayMusicStream, 12 to 0).
  The IR optimizer propagates an assignment's expression into a variable's only read in the same block, but never when the variable is read by its own right-hand side (`IroPropagate_PropagateExpressions` in refs/mwcc), so the reassignment keeps the value in the variable.
  The assignment written inside the test (`if (Music.fileIdxToDvdEntry[fileIdx = ...] < 0)`) matched too, but nested in an index it is a fakematch.
  A pointer local works the same when it is stepped in place: `u32* ref = scene->textureRefArray;` before the `if`, then `ref += i;` inside it, where `u32* ref = &refs[i];` was propagated into the next test and the address's CSE temp took the register of the remap byte (SpriteInit, 7 to 0; `ref = &ref[i];` matched too).
- **A copy of a parameter that the function changes: the original's spilled value can be the copy and the changed one the parameter.**
  Seen here: `void LoadSoundStateStack(u32 kind, s32 arg) { ... state = kind;` with `kind += ...` later and the later tests on `state`, reloaded from the stack as in the original, where `kind = state;` on a `state` parameter kept `state` in a register and spilled another local (276 to 263 in `try_variants.py`, then 231 with `u32 state;` declared after `needFreeBank`).
- **Parameters in saved registers in another order than ours, where each shares its register with a later local of the same role (`hintX` and `perpX` both in `f29`), are the parameters reused for those values**: `hintX = dy * sideZ - dz * sideY;` (and `hintY`, `hintZ`) for the perpendicular of a hint vector, not new `perpX`/`perpY`/`perpZ` locals (SolveTwoBoneIkMaybe, 11 to 0).
  No declaration order could do it (`mwcc_explain.py` said so): the locals took `f29` to `f31` first and the parameters, which interfere with each other but not with them, then took the lowest of the three in reverse parameter order.
- **A parameter moved to a saved register at entry and later truncated in place is one variable**: `fxId &= 0xFFFF;`, not `u16 fx = fxId;` (QueueVoiceSfx).
- **`extsh r0, r4; mr r3, r0` before a `blr`: a `s16` local that a dead compare also reads**, where `return (s16)weather;` and `w = weather; return w;` give `extsh r3, r4`.
  Seen here: `w = weather; if (w < 0) {} return w;` (GetWeatherIndexForDifficulty), probably a stripped debug check; any compare of `w` matches, and so does `weather = (s16)weather; return weather;`.
- **Reassigning a parameter or naming a call's value stops copy propagation and changes the order**: `volume = (u8)volume;` gave the early `clrlwi` (StreamOpen); `size = sizeof(x); memset(p, 0, size);` swapped the argument loads.
- **A pointer parameter in the highest saved register, above locals that ours colours first, with every instruction the same: one more value lived beside it, so it went to the second simplify pass.**
  The backend's copy propagation keeps a copy only into a named local or an IR object (`CopyPropagation.c` skips registers up to `gInitialObjectGPRLast`), so a call's result copied into a named local stays as a value of its own, live beside the parameter, and coalesces away after colouring.
  Seen here: `nearest = FindNearestBuoy(...); next = nearest; next++;` with `s16 nearest`, not `next = FindNearestBuoy(...) + 1;`, put `out` in `r31` (GetFallenCamBehindDirMaybe, 36 masked wrong lines to 15; `mwcc_whatif.py` named the kept `mr` of the result as a `bcopy`).
  `next = nearest + 1;` added an `extsh` of `nearest`, and an `s32 nearest` extended the call's result.
  To find which parameter needs the extra neighbour, replay the colouring with `tools/mwcc_colouring.py` (`simulate`) after raising one node's degree or renumbering it: in BuildHandstandPose it showed that `playerId` needs the two neighbours that `slot` and `frame` have, the results of the last calls (not solved; its `TODO` lists what was tried).
- **`addi rX, rY, 0` vs `mr rX, rY`**: a late peephole (`rewrite_as_addi` in `Peephole.c`) turns `mr` into `addi` only when the instruction right before or after it, in the first scheduling order, is an integer ALU instruction (`addi`, `li`, `mr`, `extsh`..., not loads, stores or branches).
  The final neighbours don't tell, and the permuter scores both as equal.
  Seen here: AppendRecPipesToWorldOBBs's entry copy `addi r26, r4, 0` only matched with a dead `if (block == NULL) {}` at the top, probably left by stripped debug code.
