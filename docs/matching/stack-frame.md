# The stack frame

Frame arithmetic, what reserves a slot, what to do with a frame difference.
Where locals sit, where padding goes and the gaps not explained yet are in [stack-layout.md](stack-layout.md).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

The frame is the last thing to fix, and a frame match alone is not evidence (see Fakematches in `../../CLAUDE.md`).

`tools/mwcc_explain.py <unit> <fn>` lists our frame slot by slot: each local, compiler object (`@1234`) and late temporary with its size and `r1` offset, and the saved register counts.
It shows what fills our frame, not the original's, but it tells you whether a difference is a slot (and of what size) or saved registers.

Frame arithmetic (SMS): `frame = round8(8 + round8(locals) + 4 × saved GPRs + 8 × saved FPRs)`.
Because of the rounding, one 4-byte slot can change the frame by 8 or by 0.
A 4-byte gap between the highest local and the saved registers is rounding, not an object.
Compare local offsets from the **top** of the frame, not from `r1`.

What reserves a slot:

- **Slot counts can suggest an inline's locals.**
  Seen here: counting 4 bytes per named local, 4 per expression argument and 8 for a return value, a getter (5 locals + return = 0x1C) and a setter (5 locals + 1 argument = 0x18) gave the original frames of UpdateBlurWaveform and UpdateSpectrum.
  The helpers are still guesses.
  Update's frame is the same with or without the helper, so it doesn't rule one out there.
- **Unused locals.** Unused locals (structs and scalars alike) get a stack slot; used scalars of 4 bytes or less get a register and no slot.
  "Used" means used after optimization: `allocate_registers_and_local_slots` in `refs/mwcc` gives a slot to every local left with no register, so a local whose only use was propagated away (`width = GetGlyphStringWidth(glyphs); x -= scale * width * 0.5f;`) keeps one too (DrawTextScaledCentered).
  Seen here: QvInitDynamicNODVDLOAD has a `DVDFileInfo` and a 4-byte local, left over from copy-paste.
  So deleting a "dead" local from a written function can break its frame: the warning `variable / argument 'x' is not used in function` is not a safe cleanup list.
  Seen here: removing an unused `Buoy* next` took InitBuoys_800c0688's frame from the original's 0xF8 to 0xF0 (218 wrong lines to 272), and `PAD_STACK(4)` in its place scored 218 again; removing waveBG's unused `s32 sy` cost DrawRippledTileOverlay 665 to 684.
  Removing an unused 4-byte local from 5 other functions changed nothing, because of the round8 above.
  A large gap whose size is a natural array of the data can be an unused array: AdpDecodeStereo was 0x38 bytes short with every instruction right, no change to its inlined helper moved the frame, and an unused `s16 buf[28]` (28 samples per ADPCM frame) gave the original's frame (43 wrong lines to 38, registers only).
  In a function that others inline, an unused local costs each caller a slot only when it has an initializer.
  Seen here: ComputeSaveChecksum is inlined by UpdateMemCardSaveStateMachine, InitCardSaveFile and CreateNewSaveInSlot, which were all 8 bytes short with its loop bound written `size * 8`; an unused `s32 numBits = size * 8;` matched all three (and the function itself), while `s32 numBits;` alone changed nothing.
- **A call whose result the original throws away can be a local assigned from it and never read**: the call stays, the store goes, and the local keeps its slot.
  Seen here: UpdateRaceLogic calls `OSGetTime()` twice and drops both results (probably profiling whose output was removed); its frame was 8 bytes short, with the gap above the highest local, and `OSTime startTime;` declared first with `startTime = OSGetTime();` gave the original's 0x70 with the same instructions (251 wrong lines to 246).
  An 8-byte local is aligned to 8, so it can fill a gap that one more 4-byte local can't, after the round8 above.
