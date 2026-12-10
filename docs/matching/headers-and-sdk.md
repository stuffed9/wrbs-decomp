# Headers and SDK sources

Where the SDK headers come from, which ref to take each SDK file from, generated headers, dtk symbol quirks.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

## Headers

`include/dolphin/`, `include/charPipeline/`, `include/libc/` and friends are copied from `refs/dolsdk2001/include` (commit eb1234c).
Our `types.h` just includes `dolphin/types.h`.
The game links SDK code that the 2001-05 SDK doesn't always match exactly, so a prototype may need fixing.
Game copies of SDK code exist: quickView's `UnpackTexPalette` is texPalette.c's static one, exported.

`include/wr/jetski.h` is the shared `JetSki` and its nested structs (`HullPoint`, `PlayerInput`, `RiderAnim`...).
It is generated from the Ghidra "Export C header" file by `tools/ghidra_header_to_c.py` (see its docstring): re-export from Ghidra and rerun it, don't edit the header by hand.
The script fails when an offset differs from what the compiler would compute, and it writes a C file of `offsetof` checks.
Ghidra's field types can be wrong where the code proves otherwise: `dolphinMode` was `short` but the game loads it with `lhz`.
Fix such a type in Ghidra, then re-export, so that the header never needs hand edits.
`include/wr/camera.h` is generated the same way from `headers/camera.h` (`--config camera`).
`include/wr/weatherparams.h` is generated from `headers/all_USE_GREP.h` (`--config weatherparams`).
`include/wr/cpuracerstate.h` is generated the same way (`--config cpuracerstate`).
`include/wr/coursecollision.h` is generated the same way (`--config coursecollision`).
`include/wr/staticcollision.h` (the wall and terrain grids of the .env file), `include/wr/wavezone.h` and `include/wr/animal.h` are generated the same way (`--config staticcollision`, `wavezone`, `animal`).
`headers/all_USE_GREP.h` is written by the Ghidra script `ExportTypesForDecomp.py` (in the user's `ghidra_scripts`), together with `headers/types/`, from the types selected in the Data Type Manager.
It can fall behind Ghidra: regenerate an existing header first and check that it comes out unchanged before trusting the export, and when a field is changed in Ghidra, make the same change in the export (or re-export).
`gamekind.h`, `sprite.h`, `scene.h`, `filecontents.h`, `timerecord.h`, `breakable.h` and `quickview.h` in `include/wr/` are written by hand, because they are small or because the generator doesn't handle their unions.
Put a struct that more than one TU uses in `include/wr/`, not in the `.c` files.
To check a header change, rebuild the TUs that include it and compare the `.o` files byte for byte against a build from before the change.
- **`sqrtf` and `sqrt` use literals, not `static const double`s.**
  The SDK header's `_half` and `_three` were emitted at the start of `.sdata2`, where the original has `.5` and `3.0` in first-use order, in the middle of the section.
  With literals in `include/libc/math.h`, wrSetCourse's `.sdata2` matches byte for byte, and the 8 other TUs that include it keep their `.text` and lose exactly those 0x20 bytes.
- **`stfs fX, off(r1); lfs f1, off(r1); psq_st f1, 0(rP), 1, qr2` is the SDK's `OSf32tou8(&val, p)`** (GQR2 is the u8 fast cast).
  The 2001 SDK form is pikmin's: `lfs f1, 0(in); psq_st f1, 0(out), 1, OS_FASTCAST_U8`, in `include/dolphin/os/OSFastCast.h`; ac-decomp's later one goes through a stack word and an `lbz`.
  `val` is an address-taken local, so every assignment to it is stored, and one stack slot serves all the calls.
  Seen here: InitWaterRadialGradientTex and UpdateWaterRadialGradientTexIncremental (RGBA8 texels, `OSf32tou8(&val, dst + 1)`, `dst + 32`, `dst + 33`).
- **A 4-step `frsqrte` with a `volatile float` result is the float `sqrt`** of `include/libc/math.h`, where `sqrtf` has 3 steps.
  Seen here: FindRacingLineBuoyIndexAheadOfPlayer (wrRaceLogic) has 4 Newton steps and `stfs`/`lfs` of the result; no other TU called `sqrt`, so giving it the 4th step changed no other `.o`.
- **MWCC aligns a `u64` struct field to 8 bytes, so a `u64` at an offset that is only 4-aligned needs `#pragma pack(4)` around the struct.**
  The symptom is every field after it 4 bytes late and the struct 8 bytes bigger (`addi r28, r28, 0x410` for a 0x408-byte stride).
  Seen here: MusyX's `SYNTH_VOICE` has `u64 cFlags` at 0x114 (refs/pkmn-colosseum's `synth_voice.h` uses `pack(4)` for the same reason); without the pragma, snd_synthapi's SynthDeactivateStudio read `studio` at 0x123, and with it every MusyX unit that uses the struct matches.

