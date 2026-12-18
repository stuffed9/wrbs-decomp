# Other versions of the game

The decomp targets the US build, `GWRE01`.
The Japanese (`GWRJ01`) and European (`GWRP01`) builds and the US kiosk demo (`WR0925KUS`) are configured too, from the same source.
Their DOLs are in `orig/GWRJ01`, `orig/GWRP01` and `orig/WR0925KUS`, next to `orig/GWRE01`.
`WR0925KUS` is the Wave Race image of Sept 25 2001 on the kiosk demo disc `G99E01` (Oct 2001), which holds other games too; `tools/extract_tgc.py` extracts it.
Its own disc header says `GWRE01`, so it is named after the image's file name.

## Building

`configure.py --version GWRJ01` (or `GWRP01`, `WR0925KUS`) configures that build; the default is `GWRE01`.
`configure.py` passes the version to the compiler as `VERSION`, a number in the order that the builds were made, with names in `include/version.h`:

| Name | Value | Build |
| --- | --- | --- |
| `VERSION_JPN` | 0 | `GWRJ01`, Japan |
| `VERSION_USA` | 1 | `GWRE01`, USA |
| `VERSION_DEMO` | 2 | `WR0925KUS`, the US kiosk demo of Sept 25 2001 |
| `VERSION_PAL` | 3 | `GWRP01`, Europe |

Code that changed between builds goes in `#if` blocks, like in the TWW and AC decomps.
When the later builds kept a change, write it as a range: `#if VERSION >= VERSION_USA`, not `#if VERSION != VERSION_JPN`.

The game logic runs at 30 updates a second, and at 25 in PAL (50 Hz TVs).
PAL's code is the same, with its constants converted: write a time with `FRAMES_PER_SEC` (`version.h`) and a speed with `KMH_TO_UNITS` and `UNITS_TO_KMH` (`jetski.h`, whose factor `KMH_PER_UNIT` is 2.7, and 2.25 in PAL).
A float literal that differs in PAL by a factor of 1.2 (or 25/30) is usually one of these, folded by the compiler: `KMH_TO_UNITS(30.0f)` is 11.11 and 13.33 in PAL.
PAL also retuned a few values by hand, which get their own `#if VERSION == VERSION_PAL` blocks.
The jet ski physics take 5 substeps a frame in PAL instead of 4 (`SUBSTEPS`, `jetski.h`): a CPU jet ski steps once with its forces scaled by `SUBSTEPS`, and a turbo counts substeps, so a 4.0f, 0.25f or 220 that becomes 5.0f, 0.2f or 275 in PAL is one of these.
PAL draws a 480-line frame on its taller XFB, so the game's viewports, scissors and 2D projections read the EFB's height there: write them with `RENDER_HEIGHT` (`wrMain.h`), not `pRenderMode->xfbHeight`.
The demo reads the EFB's height in the same places, although its XFB is as tall as the EFB, so `RENDER_HEIGHT` reads it from the demo on.
JP has no dolphin mode (the rider on a dolphin): wrjetskidraw.c's dolphin functions, `RiderDolphin`, `DolphinAnimTime` and wrjetskidraw.fn are `#if VERSION >= VERSION_USA`.
Its night races are only course 2: the US build added the night weathers of courses 6 and 3 (`WeatherIndex` 16 and 19) to the tests, as in wrEffects.c.
The assert line numbers move with the lines that PAL added: units with asserts define `VERSION_LINE` for them, as wrMain.c does.
JP's data lacks what the US build added for those night races: `Crs03X.env`, `Crs06X.env` and `venight.mvm` in wrCourseData.h, and the ten breakable types whose names end in N (`MaxBreakableType` is 70, wrBreakableDefinitions.h).
Some JP code still draws at a fixed 640x480 where the US build reads `pRenderMode` (waveDraw.c's `ClearEFBRightStripToBlack_OCH` and reflection texture coordinates).
The kiosk demo races each course in one weather at the first difficulty: its rows of `MovieFilePathList` and `CourseVariantFiles` are `#if VERSION == VERSION_DEMO` blocks.

The order comes from the code, compared with `tools/version_diff.py`:
71 game functions differ in JP where the US, demo and PAL builds agree, so JP is the oldest;
the demo and PAL share code that the US build doesn't have, so the demo came after the US build.
The SDK dates agree: JP and US have the SDK of Jul 19 2001, the demo Sep 8 2001, PAL Nov 12 2001.

## Matching status

`Matching` objects in `configure.py` match `GWRE01`.
In the other versions, an object links dtk's split of that version's DOL unless it is listed for that version with `MatchingFor("GWRE01", "GWRP01")`, as TWW does.

To mark the units that match in a version:

- build the version's objdiff report, and take the units that it scores fully matching (code and data);
- keep those whose split in that version has the same section sizes as their split in `GWRE01`: objdiff only scores the functions of the compiled object, so a unit with an extra function in that version still scores 100%;
  a split with the sizes of another version's, where that version links the unit from the same source, passes too (the demo's SDK units, written with `#if VERSION >= VERSION_DEMO` blocks for PAL);