- **A local that holds a constant gets a slot like an unused one**, since constant propagation removes all its uses.
  Seen here: `s16 w = 389; s16 h = 279;` with `x + w`, `y + h` in the quad's vertices gave the 8 bytes that DrawMaskedFrameBufCopy was short (7 wrong lines to 0, same instructions); `s32` and a separate assignment matched too.
  So for a frame a few bytes short, look for literals that a person would have named (sizes, counts).
  Not every use leaves the slot: a constant local passed to a real call, directly or as `x + c`, keeps none, and one used in an array index or a float passed to a call changes the code.
  Seen here: in DrawExhibitionCourseSelectWeatherFadeIn, named thresholds in `if (CharToCourseTransitionVal < slideEnd)`, a color stored to a field and an alpha stored to a global each kept a slot; `DrawSpriteTinted(sprite, nameX, nameY)` and `x + iconX` kept none; `WeatherIconSlideX[(s32)t - slideStart]` gave a `subi` instead of the folded offset, and an `f32 iconY` argument was kept in `f31` (wrMainMenu, measured, not kept).
  A local that copy propagation removes the same way, because its only use is a copy into another variable, also keeps its slot.
  Seen here: `n = i * NUM_NOZZLE_SEGMENTS * 3; for (j = 0, v = n; ...)` made DrawJetSkiNozzleJet's frame 8 bytes too big with every instruction matching, and `v = i * NUM_NOZZLE_SEGMENTS * 3` with no `n` matched.
- **Unused parameters** get a stack slot too, like unused locals.
  Seen here: SalInitDsp was 8 bytes short as `u32 SalInitDsp(void)` and matched with a `PAD_STACK(8)`; its caller HwInit passes it `flags` in `r3`, and `u32 SalInitDsp(u32 flags)` with the parameter unused matched without the pad.
  So before a `PAD_STACK` in a function with no parameters, check the callers' `r3`..`r10` for an argument it ignores.
- **Parameter types change the frame of a function that only passes its parameters on.**
  Seen here: `int T(MB* b, int c, int r) { A(b, c, r); return S(b); }` gets a 0x20 frame on GC/1.0 to 1.2.5, and 0x18 with two parameters, or with `c` and `r` both `u8` or both `s16` (one `int` and one `u8` is still 0x20); the 8 bytes are a slot that the register colouring gives a spilled node (`InterferenceGraph.c` in refs/mwcc), with no spill code left.
  So `int` parameters can explain 8 extra bytes, and byte parameters 8 fewer.
  A byte parameter costs a `clrlwi` where it is passed on as an `int`, so the callee's prototype needs byte types too, and so do the callers' locals that they pass (an `int reply` gets a `clrlwi r5` before each call).
  Seen here: `TRKStandardACK` (0x18) matched with `u8 commandId, u8 replyError`, but `TRKMessageIntoReply` then needed `u8` parameters too, which took its frame from the original's 0x28 to 0x20; `PAD_STACK(8)` there matched the whole of msghndlr.c (the five `DSReplyError reply` locals became `u8 reply`).
  Melee's MetroTRK (v0.8) has enum parameters in both functions; ours is v0.5.
