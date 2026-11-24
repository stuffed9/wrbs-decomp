# The stack frame

Frame arithmetic, what reserves a slot, where locals go, what to do with a frame difference.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

The frame is the last thing to fix, and a frame match alone is not evidence (see Fakematches in `../../CLAUDE.md`).

Frame arithmetic (SMS): `frame = round8(8 + round8(locals) + 4 × saved GPRs + 8 × saved FPRs)`.
Because of the rounding, one 4-byte slot can change the frame by 8 or by 0.
A 4-byte gap between the highest local and the saved registers is rounding, not an object.
Compare local offsets from the **top** of the frame, not from `r1`.

What reserves a slot:

- **Slot counts can suggest an inline's locals.**
  Seen here: counting 4 bytes per named local, 4 per expression argument and 8 for a return value, a getter (5 locals + return = 0x1C) and a setter (5 locals + 1 argument = 0x18) gave the original frames of UpdateBlurWaveform and UpdateSpectrum.
  The helpers are still guesses.
  Seen here too: the texture copy loop of AudioVisualizerInit and of three cases of AudioVisualizerUpdate, as a `static inline void` with `x`, `y` and a row pointer as locals, replaced Init's `PAD_STACK(8)` (with Init's own `x`, `y` and `out` removed, since unused locals keep their slots) and fixed the scheduling of both (Init 24 wrong lines to 12, Update 96 to 36, registers only left).
  Update's frame is the same with or without the helper, so it doesn't rule one out there.
- **Unused locals.** Unused locals (structs and scalars alike) get a stack slot; used scalars of 4 bytes or less get a register and no slot.
  Seen here: QvInitDynamicNODVDLOAD has a `DVDFileInfo` and a 4-byte local, left over from copy-paste.
  So deleting a "dead" local from a written function can break its frame: the warning `variable / argument 'x' is not used in function` is not a safe cleanup list.
  Seen here too: an unused `int i;` declared first, the leftover of the sibling's loop counter (RiderGetUpAnimFrame has a loop that RiderGetUpAnimFrameReward lacks), put the `volatile s8` flag 4 bytes lower where the original has it; `PAD_STACK(4)` after the declarations gave the right frame with the flag 4 bytes too high (RiderGetUpAnimFrameReward, 1 wrong line to 0).
  Seen here: removing an unused `Buoy* next` took InitBuoys_800c0688's frame from the original's 0xF8 to 0xF0 (218 wrong lines to 272), and `PAD_STACK(4)` in its place scored 218 again; removing waveBG's unused `s32 sy` cost DrawRippledTileOverlay 665 to 684.
  Removing an unused 4-byte local from 5 other functions changed nothing, because of the round8 above.
  In a function that others inline, an unused local costs each caller a slot only when it has an initializer.
  Seen here: ComputeSaveChecksum is inlined by UpdateMemCardSaveStateMachine, InitCardSaveFile and CreateNewSaveInSlot, which were all 8 bytes short with its loop bound written `size * 8`; an unused `s32 numBits = size * 8;` matched all three (and the function itself), while `s32 numBits;` alone changed nothing.
- **Unused parameters** get a stack slot too, like unused locals.
  Seen here: SalInitDsp was 8 bytes short as `u32 SalInitDsp(void)` and matched with a `PAD_STACK(8)`; its caller HwInit passes it `flags` in `r3`, and `u32 SalInitDsp(u32 flags)` with the parameter unused matched without the pad.
  So before a `PAD_STACK` in a function with no parameters, check the callers' `r3`..`r10` for an argument it ignores.
