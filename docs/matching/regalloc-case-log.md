# Register allocation: case log

Cases from single functions, grouped by the source change that fixed them, each with one example.
Read [register-allocation.md](register-allocation.md) first: it has the method, how MWCC colours registers, and declaration order.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

Sections, in the order to try them:

- [Statement order and splitting](#statement-order-and-splitting) (this file): when the instructions match but the registers or the load order differ.
- [Named locals: add or remove](#named-locals-add-or-remove) (this file): when a value's register is too high or too low.
- [Pointer locals vs indexing](#pointer-locals-vs-indexing) (this file): when an address `addi`/`mr` differs, or a base or element pointer is in the wrong register.
- [Loop counters](regalloc-case-log-2.md#loop-counters): when later loops have the wrong registers, or counters spill to the stack.
- [Types](regalloc-case-log-2.md#types): when a `clrlwi`/`extsh`/`addc` appears or vanishes, or registers move with no other difference.
- [Expression spelling](regalloc-case-log-2.md#expression-spelling): when the same operation comes out with other steps or another operand order.
- [Clamps and ternaries](regalloc-case-log-3.md#clamps-and-ternaries): when the `mr`/`fmr` around a compare and a branch is in another place.
- [Assignment in a condition](regalloc-case-log-3.md#assignment-in-a-condition): when a value is compared right after it is computed, with a copy in ours; each entry says whether the spelling is idiomatic, a file habit or diagnosis only.
- [Parameters](regalloc-case-log-3.md#parameters): when a parameter's register or its entry copy differs.

## Statement order and splitting

`rewrite_search.py` swaps adjacent independent statements; the rest is by hand.

- **The asm's load order is not the source's.**
  The scheduler moves loads, but the colouring keeps the source order, so swapping two statements can fix the registers and leave the instructions in place.
  Seen here: `positions = ...; colors = ...;` matches although the asm loads `colors` first (UpdateSplashParticles).
- **Loads for the next value scheduled above a store in the original: compute that value before the store.**
  Seen here: `cx = jetSki->position.x + ...; dx = ... - cx; slot->bones[18].pos.x = cx;` loaded `upDir.x` once for both (BuildHoldOnPose).
- **Values computed before the statements that store them**: a `mulli` for `% 60` and `% 1000` ahead of the first `stb` means `min = ...; sec = ...; frac = ...;` come first, then the stores (DrawHudTotalTime, DrawOpeningRecordTime).
- **A pointer local whose address is computed before the first store in the original is an initializer.**
  Seen here: `CourseSelectDifficultyState* state = &CourseSelectStates[RecordsDifficulty];` (RecordsDrawCourseTitle, 20 to 0).
- **The pool base in a lower register than the original's `r31` in a loop body: compute the pointer from it first.**
  Seen here: `cell = &OceanSim.grid[...];` moved above `amp = ...; rng = ...;` (whose operands come from base + 0x10000) gave the base `r31`, though the asm computes the address after them (InitOceanWaves, 28 to 11; declaring `x` before `z` fixed the rest).
- **A constant stored twice gets the lower register when its first store is later in the source**, and the order of such stores picks the registers of all the constants.
  Seen here: the "back to the menu" transition matched only as `B = 12; C = 0x60000000; A = 4; D = 4;` although the asm stores `A` first (SaveGhostScreenUpdate and two others); try_variants over all orders is the quickest way.
- **Loop-hoisted constants in swapped volatile registers (the `/ 255` magic `lis 0x8081` and the int-to-float `lis 0x4330`): the constant used first in the source gets the higher register.**
  A swap shows as a scheduling difference too: the original's magic is loaded first in the function, ours waits for the register it shares with an earlier constant.
  Seen here: `count = count * (...) / 255;` before `spread = 0.25f * (f32)(outerRadius - innerRadius);` (WaveBG_SpawnSplashParticlesMaybe, 81 to 53).
- **`x = ++x % n`**: a store of `x + 1` and a modulo of it without a reload (wrBreakable's `NextFragment`); `x++; x %= n;` reloads, `x = (x + 1) % n` stores once.
  On a local, `x++; x %= n;` keeps `x` in one register, where `x = (x + 1) % n;` puts `x + 1` in another (AssignRandomCpuProfiles).
  The same for any dividend: a remainder written back into the sum's register (`divw; mullw; subf r5, r3, r5`) is `phase = base + Sample(...); phase %= mask;` (it finished WavePatch_ApplyWaveZones, and took GetWaveHeightAt_SingleZone from 207 masked wrong lines to 201 and GetWaveHeightAt_OverlappingZones to 204).
- **`a[i] = c++;` vs `a[i] = c; ... c++;`**: an `mr r0, rC` before the store means the increment is a separate statement (PollPadsAndMapControllers).
- **A pointer built into a temp and copied to its saved register after a store, where the original adds straight into the saved register**: set the local to the base first and step it with `+=` (MTHPSetBuffer, `cursor = buf; ...; cursor += OSRoundUp32B(n * 4);`).
- **A value computed early shows in the `subfic` order**: `k = 2 - j;` at the top of the loop, with `k * 2` at the uses, where `(2 - j) * 2` did not match (RewardStateInit).
- **An `fmr` copy of a float sum before the compare that uses it, where the original sums straight into the variable: try other orders of the independent statements that feed it.**
  Seen here: in a nearest-of-three search, `dxPrev = ...; dzPrev = ...; dx = ...; dz = ...; dxNext = ...; dzNext = ...; best = dx * dx + dz * dz; distSq = ...;` removed the `fmr` of `best` (masked 35 to 21), and declaring `best` and `distSq` before `dxNext` removed the one of `distSq` (21 to 17), with the instructions unchanged (UpdatePlayerCoursePosition).
- **Two variables in one register, with a copy on one path of an `if` and none on the other where ours copies, can mean the copy is earlier in the source.**
  Seen here: `depth = d0;` right after `d0`'s range test, before `d1` is computed, instead of in the near face's `else`, removed the `fmr` and fixed the `d0`/`dz` registers (CollideHullWithWorldOBBs and CollideHullWithAnimalOBBs, 9 to 0, found by the permuter).
  Right before the face test it was hundreds of lines worse, and no declaration place of `d0` or `dz` changed the asm at all.
- **Locals for values that are computed before their stores**: `dx = a.x - b.x; dz = a.z - b.z; a.x = b.x; a.z = b.z;` where interleaving each store gave `lfsu` (CpuUpdateTargetNode).
  One load used for a store and a later sum is the same: `x = a[i].x; p->x = x; ... p->v = x + v;` (ApplyImpactVelocityToFragmentsMaybe).
  So is a field read early and reused, many statements later, in a store back to it, where ours loads it again: `prev.x = bone->pos.x; d.x = target.x - prev.x; ... bone->pos.x = prev.x + c.x;`; `bone->pos.x += c.x` reloads even right after the first read (BuildRegularPose, 130 masked lines to 124, and 811 to 734 with registers).
- **A call's float arguments computed together before the call (three chains interleaved), where ours computes and stores each argument in turn, are locals assigned before the call.**
  Seen here: `hint.x = 1.5f * left.x + (-fwd.x - up.x); hint.y = ...; hint.z = ...;` then `SolveTwoBoneIkMaybe(..., hint.x, hint.y, hint.z)`, where the expressions written in the arguments were evaluated one by one (BuildRegularPose, 198 masked lines to 130); wrAnimData's IK calls use the same locals.
- **An expression computed before an `if` or an inline `sqrtf` in the original, and after it in ours, is a statement placed before that block**: the scheduler never moves code across a branch.
  Seen here: `dx -= spring * rel.x;` right after the `if`/`else` that sets `spring`, with `c.x = dx * k;` after the `sqrtf` blocks that compute `k`, where `c.x = (dx - spring * rel.x) * k;` computed the product late (BuildRegularPose, 243 to 222); `lim = crouchFrames / 15.0f; if (extraKey == 9) { lim = 1.0f - lim; ...` for a division the original does before the test.

## Named locals: add or remove

A named local ranks below every temp, so adding or removing one moves a value's register.
`rewrite_search.py` tries replacing a local by its expression, and a re-read instead of a local copy; adding a local is by hand.

- **A local for a value that is only a temp in the original takes another register**: write the expression at each use, and MWCC CSEs it into a temp.
  Seen here: `(fmt & 4)`, `(fmt & 8)` and `((fmt >> 4) & 0xF)` in loop conditions instead of `hasClr0`, `hasClr1`, `numTex` locals matched SetupSubMeshVtxDesc and SetSubMeshVtxDescFmtAndArrays (18 and 50 to 0).
  The same with flags tested in ternaries (SetStaticMaterialTextures), a byte of a global compared several times (DrawRace_Sky), a field read in ten tests (IsTutDolphinInBlockedArea), and a derived value whose `s16` local added an `extsh` (DrawFreeRoamCompass).
  A reused variable does it too, since its later webs are numbered after every CSE temp: `anim = jetSki->anim;` reused for an `if`/`else if` chain of `anim == ...` swapped the compared value's register with a CSE temp's, and the chain on `jetSki->anim` matched (RiderStuntAnimFrame, 17 wrong lines to 0).
  `mwcc_explain.py`'s creation order search pointed there: it named the web as created after that CSE temp in the original.
  It holds even for locals that the IR propagates away: SegmentsIntersect2D's `ady = a1->y - a0->y;` and five more difference locals all became CSE temps, but numbered in another order than the differences written in each cross product, which matched (18 masked wrong lines to 0; no declaration order or creation order fixed the locals' version).
  Floats too: `(1.0f - t)` written in each of three products instead of an `inv` local, which had moved itself and `dist` (sharing its register) above the loop-hoisted `0.0f` and `255.0f` (InitWaterRadialGradientTex, 14 masked wrong lines to 0 with `/ 128.0f` for the `fmuls` operand order of [compiler-facts.md](compiler-facts.md); the same in UpdateWaterRadialGradientTexIncremental).
  The local can also flip the order in which a call's arguments are computed: with `wobbleT = 0.025f * SinTable[...]` before two `GXTexCoord2s16(16384.0f * (s + ...), 16384.0f * (t + wobbleT))` calls, ours computed and stored `s` first, and the wobble written out in both calls computed `t` first like the original (WaveBG_DrawWaterMeshMaybe, 113 masked wrong lines to 23; WaveBGDrawVariantA, 247 to 241).
- **Float locals of a point that swap registers with a CSE temp, next to an unexplained 12-byte gap in the frame, are the members of a `Vec` local that MWCC keeps in registers**: the members rank like temps, not like named locals.
  Seen here: `Vec point; point.x = pos.x + forward.x * (i ? farZ : nearZ);` in place of `f32 x, y, z;` and `PAD_STACK(0xC)` (GetFrustumPlanes, 5 wrong lines to 0); `mwcc_explain.py`'s creation order search named `x` and the CSE temp of `forward.x` as exchanged.
  The reverse holds too: in the second of two copied blocks, `f32 anchorX, anchorZ;` in place of the first block's `Vec2 toAnchor` fixed a swap of two CSE'd loads, and the frame then lacked the `Vec2`'s 8 bytes (GetFallenCamBehindDirMaybe; the creation order search named the member and the CSE temp of `followTarget[2]`).
- **Sibling CSE temps (`x * x`, `y * y`, `z * z`) in each other's registers, which no creation order fixes, can be named locals whose declaration order sets the colouring order.**
  Seen here: `xx = x * x; yy = y * y; zz = z * z;` with `f32 zz; f32 yy; f32 xx;` declared before `s`, `c` and `t` matched BuildAxisAngleRotationMtx (12 masked wrong lines to 0); declared `xx, yy, zz`, or after `t`, they didn't match.
  The structure had come first: `yz = t * (y * z);` locals for the off-diagonal products and `x *= len;` on the parameters, like its sibling MTXLookAt2 (38 masked wrong lines to 12).
- **The reverse: a value in a register lower than ours, or computed earlier, can be a named local.**
  Seen here: `i = rand() & 3;` before `SetRiderAnim(playerId, Table[i], ...)` loaded the table byte straight into `r4` (RiderUpdateRewardCeremony, 2 to 0).
  The same holds for a global that a loop reads and the compiler hoists: `menu = TutorialMenuScreen;` before the loop put it in `r0`, where the hoisted global took `r10` and pushed the temps up (ShowTutorialLessonClearedIcons, 45 to 0).
  When the loop pointer and the hoisted globals come out in exactly the reverse of ours (`r3, r4, r5` against `r5, r4, r3`), all of them were named locals set before the loop, coloured in declaration order: `buoy = LoadedAnimalBuoys; numTypes = AnimalTypes; defs = AnimalDefinitions;` with `AnimalBuoy* buoy; s16 numTypes; AnimalDefinition* defs;` (CountCourseAnimalBuoys, 14 to 2, then 0 with the dead read in [control-flow.md](control-flow.md)).
  The other way, a local tested right after its assignment can be a field tested directly, with the local assigned at its use: `if (CourseSrmData->zones[i].sfx.offset != 0) { ...; offset = CourseSrmData->zones[i].sfx.offset; CreateDgnGroup(base + offset, end - offset, ...); }` gave the loaded field the original's `r6`, where `offset = ...; if (offset != 0)` gave `r5` (LoadCourseSrmData, 16 masked wrong lines to 13).
- **Two saved registers swapped in one branch of a `switch`, where a local is also used by another branch: a separate local for that branch.**
  Seen here: the intro loader of WaveBGInit, a copy of WaveLoadTPL's DVD code, swapped its file name with `length` while it shared `file` with the menu branch; its own `filename`, declared after `length`, matched (8 masked wrong lines to 0, where every declaration order of the shared local had failed).
- **Two saved registers swapped, where one holds a two-step clamp: one variable for both steps.**
  Seen here: `alpha = 0xFF - MAX_ZERO(WaveBGFadeAlpha); alpha = 0xFF - MAX_ZERO(alpha);` matched WaveBGEnd (7 to 0), where a `fade` local for the first step swapped `alpha` with the texture width, and one nested expression was worse.
- **A named local fixes a compare's operand order**: `a / n != next` always gave `cmpw next, a`; `cur = a / n; if (cur != next)` gave `cmpw cur, next` (CreditsStateUpdate).
- **Two float registers swapped where one variable is reused for a sample and then for a difference: a separate local for the sample.**
  Seen here: `hz = h(x, z + 16); nz = h - hz;` like the `hx` beside it, instead of `nz = h(x, z + 16); nz = h - nz;` (ApplyHullBuoyancy, 53 masked wrong lines to 39); the declaration order `nx, nz, ny` then fixed the rest of the normal (39 to 12, with `ny, nx, nz` in a nested block).
- **Locals for fields that are read twice can fix swapped float registers** (`sx = wall->start.x; sz = wall->start.y;` in GetPointPenetrationInWalls).
  They can also swap the registers of the CSE temps that hold those fields' addresses, with the same loads in the same order: the temps are created in the reverse order of the reads in `a.f * a.f + a.g * a.g`, and in the order of the locals' assignments.
  Seen here: `halfWidth = dims.shoulderHalfWidth; len = dims.chestToShoulderLine; dims.chestToShoulder = sqrtf(halfWidth * halfWidth + len * len);` swapped back `r6`/`r7` through the whole function (ComputeRiderSegmentLengths, 35 masked wrong lines to 0, with the `fadds` order of [compiler-facts.md](compiler-facts.md)); `mwcc_explain.py`'s creation order search named the two temps.
- **A float local for one step of an expression moves the registers around it**: `fog = 1.0f - powf(...); a = 0.5f + 255.0f * fog;` (DrawRace_Sky, 42 to 32).
  A field read twice in one expression is the same case: `fog = p->fogStartPerLap[0]; near = (1.0f - fog) * cam.nearZ + fog * cam.farZ;`, with `fog` reused for the end distance, gave the field the register above the two CSE'd camera fields, where the field written twice rotated the three (SetWeather, 12 masked wrong lines to 4).
- **A named temp for a common factor, declared after the value it multiplies**: `u = 1.0f - t; threeT = 3.0f * t; b1 = threeT * u * u; b2 = threeT * t * u;` (GetCubicBezier, 16 to 0).
- **Float products that two expressions share get registers above the loaded values in the original, below them in ours: they are named locals.**
  Seen here: a rotation matrix with `sinYawSinRoll = sinYaw * sinRoll;` and three more shared products assigned before the four stores that use them, where the products written inline left only float registers wrong (UpdateAnimalMtx, 19 to 0).
- **A float that lands in a new register when it is scaled (`fmuls f4, f6, f2`, `f2` free afterwards) is a new variable, not `x *= scale`.**
  Seen here: `dx = scale * x;` for the normalized direction and up, with `x`, `y`, `z` reused for the lerps and the side vector (`x *= scale` stays in place there), as in LerpBoneFrame, matched LerpAnimFrame (84 to 0); declaration orders did nothing.
  The reverse: a product written over its factor's register (`fmuls f1, f1, f4` with `nx` in `f1`), where ours puts it in a new one, is the factor scaled in place: `nx *= depth;` and `q->pos.x += nx;` in the loop, not `px = nx * depth;` (CollideHullWithWorldOBBs, 128 to 127, then 9 with declaration orders from `rewrite_search.py`).
  A constant loaded into a delta's register on one path tells the same: `dy = 0.0f; dx *= inv; dz *= inv;` for a flat normal, where the original's `0.0f` went to the register of `dy`, instead of `nx`, `ny`, `nz` locals (CollideProbeWithCourseOutBuoys, 114 to 101, then 30 with `dist` declared first).
- **A quotient computed into its numerator's register (`fdivs f0, f0, f5`), with the numerator loaded into that register before the inline `sqrtf` of the denominator, is one variable divided in place.**
  Seen here: `t = AbsF(dx * up.x + dy * up.y + dz * up.z); t /= sqrtf(dx * dx + dy * dy + dz * dz);` in both legs of SolveKneesMaybe (177 wrong lines to 59), where a `dot` local divided into `t`, or one expression, put the quotient in another register and coloured the root around it.
  The same for a negated step (`fneg f1, f0; fmuls f1, f1, f2; fadds f0, f0, f1` with the CSE'd load in `f0`, ours with the `fneg` in `f0`): `level = -s->prevInput_0x90; level /= 32; s->input_0x90 = s->prevInput_0x90 + level;` (UpdateRacerSfxParamsMaybe, 4 wrong lines to 0), where `level = -x / 32;` or the one expression did not.
- **An index and the pointer computed from it in each other's volatile registers (`lha r6, Global; mulli r0, r6, size; add r5, rBase, r0`, ours `r5` and `r6`) mean the index was a named local.**
  Seen here: `w = PlayerWindowToRender; cam = &Cameras[w]; vp = &CurWindowViewports[w];` with an `int w` (DrawSunLensFlare, 26 masked wrong lines to 17), where any order of the two assignments or declarations, and an `s16 w`, did not.
- **A pointer kept in a callee-saved register through several calls, where ours reloads it each time, is a named local.**
  Seen here: `anims = RiderAnimSets[skeleton]; anim = anims[1];` before three calls that read `anim->tracks[...]` (BuildHoldOnPose, 950 to 750).
- **A loop inside a small `static inline` helper with its own local, against the same loop in the caller**: the helper's local gets its own rank and the caller's registers rotate.
  Seen here: SeqStop and SeqPause matched with the two note-killing loops in `static inline void KillNotes(SEQ_INSTANCE* seq)`, as in the reference decomp.
- **Three identical integer computations (one per color channel) that the original schedules one after the other, each result in a register of its own loads, where ours interleaves them: a small inline helper with byte parameters and a byte result.**
  Seen here: `static u8 LerpColorChannel(u8 from, u8 to, s32 i, s32 n) { return from + i * (to - from) / n; }` with `u8 r = LerpColorChannel(colors[j][0], colors[j + 1][0], i, segLen);` matched the four palette functions of wrAudioVisualizer (29, 29, 26 and 45 wrong lines to 0); the same expression written in place, `u8` or `s32` locals, other packing orders, or the helper with `s32` types or with `s32` locals all stayed at 20 or more.
- **An `fmr` before the inline `sqrtf`'s zero test, where the original has none, means the argument's variable lives on after the call**: the original puts the root in the argument's register when that variable dies there.
  Seen here: a separate variable for each of BuildHoldOnPose's two shoulder tests removed the copies (734 to 516).
- **An object pointer that the original uses as the first loop's step pointer (`addi r5, r5, 0xc` on it), with `lwzx r0; cmplwi r0; mr rX, r0` in the second loop, is two variables: a block-scope local in the first loop and a function-level one in the second.**
  One variable for both loops copies the pointer into a new step register in the first and loads straight into its register in the second.
  Seen here: `GeomStruct* geom = scene->objectPtrArray[i];` in the counting loop matched GetSizeOfSetupDLListP (5 to 0) and took BinViewMakeObjSetupDL most of the way, together with the two items below.
- **A field load kept in `r3` with a copy (`lwz r3, 0x8(r3); addi r27, r3, 0`) and passed to a call after a loop, where ours reloads or moves it, is the field written again in the call argument**: `DCFlushRange(qv->scenePtr, ...)` after `scene = qv->scenePtr;`, which CSE turns into a temp (BinViewMakeObjSetupDL, 40 to 17 wrong lines; then a declaration order from rewrite_search, 17 to 2).
- **A file pointer that is both read through (`file->size`) and offset (`(u8*)file + file->offset`), in the wrong saved register, can be two locals: a byte pointer and a header pointer cast from it.**
  Seen here: `data = (u8*)local.data; file = (SoundGroupFile*)data;` with `data + file->poolOffset` at the uses matched PushAsyncLoadedSoundGroup (39 masked wrong lines to 0, found from a permuter hint), where one `file` swapped two saved registers in every declaration order.
  The explicit `(u8*)` on the `void*` field was needed: `data = local.data;` scored 39 again.
- **Not solved: a value that gets a higher register than the temps around it** (`committed` in UpdateJetSkiPhysicsParamsAndTricks, later fixed by a re-read in the ternary: see [Clamps and ternaries](regalloc-case-log-3.md#clamps-and-ternaries)).

## Pointer locals vs indexing

`rewrite_search.py` tries a pointer local replaced by its expression (write the result as `Array[i].x`, not `(&Array[i])->x`); the other direction is by hand.

- **`Array[i].field` lets MWCC strength-reduce the address into a pointer in a saved register with a single `addi`**; a `p = &Array[i]` or `p++` local gives an extra `mr` and other registers.
  Seen here: UpdateBreakableFragments, BuildFallingChunkMatrices and UpdateSunVisibility (83 to 0) only matched with plain indexing; MenuItemsHighlightUpdate with `items[i].state` on a pointer parameter.
- **A global's address in a saved register from the prologue is usually the compiler caching it, not a local**: write `Global.field`.
  Spilled address registers (`&CourseSceneQvStruct` at `0xB4(r1)`) mean the same: writing the globals directly instead of through `qv` locals took off about 70 lines (InitCourseNST).
- **But a global's address in a saved register for only part of a function is a pointer local used there**, and the global everywhere else.
  Seen here: `JetSki* jetSki = &JetSkis[0];` for the lesson `switch` and `JetSkis[0].field` after it (TutorialCheckSuccessConditionsMaybe_800e5298, 280 to 44); `Camera* camera = Cameras;` at the top (UpdateTutDolphinAnimal, 352 to 55); `JetSki* player = &JetSkis[0];` kept across calls (CpuAdjustAimToAvoidPlayer, 66 to 0).
  Without the local, CSE keeps the addresses of two fields in two saved registers.
- **A table's address built in the prologue (its `lis` scheduled before the `stwu`) for a table read only late in a long function is a pointer local initialized at its declaration**, as the first local.
  Seen here: `const f32 (*chestSpring)[8] = lbl_8016FAA0;` (BuildRegularPose); without it the address was built at the first use.
- **The object pointer copied right after it is computed (`add r25, r0, r5; ...; addi r30, r25, 0`), with the first fields read through the original register and the rest through the copy, is `Array[i]` written once more next to the pointer local**: `JetSki* jetSki = &JetSkis[playerId]; s32 skeleton = JetSkis[playerId].field;` (BuildRegularPose); CSE keeps the address in a temp and the local is its copy.
- **A callee-saved register shared with a later temp means the value was a temp too**: `CpuBuoyArray[idx].field` at each use instead of `node = &CpuBuoyArray[idx]` (UpdateCpuRacingLineNodes).
- **A short-lived pointer local can be wrong even when every load matches**: indexing `RaceContexts[racer].field` and `PadStatus[...]` at each use let the compiler share the address (PlayerControlJetSki, 42 to 11).
- **A loop pointer and counter in each other's registers, with the same setup (`addi rP, rB, off; li rI, 0`), can be `p = &Array[i];` at the top of the body instead of `p = Array;` and `p++`.**
  Seen here: `n = &StuntScoreNotifications[player][i];` (DrawStuntScoreNotifications, 48 to 0); three loops of NameEntryUpdate.
- **A row pointer indexed by the counter, `row[x] = f(x, y);`, vs a pointer that walks, `*out++ = ...`**: the same loop, but the indexed form puts the pointer in the register of the row's base (AudioVisualizerCopyTextureToWork, UpdateBlurWaveform).
- **The same `addi rB, rJ, offset` twice in one function can be two pointer locals to the same array** (ReseedHullIfMisoriented: `p = jetSki->hullPoints` for the tests, `q = jetSki->hullPoints` for the loop).
- **Two pointer locals in `r6`/`r7` where ours has `r4`/`r5`, and the float loads of other vectors coloured or scheduled differently, mean those vectors were read through pointer locals too.**
  The constant offsets fold back into the loads (`lfs f4, 0x8bc(r3)`), so the extra pointers show only in the registers left to the others.
  Seen here: `hipA = &jetSki->riderJoints[JOINT_LEFT_HIP].pos; ankleA = &jetSki->riderJoints[JOINT_LEFT_ANKLE].pos;` next to the existing `hipB`/`ankleB`, then `pelvis`/`spine` pointers assigned right before the torso vector, matched LowerTorsoWhenLegsOverstretchedMaybe (27 wrong lines to 7, then 0), where `jetSki->riderJoints[JOINT_LEFT_HIP].pos.x` at each use did not.
- **A block of loads of consecutive header words (`lwz 0x4(rH)` .. `lwz 0x10(rH)`) with other volatile registers, and a store scheduled later than the original's, is a pointer walked with `*offsets++`.**
  Seen here: `offsets = (u32*)courseEnvFileContents[1].addr + 1; offs0 = *offsets++; offs1 = *offsets++; ...` as in wrCourse's InitCourseNST (SetWeather, 21 masked wrong lines to 12, with `u32* offsets` declared before the other locals); reading `addr[1]` .. `addr[4]` gave the same loads one temp short, which only an `s16` offset had made up for.
- **Float loads from a `Vec` field in another order can be a `Vec*` local to that field** (`forward = &jetSki->forwardDir;` in ResetJetSki, found by the permuter).
- **A field offset folded into a hoisted array base (`addi rB, rArr, 0x2ff`, then `lbzx` at each use) means two reads of `Array[i].f` and `Array[j].f`**; the original's `add; lbz 0x2ff(r3)` came from an element pointer, `ctx = &RaceContexts[id]; if (ctx->raceFinished == 0)` (CpuUpdatePostFinishThrottle).
  `(&A[i])->f` and `(A + i)->f` don't change anything, only a separate statement does.
- **`addi rA, rP, off` used only by a store, next to a load `off(rP)`**: the stored side was written through an expression MWCC keeps as an address, and the load is a separate statement (`u16 timer = scene->objs[i]->t; scene->objs[i]->t = (timer + step) % n;`, AdvanceQvTexAnim).
  A pointer local to the field gives the same shape (`timer = &obj->t;`, UpdateCourseSceneAndCulling), but the two functions disagree on which spelling matches, so one of them may match by accident.
  Not solved: the same shape in SpawnJetSkiSparkleParticles (`alive`).
- **`add rT, rBase, rOff` then `addi rS, rT, 0` at entry, with the first field load through `rT`, is the first field read through the array, not the new pointer.**
  Seen here: `JetSki* jetSki = &JetSkis[playerId]; s32 skeleton = JetSkis[playerId].e00_...;` (BuildCowboyPose and three more of wrRiderStuntPose, SampleAnimFrameToPoseSlot).
- **One array read through a pointer local, where the original indexes the global, can leave a copy of the pointer**: `RaceContexts[player].lapTimes[lap]` next to `RaceContexts[i].lapTimes[lap]` (DrawLapTextMultiplayerHUD, 63 to 25).
- **Writing the whole access chain at each use can beat a pointer local to its end**, since MWCC CSEs it into one load: `pal->descriptorArray[d].textureHeader->width` (DrawSpriteScaledCentered, 20 to 0); `JetSkis[playerIdx].field` (SkinRiderVertsToViewSpace, 40 to 0).
- **`Array[Global] = v` instead of `*p++ = v`** in a conditional store loop (`PlayerPadIdxMaybe[NumPads] = NumPads;`, PollPadsAndMapControllers).
- **A local alias of a parameter or global (`VoiceQueue* queue = &VoiceSfxQueue;`) is a separate variable and can get another register**; removing one can help as much (QueueVoiceSfx).
