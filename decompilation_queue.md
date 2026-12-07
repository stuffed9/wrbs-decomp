# Decompilation queue

The nonmatching game functions, with how often each was attempted, so that a session works on the functions with something new to try.
It is written by `tools/decomp_queue.py` (see its docstring and the `decomp-queue` skill): don't edit the table by hand, use `record` and `reopen`.
`wrong` is the count of wrong asm lines with symbol names masked, `kind` and `left` are those of `tools/near_misses.py` (`left`: for `struct`, the lines still wrong with registers and `r1` offsets masked).
`status`: `open` (not tried, or reopened with a lead), `improved` (the last attempt lowered the count), `stuck` (no new idea left: parked, never picked), `data-blocked` (only data differs, such as pool offsets or labels, until the unit's data is split).
`lead`: why an open function is worth another try (a new rule, tool or sweep hit, another function's fix); the next attempt clears it.
The reasons a function doesn't match go in the `TODO` above it in the source, not in `note`.

47 functions: 5 open, 3 improved, 39 stuck, 0 data-blocked.

| unit | function | wrong | kind | left | size | attempts | last | status | group | lead | note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| wrCamera | UpdateCameraInputAndTargets | 12 | struct | 12 | 0x650 | 8 | 2026-12-06 | open |  | code motion visits a branch of 2+ blocks before the code above it (loops.md, wrEffects): put the turbo test in a nested if or an if body with a call | scheduling only: JetSkis address hoisted after PadStatus; code motion visits blocks in dominator order, no body spelling fixes it |
| waveBG | WaveBGDrawVariantA | 13 | regs |  | 0x1244 | 8 | 2026-12-06 | open |  | degree search: a (srawi, dyA) with 5 fewer neighbours (33 -> 28, first simplify scan) leaves 1 of 7 registers wrong; find what makes a live beside fewer values | registers only, 13 lines (r9/r10 swap of a's dyA int vs mask byte); no order, decision or spelling found |
| waveBG | WaveBGUpdateLoadingScreen | 44 | regs |  | 0x72C | 8 | 2026-12-07 | open |  | degree search: the CSE of WaveBGBrushHalfHeight (line ~1000) coloured early leaves 11 of 23 registers wrong | registers only: clamp temps, dy, ring angle (r25 vs r30); dy print_probe lead was a read before assignment |
| wave | WavePatch_ComputeNormals | 63 | regs |  | 0x18C | 9 | 2026-12-06 | open |  | degree search: the two strength-reduced row pointers (one with 11 fewer neighbours, one coloured early) leave 13 of 46 registers wrong | registers only (63, 0): colouring order of SR pointers and col |
| wrAnimData | BuildHoldOnPose | 150 | regs |  | 0x2048 | 9 | 2026-12-07 | open |  | mwcc_explain graph edit: one more neighbour for vy's web in the pelvis direction (58); try statement order around SPRING_JOINT(LEFT_HIP/RIGHT_HIP) | registers only (150, 0 masked): anim r25 (wants temp numbering), float temps in steering/shoulder swap/arm reach/pelvis dir |
| wrEffects | UpdateJetSkiNozzleJet | 104 | struct | 2 | 0x8A0 | 9 | 2026-12-07 | improved |  |  | 104/2: colors walked as a pointer; p1.x before p0.x load tie left, then float registers only |
| wrRider | SolveHandlebarPoleJointsMaybe | 66 | regs |  | 0x534 | 8 | 2026-12-07 | improved |  |  | registers only (66, 0 masked): offset written in the if conditions; column x/y CSE temps coloured late (f28/f29 vs f0/f1) |
| wave | BuildWavePatchGrid | 74 | regs |  | 0xA20 | 11 | 2026-12-07 | improved |  |  | registers only (74, 0 masked): z from row in the body; blend float CSE order (camPos.x before camForward.y), row loop GPRs |
| waveDraw | AddWaterClipTevStages | 25 | struct | 1 | 0x1D4 | 8 | 2026-12-05 | stuck |  |  | registers only; (int)stage CSE temp must be created before the (u8)s one |
| wave | WaveGenInit | 80 | struct | 1 | 0x139C | 10 | 2026-12-06 | stuck |  |  | registers only (80, 1): extsh test is a register effect; whatif: original keeps OceanSim+0x10000 base copy (59) |
| wrTutorial | ShowTutorialControlHints | 11 | struct | 2 | 0xFC | 8 | 2026-12-06 | stuck |  |  | registers plus lbzu: print keeps alpha but same code; sprite/x-load numbering left |
| wrMainMenu | DrawCharacterSelect | 2 | regs |  | 0x4B4 | 8 | 2026-12-05 | stuck |  |  | registers only, 1 register (descriptor r5): colour computed before the descriptor store in the original |
| wrMainMenu | CourseSelectMultiplayerUpdate | 2 | struct | 2 | 0x58C | 8 | 2026-12-05 | stuck |  |  | 2 masked: block after THPMovieUpdate needs its own 0.0f value; zero local is const-propagated |
| waveJetSkiShadow | DrawJetSkiShadow | 2 | frame |  | 0x84C | 8 | 2026-12-06 | stuck |  |  | frame only: sqrtf slot, one hoisted unroll temp too many; inner-loop inline ~301 |
| binView | SetMaterialTevStages | 2 | regs |  | 0xE2C | 8 | 2026-12-06 | stuck |  |  | registers only: env bit r4 vs r0; scheduler pick (start cycle, conflicts, height), no spelling found |
| wrAnimData | BuildFallenPose | 150 | struct | 2 | 0x2500 | 8 | 2026-12-05 | stuck |  |  | registers only: skeleton must be a codegen temp after the lookup's mulli; first lfs order (150, 2 masked) |
| binView | loadBinScene | 18 | struct | 2 | 0x2A0 | 9 | 2026-12-06 | stuck |  |  | registers only: size and string base swapped r29/r30 |
| binView | SetAnimatedMaterialTextures | 7 | struct | 2 | 0x5A0 | 9 | 2026-12-06 | stuck |  |  | 7 (2 masked): hoisted float const order from loop block walk, mulli r3/r4 |
| wave | UpdateWaveZones | 33 | struct | 2 | 0xA8C | 9 | 2026-12-07 | stuck |  |  | registers only: a dead read of lap fixes the preheader tie (fakematch); column/row loop colouring unsolved |
| wrCollision | InitWallCollisionGrid | 2 | regs |  | 0x34 | 10 | 2026-12-07 | stuck | dead-carry-instruction |  | registers only (2); matches with a triangle-count print computed from an offset, rejected by the user (2026-12-07) |
| wrMainMenu | CourseSelectCycleCourse | 2 | regs |  | 0x13C | 10 | 2026-12-07 | stuck |  |  | registers only (r12); matches with a print of the stale inDifficulty (not a dead carry), rejected by the user (2026-12-07) |
| wrRiderStuntPose | LeanRiderPoseBySlipMaybe | 68 | struct | 2 | 0xBA4 | 10 | 2026-12-06 | stuck |  |  | registers only: lean needs a named local's number; the inline lead doesn't fit |
| wrSound | InitSound | 23 | struct | 3 | 0x1DC | 9 | 2026-12-07 | stuck |  |  | registers only; a dead read of arenaHi gives the 3rd claim (13/2 with the ternary) but colours in the wrong order; permuter lead is a fakematch |
| wrAudioVisualizer | FFTStereo | 66 | struct | 4 | 0x284 | 8 | 2026-12-06 | stuck |  |  | registers only, float regs one off; (int) print adds fctiwz |
| wrjetski | ReseedHullIfMisoriented | 4 | struct | 4 | 0x454 | 8 | 2026-12-06 | stuck |  |  | scheduling tie, 4 lines: dir.x must be generated before the point's z; no plain spelling |
| wrMainMenu | DrawMultiplayerCharSelectPickPanel | 4 | regs |  | 0x478 | 8 | 2026-12-05 | stuck |  |  | registers only, 4 lines: labelX/labelY swap |
| wave | WaveLinearizeTexData | 354 | struct | 4 | 0x4B4 | 8 | 2026-12-05 | stuck |  |  | unrolled loop registers and sched tie on tmp + i (354, 4 masked) |
| wrMainMenu | RecordsCycleCourse | 12 | struct | 4 | 0xC4 | 9 | 2026-12-06 | stuck |  |  | schedule of the setup before the loop and of the course lookup (12, 4) |
| wrMemCard | DrawMemCardMessageBox | 24 | struct | 4 | 0x1FC | 9 | 2026-12-07 | stuck | dead-carry-instruction |  | registers plus one kept copy; matches with a print repeating the alpha line's RHS, rejected by the user (2026-12-07) |
| wrMain | main | 8 | struct | 4 | 0x600 | 9 | 2026-12-07 | stuck |  |  | NextGameState reload in RACE/REPLAY; PAL matched by CSE off or a kill per case; only a pragma or a cast store matches (fakematches) |
| wrjetskidraw | UpdateJetSkiLodsAndViewMatrices | 5 | struct | 5 | 0xA0C | 7 | 2026-12-05 | stuck |  |  | frame layout only: m/t must be inline locals but the counter must be a later web |
| wrRiderStuntPose | BendLegForLeanMaybe | 5 | regs |  | 0x2A0 | 8 | 2026-12-05 | stuck |  |  | registers only: the CSE temps of dx and e.x swap f28/f31; k * dx for x alone matches (fakematch) |
| wrSetCourse | AddCourseOutBuoys_ByDifficulty | 51 | struct | 5 | 0x150 | 9 | 2026-12-07 | stuck |  |  | registers only: difficulty/course propagated; two dead prints give 0 masked (fakematch) |
| wrStream | AdpDecodeStereo | 5 | regs |  | 0x178 | 10 | 2026-12-06 | stuck |  |  | registers only (5): a print of header >> 4 gives header's missing neighbour and every saved register, but the right load is then an IR CSE temp (r0/r3 swap); see TODO |
| wrRaceLogic | UpdateRaceLogic | 232 | struct | 7 | 0x13C8 | 8 | 2026-12-07 | stuck |  |  | registers only: pool base r28 (orig r31); permuter lead, startTime print, records reread tried |
| waveDraw | WavePatch_ComputeRefractionTexCoordsAndTangents | 45 | struct | 11 | 0x9DC | 13 | 2026-12-07 | stuck |  |  | 66/11: first-block float registers, integer registers after sinf, loop fneg/fadds tie; no statement order with window helps |
| wrCollision | InitTerrainCollisionGrid | 15 | struct | 13 | 0x50 | 9 | 2026-12-07 | stuck | dead-carry-instruction |  | 15; matches with the triangle-count print plus an alignment-test value, rejected by the user (2026-12-07) |
| image | LoadMenuSprite | 65 | struct | 16 | 0x2BC | 8 | 2026-12-07 | stuck |  |  | registers only (65/16): offset/pal/walker/sizes leave in the 2nd simplify scan; degree replay to 5 needs them numbered among body temps, no spelling |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeIn | 28 | struct | 21 | 0xA14 | 8 | 2026-12-07 | stuck | day-table-fades |  | registers only, preheader colouring after the spill round; shared-code inlines ruled out |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeOut | 28 | struct | 21 | 0xA3C | 9 | 2026-12-07 | stuck | day-table-fades |  | same as FadeIn; shared-code inlines ruled out |
| wrEffects | UpdateJetSkiSprayParticles | 61 | struct | 24 | 0x1D10 | 9 | 2026-12-07 | stuck |  |  | 61/24 unchanged: /15,/30 before the climb if gives 20/0 but breaks the .sdata2 order (10.0f first); screen box registers |
| wrRiderStuntPose | BuildStandingPose | 84 | struct | 28 | 0x86C | 11 | 2026-12-07 | stuck |  |  | registers only (84, 28): pelvis block wrong on the JP copy too; k named but coloured like a temp |
| wrReplay | UpdateCameraMode13 | 183 | struct | 44 | 0x92C | 9 | 2026-12-07 | stuck |  |  | Bezier weight CSE; whole-function opt_common_subs off gives 622; JP/PAL copies same; only fabricated helper matches |
| wrRiderPose | BuildRegularPose | 244 | struct | 52 | 0x319C | 8 | 2026-12-06 | stuck |  |  | colouring: hips colour bases/offsets before hint1, sy*follow first in sched tie; 52 masked |
| wrRiderStuntPose | BuildHandstandPose | 296 | struct | 67 | 0xFCC | 11 | 2026-12-06 | stuck |  |  | 296 (67 masked): elbow block scheduling; params right, GPRs need jetSki renumbered (no single graph edit); see TODO |
| wave | WavePatchInit | 70 | regs |  | 0x948 | 10 | 2026-12-06 | stuck |  |  | registers only (70, 0 masked): backend-hoisted OSPanic address must be numbered after the j loop's memsets, plus j above i; no spelling |
| wave | UpdateJetSkiWake | 119 | regs |  | 0x1254 | 8 | 2026-12-05 | stuck |  |  | registers only (119, 0 regs-masked); no decl order or creation-order move |
