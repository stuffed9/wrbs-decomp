# Decompilation queue

The nonmatching game functions, with how often each was attempted, so that a session works on the functions with something new to try.
It is written by `tools/decomp_queue.py` (see its docstring and the `decomp-queue` skill): don't edit the table by hand, use `record` and `reopen`.
`wrong` is the count of wrong asm lines with symbol names masked, `kind` and `left` are those of `tools/near_misses.py` (`left`: for `struct`, the lines still wrong with registers and `r1` offsets masked).
`proof`: for the functions whose instructions match with registers or `r1` offsets masked, the verdict of `tools/asm_equiv.py`: `equiv` (proven to compute the same as the original, only the register numbering is left; picked last, and worth an attempt only when `mwcc_explain.py --bands` finds an exact order), `differs` (some value comes from another instruction: the source's shape differs, or it is a logic bug), `unsupported`.
`status`: `open` (not tried, or reopened with a lead), `improved` (the last attempt lowered the count), `stuck` (no new idea left: parked, never picked), `data-blocked` (only data differs, such as pool offsets or labels, until the unit's data is split).
`lead`: why an open function is worth another try (a new rule, tool or sweep hit, another function's fix); the next attempt clears it.
The reasons a function doesn't match go in the `TODO` above it in the source, not in `note`.

45 functions: 3 open, 2 improved, 40 stuck, 0 data-blocked.

| unit | function | wrong | kind | left | proof | size | attempts | last | status | group | lead | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| binView | SetAnimatedMaterialTextures | 7 | struct | 2 |  | 0x5A0 | 10 | 2026-12-08 | open |  | keep a copy of the u8 conversion's magic constant (any one of 7 gives 0 masked); copy propagation keeps a copy when a use is itself a copy (CopyPropagation.c can_propagate_copy_to_use) | 7 (2 masked): u8 magic needs a dependent in the preheader (a kept copy), plus mulli r3/r4 after GXSetTevColor |
| wrRiderStuntPose | LeanRiderPoseBySlipMaybe | 68 | struct | 2 |  | 0xBA4 | 11 | 2026-12-08 | open |  | keep the backend copy of the second moveX from its temp (MWCC_WHATIF_FLIP=bcopy#19 gives 55/0): a use that is a copy, a source written before a use, or a use on a path the copy doesn't reach | registers only (68, 2): the original keeps the copy of the second moveX from its temp (55/0 when kept) |
| wave | WavePatch_ComputeNormals | 63 | regs |  | differs | 0x18C | 12 | 2026-12-08 | open |  | mwcc_whatif: verts read where it is used instead of propagated gives 61/0 with the clamp statements; the compiler keeps it only when verts is read twice in its block | registers only; the clamp-statement lead's addi swap is colouring (63/4, reverted) |
| waveDraw | WavePatch_ComputeRefractionTexCoordsAndTangents | 42 | struct | 11 |  | 0x9DC | 14 | 2026-12-08 | improved |  |  | 42/11: P loads between the Y and X axes; first-block floats, index products, w in the loop left |
| wrRiderPose | BuildRegularPose | 239 | struct | 45 |  | 0x319C | 9 | 2026-12-08 | improved |  |  | 239/45: rel in x, z, y order (mwcc_sched); spring mr vs addi and hips colouring left, no band renumbering |
| waveDraw | AddWaterClipTevStages | 25 | struct | 1 |  | 0x1D4 | 9 | 2026-12-08 | stuck |  |  | registers only; (int)stage CSE temp must be numbered after the (u8) one; parameter types and increments tried |
| wave | WaveGenInit | 80 | struct | 1 |  | 0x139C | 10 | 2026-12-06 | stuck |  |  | registers only (80, 1): extsh test is a register effect; whatif: original keeps OceanSim+0x10000 base copy (59) |
| wrTutorial | ShowTutorialControlHints | 11 | struct | 2 |  | 0xFC | 8 | 2026-12-06 | stuck |  |  | registers plus lbzu: print keeps alpha but same code; sprite/x-load numbering left |
| wrMainMenu | CourseSelectMultiplayerUpdate | 2 | struct | 2 |  | 0x58C | 8 | 2026-12-05 | stuck |  |  | 2 masked: block after THPMovieUpdate needs its own 0.0f value; zero local is const-propagated |
| waveJetSkiShadow | DrawJetSkiShadow | 2 | frame |  | differs | 0x84C | 8 | 2026-12-06 | stuck |  |  | frame only: sqrtf slot, one hoisted unroll temp too many; inner-loop inline ~301 |
| wrAnimData | BuildFallenPose | 150 | struct | 2 |  | 0x2500 | 8 | 2026-12-05 | stuck |  |  | registers only: skeleton must be a codegen temp after the lookup's mulli; first lfs order (150, 2 masked) |
| binView | loadBinScene | 18 | struct | 2 |  | 0x2A0 | 9 | 2026-12-06 | stuck |  |  | registers only: size and string base swapped r29/r30 |
| wave | UpdateWaveZones | 33 | struct | 2 |  | 0xA8C | 10 | 2026-12-08 | stuck |  |  | registers only: andc of lap loses on height (needs one more dependent); column/row loop colouring unsolved |
| wrEffects | UpdateJetSkiNozzleJet | 104 | struct | 2 |  | 0x8A0 | 11 | 2026-12-08 | stuck |  |  | registers only; p0.x-last order is equivalent but --bands leaves 32 of 50 wrong (constants' colouring pass) |
| wrSound | InitSound | 23 | struct | 3 |  | 0x1DC | 9 | 2026-12-07 | stuck |  |  | registers only; a dead read of arenaHi gives the 3rd claim (13/2 with the ternary) but colours in the wrong order; permuter lead is a fakematch |
| wrAudioVisualizer | FFTStereo | 66 | struct | 4 |  | 0x284 | 8 | 2026-12-06 | stuck |  |  | registers only, float regs one off; (int) print adds fctiwz |
| wrjetski | ReseedHullIfMisoriented | 4 | struct | 4 |  | 0x454 | 8 | 2026-12-06 | stuck |  |  | scheduling tie, 4 lines: dir.x must be generated before the point's z; no plain spelling |
| wave | WaveLinearizeTexData | 354 | struct | 4 |  | 0x4B4 | 8 | 2026-12-05 | stuck |  |  | unrolled loop registers and sched tie on tmp + i (354, 4 masked) |
| wrMemCard | DrawMemCardMessageBox | 24 | struct | 4 |  | 0x1FC | 9 | 2026-12-07 | stuck | dead-carry-instruction |  | registers plus one kept copy; matches with a print repeating the alpha line's RHS, rejected by the user (2026-12-07) |
| wrMain | main | 8 | struct | 4 |  | 0x600 | 9 | 2026-12-07 | stuck |  |  | NextGameState reload in RACE/REPLAY; PAL matched by CSE off or a kill per case; only a pragma or a cast store matches (fakematches) |
| wrMainMenu | RecordsCycleCourse | 12 | struct | 4 |  | 0xC4 | 10 | 2026-12-08 | stuck |  |  | first-pass tie of the pre-loop state addi vs the hoisted CourseMenuOrder addi, lbzx/add critical path (12, 4) |
| wrjetskidraw | UpdateJetSkiLodsAndViewMatrices | 5 | struct | 5 |  | 0xA0C | 7 | 2026-12-05 | stuck |  |  | frame layout only: m/t must be inline locals but the counter must be a later web |
| wrSetCourse | AddCourseOutBuoys_ByDifficulty | 51 | struct | 5 |  | 0x150 | 9 | 2026-12-07 | stuck |  |  | registers only: difficulty/course propagated; two dead prints give 0 masked (fakematch) |
| wrRaceLogic | UpdateRaceLogic | 232 | struct | 7 |  | 0x13C8 | 8 | 2026-12-07 | stuck |  |  | registers only: pool base r28 (orig r31); permuter lead, startTime print, records reread tried |
| wrCollision | InitTerrainCollisionGrid | 15 | struct | 13 |  | 0x50 | 9 | 2026-12-07 | stuck | dead-carry-instruction |  | 15; matches with the triangle-count print plus an alignment-test value, rejected by the user (2026-12-07) |
| wave | BuildWavePatchGrid | 76 | struct | 15 |  | 0xA20 | 14 | 2026-12-08 | stuck |  |  | 76/15: blend-block float and row-loop GPR colouring; no blend spelling helps, --bands finds no renumbering |
| image | LoadMenuSprite | 65 | struct | 16 |  | 0x2BC | 8 | 2026-12-07 | stuck |  |  | registers only (65/16): offset/pal/walker/sizes leave in the 2nd simplify scan; degree replay to 5 needs them numbered among body temps, no spelling |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeIn | 28 | struct | 21 |  | 0xA14 | 8 | 2026-12-07 | stuck | day-table-fades | preheader-hoist-order: loop-invariant code hoisted into the preheader comes out in another order than the original's (code motion / compute_loop_block_sets visit order) | registers only, preheader colouring after the spill round: a first-pass node the final code lost |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeOut | 28 | struct | 21 |  | 0xA3C | 9 | 2026-12-07 | stuck | day-table-fades | preheader-hoist-order: loop-invariant code hoisted into the preheader comes out in another order than the original's (code motion / compute_loop_block_sets visit order) | same as FadeIn |
| wrEffects | UpdateJetSkiSprayParticles | 61 | struct | 24 |  | 0x1D10 | 10 | 2026-12-08 | stuck |  |  | 61/24: literal order and hoist order can't both come from a statement order; screen box has no renumbering fix |
| wrRiderStuntPose | BuildStandingPose | 84 | struct | 28 |  | 0x86C | 12 | 2026-12-08 | stuck |  |  | registers only (84, 28): no forwarding in the pelvis block; decision reversals find nothing |
| wrReplay | UpdateCameraMode13 | 183 | struct | 44 |  | 0x92C | 10 | 2026-12-08 | stuck |  |  | cur's weight leaf must be this function's u at two factors (a variable assigned outside cur's block); no natural body found |
| wrRider | SolveHandlebarPoleJointsMaybe | 66 | regs |  | differs | 0x534 | 10 | 2026-12-08 | stuck |  |  | registers only; six fsubs need each m before its offset; an inline helper gives that but adds 0x18 of frame |
| wrRiderStuntPose | BuildHandstandPose | 296 | struct | 67 |  | 0xFCC | 12 | 2026-12-08 | stuck |  |  | 296 (67 masked): elbow block scheduling; offX forwarding is probably the original's too |
| wrMainMenu | DrawCharacterSelect | 2 | regs |  | equiv | 0x4B4 | 8 | 2026-12-05 | stuck |  |  | registers only, 1 register (descriptor r5): colour computed before the descriptor store in the original |
| binView | SetMaterialTevStages | 2 | regs |  | equiv | 0xE2C | 8 | 2026-12-06 | stuck |  |  | registers only: env bit r4 vs r0; scheduler pick (start cycle, conflicts, height), no spelling found |
| wrCollision | InitWallCollisionGrid | 2 | regs |  | equiv | 0x34 | 10 | 2026-12-07 | stuck | dead-carry-instruction |  | registers only (2); matches with a triangle-count print computed from an offset, rejected by the user (2026-12-07) |
| wrMainMenu | DrawMultiplayerCharSelectPickPanel | 4 | regs |  | equiv | 0x478 | 8 | 2026-12-05 | stuck |  |  | registers only, 4 lines: labelX/labelY swap |
| wrRiderStuntPose | BendLegForLeanMaybe | 5 | regs |  | equiv | 0x2A0 | 8 | 2026-12-05 | stuck |  |  | registers only: the CSE temps of dx and e.x swap f28/f31; k * dx for x alone matches (fakematch) |
| wrStream | AdpDecodeStereo | 5 | regs |  | equiv | 0x178 | 10 | 2026-12-06 | stuck |  |  | registers only (5): a print of header >> 4 gives header's missing neighbour and every saved register, but the right load is then an IR CSE temp (r0/r3 swap); see TODO |
| waveBG | WaveBGDrawVariantA | 11 | regs |  | equiv | 0x1244 | 10 | 2026-12-08 | stuck |  |  | registers only, 11; --bands finds no renumbering: the original's interference graph differs |
| waveBG | WaveBGUpdateLoadingScreen | 44 | regs |  | equiv | 0x72C | 9 | 2026-12-07 | stuck |  |  | registers only (44, 0): clamp temps, dy, ring angle; HalfHeight degree edit alone leaves 11 of 23 |
| wave | WavePatchInit | 70 | regs |  | equiv | 0x948 | 10 | 2026-12-06 | stuck |  |  | registers only (70, 0 masked): backend-hoisted OSPanic address must be numbered after the j loop's memsets, plus j above i; no spelling |
| wrAnimData | BuildHoldOnPose | 99 | regs |  | equiv | 0x2048 | 11 | 2026-12-08 | stuck |  |  | registers only, 99 masked; --bands: anim needs a temp's live range, floats 16 of 51 wrong at best |
| wave | UpdateJetSkiWake | 119 | regs |  | equiv | 0x1254 | 9 | 2026-12-07 | stuck |  |  | registers only; operand_flow lead was a scan artifact |
