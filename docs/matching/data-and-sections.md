# Data and sections

`.sdata` vs `.data`, string literals, global pooling, `.bss` order, stripped functions, TU boundaries seen in data.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

- `.sdata`/`.sbss`/`.sdata2` hold objects of 8 bytes or less; bigger ones go to `.data`/`.bss`/`.rodata`.
  `const` initialized data goes to `.rodata`/`.sdata2` (float literals end up in `.sdata2`).
  So consecutive `f32` labels in `.sbss` that look like a `Vec` are separate globals: a `Vec` (12 bytes) would be in `.bss` and addressed with `lis; addi`, not `sda21` (wrAnimal's `AnimalRefPlayerPosX`, `Y`, `Z`, InitAnimals).
- **Small arrays go to `.sdata` too.** An 8-byte table found in `.data` was declared without a size first (quickView's `VtxIndexTypes` and `VtxClrAttrs`, which binView reaches through separate bases).
  An array declared without a size (`names[]`) always goes to `.data` (SMS).
  Seen here for `const`: a 4-byte `const s8` table in `.rodata` (`lis; addi`) where every small `const` array goes to `.sdata2` (`li rX, Sym@sda21`), with `static`, without a size, local `static`, or 8 bytes long.
  `extern const s8 Table[];` before `const s8 Table[4] = {...};` put it in `.rodata` and matched (RiderUpdateRewardCeremony's stunt table), so the original probably declared it in a header.
  The three float tables of the same `.rodata` as one struct also put it there, but MWCC then shares one base between two of them in another function.
- **Consecutive `f32`s in `.data` passed by address are one array of more than 8 bytes**: separate `static f32`s go to `.sdata` (`li rX, Sym@sda21`).
  Seen here: `static f32 sheepSound[3] = { -2021.18f, -6354.531f, 0.0f };` passed as `&sheepSound[0], &sheepSound[1], &sheepSound[2], &sheepSound[2]` to SoundStackPushAtPosition (InitAnimalsFromAnimalBuoys, 60 wrong lines to 46, the rest is pool offsets and jump-table labels).
- **String literals of 8 bytes or less go to `.sdata`**, longer ones to `.data`, each in order of first use.
  Literals in a data initializer are emitted before the object (wrBreakable's `BreakableDefinitions` names).
- **A float constant in `.sdata`** (writable) instead of `.sdata2` is a temp made for a `const T*`/by-reference argument, not a literal (SMS, from C++ `const T&`; may not apply to C).
- **Global pooling** (melee wiki, Matching-Tricks): when a function makes 3+ references into one `.data`/`.bss` section, MWCC addresses them all from the section base (`...bss.0` + offset).
  So a run of globals reached from one base register is not necessarily a struct.
  A direct reference to a symbol anywhere means it really existed as its own object.
  Except for the first object of a section: the DOL has no relocations, so dtk names a pooled `...bss.0 + 0` with that object's symbol.
  Seen here: wrTransition's `ScreenTransition2_ConvergingImages` shows `WaveMaskTexObj@ha` in the original asm, but only matches with the object defined in the TU (pooled, base hoisted to the prologue); as an `extern` the base was loaded at first use.
  Seen here: wrNameEntry's `NameEntryInit` kept `&NameEntryTPLDVDFileInfo` in `r30` and a `length` pointer in `r29` (a frame 0x10 bigger and 29 wrong lines) with all `.bss` objects `extern`; with them defined in the TU, `NameEntryInit` and `PasswordEntryInit` matched except for their symbol names.
  So a function with 3+ `.bss` references, all direct (`lis Sym@ha` each), shows that those objects are not defined in its TU, whatever the data split says.
  Seen here: musyx/snd_synthapi.c's split gave it the `.bss` with `SynthAuxACallback`, `SynthAuxAUser`... (by first referring TU); defined in the TU, `SndSetAuxProcessingCallbacks` was pooled from `...bss.0` (67 wrong lines), and `extern` it matched, with the range moved to the preceding synth.c.
  A `.bss` struct whose member addresses the original builds as `base + const` for every use (no cached `lines` address) was two separate objects, not one struct: `char code[16]` and `char lines[5][20]` (wrNameEntry's `PrepareEndOfChallengeStrings`, 45 to 0 non-offset diffs; as one struct the compiler cached `&lines[0]` in an extra callee-saved register).
  Seen here too: `s8 CourseInModeAndDifficulty[2][12]` read as `[1][course]` came out as `addi r0, rC, 0xc; lbzx`, while the original has `add r4, base, rC; lbz 0xc(r4)`, the second object's pool offset folded into the displacement; as two `s8[12]` statics it does that (wrMainMenu's `CourseInMode` and `CourseInDifficulty`; RecordsSetupCourseListMaybe 25 to 16 wrong lines, CourseSelectCycleCourse 51 to 31).
  Seen here in `.rodata` too: `HudPos HeadIconGridSlotPositions[2][8]` read as `[1][rank].y` gave `addi r0, rI, 0x22; lhzx`, and `[rank + 8]` of a flat `[16]` gave the same; two `HudPos[8]` objects gave the original's `add r4, base, rI; lhz 0x22(r4)` (DrawChampionshipRaceEndClassificationHUD, 49 to 24 wrong lines).
  An induction pointer that starts at another object's address shows that both are one struct: the original walked `splashSources[i]` with a pointer based at the ripple grid (`addi r4, r5, 0` with `r5 = pool + 0xC0`, then `addis; lha -0x7fe6`), so the grid is the first member of the sim struct; with the grid in the struct, WaveFreeBuffers matched (5 to 0) and UpdateOceanRippleSim went from 589 to 556 wrong lines.
  `.sbss` never pools.
- **`.rodata` pools too, and its objects are 4-byte aligned.**
  A `static const s16 a[5]` is followed by 2 bytes of padding, so an odd-length `s16` table in the DOL ends with a zero that is not an element.
  An unreferenced `static const` array is still emitted, and one of 8 bytes or less goes to `.sdata2` (measured on a test file with GC/1.2.5).
  So a run of short arrays inside a dtk `.rodata` object can't be split into separate statics of 8 bytes or less.
  Seen here: wrMainMenu reads its weather tables as `CourseMenuOrder + 0xDCC`, `+ 0xDE0` and `+ 0xE98`; with them `extern` the weather fade functions were 55 to 90 lines off, and with the TU's whole `.rodata` defined as statics in address order (`src/wrMainMenuData.h`) they went to 10 to 39 (frame and registers), and nothing that matched before broke.
  An index with a constant folds into the displacement: `WeatherIconSlideX[(s32)t - 70]` reads `base + 0xDE0`, 0x8C bytes before the table at `+ 0xE6C` (DrawStuntModeCourseSelectWeatherFadeIn).
  Seen here: our `VoiceSfxQueue` uses show up as `...bss.0`; objdiff resolves them fine.
  Seen here: quickView's functions address its whole `.data` (tables, then strings) from `TexCoordIds`, so our `.data` must match byte for byte before their offsets do.
  Seen here too: with wrAnimal's `.bss` defined in the TU (a `static` count array first, then the globals by first use), ResetAnimals went from 94 wrong lines to 14 (frame only) and FreeAnimals to 0; with the objects `extern`, ours didn't keep the pool base live across the loop.
- **Pooling needs `static` objects** (seen in wrLoader).
  With a global queue struct, `LoaderAddFile` addressed it directly.
  Making it `static` made MWCC address it from `...bss.0`, like the original.
  Globals can share a pool, though.
  Seen here: wrCamera's global `Cameras` (other TUs use it) is reached from `...bss.0`, which starts at the `static` `CameraControllers` before it.
  Statics are laid out before globals, so making `CameraControllers` static fixed the order; with two globals, declaration order changed nothing.
  Seen here: a `.rodata` of only globals pools too: wrRaceSfx's five `const` tables (other TUs use two of them) are reached from `lbl_8016DC28` in UpdateRacerEngineAndImpactSfx, and defined in source order they matched byte for byte.
  A function that touches only one object may still use that object's own symbol (`LoaderIsQueueEmpty`).
- **The same float constant twice in one `.sdata2` range suggests a TU boundary, since MWCC merges equal constants within a TU.**
  Seen here: 0, 0.5, 1.0, 255, 33 and 63 appear in `0x80692828`-`0x80692894` (rain droplet functions) and again after it (jetski water effects); the `.sbss` (`RainSpawnAccumulatorMaybe` padded to 8) and `.rodata` agree, so wrRainDroplets.c split off from wrEffects.c at `0x8002EF00`.
  Seen here: in the old wrAnim range, 1/16, 1/127, 0.5, 3.0 and the int-to-float constant appear before and after 0x80692C28, and no function uses constants from both groups, so it became two TUs at OrthonormalizeBoneFrame (0x80049F70).
  The 4 zero bytes at 0x80692C24 before a `float` are the padding at the end of the first TU's pool, and the second TU's compiled pool has the same order as the original.
- **A pooled `.bss` base that is not at the start of the TU's `.bss` means a TU boundary.**
  Seen here: wrLighthouse's viewport functions address their statics from `WindowViewportTables`, 0x58 bytes after the lighthouse globals.
  So they are a separate TU (wrViewport.c), and the pool begins at its first static.
  Seen here: in the old soundstack.c range, `InitSound` addresses its statics from `AuxChorus`, the song bank functions from `UnusedSoundBuffers` (now `SongBank`) and the archive functions from the archive path.
  With all of them in one TU, both statics and globals came out pooled from `...bss.0`; split into wrSound.c, wrSongBank.c and wrSndArchive.c, `FreeSongBank`, `OpenSndDataArchive` and `CloseSndDataArchive` matched at once.
- **A helper that is inlined in some callers and called with `bl` in later ones means a TU boundary between them.**
  Seen here: `RestartSfxLoopGroup` and `FreeDgnGroup` inline `StopSfxLoopGroup`, but `StopRainSfxLoop` and the code after it use `bl`; splitting at `StartRainSfxLoop` took those functions to 0 wrong lines at once, and the `.sdata2` constants repeat at the same place.
- **A last object padded to 8 bytes marks the end of a TU's section.**
  Seen here: `AuxReverbStd` (a 0x150-byte `SND_AUX_REVERBSTD`) has 0x154 bytes before the next `.bss` object, and `SoundHeap` (4 bytes) has 8 before the next `.sbss` object; both are the last object of wrSound.c.
- **The pool base shows where a TU's `.data` really starts, even far above the code's own data.**
  Seen here: `InitCourseNST` addresses its strings at `base + 0x3E58`, and `base` is a course name 16 KB before them, so the file name tables at the start of that range are wrCourse's, though the code never touches them.
  Seen here too: UpdateRiderSwayAndLeanMaybe reads the per-character table `lbl_802BCA80` as `lbl_802BC9C0 + 0x100`, so wrRider.c defines every table from 0x802BC9C0 on, though four other TUs use some of them; with them defined, the two jump-table functions of wrRider scored 0.
- **An offset folded into another TU's relocation (`lis X+0x40@ha; addi X+0x40@l`) is a separate object at that address.**
  Indexing a row of one array (`X[2][c]`) compiles to `addi X@l` and `lfs 0x40(rN)` instead.
  Seen here: wrJetSkiCpu reads `lbl_80171E08+0x40`, and as `lbl_80171E08[2][c]` CpuFullDrive went from 0 wrong lines to 9; wrjetski.c now defines `lbl_80171E48` there, and splits its other combined tables the same way (`TipOverMinUpY`, `StandingFallMinUpY`, `BackwardsFallMinUpY`, `lbl_80171CE8`, `lbl_80171D28`).
  The owner's own code reaches them all from its pool base, so it can't tell; only the other TUs' references show the boundaries.
- **Another TU's object can sit inside a pool.**
  Seen here: wrJetSkiCpu addresses its `.rodata` tables from one base up to `base + 0x1274`, and wrReward's announcer table `lbl_8016E870` lies in the middle of that range, so it is defined in wrJetSkiCpu.c and wrReward.c has an `extern`.
  dtk had named the whole rest of the pool after it (size 0xAC8).
- **Pooling counts references.**
  The count is taken after the IR optimizer (`add_toc_reference` in `refs/mwcc` `TOC.c` pools an object on its third reference), so references that CSE or loop hoisting merged count once.
  Seen here: DrawWavePatchGridStrips reads `WavePatchArray[index].gridDim` and `WavePatchRowSpans[r].start` and `.width`, and stayed unpooled with `if (row > half) r = row + 1; else r = row;`; with `r = row > half ? row + 1 : row;` it addressed both from the pool base like the original (29 wrong lines to 17).
  Reading `gridDim` again inside the loop also pooled it, but the original loads it once.
  Seen here: a function that reads `Bounds[CourseId].minX`, `.maxX`, `.minZ`, `.maxZ` and `RotAdjusts[CourseId]` addressed both statics from one `.data` base.
  Through a local `bounds = &Bounds[CourseId]` it counted one reference and each static got its own `lis`/`addi` (DrawFreeRoamMapMaybe).
- **GX vertex arrays in a pool are 32-byte aligned (`ATTRIBUTE_ALIGN(32)`), the other statics are not.**
  Seen here: wrEffects' pool had 0x10-byte gaps before `RetireSplashVerts` and `WakeVerts`; with `ATTRIBUTE_ALIGN(32)` on every array passed to `GXSetArray`, every offset matched and `UpdateJetSkiWaterEffects` went from 8 wrong lines to 0.
  Arrays that only the CPU reads (`RetireSplashParticles` at pool offset 0xD0) stay 16-byte aligned.
- **One `.bss` blob can be several statics.**
  A `DVDFileInfo` (0x3C) followed by `GXTexObj[6]` at +0x3C: with one struct, MWCC folded the +0x3C into every access; with two statics it computed `base + i * 0x20 + 0x3C` once (InitFreeRoamMap).
- **Record tables are probably `[course][rank]`.**
  `Table[i * 3 + j]` is not strength-reduced into pointer steps, `Table[i][j]` is (a 650-line diff became 0 in ResetGameDataToDefaults).
  When the original steps several arrays by a constant per iteration, try 2D arrays first.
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
  Not always: wrPad's four global `.bss` arrays came out in declaration order, while its `.sbss` globals came out reversed.
  TODO: find the rule (arrays vs scalars? referenced from other TUs?); check our objects with `powerpc-eabi-nm -n`.
  `.data` keeps declaration order.
- **A small array in `.data` too.**
  Seen here: tables of 8 bytes or less between big lists went to `.sdata` and moved everything after them by 0x1C.
  `extern T name[];` before a non-`static` definition keeps them in `.data`, in order, and in the pool; `static T name[];` is an error ("data type is incomplete") (wrSetCourse).
- **A 4-byte object inside a `.bss` pool is a member of a bigger object.**
  Objects of 8 bytes or less go to `.sbss`, so scalars at offsets like `0x80C0`, `0x80C4`, ... of wave.c's pool can't be separate variables; they are in a struct for now (`OceanRippleSim`), whose exact extent is a guess.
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
- **A loop over two ranges of one array, unrolled by 8 with two pointers, is two arrays.**
  Seen here: `StartingGrid[8 + i] = 0; StartingGrid[18 + i] = 0;` for 10 iterations was unrolled completely, and two arrays of 10 after an 8-entry `StartingGrid` gave the original's `addi r6, rB, 0x1e30; addi r7, rB, 0x1e58` and the factor of 8 (InitRaceProgressAndScores, 505 wrong lines to 465).
- **To check that a function's remaining diff is only the `.data` pool base, define a placeholder array of the right size at the start of the TU's `.data` for one build.**
  Seen here: wrMain's pool starts at `CourseCharaVideoMaskTexPalette`, 0xDC260 bytes of embedded TPLs before its strings, so the original builds string addresses as `addis base, 0xe; subi -0x3b68`.
  A temporary `u8 CourseCharaVideoMaskTexPalette[0xDC260] = { 1 };` made 8 loader functions match (LoadFileAsync and its siblings, SystemAndGraphicsInit) with no other change; remove it afterwards, it is not source.
  The real fix was to extract the four TPLs with dtk (`extract:` in config.yml) and define them as `static u8` arrays first in `src/wrMain.c`, which took wrMain from 13 to 21 matching functions; a TPL's extent can be computed from its header (image and palette offsets, sizes by texture format).
