# TODO

## Splits

- **soundstack.c may be two files.** It currently covers `AXFXAllocFunction` .. `FreeCourseSrmData`
  (0x80036AA0-0x8003D848): core sound (`InitSound`, `UpdateAudio`, sound archive, `LoadSoundStateStack`)
  and game sound (`SetWeatherSoundParams`, racer sfx, Dgn groups, rain sfx, course SRM).
  `tools/score_tu_boundaries.py` finds no boundary between them; the best spot, `SetWeatherSoundParams`
  (0x80039488), has 13 crossings and 13 inversions. Revisit once some of it is decompiled.
- **`SetFogTypeOnly` (0x80044F6C)** is at the end of `quickView.c`, but could be the first function of
  `binView.c`. Neither the data nor the callers decide it.
- **Library data splits.** `dolphin/` TUs have their data ranges, proposed by `tools/propose_sdk_data_splits.py`
  (see docs/matching-notes.md). `musyx/`, `MSL_C`, `Runtime` and `TRK_` TUs still have only `.text`:
  `--write musyx/ MSL_C Runtime TRK_` adds them. The sources in `src/dolphin` don't define all of their data
  yet (and some still have debug-assert strings the original lacks), so most SDK data isn't matched yet.
- Only `.text` is split for game files (except wrSoundQueue.c, quickView.c, ptclObj.c, wrLoader.c, wrReset.c, wrRumble.c, wrhudmap.c, wrIntroMovie.c, wrBreakable.c, THPDraw.c and wrjetskishadow.c, wrTransition.c, wrSaveData.c, wrReward.c, wrGroundTracks.c and wrFreeRoam.c and wrSpatialSound.c and wrCredits.c and wrOpening.c and wrPause.c and wrParticle.c and wrParticleTypes.c, which have their data too; wrMusic.c has .bss, .sdata and .sbss; wrStream.c has none yet). `.data`/`.rodata`/`.bss`/`.sdata`/`.sbss`/`.sdata2` ranges are
  still needed before a game file can match.
- Several file names are guesses (any name without a file name string in the DOL). Only the names
  in `tools/find_tu_boundaries.py`'s `ANCHORS` are proven.

## Relocations

- **dtk misses relocations in `main` (wrMain.c).** `main` builds its game state table by spilling the
  `@ha` halves of function addresses to the stack (`lis r0, 0x800d` / `stw r0, 0x100(r1)`) and adding
  the `@l` half after reloading them (`lwz r4, 0x104(r1)` / `subi r29, r4, 0x4224`). dtk can't follow
  values through the stack, so those state functions (intro movie, opening, menus...) get no relocation.
  For now `config.yml` lists every function `main` reaches this way in `force_active` (found by
  following the stack spills by hand), so the linker doesn't strip them. `main` also reaches some
  `.data` near 0x80250100 this way (base `CourseCharaVideoMaskTexPalette + 0xE0000`), which will need
  the same once that data is split. Proper fix: `add_relocations` in `config.yml` for each pair, or decompile `main`.

## Compiler

- Game code is GC/1.0, 1.1 or 1.2.5 (not 1.2.5n, not 1.3+). Using 1.2.5 for now. Look out for any
  function that matches on one of these but not the others.
- **`OnMusicStreamStatusFetched` (0x8003E260)** has a dead `0 > x` comparison and spills `result` to a
  0x18 stack frame. Closest attempt: a local `MusicStreamStatus st; st.word = result; Music.audioStatus = st;`
  and a dead `if (st.word < 0) {}`, but the dead compare, its registers and the stack slot still differ (see wrMusic.c).

## Decomp