Each TU's external functions are declared in `include/wr/<TU>.h`, and the `.c` file includes its own header, so the compiler rejects a definition that disagrees with it.
`quickView.c` uses the existing `wr/quickview.h`, and `wrParticle.c` uses `wr/particle.h`.
Don't write a local declaration of another TU's function: add the prototype to that TU's header.
The one exception is wrMainMenu.c's `s16 GetWeatherIndexForDifficulty`, so wrMainMenu.c doesn't include wrRace.h (see its comment).
Where a type is only passed by pointer, the header forward-declares it, like `typedef struct JetSki JetSki;`.

The global variables that more than one TU uses are declared `extern` in the header of the TU that owns them, in address order after its functions.
The owner is the TU whose sections hold the object in `config/GWRE01/splits.txt`.
Where the `.sdata` and `.sbss` aren't split, it is the TU between the neighbouring objects whose owners are known, in link order: `CourseId`, `NumHumanPlayers`, `NextGameState` and `pRenderMode` open wrMain.c's small data, though wrMain.c doesn't use all of them.
A variable that only its own TU uses stays a local `extern` there until the TU defines it.
So does one whose owner the layout can't tell, in a gap between two splits (`GetUpMinFrames`, `TrickStickWindowFrames`, `SoundTestCheatEnabled`, `StartLineCollisionInfoPerCourse`...).
- **An object of 8 bytes or less in `.data`, `.bss` or `.rodata` is declared without its first dimension** (`extern s16 PlayerCamOverrideMaybe[];`): with its size, MWCC addresses it through r13 and the link fails (see data-and-sections.md).
- **Where the TUs' local `extern`s disagreed on signedness, the header has the type that compiles every TU to the same code**, and the definition was changed to it where the TU's own code doesn't care.
  Seen here: `ButtonDownBitfield` is `s32` (wrMainMenu, wrTutorial, wrResult and wrAudioVisualizer compare it signed, and wrMain's definition was `u32`), `RaceTimerHeld` `s8` (`extsb.` in wrRaceLogic), `StartCountdownFramesLeftMaybe` `s32` (wrStatus), `GameStateFrameCounter` `u32`, `WallHitPredictedAhead` and `StrongwaterKeepWindowBroken` `s8`, `SoundVolumeCurve` `u8`, `SfxNumGroupNames` `s32`.
  Test such a change against every TU that uses the variable: an `if (x)` is `extsb.` for an `s8` and `cmplwi` for a `u8`.
- **`RainAlphas` stays a local `extern` in wrParticleTypes**: it is in wrWeather's `.sbss`, but wrParticleTypes addresses it with `lis`/`addi`, as an array without a size, and in wrWeather.h without a size it would move the definition out of `.sbss`.
- **A header with an anonymous struct shifts the numbers of MWCC's local labels** (`@155` becomes `@156`), and of function statics (`sheepSound$93`): the `.o` changes, but not the code or the DOL.
  Seen here: wrSound.h includes `musyx.h`, which has one; wrMusic's `.o` changed from it alone.
  To compare objects across a header change, mask `@[0-9]+` and `\$[0-9]+`.
- Other leftovers: wave.c declares `JetSkiShadowTexObj` (one `GXTexObj`) as an array that it indexes by `PlayerWindowToRender` (always 0 there, in one player mode), waveBG.c reuses `JetSkiWakeArray`, a struct private to wave.c, as a `u8` array, and wrMainMenu.c keeps wrRace's variables local, as it can't include wrRace.h.
Check for calls without a prototype by compiling with `-requireprotos`: MWCC otherwise accepts them silently.

## SDK sources

Seen here: the DOL has `Dolphin OS $Revision: 37 $` built `Jul 19 2001 05:43:42`, the same OS as pikmin's GPIJ01/GPIE01 (`OS_BUILD_VERSION 20010719L` in `refs/pikmin/include/Dolphin/OS/OSVersion.h`).
The DSP library says `May 22 2001`, the dolsdk2001 date.

- Start from `refs/dolsdk2001/src` (our headers come from it): most files match as they are.
- When a function differs, take pikmin's version, with its `OS_BUILD_VERSION` and `VERSION_GPIE01_00` conditionals resolved (OSRtc, OSReset, OSResetSW, OSReboot, OSUartExi were done this way).
  pikmin's `STACK_PAD_VAR`s were not needed for any of them.
- **The MusyX SDK's own libraries are the game's MusyX: compare against them before guessing.**
  `refs/MusyX/MusyXSDK_1.5/HW2/lib/musyx.a` (release, 2001-06-24) has the same code as the game, with every `static` function kept and named: helpers that the game's linker dropped after inlining them (`InsertMacros`, `GetPoolAddr`...) are still there, with the `bl`s each one makes.
  `musyxD.a` has DWARF 1: the real function, parameter, local and static names, `static` or not, struct layouts and source paths (`D:\project\dolphin\runtime\s_data.c`, compiled as C++).
  Its code is unoptimized enough to keep the statement order, and has asserts (`OSPanic` with line numbers) that release drops.
  `tools/extract_ar.py <lib.a> <out dir>` extracts either library (GNU ar fails on the debug one), `build/binutils/powerpc-eabi-objdump.exe -dr` disassembles a member, and `build/tools/dtk.exe dwarf dump <member>.o -o <out>.c` prints the debug info as C.
  Both `.comment` sections say 2.3.0.1, which GC/1.0 to 1.2.5 all write, so they don't name the compiler.
  Seen here: s_data.c linked from these (`InsertSamples` and the other helpers, `static` `InsertData`/`ScanIDList`, `gs` and `sp`).
- **Check each static helper against its `musyx.a` copy with `tools/lib_diff.py`.**
  Our `.o` emits a plain `static` helper even when it is inlined everywhere, like `musyx.a` does, so the helper can be compared on its own before the function that inlines it.
  Seen here: of the 40 helpers that MacHandleActive's cases became, 35 matched their copies on the first build, and the diffs of the others pointed at the fix (a missing `return 0;`, ternaries for `McmdModeSelect`, `McmdPitchSweep`'s `int num` and single local); MacHandleActive went from 155 wrong lines to 7.
  The copy is a strong hint, not proof on its own: `HandleNotes`'s copy-matching spelling made SeqHandle worse (80 to 110) until the missing `SetNoteTime` helper was in, then it took SeqHandle to 10.
  When the copy and the game disagree, look for another difference: `GetGlobalEvent` matched its copy only as `if ((ev = ...) != NULL)`, which broke its inlined copy in HandleTrackEvents, until `SetTickDelta` took the debug build's form (see [stack-frame-inlines.md](stack-frame-inlines.md)); then both matched.
