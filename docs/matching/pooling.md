# Pooling

Global pooling (objects of `.data`/`.bss`/`.rodata` addressed from one base), what pool offsets show about structs vs separate objects, and where a pool starts.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

- **Global pooling** (melee wiki, Matching-Tricks): when a function makes 3+ references into one `.data`/`.bss` section, MWCC addresses them all from the section base (`...bss.0` + offset).
  So a run of globals reached from one base register is not necessarily a struct.
  A direct reference to a symbol anywhere means it really existed as its own object.
  Except for the first object of a section: the DOL has no relocations, so dtk names a pooled `...bss.0 + 0` with that object's symbol.
  Seen here: wrTransition's `ScreenTransition2_ConvergingImages` shows `WaveMaskTexObj@ha` in the original asm, but only matches with the object defined in the TU (pooled, base hoisted to the prologue); as an `extern` the base was loaded at first use.
  Seen here: wrNameEntry's `NameEntryInit` kept `&NameEntryTPLDVDFileInfo` in `r30` and a `length` pointer in `r29` (a frame 0x10 bigger and 29 wrong lines) with all `.bss` objects `extern`; with them defined in the TU, `NameEntryInit` and `PasswordEntryInit` matched except for their symbol names.
  So a function with 3+ `.bss` references, all direct (`lis Sym@ha` each), shows that those objects are not defined in its TU, whatever the data split says.
  Seen here: musyx/snd_synthapi.c's split gave it the `.bss` with `SynthAuxACallback`, `SynthAuxAUser`... (by first referring TU); defined in the TU, `SndSetAuxProcessingCallbacks` was pooled from `...bss.0` (67 wrong lines), and `extern` it matched, with the range moved to the preceding synth.c.
  A `.bss` struct whose member addresses the original builds as `base + const` for every use (no cached `lines` address) was two separate objects, not one struct: `char code[16]` and `char lines[5][20]` (wrNameEntry's `PrepareEndOfChallengeStrings`, 45 to 0 non-offset diffs; as one struct the compiler cached `&lines[0]` in an extra callee-saved register).
  The same for a 2D array whose second row the original reaches with the offset folded into the displacement (`add r4, base, rC; lbz 0xc(r4)`): two `s8[12]` statics (wrMainMenu's `CourseInMode` and `CourseInDifficulty`).
  Seen here in `.rodata` too: `HudPos HeadIconGridSlotPositions[2][8]` read as `[1][rank].y` gave `addi r0, rI, 0x22; lhzx`, and `[rank + 8]` of a flat `[16]` gave the same; two `HudPos[8]` objects gave the original's `add r4, base, rI; lhz 0x22(r4)` (DrawChampionshipRaceEndClassificationHUD, 49 to 24 wrong lines).
  An induction pointer that starts at another object's address shows that both are one struct: the original walked `splashSources[i]` with a pointer based at the ripple grid (`addi r4, r5, 0` with `r5 = pool + 0xC0`, then `addis; lha -0x7fe6`), so the grid is the first member of the sim struct; with the grid in the struct, WaveFreeBuffers matched (5 to 0) and UpdateOceanRippleSim went from 589 to 556 wrong lines.
  `.sbss` never pools.
- **`.rodata` pools too, and its objects are 4-byte aligned.**
  A `static const s16 a[5]` is followed by 2 bytes of padding, so an odd-length `s16` table in the DOL ends with a zero that is not an element.
  An unreferenced `static const` array is still emitted, and one of 8 bytes or less goes to `.sdata2` (measured on a test file with GC/1.2.5).
  So a run of short arrays inside a dtk `.rodata` object can't be split into separate statics of 8 bytes or less.
  Seen here: wrMainMenu reads its weather tables as `CourseMenuOrder + 0xDCC`, `+ 0xDE0` and `+ 0xE98`; with them `extern` the weather fade functions were 55 to 90 lines off, and with the TU's whole `.rodata` defined as statics in address order (`src/wrMainMenuData.h`) they went to 10 to 39 (frame and registers), and nothing that matched before broke.
  An index with a constant folds into the displacement: `WeatherIconSlideX[(s32)t - 70]` reads `base + 0xDE0`, 0x8C bytes before the table at `+ 0xE6C` (DrawStuntModeCourseSelectWeatherFadeIn).
  Seen here: our `VoiceSfxQueue` uses show up as `...bss.0`; objdiff resolves them fine.
  Seen here: quickView's functions address its whole `.data` (tables, then strings) from `TexCoordIds`, so our `.data` must match byte for byte before their offsets do.
  Objects declared `extern` instead of defined in the TU lose the pool base: ResetAnimals and FreeAnimals matched once wrAnimal's `.bss` was defined in the TU (94 to 14).
  It can show as registers only: with its one-struct `.bss` `extern`, UpdateAvgSpeedRingBuffer built the base in `r6` and the `JetSkis` offset in `r7`, the original's swapped, and `static AvgSpeedRing AvgSpeedRingBuffer;` in the TU gave the original's (9 masked wrong lines to 3).
- **Pooling needs `static` objects** (seen in wrLoader).
  With a global queue struct, `LoaderAddFile` addressed it directly.
  Making it `static` made MWCC address it from `...bss.0`, like the original.
  Globals can share a pool, though.
  Seen here: wrCamera's global `Cameras` (other TUs use it) is reached from `...bss.0`, which starts at the `static` `CameraControllers` before it.
  Statics are laid out before globals, so making `CameraControllers` static fixed the order; with two globals, declaration order changed nothing.
  Seen here: a `.rodata` of only globals pools too: wrRaceSfx's five `const` tables (other TUs use two of them) are reached from `CharacterVoiceSfx` in UpdateRacerEngineAndImpactSfx, and defined in source order they matched byte for byte.
  A function that touches only one object may still use that object's own symbol (`LoaderIsQueueEmpty`).
- **The pool base shows where a TU's `.data` really starts, even far above the code's own data.**
  Seen here: `InitCourseNST` addresses its strings at `base + 0x3E58`, and `base` is a course name 16 KB before them, so the file name tables at the start of that range are wrCourse's, though the code never touches them.
- **An offset folded into another TU's relocation (`lis X+0x40@ha; addi X+0x40@l`) is a separate object at that address.**
  Indexing a row of one array (`X[2][c]`) compiles to `addi X@l` and `lfs 0x40(rN)` instead.
  Seen here: wrJetSkiCpu reads `lbl_80171E08+0x40` (now `RampRollTrickTorque`), and as `lbl_80171E08[2][c]` CpuFullDrive went from 0 wrong lines to 9; wrjetski.c now defines `FlipTrickTorque` there, and splits its other combined tables the same way (`TipOverMinUpY`, `StandingFallMinUpY`, `BackwardsFallMinUpY`, `CrouchStickLimit`, `ThrottleStickLimit`).
  The owner's own code reaches them all from its pool base, so it can't tell; only the other TUs' references show the boundaries.
- **Another TU's object can sit inside a pool.**
  Seen here: wrJetSkiCpu addresses its `.rodata` tables from one base up to `base + 0x1274`, and wrReward's announcer table `RewardVoiceLineTimes` lies in the middle of that range, so it is defined in wrJetSkiCpu.c and wrReward.c has an `extern`.
  dtk had named the whole rest of the pool after it (size 0xAC8).
- **Pooling counts references.**
  The count is taken after the IR optimizer (`add_toc_reference` in `refs/mwcc` `TOC.c` pools an object on its third reference), so references that CSE or loop hoisting merged count once.
  Seen here: DrawWavePatchGridStrips reads `WavePatchArray[index].gridDim` and `WavePatchRowSpans[r].start` and `.width`, and stayed unpooled with `if (row > half) r = row + 1; else r = row;`; with `r = row > half ? row + 1 : row;` it addressed both from the pool base like the original (29 wrong lines to 17).
  Reading `gridDim` again inside the loop also pooled it, but the original loads it once.
  Seen here: a function that reads `Bounds[CourseId].minX`, `.maxX`, `.minZ`, `.maxZ` and `RotAdjusts[CourseId]` addressed both statics from one `.data` base.
  Through a local `bounds = &Bounds[CourseId]` it counted one reference and each static got its own `lis`/`addi` (DrawFreeRoamMap).
- **GX vertex arrays in a pool are 32-byte aligned (`ATTRIBUTE_ALIGN(32)`), the other statics are not.**
  Seen here: wrEffects' pool had 0x10-byte gaps before `RetireSplashVerts` and `WakeVerts`; with `ATTRIBUTE_ALIGN(32)` on every array passed to `GXSetArray`, every offset matched and `UpdateJetSkiWaterEffects` went from 8 wrong lines to 0.
  Arrays that only the CPU reads (`RetireSplashParticles` at pool offset 0xD0) stay 16-byte aligned.
- **One `.bss` blob can be several statics.**
  A `DVDFileInfo` (0x3C) followed by `GXTexObj[6]` at +0x3C: with one struct, MWCC folded the +0x3C into every access; with two statics it computed `base + i * 0x20 + 0x3C` once (InitFreeRoamMap).
  The name has to be bigger than 8 bytes to stay in `.bss` (a `char[8]` went to `.sbss`), and 12 fills the gap to the next object.
- **Record tables are probably `[course][rank]`.**
  `Table[i * 3 + j]` is not strength-reduced into pointer steps, `Table[i][j]` is (a 650-line diff became 0 in ResetGameDataToDefaults).
  When the original steps several arrays by a constant per iteration, try 2D arrays first.
- **A read-modify-write of `x`, `y` and `z` where only `y` and `z` get an `addi rA, rBase, off` address register, and `x` is read and stored as `off(rBase)`, is a separate object whose `x` is at the symbol's own address.**
  MWCC keeps `&sym + 4` and `&sym + 8` as common subexpressions but not `&sym` itself, and the pool base comes later, in the backend.
  Seen here: five `static Vec`s where we had `Vec lbl_8025ACE8[5]`, normalized one after the other (InitReplayCameraShotsMaybe_800253d4, 51 wrong lines to 14; the camera modes that read them still matched).
  The same goes for an element's address passed to a call after stores to its fields, `a[2].x = ...; f(&a[2]);`: the IR optimizer reuses the stores' `&a + 56` for the argument, which only moves a few instructions (`tools/mwcc_whatif.py` lists it as a `cse` of `&a + 56`).
  Seen here: `CpuSegment2D CpuNodeSegments[4]` was four statics (CpuUpdateNodeLineDistancesAndDirections, 4 wrong lines to 0).
  A struct of four named `CpuSegment2D` members does no better than the array (4 wrong lines): `&s.b` is a CSE candidate like `&a[2]`.
  To test for it, give one use a differently typed index (`a[2u]`, `a[(s16)2]`) for one build: the CSE needs both constants of the same type, so if that matches, the element is a separate object.
- **A 4-byte object inside a `.bss` pool is a member of a bigger object.**
  Objects of 8 bytes or less go to `.sbss`, so scalars at offsets like `0x80C0`, `0x80C4`, ... of wave.c's pool can't be separate variables; they are in a struct for now (`OceanRippleSim`), whose exact extent is a guess.
- **A loop over two ranges of one array, unrolled by 8 with two pointers, is two arrays.**
  Seen here: `StartingGrid[8 + i] = 0; StartingGrid[18 + i] = 0;` for 10 iterations was unrolled completely, and two arrays of 10 after an 8-entry `StartingGrid` gave the original's `addi r6, rB, 0x1e30; addi r7, rB, 0x1e58` and the factor of 8 (InitRaceProgressAndScores, 505 wrong lines to 465).
- **To check that a function's remaining diff is only the `.data` pool base, define a placeholder array of the right size at the start of the TU's `.data` for one build.**
  Seen here: wrMain's pool starts at `CourseCharaVideoMaskTexPalette`, 0xDC260 bytes of embedded TPLs before its strings, so the original builds string addresses as `addis base, 0xe; subi -0x3b68`.
  A temporary `u8 CourseCharaVideoMaskTexPalette[0xDC260] = { 1 };` made 8 loader functions match (LoadFileAsync and its siblings, SystemAndGraphicsInit) with no other change; remove it afterwards, it is not source.
  The real fix was to extract the four TPLs with dtk (`extract:` in config.yml) and define them as `static u8` arrays first in `src/wrMain.c`, which took wrMain from 13 to 21 matching functions; a TPL's extent can be computed from its header (image and palette offsets, sizes by texture format).