- **Parameter types change the frame of a function that only passes its parameters on.**
  Seen here: `int T(MB* b, int c, int r) { A(b, c, r); return S(b); }` gets a 0x20 frame on GC/1.0 to 1.2.5, and 0x18 with two parameters, or with `c` and `r` both `u8` or both `s16` (one `int` and one `u8` is still 0x20); the 8 bytes are a slot that the register colouring gives a spilled node (`InterferenceGraph.c` in refs/mwcc), with no spill code left.
  So `int` parameters can explain 8 extra bytes, and byte parameters 8 fewer.
  A byte parameter costs a `clrlwi` where it is passed on as an `int`, so the callee's prototype needs byte types too, and so do the callers' locals that they pass (an `int reply` gets a `clrlwi r5` before each call).
  Seen here: `TRKStandardACK` (0x18) matched with `u8 commandId, u8 replyError`, but `TRKMessageIntoReply` then needed `u8` parameters too, which took its frame from the original's 0x28 to 0x20; `PAD_STACK(8)` there matched the whole of msghndlr.c (the five `DSReplyError reply` locals became `u8 reply`).
  Melee's MetroTRK (v0.8) has enum parameters in both functions; ours is v0.5.
- **Inline expansions** (SMS). MWCC keeps the slot of each temp, even when the optimizer removes every instruction that used it.
  An expansion makes a temp for each argument that is an expression (not a plain variable), for the return value when there is one, and for each named local in the inlined body.
  So **a frame that is too small usually means a missing inlined helper**, or a deeper chain of them, and rarely a missing local.
  It can also mean that the arguments of an inline that is there were expressions, not locals: CpuComputeAimPoint's four auto-inlined `CheckPointOrientation` calls with `px`, `rightX`... locals gave a frame of 0x68 against the original's 0x128, and the same calls with `CpuJetSki->position.x` and `CpuBuoyArray[CpuRaceStruct->targetNodeIdx].linePoint2.x + 120.0f * ...` written in the arguments gave 0xD8 and took it from 194 wrong lines to 28.
  A frame that is too big usually means one inline too many.
  An inline whose loop is fully unrolled still costs its counter's slot: `static inline void ResetTopSpeedPoints(void) { s32 i; for (i = 0; i < 5; i++) SmthTopSpeedPoints[i] = 0; }` filled the 16 missing bytes of both GoToCharacterSelectMenu and GoToMultiplayerCharacterSelectMenu, where each had a `PAD_STACK(16)`.
  The loop written in place matched only the first: the second already uses its own `i` in a register, so the reused counter left no slot.
  Or one local too many in the inline: GetCubicBezier's `f32 u = 1.0f - t;` cost each expansion a 4-byte object, and writing `(1.0f - t)` at each use put the stack objects of UpdateCameraMode1 and 12 at the original's offsets (6 wrong lines each to 0).
  The standalone GetCubicBezier then computed `3.0f * t` before `1.0f - t`, and declaring `b0` before `threeT` matched all three.
- **A value computed before an earlier store doesn't need a temp.**
  Seen here: `keel * (along * dirZ)` is computed before the store to `vel.x`, but one-line assignments give the same order, and removing the temps took the frame from 0x60 to the original's 0x10 (ApplySubmergedHullKeelDamping).
- **Float locals** change the frame: a float expression split into locals (`ax = 3*x; ...`) can add stack slots; that, not padding, fixed UpdateRumbleFromImpacts' frame.
  Seen here: `yaw = (4096 / 360.0f) * (...)` as `f32` locals, then `SinTable[(s32)yaw & 0xFFF]`, made the frame 8 bytes short and scheduled the conversions in another order; `s32` degree locals with `(s32)((4096 / 360.0f) * yawDeg)` written at each use matched, because the int-to-float slots are then laid out in the order of the uses (`dist`, yaw, pitch) (UpdateFireworks, 170 wrong lines to 0).
  A 2-argument inline `RandRange(min, max)` also fixed that frame (170 to 34), but it loaded `max` before the `rand()` call, which the original doesn't: a frame fix alone is not evidence for a helper.
- **A loop counter passed to a narrower inline parameter** costs frame space.
  Seen here: wrTransition's WaveWipe had a frame 0x10 too big with `for (s32 i...) GXPosition1x8(i);`; writing the 4 vertices out (or a `u8 i`) matched.
- **4 unexplained bytes at the low end of the frame.**
  Seen here: a `GXTexObj` 4 bytes lower than the original's, with every declaration order tried, and `PAD_STACK(4)` after the declarations matched (DrawJetSkiSprayParticles, 4 wrong lines to 0; `PAD_STACK(8)` gave 14).
