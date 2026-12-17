# Register allocation: case log, part 3

Clamps and ternaries, and assignments in conditions.
The sections are listed at the top of [regalloc-case-log.md](regalloc-case-log.md); read [register-allocation.md](register-allocation.md) first.
Parameters are in [regalloc-parameters.md](regalloc-parameters.md).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

## Clamps and ternaries

`rewrite_search.py` tries ternary against `if`; the variable choices are by hand.

- **A clamp with the `fmr` of the value into the result before the compare (`fdivs f2; fcmpo f2, f3; fmr f5, f2; bge L; fmr f5, f3`) is a second variable set before an `if`.**
  Seen here: `scale = scale / 1600.0f; bank = scale; if (scale < 0.3f) bank = 0.3f;` (UpdateGhostAnimal, with a declaration order from stack-layout.md); either ternary loaded the constant into the result and gave `bge; b`, and an `if` on one variable dropped the `fmr`.
  With the `fmr` in a branch of its own: `scale = scale <= 0.0f ? 0.1f : scale;` (DrawTextScaled).
- **A float clamp computed into a scratch register and copied with `fmr` before the compare, where the original computes it straight into the variable's register, is an assignment in the condition**: `if ((div = 1.0f + 40.0f * turn) < 1.0f) { div = 1.0f; }` dropped the `fmr` that `div = ...; if (div < 1.0f) div = 1.0f;` had (UpdateJetSkiSprayParticles).
  It didn't help `dy` in UpdateJetSkiNozzleJet; the same spelling is in wrAnim (`if ((lenSq = ...) != 0.0f)`).
  See [Assignment in a condition](#assignment-in-a-condition) for when this spelling may be committed.
- **A float maximum with an `fmr` of the first operand before the compare (`fsubs f2; fsubs f0; fmr f1, f2; fcmpo f2, f0; ble L; fmr f0, f1`) is a ternary on two named locals.**
  Seen here: `excessA = distA - limit; excessB = distB - limit; excess = excessA > excessB ? excessA : excessB;` (LowerTorsoWhenLegsOverstretchedMaybe); the ternary on the expressions gave a `b` around the copy, and an `if` dropped the copy and made the frame 8 bytes short.
- **An abs ternary computed in the operand's register, with no `fmr` on the positive path, writes a new variable**: `dot = ...; sign = dot < 0.0f ? -1.0f : 1.0f; lean = ABS(dot);`, where `lean = ABS(lean);` put the result in a new register with an `fmr` on that path (UpdateRacerSfxParamsMaybe).
- **An abs ternary with `mr rT, rX` on its positive path in only the first of several identical copies is the variable's first live range**: the copy into a named local's first web never coalesces, and the later webs, which are temps, do (register-allocation.md).
  Seen here: the camera angle at the top of UpdateFishAnimal in the same `s32 angle` that its three `angle = angle >= 0.0f ? angle : -angle;` reuse, where a separate `camAngle` local left the first copy's `mr r0, r28`.
  These compare an `s32` with `0.0f`, so the original converts it to float for the test; our `ABS` macro compares with an integer `0` and gave 108 bytes less code, so they stay written out.
  The reverse: InitRaceProgressAndScores's first bounds loop has an `fmr` on the positive path of its abs values, where the original negates in place as in the second loop, so the original's `x` and `z` had an earlier web.
  Only the chained `PlayerX = x = 0.0f;` gives them one (137 to 129 masked), since a plain `x = 0.0f; PlayerX = x;` is propagated away; with it the function matches (8 to 0), and its `TODO` says that the zero is never read.
  With `x = ABS(field);` in both loops (written as if/else before), the `fmr` goes away without the zeroing, but the stunt flags loop at the top of the function spills one more register (frame 8 bigger), so the zeroing stays.
- **A clamp with `mr` between the compare and the branch is two variables**: `c = x; idx = c; if (c >= 8) idx = 0;` (OpeningStateInit).
- **A parameter clamped in `r3` and copied to a saved register after the clamp (`addi r31, r3, 0`) is a clamped parameter copied into a second local**: `if (index < 0) index = 0; else if (...) ...; window = index;` (DrawWater); the clamp in place, as a ternary chain or as an inline `ClampWindow()` did not move it.
- **A rounded quotient clamped in place where the original rounds it into a new register is a lower-bound clamp written on the raw value**: `left = (x << 7) / 640; left = 1 + MAX_ZERO(left - 1);`, where `left = (x << 7) / 640 - 1; left = MAX_ZERO(left) + 1;` gave the same instructions with the `- 1` scheduled elsewhere and other registers (WaveBG_AddRippleRect, WaveBG_AddRippleCircle).
- **A branchless clamp in `r3` that feeds a multiply, while ours computes it in `r0`, is a clamped parameter assigned in place**: `fadeAlpha = CLAMP_256(fadeAlpha); color1.a = (color1.a * fadeAlpha) >> 8;`, not the clamp inside the product (DrawTexturedPanelWithOverlayMaybe_800d5574; a new `alpha` local made it worse).
- **Two copies of one clamp that compile differently are two variables** (`scale` and `pointsScale` in DrawStuntScoreNotifications).
- **A branchless clamp whose first `andc` result has its own register is two variables, raw and clamped** (`tx = MAX_ZERO(u); tx = w - 1 - MAX_ZERO(w - 1 - tx);`, SampleCourseLightMapAlphaAt), **or one variable with the macro's operands the other way**.
  `x = x & ~(x >> 31)` is turned into the compound `x &= ~(x >> 31)`, which keeps the raw and clamped values in one web and one register; `x = ~(x >> 31) & x` is a plain assignment and gives the clamped value a new web.
  Seen here: `#define MAX_ZERO(x) (~((x) >> 31) & (x))` with `x0 = MAX_ZERO(x0);` gave the original's `andc r4, r5, r0` (DrawJetSkiShadow, also WavePatch_ApplyFoamAndSprayColorsMaybe_80023734), where a raw `u` and `x0 = MAX_ZERO(u)` let the IR fold the clamp into the next statement.
  The compound form reads `x` once, so the IR can also move the expression assigned to `x` just before into the clamp: waveBG's five screen-space water functions went from 999 masked lines in the unit to 877 with the macro turned around, as in wave.c and waveDraw.c (see [loads-stores-cse.md](loads-stores-cse.md), What MWCC keeps).
- **A branchless clamp where every step (`subfic`, `andc`, `subfic`, `andc`) writes a new register is one nested expression**, not one statement per step.
  Seen here: `x = MAX_ZERO(CLAMP_MAX(x, 31));` where four statements wrote each step back into `x`'s register (DrawCourseGeometry).
- **Two clamps in one index, with the first one's steps scheduled before the second's but its result as the second operand of the `add`, mean their `ABS` steps were statements before the index.**
  Seen here: `ix = ABS(ix); iz = ABS(iz);` then `ix = CLAMP_MAX(ix, 63); iz = CLAMP_MAX(iz, 63);` and `table[(iz << 6) + ix]` (WavePatch_ComputeNormals); with `ABS` inside the index, either term order put the `add` operands or the steps in the wrong order.
  The clamps inline in the index, `table[(63 - MAX_ZERO(63 - iz)) * 64 + (63 - MAX_ZERO(63 - ix))]`, gave the same instructions with the `add`'s operands swapped and other registers (75 wrong lines against 0), and `iz * 64 + ix` or `ix + (iz << 6)` swapped the operands too (1).
- **A difference and its `ABS` in two registers, where ours computes the `ABS` in the difference's register, is the difference in a local of its own**: `relX = x - w->x; dx = ABS(relX) << 6;` (GetWakeHeightAt, 26 to 8 on the try_variants scale), where `dx = ABS(x - w->x) << 6` and `dx = x - w->x; dx = ABS(dx) << 6;` gave other registers.
- **A global clamped in a register and stored once after both bounds is a ternary chain**: `g = g < 0 ? 0 : (g > 17 ? 17 : g);` (UpdateCourseOutBuoys); `if`/`else if` stores in each branch.
  On a float in a loop it shows only as the order of the two hoisted bound constants: the ternary hoists the upper bound's `lfs` first, `if`/`else if` the lower bound's, with the same compares and `fmr`s (`amount = amount < 0.0f ? 0.0f : (amount > 1.0f ? 1.0f : amount);`, UpdateWeatherByLapProgress; `mwcc_whatif.py` named it as a scheduler tie).
- **A pointer chosen by an `if`/`else` with `addi r0; mr r29, r0` is a ternary**: `volTab = voltab_index == 0 ? VolTab : dspDLSVolTab;` (salCalcVolume).
- **A ternary on a field also saved in another local, with a copy (`mr`) of the local in ours, is the field read again in the ternary's arm**: `committed = jetSki->committedCharacter; c = NextGameState == 10 ? 0 : jetSki->committedCharacter;` (UpdateJetSkiPhysicsParamsAndTricks).
  The test can still use the local, as in the `JETSKI_ANIM_LAST_FRAME` macro of the rider state functions (see "A ternary that tests a local" in [loads-stores-cse.md](loads-stores-cse.md)).
- **A `c ? K : 0` value coloured after the code that follows it, where the original colours it first, can be an inline's result: `return K;` in a branch of the inline.**
  A ternary's value is an IR lowering temp, created after every frontend object, so it gets a low virtual register and is coloured late; an inline's result temp is created at its expansion, between the locals of the inlines around it.
  `mwcc_explain.py` shows it as a creation order search that moves the value next to the locals of the next inline.
  Seen here: `b6 = HullPointTrackBit(points, idx, 64);`, with `if (result) { return bit; } return 0;` in the inline, where `b6 = HullPointLeavesTrack(points, idx) ? 64 : 0;` gave test 8's flags `r0, r5, r6` instead of `r5, r6, r7` (UpdateJetSkiGroundTracks, 25 to 0).
- **A clamp whose compare comes after the store of the new value is an assignment inside the ternary**: `x = (x += 0.01f) > 1.0f ? 1.0f : x;` (RaiseCrouchDip, inlined into UpdateRiderPoseAndJoints).
  The compare uses the sum in its register and the other arm loads the field again; as two statements MWCC loads the sum back for the compare and reuses that load in the arm (4 lines, the same with a `MIN` macro after the `+=`), and an `if`, a comma or an inline `MinF` are 26 to 44 lines off.
  The test on a compound assignment has the same signature in UpdateBreakables, whose `b->angle3 += 4.0f;` as a statement before `if (b->angle3 >= 360.0f)` loads the sum back (4 lines for each of its two wraps).
  The store of the field to itself in the other arm needs the ternary, and a scan of the original asm found that shape nowhere else.
  No plain spelling matches with GC/1.0, 1.1, 1.2.5 or 1.2.5n, a `MIN` macro on `x + 0.01f` included, so the user took it as the source: an assignment in a ternary is not a fakematch by itself.
- **A chained assignment also decides a copy**: `w = a[i] = expr;` computes straight into `w`'s register, `a[i] = w = expr;` copies (DoPanningSetup, confirmed by the debug copy).
- **A copy scaled in place (`fmr fB, fA; fmuls fB, fB, fK`), where ours multiplies straight from `fA`, is a chained assignment and a compound multiply**: copy propagation removes `b = a; b *= k;` but not the chain.
  Seen here: `lean = climb = ABS(dot); climb *= 20.0f;` (UpdateRacerSfxParamsMaybe); `front = side = 1.0f / dist; side *= ...; front *= ...;`, where `front *= ...` before `side *= ...` was still propagated, and `f32 side; f32 front;` put the copy in the higher register (UpdateRaceSfx).
- **A quotient divided straight into a local's saved register and doubled in place (`divw r29, r0, r4; slwi r29, r29, 1`), where ours divides into a temp and shifts into the local, is a compound assignment**: `count = ps->numToDraw / NumHumanPlayers; count *= 2;`, not `count = ps->numToDraw / NumHumanPlayers * 2;` (DrawRainParticles; the same for `perPlayer` and the statement order finished it).
- **A float passed as two arguments, computed into `f0` and then `frsp`, is the expression written twice (CSE'd), not a local**, as a macro would expand (AudioSettingsDrawSpeakers).
- **A product computed into a volatile register, then copied to one local (`addi r29, r5, 0`) and shifted into another, where ours computes straight into the first, is the expression written out in both assignments (CSE'd)**: `ySize = p->width * p->height; uvSize = p->width * p->height / 4;` together before any store (MTHPSetBuffer), where `uvSize = ySize / 4;` gave no copy; the second line after a store of a field recomputed the product.
- **An expression used twice, as an inline helper's argument and as a store, can need a named local when the constants load in the other order** (`q = 2.0f - p;` in salCalcVolume; the reference decomp has no `q`).

## Assignment in a condition

`rewrite_search.py` moves an assignment into the first operand of an `if` condition and back (`assign_in_cond`, `assign_out_cond`); loops, call arguments and `sqrtf` shapes are by hand.
The general shape: ours computes into a temp, compares, and copies (`mr`/`fmr`/`addi rX, rY, 0`) into the variable's register; the original computes straight into it.

This spelling removes a copy far more often than a person would write it, so a removed copy alone is not evidence (CLAUDE.md: Fakematches).
The reason it matches so often: the value of an assignment is not copy-propagated, so a nested assignment does for one value what `#pragma opt_propagation off` or `global_optimizer off` does for a whole function.
Melee's 2026 cleanups replaced such pragmas with exactly these spellings and stayed byte-identical: `if ((arg1 = 0x80) >= 0x7B)`, `if ((entry = &table[arg1])->unk5 != 0)`, `scan.cursor = (base = arr);`, `f(stageinfo = &stage_info);` (melee#3484).
That is a compiler fact, not evidence that the developers wrote them; the labels below still decide.
Each entry below is labelled:

- **[idiomatic]**: a lookup, a call result or a loop variable tested against NULL, 0 or a sentinel, or library code that matches a reference decomp's source. Use it freely.
- **[file habit]**: arithmetic assigned in an `if` test, kept because the same file does it in several independently matched functions (wrCollision's `impact` and distance tests, the `lenSq != 0.0f` guard before a division in wrAnim and wrMath). Use it in those files, or where a file already shows the habit; a one-off elsewhere is diagnosis only.
- **[diagnosis only]**: an assignment nested in arithmetic. It shows where the copy comes from, but don't commit it: find another spelling or leave the function nonmatching with a `TODO`.
- **[if nothing else matches]**: an assignment nested in a ternary or in a compound assignment. Try the plain spellings first, and keep it only when none of them matches (the crouch dip clamp above).

The reference decomps agree with the `[diagnosis only]` label, though none of them writes it down as a rule (measured 2026-12-02 over their full git histories):

- ac-decomp's own game code has none in its whole history.
  Its only two are shared library code: the SDK's `CARDBios.c`, and jaudio's `switch (*(lbzu = &track->trackState))`, which pikmin's copy of the same line labels "fakematch, but oh well".
- melee labels them (`FAKE MATCH: comma operator required for regalloc`) or hides them behind `#ifdef MUST_MATCH`, and its cleanup commits removed them.
  65 of the 78 that our scan finds in its tree date from its July to September 2026 push to 100%, so `git blame` a melee line before you cite it as style.
- dolsdk2001, which is a decomp too, assigns in conditions (`if ((len = exi->immLen) != 0)`) and once in a call argument, but never inside a ternary or as an arithmetic operand.

When only a nested assignment matches, melee's cleanup commits found these behind it; try them before you leave a `TODO`:

- A macro that evaluates its argument twice: `f = *(p = &item->x40_vel.y); if (f < 0) f = -f;` was `ABS(item->x40_vel.y)`, with `#define ABS(x) ((x) < 0 ? -(x) : (x))` (melee `74297a114`).
  Ours is `ABS` in `include/wr/macros.h`, the same as ac-decomp's `(((x) >= 0) ? (x) : -(x))`.
- A wrong object model: `*(item_kinds = &spawner->x4.x4) = HSD_MemAlloc(...)` was a store to a global, `it_804A0E30.x4.x4 = HSD_MemAlloc(...)` (melee `247b1ef48`; see "Structs and object boundaries" in CLAUDE.md).
- The value written where it is used: `arg1 -= (tmp = 0x7B); if (lb_800144C8(..., arg1, arg2))` was `if (lb_800144C8(..., arg1 -= FtColAnim_SpycloakStart, arg2))` (melee `c29c67335`).
- Plain statements, once the code around them was right (melee `eb649cc09`, grshrineroute).
- Ours: the expression written out in each use, as a macro is: the IR CSE makes its temp at the second use and assigns it inside the first use's expression, the same IR as the nested assignment.
  Code generation evaluates a float operator's left operand first (`emit_binary_fpr_instruction`), so the other operands' loads are numbered before the value's own; when `mwcc_explain.py --bands` asks for that, look for this.
  Seen here: `distortX = 4.0f * (m[2][0] * (distortion = LERP(a, b, t)));` matched written as `distortX = 4.0f * (m[2][0] * LERP(a, b, t)); distortZ = 4.0f * (m[2][2] * LERP(a, b, t));` with no `distortion` (WavePatch_ComputeRefractionTexCoordsAndTangents, 26 wrong lines to 0); the local and the statements in any order of 120 did not.

- **[idiomatic] Integers**: `if ((macId = cseq->prgState[midi].macId) != 0xFFFF)` (HandleEvent, as in refs/SFA-Decomp's musyx `seq.c`); `if ((sl = adsr->data.linear.slevel << 3) > 0x7FFF) sl = 0x7FFF;` (hwSetADSR, MusyX); `mr.` for `if ((sl = startGroup[i].list) != NULL)` (AddStartingEmitter).
- **[idiomatic] `lhz` then `cmpwi` in a loop over a `u16` list is the value assigned to an `s32` in the condition**: `for (; (n = *idx) != 0; idx++)` (wrCollision's grid lookups).
- **[file habit] Floats compared with zero right after they are computed**: `if ((lenSq = x * x + y * y + z * z) != 0.0f) { scale = 1.0f / sqrtf(lenSq); ... }` (LerpBoneFrame; Vec2ToAngleDeg; ComputeSegment2DDirAndLength; CollideHullWithAnimalPrisms with `<= 0.0f`).
  `mwcc_whatif.py` points at it when the best reversal is an `exprprop` of the variable into the test (`line N: k replaced by (...), from the assignment at line M`): the IR optimizer replaces a variable read once in the block by its expression, and the original read the assigned value instead.
  Seen here: `if ((k = upX * joint->delta.x + upY * joint->delta.y + upZ * joint->delta.z) < 0.0f)` after `dx`, `dy`, `dz`, as in its wrRider sibling SolveHandlebarPoleJointsMaybe (UpdateRiderJointSpringsMaybe).
  A clamp of the value gives the same `fmr` before the compare, and a length tested against a bound and then passed to an inlined `sqrtf` gives an `fmr` and a `b` around it (the inline's argument doesn't merge with a named local's first web); both go when the value is assigned in the test.
  Seen here: `if ((fwd = dx * f.x + dy * f.y + dz * f.z) > -0.1f) fwd = -0.1f;` and `if ((t = vx * vx + vy * vy + vz * vz) > (DIMS.thighLength + DIMS.shinLength - 2.0f) * (DIMS.thighLength + DIMS.shinLength - 2.0f))` with the bound written out, as BuildPoseFromAnimWithArmIK in the same file has it; a `reach` local for the bound kept the copies (BuildHoldOnPose).
- **[file habit] An `s16` global stepped and wrapped, where the original compares the `extsh`'d sum in its register and ours stores it and loads it back with `lha`, is the step assigned in the test**: `if ((WaveBGBrushPulse = WaveBGBrushPulse + 1 + WaveBGFadingOut * 3) > 17)` (WaveBGUpdateTitleScreen, 13 to 0 masked), as WaveBGUpdateWaves' matched `if ((WaveBGFadeAlpha -= 0x10) < -0x10)` in the same file.
  The compound `+= 1 + WaveBGFadingOut * 3` swaps the `add` operands (1 line).
- **[accepted by the user] A one-off float test in wrjetski**: `if ((s = jetSki->input.stickY / 70.0f) < 0.0f) { s *= s; ...` (ApplyForcesAndStepJetSkiPhysics).
  Not the file's habit, but every plain spelling left the later values of `s` in another register, and the user chose it over a nonmatching function; the `TODO` in the source lists what was tried.
- **[file habit] A sum tested, extended and tested again in one register (`fadds f7, f2, f1`, then `fadds f7, f7, f1`), where ours gives the first sum its own register, is the first sum assigned in its test**: `if ((distSq = dx * dx + dz * dz) > rr) continue; dy = ...; distSq += dy * dy;` (CollideProbeWithBreakableSpheres).
  Here there is no copy to see: the first sum lands in a low register, and only the second is in the variable's.
- **[file habit] The same test where the extended sum gets a new register (`fadds f2, f2, f1` tested, then `fadds f8, f2, f1` tested and passed to `sqrtf`) is two variables, each assigned in its test**: `if ((dist = dx * dx + dz * dz) > rr) continue; dy = ...; if ((distSq = dist + dy * dy) >= rr) continue; dist = sqrtf(distSq);` (CollideProbeWithAnimalSpheres).
  `distSq = dist + dy * dy;` as a statement before the `if` gave an `fadds` into a temp and an `fmr` after the compare, and `distSq += dy * dy;` kept both sums in one register; `f32 distSq;` also had to be declared before the `x`, `y`, `z` locals, which take the next registers.
- **An abs ternary on a value computed just before it, with the value in a temp and an `fmr` after the compare**: `absSide = ((side = ...) >= 0.0f) ? side : -side;` removes the `fmr` (CheckCollisionWithBreakables), but a plain spelling matches too, and the source has that one.
  What matched instead is the value in a later web of a variable used earlier in the function, which is a temp and coalesces (register-allocation.md): `dist = ...; absSide = ABS(dist);` for `side`, whose sign is tested after (29 masked wrong lines to 22, structure 3 to 1).
  Where the value is only tested, the macro on the expression in the test is a temp too and gives the same bytes without reusing a variable: `if (ABS(ex * breakable->quat.z + ez * breakable->quat.w) > breakable->sphereRadius) continue;` for `across`, and `if (ABS(breakable->position.y - p->pos.y) > breakable->float_0x44) continue;` for the three `dy` tests.
  In the same function, `if ((impact = -p->vel.x * dx - p->vel.z * dz) < 0.0f) continue;` [file habit] dropped another `fmr` and is kept.
- **[accepted by the user] A field assigned inside a compound assignment to another field, in wrAnimal**: `animal->position.x += animal->velocity.x = speed * SinTable[...];` (and `.z`), the same two lines in 7 functions.
  The original adds the product from its register; as separate statements the store to `velocity.x` is loaded back, and an inline helper or a chained `velocity.x = v = ...` did not match either (UpdateTutDolphinAnimal, UpdateFishAnimal, UpdateOrcaAnimal).
  Kept with a `TODO` at each use; the repetition suggests a copy-pasted line or a macro.
- **[if nothing else matches] The same inside an expression statement**: `pen -= (push = pen * k);` computes `push` straight into its register, where `push = pen * k; pen -= push;` gave an `fmuls` into a temp and an `fmr` (CollideProbeWithBreakableSpheres).
  What matched instead is `push` as a later web of the normalizing `t` (`t = 1.0f / dist; ... t = pen * k; pen -= t; ... px = t * dx;`), with the pushed-away products in named `vx`, `vy`, `vz` declared after `pen` (12 wrong lines to 0); reusing `rr` or `distSq` did the same.
- **[idiomatic] A search loop's result and a later loop's counter in each other's saved registers**: `if ((firstTrack = anim->tracks[i]) != NULL) break;` (SampleAnimFrameToPoseSlot), where no declaration order helped.
- **[idiomatic] A loop's index value coloured early, above the function's long-lived locals, where the original colours it after the loop's CSE temps (a low saved register), can be a pointer looked up from it that is assigned in the `if` test and has a local of its own.**
  A named local is numbered below every temp, so it leaves `Coloring_SimplifyGraph`'s first scan only when its degree is already under the number of colours, and only the named locals declared after it can lower it in time (see "Simplify and select" in [register-allocation.md](register-allocation.md)).
  Assigned in the test, the pointer stays a named local; `track = animData->tracks[id]; if (track != NULL)` is propagated into the test and becomes a CSE temp, numbered above the index (`mwcc_explain.py`: the local's degree 0).
  Seen here: BuildStandingPose's bone `id` had degree 30 and was coloured eighth (`r26`, the original's is `r20`); `if (t <= 1.0f && (track = animData->tracks[id]) != NULL)` with `AnimTrack* track` and the loop's own `AnimFrame*` local, both declared after `id` and so out of the scan before it, left it 28 when its turn came (92 masked wrong lines to 0, with a frame pointer local for each of the two blends around the loop; BuildHandstandPose names its locals `id` and `track` too).
  A print of the index, which made its load a CSE temp, had left 12.
- **The reverse: a field read again in each test of a loop condition, in place of a variable assigned in the first test**: the CSE temp of the load is created before the variable's later web (`IRO_CommonSubs` runs before the webs are split, `IrOptimizer.c` in refs/mwcc), so it gets a higher number (the newest `@` object gets the lowest, see register-allocation.md) and is coloured earlier.
  Seen here: `buoys[idx].chainGroup != 0 && buoys[idx].chainGroup != 2 && j + 3 != buoys[idx].chainGroup && --k > 0` in place of `(group = buoys[idx].chainGroup) != 0 && group != 2 && ...` (InitBuoyArray).
- **[idiomatic] Callee-saved locals rotated with every instruction the same can come from a local assigned inside a call argument**: `if ((result = cmp(key, element = (u8*)base + size * (mid - 1))) == 0)` (sndBSearch).
  This one is MusyX and matches refs/SFA-Decomp's `snd_service.c`, which is the evidence; in game code, an assignment inside a call argument is diagnosis only.
  When all the permuter's matches add a copy of one value, look for an embedded assignment that makes that copy.
- **[accepted by the user] A loop's count, loaded again in each test, in another register than ours with only volatile registers swapped around the loop, is the load assigned to a local in the test**: `for (i = 0; i < (n = TutorialLessonsPerGroup[group]); i++) {...} for (i = n; i <= n + n - 1; i++)` (SetupTutorialMenuScreenSprites, 14 to 0).
  The local's register is numbered before the loop body, which colours the count before the body's temps; with `n = TutorialLessonsPerGroup[group];` after the loop, value numbering turns that load into a copy of the last test's load, copy propagation removes it, and the count keeps the late number of the test's load.
  It compares with the counter, not with 0, so the labels above don't cover it; the user accepted it (2026-12-06) because the later loop reads `n`, so the assignment has a use beyond removing a copy.
- **A call argument computed into a callee-saved FPR and moved with `fmr f1, fN` is a local updated before the call**: `weight *= ...; Lean(..., weight);` (BuildBackwardsPose, BuildCowboyPose).

The inline `sqrtf` has shapes of its own:

- **`frsqrte` on the register the sum went to, with no `fmr`, is the sum passed straight to `sqrtf`** (`dist = sqrtf(x * x + y * y + z * z);`, StartFallMaybe); a root only past a limit reuses one variable, `if (dist > len * len) { dist = sqrtf(dist); }` (BuildHandstandPose).
- **`fcmpo; fmr fX, fSum; ble; ble` with a `b` after the inline is one variable for the sum and the root, with an `else`**: `dist = dx * dx + dz * dz; if (dist > 0.0f) { dist = sqrtf(dist); } else { dist = 0.0f; }` (CalcPositionalSfxParamsMaybe_8003b16c).
- **A sum tested with a folded constant but recomputed for `frsqrte` is a local set to the constant inside the argument**: `b = -1.0f; len = sqrtf(a * a + b * b);` (DistPointToLine2D).
- **An `fmr` on the path that skips the root, after `if ((n = expr) != 0.0f) { n = sqrtf(n); }`, means the sum is a compiler temp, not a named local**: a temp coalesces with the root's register, a named local never does.
  When the root is used inside one expression, the sum is written twice: `if (x * x + z * z) { s = held / sqrtf(x * x + z * z); }` (ApplyForcesAndStepJetSkiPhysics) and `invLen = 1.0f / sqrtf(...)` (RecomputeJetSkiBasisFromHullPoints) matched like the reused locals they replaced.
  When the root is kept in a variable, it is a later web of a variable used earlier: the squared speed and the speed in the count's `n` (IntegrateHullPointsAndConstraints); a fresh `speed`, as one variable or with the sum written twice, kept the `fmr`.
  The same when the sum is read again after the roots, so that it can't be written at each use: BuildHoldOnPose's right arm squared length as a later web of `cx` (dead since the shoulder swap) dropped the copy before the reach test and the `b; fmr` of the shoulder root (365 masked wrong lines to 246); a later web of `up`, `fwd`, `sx` or `vx` dropped only some (335).
