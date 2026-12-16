# Compiler facts

Compiler version and flags, `fp_contract`, float constants, float arithmetic and conversions, integer arithmetic idioms.
Integer types, signedness, casts, parameter widths, prototypes and call arguments are in [types-and-arguments.md](types-and-arguments.md).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

- Game code: GC/1.2.5 with the flags in configure.py, settled: 1.0 and 1.1 compile it identically, and no other version or flag is a lead.
  Seen here: three wrFreeRoam functions (`DrawFreeRoamMap`, `UpdateFreeRoamMapIconRotation`, `DrawFreeRoamCompass`) get the same score on all three versions, and 1.1p1 is worse (`DrawFreeRoamCompass` goes from 0 to 58 wrong lines), so the version doesn't explain their stack differences.
  Not 1.2.5n: the game has instructions scheduled after `addi r1, r1, N` (stack frame freed), which the 1.2.5n patch prevents.
  Not 1.3+: those store LR after the `stwu`, the game stores it before (`mflr r0; stw r0, 0x4(r1); stwu ...`).
  Seen here (sweep of 2026-12-07, the 25 units of the queue's functions, 618 functions): 1.0 and 1.1 give the same code as 1.2.5 for every function, so the version is no lead for a stuck function.
  The flags are no lead either: `-sym on` and `-char signed` change nothing, and `-O4,s`, `-O3`, `-inline smart`, `-enum min`, `-char unsigned`, 1.2.5n and `-proc 750`/`603e`/`604` break 25 to 577 matched functions without helping a queue function (WaveLinearizeTexData's lower count with `-O4,s` comes with 229 lines wrong with registers masked, against 4).
  `-lang=c++` had no effect on `.c` files (no mangled names), so C++ mode is untested.
  Per-function pragmas are no lead either (sweep of 2026-12-07): each of the 48 queue functions wrapped in `#pragma push`/`pop` with one of 29 optimizer and scheduling pragmas (`optimization_level 0`–`3`, `optimize_for_size`, every `opt_*`, `peephole`, `global_optimizer`, `scheduling off`/`once`/`twice`/601/603/`PPC603e`/604/`PPC604e`/750/7400, the `ppc_unroll_*` limits) matched none.
  The 18 pairs with at most 7 declarations whose code kept its masked-register count were also searched in every declaration order under the pragma, against the bias of our source being tuned to the current settings: none matched.
  Best: InitTerrainCollisionGrid 15/13 to 13/8 (`optimization_level 1`) or 15/7 (`scheduling 604`), but InitWallCollisionGrid, the same code, gets worse under them (2 to 8); both matched later under the default settings, from a source change (2026-12-10).
  Not searched: 8 large functions whose candidates (`opt_lifetimes off`, `opt_propagation off`, `opt_dead_assignments off`, `optimization_level 3`) reshuffle every register; these pragmas only make code slower, so the original would have one only to work around an optimizer bug.
- Game code is built with `-inline auto` and without `-inline deferred`.
  So MWCC can inline a `static` helper only into functions defined **after** it in the file (SMS), and functions come out in source order.
- **`fp_contract` is off for game code**: no game TU has `fmadds`/`fmsubs`.
  With it on, `a + b * b` came out as `fmadds` (UpdateRumbleFromImpacts).
- **`int` vs `s32` (`long`) for float conversions**: two `stfd`s of one `fctiwz` mean one type, one `stfd` the other.
  Seen here, the other way round: `s32 result = 0.5 + 70.0f * (t * t);` read twice (a compare and the return value) gives one `stfd`, `int result` gives two (QuadraticScalingTo70AndRounding, 6 to 0).
  The second store is the IR expression propagation of an `int` local's conversion into a test right after its assignment, which it doesn't do for an `s32`: `int gx, gy; gx = 0.5f + ...; gy = ...; if (gx > 1 && gx < 126 ...)` stored `gx` twice and tested the first copy, as in the original (WaveBGUpdateRippleEmitters; `mwcc_whatif.py` lists it as an `exprprop` of `gx` into the test).
- **`fmuls` with the constant as the second operand is a division by a power of two.**
  MWCC puts a literal first in a multiplication whichever way the source has it, so `(x / 2.7f) * 0.25f` and `0.25f * (x / 2.7f)` both give `fmuls fD, fConst, fX`.
  Seen here: `x / 2.7f / 4` gave the original's `fmuls fD, fX, fConst` with 0.25 in `.sdata2` (InitJetSkiTuningFromCharacter, 14 to 0).
- **The operands of a `*` or `+` (float or integer) in the asm are in tree order after the frontend's `optimizecomm` (`CExpr.c` in refs/mwcc), which puts the cheaper operand first.**
  An operator costs as much as its costlier operand, or one more when both cost the same (`makediadicnode` in `CExpr2.c`), so `a / b` costs more than a plain variable; on a tie nothing is swapped.
  Seen here (integer): `perPlayer = max / n; start = perPlayer * PlayerWindowToRender;` gave the original's `mullw rD, rPerPlayer, rPlayer` and its registers, where `PlayerWindowToRender * (max / n)` in either order put the global first (DrawSnowParticles, 2 to 0).
  So `fmuls fD, fBig, fLoad` (the long subexpression first) can't come from `big * Array[i]` in one expression, which gives `fmuls fD, fLoad, fBig`: the long part was a local, which costs less than the load.
  Seen here: `bob = (speedScale - 1.0f) * (...); return ... + bob * RiderBobAmp[playerId] * SinTable[...]` gave the original's operand order of both multiplies (ApplyRiderBobMaybe; registers still differ).
  The swap can show only as the loads of the two operands in each other's volatile registers, with the same `fmuls` text, since the operands are created in tree order.
  `tools/operand_flow.py <unit> <fn>` finds such swaps in a registers-only diff: it names the instruction that defined each operand, in ours and in the original's.
  It needs a registers-only diff; where the instruction order differs too, `tools/tree_diff.py <unit> <fn>` compares the expression tree of each stored value, call argument and compare, built from both listings, and finds the swaps that the masked text hides.
  Seen here: of BuildRegularPose's 166 wrong lines, two were swaps: a `* 0.125f` that the original divides by 8 (166 to 157), and `(pos.y - joint.y) * (1.0f - follow)`, which the front end swaps when written out; the offset in a variable keeps its order (65 to 63 once the rest of the function was right, with the offsets in `rel.x`, `rel.y`, `rel.z` before `rel` takes the pelvis relative to the feet).
  The variable has to be one that is assigned again: a new local for it, propagated away, kept a stack slot and changed the frame.
  An inline's parameter keeps the order with no slot: the helper's body is parsed with the parameter as a variable, and an argument of locals and constants is substituted into it with no temp (see [stack-frame-inlines.md](stack-frame-inlines.md)).
  Seen here: `static inline void CopyTexel(u8* dst, s32 width, s32 x, s32 y, u8* src) { dst[y * width + x] = *src; }` called with the row expression gave the original's `mullw rD, rRow, rWidth` in all 9 copies and kept the 0x48 frame, where the row written out is swapped behind `width` and a `y` local costs a slot (WaveLinearizeTexData; `tree_diff.py` 1 swap to 0, the masked count unchanged).
  The function later dropped the helper: a `y` that is assigned again (`y = tile / (width / 8); y = pixel / 8 + y * 4;`) keeps the same order and the 0x48 frame.
  Seen here: `TrackBuoyArray[nearest].forwardDirXZ.x * jetski->position.x + ...` put the cheaper `jetski->` load first and rotated f0-f3; `JetSkis[i].position.x` costs as much as the buoy's element, so nothing is swapped (UpdateWrongWayArrow, 4 lines to 0).
  An element of a global struct array costs more than a local's arithmetic, so `Wakes[i].curWaveHeight * (0x3000 - phase)` is swapped to put the subtraction first; a pointer local `w = &Wakes[i];` with `w->curWaveHeight * (0x3000 - phase)` kept the load first, as the original's `lwz` before the `subfic` (GetWakeHeightAt, the last 4 wrong lines on the try_variants scale).
  The reverse holds for addresses: `add rD, rIdx4, rBase` (the scaled index first) is the element written out in full, `Array[a][b].pass[pass].count` and `.first`, where a pointer local `range = Array[a][b].pass; range += pass;` put the local first (DrawCourseGeometry, 3 masked wrong lines to 1).
  `==` and `!=` are swapped the same way (`CExpr_New_EEQU_Node`), but `<`, `<=`, `>` and `>=` never are, so a `cmpw` that the original reuses for an `==` after a `<=` of the same two values needs the cheaper operand on the left in both.
  Seen here: `RaceContexts[i].frames <= Visible` then `RaceContexts[i].frames == Visible` compared again as `cmpw rVisible, rFrames`; with a pointer local, `ctx->frames == Visible` kept the order and the backend dropped the second `cmpw` (UpdateCourseOutCountdown).
- **A product reused in several statements, first operand of each `fmuls` in the original and second in ours, was computed once into a local: the IR's common subexpression of the same product written each time comes out as the second operand.**
  `mwcc_whatif.py` names it as a `cse` of the product ("the original computes `a * b` again"), and the backend's value numbering then merges the copies with the source's operand order.
  Seen here: `dotUp = jetSki->riderVertSwayRatio * (dir.x * up.x + ...);` with `dotUp * jetSki->upDir.x + ...` for each component gave the steering column's `fmuls fD, fProduct, fUp` and dropped the slot of a `vertSway` local, where `vertSway * dotUp * jetSki->upDir.x` in each component had `fmuls fD, fUp, fProduct` (BuildRegularPose, 699 wrong lines to 675).
- **A float product whose operands are in the order that `optimizecomm` would swap (a constant second, or the costlier operand first) is a compound assignment: `optimizecomm` leaves `*=` alone.**
  When every grouping and order of one expression compiles the same, try splitting it into `x = a; x *= b; x *= c;`.
  Seen here: `force = a - b; force *= -1.0f;` gave `fmuls fD, fDiff, fConst`, where `-1.0f * (a - b)` and `(a - b) * -1.0f` both put the constant first; `k = S; k *= C; k *= B; vel.y += ny * k;` gave the order of a three-factor product (ApplyHullBuoyancy, 143 masked wrong lines to 63, which also fixed its loop preheader).
  The reverse: a constant first where ours has `x += c` is a plain assignment: `t = t + 0.25f` gave `fadds fT, fConst, fT`, where `t += 0.25f` gave `fadds fT, fT, fConst` (ApplyForcesAndStepJetSkiPhysics).
- **`fctiwz; stfd; lwz; extsb; stb` (an `extsb` before a byte store of a float) is an `(s32)` cast stored to an `s8`.**
  Seen here: `s->speedLevel = (s32)(2.16f * ski->curSpeed);` with an `s8` field gave the `extsb`, and the same without the cast (or with `(s8)`, `(char)`, `(u8)`) stored the converted word directly (UpdateRacerEngineAndImpactSfx).
  The same for a `u8` argument: `lwz r0; clrlwi r3, r0, 24` after the `fctiwz` is `GXSetPointSize((s32)(24.0f + ...), ...)`, where `(u8)(...)` or no cast loaded the word straight into `r3` (WaveBGDrawVariantC).
- **`x += -2.0f` vs `x -= 2.0f`**: the first gives `fadds` with a `-2.0` constant, the second `fsubs` with `2.0` (UpdateLighthouseBeam).
- **A 1-iteration `for (i = 0; i < 1; i++)`** keeps `i` in a register (`li r0, 0; slwi r0, r0, 5`) when it indexes an array of structs, with the base reused from a neighbouring `.bss` object (InitLighthouse).
  There the loop has a reason: it fetches the TPL's textures, whose count the `OSPanic` just before checks against 1; a one-trip loop with no such count is a fakematch (WaveBGDrawVariantC's, kept as a marked one).
- **Write folded constants as expressions.** MWCC folds `1.0f / 16` and `(f32)(M_PI / 180.0)` into one `.sdata2` constant, so the expression matches the same bytes as the decimal and is what a person would write (see Goal in `../../CLAUDE.md`).
  The cast to `f32` is needed: `M_PI / 180.0 * x` is double arithmetic (`fmul` + `frsp`), `(f32)(M_PI / 180.0) * x` gives `fmuls` (wrLighthouse).
  Some TUs use a truncated `3.14159f` instead of `M_PI`; check the constant before choosing.
- **`x += c * x` loads the constant before `x`, `x = c * x + x` loads `x` first** (both an `fmadds` under `fp_contract`).
  Seen here: log10f's `x += 0.41421357f * x;` (MSL_C log10f.c).
- **Int-to-float conversions of one value in other stack slots than ours can mean the expression was split into two statements.**
  Seen here: log10f's `result -= whole; return 0.30103f * exp + whole + (result - adjust);` gave the original's slots, and `... + whole + ((result - whole) - adjust)` in one statement gave other slots and a different `fsubs` order (with the `+=` above, 34 wrong lines to 0).
- **`x / 2.0f` vs `x * 0.5f`**: MWCC turns both into a multiply, but `* 0.5f` puts the constant first (`fmuls fD, fHalf, fX`) and `/ 2.0f` puts it second (wrhudmap, and `viewport->width / 2.0f` in DrawRace_Sky, `(rand() & 0xFF) / 1024.0f` in UpdateLightning).
- **The same integer converted to float several times, each with its own stack slots, is a float local set from an int expression.**
  Copy propagation puts the conversion at each use and redoes it, while the integer subtraction is CSE'd.
  Seen here: `f32 fx; fx = verts[i].x - ref->x; if (fx + fy + fz != 0.0f)` matched, and `s32 dx` with `(f32)dx` had the same instructions in other registers (ComputeOneOverDistToVert, 38 wrong lines to 0).
- **Two conversions where the original has one: `x = (f32)i; y += x;` with `x` read again in a later block.**
  `IroPropagate_PropagateExpressions` (refs/mwcc `IroPropagate.c`) copies the right side of a plain `=` to a local into a read of that local in the same basic block when it is the only such read, and an int-to-float conversion is not a CSE candidate (`fn_004f0040` in `IroSubable.c`), so the copy converts again.
  For a float product the copy is CSE'd back into a temp, and the temp is then copied into `x` (an extra `fmr`).
  The propagation is skipped when the assignment's value is used, when the right side has a side effect, when the local is read twice in the block, or for a compound assignment, and the original's single conversion fits any of them.
  A local read in two identical expressions counts as read once: `grid[c + (r << 7) + x].a = ...; grid[c + (r << 7) + x].b = 0;` still forwards `x`, and so does an `index` local read by both stores.
  A read in an expression of another shape keeps the local: with the second index written `(r << 7) + (c + x)`, `x` stayed a statement, its conversion slots came before the stored value's like the original's, and the structure matched (WaveBGUpdateLoadingScreen, 22 masked wrong lines to 0).
  But a local beside it can decide it too: that function matched with two identical index expressions once the ring's `angle` local, read by `x` and `y`, was written out at both uses (`SinTable[((i << 12) / 512) & 0xFFF]`); with `angle` named again, `x` was forwarded (87 wrong lines, 24 masked).
  Measured: `added += h;` (after `added = 0.0f`) converted once but kept an `fadds` with the `0.0`; `dy = h; v->y += dy; added = dy;` converted once but kept an `fmr` into `added`; `v->y += added = h;` matched (WavePatch_ApplyWaveZones, 17 masked wrong lines, 15 and 15 for the first two, 0 for the third).
  No plain spelling was found, so the nested form is kept, as CLAUDE.md allows for an assignment in a compound assignment; the same `pos += vel = expr` is in UpdateOrcaAnimal.
- **An integer constant converted to float at run time (`li rN, c; xoris; lis 0x4330`, hoisted out of the loop) is an int variable set to that constant, not a literal.**
  A literal passed to an `f32` parameter is folded into an `.sdata2` constant; through a variable, copy propagation puts the constant in but the conversion stays.
  Seen here: `s32 ghostX = 53;` passed to `DrawSpriteUntinted` gave the original's conversion and its stack slot, where `53` loaded a float (DrawWeatherSelector, 183 wrong lines to 87 together with two other changes); `y = 393;` set just before the loop that uses it took DrawChampionshipCourseIcons from 24 to 16 (frame-only left), and the same `y` set at the top of the function kept it in a register for the whole function.
  It may also be an inlined helper's int parameter (both functions also have frames too small): not proven.
- **`0.0f + y` vs `0.0f * x + y`**: MWCC folds the first away, but the second keeps an `fadds` with a `0.0` constant (the `fmuls` is gone) (`PausePulseColor` in wrPause, a lerp from 255, 200, 0).
- **An `fmuls` by a `0.0` constant loaded into a register, which ours folds away, is a variable set to `0.0f`**: `dy = 0.0f; py = pen * dy; impact = -dx * v.x - dy * v.y - dz * v.z;` keeps both products, where `pen * 0.0f` and `0.0f * v.y` folded them.
  Seen here: the flat normals of the cylinder and pole blocks (CollideProbeWithBuoys, 322 masked wrong lines to 186; CheckCollisionWithBreakables); `dy` was also set in other blocks there.
- **`-x` vs `-1.0f * x`**: `-x` gives `fneg`; an `fmuls` by a `-1.0` constant means the source wrote `-1.0f * x` (SMS).
- **`srawi rS, rX, 31; clrlwi rT, rS, 31; xor rX, rX, rS; add rX, rT, rX` is an absolute value written with shifts**: `((x) ^ ((x) >> 31)) + (((x) >> 31) & 1)`.
  `abs()` (the intrinsic) gives `srawi; xor; subf`, and `x < 0 ? -x : x` gives branches.
  Seen here: wave.c's `ABS` macro (GetWakeHeightAt, WavePatch_ComputeNormals).
- **One int-to-float conversion (`xoris; stw; lfd; fsubs`) feeding several float compares is a float local; the same `s32` compared three times converts three times.**
  Seen here: `f = distSq; x += (f > 121.0f) + (f > 25.0f) + (f > 64.0f);` converted once like the original, where `(distSq > 121.0f) + ...` and `((f32)distSq > 121.0f) + ...` converted once per compare (UpdateRainDroplets, 244 wrong lines to 66).
- **A float-to-int conversion stored twice (`fctiwz; stfd` to two slots) is a macro argument evaluated twice.**
  Seen here: `ABS((s32)(31.0f * dx))` converted at each use of the argument; with `s32 ix = 31.0f * dx;` and `ABS(ix)` it is converted once like the original (WavePatch_ComputeNormals, 97 wrong lines to 75).
  Seen here the other way: one `fctiwz` stored to two slots and converted back to float twice is the same `(s32)(...)` written twice: `level = (s32)(-6.0f * vy); if ((s32)(-6.0f * vy) < 0.0f) level = 1.0f; else if (level > 127.0f) ...` matched, where an `s32` or `int` local read twice stored the word once, and the original's frame was 8 bytes bigger for the second slot (UpdateRacerEngineAndImpactSfx).
  Seen here too: both stores before an `if` that tests one of them is a local set before the `if` that tests the cast again: `s16 d = depth; if ((s16)depth >= 0) { ... }` (DrawSprites, 168 wrong lines to 66), where `s16 d = depth;` inside the block converted twice inside it, and `if (d >= 0)` converted once.
- **`clrrwi r0, i, 1; subf r0, r0, i` for the second index of a `[n][2]` table is `i - i / 2 * 2`, not `i % 2`.**
  Seen here: `MenuanimAramTable[i / 2][i - i / 2 * 2]` on a `u32 i` matched CopyMenuanimToARAM (42 to 0 by try_variants), where `i % 2` gave a mask (`clrlslwi r0, i, 31, 3`).
  The same spelling for `[i / 26][i - i / 26 * 26]` shares one division between both indexes, where `i % 26` computed the quotient twice (CopyJsranimToARAM, 17 to 10).
- **`x / 8` vs `x * (1.0f / 8)`**: with a float constant folded to a multiply, `x / 8` puts the constant second (`fmuls f0, f1, fConst`) and `x * 0.125f` puts it first, which moves the float registers after it (MTHPCalcNeedMemory; BuildCourseOutBuoyGrid with `/ COURSE_OUT_GRID_SIZE`, 54 to 22).
- **A compare with a double `0.0` loads an 8-byte zero from `.sdata2`** (`lfd`, then `fcmpu` with the constant first): `if (det == 0.0)`, not `0.0f` (SegmentsIntersect2D).
- **An `extrwi rD, rS, 20, 3` (a 20-bit mask after a shift by 9) on an unsigned value is `u * 8 / 0x1000`**: the `slwi 3` and the `srwi 12` fold into one `rlwinm`, where `u >> 9` gives `srwi`.
  Seen here: `particle->variant = (angle + ...) * 8 / 0x1000;`, one of 8 sectors of a 4096-step circle, made unsigned by a `u32` term (WaveBG_SpawnSplashParticlesMaybe).
- **`li r0, N; sraw rD, rS, r0` for a constant shift is a compound assignment.**
  `x >> 2` gives `srawi`, or folds with a mask into `extrwi`, while `x >>= 2` loads the count into a register.
  Seen here: `u8 zoneIdx = zone & 0xC; zoneIdx >>= 2;` (GetAmbientZoneReverb, 5 wrong lines to 0, and UpdateAmbientZoneCrossfadeMaybe_8003d584, 17 to 0); MemCardUpdate has the same shape for `MemCardBoxFadeFlags >>= 1`.
  One count register for both shifts of a sign extension (`li r4, 1; slw; extsh; sraw`) is `v <<= 16 - bits; v >>= 16 - bits;` (GetStreamValue in seq.c).
- **Integer constants fold only when they are next to each other in the expression**: `n * 20 * sizeof(Mtx)` is `(n * 20) * 48`, two `mulli`s (`0x14`, then `0x30`), while `20 * sizeof(Mtx) * n` folds to one `mulli 0x3C0`.
  Seen here: `OSAlloc(20 * sizeof(Mtx) * NumHumanPlayers)` (InitJetSkiMemory, 10 wrong lines to 6, the rest data offsets).
- **MWCC factors a common integer factor out of two products added in one expression, `a * x + a * y` to `a * (x + y)`** (`remove_common_op` in `IroTransform.c`, any operand order); a `mullw` per term followed by an `add` chain means the terms were added in separate statements.
  Seen here: the bilinear sums `h = (32 - fz) * (...); h += (32 - fz) * (...); h += fz * (...); h += fz * (...);` in place of one expression (WavePatch_SetJetSkiWakeHeights 144 wrong lines to 51, WavePatch_AddOceanHeights 183 to 144, GetWakeHeightAt 82 to 14).
- **The same `add rT, rA, rB` done twice for two statements means the source's sums didn't share that subexpression**: `a + b - 16` and `a + b + 16` compute `a + b` once.
  Seen here: `iconX0 = mapX - 0x10 + left; iconX1 = mapX + 0x10 + left;` gave the original's two `add`s, where `mapX + left - 0x10` gave one (DrawFreeRoamMap, 3 wrong lines with registers masked to 0); `mapX + (left - 0x10)` and `left + (mapX - 0x10)` gave the same code.
- **`add rT, rA, rB; add rD, rX, rT` (the two products added first, then the variable) is `x + a * b + c * d` with no parentheses; `x + (a * b + c * d)` gives `add rT, rB, rX; add rD, rA, rT`.**
  Seen here: `cornerX[3] = cornerX[0] + sin1 * (w + 2 * pad) + sin2 * (h + 2 * pad);` and its five siblings (WaveGenInit, 316 wrong lines to 203).
- **`clrlwi r0, r3, 24; xoris r0, r0, 0x8000` before an int-to-float conversion is `x & 0xFF`, not a `(u8)` cast.**
  Seen here: `(u8)rand() * c` used the unsigned conversion with no `xoris`, `(f32)rand() * c` had no `clrlwi`, and `(rand() & 0xFF) * c` gave both, as the original does (UpdateLightning).
- **A sum with an unsigned term (`u32 % s32` is a `divwu`) converted with the signed `xoris` was assigned to an `int` first, then used in the float expression.**
  Seen here: `y = (pos >> 4) + RngState % jitter - jitter / 2; y += 8.0f * SinTable[...];` (WaveBGSpawnSweepingWaveFront, 8 to 1); one expression `(f32)(...) + 8.0f * ...` converts unsigned, and `(s32)(RngState % jitter)` in it gets the `xoris` but other registers.
  A `u16` field works the same: `anim->x + step` converts the field unsigned with the float operand first in the `fadds`, and `cur = anim->x; ... shown = cur + step;` with an `s32 cur` gave the original's `xoris` and `fadds f0, cur, step` (UpdateHeadIconGridAnim, 177 wrong lines to 35 with the snap branches written as in DrawTurboHUD).
- **Not solved: `anotherRand() & 0xF` converted with the unsigned constant (`0x4330000000000000`, no `xoris`) in a file where `(anotherRand() & 0x1FF) - 256` and `buoy.x + (anotherRand() & 0x1FF)` are signed.**
  Seen here: InitBirdAnimal and InitFishAnimal (`200.0f + 10.0f * (anotherRand() & 0xF)`) and InitDolphinAnimal (`i * (anotherRand() & 500)`, a `mullw` converted unsigned); written with `0xFU` and `500U` for now, `anotherRand` returns `s32`.
  Maybe a macro with an unsigned cast or constant.
- **`fneg` of a constant that was just stored is `b = -a;` after `a = -c;`.**
  Seen here: `minX = -4096.0f; ...; maxX = -minX;` loads -4096 once and negates it, and `maxX = 4096.0f` reused the register of an earlier 4096 instead (InitRaceProgressAndScores).
- **`lfs` of a positive constant, then `fneg` into a compare (`y > -0.95f` at run time), is a named local that holds the constant: `f32 straightDown = 0.95f; if (y > -straightDown)`.**
  The front end folds a negated literal (`-0.95f`, `-(0.95f)`, `0.0f - 0.95f`), and copy propagation puts the local's constant in later, where the IR folds a difference of two constants (`straightDown - blendStart` is one `lfs`) but not a float negation.
  Seen here: BuildWavePatchGrid's three camera pitch thresholds (structure lines 213 to 204); `-y < 0.95f` negates `y` instead.
- **`xoris rN, rM, 0xffff; xori rN, rN, 0xffff; and` is `m ^ -1` (or `^ 0xFFFFFFFF`), not `~m`.**
  `~m` folds into `andc`.
  Seen here: a branchless max `(b & m) | (a & (m ^ -1))` with `m = (a - b) >> 31` on four color bytes; `~m` gave `andc` (WavePatch_ApplyWaveZones, 182 to 146 by try_variants).
  The two `and`s come in the order of the terms of the `|`, so which one the original issues first tells the order: BuildWavePatchGrid's bounds take the kept value's term first, `(bound & (m ^ -1)) | (v & m)` (601 wrong lines to 566), so the same file has both orders.
- **A truncated float constant can be a difference written in the source.**
  Seen here: `0x3F599999` (0.84999996, one ulp under 0.85f) is `(0.95f - 0.1f)`, the width of a ramp from 10% to 95% of a wave height (WavePatch_ApplyWaveZones).
- **A byte swap that the original builds with `rlwinm`, `rlwimi`, `rlwimi`, `slwi`, `or` is the fully masked swap of a signed value; the usual unsigned spellings become `stwbrx`.**
  Seen here: `((x >> 24) & 0xFF) | ((x >> 8) & 0xFF00) | ((x << 8) & 0xFF0000) | ((x << 24) & 0xFF000000)` with `x` an `s32` (LoadReplayCameraFiles, 754 wrong lines to 398).
  The `& 0xFF000000` is done in `unsigned long` after the signed shift, so the IR optimizer doesn't fold it away, and `optimize_rlwinm_and_addi` (`refs/mwcc/src/backend/Peephole.c`) turns that second `rlwinm` with the same mask into an `mr`; the final `or` reads the copy, not the `slwi`, so the `slwi` is never merged into the `rlwimi` chain, and `fold_rlwimi_store_to_stwbrx` needs four.
  With `x` a `u32`, the same text, every order of the four terms, mask-then-shift, `+` for `|` and every parenthesization give `stwbrx` (or two chains of two); `(s32)0xFF000000` as the mask, or an unmasked `x << 24`, give `stwbrx` too.
  The term order sets the chain's base: `(x >> 24) & 0xFF` first gives `rlwinm 24,16,23` as the base, then the `rlwimi` of `x >> 24`, as in the original (and as the `u32` swap in image.c's UnpackTexPalette_image).
  The same peephole keeps any term apart whose cast repeats its mask: `(u8)(x >> 24)` among `u32` terms stays a `srwi` and an `or`.
  The 16-bit swap of the same function matched as `(((x) >> 8) & 0xFF) | (((x) & 0xFF) << 8)`: `clrlslwi` then `rlwimi`, where the other order gives `extrwi` then `rlwimi`.
