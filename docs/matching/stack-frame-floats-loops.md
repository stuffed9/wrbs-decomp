# Float conversions, square roots and loops in the stack frame

What int-to-float and float-to-int conversions, the inline `sqrtf` and loops reserve in the frame.
Split from [stack-frame.md](stack-frame.md), which has the frame arithmetic, the method and the slots of plain locals.
Where the conversion slots sit is in [stack-layout.md](stack-layout.md).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

## Conversions

- **Each int-to-float or float-to-int conversion takes an 8-byte temp, and the temps are freed only at a label or a `goto`** (`CodeGen_AllocateTemporaryObject`): so every conversion in one block adds 8 bytes, and a later block reuses the earlier blocks' temps before it makes new ones (see "How MWCC lays out the frame" in [stack-layout.md](stack-layout.md)).
- **An `s16` field compared to a float and also read into a float local is converted twice**, and each conversion reserves its own 8-byte slot: `y = p->posY; if (p->posY > 40.0f + water) y += 40.0f;` (UpdateGhostAnimal).
- **Where the conversion is written decides the order of the slots.**
  Seen here: `yaw = (4096 / 360.0f) * (...)` as `f32` locals, then `SinTable[(s32)yaw & 0xFFF]`, made the frame 8 bytes short and scheduled the conversions in another order.
  `s32` degree locals with `(s32)((4096 / 360.0f) * yawDeg)` written at each use matched, because the int-to-float slots are then laid out in the order of the uses (`dist`, yaw, pitch) (UpdateFireworks, 170 wrong lines to 0).
- **Two float-to-int conversions computed before an `if`, as statements, made the frame 0x10 bigger** than the same conversions inside the condition.
  Seen here: `oldBars = before / 15.0f; bars = after / 15.0f; if (amount > 0 && oldBars != bars && ...)` matched the frame (0x30 to the original's 0x40) and the order of the `fctiwz`s, 64 wrong lines to 14, where `bars = after / 15.0f; if (amount > 0 && (s32)(before / 15.0f) != bars && ...)` converted `before` after the test (AddTurboMeter).
  Computing `bars` first, then `oldBars`, got 20.
- **A dead int-to-float conversion keeps its two stack stores and its 8-byte slot, and loses the `lfd`.**
  The asm shape is `xoris r0, rX, 0x8000; stw r0, 0x2c(r1); lis r0, 0x4330; stw r0, 0x28(r1)` with nothing reading the slot.
  Seen here: `grav *= 1.0f + (1.0f - 1.0f) * (jetSki->input.stickY / 70.0f);`, a tuning value left at 1.0, next to a sibling line with `0.9f` in its place (UpdateJetSkiPhysicsParamsAndTricks).
  It also explained 8 bytes of frame that we had covered with `u8 _[8]`.

## Square roots

- **The inline `sqrtf` costs a 4-byte stack slot per call** (its `volatile float y`): UpdateGhostAnimal has seven calls and its `stfs`/`lfs` pairs at 0x8 to 0x20(r1).
- **The argument's local matters.**
  Seen here: `dist = sqrtf(dist);` was 8 bytes short (frame 0x18 against 0x20), and a separate `distSq` (`distSq = dx * dx + dz * dz; ...; dist = sqrtf(distSq);`) gave the original's frame with no other change (CollideProbeWithBreakableSpheres).
- **Each block-scope `f32 dist = sqrtf(...)` keeps its own 4-byte slot.**
  Seen here: three of them in different blocks made the frame 8 bytes too big; one `f32 dist;` at the top, reused by the three blocks (with their `dx`, `dy`, `dz`, which also gave the original's float registers), matched (PrepareRacerAheadIndicator, 20 wrong lines to 2).
- **A fresh local for a root used several times can be 8 bytes too big.**
  Seen here: `h = sqrtf(heightSq / perpLenSq);` with three uses of `h` had every instruction right but a frame 8 bytes too big, and `h = heightSq / perpLenSq; h = sqrtf(h);` gave the frame but added an `fmr` and a branch around the root.
  Reusing a variable that is dead there, `t = sqrtf(heightSq / perpLenSq);` (a later web, so a temp), gave both, and removing the then unused `f32 h;` was needed too: an unused declaration keeps its slot (SolveTwoBoneIkMaybe, 27 masked wrong lines to 11).
- `len = sqrtf(x * x + z * z); if (len != 0.0f) { x /= len; z /= len; }` is a normalize; `if (len != 0.0f)` gave the original's `fcmpu 0.0, len`.

## Loops

- **A loop in the function's own body can cost the unroller's two 4-byte temps**, even when its counter lives in a register for a later loop.
  Seen here: five `CourseSrmData->reverb[k] = ... / 16777216.0f;` statements written as `for (i = 0; i < 5; i++)` gave the same instructions and filled 8 bytes of a `PAD_STACK(0x10)` (LoadCourseSrmData); `mwcc_explain.py` labels the slots "loop unrolling".
- **A partly unrolled loop inside another loop costs two more dead 4-byte slots**: the outer loop hoists the unroller's constant iteration count and bound offset as loop invariants, and constant folding leaves the two temps unused.
  `mwcc_explain.py` labels them "IR common subexpression", under the two "loop unrolling" slots.
  Seen here: DrawJetSkiShadow's `for (i = 0; i < 16; i++)` inside `for (j = 0; ...)` has four such slots; with the j loop removed (a probe), only the two unrolling slots were left.
  A start or bound in a variable doesn't change it: pass 0 propagates the variable before the unroller runs.
  The original has all four too: the slot that once looked like one too many was a parameter too many (see Parameters in [stack-frame.md](stack-frame.md)).
- **A frame 8 bytes too big can be a fully unrolled loop's own counter**: only a counter that is used elsewhere (and so lives in a register) leaves no slot.
  An inline's unrolled loop costs its counter too (see [stack-frame-inlines.md](stack-frame-inlines.md)).
  Seen here: VerifyAndRepairCardSaveFile's icon loop on its own `i` gave 0x180 against 0x178; one `s32 i` for the save slot index and the icon loop gave 0x178 (46 to 41 wrong lines), and with a block-scope `s32* header` it matched (its `TODO` marks the reused variable).
- **A constant-count loop of float-to-int stores, fully unrolled, gives the same instructions as the statements written out, but other conversion slots.**
  Seen here: `for (j = 0; j < 7; j++)` over seven `SfxGroup*` fields, five `fctiwz` stores each, made a frame of 0x1B0; the 35 statements written out made 0x1A0 (original 0x1B8), with identical instructions apart from `r1` offsets (UpdateRaceSfx, which matches now; the rest of its frame is `u8` pads, see "Padding and unexplained gaps" in [stack-layout.md](stack-layout.md)).
