# TODO

This file holds what the source `// TODO`s can't: where TU boundaries and data splits stand, evidence and open questions about layout, and cross-file work.
Which functions are nonmatching and why belongs in the `TODO` above each function, not here.
`PAD_STACK`s are left for when almost everything matches.
Linked (`Matching`) TUs have no entry.

## Splits

- **The old soundstack.c range is three files.**
  `soundstack.c` (`LoadSoundBanksToAram` .. `SetWeatherSoundParams`), `wrRaceSfx.c` (`InitRaceSoundGroups` .. `FreeDgnGroup`) and `wrAmbientSfx.c` (`StartRainSfxLoop` .. `FreeCourseSrmData`); the last two names are guesses.
  `wrRaceSfx.c` starts where the `.bss` pool base changes to 0x805A2F40.
  `SetWeatherSoundParams` could be on either side of that boundary by address, and it stays in `soundstack.c` by meaning: it writes the music selection table `lbl_806906EC`, which `LoadSoundStateStack` reads and no `wrRaceSfx.c` code touches.
  `wrAmbientSfx.c` starts where the `.sdata2` constants repeat, and it calls `StopSfxLoopGroup` with `bl` where `wrRaceSfx.c` inlines it.
  `AuxReverbStd` is `static` in wrSound.c but `wrAmbientSfx.c` uses it, so it has to become global before these TUs link.
  `SfxNumGroupNames` is `u32` in wrSound.c but `CreateDgnGroup` compares it signed, so the shared type needs checking.
  The introvoicesEng.dat table that `LoadSoundBanksToAram` loads (`lbl_806912C0`, now `SndDataTable` in `include/wr/soundstack.h`) has a signed count, and wrOpening reads it.
- **The code before soundstack.c is three files**, split by their `.bss` pool bases: wrSound.c (0x80036AA0, base
  `AuxChorus`), wrSongBank.c (base `SongBank`) and wrSndArchive.c (0x80037C84, base `SndDataArchivePath`).
  The names are guesses. `LoadSoundBanksToAram` starts soundstack.c: it calls `FindSndFileOffset` and
  `SndDVDReadSync` with `bl` where wrSndArchive.c inlines them, its `.data` pool base is 0x8025B0A0, and `.sdata`,
  `.sbss` and `.sdata2` all split there too.
  TODO: wrSongBank.c starts somewhere from `PlaySfx` to `AllocUnusedSoundBuffers`; the split is at
  `AllocUnusedSoundBuffers` for now. Nothing in the data tells them apart.
- **`log10f.c`** (`log10f`, `tanf`) has no reference; its name is a guess.
- **MetroTRK**: every unit is linked.
  MetroTRK is built with `-proc 603e` (see docs/matching/headers-and-sdk.md).
  `dolphin_trk_glue.c` is linked: it is older than pikmin's and melee's, with no `gDBCommTable` and no buffers, and calls the `EXI2_*` stubs directly.
  Those stubs (0x80153570) are `dolphin/amcstubs/AmcExi2Stubs.c`, linked too; this build has no `AMC_IsStub`.
  `mem_TRK.c` and `__exception.s` live in the `.init` chunks.