- add the version to their `MatchingFor`, split again (`ninja build/<version>/config.json`), and run `port_version.py <version> --names`;
- check that `ninja build/<version>/ok` still passes.

`--names` names the symbols that the linked units refer to in other units and that the port left to dtk or misplaced.
It pairs each relocation of a linked unit's compiled object with the one at the same offset of the same function in the version's split, so the split's target gets the compiled object's name.

The functions left in each version are in `decompilation_queue.md`, one row per function and version (`tools/decomp_queue.py`, and the `decomp-queue` skill).
`build.ninja` holds one version at a time: `configure.py --version V`, then `tools/func_diff.py <unit> <fn> --version V`; `tools/near_misses.py --version V` configures and restores by itself.
Their masked counts hide a float constant that changed between versions, since the names of `.sdata2` floats are masked: JP's wrMainMenu matched in every function with US title heights, and only the linked DOL showed them (2026-12-18).
Before marking a unit, compare its data sections with the version's split, and after marking it, find a failing DOL's differing words and the functions they are in.
`tools/check_versions.py` builds every version and checks each DOL: run it before committing a change to shared source.

The objdiff report needs every unit to compile.
When one doesn't compile for a version, compile the rest with `ninja -k 0 all_source`, take that unit out of `objdiff.json`, and run `objdiff-cli report generate -o build/<version>/report.json`.

## The configs

`config/GWRJ01`, `config/GWRP01` and `config/WR0925KUS` were made from `config/GWRE01` by `tools/port_version.py`, which:

- finds each US function in the other DOL with branch targets and immediates masked, and places the changed ones in the gaps between the matched ones;
- reads every relocation of the US code and data at the same place in the other build, which says where each data symbol went;
- places the rest by layout, and maps the addresses in `config.yml` (relocation blocks, `force_active` gap names).

Names are kept, including dtk's address names (`lbl_80xxxxxx`) of the US build, so that the same source links in every version.
Symbols that it can't place are left out, and dtk names what is new in that build when it splits it.

