# Inline expansions and the stack frame

What each inline expansion reserves in its caller's frame, and how to tell a real helper from one that only fills the frame.
Split from [stack-frame.md](stack-frame.md), which has the frame arithmetic, the method and the slots of plain locals.
When to inline at all is in [inlining.md](inlining.md).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

- [What an expansion reserves](#what-an-expansion-reserves)
- [A frame too small: a missing inline](#a-frame-too-small-a-missing-inline)
- [Return values](#return-values)
- [A frame too big: one inline or one local too many](#a-frame-too-big-one-inline-or-one-local-too-many)
- [Evidence for a helper](#evidence-for-a-helper)

## What an expansion reserves

MWCC keeps the slot of each temp of an expansion, even when the optimizer removes every instruction that used it (seen here in the cases below): slots are given to every object left without a register after optimization (`allocate_registers_and_local_slots`), and where they go is in "How MWCC lays out the frame" in [stack-layout.md](stack-layout.md).
An expansion makes a temp for each argument that is an expression (not a plain variable), for the return value when there is one, and for each named local in the inlined body.
Not every temp keeps a slot: one that lives in a register has none, and an argument that is a constant, or a local whose address is not taken, is substituted with no temp at all (`setup_inline_locals_and_arguments` in `CInline.c`).
So is an expression of those, arithmetic on locals and constants with no memory read, call or assignment (`fn_00513910`), when the body doesn't assign the parameter or take its address.
Seen here: `CopyTexel(data, width, x expression, y expression, tmp + i)` made no temp and no slot for `x`, `y` or `src`, where a `u8 value` parameter given `tmp[i]` (a memory read) made a 1-byte temp that changed the frame (WaveLinearizeTexData).
A global read passed as an argument does keep one when it is converted to the parameter's type: its temp is a copy that the optimizer folds away.
A global of the parameter's own type is substituted like a local: an inline's `s16 index` passed `WeatherOrRaceIndex` (an `s16`) made no slot (DrawExhibitionCourseSelect, measured, not kept).

Seen here (wrMainMenu, measured, not kept):

- `static inline void SetMenuFadeAlpha(s32 alpha) { MenuFadeAlpha = alpha; }` cost 4 bytes per `SetMenuFadeAlpha(MenuFadeInOutVar)` and nothing for `SetMenuFadeAlpha(255)`.
- Inline sprite helpers called with `Table[i]` and `x + 83` cost little or nothing.
- An inline's `s16 w = 389; s16 h = 279;` left no slot, unlike the same locals in DrawMaskedFrameBufCopy's own body (see "Locals that keep a slot" in [stack-frame.md](stack-frame.md)).

- **An inlined function's local gets an object only when its body names it, and then keeps the slot even if no code is left; one it never names costs nothing.**
  So the dead locals that fill a plain function's frame vanish when the function is inlined, while locals that are only written, or read once and folded away, stay.
  `setup_inline_locals_and_arguments` (`CInline.c`) makes an object only for the locals marked used when the body was saved, and any reference marks one, even a store or `(void)x;`.
  Measured in an inlined copy of the weather drawing: `step = 0; x = 0; iconX = 83;`, never read, each kept a slot; `u32 color = 0xBEF7FEFF;` stored to `color1` and `s16 icon = WeatherIconDescriptors[weather];` stored to `descriptor` kept one; `x = 0; iconX = 83;` read in `x + iconX`, or `s32 nameX = 64;` passed to the draw call, kept none.
  So `PAD_STACK` stands for nothing in an inlined function (FindSndFileOffset's `PAD_STACK(8)` is right in its own frame and in neither caller's), and `PAD_STACK_INLINED` (`placeholder.h`) names its array to keep the bytes.
  Seen here: the four course selects that draw the idle weather (DrawStuntModeCourseSelect, DrawMultiplayerStuntModeCourseSelect, DrawFreeRoamCourseSelect, DrawExhibitionCourseSelect) had 0x24 to 0x2C bytes of dead objects under CopyMovieFrame's `rect`, where no `PAD_STACK` could go.
  They are the locals of a static `...CourseSelectWeather` function that `-inline auto` expanded, the idle sibling of the `...WeatherFadeIn` functions, with the fade-ins' frame mirrored: their unknown 0x1a bytes under `weather` and 4 above `waves` are over `weather` and under `waves` in the callers.
  The helper with `u32 color` (the 4 bytes) declared before `waves` and `weather` and `PAD_STACK_INLINED(0x1a)` after them matched all four (13, 15, 11 and 11 masked wrong lines to 0); the stunt pair also needed GetStuntModeCourseEnv's `s16 difficulty` parameter (passed `GameKind.difficulty`), whose temp keeps 2 bytes.

- **The calls inside an inlined helper get their slots below every slot of the function's own inlined calls.**
  The helper is expanded with the other calls written in the function, and the calls in its body one pass later (the pass ladder in [inlining.md](inlining.md)), so their objects are made last and get the lowest addresses.
  So one inline's slots below all the others', out of source order, can mean that its call was in a helper.
  Seen here: in BuildRegularPose the speed's `sqrtf` and `AbsF` slots are the lowest of the 22 inline slots in the original, and the highest written in place; a fabricated `static inline f32 RiderYawBlend(JetSki* jetSki)` around the speed put them at the bottom, and its result slot at the top, where the original has an unaccessed slot too.
- **A struct passed by value in the function's own body gets its copy's slot over every inline slot; moved into an inline helper, the copy is made at the expansion, among the slots of the inlined calls around it.**
  Written in place, the copy is made when the statement is parsed, before any expansion, so the copies of several such calls sit together at the top, in source order.
  A macro keeps them there, since its text is parsed in place; passing the struct to the helper by value instead of by pointer adds a slot of its own.
  Seen here: wrGuiDrawText's draw functions pass a `GXColor` to `GXSetChanMatColor` in three setup blocks each, with the three copies at the top of the inline slots; inline setup helpers taking `GXColor*` moved each copy down among the `GXPosition2s16` and `GXTexCoord2f32` slots of the glyph loop before it, and `SETUP_TWO_TEXTURE_FONT`/`SETUP_ONE_TEXTURE_FONT` macros matched.
  Putting the glyph quads in inline helpers too pushes their `GXPosition`/`GXTexCoord` slots one pass later, under the copies, and DrawText then matched with inline setup helpers; but DrawTextRightAligned and DrawTextCenteredX have the slot of an inlined `GetGlyphStringWidth` result under the three copies in the original, which only copies made at parse time give, so the setups stay macros.
  In the same functions, measured: quad helpers taking only plain variables (`DrawGlyph(x, y, height, advances, g, uv)`) matched; one taking `advances[*g]` as an argument kept a slot for it in each expansion; a constant `BOOL twoTextures` parameter around the second `GXTexCoord2f32` broke all six functions; and a helper for the whole glyph loop, which assigns to its `x` and `g` parameters, left an `mr` from the caller's variable each time, since MWCC only merges copies between its own temporaries ("copies between two virtual registers merge only inside r39..r225" in `mwcc_explain.py`).

## A frame too small: a missing inline

**A frame that is too small usually means a missing inlined helper**, or a deeper chain of them, and rarely a missing local.

- **Slot counts can suggest an inline's locals.**
  Seen here: counting 4 bytes per named local, 4 per expression argument and 8 for a return value, a getter (5 locals + return = 0x1C) and a setter (5 locals + 1 argument = 0x18) gave the original frames of UpdateBlurWaveform and UpdateSpectrum.
  The helpers are still guesses.
  Update's frame is the same with or without the helper, so it doesn't rule one out there.
- **The arguments of an inline that is there can be expressions in the original, not locals.**
  Seen here: CpuComputeAimPoint's four auto-inlined `CheckPointOrientation` calls with `px`, `rightX`... locals gave a frame of 0x68 against the original's 0x128.
  The same calls with `CpuJetSki->position.x` and `CpuBuoyArray[CpuRaceStruct->targetNodeIdx].linePoint2.x + 120.0f * ...` written in the arguments gave 0xD8 and took it from 194 wrong lines to 28.
  The last 0x50 were named locals in the inlined body: `CheckPointOrientation` written with `dax`, `daz`, `dbx`, `dbz` and `cross` (4 bytes each, times 4 expansions) gave the original's frame, and its standalone code didn't change (28 to 24); `cross` alone added 0x10 and the four deltas 0x40.
- **An inline whose loop is fully unrolled still costs its counter's slot.**
  Seen here: `static inline void ResetTopSpeedPoints(void) { s32 i; for (i = 0; i < 5; i++) SmthTopSpeedPoints[i] = 0; }` filled the 16 missing bytes of both GoToCharacterSelectMenu and GoToMultiplayerCharacterSelectMenu, where each had a `PAD_STACK(16)`.
  The loop written in place matched only the first: the second already uses its own `i` in a register, so the reused counter left no slot.
- **In a function that others inline, an unused local costs each caller a slot only when it has an initializer.**
  Seen here: ComputeSaveChecksum is inlined by UpdateMemCardSaveStateMachine, InitCardSaveFile and CreateNewSaveInSlot, which were all 8 bytes short with its loop bound written `size * 8`; an unused `s32 numBits = size * 8;` matched all three (and the function itself), while `s32 numBits;` alone changed nothing.
- **An inlined helper that assigns to one of its parameters costs each expansion a slot.**
  The expansion can't use the caller's variable for a parameter that the body changes, so it makes a copy.
  Seen here: `SetTickDelta(section, deltaTime)` written as in musyxD.a, with `deltaTime = (deltaTime << 8) / 1000;` before the tick delta, matched seqHandle's frame (0x50 to the original's 0x58; it inlines SetTickDelta twice) and musyx.a's RewindMTrack, while the helper itself matched in either spelling.
  The new slot also moved HandleTrackEvents' `loopFlag` up by 4, which `GetGlobalEvent` written as its musyx.a copy (`if ((ev = section->globalEventRoot) != NULL && ...)`) took back: the whole seq.c then matched.
  So when the helpers match their library copies and only the callers' frames are off, try the debug build's exact form of each helper.
- **4 unexplained bytes per `sinf`/`cosf` call fit a one-parameter inline wrapper around each call, with the radians as its argument.**
  Seen here: `static f32 Sin(f32 x) { return sinf(x); }` called as `Sin(3.14159f * shot.yaw / 180.0f)` made UpdateCameraMode3 (which needed `PAD_STACK(0x18)`), UpdateCameraMode10 (`PAD_STACK(0x14)`) and UpdateCameraMode14 (21 wrong lines to 0, frame 0x18 short) match, five calls each.
  A wrapper that takes degrees, `SinDeg(shot.yaw)`, also fixes the frame, but loads the field before the `3.14159f` constant, where the original loads the constant first.
  The wrapper's real name and why it existed are unknown, so it is marked `// fabricated`.

## Return values

- **An inlined function with a return value costs 8 bytes per expansion**, even when its result is stored at once.
  Seen here: `PausePulseColor` fixed the frames of wrPause's draw lists, and the one with three expansions (`DrawStuntModePauseMenuList`) matched with no padding.
- **A body of a single `return expr;` can cost only 4 bytes; the result in a named local (`u32 color = expr; return color;`) costs the 8.**
  Seen here: wrMainMenu's `MenuPulseColor` written as `return ...;` left DrawCharacterCustomize 8 bytes short with two expansions (53 wrong lines to 49), and with `color` it matched, as did DrawCharacterCustomizeFadeOut and, with three expansions, DrawMultiplayerCharSelectCustomizePanel (271 to 0).
- **The result temps of a `return expr;` inline go under every inline slot, but over the temps that the IR optimizer makes (loop unrolling's counts, hoisted invariants).**
  Lowering the IR makes them (one for the result when it reads memory or calls, one more when an argument is an expression), after all inlining and before the optimizer passes; dead after optimization, they keep their slots.
  So unexplained bytes under the lowest inline slot point to such an inline, or to one nested in a helper, and a `PAD_STACK` can't go there.
  Seen here: UpdatePlayerStuntModeProgress's `sqrtf` slot was 4 bytes too low, over the unroller's iteration count; `bonus = TimeBonusTenths(ctx, fracMs);`, a fabricated `return (ctx->stuntModeRemainingTimeMs + fracMs / 2) / 100;` inline called after the `sqrtf`, put a lowering temp between them and every `r1` offset right, with `PAD_STACK(16)` down to 8.
  The reverse can't be done this way, since every object made before the optimizer goes over its temps: for a slot one word too high over them, look for a parameter too many, whose slot is under them (DrawJetSkiShadow's `sqrtf`, see Parameters in [stack-frame.md](stack-frame.md)).
  Seen here: `static inline double SlipScale(JetSki* jetSki, f32 k) { return 1.0 - k * fabsf(jetSki->sideSlipMaybe); }` (fabricated) for the same expression in ApplyRiderBobMaybe and BuildRegularPose put 8 bytes at the bottom of each frame: ApplyRiderBobMaybe matched without its `PAD_STACK(8)`.
  An argument that is an expression read once in the body leaves its own slot among the inline slots, as the expansion's parameter; read twice or more it stays in a register (a `Mix(a, b, t)` for BuildRegularPose's blends, measured).
- **A `return expr;` inline nested in another inline, with variables for arguments, leaves its parameters' slots under every inline slot too, with its IR temps: 0x10 for two parameters.**
  Its parameters are copies that propagation empties, so they keep slots, and a nested expansion's objects go under all the outer ones.
  A helper called in plain statements (`t = 1.0f / sqrtf(LenSq(dx, dy, dz));`) left nothing, and one called in an `if` condition or in the block of that `if` left one 4-byte IR temp per call.
  The doubles among the IR temps are 8-aligned, so 4 bytes more can move the frame by 0 or 8.
  Seen here: `speed = MaxF(speed, minSpeed);` in the fabricated `RiderYawBlend` (0x10), with `LenSq(dx, dy, dz)` for the sums of squares (the four calls in the two `if` blocks of the shoulder loop, 0x10), filled BuildRegularPose's last 0x20 bytes with the same code (289 wrong lines to 244, every `r1` offset right), where `PAD_STACK(0x20)` could only go over the inline slots.
  `LenSq(rest.x, rest.y, rest.z)` on a `Vec`'s fields leaves a parameter slot per field among the inline slots instead: a field read once is an expression argument.
- **Several `return`s that merge cost nothing**: the result temp is assigned in each branch and stays live at the join, so it gets a register (`if (a > 2) return 2; return a;` in a test file, and StepToward's three `return`s in UpdateHeadIconGridAnim).
- **What a value inline leaves, measured in a test file with the explain compiler** (`TstI[0] = Get(x);`):
  a body of one `return expr;` leaves one dead IR lowering temp per call;
  a body with any other statement (a local with an initializer counts) leaves two for the first call in a statement and one for each further call in the same statement;
  a named result (`t = expr; return t;`) keeps its own slot on top of those two;
  a result assigned in an `if`/`else` leaves one dead "inlined result" object instead.
  The temps have the return type's size, so a `u8` result makes 1-byte temps that share a word.
  Seen here: AudioVisualizerGetTexelFx returning its `u8` texel left DrawTexturedSpan 8 bytes short; returning an `int` through a named `texel` gave the original's frame (74 wrong lines to 69, registers only), and the `int` alone or the local alone did not.
- **A value inline called as the whole condition of an `if` leaves no result object; the same call in a ternary or an assignment leaves one dead "inlined result" slot per call.**
  `try_inline_statement` (`CInline.c`) expands a call that is the whole statement expression (`if (f(x))`, not `if (!f(x))` or `x = f() ? a : b`) with no result temp, when the body has one `return` at its end; `expand_inline_calls` makes one for every other call.
  Seen here: UpdateJetSkiGroundTracks's eight `b = HullPointLeavesTrack(...) ? bit : 0;` made its frame 0x10 too big; five of them as `if (HullPointLeavesTrack(...)) { b = bit; } else { b = 0; }` gave the original's frame and every `r1` offset (155 masked wrong lines to 129, registers only), with a fabricated `return expr;` inline for the one slot under `sqrtf`'s; it matched with test 7 through `HullPointTrackBit`, a copy of the helper's body that returns the bit from a branch, since a wrapper that calls the helper stays a `bl` (over `can_inline`'s limit for a nested expansion).
- **A `void` inline that writes its result through a pointer (`f(cam, &dist)`) leaves no result object, and the local stays in a register with no slot.**
  `expand_inline_calls` makes a result temp only for a non-`void` inline, and the pointer parameter is substituted with `&dist`, so `*dist = ...` in the body becomes a plain assignment.
  So when the original's locals sit below dead words that a value inline's result slots would explain, those words are not inline objects (an inline's objects always go under every declared local, block-scope ones too): look for named locals that keep a slot, and for helpers that return through a pointer.
  Seen here: UpdateJetSkiLodsAndViewMatrices had `m` and `t` 8 bytes too high, under its two `dist = GetJetSkiDepthAndHidden(...)` result slots; the helpers made `void` with an `f32* dist` parameter left the frame 0x10 short with the same code, and `f32 farDist = 1000.0f; f32 midDist = 250.0f; s32 numParts = 20;` (constant locals in compares, see "Locals that keep a slot" in [stack-frame.md](stack-frame.md)) declared above `m` matched it (5 wrong lines to 0).
  The fabricated inline that held `m` and `t` had given every `r1` offset but its loop counter other registers, since an inline's local is numbered before the loop's induction values, where a later web of the function's `i` is numbered after them.
- **An inlined function's return type changes its IR lowering temps: `int` against `s32` (`long`) left 4 bytes more per call.**
  The temps sit under the `sqrtf` slots, so the slots above them can be right and the frame still short.
  Seen here: CheckPointOrientation returning `int` and with no `cross` local (both spellings match it on its own) gave CpuComputeAimPoint's frame, 0x10 for its four inlined calls; `s32` was 0x10 short, and the `cross` local put 0x10 too many above the `sqrtf` slot.
- **A named result of an inlined call explains 8 bytes of frame.**
  Seen here: `int idx = AddMusicTrack(path); return idx;` matches with no padding, where `return AddMusicTrack(path);` is 8 bytes short (RegisterMusicTrack).
  The frame can come out short only once the statements are in the asm's order (UnknownMenu6Draw, a fabricated `static inline s32 MenuBlinkCounter(void)`).
- **`T x = f();` vs `T x; x = f();`** (SMS): with `f` inlined, the first form builds the result in a temp and copies it, so it costs one more object.
  Frame one object too big: look for an initialization to split; too small: look for a call result that should have a name.
- **To measure what each helper's return value costs, turn it into a macro** (the same text as writing the expression out).
  Seen here: ProcessJetSkiInput_800948e0 had a frame 0x10 too big with every instruction matching; each of `IsTrackedRiderAnim` and `RiderAnimLastFrame` cost 8 bytes as a `static inline`, and with both as macros the function matched.
  `IsRaceOverAnim` stayed an inline: the original's frame has room for exactly one, which is a way to tell which helpers can be real functions.

## A frame too big: one inline or one local too many

**A frame that is too big usually means one inline too many.**

- **Or one local too many in the inline.**
  Seen here: GetCubicBezier's `f32 u = 1.0f - t;` cost each expansion a 4-byte object, and writing `(1.0f - t)` at each use put the stack objects of UpdateCameraMode1 and 12 at the original's offsets (6 wrong lines each to 0).
  The standalone GetCubicBezier then computed `3.0f * t` before `1.0f - t`, and declaring `b0` before `threeT` matched all three.
- **A ternary assigned to a local in an inline costs each expansion a slot** (see "Ternaries" in [stack-frame.md](stack-frame.md)).
- **A loop counter passed to a narrower inline parameter costs frame space.**
  Seen here: wrTransition's WaveWipe had a frame 0x10 too big with `for (s32 i...) GXPosition1x8(i);`; writing the 4 vertices out (or a `u8 i`) matched.
- **A float-to-int conversion in an inline costs each expansion its own conversion slots.**
  Seen here: wrMainMenu's six copies of the submenu item colour (`r = 255.0f * (1.0f - t) + 80.0f * t;` for `r`, `g`, `b`) as one `static inline` helper kept every instruction but grew MainMenuSubmenuDraw's frame by 72 bytes (12 per expansion), so the original wrote them out.

## Evidence for a helper

- **An inline that only moves the frame proves little.**
  Seen here: in UpdateRiderJointSpringsMaybe, four different invented inlines each fixed the frame by the same 8 bytes (444 to 402) and nothing else.
  A 2-argument inline `RandRange(min, max)` fixed UpdateFireworks' frame (170 to 34), but it loaded `max` before the `rand()` call, which the original doesn't; the real fix was in its float locals (see [stack-frame-floats-loops.md](stack-frame-floats-loops.md)).
- **Better evidence is an inline that fixes the frame and the code.**
  Seen here: a flag built in `r3` and copied with `extsh` into a saved register is an `s16` result of an inline that worked on a `BOOL`; `static s16 IsBeached(JetSki*)` with `canBeach = beached = FALSE;` inside gave both the frame and the copy (UpdateCourseOutCountdown, 34 wrong lines to 27).
- **The helper can fix the colouring too, since its temps rank after the named locals.**
  Seen here: PasswordEntryUpdate was 8 bytes short with its pool base, a saved value and a constant rotated in `r29`-`r31`, and `static inline s32 DecodePassword(char* code, u8* data) { s32 size = strToData(code, data, 8); return DecryptData(data, size); }` fixed both (30 masked wrong lines to 4).
  A parity helper or `PAD_STACK(8)` fixed only the frame, and the same helper without the `size` local neither.
  A helper that fixes many registers can still be a stand-in: in UpdatePlayerRaceProgress, the flag test as a `return 1;`/`return 0;` inline took 350 masked wrong lines to 92 and later to 22, but the match has the test in place with a dead read of `player + 1` elsewhere in the function (see [dead-values.md](dead-values.md)).
- **A second pointer to an element that the function already points at (`add r5, r24, r4` again on the same base and offset), used for one block, is an inline that takes `&array[i]` as its argument.**
  Seen here: UpdatePlayerRaceProgress's start line test as a fabricated `static inline s16 IsWithinLine(Buoy* buoy, f32 x, f32 z)` called as `IsWithinLine(&buoys[StartFinishBuoyIndex], PlayerX, PlayerZ)` replaced a pointer local set a second time, and its parameter and local slots put the last `sqrtf` slot at the original's offset; with `PAD_STACK` for the rest, every `r1` offset came right (85 masked wrong lines to 47, registers only).
- **The best evidence is a function that the TU already has, or code repeated in sibling functions.**
  Melee's 2026 cleanups, done after its code was fully matched, removed most of its `PAD_STACK`s, duplicate locals (`Fighter* fp2`, `fp = fp = ...`) and register hacks this way, with the output still byte-identical: a call to a function of the same file that MWCC inlines (`un_80321CA4`, `ftKb_SpecialN_800F5B5C`, `mnDiagram_GetNameByIndex`; melee#3555, #3576), or one inline for a block that two functions repeat, which fetches its own pointer from its argument (melee#3422, #3625, #3551).
  So before `PAD_STACK` or a new helper, look in the TU for a matched function whose body is a span of the stuck one, and in its sibling functions for the same block.
  Not every repeated block is one: InitWallCollisionGrid's offsets read through an inline with output parameters, or stored by one shared setter with the four globals passed by address, gave 4 to 13 wrong lines against 2 (2026-12-07).
