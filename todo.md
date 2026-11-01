# TODO

## Splits

- **soundstack.c may be two files.** It currently covers `AXFXAllocFunction` .. `FreeCourseSrmData`
  (0x80036AA0-0x8003D848): core sound (`InitSound`, `UpdateAudio`, sound archive, `LoadSoundStateStack`)
  and game sound (`SetWeatherSoundParams`, racer sfx, Dgn groups, rain sfx, course SRM).
  `tools/score_tu_boundaries.py` finds no boundary between them; the best spot, `SetWeatherSoundParams`
  (0x80039488), has 13 crossings and 13 inversions. Revisit once some of it is decompiled.
- **`SetFogTypeOnly` (0x80044F6C)** is at the end of `quickView.c`, but could be the first function of
  `binView.c`. Neither the data nor the callers decide it.
- Only `.text` is split for game files (except wrSoundQueue.c, quickView.c, ptclObj.c, wrLoader.c, wrReset.c, wrRumble.c, wrhudmap.c, wrIntroMovie.c, wrBreakable.c, THPDraw.c and wrjetskishadow.c, wrTransition.c, wrSaveData.c, wrReward.c, wrGroundTracks.c and wrFreeRoam.c and wrSpatialSound.c, which have their data too). `.data`/`.rodata`/`.bss`/`.sdata`/`.sbss`/`.sdata2` ranges are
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
  0x18 stack frame. Closest attempt: `AudioStatus s = *(AudioStatus*)&result; M.status = s; ...`, but
  the dead compare and the register allocation still differ.

## Decomp

- **wrSoundQueue.c** is done except for register allocation in `UpdateSoundQueue`.
  Once it matches it can be marked `Matching` (it only owns `.bss` `VoiceSfxQueue`).
- **quickView.c**: all functions and data match. Open questions before marking it `Matching`:
  - `lbl_805A4448` (0xF8 bytes of `.bss`) is passed to `BinViewInitDynamic`, which ignores it. Maybe
    used by the stripped `QvInit`/`QvInitDynamic`.
  - `VtxAttrTables` groups two 8-byte tables into a struct only because they're in `.data`, not
    `.sdata`. The real grouping is unknown.
  - The linker does strip `Stripped*` dummies (wrLoader links with them), so this is no longer a blocker.
- **ptclObj.c** is linked (`Matching`).
- **wrLoader.c** is linked (`Matching`). Only `LoaderAddFile` and `LoaderIsQueueEmpty` are left; the
  loader thread (`LoaderInit`, `LoaderUpdate`, `LoaderDoneCallBack`) was stripped, so `LoaderThread` is
  never set and `LoaderAddFile` would always panic. The 0x5360 bytes before the queue (`lbl_80661440`)
  are probably the thread and its stack. The `align:32` on wrhudmap's `lbl_8033F5E0` is inferred from
  the padding.
- **wrReset.c** is linked (`Matching`). `SmthDvdCheckDiskFailed` is set by `QuitRaceToMenu` when it goes
  back to the menu (cleared every frame by `main`, polled by wrMemCard), so it may be a "quit requested"
  flag; not renamed yet.
- **wrBreakable.c**: all data, and every function except `ApplyImpactVelocityToFragmentsMaybe` (91%)
  match. `ApplyImpactVelocityToFragmentsMaybe`
  has a 0x40 frame saving r31 (ours 8 bytes) and different registers from the start, so the source
  shape is probably different (an inline with locals?).
  10 minutes of permuter (1920 to 1355) got closer by putting `objIdx` and `mirror` in a stack
  array (`s16 v[2]`): noise, but a hint that the original keeps some locals on the stack. Some point arrays are longer than any
  definition uses (tfence, wallbrN, Icewall3, breaktable), probably points of removed types.
  `BreakableDefinition` fields 0x0-0x16 and 0x24/0x28 (sound ids?) are unknown.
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
  `GetTranslationMatrix` is the SDK's `MTXTrans` (mtx.c order and body); its neighbours `GetAxisRotationMatrix`, `GetRotationMatrixSinCos` and `GetDiagonalMatrix34` are probably `MTXRotRad`, `MTXRotTrig` and `MTXScale`, not checked yet.
- **wrSaveData.c**: `LoadGameDataFromSaveSlot`, `StoreGameDataToSaveSlot` and `SaveGhostToCard` match.
  `ResetGameDataToDefaults` has the right structure but the first loop (record copies) uses more callee-saved registers.
  The default record tables are generated into `wrSaveDataDefaults.h` as pooled `static const` arrays (they come out as `...rodata.0`).
  Its `.rodata` is split and matches byte for byte.
  It defines no other data: the records, settings and flags it touches are owned by other TUs.
  `TimeRecord` and the save buffer offsets are unverified guesses at the layout.
- **Dolphin SDK**: base, os, db, mtx, ai, ar, dsp, gx and some card files match on code (see SDK sources in `docs/matching-notes.md`).
  None are linked yet: their `.data`/`.bss`/`.sdata`/`.sbss`/`.sdata2` ranges aren't split.
  dvd, vi, pad and most of card differ from dolsdk2001: port pikmin's GPIE01_00 versions (vi has `VERSION_GPIE01_00` code).
  EXIBios.c, SIBios.c and dvderror.c have no source yet (pikmin has `exi/EXIBios.c`, `si/SIBios.c`).
  `C_MTXLookAt` is named like in melee's and ac-decomp's maps; the 2001-05 SDK calls it `MTXLookAt`.
  Ghidra has no functions at the OSUartExi addresses (0x8010F620-0x8010F870).
