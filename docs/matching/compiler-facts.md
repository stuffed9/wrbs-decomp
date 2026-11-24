# Compiler facts

Compiler version and flags, `fp_contract`, `int` vs `s32`, `char`, float constants, casts and signedness, prototypes.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

- Game code: GC/1.0, 1.1 or 1.2.5 (we use 1.2.5).
  Seen here: three wrFreeRoam functions (`DrawFreeRoamMapMaybe`, `UpdateFreeRoamMapIconRotation`, `DrawFreeRoamCompass`) get the same score on all three versions, and 1.1p1 is worse (`DrawFreeRoamCompass` goes from 0 to 58 wrong lines), so the version doesn't explain their stack differences.
  Not 1.2.5n: the game has instructions scheduled after `addi r1, r1, N` (stack frame freed), which the 1.2.5n patch prevents.
  Not 1.3+: those store LR after the `stwu`, the game stores it before (`mflr r0; stw r0, 0x4(r1); stwu ...`).
- Game code is built with `-inline auto` and without `-inline deferred`.
  So MWCC can inline a `static` helper only into functions defined **after** it in the file (SMS), and functions come out in source order.
- **`fp_contract` is off for game code**: no game TU has `fmadds`/`fmsubs`.
  With it on, `a + b * b` came out as `fmadds` (UpdateRumbleFromImpacts).
- **`int` vs `s32` (`long`) for float conversions**: two `stfd`s of one `fctiwz` mean one type, one `stfd` the other.
  Seen here, the other way round: `s32 result = 0.5 + 70.0f * (t * t);` read twice (a compare and the return value) gives one `stfd`, `int result` gives two (QuadraticScalingTo70AndRounding, 6 to 0).
- **`fmuls` with the constant as the second operand is a division by a power of two.**
  MWCC puts a literal first in a multiplication whichever way the source has it, so `(x / 2.7f) * 0.25f` and `0.25f * (x / 2.7f)` both give `fmuls fD, fConst, fX`.
  Seen here: `x / 2.7f / 4` gave the original's `fmuls fD, fX, fConst` with 0.25 in `.sdata2` (InitJetSkiTuningFromCharacter, 14 to 0).
