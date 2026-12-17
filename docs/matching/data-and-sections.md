# Data and sections

Which section an object goes to, the order of objects in each section, TU boundaries seen in data, `.sdata2` constants, and linking traps (global pooling is in [pooling.md](pooling.md)).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

## Which section

- **`.sdata`/`.sbss`/`.sdata2` hold objects of 8 bytes or less; bigger ones go to `.data`/`.bss`/`.rodata`.**
  `const` initialized data goes to `.rodata`/`.sdata2`, and float literals to `.sdata2`.
  So consecutive `f32` labels in `.sbss` that look like a `Vec` are separate globals: a `Vec` would be in `.bss`, addressed with `lis; addi` (wrAnimal's `AnimalRefPlayerPosX`, `Y`, `Z`).
  And consecutive `f32`s in `.data` passed by address are one array: `static f32 sheepSound[3]` (InitAnimalsFromAnimalBuoys).
- **A small array found in a big section was declared without a size first**, probably in a header: `extern T name[];` before the definition keeps it in `.data`, `.bss` or `.rodata`, in order and in the pool.
  Seen here: `s16 WaterLevelPerLap[3]` in `.bss` (wrWater); wrSetCourse's 8-byte tables in `.data`; RiderUpdateRewardCeremony's 4-byte `const s8` table in `.rodata`.
  A sizeless `names[]` stays in `.data` only when it is not `static`: seen here with wrAnimal's animation name tables, and then the TU's 0x5CC60 bytes of `.data` matched, and `static T name[];` is an error.
- **String literals of 8 bytes or less go to `.sdata`, longer ones to `.data`**, each emitted once, before its first user; literals in a data initializer come before the object.
- **A `const` global is read through a copy of its value**: MWCC emits the object and a literal, so an original with only the literal had a literal in the code (`UpdateCourseCulling_80090044`).
- **A `.sdata2` literal that comes earlier than every statement order of otherwise right code allows was read by a statement that leaves no code.**
  The literals are pooled from the statements after the IR optimizer, before code motion (`CodeGen.c`), and a bare arithmetic expression (a `DEBUG_PRINT` argument) survives the IR optimizer and is dropped by code generation, so its literal is pooled where it stands.
  A dead store, an empty `if` or an `if (0)` are removed before pooling, a compare leaves code, `(void)(...)` in a loop is hoisted out of it by the IR, and an expression that the function computes again (the same division of the same local) becomes an IR common subexpression computed at the print.
  Seen here: UpdateJetSkiSprayParticles's `DEBUG_PRINT("climb scale %f\n", JetSkiHorizSpeed[i] / 10.0f);` above the spawn branch's divisions gave both the original's preheader and its `.sdata2` order (61 wrong lines to 20, and 24 with registers masked to 0; kept as a hard call); `speed / 10.0f`, the climb's own division, left code (53).
- **The `@NNN` names of literals in the original's asm are ours**: they come from `symbols.txt`, written from our build when the unit's data was split, so a name off by one in the raw diff says nothing about the original's labels or temporaries.
- **A float constant in `.sdata` instead of `.sdata2`** is a temp for a by-reference argument, not a literal (SMS, from C++ `const T&`; may not apply to C).
- **An unreferenced copy of a function's `.rodata` initializers comes from a sibling function with the same initialized local, unused** (`MemCardSystemInit`'s `Vec`s moved the reads of InitMemCardBuffersAndDefaults by 0x24).
- **The initializers of local arrays go to `.rodata` when their function is compiled, between the `static const` objects defined before and after it.**
  So a run of `.rodata` that holds a function's initializer values is not an object to define: the `static const` objects after it must be defined after that function.
  Seen here: wrMainMenu's generated header defined the panels' initializer values as placeholder arrays, so our own copies went to the end of `.rodata`; splitting the header around MultiplayerCharacterSelectUpdate and MultiplayerCharacterSelectDraw made the TU's `.rodata` match and took DrawMultiplayerCharSelectPickPanel from 50 wrong lines to 4 and MultiplayerCharacterSelectDraw from 12 to 0.

## Order of objects in a section

Check our order with `powerpc-eabi-nm -n` on the `.o`, and the original's with `tools/check_unit_data.py`.