- **wrSetCourse.c** (course layout from the .env file, course-out buoys and their grid, area checks): 20 of 30 functions match, ignoring symbol names; the TU stays `NonMatching`.
  Close: `LoadStuntRingsFromBlock` and `InitRaceLayoutFromEnvFile` differ by registers in a few lines, `InitJumpQv` and `AdvanceQvTexAnim` too.
  `AdvanceQvTexAnim` has an `addi r9, r3, 0x44` for the address of the timer that our source doesn't produce.
  Mostly registers, with the right structure: `InitBreakables`, `InitBuoys_800c0688`, `BuildCourseOutBuoyGrid`, `AddCourseOutBuoys_ByDifficulty`, `LoadStuntLayoutFromBlock`.
  Least done: `LoadRaceBuoysFromBlock` (lap 1 is written differently from laps 2 and 3 in the original, and ours are one template).
  `#pragma auto_inline off` is a deduction: it matches the `bl`s in `FreeJumps` and `LoadStuntLayoutFromBlock`, but nothing else shows that it existed.
  `.sdata2` and the `.data` lists match the DOL; `.data` still needs the pointer tables checked at link time.
  `lbl_802E21A0` is one stray terminator before a list, unreferenced in the original; our table points at `lbl_802E21A0 + 1` to keep it (fabricated).
  `lbl_80171770` and the jump/OBB tables at 0x8033C1CC stay `extern`: their addresses are outside this TU's data.
  `Buoy.field27_0xd2` is now `short` in Ghidra (the original stores it with `li r0, -1`), and `include/wr/buoy.h` has it by hand until the next export.
  `wrGhost.c` declares `AdvanceQvTexAnim` with an `s32` second parameter, here it is `s16`; check which is right.
- **wrWater.c** (water level per lap, hull buoyancy): `UpdateWaterAndWaves` matches; the other three are not at 100%.
  `InitWaterAndWaves` has one register (`NumHumanPlayers` in r4 vs r0, so something in r0 and r3 interferes with it in the original); 6 minutes of permuter gave only noise at the same score, and neither an inline helper nor a `while` changes it.
  `ApplySubmergedHullKeelDamping` a few at the start (ours copies `lenSq` for `sqrtf`).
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
  rand functions match. `InitSinTable`, `MakeTRMtx`,
  `BuildAxisAngleRotationMtx`, `MTXLookAt2` and `Camera_MTXPerspectiveOffset` don't (see the TODOs in the source).
  Data is not split yet: `SinTable` (.bss), `ARCCOS_TABLE`, `randNext` and the .sdata2 constants.
- **wrSoundQueue.c** is linked (`Matching`).
- **quickView.c**: all functions and data match. Open questions before marking it `Matching`:
  - `lbl_805A4448` (0xF8 bytes of `.bss`) is passed to `BinViewInitDynamic`, which ignores it. Maybe
    used by the stripped `QvInit`/`QvInitDynamic`.
  - `VtxAttrTables` groups two 8-byte tables into a struct only because they're in `.data`, not
    `.sdata`. The real grouping is unknown.
  - The linker does strip `Stripped*` dummies (wrLoader links with them), so this is no longer a blocker.
- **wrLoader.c** is linked (`Matching`). Only `LoaderAddFile` and `LoaderIsQueueEmpty` are left; the
  loader thread (`LoaderInit`, `LoaderUpdate`, `LoaderDoneCallBack`) was stripped, so `LoaderThread` is
  never set and `LoaderAddFile` would always panic. The 0x5360 bytes before the queue (`lbl_80661440`)
  are probably the thread and its stack. The `align:32` on wrhudmap's `lbl_8033F5E0` is inferred from
  the padding.
- **wrReset.c** is linked (`Matching`). `SmthDvdCheckDiskFailed` is set by `QuitRaceToMenu` when it goes
  back to the menu (cleared every frame by `main`, polled by wrMemCard), so it may be a "quit requested"
  flag; not renamed yet.
- **wrGhost.c** (time attack ghost): all functions are at 100% except `UpdateGhostAnimal` (99.6%) and `DrawAnimalModel` (92.8%).
  `UpdateGhostAnimal` only differs in the callee-saved registers of a few pointers (`forward.x`/`forward.z`, `up`, `stuntState`) and in the unknown padding `_[0x4C]`: the original's `Mtx rot` sits at 0x24, ours is 8-aligned at 0x28.
  `DrawAnimalModel`: the original computes `numMtxs / 10` twice from one `mulhw` and loads the scene pointer twice; its batch loop keeps `count` in two registers.
  The TU is `NonMatching` until those two functions match.