- **Follow musyxD.a's form of a helper even when ours already matches its musyx.a copy.**
  A helper that compiles to the same code on its own can still inline differently: other temps, another statement count, other colouring in the caller.
  Seen here: GeneratePublicID's retry written as in the debug build, `id = NextPublicID++;` instead of `id = NextPublicID; NextPublicID = id + 1;`, took SndStreamAllocEx, which inlines it, from 127 wrong lines (registers only) to 0.
  `tools/musyx_dwarf_diff.py` lists the signatures and locals that differ from the DWARF.
- **MusyX is compiled as C++, with `-bool off` and C linkage.**
  Seen here: musyxD.a's DWARF says "Language: C++" for its units (MWCC writes "C89" for C), and the release statics have unmangled names, so the code is inside `extern "C"`.
  synth.c only linked as C++, which gives its `.sbss` order (see [data-and-sections.md](data-and-sections.md)); C++ alone added a `clrlwi` to `volUpdate = (...) != 0` (see [types-and-arguments.md](types-and-arguments.md)), and `-bool off` removed it.
  Every MusyX unit is built so: `MusyXLib` in configure.py has `-lang=c++ -bool off`, and each body is in `#ifdef __cplusplus extern "C" {`; musyx.h and musyx_internal.h have the usual guards, `NULL` is `0` under C++ in dolphin/types.h, and `void*` results (`salMalloc`, `DataGetLayer`) are cast.
  The SDK headers that MusyX includes need the guards too, or the link fails on mangled names (`DSPHalt()`, `ARQPostRequest(...)`, `powf(float,float)`): dolphin/dsp.h, dolphin/ar.h, cmath.h and libc/math.h have them.
  Seen here: the 21 units that had linked as C all still matched as C++, once hw_dolphin.c and hardware.c declared their uninitialized globals in address order instead of reversed (see [data-and-sections.md](data-and-sections.md)).
