# Inlining

The 15-statement gate, the inline pass ladder, when a call stays a `bl`, spotting inlined wrappers.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

With `-inline auto`, MWCC inlines small functions on its own, so a `static` helper that the developers wrote can leave no symbol at all.
Missing inlines explain many odd shapes: a `goto`-like jump, repeated lookups, a frame that is too small, registers that don't fit.
The original authors also copied code by hand, so don't assume every repeated block is an inline.

- **The 15-statement gate**: a function is inlinable only with at most 15 statements and at most 1024 bytes of locals (`check_statement_count_and_locals_size` in `CInline.c`, which doesn't count `ST_NOP` and `ST_LABEL` statements).
  The decision is per function, so it is the same at every call site: a difference between two sites is never caused by the callee.
  Counting: a declaration with an initializer is 1, one without is 0, `if (c) x;` is 2, `while`/`for` is 4, `return` is 1 (also the implicit one at the end of a `void` function), `break`/`continue` is 1, `(void)0;` is 1, `{}` and `;` are 0, an `&&` chain in one `if` is still 1.
  An `||` chain is not: `if (t < 0.0f || t > 1.0f) { return 0; }` counts 3, measured by SegmentsIntersect2D, whose two such tests put a body of 14 by the count above over the gate (16), where 12 was inlined into PredictWallHitAhead.
  If the target inlines a function that our build calls, its body was 15 statements or fewer, and the reverse.
  The count is taken on the function's own statements, before the calls in it are expanded (`fn_0050ee60` in `CInline.c` checks it before `inline_statement_list`), so a call to an inline helper counts as one statement: a missing helper makes the original's count smaller, never larger.
  A one-line `static inline` that returns an expression adds no statement to its caller's count, but the same value through a local does.
  Seen here: UnknownMenu6Draw with `blink = MenuBlinkCounter();` (a fabricated `return 10.0f * GameStateTimer;` inline) was 15 statements and MenuDraw inlined it; `t = 10.0f * GameStateTimer; blink = t;` with an `f32 t` gave the same code and frame, 16 statements, and the original's `bl` (MenuDraw 49 wrong lines to 0).
- **An `else if` chain can keep a function out of the gate where early `return`s do not.**
  Seen here: `EXIAttach` with `rc` and `if`/`else if`/`else` (14 statements by the count above) matches on its own but stays a `bl` in `EXIGetID`.
  With early `return`s it matches the same and `EXIGetID` inlines it, 204 wrong lines to 0.
- **A `static` function over the gate stays a `bl`, and `inline` inlines it.**
  Seen here: `DoDepopFade` (two nested `if` arms, 9 calls in `SalBuildCommandList`) was a `bl` as `static void`, and inlined 9 times as `static inline void` like the original (the code was 2173 lines, then 2556 against 2591).
  Whether the developers wrote `inline` or the function was under the gate in their spelling is not known.
- **The inline pass ladder**: calls written in the source are expanded at pass 0, with no size limit.
  Calls uncovered by a pass-0 expansion are pass 1 (callee of 10 statements at most), then pass 2 (7), then pass 3 (3).
  There is no pass 4: calls in a body inserted at pass 3 stay a `bl`.
  A call in the argument of an expanded call moves down one pass.
- **A pass-0 call stays a `bl`** when it is in a conditional part (right of `&&`/`||`, an arm of `?:`), when it is the full expression of a `return`/`if`/`switch` and the callee returns early, or when the callee isn't compiled yet (defined later in the file, for us).
  An `if` condition is not a conditional part.
- **A sibling with its locals in the opposite order was inlined.**
  Seen here: three panels pass `&a, &b` at falling stack addresses and exist as functions, while the same code inside `OpeningStateDraw` has them at rising addresses: a small `static` helper, confirmed by a 0-line diff (wrOpening's `DrawOpeningMultiplayer`).
- **A `bl` to a small function defined earlier in the file.**
  Seen here: `FreeJumps` calls `FreeJumpQv` (10 statements) through `bl`, and the same for `GetBuoyChainGroupFromSubtype` in `LoadStuntLayoutFromBlock`.
  `#pragma auto_inline off` at the top of the file matches them and still inlines `extern inline` functions like `sqrtf` (wrSetCourse); it is a deduction, not proof.
  Check the callees before reading the registers: MTHPAdvanceFrameAndDecode had a `TODO` that said "registers differ" while our build inlined `MTHPDecodeCurrentFrame` (11 statements), and the pragma took it from 118 wrong lines to 0 with a declaration swap.
- **`#pragma dont_inline`** applies to the whole function and also stops that function from being inlined.
  It hides a real cause, so treat it as a placeholder, never as a fix.
- **Inlined code tells you which TU a function is in.**
  Seen here: `SetMaterialRenderState` has the body of `SetFogTypeOnly` inline, so `SetFogTypeOnly` is in binView.c, not at the end of quickView.c.
  It stays global because other TUs call it through `bl`.
- **A lookup repeated before every operation** (`p = Get(x); p->a = 1; p = Get(x); p->b = 2;` in m2c) is an inlined wrapper: `SetA(x, 1); SetB(x, 2);`.
- **An inlined function loads its pointer argument once.** If the original loads a pointer once where our two calls load it twice, the two calls may be inside one inline.
- **SDK calls can go through the SDK's own inline wrappers.**
  Seen here: `GXSetTexCoordGen2(..., GX_FALSE, GX_PTIDENTITY)` written as `GXSetTexCoordGen(...)` (the `static inline` in `GXGeometry.h`) changed the order of the argument loads and the start of a strength-reduced array pointer (`TexCoordIds` set up without adding `i << 2`), 29 wrong lines to 8 (SetStaticMaterialTextures).
  When a call passes the default arguments of an SDK inline, try the inline.
  The inline's parameter copy can also show as `lwz r0, 0x0(rX); mr r3, r0` where a direct call loads into `r3` (AddEnvMapTevStage, 2 to 0), or only as other registers in a large function (SetupWaterSurfaceDraw, 37 to 1).
- **A small function that stays a `bl` although it is defined above its caller** is called from inside an inlined `static` helper (pass 1 or later, and over that pass's budget).
  Seen here: `AdpClampSample` (5 statements) is called by `AdpDecodeStereo` through `bl`, because the calls sit in a `static` helper `AdpDecodeNibble` that is expanded twice per sample.
  The bigger frame of the original (0xA8 against 0x58) agreed.
- **A block that is too big to inline but appears several times** was copied by hand: the 15-statement gate cannot be passed by a `static` helper (MTHPMain's ring read).
  An inline helper for the wrap `i = (i + 1 >= n) ? 0 : i + 1` also matched the code, but its argument and return temps added 8 bytes of frame.
- **Stores that skip the address registers other stores share** can go through an inlined setter: `OpeningVoiceLines[1]` is `0x4(r31)` while `r29` already holds that address (OpeningStateInit).
- **Statements that emit no code still count for the 15-statement gate, and a small function can expand its own recursive call once.**
  Seen here: SndStreamMixParameter (13 statements) expanded its recursive call for the stereo partner once, where the original keeps the `bl` (145 wrong lines).
  The MusyX debug build has an assert at its top and a debug message in the `else` of its ID check; both as `((void)0)` macros, it matched.
  One `(void)0;` was not enough, three were, and an empty `else {}` added nothing.
- **A helper that the DWARF lists with fewer locals can pass the gate where ours stays a `bl`.**
  Seen here: `DoDepopFade` with a `delta` local and an `if`/`else` per arm needed `inline` to be expanded 9 times in SalBuildCommandList; with no local (the DWARF has none) and `*dspDelta = c ? 20 : (s16)(...)`, `-inline auto` expanded it, and the original's second `extsh` per arm appeared.
- **An inlined null check on an `&local` argument is folded only when written `if (p)`, not `if (p != NULL)`.**
  `p != NULL` keeps `addic. r0, r1, off; beq` in the caller; `if (p)` drops the check and still keeps the local on the stack, and the callee's own code is the same either way.
  Seen here: `if (size) { *size = entry->size; }` in `FindSndFileOffset`, inlined into `LoadSndFile` (25 to 0) and `LoadSndFileAsync` (23 to 2); `size != 0` and `!(size == NULL)` don't fold either.

- **An auto-inlined function becomes a `bl` when it is called from inside a `static inline` helper.**
  So a `bl` to a function that is inlined everywhere else in the caller is evidence for a helper around that call.
  Seen here: `ComputeSaveChecksum` is inlined in CreateCardSaveFile and VerifyAndRepairCardSaveFile, except for the call that builds the file header, which matched as a call inside `BuildCardFileHeader`.
  The `extern inline` `sqrtf` can stay a call too: `spin = HullPointSpinSpeed(jetSki, 4) + HullPointSpinSpeed(jetSki, 1);`, a `static inline` helper that returns `sqrtf(x * x + y * y + z * z)`, gave two `bl sqrtf__Ff` where the original inlines both roots (UpdateJetSkiAfterMove, measured, not kept).
- **A callee that the original calls through `bl` from a switch case, while it is inlined in its own sibling function, sits inside a `static inline` helper of that case.**
  Seen here: in MacHandleActive (musyx/synthmacros.c), wrapping the cases in helpers (`McmdScaleVolume` around `TranslateVolume`, `McmdSetPanning` around `DoPanningSetup`, `McmdEnvelope` around `DoEnvelopeCalculation`, `McmdGetVID` around `VarSet32`) turned the inlined bodies into the original's `bl`s, 707 wrong lines to 234 with the other helpers.
- **A `static` helper with a loop and a switch is inlined only with the `inline` keyword.**
  `-inline auto` expands the small ones on its own and leaves a `bl` for the others, so a call that the original expands but ours doesn't can be fixed by `static inline`, with no other change.
  Seen here: `InpSetMidiCtrl`'s four RPN handlers (`inpSetRPNHi`, `Lo`, `Dec`, `Inc`): without the keyword `Hi` expanded and `Dec` and `Inc` stayed `bl`, with it all four expand and the function goes from 566 wrong lines to 0.
- **A static helper with a loop that is `bl`'d in the original is still expanded at 16 statements, unless the call sits in another inlined helper.**
  Seen here: `ScanIDList` (while, if/else, inner while, 4 calls) is expanded by `-inline auto` when `SndPushGroup` and `SndPopGroup` call it directly (s_data.c).
  The MusyX SDK's `musyx.a` shows why the original has `bl`s: the calls sit in one-line `static` helpers (`InsertMacros`, `RemoveCurves`...), which are expanded at pass 0, and the `ScanIDList` call inside them is then left as a `bl` (see "A small function that stays a `bl`" above).
  Written like that, with no pragma and plain `static` pool lookups, the whole unit matches.
  An earlier `#pragma auto_inline off` with `static inline` lookups also matched every function but one: a working pragma is not evidence.
- **An inlined helper that reassigns its parameter can change the order of unrelated instructions before the call.**
  Seen here: in `SndPushGroup` the original emits `addi r0, gs@l` before `slwi r4, r6, 3` (the address of `gs[sp]`), ours the reverse, although the two stores come before the inlined `InsertSamples`.
  `samples = HwTransAddr(samples); if (DataInsertSDir(sdir, samples))` in the helper matched, where `if (DataInsertSDir(sdir, HwTransAddr(samples)))` left the 2 lines swapped (refs/pkmn-colosseum has the first spelling).
  Before that, a pointer local, `gs + sp`, a nested `if`, every declaration order, other compiler versions, `-lang c++` and other `-O`/`-inline` flags all left the 2 lines.
  `score_unit.py` once reported 0 for this function while `func_diff.py` and the DOL hash showed the swap: trust `func_diff.py` before linking.
  The reason is in `setup_inline_locals_and_arguments` (`CInline.c`): an argument with no side effects is substituted at each use of a parameter that the helper never assigns, but a parameter that it assigns gets a temp, set from the argument at the call.
  So an argument computed before a call inside the helper, where ours computes it after, points to a helper that assigns that parameter.
  Seen here: `nibble = (s16)(nibble << 12) >> shift;` in AdpDecodeNibble moved `data & 0xF` above the `bl AdpPredict` as in AdpDecodeStereo's original.
  An argument that reads memory gets a temp too, and the temps' assignments are chained last argument first (each one is put in front of the comma expression), so the last parameter's argument is evaluated first.
  Seen here: in AdpDecodeStereo's `AdpDecodeNibble(&hist[1], (s16)frame[1], frame[i + 4] >> 4, volume)` the data byte is loaded before the header (`--section "STATEMENTS BEFORE IR"` of `mwcc_explain.py`), which gave the original's r0/r3 order of the two loads.
  The same holds for the conversions of float arguments to `s32` parameters: SampleCourseLightMapAlphaAt with its parameters reused for the texel coordinates, `x = (CourseMapTexelsPerUnitX * (x + CourseMapOffsetX)) >> 12; x = MAX_ZERO(x); ...` (like `ScaleByWaveAmp` in wave.c), gave SampleCourseLightMapAlphaAtCameras the original's `fctiwz` order and registers (42 wrong lines to 14, frame only), where `u`, `v`, `tx`, `ty` locals did not; the function itself matches either way.

- **A value loaded before an `if` but used only inside it, in a block repeated many times, is an argument of an inline helper.**
  The argument is evaluated at the call, before the helper's test; a second call with the same argument keeps the base pointer (`lfsu f7, 0x20(r3)` in the first block, `lfs f7, 0x0(r3)` in the second).
  Seen here: `SetJointLength(&jetSki->riderJoints[JOINT_LEFT_ELBOW], &jetSki->riderJoints[JOINT_LEFT_SHOULDER], DIMS.unk20);` with `if (... != 0.0f) { t = len / sqrtf(...); ... }` in the helper, 13 calls in BuildFallenPose: 1368 wrong lines to 869, where the same body as a macro loaded the length inside the `if`, and a `len` local set once per pair loaded it once (1800).
- **A shift of a shift folded into one (`srawi rX, rU, 17` for `(u >> 14) >> 3`) where ours shifts twice is written in the helper, not passed in.**
  The front end folds `(u >> 14) >> 3` only when the tree is parsed whole; an argument `u >> 14` substituted for an inline's parameter `x` in `x >> 3` stays two shifts, and so does a local `x = u >> 14`.
  Seen here: a fixed-point `AudioVisualizerGetTexelFx(u, v)` with `(u >> 14) >> 3`, `(u >> 14) & 7` in its body (DrawTexturedSpan, 105 to 74), and `AudioVisualizerSetTexelFx(x, ...)` (DrawSpectrumBars, where the `& 7` reused the caller's `x >> 14`).
- **Inside an inline helper, a subexpression written twice can colour and schedule the floats where a local for it doesn't.**
  Seen here: `if (dx * dx + dy * dy + dz * dz != 0.0f) { t = len / sqrtf(dx * dx + dy * dy + dz * dz);` (CSE'd into one value) fixed the float registers of all 13 expansions in BuildFallenPose, 851 wrong lines to 696, where `f32 lenSq = ...;` swapped `f1`/`f2` in each; rewrite_search found it.
  In GetCubicBezier, `3.0f * t * (1.0f - t) * (1.0f - t)` and `3.0f * t * t * (1.0f - t)` instead of a `threeT` local fixed the order of the `fmuls` in the second and third expansions of UpdateCameraMode16 (64 wrong lines to 0); the standalone function and its other callers compile the same either way.
- **A branch arm that is only a `b`, where ours has `mr`/`fmr` before it, is a copy that coalesced: the variables are an inline helper's return value, parameters or locals.**
  Only temps coalesce ([copies-and-coalescing.md](copies-and-coalescing.md)), so named locals can't give the empty arm, and the arm stays because the branch was emitted before colouring.
  Seen here: the turbo meter's snaps (`return target;`, stored from the meter's own register) and the last `ABS(diff)` (negated in place) in `static s32 StepToward(s32 target, s32 cur, f32 speed)`, called as `Hud[player] = StepToward(JetSkis[player].turboMeter, Hud[player], 7.0f);` (DrawTurboMultiplayerHUD, 7 wrong lines to 0); with `(cur, target)` the arguments' addresses were computed in the other order.
  The head icon slides of UpdateHeadIconGridAnim need the step written as an if/else, since a ternary costs each expansion a slot (see "Ternaries" in [stack-frame.md](stack-frame.md)).
  DrawTurboMultiplayerHUD then has a frame 4 bytes short, which the ternary step filled; the user preferred one helper and a `PAD_STACK(4)` there to two helpers that differ only in that spelling.
- **A local in the wrong register that no declaration order fixes, where `mwcc_explain.py`'s creation order search says the original created it where it is assigned (numbered with the temps), can be a local of an inline helper**: an inline's locals are created at the call, after the caller's named locals.
  Seen here: the body of the `if` in UpdateAvgSpeedRingBuffer moved to `static inline void PushAvgSpeedSample(JetSki* jetSki, s32 playerId)` with its `idx` and `sample` locals (3 wrong lines to 0), where no order of the declarations did; an identity inline that only returns `writeIdx[playerId]` matched too, but says nothing.
- **A table lookup with the original's instructions but other registers for its address temps can be an inline that writes its result through pointers to the caller's locals.**
  The caller's locals keep 2-byte slots above the argument copies (their address is taken), with no load or store left, and the inline's pointer local keeps one below.
  Seen here: `GetStuntModeCourseEnv(&waves, &weather)` (fabricated, the shape of GetCourseSfxEnvIdsMaybe_8009b9e0's stunt branch, with `state`, `course` and `variant` locals and a dead `*waves` store) fixed every register of DrawStuntModeCourseSelect (32 masked wrong lines to 13, frame left) and DrawMultiplayerStuntModeCourseSelect (32 to 15), and matched DrawStuntModeCourseSelectWeatherFadeOut (12 to 0).
  The same lookup written in the caller, with a `state` or `difficulty` local, or as an inline that returns the weather, did not.
- **A global loaded inside a repeated block, after the work that comes before it, where an inline's argument is evaluated at the call: a macro.**
  Seen here: the radius `JETSKI_SPHERE_RADIUS + StartLinePoleRadius` is loaded after the `fdivs` in each pole block of CollideProbeWithBuoys; as an inline function's argument it was added before the `sqrtf` and each expansion cost stack slots (frame 0x58), as a macro argument it moved after the divide (frame 0x48, the original's is 0x38).
  The function matched with the pole code as a macro (marked `// fabricated` in wrCollision.c) and a `buoys = TrackBuoyArray` local, which builds the array's address before `NumBuoys` is loaded.
  An inline helper called from another inline helper is not inlined (`bl PushProbeHullPoints` in each pole block).
- **Loops at the end of a function whose counter and pointer are in each other's registers, with the rest matching, can be a `static` helper with its own counter.**
  Seen here: the code that frees a finished one-shot (`memset`, a search loop, a shift-down loop, `Num--`) as `static void FreeSoundInstance(SoundInstance* inst)` with its own `int j` matched (UpdatePositionalSounds, 38 wrong lines to 0), where reusing the caller's `j`, a new `k` local or other counter types did nothing; the file already has `static FindFreeSoundInstance` as its counterpart.
- **A search loop whose result is set to `NULL` only on the fall-through after the loop (`li rX, 0` after the last `blt`, skipped by the `break`) is a helper that returns from inside the loop and returns `NULL` after it.**
  Seen here: `stack = ReadStackFile(name);` with `return ReadFromAram(...)` in the loop and `return NULL;` after it (LoadSoundStateStack, 231 to 143 in `try_variants.py`), where `stack = NULL;` before the loop set it first.
- **A chain of `li rN, 1` flags tested one after the other is a `static inline BOOL` returning `a || b || c`.**
  Each `||` in the returned value gets its own flag, tested by the next one, and the same `&&` form gives `li rN, 0` flags.
  Seen here: IsRaceOverAnim in ProcessJetSkiInput_800948e0; the same expression written into a local before the `if` was computed too early and did not match.

- **Fields reloaded after a stack argument was stored, when the same fields were read just before, can be a small inline that returns the base pointer.**
  Seen here: `buoy = GetStartFinishBuoy();` instead of `buoy = &RacingLineLap1BuoyArray[StartFinishBuoyIndex];` in GetJetSkiStartMatrix fixed the reloaded `forwardDirXZ`, 54 wrong lines to 12.
  Found by the permuter (its candidates used an `inline_fn` there); `GetRacingLineBuoy(index)` with a parameter was worse (122).

- **A loop that recomputes a whole small function of this file in its body, with every global it reads hoisted above the loop, can be a call to that function, expanded by `-inline auto`.**
  Seen here: `Cameras[i].lightMapAlphaAtPos = SampleCourseLightMapAlphaAt(Cameras[i].camPos.x, Cameras[i].camPos.z);` took SampleCourseLightMapAlphaAtCameras from 73 wrong lines to 36, with no `bl`; the non-static callee is defined earlier in the file.
  The conversion order came from the callee reusing its parameters for the texel coordinates ("An inlined helper that reassigns its parameter" above), which matched it; the frame stays 0x18 short, filled with `PAD_STACK`.

- **Two blocks that look like calls of one inlined helper, where the original loads one block's arguments late (after the first `int`-to-`float` conversion's stack stores) and never reloads them: that block is written out, reading a global array by index.**
  Every argument that reads memory gets a temp at the call (`fn_00513910` in `CInline.c`), so an inline loads them all before its body and the scheduler hoists them; written out, each field is read where it is used, which gave the original's late loads.
  Read through a pointer local (`patch->minZ`), the second read is reloaded after the stores to the matrix; read as `WavePatchArray[PlayerWindowToRender].minZ`, the IR CSE keeps it across them.
  Seen here: UpdateWaterTexGenMatrices, the WavePatch block written out with `WavePatchArray[PlayerWindowToRender]` (36 wrong lines to 0, with `PAD_STACK(4)`), while the `CourseBounds` block stays the fabricated `SetXZTexMtx`.

- **Several calls of an inline with statements in one expression are expanded before the statement in reverse order, while a ternary on each result stays in the expression.**
  `expand_inline_calls` (`CInline.c`) inserts each call's body before the statement, so the last one collected comes first; a chain `f(a) | f(b) | ... | f(h)` expanded `h, g, ..., c, a, b`, and its selects and ORs came after all the bodies.
  When the original has each body followed at once by its select and keeps the results in registers until the ORs, each call is a statement of its own: `b1 = f(a) ? 2 : 0; b0 = f(b) ? 1 : 0; ... mask = b0 | b1 | ...;` gave the original's order of tests, selects and ORs (UpdateJetSkiGroundTracks; the count first went up, 696 masked wrong lines to 751, and came down to 229 with the fixes that followed).
- **An inlined body that reads its element's fields as `base + (idx * size + offset)` in each block, with no pointer to the element in a register, was passed an argument that reads no memory.**
  An argument that reads memory, like `&points[Table[1]]`, gets a temp at the call (`fn_00513910` in `CInline.c`), so the element's address is computed once and every field is read off it.
  A pointer to the index, read as `points[*idx]` in the body, is substituted at each use instead: the load of `Table[1]` and its `* size` are CSE'd across the body's blocks, and in the first block the caller's `points = jetSki->hullPoints` folds into the first load (`lwzx rX, rJetSki, (idx * 0x34 + 0xac)`).
  Seen here: `HullPointLeavesTrack(points, &GroundTrackHullPointIdxMaybe[1])` in UpdateJetSkiGroundTracks, 45 wrong lines with registers masked to 28 (the frame left).
  The eight bodies written out in the caller gave that shape too, but its flags started from three `li` in the first body, where an inline's fresh locals give the original's `li r0, 0; mr r4, r0; mr r5, r0`.
- **An inline's arguments are computed before its body.**
  So a value that the original reads after the helper's first calls can't be one of its arguments: wrMainMenu's 15 menu headers matched as `DrawMenuHeaderBar()` with the title drawn by each caller, but `DrawMenuHeader(title)` moved the five titles read from a table (`MenuModeTitleDescriptors[GameKind.kind]`) above the bar's draw calls.
- **A loop moved into an inline helper, with its counters as the helper's locals, gets other induction code.**
  wrMainMenu's stat bars, written out in four character select draws, set up their counters and pointers in other registers and order as a `static inline` helper, so the original wrote the loops out.