- **8 unexplained bytes right below the float-to-int slots.**
  Seen here in UpdateCameraImpactWobble and UpdateCameraFollowJetSki: `u8 _[8];` as the first local fixed them, and `PAD_STACK` at the low end did not.
  The cause is not found yet.
  Seen here in UpdateFreeRoamMapIconRotation, DrawFreeRoamCompass, DrawJetSkiGroundTracks and (between two locals) DrawFreeRoamMapMaybe: the original's locals sit 4 bytes higher than ours, and `PAD_STACK(4)` fixes the offsets.
  All of them have `Vec`/`Mtx` locals and call GX, MTX or PSVEC functions; the cause is not found yet.
  Seen here too in the rider state machines (wrRiderPlayer.c, wrRiderCpu.c), which have no `Vec` locals: 9 functions of wrRiderCpu.c are 8 bytes short, and `PAD_STACK(4)` after the declarations matches all of them (`PAD_STACK(8)` matches the same functions, except the one below, because of the round8).
  In RiderUpdateFallenCpu the frame size was already right but its `volatile s8` sat 4 bytes low: `PAD_STACK(4)` matched, `PAD_STACK(8)` and `u8 _[4];` as the first local did not.
  An inline helper with an `f32` parameter also filled the gap in RiderUpdateNormalCpu, so the 4 bytes may be an inline's temp; not solved.
- **A `GXColor` local passed by value keeps an unused slot where it is declared**, and the argument copy goes at the bottom of the frame.
  Seen here: the "4 unknown bytes" between `tmp` and `camForward` were `fogColor2` declared there, with no padding needed (DrawLighthouse).
  Try this first for the other unexplained 4-byte gaps with GX colors.
  It didn't help in DrawFreeRoamMapMaybe: there the frame grows, because ours has its own 4-byte object above the argument copies.
- **Padding inside a loop or inner block goes below the conversion slots**, where function-level `PAD_STACK` does not (RewardStateInit).
  Seen here too: 0x20 bytes below the int-to-float slots of a loop were `PAD_STACK(0x20)` after the loop body's block-scope locals (LoadStuntLayoutFromBlock, 25 wrong lines to 0); the loop body moved into a `static inline` helper did not change the frame.
- **Unexplained frame space above `volatile` flags fits flags declared in an inner block, with the padding at function level.**
  Seen here: two `volatile s8` flags at 0x10/0x11 with 16 free bytes above them; at function level with `PAD_STACK(16)` they sat at 0x20/0x21, and declared in the `else` block of the function's one `if`/`else`, with `PAD_STACK(16)` at the top, they matched (RiderUpdateRewardCeremony, 6 wrong lines to 0).
  The 16 bytes themselves are still unexplained.
- **`Mtx` and `Vec` are not 8-aligned**: `StackFrameEABI_GetTypeAlignment` gives them 4, so a local sitting 4 bytes off from the original is a missing or extra object, not alignment.
  `refs/mwcc` allocates the `locals` list from the bottom up, then the temporaries, and rounds the total to 8.
- Each int-to-float conversion site reserves 8 bytes (SMS).
- **The int-to-float slots tell the order of statements that the scheduler mixed.**
  Seen here: `fbWidth` and `efbHeight` are each converted twice in WavePatch_ComputeRefractionTexCoordsAndTangents, and which slot each conversion got showed that `offsetY` is computed before `offsetX`; the swap took 534 masked wrong lines to 482.
  Moving `scaleY` and `offsetY` before `nearW` (vertical terms first, then horizontal) then lined up the other conversion slots too.
  A struct or array local reserves its slot even when it lives in registers.
  A constant local that MWCC folds at every use keeps its slot.
  So does a local assigned once and read once in the same block, which MWCC folds into its use.
  Seen here: the view-space `x` and `y` of UpdateJetSkiSprayParticles each left an unused 4-byte slot; moving one declaration at a time after the last `Vec` showed which locals own the holes.
  The original's holes under `corners`, `v` and `right` then gave the declaration order `corners, <slot>, v, x, right, y`, and every object above them moved to the original's offsets.
  Spilled scalars (`s16` counters reloaded with `lha`) are laid out above all those locals whatever their declaration position: moving the seven `s16` declarations after the `Vec`s changed nothing (same function).
  Seen here: 8 unexplained bytes between a `GXColor` and its argument copy were `f32 u = 1.0f; f32 v = 1.0f;` declared after the color and used as `offsetX + u`; they also fixed two `fadds` operand orders, 4 wrong lines to 0 (DrawSpriteUntintedCenteredX, and five siblings).
  The siblings that assign `u = 1.0f` in both branches of an `if` keep them in callee-saved FPRs instead (DrawSpriteResized).
