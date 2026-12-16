# TODO

This file holds what the source `// TODO`s can't: guesses about TU boundaries and data layout, open questions, and cross-file work.
Which functions are nonmatching and why belongs in the `TODO` above each function, not here.
`PAD_STACK`s are left for when almost everything matches.

## Splits

- Several file names are guesses (any name without a file name string in the DOL).
  Only the names in `tools/find_tu_boundaries.py`'s `ANCHORS` are proven.
- **The old soundstack.c range is three files**: `soundstack.c`, `wrRaceSfx.c` and `wrAmbientSfx.c`; the last two names are guesses.
  `SetWeatherSoundParams` could be on either side of the soundstack.c/wrRaceSfx.c boundary by address, and it stays in `soundstack.c` by meaning: it writes the music selection table `lbl_806906EC`, which `LoadSoundStateStack` reads and no `wrRaceSfx.c` code touches.
- **The code before soundstack.c is three files**, split by their `.bss` pool bases: wrSound.c, wrSongBank.c and wrSndArchive.c; the names are guesses.
  wrSongBank.c starts somewhere from `PlaySfx` to `AllocUnusedSoundBuffers`; the split is at `AllocUnusedSoundBuffers` for now, and nothing in the data tells them apart.
- **`log10f.c`** (`log10f`, `tanf`) has no reference; its name is a guess.
- **The old wrAnimData.c range is eight TUs**: every name but wrAnimData.c is a guess.
  The functions with no `.sdata2` at the edges were placed by meaning: BuildUnusedAnimPoseStub with the other pose builders in wrAnimData.c, SetRiderJointModesForAnimFrame next to the anchor.
