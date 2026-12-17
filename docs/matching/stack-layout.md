# Stack layout

Where locals sit in the frame: how MWCC lays it out, declaration order, the objects at the bottom, conversion slots, and the gaps not explained yet.
[stack-frame.md](stack-frame.md) has the frame size, what to do with a frame difference and what reserves a slot (with [stack-frame-inlines.md](stack-frame-inlines.md) and [stack-frame-floats-loops.md](stack-frame-floats-loops.md)).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

- [How MWCC lays out the frame](#how-mwcc-lays-out-the-frame)
- [Declaration order](#declaration-order)
- [Parameters and argument copies](#parameters-and-argument-copies)
- [Objects at the bottom: inline temps](#objects-at-the-bottom-inline-temps)
- [Conversion slots](#conversion-slots)
- [Locals that the DWARF lists](#locals-that-the-dwarf-lists)
- [Padding and unexplained gaps](#padding-and-unexplained-gaps)

## How MWCC lays out the frame

From `StackFrameEABI.c`, `CodeGen.c` and `CInline.c` in refs/mwcc, checked there; `mwcc_explain.py <unit> <fn>` prints our frame slot by slot with these labels.

- **Slots are handed out from the bottom up**: `StackFrameEABI_AllocateObjectSlot` aligns the running size and adds the object's size, and `allocate_registers_and_local_slots` (`CodeGen.c`) walks the `locals` list, to which each new object is prepended, so the newest object gets the lowest slot.
- **So from the bottom of the frame**:
  1. the parameters, which always get a slot, used or not (`CodeGen_AllocateArgumentSlots`);
  2. the IR's objects: loop unrolling temps, then the IR lowering temps of value inlines (a ternary copied into a local leaves the local's slot instead, with the named locals);
  3. the temps and locals of inline expansions, later expansions lower, and nested ones under all the outer ones; an inline's locals are created at the call in reverse declaration order, so the first one declared in the inline ends up lowest;
  4. the second live ranges of struct locals;
  5. block-scope locals;
  6. the function's own locals, the first declared highest.

  Above all of them come the spill slots (by ascending virtual register, round by round), the strength reduction temps and the conversion temps.
- **What a dead word's place tells**: one between two named locals is a named local, one between inline slots is an inline's object, one under every inline slot is an IR temp or a nested inline's.
  Seen here: UpdateJetSkiNozzleJet's 14 dead words under its last declared local, where an inline's temps would also fit, were three `Vec`s (9 words) and five of their members, locals of an inline helper.
- **Alignment** (`StackFrameEABI_GetTypeAlignment`): an integer by its size, a `float` 4, a `double` 8, a struct by its members but at least 4.
  So `Mtx` and `Vec` are 4-aligned, not 8, and a local 4 bytes off from the original is a missing or extra object, not alignment.
  The locals' total is rounded to 8 (`StackFrameEABI_FinalizeLayout`).
- **Conversion temps** (`CodeGen_AllocateTemporaryObject`): every conversion takes the newest free 8-byte temp, or makes a new one, and the temps are freed only at a label or a `goto`, not after each statement.
  The newest temp gets the lowest slot, so within a block the slots of earlier blocks are reused from the bottom up, then new ones go below them.
- **Spilled named locals go up the frame by ascending virtual register**, which is the reverse of their declaration order (see [register-allocation.md](register-allocation.md)), and above the slots of locals that propagation emptied; the compiler's own spill temps go above them.
  So spilled scalars (`s16` counters reloaded with `lha`) sit above every other local whatever their declaration position: moving seven `s16` declarations after the `Vec`s changed nothing (UpdateJetSkiSprayParticles).
  Seen here: the original's `x, pointsX, frameX` from low to high gave the declaration order `frameX, labelX, pointsX, x` (DrawChampionshipDayWeatherTableFadeIn, 68 masked wrong lines to 42).
- **Padding inside a loop or inner block goes below the conversion slots**, where function-level `PAD_STACK` does not (RewardStateInit).
- **Compare local offsets from the top of the frame**, not from `r1`: a frame 8 bytes bigger moves every `r1` offset.

## Declaration order

- **The first local declared gets the highest stack address**, so declare stack objects in the reverse order of their offsets (DrawMenuJetSki's eight `Vec`, `GXColor` and array locals, 45 to 0).
  Declaration order moves registers too: see "Declaration order" in [register-allocation.md](register-allocation.md).
- **Locals that live in registers still move a stack array when declared before it.**
  Seen here: `char str[9]` sat at 0x1C instead of the original's 0x18 with `s32 minutes, seconds, ms;` declared after it, and at 0x18 with them declared before it, though all three stay in registers (FormatAndDrawRaceTime, 26 to 0).
  Either direction can be right: UpdateCameraMode17 matched with its `f32` locals before its `Vec`s and `Mtx`, UpdateCameraMode0 to 12 with the `Vec`s and `Mtx` first.
- **Block-scope locals moved to the top of the function, declared before a `GXTexObj`, moved it 4 bytes down and fixed the registers of the loop.**
  Seen here: `s16 dx; s16 dy; u8* tex; u8* buf;` declared in the inner loop's block put `texObj` 4 bytes too high; declared at the top before `texObj` (and assigned in the loop), both functions matched (SaveOrRestoreStrongwaterKeepLightMapPatch 2 wrong lines to 0, ApplyStrongwaterKeepLightMapPatch 70 to 0).
- **A `GXTexObj` at the bottom of the frame (`0x8`) where ours is above a `PAD_STACK`: declare it in the block that uses it.**
  Seen here: `GXTexObj texObj;` inside `if (waveAmpPaths[CourseId] != NULL) { ... }`, with `PAD_STACK(16)` still at the top, moved it from `0x18` to `0x8` (InitOceanWaves).
- **A free word right below an `Mtx` in ours, with the `Mtx` 4 bytes lower than the original's, can be a scalar that MWCC gives a slot without ever using it: declare it above the `Mtx`.**
  Seen here: `f32 len` (assigned from several `sqrtf` and read in registers) declared between `Vec side` and the padding above `Mtx rot` moved `rot` from 0x28 to the original's 0x24 (UpdateGhostAnimal); a sweep that moved each scalar local in front of the `Mtx` found it.
- **A 4-byte gap between two stack objects in the original, where ours has a 4-byte object of its own below the lowest one, is scalar locals declared between those two objects.**
  Seen here: six `s16` locals (set from float-to-int conversions and clamps, all in registers) declared between `Mtx44 proj` and `GXColor color` put the gap where the original has it and every `r1` offset right (DrawFreeRoamMap, part of 156 wrong lines to 88).
  The object can be a block-scope local: `f32 dist = sqrtf(...)` kept a slot below the `s16` arrays, and declared at the top between `Mtx m` and the arrays, with the block's other locals, it filled the original's gap (PrepareRedYellowBuoyArrows, part of 128 wrong lines to 0).
  The same move did nothing for DrawFreeRoamCompass's `PAD_STACK(4)`.
- **Which locals keep a slot** is in "Locals that keep a slot" in [stack-frame.md](stack-frame.md): a constant local folded at every use, a local assigned once and read once in its block, a local never read.
  Seen here: `f32 timeLeft = ms / 1000.0f;` read once by the `if` moved `str` from 0xC to the original's 0x10 (DrawStuntTimeCountdownHUD, 10 wrong lines to 0).
  Seen here: ClassifyRacerBehindDistance's first `acosf` result, overwritten before any read, took its own local (`angleToSelf`), and with `forward` declared before `toOther` the 8 missing bytes were filled (25 to 0).
  Seen here: UpdateJetSkiSprayParticles' original has holes under `corners`, `v` and `right`; `scaleX = halfW / -z;` and `scaleY = halfH / z;`, each read once in its block, declared between those objects filled two of them with no change to the code.
  A local assigned twice in a row (`x = ...; x = x * projXX + z * projXZ;`) keeps no slot: it is read twice after its first assignment, so nothing is propagated, and the second value is a later web that stays in a register.
  8 unexplained bytes between a `GXColor` and its argument copy were `f32 u = 1.0f; f32 v = 1.0f;` declared after the color and used as `offsetX + u`; they also fixed two `fadds` operand orders (DrawSpriteUntintedCenteredX and five siblings; the siblings that assign `u = 1.0f` in both branches of an `if` keep them in callee-saved FPRs instead).

## Parameters and argument copies

- **A value spilled to the lowest local slot (`0x8(r1)`), with nothing at the slots above it, can be a parameter whose address is taken**: every parameter gets a slot before any local does.
  Seen here: `Music.audioStatus = *(MusicStreamStatus*)&result;` stores `result` at `0x8` like the original, where a local `MusicStreamStatus status; status.word = result;` went to `0x10` (OnMusicStreamStatusFetched).
- **A struct argument's copy just above its source local (a `GXColor` passed by value), where ours has it below, can mean that the local and the call were in an inline**, whose locals go below the function's own.
  Seen here: wrMainMenu's `CopyMovieFrame`, with `GXColor white` declared inside and the whole `if (MenuFadeInOutVar > 128) { ... DrawTHPMovie(white); ... }` block, puts the copy above `white` in the course select screens like the original (DrawMultiplayerCourseSelect, 17 wrong lines to 13, frame-only).
- **A store just past the top of the frame is a buffer overrun in the original, not a bigger frame.**
  Seen here: DrawHudTotalTime has a 0x18 frame, its string at 0x10(r1), and writes the NUL at 0x18(r1), so the buffer is `char str[8]` with `str[8] = '\0';`.
- **A manually aligned stack buffer** is `u8 raw[0x20 + 0x1F]; u8* buf = (u8*)OSRoundUp32B(raw);`: `addi r0, r1, 0x2f; clrrwi r, r0, 5`.
  `ATTRIBUTE_ALIGN(32)` on a local is ignored and `__declspec(align)` is rejected (OnTHPMovieHeaderLoaded).

## Objects at the bottom: inline temps

What each expansion reserves is in [stack-frame-inlines.md](stack-frame-inlines.md); this section is about where it goes.

- **Unexplained bytes below an inline's struct local are a struct local declared before it in the inline, whose fields are all folded away: it keeps its slot with no code.**
  A scalar local of an inline keeps a slot only when the inline's code names it and no code is left (see "What an expansion reserves" in [stack-frame-inlines.md](stack-frame-inlines.md)); a constant local stored to a field does keep one, as in a plain function.
  Seen here: `struct { s16 x, y, w, h; } rect;` declared before `white` in `CopyMovieFrame`, with `rect.x = 0;`...`rect.h = 279;` and `GXSetTexCopySrc(rect.x, rect.y, rect.w, rect.h)`, put the 8 bytes under `white` that every caller has, and seven callers matched, three without their `PAD_STACK` and four with it 8 bytes smaller (DrawTimeAttackCourseSelect and six others).
  A dead `GXColor black; black.r = 0;` before `white` matched too, and the same rect with an initializer, or declared inside the `if`, changed the code.
- **The bottom of the frame, below every struct argument copy, holds the objects that MWCC makes after parsing: an inline's temps, then the second live ranges of struct locals.**
  An inline's temps sit under the argument copies of calls that come after it in the source too, and a block-scope declaration doesn't move a local there.
  Seen here: DrawNewRecordScreen's original has a `GXColor` at `0x8`, under its three `GXSetTevColor` copies and an inline temp; it was one `iconColor` for the loop rows and the best-lap row, and MWCC gave the second use its own object.
  Its inline temp, from `GetRecordWeatherType(&record)` (fabricated), sat under the copies though the lap row's `GXSetTevColor` comes after it (322 wrong lines to 0, with `u8 _[4]` pads for two gaps between the locals).
  InitCourseMenu's 8 bytes under its two `GXColor` copies were `track = CharacterMusicTrack(JetSkis[0].character);`, a fabricated `static inline s32 CharacterMusicTrack(s32 character)` with an `s32 track` local that it returns (12 masked wrong lines to 0).
- **So unexplained bytes under a function's arrays point to an inline, and bytes above its block-scope arrays to the function's own locals.**
  Seen here: RecordsDrawStuntScores had 0x24 bytes under its `str` and `glyphs` buffers; the weather lookup of each of its three `switch` cases as `RecordsWeatherType(&StuntRecordsNormal[...][i])`, a fabricated inline with a named `s16` result, gave 12 bytes per call (61 masked wrong lines to 0).
  MainMenuSubmenuDraw had 0x10 bytes above its block-scope `s16 ghostX[3]`; `s32 r, g, b;` at the top, each assigned once and read once in `color1 = (r << 24) | (g << 16) | (b << 8) | 0xFF;` as elsewhere in the file, kept a slot each (81 to 0).
- **The inline `sqrtf` temps (its `volatile` result) 4 bytes lower than the original's, with ours having a free word above them, or unused bytes under them that no pad can move: an inline expanded after the last `sqrtf`.**
  Declared locals of any scope, `PAD_STACK` included, sit above all the inline temps, so only another inline's object can go below them; `PAD_STACK` in an inline's own body costs nothing, and `PAD_STACK_INLINED` keeps the slot.
  Seen here: `force = MinF(force, forceCap);` (a fabricated `a > b ? b : a` helper) in ApplyHullBuoyancy's last branch put the four `sqrtf` slots at the original's offsets and replaced `PAD_STACK(4)` (8 masked wrong lines to 0).
  A struct local of such an inline keeps its slot even when it lives in registers: ApplyForcesAndStepJetSkiPhysics's low-speed yaw block as `static inline void ApplyLowSpeedYaw(JetSki*)` with a `Vec f` force (fabricated) put 12 bytes under its four `sqrtf` slots (18 masked wrong lines to 6, every `r1` offset right).
  The parameter types decide how many bytes the helper makes: DrawSprites' `SpriteGrowFactor(depths[i], dist2)` (fabricated) put 12 bytes under its `sqrtf` slot with a `u16 depth` parameter converted in the body, and 8 with an `f32 depth`.
- **The result temp of an inline that returns an expression (an "IR lowering temp" in `mwcc_explain.py`) goes under the `sqrtf` slots even when the inline is expanded before the `sqrtf`**, since the IR makes it after all inlining ("Return values" in [stack-frame-inlines.md](stack-frame-inlines.md)).
  Seen here: in WavePatchInit, five calls of a one-line allocation inline `WaveAlloc(count, size)` near the top and `InvSqrtf(x)` (`return 1.0f / sqrtf(x);`) at the end made six slots under `sqrtf`'s (32 masked wrong lines to 0, with a `u8 _[8]` above the array).
  The other way round: a `sqrtf` slot 4 bytes higher than the original's, under such a result temp, can be a named local read once instead of the inline: `lastFrame = RIDER_ANIM_LAST_FRAME(...); fade = (f32)(lastFrame - jetSki->animFrame) / 10.0f;` (UpdateRiderJointSpringsMaybe).
- **Unused slots under every inline temp, where the inline temps above them line up with the original's, can be the temps of an inline nested in another one**, which are made after those of every call at the outer level.
  A nested inline's parameter gets an object when its argument is a local of the outer inline (a parameter of the outer one is substituted), and copy propagation then empties it, so it keeps a slot; the same argument written as an expression keeps the parameter in a register.
  Seen here: SolveKneesMaybe has 6 unused words under its two legs' `AbsF` and `sqrtf` slots; `PoseKneeOffset(&hint, jetSki, thigh, shin, foot)`, with `Vec* hip`, `knee` and `ankle` locals passed to `KneeOffset(out, hip, knee, ankle)`, put them there (both fabricated, 47 masked wrong lines to 33).
  The same goes for used temps: FFTStereo's two struct swap temps sit under the objects of `FFTButterfly`, an inline called later in the function; `FFTSwapStereo(data, table, i)` calling `FFTSwap(data, table, i, 0)` and `(..., 1)`, each with a `FFTComplex temp`, put them there, newest lowest, where the swaps written out or as one level of inline put them above (both fabricated, frame and structure 4 wrong lines to 0).

## Conversion slots

- **The conversion slots (int-to-float and float-to-int) tell the order of statements that the scheduler mixed.**
  Slots go down the frame in source order, so read which value each `stfd` stores and order the statements to match.
  Seen here: `f32 cosX = COS(rotX); f32 cosY = ...; f32 cosZ = ...;` after the three sines matched, where `cosY, cosZ, cosX` gave the X slot below Z and other registers (MakeTRMtx, 54 wrong lines to 0).
  Seen here: `fbWidth` and `efbHeight` are each converted twice in WavePatch_ComputeRefractionTexCoordsAndTangents, and which slot each conversion got showed that `offsetY` is computed before `offsetX` (534 masked wrong lines to 482).
- **A local's conversions in the statement that reads it, where the original has them at its assignment: a single-use local that the IR propagated into its read.**
  Propagation needs exactly one read of the variable in the block after the assignment ([compiler-facts.md](compiler-facts.md)), so a variable that is reused keeps its own statement and its conversions there.
  Seen here: `x0 = patch->gridCenterX - ...; x0 = ((s32)(px - x0) >> 6) - 8;` converted both grid origins before both cells like the original, where an `originX` local for the origin was folded into the `x0` statement (DrawJetSkiShadow, 50 masked wrong lines to 6).

## Locals that the DWARF lists

MusyX's debug library `musyxD.a` lists every local of each function (see [headers-and-sdk.md](headers-and-sdk.md)).

- **A local the DWARF lists, but the helper doesn't need, can move an inlined helper's stack objects.**
  Seen here: mcmdAddAgeCounter's `s16 step;` (`step = cstep->para[0] >> 16;` then `age = (svoice->age >> 15) + step;`) moved `mcmdSetADSRFromCtrl`'s inlined `ADSR_INFO` in macHandleActive from 0x54 to the original's 0x58 (7 wrong lines to 4).
  The other differences between our helpers' locals and the DWARF changed nothing in the game, but musyxD.a's debug copy needed each of them.
- **An unused local that the DWARF doesn't list is suspect, even when nothing reads it**: count the DWARF's locals of each name against ours.
  Seen here: removing an unused `u32 voiceid;` took macHandleActive's spill slots to the original's offsets (4 lines to 0).
  Seen here: salBuildCommandList's frame was 0xd0 to the original's 0xc8; the DWARF lists 4 `u8 i` (one per sample-format case) and we had a fifth, unused, in the enclosing block, and removing it took the function from 81 wrong lines to 0.

## Padding and unexplained gaps

How to write unknown padding (`PAD_STACK`, `u8 _[n]`) is in "What to do with a frame difference" in [stack-frame.md](stack-frame.md).

- **A 4-byte hole right under the first 8-byte conversion temp can be its alignment, not an object.**
  The temps go above the locals, each 8-aligned, so locals that end at 4 mod 8 leave a free word under them.
  Seen here: the course selects' free word between CopyMovieFrame's argument copy and the conversion temp was the alignment under the temp; the objects missing were all under `white` (DrawStuntModeCourseSelect).
- **Every stack object 4 bytes higher than ours, with ours having an alignment gap below the conversion slots that the original doesn't, is a 4-byte slot at the bottom: look for a ternary assigned to a fresh local** (see "Ternaries" in [stack-frame.md](stack-frame.md)).
  Seen here: the clamp of UpdateBuoys as `f32 clamped = depth > 30.0f ? 30.0f : depth;` in its block moved `a`, `b` and `up` to the original's offsets (12 wrong lines to 0).
- **A `u8 _[n]` pad is placed 4-aligned, so it can't stand for a 2-byte object at an address that is 2 mod 4**: an `s16` there fits.
  Seen here: UpdateRaceSfx's original has a 2-byte object between its `f32` arrays and an `s16` at 0x24; `u8 _[10]` pushed the arrays 4 bytes up, and `u8 _[8]; s16 _pad2;` matched every `r1` offset (the function matches now with `s16` locals there, but what the 8 bytes are is unknown).
- **Unused bytes on both sides of a stack object can be two pads: one declared before it and one after.**
  Count the bytes above it and below it apart before you size a pad: one pad of the total goes on one side only.
  Seen here: DrawMultiplayerHUDs' original has `m` at 0xC, with 0x40 unused bytes above it and 4 below; an unused `Mtx44 proj;` declared first with `PAD_STACK(4)` after the declarations matched (2 masked wrong lines to 0).
- **Unexplained frame space above `volatile` flags fits flags declared in an inner block, with the padding at function level.**
  Seen here: two `volatile s8` flags at 0x10/0x11 with 16 free bytes above them, declared in the `else` block of the function's one `if`/`else`, with `PAD_STACK(16)` at the top, matched (RiderUpdateRewardCeremony, 6 wrong lines to 0); the 16 bytes themselves are still unexplained.

Gaps that are still unexplained, with the pad that matches:

- **4 bytes at the low end of the frame, all locals 4 bytes higher than ours**: `PAD_STACK(4)` after the declarations (DrawJetSkiSprayParticles, UpdateFreeRoamMapIconRotation, DrawFreeRoamCompass, DrawJetSkiGroundTracks, and 9 functions of wrRiderCpu.c that are 8 bytes short).
  `Vec`/`Mtx` locals are not the cause, since the rider state machines have the same gap without them; an inline helper with an `f32` parameter also filled the gap in RiderUpdateNormalCpu, so the 4 bytes may be an inline's temp.
  In RiderUpdateFallenCpu the frame size was already right but its `volatile s8` sat 4 bytes low: `PAD_STACK(4)` matched, `PAD_STACK(8)` and `u8 _[4];` as the first local did not.
- **8 bytes right below the float-to-int slots**: `u8 _[8];` as the first local (UpdateCameraImpactWobble, UpdateCameraFollowJetSki), where `PAD_STACK` at the low end did not.
  In UpdateTutorialMenu they were two `f32` locals that live in registers: `blend = TutorialHighlightBlend; invBlend = 1.0f - blend;` before three `A.r * invBlend + B.r * blend` lines (45 wrong lines to 0), so try such locals first.
- **16 or 24 bytes between a `char` array and the float-to-int slots above it**: `u8 _[n];` as the first local (DrawClassificationRaceTime 16, DrawLapSplitDiff 24; DrawHudLapTime, with the same code inside one more `if`, has no gap).
  The same placeholder first fitted 8 bytes above the matrices of DrawWrongWayArrow and DrawStartLights.
- **Float-to-int slots 0x10 higher than ours, above an inline's `volatile` slot**: `PAD_STACK(16)` after the declarations (FindRacingLineBuoyIndexAheadOfPlayer, an inlined 4-step `sqrt`, 22 masked wrong lines to 0).
  UpdatePassiveTurboRecharge, in the same file, has its one conversion slot 8 bytes higher than ours.
