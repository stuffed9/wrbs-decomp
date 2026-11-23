# Tools

`func_diff.py`, `try_variants.py`, `func_shape.py`, `score_unit.py`, `dump_data.py`, objdiff, m2c, decomp-permuter, with command lines.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

- **tools/tu_brief.py** (ours): precomputes the context for a whole unit.
  Writes `build/brief/<unit>.md` (functions smallest first, with address, size, match status from `score_unit.py`, callees, data symbols, `todo.md` mentions) and `build/brief/<unit>.m2c.c` (m2c drafts of the functions that don't match yet).
  `../venv/Scripts/python.exe tools/tu_brief.py <unit> [--all]`, where `--all` drafts every function.
- **tools/cross_game_match.py** (ours): finds WRBS functions in another DOL, built for 1080 Avalanche (see [1080-avalanche.md](../1080-avalanche.md)).
  Relocations are masked; without `--other-symbols` it searches for exact copies, with a dtk `symbols.txt` of the other DOL it finds the most similar function and lists the strings (asserts, `__FILE__`) that it references.
- **tools/link_cost.py** (ours): ranks the game TUs by how much is left before every function is at 100% (the cheapest TUs to link first), and which data sections have no split yet.
  It reads `build/GWRE01/report.json`, so run `ninja progress` first: `../venv/Scripts/python.exe tools/link_cost.py [--md] [--top N]`; the full table goes to `build/GWRE01/link_cost.md`.
  The estimate is size times (100 - match %), so a one-register difference looks small: open the diff before trusting it.
- **tools/near_misses.py** (ours): to choose what to work on, scores every function of many units in about 12 s and says what kind of difference each one has.
  Without units it takes every unit marked `NonMatching` in `configure.py`; it builds them with one ninja call and diffs in-process, where `score_unit.py` starts `func_diff.py` once per function.
  Each function 1 to `--max` lines off (default 40, symbol names masked) gets a kind: `regs` (only registers differ), `frame` (only `r1` offsets and the frame size), `regs+fr`, or `struct` with the lines still wrong when registers and `r1` offsets are masked too (what to fix first).
  Then it lists the functions missing from our `.o` with their size, and the units with 3 or fewer functions left (candidates to finish and link).
  In a function with a `bctr` it ignores label lines, like `func_diff_nolabels.py`, so a jump table in a unit whose `.data` isn't split doesn't count.
  `../venv/Scripts/python.exe tools/near_misses.py [--max N] [--kind struct] [--no-build] [<unit>...]`; the full table also goes to `build/near_misses.md`.
  Seen here: a family of functions with the same `struct 1` count is usually one shared cause (the eight `Rider*AnimFrame*` functions and `RIDER_ANIM_LAST_FRAME`).
  Its `scan(units)` yields every function's count and kind, for other tools (`decomp_queue.py`).
- **tools/decomp_queue.py** (ours): keeps `decompilation_queue.md`, the queue of nonmatching game functions with their attempts, last date, status (`open`, `improved`, `stuck`, `data-blocked`) and group, so that sessions take the least-tried functions first.
  `refresh` rescans the NonMatching units, `pick N` prints the next picks, `record <status> <fn>...` counts an attempt after rebuilding (and removes a function that matches), `show` lists the queue; the `decomp-queue` skill is the workflow.
  A function added with a `TODO` right above its definition starts at 1 attempt, since someone worked on it before.
- **tools/func_diff.py** (ours): rebuilds the unit, then diffs one function of our .o against the original asm, ignoring addresses and label names.
  `../venv/Scripts/python.exe tools/func_diff.py <unit> <function> [context lines] [--mask] [--no-build]`.
  A compiler error is printed and the exit code is 1.
  The last line, on stderr, counts the wrong lines: `NameEntryInit: 4 wrong lines (0 with symbol names masked)`.
  When the two counts differ, only symbol names are left: pooled `...bss.0` or `...data.0` against the original's names, or `"@92"` strings.
  That is the normal state of a unit whose `.data`/`.bss` isn't split yet.
  `--mask` also hides those lines in the diff.
  It doesn't mask offsets, so a wrong field or a wrong string offset still shows, but it does hide a wrong global of the same kind: read the unmasked diff before calling a function done.
  `--no-build` skips ninja (`score_unit.py` builds once for all functions).
  A new `src/<unit>.c` needs `../venv/Scripts/python.exe configure.py` once, so that ninja knows the target; the tool says so.
- **tools/try_variants.py** (ours): tries source variants of one function and prints how many asm lines each gets wrong, ignoring symbol names (pooled `...bss.0`, `"@92"`).
  Variants are text replacements in a Python file, or `--decl-orders` for every order of the function's declarations.
  The source is restored unless `--keep` (keeps the best).
  `../venv/Scripts/python.exe tools/try_variants.py <unit> <function> (<variants.py> | --decl-orders) [--keep]`.
  A replacement changes the first place the text is found, so sibling functions with the same lines need a longer anchor: when every variant gets the same score, check that the edit landed in the right function (the four palette functions in wrAudioVisualizer).
- **tools/rewrite_search.py** (ours): searches source rewrites of one function, taken from the fixes in these notes, and ranks the ones that lower its score.
  The kinds (`--list` names the note behind each): declaration order (every order of a block of up to 5, single moves above that, scalars first or structs first), block locals moved to the top, split or merged initializers, ternary vs if (and `if`/`else if` chains as nested ternaries), chained assignments, `x++` forms, integer types, swapped independent statements, a local replaced by its expression (also in a unit-local callee that MWCC inlines), a re-read instead of a local copy, flipped if/else, `PAD_STACK` removed.
  It tries every single rewrite, then pairs of the 10 best, then searches again on top of the best result while that improves (4 rounds at most).
  Candidates compile in parallel in `build/permuter/tmp/rewrite`, with the same command as ninja; `src/` is only written by `--apply`.
  The unit's own directory is on the include path too, for headers next to the source (every TRK candidate failed with `the file 'msgbuf.h' cannot be opened` before that).
  `../venv/Scripts/python.exe tools/rewrite_search.py <unit> <function>`, then `--apply <id>` to write a candidate into `src/<unit>.c`; `--only decl_order,int_type` limits the kinds.
  Output: a summary on stdout, the source diff of every candidate in `build/rewrite/<function>.md`.
  `score` is the target's wrong lines with symbol names masked, `regs` the same with registers masked too (marked STRUCTURE WORSE when it goes up: the rewrite changed the code, not the colouring), and `net` the change summed over every function a callee rewrite touches (candidates rank by it).
  A candidate that changes a callee is listed with each function's score before and after, so a fix for one function that breaks the others that inline the callee shows up as such.
  A result is a spelling a developer could write, not proof: check each `check:` line (aliasing, value ranges) and compare equal scores by plausibility.
  Seen here: from the sources before this session's fixes, it found the UpdateAnimals, SaveOrRestoreStrongwaterKeepOverlayTexPatch and ApplyStrongwaterKeepOverlayTexPatch fixes as its first candidate (2 to 4 s each), and took UpdateCameraMode17 from 126 to 0 in about a minute (GetCubicBezier without its `u` and `threeT` locals, a re-read of the jet ski position, a declaration move), with UpdateCameraMode1 and 12 matching too.
  It did not help where only registers differ (RegisterAnimalPrisms, DrawHeadIconGridHUD, UpdateFishAnimal...).
  Seen here too: over the 179 game functions 1 to 40 lines off (2026-11-14), it improved about 50 and matched 12 outright; with a few changes by hand on top of its lead, 16 matched.
  Its leads are often better than its candidates: a candidate that re-reads a list head in a loop condition changes the logic (InitCourseCulling), and its "replace by the expression" candidates write `(&Array[i])->x`; write the spelling they point to (`Array[Count].x`, `Array[i].x`) and check that one.
  Many top candidates change an integer type (`s16` to `u8`) or swap statements in opposite directions in different cases; skip them unless the type is supported by what the variable holds.
- **tools/rewrite_batch.py** (ours): runs `rewrite_search.py` on every function of some units that is 1 to 40 lines off (`--min`, `--max`), smallest first, and prints the candidates that are not STRUCTURE WORSE.
  Without units it takes every game unit marked `NonMatching` in `configure.py`; a full run takes about 25 minutes.
  `../venv/Scripts/python.exe tools/rewrite_batch.py [--max 40] [<unit>...]`; the full output goes to `build/rewrite_batch.txt`, and `rewrite_search.py <unit> <function> --apply <id>` works afterwards until the unit changes.
  Seen here: a second full run, after the first one's fixes, listed 25 of 165 functions and matched none outright, but a hand-written spelling of one lead matched InitRaceLayoutFromEnvFile, and declaration moves alone took off a few lines elsewhere.
  Reject these candidates: a split initializer that leaves the variable read before its assignment (InitRiderJointLinks), a re-read of a global across a call that may change it (PasswordEntryUpdate), `x = cond ? a : x` ternaries (InitSound), and narrower types for counts or file offsets (`u8 n` for an `s16` count in PrepareBuoys).
  When its swaps all go the same way in some cases of a switch, try that order in every case: `numLayers = ...; tex = ...;` in all 13 cases scored the same as its 6 (SetMaterialTevStages, 38 to 32).
- **tools/func_shape.py** (ours): diffs one function with registers and symbol names masked, then prints which original register maps to which of ours.
  So it shows what is structural, and a table like `r25 -> r28, r20 -> r23` shows a rotation at a glance.
  `../venv/Scripts/python.exe tools/func_shape.py <unit> <function>`.
- **tools/score_unit.py** (ours): rebuilds units and prints the wrong lines per function, with symbol names masked, and how many functions match.
  It takes the masked count from `func_diff.py`.
  Until 2026-11 it diffed only the changed lines against each other, so two swapped instructions scored 0: LinkBreakablesToWaveZones, DrawFullscreenColorQuad, PasswordEntryDraw, MarkTutorialLessonCleared and ReseedHullIfMisoriented were counted as matching with 2 to 4 wrong lines.
  `../venv/Scripts/python.exe tools/score_unit.py <unit> [<unit>...]`.
  A function with a jump table can only score 0 once its TU has a `.data` range in `splits.txt`: without one, the original asm has no labels for the table's targets, and each case shows up as a difference.
  Seen here: adding `.data` to waveBG took `WaveBGUpdate` from 8 wrong lines to 0, with no source change.
  `missing` means no function of that name is in our .o, which can just be a name mismatch with `symbols.txt`.
  Seen here: the `static` `WriteCallback` and `EraseCallback` of CARDBlock, CARDDir and CARDWrite were `missing` under prefixed names, and scored 0 once `symbols.txt` used the SDK names with `scope:local`.
- **tools/func_diff_nolabels.py** (ours): `func_diff.py --mask` with label names and label lines ignored, for a function with a jump table in a unit whose `.data` isn't split (see `score_unit.py` below).
  `../venv/Scripts/python.exe tools/func_diff_nolabels.py <unit> <function> [max lines]`, after a build.
  Seen here: UpdateDolphinBehavior scores 168 in `score_unit.py` and 0 with this tool.
- **tools/check_unit_data.py** (ours): compares a unit's data sections with its ranges in splits.txt and the DOL, ignoring unrelocated pointers, and lists the symbols of the `.o`.
  `../venv/Scripts/python.exe tools/check_unit_data.py <unit>`.
  Run it once a unit's data is defined: it checks the literals too.
  Seen here: StuntResultsScreenInit matched with `GXColor black = { 0, 0, 0, 0xFF }` (masked diffs hide `.sdata2` labels), and only this tool showed that the original's constant is white.
  Seen here too: InitSinTable's `2 * M_PI` with a full-precision pi matched in the masked diff, but the original's double is `6.283185307` (`0x401921FB54411744`), so the file's pi has 10 decimals (mathUnk_80099F88).
- **tools/lib_diff.py** (ours): diffs the functions of our `.o` against the same functions in a library object, names compared case-insensitively and relocations masked.
  For MusyX: extract `musyx.a` with `tools/extract_ar.py`, then `../venv/Scripts/python.exe tools/lib_diff.py build/GWRE01/src/musyx/<unit>.o build/musyxlib/rel/<unit>.o [function ...] [-v]`.
  It checks the `static` helpers that the game's linker dropped (see [headers-and-sdk.md](headers-and-sdk.md)).
- **tools/musyx_asserts.py** (ours): lists the `OSPanic` and `OSReport` calls of each function of a MusyX debug object (from `musyxD.a`), with the offset of the call in the function, the assert's line number and the message string: where the source needs `MUSY_ASSERT_MSG` and `MUSY_DEBUG`.
- **tools/musyx_dwarf_diff.py** (ours): lists the MusyX functions whose return type, parameter types or top-level locals differ from musyxD.a's DWARF (`build/musyxlib/dwarf/<unit>.c`).
  `../venv/Scripts/python.exe tools/musyx_dwarf_diff.py [<unit> ...]`.
- **tools/musyx_debug_diff.py** (ours): compiles a MusyX unit with musyxD.a's flags (`-opt off -g -inline off`, `-DMUSY_DEBUG_BUILD` for the real asserts) and compares each function with the debug library's copy, ignoring the case of call targets and the line numbers passed to `OSPanic`.
  `../venv/Scripts/python.exe tools/musyx_debug_diff.py <unit>` lists the functions that differ; add function names to see their diffs.
  The debug copy is a second target: at `-O0` the code follows the source closely, so it shows statement order, assert placement and the operands of each expression.
  Seen here: it pointed at McmdAddAgeCounter's `step` local (MacHandleActive 7 to 4); the same check by hand found `SynthIsFadeOutActive`'s `unsigned long` result (SeqHandle 5 to 0).
  The debug build is a slightly newer MusyX, so some differences are real: check the asm before changing a function that matches.
- **tools/extract_ar.py** (ours): extracts the members of a CodeWarrior `.a`; GNU ar can't extract `musyxD.a`.
- **tools/gen_result_data.py** (ours): generates `src/wrResultData.h`, the `.data` tables of wrResult.c, from a list of addresses, types and counts in the script; it checks that each object ends where the next starts.
  `../venv/Scripts/python.exe tools/gen_result_data.py`.
- **tools/gen_replay_data.py** (ours): generates `src/wrReplayData.h`, the camera shot tables at the start of wrReplay.c's `.data` (0x80254870 to 0x8025ACA0), from the DOL; it checks the pointer table at 0x8025AC1C against its list of shot arrays and that each object ends where the next starts.
  `../venv/Scripts/python.exe tools/gen_replay_data.py`.
- **tools/gen_animal_data.py** (ours): generates `src/wrAnimalData.h` from the DOL: wrAnimal.c's `.data` tables (the 213 animal lists, the collision shapes, the animation names, `AnimalDefinitionArray`, `TutDolphinBlockedCircles`) and `CourseAnimalBuoyLists`, the first object of its `.rodata`.
  It follows the pointer table and the definitions' pointers, and checks that each object ends where the next starts.
  `../venv/Scripts/python.exe tools/gen_animal_data.py`.
- **tools/gen_course_data.py** (ours): generates `src/wrCourseData.h` and `src/wrCourseCullData.h` from the DOL.
  `../venv/Scripts/python.exe tools/gen_course_data.py`.
- **tools/propose_sdk_data_splits.py** (ours): proposes `.data`/`.bss`/`.sdata`/`.sbss`/`.sdata2`/`.rodata` ranges for library TUs (dolphin, musyx, MSL, Runtime, TRK).
  The DOL has no relocations, but dtk's asm in `build/GWRE01/asm` names every data symbol each function uses, so a TU's data is what its code references.
  Data is laid out in TU order, so it walks the symbols by address and gives each to the first referring TU at or after the current one.
  Data nothing references (strings and tables reached by offset from a pooled base, padding) goes to the preceding TU.
  `OVERRIDES` in the script lists symbols defined by a later TU than the one that uses them (`GXNtsc480IntDf` is defined in GXFrameBuf.c but used by GXInit.c; checked in `refs/dolsdk2001`).
  `../venv/Scripts/python.exe tools/propose_sdk_data_splits.py [--prefix dolphin/]` prints the ranges, `--write dolphin/` adds them to splits.txt for TUs with that prefix.
  Only `dolphin/` is written so far.
  It can't see TUs with no code, so their data goes to a neighbouring TU: check a reference decomp's splits for data-only TUs.
  Seen here: musyx/synth_adsr.c had been given the three dB tables of the data-only `synth_dbtab.c` (as in refs/pkmn-colosseum) and hw_dspctrl.c's `MixerCycles` (then `lbl_803427C0`), and both TUs linked once these were split off.
  Our sources are not a check of the ranges: they still have debug-assert strings, unused SDK tables and missing data, so section sizes differ for those reasons.
- **tools/dump_data.py** (ours): prints C initializers for the objects starting in an address range of the DOL, using symbols.txt; pointers become names, pointed-to strings become literals.
  `--fmt` gives the fields of one element (`fff` for a Vec array, `ffffhhhhhhpsII` for wrBreakable's definitions; letters in the script).
  Without it, words are guessed (pointer, float, hex).
  The guess reads a `double` as two words: `0x3FB999999999999A` (0.1) came out as `1.4499999f, 0x9999999A`, and a function matched with `1.45` because only `.sdata2` differed (DrawSpriteScaledOnWater); check `.sdata2` constants with `check_unit_data.py`.
  `../venv/Scripts/python.exe tools/dump_data.py 0x802D29E8 0x802D4EC0 --fmt fff`.
  `--strings [--min N]` lists the NUL-terminated strings inside each object instead, with their offset in the object: `+0x058  0x802E53D8  "NameEntryInit: error, cannot allocate memory for TPL\n"`.
  Use it for a blob of packed string literals, which the default mode prints as floats and hex (`lbl_802E5380` in wrNameEntry hid `LoadScr/namEntry.tpl`, a misspelled `namEntry`, behind `3815.2778f`).
  The offsets also tell you the order and the padding of the literals, which a matching `.data` needs.
  A gap that isn't NUL padding is printed as hex.
  `../venv/Scripts/python.exe tools/dump_data.py 0x802E5380 0x802E54A0 --strings`.
- **Compiler warnings**: ninja only shows the warnings of the files it recompiles, so an up-to-date build prints none.
  To see them all, touch the sources and rebuild: `find src -name '*.c' -exec touch {} +` then `../venv/Scripts/ninja.exe`.
  The default level reports little (an uninitialized local is the useful one: it found a dropped `buoy = RacingLineLap1BuoyArray;` in LoadRaceBuoysFromBuiltinTables).
  For more, run `configure.py --warn all`, touch, `ninja -k 0` (some SDK and MSL files fail with `function has no prototype` errors), then `configure.py` again to restore the flags.
  Most of `-W all` is noise (trailing enum commas, implicit int conversions, redeclared typedefs, `PAD_STACK`'s `_`); the useful ones are `function has no prototype` on a call, `not initialized`, `return value expected`, and unused locals (but see "Unused locals" in [stack-frame.md](stack-frame.md) before you delete one).
- **objdiff**: the GUI shows the same with symbol mapping.
  For data, set "Function relocation diffs" to "Name or Address" to see relocation mismatches.
- **m2c** (`../tools/m2c`): decompiles asm to C.
  Gets branch order, types (`u16` casts...) and switches (including jump tables) right more often than Ghidra, so it's a good first draft.
  `../venv/Scripts/python.exe tools/m2c.py <unit> <function>` uses our `src/<unit>.c` as context (types, prototypes), preprocessed by MWCC.
  Its output is rough (placeholder names, odd casts, broken expressions); use it for orientation, never over the asm.
  Quirk: `x != 0xFFFFFFFF` comes out as `(u32)(x + 0x10000) != -1U`.
  m2c can't parse `asm { }` blocks, so `tools/m2c.py` and `tu_brief.py` remove them from the context (`m2c_context`); before that, every draft of a unit that includes `OSFastCast.h` failed with `Syntax error when parsing C context` (waveDraw).
- **decomp-permuter** (`../tools/decomp-permuter`): randomly rewrites a function and keeps changes that lower the diff score.
  Made for regalloc problems.
  1. `../venv/Scripts/python.exe tools/permuter_setup.py <unit> <function>` makes `build/permuter/<function>/` from the current `src/<unit>.c` (rebuild first).
     Static functions are kept, so inlines still inline.
  2. `tools/permuter.sh <function> -j24 --best-only` runs it (`--debug` compiles once and shows the score).
     Better candidates land in `build/permuter/<function>/output-<score>-<n>/`.
     `-j24` is the sweet spot on this 12-core/24-thread machine (about 380 iterations/s).

  Speed: our permuter clone is patched (`tools/decomp-permuter-direct-compile.patch`, apply with `git apply` in `../tools/decomp-permuter` after a fresh clone) to run the compiler from `compile.json` instead of through bash.
  That made it 2.6x faster, since starting Git Bash on Windows is slow, and much slower with many processes at once.
  Temp files go to `build/permuter/tmp`, which is excluded from Windows Defender.
  Its `PERM_*` macros (`PERM_GENERAL`, `PERM_LINESWAP`...) in base.c limit what it tries.
  If every candidate fails to compile, check the log: pycparser reads `n * sizeof(T) + 0x40` (from `OSRoundUp32B`) as a cast of `+0x40` to `T`, so put parentheses around `n * sizeof(T)` in `base.c` (GetSizeOfSetupDLListP).
  Needs `build/binutils` (`ninja build/binutils`), MSYS2 `cpp` on PATH and the `toml` package in venv.
  For a C++ unit (MusyX), `base.c` is preprocessed as C, so fix it by hand before running: delete `typedef unsigned short wchar_t;` and the declaration that uses it (pycparser needs the typedef, the C++ compiler rejects it), replace `((void*)0)` with `0`, and delete the prototype of a `static` target function, which the permuter prints without `static` (DoSetPitch).
- **refs/mwcc**: the compiler's source (see Where to start).
- **m2c on a function with a jump table** fails with `Cannot find jtbl target` while the unit's `.data` isn't split.
  Copy `build/GWRE01/asm/<unit>.s`, put an `.L_<address>:` label before each target instruction (the `/* <address> ...` line), and append `.obj jumptable_X, local` with one `.4byte .L_<target>` per entry (the entries come from `dump_data.py` on the table, as `(u8*)Fn + offset`).
  Then run `../tools/m2c/m2c.py --target ppc-mwcc-c --context build/m2c/<unit>.ctx.c --function <fn> <copy>.s`.
  Seen here: EndOfChallengeScreenUpdate and NameEntryUpdate (wrNameEntry), 7-entry tables each.
  `tools/m2c_jumptable.py <unit> <function> <table symbol>` does all of this and prints the draft (UpdateHeadIconGridAnim).