- **MusyX's asserts and debug messages are statements in the release build too.**
  musyxD.a calls `OSPanic` and `OSReport` from them; `tools/musyx_asserts.py <debug .o>` lists them per function with their messages, and musyx_internal.h has `MUSY_ASSERT(cond)` (for the "Failed assertion <cond>" ones), `MUSY_ASSERT_MSG(cond, msg)` and a variadic `MUSY_DEBUG(...)` (fabricated names) that expand to `((void)0)`.
  The condition is in the debug asm before each call: a `bne` over the `OSPanic` means it asserts that the compared value is non-zero.
  Seen here: adding them to every unit changed no matching function; an assert in a `default:` that the source didn't have (SndOutputMode, SeqVolume, the reverb and chorus callbacks) needs that `default:` added.
  They change nothing but the inlining gate (see [inlining.md](inlining.md)).
- **musyxD.a was built with `-opt off -g` (level 0 with the peephole pass), `-inline off`, and asserts that call `OSPanic(__FILE__, __LINE__, "Failed assertion " #cond)`.**
  With `-DMUSY_DEBUG_BUILD`, musyx_internal.h gives those versions of the `MUSY_*` macros, and `tools/musyx_debug_diff.py` compiles a unit so and compares every function with the debug copy (see [tools.md](tools.md)).
  `-g` changes the code: parameter copies are kept and used (`addi r30, r4, 0`, then `lwz r0, 0x4(r30)`), and redundant moves before calls stay.
  Seen here: synthmacros matched 15 of 96 functions at plain `-O0`, 27 with the peephole pass, and 81 with `-g` too; the compiler version (1.0 to 1.2.5n) made no difference.
  seq, synthvoice, snd_synthapi and s_data then differed in 1 to 5 functions each.
- **The debug copy shows how each value reaches an expression, when the release build only shows a reordering.**
  At `-opt off` a `u8` variable is zero-extended (`clrlwi`) at each read in a compare or arithmetic, so a compare of its register without the `clrlwi` means the compare used the value of an assignment, not a read of the variable.
  Seen here: DoSetPitch's debug copy had `srwi r23, r0, 24; cmpw r24, r23` and then `clrlwi r0, r23, 24` for `oKey - key`; `if (key > (oKey = (svoice->sInfo >> 24) & 0xFF))` gave exactly that, and matched the game too, where every other spelling of the compare and the cast left two instructions swapped (the `& 0xFF` matters: with `(u8)` or no cast the assignment's value was read back with a `clrlwi`).