- MusyX functions are named `SndWriteFlag`, `SndFXKeyOff`... in our symbols, but the real API is
  `sndWriteFlag`... (refs/MusyX/MusyXSDK_1.5/include/musyx.h). Library names should be kept exactly.
- **wrReward.c**: `RewardStateEnd`, `RewardStateDraw`, `RewardOverlayInit`, `RewardOverlayFree`, `RewardOverlayDraw` and `RewardOverlayDrawQuad` match.
  `RewardStateInit` (registers, frame 8 bytes short), `RewardStateUpdate` (extra `mr r3`) and `RewardOverlayUpdate` (r0/r3 swap in case 3) don't.
  Its `.data` (step frame tables), `.sbss` and `.sdata2` are split and defined in the source; the trailing 4 bytes of `.data` and `.sdata2` are padding.
  `lbl_8016E870` (announcer timings, only used here, but its `.rodata` bounds are unclear) and `lbl_8016DD08` (shared with wrRaceLogic and wrResult) are still extern.
  `RewardOverlayDraw` has an unexplained 8-byte local (`u8 _[8]`) after `color`.
- **wrGroundTracks.c**: `InitJetSkiGroundTracks` and `FreeJetSkiGroundTracks` match (the data layout too, except `.rodata` and the `.sdata2` constants, which are not defined here).
  `DrawJetSkiGroundTracks` has the right structure and differs in registers and the frame (loop variables of the strip loop).
  `UpdateJetSkiGroundTracks` is a draft: the original keeps its loop counter on the stack and the pointers to `GroundTrackHullPointIdxMaybe` in registers, and has a 0xA0 frame (ours 0x98).
  The 8-bit mask of hull points is probably built by an inline, the `HullPointLeavesTrack` / `StartTrackRun` helpers are guesses.
  The `.bss` blob `JetSkiGroundTracksTexObj` was split into the ribbon arrays from how the code indexes them.
  The hull point indices are two separate 4-entry `.sdata` arrays (the second was `lbl_806906D8`), so the 8 indices are not one array.
  `lbl_8016DA20` (track texture per surface type) and `lbl_8016DA44` (texture coordinates) are `.rodata` that may be shared; not split yet.
  `JetSkiGroundTracksSource` is written but its readers (if any) are not checked.
- **wrFreeRoam.c**: all six functions written, `.text` and every data section split.
  `LoadFreeRoamMapTPL` and `EndFreeRoamMap` match.
  `InitFreeRoamMap` and `UpdateFreeRoamMapIconRotation` are close (loop base register, `cmplwi` vs `cmpwi` on the d-pad test, frame 8 bytes small).
  `DrawFreeRoamMapMaybe` and `DrawFreeRoamCompass` are unchecked m2c-based drafts (the order of the two int-to-float constants in `.sdata2` differs).
  `.data`, `.sdata`, `.rodata` and the `.sbss` layout match; `.bss` and `.rodata` are 4 bytes short of the split only because of trailing alignment.
  `FreeRoamMapBoundsArray` is a fabricated name for the 9x4 floats after the path table.
  `lbl_806579C8` is a `DVDFileInfo` followed by the six map `GXTexObj`s.
- **wrSpatialSound.c**: five of seven functions match (all but `UpdateSoundSpatialization` and `UpdatePositionalSounds`).
  Every data section is split and defined here: `.data` and `.bss` match byte for byte.
  `.sdata` and `.sbss` are 4 bytes short only because of trailing alignment (`SoundVolumeCurveBase` is an int in an 8-byte slot, `NumSoundInstances` is listed as 8 bytes).
  `.sdata2` is longer than the split: check which constants the code makes that the original doesn't.
  `SoundDefaultVolumes` (`.sbss` 0x80691258) belongs to another TU and stays extern.
  `InitSpatialSoundData` has `PAD_STACK(0x1C)` and `UpdatePositionalSounds` has `PAD_STACK(8)`: unexplained frame space.
  `UpdateSoundSpatialization`: the frame and all control flow match.
  The float code of the pan/rear-pan block differs (the original keeps `1.0f / dist` in a register and copies it with `fmr`, and reuses the `0.0f` it loaded for the `dist == 0.0f` test).
  `pan`/`rearPan` also land in other callee-saved registers than the original (r29/r31), and no declaration order or type changed that.
  `UpdatePositionalSounds`: the original unrolls the loop that closes the gap in `ActiveSoundInstances` with a signed counter and a `(n - 1) > 8` guard.
  Ours unrolls with a trip count (`int` counter) or an unsigned compare (`u32` counter, kept because it is closer).
  `is_loop_unrollable` in `refs/mwcc` says a signed counter with a non-constant start can't be unrolled, so the original counter or its start is something else.
  `best` (the nearest player) is in r6 in the original and in r0 here.
  `SoundInstance` field names (`maxDist`/`minDist`, `offsetX`) are guesses; `SoundListener` (0x154 bytes, one per human player) is probably a camera.