- **Data splits.** Every library TU has its data ranges in `splits.txt` (proposed by `tools/propose_sdk_data_splits.py`, see docs/matching/tools.md), except `dolphin/base/PPCArch.c`, `dolphin/os/OSLink.c` and `dolphin/os/OSMutex.c`, which have none.
  Every game TU has data ranges now; wrAnimal.c's `.data` and `.rodata` were the last.
  Some TUs have only part of their data (wrBuoy.c without `.bss` and `.sbss`): see their entries below.
  wrNameEntry.c has only its `.data` (0x802E5380-0x802E5560, matching the DOL; the last 4 bytes are padding before wrWeather's 32-aligned TPL).
  Its `.bss` (the pool from `NameEntryTPLDVDFileInfo`), `.sbss`, `.sdata` and `.sdata2` are not split yet; the pool offsets of NameEntryUpdate and PrepareEndOfChallengeStrings already match, those of PasswordEntryUpdate don't.
  wave.c has only its `.data` (0x80250460-0x80250888, matching): its `.bss` pool, `.sdata`, `.sbss` and `.sdata2` objects are still `extern`.
- **wrMain.c data.**
  Its `.data` (0x80173DA0-0x80250460) is in splits.txt and matches the DOL: four embedded TPLs extracted by dtk (`CourseCharaVideoMaskTexPalette`, `DiscErrorMsgTexPalette`, `OpeningTexPalette`, `FontTexPalette`, back to back, 0xDC260 bytes), then from 0x80250000 the file name strings, `MiscFileNames`, `IdentityMtx`, the state names, `main`'s jump table and the other strings.
  `IdentityMtx` is global (image.c, waveDraw.c, wrhudmap.c, wrReward.c and wrTutorial.c use it); its z row has a -1 translation, so the name is not accurate.
  Its `.bss` pool is 0x80345DE0 to 0x803463C8 and is already defined in `src/wrMain.c` in the original's order; its first 0x38 bytes (`lbl_80345DE0`) are used by no code in the TU.
  Its `.sbss`/`.sdata` globals (`GameStateInitFunc`, `XfbA`, `pRenderMode`, `lbl_8069065C`...) are still `extern`.
- **wrEffects.c** (jetski water effects, retire splash, fireworks):
  Its `.rodata` (0x8016D678-0x8016DA20) is defined as `static const` tables in address order, in splits.txt, and matches byte for byte; it ends with the `Vec[4][4]` initializers of `UpdateJetSkiSprayParticles` and `UpdateRetireSplashParticles`.
  Two of its tables (`lbl_8016D6B0`, 22 floats, and `lbl_8016D88C`, 5 floats) are read by no code.
  The labels in symbols.txt still cover it with dtk's guesses (`lbl_8016D678` size 0x1C8, `lbl_8016D864` size 0xFC).
  wrRainDroplets.c was split off at `0x8002EF00` (see its commit); both file names are guesses.
  wrEffects.c's `.data` (0x8025AEE0-0x8025AF30: `RetireSplashDistBehind`, `FireworkColors`, `FireworksSound`) is in splits.txt and matches.
  wrRainDroplets.c's `.data` (0x8025AE90-0x8025AEE0: `RainDropletIndTexMtx`, `RetireSplashThrowsDroplets`) is in splits.txt and matches; its other sections are not split.

- **The old wrAnimData.c range (0x8005D1C0-0x8007B15C) is eight TUs**, split where the `.sdata2` pool starts over: each group has its own `1.0f` and no function uses constants from two groups.
  wrRider.c (InitHullConstraintRestLengths .. LevelBasisPitchWhenSlow), wrAnimData.c (BuildUnusedAnimPoseStub .. SetRiderJointModesForAnimFrame; the name is proven by `CopyAnimFromARAMToSRAM`'s panic string), wrRiderPose.c (ComputeRiderLeanPoseBlendMaybe .. BuildRegularPose), wrRiderAnim.c (ResetRiderPoseStateMaybe .. OnAnimFinishedMaybe), wrRiderPlayer.c, wrRiderCpu.c, wrRiderReward.c (the three rider state machines) and wrRiderStuntPose.c (BuildStandingPose .. BuildFlipSubPose).
  Every name but wrAnimData.c is a guess.
  The functions with no `.sdata2` at the edges were placed by meaning: BuildUnusedAnimPoseStub with the other pose builders in wrAnimData.c, SetRiderJointModesForAnimFrame next to the anchor.
  The `.data` tables at 0x802BC9C0-0x802BCE70 (used by wrRider, wrRiderPose, wrRiderPlayer, wrRiderCpu and wrRiderStuntPose) are defined in wrRider.c, whose `.data` (0x802BC9C0-0x802BCFC8) is now in splits.txt and matches: UpdateRiderSwayAndLeanMaybe addresses them from the pool base 0x802BC9C0; the `.rodata` tables at 0x8016F720-0x8016FAA0 are used across the TUs out of function order, so they are globals of one TU too.
  `SavedJetSkiBasis` (0x805AFE48, 0x24 bytes padded to 0x28) is wrRider.c's only `.bss` object.
  wrAnimData.c's `.data` (0x802BCFC8-0x802BD378: its file name, the CopyAnimFromARAMToSRAM message and nine jump tables) is in splits.txt, and our `.data` matches it: the nine jump tables are those of BuildHoldOnPose, BuildFallenPose and SetRiderJointModesForAnimFrame, and the last 4 bytes are padding.

  The jump tables after it are those of wrRiderAnim, wrRiderPlayer, wrRiderCpu and wrRiderReward, one each, and their splits match.

- **wrMainMenu.c** (0x8009AA94-0x800B560C, 153 functions) is one TU: no split was found.
  Its `.sdata2` constants (0x80693860-0x80693A64) are one pool, used from `MenuItemsHighlightInit` to `RumbleFeatureDraw` (`0.0f` at 0x80693864 by nearly every function), and two functions in the middle, `CourseSelectUpdate` and `InitCourseMenu`, carry the `wrMainMenu.c` panic string, so the name is proven.
  Only the edges have no `.sdata2`, but `DrawMenuHeaderRect` (first) and the password functions and `InitMaskTexture` (last) use the same `.sbss` globals as the rest (`MainMenuSubmenuOpen`, `BackMenu`, `lbl_8069175C`), so they belong to it too.
  The audio settings, records, options, memory card, rumble and password screens are in it as well, after `MenuUpdate`/`MenuDraw`.
  Its `.bss` (0x8062D028-0x80631EA0) is defined in `src/wrMainMenu.c`: five statics, then the globals by first use; `BssOrderPlaceholder` (fabricated) keeps the globals that unwritten functions use first in address order.
  dtk's `CourseInModeAndDifficulty` is two `s8[12]` statics (`CourseInMode`, `CourseInDifficulty`), and `lbl_8062D0E4` is one `GXTexObj` followed by three `s8[4][8]` arrays (0x8062D104, 0x8062D124, 0x8062D144; GoToMainMenu resets them to 0, 5, 5).
  `JetSkisMenuSnapshot` is `JetSki[4]`, `MultiplayerCustomColorTaken` is `u8[8][4]` (character, color).
  symbols.txt has the `.bss` objects as the source defines them, with `scope:local` for the statics.
  Only `lbl_80631E80` keeps dtk's size (0x20): the source's `u8[0x1E]` is a guess, and code outside the TU uses it too.
  Its `.rodata` (0x80172348-0x80173390, pooled from `CourseMenuOrder`) is defined in `src/wrMainMenuData.h`, generated by `tools/gen_mainmenu_data.py`, as statics in address order.
  Most objects there are dtk's ranges or the rest of one after the arrays that are known (marked "layout unknown"): split them in the generator's list as the functions that read them are written.
  dtk's `lbl_80173114` held many short `s16` arrays (`WeatherIconDescriptors` at its start, `WeatherIconSlideX` at 0x801731B4), and `WeatherNameDescriptors` starts dtk's `lbl_801731E0`.
  symbols.txt follows the generator's list (names, sizes, `scope:local` for the statics): change both when an object is split.
  symbols.txt also splits the TU's `.data` where the source knows the objects: `CourseFrameSlideX`, the `MainMenuMode*` and `CourseIconX*` tables, and the four `ChampionshipForecasts*` tables (0x802D68D4-0x802D6F24, from the pool offsets in PickChampionshipWeatherForecast).
  Its `.data` (0x802D67E0-0x802D7430, pooled from `CharacterStatBarValues`, up to wrPause's) is in splits.txt and matches the DOL (short only by the trailing alignment).
  `WeatherDebugNames` (fabricated name, no code reads it) and `StrippedPrintWeatherName` (fabricated, for the unreferenced `"***** %s\n"`) stand for a debug function that the linker stripped.
  The `MainMenuMode*` and `OptionsSubmenu*` tables are defined just before MainMenuGameModeListDraw; the `CourseIconX*` tables after CourseSelectUpdate (after its jump table), declared `extern` before it, so they are globals: a `static` declared before its definition is an error in MWCC ("redefined").
  The `.rodata` from `CharMoviesPathArray` on is in `wrMainMenuData2.h`, included just before CharacterSelectUpdate, so that the table's literals come after `OptionsSubmenuDescriptors` in `.data`; the first use of each `.rodata` object rises with its address, so the original probably defined each one near its first user.
  The initializers of local arrays are in the same `.rodata`, emitted where their function is compiled: `used` of MultiplayerCharacterSelectUpdate at 0x80172E3C, then those of the multiplayer panels and MultiplayerCharacterSelectDraw (0x80172E94-0x8017307C).
  So the objects after them are in `wrMainMenuData3.h` (included after MultiplayerCharacterSelectUpdate) and `wrMainMenuData4.h` (after MultiplayerCharacterSelectDraw), and the TU's `.rodata` matches the DOL but for the relocated pointers of `CharMoviesPathArray`.
  `CourseVariantUnlocked` is compared with `cmpwi` after `lbz`, so it is plain `char` here (declared `u8` in wrResult.c and wrSaveData.c).
- **wrAnimal.c** is one TU (`find_tu_boundaries.py` finds no boundary inside it).
  Its `.data` (0x8025FD60-0x802BC9C0, one pool) and `.rodata` (0x8016F338-0x8016F720) are in splits.txt and match the DOL; the tables are generated by `tools/gen_animal_data.py` into `src/wrAnimalData.h`.
  The `.data` starts with 213 `AnimalBuoy` lists, one per course and weather (`CourseAnimalBuoyLists[10][22]`, the first `.rodata` object; `[21]` is the reward ceremony's, and 7 courses share it with weather 20), then the collision shapes (`WorldOBB` arrays, then `AnimalPrism` arrays), the animation name tables, `AnimalDefinitionArray` and `TutDolphinBlockedCircles`; the functions' literals and jump tables follow.
  Four OBBs (0x802B8920, 0x802B89E0, 0x802B8E60, 0x802B9660) are pointed to by no definition and differ from their neighbours, so they are separate unused objects.
  The animation name tables are globals, since only then do the 4- and 8-byte ones stay in `.data`; the other tables are `static`.
  TODO: `AnimalDefinition.collisionShapes` is a union whose first member is `obbs`, so the prism definitions need a `(WorldOBB*)` cast in the initializer; maybe the original field was a `void*`.
  Its `.bss` from `0x805A4E70` holds `Animals`, `AnimalOBBs`, `AnimalPrisms` (128 entries, the limit in RegisterAnimalPrisms), then `lbl_805ADB08` (80 `FileContents`, one per animal type, filled by InitAndLoadAnimals), `lbl_805ADD88` (80 `DVDFileInfo` copies of the Animals.all file info), `AnimalsAllEntryTable` and `AnimalQvStructArray`.
  `AnimalTypes`, `ScenePointer`, `ObjectPointer` and its other `.sbss` globals are still `extern`.
- **wrStatus.c** (the race HUD) is one TU (`find_tu_boundaries.py` and `score_tu_boundaries.py` find no boundary inside it).
  Its `.data` (0x802E36D0-0x802E3F60) is in splits.txt and matches: tables with placeholder types, the literals in function order, `RetireLetterDropY`, `MissMarkerPopScale` and the split screen border tables.

  The `.rodata` after `HeadIconGridSlotPositions` is a second object, `ClassificationSlotPositions`: the original reaches it as `base + rank * 4 + 0x20`, which `[1][rank]` doesn't give.
  Its `.bss` is one pool based at 0x80632F90 (to 0x80632F90 + 0x728): statics, then the globals `StuntScoreNotifications` (0x534) and `RacersBehindFar`/`Mid`/`Near` (0x6F4).
  The first 0x3EC bytes and 0x494..0x534 are placeholder arrays, and `PoolOrderPlaceholder` (fabricated) keeps `StuntScoreNotifications` before the `RacersBehind` arrays until InitRaceTutorialHudState is written.
  Its `.sbss`/`.sdata` globals are still `extern`; the `.sdata` blink states are function-local statics (DrawTurboHUD, DrawReplayHUD, DrawTurboMultiplayerHUD).
- Several file names are guesses (any name without a file name string in the DOL). Only the names
  in `tools/find_tu_boundaries.py`'s `ANCHORS` are proven.

## Relocations

- **dtk misses relocations in `main` (wrMain.c).** `main` builds its game state table by spilling the
  `@ha` halves of function addresses to the stack (`lis r0, 0x800d` / `stw r0, 0x100(r1)`) and adding
  the `@l` half after reloading them (`lwz r4, 0x104(r1)` / `subi r29, r4, 0x4224`). dtk can't follow
  values through the stack, so those state functions (intro movie, opening, menus...) get no relocation.
  For now `config.yml` lists every function `main` reaches this way in `force_active` (found by
  following the stack spills by hand), so the linker doesn't strip them. `main` is now written: it is a
  plain `switch (NextGameState)` in an endless loop, and MWCC hoists every state function and string
  address out of the loop and runs out of registers, hence the spills. Each spilled pair is one of the
  `force_active` functions (the list is complete), or `GameKind` (0x802DFD58), or the `.data` near
  0x80250100 (state name strings and the jump table at 0x802501C8, base
  `CourseCharaVideoMaskTexPalette + 0xE0000`), which needs the same once that data is split.
  Once wrMain.c is linked, its own `.o` carries these relocations and the `force_active` entries can go.
  Until then, `main`'s diff shows `lis r0, 0x800c` against our `X@ha` for each of them, which is expected.

## Compiler

- Game code is GC/1.0, 1.1 or 1.2.5 (not 1.2.5n, not 1.3+). Using 1.2.5 for now. Look out for any
  function that matches on one of these but not the others.
- `tools/rewrite_search.py` searches the source-level fixes of `docs/matching/` (see docs/matching/tools.md); add a rewrite kind to it when a new note describes a source change that could be tried mechanically.
  Not covered yet: register-only differences (the remaining near-misses, like `RegisterAnimalPrisms` and `DrawHeadIconGridHUD`, are all of that kind), a pointer local for an array element, inlined helpers that don't exist yet, and loop shapes.
  Two fixes found by hand on top of its leads could be kinds: the order of the steps of a `for` (`dst++, src++, j++`), and `x * (1.0f / n)` as `x / n.0f` (both in docs/matching/loop-pointers.md and loops.md, and in UpdateBreakables).
  `tools/rewrite_batch.py` runs it over every near miss; rerun it after other work, since a fix to a shared callee can open new leads.

## Decomp

- **`MTHPMain.c` THP prototypes**: it still declares the `THP*` functions itself, because its `MTHPDecodeDesc` has the same layout as `thp.h`'s fabricated `THPVideoDesc` but a different name.
  One struct should replace both, with the real field names.
  The `MTHP*` and `THP*` names of the decoder are in `refs/melee/src/melee/lb/lbmthp.c`, which has the same player in a later version.
  `THPMovieRequestStateMachineUnused` is driven by `MovieRequestedState`/`MovieRequestedFlags`, which nothing sets, and `MovieRequestPath` (0x20 bytes of `.bss`) is never written either.

- **waveBG.c** (the water behind the menus and the title screen: a 128x96 ripple grid):
  Its `.data` (0x80250888-0x80250AC8) matches byte for byte (`check_unit_data.py`).
  The three tables after it, `LoadingScreenTplPerCourse`, `lbl_80251E78` and `lbl_80253F48` (0x80250AC8-0x80253FE8), are used only by WaveBGInit, so they are probably the rest of its `.data`, but they are still `extern` and in no split.
  WaveBGInit addresses them directly (`lis` each) although it has a pool base for `lbl_80250888`; defined as globals in waveBG.c they come out the same, so that doesn't rule waveBG.c out.
  On the loading screens (demo, race, replay, opening, reward and tutorial), `WaveBGInit` sets `lbl_806910D0` to `lbl_806910E8` from a `WaveBGLoadScreenParams` per course and weather (`lbl_80251E78[10][21]`, or `lbl_80253F48` for the championship win screens and state 14); its field names are deductions from how the values are used.
  `lbl_80399140` (0x2C bytes) was a `GXTexObj` and a `Vec`: they are now `WaveBGDropTexObj` and `WaveBGLightDir` in the source, `symbols.txt` and Ghidra.
  The `.bss` objects are `static` because the original reaches them from one pooled base, but `splits.txt` has no `.bss` range for this TU yet.
  The names of the large `Draw*` functions and the new array names are guesses.
  `lbl_80691100` (set to start the fade out) and `lbl_80691102` (0 when it is done) are waveBG.c's; their exact meaning is not checked.

- **waveDraw.c** (was waveUnk_8001D2E0.c; the water surface rendering and the jetski reflection drawn on it):
  Its `.bss` (0x80399780 to 0x8039E260) is in splits.txt and laid out like the original's: the statics `CurWaterGradient`, `OverlayTexPatchSave` (0x640, SaveOrRestoreStrongwaterKeepOverlayTexPatch's buffer) and `WaterGradientDistTable` (65x65 floats) first, then the globals by first use, ending with `WaterGradientTexObj` (0x8039E230).
  The 0xC bytes after WorldXZToWavePatchUVTexMtx and the 0x10 at the end are alignment: `lbl_8039E200` is `ATTRIBUTE_ALIGN(32)`, which also pads the section to a multiple of 32 (the names of the two split objects and of `WaterGradientTexObj` are fabricated).
  DrawJetSkiShadow and SetupJetSkiShadowDraw are probably a TU of their own (0x8001D2E0 to SampleOverlayTexAlphaAt): the `.sdata2` constants they use (0x80692630-0x8069267F) repeat right after for the rest of the unit (0.5, 0, 1.0, -1.0, 45, 50, the int-to-float constant), and waveDraw's `.data` pool starts at `CourseBounds`, after their `JetSkiShadowIndTexMtxPerCourse` (0xF0), which is the remaining pool offset in InitWaterRendering, UpdateWaterTexGenMatrices and SetupWaterSurfaceDraw.
  Splitting it needs a name for the TU (wrjetskishadow.c is another TU, at 0x80103A74); as a function-local static of SetupJetSkiShadowDraw the table leaves the pool (InitWaterRendering 107 to 70 wrong lines) but moves to the end of `.data`.
  Its `.data` (0x80253FE8-0x80254870) is in splits.txt and matches: `JetSkiShadowIndTexMtxPerCourse`, `CourseBounds` (10 entries; dtk had folded 0x690 unreferenced bytes of `0xFBFBE980` into it, now `lbl_80254178`), the 16-float `lbl_80254808` (the refraction's wobble per row), and 10 unreferenced floats (`lbl_80254848`).
  Its `.data` table at 0x80254848 is two function-level statics (`fadeThresholds`, the rain fade levels of `WeatherParticleSystem->drawFraction`, and `indTexMtx`); the zero word after them is the section's padding.
  `lbl_80691108` and `lbl_80691138` are only read, never written: the first makes SetupWaterSurfaceDraw draw the heightmap instead, the second selects the normal-based overlay (`useAltOverlay`).
  `DrawJetSkiShadow` (0x8001D2E0) can't move to wrjetskishadow.c, whose `.text` starts at 0x80103A74: it sits between waveBG.c's end and SetupJetSkiShadowDraw, which matches here.
  `InitWaterRendering` fills `ProjectedOverlayTexObj` (+0x4864), `WorldToCourseMapTexMtx` (+0x4884, projected along `SunDirection` here), `lbl_8039E034` (+0x48B4), `EnvMapTexObj`, `ScreenCopyTexObj` (+0x48F4), `WaterReflectionTexObj` (+0x4914, fabricated name) and the two IA8 textures `lbl_8039E0B4` (+0x4934), so the pool from 0x4864 to 0x4974 is known.
  `WavePatch.tex0Cur`/`tex1Cur`/`texBuf` are `f32*` now (the reflection writes them with `stfs`): change them in Ghidra too.
  The `.bss` reaches at least past `WorldYToHeightRampTexMtx_Bias5` (0x8039E1C4): the original reaches `HeightRampTexObj` and `WaterHeightmapTexObj` from that pooled base, so they are defined in this TU.
- **wrMemCard.c**: `lbl_80656768` (0x3C, the size of a `DVDFileInfo`) in `.bss` is still unreferenced.

- **wrjetski.c** (the jet skis: input, hull physics, tricks, race setup):
  The `.rodata` tables (0x80171788 to 0x80172348, generated by `tools/gen_jetski_data.py` into `src/wrjetskiData.h`), `.data` (0x802D5E90 to 0x802D5FE0) and `.bss` (0x80620278 to 0x80629028) are in `splits.txt` and match; `.sdata`, `.sbss` and `.sdata2` are not split.
  The `.rodata` tables that other TUs read (`TipOverMinUpY`... `lbl_80171E48`) are separate globals, from the offsets those TUs fold into their relocations.
  The `.data` impact thresholds are read by wrRiderPlayer and wrRiderCpu too, but by address they can only be wrBreakable.c's or wrjetski.c's, and wrjetski reads the first one.

  The two `[3][6][8]` tables at the start of the `.rodata` are a guess from their repeating rows; only `DefaultImpactThresholds[0]` is confirmed by code so far, and `ImpactAnimThresholds` is a placeholder name.
  The prototypes of other TUs' functions at the top of the file should move to those TUs' headers.
  `lbl_802BCD20` is read as `u16[8][21]` here (`lhz`, `mulli 0x2a`), but wrJetSkiCpu.c declares it `const s32[][42]`: check that one.
- **wrjetskidraw.c** (drawing the jetskis and riders in every lod, and loading and freeing their models and the jsrtplus.bin colors):
  `ViewNrmMtxPerWindow` has room for 3 windows (0x6C bytes before the light objects), and DrawJetSkiLod0, DrawJetSkiLod0Night and DrawJetSkiLod0Menu index it with DrawJetSkiCharIdx, not the window.
  It is one TU: `UpdateJetSkiLodsAndViewMatrices`, `UpdateMenuJetSki`, `LerpBoneFrame_80101d50` and `UpdateDolphinModeAnim` share `.sdata2` constants, and none repeats.
  It includes `src/wrjetskidraw.fn`: the `__FILE__` of initJetDolphin's last panic, whose strings come before the `.c` ones, from a non-`static` function inlined into initJetDolphin (`InitRiderDolphin`, a fabricated name).
  That explains why initJetDolphin's `1.2f` is the first `.sdata2` constant; the constants of `LerpBoneFrame_80101d50` and `UpdateDolphinModeAnim` come next, before `SetupJetSkiLighting`'s, so they may come from the `.fn` file too, though their code is at the end of `.text`, with the four DrawRiderOnDolphin functions after them (all dolphin-mode code).
  Tested and ruled out: as non-`static` `inline` functions in the `.fn`, MWCC (`CInline.c`) emits one right after the first function that references it without inlining it, or in place when it was referenced before its definition, and it creates the float constants when it generates the code, so neither gives the original's order.
  Its `.data` starts at `GXPosMtxIds`, with the two spec TPLs (0x1040 bytes each; the body one is followed by 7 matrices) extracted to `assets/`; the whole `.data` (0x8033C940-0x8033F028) is in splits.txt and matches.

  Its `.bss` (0x8065AA90 to 0x8065D188) is one pool based at `JetSkiPartModelViewMtxsPerWindow`: statics up to 0x2F8, then the globals from `sJetSkiViewPosMtx`.
  Two unknown ranges are placeholder `u8` arrays (`lbl_8065AAB0`, `lbl_8065AC98`), and `PoolOrderPlaceholder` (fabricated) puts the globals in their order of first use until `DrawJetSkis` and the other first functions are written.
  `RiderDolphin` at 0x8065CBA8 is an `AnimalStruct` (initJetDolphin clears 0x128 bytes and sets its type, parts, scale, anim and matrices).
  The ARAM table at 0x8065CCE8 is three arrays (32, 8 and 8 entries), from the bases that `CopyJsrgeousToARAM` and `FreeJsrtplusAllCharacters` use.
  The `.sbss` objects from `DrawJetSkiCharIdx` interleave by address, so they are probably all globals, including the two that are `static` now (`JetSkiSpecTpl`, `JetSkiBodySpecTpl`).
  The new names (`Player1JsrtplusFileInfo`, `Player1JsrtplusVariants`, `JsrtplusFragments`, `JsrtplusAramFiles`, `JetSkiGeomAramFiles`, `RiderSkinAramFiles`, `RiderDolphin`, `JetSkiLightObjs`, `JetSkiLight0Pos`, `JetSkiLight1Pos`, `JetSkiLod1Or2DrawFuncs`) are not in `symbols.txt` yet.
- **wrJetSkiCpu.c** (the CPU racers: target node on the racing line, aim point, stick and buttons, rubber band speed factor):
  The file name is a guess.
  `.rodata`, `.data`, `.sdata2`, `.bss` and `.sbss` match the DOL (short only by trailing alignment); the tables are generated by `tools/gen_jetskicpu_data.py`.
  wrReward's announcer timings `lbl_8016E870` sit in the middle of this file's `.rodata` pool, so they are defined here.
  TODO: find out what `lbl_8016E870` really is and name it in both files.
  "Announcer timings" (seconds per course, `[10][9]`) is a deduction from wrReward's `QueueVoiceSfx` calls: check it in Dolphin.
  Also find out why it lives in wrJetSkiCpu's data: a non-`static` `const` here or a header included here give the same bytes.
  The rubber band tables are read at `[row][profile + 1]`, so column 0 is never read by a CPU racer.
  `lbl_80691358`, `lbl_8069135C`, `lbl_8016E83C`, `lbl_8016E848` and the `CpuRacerState` fields `unk50`, `field22_0x4f` and `field36_0x5d`..`field38_0x5f` are not renamed; see the comments in the source.
  `include/wr/cpuracerstate.h`, `jetski.h` (`inputEnabledMaybe` is `s16`, `throtte` is `u16`) and `buoy.h` (`type` and `noCollisionMaybe` are `s16`) have the widths the asm loads, and Ghidra has them too.
- **wrGuiDrawText.c** (bitmap fonts: font setup, string to glyph conversion, text drawing):
  The name is proven by the `__FILE__` string of `UnpackTexPalette_wrGuiDrawText`.
  `.data`, `.bss`, `.sdata`, `.sbss` and `.sdata2` match the DOL, short only by trailing alignment; the glyph tables are generated by `tools/gen_guidrawtext_data.py`.
  The fonts are declared as `Fonts[10]`, but `SetFont` is a switch, so they may have been ten separate statics; the bytes are the same.
  `TextUseCustomTevMaybe` is only set by wrResult: `DrawChampionshipResultsScreen` and `DrawNewRecordScreen` set it around text drawn after their own TEV setup (a second stage that multiplies the alpha by `TEVREG0`), so the text fades with the screen.
- **wrSound.c** (MusyX setup, the volume tables, the race music, pausing, starting sfx):
  The file name is a guess.
  `.data`, `.bss` and `.sdata2` match the DOL; `.sdata` and `.sbss` are short only by trailing alignment.
  `lbl_8025AFA8` (0xF8 bytes, what `MusicFileDefaultVolumes` points to) doesn't look like volumes: find out what it is.
  The 4th entry of `OutputModes` (0, mono) is in the DOL; nothing seen indexes it.
  `RainDgnGroup` and the other `.data` objects are defined after `InitSound`, so that `InitSound`'s string literal comes before them; a header would declare `RainDgnGroup`.
- **image.c** (2D sprites: loading TPLs from the disc or from the HudData file, and drawing them as screen quads):
  The name is proven by the `__FILE__` string of `UnpackTexPalette_image`.
  `.data`, `.bss`, `.sdata` and `.sdata2` match the DOL, short only by trailing alignment.
  `.sbss` is 0x1C bytes short: nothing references the words between `Menu2DYOffset` and `HudDataFile`, so we don't know what they are.
  The OSPanic line numbers (121, 168, 210, 337, 369, 424) don't follow the order of the functions: `InitHudData` (210) comes near the end of `.text`.
- **wrCourse.c** (loads the course scenes from the .env file, sorts them into a cell grid and into draw passes, draws them and their sprites):
  The name is proven by the `__FILE__` string, and `.data`, `.bss`, `.sdata` and `.sdata2` match the DOL byte for byte, ignoring the pointers.
  `.data` starts at 0x802C99C0, because the pool base of `InitCourseNST` and `SpriteInit` is there, so the tables of course names, movies and file names belong here.
  `lbl_806916BC` is 4 bytes of `.sbss` that nothing uses, so its definition is fabricated.
  `GET_MATERIAL_PASS` is a macro and not an inline, because the asm keeps `pass` from the previous iteration when a material's kind is neither 0 nor 1.
- **wrCourseCull.c** (which cells of the 32x32 grid each player sees, and the point queries the rest of the game uses):
  The file name is a guess.
  The boundary comes from `.sdata2`: `0.0f`, `16.0f`, `2048.0f`, `32768.0f`, `1.0f` and the int-to-float double all come a second time from 0x80693608, and the pool base of `.data` moves to `CullCellOffsets`.
  `.data`, `.bss` and `.sdata2` match the DOL, ignoring the pointers; `.data` and `.sbss` are 4 bytes short only because of trailing alignment.
  `src/wrCourseCullData.h` is generated from the DOL, and its objects keep their `lbl_` names because only their course says what they are.
  `ATTRIBUTE_ALIGN(4)` on `CullGrid`s and cell lists is what gets the layout right; the original's real types may explain it instead.
  `AspectRatio` in symbols.txt is only the literal `1.33333f`: nothing outside `UpdateCourseCulling_80090044` reads it.
- **binView.c** (loads a scene, GX state of its materials):
  `SetFogTypeOnly` moved here from `quickView.c`, because `SetMaterialRenderState` inlines it.
  `.sdata2` has `0.5f` and `0.0f` swapped at its start, and nothing in the code explains the original's order yet.
  `lbl_80691338` is only written, and `lbl_80691334` is set by wrCourse and changes how setup display lists are baked; neither is named.
  The `QV_MODE_*` names are deductions and `QvLoadMode` values 0 and 6 aren't seen in these files.
  The owner of `CurTexPalette` is `quickView.c`, by the alignment gap before `QvLoadMode`; it isn't defined there yet.
- **editMesh.c** (relocates and draws mesh objects, bakes their setup display lists):
  The file name is a guess.
  The boundary comes from a gap in `.data` before the `EditMeshInit` string, which is 8-aligned, and it also explains why the Draw functions call the small `SetMaterialTextures` through `bl`.
  Whether `lbl_80691338` belongs here is unknown: its `.sbss` could be split at 0x80691338, and for now `binView.c` defines it.
- **wrSetCourse.c** (course layout from the .env file, course-out buoys and their grid, area checks):
  `#pragma auto_inline off` is a deduction: it matches the `bl`s in `FreeJumps` and `LoadStuntLayoutFromBlock`, but nothing else shows that it existed.
  `.sdata2` and the `.data` lists match the DOL; `.data` still needs the pointer tables checked at link time.
  `lbl_802E21A0` is one stray terminator before a list, unreferenced in the original; our table points at `lbl_802E21A0 + 1` to keep it (fabricated).
  `lbl_80171770` and the jump/OBB tables at 0x8033C1CC stay `extern`: their addresses are outside this TU's data.
  The four OBBs after the jump table (`lbl_8033C3B8` to `lbl_8033C478`) are separate objects, not one array: the original builds each address on its own.
  `Buoy.field27_0xd2` is now `short` in Ghidra (the original stores it with `li r0, -1`), and `include/wr/buoy.h` has it by hand until the next export.
  `wrGhost.c` declares `AdvanceQvTexAnim` with an `s32` second parameter, here it is `s16`; check which is right.
- **wrWater.c** (water level per lap, hull buoyancy):
  `0.045f - 0.01f` is a guess at where 0.035000004f comes from; the meanings of `lbl_80690AC0`..`AD8` are deductions.
  `lbl_8016B1D4` (params per course and weather) is only used here, but its `.rodata` address is before wrPause's, so it stays extern.
- **wrCamera.c** (race camera): who writes `Camera.unk148` is unknown: nothing found so far, so the `CamSettle*` branch may be dead code.
- **mathUnk_80099F88.c** (sin table, acos, atan2, rand, matrix builders):
  All its data is split and matches: `ARCCOS_TABLE` (`.data`, generated into `src/mathUnk_80099F88Data.h` by `tools/gen_math_data.py`), `SinTable` (`.bss`), `randNext` (`.sdata`) and the `.sdata2` constants.
  mathUnk_8009AA40.c has no data.
- **wrhudmap.c**: `lbl_80691E40` (map y offset, set by wrStatus) is not renamed.
- **wrjetskishadow.c**:
  It is not a shadow: `RenderP1JetSkiShadowTexture` renders P1's jetski into the reflection texture.
  Every object in its `.bss`/`.sbss` must be global for the layout to match, even ones only this file uses.
  `lbl_80691DD8` (a `GXColor`, the copy clear color set by wrWeather) lives here although this file never uses it.
- **wrMusic.c** (background music streamed from disc through the AI stream):
  The state is one `.bss` blob (`MusicStream`, symbol `FileIdxToDvdEntry` in symbols.txt) that only this TU touches.
  Data is not split to `.data`/`.sdata` completely: `MusicFileDefaultVolumes` (a pointer in `.sdata`) belongs to the sound code before it.
- **wrStream.c** (disc streaming through a MusyX stereo stream, ADPCM or PCM):
  Its only data is `StreamState` (`.sbss` 0x80691308-0x80691310, a `static` pointer padded to 8), now in splits.txt.

- **Dolphin SDK**: every SDK object in `configure.py` matches and is linked, MusyX, MSL_C, Runtime and TRK included (see SDK sources in `docs/matching/headers-and-sdk.md`).
  dvd, vi, pad and most of card come from pikmin's GPIE01_00 versions, which are the same OS build as the game.
  EXIBios.c and SIBios.c come from pikmin too, except `EXIGetID`: pikmin has no body for it at this OS build, so it is written from the asm.
  THPDec.c comes from melee, adapted: the game has `THPDecompress512x448` and its own row decoder where melee has a generic `NxN` one, and `THPInit` keeps melee's struct overlay.
  The SDK's `musyx.a` and `musyxD.a` have the same MusyX code with real names (see docs/matching/headers-and-sdk.md); tools/lib_diff.py and tools/musyx_asserts.py compare against them.
  MusyX is C++ (`-lang=c++ -bool off`): synth, synthmacros, stream, seq and hw_dspctrl are compiled so; the units linked before as C are not converted.
  The SDK's data symbols in symbols.txt (statics like hardware.c's `dspSRCType$116`, `@N` literals, sizes) were imported from the linked ELF with `dtk dol apply`: they are the compiler's names, so re-import them if a source changes its numbering.
  The `.bss` from `SynthAuxAUser` to `InpAuxA` (0x80676EDC-0x806773E0) is in synth.c's split: snd_synthapi.c addresses it without a pooled base, so it is defined in an earlier TU (synth.c or seq_api.c).
  MusyX's flags: `-Cpp_exceptions on` (the extab sections) and C++ with `-bool off` (the DWARF and synth.c's `.sbss`); the rest is still a guess.
  Their data splits come from which unit's code uses each symbol, so a boundary can be wrong by a symbol or two where only another unit uses it.
  `C_MTXLookAt` is named like in melee's and ac-decomp's maps; the 2001-05 SDK calls it `MTXLookAt`.
  Ghidra has no functions at the OSUartExi addresses (0x8010F620-0x8010F870).
- MusyX functions are named `SndWriteFlag`, `SndFXKeyOff`... in our symbols, but the real API is
  `sndWriteFlag`... (refs/MusyX/MusyXSDK_1.5/include/musyx.h). Library names should be kept exactly.
- **wrGroundTracks.c**:
  The `.bss` blob `JetSkiGroundTracksTexObj` was split into the ribbon arrays from how the code indexes them.
  The hull point indices are two separate 4-entry `.sdata` arrays (the second was `lbl_806906D8`), so the 8 indices are not one array.
  `lbl_8016DA20` (track texture per surface type) and `lbl_8016DA44` (texture coordinates) are `.rodata` that may be shared; not split yet.
  `JetSkiGroundTracksSource` is written but its readers (if any) are not checked.
  The `HullPointLeavesTrack` / `StartTrackRun` helpers are guesses.
- **wrFreeRoam.c**: `.text` and every data section are split.
  `.data`, `.sdata`, `.rodata` and the `.sbss` layout match; `.bss` and `.rodata` are 4 bytes short of the split only because of trailing alignment.
  `FreeRoamMapBoundsArray` is a fabricated name for the 9x4 floats after the path table.
  The old `lbl_806579C8` is two statics: a `DVDFileInfo` and the six map `GXTexObj`s (`symbols.txt` updated).
- **wrSpatialSound.c**: every data section is split and defined here: `.data` and `.bss` match byte for byte.
  `.sdata` and `.sbss` are 4 bytes short only because of trailing alignment (`SoundVolumeCurveBase` is an int in an 8-byte slot, `NumSoundInstances` is listed as 8 bytes).
  `.sdata2` is longer than the split: check which constants the code makes that the original doesn't.
  `SoundDefaultVolumes` (`.sbss` 0x80691258) belongs to another TU and stays extern.
  `SoundInstance` field names (`maxDist`/`minDist`, `offsetX`) are guesses.
  The listeners are `Cameras`, the only caller passes it; `field13_0x70` and `field14_0x74` are used as a direction there.
- **wrParticleTypes.c** (rain, snow, tumbling particles, jetski sparkles, fireworks, splashes):
  `lbl_802DFB80` and `lbl_802DFBD0` are 0x88 bytes that nothing else uses, the second with a pointer to itself.
  `PSParticle.unk1C` is only set to 0x20, by `RespawnTumblingParticles`.
  `ParticleSystem` is flat in Ghidra, but `PSCreate` copies the descriptor with one struct copy, so `include/wr/particle.h` nests a `PSDescriptor` by hand.
  `wrParticleTypes.c` is a guessed name; its `.sdata2` has the same constants as wrParticle.c again from 0x80693B10, so the old split was two TUs.
- **wrPause.c** (the pause menu): every data section is split and matches the DOL (`.data` differs only in the unrelocated jump tables).
  The linker stripping its inlined helpers is not checked yet.
  `MovePauseSelection`, `UpdatePausePulse`, `PausePulseColor` and `RestoreButtonsAfterPause` are fabricated names of inlined helpers: the first explains an `extsh` and a frame, the second the `.sdata2` order, the third the frames, and the last is only a guess.
  The meaning of the entries comes from the menu they open, not from seeing the sprites, so check them in Dolphin.
  `lbl_80690A88` (0x18 bytes of `.sdata`: zeros, then `{0, 1, 2, 3}`) is referenced by nothing and is left out of the split, so its owner is unknown.
  `lbl_80691828` and `lbl_80691844` are not renamed; see the comments in the source.
- **wrAudioVisualizer.c** (the sound test visualizer, its FFT and the sound test cheat): `.rodata`, `.sdata` and `.sdata2` match the DOL (short only by trailing alignment).
  `AudioVisualizerGetTexel` and `AudioVisualizerSetTexel` are fabricated inline helpers: with them the frames of `UpdateBlurWaveform`, `UpdateSpectrum` and `Init` match, and the copy loops of the first two get the back-end unrolled shape.
  `Init` and three cases of `AudioVisualizerUpdate` share their copy loop through `AudioVisualizerCopyTextureToWork`, another fabricated inline, built on `GetTexel`; both functions still differ only in registers.
  The old `M_PI` symbol is an `.sdata` float with the truncated value `3.14159f`, used only here, now `Pi`.
  `ButtonDownBitfield` compares signed here (`cmpwi`), while wrPause declares it `u32`; the shared declaration needs checking.
  The owner of `SoundTestCheatEnabled` and `SoundTestCheatCharacter` is `soundstack.c`, by address and by who reads them.
- **wrTutorial.c** (the tutorial: its lesson menu, the demo movies and the checks of each lesson):
  `.sdata` has 0xC unreferenced zero bytes after `TutorialPraiseSprite` that our file doesn't emit, and `.sbss` ends 4 bytes short; `.data`, `.rodata` and `.sdata2` match.
  The 160 sprites in `.data` are split into 7 lists at their `{-1, -1}` terminators; one array with indices would compile the same, so the split is a guess.
  `SpriteDrawEntry` (now in `include/wr/sprite.h`) is shared with wrResult.c, which also calls `Setup2DUIRendering`, `SetTutorialTexObjs` and `DrawTexturedQuad`.
- **wrResult.c** (the result screens after a race: race, championship results and standings, stunt, multiplayer, new record, game over):
  The file name comes from the OSPanic strings of `ResultStateInit`.
  `.data`, `.bss`, `.sbss`, `.sdata` and `.sdata2` match the DOL, short only by trailing alignment; the `.data` tables are generated by `tools/gen_result_data.py`.
  The code addresses the whole `.data` from one pooled base, so the sub-tables (sprite lists, `ScreenPos` and `DigitPos` tables) are cut where the code indexes them; their names are still addresses.
  Most `lbl_` statics have no name yet: `lbl_80691CC0` is the screen whose Init ran (`ResultScreenType` is the requested one), `lbl_80691CCC` the announcer line, `lbl_80691CCD` "qualified for the next race", `lbl_80659D78[4][4]` the stunt scores shown while they count up, `lbl_80659DD8` the race points still to add, `lbl_80659DF8` the standings place by racer.
  Every text buffer is `char str[260]`, which only the stack frames show; it may be a `#define`d size.
- **wrBuoy.c** (buoys, breakables and course-out buoys: their physics, culling and drawing; the deformable objects that follow the waves; the buoy arrows and the rank indicator over the racer ahead):
  The file name comes from the OSPanic strings of `InitDeformableObjects`.
  `.rodata` (the built-in racing line tables, generated by `tools/gen_buoy_data.py`), `.data` (with the two embedded TPLs, extracted through `config.yml`) and `.sdata` match; they are in `splits.txt`.
  `.sdata2` matches except for the place of the unsigned int-to-float constant (see the `TODO` above `InitBuoyArrows`).
  `.bss` and `.sbss` are not in `splits.txt` yet: our `.bss` runs from `VisibleBuoyIndices` (0x805B11F0) to 0x80616BE4 with the original's offsets, and nothing in the code explains the 0x2404 bytes from there to wrCamera's `CameraControllers`.
  The per-player arrays at the start of `.bss` are `static` (statics come before globals, which gives the original order); their names are ours.
  `.sbss` probably also holds `UnusedReverseDirectionFlagMaybe` and `StuntModePrevTrickState`, which other TUs use.
  `IsPointCulledForPlayer_*`, `AreBothPointsCulledForPlayer` and `AreAllBoxCornersCulledForPlayer` now return `s16` (wrBuoy tests their results with `extsh.`); `Buoy.isLine`, `Breakable.ringCollectedMask` and `RaceContext.buoyCrossArmed` are now signed (`lha`, `extsb.`); Ghidra should get the same types.
- **wrReplay.c** (replay and course intro cameras, replay input, demo data):
  Its `.data` (0x80254870-0x8025AE90) is in splits.txt and matches; its `.sbss` globals from 0x80691180 are still `extern`.