- **wrBreakable.c**: all data, and every function except `ApplyImpactVelocityToFragmentsMaybe` (91%)
  match. `ApplyImpactVelocityToFragmentsMaybe`
  has a 0x40 frame saving r31 (ours 8 bytes) and different registers from the start, so the source
  shape is probably different (an inline with locals?).
  10 minutes of permuter (1920 to 1355) got closer by putting `objIdx` and `mirror` in a stack
  array (`s16 v[2]`): noise, but a hint that the original keeps some locals on the stack. Some point arrays are longer than any
  definition uses (tfence, wallbrN, Icewall3, breaktable), probably points of removed types.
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
- **wrRumble.c**: all functions match except `StartTurboRumble`. The original has
  `bne set; blr` for the `RacePhaseMaybe != 0` check, ours `beqlr`. Every if/return/else shape, a
  switch, an inline, and about 35 minutes of permuter over two runs (best score 100, all noise) didn't help.
- **wrhudmap.c**: all functions and data written; everything matches except register allocation in
  `DrawMiniMap`'s arrow position math (f1/f3/f5/f6 temporaries). Its frame needs two float locals
  (`centerX`/`centerZ` are a guess). About 35 minutes of permuter got 5700 to 3590, with noise only
  (temps, `inline_fn`s, comma expressions). `lbl_80691E40` (map y offset, set by wrStatus) not renamed.
- **wrPad.c**: `ResetControllerAssignments` and `CopyPadsToPlayerInputs` match, and the `.bss`/`.sbss` layout matches.
  `PollPadsAndMapControllers` only differs in the volatile registers of its auto-assignment loop (see the TODO there).
  `PadStatus` and the `Button*Bitfield` arrays are at the start of `.bss`, outside wrPad's range: maybe common `.bss`, owner unknown.
  `PlayerPadIdxMaybe[n]` is always set to `n`, so its purpose is unclear.
- **wrjetskishadow.c**: `InitJetSkiShadow` and `FreeJetSkiShadow` match, and the data layout matches.
  `RenderP1JetSkiShadowTexture` differs only in three registers of its last draw loop (see the TODO there).
  It is not a shadow: it renders P1's jetski into the reflection texture.
  Every object in its `.bss`/`.sbss` must be global for the layout to match, even ones only this file uses.
  `lbl_80691DD8` (a `GXColor`, the copy clear color set by wrWeather) lives here although this file never uses it.
- **wrTransition.c**: all data and five functions match. `ScreenTransition1_GradientWipe` and `ScreenTransition2_ConvergingImages` are frame-only (the original frames are 8 bytes bigger).
  Every `.sbss` object must be global, declared in reverse address order, like wrjetskishadow.
  The TPL has one texture, but ConvergingImages loads `WaveMaskTexObj[0..3]`, reading past it into wrjetskidraw's `.bss`: probably a leftover transition.
- **wrSaveData.c**: all four functions match.
  The record tables are `[course][rank]` arrays (`TimeRecord x[10][3]`): with `[i * 3 + j]` indexing MWCC does not strength-reduce them into pointer steps.
  `ResetGameDataToDefaults` has an unexplained `PAD_STACK(0x10)`.
  The default record tables are generated into `wrSaveDataDefaults.h` as pooled `static const` arrays (they come out as `...rodata.0`).
  Its `.rodata` is split and matches byte for byte.
  It defines no other data: the records, settings and flags it touches are owned by other TUs.
  `TimeRecord` and the save buffer offsets are unverified guesses at the layout.