- **wrEffects.c / wrRainDroplets.c**: both file names are guesses.
- **Small data not split yet**: some TUs still have their `.sdata`/`.sbss` globals `extern` (wave.c, wrMain.c, wrjetski.c, wrReplay.c, wrAnimal.c's `AnimalTypes`, `ScenePointer`, `ObjectPointer`); see splits.txt for which sections each TU has.

## Relocations

- **dtk misses relocations in `main` (wrMain.c).** `main` builds its game state table by spilling the `@ha` halves of function addresses to the stack and adding the `@l` half after reloading them.
  dtk can't follow values through the stack, so those state functions get no relocation.
  For now `config.yml` lists every function `main` reaches this way in `force_active`, so the linker doesn't strip them.
  Once wrMain.c is linked as Matching, its own `.o` carries these relocations and the `force_active` entries can go.

## Compiler

- Game code is GC/1.0, 1.1 or 1.2.5 (not 1.2.5n, not 1.3+). Using 1.2.5 for now.
  Look out for any function that matches on one of these but not the others.
- `tools/rewrite_search.py`: add a rewrite kind when a new note describes a source change that could be tried mechanically.
  Not covered yet: register-only differences, a pointer local for an array element, inlined helpers that don't exist yet, and loop shapes.
  Two fixes found by hand could be kinds: the order of the steps of a `for` (`dst++, src++, j++`), and `x * (1.0f / n)` as `x / n.0f` (both in docs/matching/loop-pointers.md and loops.md, and in UpdateBreakables).

## Decomp

- **wrMain.c**: `IdentityMtx`'s z row has a -1 translation, so the name is not accurate.
  The first 0x38 bytes of its `.bss` (`lbl_80345DE0`) are used by no code in the TU.
- **wrEffects.c**: two of its `.rodata` tables (`lbl_8016D6B0`, 22 floats, and `lbl_8016D88C`, 5 floats) are read by no code.
- **wrMainMenu.c**:
  `BssOrderPlaceholder` (fabricated) keeps the globals that unwritten functions use first in address order.
  `lbl_80631E80`'s `u8[0x1E]` is a guess, and code outside the TU uses it too.
  Some `.rodata` objects in `tools/gen_mainmenu_data.py` are still "layout unknown": split them in the generator's list (and in symbols.txt) as the functions that read them are understood.
  `WeatherDebugNames` and `StrippedPrintWeatherName` are fabricated, for a debug function that the linker stripped.
  `CourseVariantUnlocked` is compared with `cmpwi` after `lbz`, so it is plain `char` here, but `u8` in wrResult.c and wrSaveData.c.
- **wrAnimal.c**: `AnimalDefinition.collisionShapes` is a union whose first member is `obbs`, so the prism definitions need a `(WorldOBB*)` cast in the initializer; maybe the original field was a `void*`.
- **`MTHPMain.c` THP prototypes**: it still declares the `THP*` functions itself, because its `MTHPDecodeDesc` has the same layout as `thp.h`'s fabricated `THPVideoDesc` but a different name.
  One struct should replace both, with the real field names.
  The `MTHP*` and `THP*` names of the decoder are in `refs/melee/src/melee/lb/lbmthp.c`, which has the same player in a later version.
  `THPMovieRequestStateMachineUnused` is driven by `MovieRequestedState`/`MovieRequestedFlags`, which nothing sets, and `MovieRequestPath` is never written either.
- **waveBG.c**:
  The three tables `LoadingScreenTplPerCourse`, `lbl_80251E78` and `lbl_80253F48` (0x80250AC8-0x80253FE8) are used only by WaveBGInit, so they are probably the rest of its `.data`, but they are still `extern` and in no split.
  The field names of `WaveBGLoadScreenParams` are deductions from how the values are used.
  The names of the large `Draw*` functions and the new array names are guesses.
  `WaveBGFadingOut` (set to start the fade out) and `WaveBGActive` (0 when it is done): their exact meaning is not checked.
- **waveDraw.c**:
  The names of the two split alignment objects and of `WaterGradientTexObj` are fabricated, and so is `waveJetSkiShadow.c`.
  `lbl_80691108` and `lbl_80691138` are only read, never written: the first makes SetupWaterSurfaceDraw draw the heightmap instead, the second selects the normal-based overlay (`useAltOverlay`).
  `WavePatch.tex0Cur`/`tex1Cur`/`texBuf` are `f32*` now (the reflection writes them with `stfs`): change them in Ghidra too.
- **wrMemCard.c**: `lbl_80656768` (0x3C, the size of a `DVDFileInfo`) in `.bss` is still unreferenced.
- **wrjetski.c**:
  `.sdata` and `.sbss` are not split.
  The two `[3][6][8]` tables at the start of the `.rodata` are a guess from their repeating rows; only `DefaultImpactThresholds[0]` is confirmed by code so far, and `ImpactAnimThresholds` is a placeholder name.
  The prototypes of other TUs' functions at the top of the file should move to those TUs' headers.
- **wrjetskidraw.c**:
  `ViewNrmMtxPerWindow` has room for 3 windows, and DrawJetSkiLod0, DrawJetSkiLod0Night and DrawJetSkiLod0Menu index it with DrawJetSkiCharIdx, not the window.
  It includes `src/wrjetskidraw.fn`, for the `__FILE__` of initJetDolphin's last panic, from a non-`static` function inlined into initJetDolphin (`InitRiderDolphin`, a fabricated name).
  The constants of `LerpBoneFrame_80101d50` and `UpdateDolphinModeAnim` come before `SetupJetSkiLighting`'s, so they may come from the `.fn` file too, though their code is at the end of `.text`.
  Tested and ruled out: as non-`static` `inline` functions in the `.fn`, MWCC (`CInline.c`) emits one right after the first function that references it without inlining it, or in place when it was referenced before its definition, and it creates the float constants when it generates the code, so neither gives the original's order.
  `PoolOrderPlaceholder` (fabricated) puts the `.bss` globals in their order of first use.
- **wrJetSkiCpu.c**:
  wrReward's `RewardVoiceLineTimes` (`lbl_8016E870`) sits in the middle of this file's `.rodata` pool, so it is defined here: find out why it lives here (a non-`static` `const` here or a header included here give the same bytes).
  "Announcer timings" (seconds per course, `[10][9]`) is a deduction from wrReward's `QueueVoiceSfx` calls: check it in Dolphin.
  The rubber band tables are read at `[row][profile + 1]`, so column 0 is never read by a CPU racer.
  The `CpuRacerState` fields `unk50`, `field22_0x4f` and `field36_0x5d`..`field38_0x5f` are not renamed; see the comments in the source.
- **wrGuiDrawText.c**: the fonts are declared as `Fonts[10]`, but `SetFont` is a switch, so they may have been ten separate statics; the bytes are the same.
- **wrSound.c**:
  `lbl_8025AFA8` (0xF8 bytes, what `MusicFileDefaultVolumes` points to) doesn't look like volumes: find out what it is.
  The 4th entry of `OutputModes` (0, mono) is in the DOL; nothing seen indexes it.
  `RainDgnGroup` and the other `.data` objects are defined after `InitSound`, so that `InitSound`'s string literal comes before them; a header would declare `RainDgnGroup`.
- **image.c**:
  `.sbss` has 0x1C bytes between `Menu2DYOffset` and `HudDataFile` that nothing references, so we don't know what they are.
  The OSPanic line numbers (121, 168, 210, 337, 369, 424) don't follow the order of the functions: `InitHudData` (210) comes near the end of `.text`.
- **wrCourse.c**: `lbl_806916BC` is 4 bytes of `.sbss` that nothing uses, so its definition is fabricated.
- **wrCourseCull.c**:
  `ATTRIBUTE_ALIGN(4)` on `CullGrid`s and cell lists is what gets the layout right; the original's real types may explain it instead.
  The objects in `src/wrCourseCullData.h` keep their `lbl_` names because only their course says what they are.
- **binView.c**:
  `.sdata2` matches with a fabricated stripped dummy, `StrippedZeroF32`, that pools `0.0f` before SetStaticMaterialTextures pools `0.5f`; what the stripped function did is unknown.
  `lbl_80691338` is only written, and `lbl_80691334` is set by wrCourse and changes how setup display lists are baked; neither is named.
  The `QV_MODE_*` names are deductions and `QvLoadMode` values 0 and 6 aren't seen in these files.
  The owner of `CurTexPalette` is `quickView.c`, by the alignment gap before `QvLoadMode`; it isn't defined there yet.
- **editMesh.c**: whether `lbl_80691338` belongs here is unknown: its `.sbss` could be split at 0x80691338, and for now `binView.c` defines it.
- **wrSetCourse.c**: `#pragma auto_inline off` is a deduction: it matches the `bl`s in `FreeJumps` and `LoadStuntLayoutFromBlock`, but nothing else shows that it existed.
- **wrWater.c**: `0.045f - 0.01f` is a guess at where 0.035000004f comes from; the meanings of `lbl_80690AC0`..`AD8` are deductions.
- **wrCamera.c**: who writes `Camera.unk148` is unknown: nothing found so far, so the `CamSettle*` branch may be dead code.
- **wrjetskishadow.c**: `WeatherClearColor` (a `GXColor`, the copy clear color set by wrWeather) lives here although this file never uses it.
- **Dolphin SDK and MusyX**:
  The SDK's data symbols in symbols.txt were imported from the linked ELF with `dtk dol apply`: they are the compiler's names, so re-import them if a source changes its numbering.
  The `.bss` from `SynthAuxAUser` to `InpAuxA` (0x80676EDC-0x806773E0) is in synth.c's split: snd_synthapi.c addresses it without a pooled base, so it is defined in an earlier TU (synth.c or seq_api.c).
  MusyX's flags: `-Cpp_exceptions on` and C++ with `-bool off` are proven; the rest is still a guess.
  Their data splits come from which unit's code uses each symbol, so a boundary can be wrong by a symbol or two where only another unit uses it.
  Ghidra has no functions at the OSUartExi addresses (0x8010F620-0x8010F870).
- MusyX functions are named `SndWriteFlag`, `SndFXKeyOff`... in our symbols, but the real API is `sndWriteFlag`... (refs/MusyX/MusyXSDK_1.5/include/musyx.h).
  Library names should be kept exactly.
- **wrGroundTracks.c**:
  `JetSkiGroundTracksSource` is written but its readers (if any) are not checked.
  The `HullPointLeavesTrack` / `StartTrackRun` helpers are guesses.
  `HullPointTrackBit` is a fabricated copy of `HullPointLeavesTrack` that returns the bit, used for the four tests on the second index array: the match needs a result temp for test 7, and a wrapper that calls `HullPointLeavesTrack` is too big to expand nested.
  With one bit helper for all eight tests every instruction matches but the frame is 0x10 too big (four more dead `b` locals).
- **wrFreeRoam.c**: `FreeRoamMapBoundsArray` is a fabricated name for the 9x4 floats after the path table.
- **wrSpatialSound.c**:
  `SoundInstance` field names (`maxDist`/`minDist`, `offsetX`) are guesses.
  The listeners are `Cameras`, the only caller passes it; `field13_0x70` and `field14_0x74` are used as a direction there.
- **wrParticleTypes.c**:
  `lbl_802DFB80` and `lbl_802DFBD0` are 0x88 bytes that nothing else uses, the second with a pointer to itself.
  `PSParticle.unk1C` is only set to 0x20, by `RespawnTumblingParticles`.
  `ParticleSystem` is flat in Ghidra, but `PSCreate` copies the descriptor with one struct copy, so `include/wr/particle.h` nests a `PSDescriptor` by hand.
- **wrPause.c**:
  The linker stripping its inlined helpers is not checked yet.
  `MovePauseSelection`, `UpdatePausePulse`, `PausePulseColor` and `RestoreButtonsAfterPause` are fabricated names of inlined helpers: the first explains an `extsh` and a frame, the second the `.sdata2` order, the third the frames, and the last is only a guess.
  The meaning of the entries comes from the menu they open, not from seeing the sprites, so check them in Dolphin.
  `lbl_80690A88` (0x18 bytes of `.sdata`: zeros, then `{0, 1, 2, 3}`) is referenced by nothing, so its owner is unknown.
- **wrAudioVisualizer.c**:
  `AudioVisualizerGetTexel`, `AudioVisualizerSetTexel` and `AudioVisualizerCopyTextureToWork` are fabricated inline helpers.
  The owner of `SoundTestCheatEnabled` and `SoundTestCheatCharacter` is `soundstack.c`, by address and by who reads them.
- **wrTutorial.c**: the 160 sprites in `.data` are split into 7 lists at their `{-1, -1}` terminators; one array with indices would compile the same, so the split is a guess.
- **wrResult.c**: every text buffer is `char str[260]`, which only the stack frames show; it may be a `#define`d size.
- **wrBuoy.c**: `IsPointCulledForPlayer_*`, `AreBothPointsCulledForPlayer` and `AreAllBoxCornersCulledForPlayer` now return `s16`; `Buoy.isLine`, `Breakable.ringCollectedMask` and `RaceContext.buoyCrossArmed` are now signed (`lha`, `extsb.`); Ghidra should get the same types.
