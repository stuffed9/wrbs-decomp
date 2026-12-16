# Decompilation queue

The nonmatching game functions, with how often each was attempted, so that a session works on the functions with something new to try.
It is written by `tools/decomp_queue.py` (see its docstring and the `decomp-queue` skill): don't edit the table by hand, use `record` and `reopen`.
`wrong` is the count of wrong asm lines with symbol names masked, `kind` and `left` are those of `tools/near_misses.py` (`left`: for `struct`, the lines still wrong with registers and `r1` offsets masked).
`proof`: for the functions whose instructions match with registers or `r1` offsets masked, the verdict of `tools/asm_equiv.py`: `equiv` (proven to compute the same as the original, only the register numbering is left; picked last, and worth an attempt only when `mwcc_explain.py --bands` finds an exact order), `differs` (some value comes from another instruction: the source's shape differs, or it is a logic bug), `unsupported`.
`status`: `open` (not tried, or reopened with a lead), `improved` (the last attempt lowered the count), `stuck` (no new idea left: parked, never picked), `data-blocked` (only data differs, such as pool offsets or labels, until the unit's data is split).
`lead`: why an open function is worth another try (a new rule, tool or sweep hit, another function's fix); the next attempt clears it.
The reasons a function doesn't match go in the `TODO` above it in the source, not in `note`.

20 functions: 3 open, 3 improved, 14 stuck, 0 data-blocked.

| unit | function | wrong | kind | left | proof | size | attempts | last | status | group | lead | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| wrRaceLogic | UpdateRaceLogic | 8 | regs |  | equiv | 0x13C8 | 11 | 2026-12-16 | open |  | find a plausible source that keeps a pool+0x20 value live from the start of the race branch (print_probe --arith: a dead carry of &RaceContexts there matches fully, 2026-12-16) | 86 to 8, registers only: 3 dead prints (maybe fakematches) fix the pool base and stunt case 0; first rank loop r4/r5 swapped |
| wrAnimData | BuildHoldOnPose | 19 | regs |  | equiv | 0x2048 | 13 | 2026-12-16 | open |  | a second read of sx in the shoulder block that a developer would write, to stop its exprprop into the first product (mwcc_whatif exprprop#6: 19 to 13; f64 print breaks operand order, wt1 2026-12-16) | registers only, 19: whatif exprprop of sx gives 13, but f64 prints of sx break the products' order |
| wrRiderStuntPose | BuildHandstandPose | 102 | regs |  | equiv | 0xFCC | 15 | 2026-12-16 | open |  | print of an expression that the later inlined code recomputes from playerId, a CSE that adds its 2 missing neighbours (AdpDecodeStereo's header >> 4, 2026-12-16) | 163/34 to 102/0, registers only: f64 print of the lean offsets stops offX's exprprop, k after dx (print may be a fakematch); jetSki GPRs, right elbow FPRs left |
| wave | WavePatchInit | 10 | regs |  | equiv | 0x948 | 11 | 2026-12-10 | improved |  |  | registers only (10, 0 masked): span loop's half * half is an IR-hoisted temp where the original's backend hoists it; no spelling |
| image | LoadMenuSprite | 17 | regs |  | equiv | 0x2BC | 11 | 2026-12-11 | improved |  |  | 51 to 17 (0 left), registers only: pad local read by a stripped print (accepted); file, pal, walker, first rounded left |
| wave | UpdateJetSkiWake | 86 | regs |  | equiv | 0x1254 | 10 | 2026-12-10 | improved |  |  | 119 to 86, registers only: turnF local, n counter, mixed diff/sum (count); wake switch and 1P coupling loop left |
| wrAnimData | BuildFallenPose | 150 | struct | 2 |  | 0x2500 | 11 | 2026-12-16 | stuck |  |  | registers only: skeleton must be numbered after the lookup's mulli or have 5 fewer neighbours; no C variable can (see TODO) |
| wrEffects | UpdateJetSkiNozzleJet | 104 | struct | 2 |  | 0x8A0 | 13 | 2026-12-10 | stuck |  |  | registers only: original's load order is a first-run codegen tie; --bands leaves 49, graph or kinds differ |
| wave | WaveLinearizeTexData | 354 | struct | 4 |  | 0x4B4 | 10 | 2026-12-10 | stuck |  |  | registers plus a tie: patched compiler (address first) matches instructions but i still has 2 extra neighbours |
| wrMain | main | 8 | struct | 4 |  | 0x600 | 10 | 2026-12-10 | stuck |  |  | NextGameState reload in RACE/REPLAY: no CSE kill in the asm; only pragma global_optimizer off + odd local matches (fakematch) |
| wrMainMenu | RecordsCycleCourse | 12 | struct | 4 |  | 0xC4 | 11 | 2026-12-08 | stuck |  |  | first-pass tie of the pre-loop state addi vs the hoisted CourseMenuOrder addi, lbzx/add critical path (12, 4) |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeIn | 28 | struct | 21 |  | 0xA14 | 8 | 2026-12-07 | stuck | day-table-fades |  | registers only, preheader colouring after the spill round: a first-pass node the final code lost |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeOut | 28 | struct | 21 |  | 0xA3C | 9 | 2026-12-07 | stuck | day-table-fades |  | same as FadeIn |
| wrEffects | UpdateJetSkiSprayParticles | 61 | struct | 24 |  | 0x1D10 | 12 | 2026-12-11 | stuck |  |  | 61/24: preheader order needs a bare no-op statement reading 10.0f (fakematch); screen box registers |
| wrRiderStuntPose | BuildStandingPose | 84 | struct | 28 |  | 0x86C | 15 | 2026-12-16 | stuck |  |  | registers only (84, 28): lead checked, no block cut to move, no exprprop to stop (f64 print sweep of the pelvis locals) |
| wrReplay | UpdateCameraMode13 | 183 | struct | 44 |  | 0x92C | 12 | 2026-12-10 | stuck |  |  | 183/44: frame says cur went through an inline; only the rejected u-factor helper gives the weight CSE |
| wrMainMenu | DrawCharacterSelect | 2 | regs |  | equiv | 0x4B4 | 8 | 2026-12-05 | stuck |  |  | registers only, 1 register (descriptor r5): colour computed before the descriptor store in the original |
| binView | SetMaterialTevStages | 2 | regs |  | equiv | 0xE2C | 8 | 2026-12-06 | stuck |  |  | registers only: env bit r4 vs r0; scheduler pick (start cycle, conflicts, height), no spelling found |
| wrMainMenu | DrawMultiplayerCharSelectPickPanel | 4 | regs |  | equiv | 0x478 | 9 | 2026-12-08 | stuck |  |  | registers only, 4 lines: labelY load must be numbered first; args generate in order, no call |
| waveBG | WaveBGDrawVariantA | 11 | regs |  | equiv | 0x1244 | 11 | 2026-12-10 | stuck |  |  | registers only, 11; dyA's value needs 4 fewer neighbours, which no first-pass input order of our graph gives: the original's block had another node before colouring |
