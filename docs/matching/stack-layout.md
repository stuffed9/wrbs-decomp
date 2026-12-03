# Stack layout

Where locals sit in the frame: declaration order, conversion slots, where padding goes, and the gaps not explained yet.
Split from [stack-frame.md](stack-frame.md), which has the frame arithmetic, what to do with a frame difference and what reserves a slot (with [stack-frame-inlines.md](stack-frame-inlines.md) and [stack-frame-floats-loops.md](stack-frame-floats-loops.md)).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

Where locals go:

- **The first local declared gets the highest stack address**, so declare stack objects in the reverse order of their offsets (DrawMenuJetSki's eight `Vec`, `GXColor` and array locals, 45 to 0).
  Declaration order moves registers too: see "Declaration order" in [register-allocation.md](register-allocation.md).
- One 4-byte local takes a frame with r31 saved from 0x10 to 0x18 (wrReset).
- **Locals that live in registers still move a stack array when declared before it.**
  Seen here: `char str[9]` sat at 0x1C instead of the original's 0x18 with `s32 minutes, seconds, ms;` declared after it, and at 0x18 with them declared before it, though all three stay in registers (FormatAndDrawRaceTime, 26 to 0).
  Either direction can be right: UpdateCameraMode17 matched with its `f32` locals before its `Vec`s and `Mtx`, UpdateCameraMode0 to 12 with the `Vec`s and `Mtx` first.
- **Block-scope locals moved to the top of the function, declared before a `GXTexObj`, moved it 4 bytes down and fixed the registers of the loop.**
  Seen here: `s16 dx; s16 dy; u8* tex; u8* buf;` declared in the inner loop's block put `texObj` 4 bytes too high; declared at the top before `texObj` (and assigned in the loop), both functions matched (SaveOrRestoreStrongwaterKeepOverlayTexPatch 2 wrong lines to 0, ApplyStrongwaterKeepOverlayTexPatch 70 to 0).
- **A free word right below an `Mtx` in ours, with the `Mtx` 4 bytes lower than the original's, can be a scalar that MWCC gives a slot without ever using it: declare it above the `Mtx`.**
  Seen here: `f32 len` (assigned from several `sqrtf` and read in registers) declared between `Vec side` and the padding above `Mtx rot` moved `rot` from 0x28 to the original's 0x24 (UpdateGhostAnimal); a sweep that moved each scalar local in front of the `Mtx` found it.
- **A 4-byte gap between two stack objects in the original, where ours has a 4-byte object of its own below the lowest one, is scalar locals declared between those two objects.**
  Seen here: six `s16` locals (set from float-to-int conversions and clamps, all in registers) declared between `Mtx44 proj` and `GXColor color` put the gap where the original has it and every `r1` offset right (DrawFreeRoamMap, part of 156 wrong lines to 88).
  Declared below the last `Mtx`, our extra object sat under it; moving `mapTex` or an `f32` local there changed nothing.
  The same move did nothing for DrawFreeRoamCompass's `PAD_STACK(4)`.
  The object can be a block-scope local: `f32 dist = sqrtf(...)` (the inline `sqrtf`'s result) kept a slot below the `s16` arrays, and declared at the top between `Mtx m` and the arrays, with the block's other locals, it filled the original's gap (PrepareRedYellowBuoyArrows, part of 128 wrong lines to 0).
- **A `GXTexObj` at the bottom of the frame (`0x8`) where ours is above a `PAD_STACK`: declare it in the block that uses it.**
  Seen here: `GXTexObj texObj;` inside `if (waveAmpPaths[CourseId] != NULL) { ... }`, with `PAD_STACK(16)` still at the top, moved it from `0x18` to `0x8` (InitOceanWaves).
  Declared at the top but after `texObj`, ApplyStrongwaterKeepOverlayTexPatch scored 6.
- **A value spilled to the lowest local slot (`0x8(r1)`), with nothing at the slots above it, can be a parameter whose address is taken**: every parameter gets a slot before any local does (`CodeGen.c` in refs/mwcc), used or not.
  Seen here: `Music.audioStatus = *(MusicStreamStatus*)&result;` stores `result` at `0x8` like the original, where a local `MusicStreamStatus status; status.word = result;` went to `0x10`, above the slots of `result` and `block` (OnMusicStreamStatusFetched).
- **A store just past the top of the frame is a buffer overrun in the original, not a bigger frame.**
  Seen here: DrawHudTotalTime has a 0x18 frame, its string at 0x10(r1), and writes the NUL at 0x18(r1), so the buffer is `char str[8]` with `str[8] = '\0';`.
- The locals of an inline expansion are below the function's own, in reverse declaration order (SMS).
  So a struct argument's copy just above its source local (a `GXColor` passed by value), where ours has it below, can mean that the local and the call were in an inline.
  Seen here: wrMainMenu's `CopyMovieFrame`, with `GXColor white` declared inside and the whole `if (MenuFadeInOutVar > 128) { ... DrawTHPMovie(white); ... }` block, puts the copy above `white` in the course select screens like the original, and in DrawMultiplayerCourseSelect it also moved the load of `white` after `MenuFadeInOutVar` like the original (17 wrong lines to 13, frame-only).
- **Unexplained bytes below an inline's struct local are a struct local declared before it in the inline, whose fields are all folded away: it keeps its slot with no code.**
  `refs/mwcc` prepends each new local to the `locals` list and lays the list out from the bottom, so the newest object is the lowest; an inline's locals are created at the call in reverse declaration order, so the first one declared in the inline ends up lowest.
  A scalar local of an inline keeps a slot only when the inline's code names it and no code is left: constants assigned to `u16`/`s32` locals and then read, before or after the struct, and constant parameters of a nested inline, all left the frame as it was, but a local that is only written keeps one (see "What an expansion reserves" in [stack-frame-inlines.md](stack-frame-inlines.md)).
  A constant local stored to a field does keep one, as in a plain function: a test inline of DrawCharacterSelect's arrow, expanded after `CopyMovieFrame`, with `u32 color = 0xFFC800FF;` stored to `color1`, put 4 bytes under `white` (measured, not kept).
  Seen here: `struct { s16 x, y, w, h; } rect;` declared before `white` in `CopyMovieFrame`, with `rect.x = 0;`...`rect.h = 279;` and `GXSetTexCopySrc(rect.x, rect.y, rect.w, rect.h)`, put the 8 bytes under `white` that every caller has, and seven callers matched, three without their `PAD_STACK` and four with it 8 bytes smaller (DrawTimeAttackCourseSelect and six others).
  A dead `GXColor black; black.r = 0;` before `white` matched too, and the same rect with an initializer, or declared inside the `if`, changed the code.
- **The bottom of the frame, below every struct argument copy, holds the objects that MWCC makes after parsing: an inline's temps, then the second live ranges of struct locals.**
  An inline's temps sit under the argument copies of calls that come after it in the source too, and a block-scope declaration doesn't move a local there: `GXColor lapIconColor;` inside the lap block stayed with the function's locals.
  Seen here: DrawNewRecordScreen's original has a `GXColor` at `0x8`, under its three `GXSetTevColor` copies and an inline temp; it was one `iconColor` for the loop rows and the best-lap row, and MWCC gave the second use its own object (a separate `lapIconColor` sat above the copies).
  The inline temp, from `GetRecordWeatherType(&record)` (fabricated, the one helper form tried that made 4 bytes), sat under the copies though the lap row's `GXSetTevColor` comes after it (322 wrong lines to 0, with `u8 _[4]` pads for two gaps between the locals).
  In a small test, `static inline s16 f(s16 v)` called with `r.c` made 4 bytes when its result went straight into a call and 8 when assigned in an `if`/`else`; a pointer parameter made 4.
  Seen here: InitCourseMenu's 8 bytes under its two `GXColor` copies were `track = CharacterMusicTrack(JetSkis[0].character);`, a fabricated `static inline s32 CharacterMusicTrack(s32 character)` with an `s32 track` local that it returns (12 masked wrong lines to 3, then 0 with the note on coalescing in [register-allocation.md](register-allocation.md)).
  The same helper with no parameter, or written as a ternary or an `if`/`else`, or the music call itself as an inline (`PlayLoopingMusic(track)`), left the frame as it was or changed the code.
  So unexplained bytes under a function's arrays point to an inline, and bytes above its block-scope arrays to the function's own locals.
  Seen here: RecordsDrawStuntScores had 0x24 bytes under its `str` and `glyphs` buffers; the weather lookup of each of its three `switch` cases as `RecordsWeatherType(&StuntRecordsNormal[...][i])`, a fabricated inline with a named `s16` result, gave 12 bytes per call (61 masked wrong lines to 0), and its sibling RecordsDrawTimeAttack's six calls replaced two of the three unused locals that stood in for its frame.
  MainMenuSubmenuDraw had 0x10 bytes above its block-scope `s16 ghostX[3]`, where the pulse color as an inline put its temps below the arrays; `s32 r, g, b;` at the top, each assigned once and read once in `color1 = (r << 24) | (g << 16) | (b << 8) | 0xFF;` as elsewhere in the file, kept a slot each (81 to 0).
- **Unused bytes under the inline `sqrtf` slots (its `volatile` results), that no pad above them can move, are a struct local of an inline expanded after the last `sqrtf`**: the struct keeps its slot even when it lives in registers.
  Seen here: ApplyForcesAndStepJetSkiPhysics has 12 unused bytes under its four `sqrtf` slots; the low-speed yaw block as `static inline void ApplyLowSpeedYaw(JetSki*)` with a `Vec f` force (fabricated) put them there in place of a `u8 _[12]` above the slots (18 masked wrong lines to 6, every `r1` offset right).
  The same helper with `f32` locals, or on another block after it, changed the registers: try each block between the last `sqrtf` and the end.
- **A `u8 _[n]` pad is placed 4-aligned, so it can't stand for a 2-byte object at an address that is 2 mod 4**: an `s16` there fits.
  Seen here: UpdateRaceSfx's original has a 2-byte object between its `f32` arrays and an `s16` at 0x24; `u8 _[10]` pushed the arrays 4 bytes up, and `u8 _[8]; s16 _pad2;` matched every `r1` offset (not solved what the object is, see its `TODO`).
- **`Mtx` and `Vec` are not 8-aligned**: `StackFrameEABI_GetTypeAlignment` gives them 4, so a local sitting 4 bytes off from the original is a missing or extra object, not alignment.
  `refs/mwcc` allocates the `locals` list from the bottom up, then the temporaries, and rounds the total to 8.
- **The conversion slots (int-to-float and float-to-int) tell the order of statements that the scheduler mixed.**
  Slots go down the frame in source order, so read which value each `stfd` stores and order the statements to match.
  Seen here: `f32 cosX = COS(rotX); f32 cosY = ...; f32 cosZ = ...;` after the three sines matched, where `cosY, cosZ, cosX` gave the X slot below Z and other registers (MakeTRMtx, 54 wrong lines to 0).
  Seen here: `fbWidth` and `efbHeight` are each converted twice in WavePatch_ComputeRefractionTexCoordsAndTangents, and which slot each conversion got showed that `offsetY` is computed before `offsetX`; the swap took 534 masked wrong lines to 482.
  Moving `scaleY` and `offsetY` before `nearW` (vertical terms first, then horizontal) then lined up the other conversion slots too.
  A struct or array local reserves its slot even when it lives in registers.
  A constant local that MWCC folds at every use keeps its slot.
  So does a local assigned once and read once in the same block, which MWCC folds into its use.
  So does a local whose value is never read: a value computed and then overwritten may have had a local of its own.
  Seen here: `f32 timeLeft = ms / 1000.0f;` read once by the `if` moved `str` from 0xC to the original's 0x10 (DrawStuntTimeCountdownHUD, 10 wrong lines to 0).
  Seen here: ClassifyRacerBehindDistance's first `acosf` result, overwritten before any read, took its own local (`angleToSelf`), and with `forward` declared before `toOther` the 8 missing bytes were filled (25 to 0).
  Seen here: UpdateJetSkiSprayParticles' original has holes under `corners`, `v` and `right`; `scaleX = halfW / -z;` and `scaleY = halfH / z;`, each read once in its block, declared between those objects filled two of them with no change to the code, `PAD_STACK(4)` filled the lowest, and every object above them moved to the original's offsets.
  A local assigned twice in a row (`x = ...; x = x * projXX + z * projXZ;`) keeps no slot: it is read twice after its first assignment, so nothing is propagated, and the second value is a later web that stays in a register.
  Spilled scalars (`s16` counters reloaded with `lha`) are laid out above all those locals whatever their declaration position: moving the seven `s16` declarations after the `Vec`s changed nothing (same function).
  Among themselves, spilled named locals go up the frame by ascending virtual register, which is the reverse of their declaration order, and above the slots of locals that propagation emptied; the compiler's own spill temps go above them.
  Seen here: the original's `x, pointsX, frameX` from low to high gave the declaration order `frameX, labelX, pointsX, x` (DrawChampionshipDayWeatherTableFadeIn, with a propagated `step` local for the unused slot below `x`: 68 masked wrong lines to 42).
- **How the conversion slots are handed out** (`CodeGen_AllocateTemporaryObject` in `CodeGen.c`): every conversion takes the newest free 8-byte temp, or makes a new one, and the temps are freed only at a label or a `goto`, not after each statement.
  The newest temp gets the lowest slot, so within a block the slots of earlier blocks are reused from the bottom up, then new ones go below them.
- **A local's conversions in the statement that reads it, where the original has them at its assignment: a single-use local that the IR propagated into its read.**
  Propagation needs exactly one read of the variable in the block after the assignment (compiler-facts.md), so a variable that is reused keeps its own statement and its conversions there.
  Seen here: `x0 = patch->gridCenterX - ...; x0 = ((s32)(px - x0) >> 6) - 8;` converted both grid origins before both cells like the original, where an `originX` local for the origin was folded into the `x0` statement (DrawJetSkiShadow, 50 masked wrong lines to 6).
  Seen here: 8 unexplained bytes between a `GXColor` and its argument copy were `f32 u = 1.0f; f32 v = 1.0f;` declared after the color and used as `offsetX + u`; they also fixed two `fadds` operand orders, 4 wrong lines to 0 (DrawSpriteUntintedCenteredX, and five siblings).
  The siblings that assign `u = 1.0f` in both branches of an `if` keep them in callee-saved FPRs instead (DrawSpriteResized).
- **A manually aligned stack buffer** is `u8 raw[0x20 + 0x1F]; u8* buf = (u8*)OSRoundUp32B(raw);`: `addi r0, r1, 0x2f; clrrwi r, r0, 5`.
  `ATTRIBUTE_ALIGN(32)` on a local is ignored and `__declspec(align)` is rejected (OnTHPMovieHeaderLoaded).
- **A local the DWARF lists, but the helper doesn't need, can move an inlined helper's stack objects.**
  Seen here: McmdAddAgeCounter's `s16 step;` (`step = cstep->para[0] >> 16;` then `age = (svoice->age >> 15) + step;`) moved `McmdSetADSRFromCtrl`'s inlined `ADSR_INFO` in MacHandleActive from 0x54 to the original's 0x58 (7 wrong lines to 4).
  The other differences between our helpers' locals and the DWARF (McmdSetAgeCounterSpeed's `time`, McmdIfModulation's `mod`, DoPanningSetup's `u32 mstime`) changed nothing in the game, but musyxD.a's debug copy needed each of them.
- **An unused local can still take frame space and push the other stack objects up.**
  Count the DWARF's locals of each name against ours: a local that the DWARF doesn't list is suspect, even when nothing reads it (`build/count_locals.py <unit>`, a scratch script, lists them per function).
  Seen here: with the `step` local above, MacHandleActive's two spill slots were at 0x78/0x7C and the original's at 0x74/0x78 (same frame size, 4 lines); removing an unused `u32 voiceid;` that the DWARF doesn't list took it to 0.
  Seen here: SalBuildCommandList's frame was 0xd0 to the original's 0xc8, with `adsr_delta` and `adsr_start` 2 bytes higher and every `r1` offset below them off; the DWARF lists 4 `u8 i` (one per sample-format case) and we had a fifth, unused, in the enclosing `if (dsp_vptr->state != 0)` block.
  Removing it took the function from 81 wrong lines to 0, while moving `offset`, `endAddr`, `loopAddr` and `zeroAddr` into the blocks where the DWARF has them had changed nothing.
  rewrite_search found the frame size only through fakes (`s16 newVoice` against the DWARF's `unsigned long`, an `i` moved to the top).

Padding and unexplained gaps:

- **A 4-byte hole right under the first 8-byte conversion temp can be its alignment, not an object.**
  The temps go above the locals, each 8-aligned, so locals that end at 4 mod 8 leave a free word under them.
  Seen here: the course selects' free word between CopyMovieFrame's argument copy and the conversion temp, taken for `waves` and `weather`, was the alignment under the temp; the objects missing were all under `white` (DrawStuntModeCourseSelect).
- **Every stack object 4 bytes higher than ours, with ours having an alignment gap below the conversion slots that the original doesn't, is a 4-byte slot at the bottom: look for a ternary assigned to a fresh local** (see "Ternaries" in [stack-frame.md](stack-frame.md)).
  Seen here: the clamp of UpdateBuoys as `f32 clamped = depth > 30.0f ? 30.0f : depth;` in its block moved `a`, `b` and `up` to the original's offsets (12 wrong lines to 0); the same ternary into `depth` itself, or the `if` clamp, costs no slot.
- **4 unexplained bytes at the low end of the frame.**
  Seen here: a `GXTexObj` 4 bytes lower than the original's, with every declaration order tried, and `PAD_STACK(4)` after the declarations matched (DrawJetSkiSprayParticles, 4 wrong lines to 0; `PAD_STACK(8)` gave 14).
- **8 unexplained bytes right below the float-to-int slots.**
  Seen here in UpdateCameraImpactWobble and UpdateCameraFollowJetSki: `u8 _[8];` as the first local fixed them, and `PAD_STACK` at the low end did not.
  The cause is not found yet there.
  Seen here in UpdateTutorialMenu, where they were two `f32` locals that live in registers: `blend = TutorialHighlightBlend; invBlend = 1.0f - blend;` before three `A.r * invBlend + B.r * blend` lines (45 wrong lines to 0).
  They also loaded `1.0f` before the blend, as the original does; `u8 _[8];` first or only the `blend` local each left 28.
  Seen here in UpdateFreeRoamMapIconRotation, DrawFreeRoamCompass and DrawJetSkiGroundTracks: the original's locals sit 4 bytes higher than ours, and `PAD_STACK(4)` fixes the offsets.
  The cause is not found: `Vec`/`Mtx` locals are not it, since the rider state machines (wrRiderPlayer.c, wrRiderCpu.c) have the same gap without them.
  In wrRiderCpu.c, 9 functions are 8 bytes short and `PAD_STACK(4)` after the declarations matches all of them.
  In RiderUpdateFallenCpu the frame size was already right but its `volatile s8` sat 4 bytes low: `PAD_STACK(4)` matched, `PAD_STACK(8)` and `u8 _[4];` as the first local did not.
  An inline helper with an `f32` parameter also filled the gap in RiderUpdateNormalCpu, so the 4 bytes may be an inline's temp; not solved.
- **The inline `sqrtf` temps (its `volatile` result) 4 bytes lower than the original's, with ours having a free word above them: an inline expanded after the last `sqrtf`.**
  Declared locals of any scope, `PAD_STACK` included, sit above all the inline temps, so only another inline's slot can go below them.
  A `PAD_STACK` or any other unused local in the inline's own body doesn't go there either: `setup_inline_locals_and_arguments` (`CInline.c`) makes no object for a local the body never names, so it costs nothing; `PAD_STACK_INLINED` names its array and keeps the slot (see "What an expansion reserves" in [stack-frame-inlines.md](stack-frame-inlines.md)).
  Seen here: `force = MinF(force, forceCap);` (a fabricated `a > b ? b : a` helper) in ApplyHullBuoyancy's last branch put the four `sqrtf` slots at the original's offsets and replaced `PAD_STACK(4)` (8 masked wrong lines to 0); the same helper in the earlier branch too, or other helpers there, did not fit.
  The parameter types decide how many bytes the helper makes: DrawSprites' `SpriteGrowFactor(depths[i], dist2)` (fabricated) put 12 bytes under its `sqrtf` slot with a `u16 depth` parameter converted in the body, and 8 with an `f32 depth` (12 masked wrong lines to 10, every `r1` offset right).
  The result temp of an inline that returns an expression (an "IR lowering temp" in `mwcc_explain.py`'s frame) goes under the `sqrtf` slots even when the inline is expanded before the `sqrtf`.
  Seen here: in WavePatchInit, five calls of a one-line allocation inline `WaveAlloc(size)` near the top and `InvSqrtf(x)` (`return 1.0f / sqrtf(x);`) at the end made six slots under `sqrtf`'s, which put it right under the `rings` array as in the original (32 masked wrong lines to 0, with a `u8 _[8]` above the array).
  The other way round: a `sqrtf` slot 4 bytes higher than the original's, under such a result temp, can be a named local read once instead of the inline; the propagated local keeps its slot above the inline temps.
  Seen here: `lastFrame = RIDER_ANIM_LAST_FRAME(...); fade = (f32)(lastFrame - jetSki->animFrame) / 10.0f;` instead of a one-use inline (UpdateRiderJointSpringsMaybe).
- **Unused slots under every inline temp, where the inline temps above them line up with the original's, can be the temps of an inline nested in another one.**
  The temps of a nested call are made after those of every call at the outer level, so they sit under all of them, even under a `sqrtf` that comes later in the source.
  A nested inline's parameter gets an object when its argument is a local of the outer inline (a parameter of the outer one is substituted), and copy propagation then empties it, so it keeps a slot; the same argument written as an expression keeps the parameter in a register.
  Seen here: SolveKneesMaybe has 6 unused words under its two legs' `AbsF` and `sqrtf` slots; `PoseKneeOffset(&hint, jetSki, thigh, shin, foot)`, with `Vec* hip`, `knee` and `ankle` locals passed to `KneeOffset(out, hip, knee, ankle)`, put them there (both fabricated, 47 masked wrong lines to 33, 36 structure lines to 4).
  `KneeOffset` called in the function with the bone addresses as expressions made no slots, and with a getter's results as its arguments it made them between the legs' slots.
- **Padding inside a loop or inner block goes below the conversion slots**, where function-level `PAD_STACK` does not (RewardStateInit).
- **Unexplained frame space above `volatile` flags fits flags declared in an inner block, with the padding at function level.**
  Seen here: two `volatile s8` flags at 0x10/0x11 with 16 free bytes above them; at function level with `PAD_STACK(16)` they sat at 0x20/0x21, and declared in the `else` block of the function's one `if`/`else`, with `PAD_STACK(16)` at the top, they matched (RiderUpdateRewardCeremony, 6 wrong lines to 0).
  The 16 bytes themselves are still unexplained.
- **16 or 24 unexplained bytes between a `char` array and the float-to-int slots above it: `u8 _[n];` as the first local.**
  Seen here: DrawClassificationRaceTime (16) and DrawLapSplitDiff (24) build a time string, then a pulsing color from three `(s32)` conversions; DrawHudLapTime, with the same code inside one more `if`, has no gap.
  `PAD_STACK` at the low end doesn't fit, and an inline helper for the color changed nothing; what the bytes were is still unknown.
  The same placeholder first fitted 8 bytes above the matrices of DrawWrongWayArrow and DrawStartLights.
- **Unused bytes on both sides of a stack object can be two pads: one declared before it and one after.**
  Count the bytes above it and below it apart before you size a pad: one pad of the total goes on one side only.
  Seen here: DrawMultiplayerHUDs' original has `m` at 0xC, with 0x40 unused bytes above it and 4 below; `PAD_STACK(0x44)` or `u8 _[0x44]` anywhere put all of it on one side, and an unused `Mtx44 proj;` declared first with `PAD_STACK(4)` after the declarations matched (2 masked wrong lines to 0).
  An unused array declared first keeps its place above the locals declared after it: `u8 _[0x40]`, `f32 _[16]` and `Mtx44` all fitted there.
- **Float-to-int slots 0x10 higher than ours, with every instruction and register matching, above an inline's `volatile` slot: `PAD_STACK(16)` after the declarations.**
  Seen here: FindRacingLineBuoyIndexAheadOfPlayer (an inlined 4-step `sqrt`, 22 masked wrong lines to 0); what the bytes were is unknown.
  In the course select screens the same `PAD_STACK` gave the frame but not the place: 8 of the bytes were below CopyMovieFrame's `white` (see "Unexplained bytes below an inline's struct local" above).
  UpdatePassiveTurboRecharge, in the same file, has its one conversion slot 8 bytes higher than ours.