- **A ternary costs a 4-byte slot**: `sx = scaleX <= 0.0f ? 0.1f : scaleX;` twice made the frame 8 bytes too big, and the same as `if (scaleX <= 0.0f) { sx = 0.1f; } else { sx = scaleX; }` matched, 126 wrong lines to 20 (DrawSpriteScaledCenteredTinted).
  The branch order is the same both ways, so the frame is what tells them apart.
  The ternary with a `double` constant in DrawSpriteScaledOnWater (`lfd`, then `frsp` after the merge) does match as a ternary.
- **A clamp ternary chained into a global's assignment costs no slot, and neither does a chained `sqrtf` result.**
  Seen here: in a block written twice (an inline helper called twice scores the same), `lbl_806913E8 = len = len < 0.01f ? 0.01f : len;` and `AnimalRefPlayerSpeed = speed = sqrtf(...);` made the frame 0x10 smaller (the right size) than the same as separate statements, 52 wrong lines to 4 by try_variants; either one alone changed nothing (UpdateAnimals).
- **An inlined function with a return value costs 8 bytes per expansion**, even when its result is stored at once.
  Seen here: `PausePulseColor` fixed the frames of wrPause's draw lists, and the one with three expansions (`DrawStuntModePauseMenuList`) matched with no padding.
  Seen here too: RelaxRiderJointLinks was frame-only, 8 bytes short, and `static inline f32 RiderLinkSlack(JetSki*)` for its `0.5f / (1.0f + 19.0f * table[character])` matched it (4 wrong lines to 0); the same expression is written out in wrAnimUnk_80048B34, so the helper may be shared.
  An inline that only moves the frame proves little: in UpdateRiderJointSpringsMaybe, four different invented inlines each fixed the frame by the same 8 bytes (444 to 402) and nothing else.
- **A pointer local that only feeds one load can cost 8 bytes of frame.**
  Seen here: `key0 = &mat->keys[k0]` and `key1` in a block, each read once, put 8 bytes between the argument copy and the first `Mtx`; without them every slot lines up (SetAnimatedMaterialTextures).
- **`p = &Array[i];` in a loop body instead of a `p++` step can cost frame space.**
  Seen here: two loops of NameEntryUpdate written that way grew the frame by 8 bytes with the same instructions, so its `PAD_STACK` went from 0x18 to 0x10; removing the `key` pointer local once nothing used it needed 4 more (`PAD_STACK(0x14)`).
  The 0x14 bytes left are not explained: `static inline` helpers for its two character conversions inlined with no change to the frame.
- **`T x = f();` vs `T x; x = f();`** (SMS): with `f` inlined, the first form builds the result in a temp and copies it, so it costs one more object.
  Frame one object too big: look for an initialization to split; too small: look for a call result that should have a name.
- **4 unexplained bytes per `sinf`/`cosf` call fit a one-parameter inline wrapper around each call, with the radians as its argument.**
  Seen here: `static f32 Sin(f32 x) { return sinf(x); }` called as `Sin(3.14159f * shot.yaw / 180.0f)` made UpdateCameraMode3 (which needed `PAD_STACK(0x18)`), UpdateCameraMode10 (`PAD_STACK(0x14)`) and UpdateCameraMode14 (21 wrong lines to 0, frame 0x18 short) match, five calls each.
  A wrapper that takes degrees, `SinDeg(shot.yaw)`, also fixes the frame, but loads the field before the `3.14159f` constant, where the original loads the constant first.
  The wrapper's real name and why it existed are unknown, so it is marked `// fabricated`.