- **Initialized data (`.data`, `.sdata`, `.rodata`) is in definition order, interleaved with the string literals in source order.**
  The place of the definition counts, not of a declaration: define an object after the function whose literals come before it, with an `extern` declaration above that function.
  Seen here: wrSound's `RainDgnGroup` and `OutputModes` come after `InitSound`'s literals; wrMainMenu's `CourseIconX*` tables after CourseSelectUpdate's jump table.
  A `.rodata` table of strings puts its literals in `.data` where the table is defined, so the original defined each `.rodata` object near its user (wrMainMenu's `CharMoviesPathArray`).
- **Uninitialized data in C, pooled (`.bss`): statics first, in declaration order, then the globals in order of first use in the source text, then function-local statics in the order of their functions, then the globals that nothing uses, in reverse declaration order.**
  Declaring globals in another order changes nothing; only the first use does, even in a `static` function that nothing calls.
  Seen here: wrRaceLogic's pool starts with `PendingTurboMeterGain`, which the first function doesn't use; a `static` function that clears it, put before that function, gave the original's order (probably a function that the linker stripped).
  Until all the functions are written, a placeholder function that touches the globals in the original's order keeps the offsets right (wave.c's `PoolOrderPlaceholder`).
  Seen here: the last 0x120 bytes of wrReplay's `.bss` are UpdateCameraMode16's and UpdateCameraMode17's `static Vec x[4]`s; `salBuildCommandList`'s `static DSPvoice* voices[64]` follows `dspStudio` only as a function-local static (musyx/hw_dspctrl.c, 37 to 0).
  TODO: older notes recorded "declaration order" for wrPad's four `.bss` arrays, and two of wrRace's `.bss` arrays swapped against declaration order; first use or the unused-globals rule may explain each, but that was not checked.