The steps were: `port_version.py <version>`, `configure.py --version <version>` with the split (`ninja build/<version>/config.json`, which writes dtk's own symbols back), then `port_version.py <version> --pads`.
`--pads` names dtk's padding-only gap objects (`lbl_<addr>`) and keeps them with `force_active`: nothing references them, so mwld strips them, and in GWRE01 only the compiled units around them keep that padding.
Gaps that the US source defines by name (`lbl_80691BE0` in wrWeather.c) keep that name in every version.

The demo needed two fixes by hand after the port (2026-12-18).
Seven SDK statics that the port didn't place got dtk's address names, which collided with US address names placed elsewhere (`lbl_80692628` is a float in the US `.sdata2` and OSReboot's `SaveStart` in the demo's `.sbss`), so the link failed with multiply-defined symbols.
They took PAL's names, whose SDK has the same layout there, and the `.sbss` splits of OSReboot, dsp_task and GXFifo moved to PAL's boundaries.
OSReboot's `Header` got `align:32`: once EXIBios linked from source, the split OSReboot no longer kept it at a 32-byte boundary.
For another port, check `symbols.txt` for duplicate `lbl_` names before the first link.
The demo's SDK already has GXPerf.c, which the US SDK lacks, so the port put its code at the end of GXTransform's split and its two jump tables at the end of GXPixel's `.data`.
GXPerf got its own split at PAL's sizes, and GXPixel, GXTransform and GXPerf then linked from source.
A demo unit whose split is larger than PAL's may hold a unit that the US build lacks in the same way.

The demo already has PAL's render mode code in wrMain.c: `SystemAndGraphicsInit`'s `tvMode` switch (with a `-PAL VERSION-` report), `RENDER_HEIGHT` as the EFB's height, and a `PalRenderMode` that is a first try, 574 lines with NTSC's TV mode; `BootInit` still passes 0.
It reads its files from `WRdataSm`, not `WRdata`.

The kiosk demo doesn't save: in wrMemCard.c the save popup and save menu functions are empty stubs (`#if VERSION != VERSION_DEMO` around their bodies), and MemCardInit skips the save screen.
The demo's resets go back to the kiosk menu: wrReset.c's `OSResetSystem` calls pass `OS_RESET_RESTART` with code 0 where the US build hot-resets or restarts with code 1.
Its OSResetSW.c is PAL's, with `OSGetResetSwitchState` a wrapper of `OSGetResetButtonState`.
Its saved data starts with one weather of each of its six courses unlocked (`ResetGameDataToDefaults`) and the normal championship cleared, and it has no championship standings, unlocks or records in `ResultStateInit`;
after the last race of a championship, `ResultStateUpdate` locks the courses again with the same code, resets the championship and goes to game state 0 instead of 10.
Eighteen of its animal lists (courses 1, 2, 4, 7 and 8) differ from the US ones, mostly copies of another weather's list that the US build later made its own; `tools/gen_animal_data.py` reads every version's DOL and writes the blocks.
The port misplaced that unit's jump tables and strings in the demo's `symbols.txt`, because the stubs took their code and data away; dtk then missed the `sda21` relocations in the code that those tables reach.
A demo split whose function calls show raw `-0x...(r13)` operands may have the same cause: check its jump tables' sizes against the DOL.

The demo's mtx library is PAL's: the same code instruction for instruction, the same order (`mtx.c`, `mtxvec.c`, `mtx44.c`, `vec.c`) and the same `.sdata2`, so its splits took PAL's boundaries and its paired-single functions PAL's names (`PSMTXRotTrig`, `PSMTXTrans`, `PSMTXScale`, `PSMTXMultVecSR`, `PSVECMag`).
It was built with GC/1.2.5n like PAL's (its epilogues put `mtlr` after `addi r1`), while the demo's card library, which links with GC/1.2.5, wasn't.

The SI library's `SIBios.c` has three revisions, one for JP and US, one for the demo and one for PAL, all built with GC/1.2.5.
PAL's is the Nov 2001 revision in pikmin's source (`OS_BUILD_VERSION >= 20011112`): type probing, polling handlers, buffered input, and `SIGetStatus(chan)`.
The demo's is a Sep 2001 revision that no reference decomp has: the same design, with `SIGetStatus(void)` checking all four channels, a `SIGetResponseRaw` that returns nothing, no `InputBufferVcount`, and an interrupt handler that waits up to 65 microseconds for the polled channels' input and stores how long it waited in a global (`RDSTWaitTime`).
In the demo and PAL, `__PADFixBits` is defined in `SIBios.c`, and the demo's `.sbss` split of OSResetSW ended 0x18 bytes late, over SIBios's statics.

The demo's and PAL's pad libraries are newer revisions of `Pad.c` than the US one, which `refs/pikmin/src/pad/Pad.c` covers with its `OS_BUILD_VERSION` blocks.
PAL's is pikmin's revision of 2001/11/12, the one of its G98E01 demo, with the same `.sbss` layout (its last word is padding before `ai.c`) and `__CARDVendorID` of the data-only `CARDNet.c` right after its `.sdata`.
The demo's has the changes of pikmin's 2001/10/02 revision (types read by SIBios, `PendingBits`, `SamplingHandler`), but its `PADInit` and `PADSetSamplingRate` are still the US ones, and `PADSetSamplingCallback` returns nothing.
The demo's is built with GC/1.2.5: GC/1.2.5n breaks seven of its functions.
In both, `UpdateOrigin` was left in a gap before the split, which now starts there.
The EXI and card libraries follow pikmin's source too.
The demo's `EXIBios.c` is the US one; PAL's is pikmin's Nov 2001 revision (`OS_BUILD_VERSION >= 20011112`), where `EXIProbe` and `EXIAttach` wrap the static `__EXIProbe` and `__EXIAttach` and cache the device ID, built with GC/1.2.5.
The demo's `CARDBios.c` and `CARDMount.c` have pikmin's Oct 2001 blocks (`>= 20011002`: interrupts disabled in `__CARDStart`, `GameChoice` checks in `CARDProbe`, `CARDProbeEx` and `CARDMountAsync`), and PAL's the Nov 2001 blocks as well (the disk ID in each `CARDControl`, the card ID check in `DoMount` and the vendor ID).
PAL's vendor ID, `__CARDVendorID`, is the only content of `CARDNet.c`, whose `.sdata` follows Pad's, as in pikmin's demo build; the JP, US and demo SDKs don't have that unit.
The demo's `dvdfs.c` is PAL's: the same panic line numbers, `DVDOpenDir`'s warning for a missing directory, and built with `-char signed` like its `fstload.c` (`DEMO_CHAR_SIGNED` in `configure.py`).
The demo's `OS.c` is the US one (`$Revision: 45 $`, built Sep 8 2001) with four of PAL's additions in `OSInit`: `__OSStartTime`, `OSInitAlarm`, the `HID2` write-pipe bit cleared and `__OSInitMemoryProtection`, and `ClearArena` at the end; it lacks PAL's `BI2DebugFlagHolder` and its debug info handling.

Most of the demo's other OS files are already PAL's revisions: `OSAlarm.c` (the system time, the exception context), `OSReboot.c`, `__start.c` (`__check_pad3`), the wireless IDs in `OSRtc.c`, `OSGetResetButtonState` in `OSResetSW.c`, and `GXSetVtxDesc` in `GXAttr.c`, so their blocks are `#if VERSION >= VERSION_DEMO`.
Two differ from both: the demo's `OSResetSystem` is the US one with a call to `LCDisable` before the reset, and its `OSGetResetButtonState` adds the timed presses of `GameChoice` only when the button reads released, where a held `Down` counts as pressed.
Its `OSUartExi.c` was built with `-char signed` too (`DEMO_CHAR_SIGNED`).
The demo's `__start.c` split started after `__check_pad3`, at 0x80003140: it now starts at 0x80003100, as in PAL.

The VI library's `vi.c` has three revisions, all built with GC/1.2.5, which `refs/pikmin/src/vi/vi.c` covers with its `OS_BUILD_VERSION` blocks.
The demo's is the US one with pikmin's `changeMode`, which `VIFlush` copies to `shdwChangeMode`, and `nonInter` set from the TV mode's two low bits in `VIConfigure`.
PAL's mixes pikmin's revisions: `getTiming`, `__VIInit`, the NTSC 3D timing and `VIGetTvFormat` of 2001/11/12, and the `VIInit` and `VIConfigure` of 2001/12/17 (the TV format read from low memory, `CurrTiming` set in `VIInit`), but with the old PAL DS timing and with `CurrTiming` and `CurrTvMode` after `shdwChanged` in `.sbss`.
Its retrace handler calls `__PADRefreshSamplingRate`, the demo's doesn't.

Linked from its split objects alone, each version gives its original DOL byte for byte.

The port runs once.
After that, edit the other versions' `symbols.txt` like the US one: a rename in `GWRE01` isn't carried over by itself.