- **The inline `sqrtf` costs a 4-byte stack slot per call** (its `volatile float y`): UpdateGhostAnimal has seven calls and its `stfs`/`lfs` pairs at 0x8 to 0x20(r1).
  Seen here: `dist = sqrtf(dist);` was 8 bytes short (frame 0x18 against 0x20), and a separate `distSq` (`distSq = dx * dx + dz * dz; ...; dist = sqrtf(distSq);`) gave the original's frame with no other change (CollideProbeWithBreakableSpheres).
  `len = sqrtf(x * x + z * z); if (len != 0.0f) { x /= len; z /= len; }` is a normalize; `if (len != 0.0f)` gave the original's `fcmpu 0.0, len`.
- **An `s16` field compared to a float and also read into a float local** is converted twice, and each conversion reserves its own 8-byte slot: `y = p->posY; if (p->posY > 40.0f + water) y += 40.0f;` (UpdateGhostAnimal).
- **A manually aligned stack buffer** is `u8 raw[0x20 + 0x1F]; u8* buf = (u8*)OSRoundUp32B(raw);`: `addi r0, r1, 0x2f; clrrwi r, r0, 5`.
  `ATTRIBUTE_ALIGN(32)` on a local is ignored and `__declspec(align)` is rejected (OnTHPMovieHeaderLoaded).
- **A named result of an inlined call explains 8 bytes of frame**: `int idx = AddMusicTrack(path); return idx;` matches with no padding, where `return AddMusicTrack(path);` is 8 bytes short (RegisterMusicTrack).
  This is the "call result that should have a name" case above.
  Seen here too, with a frame 8 bytes short only once the statements were in the asm's order: `blink = 10.0f * GameStateTimer;` moved above the store of `alpha = 255` matched every instruction but the frame (0x18 against 0x20), and a fabricated `static inline s32 MenuBlinkCounter(void) { return 10.0f * GameStateTimer; }` in its place matched (UnknownMenu6Draw, 4 wrong lines to 0).
  In the source order the frame was 0x20 too, but the `alpha` store came before the float loads.
  Seen here too with a ternary macro: `dist = ABS(a * px + b * pz + c); return dist / len;` matched, where `return ABS(...) / len;` was 8 bytes short with every instruction right (DistPointToLine2D).
