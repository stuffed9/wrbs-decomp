# Other versions of the game

The decomp targets the US build, `GWRE01`.
The Japanese (`GWRJ01`) and European (`GWRP01`) builds are configured too, from the same source.
Their DOLs are in `orig/GWRJ01` and `orig/GWRP01`, next to `orig/GWRE01`.

## Building

`configure.py --version GWRJ01` (or `GWRP01`) configures that build; the default is `GWRE01`.
`configure.py` passes the version to the compiler as `VERSION`, a number in the order that the builds were made, with names in `include/version.h`:

| Name | Value | Build |
| --- | --- | --- |
| `VERSION_JPN` | 0 | `GWRJ01`, Japan |
| `VERSION_USA` | 1 | `GWRE01`, USA |
| `VERSION_DEMO` | 2 | `WR0925KUS`, the US kiosk demo of Sept 25 2001 (not configured) |
| `VERSION_PAL` | 3 | `GWRP01`, Europe |

Code that changed between builds goes in `#if` blocks, like in the TWW and AC decomps.
When the later builds kept a change, write it as a range: `#if VERSION >= VERSION_USA`, not `#if VERSION != VERSION_JPN`.

The order comes from the code, compared with `tools/version_diff.py`:
71 game functions differ in JP where the US, demo and PAL builds agree, so JP is the oldest;
the demo and PAL share code that the US build doesn't have, so the demo came after the US build.
The SDK dates agree: JP and US have the SDK of Jul 19 2001, the demo Sep 8 2001, PAL Nov 12 2001.

## Matching status

`Matching` objects in `configure.py` match `GWRE01`.
In the other versions every object links dtk's split of that version's DOL, so both builds give back their original DOL.
When an object matches in another version too, list its versions with `MatchingFor("GWRE01", "GWRP01")`, as TWW does.

Before any version-specific work (2026-12-17), the unchanged source matched 83.8% of PAL's code, and 105 of its 267 units are linked from source (`MatchingFor("GWRE01", "GWRP01")`).
Those are the units that objdiff scores fully matching (code and data) and whose PAL split has the same section sizes as the US split.
A full objdiff score alone isn't enough: objdiff only scores the functions of the compiled object, so a unit whose PAL version has an extra function still scores 100% (`dsp_task.c` was one).
In JP, the unchanged source matched 82.5% of the code of the units that compile, and 174 of its 263 units are linked from source (`MatchingFor` with `"GWRJ01"`), by the same test.
JP's `wrMain.c` doesn't compile yet: its embedded textures (`DiscErrorMsgTexPalette`, `FontTexPalette`) have other sizes there.
For its objdiff report, compile with `ninja -k 0 all_source` and take `main/wrMain` out of `objdiff.json` before `objdiff-cli report generate`.

When units are marked for a version, `port_version.py <version> --names` (after a fresh split and a build of the sources) names the symbols that they refer to in other units and that the port left to dtk or misplaced.
It pairs each relocation of a linked unit's compiled object with the one at the same offset of the same function in the version's split, so the split's target gets the compiled object's name.
For PAL it named the newer SDK's moved functions (`PSMTXMultVec`, `PADRead`...), the reordered `__DSP_*_task` pointers and the `__RAS_OSDisableInterrupts` labels.

## The configs

`config/GWRJ01` and `config/GWRP01` were made from `config/GWRE01` by `tools/port_version.py`, which:

- finds each US function in the other DOL with branch targets and immediates masked, and places the changed ones in the gaps between the matched ones;
- reads every relocation of the US code and data at the same place in the other build, which says where each data symbol went;
- places the rest by layout, and maps the addresses in `config.yml` (relocation blocks, `force_active` gap names).

Names are kept, including dtk's address names (`lbl_80xxxxxx`) of the US build, so that the same source links in every version.
Symbols that it can't place are left out, and dtk names what is new in that build when it splits it.

The steps were: `port_version.py <version>`, `configure.py --version <version>` with the split (`ninja build/<version>/config.json`, which writes dtk's own symbols back), then `port_version.py <version> --pads`.
`--pads` names dtk's padding-only gap objects (`lbl_<addr>`) and keeps them with `force_active`: nothing references them, so mwld strips them, and in GWRE01 only the compiled units around them keep that padding.
Gaps that the US source defines by name (`lbl_80691BE0` in wrWeather.c) keep that name in every version.

Each version, linked from its split objects alone, gives its original DOL byte for byte: `ninja build/<version>/ok` passes for both.

The port runs once.
After that, edit the other versions' `symbols.txt` like the US one: a rename in `GWRE01` isn't carried over by itself.