- **wrMusic.c** (background music streamed from disc through the AI stream): 21 of 25 functions match.
  The state is one `.bss` blob (`MusicStream`, symbol `FileIdxToDvdEntry` in symbols.txt) that only this TU touches.
  `OnMusicStreamStatusFetched`, `RegisterMusicTrack` (frame 8 bytes too small), `PlayMusicStream` (registers) and
  `FadeOutMusic` (one extra dead volatile load) do not match yet (see the TODOs in the source).
  For `PlayMusicStream`, declaration order changes nothing, and 6 minutes of permuter gave only noise that moves or repeats stores.
  `UpdateMusicFadeOutAndStop`, `UpdateMusicStream` and `ShutdownMusicStreamBlocking` have a `PAD_STACK(8)`: all three inline `OnMusicStreamCancelled(0, NULL)`.
  A named `s32` local passed as the result argument gave the same frame, so the cause is probably in that inline.
  Data is not split to `.data`/`.sdata` completely: `MusicFileDefaultVolumes` (a pointer in `.sdata`) belongs to the sound code before it.
- **wrStream.c** (disc streaming through a MusyX stereo stream, ADPCM or PCM): 15 of 16 functions match.
  `StreamOpen` matches with an `s32 volume` parameter, `volume = (u8)volume;` and a `size` local for the second `memset`: these are the plainest spellings found, not proven (a `u8` local for the volume also matches).
  `SetStreamVolume` only matches with an `s32` parameter: with `u8` MWCC folds `volume < 0` away.
  `AdpDecodeStereo` (122 lines): the logic is right, the original frame is 0x38 bytes bigger and it advances `outL`/`outR` on every sample.
  The two `AdpDecodeNibble` calls are a `static` helper: it is the only way `AdpClampSample` stays a `bl` (the calls come out of an expansion, pass 1, and `AdpClampSample` is over that budget).
  `StreamState` (`.sbss`) and the `.text` are split; no other data.
  `StreamPcmReadCallback` re-reads a looping PCM file with `StreamAdpReadCallback`, probably a copy-paste bug in the original.
- **Dolphin SDK**: base, os, db, mtx, ai, ar, dsp, gx and some card files match on code (see SDK sources in `docs/matching-notes.md`).
  None are linked yet: their `.data`/`.bss`/`.sdata`/`.sbss`/`.sdata2` ranges aren't split.
  dvd, vi, pad and most of card differ from dolsdk2001: port pikmin's GPIE01_00 versions (vi has `VERSION_GPIE01_00` code).
  EXIBios.c, SIBios.c and dvderror.c have no source yet (pikmin has `exi/EXIBios.c`, `si/SIBios.c`).
  `C_MTXLookAt` is named like in melee's and ac-decomp's maps; the 2001-05 SDK calls it `MTXLookAt`.
  Ghidra has no functions at the OSUartExi addresses (0x8010F620-0x8010F870).
- MusyX functions are named `SndWriteFlag`, `SndFXKeyOff`... in our symbols, but the real API is
  `sndWriteFlag`... (refs/MusyX/MusyXSDK_1.5/include/musyx.h). Library names should be kept exactly.
- **wrReward.c**: all functions match except `RewardStateInit` (86%).
  `RewardStateInit`: the frame is 8 bytes small, the saved registers are rotated, and the original passes the `JetSkis` base in r3 without a `mr`.
  Its `character` clamp copies an `extsb`'d byte (`lbz r3; extsb r3, r3`) into a second variable; `s8`, `int` and ternary spellings did not fix it.
  Its `.data` (step frame tables), `.sbss` and `.sdata2` are split and defined in the source; the trailing 4 bytes of `.data` and `.sdata2` are padding.
  `lbl_8016E870` (announcer timings, only used here, but its `.rodata` bounds are unclear) and `lbl_8016DD08` (shared with wrRaceLogic and wrResult) are still extern.
  `RewardOverlayDraw` has an unexplained 8-byte local (`u8 _[8]`) after `color`.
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
  `DrawFreeRoamMapMaybe` (96%): 4 unknown bytes of stack between `color` and `proj`, and the original schedules the `pos.x` / `pos.y` division differently.
  `UpdateFreeRoamMapIconRotation`, `DrawFreeRoamCompass` and `DrawJetSkiGroundTracks` each have 4 unexplained bytes at the low end of the frame (`PAD_STACK(4)`): maybe one common cause.
  `.data`, `.sdata`, `.rodata` and the `.sbss` layout match; `.bss` and `.rodata` are 4 bytes short of the split only because of trailing alignment.
  `FreeRoamMapBoundsArray` is a fabricated name for the 9x4 floats after the path table.
  The old `lbl_806579C8` is two statics: a `DVDFileInfo` and the six map `GXTexObj`s (`symbols.txt` updated).
