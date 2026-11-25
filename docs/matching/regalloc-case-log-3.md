# Register allocation: case log, part 3

The sections of [regalloc-case-log.md](regalloc-case-log.md) on clamps and ternaries, on assignments in conditions and on parameters; its top lists every section.
Read [register-allocation.md](register-allocation.md) first: it has the method and how MWCC colours registers.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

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
- **A ternary on a field that was also saved in another local, with `addi r0, r8, 0` before the branch and `mr r30, r0` in the else (the original: `mr r30, r8`), is the field read again in the ternary.**
  Seen here: `committed = jetSki->committedCharacter; c = NextGameState == 10 ? 0 : jetSki->committedCharacter;` matched (UpdateJetSkiPhysicsParamsAndTricks, 3 wrong lines to 0, try_variants), where `c = field; committed = c; c = cond ? 0 : c;` gave the copy and `c = cond ? 0 : committed;` changed the code (64).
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
- **A search loop's result and a later loop's counter in each other's saved registers can be the result assigned in the `if`.**
  Seen here: `do { if ((firstTrack = anim->tracks[i]) != NULL) break; } while (i++ < numTracks);` matched, where `firstTrack = anim->tracks[i]; if (firstTrack != NULL) break;` swapped `firstTrack` with the counter of the loop that follows (SampleAnimFrameToPoseSlot and SampleAnimFrameToPoseSlotYawOnly, 8 wrong lines to 0).
  Every declaration order and a separate counter for the search loop had not changed it.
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