- **A call through `extsh rN, rM` with an `s16` variable means the parameter is `s32`**; `mr`/`addi rN, rM, 0` means it is `s16`, and a callee that indexes with the parameter without `extsh` confirms `s32` (UpdateRaceJetSkis and its callees in wrjetski).
  Seen here too, for a clamp: the original computes `bumpIdx + 1` and copies it back with `mr`, with no `extsh` before the call that takes it; `s16 bumpIdx` assigned `bumpIdx + 1 >= 10 ? bumpIdx : bumpIdx + 1` gave an `extsh`, and the result in a new `s32 nextIdx` removed it (SetupWaterSurfaceDraw; one `mr` against the original's `addi rN, rM, 0` is left, not solved).
  Seen here: `v = (s32)f;` stores the result twice when `v` is a `long`, once when it's an `int` (UpdateRumbleFromImpacts uses both).
  SMS measured the opposite (`int` twice, `s32` once; `MSHandle::MSACos`).
  TODO: find out why; it may depend on how the value is used afterwards, or on C vs C++.
- **In C++, a comparison assigned to a `u32` adds `clrlwi rX, rX, 24`**, because `bool` is a byte; `-bool off` gives C's `int` and removes it.
  Seen here: `volUpdate = (sv->cFlags & 0x100000000000) != 0;` in ZeroOffsetHandler as C++ (1 line, matched with `-bool off`).
- **Plain `char` is unsigned, and compares signed**: `lbz` + `cmpwi` is a `char` variable; `u8` gives `cmplwi`, `s8` gives `extsb` (EndOfRacePhase).
  Seen here too: `RaceContext.isOutOfCourse == 1` is `lbz` + `cmpwi` (RetirePlayer), so the field is `char`.
  Seen here too: `CourseVariantUnlocked[course][i] == 1` gave `cmplwi` with `u8` and the original's `cmpwi` with `char` (IsWeatherAvailableForCourse, 25 wrong lines to 11 with an `s32 course` parameter).
  And: `lbl_80691188 == 1` after `NextGameState == 9 || NextGameState == 10` in one condition (UpdateCameraMode10, 2 wrong lines to 0).
  Check a field's type against every read of it in the DOL (`grep -n "0x55(" build/GWRE01/asm/*.s`): `CpuRacerState.recoveryPhase` is compared with `cmpwi` everywhere, so it is `char` (CpuUpdateRecoveryButtons), and `JetSki.smthCanCollide` is tested with `extsb.` everywhere, so it is `s8` (CpuUpdateTargetNode).
- **`fctiwz; stfd; lwz; extsb; stb` (an `extsb` before a byte store of a float) is an `(s32)` cast stored to an `s8`.**
  Seen here: `s->speedLevel = (s32)(2.16f * ski->curSpeed);` with an `s8` field gave the `extsb`, and the same without the cast (or with `(s8)`, `(char)`, `(u8)`) stored the converted word directly (UpdateRacerEngineAndImpactSfx).
- **`x += -2.0f` vs `x -= 2.0f`**: the first gives `fadds` with a `-2.0` constant, the second `fsubs` with `2.0` (UpdateLighthouseBeam).
- **A 1-iteration `for (i = 0; i < 1; i++)`** keeps `i` in a register (`li r0, 0; slwi r0, r0, 5`) when it indexes an array of structs, with the base reused from a neighbouring `.bss` object (InitLighthouse).
- **Write folded constants as expressions.** MWCC folds `1.0f / 16` and `(f32)(M_PI / 180.0)` into one `.sdata2` constant, so the expression matches the same bytes as the decimal and is what a person would write (see Goal in `../../CLAUDE.md`).
  The cast to `f32` is needed: `M_PI / 180.0 * x` is double arithmetic (`fmul` + `frsp`), `(f32)(M_PI / 180.0) * x` gives `fmuls` (wrLighthouse).
  Some TUs use a truncated `3.14159f` instead of `M_PI`; check the constant before choosing.
- **`x += c * x` loads the constant before `x`, `x = c * x + x` loads `x` first** (both an `fmadds` under `fp_contract`).
  Seen here: log10f's `x += 0.41421357f * x;` (MSL_C log10f.c).
- **Int-to-float conversions of one value in other stack slots than ours can mean the expression was split into two statements.**
  Seen here: log10f's `result -= whole; return 0.30103f * exp + whole + (result - adjust);` gave the original's slots, and `... + whole + ((result - whole) - adjust)` in one statement gave other slots and a different `fsubs` order (with the `+=` above, 34 wrong lines to 0).
- **`x / 2.0f` vs `x * 0.5f`**: MWCC turns both into a multiply, but `* 0.5f` puts the constant first (`fmuls fD, fHalf, fX`) and `/ 2.0f` puts it second (wrhudmap, and `viewport->width / 2.0f` in DrawRace_Sky, `(rand() & 0xFF) / 1024.0f` in UpdateLightning).
- **The same integer converted to float several times, each with its own stack slots, is a float local set from an int expression.**
  Copy propagation puts the conversion at each use and redoes it, while the integer subtraction is CSE'd.
  Seen here: `f32 fx; fx = verts[i].x - ref->x; if (fx + fy + fz != 0.0f)` matched, and `s32 dx` with `(f32)dx` had the same instructions in other registers (ComputeOneOverDistToVert, 38 wrong lines to 0).
- **An integer constant converted to float at run time (`li rN, c; xoris; lis 0x4330`, hoisted out of the loop) is an int variable set to that constant, not a literal.**
  A literal passed to an `f32` parameter is folded into an `.sdata2` constant; through a variable, copy propagation puts the constant in but the conversion stays.
  Seen here: `s32 ghostX = 53;` passed to `DrawSpriteUntinted` gave the original's conversion and its stack slot, where `53` loaded a float (DrawWeatherSelector, 183 wrong lines to 87 together with two other changes); `y = 393;` set just before the loop that uses it took DrawChampionshipCourseIcons from 24 to 16 (frame-only left), and the same `y` set at the top of the function kept it in a register for the whole function.
  It may also be an inlined helper's int parameter (both functions also have frames too small): not proven.
- **`0.0f + y` vs `0.0f * x + y`**: MWCC folds the first away, but the second keeps an `fadds` with a `0.0` constant (the `fmuls` is gone) (`PausePulseColor` in wrPause, a lerp from 255, 200, 0).
- **`-x` vs `-1.0f * x`**: `-x` gives `fneg`; an `fmuls` by a `-1.0` constant means the source wrote `-1.0f * x` (SMS).
- **Check an argument against the callee.**
  Seen here: `RaceStateInit(JetSkis)` had a phantom argument that added a `mr r3, r4` and moved registers (RewardStateInit).
  m2c lists whatever is left in `r3`/`r5` as an argument, and the source then has a call with an argument that does not exist: `WaveBGUpdate(CreditsLetters)` emitted a real `addi r3`, and `WaveBGDraw` never reads `r3` (wrCredits).
  A function without a prototype also compiles as a `bl`: `abs` without `<stdlib.h>` is a call to a function, not the intrinsic.
- **`srawi rS, rX, 31; clrlwi rT, rS, 31; xor rX, rX, rS; add rX, rT, rX` is an absolute value written with shifts**: `((x) ^ ((x) >> 31)) + (((x) >> 31) & 1)`.
  `abs()` (the intrinsic) gives `srawi; xor; subf`, and `x < 0 ? -x : x` gives branches.
  Seen here: wave.c's `ABS` macro (GetWakeHeightAt, WavePatch_ComputeNormals).
- **One int-to-float conversion (`xoris; stw; lfd; fsubs`) feeding several float compares is a float local; the same `s32` compared three times converts three times.**
  Seen here: `f = distSq; x += (f > 121.0f) + (f > 25.0f) + (f > 64.0f);` converted once like the original, where `(distSq > 121.0f) + ...` and `((f32)distSq > 121.0f) + ...` converted once per compare (UpdateRainDroplets, 244 wrong lines to 66).
- **A float-to-int conversion stored twice (`fctiwz; stfd` to two slots) is a macro argument evaluated twice.**
  Seen here: `ABS((s32)(31.0f * dx))` converted at each use of the argument; with `s32 ix = 31.0f * dx;` and `ABS(ix)` it is converted once like the original (WavePatch_ComputeNormals, 97 wrong lines to 75).
  Seen here too: a float truncated to whole degrees and then scaled, `s32 camAngle = Normalize0_360(...); s32 camAngleIdx = (4096 / 360.0f) * camAngle;`, got the original's float registers; `(4096 / 360.0f) * (s32)Normalize0_360(...)` in one expression, with or without an `(f32)` cast, did not (UpdateFishAnimal, 19 to 5 by `try_variants.py`).
  Seen here the other way: one `fctiwz` stored to two slots and converted back to float twice is the same `(s32)(...)` written twice: `level = (s32)(-6.0f * vy); if ((s32)(-6.0f * vy) < 0.0f) level = 1.0f; else if (level > 127.0f) ...` matched, where an `s32` or `int` local read twice stored the word once, and the original's frame was 8 bytes bigger for the second slot (UpdateRacerEngineAndImpactSfx).
- **`r4` loaded before an `OSReport`** that doesn't seem to need it: the message has a `%d` and the value is its argument.
- **`extsh` on a `u8` passed as an `s16` argument** means an `int` expression: `GXPosition3s16(0 + off, ...)` sign-extends, `GXPosition3s16(off, ...)` doesn't (wrTransition, where the x values are `-128 - off`, `0 - off`, `0 + off`, `128 + off`).
- **`extsh` of a parameter before its `sth` to the GX FIFO, and `addi` sums stored with no `extsh`, mean `s32` parameters passed to `GXPosition2s16`.**
  Seen here: `DrawMaskedFrameBufCopy(s32 x, s32 y)` with `GXPosition2s16(x, y + 279)` matched; `s16 x, s16 y` stored the parameters as they are and sign-extended the sums (78 wrong lines to 14 on the try_variants scale, the rest is the frame).
- **Signedness and width show in the compare**: `cmpwi` vs `cmplwi`, `extsb`/`extsh` vs `clrlwi`.
  Fix the declared type (of a parameter, a return value, a local, a field) before you add a cast (SMS).
- **A bit test kept in a register and tested again compares like its type**: `rlwinm. r4, r3, 0, 22, 22` then a later `cmpwi r4, 0` is a signed bitfield; with a `u32` it is `cmplwi`.
  Seen here: `ButtonDownBitfield[0] & PAD_BUTTON_B` tested twice in CharacterCustomizeUpdate matched with `extern s32 ButtonDownBitfield[4]` (as wrAudioVisualizer.c declares it), 1 wrong line to 0, no other function of wrMainMenu changed.
- **A cast on a store**: `clrlwi r0, r3, 24; sth r0` after a call is `field = (u8)f();`; without the cast, MWCC stores `r3` directly (SMS).
- **Redundant casts are not free**: `((u16)x & 0xFFF0)` emits a dead `rlwinm` that the scheduler sees before MWCC removes it, and that changes registers (SMS).
  Casts between pointer types change nothing.
- Never access a field through a byte offset and a cast: the codegen almost always differs from a real field access (SMS).
  Add the field to the struct.
- **A missing `#include` makes the function implicitly `int`.**
  Seen here: `acosf` without `<math.h>` gave `xoris; lfd` int-to-float code after the call and a different frame (UpdateFreeRoamMapIconRotation).
  An int-to-float conversion right after a `bl` to a float function means a missing prototype.
  Seen here too: `sqrtf` without `<math.h>` was a `bl sqrtf` with `xoris r3` after it, where the original has the inline `frsqrte` steps; the call also put the loop's values in saved registers (WaveBGUpdateTitleScreen).
  When the arguments are pointers, `int`-sized values or constants and the result is unused or an int, the implicit declaration can compile to the same code, so a matching function can still lack a prototype.
  Seen here: adding 12 missing prototypes (`rand`, `PlaySfx`, `SndFXCtrl14`, `UnpackTexPalette`, `StopRainSfxLoop`, `CopyJsrgeousToARAM`, `ResetGameDataToDefaults`) across 8 game TUs changed no wrong-line count.
  The default warning level doesn't report these; `configure.py --warn all` turns each one into a `function has no prototype` error (see `tools.md` for the full warning build).
- **A `clrlwi` or `extsh` on an argument right before a `bl`, or none where the value is a wider type, shows the parameter's width.**
  Seen here: with `u8 alpha` on `DrawTexQuadOnWater`, `image.c`'s callers gained a `clrlwi` that the original doesn't have, so the parameter is `s32`.
  Seen here: `extsh r6, r7` before `bl AddStuntScoreNotification`, for `buoyIdx == StartFinishBuoyIndex ? 1 : 0`, made its last parameter `s16` (UpdatePlayerStuntModeProgress).
  Seen here too: `u16` loop counters passed with `clrlwi` (`clrlwi r4, r28, 16`) made CopyAnimFromARAMToSRAM's first two parameters `s32`; with `u16` parameters the counters went in unextended (LoadRiderAnimsFromARAM, 48 wrong lines to 45, then 0 with the other fixes).
  Seen here too: a parameter passed on with a `clrlwi` is wider than the callee's: HwInit passes `numVoices` to `SalInitDspCtrl(u8, ...)` with `clrlwi r3, r30, 24`, which a `u8 numVoices` parameter doesn't give and a `u16` does (as in pkmn-colosseum); its caller loads the value with `lbz` either way.
- **`clrrwi r0, i, 1; subf r0, r0, i` for the second index of a `[n][2]` table is `i - i / 2 * 2`, not `i % 2`.**
  Seen here: `MenuanimAramTable[i / 2][i - i / 2 * 2]` on a `u32 i` matched CopyMenuanimToARAM (42 to 0 by try_variants), where `i % 2` gave a mask (`clrlslwi r0, i, 31, 3`).
  The same spelling for `[i / 26][i - i / 26 * 26]` shares one division between both indexes, where `i % 26` computed the quotient twice (CopyJsranimToARAM, 17 to 10).
- **`fctiwz` going straight into a `u16` argument, with no `clrlwi`**: pass the float expression and let the parameter convert it.
  Seen here: `(s32)(x)` before a `u16` parameter adds a `clrlwi`; dropping the cast matches (UpdateSoundSpatialization, 95.40% back to 95.89%).
- **An argument register that the caller seems not to set**: a value loaded for a nearby expression can be the argument too.
  Seen here: `WavePatchInit`'s second argument is `NumHumanPlayers`, loaded into `r4` by the loop condition; the extern was missing the parameter (InitWaterAndWaves).
- **`x / 8` vs `x * (1.0f / 8)`**: with a float constant folded to a multiply, `x / 8` puts the constant second (`fmuls f0, f1, fConst`) and `x * 0.125f` puts it first (MTHPCalcNeedMemory, like `/ 2.0f` in wrhudmap).
  Seen here too: `255.0f * (elapsed / 8.0f)` and `(shotFrames - elapsed) / 4.0f` gave the original's `fmuls fD, fX, fConst`, where `* (1.0f / 8)` gave the constant first (UpdateCameraShotsAndProjection, 271 to 263 by try_variants).
  Seen here too: a loop-invariant `ahead / 8` inside `pos + ahead / 8 * i` is hoisted out of the loop and gives the original's `(500 * fwd) * 0.125` before the loop, where a step precomputed as `500.0f * fwd / 8` gave the same instructions in other registers, 37 wrong lines to 8 (TutDolphinUndoMoveIfBlockedAhead).
- **A compare with a double `0.0` loads an 8-byte zero from `.sdata2`** (`lfd`, then `fcmpu` with the constant first): `if (det == 0.0)`, not `0.0f` (SegmentsIntersect2D).

- **`extsh` of the new value before the `sth`, with no reload**, comes from the assignment being inside the condition.
  Seen here: `if ((WaveBGFadeAlpha -= 0x10) < -0x10)` (WaveBGUpdateWaves, 8 wrong lines to 5); a separate statement before the `if` reloads with `lha`.
- **`extsh rT, rV; sth rT` of a value loaded with `lha`, in a swap, is a `u32` temporary.**
  Seen here: `tmp = a[j]; a[j] = a[i]; a[i] = tmp;` on `s16` arrays gave the original's `extsh` before the last store with `u32 tmp`, and none with `s32`, `s16` or `u16` (DrawRacersBehindIndicatorsHUD, 6 wrong lines to 0).
- **`li r0, N; sraw rD, rS, r0` for a constant shift is a compound assignment.**
  `x >> 2` gives `srawi`, or folds with a mask into `extrwi`, while `x >>= 2` loads the count into a register.
  Seen here: `u8 zoneIdx = zone & 0xC; zoneIdx >>= 2;` (GetAmbientZoneReverb, 5 wrong lines to 0, and UpdateAmbientZoneCrossfadeMaybe_8003d584, 17 to 0); MemCardUpdate has the same shape for `lbl_80691AB4 >>= 1`.
  Seen here too with one count register for both shifts of a sign extension (`li r4, 1; slw; extsh; sraw r0, r0, r4`): `v <<= 16 - bits; v >>= 16 - bits; return v;` on an `s16` parameter of an inline helper (GetStreamValue in seq.c, 6 wrong lines to 0), where `(s16)(v << shift) >> shift` with a local or a parameter `shift` gave `slwi`/`srawi`.
- **A mask that the value already fits in can cost a `clrlwi` later**: with a `u16 mid`, `u16 main = (mid >> 6) & 0x3FF` gave `clrlslwi r0, r0, 16, 2` at a later index, and `s32 main = mid >> 6` gave the original's `slwi` (DataInsertMacro, 1 wrong line to 0; its sibling functions keep the `& 0x3FF` and match).
- **Integer constants fold only when they are next to each other in the expression**: `n * 20 * sizeof(Mtx)` is `(n * 20) * 48`, two `mulli`s (`0x14`, then `0x30`), while `20 * sizeof(Mtx) * n` folds to one `mulli 0x3C0`.
  Seen here: `OSAlloc(20 * sizeof(Mtx) * NumHumanPlayers)` (InitJetSkiMemory, 10 wrong lines to 6, the rest data offsets).
- **`cmplw` followed by `divw` on one parameter can be a signed parameter compared with an unsigned field.**
  Seen here: with `s32 x`, `x <= points[0].x` compares unsigned, and after `x -= x0` the division is signed; with `u32 x` the division was `divwu` (EvalSfxCurve, instruction selection only, its registers still differ).
- **`clrlwi rX, r3, 16` right after a call that returns `u16`, instead of at the use** means the local is `s32`, not `u16`.
  Seen here: wrNameEntry's `DrawNameEntrySpriteDuotone`: `u16 width = GXGetTexObjWidth(..)` delayed the clrlwi and swapped the registers (6 wrong lines); `s32 width` matched.
- **A `clrlwi rX, r0, 16` after `addi` for a `u16` argument means the value went through an `s32` local.**
  MWCC drops the conversion when it can see that the expression fits in 16 bits: `f(..., 0x94 + ((type - 15) & 1), ...)` gave a bare `addi r7, r7, 0x94`.
  Seen here: `s32 sfx = 0x94 + ((animal->type - 15) & 1);` then `f(..., sfx, ...)` gave the original's `addi r0, r7, 0x94; clrlwi r7, r0, 16` (UpdateObjectAnimal); casts inside the expression changed nothing.
- **`extrwi` for a byte of a signed value** needs the explicit `& 0xFF`: `data[5] = (x >> 8) & 0xFF` gives `extrwi`, `data[5] = x >> 8` gives `srawi` (wrNameEntry's `GenerateResultPasswordCode`).
- **A `u8` store to a local array reloads globals read earlier** (char stores may alias), so a global read twice around a `stb` is loaded twice (same function).
- **A value that the original keeps in `r4` up to a call to `OSReport` (or another varargs function) is an argument we left out.**
  Seen here: InitBreakables loaded `b->type` into `r4` for its range check and kept it there to `bl OSReport`, whose format string has a `%d`; `OSReport("UNKNOWN BREAKABLE TYPE (coP->tp :%d)\n", b->type)` matched, as wrBreakable already had it.
- **`add rD, rInt, rPtr` with the integer first is integer arithmetic on the address.**
  MWCC puts the pointer first for any pointer plus integer, in either source order: `len + (u8*)p` and `(u8*)p + len` both gave `add rD, rP, rLen`.
  Seen here: `(void*)(v[0].length + (u32)v[i].addr)` matched (SplitPlayer1JsrtplusVariants, 6 wrong lines to 0), which suggests that the original's struct has an integer address field.
- **`x / 4` and `x * 0.25f` compile to the same `fmuls`, but with the operands in another order.**
  Seen here: `AllCourseOutBuoysWidth / COURSE_OUT_GRID_SIZE` gave the original's `fmuls f5, width, quarter` and `* 0.25f` gave the constant first, which moved the float registers after it (BuildCourseOutBuoyGrid, 54 to 22 by `try_variants.py`).
  Seen here too: `96.0f + s->impactVolume / 4` loads the field before the 0.25 and multiplies `fmuls fD, fVol, fQuarter`; `* 0.25f` and `0.25f *` both loaded the constant first (UpdateRacerEngineAndImpactSfx, 182 to 166 by `try_variants.py`).
- **A `GXColor` argument made from `*ptr`** needs no local: a named `GXColor c0 = *p` local added 8 bytes of frame (wrNameEntry's `DrawNameEntrySpriteDuotone`).
- **A struct passed by value (`GXColor`) is copied to a fresh stack slot for each call and the callee gets a pointer to the copy**, so `lwz r0, N(r1); stw r0, M(r1); addi r9, r1, M` before each call, one slot per call site, and a pointer that a loop keeps in a callee-saved register (`mr r9, r31`).
  A prototype with `GXColor*` and a local copy per call gives the same copies but keeps `&tint` out of a register, and never matches the saved-register count.
  Seen here: `DrawNameEntrySpriteDuotone(.., GXColor color0, GXColor color1)` and `DrawRippledTileOverlay(.., GXColor tintColor, ..)` taking the colors by value (NameEntryDraw 113 to 58 wrong lines, DrawEndOfChallengeScreen 45 to 26, PasswordEntryDraw 108 to 2).
  Seen here too: AudioSettingsDraw passes `addi r8, r1, 0x8` to AudioVisualizerDraw after copying its local color there, so that parameter is `GXColor color`, not the `GXColor*` the callee had; AudioVisualizerDraw's own code is the same either way (258 wrong lines before and after), so only the caller shows it.
  The callee's code is the same for both spellings (waveBG's score didn't change).
- **`clrlwi r0, r3, 24; xoris r0, r0, 0x8000` before an int-to-float conversion is `x & 0xFF`, not a `(u8)` cast.**
  Seen here: `(u8)rand() * c` used the unsigned conversion with no `xoris`, `(f32)rand() * c` had no `clrlwi`, and `(rand() & 0xFF) * c` gave both, as the original does (UpdateLightning).
- **Not solved: `anotherRand() & 0xF` converted with the unsigned constant (`0x4330000000000000`, no `xoris`) in a file where `(anotherRand() & 0x1FF) - 256` and `buoy.x + (anotherRand() & 0x1FF)` are signed.**
  Seen here: InitBirdAnimal and InitFishAnimal (`200.0f + 10.0f * (anotherRand() & 0xF)`) and InitDolphinAnimal (`i * (anotherRand() & 500)`, a `mullw` converted unsigned); written with `0xFU` and `500U` for now, `anotherRand` returns `s32`.
  Maybe a macro with an unsigned cast or constant.
- **`fneg` of a constant that was just stored is `b = -a;` after `a = -c;`.**
  Seen here: `minX = -4096.0f; ...; maxX = -minX;` loads -4096 once and negates it, and `maxX = 4096.0f` reused the register of an earlier 4096 instead (InitRaceProgressAndScores).
- **`cmpwi` with no `extsh` on a value loaded with `lha` means an `s32` local.**
  Seen here: `s32 state = JetSkis[player].trickState;` and an `s32 points` took away the `extsh` before each compare that `s16` locals had (UpdatePlayerStuntModeProgress, 1371 to 1345 by try_variants).
  Seen here too: `cmpwi` on a parameter with no `extsh`, and an `extsh` only where it is passed to an `s16` parameter, made `DrawRaceHUD(s16 window)` an `s32` (the callers' `s16` global passes the same way).
- **One table read with `lha` in one function and `lhz` in another is a `u16` table**: `lhz` and an unsigned int-to-float conversion (no `xoris`, the `0x4330000000000000` constant) where the value goes straight to a float, `lha` where it is first stored into an `s16` local.
  Seen here: `lbl_802E3794`, the buoy miss marker sizes (DrawChampionshipRaceHUD with `f32` locals, DrawTimeAttackRaceHUD with `s16` locals).
- **`xoris rN, rM, 0xffff; xori rN, rN, 0xffff; and` is `m ^ -1` (or `^ 0xFFFFFFFF`), not `~m`.**
  `~m` folds into `andc`.
  Seen here: a branchless max `(b & m) | (a & (m ^ -1))` with `m = (a - b) >> 31` on four color bytes; `~m` gave `andc` (WavePatch_ApplyWaveZones, 182 to 146 by try_variants).
- **A truncated float constant can be a difference written in the source.**
  Seen here: `0x3F599999` (0.84999996, one ulp under 0.85f) is `(0.95f - 0.1f)`, the width of a ramp from 10% to 95% of a wave height (WavePatch_ApplyWaveZones).
- **A byte swap spelled in the usual ways becomes `stwbrx`; not solved for one that the original builds with `rlwinm`, `rlwimi`, `rlwimi`, `slwi`, `or`.**
  Seen here: the peephole `fold_rlwimi_store_to_stwbrx` (`refs/mwcc/src/backend/Peephole.c`) turns an `rlwinm` and three `rlwimi` of one register, stored with `stw`, into `stwbrx`, and every spelling tried built that chain: the four shift-and-mask terms in all 24 orders, mask-then-shift, a `u32` local, inline helpers taking the pointer, with GC/1.0, 1.1 and 1.2.5 (LoadReplayCameraFiles).
  The original keeps `x << 24` out of the chain (`slwi` and a final `or`), and the game has no `stwbrx` at all.
  `x + y` instead of `|` keeps the terms apart but gives `add`s; an `s32` value gives `srawi` for `x >> 24`.
  The 16-bit swap of the same function matched as `(((x) >> 8) & 0xFF) | (((x) & 0xFF) << 8)`: `clrlslwi` then `rlwimi`, where the other order gives `extrwi` then `rlwimi`.
