# Linking a TU

The steps from all functions at 100% to a linked TU (melee wiki, Guide-to-Linking-TUs).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

1. All functions at 100%.
   If they are and `.text` still isn't, the function order is wrong.
   objdiff scores each function alone, so check the order of the linked ELF with `powerpc-eabi-nm -n` against symbols.txt (wrjetskidraw had three functions out of place with every function at 100%; wrAnimData had SampleYawOnlyAnimToPoseSlot before BuildRegularPoseDolphinMode, where the original has it after BuildPoseFromAnimWithArmIK).
2. Remove unused declarations or includes that emit data.
3. Split the TU's data sections in splits.txt and map our symbols to the originals in objdiff.
   Every section our `.o` has needs a split, `.rodata` and `.sdata2` too: without one, the TU's constants are linked twice, once from our `.o` and once from the auto-split file (wrRiderCpu and wrRiderReward: `.sdata2` 0x60 too big, and a `multiply-defined` error for a non-static `.rodata` table).
   Find the ranges with the tools in [Splitting data](#splitting-data), or from the `lbl_` constants the TU's `build/GWRE01/asm/<unit>.s` references, compared with `objdump -h` of our `.o`.
   A section that our `.o` lacks, or that is shorter than the range, can be objects the TU only declares `extern`, which still come from the auto-split file: define them in the TU (wave.c's `WavePatchScale*` floats in `.sdata`, wrMain.c's ten `.sdata` objects from `RiderDrawnDrawSyncTokens` to `DiscErrorColors`, before its `"WRdata"` literal, and the 90 `.sbss` globals of wrMain.c, wave.c and waveBG.c, which came out in the original's layout once defined in reverse address order).
   Read each object's size and bytes from the DOL, not from the `extern` declaration: wrMain's `RiderDrawnDrawSyncTokens`, declared as one `u16` and read as `(&RiderDrawnDrawSyncTokens)[PlayerWindowToRender]` in wrjetskidraw.c, is 8 bytes, the four draw sync tokens `0xB004` to `0xB007`, one per player window, so it became a `u16[4]` with no change to the code.
4. Put data in the right section (`const`, size) and in the right order: see "Which section" and "Order of objects in a section" in [data-and-sections.md](data-and-sections.md).
   objdiff pairs data by name, so a data section can score 100% before the link with its objects in the wrong order, and only the DOL hash shows it.
   So before the link, compare the offsets in `powerpc-eabi-nm -n` of our `.o` with the addresses in symbols.txt, section by section.
   The order rules that trip us up most:
   - **`.sbss` globals come out in reverse declaration order, used or not.**
     Declare them from the highest address to the lowest, as wrNameEntry.c and wrMemCard.c do.
     A list declared in address order comes out exactly reversed (wrMemCard: all 37 `.sbss` globals).
   - **`.bss` puts every `static` before every global.**
     Making one object global (because another unit uses it) moves it after the statics; the statics declared after it then have to become global too, or move.
     Seen here: wrMemCard's `ScreenPlaneProjMtx` and `ScreenPlaneViewMtx`, used by wrNameEntry.c, and the five `CARDFileInfo`s after them.
   - `.bss` globals go in order of first use, not of declaration.
5. If `.data` comes out short by the padding before the next file, the next file's first object is aligned: add `align:32` (or whatever fits) to it in symbols.txt (wrLoader: `lbl_8033F5E0`).
   Seen here also: `align:16` on wrBuoy's `BuoySizesPerCourse` after wrRiderReward's `.data`, and `align:8` on `lbl_80693308` after its `.sdata2`.
   When the next file is already linked, the alignment goes in its source: a vertex array passed to `GXSetArray` is `ATTRIBUTE_ALIGN(32)` for the GPU, as in wrWeather's `FishSplashTexCoords` (wrTutorial's `.sdata` ended 12 bytes before wrLighthouse's `LighthouseGlareTexCoords`, which then needed it).
   A split only a few bytes longer than our section often needs nothing: wrWater's `.data`, `.bss`, `.sdata` and `.sbss` are 2 to 4 bytes shorter than their splits, and the DOL hash passed with no change (the next objects are at 8-byte boundaries, which the default alignment reaches).
   The same for wrReplay's and wrRiderStuntPose's `.sdata2`, 4 bytes shorter than their splits: both linked with no change.
   The same goes for `.bss`: when every pointer after a newly linked TU is off by the same small amount, align the next file's first object (dvdlow: `tmpBuffer`, a −0x10 shift).
   A symbols.txt size that includes that padding has to shrink too: hw_aramdma.c linked with `aramStreamBuffers` at 0x400 (dtk had 0x408) and `align:32` on hw_dolphin.c's `DspTask`, after its `static` `.sbss` declarations were put in the original's address order.
   A gap with no symbol at the end of a section, before a next file that is already linked, is the TU's own unreferenced data: wrWeather's `.bss` had 0x30 bytes after `LightningBoltVerts` and its `.sbss` 8 bytes after `WeatherBinARAMAddr`, and the linker closed both until wrWeather.c defined them (`u32` arrays with a `TODO`, the `.sbss` one in `force_active`, which the `.bss` one didn't need).
   In `.data` such an object was initialized: JP's wrMain.c ends with 15 zero bytes before wave.c, which a `static u32 [3] = { 0, 0, 0 }` at the end of the file gives (an uninitialized one goes to `.bss`), and the section is addressed through a pooled base, so the linker keeps it.
   A next file at a 32-byte boundary after such a gap doesn't mean that the linker padded the section's end to its alignment: wrTransition's `.sdata`, 32-byte aligned, ends at 0x80690D08 in GWRE01 and the next file's `NumJumpTypes` starts right there.
   An unreferenced object in the middle of a section is stripped too, and every object after it moves down: wrCourse.c's fabricated `lbl_806916BC`, before `CourseCenterXZ` in its `.sbss`, needed `force_active` (the DOL differed only in `r13` offsets 4 bytes low).
   An `.sbss` object is at most 8 bytes, so a larger unreferenced gap there takes several: image.c's 0x1C bytes between `Menu2DYOffset` and `HudDataFile` are four `force_active` placeholders.
   A zero word in the middle of `.data` that nothing references, before an object at an 8-byte boundary, is not an object but a TU boundary, since each TU's section starts 8-aligned.
   A 4-byte object in `.data` can't come from C anyway: MWCC puts objects and string literals of 8 bytes or less in `.sdata`, and jump tables are 4-aligned, the same in GC/1.0, 1.1 and 1.2.5.
   An unreferenced global put before the jump table to move it to an 8-byte offset doesn't help either: the linker strips it and packs the table at 4.
   Seen here: wrAnimData's 4 zero bytes at 0x802BD014, before SetRiderJointModesForAnimFrame's nine jump tables; with that function in a TU of its own (fabricated name wrRiderJointModes.c), wrAnimData.c linked.
6. If the TU emits a second copy of a constant like `0.0f`, `1.0f` or `0x4330000080000000` (int to float), it is probably two TUs.
7. Change `NonMatching` to `Matching` in configure.py, run ninja; `ninja diff` explains link failures.
   If the link fails with `undefined:` for a symbol inside your TU's range, there are two common causes.
   Either the data split is too large and the symbol belongs to the next file: shrink the split (vi: `DemoPad`, used by DEMOPadInit).
   Or a value in some binary blob looks like a pointer into your range: add `noreloc` to the blob in symbols.txt and delete the false label (dvd: `lbl_80668045`, from `CourseCharaVideoMaskTexPalette`).
   If the link still fails with the blob referencing your TU's object (`undefined: 'RainDropletSlots'`, referenced from `OpeningTexPalette`), `noreloc` didn't stop the relocation: add the blob's range to `block_relocations` in config.yml with `source:` and `end:` (wrRainDroplets: the three texture blobs at 0x80173DA0..0x802009C0).
   When the link fails, `sha1sum` still checks the previous `main.dol`, so read ninja's output and don't trust a hash from a failed build.
   If only `.sdata2` differs, in the order of a few constants, the source uses them in another order: MWCC pools literals by first use, but not always in source order, so try the permutations against the hash (wrRainDroplets: `(d > 25.0f) + (d > 64.0f) + (d > 121.0f)` matches, the order `121, 25, 64` that the pool shows does not).
8. Generate big data tables with `tools/dump_data.py` (wrBreakable: 13 KB of point arrays and definitions with pointers).
   Name the objects in symbols.txt first, so pointers come out named.
   Check the result by comparing `objcopy -O binary -j .data` of our .o against the DOL bytes; only the pointer fields (unrelocated in the .o) and the trailing padding should differ.
   Opaque binary blobs with no pointers (embedded TPL textures) are extracted by dtk instead, as melee, ac-decomp, tww and SFA do: add the symbol to `extract:` in config.yml with `header_type: raw`, and write `static u8 Name[size] ATTRIBUTE_ALIGN(32) = { #include "assets/Name.inc" };`.
   dtk writes the header to `build/GWRE01/include/assets/` and the file itself to `build/GWRE01/bin/assets/` (wrTransition's `WaveMaskTexPalette`, wrhudmap's `MiniMapArrowTexPalette`).
   Data with typed values (floats, structs, pointers) stays C: small tables in the .c, big ones in a typed `.h` next to it, included where the data goes (`wrBreakableFrags.h`, `wrBreakableDefinitions.h`).
9. If a linked TU still counts as unmatched data, the target's symbols are probably `lbl_` or `jumptable_` labels and merged string blobs, while ours have real names and per-string `@N` symbols.
   `dtk dol apply config/GWRE01/config.yml build/GWRE01/main.elf` imports the linked ELF's symbols.
   It rewrites all of symbols.txt, so keep only the ranges you want, drop its `...data.0` labels, and delete the old auto-named blobs that now overlap.
   It keeps the old `lbl_` labels next to the imported objects, and the next `dtk dol split` then fails with `Symbol streamInfo (0x806773E0..0x80678BE0) overlaps with symbol lbl_80678087`.
   Keep `@stringBase0` (an `.rodata` string pool of MSL): our ELF has it too.
   It needs no source change, and the DOL hash still passes (MusyX, MSL_C, Runtime and TRK data).
   The `extab`/`extabindex` of a MusyX unit whose `.o` has `static` functions that the linker strips can't count as matched: our `.o` has their exception entries and the DOL doesn't (s_data.c: 25 functions in the `.o`, 8 in the DOL).
10. If the DOL comes out short, the linker stripped functions nothing relocates to.
   Compare symbol addresses with `build/binutils/powerpc-eabi-nm.exe build/GWRE01/main.elf`, and add the stripped ones to `force_active` in config.yml (wrIntroMovie: called only through `main`'s state table).
   Such entries can go once the referencing TU is linked, since its own `.o` has the relocations that dtk missed: the 24 state functions of `main`'s table left `force_active` when wrMain.c linked (`add_relocations` in config.yml stays, for the target's split of `main`).
11. If every function is at 100% and the DOL hash still fails, check whether the TU's split has `extab`/`extabindex`.
   Our default flags have `-Cpp_exceptions off`, which emits none.
   Seen here: all MusyX TUs have them, so `MusyXLib` in configure.py uses `-Cpp_exceptions on` (hw_memory.c: hash failed with it off, passes with it on).
## Splitting data

A TU's data sections can be split before the TU links, and objdiff then counts them; the same tools find the splits of step 3.
`tools/data_survey.py` lists, for every unit that isn't complete, each data section as `ok`, `pad N`, `diff`, `no-target` (our `.o` has it, splits.txt doesn't) or `no-base`.
objdiff counts a data section as matched only when the whole section matches.

### Finding the range (`no-target`)

- With named objects in symbols.txt, the start is the address of any of them minus its offset in our section, and every named object must agree.
- Initialized sections with no named objects (most `.sdata` and `.sdata2`): `tools/locate_data_splits.py` searches the linked ELF for our bytes, with the words our `.o` relocates masked, between the splits of the units before and after.
  Check that only the unit's own code references the range it finds (wrAnimal's `.sdata` holds anim name strings that only its `.data` points to), and end the split at the next symbol when only padding is between (dtk rejects a split whose following auto split starts unaligned).
  Where the bytes aren't found, our objects are in another order or missing: wrStatus declared `MultiPlayerBorderQuadCounts` before the arrays that precede it, and wrMainMenu only declared `DefaultForecast`, `NextMenu` and `MenuMovieDimAlpha` as `extern`, which the original defines in its `.sdata` (initialized data is in definition order, with each string literal at its first use).
- A `.bss` has no bytes to compare, so check its range against the code and the neighbouring splits.
  A unit's code addresses its `.bss` from the pool base at the section's start, so the base tells where the section starts.
  Seen here: dtk had wrRaceLogic's `.bss` start 16 bytes before `PendingTurboMeterGain`, the base its code adds its offsets to; those 16 bytes were wrCamera.c's unreferenced last global.
  Past our last object, bytes up to the next 32-byte boundary are alignment padding (wrRiderPose's split ran 0x18 past our 0x350 bytes, to the next unit's object at 0x805B0B98 + 0x350 rounded up).
  More bytes that no code references are the unit's own unreferenced objects: wrBuoy's 0x2400 bytes after its last object are `u32 lbl_80616BE4[0x900]` with a `TODO`, a global, because a `static` goes before the globals (see "Order of objects in a section" in [data-and-sections.md](data-and-sections.md)).
- Objects that a TU only declares `extern` are in none of our `.o` files, so `data_survey.py` doesn't list them: they stay in dtk's auto-split units (`auto_generated` in report.json).
  A range in one belongs to one of the units between the splits before and after it in link order, and the code that references its symbols tells which.
  Position decides when the users don't: wrjetski's `.sbss` is two globals that only other units read, between wrBreakable's split and wrMainMenu's globals.
- dtk rejects a split that ends inside a symbol; when the symbol runs less than 8 bytes past our end, it is padding: shrink it.
- A split must leave no gap without symbols before the next split, or the linker closes it and the DOL hash fails.

### Naming the target's objects

objdiff pairs data symbols by name and scores a section by the pairs that match, so dtk's blobs (`lbl_80397F40` where our `WaveBGParticles` is, a `WaveBGStartTexObjs` of 0x3D0 that swallows the next ten arrays) leave a section unmatched even when its bytes are right.
`tools/import_unit_symbols.py --literals` gives the target our objects' names and sizes in symbols.txt.
For each of our named objects and `@N` literals at split start + offset: the dtk symbol at that address takes our name and size and keeps its other attributes (`noreloc`, `align:`); a dtk blob that runs into it ends where it starts; a dtk label inside it goes.
`@N` names need `scope:local` (they repeat across units, as the linked units' already do), but named objects keep their scope: wrMemCard.c has `static` `ScreenPlaneProjMtx` and `ScreenPlaneViewMtx`, which the linked wrNameEntry.c uses through `extern`, so the original had them global.
A real name that differs from ours (Ghidra's `AspectRatio` for one of our `@N` constants) is left alone, and so is a section where one of our objects would cut a `jumptable_`, whose addresses dtk takes from the code: there our offsets are wrong (wrMemCard's `.data`, 0x80 short).
Data words that look like pointers make false labels that block the import and later splits: `noreloc` on them removes the labels (wrSetCourse's `OuterRedBuoysBigWave`, pairs of `s16`, had made `DiscErrorMsgTexPalette_80181440` and a false 0x322AB blob in wrEffects' `.bss`).
After the import, check the padding again (below): the import can leave a new last label over it (wrBuoy's `lbl_802C8BE0`).

### Padding (`pad N`)

The only difference is the padding before the next unit, which dtk's last symbol covers: end that symbol where our section ends (in linked units the padding is outside every symbol, as wrCamera's `.data` shows).
But check that the gap is really at the end and not a zero word before an object, which is a TU boundary (wrAnimData's `.data`, see step 5).

### Bytes that differ (`diff`)

- A `.data` whose only differences are relocations into its unit's unsplit `.sdata` matches once that `.sdata` is split (wrAnimal's `TutDolphAnimNames`, wrStatus, wrMainMenu).
- objdiff doesn't score where a jump table's entries go, so a case label on the wrong case leaves its function at 100% and only the `.data` unmatched: `tools/check_jump_tables.py` compares them (wrAnimal's InitAnimalsFromAnimalBuoys had `case SHARK:` for `case SWORDFISH:`).
- `.sdata2` constants in another order come from the compile order (see "`.sdata2` constants and compile order" in [data-and-sections.md](data-and-sections.md)); `tools/sdata2_order.py` shows where.
  wrRaceLogic's came in order once its `static inline` IsWithinLine became plain `static`, compiled before UpdatePlayerRaceProgress; wave's needed a stripped dummy function for one `0.0` (see "A constant that only a late function uses" there).

## An `Equivalent` TU

`Object(Equivalent, ...)` links a TU whose functions don't all match, but only in `--non-matching` builds; the normal build still uses the original's code for it.
A function may stay nonmatching there when it does the same as the original: `tools/asm_equiv.py` proves a register-only diff, and `tools/tree_diff.py` shows that a reordered one computes the same values.
`tree_diff.py` names a load by its address only, so then run `tools/memorder.py`, which also checks that each load reads after the same stores as in the original.
Seen here: it found `main` reusing `NextGameState` in its RACE and REPLAY cases where the original reloads it, and no store to it can come in between (only main-loop code writes it).
Then build with `configure.py --non-matching`, compare the DOL with the original byte by byte, and map each differing byte to its function: every one must be in the nonmatching functions.
When a nonmatching function has another size, everything after it moves, so compare the two `main.elf` function by function instead, with the targets of calls compared by name and the 16-bit immediates of address loads masked.
A `--non-matching` build into its own directory (`--build-dir build_nm`) rewrites `build.ninja` and `objdiff.json`: run plain `configure.py` after it.
When the TU's `.sdata2` isn't split, our constants are linked in our order: one constant out of place moves every constant after it, and every function that loads one differs in its `@sda21` offsets.
So put the constants in the original's order first (see [data-and-sections.md](data-and-sections.md)).
Seen here: wrMainMenu had over 1300 differing bytes in 70 matching functions until three fabricated `static` helpers put its 30.0, 255.0f, 90.0f, 60.0f and `white` initializer where the original has them; then only its six nonmatching functions differed.
Last, boot the DOL in Dolphin (copy it to `../GWRE01 modded/sys/`) and run each nonmatching function.
