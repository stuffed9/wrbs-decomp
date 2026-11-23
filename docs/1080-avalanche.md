# 1080 Avalanche as a reference

1080 Avalanche (`GTEE01`, GameCube, 2003) is the next game by NST, the studio that made WRBS.
The dump is in `../GTEE01`, and the analysis workspace (dtk config, generated tables, scripts) is `../1080-decomp`, see its `README.md`.
A Ghidra project of it, with the assert names and the names of shared WRBS functions applied, is `../1080-ghidra`.
It has no symbols or map either, but its `main.dol` ships with its `NSTAssert` messages, which WRBS doesn't have.

## What 1080 gives us

**Assert messages with expressions.**
529 strings like `NSTAssert Fail: gQvFileCtr < QV_MAX_ASYNC_READ &&"QvLoadFile: error, too many files!"`.
They name about 200 functions and show NST's local, global, field and macro names.
The full list is `../1080-decomp/tables/asserts.txt`.

**Source file names.**
The asserts pass `__FILE__`, so about 60 file names survive: `quickView.c`, `qvAnim.c`, `qvParticle.c`, `qvMesh.c`, `qvPatch.c`, `qvLight.c`, `qvGameObj.c`, `NSTMath.c`, `gamecube.c`, `main.c`, `crash.c`, `camera.c`, `replay.c`, `credits.c`, `menu.c`, `particle.c`, `shadow.c`, `results.c`, `countdown.c` and the 1080-specific ones.
`../1080-decomp/tables/1080_functions.tsv` gives each 1080 function its file (a `?` means it was inferred from the neighbours) and its assert name.

**NST's naming conventions**, in the 2002-2003 code base (WRBS's own strings already show some of them, like `setupDLListP`):

- Functions are TitleCase with a module prefix: `QvSceneLoad`, `QvMeshDrawIdx`, `NSTAlloc`, `SBdrInit` (snowboarder), `GexMatLibMatAdd`.
  File-local helpers are often camelCase: `calcTexAnimMtx`, `reallocNode`, `encryptData`, `strToData`, `avalInitMesh`.
- Globals start with `g` (`gGexSceneP`, `gTexPaletteP`, `gQvReadDone`), file statics with `s` (`sQvPatchMeshP`, `sQvPatchCommonP`).
- Pointers end in `P`, pointers to pointers in `PP`: `qvSceneP`, `bufferPP`, `filenameP`, `dataP`.
- Counts end in `Num` (`matNum`, `objNum`, `texMapNum`, `animNum`), indices in `Idx` (`matIdx`, `objIdx`), counters in `Ctr` (`gQvFileCtr`, `listCtr`).
- Macros are upper case with the module prefix: `QV_MAX_ASYNC_READ`, `QV_OBJ_INST_MAX_DL`, `GEX_OBJ_LOD_MAX`, `GEX_FLAG_FLOAT_POS`.
- Messages are `"FunctionName: error, ..."`, the same form as WRBS's surviving `OSPanic` messages.

These are a better guide for names that we invent than Ghidra-style names, but they are a convention, not evidence for a given name.

## Code shared with WRBS

`tools/cross_game_match.py` compares the two DOLs function by function (relocations masked).
About 270 WRBS functions are in 1080 byte for byte, but almost all are SDK, MSL, TRK and MusyX code.
The game code that carried over, with a match ratio of 0.75 or more:

- Sound: `wrSound.c` (`SetSoundOutputMode`, `SetMusicAndSfxVolume`, `AssignSfxVolGroups`, `ReadFromAram`), `wrSndArchive.c` (`OpenSndDataArchive`, `LoadSndFile`, `SndDVDReadSync`), `wrMusic.c` (`AddMusicTrack`, `PauseMusicStream`, `ResumeMusicStream`), `wrRaceSfx.c` (`EvalSfxCurve`), `wrAmbientSfx.c`.
  1080 loads the same kinds of files: `sound/snddata.obj`, `sfxvol.dat`, `groupoffsets.dat`, `*-state.stk`, `.dgn`.
- `wrStream.c`: the ADPCM stream player (`AdpPredict`, `AdpDecodeStereo`, `StreamCopyChannelSamples`, `StreamOpen`, `StreamFree`, `IsStreamFinished`) is nearly identical.
- The save password code in `wrMemCard.c`: `encryptData`, `DecryptData`, and in 1080 `dataToStr` and `strToData` next to them.
- `GetCubicBezier`, `CosSmoothstep` (`wrReplay.c`), `UnpackTexPalette`, `LoadFileCallback`, `DiscErrorSeekCallback`, `THPGX*`.

None of the shared sound and stream code has asserts in 1080, so it gives no new names there.
Matches of small functions (under about 0x40 bytes) are often generic stubs that match anything: don't trust them.

## Hints for WRBS

- **The password code moved to a library file after WRBS.**
  In 1080, `encryptData` (named by its assert), the function after it (WRBS's `DecryptData`), `dataToStr` and `strToData` are all in `NSTMath.c`, with vector and interpolation helpers.
  In WRBS they are in `wrMemCard.c`, not in a TU of their own: their `OSPanic` calls pass the same `"wrMemCard.c"` string as `MemCardInit` (the only copy in the binary, in the one string pool of the TU), and their line numbers (514 to 628) fit in order before `MemCardInit`'s 963 and `MemCardUpdate`'s 1825.
  So NST moved them out of the memory card code for 1080.
  1080's names are camelCase (`encryptData`, `dataToStr`, `strToData`), so the original name of `DecryptData` is likely `decryptData`, but neither game has a string to prove it.
- **QuickView changed a lot.**
  WRBS's `quickView.c`/`binView.c` load the older binary scene format; 1080's `quickView.c` uses the newer "Gex" format (`.geo`, `.mtl`, `.tpl`) with materials, TEV setups and object instances.
  Only `UnpackTexPalette` (`QvInitTexPalette` in 1080) and `LoadFileCallback` still match.
  1080's `LoadFileCallback` equivalent sits in `quickView.c` right before `QvLoadInit` and `QvLoadFile`, but WRBS's `LoadFileAsync` family doesn't resemble those (ratio about 0.2), so the loader was rewritten.
- **Assert style.** WRBS's surviving messages are `OSPanic(__FILE__, line, msg)` calls.
  1080's `NSTAssert(expr && "msg")` compiles to the same call, `if (!(expr)) OSPanic(__FILE__, __LINE__, "NSTAssert Fail: " #expr)`, with the message inside the stringized expression.
  WRBS may have had an early form that compiled out in release, which would explain why it has so few messages.
- The 1080 credits (`files/1080Data/Misc/credits.txt`) list the programmers SunTjen Fam, Sheldon Baines, Scott Bassett, Jonathan Johnson and Rory Johnston.
  1080 has `"(Talk to Sheldon)"` in an error message, like WRBS's `"Prasanna's private heap is empty"`.
