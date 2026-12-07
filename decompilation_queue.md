# Decompilation queue

The nonmatching game functions, with how often each was attempted, so that a session works on the functions with something new to try.
It is written by `tools/decomp_queue.py` (see its docstring and the `decomp-queue` skill): don't edit the table by hand, use `record` and `reopen`.
`wrong` is the count of wrong asm lines with symbol names masked, `kind` and `left` are those of `tools/near_misses.py` (`left`: for `struct`, the lines still wrong with registers and `r1` offsets masked).
`status`: `open` (not tried, or reopened with a lead), `improved` (the last attempt lowered the count), `stuck` (no new idea left: parked, never picked), `data-blocked` (only data differs, such as pool offsets or labels, until the unit's data is split).
`lead`: why an open function is worth another try (a new rule, tool or sweep hit, another function's fix); the next attempt clears it.
The reasons a function doesn't match go in the `TODO` above it in the source, not in `note`.

49 functions: 4 open, 0 improved, 45 stuck, 0 data-blocked.

| unit | function | wrong | kind | left | size | attempts | last | status | group | lead | note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| waveBG | WaveBGUpdateLoadingScreen | 44 | regs |  | 0x72C | 7 | 2026-12-04 | open |  | print_probe --arith: any use of dy in the stickY else-if and else branches (lines 984, 986) gives 44 to 28: dy live there in the original | registers only: clamp temps, dy and ring angle |
| wrReplay | UpdateCameraMode13 | 183 | struct | 44 | 0x92C | 8 | 2026-12-06 | open |  | diagnose with #pragma opt_common_subs off around it: if it gives every instruction, it is the missing-CSE-or-kill question of wrMain main (loads-stores-cse.md); version_diff.py --show for a PAL difference | Bezier weight CSE needs u in one evaluation's trees; not a kill (weights read only register locals); only the fabricated helper matches |
| waveDraw | WavePatch_ComputeRefractionTexCoordsAndTangents | 79 | struct | 57 | 0x9DC | 9 | 2026-12-06 | open |  | PAL copy changes the viewport loads in the stuck setup (field 6 loaded once, no reloads of field 8): write the PAL function as variants/waveDraw/<fn>.GWRP01.c and score it with version_diff.py --against (new); the shared wrong lines show whether the cause is in shared code | setup after sinf: viewport width load stays on our critical path (79, 57) |
| waveDraw | WavePatch_ComputeWaterReflectionTexCoords | 93 | struct | 71 | 0x4EC | 8 | 2026-12-05 | open |  | JP and PAL copies both differ in the setup #50-122, on our wrong lines: write a version's function and score it with version_diff.py --against or try_variants.py --version (new); permuter: halfW = halfH = nearZ * tan, then halfW *= aspect | setup: window-index lha loses a height tie; loop float regs |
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
| wrAudioVisualizer | AudioVisualizerDrawTexturedQuad | 6 | regs |  | 0x35C | 7 | 2026-12-04 | stuck |  |  | registers only: setup loads r17-r19 rotate; no declaration placement helps |
| wrEffects | UpdateJetSkiNozzleJet | 108 | struct | 6 | 0x8A0 | 8 | 2026-12-05 | stuck |  |  | volatile FPRs in widening, PAD_STACK(0x14); original loads p1.x, p0.x, p2.x |
| wrRider | SolveHandlebarPoleJointsMaybe | 72 | struct | 7 | 0x534 | 7 | 2026-12-05 | stuck |  |  | float registers; not the pass-delay cause (dead reads give 76-82) |
| wrRaceLogic | UpdateRaceLogic | 232 | struct | 7 | 0x13C8 | 8 | 2026-12-07 | stuck |  |  | registers only: pool base r28 (orig r31); permuter lead, startTime print, records reread tried |
| wrAnimData | BuildHoldOnPose | 244 | struct | 10 | 0x2048 | 8 | 2026-12-05 | stuck |  |  | 244/10: fwd/lenSq fmr copies (first webs outside the coalesce window), upDir.z reload, anim r26 |
| wrCamera | UpdateCameraInputAndTargets | 12 | struct | 12 | 0x650 | 8 | 2026-12-06 | stuck |  |  | scheduling only: JetSkis address hoisted after PadStatus; code motion visits blocks in dominator order, no body spelling fixes it |
| waveBG | WaveBGDrawVariantA | 13 | regs |  | 0x1244 | 8 | 2026-12-06 | stuck |  |  | registers only, 13 lines (r9/r10 swap of a's dyA int vs mask byte); no order, decision or spelling found |
| wrCollision | InitTerrainCollisionGrid | 15 | struct | 13 | 0x50 | 9 | 2026-12-07 | stuck | dead-carry-instruction |  | 15; matches with the triangle-count print plus an alignment-test value, rejected by the user (2026-12-07) |
| image | LoadMenuSprite | 65 | struct | 16 | 0x2BC | 7 | 2026-12-05 | stuck |  |  | HudDataFile local fixes the single load; offset/pal/walker colour first (r3-r5 vs r10-r12) wherever it lives |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeIn | 28 | struct | 21 | 0xA14 | 8 | 2026-12-07 | stuck | day-table-fades |  | registers only, preheader colouring after the spill round; shared-code inlines ruled out |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeOut | 28 | struct | 21 | 0xA3C | 9 | 2026-12-07 | stuck | day-table-fades |  | same as FadeIn; shared-code inlines ruled out |
| wave | BuildWavePatchGrid | 150 | struct | 21 | 0xA20 | 10 | 2026-12-06 | stuck |  |  | scheduling only (150, 21): setup startX/z tie and z += 64 vs row++ |
| wrEffects | UpdateJetSkiSprayParticles | 61 | struct | 24 | 0x1D10 | 8 | 2026-12-05 | stuck |  |  | registers + preheader hoist order: original's speed / 10 waited for a later code motion pass |
| wrRiderStuntPose | BuildStandingPose | 84 | struct | 28 | 0x86C | 11 | 2026-12-07 | stuck |  |  | registers only (84, 28): pelvis block wrong on the JP copy too; k named but coloured like a temp |
| wrRiderPose | BuildRegularPose | 244 | struct | 52 | 0x319C | 8 | 2026-12-06 | stuck |  |  | colouring: hips colour bases/offsets before hint1, sy*follow first in sched tie; 52 masked |
| wave | WavePatch_ComputeNormals | 63 | regs |  | 0x18C | 9 | 2026-12-06 | stuck |  |  | registers only (63, 0): colouring order of SR pointers and col |
| wrRiderStuntPose | BuildHandstandPose | 296 | struct | 67 | 0xFCC | 11 | 2026-12-06 | stuck |  |  | 296 (67 masked): elbow block scheduling; params right, GPRs need jetSki renumbered (no single graph edit); see TODO |
| wave | WavePatchInit | 70 | regs |  | 0x948 | 10 | 2026-12-06 | stuck |  |  | registers only (70, 0 masked): backend-hoisted OSPanic address must be numbered after the j loop's memsets, plus j above i; no spelling |
| wave | UpdateJetSkiWake | 119 | regs |  | 0x1254 | 8 | 2026-12-05 | stuck |  |  | registers only (119, 0 regs-masked); no decl order or creation-order move |
