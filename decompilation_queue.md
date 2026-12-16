# Decompilation queue

The nonmatching game functions, with how often each was attempted, so that a session works on the functions with something new to try.
It is written by `tools/decomp_queue.py` (see its docstring and the `decomp-queue` skill): don't edit the table by hand, use `record` and `reopen`.
`wrong` is the count of wrong asm lines with symbol names masked, `kind` and `left` are those of `tools/near_misses.py` (`left`: for `struct`, the lines still wrong with registers and `r1` offsets masked).
`proof`: for the functions whose instructions match with registers or `r1` offsets masked, the verdict of `tools/asm_equiv.py`: `equiv` (proven to compute the same as the original, only the register numbering is left; picked last, and worth an attempt only when `mwcc_explain.py --bands` finds an exact order), `differs` (some value comes from another instruction: the source's shape differs, or it is a logic bug), `unsupported`.
`status`: `open` (not tried, or reopened with a lead), `improved` (the last attempt lowered the count), `stuck` (no new idea left: parked, never picked), `data-blocked` (only data differs, such as pool offsets or labels, until the unit's data is split).
`lead`: why an open function is worth another try (a new rule, tool or sweep hit, another function's fix); the next attempt clears it.
The reasons a function doesn't match go in the `TODO` above it in the source, not in `note`.

18 functions: 4 open, 2 improved, 12 stuck, 0 data-blocked.

| unit | function | wrong | kind | left | proof | size | attempts | last | status | group | lead | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| wrMain | main | 8 | struct | 4 |  | 0x600 | 12 | 2026-12-16 | open |  | re-score the ledger's DEBUG_PRINT variant with wr/debugprint.h included: wrMain.c lacks it, so it compiled as a real call (dead-values.md, BuildHoldOnPose 2026-12-16) | RACE/REPLAY NextGameState reuse; dead-block-before-CSE lead closed (-O4 second pass removes it) |
| wrEffects | UpdateJetSkiSprayParticles | 61 | struct | 24 |  | 0x1D10 | 12 | 2026-12-11 | open |  | re-score the ledger's DEBUG_PRINT variants with wr/debugprint.h included: wrEffects.c lacks it, so they compiled as real calls (dead-values.md, BuildHoldOnPose 2026-12-16) | 61/24: preheader order needs a bare no-op statement reading 10.0f (fakematch); screen box registers |
| binView | SetMaterialTevStages | 2 | regs |  | equiv | 0xE2C | 9 | 2026-12-16 | open |  | re-score the ledger's DEBUG_PRINT variants with wr/debugprint.h included: binView.c lacks it, so they compiled as real calls (dead-values.md, BuildHoldOnPose 2026-12-16) | registers only, 2: env chain needs one more cycle and no subfe dependent ready before the cmpwi; dead (u8)env print fixes the bit, then the lhz loses r0 |
| wrRiderStuntPose | BuildHandstandPose | 102 | regs |  | equiv | 0xFCC | 16 | 2026-12-16 | open |  | read the right arm's upDir into locals shared by both arms, so upDir.y's web ties the blocks (upDir.y prints reach 79 masked, wt5 2026-12-16) | registers only, 102/0: --bands only renumberings; no GPR graph edit fixes it; right-arm CSE prints reach 101 |
| wave | WavePatchInit | 10 | regs |  | equiv | 0x948 | 11 | 2026-12-10 | improved |  |  | registers only (10, 0 masked): span loop's half * half is an IR-hoisted temp where the original's backend hoists it; no spelling |
| wave | UpdateJetSkiWake | 86 | regs |  | equiv | 0x1254 | 10 | 2026-12-10 | improved |  |  | 119 to 86, registers only: turnF local, n counter, mixed diff/sum (count); wake switch and 1P coupling loop left |
| wrAnimData | BuildFallenPose | 150 | struct | 2 |  | 0x2500 | 11 | 2026-12-16 | stuck |  |  | registers only: skeleton must be numbered after the lookup's mulli or have 5 fewer neighbours; no C variable can (see TODO) |
| wrEffects | UpdateJetSkiNozzleJet | 104 | struct | 2 |  | 0x8A0 | 13 | 2026-12-10 | stuck |  |  | registers only: original's load order is a first-run codegen tie; --bands leaves 49, graph or kinds differ |
| wave | WaveLinearizeTexData | 354 | struct | 4 |  | 0x4B4 | 10 | 2026-12-10 | stuck |  |  | registers plus a tie: patched compiler (address first) matches instructions but i still has 2 extra neighbours |
| wrMainMenu | RecordsCycleCourse | 12 | struct | 4 |  | 0xC4 | 11 | 2026-12-08 | stuck |  |  | first-pass tie of the pre-loop state addi vs the hoisted CourseMenuOrder addi, lbzx/add critical path (12, 4) |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeIn | 28 | struct | 21 |  | 0xA14 | 8 | 2026-12-07 | stuck | day-table-fades |  | registers only, preheader colouring after the spill round: a first-pass node the final code lost |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeOut | 28 | struct | 21 |  | 0xA3C | 9 | 2026-12-07 | stuck | day-table-fades |  | same as FadeIn |
| wrRiderStuntPose | BuildStandingPose | 84 | struct | 28 |  | 0x86C | 15 | 2026-12-16 | stuck |  |  | registers only (84, 28): lead checked, no block cut to move, no exprprop to stop (f64 print sweep of the pelvis locals) |
| wrReplay | UpdateCameraMode13 | 183 | struct | 44 |  | 0x92C | 13 | 2026-12-16 | stuck |  |  | 183/44: IR CSE rules prove one Bezier evaluation has other leaves; only the rejected u-param helper gives them |
| wrMainMenu | DrawCharacterSelect | 2 | regs |  | equiv | 0x4B4 | 8 | 2026-12-05 | stuck |  |  | registers only, 1 register (descriptor r5): colour computed before the descriptor store in the original |
| wrMainMenu | DrawMultiplayerCharSelectPickPanel | 4 | regs |  | equiv | 0x478 | 9 | 2026-12-08 | stuck |  |  | registers only, 4 lines: labelY load must be numbered first; args generate in order, no call |
| image | LoadMenuSprite | 17 | regs |  | equiv | 0x2BC | 13 | 2026-12-16 | stuck |  |  | registers only: the first copy's rounded must be a later web, which needs a real def above the loop; stripped prints make none |
| wrAnimData | BuildHoldOnPose | 19 | regs |  | equiv | 0x2048 | 14 | 2026-12-16 | stuck |  |  | registers only, 19: matches with an x-only (f64)sx print and nested offset assignments, rejected by the user 2026-12-16 |