- **Uninitialized data in C, not pooled (`.sbss`): statics first, in declaration order, then function-local statics, then all the globals in reverse declaration order, used or not.**
  Here the first use changes nothing (GC/1.2.5 test files: globals `A` to `E` used in the order `D, B, A, C` gave `E, D, C, B, A`; the same as arrays in `.bss` gave `D, B, A, C, E`).
  This explains the "reverse declaration order" that older notes recorded for wrLoader, quickView and wrGhost's `.sbss`.
  It is the order of the definitions that counts, wherever they are in the file: with `extern` declarations in another order above them, or with the definitions below the functions that use them, wrMain's `.sbss` came out the same, and one definition moved to the end of the block took the lowest address (2026-12-17).
  An uninitialized global defined `const` leaves `.sbss` for `.sbss2`.
  So a gap between two `.sbss` globals is a global declared between them, with no stripped function needed; the linker strips it when nothing references it, so it also needs `force_active` in config.yml (MTHPMain's `lbl_80691DF4`).
- **Statics always come before globals**, so an object that must come first while a global must not is a global too, and an interleaved run of statics and globals by address means they are all globals (wrBreakable, wrGhost).
- **Function-local statics in `.data` go after the file-scope objects too** (waveDraw's `JetSkiShadowIndTexMtxPerCourse`).
- **In C++ (MusyX), uninitialized globals are definitions, in definition order with the statics interleaved**: `u8 a; static u8 b; s64 c; u8 d;` gave `b, d, c, a` as C and `a, b, c, d` as C++ (GC/1.2.5).
  So MusyX's globals are declared in address order (synth.c, hw_dolphin.c, hardware.c, seq.c); see [headers-and-sdk.md](headers-and-sdk.md).
- **MWCC emits unreferenced statics, file-scope and function-local alike, in source order**, and the linker keeps them when the code addresses the section through a pooled base (`static int A[4]; f1() { static E x1; } static int B[4];` gave `A`, `x1$1`, `B`).
  So stripped functions leave their statics: musyx/snd3d.c linked with two unreferenced `static` placeholders where AxioDL's `AddEmitter` has `static SND_EMITTER tmp_em`.
- **Stripped functions leave their string literals too, in source order**: rebuild them with a `static` dummy function where the stripped one was (tww's `DEAD_STRING`), `static void StrippedQvInit(void) { OSReport("QvInit: error, ..."); }`, which the linker strips again (quickView, wrLoader).
- **The literals of an inlined function are made when its caller is compiled, in the caller's statement order** (`CInit_RewriteString` runs in the backend), so a `static inline` helper doesn't move them.
  A literal of a function that comes before a literal used earlier in that function was made by an out-of-line copy compiled before it: a global function that MWCC also inlined into its only caller, and that the linker stripped.
  Seen here: LoadSoundStateStack's OSPanic message comes before its `strcat` suffix in soundstack's `.data`; it did only with the async load as a global `void LoadSoundGroupAsync(...)` defined before LoadSoundStateStack, and the same code as a `static inline` left the message after the suffix.
- **Gaps before a 32-byte-aligned address and at the end of the section can be one `ATTRIBUTE_ALIGN(32)` object**, since the alignment also rounds the section's size (waveDraw's `Mtx EnvMapTexMtx ATTRIBUTE_ALIGN(32);`).
- `-common on` puts uninitialized globals at the end of `.bss` (not checked for WRBS).

## TU boundaries seen in data

- **A last object padded to 8 bytes marks the end of a TU's section** (`AuxReverbStd` and `SoundHeap`, the last objects of wrSound.c); a zero word at the end of `.data` can be that padding, not an object (waveDraw.c).
- **A gap before an object in `.data` can be a TU boundary**: 4 zero bytes put the `EditMeshInit` string on an 8-byte boundary, so `editMesh.c` starts there, and the `auto_inline off` pragma that had seemed necessary was not: check whether callers are in another TU before adding one.
  Seen here also: the zero word at 0x802BD014 before SetRiderJointModesForAnimFrame's jump tables put that function in a TU of its own, after wrAnimData.c (see step 5 of [linking-a-tu.md](linking-a-tu.md)).
- **The same float constant twice in one `.sdata2` range suggests a TU boundary**, since MWCC merges equal constants within a TU.
  Seen here: wrRainDroplets.c split off from wrEffects.c at `0x8002EF00`, with the `.sbss` and `.rodata` agreeing; wrAnim split at OrthonormalizeBoneFrame.
  waveJetSkiShadow.c split off from waveDraw.c the same way: its two functions (DrawJetSkiShadow, SetupJetSkiShadowDraw) use only 0x80692630-0x8069267F, and their constants come again right after.
- **A pooled base that is not at the start of the TU's section means a TU boundary**: wrLighthouse's viewport functions address their statics from `WindowViewportTables`, so they are wrViewport.c.
  With all of wrSound, wrSongBank and wrSndArchive in one TU, every static came out pooled from one base; split, their functions matched at once.
- **A helper inlined in some callers and called with `bl` in later ones means a TU boundary between them** (`StopSfxLoopGroup`, split at `StartRainSfxLoop`).
- **A `__FILE__` string that is not the TU's name is an included file**, and the place of its strings says where it was included (`"wrjetskidraw.fn"`, a non-`static` function in `src/wrjetskidraw.fn` included before the others).

## `.sdata2` constants and compile order

- **`.sdata2` constants are created when a function's code is generated, so their order is the order the functions are compiled in**, and an inlined `static` function emits its constants where it is defined.
  So constants before those of the function defined before them belong to a helper defined earlier (`OpeningStateDraw`'s fade constants, wrOpening).
  `tools/sdata2_order.py <unit>` lists the original's constants and ours side by side, each with the functions that use it, and marks where they differ.
- **A plain `static` function small enough to inline (15 statements or fewer, `CInline.c`) is compiled at its definition too, even when every call is inlined**; the linker strips the copy that nothing calls.
  So a constant used only inside a function, but placed among the constants of functions defined earlier, is in a small helper defined there.
  The other way round, a `static inline` helper moves its constants into its caller: wrjetskidraw's `12.0f` came after UpdateJetSkiLodsAndViewMatrices' `1000.0f, 250.0f` only with GetJetSkiDepthAndHiddenMulti `static inline`, with the same code.
  Seen here: wrRider's crouch dip `0.01f` sits between UpdateRiderSwayAndLeanMaybe's and SolveHandlebarPoleJointsMaybe's constants, and only a `static` helper defined between them put it there; wrRiderPose's `RiderYawBlend` went from `static inline` to `static` for the same reason.
  wrMainMenu's fade constants (`255.0f, 90.0f, 60.0f`) sit right after MenuFadeInUpdate's, long before any of their users': the menus' 15 copies of the transition fades became two `static` helpers there, which still inline to the same code in every caller.
  A helper that returns a condition for the caller's `if` doesn't work that way: the inlined `return a && b;` (or `if (...) return TRUE; return FALSE;`) is materialized as 0 or 1 and tested again, so the helper has to include what the caller does when it is true.
- **A `static inline` or `inline` function is not compiled at its definition** (`CInline.c`): its constants come with its first inlined use, in the caller's statement order.
  A non-`static` `inline` function that is called without being inlined is compiled in place if something referenced it earlier, otherwise right after the first function that calls it, with its constants there too.
- **Within a function, the constants come in the order the code generator meets them**, so the spelling of an expression shows: in waveBG, `320.0f * ((1.0f / 16384) * refraction) / width` gave the original's order, and a `scale` local for the product put `1.0f / 16384` first.
  Nor is it always the order the code computes them in: InitSpatialSoundData's one statement `127.0 - 127.0 * pow(base, (20.0f * log10f(x / 16129.0f)) / 20.0f)` pooled `127.0, 20.0f, 16129.0f`, and only `ratio = x / 16129.0f; db = 20.0f * log10f(ratio);` before it gave the original's `16129.0f, 20.0f, 127.0`, with the same code.
  The other way round, a conversion written at each use instead of kept in a local pools after the constant that leads the use's statement, and the IR's CSE still computes it once.
  Seen here: UpdateFireworks pooled `11.377778f` before `15000.0f` with `angle = (4096 / 360.0f) * (min + rand() % ...);` and `15000.0f * SinTable[(s32)angle & 0xFFF]`; `angle` in degrees and `SinTable[(s32)((4096 / 360.0f) * angle) & 0xFFF]` at both uses, as the function's spark code does with `yawDeg`, gave the original's `15000.0f, 11.377778f` with the same code.
- **A bare arithmetic statement with no effect pools its constant where it stands and leaves no code**: `speed * 10.0f;` survives the IR optimizer to the pooling walk (`fn_0049d420`, after the IR), and code generation drops it.
  A dead store (`t = speed * 10.0f;`) and an empty `if` are removed by the IR before the walk, so they pool nothing; `(void)(speed * 10.0f)` is a loop-invariant expression to the IR, which moves it before the loop, so its constant is pooled there; a comparison or a division leaves code.
  A stripped `DEBUG_PRINT("...", speed * 10.0f);` is the same statement in a comma and pools the same way, but `(f64)(speed * 10.0f)` in it is moved before the loop like the `(void)` cast, and a bare `10.0f` argument pools nothing.
  Seen here (not kept): UpdateJetSkiSprayParticles's original pools `10.0f` before `15.0f` while code motion hoists its `/ 15` first, and only such a statement above the `/ 15` gives both; the print gives every instruction (the screen box registers were another matter, see regalloc-named-locals.md), and is left out because we know no meaning for `speed * 10`; see the function's `TODO`.
- **A call's arguments pool their constants in argument order** (the backend's walk in `TOC.c` visits `funccall.args` in list order), so a constant of a later argument that comes first in the pool was computed in an earlier statement.
  Seen here: DrawRace_Sky's `powf(2.0f, -8.0f * ratio)` pooled `2.0f, -8.0f` where the original has `-8.0f, 2.0f`; `exponent = -8.0f * (...);` before the call gave the original's order with the same code (the local is propagated).
  The same function's `u8 _[4]` frame pad turned out to be `z`, declared at the top between `model` and `rot`: with the extra statement `z` gets a stack slot, and slots go in reverse declaration order.
  A `/ 2.0f` pools nothing: the backend turns a division by a power of 2 into a multiply by its reciprocal before it pools constants.
- **A function pools all its float literals before its int-to-float constant**, whatever the statement order: the walk in `TOC.c` (`fn_0049d420`, called from `CodeGen.c` after the IR optimizer) pools the literals, and the conversion constant is made later, while instructions are selected (`Operands.c`).
  So a literal after an int-to-float constant that is new in the pool belongs to the next function compiled, and a literal before it to that function or an earlier one.
  Seen here: wrStatus's StepToward pooled `1e-5f` and then the signed constant, though `diff = target - cur;` converts before the compare; the original's `464.0f`, signed constant, `1e-5f` meant a function with `464.0f` and a conversion before StepToward (a stripped dummy, `StrippedS32Times464`).
- **A masked diff of `SYM+0x4` against `SYM` on a constant load means a symbols.txt literal that covers two constants**: the target's `@N` names and sizes were imported from our object while its constants were in another order.
  Put the constants in the original's order, then fix the sizes in symbols.txt (InitSpatialSoundData's `@55` was 8 bytes over `16129.0f` and `20.0f`).
- **A small file-scope `const` global goes in `.sdata2` at its definition, among the constants of the functions around it.**
  Constants that other TUs read and the TU itself doesn't are its `const` globals: wrRider's section starts with 13 constants of wrRiderPlayer, wrRiderCpu, wrRiderAnim, wrRiderPose, wrCollision and wrjetski, and its bytes matched once wrRider.c defined them.
- **A float `0` stored by a placeholder function (`BssOrderPlaceholder`, `PoolOrderPlaceholder`) puts a `0.0f` first in `.sdata2`**: store an integer `0` through a cast instead (wave, wrMainMenu, wrjetskidraw).
- **objdiff scores a function at 100% with a constant of the wrong value while the unit's `.sdata2` isn't split**, since the target's constants are unnamed: compare the values with `sdata2_order.py`.
  Found that way: wave's pi to 6 digits (`3.14159f`, not `M_PI`), wrMainMenu's `0.9 + 0.1f *` (we had `1.85`), wrRiderStuntPose's `1.0 - 0.005 * (lean - 0.01f)` (we had folded it to `0.955`), wrRaceSfx's `0.3f * 0.7f` (a float product, not the `0.21f` literal, differs in the last bit), and wrRiderPose's `KMH_TO_UNITS(2.0f)` (we had a double).
- **A constant that only a late function uses, among the constants of functions far before it, is probably from a function the linker stripped.**
  wrBuoy's unsigned int-to-float constant, used only by DrawRaceRankIndicators, sits between UpdateDeformableObjVertHeights' and InitBuoyArrows' constants.
  A `static u8` colour-lerp helper defined there and inlined into DrawRaceRankIndicators puts it there with the same instructions, but every spelling of it grows that function's frame (by 8 to 0x20 bytes), so the original had no such inline.
  A dummy `static` function with a `u32` to `f32` conversion, defined there and called by nothing, gave the original's `.sdata2` and the linker strips it (as quickView's `StrippedQvInit`): wrBuoy linked with it.
  wrStatus linked with two: `248.0f, 41.0f` right after UpdateRaceHudAnimations' `255.0f` are the pulsing yellow `255, 248, 41 * HudPulseFactor` that two later functions write out three times; a plain `static` helper for it, defined there and called at those places, gives the order but adds an `mr` for its return value and 0x10 bytes of frame in DrawHeadIconGridHUD (86 lines), so the dummy is that code, called by nothing.
  wrjetskidraw linked with copies of LerpAnimFrame and UpdateDolphinModeAnim in `wrjetskidraw.fn`, called by nothing: their constants come right after the .fn's `1.2f`, long before the two functions in `.text`.
  waveBG linked with `StrippedBrushHeight`, `64.0f * dome`, called by nothing: the original pools `64.0f` before the `0.0f, 0.5, 3.0` of WaveBGUpdateTitleScreen's inlined `sqrtf`, though the function multiplies by it after the root (one expression gives the same order).
  The same helper called by WaveBGUpdateTitleScreen and WaveBGUpdateLoadingScreen, which both scale a dome by `64.0f`, gives the order too, but its inlined parameter grows both frames by 8 bytes.
  wave linked with `StrippedIsPositive`, `x > 0.0`, called by nothing: the original's `0.0` comes right after WavePatchInit's constants, while its only user, `sqrt_800118d0`, is the last function of the file.
  No inline puts the constant there and the code at the end: a function's constants are pooled when its code is generated (2026-12-17).
  A `static`, `static inline` or C++ `inline` body defined after its caller is generated at the end of the file, constant and all; one defined before its caller and not inlined (`#pragma dont_inline`, or an inline nested two deep, which `can_inline` in `CInline.c` refuses above 7 statements) is generated right after the caller, code and all.
- **A whole-function `asm` turns off the peephole for every function after it in the TU** (SMS): functions at the end of a TU with no record-form instructions (`rlwinm rX; cmpwi rX, 0` instead of `rlwinm.`) and no `lbzu`/`stbu`.

## Linking traps

- **An unreferenced object can vanish when a split isolates it**, and everything after it moves: add it to `force_active` in config.yml (`lbl_80690A88`, wrParticleTypes).
- **A gap with no symbol between two splits disappears too**: give it a symbol in symbols.txt and add it to `force_active` (0x18 bytes before wrWeather's `.sdata`).
- **Data that only looks like a pointer gets a relocation from dtk**, and `static` then gives an undefined symbol at link time: list the addresses in `block_relocations` in config.yml (texture data in wrParticleTypes; melee does the same).