- **The debug copy shows casts and assignments that the release build optimizes away.**
  Seen here (synthmacros, each matched the debug copy and still matched the game):
  `if ((addr = DataGetMacro(...)) != NULL)` gives `mr. r31, r3` where `addr = ...; if (addr != NULL)` gives `mr; cmplwi` (McmdIfKey, McmdIfVelocity, McmdIfModulation, McmdIfRandom);
  `(u8)(x >> 8)` and `(x >> 8) & 0xFF` put the operands of a compare in other registers (McmdIfVelocity, McmdIfRandom);
  `s16 step = (u16)(cstep->para[0] >> 16);` has no `extsh` at the assignment, where no cast or `(s16)` has one (McmdAddAgeCounter, McmdAddPriority);
  `slevel = 4096.f * sScale;` and `(u16)(s32)(4096.f * sScale)` load the converted value into other registers (McmdSetADSR);
  and two independent statements in the other order are two instructions in the other order (MacStart's `svoice->fxFlag = 1;` before `key &= 0x7f;`).
- **At `-opt off` the saved registers go to variables by how often they are used, so the debug copy's registers count the reads of each variable.**
  `allocate_saved_gprs` (`refs/mwcc/src/backend/CodeGen.c`) gives the next saved register to the parameter or local with the highest use count (`COptimizer_RecordObjectUse`), and a local wins a tie with a parameter.
  The DWARF gives each variable's register, so a variable in a lower register than the DWARF says is read too often in our source, or another one too rarely.
  Seen here: DoPanningSetup's debug copy had `cstep` in `r28` above `mstime` in `r27`; with `mstime = (u16)(...); svoice->panTime[pi] = mstime;` both had 3 uses and `mstime` won the tie, and `mstime = svoice->panTime[pi] = (u16)(cstep->para[0] >> 16);` (2 uses) matched both builds.
  The DWARF registers also showed that our `width` and `mstime` were swapped: `mstime` is the time, stored into `panTime`.
- **The debug copy has every `static` helper as its own function (`-inline off`), so it lists the helpers that the release build inlined.**
  Seen here: musyxD.a has `mcmdPreAuxASelect`, `mcmdPreAuxBSelect` and `mcmdPostAuxBSelect`, which we had written as `SelectSource` calls in MacHandleActive's switch; as helpers like the other `Mcmd*Select` ones they matched the debug copy, and the game didn't change.
- **The debug copy shows where an assert goes, which the release build can't.**
  Seen here: MacMakeActive, MacMakeInactive and MacSampleEndNotify check `macState` and return before the `addr` assert in musyxD.a; with the assert moved after the early return, all three matched the debug copy (81 to 84 of 96), and the game still matched.
- **Runtime, MSL_C and MetroTRK come from melee first, then ac-decomp.**
  Seen here: most of melee's Runtime and MSL files match as they are, and `string.c` is ac-decomp's with melee's `strcpy` and `strcmp`.
  This game's `__va_arg` needs melee's `type == 4` case, which ac-decomp's doesn't have.
- **Our MetroTRK is older than melee's.**
  Seen here: the DOL says `MetroTRK for Dolphin v0.5`, and melee has v0.8.
  `TRK_flush_cache` has no `dcbf`, and `TRKTargetCPUMinorType` is in `mpc_7xx_603e.c`.
  Compile it with GC/1.2.5: melee's GC/1.1p1 gives `addi r1; lwz r0, 4(r1)` where the original has `lwz r0, 0xc(r1); addi r1` (GC/1.0, 1.1 and 1.2.5 all gave the same score here).
  Seen here: compiler versions and `-O` or `-inline` options don't change those frames, so the larger frames come from the source (`TRKDispatchMessage` and `TRKTestForPacket` match with `u8 _[n]` padding at the right position, see `include/placeholder.h`).
  Name the `msghndlr` functions from `gTRKDispatchTable`: the table's slots are the same as melee's.
- **MetroTRK is built with `-proc 603e`, not `-proc gekko`.**
  Seen here: functions whose only difference was one instruction scheduled a slot away (a `stw` before or after an `add` in the inline `TRKAppendBuffer1_ui8`, a pointer step before or after a loop's `i++`) all matched with `-proc 603e`, and the matching TRK functions went from 95 to 109 of 128 with no regression.
  `-proc 750` and `-proc 604` were much worse, and `-proc 7400` was the same as gekko.
  No source spelling of the inline changed that order: when a few-instruction scheduling difference resists every rewrite in a library, try the other `-proc` machine models.
  MusyX is gekko: `-proc 603e` took it from 316 to 222 matching functions.
- **What v0.5 doesn't have, compared with melee's v0.8.**
  Seen here: no `TRKDoOverride` and no `ConvertAddress`; `TRKTargetAccessMemory` has no second `TRK_flush_cache` of the untranslated address; the error switches of `msghndlr` have no `kInvalidProcessId`, `kInvalidThreadId` or `kOsError` cases.
  The reads in `TRKDoFlushCache`, `TRKDoReadRegisters`, `TRKDoWriteRegisters` and `TRKDoStep` are followed by a `TRKTargetStopped()` check, and their stack locals are in the reverse of melee's declaration order.
  The FPSCR write path of `TRKPPCAccessFPRegister` stores `stfd f1, 0(r3)` where v0.8 has `lfd`.
  `__OSActiveThreadQueue` and `__OSCurrentThread` are only declared `AT_ADDRESS` in `targimpl.h`: melee's extra definitions in `targimpl.c` made our `.bss` 0xC too big.
- **MSL math has weak out-of-line copies of `math.h` inlines.** Seen here: `fabs__Fd` (8 bytes, before `__ieee754_pow`) is the weak copy of `math.h`'s `fabs` kept from `e_asin.c`, whose `asin` the linker dropped, so it is its own unit; `fabsf__Ff` is the same in `hyperbolicsf.c`.
  In `e_pow.c`, `scalbn` is the same kind of copy and `#pragma dont_inline on` keeps the call (without it, `scalbn` is inlined and dead-stripped, and `.text` is 0x20 short).
- **`fabs` and `fabsf` as inline functions cost frame space that the intrinsics don't.**
  Our `libc/math.h` makes them macros for `__fabs` and `__fabsf`; SMS's MSL `math.h` has `inline double fabs(double f) { return __fabs(f); }` and `inline float fabsf(float f) { return __fabsf(f); }`, which the weak copies above come from.
  Seen here: wrRiderPose.c with those two inlines matched ComputeRiderLeanPoseBlendMaybe (16 unexplained bytes below its inline temporaries, `PAD_STACK(16)` before) and fixed the float registers of ApplyRiderBobMaybe's tail (24 wrong lines to frame-only).
  But in math.h itself they cost wrRider.c's TriggerRivalBumpDodgeMaybe and wrRiderAnim.c's PickFinishOrRetireAnimMaybe a 4-byte slot each (0 to 29 and 0 to 25 wrong lines), so wrRiderPose.c defines them itself (not solved: why the TUs differ).
  So for a frame a few bytes short in a function that calls `fabs`/`fabsf`, try them as inlines.
- **`powf` needs SFA's flags.** Seen here: `exponentialsf.c` matches with `-O2,p -opt nopeephole,nopropagation`.
- **After adding a new source file, rerun `configure.py`.** Until then, `score_unit.py` reports every function of that unit as missing.
- `DolphinLib` in configure.py uses the release flags of the dolsdk2001 Makefile: `-char unsigned`, but `-char signed` for mtx and CARDOpen, and `-ir src/dolphin` for the private headers.
  dvd is `-char unsigned` here, unlike that Makefile: seen here, `-char signed` left six `extsb` in `__fstLoad` and 78 more wrong lines in dvdfs.c.
- **An `asm` function that ends in `blr` gets a second `blr`** from the compiler, and dtk makes it a separate 4-byte function (`PSVECSquareMag`); the same for `frfree; blr` after an inline `blr` (OSReboot's `Run`).
  Merge them into one symbol in symbols.txt.
- `nofralloc` asm functions with `entry` labels (`__OSDBJump`, `SystemCallVector`) are named after their first label by dtk; give them the function's name with `scope:local`.
- Several of our SDK symbol names were guesses that the sources corrected (`OSSetAbsAlarm`, `OSGetResetSwitchState`, `MTXRotRad`...): check our name against the source order and sizes before trusting it.
- **MusyX's hand-written asm functions** (`HandleReverb` in creverb, `do_src1` and `do_src2` in chorus_fx) are `asm static` functions with `nofralloc`, generated from the dtk `.s` of the unit (strip the address comments, `.L_xxx` becomes `L_xxx`).
  They match as they are, and the Dolphin SDK's `axfx/reverb_std.c` and `chorus.c` have the same asm with other register numbers, so the rest of the unit can be taken from there with `salMalloc` for `OSAllocFromHeap`.
  Seen here: creverb and chorus_fx, 0 wrong lines on the first build.
