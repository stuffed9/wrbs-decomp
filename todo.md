# TODO

## Splits

- **soundstack.c may be two files.** It currently covers `AXFXAllocFunction` .. `FreeCourseSrmData`
  (0x80036AA0-0x8003D848): core sound (`InitSound`, `UpdateAudio`, sound archive, `LoadSoundStateStack`)
  and game sound (`SetWeatherSoundParams`, racer sfx, Dgn groups, rain sfx, course SRM).
  `tools/score_tu_boundaries.py` finds no boundary between them; the best spot, `SetWeatherSoundParams`
  (0x80039488), has 13 crossings and 13 inversions. Revisit once some of it is decompiled.
- **`SetFogTypeOnly` (0x80044F6C)** is at the end of `quickView.c`, but could be the first function of
  `binView.c`. Neither the data nor the callers decide it.
- Only `.text` is split for game files (except wrSoundQueue.c, quickView.c and ptclObj.c, which have their data too). `.data`/`.rodata`/`.bss`/`.sdata`/`.sbss`/`.sdata2` ranges are
  still needed before a game file can match.
- Several file names are guesses (any name without a file name string in the DOL). Only the names
  in `tools/find_tu_boundaries.py`'s `ANCHORS` are proven.

## Relocations

- **dtk misses relocations in `main` (wrMain.c).** `main` builds its game state table by spilling the
  `@ha` halves of function addresses to the stack (`lis r0, 0x800d` / `stw r0, 0x100(r1)`) and adding
  the `@l` half after reloading them (`lwz r4, 0x104(r1)` / `subi r29, r4, 0x4224`). dtk can't follow
  values through the stack, so those state functions (intro movie, opening, menus...) get no relocation.
  For now `config.yml` has `force_active: [IntroMovieInit, OpeningStateInit]` so the linker doesn't
  strip their TUs. Proper fix: `add_relocations` in `config.yml` for each pair, or decompile `main`.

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
  - Before linking: check that the linker strips the `StrippedQvInit*` dummies.
- **ptclObj.c** is linked (`Matching`). `DrawPtclObj` has an unused 4-byte local declared first,
  needed for the stack frame size; its type is a guess.
- MusyX functions are named `SndWriteFlag`, `SndFXKeyOff`... in our symbols, but the real API is
  `sndWriteFlag`... (refs/MusyX/MusyXSDK_1.5/include/musyx.h). Library names should be kept exactly.