- **Inline expansions** (SMS, and seen here in the cases below). MWCC keeps the slot of each temp, even when the optimizer removes every instruction that used it.
  An expansion makes a temp for each argument that is an expression (not a plain variable), for the return value when there is one, and for each named local in the inlined body.
  Not every temp keeps a slot: one that lives in a register has none, and a constant argument, or a local whose address is not taken, is substituted with no temp at all (`setup_inline_locals_and_arguments` in `CInline.c`).
  A global read passed as an argument does keep one when it is converted to the parameter's type: its temp is a copy that the optimizer folds away.
  A global of the parameter's own type is substituted like a local: an inline's `s16 index` passed `WeatherOrRaceIndex` (an `s16`) made no slot (DrawExhibitionCourseSelect, measured, not kept).
  Seen here: `static inline void SetMenuFadeAlpha(s32 alpha) { MenuFadeAlpha = alpha; }` cost 4 bytes per `SetMenuFadeAlpha(MenuFadeInOutVar)` and nothing for `SetMenuFadeAlpha(255)`; inline sprite helpers called with `Table[i]` and `x + 83` cost little or nothing, and an inline's `s16 w = 389; s16 h = 279;` left no slot, unlike the same locals in DrawMaskedFrameBufCopy's own body (wrMainMenu, measured, not kept).
  So **a frame that is too small usually means a missing inlined helper**, or a deeper chain of them, and rarely a missing local.
  It can also mean that the arguments of an inline that is there were expressions, not locals: CpuComputeAimPoint's four auto-inlined `CheckPointOrientation` calls with `px`, `rightX`... locals gave a frame of 0x68 against the original's 0x128, and the same calls with `CpuJetSki->position.x` and `CpuBuoyArray[CpuRaceStruct->targetNodeIdx].linePoint2.x + 120.0f * ...` written in the arguments gave 0xD8 and took it from 194 wrong lines to 28.
  The last 0x50 were named locals in the inlined body: `CheckPointOrientation` written with `dax`, `daz`, `dbx`, `dbz` and `cross` (4 bytes each, times 4 expansions) gave the original's frame, and its standalone code didn't change (28 to 24); `cross` alone added 0x10 and the four deltas 0x40.
  A frame that is too big usually means one inline too many.
  An inline whose loop is fully unrolled still costs its counter's slot: `static inline void ResetTopSpeedPoints(void) { s32 i; for (i = 0; i < 5; i++) SmthTopSpeedPoints[i] = 0; }` filled the 16 missing bytes of both GoToCharacterSelectMenu and GoToMultiplayerCharacterSelectMenu, where each had a `PAD_STACK(16)`.
  The loop written in place matched only the first: the second already uses its own `i` in a register, so the reused counter left no slot.
  A loop in the function's own body can cost the unroller's two 4-byte temps, even when its counter lives in a register for a later loop.
  Seen here: five `CourseSrmData->reverb[k] = ... / 16777216.0f;` statements written as `for (i = 0; i < 5; i++)` gave the same instructions and filled 8 bytes of a `PAD_STACK(0x10)` (LoadCourseSrmData); `mwcc_explain.py` labels the slots "loop unrolling".
  The other way round, a frame 8 bytes too big can be a fully unrolled loop's own counter: only a counter that is used elsewhere (and so lives in a register) leaves no slot.
  Not solved: VerifyAndRepairCardSaveFile's icon loop on its own `i` gives 0x180 against 0x178, and the same loop on another local of the function gives 0x178 (46 to 41 wrong lines), but no such reuse reads like real code; its `TODO` lists what else was tried.
  Or one local too many in the inline: GetCubicBezier's `f32 u = 1.0f - t;` cost each expansion a 4-byte object, and writing `(1.0f - t)` at each use put the stack objects of UpdateCameraMode1 and 12 at the original's offsets (6 wrong lines each to 0).
  The standalone GetCubicBezier then computed `3.0f * t` before `1.0f - t`, and declaring `b0` before `threeT` matched all three.
  The helper can fix the colouring too, since its temps rank after the named locals: PasswordEntryUpdate was 8 bytes short with its pool base, a saved value and a constant rotated in `r29`-`r31`, and `static inline s32 DecodePassword(char* code, u8* data) { s32 size = strToData(code, data, 8); return DecryptData(data, size); }` fixed both (30 masked wrong lines to 4); a parity helper or `PAD_STACK(8)` fixed only the frame, and the same helper without the `size` local neither.
- **A value computed before an earlier store doesn't need a temp.**
  Seen here: `keel * (along * dirZ)` is computed before the store to `vel.x`, but one-line assignments give the same order, and removing the temps took the frame from 0x60 to the original's 0x10 (ApplySubmergedHullKeelDamping).
- **Float locals** change the frame: a float expression split into locals (`ax = 3*x; ...`) can add stack slots; that, not padding, fixed UpdateRumbleFromImpacts' frame.
  Seen here: `yaw = (4096 / 360.0f) * (...)` as `f32` locals, then `SinTable[(s32)yaw & 0xFFF]`, made the frame 8 bytes short and scheduled the conversions in another order; `s32` degree locals with `(s32)((4096 / 360.0f) * yawDeg)` written at each use matched, because the int-to-float slots are then laid out in the order of the uses (`dist`, yaw, pitch) (UpdateFireworks, 170 wrong lines to 0).
  A 2-argument inline `RandRange(min, max)` also fixed that frame (170 to 34), but it loaded `max` before the `rand()` call, which the original doesn't: a frame fix alone is not evidence for a helper.
