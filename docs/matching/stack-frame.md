# The stack frame

What sets the frame size, how to find the slot that differs, and which locals, parameters and aggregates reserve one.
What inline expansions cost is in [stack-frame-inlines.md](stack-frame-inlines.md).
Float conversions, square roots and loops are in [stack-frame-floats-loops.md](stack-frame-floats-loops.md).
Where the slots sit (declaration order, padding, unexplained gaps) is in [stack-layout.md](stack-layout.md).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

The frame is the last thing to fix, and a frame match alone is not evidence (see Fakematches in `../../CLAUDE.md`).

- [Frame arithmetic](#frame-arithmetic)
- [What to do with a frame difference](#what-to-do-with-a-frame-difference)
- [Where to look first](#where-to-look-first)
- [Locals that keep a slot](#locals-that-keep-a-slot)
- [Ternaries](#ternaries)
- [Pointer locals](#pointer-locals)
- [Parameters](#parameters)
- [Structs and arrays](#structs-and-arrays)
- [Not solved](#not-solved)

## Frame arithmetic

`frame = round8(8 + round8(outgoing arguments) + round8(locals) + 4 × saved GPRs) + 8 × saved FPRs` (`StackFrameEABI_FinalizeLayout` in refs/mwcc; the outgoing argument area is 0 unless a call passes arguments on the stack).
Because of the rounding, one 4-byte slot can change the frame by 8 or by 0.
Seen here: removing an unused 4-byte local from five functions changed nothing.
An 8-byte local is aligned to 8, so it can fill a gap that one more 4-byte local can't.
A 4-byte gap between the highest local and the saved registers is rounding, not an object.
Compare local offsets from the **top** of the frame, not from `r1`.
Which object goes where is in "How MWCC lays out the frame" in [stack-layout.md](stack-layout.md).

## What to do with a frame difference

1. Remove every pad and probe first: a pad sets the frame, so a correct candidate measures worse than it is.
2. Count the missing bytes and find where they are by lining up every `r1` access of both sides.
   `tools/mwcc_explain.py <unit> <fn>` lists our frame slot by slot: each local, compiler object (`@1234`) and late temporary with its size and `r1` offset, and the saved register counts.
   It shows what fills our frame, not the original's, but it tells you whether a difference is a slot (and of what size) or saved registers.
3. To find which scalar locals own a hidden slot, move a `Vec` (or any address-taken local) through the declaration list and watch its offset.
   It moves up by 4 each time it passes a local that has a slot, and stays put past locals that live only in registers.
   Seen here: only `ctx` and `cam` of UpdateWrongWayArrow's 15 locals had one.
4. Look for a cause with other evidence: a `static` helper that would explain other differences too, a sibling function written the same way, a leftover local like QvInitDynamicNODVDLOAD's.
5. If nothing explains it, write unknown padding as `PAD_STACK(n)` (`include/placeholder.h`, from melee), which goes after the declarations and so gets the lowest address.
   Where it has to go first, declare `u8 _[n];` as the first local (DrawPtclObj).
   Give each `u8 _[n];` a `// TODO: unexplained frame space, like PAD_STACK` on its line, so it reads as unknown like `PAD_STACK` does.
   `PAD_STACK` is a block, so its array goes after the locals of the blocks before it: at the end of the function body it goes under the block locals of every macro or loop, where after the declarations it goes over them.
   Seen here: BuildRegularPose's 0x20 bytes at the bottom of the original's frame (under the inline slots, where `PAD_STACK` can't go: they were two `return expr;` helpers, see "Return values" in [stack-frame-inlines.md](stack-frame-inlines.md)); `PAD_STACK(0x20)` after the declarations left the six `BLEND_KEY_POSES_YAW` blocks' `BoneFrame`s 0x20 too low (313 masked wrong lines), at the end of the function it put them in place (289) but not the inline slots under them.
   Both are placeholders that say "we don't know": find them with `grep -rn 'PAD_STACK\|u8 _\['`.
   Only name a local when there's a reason to think it existed, with `// unused, needed for the stack frame size`.

## Where to look first

Ours is too small:

- a missing inlined helper, or a deeper chain of them ([stack-frame-inlines.md](stack-frame-inlines.md)),
- an inline whose arguments are written as locals where the original has expressions, or whose result has no name,
- an unused local, an unused parameter, or a literal that a person would have named,
- float scalars where the original has a `Vec` or an array,
- an int-to-float conversion site or a square root less ([stack-frame-floats-loops.md](stack-frame-floats-loops.md)).

Ours is too big:

- one inline too many, or one local too many in an inline,
- a ternary assigned to a local,
- a named local that only holds a value until its one use, or a pointer local read once or a few times,
- `T x = f();` with `f` inlined,
- a fully unrolled loop with its own counter, or a float local per block.

## Locals that keep a slot

Every local left with no register after optimization gets a slot (`allocate_registers_and_local_slots` in `refs/mwcc`).
Used scalars of 4 bytes or less get a register and no slot; unused locals, structs and scalars alike, get one.
"Used" means used after optimization, so a local whose uses copy or constant propagation removed keeps a slot too.

- **Where a slot that no instruction touches sits tells what kind of object it was**: see "How MWCC lays out the frame" in [stack-layout.md](stack-layout.md).

- **Unused locals.**
  Seen here: QvInitDynamicNODVDLOAD has a `DVDFileInfo` and a 4-byte local, left over from copy-paste.
  So deleting a "dead" local from a written function can break its frame: the warning `variable / argument 'x' is not used in function` is not a safe cleanup list.
  Seen here: removing an unused `Buoy* next` took InitBuoyArray's frame from the original's 0xF8 to 0xF0 (218 wrong lines to 272), and `PAD_STACK(4)` in its place scored 218 again; removing waveBG's unused `s32 sy` cost DrawRippledTileOverlay 665 to 684.
- **A large gap whose size is a natural array of the data can be an unused array.**
  Seen here: AdpDecodeStereo was 0x38 bytes short with every instruction right, no change to its inlined helper moved the frame, and an unused `s16 buf[28]` (28 samples per ADPCM frame) gave the original's frame (43 wrong lines to 38, registers only).
- **A call whose result the original throws away can be a local assigned from it and never read**: the call stays, the store goes, and the local keeps its slot.
  Seen here: UpdateRaceLogic calls `OSGetTime()` twice and drops both results (probably profiling whose output was removed); its frame was 8 bytes short, with the gap above the highest local, and `OSTime startTime;` declared first with `startTime = OSGetTime();` gave the original's 0x70 with the same instructions (251 wrong lines to 246).
- **A local that holds a constant keeps a slot**, since constant propagation removes all its uses.
  Seen here: `s16 w = 389; s16 h = 279;` with `x + w`, `y + h` in the quad's vertices gave the 8 bytes that DrawMaskedFrameBufCopy was short (7 wrong lines to 0, same instructions); `s32` and a separate assignment matched too.
  So for a frame a few bytes short, look for literals that a person would have named (sizes, counts).
  Not every use leaves the slot: a constant local passed to a real call, directly or as `x + c`, keeps none, and one used in an array index or a float passed to a call changes the code.
  Seen here: in DrawExhibitionCourseSelectWeatherFadeIn, named thresholds in `if (CharToCourseTransitionVal < slideEnd)`, a color stored to a field and an alpha stored to a global each kept a slot; `DrawSpriteTinted(sprite, nameX, nameY)` and `x + iconX` kept none; `WeatherIconSlideX[(s32)t - slideStart]` gave a `subi` instead of the folded offset, and an `f32 iconY` argument was kept in `f31` (wrMainMenu, measured, not kept).
- **A local whose only use is a copy into another variable keeps a slot.**
  Seen here: `n = i * NUM_NOZZLE_SEGMENTS * 3; for (j = 0, v = n; ...)` made DrawJetSkiNozzleJet's frame 8 bytes too big with every instruction matching, and `v = i * NUM_NOZZLE_SEGMENTS * 3` with no `n` matched.
- **A named local that holds a value until its one use keeps a slot**: copy propagation replaces the use with the value.
  Seen here: `spinA = sqrtf(...); ... spin = spinA + spinB;` made the frame 8 bytes too big with every instruction right; `spin = sqrtf(...); ... spin += sqrtf(...);` matched, and so did the rider anchor's `oldPos` and `oldVel`, declared in its macro's block (UpdateJetSkiAfterMove).
  A later web of a reused variable is a compiler temp and keeps no slot, which is why reusing the anchor's two locals for the speeds matched too.
- **A `Vec` local's member that is assigned an expression and read once keeps a 4-byte slot of its own, on top of the `Vec`'s 12**, and a pointer local that strength reduction replaces with a walked pointer keeps one too.
  So dead frame words next to dead `Vec` slots can be the members themselves: count them before filling the frame with something else.
  Seen here: UpdateJetSkiNozzleJet's 60 dead bytes are three `Vec`s of widening offsets (36), the five of their members that expression propagation folds into the stores (20) and `alpha`, emptied by its ternary (4); earlier sources had filled the same bytes with three `Vec` copies of the vertices, five ternaries and an indexed `texCoords`, and stayed at 86 wrong lines, registers only.
  The other way, such a local fills a frame that is short: `hipWidth = sqrtf(...); dims.unk1C = 0.5 * hipWidth;` and the same for `unk18` gave the 8 bytes that ComputeRiderSegmentLengths was short and fixed most of its int-to-float slot offsets (402 to 212 on the try_variants scale), where `dims.unk1C = 0.5 * sqrtf(...);` had no slot.
- **A float expression split into named locals can add slots** (`ax = 3*x; ...`); that, not padding, fixed UpdateRumbleFromImpacts' frame.
  A value computed before an earlier store doesn't need a local for the order: `keel * (along * dirZ)` is computed before the store to `vel.x`, but one-line assignments give the same order, and removing the locals took the frame from 0x60 to the original's 0x10 (ApplySubmergedHullKeelDamping).

## Ternaries

- **A ternary assigned to a local costs a 4-byte slot.**
  Seen here: `sx = scaleX <= 0.0f ? 0.1f : scaleX;` twice made the frame 8 bytes too big, and `if (scaleX <= 0.0f) { sx = 0.1f; } else { sx = scaleX; }` matched, 126 wrong lines to 20 (DrawSpriteScaledCenteredTinted).
  The branch order is the same both ways, so the frame is what tells them apart.
  The ternary's result is a temp (`ECOND` in `IrOptimizer.c`), copied into the local; copy propagation removes one of the two, and the removed one keeps its slot (see "Locals that keep a slot" above).
  The same ternary stored to a global or a field costs nothing (measured in a test file), so it is the copy into a local that costs.
  In an inline helper each expansion pays it: `step = diff > 0.0f ? speed : -speed;` cost each of UpdateHeadIconGridAnim's four slides 4 bytes (frame 0x30 against 0x20, every instruction right), and `if (diff > 0.0f) { step = speed; } else { step = -speed; }` in StepToward matched (46 wrong lines to 0).
  DrawTurboMultiplayerHUD's call needs the ternary's slot (0 to 80 with the if/else, frame 8 bytes short; it has a `PAD_STACK(4)` instead of a second helper).
  The ternary with a `double` constant in DrawSpriteScaledOnWater (`lfd`, then `frsp` after the merge) does match as a ternary.
- **A ternary macro's result needs a name too**: `dist = ABS(...); return dist / len;` (DistPointToLine2D).
- **A clamp ternary chained into a global's assignment costs no slot, and neither does a chained `sqrtf` result.**
  Seen here: in a block written twice (an inline helper called twice scores the same), `AnimalTargetX = len = len < 0.01f ? 0.01f : len;` and `AnimalRefPlayerSpeed = speed = sqrtf(...);` made the frame 0x10 smaller (the right size) than the same as separate statements, 52 wrong lines to 4 by try_variants; either one alone changed nothing (UpdateAnimals).

## Pointer locals

- **A pointer local that only feeds one load can cost 8 bytes of frame.**
  Seen here: `key0 = &mat->keys[k0]` and `key1` in a block, each read once, put 8 bytes between the argument copy and the first `Mtx`; without them every slot lines up (SetAnimatedMaterialTextures).
- **A loop pointer read a few times can too.**
  Seen here: `cam = &Cameras[i];` with five reads of `cam->` kept a 4-byte slot that pushed the int-to-float slot 8 bytes up, and `Cameras[i].camPos.x` at each use gave the original's frame (UpdateWrongWayArrow, 30 wrong lines to 16); `ctx = &RaceContexts[i];` in the same loop keeps one too, which the original's frame has room for.
- **`p = &Array[i];` in a loop body instead of a `p++` step can cost frame space.**
  Seen here: two loops of NameEntryUpdate written that way grew the frame by 8 bytes with the same instructions, so its `PAD_STACK` went from 0x18 to 0x10; removing the `key` pointer local once nothing used it needed 4 more (`PAD_STACK(0x14)`).

## Parameters

- **Unused parameters get a slot**, like unused locals.
  Seen here: salInitDsp was 8 bytes short as `u32 salInitDsp(void)` and matched with a `PAD_STACK(8)`; its caller hwInit passes it `flags` in `r3`, and `u32 salInitDsp(u32 flags)` with the parameter unused matched without the pad.
  So before a `PAD_STACK` in a function with no parameters, check the callers' `r3`..`r10` for an argument it ignores.
- **The parameters' slots are the lowest of the locals, under the optimizer's dead temps, so a parameter too many pushes those temps and every slot over them up a word.**
  The caller's argument registers can hold a value by chance: a constant that the caller loaded into `f1` for its own arithmetic is still there at the `bl`, and passing it as an argument gives the caller the same code.
  So a parameter that the callee never reads is a guess even when the caller sets its register.
  Seen here: DrawJetSkiShadow's `f32 height`, which DrawWater "passed" the `50.0f` left in `f1` from `top.y = 50.0f + pos.y`, had put its `sqrtf` slot a word too high (with the declared locals over it right); without it, and with one more local propagated away over the `sqrtf`'s slot, the function matched, with DrawWater unchanged.
- **Parameter types change the frame of a function that only passes its parameters on.**
  `int T(MB* b, int c, int r) { A(b, c, r); return S(b); }` gets a 0x20 frame on GC/1.0 to 1.2.5, and 0x18 with two parameters, or with `c` and `r` both `u8` or both `s16` (one `int` and one `u8` is still 0x20).
  The 8 bytes are a slot that the register colouring gives a spilled node (`InterferenceGraph.c` in refs/mwcc), with no spill code left.
  So `int` parameters can explain 8 extra bytes, and byte parameters 8 fewer.
  A byte parameter costs a `clrlwi` where it is passed on as an `int`, so the callee's prototype needs byte types too, and so do the callers' locals that they pass (an `int reply` gets a `clrlwi r5` before each call).
  Seen here: `TRKStandardACK` (0x18) matched with `u8 commandId, u8 replyError`, but `TRKMessageIntoReply` then needed `u8` parameters too, which took its frame from the original's 0x28 to 0x20; `PAD_STACK(8)` there matched the whole of msghndlr.c (the five `DSReplyError reply` locals became `u8 reply`).
  Melee's MetroTRK (v0.8) has enum parameters in both functions; ours is v0.5.

## Structs and arrays

- **A `Vec` local keeps its slot even when all its members live in registers**, so three `f32` locals for a vector can leave the frame short.
  Seen here: MTXLookAt2 was 8 bytes short (0x38 against 0x40) with `f32 rx, ry, rz` for the right vector, and `Vec right` with `right.x`... matched with the same instructions; the SDK's `C_MTXLookAt` has a `Vec vRight` too.
  The same for BuildAxisAngleRotationMtx's normalized axis made it worse: its frame already matched with `f32` locals.
  A `Vec e` in place of `f32 ex, ey, ez` gave the same instructions and registers and filled a 12-byte gap that a `u8 _[12]` stood in for (BendLegForLeanMaybe).
  `Vec` locals can change the code too: six `Vec` in place of float triples filled 0x48 of the 0x50 bytes that WavePatch_ComputeWaterReflectionTexCoords was short and gave the original's order of two `fdivs`, which `PAD_STACK(0x50)` with the floats didn't (261 wrong lines to 233).
  They can fix the colouring: `Vec p0, p1, p2` copied field by field from a triangle's vertices (`p0.x = verts[0].x;`...), in place of nine `f32`, filled 9 of UpdateJetSkiNozzleJet's 14 dead words and gave every callee-saved FPR the original's register (128 wrong lines to 108); the three `Vec`s were right and their contents were not (the function matched with them holding the offsets added to the vertices, see "Locals that keep a slot").
- **An array local reserves its slot even when it is scalarized into registers.**
  Seen here: `f32 d[2]` where ours had `f32 dx, dz` fixed a frame 8 bytes too small (UpdateCameraShotTriggers, 40 to 0).
- **A `GXColor` local passed by value keeps an unused slot where it is declared**, and the argument copy goes at the bottom of the frame.
  Seen here: the "4 unknown bytes" between `tmp` and `camForward` were `fogColor2` declared there, with no padding needed (DrawLighthouse).
  Try this first for the other unexplained 4-byte gaps with GX colors.
  It didn't help in DrawFreeRoamMap, where the gap was the slot of scalar locals declared there (see [stack-layout.md](stack-layout.md)).

## Not solved

Functions that match only with a pad, or not at all; each one's `TODO` lists what was tried.
The pads that fit recurring gaps are in "Padding and unexplained gaps" in [stack-layout.md](stack-layout.md).

- NameEntryUpdate's last 0x14 bytes (`PAD_STACK(0x14)`): `static inline` helpers for its two character conversions inlined with no change to the frame.

Solved since they were listed here (2026-12-07 audit): PasswordEntryUpdate (the `DecodePassword` inline, in [stack-frame-inlines.md](stack-frame-inlines.md)), VerifyAndRepairCardSaveFile and UpdateRaceSfx ([stack-frame-floats-loops.md](stack-frame-floats-loops.md)); later DrawJetSkiShadow (a parameter too many, in [Parameters](#parameters)).
