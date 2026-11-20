# TODO

## Splits

- **The old soundstack.c range is three files.**
  `soundstack.c` (`LoadSoundBanksToAram` .. `SetWeatherSoundParams`), `wrRaceSfx.c` (`InitRaceSoundGroups` .. `FreeDgnGroup`) and `wrAmbientSfx.c` (`StartRainSfxLoop` .. `FreeCourseSrmData`); the last two names are guesses.
  `wrRaceSfx.c` starts where the `.bss` pool base changes to 0x805A2F40.
  `SetWeatherSoundParams` could be on either side of that boundary by address, and it stays in `soundstack.c` by meaning: it writes the music selection table `lbl_806906EC`, which `LoadSoundStateStack` reads and no `wrRaceSfx.c` code touches.
  `wrAmbientSfx.c` starts where the `.sdata2` constants repeat, and it calls `StopSfxLoopGroup` with `bl` where `wrRaceSfx.c` inlines it.
  `AuxReverbStd` is `static` in wrSound.c but `wrAmbientSfx.c` uses it, so it has to become global before these TUs link.
  `SfxNumGroupNames` is `u32` in wrSound.c but `CreateDgnGroup` compares it signed, so the shared type needs checking.
  `LoadSoundStateStack` is still far off (549 wrong lines), and `UpdateRacerEngineAndImpactSfx` and `UpdateRaceSfxMaybe_8003b48c` are not written yet.
  `LoadSoundBanksToAram` is 2 lines off (one register, see the `TODO`).
  The introvoicesEng.dat table that it loads (`lbl_806912C0`, now `SndDataTable` in `include/wr/soundstack.h`) has a signed count, and wrOpening reads it.
- **The code before soundstack.c is three files**, split by their `.bss` pool bases: wrSound.c (0x80036AA0, base
  `AuxChorus`), wrSongBank.c (base `SongBank`) and wrSndArchive.c (0x80037C84, base `SndDataArchivePath`).
  The names are guesses. `LoadSoundBanksToAram` starts soundstack.c: it calls `FindSndFileOffset` and
  `SndDVDReadSync` with `bl` where wrSndArchive.c inlines them, its `.data` pool base is 0x8025B0A0, and `.sdata`,
  `.sbss` and `.sdata2` all split there too.
  TODO: wrSongBank.c starts somewhere from `PlaySfx` to `AllocUnusedSoundBuffers`; the split is at
  `AllocUnusedSoundBuffers` for now. Nothing in the data tells them apart.
- **`log10f.c`** (`log10f`, `tanf`) has no reference; its name is a guess and `log10f` is close but doesn't match yet (see the `TODO` in the file).
- **MetroTRK**: every unit is linked except `msghndlr`, where only `TRKStandardACK` is left: it is frame-only, 0x20 against 0x18 (see its `TODO` and "parameter types change the frame" in docs/matching/stack-frame.md).
  MetroTRK is built with `-proc 603e` (see docs/matching/headers-and-sdk.md).
  `dolphin_trk_glue.c` is linked: it is older than pikmin's and melee's, with no `gDBCommTable` and no buffers, and calls the `EXI2_*` stubs directly.
  Those stubs (0x80153570) are `dolphin/amcstubs/AmcExi2Stubs.c`, linked too; this build has no `AMC_IsStub`.
  `mem_TRK.c` and `__exception.s` live in the `.init` chunks.
- **Data splits.** Every library TU has its data ranges in `splits.txt` (proposed by `tools/propose_sdk_data_splits.py`, see docs/matching/tools.md), except `dolphin/base/PPCArch.c`, `dolphin/os/OSLink.c` and `dolphin/os/OSMutex.c`, which have none.
  These game TUs have no data ranges yet, which a TU needs before it can be linked: wrAnimal.c and wrNameEntry.c.
  Some TUs have only part of their data (wrMusic.c, wrBuoy.c without `.bss` and `.sbss`): see their entries below.
  wrNameEntry.c's `.data` is 0x802E5380-0x802E5560 (up to wrWeather's 32-aligned TPL), but it is not split yet: with it, EndOfChallengeScreenUpdate gets worse (710 to 729 wrong lines), since our literals come out in another order.
  The original has the `NameEntryUpdate: ...` messages and NameEntryUpdate's jump table before `DLPHNMOD` (PasswordEntryUpdate) and the challenge strings, and EndOfChallengeScreenUpdate's jump table last; NameEntryUpdate (written, right after NameEntryEnd in `.text` and in the source) uses the same two messages first, and MWCC merges equal literals.
  The other functions of the source are not in `.text` order yet (PrepareEndOfChallengeStrings, PasswordEntryDraw...): put them in order, then split.
  Its `.bss` isn't split either: NameEntryUpdate matches apart from its jump table labels, but the pool offsets of PasswordEntryUpdate and PrepareEndOfChallengeStrings are still off.
  wave.c has only its `.data`
 (0x80250460-0x80250888, matching): its `.bss` pool, `.sdata`, `.sbss` and `.sdata2` objects are still `extern`.
- **wrMain.c data.** All 23 functions are written, and 21 match; `main` and `WaveRaceHWInit` don't (see their `TODO`).
  Its `.data` (0x80173DA0-0x80250460) is in splits.txt and matches the DOL: four embedded TPLs extracted by dtk (`CourseCharaVideoMaskTexPalette`, `DiscErrorMsgTexPalette`, `OpeningTexPalette`, `FontTexPalette`, back to back, 0xDC260 bytes), then from 0x80250000 the file name strings, `MiscFileNames`, `IdentityMtx`, the state names, `main`'s jump table and the other strings.
  `IdentityMtx` is global (image.c, waveDraw.c, wrhudmap.c, wrReward.c and wrTutorial.c use it); its z row has a -1 translation, so the name is not accurate.
  Its `.bss` pool is 0x80345DE0 to 0x803463C8 and is already defined in `src/wrMain.c` in the original's order; its first 0x38 bytes (`lbl_80345DE0`) are used by no code in the TU.
  Its `.sbss`/`.sdata` globals (`GameStateInitFunc`, `XfbA`, `pRenderMode`, `lbl_8069065C`...) are still `extern`.
- **wrEffects.c** (jetski water effects, retire splash, fireworks): `UpdateJetSkiSprayParticles` is not written yet.
  `UpdateJetSkiWakes` waits for the `.rodata` pool: it reads `lbl_8016D698` as `lbl_8016D678 + 0x28`, so the pool's objects have to be `static` in the TU, and their extent (up to at least `0x8016D898`) comes from `UpdateJetSkiSprayParticles`.
  Its `.rodata` (from `0x8016D678`, pooled) is still `extern`: `UpdateJetSkiSprayParticles` reads more objects in it, and two `Vec[4][4]` local initializers sit at `0x8016D8A0` and `0x8016D960`.
  wrRainDroplets.c was split off at `0x8002EF00` (see its commit); both file names are guesses.
  wrEffects.c's `.data` (0x8025AEE0-0x8025AF30: `RetireSplashDistBehind`, `FireworkColors`, `FireworksSound`) is in splits.txt and matches.
  wrRainDroplets.c's `.data`
 (0x8025AE90-0x8025AEE0: `RainDropletIndTexMtx`, `RetireSplashThrowsDroplets`) is in splits.txt and matches; its other sections are not split.

