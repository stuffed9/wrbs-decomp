# Types and arguments

Integer types and signedness (`extsh`/`clrlwi`, `cmpwi` against `cmplwi`), `char`, casts, the widths of parameters and locals, prototypes, call arguments and structs passed by value.
Split from [compiler-facts.md](compiler-facts.md), which has the compiler version and flags and the float facts.
Registers that move with `int` against `s32` locals are in [regalloc-case-log-2.md](regalloc-case-log-2.md#types).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

- **A call through `extsh rN, rM` with an `s16` variable means the parameter is `s32`**; `mr`/`addi rN, rM, 0` means it is `s16`, and a callee that indexes with the parameter without `extsh` confirms `s32` (UpdateRaceJetSkis and its callees in wrjetski).
  A clamp of an `s16` passed on with no `extsh` has its result in a new `s32` local: `nextIdx = bumpIdx + 1 >= 10 ? bumpIdx : bumpIdx + 1;` (SetupWaterSurfaceDraw; one `mr` against `addi rN, rM, 0` is left, not solved).
  Seen here: `v = (s32)f;` stores the result twice when `v` is a `long`, once when it's an `int` (UpdateRumbleFromImpacts uses both).
  SMS measured the opposite (`int` twice, `s32` once; `MSHandle::MSACos`).
  TODO: find out why; it may depend on how the value is used afterwards, or on C vs C++.
- **In C++, a comparison assigned to a `u32` adds `clrlwi rX, rX, 24`**, because `bool` is a byte; `-bool off` gives C's `int` and removes it.
  Seen here: `volUpdate = (sv->cFlags & 0x100000000000) != 0;` in ZeroOffsetHandler as C++ (1 line, matched with `-bool off`).
- **Plain `char` is unsigned, and compares signed**: `lbz` + `cmpwi` is a `char` variable; `u8` gives `cmplwi`, `s8` gives `extsb` (EndOfRacePhase).
  And: `lbl_80691188 == 1` after `NextGameState == 9 || NextGameState == 10` in one condition (UpdateCameraMode10, 2 wrong lines to 0).
  Check a field's type against every read of it in the DOL (`grep -n "0x55(" build/GWRE01/asm/*.s`): `CpuRacerState.recoveryPhase` is compared with `cmpwi` everywhere, so it is `char` (CpuUpdateRecoveryButtons), and `JetSki.smthCanCollide` is tested with `extsb.` everywhere, so it is `s8` (CpuUpdateTargetNode).
- **Check an argument against the callee.**
  Seen here: `RaceStateInit(JetSkis)` had a phantom argument that added a `mr r3, r4` and moved registers (RewardStateInit).
  m2c lists whatever is left in `r3`/`r5` as an argument, and the source then has a call with an argument that does not exist: `WaveBGUpdate(CreditsLetters)` emitted a real `addi r3`, and `WaveBGDraw` never reads `r3` (wrCredits).
  A function without a prototype also compiles as a `bl`: `abs` without `<stdlib.h>` is a call to a function, not the intrinsic.
- **A float argument computed after integer arguments, where ours computes it first, means the float parameter comes later in the prototype.**
  The first `f32` goes in `f1` wherever it is in the list, so the asm of the call doesn't show its position, but MWCC evaluates the register arguments in list order (`FunctionCalls.c`), and that moves the conversion and the registers.
  `mwcc_explain.py`'s creation order search shows it as the float's values "created after" the last integer argument's load.
  Seen here: `DrawRippledTileOverlay(f32 ripple, GXTexObj* glyphTex, s32 x, s32 y, ...)` gave the `0xFF - timer` conversion and the load of `tile->y` swapped registers; with the float anywhere after `y` it matched, and we put it last like its siblings `DrawScreenSpaceWaterOverlay` and `DrawTintedWaterEffectPanel_80016de8` (NameEntryDraw, 5 wrong lines to 0).
  A prototype taken from Ghidra doesn't tell the position either: this one had the float first.
- **`r4` loaded before an `OSReport`** that doesn't seem to need it: the message has a `%d` and the value is its argument.
- **`extsh` on a `u8` passed as an `s16` argument** means an `int` expression: `GXPosition3s16(0 + off, ...)` sign-extends, `GXPosition3s16(off, ...)` doesn't (wrTransition, where the x values are `-128 - off`, `0 - off`, `0 + off`, `128 + off`).
- **`extsh` of a parameter before its `sth` to the GX FIFO, and `addi` sums stored with no `extsh`, mean `s32` parameters passed to `GXPosition2s16`.**
  Seen here: `DrawMaskedFrameBufCopy(s32 x, s32 y)` with `GXPosition2s16(x, y + 279)` matched; `s16 x, s16 y` stored the parameters as they are and sign-extended the sums (78 wrong lines to 14 on the try_variants scale, the rest is the frame).
- **Signedness and width show in the compare**: `cmpwi` vs `cmplwi`, `extsb`/`extsh` vs `clrlwi`.
  Fix the declared type (of a parameter, a return value, a local, a field) before you add a cast (SMS).
- **`lbz; extsb; clrlwi 28` (a sign extension kept before a mask of the low bits) can be a register effect, not another use.**
  The code generator emits the `extsb` either way, and the late peephole drops it only when its result register is dead after the mask (`bypass_extsb_for_low_byte_rotated_mask` in refs/mwcc `Peephole.c`), which it checks on the coloured registers.
  Seen here: in AdpDecodeStereo the same source dropped it when the `extsb` got `r3`, which the next instruction overwrites, and kept it, as the original does, when the colouring gave it `r6`; fix the registers first.
- **`lbz rT; extsb rX, rT` (the byte loaded into another register than the extended value) means the byte was already in a register when it was extended; `int x = *(s8*)p` loads in place (`lbz rX; extsb rX, rX`).**
  The conversion asks for the loaded operand with no target register and extends it into the destination, so a load from memory is forced into the destination itself (`Operands_ExtendGPR` in refs/mwcc `Operands.c`, called from `generate_type_conversion` in `InstrSelection.c`).
  Three ways leave the byte in a register of its own:
  a register variable (an `s8` local, which the IR replaces with its load when the block reads it once, so `b = frame[0]; x = b;` keeps `b` only if `b` is read again in the block or the load is `volatile`);
  an IR common subexpression of the load, from a second read with another conversion (`(u8)frame[0]`);
  and a conversion through an `s16` (an `s16` parameter or local, or an `(s16)` cast inside a larger expression), which generates `lbz rL; extsb rT, rL; extsh rX, rT`.
  The `extsh` goes before colouring, and the variable with it: the backend's constant propagation turns an `extsh` of an `extsb` or `extsh` result into `mr rX, rT` (`GetKind` in refs/mwcc `ConstantPropagation.c`), and copy propagation then reads `rT` in place of `rX`, so the value lives in the codegen temp, not in the variable (seen here in `mwcc_explain.py`'s `PCODE AFTER CONSTANT PROPAGATION` for AdpDecodeStereo's `header = (s16)frame[1];`).
  They number the load differently, which moves registers: a variable or an IR temp is numbered before every codegen temp, while the `s16` route's load and value are codegen temps, numbered where the expression is generated.
  Seen here: all three give AdpDecodeStereo's shape, which is in no other function of the game; the IR common subexpression gave every register (see "A value made by a CSE" in [dead-values.md](dead-values.md)).
- **`lhz r0; cmpwi r0, N; mr rX, r0; ble L; li rX, N` is a `u16` read into an `s32` local, then a clamp into another local.**
  Seen here: `len = table[c]; n = len; if (len > 30) { n = 30; }` (ComputeRiderLeanPoseBlendMaybe, 11 wrong lines to 6, frame-only); the clamp on the `u16` itself, as a ternary or an `if`, compared it with `cmplwi`, and `(s32)` casts in a ternary gave `cmpwi` with no copy.
- **`lha r3; cmpwi r3, 0; subi r0, r3, 1; beq L; mr rX, r0`, where ours tests the field with `extsh.`, is an `s16` field read into an `s32` local first.**
  A test of the `s16` field itself (`if`, ternary, `!`, `0 != x`, `!= 0L`) gives `extsh.`; only an `int` value compares with `cmpwi`.
  Seen here: `next = ctx->nextBuoy; prev = next - 1; prev = next != 0 ? prev : NumBuoys - 1;` (UpdateWrongWayArrow, 9 masked lines to 0); an `if (next == 0)` after the subtraction, or `next != 0 ? next - 1 : ...`, don't precompute the subtraction and copy it.
- **A bit test kept in a register and tested again compares like its type**: `rlwinm. r4, r3, 0, 22, 22` then a later `cmpwi r4, 0` is a signed bitfield; with a `u32` it is `cmplwi`.
  Seen here: `ButtonDownBitfield[0] & PAD_BUTTON_B` tested twice in CharacterCustomizeUpdate matched with `extern s32 ButtonDownBitfield[4]` (as wrAudioVisualizer.c declares it), 1 wrong line to 0, no other function of wrMainMenu changed.
- **A color packed with `clrlslwi` and two `rlwimi` instead of three `slwi` and two `or` has `u8` components.**
  Seen here: `u8 r, g, b;` set from float expressions, then `r << 24 | g << 16 | b << 8 | 0xFF`, matched where `s32` components gave the `slwi`/`or` form (DrawLapSplitVsRecord; the same line in DrawLapSplitDiff matches with `s32`).
- **A cast on a store**: `clrlwi r0, r3, 24; sth r0` after a call is `field = (u8)f();`; without the cast, MWCC stores `r3` directly (SMS).
- **A `clrlwi rX, rX, 24` right before an `add` into a `u8` local is a `(u8)` on the operand.**
  Seen here: `c = MAX_ZERO(c); r = (u8)c + CurWeatherParams->waveColorLow.r;` for the three channels gave the original's three `clrlwi` (WavePatch_ApplyFoamAndSprayColorsMaybe_80023734, 110 to 99 by try_variants); with `u8 r`, `r = MAX_ZERO(c); r += low.r;` emits none (the truncation waits for the use), and one `u8` temp reused for the three channels emits one.
  The cast is a guess: the source may truncate in some other way.
- **An `extsh` in the middle of an integer expression, before the next operation, is an `s16` variable stored there.**
  Seen here: `maxY = 320 - (x < 320 ? 320 - x : x - 320); maxY = maxY / 2 + 160;` gave the original's `subfic; extsh; srawi` where one statement gave `subfic; srawi`, and it also made the frame 8 bytes smaller, the original's size (PlayRetireSplashEffect, 52 masked wrong lines to 23).
  The `extsh` goes when a shift drops the bits it sets: in an RGBA word built from `s16` locals, only the byte shifted by 8 keeps one.
  Seen here: an `extsh` on the blue byte alone of `(r << 24) | (g << 16) | (b << 8) | 0xFF` was `s16 r, g, b;` assigned from the float expressions, where the same expression in place or `s32` locals has none (DrawWeatherSelector and its fade-in, 43 and 79 masked wrong lines to 0).
- **Redundant casts are not free**: `((u16)x & 0xFFF0)` emits a dead `rlwinm` that the scheduler sees before MWCC removes it, and that changes registers (SMS).
  Casts between pointer types change nothing.
  An `int` variable passed to a `u8` parameter does the same: its `clrlwi` before the `stb` is in the block when the scheduler first runs, and the peephole drops it after, so the final code has the instructions of a float expression converted straight to the `u8`, in another order.
  Seen here: in the mesh loops of the waveBG overlays, `a *= refraction;` then `GXColor4u8(255, 255, 255, a)` with `s32 a` matched, where `GXColor4u8(255, 255, 255, (f32)a * refraction)` stored the first vertex's three 255s elsewhere (DrawScreenSpaceWaterOverlay, 69 wrong lines to 12, and four siblings).
  `a = a * refraction;` gave the same order but other registers in the clip at the top of the function (16 lines): only the compound assignment matched.
- Never access a field through a byte offset and a cast: the codegen almost always differs from a real field access (SMS).
  Add the field to the struct.
- **A missing `#include` makes the function implicitly `int`.**
  Seen here: `acosf` without `<math.h>` gave `xoris; lfd` int-to-float code after the call and a different frame (UpdateFreeRoamMapIconRotation).
  An int-to-float conversion right after a `bl` to a float function means a missing prototype.
  A missing `<math.h>` also turns the inline `sqrtf` into a `bl sqrtf` (WaveBGUpdateTitleScreen).
  When the arguments are pointers, `int`-sized values or constants and the result is unused or an int, the implicit declaration can compile to the same code, so a matching function can still lack a prototype.
  Seen here: adding 12 missing prototypes (`rand`, `PlaySfx`, `sndFXCtrl14`, `UnpackTexPalette`, `StopRainSfxLoop`, `CopyJsrgeousToARAM`, `ResetGameDataToDefaults`) across 8 game TUs changed no wrong-line count.
  The default warning level doesn't report these; `configure.py --warn all` turns each one into a `function has no prototype` error (see `tools.md` for the full warning build).
- **A `clrlwi` or `extsh` on an argument right before a `bl`, or none where the value is a wider type, shows the parameter's width.**
  Seen here: with `u8 alpha` on `DrawTexQuadOnWater`, `image.c`'s callers gained a `clrlwi` that the original doesn't have, so the parameter is `s32`.
  `extsh r6, r7` before `bl AddStuntScoreNotification`, for `buoyIdx == StartFinishBuoyIndex ? 1 : 0`, points to an `s16`, but an `s16` last parameter made UpdatePlayerStuntModeProgress 150 wrong lines to 459 and AddStuntScoreNotification itself 0 to 1; a fabricated inline wrapper `AddTimeBonusNotification(s16 player, s32 bonus, s16 finish)` gives the `extsh` at that call only.
  The same with `clrlwi` for a `u16` value passed to an `s32` parameter (CopyAnimFromARAMToSRAM).
- **An argument register that the caller sets but the callee has no frame slot for is an extra argument through a declaration without a prototype.**
  Every parameter passed in a register keeps a slot in the callee's frame (`CodeGen_AllocateArgumentSlots`), even an unused one, and a prototype that doesn't match the definition is an error.
  Seen here: UpdateWavePatches puts an `extsh` of `i` in `r4` before `bl BuildWavePatchGrid`, whose frame has no slot for it; `static void BuildWavePatchGrid();` with the call `BuildWavePatchGrid(patch, (s16)i)` matched the caller, where an `s32 i` passed that way gave 6 wrong lines and no argument swapped `r3` and `r4` (4).
- **A byte value computed before a call into a callee-saved register that a named local gets wrong can be an argument converted by a narrow parameter.**
  Seen here: `volume = expr; StreamOpen(path(), ..., volume, ...)` with a `u8 volume` local and an `s32` parameter gave the right instructions, but in two of three places `r30` where the original has `r31` (a named local is coloured after the temps).
  `StreamOpen(..., u8 volume, ...)` with the expression written in the argument matched all three (AudioSettingsUpdate, 11 wrong lines to 0, with `PAD_STACK(8)`); an explicit `(u8)` cast on an `s32` parameter fixed the registers but scheduled one load later.
  The callee then needed its own conversion: `s32 vol = volume; SetStreamVolume(vol);` (StreamOpen).
- **A `clrlwi rX, rX, 16` where the value is loaded into a `u16` local, and another at the call that takes a `u16`, means the value passed through something wider on the way.**
  Seen here: `u16 voice = table[c].fxId; ... PlaySfx(voice, ...)` lacked the second `clrlwi`; an `s32 voice = (u16)...` gave both but left an `mr` (a named local's copy doesn't coalesce), and `static inline void PlayCharacterVoice(s32 voice) { PlaySfx(voice, ...); }` matched (CharacterSelectUpdate, 1 wrong line to 0).
- **An `s16` loop counter passed or stored with the `extsh` of the loop test (`extsh r4, r5; cmpw r4, r0; blt` then `stw r4` or `mr r3, r4` in the body), where ours extends it again, goes to an `int`, not an `s32` (`long`).**
  The test promotes the counter to `int`, and only a conversion to the same type shares it.
  Seen here: `int StartingGrid[]` for `StartingGrid[i] = i;` (InitRaceProgressAndScores) and `AddTurboMeter(int racer, ...)` for `AddTurboMeter(i, 15);` (UpdatePassiveTurboRecharge, 1 wrong line to 0); a `(s32)i` cast changed nothing, an `(int)i` cast also matched.
  The same split shows in an inline: an `extsh` of an `s16` parameter and a new `mulli`/`add` for `&Array[player]` inside the inlined body, where ours reuses the caller's `&Array[player]`, is an `int` parameter, which the CSE doesn't merge with the caller's `s32` index.
  Seen here: `SetTurboMeter(int player, ...)` inlined into UpdatePlayerRaceProgress, whose `ctx = &RaceContexts[player]` ours shared (the 3 differing lines of the call to 0, every other caller unchanged in structure).
  The same holds for an `s16` local passed to a call and then used in `int` arithmetic: the original's `extsh rT, rV; mr r5, rT` before the call, with `rT` reused by `rowY - 8` and `rowY + 8` in later blocks, means an `int` parameter; an `s32` one gives `extsh r5, rV` at the call and another `extsh` at each later use.
  Seen here: `DrawSpriteTinted(Sprite*, int x, int y)` took DrawChampionshipDayWeatherTable and its two fade variants from 63, 92 and 114 wrong lines to 39, 68 and 69, with no change in the other callers.
  The difference can be only one instruction scheduled one slot off, when an `int` parameter shares the conversion with an `int` expression like `1 << player`: the shared conversion is a CSE object, so the backend keeps the copy into it, which changes the schedule before the copy coalesces away (`mwcc_whatif.py` names it as a kept `mr`, a `bcopy`).
  Seen here: `StartTurboRumble(int player)` for CheckPlayerStuntRings, whose loop-invariant `1 << player` and call `StartTurboRumble(player)` then share `(int)player` (the hoisted `slwi` of the chain arrays' index one `lfs` too early, 2 wrong lines to 0).
- **`fctiwz` going straight into a `u16` argument, with no `clrlwi`**: pass the float expression and let the parameter convert it.
  Seen here: `(s32)(x)` before a `u16` parameter adds a `clrlwi`; dropping the cast matches (UpdateSoundSpatialization, 95.40% back to 95.89%).
- **A `li r3, 0` scheduled into unrelated code before a `bl`, with `r3` not read before the call, is an argument**, even when the callee ignores it.
  Seen here: `CopyPadsToPlayerInputs(0)` in wrPause and wrMain, though the function never reads `r3`: its definition got an unused `s32` parameter (UpdatePauseMenuAndInputsMaybe, 70 to 27); the extra `li` changed the registers and frame of the whole function.
- **An argument register that the caller seems not to set**: a value loaded for a nearby expression can be the argument too.
  Seen here: `WavePatchInit`'s second argument is `NumHumanPlayers`, loaded into `r4` by the loop condition; the extern was missing the parameter (InitWaterAndWaves).
- **`extsh` of the new value before the `sth`, with no reload**, comes from the assignment being inside the condition.
  Seen here: `if ((WaveBGFadeAlpha -= 0x10) < -0x10)` (WaveBGUpdateWaves, 8 wrong lines to 5); a separate statement before the `if` reloads with `lha`.
- **`extsh rT, rV; sth rT` of a value loaded with `lha`, in a swap, is a `u32` temporary.**
  Seen here: `tmp = a[j]; a[j] = a[i]; a[i] = tmp;` on `s16` arrays gave the original's `extsh` before the last store with `u32 tmp`, and none with `s32`, `s16` or `u16` (DrawRacersBehindIndicatorsHUD, 6 wrong lines to 0).
- **`extsh rT, rV; sth rT` restoring a saved `s32` copy of an `s16` global, where ours stores `rV` bare, means the copy's definition was not the `lha` itself.**
  Constant propagation turns `extsh` into `mr` when the register's only reaching definition is an `lha` or an `extsh` (`GetKind` in `ConstantPropagation.c`), so the original's copy came from a CSE temp: the global was read twice, once into the copy and once in the next statement.
  Seen here: `prev = WeatherOrRaceIndex; ... WeatherOrRaceIndex = WeatherOrRaceIndex + dir;` kept the `extsh` at the later `WeatherOrRaceIndex = prev;`, where `+=` (a single read) dropped it (CourseSelectCycleWeather, 2 wrong lines to 0); `mwcc_whatif.py` showed it as a kept `mr`.
- **A mask that the value already fits in can cost a `clrlwi` later**: with a `u16 mid`, `u16 main = (mid >> 6) & 0x3FF` gave `clrlslwi r0, r0, 16, 2` at a later index, and `s32 main = mid >> 6` gave the original's `slwi` (dataInsertMacro, 1 wrong line to 0; its sibling functions keep the `& 0x3FF` and match).
- **`clrlwi. rV, r0, 16` (the low half tested at once in the variable's register), where ours has `clrlwi r0, r0, 16; mr. rV, r0`, is `x = arg & 0xFFFF;`, not `x = (u16)arg;`.**
  Seen here: `s32 character = arg & 0xFFFF; if (character < 0) ...` (LoadSoundStateStack, 21 to 18 in `try_variants.py`), in a function that tests the high half as `arg & 0xFFFF0000`.
- **`cmplw` followed by `divw` on one parameter can be a signed parameter compared with an unsigned field.**
  Seen here: with `s32 x`, `x <= points[0].x` compares unsigned, and `(dx << 10) / (x1 - x0)` with `dx = x - x0` is signed; with `u32 x` the division was `divwu` (EvalSfxCurve).
- **`clrlwi rX, r3, 16` right after a call that returns `u16`, instead of at the use** means the local is `s32`, not `u16`.
  Seen here: wrNameEntry's `DrawNameEntrySpriteDuotone`: `u16 width = GXGetTexObjWidth(..)` delayed the clrlwi and swapped the registers (6 wrong lines); `s32 width` matched.
- **An inlined `u16` function keeps its `clrlwi` even when the caller truncates the result again**: `x -= GetGlyphStringWidth(glyphs)` with an `s16 x` gives `clrlwi; subf`, the same with GC/1.0, 1.1 and 1.2.5.
  An `int` function that returns a `u16` local gives the same `clrlwi r3` in its own body, but its inlined copies drop the `clrlwi` where the result is truncated again and keep it where the full value is used.
  Seen here: `int GetGlyphStringWidth` with `u16 width` (it was `u16` with `int width`) gave the bare `subf` of DrawTextScaledRightAligned and DrawTextRightAligned (5 wrong lines to 0 each), kept the `clrlwi; xoris` before the int-to-float conversion in DrawTextCenteredX (which then needs no `(int)` cast), and kept GetGlyphStringWidth and its callers matching.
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
- **A `GXColor` argument made from `*ptr`** needs no local: a named `GXColor c0 = *p` local added 8 bytes of frame (wrNameEntry's `DrawNameEntrySpriteDuotone`).
- **A struct passed by value (`GXColor`) is copied to a fresh stack slot for each call and the callee gets a pointer to the copy**, so `lwz r0, N(r1); stw r0, M(r1); addi r9, r1, M` before each call, one slot per call site, and a pointer that a loop keeps in a callee-saved register (`mr r9, r31`).
  A prototype with `GXColor*` and a local copy per call gives the same copies but keeps `&tint` out of a register, and never matches the saved-register count.
  Seen here: `DrawNameEntrySpriteDuotone(.., GXColor color0, GXColor color1)` and `DrawRippledTileOverlay(.., GXColor tintColor, ..)` taking the colors by value (NameEntryDraw 113 to 58 wrong lines, DrawEndOfChallengeScreen 45 to 26, PasswordEntryDraw 108 to 2).
  Sometimes only the caller shows it, when the callee's code is the same either way (AudioSettingsDraw's call of AudioVisualizerDraw).
  The callee's code is the same for both spellings (waveBG's score didn't change).
- **`cmpwi` with no `extsh` on a value loaded with `lha` means an `s32` local.**
  Seen here: `s32 state = JetSkis[player].trickState;` and an `s32 points` took away the `extsh` before each compare that `s16` locals had (UpdatePlayerStuntModeProgress, 1371 to 1345 by try_variants).
  The same for a parameter: `DrawRaceHUD(s32 window)`.
- **One table read with `lha` in one function and `lhz` in another is a `u16` table**: `lhz` and an unsigned int-to-float conversion (no `xoris`, the `0x4330000000000000` constant) where the value goes straight to a float, `lha` where it is first stored into an `s16` local.
  Seen here: `BuoyMissMessageSizes`, the buoy miss marker sizes (DrawChampionshipRaceHUD with `f32` locals, DrawTimeAttackRaceHUD with `s16` locals).
- **`srawi` on a masked field, where ours has `srwi`, means the field is signed, and casts in other functions can confirm it.**
  Seen here: `((e->flags & 0x60) >> 5)` in DrawSprites needed `s32 flags` in `SpriteListEntry`, and SpriteInit's `(s32)(a->flags & 0x100) > (s32)(b->flags & 0x100)` then needed no casts.