- **A `Vec` local keeps its slot even when all its members live in registers**, so three `f32` locals for a vector can leave the frame short.
  Seen here: MTXLookAt2 was 8 bytes short (0x38 against 0x40) with `f32 rx, ry, rz` for the right vector, and `Vec right` with `right.x`... matched with the same instructions; the SDK's `C_MTXLookAt` has a `Vec vRight` too.
  The same for BuildAxisAngleRotationMtx's normalized axis made it worse: its frame already matched with `f32` locals.
- **Not solved: a frame 8 bytes short whose registers match, where every 4 bytes added back rotate the saved GPRs.**
  Seen here: PasswordEntryUpdate without its `DecodePassword` inline; `PAD_STACK(4)`, an unused local, a used local or a second inline all rotated r29-r31, and its `TODO` lists what was tried.
- **A named local that only holds an inline's result until one use keeps a slot**: copy propagation replaces its use with the result, as for the copies above.
  Seen here: `spinA = sqrtf(...); ... spin = spinA + spinB;` made the frame 8 bytes too big with every instruction right; `spin = sqrtf(...); ... spin += sqrtf(...);` matched, and so did the rider anchor's `oldPos` and `oldVel`, declared in its macro's block (UpdateJetSkiAfterMove).
  A later web of a reused variable is a compiler temp and keeps no slot, which is why reusing the anchor's two locals for the speeds matched too.
  The other way, such a local fills a frame that is short: `hipWidth = sqrtf(...); dims.unk1C = 0.5 * hipWidth;` and the same for `unk18` gave the 8 bytes that ComputeRiderSegmentLengths was short and fixed most of its int-to-float slot offsets (402 to 212 on the try_variants scale), where `dims.unk1C = 0.5 * sqrtf(...);` had no slot.
- **A loop counter passed to a narrower inline parameter** costs frame space.
  Seen here: wrTransition's WaveWipe had a frame 0x10 too big with `for (s32 i...) GXPosition1x8(i);`; writing the 4 vertices out (or a `u8 i`) matched.
- **A `GXColor` local passed by value keeps an unused slot where it is declared**, and the argument copy goes at the bottom of the frame.
  Seen here: the "4 unknown bytes" between `tmp` and `camForward` were `fogColor2` declared there, with no padding needed (DrawLighthouse).
  Try this first for the other unexplained 4-byte gaps with GX colors.
  It didn't help in DrawFreeRoamMap, where the gap was the slot of scalar locals declared there (see [stack-layout.md](stack-layout.md)).
- Each int-to-float conversion site reserves 8 bytes (SMS).
- **A ternary assigned to a local costs a 4-byte slot**: `sx = scaleX <= 0.0f ? 0.1f : scaleX;` twice made the frame 8 bytes too big, and the same as `if (scaleX <= 0.0f) { sx = 0.1f; } else { sx = scaleX; }` matched, 126 wrong lines to 20 (DrawSpriteScaledCenteredTinted).
  The branch order is the same both ways, so the frame is what tells them apart.
  The ternary's result is a temp (`ECOND` in `IrOptimizer.c`), copied into the local; copy propagation removes one of the two, and the removed one keeps its slot (see "Unused locals" above).
  The same ternary stored to a global or a field costs nothing (measured in a test file), so it is the copy into a local that costs.
  In an inline helper each expansion pays it: `step = diff > 0.0f ? speed : -speed;` cost each of UpdateHeadIconGridAnim's four slides 4 bytes (frame 0x30 against 0x20, every instruction right), and `if (diff > 0.0f) { step = speed; } else { step = -speed; }` in StepToward matched (46 wrong lines to 0), while DrawTurboMultiplayerHUD's call needs the ternary's slot (0 to 80 with the if/else, frame 8 bytes short; it has a `PAD_STACK(4)` instead of a second helper).
  The ternary with a `double` constant in DrawSpriteScaledOnWater (`lfd`, then `frsp` after the merge) does match as a ternary.
