# Data and sections

`.sdata` vs `.data`, string literals, object order in each section, stripped functions, `.sdata2` constants, TU boundaries seen in data (global pooling is in [pooling.md](pooling.md)).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

- `.sdata`/`.sbss`/`.sdata2` hold objects of 8 bytes or less; bigger ones go to `.data`/`.bss`/`.rodata`.
  `const` initialized data goes to `.rodata`/`.sdata2` (float literals end up in `.sdata2`).
  So consecutive `f32` labels in `.sbss` that look like a `Vec` are separate globals: a `Vec` (12 bytes) would be in `.bss` and addressed with `lis; addi`, not `sda21` (wrAnimal's `AnimalRefPlayerPosX`, `Y`, `Z`, InitAnimals).
- **Small arrays go to `.sdata` too.** An 8-byte table found in `.data` was declared without a size first (quickView's `VtxIndexTypes` and `VtxClrAttrs`, which binView reaches through separate bases).
  An array declared without a size (`names[]`) goes to `.data` only when it is not `static` (SMS).
  Seen here: wrAnimal's 4- and 8-byte animation name tables (`char* DuckAnimNames[] = {"fly2"};`) went to `.sdata` as `static` and to `.data` as globals, and then the TU's 0x5CC60 bytes of `.data` matched.
  Seen here for `const`: a 4-byte `const s8` table in `.rodata` (`lis; addi`) where every small `const` array goes to `.sdata2` (`li rX, Sym@sda21`), with `static`, without a size, local `static`, or 8 bytes long.
  `extern const s8 Table[];` before `const s8 Table[4] = {...};` put it in `.rodata` and matched (RiderUpdateRewardCeremony's stunt table), so the original probably declared it in a header.
  The three float tables of the same `.rodata` as one struct also put it there, but MWCC then shares one base between two of them in another function.
- **Consecutive `f32`s in `.data` passed by address are one array of more than 8 bytes**: separate `static f32`s go to `.sdata` (`li rX, Sym@sda21`).
  Seen here: `static f32 sheepSound[3] = { -2021.18f, -6354.531f, 0.0f };` passed as `&sheepSound[0], &sheepSound[1], &sheepSound[2], &sheepSound[2]` to SoundStackPushAtPosition (InitAnimalsFromAnimalBuoys, 60 wrong lines to 46, the rest is pool offsets and jump-table labels).
- **String literals of 8 bytes or less go to `.sdata`**, longer ones to `.data`, each in order of first use.
  Literals in a data initializer are emitted before the object (wrBreakable's `BreakableDefinitions` names).
  The same literal twice in a TU is emitted once, before its first user: wrAnimal's `"stndlook"` comes before `BbearAnimNames`, and `PobearAnimNames` points to it too.
- **A float constant in `.sdata`** (writable) instead of `.sdata2` is a temp made for a `const T*`/by-reference argument, not a literal (SMS, from C++ `const T&`; may not apply to C).
- **The same float constant twice in one `.sdata2` range suggests a TU boundary, since MWCC merges equal constants within a TU.**
  Seen here: 0, 0.5, 1.0, 255, 33 and 63 appear in `0x80692828`-`0x80692894` (rain droplet functions) and again after it (jetski water effects); the `.sbss` (`RainSpawnAccumulatorMaybe` padded to 8) and `.rodata` agree, so wrRainDroplets.c split off from wrEffects.c at `0x8002EF00`.
  Seen here: in the old wrAnim range, 1/16, 1/127, 0.5, 3.0 and the int-to-float constant appear before and after 0x80692C28, and no function uses constants from both groups, so it became two TUs at OrthonormalizeBoneFrame (0x80049F70).
  The 4 zero bytes at 0x80692C24 before a `float` are the padding at the end of the first TU's pool, and the second TU's compiled pool has the same order as the original.
  Seen here too, not split yet: waveDraw's first two functions (DrawJetSkiShadow, SetupJetSkiShadowDraw) use only 0x80692630-0x8069267F, and 0.5, 0, 1.0, -1.0, 45, 50 and the int-to-float constant come again right after; waveDraw's `.data` pool also starts after their table (see the pooled `.bss` base note below, which holds for `.data` too).
- **A pooled `.bss` base that is not at the start of the TU's `.bss` means a TU boundary.**
  Seen here: wrLighthouse's viewport functions address their statics from `WindowViewportTables`, 0x58 bytes after the lighthouse globals.
  So they are a separate TU (wrViewport.c), and the pool begins at its first static.
  Seen here: in the old soundstack.c range, `InitSound` addresses its statics from `AuxChorus`, the song bank functions from `UnusedSoundBuffers` (now `SongBank`) and the archive functions from the archive path.
  With all of them in one TU, both statics and globals came out pooled from `...bss.0`; split into wrSound.c, wrSongBank.c and wrSndArchive.c, `FreeSongBank`, `OpenSndDataArchive` and `CloseSndDataArchive` matched at once.
- **A helper that is inlined in some callers and called with `bl` in later ones means a TU boundary between them.**
  Seen here: `RestartSfxLoopGroup` and `FreeDgnGroup` inline `StopSfxLoopGroup`, but `StopRainSfxLoop` and the code after it use `bl`; splitting at `StartRainSfxLoop` took those functions to 0 wrong lines at once, and the `.sdata2` constants repeat at the same place.
- **A last object padded to 8 bytes marks the end of a TU's section.**
  Seen here: `AuxReverbStd` (a 0x150-byte `SND_AUX_REVERBSTD`) has 0x154 bytes before the next `.bss` object, and `SoundHeap` (4 bytes) has 8 before the next `.sbss` object; both are the last object of wrSound.c.
  Seen here too, in `.data`: the zero word that ends waveDraw.c's `.data` (0x8025486C) is this padding; two function-level `static f32` arrays, `fadeThresholds[3]` and `indTexMtx[2][3]`, give the same `.data` with no object for it (SetupWaterSurfaceDraw).
- **Uninitialized `.bss` globals are laid out in order of first use in the code, not of declaration.**
  Statics come first, in declaration order; globals that no function uses come last, in reverse declaration order.
  Seen here: wave.c's pool is 5 statics and then 12 globals, which came out by first use; until all the functions that use them first are written, a placeholder function (`PoolOrderPlaceholder`) that touches them in the original's order keeps the offsets right.
  Seen here: swapping the declarations of `IsMeterTurboActive` and `lbl_80629018` changed nothing; `lbl_80629018` moved in front when `UpdateJetSkiAfterMove`, which uses it, was added before `InitJetSkis` (wrjetski).
  The first use in the source text counts, even in a `static` function that nothing calls.
  Seen here: wrRaceLogic's pool starts with `PendingTurboMeterGain` and then `RaceContexts`, but the first function uses `RaceContexts`; a `static` function that clears `PendingTurboMeterGain`, put before it, gave the original's order (UpdateRaceLogic 1413 wrong lines to 1339, InitRaceProgressAndScores 465 to 427).
  The original probably had a function there that the linker stripped.
  Function-local `static` arrays come after all of the unit's globals, in the order of their functions, and before unused globals.
  Seen here: the last 0x120 bytes of wrReplay's `.bss` are three `static Vec x[4]` of UpdateCameraMode16, then three of UpdateCameraMode17 (`powerpc-eabi-nm -n` shows `startSide$1961`...).
  Seen here too: `SalBuildCommandList`'s `static DSPvoice* voices[64]` follows `DspStudio` in `.bss`; as a file-scope `static` declared after `DspStudio` it came first, and as a global it was in declaration order, so only the function-local static gave the original's order (musyx/hw_dspctrl.c, 37 wrong lines to 0 in `SalActivateStudio` and every `DspStudio` access).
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
  That is C: uninitialized globals are tentative definitions, which MWCC emits after the statics and in reverse.
  In C++ they are definitions, emitted in definition order with the statics interleaved: `u8 a; static u8 b; s64 c; u8 d;` gave `b, d, c, a` as C and `a, b, c, d` as C++ (measured with GC/1.2.5).
  Seen here: synth.c's `.sbss` is `SndActive`, the static `SynthJobTableIndex`, then the other globals in definition order, and only came out so as C++ (MusyX is C++, see [headers-and-sdk.md](headers-and-sdk.md)).
  Seen here too: hw_dolphin.c and hardware.c had their globals declared in reverse address order for C; compiled as C++, the hash failed on the `@sda21` offsets of every user until they were declared in address order, and seq.c's statics linked once declared in address order.
  Not always: wrPad's four global `.bss` arrays came out in declaration order, while its `.sbss` globals came out reversed.
  TODO: find the rule (arrays vs scalars? referenced from other TUs?); check our objects with `powerpc-eabi-nm -n`.
  `.data` keeps declaration order.
- **A small array in `.data` too.**
  Seen here: tables of 8 bytes or less between big lists went to `.sdata` and moved everything after them by 0x1C.
  `extern T name[];` before a non-`static` definition keeps them in `.data`, in order, and in the pool; `static T name[];` is an error ("data type is incomplete") (wrSetCourse).
- **Gaps in `.bss` before a 32-byte-aligned address, and at the end of the section, can be one `ATTRIBUTE_ALIGN(32)` object.**
  Seen here: waveDraw's pool had 0xC unreferenced bytes before `lbl_8039E200` (0x8039E200) and 0x10 after its last object; `Mtx lbl_8039E200 ATTRIBUTE_ALIGN(32);` gave both, since the alignment also rounds the section's size (InitWaterHeightmapTextures and the radial gradient functions, with the statics declared first).
- **A `static` object can't be declared before its definition**: `static s16 t[5];` and then `static s16 t[5] = {...};` is an error in MWCC (`object 't' redefined`), and so is the same with `const`.
  `extern s16 t[];` before and a non-static definition after works, and the object goes where it is defined, in `.data` and in `.rodata` alike: the declaration doesn't fix its place.
  Seen here: wrMainMenu's `CourseIconX*` tables come after CourseSelectUpdate's jump table in the original, so they are defined after that function and declared `extern` before it; that made the unit's `.data` match the DOL.
- **A `.rodata` table of strings puts its literals in `.data` where the table is defined.**
  Seen here: wrMainMenu's `CharMoviesPathArray` in a generated header of the whole `.rodata` at the top of the file put its 8 movie paths first in `.data`; the original has them near CharacterSelectUpdate, its user.
  Including the `.rodata` from that table on just before CharacterSelectUpdate kept the `.rodata` layout and moved the literals to their place.
  The first users of the `.rodata` objects rise with their addresses, so the original defined each one near its user.
- **A function-local `static` in `.data` goes after the file-scope objects**, as in `.bss`: waveDraw's `JetSkiShadowIndTexMtxPerCourse`, first in the original's `.data`, moved behind the other tables as a local of SetupJetSkiShadowDraw.
- **A small array in `.bss` was declared without a size first.**
  Seen here: `s16 WaterLevelPerLap[3]` (6 bytes) is in the original's `.bss`, and only comes out there (and in the pool) with an `extern s16 WaterLevelPerLap[];` before the definition, probably from a header (wrWater).
- **Initialized `.sdata` objects and string literals interleave in source order.**
  Seen here: a `""` at 0x80690AB4 with `s8` data right after it only came out that way with the `s8` defined after the function that uses the literal (wrRace).
  Seen here: wrSound's `.data` has `InitSound`'s literals before `RainDgnGroup`, `OutputModes` and a table: defined at the top of the file, the objects came out before every literal, and defined after `InitSound` (with an `extern` declaration before it) they match.
  Named `char[]` arrays for the strings also matched, but plain literals invent no names.
- **Two `.bss` arrays came out swapped while the four before them kept declaration order** (wrRace's `ChampionshipCareerPoints` and `SavedChampionshipCareerPoints`, both `s32[4]`): check with `powerpc-eabi-nm -n`, and swap the declarations.
- **Stripped functions leave their strings.**
  The linker strips unused functions, but their string literals stay in `.data`, in source order (quickView: `QvInit`'s messages).
  To rebuild the data, put them in a static dummy function where the stripped one was (tww's `DEAD_STRING`): `static void StrippedQvInit(void) { OSReport("QvInit: error, ..."); }`.
  MWCC still emits it, and the linker strips it again (wrLoader links with three of them).
- **Stripped functions leave their static `.bss` objects too, when the code addresses `.bss` through the pooled base.**
  MWCC emits unreferenced statics, file-scope and function-local alike, in source order (measured on a test file with GC/1.2.5: `static int A[4]; f1() { static E x1; } static int B[4];` gave `A`, `x1$1`, `B`).
  The linker keeps them, since the code's relocations point at the section (`...bss.0`), not at the objects.
  Seen here: musyx/snd3d.c's `.bss` has a 0x50-byte object before `StartGroup` and one after `RunList`, which no kept function uses (the second is where AxioDL's `AddEmitter` has its `static SND_EMITTER tmp_em`); two unreferenced `static` placeholders at those places made the TU link.
- **A `__FILE__` string that is not the TU's name is an included file**, and the place of its strings in `.data` says where it was included.
  Seen here: initJetDolphin's last `OSPanic` passes `"wrjetskidraw.fn"`, and that string and the message come before `"wrjetskidraw.c"`, though initJetDolphin is in the middle of the TU.
  A non-`static` function in `src/wrjetskidraw.fn`, included before the other functions, matched: MWCC inlines it into its caller, its standalone copy puts the strings first, and the linker strips that copy.
  The same function as `static inline` put its strings after the ones of the functions before initJetDolphin.
- **`.sdata2` constants are created when a function's code is generated, so their order is the order the functions are compiled in.**
  A non-`static` `inline` function is not compiled at its definition: MWCC (`CInline.c`) generates it in place if something referenced it earlier (a pointer in a table), and otherwise right after the first function that references it without inlining it, with its constants there too.
  Seen here: LerpAnimFrame, `inline` in the `.fn`, landed after its probe caller with UpdateDolphinModeAnim inlined into the caller, so it is not how the original got their constants before SetupJetSkiLighting's while their code is at the end of the TU (not solved).
- **Not solved: a `.sdata2` constant that only the last function uses, placed among the constants of functions far before it.**
  Seen here: wrBuoy's unsigned int-to-float constant (`0x4330000000000000`, used only by DrawRaceRankIndicators) sits after UpdateDeformableObjVertHeights' constants.
  An inlined `static` helper for the color fade defined at that spot did not move it, so it may come from a function the linker stripped.
- **Constants reveal an inlined helper's position.**
  `.sdata2` follows source order, and an inlined `static` function still emits its constants where it is defined.
  Seen here: `OpeningStateDraw`'s fade constants come before those of the function defined before it, so they belong to a helper defined earlier, not to code written in `OpeningStateDraw` (wrOpening).
- **A whole-function `asm` turns off the peephole** for every function after it in the TU (SMS).
  Signature: functions at the end of a TU with no record-form instructions (`rlwinm rX; cmpwi rX, 0` instead of `rlwinm.`) and no `lbzu`/`stbu`.
- `-common on` puts uninitialized globals at the end of `.bss` (see common_bss.md).
  Not checked yet for WRBS.
- **An unreferenced copy of a function's `.rodata` initializers** comes from a sibling function with the same initialized local that it never uses.
  Seen here: `MemCardSystemInit`'s unused `Vec`s left a 0x24 block before the one `InitMemCardBuffersAndDefaults` reads, and moved its `.rodata` offsets from `+0x0` to `+0x24`.
- **A gap with no symbol between two splits disappears too.**
  Seen here: 0x18 zero bytes before wrWeather's `.sdata` had no label, so after adding the split the linker dropped them and every later `.sdata` address moved by 0x18 (the DOL hash failed, with hundreds of `sda21` differences in `.text`).
  Give the gap a symbol in symbols.txt and add it to `force_active` in config.yml.
