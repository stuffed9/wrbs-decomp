# Register allocation: case log

Cases from single functions, grouped by the source change that fixed them, each with one example.
Read [register-allocation.md](register-allocation.md) first: it has the method, how MWCC colours registers, and declaration order; copies that stay or go are in [copies-and-coalescing.md](copies-and-coalescing.md).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

Sections, in the order to try them:

- [Statement order and splitting](#statement-order-and-splitting) (this file): when the instructions match but the registers or the load order differ.
- [Named locals: add or remove](#named-locals-add-or-remove) (this file): when a value's register is too high or too low.
- [Pointer locals vs indexing](pointer-locals.md): when an address `addi`/`mr` differs, or a base or element pointer is in the wrong register.
- [Loop counters](regalloc-case-log-2.md#loop-counters): when later loops have the wrong registers, or counters spill to the stack.
- [Types](regalloc-case-log-2.md#types): when a `clrlwi`/`extsh`/`addc` appears or vanishes, or registers move with no other difference.
- [Expression spelling](regalloc-case-log-2.md#expression-spelling): when the same operation comes out with other steps or another operand order.
- [Clamps and ternaries](regalloc-case-log-3.md#clamps-and-ternaries): when the `mr`/`fmr` around a compare and a branch is in another place.
- [Assignment in a condition](regalloc-case-log-3.md#assignment-in-a-condition): when a value is compared right after it is computed, with a copy in ours; each entry says whether the spelling is idiomatic, a file habit or diagnosis only.
- [Parameters](regalloc-parameters.md): when a parameter's register or its entry copy differs.

## Statement order and splitting

`rewrite_search.py` swaps adjacent independent statements; the rest is by hand.

- **The asm's load order is not the source's.**
  The scheduler moves loads, but the colouring keeps the source order, so swapping two statements can fix the registers and leave the instructions in place.
  Seen here: `positions = ...; colors = ...;` matches although the asm loads `colors` first (UpdateSplashParticles).
- **Loads for the next value scheduled above a store in the original: compute that value before the store.**
  Seen here: `cx = jetSki->position.x + ...; dx = ... - cx; slot->bones[18].pos.x = cx;` loaded `upDir.x` once for both (BuildHoldOnPose).
- **Values computed before the statements that store them**: a `mulli` for `% 60` and `% 1000` ahead of the first `stb` means `min = ...; sec = ...; frac = ...;` come first, then the stores (DrawHudTotalTime, DrawOpeningRecordTime).
- **A pointer local whose address is computed before the first store in the original is an initializer.**
  Seen here: `CourseSelectDifficultyState* state = &CourseSelectStates[RecordsDifficulty];` (RecordsDrawCourseTitle).
- **The pool base in a lower register than the original's `r31` in a loop body: compute the pointer from it first.**
  Seen here: `cell = &OceanSim.grid[...];` moved above `amp = ...; rng = ...;` (whose operands come from base + 0x10000) gave the base `r31`, though the asm computes the address after them (InitOceanWaves).
- **A constant stored twice gets the lower register when its first store is later in the source**, and the order of such stores picks the registers of all the constants.
  Seen here: the "back to the menu" transition matched only as `B = 12; C = 0x60000000; A = 4; D = 4;` although the asm stores `A` first (SaveGhostScreenUpdate and two others); try_variants over all orders is the quickest way.
- **Two values computed from one variable in swapped volatile registers (`addi r0, rJ, 1; slwi r4, rJ, 4` against ours `addi r4; slwi r0`): the one in the lower register comes later in the source.**
  The later value gets the higher virtual register, so it is coloured first and takes the lowest free one.
  Seen here: `rec = &records[j];` moved above `NewTimeRecordPlace = j + 1;` (UpdateRaceLogic's time records, 246 wrong lines to 234, same instructions).
- **Loop-hoisted constants in swapped volatile registers (the `/ 255` magic `lis 0x8081` and the int-to-float `lis 0x4330`): the constant used first in the source gets the higher register.**
  A swap shows as a scheduling difference too: the original's magic is loaded first in the function, ours waits for the register it shares with an earlier constant.
  Seen here: `count = count * (...) / 255;` before `spread = 0.25f * (f32)(outerRadius - innerRadius);` (WaveBG_SpawnSplashParticlesMaybe).
- **`x = ++x % n`**: a store of `x + 1` and a modulo of it without a reload (wrBreakable's `NextFragment`); `x++; x %= n;` reloads, `x = (x + 1) % n` stores once.
  On a local, `x++; x %= n;` keeps `x` in one register, where `x = (x + 1) % n;` puts `x + 1` in another (AssignRandomCpuProfiles).
  The same for any dividend: a remainder written back into the sum's register (`divw; mullw; subf r5, r3, r5`) is `phase = base + Sample(...); phase %= mask;` (WavePatch_ApplyWaveZones, GetWaveHeightAt_SingleZone).
- **A shift and an add into one register (`srawi r6, r0, 6; add. r6, r6, r5`), where ours shifts into `r0`, is the sum as two statements on the variable.**
  Seen here: `cellX = fracX >> 6; cellX += zone->gridPadding;` with `cellX` declared before `iz`, where `cellX = (fracX >> 6) + zone->gridPadding;` left both the shift temps in `r0` and three locals in other registers (WaveZone_SampleSimHeight, 17 masked wrong lines to 0; the declaration move alone gave 4).
- **`a[i] = c++;` vs `a[i] = c; ... c++;`**: an `mr r0, rC` before the store means the increment is a separate statement (PollPadsAndMapControllers).
- **A pointer built into a temp and copied to its saved register after a store, where the original adds straight into the saved register**: set the local to the base first and step it with `+=` (MTHPSetBuffer, `cursor = buf; ...; cursor += OSRoundUp32B(n * 4);`).
- **A value computed early shows in the `subfic` order**: `k = 2 - j;` at the top of the loop, with `k * 2` at the uses, where `(2 - j) * 2` did not match (RewardStateInit).
- **An `fmr` copy of a float sum before the compare that uses it, where the original sums straight into the variable: try other orders of the independent statements that feed it.**
  Seen here: in a nearest-of-three search, computing `dx`/`dz` and `best = dx * dx + dz * dz` before `dxNext`/`dzNext` removed the `fmr` of `best`, and declaring `best` and `distSq` before `dxNext` removed the one of `distSq` (UpdatePlayerCoursePosition).
- **Two variables in one register, with a copy on one path of an `if` and none on the other where ours copies, can mean the copy is earlier in the source.**
  Seen here: `depth = d0;` right after `d0`'s range test, before `d1` is computed, instead of in the near face's `else`, removed the `fmr` (CollideHullWithWorldOBBs and CollideHullWithAnimalOBBs, found by the permuter).
  No declaration place of `d0` or `dz` changed the asm at all.
- **Locals for values that are computed before their stores**: `dx = a.x - b.x; dz = a.z - b.z; a.x = b.x; a.z = b.z;` where interleaving each store gave `lfsu` (CpuUpdateTargetNode).
  One load used for a store and a later sum is the same: `x = a[i].x; p->x = x; ... p->v = x + v;` (ApplyImpactVelocityToFragmentsMaybe).
  So is a field read early and reused many statements later in a store back to it, where ours loads it again: `prev.x = bone->pos.x; ... bone->pos.x = prev.x + c.x;`, since `bone->pos.x += c.x` reloads even right after the first read (BuildRegularPose).
- **A call's float arguments computed together before the call (three chains interleaved), where ours computes and stores each argument in turn, are locals assigned before the call.**
  Seen here: `hint.x = 1.5f * left.x + (-fwd.x - up.x); hint.y = ...; hint.z = ...;` then `SolveTwoBoneIkMaybe(..., hint.x, hint.y, hint.z)` (BuildRegularPose); wrAnimData's IK calls use the same locals.
- **An expression computed before an `if` or an inline `sqrtf` in the original, and after it in ours, is a statement placed before that block**: the scheduler never moves code across a branch.
  Seen here: `dx -= spring * rel.x;` right after the `if`/`else` that sets `spring`, with `c.x = dx * k;` after the `sqrtf` blocks that compute `k`, where `c.x = (dx - spring * rel.x) * k;` computed the product late (BuildRegularPose).
  More cases of work placed before a branch are in [loads-before-branches.md](loads-before-branches.md).

## Named locals: add or remove

A named local ranks below every temp, so adding or removing one moves a value's register.
`rewrite_search.py` tries replacing a local by its expression, and a re-read instead of a local copy; adding a local is by hand.

- **A local for a value that is only a temp in the original takes another register**: write the expression at each use, and MWCC CSEs it into a temp.
  Seen here: `(fmt & 4)`, `(fmt & 8)` and `((fmt >> 4) & 0xF)` in loop conditions instead of `hasClr0`, `hasClr1`, `numTex` locals matched SetupSubMeshVtxDesc and SetSubMeshVtxDescFmtAndArrays.
  The same with flags tested in ternaries (SetStaticMaterialTextures), a byte of a global compared several times (DrawRace_Sky), a field read in ten tests (IsTutDolphinInBlockedArea), and a derived value whose `s16` local added an `extsh` (DrawFreeRoamCompass).
  A reused variable does it too, since its later webs are made after the CSE temps and numbered below them (register-allocation.md): `anim = jetSki->anim;` reused for an `if`/`else if` chain swapped the compared value's register with a CSE temp's, and the chain on `jetSki->anim` matched (RiderStuntAnimFrame; `mwcc_explain.py`'s creation order search named the web).
  It holds even for locals that the IR propagates away, since the CSE temps are numbered in another order: SegmentsIntersect2D matched with the differences written in each cross product instead of six `ady = a1->y - a0->y;` locals.
  The names can belong to the loaded inputs instead: a local assigned and read once in its own block has the expression moved into that read, so its load becomes a CSE temp coloured before the named locals, while a local not read in its block stays named and is coloured last.
  Seen here: IsLineOccludedByCullWalls, whose float registers were nearly reversed, matched with `camX`, `camZ` set before the loop and the segment's `x0`, `z0`, `x1`, `z1` named, and `x - camX`, `x1 - x0`, `camX - x0` written in each product instead of `dx`, `wallDx` and relative `x0` locals (20 masked wrong lines to 0).
  Floats too: `(1.0f - t)` written in each of three products instead of an `inv` local (InitWaterRadialGradientTex, UpdateWaterRadialGradientTexIncremental).
  Removing such a local can also keep its operand named: with `size = numVerts * sizeof(Vec);` read by two allocations, the IR moved the `numVerts` load into `size` and the two swapped registers; `numVerts * sizeof(Vec)` written in both calls kept `numVerts` a named local, and declaring it before `geom` (assigned after the declarations) matched InitDeformableObjects (10 masked wrong lines to 0; `mwcc_explain.py`'s creation order search had named `size` and the load as exchanged).
  For a value set before a loop, the local can also move the loop preheader's instructions: `(zone->flags >> (lap + 8)) & 1` in both tests instead of a `lapBit = lap + 8;` local hoisted the `addi` to the original's place in the preheader and fixed the saved registers of the zone loop (UpdateWaveZones, 163 wrong lines to 83).
  The local can also flip the order in which a call's arguments are computed: a `wobbleT` local made ours compute `s` before `t` in `GXTexCoord2s16(16384.0f * (s + ...), 16384.0f * (t + wobbleT))`, and the wobble written out in both calls computed `t` first like the original (WaveBG_DrawWaterMeshMaybe).
  It can show only as two loop-hoisted constants in each other's registers, since a hoisted constant is numbered by its first use in the source: `s = fx - (1.0f / 32768) * dxA;` before `GXTexCoord2s16(16384.0f * s, ...)` swapped the two constants, and `GXTexCoord2s16(16384.0f * (fx - (1.0f / 32768) * dxA), ...)` written out in both calls matched (WaveBG_DrawWaterMeshMaybe, 14 masked wrong lines to 0 with a clamp fix; the creation order search named the `16384.0f` load as created earlier).
  When locals feed sums that the IR hoists out of a loop, the names can belong to the sums instead of their operands: the hoisted sums are codegen temps, coloured before everything, and the annealing search numbers them among the named locals.
  Seen here: `cell0 = ((cellZ & mask) << shift) + (cellX & mask);` and its three siblings, as UpdateJetSkiWake writes them, instead of `x0`, `z0`, `x1`, `z1` locals summed in `grid[z0 + x0]` (WavePatch_SetJetSkiWakeHeights and both GetWaveHeightAt functions, 15, 24 and 25 masked wrong lines to 0); the operands, now CSE temps, are also generated in another order, which fixed the scheduler tie in the loop's preheader that `mwcc_whatif.py` had named and that no statement order fixed.
- **Named locals coloured after every temp in ours, where the original colours them among the CSE temps (`mwcc_explain.py`'s annealing search: "numbered just after" a CSE temp), can be an inline helper's locals**, which are `@` objects like the temps.
  Seen here: the four mirrored stores of the title screen's brush, `WaveBGRippleGrid[x + row1].height = ... = height;`, matched only in a `SetBrushCells(x, y, height)` inline whose `row0`, `row1`, `cx`, `cy` locals are declared in that order, with `cx = WaveBGBrushXOrProgScanChoice;` read once (WaveBGUpdateTitleScreen, 43 masked wrong lines to 13, the rest a pulse step).
  The same locals in the function itself, in any declaration order or in an inner block, kept the registers; without `cx` and `cy` in the helper, or with the rows declared after them, two registers stayed swapped.
  The reverse: an argument of an inline helper that the original colours last, with the caller's named locals (`r18` below `i` in `r19`), is a caller's local assigned before the call, since the helper's parameter is coloured with the temps.
  Seen here: `header = frame[0]; outL[count] = AdpDecodeNibble(&hist[0], header, ...); header = frame[1]; ...` with `int header;` declared after `off`, `count`, `frame` and `i` (AdpDecodeStereo, 38 masked wrong lines to 19; its two webs took both the original's registers).
  Inside the helper, the call result kept in a named local, `clamped = AdpClampSample(sample); out = (volume * clamped) >> 8;`, then fixed the `r0`/`r3` swap of the result's `extsh` with the history load next to it (17 to 7).
- **Float locals of a point that swap registers with a CSE temp, next to an unexplained 12-byte gap in the frame, are the members of a `Vec` local that MWCC keeps in registers**: the members rank like temps, not like named locals.
  Seen here: `Vec point; point.x = pos.x + forward.x * (i ? farZ : nearZ);` in place of `f32 x, y, z;` and `PAD_STACK(0xC)` (GetFrustumPlanes; the creation order search named `x` and the CSE temp of `forward.x` as exchanged).
  The reverse holds too: in the second of two copied blocks, `f32 anchorX, anchorZ;` in place of the first block's `Vec2 toAnchor` fixed a swap of two CSE'd loads, and the frame then lacked the `Vec2`'s 8 bytes (GetFallenCamBehindDirMaybe).
- **Sibling CSE temps (`x * x`, `y * y`, `z * z`) in each other's registers, which no creation order fixes, can be named locals whose declaration order sets the colouring order.**
  Seen here: `xx = x * x; yy = y * y; zz = z * z;` with `f32 zz; f32 yy; f32 xx;` declared before `s`, `c` and `t` matched BuildAxisAngleRotationMtx, after `yz = t * (y * z);` locals and `x *= len;` on the parameters, like its sibling MTXLookAt2, had fixed the structure.
- **The reverse: a value in a register lower than ours, or computed earlier, can be a named local.**
  Seen here: `i = rand() & 3;` before `SetRiderAnim(playerId, Table[i], ...)` loaded the table byte straight into `r4` (RiderUpdateRewardCeremony).
  An argument whose value the original creates before an earlier argument's (`lha r4, y; add r3, base, index; lfs f1, 0(r3)` against ours `lha r3; add r4`) can be the parameter of an inline wrapper around the call: the parameter is a named object, numbered before the temps of the arguments.
  Seen here: `DrawCountdownDigits(CourseOutDigitScale[player], messageYOffset + 170, str)`, a fabricated `DrawTextScaledCentered(scale, 320, y, 0xFFFFFFFF, str)` wrapper with an `s16 y` parameter, used by the ten countdown calls of two functions (DrawCourseOutCountdownHUD, 4 masked wrong lines to 0); an `s16 y = messageYOffset + 170;` local right before the call matched too, an `s32` one or the parameter as `s32` did not.
  The same holds for a global that a loop reads and the compiler hoists: `menu = TutorialMenuScreen;` before the loop put it in `r0`, where the hoisted global took `r10` and pushed the temps up (ShowTutorialLessonClearedIcons).
  When the loop pointer and the hoisted globals come out in exactly the reverse of ours (`r3, r4, r5` against `r5, r4, r3`), all of them were named locals set before the loop, coloured in declaration order: `buoy = LoadedAnimalBuoys; numTypes = AnimalTypes; defs = AnimalDefinitions;` (CountCourseAnimalBuoys).
  The other way, a local tested right after its assignment can be a field tested directly, with the local assigned at its use: `if (CourseSrmData->zones[i].sfx.offset != 0) { ...; offset = CourseSrmData->zones[i].sfx.offset; ... }` gave the loaded field the original's `r6` (LoadCourseSrmData).
  When a local for that value alone changes nothing, because the IR propagates its only use away, it can be a variable that is reused later: `ox = tx / 4; oy = ty / 4; tile = (ox + oy * (SmthWaveTexWidth / 4)) * 64; ox = (tx % 4) * 2; oy = (ty % 4) * 8;` matched SampleOverlayTexRGBAt (18 wrong lines to 0, registers only), where a `col = tx / 4;` local scored the same as none (the annealing search of `mwcc_explain.py` and the permuter both pointed to `tx / 4` numbered with the named locals).
  An integer complement used in several products is the same case: hoisted out of a loop or shared in a block, the CSE temp of `(32 - fracX)` is coloured before the saved registers' values, where a local set before the loop is coloured after them.
  Seen here: `invFracX = 32 - fracX; invFracZ = 32 - fracZ;` before the bilinear wake sums of the GetWaveHeightAt pair matched their one-player sums and gave the hoisted weights of the multiplayer loop their saved registers (99 and 100 wrong lines to 47 and 46); WavePatch_SetJetSkiWakeHeights's multiplayer loop took them too (48 to 31).
  Its one-player branch matches only with `(32 - fracX)` in each product (the locals: 0 to about 30 lines), so one snippet can be spelled both ways in a file: try both at each copy.
- **Two saved registers swapped in one branch of a `switch`, where a local is also used by another branch: a separate local for that branch.**
  Seen here: the intro loader of WaveBGInit, a copy of WaveLoadTPL's DVD code, swapped its file name with `length` while it shared `file` with the menu branch; its own `filename`, declared after `length`, matched.
  Declaring the locals in each branch's block does it without new names: WavePatch_SetJetSkiWakeHeights's multiplayer `x` and `z` had been later webs of the one-player branch's, coloured before `n`, and with each branch's locals in its own block every saved register came right (31 wrong lines to 20).
- **Two saved registers swapped, where one holds a two-step clamp: one variable for both steps.**
  Seen here: `alpha = 0xFF - MAX_ZERO(WaveBGFadeAlpha); alpha = 0xFF - MAX_ZERO(alpha);` matched WaveBGEnd, where a `fade` local for the first step swapped `alpha` with the texture width.
- **A named local fixes a compare's operand order**: `a / n != next` always gave `cmpw next, a`; `cur = a / n; if (cur != next)` gave `cmpw cur, next` (CreditsStateUpdate).
- **Two float registers swapped where one variable is reused for a sample and then for a difference: a separate local for the sample.**
  Seen here: `hz = h(x, z + 16); nz = h - hz;` like the `hx` beside it, instead of `nz = h(x, z + 16); nz = h - nz;`, then the declaration order `nx, nz, ny` (ApplyHullBuoyancy).
- **Locals for fields that are read twice can fix swapped float registers** (`sx = wall->start.x; sz = wall->start.y;` in GetPointPenetrationInWalls).
  They can also swap the registers of the CSE temps that hold those fields' addresses: the temps are created in the reverse order of the reads in `a.f * a.f + a.g * a.g`, and in the order of the locals' assignments.
  Seen here: `halfWidth = dims.shoulderHalfWidth; len = dims.chestToShoulderLine; dims.chestToShoulder = sqrtf(halfWidth * halfWidth + len * len);` swapped back `r6`/`r7` through the whole function (ComputeRiderSegmentLengths, with the `fadds` order of [compiler-facts.md](compiler-facts.md)).
- **A float local for one step of an expression moves the registers around it**: `fog = 1.0f - powf(...); a = 0.5f + 255.0f * fog;` (DrawRace_Sky).
  A field read twice in one expression is the same case: `fog = p->fogStartPerLap[0]; near = (1.0f - fog) * cam.nearZ + fog * cam.farZ;` gave the field the register above the two CSE'd camera fields (SetWeather).
- **A named temp for a common factor, declared after the value it multiplies**: `u = 1.0f - t; threeT = 3.0f * t; b1 = threeT * u * u; b2 = threeT * t * u;` (GetCubicBezier).
- **Float products that two expressions share get registers above the loaded values in the original, below them in ours: they are named locals.**
  Seen here: a rotation matrix with `sinYawSinRoll = sinYaw * sinRoll;` and three more shared products assigned before the four stores that use them (UpdateAnimalMtx).
- **A float that lands in a new register when it is scaled (`fmuls f4, f6, f2`, `f2` free afterwards) is a new variable, not `x *= scale`.**
  Seen here: `dx = scale * x;` for the normalized direction and up, with `x`, `y`, `z` reused for the lerps and the side vector, as in LerpBoneFrame, matched LerpAnimFrame.
  The reverse: a product written over its factor's register (`fmuls f1, f1, f4` with `nx` in `f1`) is the factor scaled in place: `nx *= depth; q->pos.x += nx;`, not `px = nx * depth;` (CollideHullWithWorldOBBs).
  A constant loaded into a delta's register on one path tells the same: `dy = 0.0f; dx *= inv; dz *= inv;` for a flat normal, instead of `nx`, `ny`, `nz` locals (CollideProbeWithCourseOutBuoys).
- **A quotient computed into its numerator's register (`fdivs f0, f0, f5`), with the numerator loaded into that register before the inline `sqrtf` of the denominator, is one variable divided in place.**
  Seen here: `t = AbsF(dx * up.x + dy * up.y + dz * up.z); t /= sqrtf(dx * dx + dy * dy + dz * dz);` in both legs of SolveKneesMaybe, where a `dot` local or one expression put the quotient elsewhere.
  The same for a negated step (`fneg f1, f0; fmuls f1, f1, f2` with the CSE'd load in `f0`): `level = -s->prevInput_0x90; level /= 32; s->input_0x90 = s->prevInput_0x90 + level;` (UpdateRacerSfxParamsMaybe).
- **One more saved FPR in the original, with a quotient computed straight into it (`fdivs f27, f4, f1`) and scaled in place later (`fmuls f27, f27, f6`), is the variable assigned the quotient, then `*=`.**
  Assigned before the stores of two values that live in callee-saved registers, the variable is live beside them, so it can't share their register and takes a fifth.
  Seen here: `dist = d / 400.0f; dist *= 1.0f - 0.5f * blend;` before `patch->projCenterX = centerX;` (BuildWavePatchGrid), where `dist = (d / 400.0f) * (1.0f - 0.5f * blend);` divided into a temp and shared `centerX`'s `f31`.
- **An index and the pointer computed from it in each other's volatile registers (`lha r6, Global; mulli r0, r6, size; add r5, rBase, r0`, ours `r5` and `r6`) mean the index was a named local.**
  Seen here: `w = PlayerWindowToRender; cam = &Cameras[w]; vp = &CurWindowViewports[w];` with an `int w` (DrawSunLensFlare), where no order of the assignments or declarations, or an `s16 w`, did it.
- **A pointer kept in a callee-saved register through several calls, where ours reloads it each time, is a named local.**
  Seen here: `anims = RiderAnimSets[skeleton]; anim = anims[1];` before three calls that read `anim->tracks[...]` (BuildHoldOnPose).
- **A value in a callee-saved register across a call, where nothing in the asm reads it after the call, was read by a dead statement after it.**
  The colouring computes each block's live-out before it deletes the dead instructions (`SpillCode_MarkLastUses` in `InterferenceGraph.c` unlinks them while it walks each block back from that live-out), so a value read only by a dead instruction in a later block stays live through the blocks before it.
  A bare read survives to the backend, where `diff;`, `diff = diff;` and `if (playerId) {}` don't (the IR optimizer drops them), and the read must use the value itself, not an address that a CSE already holds: `JetSkis[playerId].character;` changed nothing in BuildHandstandPose.
  Seen here: `WeatherDebugNames[diff];` after the last statement, probably left by stripped debug output, kept `diff` and the pooled `.data` base in `r30` and `r31` across `rand()` (PickChampionshipWeatherForecast, 20 masked wrong lines to 0); a read of any `.data` object indexed by `diff` matches.
  The same at the end of BuildHandstandPose with `playerId` gave the parameters their saved registers (509 to 346, with the same 126 lines with registers masked).
- **A loop inside a small `static inline` helper with its own local, against the same loop in the caller**: the helper's local gets its own rank and the caller's registers rotate.
  Seen here: SeqStop and SeqPause matched with the two note-killing loops in `static inline void KillNotes(SEQ_INSTANCE* seq)`, as in the reference decomp.
- **Three identical integer computations (one per color channel) that the original schedules one after the other, each result in a register of its own loads, where ours interleaves them: a small inline helper with byte parameters and a byte result.**
  Seen here: `static u8 LerpColorChannel(u8 from, u8 to, s32 i, s32 n) { return from + i * (to - from) / n; }` matched the four palette functions of wrAudioVisualizer; the expression in place, or the helper with `s32` types, did not.
- **An `fmr` before the inline `sqrtf`'s zero test, where the original has none, means the argument's variable lives on after the call**: the original puts the root in the argument's register when that variable dies there.
  Seen here: a separate variable for each of BuildHoldOnPose's two shoulder tests removed the copies.
- **An object pointer that the original uses as the first loop's step pointer (`addi r5, r5, 0xc` on it), with `lwzx r0; cmplwi r0; mr rX, r0` in the second loop, is two variables: a block-scope local in the first loop and a function-level one in the second.**
  One variable for both loops copies the pointer into a new step register in the first and loads straight into its register in the second.
  Seen here: `GeomStruct* geom = scene->objectPtrArray[i];` in the counting loop matched GetSizeOfSetupDLListP and took BinViewMakeObjSetupDL most of the way, together with the two items below.
- **A field load kept in `r3` with a copy (`lwz r3, 0x8(r3); addi r27, r3, 0`) and passed to a call after a loop, where ours reloads or moves it, is the field written again in the call argument**: `DCFlushRange(qv->scenePtr, ...)` after `scene = qv->scenePtr;`, which CSE turns into a temp (BinViewMakeObjSetupDL).
- **A file pointer that is both read through (`file->size`) and offset (`(u8*)file + file->offset`), in the wrong saved register, can be two locals: a byte pointer and a header pointer cast from it.**
  Seen here: `data = (u8*)local.data; file = (SoundGroupFile*)data;` with `data + file->poolOffset` at the uses matched PushAsyncLoadedSoundGroup (found from a permuter hint), where one `file` swapped two saved registers in every declaration order.
  The explicit `(u8*)` on the `void*` field was needed.
