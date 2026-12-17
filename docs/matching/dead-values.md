# Dead values: reads, prints and carries that leave no instruction

When a register differs and no instruction in the asm explains it, or the original saves a register that it never uses, the original probably had a value that the compiler deleted after it chose the registers.
This file has the mechanism, the spellings that keep such a value alive until colouring, the tool that searches for them, and the rules on which ones we keep.
Read [register-allocation.md](register-allocation.md) first for how the colouring works.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

## Rules on keeping them

A dead value is invented code: the rule for it is in the Fakematches section of `CLAUDE.md` (a print that reads like something a developer would print is allowed, a dead value with no meaning is not).
How to apply it:

- `DEBUG_PRINT(...)` (`include/wr/debugprint.h`, fabricated after pikmin's release `PRINT`) is the way to write a dead read, from the reads the function needs, also when it only brings a function closer to a match.
  Check that the unit includes `wr/debugprint.h` before you score a print: without it the print compiles as a call to an undeclared function, and its score says nothing.
  `try_variants.py` and `variant_ledger.py` add the include to a variant that writes `DEBUG_PRINT` since 2026-12-16 (`print_probe.py` always did); ledger notes from before then on such variants scored calls.
  Seen here: BuildHoldOnPose's `(f64)sx` prints were scored as calls (40 masked wrong lines) and dropped; stripped, the same print gave 13 from 19.
  Keep it if no more plausible spelling replaces it.
- Rejected so far (2026-12-06, 2026-12-07): InitWallCollisionGrid's `prims / 1000`, InitTerrainCollisionGrid's two values (both functions matched later with no print, below), and DrawMemCardMessageBox (accepted later, below).
- Prints with a slip in their value (an offset where a size belongs, a stale or doubly applied value) are listed in their functions' `TODO`s and have not been ruled on.
- Don't write `DEBUG_PRINT` inside an otherwise empty `if`: `if (cond) { DEBUG_PRINT(...); }` changed the code of OnMusicStreamStatusFetched, GetWeatherIndexForDifficulty and AppendRecPipesToWorldOBBs (0 to 9, 2 and 1), so those keep `if (cond) {}`.

## The mechanism

From refs/mwcc; each rule was checked in the source.

- **The colouring runs before the peephole, and both delete code that still had neighbours when the registers were chosen.**
  `Peephole_OptimizeBlocks` (`Peephole.c`) runs after colouring: it deletes a definition that is dead by then (`fn_004cc040`), a store of a value just loaded from the same address (`eliminate_redundant_store`), a copy whose two sides got one register, and it writes a load straight into the register of an `mr` that copies it (`retarget_reaching_def_register`).
- **The colouring itself deletes dead instructions only after it has computed liveness from them.**
  `SpillCode_MarkLastUses` (`InterferenceGraph.c`) walks each block back from its live-out and unlinks the dead instructions as it goes, so a value read only by a dead instruction in a later block stays live through the blocks before it.
- **An instruction that writes a special register or a condition register field is never dead before colouring** (`SpillCode_IsDeadInstruction`, `LiveVariables.c`, returns 0 for any `PCOp_SPR` or `PCOp_CRFIELD` definition).
  So a dead `srawi`, `addic`, `subfc` or `subfe` (each writes XER's carry) stays and interferes with every value live beside it, and the peephole deletes it after colouring; a dead `neg`, `cntlzw` or `rlwinm` is gone before colouring and interferes with nothing.
  But the first scheduling still sees it: the global optimizer keeps it, and the colouring deletes it only after that scheduling, so it adds height and dependents to the values it reads, which can change their order and so the colouring.
  Seen here: `DEBUG_PRINT("env %d\n", (u8)env);` reaches the first scheduling as a dead `clrlwi` after the `subfe` of `env = (...) != 0`, one cycle more on the `env` chain, and moves the `neg` before the next test's `rlwinm` (SetMaterialTevStages: the bit's register became the original's, another moved; not kept, see its `TODO`).
  Which dead reads reach the backend at all differs: a cast (`(u8)env`) or a comparison (`!env`, `env == 0`) of a local is still there at the first scheduling, where `env + 1` and `env >> 1` were gone by then (the `srawi` of `env >> 1` is generated, and the global optimizer deletes it).
  Not yet seen here: a dead compare or record form (`cmpwi`, `add.`) should stay the same way.
- **What reaches the backend at all is decided earlier, by the front end and the IR optimizer.**
  The front end replaces an expression statement whose top is a load by its address, again until something else is on top, and deletes what is left if it is a bare variable or constant (seen in `mwcc_explain.py --section "STATEMENTS BEFORE IR"`, 2026-12-06).
  So `x;`, `*p;` and `a[0];` are gone before the IR, `p->f;` stays as the address `p + off` (which code generation then drops), and any arithmetic or cast on top keeps the whole expression, loads inside it included (`*alpha + 16`, `(u8)frame[0]`, `mat->keys[k0].time[i] * 16`).
  The IR then removes an empty `if` in a loop and a dead store ("Removing If/IfNot_Goto next", "Nop out with side-effects checking"), but an empty `if` at a function's top level reaches it as an expression statement and stays, and so do an assignment nested in another (`course = (ll = x)`) and a `DEBUG_PRINT` argument, in a loop too.
  `DEBUG_PRINT("fmt", a, b);` expands to the comma expression `("fmt", a, b);`, so the same rules apply to each argument, and the format string is not emitted.

## Which dead values survive

- **A carry chain**: a signed `/`, `%` or `>>` by a power of two, a constant minus a value (`subfic`), a `long long` sign extension, or `x != 0` computed as a value (`addic; subfe`).
  A signed `/` or `%` by a constant that is not a power of two does it too: its magic-number division ends with a `srawi`.
- **A load kept by arithmetic or a cast on top of it**, in a print or a bare statement: `(int)x`, `(void)x`, `*alpha + 16`, `Table[load]`.
  A dead `Table[load]` keeps the inner load to the backend, where a dead plain load (`WeatherForecast[race];`, `s->field;`) leaves only the index CSE or nothing.
  The read must use the value itself, not an address that a CSE already holds: `JetSkis[playerId].character;` changed nothing in BuildHandstandPose.
- **Not**: a plain local as the argument (`("%f", dx)`), a volatile read (it changed FadeOutMusic's `Music.state;`, 0 to 4), `diff;`, `diff = diff;`, `if (playerId) {}` in a loop.
- **Often not inside an inlined function**: a print in the body of a `static` helper that the caller expands leaves the caller's code as it is without it, even when it reads memory through a parameter (`DEBUG_PRINT("header %02x\n", (u8)*hdr);` in AdpDecodeStereo's `AdpDecodeNibble`, the same code as without it); put the read in the caller.
  A cast read of a global did reach the caller from a helper with no parameters: `(int)CharSelectCursor` at the top of DrawCharacterSelectArrow gave the same code as in DrawCharacterSelect before the call, and `CurrentMenuSpritePtr->descriptor / 2` there reached the first scheduling as a dead `lha`, `srawi` and `addze`.
- **A cast of a float local to `f64` keeps the read and leaves no code**, where the plain local is dropped and `(int)` leaves an `fctiwz`: `DEBUG_PRINT("perp %f %f %f d %f %f %f\n", (f64)perpX, ...)` matched SolveHandlebarPoleJointsMaybe (65 masked wrong lines to 0), and `(f32)` casts did the same.
  A print of the test's own sum, `dx * perpX + dy * perpY + dz * perpZ`, changed nothing there (65).
  The cast read is a second read that keeps the IR's expression propagation from moving a local read once in its block into that read.
  Seen here: BuildHandstandPose's `offX = lean * jetSki->leftDir.x;` is read once before the elbow's reach test (its other read is past the branch), so its expression went into the elbow's x as a common subexpression that took offX's register; `DEBUG_PRINT("off %f %f %f\n", (f64)offX, (f64)offY, (f64)offZ);` after it took 163 wrong lines (34 with registers masked) to 126 (0).
  `mwcc_whatif.py` names it as its best `exprprop` reversal, and `mwcc_explain.py` shows the symptom: the named local is coloured late with "original ?" while an `IR common subexpression` holds its value.
- **A float cast can stay as real code**: `(int)` of a float local leaves an `fctiwz` and a `stfd` (FFTStereo's `(int)toSinIdx`, 66 to 28 masked wrong lines but 4 to 6 with registers masked).
  Check the diff of a float cast for added instructions before trusting its score.
  `(int)track` and `(void)track` on an `s32` did the same in BuildStandingPose (152 to 94).
- **A parameter as an extra argument can hurt**: `DEBUG_PRINT("player %d retired, speed %f\n", player, JetSkis[player].curSpeed);` gave 264 masked wrong lines in UpdatePlayerStuntModeProgress, where the print without `player` matched; leave out arguments that the read doesn't need.
- **A print that helps only when it reads through the array, not through the pointer local, can stand in for a second address computation**: WaveGenInit's print of `OceanCrestTintConfigTable[CourseId][WeatherIndex].tintR` took 91 masked wrong lines to 80, and the table indexed in the condition with the pointer set in the body matched without it (see [loads-stores-cse.md](loads-stores-cse.md)).

## What a dead value changes

- **One more neighbour for the values live beside it**, which moves their registers.
  The colouring order still matters: a named local's definition is coloured among the named locals, a temp's among the temps, before every named local.
  Seen here: RaceResultsScreenInit's `totalTimeMs` was `r3` where the original has `r5`; `DEBUG_PRINT("time %d.%03d\n", totalTimeMs / 1000, totalTimeMs % 1000);` before `PasswordTotalTimeMs += totalTimeMs;` matched (3 wrong lines to 0), while the print after the add, or the plain value, did not.
  An `s64 totalTimeMs` was the clue: its dead high word gave `r5` too, with extra instructions; it explains CourseSelectCycleCourse's permuter fakematch `course = (ll = CourseMenuOrder[...]);` with a `long long ll` too.
- **A value live across a call, so a saved register where ours has none, or a saved register that the original never uses** (`stmw r16` with no `r17` anywhere).
  Seen here: `DEBUG_PRINT("%s", WeatherDebugNames[diff]);` after the last statement kept `diff` and the pooled `.data` base in `r30` and `r31` across `rand()` (PickChampionshipWeatherForecast, 20 masked wrong lines to 0).
  Where the unused register falls in the colouring tells what the dead value was: one coloured among the named locals is a local, and one coloured among the IR temps is a hoisted address, numbered by where its statement is generated.
  A dead read in a loop keeps its loop-invariant addresses hoisted into saved registers, and its index computed where it stands.
  Seen here: a local `weather = WeatherForecast[race];` read only in a print as `WeatherDebugNames[weather]`, declared between `course` and `n`, with the print after the inner loop, gave PickWeatherVariantPerCourse's two unused saved registers, `r17` from the local and `r26` from the print's hoisted base (14 to 2 with a declaration order).
  Through a pointer: dead reads through both keys after GXSetTevColor made `mat + k0 * 0x26` an IR common subexpression live across the call (SetAnimatedMaterialTextures, 12 masked wrong lines to 7; but see the warning in [Rejected and open cases](#rejected-and-open-cases): its source had no print).
- **An earlier creation of a common subexpression**: a print at the top of a block that reads through the same address creates the CSE there, before the block's first statement evaluates its own left operand, so their values are numbered in the other order.
  Seen here: `DEBUG_PRINT("colors %d -> %d\n", mat->keys[k0].colorIdx, mat->keys[k1].colorIdx);` at the top of the `if` made the `k0 * 0x26` multiply come before the `CurScenePtr` load of `c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx];`, which swapped their r3/r4 to the original's (SetAnimatedMaterialTextures, 7 masked wrong lines to 3; `print_probe.py` found it); moving the block's existing print there instead gave 20.
  A measured effect, not a known source: that function matched with no print (the warning below).
- **A later propagation**: a print of an expression that reads a local counts as a read in the IR's first pass, so the local isn't propagated there; when the first pass's CSE then folds one of the two reads into a temp, the second pass propagates the local into the read that is left.
  The print itself stays in the IR (`IroTransform_SimplifyLinear` deletes no expression statement but a bare operand), so a read that no CSE removes blocks the second pass too.
  Seen here: `DEBUG_PRINT("dot %f\n", dx * up->x + dy * up->y + dz * up->z);` before the test of the same dot product matched PinLeftFootToPoseAtLowSpeedMaybe (6 to 0), and `DEBUG_PRINT("animal %s\n", AnimalDefinitions[type].name);` after `type = animal->type;` matched RegisterAnimalPrisms (4 to 0).
  The print's own read can be the one folded: `DEBUG_PRINT("foot x %f\n", end->pos.x + k * dx);` right after `e.x = k * dx;` matched BendLegForLeanMaybe (5 to 0), its `k * dx` becoming e.x's temp in the first pass, made at the print ahead of dy's and dz's, and dx's temp made in the second pass at the e.x line.
  A bare `DEBUG_PRINT("%f", k * dx);` gave 20 there: a statement's top expression is never a CSE candidate (`IroCSE_ClearExpr` lists only the expressions that another node reads), so its read of dx stays in both passes.
  Why this matters for the CSE temps is in [regalloc-named-locals.md](regalloc-named-locals.md) (the first note).
- **A propagation in the last unrolled copy only**: in a loop that the IR unrolls by 8, the original's last copy and remainder loop load and round into temps (coloured first), and the seven other copies into variables (later webs, coloured late).
  The IR's expression propagation moves a local's expression into its read only when the local is read once after it in the block, and after unrolling each copy's local is read again by every later copy, so only the last copy's read is single; but before unrolling the body is one copy, so the local has to be read a second time there by something that is gone before unrolling.
  A dead store does it: pass 0 propagates expressions first and removes dead stores after (`IRO_UseDef`), before `IRO_LoopUnroller`; a print's argument doesn't, since it is no read there.
  Seen here: `size = file[i + 1]; rounded = OSRoundUp32B(size); pad = rounded - size; DEBUG_PRINT("...", i, size, pad); offset += rounded;` with `pad` read by nothing else gave every instruction of LoadMenuSprite (51 masked wrong lines to 17, registers only), where the body without `pad` propagated in every copy (86) and `size = OSRoundUp32B(size);` in none (51); `mwcc_whatif.py` listed the blocked propagations as `exprprop` near misses ("read 2 times in its block").
- **A read of an array row at another index keeps the row's address a value of its own**: the CSE shares it with the read, so it isn't folded into the stores' displacements, and a later `rec += j` adds into a new register.
  Seen here: `DEBUG_PRINT("stunt record %d: %d\n", k, StuntRecordsNormal[CourseId][k].timeMs);` after the loop that shifts the records gave UpdateRaceLogic's case 0 the original's `add r11, r24, r11`, where `rec += j` alone added in place (4 wrong lines to 0); a read at `[j]` CSEs with the sum instead and changes nothing.
- **A read through an array in a later loop makes an earlier loop's start address an IR common subexpression**: both loops start their pointer at the same constant address, and the CSE temp, numbered below the codegen temps, is coloured after the earlier loop's hoisted bound instead of before it.
  Seen here, not solved: UpdateRaceLogic's print of `RaceContexts[i].rankScoreMaybe` in the loop after the first rank loop swapped that loop's pointer and `NumCharactersInRace` (r4 and r5); without the print the pointer is a codegen temp numbered after the bound, as in the original.
- **A dead use of a bare array address at a loop's head makes the loop's start pointer a copy of it**: the backend's value numbering finds the same `addi` in the block, and the copy is coalesced after colouring, so only the numbering changes.
  Seen here, not solved: `(u8)RaceContexts` or `(s32)RaceContexts / 2` before a loop over `RaceContexts[i]` gave UpdateRaceLogic every register (82 masked wrong lines to 0), a fakematch; `mwcc_whatif.py` found 15 copies whose keeping did the same.
- **A copy made for a print is coalesced after the first scheduling, so its block is scheduled again** (see [scheduling.md](scheduling.md), the second run), which can reorder a block whose first run was right.
  Seen here: `DEBUG_PRINT("time %d\n", (int)time);` after UpdateRaceLogic's VS split time read gave every register, but the load went into a temp copied to `time`; with the copy gone, the second run moved the `extsh.` of the next test ahead of the first load (2 wrong lines), so the original had no copy in that block.
- **A value made by a CSE**: `(u8)frame[0]` in a print before `header = frame[0]` gave AdpDecodeStereo's `lbz r0; extsb r18, r0` for the left channel (7 to 5).
  The right channel needed three reads in one print after `header = frame[1]; data = frame[i + 4];`: `(u8)frame[1]` for the load's CSE, `header >> 4` (a CSE with the inlined helper's predictor, which keeps the header's web longer), and `(u8)data`, a second read that keeps `data` a named local, numbered below the CSE temps (5 to 0; `(u8)frame[1]` alone 50, without `(u8)data` 10, `data` with no cast 10, with `header & 0xF` added 56).
- **A print in the caller of a global that an inlined helper's local is initialised from turns that local into an IR CSE temp**: the helper's initialiser becomes the CSE's second use, the local's copy is propagated away, and its value moves from the inline objects' numbers to the CSE band (below the strength-reduction temps); the global must be read through arithmetic or a cast, since a bare one is dropped.
  Seen here, not solved: LoadMenuSprite's `DEBUG_PRINT("hud files at %p\n", (u8*)HudDataFile + HudDataHeaderSize);` before the inlined call made `offset` and `file` CSE temps in the order that `mwcc_explain.py --bands` asks for, but the first unrolled copy's `rounded` must then be numbered below them too (17 masked wrong lines to 73, 22 with registers masked; its `TODO`).
- **A dead value kept in a local doesn't reach a later print, but the same expression written again does**: the local's dead read is dropped, while the second expression is a CSE of the first, which then stays live down to it.
  Seen here: in InitTerrainCollisionGrid, `prims / 1000` printed at the top and again before the last statement gave 4 wrong lines, where one print gives 11 and `v = prims / 1000;` printed there gives 16, the same as no print (not kept: the value means nothing, and the function matched later with no print).
- **The schedule of its block**, since the scheduler runs before colouring deletes the dead instructions.
  The first scheduling run puts a `srawi` with no consumer last in its block, so the load that feeds it lives across everything scheduled before it, even a spill reload inserted later; a dead `mulhw` chain makes its load the head of the longest chain and moves an independent `lis` later.
  Seen here: `DEBUG_PRINT("P%d: lap 3 racing line\n", player + 1);` leaves an `extsh` of player that gave the original's order of the block's loads and stores (UpdatePlayerRaceProgress, 47 lines with registers masked to 40); `player` alone left nothing.
  A dead load at the head of a block (a cast of a global, like `(int)` of an `s16`, which the front end keeps) is as high as the block's first real load, so the first run issues it in the same cycle and everything behind that load comes a cycle later.
  Seen here: `DEBUG_PRINT("cursor %d\n", (int)CharSelectCursor);` after Setup2DRenderState moved the arrow's `sth` of its descriptor 13 after the color's `addi`, so the 13 was live beside the color (in `r0`) and got the original's `r5` (DrawCharacterSelect, 2 wrong lines to 0); any dead global load there did the same, a plain `CharSelectCursor` (dropped by the front end) or a field read through `CurrentMenuSpritePtr` didn't, and `print_probe.py` missed it because it tries a global read plain, not cast (`--casts` tries them now, and found this one with the print removed).
  `DEBUG_PRINT("career points %d\n", ChampionshipCareerPoints[CourseDifficulty]);` right after the `setCardData` that saves the points took RaceResultsScreenInit from 26 to 3 masked wrong lines, where one statement later it gave 6.
- **A value from the previous iteration**: in a loop, a dead read placed above a local's assignment reads the previous iteration's value, so the local lives across the back edge and before it is set.
  When `mwcc_explain.py`'s replay says that a local must be live before its definition, this is the candidate (`print_probe.py --early` tries such reads).
  Seen here: `DEBUG_PRINT("course %d difficulty %d\n", course, (int)inDifficulty);` before the inDifficulty load matched CourseSelectCycleCourse (2 wrong lines to 0); accepted 2026-12-08 as possibly a fakematch.
- **A sign extension done before a branch, into a register of its own (`lbz r4; extsb r5, r4` ahead of the first test of an `&&`)**: a print of the later test's comparison on an `s8` local, right after the local is set, leaves an `extsb` in that block, and the backend's value numbering turns the test's own `extsb` in the next block into a copy of it.
  The extended value is then a codegen temp, numbered late and coloured early, beside the loop's bases.
  Seen here: `inDifficulty = CourseInDifficulty[course]; DEBUG_PRINT("course %d in difficulty %d\n", course, inDifficulty == 1);` with `s8 inDifficulty` before `if (inMode == 1 && inDifficulty == 1)` matched RecordsCycleCourse (21 masked wrong lines to 0); `(int)inDifficulty` or `inDifficulty != 0` in the print, or an `int` local, gave 20 to 25.
  `u8 course` had given the same registers (5) by making the course a late temp instead, with a `clrlwi` the original doesn't have.
- **A dead carry read far below its operand's last visible use keeps the operand live across the calls in between**, so the original saves one more register than its code needs.
  Seen here, not solved: InitSound's rounded `arenaHi`, read by `DEBUG_PRINT("%d", (s32)arenaHi / 2);`, claims `r30` and pushes the AuxChorus base to `r29` as in the original (28 masked wrong lines to 13), but colours in the wrong order.
  The order comes right when the rounded value is a codegen temp instead of a later web of `arenaHi` (every instruction and register, 0 masked lines, with a fakematch spelling; see the note on values used only as call arguments in [copies-and-coalescing.md](copies-and-coalescing.md), and the function's `TODO`).
- **A dead read of a call's result after a later call leaves the copy of the result (`addi r30, r3, 0x0`)**: the read's own instructions are deleted, but not the copy out of `r3` that only they read, so such a read can't stand for a saved register that the original has with no instruction.
  Seen here: in InitSound, `base = ARGetBaseAddress();` read by a print after sndVolume gave every register but kept the copy (2 masked wrong lines), and sndInit's result did the same.

A dead value needs no carry chain to change the first scheduling, which runs before the colouring deletes it: in UpdateWaveZones a dead `-lap`, `lap * 2`, `lap & 1`, `3 - lap` or `NumLaps - lap` after the clamp gives the `andc` of lap a second dependent, which moves it ahead of a `lis` (2 masked lines to 0), while `lap + 1`, `lap - 1`, `lap + 8`, `1 << lap` and `0x100 << lap` don't (not checked why; a shift's `li` may not be issued yet, so that the `andc` is not its last input).
The print kept there is `DEBUG_PRINT("lap %d, %d to go\n", lap + 1, NumLaps - lap);`.

## Finding them

- **A print that a sibling needed belongs in the sibling's copy of the code, with the locals it prints**: a probe that prints only the function's existing locals can't find it, because the printed values are expressions there.
  The sign is in the registers: a scalar and the three products it scales in ascending volatile registers in declaration order (`f10`, then `f11`, `f12`, with the last product in a lower one), all coloured after the block's temps, are named locals, and single-use locals stay variables only through a print, since the IR's expression propagation folds them into their uses.
  Seen here: BuildStandingPose's `offX = lean * jetSki->leftDir.x;` (and y, z) with BuildHandstandPose's `DEBUG_PRINT("off %f %f %f\n", (f64)offX, (f64)offY, (f64)offZ);` gave the pelvis block the original's instruction order (84 wrong lines to 72, 28 with registers masked to 0), where the offsets as locals without the print compile to the same code as the products written inline, and 25 attempts had printed only the locals that the function already had.

  A dead load through an address that the block's other loads share takes the load/store unit for a cycle (the 603 model issues one access a cycle), so the loads generated after it come a cycle later and the shared address lives across one more of the block's integer instructions.
  Suspect it when a probe that adds loads or stores to the block gives the original's registers, when the colouring replay wants the address to have one more neighbour, and most of all when the function has an unexplained 4-byte frame slot: the slot can be the local that the dead load was assigned to.
  To test it, put a cast read of each table that the function reads elsewhere, at the same index, before each statement of the block (`(int)DayTableTotalY[GameKind.difficulty];`): the tables indexed the same way share the address.
  Seen here: `totalY = DayTableTotalY[GameKind.difficulty]; DEBUG_PRINT("total y %d\n", totalY + 5);` before the three `DayTableFirst*Y[GameKind.difficulty]` loads of the first loop's setup issues them at cycles 8, 9 and 10 instead of 7, 8 and 9, so their address is still live when the hoisted `x + labelX` is issued, and after the spill round it takes `r3` before the reloads of `x` (DrawChampionshipDayWeatherTableFadeIn and FadeOut, 28 masked wrong lines to 0 each, after 25 attempts on statement orders and scheduler picks).
  The local also fills the 4-byte slot that the two functions and the plain DrawChampionshipDayWeatherTable had as a pad; which table, the local's type and the print's expression are not known (`totalY + 5` and `(int)totalY` match, a plain `totalY` is dropped, and the assignment alone is removed as dead).
- **Before looking for a dead value, try the file's own idioms for the code that is there: a dead chain that matches can stand in for instructions that a later pass folded away.**
  A dead `mulhw` chain at the top of a block keeps the integer unit busy in the first scheduling the way the `addi`s of a stepped pointer do, and the peephole deletes both after colouring.
  Seen here: InitWallCollisionGrid matched with a print of its data's size in KB, and InitTerrainCollisionGrid with two prints, after a week of searching; any `x / C` of a loaded offset or count at the top matched the wall.
  Both matched with no print once their offsets were read through a pointer stepped with `*++offset`, as their caller InitStaticCollisionFromEnvFile reads its own (2026-12-10; see the pointer-step note in [scheduling-spellings.md](scheduling-spellings.md)).
- **Search what a developer would print, not only the function's own reads.**
  `print_probe.py` and arithmetic on the function's locals find that a dead value is there, but the values they find often mean nothing; a list of useful facts about the data (counts, sizes in bytes or KB, dimensions), each tried at every place, can find one that does, from a field the function never reads.
  Seen here: InitCourseNST's scene size in KB (below).
  InitWallCollisionGrid's size in KB, from a `numCells` that the function reads nowhere else, matched too (2026-12-08), but it was not the source (the note above).
- **Check a candidate's value in the game's data**: a value that is the same in every file, or always 0, means nothing however well it matches.
  Seen here: InitTerrainCollisionGrid's `primitivesOffset` is 92 in every course `.env` (the descriptor and the header before the triangles), so its print of `prims / sizeof(TerrainTriangle)` was 1, not a triangle count (2026-12-08).
- `tools/print_probe.py` tries a print of every read of a function at every statement boundary; `--arith` tries dead arithmetic (carries) on each value, `--early` reads a local above its first appearance.
  A hit says that the original had a dead value there, not which one: write what a developer would print.
  Its "first appearance" is in the source text, so in an if/else chain that sets a local in each branch it also reads the local above its assignment in the later branches, which only makes the local live from the entry (WaveBGUpdateLoadingScreen's `dy / 2`, 44 to 28, not a lead: the function matched with `dy` as an inline helper's result, see [regalloc-named-locals.md](regalloc-named-locals.md)).
  Before 2026-12-06 it skipped the boundary before an assignment to a variable or an array element, and every chain indexed by `i` or `j`: results of earlier runs miss those places.
- **When `mwcc_explain.py --edits ...,neighbours` gives every register with `neighbours V +1` for several unrelated nodes, find the nodes whose degree the edit really needs**: replay with `degree` edits on V's neighbours (`mwcc_colouring.simulate`) and drop them one at a time while every register stays right.
  The few left are what a missing value must sit beside, and a value that leaves no instruction there is a print: run `print_probe.py` and keep the hits where those nodes are live.
  Seen here: in UpdatePlayerRaceProgress, `neighbours +1` on four nodes each gave every register, and all four came down to one more neighbour for the two CSEs of `player`; `DEBUG_PRINT("P%d: buoy passed\n", player + 1);` on a passed track buoy matched it (289 to 0).
- When `--replay "link"` or a kept copy gives every register but no visible instruction explains it, look for one of these.
  In RecordsCycleCourse, `mwcc_whatif.py --greedy` keeps the copy of `start` for the compare, which gets `start`'s register and so leaves no `mr` (9 wrong lines, 0 masked).
- A print that lowers the masked count a lot can still change the code: check `mwcc_explain.py --diff`.
  In UpdatePlayerRaceProgress, `JetSkis[player].isCpuControlled` after the call that reads it kept the `JetSkis` offset in a saved register across the call (397 masked to 182), by chance.

## Rejected and open cases

These are recorded in each function's `TODO` too.

- A warning from SetAnimatedMaterialTextures: two prints, of the keys' colour indices (accepted 2026-12-08) and of their times, took it from 12 masked wrong lines to 3, and it matched with no print once its colour code was a loop of one iteration ([loops.md](loops.md#loop-invariant-code)).
  Prints that fix the registers of a block can stand in for a missing structure around it: when one is left with a last difference that no print reaches, try the structure without the prints.
- InitWallCollisionGrid: `DEBUG_PRINT("wall grid %d KB\n", (cells + grid->numCells * 2) / 1000);` before the four stores, in place of an empty `if (header == 0) {}`, matched (2 to 0), committed 2026-12-08 as a size print like InitCourseNST's.
  Replaced 2026-12-10: the function matches with no print, its offsets read through a stepped pointer (see "Finding them").
- InitTerrainCollisionGrid (15 to 0): an empty check and prints of `prims / 1000`, `lists % 4`; rejected, no meaning found, and `prims` is the same in every course.
  Matched 2026-12-10 with no print, like InitWallCollisionGrid.
- InitCourseNST: `DEBUG_PRINT("course scene %d: %d KB\n", k, CourseSceneQvStruct[k].sceneSizeBytes / 1024);` at the end of the loop body put the size's load in `r0` across the spill reload of `k` and matched (4 to 0 masked); the scene size in KB is kept.
- CourseSelectCycleCourse: a trace of each try placed one line early, which prints the previous try's `inDifficulty`; accepted (2026-12-08) with a `TODO` saying it looks sloppy and may be a fakematch, because the loop was visibly debugged (its OSReport). The dead carry with an empty range check stays rejected.
- DrawMemCardMessageBox: `DEBUG_PRINT("alpha %d\n", (textColor.a * alpha) >> 8);` after the `textColor.a` line, a copy of that line's right-hand side, matched (24 to 0 masked); rejected 2026-12-07, accepted 2026-12-09 with a `TODO` saying it may be a fakematch.
  Only a dead value that sets the carry and reads a colour channel works there (`255 - x`, `x / 2`, a signed shift); a dead compare, an empty `if` or a self-assignment of a channel is deleted too early (24), and a print of `alpha` or `pulse` keeps them live and is far worse (68 to 134).
- UpdateCameraInputAndTargets: `DEBUG_PRINT("turbo %d\n", JetSkis[0].turboFramesLeft);` before the player loop leaves the `JetSkis` address in the entry block, where value numbering reuses it for the loop's `JetSkis[PlayerWindowToRender]` (3 wrong lines with a `skis` local, 12 without, to 0); accepted (2026-12-08) as the field the function tests, read for player 0 as in one player testing. Any constant index or field works; `JetSkis[PlayerWindowToRender]` in the print doesn't (25).
- AddCourseOutBuoys_ByDifficulty: `DEBUG_PRINT(..., (int)def->type)` right after `def`'s lookup gives `def`'s load a dependent in the first scheduling, against the self-copy of `buoy = &CourseOutBuoys[NumCourseOutBuoys];` (9 wrong lines to 0, see [scheduling-spellings.md](scheduling-spellings.md)); `def == NULL` and `def->type + 1` work too, `def->type`, `def`, `(int)def` and `def != NULL` don't.
- LeanRiderPoseBySlipMaybe: `(int)moveZ` (68 to 57) works only because the float conversion stays as code; `(int)track` in its copy of the track loop gave 212.