- **The old wrAnimData.c range (0x8005D1C0-0x8007B15C) is eight TUs**, split where the `.sdata2` pool starts over: each group has its own `1.0f` and no function uses constants from two groups.
  wrRider.c (InitHullConstraintRestLengths .. LevelBasisPitchWhenSlow), wrAnimData.c (BuildUnusedAnimPoseStub .. BlendRiderPoseMaybe; the name is proven by `CopyAnimFromARAMToSRAM`'s panic string), wrRiderPose.c (ComputeRiderLeanPoseBlendMaybe .. BuildRegularPose), wrRiderAnim.c (ResetRiderPoseStateMaybe .. OnAnimFinishedMaybe), wrRiderPlayer.c, wrRiderCpu.c, wrRiderReward.c (the three rider state machines) and wrRiderStuntPose.c (BuildStandingPose .. BuildFlipSubPose).
  Every name but wrAnimData.c is a guess.
  The functions with no `.sdata2` at the edges were placed by meaning: BuildUnusedAnimPoseStub with the other pose builders in wrAnimData.c, BlendRiderPoseMaybe next to the anchor.
  The `.data` tables at 0x802BC9C0-0x802BCE70 (used by wrRider, wrRiderPose, wrRiderPlayer, wrRiderCpu and wrRiderStuntPose) are defined in wrRider.c, whose `.data` (0x802BC9C0-0x802BCFC8) is now in splits.txt and matches: UpdateRiderSwayAndLeanMaybe addresses them from the pool base 0x802BC9C0; the `.rodata` tables at 0x8016F720-0x8016FAA0 are used across the TUs out of function order, so they are globals of one TU too.
  `SavedJetSkiBasis` (0x805AFE48, 0x24 bytes padded to 0x28) is wrRider.c's only `.bss` object.
  wrAnimData.c's `.data` (0x802BCFC8-0x802BD378: its file name, the CopyAnimFromARAMToSRAM message and nine jump tables) is in splits.txt; our `.data` stops after the two strings, since all nine jump tables belong to the unwritten BuildHoldOnPose, BuildFallenPose and BlendRiderPoseMaybe.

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
  Its `.data` (0x802D67E0-0x802D7430, pooled from `CharacterStatBarValues`, up to wrPause's) is in splits.txt, which made 8 functions match, but ours doesn't match the DOL yet (0x54D of 0xC50 bytes).
  Missing: `CustomColorSwatchColors` (still `extern`), the literal `"Cloudy-Rainy"` and the 5-entry weather name table after it (`lbl_802D68B0`; the other names are in `.sdata`), the four `ChampionshipForecasts*` tables, and `"***** %s\n"` (no code references it: a stripped function's string?).
  Order: `MainMenuModeIconDescriptors` to `OptionsSubmenuDescriptors` come after MainMenuApplySubmenuSelection's jump table, so they can be defined just before MainMenuGameModeListDraw, their first user; `CourseIconX*` come after CourseSelectUpdate's jump table.
  Not solved: the literals of `CharMoviesPathArray` (`.rodata`, 6th object of `wrMainMenuData.h`) sit after `OptionsSubmenuDescriptors`, near CharacterSelectUpdate, its only user; as a function-local `static const` there the table moves to the end of `.rodata`.
  `CourseVariantUnlocked` is compared with `cmpwi` after `lbz`,
 so it is plain `char` here (declared `u8` in wrResult.c and wrSaveData.c).
- **wrAnimal.c** is one TU (`find_tu_boundaries.py` finds no boundary inside it); 62 of 63 functions are written (not `UpdateTutDolphinAnimal`), and 45 match.
  Its `.data` strings are reached from the pool base `lbl_8025FD60` (`addis; subi`), so VerifyQuickViewScene waits for `.data`.
  Its `.bss` from `0x805A4E70` holds `Animals`, `AnimalOBBs`, `AnimalPrisms` (128 entries, the limit in RegisterAnimalPrisms), then `lbl_805ADB08` (80 `FileContents`, one per animal type, filled by InitAndLoadAnimals), `lbl_805ADD88` (80 `DVDFileInfo` copies of the Animals.all file info), `AnimalsAllEntryTable` and `AnimalQvStructArray`.
  `AnimalTypes`, `ScenePointer`, `ObjectPointer` and its other `.sbss` globals are still `extern`.
- **wrStatus.c** (the race HUD) is one TU (`find_tu_boundaries.py` and `score_tu_boundaries.py` find no boundary inside it); all 47 functions are written, and 24 match.
  `DrawChampionshipRaceEndClassificationHUD` is 24 lines off, registers only (see its `TODO`).
  `DrawRaceHUD` is frame-only (0x18 bytes short), and `DrawTimeAttackRaceHUD` and `DrawChampionshipRaceHUD` are 3 lines off each, for the same reused load (see their `TODO`).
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
- **`OnMusicStreamStatusFetched` (0x8003E260)** has a dead `0 > x` comparison and spills `result` to a
  0x18 stack frame. Closest attempt: a local `MusicStreamStatus st; st.word = result; Music.audioStatus = st;`
  and a dead `if (st.word < 0) {}`, but the dead compare, its registers and the stack slot still differ (see wrMusic.c).
- `tools/rewrite_search.py` searches the source-level fixes of `docs/matching/` (see docs/matching/tools.md); add a rewrite kind to it when a new note describes a source change that could be tried mechanically.
  Not covered yet: register-only differences (the remaining near-misses, like `RegisterAnimalPrisms` and `DrawHeadIconGridHUD`, are all of that kind), a pointer local for an array element, inlined helpers that don't exist yet, and loop shapes.
  Two fixes found by hand on top of its leads could be kinds: the order of the steps of a `for` (`dst++, src++, j++`), and `x * (1.0f / n)` as `x / n.0f` (both in docs/matching/loops.md and in UpdateBreakables).
  `tools/rewrite_batch.py` runs it over every near miss; rerun it after other work, since a fix to a shared callee can open new leads.

## Decomp
- **`MTHPMain.c` THP prototypes**: it still declares the `THP*` functions itself, because its `MTHPDecodeDesc` has the same layout as `thp.h`'s fabricated `THPVideoDesc` but a different name.
  One struct should replace both, with the real field names.

- **waveBG.c** (the water behind the menus and the title screen: a 128x96 ripple grid): all 31 functions are written and 8 match; the TU stays `NonMatching`.
  Its `.data` (0x80250888-0x80250AC8) matches byte for byte (`check_unit_data.py`).
  The three tables after it, `LoadingScreenTplPerCourse`, `lbl_80251E78` and `lbl_80253F48` (0x80250AC8-0x80253FE8), are used only by WaveBGInit, so they are probably the rest of its `.data`, but they are still `extern` and in no split.
  WaveBGInit addresses them directly (`lis` each) although it has a pool base for `lbl_80250888`; defined as globals in waveBG.c they come out the same, so that doesn't rule waveBG.c out.
  `WaveBGInit` is close (35 wrong lines: frame offsets and one register swap); `WaveBGDrawVariantB` is at 114 and `WaveBGDrawVariantA` at 476, both in the mesh loop.
  On the loading screens (demo, race, replay, opening, reward and tutorial), `WaveBGInit` sets `lbl_806910D0` to `lbl_806910E8` from a `WaveBGLoadScreenParams` per course and weather (`lbl_80251E78[10][21]`, or `lbl_80253F48` for the championship win screens and state 14); its field names are deductions from how the values are used.
  `lbl_80399140` (0x2C bytes) was a `GXTexObj` and a `Vec`: they are now `WaveBGDropTexObj` and `WaveBGLightDir` in the source, `symbols.txt` and Ghidra.
  The `.bss` objects are `static` because the original reaches them from one pooled base, but `splits.txt` has no `.bss` range for this TU yet.
  The vertex and TEV logic of the large `Draw*` functions has not been checked line by line, and their names and the new array names are guesses.

- **waveDraw.c** (was waveUnk_8001D2E0.c; the water surface rendering and the jetski reflection drawn on it): 27 of 28 functions written, 14 match, and the TU stays `NonMatching`.
  Its `.bss` is one pool based at `CurWaterGradient` (0x80399780 to 0x8039E260), and MWCC lays `.bss` out in order of first use, so the pool can only be laid out once the earlier InitWaterRendering matches (DrawJetSkiShadow and SetupJetSkiShadowDraw use no `.bss`); UpdateWaterTexGenMatrices and the radial gradient functions wait on it.
  The pool has unnamed objects: a `GXTexObj`-sized gap after WorldToCourseMapTexMtx, 0x60 bytes after ScreenCopyTexObj, 0xC after WorldXZToWavePatchUVTexMtx, and the radial gradient `GXTexObj` at 0x8039E230 (`CurWaterGradient + 0x4AB0`).
  Its `.data` (0x80253FE8-0x80254870) is in splits.txt and matches: `JetSkiShadowIndTexMtxPerCourse`, `CourseBounds` (10 entries; dtk had folded 0x690 unreferenced bytes of `0xFBFBE980` into it, now `lbl_80254178`), the 16-float `lbl_80254808` (the refraction's wobble per row), and 10 unreferenced floats (`lbl_80254848`).
  Not written yet: `SetupWaterSurfaceDraw`.
  `WavePatch_ComputeRefractionTexCoordsAndTangents` is written, 100 wrong lines: the setup before its loops is scheduled differently, and its frame needs `PAD_STACK(0x20)`; its loops match.
  `DrawJetSkiShadow` (0x8001D2E0) is written, 50 wrong lines: registers and the stack slots of int-to-float temps, with 0x18 bytes of unknown locals (`u8 _[0x18]`).
  It can't move to wrjetskishadow.c, whose `.text` starts at 0x80103A74: it sits between waveBG.c's end and SetupJetSkiShadowDraw, which matches here.
  `InitWaterRendering` is written but differs everywhere it reaches the pool (185 wrong lines); it fills `ProjectedOverlayTexObj` (+0x4864), `WorldToCourseMapTexMtx` (+0x4884, projected along `SunDirection` here), `lbl_8039E034` (+0x48B4), `EnvMapTexObj`, `ScreenCopyTexObj` (+0x48F4), `WaterReflectionTexObj` (+0x4914, fabricated name) and the two IA8 textures `lbl_8039E0B4` (+0x4934), so the pool from 0x4864 to 0x4974 is known.
  The two radial gradient functions have the right structure and differ only by the pooled base: they reach `WaterGradientDistTable` (`CurWaterGradient + 0x660`, 65x65 floats that InitWaterRendering fills) and `WaterGradientTexObj` (`+ 0x4AB0`) from it; both names are fabricated, and `lbl_803997A0` in symbols.txt (0x4844 bytes) covers the save buffer and the table together.
  `WavePatch_ComputeWaterReflectionTexCoords` (261 wrong lines) has the original's operations, but saves only f14 to f22 where the original saves f14 to f31.
  `WavePatch.tex0Cur`/`tex1Cur`/`texBuf` are `f32*` now (the reflection writes them with `stfs`): change them in Ghidra too.
  Its `.bss` starts at `CurWaterGradient` (0x80399780) and reaches at least past `WorldYToHeightRampTexMtx_Bias5` (0x8039E1C4): the original reaches `HeightRampTexObj` and `WaterHeightmapTexObj` from that pooled base, so they are defined in this TU, and `InitWaterHeightmapTextures` only differs by their offset from the base until the `.bss` is laid out.

- **wrMemCard.c** (the memory card: save file buffers, the cipher for passwords and the memory card screens): all 38 functions are decompiled.
  `MemCardUpdate` matches except for one block that the original lays out like a loop; see the `TODO` above the function.
  28 of 38 functions match.
  `CreateCardSaveFile` differs only in its frame.
  `ComputeSaveChecksum` has an unused `numBits` local: the three functions that inline it need its slot.
  Nonmatching by registers or scheduling: `DrawMemCardMessageBox`, `DrawSaveSlotSelect`, `DrawSaveSlotPanel`, `DrawSaveMenuScreen`, `SaveConfirmPopupDraw`, `DrawTexturedPanelWithOverlayMaybe_800d5574`, `MemCardDraw` and `VerifyAndRepairCardSaveFile`.
  `lbl_80656768` (0x3C, the size of a `DVDFileInfo`) in `.bss` is still unreferenced.

- **wrjetski.c** (the jet skis: input, hull physics, tricks, race setup): all 21 functions are written and 11 match (`ReseedHullIfMisoriented` has two loads scheduled one place off, which `score_unit.py` used to miss); the TU stays `NonMatching`.
  Wrong-line counts below ignore symbol names.
  `ResetJetSki` (2) and `GetJetSkiStartMatrix` (5): a few loads and registers.
  `UpdateJetSkiPhysicsParamsAndTricks` (2): one extra register copy before the ternary that sets `c`; it still has 4 unexplained bytes above `roll` and a pointer to `roll[2]` to keep it on the stack (the natural source is unknown).
  `PlayerControlJetSki` (11): float registers around the clamp after the left-trigger branch.
  `UpdateJetSkiAfterMove` (61): frame 8 too big and float registers; `fell` is stored to the stack in the original but never reloaded.
  `IntegrateHullPointsAndConstraints` (107), `RecomputeJetSkiBasisFromHullPoints` (140) and `ApplyForcesAndStepJetSkiPhysics` (224, with two unexplained pads): float register rotation, and an `fmr` copy around the `sqrtf` after a zero check (not solved, see `docs/matching/regalloc-case-log.md`).
  `CollideRacersWithEachOther` (108): only float registers differ.
  The `.rodata` tables (0x80171788 to 0x80172348, generated by `tools/gen_jetski_data.py` into `src/wrjetskiData.h`), `.data` (0x802D5E90 to 0x802D5FE0) and `.bss` (0x80620278 to 0x80629028) are in `splits.txt` and match; `.sdata`, `.sbss` and `.sdata2` are not split.
  The `.rodata` tables that other TUs read (`TipOverMinUpY`... `lbl_80171E48`) are separate globals, from the offsets those TUs fold into their relocations.
  The `.data` impact thresholds are read by wrRiderPlayer and wrRiderCpu too, but by address they can only be wrBreakable.c's or wrjetski.c's, and wrjetski reads the first one.

  The two `[3][6][8]` tables at the start of the `.rodata` are a guess from their repeating rows; only `DefaultImpactThresholds[0]` is confirmed by code so far, and `ImpactAnimThresholds` is a placeholder name.
  The prototypes of other TUs' functions at the top of the file should move to those TUs' headers.
  `lbl_802BCD20` is read as `u16[8][21]` here (`lhz`, `mulli 0x2a`), but wrJetSkiCpu.c declares it `const s32[][42]`: check that one.
- **wrjetskidraw.c** (drawing the jetskis and riders in every lod, and loading and freeing their models and the jsrtplus.bin colors): 55 of 55 functions written, 29 match; the TU stays `NonMatching`.
  The furthest off: UpdateJetSkiLodsAndViewMatrices (208, `hidden` is in a stack slot in the original), UpdateMenuJetSki (187, its 3x3 copy loops are not unrolled in the original), CopyJsrgeousToARAM (94), LerpAnimFrame (87, float registers).
  11 draw functions are 1 line off for the start of their sub-mesh loop (see `docs/matching/loops.md`), and nothing else.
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
  Nonmatching: `ParseJsrtplusHeader` (22 wrong lines, the load index and a signed compare), `ReadJetSkiSkinARAM` (registers, and a 0x50-byte `PAD_STACK`), `DrawJetSkisAllWindows` (2, a reload of `DrawJetSkiCharIdx`) and `FreePlayer1RiderModel` (3, scheduling of a zero).
- **wrJetSkiCpu.c** (the CPU racers: target node on the racing line, aim point, stick and buttons, rubber band speed factor): 17 of 26 functions match; the TU stays `NonMatching`.
  The file name is a guess.
  `.rodata`, `.data`, `.sdata2`, `.bss` and `.sbss` match the DOL (short only by trailing alignment); the tables are generated by `tools/gen_jetskicpu_data.py`.
  wrReward's announcer timings `lbl_8016E870` sit in the middle of this file's `.rodata` pool, so they are defined here.
  TODO: find out what `lbl_8016E870` really is and name it in both files.
  "Announcer timings" (seconds per course, `[10][9]`) is a deduction from wrReward's `QueueVoiceSfx` calls: check it in Dolphin.
  Also find out why it lives in wrJetSkiCpu's data: a non-`static` `const` here or a header included here give the same bytes.
  Close: `CpuUpdatePostFinishThrottle` (1 wrong line, a `li` that the original turns into a copy, see `docs/matching/register-allocation.md`) and `CpuUpdateNodeLineDistancesAndDirections` (4).
  The rest are drafts with the right structure; the furthest are `CpuComputeAimPoint` (194 wrong lines), `CpuComputeSteeringInput` (131), `GetCpuRubberBandSpeedFactor` (99), `CheckCpuLookaheadOutsideCorridorMaybe` (91) and `DistPointToLine2D` (70).
  `CheckPointOrientation` and `ComputeSegment2DDirAndLength` are inlined in `CpuComputeAimPoint` (its 0x128 frame and the `li 1`/`li -1` flags), while `CpuAdjustAimToAvoidPlayer` stays a `bl`: a `lenSq` local is what puts it over the inline gate, which is a guess.
  `CpuAdjustAimToAvoidPlayer` computes `dz` from x and `CpuUpdateTargetNode`'s hull point loop never runs: both look like bugs in the original.
  The rubber band tables are read at `[row][profile + 1]`, so column 0 is never read by a CPU racer.
  `lbl_80691358`, `lbl_8069135C`, `lbl_8016E83C`, `lbl_8016E848` and the `CpuRacerState` fields `unk50`, `field22_0x4f` and `field36_0x5d`..`field38_0x5f` are not renamed; see the comments in the source.
  `include/wr/cpuracerstate.h`, `jetski.h` (`inputEnabledMaybe` is `s16`, `throtte` is `u16`) and `buoy.h` (`type` and `noCollisionMaybe` are `s16`) have the widths the asm loads, and Ghidra has them too.
- **wrGuiDrawText.c** (bitmap fonts: font setup, string to glyph conversion, text drawing): 16 of 20 functions match, plus `DrawTextScaledCentered` frame-only; the TU stays `NonMatching`.
  The name is proven by the `__FILE__` string of `UnpackTexPalette_wrGuiDrawText`.
  `.data`, `.bss`, `.sdata`, `.sbss` and `.sdata2` match the DOL, short only by trailing alignment; the glyph tables are generated by `tools/gen_guidrawtext_data.py`.
  The `StringToGlyphs_Enc` functions match with a `volatile char* str`, which is a guess (the reload of `*str` before the store needs it, or a cast).
  `DrawTextScaledRightAligned`, `DrawTextRightAligned` and `DrawTextCenteredX` have rotated registers around the inlined `GetGlyphStringWidth`; the source has a `TODO` on each.
  The fonts are declared as `Fonts[10]`, but `SetFont` is a switch, so they may have been ten separate statics; the bytes are the same.
  `TextUseCustomTevMaybe` is only set by wrResult: `DrawChampionshipResultsScreen` and `DrawNewRecordScreen` set it around text drawn after their own TEV setup (a second stage that multiplies the alpha by `TEVREG0`), so the text fades with the screen.
- **wrSound.c** (MusyX setup, the volume tables, the race music, pausing, starting sfx): 15 of 17 functions match; the TU stays `NonMatching`.
  The file name is a guess.
  `.data`, `.bss` and `.sdata2` match the DOL; `.sdata` and `.sbss` are short only by trailing alignment.
  `InitSound` differs in registers and `LoadSoundVolumeTables` in registers and frame; the source has a `TODO` on each.
  `UpdateAudio` has an unexplained `PAD_STACK(0x10)`, and compares and stores a local `track` that is never set (see `../docs/maybe bugs.md`).
  `lbl_8025AFA8` (0xF8 bytes, what `MusicFileDefaultVolumes` points to) doesn't look like volumes: find out what it is.
  The 4th entry of `OutputModes` (0, mono) is in the DOL; nothing seen indexes it.
  `RainDgnGroup` and the other `.data` objects are defined after `InitSound`, so that `InitSound`'s string literal comes before them; a header would declare `RainDgnGroup`.
- **wrSongBank.c** is linked (`Matching`). `LoadSongBank` has an unexplained `PAD_STACK(0x40)`.
  No `.stk` state in `SoundStateTable` has a song bank, so `LoadSongBank` is never called; the names of the `SongBankState` fields are deductions.
- **wrSndArchive.c** (reads files from sound/snddata.obj by name): 5 of 7 functions match; the TU stays `NonMatching`.
  The file name is a guess.
  `LoadSndFile` and `LoadSndFileAsync` inline `FindSndFileOffset`, but the original has no `size != NULL` checks there and still keeps `size` on the stack (see the `TODO`).
  GC/1.0, 1.1, 1.1p1 and 1.2.5 all keep the checks; `-inline deferred` drops them but breaks `OpenSndDataArchive`.
  `FindSndFileOffset` has an unexplained `PAD_STACK(8)`.
- **image.c** (2D sprites: loading TPLs from the disc or from the HudData file, and drawing them as screen quads, plain, tinted, scaled, duotone or on the menu's water): 26 of 27 functions match; the TU stays `NonMatching`.
  The name is proven by the `__FILE__` string of `UnpackTexPalette_image`.
  `.data`, `.bss`, `.sdata` and `.sdata2` match the DOL, short only by trailing alignment.
  `.sbss` is 0x1C bytes short: nothing references the words between `Menu2DYOffset` and `HudDataFile`, so we don't know what they are.
  `LoadMenuSprite` (92 wrong lines) has another loop guard and register use in its HudData loop; the source has a `TODO`.
  The OnWater draws have an unexplained 4-byte local after their `GXTexObj` (`u8 _[4]`).
  The OSPanic line numbers (121, 168, 210, 337, 369, 424) don't follow the order of the functions: `InitHudData` (210) comes near the end of `.text`.
- **wrCourse.c** (loads the course scenes from the .env file, sorts them into a cell grid and into draw passes, draws them and their sprites): 3 of 7 functions match; the TU stays `NonMatching`.
  The name is proven by the `__FILE__` string, and `.data`, `.bss`, `.sdata` and `.sdata2` match the DOL byte for byte, ignoring the pointers.
  `.data` starts at 0x802C99C0, because the pool base of `InitCourseNST` and `SpriteInit` is there, so the tables of course names, movies and file names belong here.
  `InitCourseNST`, `DrawCourseGeometry`, `SpriteInit` and `DrawSprites` have the right structure and differ almost only in registers; run `tools/func_shape.py` on them.
  Unexplained frame space: `InitCourseNST` (`PAD_STACK(0x40)`), `SpriteInit` (`PAD_STACK(4)`), `DrawSprites` (`u8 _[0x18]`, `PAD_STACK(0x18)`).
  `lbl_806916BC` is 4 bytes of `.sbss` that nothing uses, so its definition is fabricated.
  `GET_MATERIAL_PASS` is a macro and not an inline, because the asm keeps `pass` from the previous iteration when a material's kind is neither 0 nor 1.
- **wrCourseCull.c** (which cells of the 32x32 grid each player sees, and the point queries the rest of the game uses): 10 of 13 functions match; the TU stays `NonMatching`.
  The file name is a guess.
  The boundary comes from `.sdata2`: `0.0f`, `16.0f`, `2048.0f`, `32768.0f`, `1.0f` and the int-to-float double all come a second time from 0x80693608, and the pool base of `.data` moves to `CullCellOffsets`.
  `UpdateCourseCulling_80090044`, `IsCullCellInFrustum` and `IsLineOccludedByCullWalls` differ in registers; the source has a `TODO` on each.
  `IsCullCellInFrustum` (`PAD_STACK(0x30)`) and `IsPointCulledForPlayer_XYZ` (`PAD_STACK(8)`) have unexplained frame space.
  `.data`, `.bss` and `.sdata2` match the DOL, ignoring the pointers; `.data` and `.sbss` are 4 bytes short only because of trailing alignment.
  `src/wrCourseCullData.h` is generated from the DOL, and its objects keep their `lbl_` names because only their course says what they are.
  `ATTRIBUTE_ALIGN(4)` on `CullGrid`s and cell lists is what gets the layout right; the original's real types may explain it instead.
  `AspectRatio` in symbols.txt is only the literal `1.33333f`: nothing outside `UpdateCourseCulling_80090044` reads it.
- **binView.c** (loads a scene, GX state of its materials): 5 of 12 functions match, ignoring symbol names; the TU stays `NonMatching`.
  Run `tools/func_shape.py` on the rest, the source has a `TODO` on each.
  Almost all of what is left is registers, and the frames line up.
  Close: `PrepareSceneObjectsMaybe` (3, see `docs/matching/register-allocation.md`) and `GetSizeOfSetupDLListP` (3).
  Least done: `SetAnimatedMaterialTextures` (67 wrong lines), `loadBinScene` (55) and `BinViewMakeObjSetupDL` (51).
  `SetFogTypeOnly` moved here from `quickView.c`, because `SetMaterialRenderState` inlines it.
  `PAD_STACK` in `loadBinScene`, `SetMaterialRenderState`, `SetMaterialTevStages` and `GetFrustumPlanes` is unexplained.
  The two bodies of `SetMaterialTevStages` reuse `numLayers` and `tex` for different things; that is what gets closest, not proof.
  `.sdata2` has `0.5f` and `0.0f` swapped at its start, and nothing in the code explains the original's order yet.
  `lbl_80691338` is only written, and `lbl_80691334` is set by wrCourse and changes how setup display lists are baked; neither is named.
  The `QV_MODE_*` names are deductions and `QvLoadMode` values 0 and 6 aren't seen in these files.
  The owner of `CurTexPalette` is `quickView.c`, by the alignment gap before `QvLoadMode`; it isn't defined there yet.
- **editMesh.c** (relocates and draws mesh objects, bakes their setup display lists): 5 of 9 functions match; the TU stays `NonMatching`.
  The file name is a guess.
  The boundary comes from a gap in `.data` before the `EditMeshInit` string, which is 8-aligned, and it also explains why the Draw functions call the small `SetMaterialTextures` through `bl`.
  Whether `lbl_80691338` belongs here is unknown: its `.sbss` could be split at 0x80691338, and for now `binView.c` defines it.
- **wrSetCourse.c** (course layout from the .env file, course-out buoys and their grid, area checks): 24 of 30 functions match, ignoring symbol names; the TU stays `NonMatching`.
  Close: `InitRaceLayoutFromEnvFile` and `InitJumpQv` differ by registers in a few lines.
  `InitJumpQv` skips `r3` and `r5` for the file pointer and the offsets, as if two more values were live; spellings with a `FileContents*` local or direct reads were not closer.
  Mostly registers, with the right structure: `InitBuoys_800c0688`, `AddCourseOutBuoys_ByDifficulty` and `LoadStuntLayoutFromBlock` (also 0x20 bytes of frame short, which an inlined helper for its buoy loop doesn't explain).
  Least done: `LoadRaceBuoysFromBlock` (lap 1 is written differently from laps 2 and 3 in the original, and ours are one template).
  `#pragma auto_inline off` is a deduction: it matches the `bl`s in `FreeJumps` and `LoadStuntLayoutFromBlock`, but nothing else shows that it existed.
  `.sdata2` and the `.data` lists match the DOL; `.data` still needs the pointer tables checked at link time.
  `lbl_802E21A0` is one stray terminator before a list, unreferenced in the original; our table points at `lbl_802E21A0 + 1` to keep it (fabricated).
  `lbl_80171770` and the jump/OBB tables at 0x8033C1CC stay `extern`: their addresses are outside this TU's data.
  The four OBBs after the jump table (`lbl_8033C3B8` to `lbl_8033C478`) are separate objects, not one array: the original builds each address on its own.
  `Buoy.field27_0xd2` is now `short` in Ghidra (the original stores it with `li r0, -1`), and `include/wr/buoy.h` has it by hand until the next export.
  `wrGhost.c` declares `AdvanceQvTexAnim` with an `s32` second parameter, here it is `s16`; check which is right.
- **wrWater.c** (water level per lap, hull buoyancy): 3 of 4 functions match, ignoring symbol names (`.bss` isn't split yet).
  `ApplyHullBuoyancy`: float registers and the loop preheader order differ, and the fade check's `bge; b` only comes out with a `k = k;` in an empty branch, which is not committed.
  3 minutes of permuter gave no usable idea.
  It has `PAD_STACK(4)`, which lines up every stack slot.
  `.data` and `.sdata` match.
  `0.045f - 0.01f` is a guess at where 0.035000004f comes from; the meanings of `lbl_80690AC0`..`AD8` are deductions.
  `lbl_8016B1D4` (params per course and weather) is only used here, but its `.rodata` address is before wrPause's, so it stays extern.
- **wrCamera.c** (race camera): 10 of 12 functions are at 100%; the TU stays `NonMatching`.
  `UpdateCameraInputAndTargets` (97.9%): the `CamYFollowCurves` lookup comes out with an `lfsu` where the original has `lfs` and a later `addi`, and the prologue is scheduled differently.
  `GetFallenCamBehindDirMaybe` (93.7%): the frame matches, but the original keeps `out` in r31 and ours keeps it in r29, which moves every register after it; the inlined `FallenCamDirFromBuoy` is fabricated.
  6 minutes of permuter (675 to 485) gave only dead statements and one logic change, and `Vec2` or float locals in the helper were worse.
  Frames with unknown padding: `UpdateCameraImpactWobble`, `UpdateCameraInputAndTargets`, `UpdateCameraFollowJetSki`, `UpdateRacerCatchingUpWarning`.
  Who writes `Camera.unk148` is unknown: nothing found so far, so the `CamSettle*` branch may be dead code.
- **mathUnk_80099F88.c** (sin table, acos, atan2, rand, matrix builders): `acos`, `atan2`, `roundToInt` and the three
  rand functions match. `InitSinTable` matches now; `MakeTRMtx`,
  `BuildAxisAngleRotationMtx`, `MTXLookAt2` and `Camera_MTXPerspectiveOffset` don't (see the TODOs in the source).
  All its data is split and matches: `ARCCOS_TABLE` (`.data`, generated into `src/mathUnk_80099F88Data.h` by `tools/gen_math_data.py`), `SinTable` (`.bss`), `randNext` (`.sdata`) and the `.sdata2` constants.
  mathUnk_8009AA40.c has no data.

- **wrSoundQueue.c** is linked (`Matching`).
- **quickView.c** is linked (`Matching`). `FallbackTexObjMaybe` had to be `static` to come before `lbl_805A4448` in `.bss`.
  `lbl_805A4448` (0xF8 bytes) is passed to `BinViewInitDynamic`, which ignores it.
- **wrLoader.c** is linked (`Matching`). Only `LoaderAddFile` and `LoaderIsQueueEmpty` are left; the
  loader thread (`LoaderInit`, `LoaderUpdate`, `LoaderDoneCallBack`) was stripped, so `LoaderThread` is
  never set and `LoaderAddFile` would always panic. The 0x5360 bytes before the queue (`lbl_80661440`)
  are probably the thread and its stack. The `align:32` on wrhudmap's `lbl_8033F5E0` is inferred from
  the padding.
- **wrReset.c** is linked (`Matching`). `SmthDvdCheckDiskFailed` is set only by `QuitRaceToMenu`, when `DVDCheckDisk()` passes, so the name is backwards.
  `main` clears it once per game state change and wrMemCard polls it, so it is probably a "quit to menu requested" flag; not renamed yet.
  It is only set in game states 5, 8 and 9, so the check in `MemCardUpdate` may never fire: check which states run that function.
- **wrGhost.c** (time attack ghost): all functions are at 100% except `UpdateGhostAnimal` (99.6%) and `DrawAnimalModel` (92.8%).
  `UpdateGhostAnimal` only differs in the callee-saved registers of a few pointers (`forward.x`/`forward.z`, `up`, `stuntState`) and in the unknown padding `_[0x4C]`: the original's `Mtx rot` sits at 0x24, ours is 8-aligned at 0x28.
  `DrawAnimalModel`: the original computes `numMtxs / 10` twice from one `mulhw` and loads the scene pointer twice; its batch loop keeps `count` in two registers.
  The TU is `NonMatching` until those two functions match.
- **wrBreakable.c** is linked (`Matching`). `ApplyImpactVelocityToFragmentsMaybe` has an unexplained `PAD_STACK(0x10)`.
  Some point arrays are longer than any definition uses (tfence, wallbrN, Icewall3, breaktable), probably points of removed types.
  `BreakableDefinition` fields 0x0-0x16 are unknown.
- **wrIntroMovie.c** is linked (`Matching`). `lbl_80691A08` is cleared by `IntroMovieInit` and never
  read.
- **THPDraw.c** is linked (`Matching`). It is the SDK's THP player sample, modified by NST (see the comment at the top of the file).
- **Stack padding added for the frame size.** Unknown padding is `PAD_STACK(n)`, or `u8 _[n];` where
  its position matters (include/placeholder.h; grep `PAD_STACK\|u8 _\[`): `DrawPtclObj`,
  `CheckResetRequest`, `QuitRaceToMenu`. Plausible leftover locals are named and commented
  `// unused, needed for the stack frame size`: `QvInitDynamicNODVDLOAD` (2). That's
  common enough that it may be something else (a macro, an inline, a compiler setting). Revisit when
  we know more.
- **wrRumble.c** is linked (`Matching`).
- **wrhudmap.c**: all functions and data written; everything matches except register allocation in
  `DrawMiniMap`'s arrow position math (f1/f3/f5/f6 temporaries). Its frame needs two float locals
  (`centerX`/`centerZ` are a guess). About 35 minutes of permuter got 5700 to 3590, with noise only
  (temps, `inline_fn`s, comma expressions). `lbl_80691E40` (map y offset, set by wrStatus) not renamed.
- **wrPad.c** is linked (`Matching`).
  `PadStatus` and the `Button*Bitfield` arrays are at the start of `.bss`, outside wrPad's range: maybe common `.bss`, owner unknown.
  `PlayerPadIdxMaybe[n]` is always set to `n`, so its purpose is unclear.
- **wrjetskishadow.c**: `InitJetSkiShadow` and `FreeJetSkiShadow` match, and the data layout matches.
  `RenderP1JetSkiShadowTexture` differs only in three registers of its last draw loop (see the TODO there).
  It is not a shadow: it renders P1's jetski into the reflection texture.
  Every object in its `.bss`/`.sbss` must be global for the layout to match, even ones only this file uses.
  `lbl_80691DD8` (a `GXColor`, the copy clear color set by wrWeather) lives here although this file never uses it.
- **wrTransition.c** is linked (`Matching`). `ScreenTransition1_GradientWipe` and `ScreenTransition2_ConvergingImages` each have an unexplained `PAD_STACK(4)`.
  Every `.sbss` object must be global, declared in reverse address order, like wrjetskishadow.
  The TPL has one texture, but ConvergingImages loads `WaveMaskTexObj[0..3]`, reading past it into wrjetskidraw's `.bss`: probably a leftover transition.
- **wrSaveData.c** is linked (`Matching`).
  The record tables are `[course][rank]` arrays (`TimeRecord x[10][3]`): with `[i * 3 + j]` indexing MWCC does not strength-reduce them into pointer steps.
  `ResetGameDataToDefaults` has an unexplained `PAD_STACK(0x10)`.
  `TimeRecord` and the save buffer offsets are unverified guesses at the layout.
- **wrMusic.c** (background music streamed from disc through the AI stream): 23 of 25 functions match.
  The state is one `.bss` blob (`MusicStream`, symbol `FileIdxToDvdEntry` in symbols.txt) that only this TU touches.
  `OnMusicStreamStatusFetched` and `PlayMusicStream` (registers) do not match yet (see the TODOs in the source).
  For `PlayMusicStream`, declaration order, the type of `fileIdx` and the order of the `flags` statements change nothing, and 6 minutes of permuter gave only noise that moves or repeats stores.
  `FadeOutMusic` matches with a bare `Music.state;` statement: the original has a dead volatile load, and this is the only spelling tried that gives it (`int state = Music.state;` does not), so it may be a stripped debug macro.
  `UpdateMusicFadeOutAndStop`, `UpdateMusicStream` and `ShutdownMusicStreamBlocking` have a `PAD_STACK(8)`: all three inline `OnMusicStreamCancelled(0, NULL)`.
  A named `s32` local passed as the result argument gave the same frame, so the cause is probably in that inline.
  Data is not split to `.data`/`.sdata` completely: `MusicFileDefaultVolumes` (a pointer in `.sdata`) belongs to the sound code before it.
- **wrStream.c** (disc streaming through a MusyX stereo stream, ADPCM or PCM): 15 of 16 functions match.
  `StreamOpen` matches with an `s32 volume` parameter, `volume = (u8)volume;` and a `size` local for the second `memset`: these are the plainest spellings found, not proven (a `u8` local for the volume also matches).
  `SetStreamVolume` only matches with an `s32` parameter: with `u8` MWCC folds `volume < 0` away.
  `AdpDecodeStereo` (122 lines): the logic is right, the original frame is 0x38 bytes bigger and it advances `outL`/`outR` on every sample.
  The two `AdpDecodeNibble` calls are a `static` helper: it is the only way `AdpClampSample` stays a `bl` (the calls come out of an expansion, pass 1, and `AdpClampSample` is over that budget).
  Its only data is `StreamState` (`.sbss` 0x80691308-0x80691310, a `static` pointer padded to 8), now in splits.txt.

  `StreamPcmReadCallback` re-reads a looping PCM file with `StreamAdpReadCallback`, probably a copy-paste bug in the original.
- **Dolphin SDK**: every SDK object in `configure.py` matches and is linked (see SDK sources in `docs/matching/headers-and-sdk.md`).
  dvd, vi, pad and most of card come from pikmin's GPIE01_00 versions, which are the same OS build as the game.
  EXIBios.c and SIBios.c come from pikmin too, except `EXIGetID`: pikmin has no body for it at this OS build, so it is written from the asm.
  THPDec.c comes from melee, adapted: the game has `THPDecompress512x448` and its own row decoder where melee has a generic `NxN` one, and `THPInit` keeps melee's struct overlay.
  Runtime and MSL_C are linked, except `log10f.c` (see Splits); the TRK units that are not linked are listed there too.
  MusyX: seq_api, snd_synthapi, synthvoice, synth_ac, hw_volconv, snd_init, snd_midictrl, hw_dolphin, hw_memory, creverb_fx, creverb, chorus_fx, snd_math, snd_service, hardware and hw_aramdma are linked; s_data, stream and seq have sources but don't link yet, and synthdata has a source (26 of 27 functions match; `DataInsertSDir` is frame-only, 0x30 against 0x28, see its `TODO`), synth has a source (27 of 28 functions match; `ZeroOffsetHandler` is nonmatching, see its `TODO`), synthmacros has a source (27 of 31 functions match; `DoSetPitch`, `McmdVarCalculation`, `McmdSendMessage` and `MacHandleActive` are nonmatching, see their `TODO`s), and hw_dspctrl has a source (13 of 14 functions match; `SalBuildCommandList` is nonmatching, 516 wrong lines, see its `TODO`).
  s_data.c: every function but `SndPushGroup` matches (2 lines: the `slwi` of the stack index is scheduled before the `addi` of the `SData_gs` base, see its `TODO`).
  seq.c: 24 of 26 functions match; `SeqStartPlay` (a pointer step in the midiSetup loop) and `SeqHandle` (an extra register and 0x10 bytes of frame) are nonmatching, see their `TODO`.
  Its data is not split in `.data`/`.bss` order yet: `SeqNote` and `SeqInstance` are statics in the source, and the jump table of `HandleEvent` has no `.data` range check yet.
  hardware.c's function statics are `dspSRCType$100` and `dspCoefSel$102` in symbols.txt, the compiler's names: rename them if the source changes their numbering.
  stream.c: 9 of 13 match; `SndStreamAllocEx` and `SndStreamFrq` only rotate registers, `SndStreamMixParameter` (the original doesn't inline its recursive call) and `SndStreamAllocStereo` differ more (see the `TODO`s).
  Its `.bss` object `StreamInfo` in symbols.txt has a wrong size (0xCA7 for 64 x 0x60).
  synthvoice.c: its statics (`VidList` to `VoiceList`, `VidCurrentId` to `VoiceListRoot`) are `scope:local` in symbols.txt; the three priority sort arrays were inside `Synth_last_fxstarted` (size 0x640) until it was split.
  The `.bss` from `SynthAuxAUser` to `InpAuxA` (0x80676EDC-0x806773E0) is in synth.c's split: snd_synthapi.c addresses it without a pooled base, so it is defined in an earlier TU (synth.c or seq_api.c).
  MusyX's flags are a guess apart from `-Cpp_exceptions on`, which the extab sections prove.
  Their data splits come from which unit's code uses each symbol, so a boundary can be wrong by a symbol or two where only another unit uses it.
  `C_MTXLookAt` is named like in melee's and ac-decomp's maps; the 2001-05 SDK calls it `MTXLookAt`.
  Ghidra has no functions at the OSUartExi addresses (0x8010F620-0x8010F870).
- MusyX functions are named `SndWriteFlag`, `SndFXKeyOff`... in our symbols, but the real API is
  `sndWriteFlag`... (refs/MusyX/MusyXSDK_1.5/include/musyx.h). Library names should be kept exactly.
- **wrReward.c** is linked (`Matching`). `RewardStateInit` has an unexplained `PAD_STACK(8)` in its voice line loop, and `RewardOverlayDraw` an unexplained 8-byte local.
  `lbl_8016E870` (announcer timings) and `lbl_8016DD08` (shared with wrRaceLogic and wrResult) are still extern.
- **wrGroundTracks.c**: `InitJetSkiGroundTracks` and `FreeJetSkiGroundTracks` match (the data layout too, except `.rodata` and the `.sdata2` constants, which are not defined here).
  `DrawJetSkiGroundTracks` (99%) has a `PAD_STACK(4)`; only the strip loop's registers differ (the original keeps `start` and a short-lived `end` apart).
  `UpdateJetSkiGroundTracks` is a draft (74%) with a 0xA0 frame in the original (ours 0x98).
  The original spills `i` and `added` to the stack because it uses all 18 callee-saved registers.
  The cause is the mask: it evaluates all 8 `HullPointLeavesTrack(...) ? bit : 0` terms into separate registers, then ORs them (`or r5, t1, t2; or r5, t4, r5; ...`, then `clrlwi.` for the `u16`).
  That is one expression (or an inline returning it), not eight `mask |=` statements.
  The terms are evaluated in the order 2, 1, 4, 8, 16, 32, 64, 128, and no left-to-right spelling of the OR chain reproduced that order yet.
  The original reuses one base for the 8 expansions (`jetSki->hullPoints` + `idx * 0x34`), so the helper probably takes `(JetSki*, idx)` instead of a `HullPoint*`; that alone did not match either.
  The `HullPointLeavesTrack` / `StartTrackRun` helpers are guesses.
  The `.bss` blob `JetSkiGroundTracksTexObj` was split into the ribbon arrays from how the code indexes them.
  The hull point indices are two separate 4-entry `.sdata` arrays (the second was `lbl_806906D8`), so the 8 indices are not one array.
  `lbl_8016DA20` (track texture per surface type) and `lbl_8016DA44` (texture coordinates) are `.rodata` that may be shared; not split yet.
  `JetSkiGroundTracksSource` is written but its readers (if any) are not checked.
- **wrFreeRoam.c**: five of six functions match, `.text` and every data section split.
  `DrawFreeRoamMapMaybe` (96%): the original has a 4-byte object at 0xB4 between `color` and `proj`, and ours has one at 0x14, right above the two `GXColor` argument copies; the second is not a named local or the `color` initializer, so moving it is the open question.
  A `GXColor` declared at 0xB4 (the DrawLighthouse lead) only grows the frame to 0x1A0, because our 0x14 slot stays.
  The original also schedules the `pos.x` / `pos.y` division differently, and `left`, `right` and `bottom` are in r31 to r29, above the `y` parameter in r28, which declaring them first does not give (ours stays r22 to r20).
  `UpdateFreeRoamMapIconRotation`, `DrawFreeRoamCompass` and `DrawJetSkiGroundTracks` each have 4 unexplained bytes at the low end of the frame (`PAD_STACK(4)`): maybe one common cause.
  `.data`, `.sdata`, `.rodata` and the `.sbss` layout match; `.bss` and `.rodata` are 4 bytes short of the split only because of trailing alignment.
  `FreeRoamMapBoundsArray` is a fabricated name for the 9x4 floats after the path table.
  The old `lbl_806579C8` is two statics: a `DVDFileInfo` and the six map `GXTexObj`s (`symbols.txt` updated).
- **wrLighthouse.c** / **wrViewport.c** are linked (`Matching`). `wrViewport.c` is a guessed name.
  `UpdateLighthouseBeam` and `DrawLighthouseGlare` have big unexplained frames (`PAD_STACK(0xAC)`, `PAD_STACK(0x78)`): maybe leftover locals of copy-pasted code.
  `ScreenQuad` (24 bytes of `.data`) is not used by any function we have.
  `LighthouseCourseSkyPairs` has 13 pairs but `InitLighthouseEnabled` checks only 12, so (course 7, sky 3) never enables the lighthouse.
- **wrSpatialSound.c**: five of seven functions match (all but `UpdateSoundSpatialization` at 96% and `UpdatePositionalSounds` at 99%).
  Every data section is split and defined here: `.data` and `.bss` match byte for byte.
  `.sdata` and `.sbss` are 4 bytes short only because of trailing alignment (`SoundVolumeCurveBase` is an int in an 8-byte slot, `NumSoundInstances` is listed as 8 bytes).
  `.sdata2` is longer than the split: check which constants the code makes that the original doesn't.
  `SoundDefaultVolumes` (`.sbss` 0x80691258) belongs to another TU and stays extern.
  `InitSpatialSoundData` has `PAD_STACK(0x1C)` and `UpdatePositionalSounds` has `PAD_STACK(8)`: unexplained frame space.
  `UpdateSoundSpatialization`: the frame and all control flow match.
  The original reloads `0.0f` and `1.0f` at each use, and copies `1.0f / dist` with an `fmr`; a local for it, chained assignments and swapping `side` / `dot` did not change that.
  `pan`/`rearPan` also land in other callee-saved registers than the original (r29/r31), and no declaration order or type changed that.
  `UpdatePositionalSounds`: the loop that closes the gap in `ActiveSoundInstances` reuses `j` from the search loop as its counter (`for (j = j + 1; j < N; j++)`), which gives the original's signed unroll guard.
  Only `best` (r6 in the original, r0 here) and the `j` / pointer register swap in that loop differ.
  `SoundInstance` field names (`maxDist`/`minDist`, `offsetX`) are guesses.
  The listeners are `Cameras`, the only caller passes it; `field13_0x70` and `field14_0x74` are used as a direction there.
- **wrRace.c** is linked (`Matching`).
  `DefaultStateUpdate` has an unexplained `PAD_STACK(8)`, while `RaceStateUpdate` needs none.
  The empty countdown loop at the end of `InitRaceSessionAndPlayers` only unrolls with a dead read in its body (`JetSkis[i].character;`); the field is a guess, and it is probably stripped debug code.
  `lbl_802DFD6C`, `lbl_802DFD80`, `lbl_802DFDA0` and the pointer table `lbl_802DFDC8` are not referenced by any code found, and their meaning (rectangles per window for 2, 3 and 4 players) is a guess.
  `StrippedWeatherCheck` is a fabricated stand-in for a stripped function, to keep the "MATCHING WEATHER VARIATION PROBLEM" string in `.data`.
  `lbl_80690AA8` (a pointer read only by wrMainMenu) may belong to wrParticleTypes.c instead: nothing decides the boundary.
  `JetSki.isCpuControlled` is now `ushort` in Ghidra (52 of 53 reads at that offset in `build/GWRE01/asm/wr*.s` are `lhz`), and `include/wr/jetski.h` has it by hand until the next export.
- **wrCredits.c** is linked (`Matching`).
  `CreditsUnusedCounter` is only incremented, never read.
  `lbl_80691100` (set to start the wave background's fade out) and `lbl_80691102` (0 when it is done) belong to waveBG.c; their exact meaning is not checked.
  The abs in `CreditsStateUpdate` is spelled `(dx ^ (dx >> 31)) + ((dx >> 31) & 1)`, the only spelling tried that gives the original's code.
- **wrOpening.c** is linked (`Matching`). `SetOpeningVoiceLine` is a fabricated inline: it is the spelling found that keeps the middle voice line stores from sharing the address registers of the clears.
  `OpeningStateInit` has 0x10 unexplained bytes (`u8 _[6]`, `PAD_STACK(0xA)`), and `DrawOpeningTimeAttack` and `DrawOpeningStuntMode` each have `PAD_STACK(4)`.
  `UpdateOpeningPulse`, `DrawOpeningMultiplayer` and `SetOpeningVoiceLine` are fabricated names of inlined helpers.
  `OpeningPulse` is written but nothing reads it.
  `DrawOpeningStuntScore` starts drawing at `text[n]`, which is never written: probably a bug in the original.
  The `align:32` on `CardFileBuffer` in symbols.txt is inferred from the padding.
- **wrParticle.c** is linked (`Matching`).
  Its `.sdata2` has its own `1.0f`, `0.5f` and int-to-float double, and the same constants come again from 0x80693B10, so the old split was two TUs.
  `wrParticleTypes.c` is a guessed name.
  `UnknownEmptyParticleFunction` is in the second TU because it is the rain descriptor's init callback, which proves nothing.
  `ps = &ParticleSystems[i];` before the first NULL check in `PSCreate` is the only placement tried that gives the original's registers, and it is an odd place for it.
- **wrParticleTypes.c** (rain, snow, tumbling particles, jetski sparkles, fireworks, splashes): 8 of 20 functions match.
  The rest have a `TODO` each, and they are not linked.
  `DrawSnowParticles` differs in 2 registers of one `mullw` (4 lines) and `MoveTumblingParticles` in the registers of two loads (10 lines); 3 minutes of permuter each gave no match.
  `MoveRainParticles`, `MoveSnowParticles`, `DrawRainParticles`, `RespawnSnowParticles` and `DrawSplashParticles` are the furthest away.
  `DrawTumblingParticles` computes `i % n` and ignores it, with `n` from the all-zero `lbl_802DFB80[CourseId]`: no spelling tried keeps that dead code.
  `lbl_802DFB80` and `lbl_802DFBD0` are 0x88 bytes that nothing else uses, the second with a pointer to itself.
  `PSParticle.unk1C` is only set to 0x20, by `RespawnTumblingParticles`.
  Several frames have unexplained padding (`PAD_STACK`, `u8 _[n]`), and the amounts in `DrawRainParticles` and `DrawSplashParticles` are guesses.
  `ParticleSystem` is flat in Ghidra, but `PSCreate` copies the descriptor with one struct copy, so `include/wr/particle.h` nests a `PSDescriptor` by hand.
- **wrPause.c** (the pause menu): 15 of 16 functions match, and every data section is split and matches the DOL (`.data` differs only in the unrelocated jump tables).
  `UpdatePauseMenuAndInputsMaybe` differs in the unrolled loop of `RestoreButtonsAfterPause` (registers, address temps, `stwu` where the original has `addi; stw`), and in `i` and the frame: of the spellings tried, only writing the four iterations by hand changed it much (102 to 86 wrong lines), and the best permuter candidate after 3 minutes changes the logic.
  So the TU is `NonMatching`, and the linker stripping its inlined helpers is not checked yet.
  Every pause list except `DrawStuntModePauseMenuList` has an unexplained `PAD_STACK(8)`, and so do both confirmation lists.
  `MovePauseSelection`, `UpdatePausePulse`, `PausePulseColor` and `RestoreButtonsAfterPause` are fabricated names of inlined helpers: the first explains an `extsh` and a frame, the second the `.sdata2` order, the third the frames, and the last is only a guess.
  The confirmation lists read `ButtonDownBitfield[0]` for up and down, not the pausing player's, probably a bug in the original that doesn't show because only championship has them.
  Entries 2, 7 and 9 of `UpdatePauseMenu` are in no list, so they are leftovers.
  The meaning of the entries comes from the menu they open, not from seeing the sprites, so check them in Dolphin.
  `lbl_80690A88` (0x18 bytes of `.sdata`: zeros, then `{0, 1, 2, 3}`) is referenced by nothing and is left out of the split, so its owner is unknown.
  `lbl_80691828` and `lbl_80691844` are not renamed; see the comments in the source.
- **wrAudioVisualizer.c** (the sound test visualizer, its FFT and the sound test cheat): 4 of 22 functions match, and `.rodata`, `.sdata` and `.sdata2` match the DOL (short only by trailing alignment).
  The rest are drafts that follow the asm, and most only differ in registers or the frame: run `tools/func_diff.py` per function; the source has a `TODO` on each.
  `AudioVisualizerGetTexel` and `AudioVisualizerSetTexel` are fabricated inline helpers: with them the frames of `UpdateBlurWaveform`, `UpdateSpectrum` and `Init` match, and the copy loops of the first two get the back-end unrolled shape.
  `AudioVisualizerUpdate` has the same copy loops with a frame of 8, so it can't use them, and its loops use the `VIS_TEXEL` macro: no explanation yet for two spellings of one thing.
  `AudioVisualizerDrawLine` shifts the color again in its x-major path and stores it without shifting back, `AudioVisualizerDrawTexturedQuad` leaves `stepRightX` uninitialized in one path, and the third random gradient repeats green: these look like bugs in the original.
  `Init` and `Free` have an unexplained `PAD_STACK(8)`, and so does `DrawWaveform`.
  Frames still differ in `FFTStereo` (0x20 too small), `AudioSettingsComputeSpeakerLevels` (0x10 too small), `DrawSpectrumBars`, `UpdateZoomWaveform` and `Draw` (8 too small), and `DrawLine` (8 too big, while saving fewer registers).
  The old `M_PI` symbol is an `.sdata` float with the truncated value `3.14159f`, used only here, now `Pi`.
  `ButtonDownBitfield` compares signed here (`cmpwi`), while wrPause declares it `u32`; the shared declaration needs checking.
  The owner of `SoundTestCheatEnabled` and `SoundTestCheatCharacter` is `soundstack.c`, by address and by who reads them.
- **MTHPMain.c** (the .mvm movie player, see `docs/MVM movie format.md` in the project root): 27 of 30 functions match; the data is split and named.
  `MTHPCalcNeedMemory`, `MTHPSetBuffer` and `MTHPAdvanceFrameAndDecode` differ in registers and have 8 unexplained bytes of frame each (`PAD_STACK(8)`).
  In `MTHPAdvanceFrameAndDecode` the original puts `now` above the constant 0 (r31/r30 vs r27), and an inlined helper returning the elapsed frames explains the frame without the pad, but it does not change those registers, so it is not committed.
  In `MTHPSetBuffer`, a copy of `p->header->frames` before the non-streaming loop gets slightly closer (52 to 49 wrong lines), which is not enough to commit.
  `LoadTPHMovie` has `PAD_STACK(0x48)`: 0x48 bytes of locals that nothing in the code explains.
  The "start the next ring read" block is copied by hand in `THPCallback`, `MTHPSetBuffer` and `MTHPReadNextFrameAsync`; it is too big to inline.
  It only matches with a function-level `u32 next` incremented in place.
  `THPMovieRequestStateMachineUnused` is driven by `MovieRequestedState`/`MovieRequestedFlags`, which nothing sets, so the state stays -1.
  `MovieRequestPath` (0x20 bytes of `.bss`) is never written either.
  The `MTHP*` and `THP*` names of the decoder are in `refs/melee/src/melee/lb/lbmthp.c`, which has the same player in a later version.

- **wrTutorial.c** (the tutorial: its lesson menu, the demo movies and the checks of each lesson): all 17 functions are written and 12 match; the TU stays `NonMatching`.
  Wrong-line counts below ignore symbol names.
  `TutorialCheckSuccessConditionsMaybe_800e5298` (1): one reload of `TutorialTrickHistoryPos`.
  `ShowTutorialControlHints` (18): the original hoists two loads out of the hint loop.
  `SetupTutorialMenuScreenSprites` (19) and `UpdateTutorialMenu` (144): the original reloads `TutorialMenuScreen` (and `lbl_80691C21`) right after storing them, where ours reuses the stored value, and keeps `TutorialMenuScreen` in r0; GC/1.0 and 1.1 give the same as 1.2.5.
  `ShowTutorialLessonClearedIcons` (42): registers only.
  `.sdata` has 0xC unreferenced zero bytes after `TutorialPraiseSprite` that our file doesn't emit, and `.sbss` ends 4 bytes short; `.data`, `.rodata` and `.sdata2` match.
  The 160 sprites in `.data` are split into 7 lists at their `{-1, -1}` terminators; one array with indices would compile the same, so the split is a guess.
  `SpriteDrawEntry` (now in `include/wr/sprite.h`) is shared with wrResult.c, which also calls `Setup2DUIRendering`, `SetTutorialTexObjs` and `DrawTexturedQuad`.
- **wrResult.c** (the result screens after a race: race, championship results and standings, stunt, multiplayer, new record, game over): all 32 functions are written and 26 match, ignoring symbol names; the TU stays `NonMatching`.
  The file name comes from the OSPanic strings of `ResultStateInit`.
  `.data`, `.bss`, `.sbss`, `.sdata` and `.sdata2` match the DOL, short only by trailing alignment; the `.data` tables are generated by `tools/gen_result_data.py`.
  The code addresses the whole `.data` from one pooled base, so the sub-tables (sprite lists, `ScreenPos` and `DigitPos` tables) are cut where the code indexes them; their names are still addresses.
  Most `lbl_` statics have no name yet: `lbl_80691CC0` is the screen whose Init ran (`ResultScreenType` is the requested one), `lbl_80691CCC` the announcer line, `lbl_80691CCD` "qualified for the next race", `lbl_80659D78[4][4]` the stunt scores shown while they count up, `lbl_80659DD8` the race points still to add, `lbl_80659DF8` the standings place by racer.
  Every text buffer is `char str[260]`, which only the stack frames show; it may be a `#define`d size.
  Several frames have unexplained space (`PAD_STACK` or `u8 _[n]`): the 5 functions with the color pulse (`t = 1.0f - lbl_80691CD8` ...) are all 8 bytes short, which may be an inlined helper.
  Functions that don't match have a `TODO` saying what is left.

- **wrBuoy.c** (buoys, breakables and course-out buoys: their physics, culling and drawing; the deformable objects that follow the waves; the buoy arrows and the rank indicator over the racer ahead): all 37 functions are written and 20 match, ignoring symbol names; the TU stays `NonMatching`.
  The file name comes from the OSPanic strings of `InitDeformableObjects`.
  Every function that doesn't match has a `TODO` saying what is left; most are registers or a frame a few bytes off.
  `LinkBreakablesToWaveZones` and `CheckPlayerTurboRings` are 2 and 3 lines off; `BuildProgressGates` (49) has a frame 8 bytes too big.
  Least done: `PrepareRacerAheadIndicator`, `LoadRaceBuoysFromBuiltinTables` (the original doesn't strength-reduce `&defs[n]`), `UpdateDeformableObjVertHeights` and `PrepareRedYellowBuoyArrows`.
  `.rodata` (the built-in racing line tables, generated by `tools/gen_buoy_data.py`), `.data` (with the two embedded TPLs, extracted through `config.yml`) and `.sdata` match; they are in `splits.txt`.
  `.sdata2` matches except for the place of the unsigned int-to-float constant (see the `TODO` above `InitBuoyArrows`).
  `.bss` and `.sbss` are not in `splits.txt` yet: our `.bss` runs from `VisibleBuoyIndices` (0x805B11F0) to 0x80616BE4 with the original's offsets, and nothing in the code explains the 0x2404 bytes from there to wrCamera's `CameraControllers`.
  The per-player arrays at the start of `.bss` are `static` (statics come before globals, which gives the original order); their names are ours.
  `.sbss` probably also holds `UnusedReverseDirectionFlagMaybe` and `StuntModePrevTrickState`, which other TUs use.
  `IsPointCulledForPlayer_*`, `AreBothPointsCulledForPlayer` and `AreAllBoxCornersCulledForPlayer` now return `s16` (wrBuoy tests their results with `extsh.`); `Buoy.isLine`, `Breakable.ringCollectedMask` and `RaceContext.buoyCrossArmed` are now signed (`lha`, `extsb.`); Ghidra should get the same types.
- **wrReplay.c** (replay and course intro cameras, replay input, demo data): all 33 functions are written and 28 match, ignoring symbol names; the TU stays `NonMatching`.
  Furthest off: `LoadReplayCameraFiles` (every `SWAP32` compiles to `stwbrx` where the original shifts and masks), `UpdateCameraMode13` (frame 8 bytes too big), `UpdateCameraMode16` (Bezier scheduling); the source has a `TODO` on each.
  `UpdateCameraShotsAndProjection` only swaps r5 and r6 (12 wrong lines; it was 123 before the `.data` split, all jump-table labels).

  Its `.data` (0x80254870-0x8025AE90) is in splits.txt and matches; its `.sbss` globals from 0x80691180 are still `extern`.