- **wrLighthouse.c** / **wrViewport.c**: every function matches in code except `DrawLighthouse` (the matrices sit 4 bytes lower than in the original).
  `UpdateLighthouseBeam` and `DrawLighthouseGlare` have big unexplained frames (`PAD_STACK(0xAC)`, `PAD_STACK(0x78)`): maybe leftover locals of copy-pasted code.
  The two files were one split; the `.bss` pool base of the viewport functions (0x80658C58) showed that they are a separate TU.
  `wrViewport.c` is a guessed name.
  `ScreenQuad` (24 bytes of `.data`, 32-aligned, between the lighthouse tables and the strings) is not used by any function we have; it is probably a leftover or belongs to a stripped function.
  `LighthouseCourseSkyPairs` has 13 pairs but `InitLighthouseEnabled` checks only 12, so (course 7, sky 3) never enables the lighthouse.
  Neither is marked `Matching` yet: the `.data` is 2 bytes short only by trailing alignment, but `DrawLighthouse` and the frames differ.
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
- **wrCredits.c** is linked (`Matching`).
  `CreditsUnusedCounter` is only incremented, never read.
  `lbl_80691100` (set to start the wave background's fade out) and `lbl_80691102` (0 when it is done) belong to waveBG.c; their exact meaning is not checked.
  The abs in `CreditsStateUpdate` is spelled `(dx ^ (dx >> 31)) + ((dx >> 31) & 1)`, the only spelling tried that gives the original's code.
- **wrOpening.c** (the course intro: side panel, announcer voice lines): 9 of 10 functions match, and every data section is split and matches the DOL byte for byte (`.rodata`, `.data` and `.sdata` are short only by trailing alignment).
  `OpeningStateInit` differs in one store: the original writes `OpeningVoiceLines[1]` as `0x4(r31)`, ours as `0x0(r29)`.
  The local `lines` is a guess: without it the other voice line stores also go through `r26`-`r29`.
  Its frame has 0x18 unexplained bytes (`u8 _[6]`, `PAD_STACK(0x12)`), which may point to a missing inline.
  `DrawOpeningTimeAttack` and `DrawOpeningStuntMode` each have `PAD_STACK(4)`.
  `UpdateOpeningPulse` and `DrawOpeningMultiplayer` are inlined helpers with fabricated names; the linker should strip their bodies, which is not checked yet because the TU is not linked.
  `OpeningPulse` is written but nothing reads it.
  `DrawOpeningStuntScore` starts drawing at `text[n]`, which is never written: probably a bug in the original.
  The names of `waves`, the voice line tables and `OpeningStartSfx` are deductions from how they are used.
- **wrParticle.c** is linked (`Matching`).
  Its `.sdata2` has its own `1.0f`, `0.5f` and int-to-float double, and the same constants come again from 0x80693B10, so the old split was two TUs.
  `wrParticleTypes.c` is a guessed name.
  `UnknownEmptyParticleFunction` is in the second TU because it is the rain descriptor's init callback, which proves nothing.
  `ps = &ParticleSystems[i];` before the first NULL check in `PSCreate` is the only placement tried that gives the original's registers, and it is an odd place for it.
- **wrParticleTypes.c** (rain, snow, tumbling particles, jetski sparkles, fireworks, splashes): 6 of 20 functions match.
  The rest have a `TODO` each, and they are not linked.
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
- **wrAudioVisualizer.c** (the sound test visualizer, its FFT and the sound test cheat): 3 of 22 functions match, and `.rodata`, `.sdata` and `.sdata2` match the DOL (short only by trailing alignment).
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