- **Two small fields combined with `slwi` and `or`, where ours has one `rlwimi`, is an `|=` into the variable that holds the other field.**
  The `or` then writes its own operand's register, which `optimize_rlwinm_and_addi` leaves alone: it doesn't merge an `rlwinm` into an `or` whose other operand's known bits (`compute_register_mask`) overlap its own, and an `or` that writes that operand's register makes them overlap.
  Seen here: a cell quadrant as `x >>= 4; z >>= 4; x |= z << 1; switch (x)`, where `switch (((z >> 4) << 1) | (x >> 4))` and `x = (x >> 4) | ...` gave `rlwimi` (UpdateJetSkiWake).

- **The `@N` names of constants in `config/GWRE01/symbols.txt` are not evidence: we don't know the original's names, and the `@N` ones were imported from our own object (see data-and-sections.md).**
  A spelling that shifts them (`"@765"` to `"@764"` in the unmasked diff) creates one compiler object (an inline's parameter, a temp) fewer or more than the source they were imported from, not than the original.
  Compare spellings with the masked count and the diff itself instead.
  Seen here: DrawSprites's level as its inline's parameter was first kept because it gave the imported names again; what supports it is that the scale chain stays in one register as in the original, which `scale = scale * scale / dist2` (also 10 lines) doesn't.