- **Two float-to-int conversions computed before an `if`, as statements, made the frame 0x10 bigger** than the same conversions inside the condition.
  Seen here: `oldBars = before / 15.0f; bars = after / 15.0f; if (amount > 0 && oldBars != bars && ...)` matched the frame (0x30 to the original's 0x40) and the order of the `fctiwz`s, 64 wrong lines to 14, where `bars = after / 15.0f; if (amount > 0 && (s32)(before / 15.0f) != bars && ...)` converted `before` after the test (AddTurboMeter).
  Computing `bars` first, then `oldBars`, got 20.
- **A constant-count loop of float-to-int stores, fully unrolled, gives the same instructions as the statements written out, but other conversion slots.**
  Seen here: `for (j = 0; j < 7; j++)` over seven `SfxGroup*` fields, five `fctiwz` stores each, made a frame of 0x1B0; the 35 statements written out made 0x1A0 (original 0x1B8, not solved), with identical instructions apart from `r1` offsets (UpdateRaceSfx).
- **Not solved: 16 or 24 unexplained bytes between a `char` array and the float-to-int slots above it.**
  Seen here: DrawClassificationRaceTime (16) and DrawLapSplitDiff (24) build a time string, then a pulsing color from three `(s32)` conversions; DrawHudLapTime, with the same code inside one more `if`, has no gap.
  An unused `char* labels[4];` declared first matches DrawClassificationRaceTime, and `PAD_STACK` can't go there (it is a statement); an inline helper for the color changed nothing.
- **Not solved: float-to-int slots 0x10 higher than ours, with every instruction and register matching** (FindRacingLineBuoyIndexAheadOfPlayer, an inlined 4-step `sqrt` and two `(s16)` conversions of the jet ski position).
  UpdatePassiveTurboRecharge, in the same file, has its one conversion slot 8 bytes higher than ours.

Where locals go:

- The first local declared gets the highest stack address.
  In DrawPtclObj, a 4-byte local declared first matched; declared last, it changed the register allocation.
  Seen here too: DrawMenuJetSki's eight `Vec`, `GXColor` and array locals, declared in the reverse order of their original offsets (highest first), took it from 45 wrong lines to 0.
- One 4-byte local takes a frame with r31 saved from 0x10 to 0x18 (wrReset).
- **Locals that live in registers still move a stack array when declared before it.**
  Seen here: `char str[9]` sat at 0x1C instead of the original's 0x18 with `s32 minutes, seconds, ms;` declared after it, and at 0x18 with them declared before it, though all three stay in registers (FormatAndDrawRaceTime, 26 wrong lines to 0).
  Seen here too, the other way: `char str[8]` sat at 0xC in a 0x18 frame with no other locals, and at the original's 0x10 with `s32 sec; s32 frac;` (register-allocated) declared after it; `PAD_STACK(4)` also moved it but is not evidence (DrawHudTotalTime, still nonmatching by scheduling).
  Seen here too: `u8 texAnimDone[MAX_ANIMAL_TYPES]` sat at 0x1C instead of 0x18 when declared first, and matched declared after the eleven scalar and pointer locals (UpdateAnimals, 4 wrong lines to 0).
  Seen here too, for `Vec`/`Mtx` locals: with the `f32` locals declared before `up`, `rot`, `points`, `side`, `forward` and `origin`, every stack object came down 4 bytes to the original's place (UpdateCameraMode17, 96 wrong lines to 0; UpdateCameraMode16 214 to 98), where UpdateCameraMode0 to 12 match with the `Vec` and `Mtx` first.
  It didn't help UpdateFreeRoamMapIconRotation, whose `PAD_STACK(4)` stays.
- **Block-scope locals moved to the top of the function, declared before a `GXTexObj`, moved it 4 bytes down and fixed the registers of the loop.**
  Seen here: `s16 dx; s16 dy; u8* tex; u8* buf;` declared in the inner loop's block put `texObj` 4 bytes too high; declared at the top before `texObj` (and assigned in the loop), both functions matched (SaveOrRestoreStrongwaterKeepOverlayTexPatch 2 wrong lines to 0, ApplyStrongwaterKeepOverlayTexPatch 70 to 0).
  Declared at the top but after `texObj`, ApplyStrongwaterKeepOverlayTexPatch scored 6.
- **A store just past the top of the frame is a buffer overrun in the original, not a bigger frame.**
  Seen here: DrawHudTotalTime has a 0x18 frame, its string at 0x10(r1), and writes the NUL at 0x18(r1), so the buffer is `char str[8]` with `str[8] = '\0';`.
- The locals of an inline expansion are below the function's own, in reverse declaration order (SMS).

What to do with a frame difference:

1. Remove every pad and probe first: a pad sets the frame, so a correct candidate measures worse than it is.
2. Count the missing bytes and find where they are by lining up every `r1` access of both sides.
3. Look for a cause with other evidence: a `static` helper that would explain other differences too, a sibling function written the same way, a leftover local like QvInitDynamicNODVDLOAD's.
4. If nothing explains it, write unknown padding as `PAD_STACK(n)` (`include/placeholder.h`, from melee), which goes after the declarations and so gets the lowest address.
   Where it has to go first, declare `u8 _[n];` as the first local (DrawPtclObj).
   Both are placeholders that say "we don't know": find them with `grep -rn 'PAD_STACK\|u8 _\['`.
   Only name a local when there's a reason to think it existed, with `// unused, needed for the stack frame size`.

- **Inline return values, measured by turning each helper into a macro.**
  Seen here: ProcessJetSkiInput_800948e0 had a frame 0x10 too big with every instruction matching; each of `IsTrackedRiderAnim` and `RiderAnimLastFrame` cost 8 bytes as a `static inline`, and with both as macros (the same text as writing the expression out) the function matched.
  `IsRaceOverAnim` stayed an inline: the original's frame has room for exactly one, which is a way to tell which helpers can be real functions.
- **An array local is scalarized into registers unless its address escapes.**
  Seen here too, the other way: a frame 8 bytes too small with float registers swapped was a `f32 d[2]` (the XZ step of a segment) where ours had `f32 dx, dz`; the array reserved the 8 bytes and lived in registers, and with `d[1]` computed before `d[0]` UpdateCameraShotTriggers went from 40 wrong lines to 0.
  Seen here: UpdateJetSkiPhysicsParamsAndTricks stores two `s16` flags to the stack and reloads them; plain `s16 roll[2]` kept them in registers (2174 wrong lines), and reading them through `s16* rollPtr = roll` kept them on the stack (1190), the same as `volatile`.
- **A dead int-to-float conversion keeps its two stack stores and its 8-byte slot, and loses the `lfd`.**
  The asm shape is `xoris r0, rX, 0x8000; stw r0, 0x2c(r1); lis r0, 0x4330; stw r0, 0x28(r1)` with nothing reading the slot.
  Seen here: `grav *= 1.0f + (1.0f - 1.0f) * (jetSki->input.stickY / 70.0f);`, a tuning value left at 1.0, next to a sibling line with `0.9f` in its place (UpdateJetSkiPhysicsParamsAndTricks).
  It also explained 8 bytes of frame that we had covered with `u8 _[8]`.
- **An inlined helper that assigns to one of its parameters costs each expansion a slot.**
  The expansion can't use the caller's variable for a parameter that the body changes, so it makes a copy.
  Seen here: `SetTickDelta(section, deltaTime)` written as in musyxD.a, with `deltaTime = (deltaTime << 8) / 1000;` before the tick delta, matched SeqHandle's frame (0x50 to the original's 0x58; it inlines SetTickDelta twice) and musyx.a's RewindMTrack, while the helper itself matched in either spelling.
  The new slot also moved HandleTrackEvents' `loopFlag` up by 4, which `GetGlobalEvent` written as its musyx.a copy (`if ((ev = section->globalEventRoot) != NULL && ...)`) took back: the whole seq.c then matched.
  So when the helpers match their library copies and only the callers' frames are off, try the debug build's exact form of each helper.