- **A clamp ternary chained into a global's assignment costs no slot, and neither does a chained `sqrtf` result.**
  Seen here: in a block written twice (an inline helper called twice scores the same), `AnimalTargetX = len = len < 0.01f ? 0.01f : len;` and `AnimalRefPlayerSpeed = speed = sqrtf(...);` made the frame 0x10 smaller (the right size) than the same as separate statements, 52 wrong lines to 4 by try_variants; either one alone changed nothing (UpdateAnimals).
- **An inlined function with a return value costs 8 bytes per expansion**, even when its result is stored at once.
  Seen here: `PausePulseColor` fixed the frames of wrPause's draw lists, and the one with three expansions (`DrawStuntModePauseMenuList`) matched with no padding.
  A body of a single `return expr;` can cost only 4 bytes; the result in a named local (`u32 color = expr; return color;`) costs the 8.
  Several `return`s that merge cost nothing: the result temp is assigned in each branch and stays live at the join, so it gets a register (`if (a > 2) return 2; return a;` in a test file, and StepToward's three `return`s in UpdateHeadIconGridAnim).
  Seen here: wrMainMenu's `MenuPulseColor` written as `return ...;` left DrawCharacterCustomize 8 bytes short with two expansions (53 wrong lines to 49), and with `color` it matched, as did DrawCharacterCustomizeFadeOut and, with three expansions, DrawMultiplayerCharSelectCustomizePanel (271 to 0).
  An inline that only moves the frame proves little: in UpdateRiderJointSpringsMaybe, four different invented inlines each fixed the frame by the same 8 bytes (444 to 402) and nothing else.
  Better evidence is an inline that fixes the frame and the code: a flag built in `r3` and copied with `extsh` into a saved register is an `s16` result of an inline that worked on a `BOOL`; `static s16 IsBeached(JetSki*)` with `canBeach = beached = FALSE;` inside gave both the frame and the copy (UpdateCourseOutCountdown, 34 wrong lines to 27).
- **A pointer local that only feeds one load can cost 8 bytes of frame.**
  Seen here: `key0 = &mat->keys[k0]` and `key1` in a block, each read once, put 8 bytes between the argument copy and the first `Mtx`; without them every slot lines up (SetAnimatedMaterialTextures).
  A loop pointer read a few times can too: `cam = &Cameras[i];` with five reads of `cam->` kept a 4-byte slot that pushed the int-to-float slot 8 bytes up, and `Cameras[i].camPos.x` at each use gave the original's frame (UpdateWrongWayArrow, 30 wrong lines to 16); `ctx = &RaceContexts[i];` in the same loop keeps one too, which the original's frame has room for.
- **To find which scalar locals own a hidden slot, move a `Vec` (or any address-taken local) through the declaration list and watch its offset**: it moves up by 4 each time it passes a local that has a slot, and stays put past locals that live only in registers (UpdateWrongWayArrow: only `ctx` and `cam` of its 15 locals had one).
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
  Each block-scope `f32 dist = sqrtf(...)` also keeps its own 4-byte slot, so three of them in different blocks made the frame 8 bytes too big; one `f32 dist;` at the top, reused by the three blocks (with their `dx`, `dy`, `dz`, which also gave the original's float registers), matched (PrepareRacerAheadIndicator, 20 wrong lines to 2).
  The other way, a fresh local for a root used several times can be 8 bytes too big: `h = sqrtf(heightSq / perpLenSq);` with three uses of `h` had every instruction right but a frame 8 bytes too big, and `h = heightSq / perpLenSq; h = sqrtf(h);` gave the frame but added an `fmr` and a branch around the root.
  Reusing a variable that is dead there, `t = sqrtf(heightSq / perpLenSq);` (a later web, so a temp), gave both, and removing the then unused `f32 h;` was needed too: an unused declaration keeps its slot (SolveTwoBoneIkMaybe, 27 masked wrong lines to 11).
  `len = sqrtf(x * x + z * z); if (len != 0.0f) { x /= len; z /= len; }` is a normalize; `if (len != 0.0f)` gave the original's `fcmpu 0.0, len`.
- **An `s16` field compared to a float and also read into a float local** is converted twice, and each conversion reserves its own 8-byte slot: `y = p->posY; if (p->posY > 40.0f + water) y += 40.0f;` (UpdateGhostAnimal).
- **A named result of an inlined call explains 8 bytes of frame**: `int idx = AddMusicTrack(path); return idx;` matches with no padding, where `return AddMusicTrack(path);` is 8 bytes short (RegisterMusicTrack).
  This is the "call result that should have a name" case above.
  The frame can come out short only once the statements are in the asm's order (UnknownMenu6Draw, a fabricated `static inline s32 MenuBlinkCounter(void)`).
  A ternary macro's result needs a name too: `dist = ABS(...); return dist / len;` (DistPointToLine2D).
- **Two float-to-int conversions computed before an `if`, as statements, made the frame 0x10 bigger** than the same conversions inside the condition.
  Seen here: `oldBars = before / 15.0f; bars = after / 15.0f; if (amount > 0 && oldBars != bars && ...)` matched the frame (0x30 to the original's 0x40) and the order of the `fctiwz`s, 64 wrong lines to 14, where `bars = after / 15.0f; if (amount > 0 && (s32)(before / 15.0f) != bars && ...)` converted `before` after the test (AddTurboMeter).
  Computing `bars` first, then `oldBars`, got 20.
- **A constant-count loop of float-to-int stores, fully unrolled, gives the same instructions as the statements written out, but other conversion slots.**
  Seen here: `for (j = 0; j < 7; j++)` over seven `SfxGroup*` fields, five `fctiwz` stores each, made a frame of 0x1B0; the 35 statements written out made 0x1A0 (original 0x1B8, not solved), with identical instructions apart from `r1` offsets (UpdateRaceSfx).
- **Inline return values, measured by turning each helper into a macro.**
  Seen here: ProcessJetSkiInput_800948e0 had a frame 0x10 too big with every instruction matching; each of `IsTrackedRiderAnim` and `RiderAnimLastFrame` cost 8 bytes as a `static inline`, and with both as macros (the same text as writing the expression out) the function matched.
  `IsRaceOverAnim` stayed an inline: the original's frame has room for exactly one, which is a way to tell which helpers can be real functions.
- **An array local is scalarized into registers unless its address escapes.**
  But an array local reserves its slot even when it lives in registers: `f32 d[2]` where ours had `f32 dx, dz` fixed a frame 8 bytes too small (UpdateCameraShotTriggers, 40 to 0).
  A struct local does the same: a `Vec e` in place of `f32 ex, ey, ez` gave the same instructions and registers and filled a 12-byte gap that a `u8 _[12]` stood in for (BendLegForLeanMaybe).
  Vec locals can change the code too: six `Vec` in place of float triples filled 0x48 of the 0x50 bytes that WavePatch_ComputeWaterReflectionTexCoords was short and gave the original's order of two `fdivs`, which `PAD_STACK(0x50)` with the floats didn't (261 wrong lines to 233).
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

What to do with a frame difference:

1. Remove every pad and probe first: a pad sets the frame, so a correct candidate measures worse than it is.
2. Count the missing bytes and find where they are by lining up every `r1` access of both sides.
3. Look for a cause with other evidence: a `static` helper that would explain other differences too, a sibling function written the same way, a leftover local like QvInitDynamicNODVDLOAD's.
4. If nothing explains it, write unknown padding as `PAD_STACK(n)` (`include/placeholder.h`, from melee), which goes after the declarations and so gets the lowest address.
   Where it has to go first, declare `u8 _[n];` as the first local (DrawPtclObj).
   Both are placeholders that say "we don't know": find them with `grep -rn 'PAD_STACK\|u8 _\['`.
   Only name a local when there's a reason to think it existed, with `// unused, needed for the stack frame size`.
