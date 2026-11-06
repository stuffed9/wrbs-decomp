# Matching notes

Techniques and tools for getting WRBS functions to match, collected from other decomps (`refs/`) and from our own work.

Where a fact comes from:

- **Seen here**: we hit it in WRBS.
- **(SMS)**: measured by the Super Mario Sunshine decomp (`refs/sms/docs/AGENT_MATCHING_TIPS.md`).
  SMS uses GC/1.2.5 like us, but it is C++ with `-inline deferred`, and we may really be on 1.0 or 1.1.
  Treat these as strong leads, not facts, until a WRBS function confirms one: then change the mark to "Seen here".
- Other facts name their source (melee wiki, tww docs).

When the notes disagree with what you see, trust the asm and fix the notes.

## Contents

This file is long: read the sections that apply to your problem, and skim the rest so you know what's there.

- [Where to start](#where-to-start): the order to fix differences in, and where in `refs/mwcc` to read the compiler.
- [Compiler facts](#compiler-facts): compiler version and flags, `fp_contract`, `int` vs `s32`, `char`, float constants, casts and signedness.
- [Data and sections](#data-and-sections): `.sdata` vs `.data`, string literals, global pooling, `.bss` order, stripped functions.
- [Control flow](#control-flow): branch order, ternaries, switches, range checks, `goto`-like returns, argument evaluation order.
- [Inlining (SMS)](#inlining-sms): the 15-statement gate, the inline pass ladder, when a call stays a `bl`, spotting inlined wrappers.
- [Loads, stores and CSE (SMS)](#loads-stores-and-cse-sms): no reordering, cache-killing calls and stores, global vs local base, locals in memory.
- [Register allocation](#register-allocation-twwdocsregallocmd-sms): what to try for regalloc, and how declaration order, temps and aliases pick registers.
- [Loops](#loops): unrolling and the counter type, strength reduction, constant hoisting, pointer advances.
- [The stack frame](#the-stack-frame): frame arithmetic, what reserves a slot, where locals go, what to do with a frame difference.
- [Permuter results](#permuter-results): how to read permuter output, how long to run it, `try_variants.py` first.
- [Headers](#headers): where the SDK headers come from.
- [SDK sources](#sdk-sources): our SDK version (pikmin's), which ref to take each file from, dtk symbol quirks.
- [Tools](#tools): `func_diff.py`, `try_variants.py`, `dump_data.py`, objdiff, m2c, decomp-permuter, with command lines.
- [Linking a TU](#linking-a-tu-melee-wiki-guide-to-linking-tus): the steps from all functions at 100% to a linked TU.

## Where to start

Fix the differences in this order (SMS):

1. control flow and the order of calls,
2. the order of loads and stores,
3. instruction selection,
4. registers,
5. the stack frame.

The frame, the prologue/epilogue shape and the registers look easy but are the hardest to fix directly.
They often fix themselves when steps 1 to 3 are right.
Registers can depend on the frame: the temps of a correct inline change the colouring order.

For problems that don't yield to guesswork (a register rotation when every instruction matches, a frame a few slots off, a load that MWCC keeps or drops for no visible reason), read the compiler.
`refs/mwcc` is a matching decompilation of `mwcceppc.exe` for GC/1.0 to 1.3:

| Topic | Files |
|---|---|
| Parser, expressions, inlining | `src/frontend/` (`CInline.c`, `CExpr.c`, `CDecl.c`, `CParser.c`) |
| IR optimizer: copy propagation, CSE, struct scalarization | `src/optimizer/Iro*.c` (`IroCSE.c`, `IroPropagate.c`, `IroSubable.c`, `IroVars.c`, `IroLinearForm.c`) |
| Code generation, register colouring, scheduling, stack frame, peephole | `src/backend/` (`CodeGen.c`, `Coloring.c`, `InterferenceGraph.c`, `Scheduler.c`, `StackFrameEABI.c`, `Peephole.c`, `StrengthReduction.c`) |

Use it to explain a codegen difference, then find a source spelling that a person would write.

## Compiler facts

- Game code: GC/1.0, 1.1 or 1.2.5 (we use 1.2.5).
  Seen here: three wrFreeRoam functions (`DrawFreeRoamMapMaybe`, `UpdateFreeRoamMapIconRotation`, `DrawFreeRoamCompass`) get the same score on all three versions, and 1.1p1 is worse (`DrawFreeRoamCompass` goes from 0 to 58 wrong lines), so the version doesn't explain their stack differences.
  Not 1.2.5n: the game has instructions scheduled after `addi r1, r1, N` (stack frame freed), which the 1.2.5n patch prevents.
  Not 1.3+: those store LR after the `stwu`, the game stores it before (`mflr r0; stw r0, 0x4(r1); stwu ...`).
- Game code is built with `-inline auto` and without `-inline deferred`.
  So MWCC can inline a `static` helper only into functions defined **after** it in the file (SMS), and functions come out in source order.
- **`fp_contract` is off for game code**: no game TU has `fmadds`/`fmsubs`.
  With it on, `a + b * b` came out as `fmadds` (UpdateRumbleFromImpacts).
- **`int` vs `s32` (`long`) for float conversions**: two `stfd`s of one `fctiwz` mean one type, one `stfd` the other.
  Seen here: `v = (s32)f;` stores the result twice when `v` is a `long`, once when it's an `int` (UpdateRumbleFromImpacts uses both).
  SMS measured the opposite (`int` twice, `s32` once; `MSHandle::MSACos`).
  TODO: find out why; it may depend on how the value is used afterwards, or on C vs C++.
- **Plain `char` is unsigned, and compares signed**: `lbz` + `cmpwi` is a `char` variable; `u8` gives `cmplwi`, `s8` gives `extsb` (EndOfRacePhase).
  Check a field's type against every read of it in the DOL (`grep -n "0x55(" build/GWRE01/asm/*.s`): `CpuRacerState.recoveryPhase` is compared with `cmpwi` everywhere, so it is `char` (CpuUpdateRecoveryButtons), and `JetSki.smthCanCollide` is tested with `extsb.` everywhere, so it is `s8` (CpuUpdateTargetNode).
- **`x += -2.0f` vs `x -= 2.0f`**: the first gives `fadds` with a `-2.0` constant, the second `fsubs` with `2.0` (UpdateLighthouseBeam).
- **A 1-iteration `for (i = 0; i < 1; i++)`** keeps `i` in a register (`li r0, 0; slwi r0, r0, 5`) when it indexes an array of structs, with the base reused from a neighbouring `.bss` object (InitLighthouse).
- **Write folded constants as expressions.** MWCC folds `1.0f / 16` and `(f32)(M_PI / 180.0)` into one `.sdata2` constant, so the expression matches the same bytes as the decimal and is what a person would write (see Goal in `../CLAUDE.md`).
  The cast to `f32` is needed: `M_PI / 180.0 * x` is double arithmetic (`fmul` + `frsp`), `(f32)(M_PI / 180.0) * x` gives `fmuls` (wrLighthouse).
  Some TUs use a truncated `3.14159f` instead of `M_PI`; check the constant before choosing.
- **`x / 2.0f` vs `x * 0.5f`**: MWCC turns both into a multiply, but `* 0.5f` puts the constant first (`fmuls fD, fHalf, fX`) and `/ 2.0f` puts it second (wrhudmap).
- **`0.0f + y` vs `0.0f * x + y`**: MWCC folds the first away, but the second keeps an `fadds` with a `0.0` constant (the `fmuls` is gone) (`PausePulseColor` in wrPause, a lerp from 255, 200, 0).
- **`-x` vs `-1.0f * x`**: `-x` gives `fneg`; an `fmuls` by a `-1.0` constant means the source wrote `-1.0f * x` (SMS).
- **Check an argument against the callee.**
  Seen here: `RaceStateInit(JetSkis)` had a phantom argument that added a `mr r3, r4` and moved registers (RewardStateInit).
  m2c lists whatever is left in `r3`/`r5` as an argument, and the source then has a call with an argument that does not exist: `WaveBGUpdate(CreditsLetters)` emitted a real `addi r3`, and `WaveBGDraw` never reads `r3` (wrCredits).
  A function without a prototype also compiles as a `bl`: `abs` without `<stdlib.h>` is a call to a function, not the intrinsic.
- **`r4` loaded before an `OSReport`** that doesn't seem to need it: the message has a `%d` and the value is its argument.
- **`extsh` on a `u8` passed as an `s16` argument** means an `int` expression: `GXPosition3s16(0 + off, ...)` sign-extends, `GXPosition3s16(off, ...)` doesn't (wrTransition, where the x values are `-128 - off`, `0 - off`, `0 + off`, `128 + off`).
- **Signedness and width show in the compare**: `cmpwi` vs `cmplwi`, `extsb`/`extsh` vs `clrlwi`.
  Fix the declared type (of a parameter, a return value, a local, a field) before you add a cast (SMS).
- **A cast on a store**: `clrlwi r0, r3, 24; sth r0` after a call is `field = (u8)f();`; without the cast, MWCC stores `r3` directly (SMS).
- **Redundant casts are not free**: `((u16)x & 0xFFF0)` emits a dead `rlwinm` that the scheduler sees before MWCC removes it, and that changes registers (SMS).
  Casts between pointer types change nothing.
- Never access a field through a byte offset and a cast: the codegen almost always differs from a real field access (SMS).
  Add the field to the struct.
- **A missing `#include` makes the function implicitly `int`.**
  Seen here: `acosf` without `<math.h>` gave `xoris; lfd` int-to-float code after the call and a different frame (UpdateFreeRoamMapIconRotation).
  An int-to-float conversion right after a `bl` to a float function means a missing prototype.

## Data and sections

- `.sdata`/`.sbss`/`.sdata2` hold objects of 8 bytes or less; bigger ones go to `.data`/`.bss`/`.rodata`.
  `const` initialized data goes to `.rodata`/`.sdata2` (float literals end up in `.sdata2`).
- **Small arrays go to `.sdata` too.** An 8-byte table found in `.data` was declared without a size first (quickView's `VtxIndexTypes` and `VtxClrAttrs`, which binView reaches through separate bases).
  An array declared without a size (`names[]`) always goes to `.data` (SMS).
- **String literals of 8 bytes or less go to `.sdata`**, longer ones to `.data`, each in order of first use.
  Literals in a data initializer are emitted before the object (wrBreakable's `BreakableDefinitions` names).
- **A float constant in `.sdata`** (writable) instead of `.sdata2` is a temp made for a `const T*`/by-reference argument, not a literal (SMS, from C++ `const T&`; may not apply to C).
- **Global pooling** (melee wiki, Matching-Tricks): when a function makes 3+ references into one `.data`/`.bss` section, MWCC addresses them all from the section base (`...bss.0` + offset).
  So a run of globals reached from one base register is not necessarily a struct.
  A direct reference to a symbol anywhere means it really existed as its own object.
  Except for the first object of a section: the DOL has no relocations, so dtk names a pooled `...bss.0 + 0` with that object's symbol.
  Seen here: wrTransition's `ScreenTransition2_ConvergingImages` shows `WaveMaskTexObj@ha` in the original asm, but only matches with the object defined in the TU (pooled, base hoisted to the prologue); as an `extern` the base was loaded at first use.
  `.sbss` never pools.
  Seen here: our `VoiceSfxQueue` uses show up as `...bss.0`; objdiff resolves them fine.
  Seen here: quickView's functions address its whole `.data` (tables, then strings) from `TexCoordIds`, so our `.data` must match byte for byte before their offsets do.
- **Pooling needs `static` objects** (seen in wrLoader).
  With a global queue struct, `LoaderAddFile` addressed it directly.
  Making it `static` made MWCC address it from `...bss.0`, like the original.
  Globals can share a pool, though.
  Seen here: wrCamera's global `Cameras` (other TUs use it) is reached from `...bss.0`, which starts at the `static` `CameraControllers` before it.
  Statics are laid out before globals, so making `CameraControllers` static fixed the order; with two globals, declaration order changed nothing.
  A function that touches only one object may still use that object's own symbol (`LoaderIsQueueEmpty`).
- **A pooled `.bss` base that is not at the start of the TU's `.bss` means a TU boundary.**
  Seen here: wrLighthouse's viewport functions address their statics from `WindowViewportTables`, 0x58 bytes after the lighthouse globals.
  So they are a separate TU (wrViewport.c), and the pool begins at its first static.
- **The pool base shows where a TU's `.data` really starts, even far above the code's own data.**
  Seen here: `InitCourseNST` addresses its strings at `base + 0x3E58`, and `base` is a course name 16 KB before them, so the file name tables at the start of that range are wrCourse's, though the code never touches them.
- **Another TU's object can sit inside a pool.**
  Seen here: wrJetSkiCpu addresses its `.rodata` tables from one base up to `base + 0x1274`, and wrReward's announcer table `lbl_8016E870` lies in the middle of that range, so it is defined in wrJetSkiCpu.c and wrReward.c has an `extern`.
  dtk had named the whole rest of the pool after it (size 0xAC8).
- **Pooling counts references.**
  Seen here: a function that reads `Bounds[CourseId].minX`, `.maxX`, `.minZ`, `.maxZ` and `RotAdjusts[CourseId]` addressed both statics from one `.data` base.
  Through a local `bounds = &Bounds[CourseId]` it counted one reference and each static got its own `lis`/`addi` (DrawFreeRoamMapMaybe).
- **One `.bss` blob can be several statics.**
  A `DVDFileInfo` (0x3C) followed by `GXTexObj[6]` at +0x3C: with one struct, MWCC folded the +0x3C into every access; with two statics it computed `base + i * 0x20 + 0x3C` once (InitFreeRoamMap).
- **Record tables are probably `[course][rank]`.**
  `Table[i * 3 + j]` is not strength-reduced into pointer steps, `Table[i][j]` is (a 650-line diff became 0 in ResetGameDataToDefaults).
  When the original steps several arrays by a constant per iteration, try 2D arrays first.
- **Initialized `.sdata` objects come out in declaration order**, uninitialized `.sbss` globals in reverse (wrGhost).
  A mix of `static` and global `.sbss` objects is not interleaved by address, so an interleaved run means they are all globals (wrGhost: `GhostDataFinished`, `TimeAttackFrameCount`, `GhostModeMaybe`, ...).
- **A gap before an object in `.data` can be a TU boundary.**
  Seen here: 4 zero bytes before the `EditMeshInit` string put it on an 8-byte boundary, so `editMesh.c` starts there.
  It agreed with the code: every `bl` to a small function defined earlier crossed that boundary, and an `auto_inline off` pragma that had seemed necessary became unnecessary.
  So before you add such a pragma, check whether the callers are in another TU.
- **An unreferenced object can vanish when a split isolates it.**
  Seen here: `lbl_80690A88` (`.sdata`) sat in an auto-generated chunk with used data, and splitting off wrParticleTypes.c left it alone, so the linker stripped it and everything after it moved.
  Add such a symbol to `force_active` in config.yml.
- **A local object can be referenced by data that only looks like a pointer.**
  Seen here: two words of texture data in `.data` have values inside the particle TPL, so dtk made relocations to it, and `static` then gave an undefined symbol at link time.
  List their addresses in `block_relocations` in config.yml (melee does the same).
- **A `const` global is read through a copy of its value.**
  Seen here: `const f32 x = 1.33333f;` emitted the object and a literal with the same value, and the original has one: it was a literal in the call (`UpdateCourseCulling_80090044`).
- **Uninitialized `.bss` globals did not follow declaration order in quickView**: swapping two changed nothing, and making the first one `static` fixed it.
- **One global in `.sbss` makes the others global too**, when it has to come first: statics always come before globals (wrBreakable).
- **`.bss`/`.sbss` order**: globals come out in *reverse* declaration order, statics in declaration order (wrLoader, quickView).
  Not always: wrPad's four global `.bss` arrays came out in declaration order, while its `.sbss` globals came out reversed.
  TODO: find the rule (arrays vs scalars? referenced from other TUs?); check our objects with `powerpc-eabi-nm -n`.
  `.data` keeps declaration order.
- **A small array in `.data` too.**
  Seen here: tables of 8 bytes or less between big lists went to `.sdata` and moved everything after them by 0x1C.
  `extern T name[];` before a non-`static` definition keeps them in `.data`, in order, and in the pool; `static T name[];` is an error ("data type is incomplete") (wrSetCourse).
- **A small array in `.bss` was declared without a size first.**
  Seen here: `s16 WaterLevelPerLap[3]` (6 bytes) is in the original's `.bss`, and only comes out there (and in the pool) with an `extern s16 WaterLevelPerLap[];` before the definition, probably from a header (wrWater).
- **Initialized `.sdata` objects and string literals interleave in source order.**
  Seen here: a `""` at 0x80690AB4 with `s8` data right after it only came out that way with the `s8` defined after the function that uses the literal (wrRace).
- **Two `.bss` arrays came out swapped while the four before them kept declaration order** (wrRace's `ChampionshipCareerPoints` and `SavedChampionshipCareerPoints`, both `s32[4]`): check with `powerpc-eabi-nm -n`, and swap the declarations.
- **Stripped functions leave their strings.**
  The linker strips unused functions, but their string literals stay in `.data`, in source order (quickView: `QvInit`'s messages).
  To rebuild the data, put them in a static dummy function where the stripped one was (tww's `DEAD_STRING`): `static void StrippedQvInit(void) { OSReport("QvInit: error, ..."); }`.
  MWCC still emits it, and the linker strips it again (wrLoader links with three of them).
- **Constants reveal an inlined helper's position.**
  `.sdata2` follows source order, and an inlined `static` function still emits its constants where it is defined.
  Seen here: `OpeningStateDraw`'s fade constants come before those of the function defined before it, so they belong to a helper defined earlier, not to code written in `OpeningStateDraw` (wrOpening).
- **A whole-function `asm` turns off the peephole** for every function after it in the TU (SMS).
  Signature: functions at the end of a TU with no record-form instructions (`rlwinm rX; cmpwi rX, 0` instead of `rlwinm.`) and no `lbzu`/`stbu`.
- `-common on` puts uninitialized globals at the end of `.bss` (see common_bss.md).
  Not checked yet for WRBS.

## Control flow

- **Branch order follows source order.** MWCC never swaps the true and false blocks of an `if` (SMS).
  If our blocks come out in a different order, swap the `if`/`else` bodies or invert the condition (SoundQueueInsertBefore, UpdateSoundQueue).
  To find where an `if` ends, find the unconditional `b` at the end of the true block: its target is the first statement after the `if`.
- **Ternary vs early return** (SMS): MWCC can load the "else" value into the result register before the compare.
  A branch target whose only instruction is `mr`/`fmr` into the result register is a ternary.
  A branch target that loads a constant is an early `return`.
- **Switches**: a jump table uses `mtctr`/`bctr`.
  Two branches in a row after a compare with a constant are probably a `switch` compiled as branches; after a compare with a variable, probably a ternary / MIN / MAX.
  MWCC never reorders the cases (SMS).
  A compare constant is not always a case value: MWCC compares against the start of a default range between cases (SMS).
- **Range checks**: `subi; clrlwi 16; cmplwi 2` on an `s16` is `(u16)(x - 3) <= 2`; `x >= 3 && x <= 5` and a `switch` give two compares (wrhudmap's multiplayer check).
  SMS saw MWCC turn `a == 8 || a == 9 || a == 10` into the `a - 8 <= 2` shape itself, so with an enum-like value, try the separate `==` compares too.
- **`bne body; b end` with nothing else in the skip path can be a dead statement before a `continue`.**
  Seen here: `if (x == -1) { skipped++; continue; }` with `skipped` never read again gave it, and without `skipped++` the compiler wrote `beq end` (wrPause's confirmation lists, copied from the pause lists, which do use `skipped`).
- **Code repeated in each branch is in the source.**
  MWCC doesn't duplicate tails, so if every branch ends with the same store, write it in every branch (SoundQueueUnlink).
- **Store then re-read** (`stw; lwz; cmpwi`) means two statements: `x--; if (x == 0)`, not `if (--x == 0)`, which gives `subic.`.
- **`li rN, 1` ... `li rN, 0`, then `cmpwi rN, 0; beq`** is a condition compared with 0: `if ((x < -1.0f || x > 1.0f) != 0)` (acos), `if ((negX && !negY) != 0)` (atan2).
  A plain `if (a || b)` branches directly; `== 1` and `!!` don't give the flag, and neither does a named `int` local in atan2 (right code, wrong frame).
  A flag from a compare that is `li 1; b; li 0` is `neg = x < 0.0f ? 1 : 0;`; `neg = x < 0.0f;` gives `mfcr; srwi` instead (atan2).
- **Assigning in a condition also keeps fields in registers.**
  `subi r7, r5, 12; extsh r5, r7; sth r7, y; cmpw r5, r8` is `if ((p->y -= 12) < p->targetY)`: the `extsh` models the truncated value of the assignment, and no field is reloaded (CreditsStateUpdate).
  An extra `addi rL, rT, 0` after every `lha` of a search loop went away with `if ((l = &a[i])->state == 0) break;` (same function).
- **Two conversions of one value that are read back separately are a `s32` local read twice.**
  Seen here: `s32 cellZ = expr; if (grid[(cellZ << 5) + cellX] == -1) grid[(cellZ << 5) + cellX] = i;` gives one `fctiwz` with two `stfd`s (`InitCourseNST`, `UpdateCourseCulling_80090044`).
- **Assigning in the condition**: `cmpwi r3; stw r3, global` (compare before store, no reload) comes from `if ((global = f()) > N)`.
  Writing `global = f(); if (global > N)` reloads the global (PtclObjInit).
- **`bgt body; b end` instead of `ble end`**: the condition is an early `return`, not part of the `if` around the body.
  `if (!A || B) { if (!C || D <= 30) return; } body;` (CheckResetRequest).
  Seen here: `beq end; ...; beq body; b end` came from `if (a == 0 || b != -1) return;`; two separate `if (...) return;` gave `bne end` (RenderP1JetSkiShadowTexture).
- **`beq body; b end` or `bne body; b end` after a compare** is the last operand of an `||` chain of early returns: `if ((state != A && state != B) || mode != 2 || !loaded || hidden == -1) return;` (DrawTimeAttackGhost, UpdateTimeAttackGhost, UpdateGhostAnimal).
  Nested `if`s and `&&` gave a direct `beq end`.
  A `switch` with a single `case` gives the same `beq case; b end` and also matched UpdateTimeAttackGhost; the `||` chain invents less.
  Seen here: `beq then; b else` around an `if`/`else` was `switch (profile) { case -1: ...; break; default: ... }`, with no `||` to explain it (CpuStartCountdownThrottle).
- **`a[i++]` in the body loads again what the loop condition loaded.**
  Seen here: `while (glyphs[i] != -1) width += adv[glyphs[i++]];` gives the original's second `lbzx` of `glyphs[i]`, where `for (...; i++) width += adv[glyphs[i]];` reuses the condition's load (GetGlyphStringWidth).
  Inlined, the condition was strength-reduced to a pointer and the body kept the index, which is how the original's three callers of it look.
- **Test, then assign**: `lwz r30, head; cmplwi r30` comes from `if (q.head) { e = q.head; ...}`.
  `e = q.head; if (e)` gives `lwz r0; cmplwi r0; mr r30, r0` (FlushSoundQueue, UpdateSoundQueue).
- **Control flow that looks like a `goto`** is almost always a `return` inside an inlined function, and the jump target is the end of the expansion (SMS).
  Write a `static` helper with early returns.
- **`r3` reused for a pointer after a loop** (`li r3, 0` on the not-found path) suggests an inlined static helper returning a pointer (`SoundQueueNewEntry` in QueueVoiceSfx).
- **`&&`/`||` assigned to a variable** (SMS): `x = a && b && c;` makes flag temps: several `li rN, 0`, `li rN, 1` at the success points, then `clrlwi.`/`beq` merges.
  Seen here: `li r0, 0; ...; li r3, 1; ...; li r0, 1; extsh r0, r0` is `s16 x = a != 0 && !(b || c);` (UpdateCameraInputAndTargets).
  Nested `if`s branch to the body directly instead.
  A ternary chain writes one register in each arm.
- **An empty loop that unrolls had a dead read in its body.**
  Seen here: `srwi. r0, r3, 3; mtctr; beq; bdnz; andi. r3, r3, 7; ...; bdnz` with nothing inside comes from a bare `JetSkis[i].character;` in the body; `{}`, `;`, `(void)0`, `if (i) {}` and a dead local keep a plain `bdnz` (InitRaceSessionAndPlayers).
- **Dead computations survive.**
  A comparison whose result is never used can stay in the asm (OnMusicStreamStatusFetched).
  Ghidra hides it; read the asm.
  Stripped debug code can explain it (SMS): `if (cond) {}` keeps the compare as dead nodes that still take registers, while `(void)0` (what a release `ASSERT` expands to) drops it early.
  An unused `unsigned >= 0` leaves a `li 0; li -1; subfc; subfze` sequence.
- **Function arguments are evaluated right to left.**
  If the code for the last argument comes first, the expressions were probably written inside the call.
  QvLoadTexture computes the T wrap mode before S: `GXInitTexObjWrapMode(&obj, (f & 4) ? GX_MIRROR : ..., (f & 8) ? GX_MIRROR : ...)`.
  With `wrapS`/`wrapT` locals the code was the same but the register allocation wasn't.
- Repeated blocks are usually a `for` loop.
- Struct copies (`a = b;`) use `lwz`/`stw` even for float fields; field by field copies use `lfs`/`stfs`.
- `if (v != 0.0f)` and `if (v)` compare in opposite operand order (`fcmpu f2,f1` vs `f1,f2`).
  Seen here: a chain of `if (a) { x = a; } else if (b) { x = b; }` with `x` starting at `0.0f` compares `fcmpu fField, fX`; `field != x` gave the operands reversed (UpdateCameraImpactWobble).
- **`a = b = v;` stores `b` first**, so the stores tell you the order of the chain (InitCameras).
  The compare keeps the source's operand order: `a > b` gives `fcmpo cr0, a, b` (SMS).

- **`bne next; blr` in a frameless function is the same `||` shape** as `beq body; b end`: `if ((s != 5 && s != 14) || phase == 0) return;` (StartTurboRumble, which 35 minutes of permuter did not fix).
- **`splash = a < 5 || (i & 3) == 0;`** with the flag then tested fixed a loop's registers and got `frag` into `r31`, where an `if` that clears the flag did not (ApplyImpactVelocityToFragmentsMaybe).

## Inlining (SMS)

With `-inline auto`, MWCC inlines small functions on its own, so a `static` helper that the developers wrote can leave no symbol at all.
Missing inlines explain many odd shapes: a `goto`-like jump, repeated lookups, a frame that is too small, registers that don't fit.
The original authors also copied code by hand, so don't assume every repeated block is an inline.

- **The 15-statement gate**: a function is inlinable only with at most 15 statements and at most 1024 bytes of locals (`CInline_IsSmallFunction`).
  The decision is per function, so it is the same at every call site: a difference between two sites is never caused by the callee.
  Counting: a declaration with an initializer is 1, one without is 0, `if (c) x;` is 2, `while`/`for` is 4, `return` is 1 (also the implicit one at the end of a `void` function), `break`/`continue` is 1, `(void)0;` is 1, `{}` and `;` are 0, an `&&` chain in one `if` is still 1.
  If the target inlines a function that our build calls, its body was 15 statements or fewer, and the reverse.
- **The inline pass ladder**: calls written in the source are expanded at pass 0, with no size limit.
  Calls uncovered by a pass-0 expansion are pass 1 (callee of 10 statements at most), then pass 2 (7), then pass 3 (3).
  There is no pass 4: calls in a body inserted at pass 3 stay a `bl`.
  A call in the argument of an expanded call moves down one pass.
- **A pass-0 call stays a `bl`** when it is in a conditional part (right of `&&`/`||`, an arm of `?:`), when it is the full expression of a `return`/`if`/`switch` and the callee returns early, or when the callee isn't compiled yet (defined later in the file, for us).
  An `if` condition is not a conditional part.
- **A sibling with its locals in the opposite order was inlined.**
  Seen here: three panels pass `&a, &b` at falling stack addresses and exist as functions, while the same code inside `OpeningStateDraw` has them at rising addresses: a small `static` helper, confirmed by a 0-line diff (wrOpening's `DrawOpeningMultiplayer`).
- **A `bl` to a small function defined earlier in the file.**
  Seen here: `FreeJumps` calls `FreeJumpQv` (10 statements) through `bl`, and the same for `GetBuoyChainGroupFromSubtype` in `LoadStuntLayoutFromBlock`.
  `#pragma auto_inline off` at the top of the file matches them and still inlines `extern inline` functions like `sqrtf` (wrSetCourse); it is a deduction, not proof.
- **`#pragma dont_inline`** applies to the whole function and also stops that function from being inlined.
  It hides a real cause, so treat it as a placeholder, never as a fix.
- **Inlined code tells you which TU a function is in.**
  Seen here: `SetMaterialRenderState` has the body of `SetFogTypeOnly` inline, so `SetFogTypeOnly` is in binView.c, not at the end of quickView.c.
  It stays global because other TUs call it through `bl`.
- **A lookup repeated before every operation** (`p = Get(x); p->a = 1; p = Get(x); p->b = 2;` in m2c) is an inlined wrapper: `SetA(x, 1); SetB(x, 2);`.
- **An inlined function loads its pointer argument once.** If the original loads a pointer once where our two calls load it twice, the two calls may be inside one inline.
- **SDK calls can go through the SDK's own inline wrappers.**
  Seen here: `GXSetTexCoordGen2(..., GX_FALSE, GX_PTIDENTITY)` written as `GXSetTexCoordGen(...)` (the `static inline` in `GXGeometry.h`) changed the order of the argument loads and the start of a strength-reduced array pointer (`TexCoordIds` set up without adding `i << 2`), 29 wrong lines to 8 (SetStaticMaterialTextures).
  When a call passes the default arguments of an SDK inline, try the inline.

## Loads, stores and CSE (SMS)

- **MWCC doesn't reorder** memory stores, loads and calls relative to each other.
  Write them in the target's order; this is a good first thing to fix.
  The scheduler can't help either: a load through a pointer always depends on an earlier store to a global (`add_memory_dependencies` in `Scheduler.c`).
  So loads through a pointer that come before stores to globals were written first in the source.
  Seen here, not solved: `InitWallCollisionGrid` reads all four offsets of its parameter before storing four globals, and locals for them only got close (16 to 12 wrong lines).
- **Every write in the source is in the asm.** If the asm stores the same location twice, the source wrote it twice.
  MWCC can remove redundant reads, but not always.
- **A call removes all cached loads**, and so do most stores through a pointer.
  A store to a plain local does not.
  Use this to find where the original read a field again.
- **An inline accessor breaks load merging**: a read inside an inlined function is a separate load from a direct read of the same field.
  An extra `lwz` of a field that MWCC could have kept in a register is a hint of an inline.
  A `const` pointer parameter on an inline also stops the merge.
- **A global base vs a local base**: `lwz rX, 0xNN(rBase)` everywhere in the target, but `addi rT, rBase, 0xNN; lwz rX, 0(rT)` in ours, means the target's base was a local or a parameter and ours is the global.
  The reverse means we added a local that the original didn't have.
  `T* p = &Global;` propagates back into the global, so it doesn't help.
- **A local in memory is not a spill.**
  MWCC spills only when it runs out of the 18 callee-saved registers.
  A local lives in memory when its address is taken, when it is a struct or union, or sometimes when it is a `u8`/`u16`.
- **Local structs stay in registers only when touched field by field.**
  A whole-struct copy or a cast puts the whole local in memory, and every field is then reloaded after a call.
- **A pointer to a local struct keeps it in memory.**
  Seen here: `uv = &lerped;` with the writes through `lerped.` and the reads through `uv->` took two extra saved FPRs away, and it lets the code be the same as the static version's, which has a `UVTransform* uv` (SetAnimatedMaterialTextures).
- **Small local arrays** can live in registers and get reordered; a fill written as a short `for` loop keeps them on the stack in order.

## Register allocation (tww/docs/regalloc.md, SMS)

When only register numbers differ:

1. First make sure the code is equivalent.
   In objdiff, click a swapped register on each side: the highlighted uses should line up.
2. Shuffle local declaration order.
   Seen here: in QueueVoiceSfx it moved things a lot.
3. Add or remove temp variables, or split an expression over several lines.
   To swap the operands of `a * (b - c)`, put `b - c` in a temp.
4. Casts (even pointless ones) and `const` change regalloc.
5. Inlines: the exact inline matters, and so does how it's written.
6. Aliases: a local copy of a parameter or global (`VoiceQueue* queue = &VoiceSfxQueue;`, `u32 id = fxId;`) is a separate variable to MWCC and can get another register.
   Removing an alias can help just as much.
   Seen here: in QueueVoiceSfx, `queue->` and `VoiceSfxQueue.` give different regalloc.
7. If none of that works, use the permuter (below), or read `Coloring.c`.

How MWCC colours registers (SMS, from `CodeGen.c` and `Coloring.c`):

- Parameters are numbered first, then named locals in **reverse** declaration order, then compiler temps.
  Nodes are coloured roughly in reverse of that, and each new callee-saved register counts down from r31.
- **The first-declared local gets the highest callee-saved register**, and declaring a local earlier moves it towards r31.
  For a rotated callee-saved block, try moving each declaration to the front first.
- **Every compiler temp outranks every named local**, and a local in an inner block outranks the outer ones.
- **Inside an inlined helper the order flips**: its last-declared local gets the highest register.
- **A reused variable starts a new web at each assignment**, and later webs rank like temps.
  To lower a value's priority, give it its own variable; to raise it, reuse one.
- **A named local that feeds a call argument** moves its computation before the argument moves (`mr r3, ...`).
  If the target computes an argument in `r3` before setting `r3` up, the value was a local.
- **Constant locals**: `li rN, K` next to `slwi rM, rV, n` where `rV` also holds `K` is one variable used twice.
- **`mr rA, rB` where the source sets a constant comes from value numbering** (`ValueNumbering.c`): a `li` is replaced by a copy of a register that already holds the same constant.
  It only looks through chains of blocks with a single predecessor, only in the late passes (`options == 1`), and only for virtual registers made during code generation (`gGPRCoalesceFirst` to `gGPRCoalesceLast`: locals and temps, not parameters, not temps made later by code motion).
  Seen here, not solved: `onRamp = 1;` is `mr r5, r4` from `full = 1;` in the original and `li` in ours (CpuUpdatePostFinishThrottle, GetCpuRubberBandSpeedFactor), and the reverse in PrepareSceneObjectsMaybe, where the original keeps a separate `li` for the stored 0 and ours copies it from `j = 0`.
  The release compiler's debug listing (`#pragma debug_listing`) is stubbed out, so these passes can't be watched.
- **The store order of a chained assignment names the inner target**: `progressNodeIdx = ctx.cpuLaneNodeIdx = idx;` stores the `s16` field first and gives both the `extsh` value; the other order stored the `s32` first (CpuUpdateTargetNode).
- **Chained assignment**: `f32 y; f32 g = y = p->y;` gives one load and one `fmr`; `f32 y = p->y; f32 g = y;` gives a temp and two copies.
  Seen here: `scene = CurScenePtr = x;` instead of `scene = x; CurScenePtr = scene;` changed the colouring of the whole function (RenderP1JetSkiShadowTexture: 166 to 28 wrong lines).
- **One value written twice into one variable is one node**: `u32 v = s->x; v <<= 16; r |= v;` uses one register, `r |= s->x << 16;` two.
- **A move between two named locals never coalesces.** A dead `fmr f1, f0` before the epilogue means two variables: an inner one feeding an outer one that the function returns.

Seen here (QueueVoiceSfx, all three needed to match):

- **Reassigning a truncated parameter**: `extsh r0, r4; mr r3, r0` before a `blr`, with other paths using `r4` without `extsh`, is `s32 weather` with `weather = (s16)weather; return weather;`; `return (s16)weather;` gives `extsh r3, r4` (GetWeatherIndexForDifficulty).
- **Reused parameter**: a param moved to a saved register at entry (`addi r24, r3, 0`) and later truncated in place (`clrlwi r24, r24, 16`) is one variable: `fxId &= 0xFFFF;`, not `u16 fx = fxId;`.
  (`fxId = (u16)fxId;` was worse.)
- **Spilled address registers mean no pointer locals.**
  Seen here: `InitCourseNST` keeps `&CourseSceneQvStruct` at `0xB4(r1)` and has `addi r14, r4, 0x8`, `addi r3, r18, 0x14; lwz r3, 0(r3)`.
  Writing the globals directly instead of through `qv` and `courseQv` locals gave all of those, and about 70 wrong lines went away.
- **No local pointer to a global**: a saved register holding `&Global` from the prologue is usually the compiler caching the address, not a `Foo* p = &Global;` in the source.
  Write `Global.field`.
  Not always: `JetSki* player = &JetSkis[0];` kept the array in a saved register across a `sqrtf` and a call, where `JetSkis[0].field` computed it again and took two saved registers for `&JetSkis[0].position.x` and `.z` (CpuAdjustAimToAvoidPlayer, 66 wrong lines to 0).
- **Operand registers of `a * b` swapped**: compute one operand into a temp on its own line, with the temp declared at the top of the function (declaring it in the inner block did not work).

More seen here:

- **Colouring takes the lowest free register** (`Coloring_SelectColors` in `Coloring.c`), `r0` first, then `r3` and up.
  So a short-lived value in `r4` means that something in `r0` and `r3` interferes with it before scheduling and the peephole, even if nothing in the final asm shows why.
  Look for a statement that makes one more step or changes the order of the steps.
- **`(x & 0x7F00) >> 8` vs `(x >> 8) & 0x7F`**: both end up as the same `extrwi`, but the steps before the peephole differ, and with them the registers.
  Seen here: `(flags & 0x7F00) >> 8` put `entry->flags` in `r4` as in the original, while the other spelling gave `r3` (UpdateSoundQueue, which 6 minutes of permuter did not fix).
- **Callee-saved registers in parameter order mean that a value lives in a parameter.**
  Seen here: the original has `s`, `dest`, `bytes`, `channel` in `r26` to `r29`, and `bytes` is the third parameter, reused: `samples *= 2;`, not `u32 bytes = samples * 2;` (StreamCopyChannelSamples, 32 wrong lines to 0).
  Named locals (`pos`, `n`) sit below those parameters.
- **Reassigning a parameter or naming a call's value also stops copy propagation and changes the order.**
  Seen here: `volume = (u8)volume;` before an inlined call gave the original's early `clrlwi`, and the store and the compare both use its result; `f(volume)` and `f(volume & 0xFF)` moved the `clrlwi` after the store.
  `size = sizeof(x); memset(p, 0, size);` gave `lwz r3; lis r4`, where a constant in the call gave `lwz r4; lis r3` (StreamOpen).
- **`addi rX, rY, 0` vs `mr rX, rY`**: MWCC uses `addi` to move a parameter into its saved register at entry and `mr` for an assignment.
  So `mr r30, r4` where the original has `addi r30, r4, 0` means our loop copies the parameter and theirs doesn't (or the other way round).
  The permuter scores the two as equal, so it can't help with this.
  SMS found the mechanism: a late peephole turns `mr` into `addi rD, rS, 0` only when the copy is not the first instruction of its basic block, so a dead instruction before it can also make the difference.
  The exact rule (`rewrite_as_addi` in `Peephole.c`): the instruction right before or right after the `mr` must be an integer ALU instruction (`(flags & 3) == 1` in `PCodeInfo.c`: `addi`, `li`, `mr`, `extsh`..., not loads, stores or branches).
  The peephole runs on the order of the first scheduling pass (before register colouring), and a second pass reorders again, so the final neighbours tell you nothing.
  Seen here: the parameter copy `addi r26, r4, 0` of AppendRecPipesToWorldOBBs only matched with a dead `if (block == NULL) {}` at the top, probably left by stripped debug code (found by 6 minutes of permuter).
- **`Array[i].field` vs a pointer local**: indexing a global array directly (`Fragments[i].pos.x`) lets MWCC strength-reduce it into a pointer in a saved register, set up with a single `addi`.
  A `frag = &Fragments[i]` or `frag++` local gives an extra `mr` and other registers (wrBreakable's UpdateBreakableFragments and BuildFallingChunkMatrices only matched with plain indexing).
- **`x = ++x % n`**: a store of `x + 1` followed by a modulo of the same value without reloading it (wrBreakable `NextFragment`).
  `x++; x = x % n;` reloads, `x = (x + 1) % n` stores once.
- **`a + i` as a counter**: a value stored with `extsh` and incremented each iteration (`addi r4, r4, 1`) can be `base + i` that MWCC turned into its own induction variable, not a `base++` in the source.
- **Values computed before the statements that store them**: a `mulli` for `% 60` and `% 1000` ahead of the first `stb` means `secs = ...; ms = ...;` come first, followed by the stores (DrawOpeningRecordTime: 64 wrong lines to 0).
- **A clamp with `mr` between the compare and the branch** (`cmplwi r0, 8; mr r4, r0; blt; li r4, 0`) is two variables: `c = x; idx = c; if (c >= 8) idx = 0;` (OpeningStateInit).
- **Reassociated sums**: `width + x + 6` gave the original's `addi r0, x, 6; add r0, width, r0`, while `x + 6 + width` gave `add; addi` (DrawOpeningStuntScore).
- **`sqrtf` and `sqrt` use literals, not `static const double`s.**
  The SDK header's `_half` and `_three` were emitted at the start of `.sdata2`, where the original has `.5` and `3.0` in first-use order, in the middle of the section.
  With literals in `include/libc/math.h`, wrSetCourse's `.sdata2` matches byte for byte, and the 8 other TUs that include it keep their `.text` and lose exactly those 0x20 bytes.
- **The inline `sqrtf` costs a 4-byte stack slot per call** (its `volatile float y`): UpdateGhostAnimal has seven calls and its `stfs`/`lfs` pairs at 0x8 to 0x20(r1).
  `len = sqrtf(x * x + z * z); if (len != 0.0f) { x /= len; z /= len; }` is a normalize; `if (len != 0.0f)` gave the original's `fcmpu 0.0, len`.
- **A clamp with the `fmr` before the compare is a ternary**: `scale = scale < 0.3f ? 0.3f : scale;` gave `fcmpo; fmr f5, f2; bge; fmr f5, f3` where `if (scale < 0.3f) scale = 0.3f;` did not (UpdateGhostAnimal).
  Seen here too with the `fmr` in a branch of its own: `bne a; lfs f29, 0.1; b end; a: fmr f29, f1` on a parameter is `scale = scale <= 0.0f ? 0.1f : scale;`, where the `if` gave `fmr f29, f1` before the compare (DrawTextScaled).
- **An `s16` field compared to a float and also read into a float local** is converted twice, and each conversion reserves its own 8-byte slot: `y = p->posY; if (p->posY > 40.0f + water) y += 40.0f;` (UpdateGhostAnimal).
- **Stores out of source order**: two assignments in a row can come out in the other order.
  Independent stores of constants to globals can also be reordered by the scheduler: four settings stores in ResetGameDataToDefaults matched with six different source orders, so the first one that matches is not evidence of the original order.
  When the registers of `x = Global; y = -1;` look swapped, try swapping the statements (IntroMovieUpdate: `NextGameState = lbl_80690FF0; TransitionStateMaybe = -1;` gives `sth` before `stw`).
- **One counter for every loop**: a long function may reuse a single loop variable for all its loops.
  Seen again in UpdatePositionalSounds: the loop that closes a gap after a search loop starts from the search's `j` (`for (j = j + 1; j < N; j++)`).
  With a separate `u32 k` it unrolled with the wrong guard, with `j` it gave the original's signed `N - 1 > 8` guard.
- **Many live temps spill the loop counters.**
  Eight `HullPointLeavesTrack(...) ? bit : 0` terms in one OR expression keep eight registers live; together with the other loop state that uses all 18 callee-saved registers, and the compiler spills `i` and a `u8` flag to the stack (UpdateJetSkiGroundTracks).
  Eight `mask |= ...` statements do not.
  So "the original keeps its loop counter on the stack" means register pressure, not `volatile` or an address-taken local.
- **`x & ~(x >> 31)`** (`srawi rT, rX, 31; andc rD, rX, rT`) is in the source.
  Seen here: a clamp to 0..31 written as `x = 31 - x; x &= ~(x >> 31); x = 31 - x; x &= ~(x >> 31);` matches the instructions (`DrawCourseGeometry`).
  A ternary wasn't tried here, so this doesn't rule one out.
- **A local for a derived value adds a truncation.**
  `s16 cx = fbWidth / 2; left = cx - w / 2; right = cx + w / 2;` gave an `extsh` that the original lacks; writing `fbWidth / 2` in both expressions matched (DrawFreeRoamCompass).
- **Flag locals tested in ternaries can swap their registers.**
  Seen here: `mirrorT = wrap & 8; scaleT = mirrorT ? 2.0f : 1.0f;` and the same for `mirrorS` had the two in swapped registers in every declaration order; writing `(wrap & 8) ? ...` at each use matched, with `wrap` an `s32` for the original's `cmpwi` (SetStaticMaterialTextures).
- **Locals for loop-invariant tests rotate the callee-saved registers.**
  Seen here: `hasClr0 = fmt & 4; hasClr1 = fmt & 8; numTex = (fmt >> 4) & 0xF;` before two loops gave the same instructions with rotated registers; writing `(fmt & 4)`, `(fmt & 8)` and `((fmt >> 4) & 0xF)` in the conditions matched SetupSubMeshVtxDesc and SetSubMeshVtxDescFmtAndArrays (18 and 50 wrong lines to 0).
  MWCC hoists the expressions out of the loops either way, but as temps they rank above the named locals.
  The permuter pointed at it by reusing one variable for two of these values.
- **A reused counter plus a short-lived copy**: `k = start; start += len; end = start (clamped); ... start = end;` keeps `start` and `end` in different registers, while a single `start` does not (DrawJetSkiGroundTracks, not matched yet).
  In PollPadsAndMapControllers, a separate `int i` and `u32 n` gave other callee-saved registers in the later loops; one `u32 i` for all of them fixed it (228 to 34 wrong lines).
  Try it when the counters' registers are off in later loops.
- **A single counter for every loop can matter even when the other registers look right.**
  Seen here: two counters left `i` in r30 and the table in r31, with no declaration order or block scope changing it; one `s32 i` for all five loops plus `for (i = lbl_80690AB5 = 0; ...)` fixed it (LoadCourseFilesAndRaceAssets, found by 3 minutes of permuter).
- **A counter that is reused by other loops ranks too high.**
  Seen here: `i` shared by three loops took `r22` where the original has `r20`, below `x` and `timer`; a separate `charIdx` for the middle loop fixed it (CreditsStateUpdate).
- **A value that is computed in place**: `add r0, r0, r3` after a ternary, with the first operand computed before the branch, is `plate = (flags >> 4) & 3; plate += c ? 5 : 1;` (CreditsStateDraw).
- **A named local fixes a compare's operand order.**
  `a / n != next` always gave `cmpw next, a` in either order; `cur = a / n; next = ...; if (cur != next)` gave `cmpw cur, next`.
  Locals in an inner block moved the stack objects by 4 bytes, locals at the top of the function did not (CreditsStateUpdate).
- **`a[i] = c++;` vs `a[i] = c; ... c++;`**: an `mr r0, rC` before the store means the increment is a separate statement (PollPadsAndMapControllers).

- **A `volatile` field reloads on every access.** `lwzu r3, 0x1454(r4)` followed by `lwz r0, 0(r4)` for the same field, or two loads of one field in a row, means the field is `volatile` (wrStream's `AudioStream.flags`, written by DVD callbacks).
  A busy-wait `while (s->flags & X) {}` also reloads inside the loop.
  Not always: `lhau r0, 0xa(r4)` then `lha r0, 0(r4)` came from reading `RaceContexts[racer].cpuLaneNodeIdx` twice with plain indexing; a `RaceContext* context` local gave two `lha 0xa(r4)` (CpuUpdateRacer).
- **A small function that stays a `bl` although it is defined above its caller** is called from inside an inlined `static` helper (pass 1 or later, and over that pass's budget).
  Seen here: `AdpClampSample` (5 statements) is called by `AdpDecodeStereo` through `bl`, because the calls sit in a `static` helper `AdpDecodeNibble` that is expanded twice per sample.
  The bigger frame of the original (0xA8 against 0x58) agreed.
- **A param/arg width mismatch shows as `clrlwi`/`extsh` at the inline site**: an `s16` helper parameter gives `extsh` on the argument (`AdpDecodeNibble`'s nibble), a `u8` parameter gives `clrlwi`.
- **`s32` vs `u8` parameter and `x < 0`**: with a `u8` parameter MWCC folds `volume < 0` away, with `s32` it keeps `cmpwi r3, 0` (`SetStreamVolume`).
- **Declaration order with initializers** moved callee-saved registers in wrStream's callbacks: `AudioStream* s; s32 size; int done; BOOL enabled;` matched where `int done = 0; AudioStream* s = ...` did not.

- **A manually aligned stack buffer** is `u8 raw[0x20 + 0x1F]; u8* buf = (u8*)OSRoundUp32B(raw);`: `addi r0, r1, 0x2f; clrrwi r, r0, 5`.
  `ATTRIBUTE_ALIGN(32)` on a local is ignored and `__declspec(align)` is rejected (OnTHPMovieHeaderLoaded).
- **`x / 8` vs `x * (1.0f / 8)`**: with a float constant folded to a multiply, `x / 8` puts the constant second (`fmuls f0, f1, fConst`) and `x * 0.125f` puts it first (MTHPCalcNeedMemory, like `/ 2.0f` in wrhudmap).
- **A 64-bit expression added to a `u32` field** gives `addc`; store it in an `s32` local first to get a plain `add` (MTHPAdvanceFrameAndDecode).
- **A block that is too big to inline but appears several times** was copied by hand: the 15-statement gate cannot be passed by a `static` helper (MTHPMain's ring read).
  An inline helper for the wrap `i = (i + 1 >= n) ? 0 : i + 1` also matched the code, but its argument and return temps added 8 bytes of frame.

- **`Array[Global] = v` instead of pointer locals**: `PlayerPadIdxMaybe[NumPads] = NumPads;` gave the original's registers in a conditional store loop, where `*p++` did not (PollPadsAndMapControllers).
- **A statement computed early shows in the `subfic` order**: `k = 2 - j;` at the top of a loop, before a clamp, with `k * 2` at the uses, matched where `(2 - j) * 2` at the uses did not (RewardStateInit).
- **One load used for a store and a later sum** is `x = a[i].x; p->x = x; ... p->v = x + v;`, with the sums computed before their stores (ApplyImpactVelocityToFragmentsMaybe).
- **Stores that skip the address registers other stores share** can go through an inlined setter: `OpeningVoiceLines[1]` is `0x4(r31)` while `r29` already holds that address (OpeningStateInit).
- **The asm's load order is not the source's.**
  The scheduler moves loads, but the colouring keeps the source order, so swapping two statements can fix the registers and leave the instructions in the same order.
  Seen here: `positions = ...; colors = ...;` matches although the asm loads `colors` first (UpdateSplashParticles), and `NumStuntRings++; total = ++NumBreakables;` matches although the asm stores `NumBreakables` first (LoadStuntRingsFromBlock).
  Try this before temps or aliases: it is cheap, and in UpdateSplashParticles it beat every spelling with extra pointer variables.
- **`addi rA, rP, off` used only by a store, next to a load `off(rP)`**: the left side was written through an expression that MWCC keeps as an address, and the load is a separate statement.
  Seen here: `u16 timer = scene->objs[i]->t; scene->objs[i]->t = (timer + step) % n;` matches, where a `GeomStruct* obj` local has no `addi` and a single expression swaps the operands of the `add` (AdvanceQvTexAnim).
  The same shape is in `SpawnJetSkiSparkleParticles` (`alive`), not solved yet.
- **A pointer local to a field also gives `addi rA, rP, off` next to a load `off(rP)`**, because copy propagation folds the load back into `off(rP)`.
  Seen here: `timer = &obj->t; *timer = (*timer + 16) % n;` swapped two registers into place where a `u16 timer` value did not, and only with `u16* timer` declared second (UpdateCourseSceneAndCulling: 12 wrong lines to 0).
  A named local is coloured after the compiler's temps, so when an address temp takes the lower register in ours and the higher in the original, it may be a named pointer.
  This one is doubtful: the near-identical loop in `AdvanceQvTexAnim` gets 10 to 16 wrong lines with the pointer and only matches with the `u16` value, so the pointer may be matching by accident.
- **`lhz` then `cmpwi` in a loop over a `u16` list is the value assigned to an `s32` in the condition.**
  Seen here: `for (; (n = *idx) != 0; idx++) { wall = &WallSegments[n]; ...}` gave the original's `cmpwi`, where `*idx != 0` gives `cmplwi` (wrCollision's grid lookups).
- **Locals for fields that are read twice can fix swapped float registers.**
  Seen here: `sx = wall->start.x; sz = wall->start.y;` used in both dot products matched `GetPointPenetrationInWalls`, where reading the fields in each expression swapped two FPRs; Ghidra's output had those locals too.
- **A compare with a double `0.0` loads an 8-byte zero from `.sdata2`** (`lfd`, then `fcmpu` with the constant first): `if (det == 0.0)`, not `0.0f` (SegmentsIntersect2D).
- **`if ((x = expr) == 0.0f)` removes the `fmr` before an inlined `sqrtf`**, where `x = expr; if (x == 0.0f)` copies `x` into the inline's parameter (ApplySubmergedHullKeelDamping).
- **A named result of an inlined call explains 8 bytes of frame**: `int idx = AddMusicTrack(path); return idx;` matches with no padding, where `return AddMusicTrack(path);` is 8 bytes short (RegisterMusicTrack).
  This is the "call result that should have a name" case below.
- **A statement after the loop body vs in the `for`**: `for (...; i *= 2, half >>= 1)` gives `slwi` before `srawi`, and `half >>= 1;` at the end of the body gives them in the other order (FFTInitBitReverseTable).
- **A dead volatile load** comes from a bare `Music.state;`; a named local gets a slot and other registers (FadeOutMusic).
- **`j + i` vs `i + j` and the order of `int j; int i;`** together fixed swapped counters where neither did alone (FFTInitBitReverseTable), and `p` before `i` in the declarations together with the statement order fixed another (RespawnTumblingParticles).
  So when one change does nothing, try it in combination with the others.
- **A wrong field width can hide**: `stb` vs `stw` counts as one line and the score stays near 100%; `PSParticle.unk1C` is one byte, not an `s32` (RespawnTumblingParticles).
  `tools/func_shape.py` lists these on their own.
- **A field read twice instead of a local, and an `s16` index.**
  Seen here: `u8 dive = field; if ((s8)dive != 0 ...) switch ((s8)dive)` became `if (field != 0 ...) switch (field)`, and `s8 id` became `s16 id` for an `s8` field used as an index; together 38 wrong lines to 0, each alone did not (CpuFullDrive).
- **Locals for values that are both computed before their stores**: `dx = a.x - b.x; dz = a.z - b.z; a.x = b.x; a.z = b.z;` is what the original's load order shows, where interleaving each store gave `lfsu` (CpuUpdateTargetNode).
- **`int` vs `s32` locals colour differently.** `s32` is `long`, so an `int` local is another type to MWCC, even where the code is the same.
  Seen here: `int kind = CpuRaceStruct->targetNodeKind;` (an `s32` field) swapped `kind` and the struct pointer into the original's registers, where `s32 kind` did not (CpuRefreshTargetNodeInfo).
  `int` counters kept `li r5, 0; cmpw r5, r4` as the guard of the first loop, where `s32` folded it to `cmpwi r4, 0` (AssignRandomCpuProfiles).
  wrJetSkiCpu's author seems to use `int`; try it on a file's locals when registers resist.
- **`x++; x %= n;` on a local keeps `x` in one register** (`addi r5, r5, 1; divw r0, r5, r4`), where `x = (x + 1) % n;` puts `x + 1` in another (AssignRandomCpuProfiles).
- **A field offset folded into a hoisted array base** (`addi rB, rArr, 0x2ff` once, then `lbzx r0, rB, rIdx` at each use) means two reads of the same field of `Array[i]` and `Array[j]`.
  The original's `add r3, rArr, rIdx; lbz r0, 0x2ff(r3)` came from a pointer to the element: `ctx = &RaceContexts[id]; if (ctx->raceFinished == 0)` fixed both reads (CpuUpdatePostFinishThrottle, 11 wrong lines to 2).
  `(&A[i])->f` and `(A + i)->f` don't change anything, only a separate statement does.
- **A temp vs a named pointer local**: a callee-saved register shared with a later temp means the value was a temp too.
  Seen here: `node = &CpuBuoyArray[idx]` took r30 where the original has r31; indexing `CpuBuoyArray[idx].field` each time, the way the rest of the file is written, matched (UpdateCpuRacingLineNodes).
- **A float compared with zero right after it is stored, with no reload**, is an assignment in the condition: `if ((seg->length = dx * dx + dz * dz) != 0.0f)` (ComputeSegment2DDirAndLength, Normalize2D, CollideHullWithStaticWalls).

## Loops

- **`s32` counter: an unrolled loop keeps its entry guard.** `for (s32 i = 0; i < 60; i++) tbl[i] = i;` unrolls by 8 and keeps `li rI, 0; cmpwi rI, 60; bge` before the loop, which is what the original has.
  With `int i` the guard is folded away (wrMusic `InitMusicStreamState`, `ShuffleMusicTracks`).
- **A chained init makes the loop's start unknown.**
  `li rJ, 0; mulli rP, rJ, 0x14; subfic rC, rJ, 0xd2; cmpwi rJ, 0xd2; mtctr rC; ...; bge`, with no unrolling and a guard kept, is `for (j = total = ready = 0; ...)` (CreditsStateUpdate).
  Seen here: the outer loop's `li; mulli; ...; b cond` came from `for (i = active = 0; ...)`, while `i = 0, active = 0` and separate statements fold the guard.
  The cause is in `detect_counting_loop` (`LoopDetection.c`): the counter's definition is a copy, not a `li`, so it becomes an `isUnknownCountingLoop`.
  A second loop in the same function with a plain `j = 0` was unrolled as usual.
- **Loads through a pointer are never hoisted out of a loop.**
  `move_instructions_to_preheader` (`CodeMotion.c`) skips instructions with `fIsPtrOp`, so `lha rX, off(rP)` staying inside a loop that has no stores means `rP` is a real pointer.
  `Array[i].field` with an index is hoisted.
  Seen here: `letter = &CreditsLetters[i];` at the top of the loop body, and the same for the inner loops, also fixed the compare's load order and the frame (CreditsStateUpdate).
- Loops only unroll when the counter is exactly `int` (not `s32`).
  (Not always: `StopAllRumble`'s 4-store loop unrolled with an `s32` counter too.)
  An unrolled loop can still grow the stack frame: 4 stores in a row with a frame 0x10 too big were a `for` loop.
- A signed counter against an unsigned bound (`int i < u32 n`) gives a shorter unrolled body than a `u32` counter (SMS).
- **The index type changes strength reduction** (SMS): `array[i]` in a loop normally becomes a pointer that advances by `sizeof` (`addi`), even with `-opt nostrength`.
  A `u16` index adds a `clrlwi` that breaks it, and the `mulli` stays in the loop.
- **Constant hoisting** (SMS): MWCC hoists float constant loads out of loops.
  If the target hoists one and we don't, the loop body or an inline in it is different; don't try to move the load.
- **A range per player is `n * player`, not a running `first`.**
  Seen here: `first` is `li 0; add first, first, n` and `mulli rP, first, 0x28` stays inside the outer loop (RespawnRainParticles).
  With a source variable `first += n`, MWCC strength-reduces the `mulli` too and hoists `n * 0x28`.
  `for (i = n * player, p = &particles[i]; ...)` keeps the `mulli` in the loop.
- **`mr rP, rBase` before a loop is `Base[i]` with a local base.**
  Seen here: indexing `particles[i]`, `positions[i]` and `colors[i]` gave the original's copies, and pointer locals did not (wrParticleTypes: UpdatePSFireworks, InitSplashParticles).
- **Two unrolled shapes tell you which pass unrolled.**
  Seen here: `cmpwi rN, 8; ble; ...; srwi r0, rC, 3` is the front-end unroller (`IRO_LoopUnroller`), which gives a factor of 8 and a guard, while `srwi. r0, rN, 2; mtctr; beq` is the back-end `unroll_ctr_loop`.
  The front-end refuses loops of more than 100 IR nodes (`is_loop_unrollable`), so the back-end shape can mean a bigger source body, like an inline with locals, or a macro with more operators: writing `RGB565` with masks before the shifts changed the factor of a fill loop from 8 to 4 (wrAudioVisualizer).
- **A loop writing `a[j]` in a stack array keeps it in memory**, reloading after each store; straight-line `a[0]`, `a[1]` is scalarized into registers.
  Seen here: `for (j = 0; j < 3; j++) a[j] += ...` unrolled into `lwz; ...; stw` against fixed `r1` offsets (AudioVisualizerLerpPalette, 136 wrong lines to 0).
  In AudioSettingsComputeSpeakerLevels, clearing `sums` in a `for` loop has the same effect on every later access.
- **A 1-iteration `for (j = 0; j < 1; j++)` also stops the outer loop from being strength-reduced and unrolled**: the index stays `slwi; sthx` (AudioVisualizerRandomGradientPalette, which is the same template as its siblings with one segment).
- **A chained init also keeps `slwi rP, rI, 2` for the base of the first loop.**
  Seen here: `for (i = count = 0; ...)` gave `li rI, 0; slwi rP, rI, 2`, where `count = 0; for (i = 0; ...)` folds the shift (GetSizeOfSetupDLListP).
- **A full `for (c = 0; c < 4; c++)` can stay in the code with its tests of a constant.**
  Seen here: `clrlwi. r0, r5, 31` on `li r5, 0`, then `li r5, 1`, and so on, comes from `(c & 1) ? a : b` in a loop that MWCC unrolled completely without propagating `c` (`IsCullCellInFrustum`).
- **Pointer advances merge** (SMS): `*p++ = a; *p++ = b;` and `p[0]`/`p[1]` plus `p += 2` all give one `addi`.

## The stack frame

The frame is the last thing to fix, and a frame match alone is not evidence (see Fakematches in `../CLAUDE.md`).

Frame arithmetic (SMS): `frame = round8(8 + round8(locals) + 4 × saved GPRs + 8 × saved FPRs)`.
Because of the rounding, one 4-byte slot can change the frame by 8 or by 0.
A 4-byte gap between the highest local and the saved registers is rounding, not an object.
Compare local offsets from the **top** of the frame, not from `r1`.

What reserves a slot:

- **Slot counts can suggest an inline's locals.**
  Seen here: counting 4 bytes per named local, 4 per expression argument and 8 for a return value, a getter (5 locals + return = 0x1C) and a setter (5 locals + 1 argument = 0x18) gave the original frames of UpdateBlurWaveform and UpdateSpectrum.
  The helpers are still guesses: AudioVisualizerUpdate has the same copy loops with no room for them in its frame.
- **Unused locals.** Unused locals (structs and scalars alike) get a stack slot; used scalars of 4 bytes or less get a register and no slot.
  Seen here: QvInitDynamicNODVDLOAD has a `DVDFileInfo` and a 4-byte local, left over from copy-paste.
- **Inline expansions** (SMS). MWCC keeps the slot of each temp, even when the optimizer removes every instruction that used it.
  An expansion makes a temp for each argument that is an expression (not a plain variable), for the return value when there is one, and for each named local in the inlined body.
  So **a frame that is too small usually means a missing inlined helper**, or a deeper chain of them, and rarely a missing local.
  A frame that is too big usually means one inline too many.
- **A value computed before an earlier store doesn't need a temp.**
  Seen here: `keel * (along * dirZ)` is computed before the store to `vel.x`, but one-line assignments give the same order, and removing the temps took the frame from 0x60 to the original's 0x10 (ApplySubmergedHullKeelDamping).
- **Float locals** change the frame: a float expression split into locals (`ax = 3*x; ...`) can add stack slots; that, not padding, fixed UpdateRumbleFromImpacts' frame.
- **A loop counter passed to a narrower inline parameter** costs frame space.
  Seen here: wrTransition's WaveWipe had a frame 0x10 too big with `for (s32 i...) GXPosition1x8(i);`; writing the 4 vertices out (or a `u8 i`) matched.
- **4 unexplained bytes at the low end of the frame.**
- **8 unexplained bytes right below the float-to-int slots.**
  Seen here in UpdateCameraImpactWobble and UpdateCameraFollowJetSki: `u8 _[8];` as the first local fixed them, and `PAD_STACK` at the low end did not.
  The cause is not found yet.
  Seen here in UpdateFreeRoamMapIconRotation, DrawFreeRoamCompass, DrawJetSkiGroundTracks and (between two locals) DrawFreeRoamMapMaybe: the original's locals sit 4 bytes higher than ours, and `PAD_STACK(4)` fixes the offsets.
  All of them have `Vec`/`Mtx` locals and call GX, MTX or PSVEC functions; the cause is not found yet.
- **A `GXColor` local passed by value keeps an unused slot where it is declared**, and the argument copy goes at the bottom of the frame.
  Seen here: the "4 unknown bytes" between `tmp` and `camForward` were `fogColor2` declared there, with no padding needed (DrawLighthouse).
  Try this first for the other unexplained 4-byte gaps with GX colors.
  It didn't help in DrawFreeRoamMapMaybe: there the frame grows, because ours has its own 4-byte object above the argument copies.
- **Padding inside a loop or inner block goes below the conversion slots**, where function-level `PAD_STACK` does not (RewardStateInit).
- **`Mtx` and `Vec` are not 8-aligned**: `StackFrameEABI_GetTypeAlignment` gives them 4, so a local sitting 4 bytes off from the original is a missing or extra object, not alignment.
  `refs/mwcc` allocates the `locals` list from the bottom up, then the temporaries, and rounds the total to 8.
- Each int-to-float conversion site reserves 8 bytes (SMS).
  A struct or array local reserves its slot even when it lives in registers.
  A constant local that MWCC folds at every use keeps its slot.
- **An inlined function with a return value costs 8 bytes per expansion**, even when its result is stored at once.
  Seen here: `PausePulseColor` fixed the frames of wrPause's draw lists, and the one with three expansions (`DrawStuntModePauseMenuList`) matched with no padding.
- **A pointer local that only feeds one load can cost 8 bytes of frame.**
  Seen here: `key0 = &mat->keys[k0]` and `key1` in a block, each read once, put 8 bytes between the argument copy and the first `Mtx`; without them every slot lines up (SetAnimatedMaterialTextures).
- **`T x = f();` vs `T x; x = f();`** (SMS): with `f` inlined, the first form builds the result in a temp and copies it, so it costs one more object.
  Frame one object too big: look for an initialization to split; too small: look for a call result that should have a name.

Where locals go:

- The first local declared gets the highest stack address.
  In DrawPtclObj, a 4-byte local declared first matched; declared last, it changed the register allocation.
- One 4-byte local takes a frame with r31 saved from 0x10 to 0x18 (wrReset).
- The locals of an inline expansion are below the function's own, in reverse declaration order (SMS).

What to do with a frame difference:

1. Remove every pad and probe first: a pad sets the frame, so a correct candidate measures worse than it is.
2. Count the missing bytes and find where they are by lining up every `r1` access of both sides.
3. Look for a cause with other evidence: a `static` helper that would explain other differences too, a sibling function written the same way, a leftover local like QvInitDynamicNODVDLOAD's.
4. If nothing explains it, write unknown padding as `PAD_STACK(n)` (`include/placeholder.h`, from melee), which goes after the declarations and so gets the lowest address.
   Where it has to go first, declare `u8 _[n];` as the first local (DrawPtclObj).
   Both are placeholders that say "we don't know": find them with `grep -rn 'PAD_STACK\|u8 _\['`.
   Only name a local when there's a reason to think it existed, with `// unused, needed for the stack frame size`.

## Permuter results

Most of what the permuter finds is noise that matches by accident.
We want what the developers wrote, so take the idea, not the text.
Ignore candidates that rely on comma expressions `(0, x)`, `x += 0`, wrapper `inline_fn`s, `(&Global)->field`, or pointless casts.
Look at several score-0 outputs and pick the most natural one, or rewrite the idea by hand.
To see what a candidate changed, compile its function into our TU and isolate each change.
In QvLoadTexture the match needed a 64-bit mask on `wrapT`: noise, but it pointed at how `wrapT` reached the call, and the real answer was ternaries in the call.

How long to run: **3 minutes** normally, **5 minutes** for a long run, **10 minutes** at most, as an exception.
The best scores came at 14 s and 160 s in two runs (4 and 8 minutes), nothing new came after about 5 minutes, and 35-minute runs on StartTurboRumble and DrawMiniMap gave only noise.
If nothing useful comes by then, rethink the source, or read the compiler.
Two runs at once with `-j12` each work fine.
Noise can still hint at the shape: when the best candidates move locals into a stack array, the original probably keeps those locals on the stack (a struct, an array, or an inline's locals).

**Try a handful of variants first** (declaration orders, a pointer local vs indexing, a type) with `tools/try_variants.py` (see Tools): it's faster than the permuter and keeps the source natural.
`--decl-orders` made wrBreakable's DrawAnimatedBreakableGeometry match after a hand search missed it.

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
TODO: `headers/jetski.h` is behind `include/wr/jetski.h` (regenerating would undo five field fixes), so `smthCanCollide` (`s8`, changed in Ghidra too) was edited by hand; re-export the JetSki struct from Ghidra.
`include/wr/camera.h` is generated the same way from `headers/camera.h` (`--config camera`).
`include/wr/weatherparams.h` is generated from `headers/all_USE_GREP.h` (`--config weatherparams`).
`include/wr/cpuracerstate.h` is generated the same way (`--config cpuracerstate`).
`include/wr/coursecollision.h` is generated the same way (`--config coursecollision`).
`include/wr/staticcollision.h` (the wall and terrain grids of the .env file), `include/wr/wavezone.h` and `include/wr/animal.h` are generated the same way (`--config staticcollision`, `wavezone`, `animal`).
`headers/all_USE_GREP.h` can fall behind Ghidra: regenerate an existing header first and check that it comes out unchanged before trusting the export, and when a field is changed in Ghidra, make the same change in the export (or re-export).
`gamekind.h`, `sprite.h`, `scene.h`, `filecontents.h`, `timerecord.h`, `breakable.h` and `quickview.h` in `include/wr/` are written by hand, because they are small or because the generator doesn't handle their unions.
Put a struct that more than one TU uses in `include/wr/`, not in the `.c` files.
To check a header change, rebuild the TUs that include it and compare the `.o` files byte for byte against a build from before the change.

## SDK sources

Seen here: the DOL has `Dolphin OS $Revision: 37 $` built `Jul 19 2001 05:43:42`, the same OS as pikmin's GPIJ01/GPIE01 (`OS_BUILD_VERSION 20010719L` in `refs/pikmin/include/Dolphin/OS/OSVersion.h`).
The DSP library says `May 22 2001`, the dolsdk2001 date.

- Start from `refs/dolsdk2001/src` (our headers come from it): most files match as they are.
- When a function differs, take pikmin's version, with its `OS_BUILD_VERSION` and `VERSION_GPIE01_00` conditionals resolved (OSRtc, OSReset, OSResetSW, OSReboot, OSUartExi were done this way).
  pikmin's `STACK_PAD_VAR`s were not needed for any of them.
- `DolphinLib` in configure.py uses the release flags of the dolsdk2001 Makefile: `-char unsigned`, but `-char signed` for dvd, mtx and CARDOpen, and `-ir src/dolphin` for the private headers.
- **An `asm` function that ends in `blr` gets a second `blr`** from the compiler, and dtk makes it a separate 4-byte function (`PSVECSquareMag`); the same for `frfree; blr` after an inline `blr` (OSReboot's `Run`).
  Merge them into one symbol in symbols.txt.
- `nofralloc` asm functions with `entry` labels (`__OSDBJump`, `SystemCallVector`) are named after their first label by dtk; give them the function's name with `scope:local`.
- Several of our SDK symbol names were guesses that the sources corrected (`OSSetAbsAlarm`, `OSGetResetSwitchState`, `MTXRotRad`...): check our name against the source order and sizes before trusting it.

## Tools

- **tools/func_diff.py** (ours): per-function diff of our .o against the original asm, ignoring addresses and label names.
  `../venv/Scripts/python.exe tools/func_diff.py <unit> <function>`.
- **tools/try_variants.py** (ours): tries source variants of one function and prints how many asm lines each gets wrong, ignoring symbol names (pooled `...bss.0`, `"@92"`).
  Variants are text replacements in a Python file, or `--decl-orders` for every order of the function's declarations.
  The source is restored unless `--keep` (keeps the best).
  `../venv/Scripts/python.exe tools/try_variants.py <unit> <function> (<variants.py> | --decl-orders) [--keep]`.
  A replacement changes the first place the text is found, so sibling functions with the same lines need a longer anchor: when every variant gets the same score, check that the edit landed in the right function (the four palette functions in wrAudioVisualizer).
- **tools/func_shape.py** (ours): diffs one function with registers and symbol names masked, then prints which original register maps to which of ours.
  So it shows what is structural, and a table like `r25 -> r28, r20 -> r23` shows a rotation at a glance.
  `../venv/Scripts/python.exe tools/func_shape.py <unit> <function>`.
- **tools/score_unit.py** (ours): rebuilds units and prints the wrong lines per function, with symbol names masked, and how many functions match.
  `../venv/Scripts/python.exe tools/score_unit.py <unit> [<unit>...]`.
- **tools/check_unit_data.py** (ours): compares a unit's data sections with its ranges in splits.txt and the DOL, ignoring unrelocated pointers, and lists the symbols of the `.o`.
  `../venv/Scripts/python.exe tools/check_unit_data.py <unit>`.
- **tools/gen_course_data.py** (ours): generates `src/wrCourseData.h` and `src/wrCourseCullData.h` from the DOL.
  `../venv/Scripts/python.exe tools/gen_course_data.py`.
- **tools/propose_sdk_data_splits.py** (ours): proposes `.data`/`.bss`/`.sdata`/`.sbss`/`.sdata2`/`.rodata` ranges for library TUs (dolphin, musyx, MSL, Runtime, TRK).
  The DOL has no relocations, but dtk's asm in `build/GWRE01/asm` names every data symbol each function uses, so a TU's data is what its code references.
  Data is laid out in TU order, so it walks the symbols by address and gives each to the first referring TU at or after the current one.
  Data nothing references (strings and tables reached by offset from a pooled base, padding) goes to the preceding TU.
  `OVERRIDES` in the script lists symbols defined by a later TU than the one that uses them (`GXNtsc480IntDf` is defined in GXFrameBuf.c but used by GXInit.c; checked in `refs/dolsdk2001`).
  `../venv/Scripts/python.exe tools/propose_sdk_data_splits.py [--prefix dolphin/]` prints the ranges, `--write dolphin/` adds them to splits.txt for TUs with that prefix.
  Only `dolphin/` is written so far.
  Our sources are not a check of the ranges: they still have debug-assert strings, unused SDK tables and missing data, so section sizes differ for those reasons.
- **tools/dump_data.py** (ours): prints C initializers for the objects starting in an address range of the DOL, using symbols.txt; pointers become names, pointed-to strings become literals.
  `--fmt` gives the fields of one element (`fff` for a Vec array, `ffffhhhhhhpsII` for wrBreakable's definitions; letters in the script).
  Without it, words are guessed (pointer, float, hex).
  `../venv/Scripts/python.exe tools/dump_data.py 0x802D29E8 0x802D4EC0 --fmt fff`.
- **objdiff**: the GUI shows the same with symbol mapping.
  For data, set "Function relocation diffs" to "Name or Address" to see relocation mismatches.
- **m2c** (`../tools/m2c`): decompiles asm to C.
  Gets branch order, types (`u16` casts...) and switches (including jump tables) right more often than Ghidra, so it's a good first draft.
  `../venv/Scripts/python.exe tools/m2c.py <unit> <function>` uses our `src/<unit>.c` as context (types, prototypes), preprocessed by MWCC.
  Its output is rough (placeholder names, odd casts, broken expressions); use it for orientation, never over the asm.
  Quirk: `x != 0xFFFFFFFF` comes out as `(u32)(x + 0x10000) != -1U`.
- **decomp-permuter** (`../tools/decomp-permuter`): randomly rewrites a function and keeps changes that lower the diff score.
  Made for regalloc problems.
  1. `../venv/Scripts/python.exe tools/permuter_setup.py <unit> <function>` makes `build/permuter/<function>/` from the current `src/<unit>.c` (rebuild first).
     Static functions are kept, so inlines still inline.
  2. `tools/permuter.sh <function> -j24 --best-only` runs it (`--debug` compiles once and shows the score).
     Better candidates land in `build/permuter/<function>/output-<score>-<n>/`.
     `-j24` is the sweet spot on this 12-core/24-thread machine (about 380 iterations/s).

  Speed: our permuter clone is patched (`tools/decomp-permuter-direct-compile.patch`, apply with `git apply` in `../tools/decomp-permuter` after a fresh clone) to run the compiler from `compile.json` instead of through bash.
  That made it 2.6x faster, since starting Git Bash on Windows is slow, and much slower with many processes at once.
  Temp files go to `build/permuter/tmp`, which is excluded from Windows Defender.
  Its `PERM_*` macros (`PERM_GENERAL`, `PERM_LINESWAP`...) in base.c limit what it tries.
  If every candidate fails to compile, check the log: pycparser reads `n * sizeof(T) + 0x40` (from `OSRoundUp32B`) as a cast of `+0x40` to `T`, so put parentheses around `n * sizeof(T)` in `base.c` (GetSizeOfSetupDLListP).
  Needs `build/binutils` (`ninja build/binutils`), MSYS2 `cpp` on PATH and the `toml` package in venv.
- **refs/mwcc**: the compiler's source (see Where to start).

## Linking a TU (melee wiki, Guide-to-Linking-TUs)

1. All functions at 100%.
   If they are and `.text` still isn't, the function order is wrong.
2. Remove unused declarations or includes that emit data.
3. Split the TU's data sections in splits.txt and map our symbols to the originals in objdiff.
4. Put data in the right section (`const`, size), in the right order (declaration order for `.data` and static `.bss`, reverse for global `.bss`/`.sbss`, first use order for `.sdata2` constants).
5. If `.data` comes out short by the padding before the next file, the next file's first object is aligned: add `align:32` (or whatever fits) to it in symbols.txt (wrLoader: `lbl_8033F5E0`).
6. If the TU emits a second copy of a constant like `0.0f`, `1.0f` or `0x4330000080000000` (int to float), it is probably two TUs.
7. Change `NonMatching` to `Matching` in configure.py, run ninja; `ninja diff` explains link failures.
8. Generate big data tables with `tools/dump_data.py` (wrBreakable: 13 KB of point arrays and definitions with pointers).
   Name the objects in symbols.txt first, so pointers come out named.
   Check the result by comparing `objcopy -O binary -j .data` of our .o against the DOL bytes; only the pointer fields (unrelocated in the .o) and the trailing padding should differ.
   Opaque binary blobs with no pointers (embedded TPL textures) are extracted by dtk instead, as melee, ac-decomp, tww and SFA do: add the symbol to `extract:` in config.yml with `header_type: raw`, and write `static u8 Name[size] ATTRIBUTE_ALIGN(32) = { #include "assets/Name.inc" };`.
   dtk writes the header to `build/GWRE01/include/assets/` and the file itself to `build/GWRE01/bin/assets/` (wrTransition's `WaveMaskTexPalette`, wrhudmap's `MiniMapArrowTexPalette`).
   Data with typed values (floats, structs, pointers) stays C: small tables in the .c, big ones in a typed `.h` next to it, included where the data goes (`wrBreakableFrags.h`, `wrBreakableDefinitions.h`).
   pikmin and sms have tool-generated tables as typed C in their own source files (`RumbleData.cpp`).
9. If the DOL comes out short, the linker stripped functions nothing relocates to.
   Compare symbol addresses with `build/binutils/powerpc-eabi-nm.exe build/GWRE01/main.elf`, and add the stripped ones to `force_active` in config.yml (wrIntroMovie: called only through `main`'s state table).
