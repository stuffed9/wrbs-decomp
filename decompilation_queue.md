# Decompilation queue

The nonmatching game functions, with how often each was attempted, so that a session works on the functions with something new to try.
It is written by `tools/decomp_queue.py` (see its docstring and the `decomp-queue` skill): don't edit the table by hand, use `record` and `reopen`.
`wrong` is the count of wrong asm lines with symbol names masked, `kind` and `left` are those of `tools/near_misses.py` (`left`: for `struct`, the lines still wrong with registers and `r1` offsets masked).
`status`: `open` (not tried, or reopened with a lead), `improved` (the last attempt lowered the count), `stuck` (no new idea left: parked, never picked), `data-blocked` (only data differs, such as pool offsets or labels, until the unit's data is split).
`lead`: why an open function is worth another try (a new rule, tool or sweep hit, another function's fix); the next attempt clears it.
The reasons a function doesn't match go in the `TODO` above it in the source, not in `note`.

52 functions: 11 open, 0 improved, 41 stuck, 0 data-blocked.

| unit | function | wrong | kind | left | size | attempts | last | status | group | lead | note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| wave | UpdateWaveZones | 33 | struct | 2 | 0xA8C | 8 | 2026-12-06 | open |  | print_probe --arith: lap / 2 at any statement of either zone loop gives 33 to 28, 2 to 0 left: the original keeps lap live through the loops (a later use of lap?) | registers only: andc/lis sched tie in preheader (lis chain one longer), colouring order in column/row loops |
| wrMainMenu | CourseSelectCycleCourse | 2 | regs |  | 0x13C | 9 | 2026-12-06 | open | dead-carry-instruction | matches (0) with DEBUG_PRINT of (int)inDifficulty before the course lookup (a read of the previous try's value, print_probe --early); decide if a plausible source reads it there | registers only (r12): needs range check + print (8 - course), no plausible source |
| wrMemCard | DrawMemCardMessageBox | 24 | struct | 4 | 0x1FC | 8 | 2026-12-06 | open |  | print_probe --arith: any dead carry (signed / or % by a constant) after the lerps, lines 1509-1524, gives 0 (79 variants, 24 to 0): the extra graph node the TODO asks for; find a plausible source that leaves one (register-allocation.md, dead carry) | registers plus one kept copy; .g/.b loads are pointer ops that wait on the .r store; no spelling found |
| wrMain | main | 8 | struct | 4 | 0x600 | 8 | 2026-12-06 | open |  | PAL copy reloads NextGameState in more cases than RACE/REPLAY (#273, #282, #311): the reload may come from code written in each case (version_diff.py --show) | NextGameState reload in RACE/REPLAY needs an IR kill; only a pointer-cast store (fakematch) gives it; 8 (4 masked) + 2 .data name |
| wrSetCourse | AddCourseOutBuoys_ByDifficulty | 51 | struct | 5 | 0x150 | 8 | 2026-12-06 | open |  | print_probe --arith: a dead carry of NumCourseOutBuoys, def->x or buoy->type at any statement of the switch gives 51 to 17 (63 variants, left stays 5): a value the original kept live or computed there | registers only: difficulty/course propagated; def->type print fixes sched only |
| wrjetskishadow | RenderP1JetSkiShadowTexture | 10 | regs |  | 0x794 | 7 | 2026-12-05 | open |  | JP copy (version_diff.py --show) lacks the mode==1 ? n-3 : n count before the last loop and colours that loop differently: compile without it, compare with JP | registers only: last loop LOD addr/count/counter r29/r28/r30 vs r30/r29/r28; 1440 decl orders with j tried |
| wrCollision | CheckCollisionWithBreakables | 19 | regs |  | 0xC2C | 7 | 2026-12-05 | open |  | JP copy has no kind 4 case (171 words) and the same code after it: compile without kind 4 to see whether the later wrong lines come from kind 4 (version_diff.py --show) | registers only (kind 4 px/py/pz/dist rotation); kind 3 dz web must be a later web of a float first used after kind 2's pz |
| wrRiderStuntPose | BuildStandingPose | 84 | struct | 28 | 0x86C | 10 | 2026-12-06 | open |  | JP copy is a smaller variant (frame 0xD0, fewer saved regs, shorter struct copy) differing in the setup where our wrong lines start: a second target (version_diff.py --show) | registers only (84, 28 masked): float graph differs; track * 36 recompute has no spelling |
| waveBG | WaveBGUpdateLoadingScreen | 44 | regs |  | 0x72C | 7 | 2026-12-04 | open |  | print_probe --arith: any use of dy in the stickY else-if and else branches (lines 984, 986) gives 44 to 28: dy live there in the original | registers only: clamp temps, dy and ring angle |
| waveDraw | WavePatch_ComputeRefractionTexCoordsAndTangents | 79 | struct | 57 | 0x9DC | 9 | 2026-12-06 | open |  | PAL copy changes the viewport loads in the stuck setup (field 6 loaded once, no reloads of field 8): version_diff.py --show | setup after sinf: viewport width load stays on our critical path (79, 57) |
| waveDraw | WavePatch_ComputeWaterReflectionTexCoords | 93 | struct | 71 | 0x4EC | 8 | 2026-12-05 | open |  | JP and PAL copies both differ in the setup #50-122, on our wrong lines: version_diff.py --show | setup: window-index lha loses a height tie; loop float regs |
| waveDraw | AddWaterClipTevStages | 25 | struct | 1 | 0x1D4 | 8 | 2026-12-05 | stuck |  |  | registers only; (int)stage CSE temp must be created before the (u8)s one |
| wave | WaveGenInit | 80 | struct | 1 | 0x139C | 10 | 2026-12-06 | stuck |  |  | registers only (80, 1): extsh test is a register effect; whatif: original keeps OceanSim+0x10000 base copy (59) |
| wrTutorial | ShowTutorialControlHints | 11 | struct | 2 | 0xFC | 8 | 2026-12-06 | stuck |  |  | registers plus lbzu: print keeps alpha but same code; sprite/x-load numbering left |
| wrMainMenu | DrawCharacterSelect | 2 | regs |  | 0x4B4 | 8 | 2026-12-05 | stuck |  |  | registers only, 1 register (descriptor r5): colour computed before the descriptor store in the original |
| wrMainMenu | CourseSelectMultiplayerUpdate | 2 | struct | 2 | 0x58C | 8 | 2026-12-05 | stuck |  |  | 2 masked: block after THPMovieUpdate needs its own 0.0f value; zero local is const-propagated |
| waveJetSkiShadow | DrawJetSkiShadow | 2 | frame |  | 0x84C | 8 | 2026-12-06 | stuck |  |  | frame only: sqrtf slot, one hoisted unroll temp too many; inner-loop inline ~301 |
| binView | SetMaterialTevStages | 2 | regs |  | 0xE2C | 8 | 2026-12-06 | stuck |  |  | registers only: env bit r4 vs r0; scheduler pick (start cycle, conflicts, height), no spelling found |
| wrAnimData | BuildFallenPose | 150 | struct | 2 | 0x2500 | 8 | 2026-12-05 | stuck |  |  | registers only: skeleton must be a codegen temp after the lookup's mulli; first lfs order (150, 2 masked) |
| wrCollision | InitWallCollisionGrid | 2 | regs |  | 0x34 | 9 | 2026-12-06 | stuck | dead-carry-instruction |  | registers only (2): s32 locals + print of prims / 1000 in place of the check matches, not kept |
| binView | loadBinScene | 18 | struct | 2 | 0x2A0 | 9 | 2026-12-06 | stuck |  |  | registers only: size and string base swapped r29/r30 |
| binView | SetAnimatedMaterialTextures | 7 | struct | 2 | 0x5A0 | 9 | 2026-12-06 | stuck |  |  | 7 (2 masked): hoisted float const order from loop block walk, mulli r3/r4 |
| wrRiderStuntPose | LeanRiderPoseBySlipMaybe | 68 | struct | 2 | 0xBA4 | 10 | 2026-12-06 | stuck |  |  | registers only: lean needs a named local's number; the inline lead doesn't fit |
| wrSound | InitSound | 23 | struct | 3 | 0x1DC | 8 | 2026-12-06 | stuck |  |  | registers only; 3rd saved-register claim needs arena live beside an r31 value; ternary+1080 arena shape 21/6 not kept |
| wrAudioVisualizer | FFTStereo | 66 | struct | 4 | 0x284 | 8 | 2026-12-06 | stuck |  |  | registers only, float regs one off; (int) print adds fctiwz |
| wrjetski | ReseedHullIfMisoriented | 4 | struct | 4 | 0x454 | 8 | 2026-12-06 | stuck |  |  | scheduling tie, 4 lines: dir.x must be generated before the point's z; no plain spelling |
| wrMainMenu | DrawMultiplayerCharSelectPickPanel | 4 | regs |  | 0x478 | 8 | 2026-12-05 | stuck |  |  | registers only, 4 lines: labelX/labelY swap |
| wave | WaveLinearizeTexData | 354 | struct | 4 | 0x4B4 | 8 | 2026-12-05 | stuck |  |  | unrolled loop registers and sched tie on tmp + i (354, 4 masked) |
| wrMainMenu | RecordsCycleCourse | 12 | struct | 4 | 0xC4 | 9 | 2026-12-06 | stuck |  |  | schedule of the setup before the loop and of the course lookup (12, 4) |
| wrCourse | InitCourseNST | 4 | struct | 4 | 0xF98 | 9 | 2026-12-06 | stuck | dead-carry-instruction |  | registers only (4 masked): dead numObjects / 2 print at end of k loop matches, not kept |
| wrjetskidraw | UpdateJetSkiLodsAndViewMatrices | 5 | struct | 5 | 0xA0C | 7 | 2026-12-05 | stuck |  |  | frame layout only: m/t must be inline locals but the counter must be a later web |
| wrRiderStuntPose | BendLegForLeanMaybe | 5 | regs |  | 0x2A0 | 8 | 2026-12-05 | stuck |  |  | registers only: the CSE temps of dx and e.x swap f28/f31; k * dx for x alone matches (fakematch) |
| wrStream | AdpDecodeStereo | 5 | regs |  | 0x178 | 10 | 2026-12-06 | stuck |  |  | registers only (5): a print of header >> 4 gives header's missing neighbour and every saved register, but the right load is then an IR CSE temp (r0/r3 swap); see TODO |
| wrAudioVisualizer | AudioVisualizerDrawTexturedQuad | 6 | regs |  | 0x35C | 7 | 2026-12-04 | stuck |  |  | registers only: setup loads r17-r19 rotate; no declaration placement helps |
| wrEffects | UpdateJetSkiNozzleJet | 108 | struct | 6 | 0x8A0 | 8 | 2026-12-05 | stuck |  |  | volatile FPRs in widening, PAD_STACK(0x14); original loads p1.x, p0.x, p2.x |
| wrRider | SolveHandlebarPoleJointsMaybe | 72 | struct | 7 | 0x534 | 7 | 2026-12-05 | stuck |  |  | float registers; not the pass-delay cause (dead reads give 76-82) |
| wrRaceLogic | UpdateRaceLogic | 232 | struct | 7 | 0x13C8 | 7 | 2026-12-05 | stuck |  |  | registers only: pool base leaves simplify one pass early (degree 25, needs 29) |
| wrAnimData | BuildHoldOnPose | 244 | struct | 10 | 0x2048 | 8 | 2026-12-05 | stuck |  |  | 244/10: fwd/lenSq fmr copies (first webs outside the coalesce window), upDir.z reload, anim r26 |
| wrCamera | UpdateCameraInputAndTargets | 12 | struct | 12 | 0x650 | 8 | 2026-12-06 | stuck |  |  | scheduling only: JetSkis address hoisted after PadStatus; code motion visits blocks in dominator order, no body spelling fixes it |
| wrCollision | InitTerrainCollisionGrid | 15 | struct | 13 | 0x50 | 8 | 2026-12-06 | stuck | dead-carry-instruction |  | 15: matches only with 2 dead carry values (prims / 1000 print + lists % 4 check), fakematch |
| waveBG | WaveBGDrawVariantA | 13 | regs |  | 0x1244 | 8 | 2026-12-06 | stuck |  |  | registers only, 13 lines (r9/r10 swap of a's dyA int vs mask byte); no order, decision or spelling found |
| image | LoadMenuSprite | 65 | struct | 16 | 0x2BC | 7 | 2026-12-05 | stuck |  |  | HudDataFile local fixes the single load; offset/pal/walker colour first (r3-r5 vs r10-r12) wherever it lives |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeIn | 28 | struct | 21 | 0xA14 | 7 | 2026-12-05 | stuck | day-table-fades |  | preheader spill-round colouring; first pass had a node or edge the final code lost (no tie pick) |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeOut | 28 | struct | 21 | 0xA3C | 8 | 2026-12-05 | stuck | day-table-fades |  | same preheader colouring as FadeIn; same first-pass pick gives 11/9 |
| wave | BuildWavePatchGrid | 150 | struct | 21 | 0xA20 | 10 | 2026-12-06 | stuck |  |  | scheduling only (150, 21): setup startX/z tie and z += 64 vs row++ |
| wrEffects | UpdateJetSkiSprayParticles | 61 | struct | 24 | 0x1D10 | 8 | 2026-12-05 | stuck |  |  | registers + preheader hoist order: original's speed / 10 waited for a later code motion pass |
| wrReplay | UpdateCameraMode13 | 183 | struct | 44 | 0x92C | 8 | 2026-12-06 | stuck |  |  | Bezier weight CSE needs u in one evaluation's trees; not a kill (weights read only register locals); only the fabricated helper matches |
| wrRiderPose | BuildRegularPose | 244 | struct | 52 | 0x319C | 8 | 2026-12-06 | stuck |  |  | colouring: hips colour bases/offsets before hint1, sy*follow first in sched tie; 52 masked |
| wave | WavePatch_ComputeNormals | 63 | regs |  | 0x18C | 9 | 2026-12-06 | stuck |  |  | registers only (63, 0): colouring order of SR pointers and col |
| wrRiderStuntPose | BuildHandstandPose | 296 | struct | 67 | 0xFCC | 11 | 2026-12-06 | stuck |  |  | 296 (67 masked): elbow block scheduling; params right, GPRs need jetSki renumbered (no single graph edit); see TODO |
| wave | WavePatchInit | 70 | regs |  | 0x948 | 10 | 2026-12-06 | stuck |  |  | registers only (70, 0 masked): backend-hoisted OSPanic address must be numbered after the j loop's memsets, plus j above i; no spelling |
| wave | UpdateJetSkiWake | 119 | regs |  | 0x1254 | 8 | 2026-12-05 | stuck |  |  | registers only (119, 0 regs-masked); no decl order or creation-order move |