- **A local the DWARF lists, but the helper doesn't need, can move an inlined helper's stack objects.**
  Seen here: McmdAddAgeCounter's `s16 step;` (`step = cstep->para[0] >> 16;` then `age = (svoice->age >> 15) + step;`) moved `McmdSetADSRFromCtrl`'s inlined `ADSR_INFO` in MacHandleActive from 0x54 to the original's 0x58 (7 wrong lines to 4).
  The other differences between our helpers' locals and the DWARF (McmdSetAgeCounterSpeed's `time`, McmdIfModulation's `mod`, DoPanningSetup's `u32 mstime`) changed nothing in the game, but musyxD.a's debug copy needed each of them.
- **An unused local can still take frame space and push the other stack objects up.**
  Count the DWARF's locals of each name against ours: a local that the DWARF doesn't list is suspect, even when nothing reads it (`build/count_locals.py <unit>`, a scratch script, lists them per function).
  Seen here: with the `step` local above, MacHandleActive's two spill slots were at 0x78/0x7C and the original's at 0x74/0x78 (same frame size, 4 lines); removing an unused `u32 voiceid;` that the DWARF doesn't list took it to 0.
  Seen here: SalBuildCommandList's frame was 0xd0 to the original's 0xc8, with `adsr_delta` and `adsr_start` 2 bytes higher and every `r1` offset below them off; the DWARF lists 4 `u8 i` (one per sample-format case) and we had a fifth, unused, in the enclosing `if (dsp_vptr->state != 0)` block.
  Removing it took the function from 81 wrong lines to 0, while moving `offset`, `endAddr`, `loopAddr` and `zeroAddr` into the blocks where the DWARF has them had changed nothing.
  rewrite_search found the frame size only through fakes (`s16 newVoice` against the DWARF's `unsigned long`, an `i` moved to the top).
