# Decompilation queue

The nonmatching game functions, with how often each was attempted, so that a session doesn't start on the same hard functions as the last one.
It is written by `tools/decomp_queue.py` (see its docstring and the `decomp-queue` skill): don't edit the table by hand, use `record`.
`wrong` is the count of wrong asm lines with symbol names masked, `kind` and `left` are those of `tools/near_misses.py` (`left`: for `struct`, the lines still wrong with registers and `r1` offsets masked).
`status`: `open` (not tried, or worth another try), `improved` (the last attempt lowered the count), `stuck` (no new idea left), `data-blocked` (only data differs, such as pool offsets or labels, until the unit's data is split).
The reasons a function doesn't match go in the `TODO` above it in the source, not in `note`.

58 functions: 0 open, 11 improved, 47 stuck, 0 data-blocked.

| unit | function | wrong | kind | left | size | attempts | last | status | group | note |
|---|---|---|---|---|---|---|---|---|---|---|
| wrRaceLogic | AwardStuntTurboMaybe | 8 | struct | 1 | 0x7DC | 7 | 2026-12-05 | stuck |  | registers only, cancan mr; only anim = turboFramesLeft fakematch matches |
| wrCollision | InitWallCollisionGrid | 2 | regs |  | 0x34 | 7 | 2026-12-05 | stuck | dead-carry-instruction | registers only (2): hidden r4 value is a dead srawi defining a local declared first/second (test local = fakematch) |
| wrTutorial | ShowTutorialControlHints | 11 | struct | 2 | 0xFC | 7 | 2026-12-05 | stuck |  | registers plus lbzu: alpha exprprop'd, no type or natural second read keeps it |
| wrMainMenu | CourseSelectCycleCourse | 2 | regs |  | 0x13C | 7 | 2026-12-05 | stuck | dead-carry-instruction | registers only (r12): needs a dead srawi beside the course load; the loop IR deletes dead stores/empty ifs |
| binView | loadBinScene | 18 | struct | 2 | 0x2A0 | 7 | 2026-12-05 | stuck | param-needs-body-variable | registers only: size must be an @ object; param copy + fresh counter = 1 line (fakematch) |
| waveJetSkiShadow | DrawJetSkiShadow | 2 | frame |  | 0x84C | 7 | 2026-12-05 | stuck |  | frame only: needs one optimizer temp fewer under sqrtf |
| wave | UpdateWaveZones | 33 | struct | 2 | 0xA8C | 7 | 2026-12-04 | stuck |  | registers: preheader andc sched pick, column and row loops |
| binView | SetMaterialTevStages | 2 | regs |  | 0xE2C | 7 | 2026-12-05 | stuck |  | registers only: env bit r4 vs r0; needs one node more on the env chain, no peephole-folded spelling gives it |
| wrSound | InitSound | 23 | struct | 3 | 0x1DC | 7 | 2026-12-05 | stuck |  | registers only; outputMode is a temp in the original; r29-r31 claim order, not the VN copy |
| wrMemCard | DrawMemCardMessageBox | 24 | struct | 4 | 0x1FC | 7 | 2026-12-05 | stuck |  | registers plus one kept copy; .g load waits on .r store (sched deps per object, not field) |
| wrjetski | ReseedHullIfMisoriented | 4 | struct | 4 | 0x454 | 7 | 2026-12-05 | stuck |  | scheduling tie only, 4 lines: optimizecomm fixes the tree |
| wrMain | main | 8 | struct | 4 | 0x600 | 7 | 2026-12-05 | stuck |  | NextGameState reload in RACE/REPLAY needs an IR kill; 8 lines (4 masked) + 2 for the first .data name |
| wrCourse | InitCourseNST | 4 | struct | 4 | 0xF98 | 7 | 2026-12-05 | stuck |  | spilled k's reload gets r0; what took r0 was live across the reload, not a dead def |
| wrjetskidraw | UpdateJetSkiLodsAndViewMatrices | 5 | struct | 5 | 0xA0C | 7 | 2026-12-05 | stuck |  | frame layout only: m/t must be inline locals but the counter must be a later web |
| wrAnim | PinLeftFootToPoseAtLowSpeedMaybe | 6 | regs |  | 0x114 | 7 | 2026-12-05 | stuck | local-propagated-in-pass-2 | registers only: dx propagated into the test only in IR pass 2; only a dead read/copy (fakematch) does it |
| wrAudioVisualizer | AudioVisualizerDrawTexturedQuad | 6 | regs |  | 0x35C | 7 | 2026-12-04 | stuck |  | registers only: setup loads r17-r19 rotate; no declaration placement helps |
| binView | SetAnimatedMaterialTextures | 12 | struct | 6 | 0x5A0 | 7 | 2026-12-05 | stuck |  | lhzx vs add;lhz in saved regs: dead key reads after GXSetTevColor give 7, rejected (no evidence) |
| wrStream | AdpDecodeStereo | 7 | regs |  | 0x178 | 7 | 2026-12-05 | stuck |  | registers only; orig extends an unpropagated s8 local; every type tried is propagated |
| wrRider | SolveHandlebarPoleJointsMaybe | 72 | struct | 7 | 0x534 | 7 | 2026-12-05 | stuck |  | float registers; not the pass-delay cause (dead reads give 76-82) |
| wrRaceLogic | UpdateRaceLogic | 232 | struct | 7 | 0x13C8 | 7 | 2026-12-05 | stuck |  | registers only: pool base leaves simplify one pass early (degree 25, needs 29) |
| wrjetskishadow | RenderP1JetSkiShadowTexture | 10 | regs |  | 0x794 | 7 | 2026-12-05 | stuck |  | registers only: last loop LOD addr/count/counter r29/r28/r30 vs r30/r29/r28; 1440 decl orders with j tried |
| wrCollision | InitTerrainCollisionGrid | 15 | struct | 13 | 0x50 | 7 | 2026-12-05 | stuck |  | lis scheduled early; dead-divide guess of InitWallCollisionGrid doesn't carry over |
| image | LoadMenuSprite | 65 | struct | 16 | 0x2BC | 7 | 2026-12-05 | stuck |  | HudDataFile local fixes the single load; offset/pal/walker colour first (r3-r5 vs r10-r12) wherever it lives |
| wrCollision | CheckCollisionWithBreakables | 19 | regs |  | 0xC2C | 7 | 2026-12-05 | stuck |  | registers only (kind 4 px/py/pz/dist rotation); kind 3 dz web must be a later web of a float first used after kind 2's pz |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeIn | 28 | struct | 21 | 0xA14 | 7 | 2026-12-05 | stuck | day-table-fades | preheader spill-round colouring; first pass had a node or edge the final code lost (no tie pick) |
| waveBG | WaveBGUpdateLoadingScreen | 44 | regs |  | 0x72C | 7 | 2026-12-04 | stuck |  | registers only: clamp temps, dy and ring angle |
| wrReplay | UpdateCameraMode13 | 183 | struct | 44 | 0x92C | 7 | 2026-12-05 | stuck |  | Bezier weight CSE needs u in the cur/pos trees; only the fabricated helper matches |
| wrMainMenu | PickWeatherVariantPerCourse | 14 | struct | 2 | 0x1FC | 8 | 2026-12-05 | improved |  | 14 (2 regs-masked) with two dead debug reads; one more dead value, probably a local (r17) |
| wrMainMenu | RecordsCycleCourse | 12 | struct | 4 | 0xC4 | 8 | 2026-12-06 | improved |  | setup schedule + course lookup order (12, 4 regs-masked) |
| wrAmbientSfx | LoadCourseSrmData | 7 | regs |  | 0x2D4 | 8 | 2026-12-06 | improved |  | registers only: two CSE temps r4/r5 swapped (7) |
| wrRiderStuntPose | BuildStandingPose | 83 | struct | 33 | 0x86C | 8 | 2026-12-06 | improved |  | registers only: pelvis-block FPRs (graph differs); 4 GPR CSE temps (83) |
| wrRaceLogic | UpdatePlayerRaceProgress | 350 | struct | 39 | 0x1700 | 8 | 2026-12-06 | improved |  | registers (saved permuted) + frame 0x50 short; structure nearly done (350, 39) |
| waveDraw | WavePatch_ComputeRefractionTexCoordsAndTangents | 79 | struct | 57 | 0x9DC | 8 | 2026-12-05 | improved |  | setup after sinf scheduled differently (viewport width load critical); 7 sched picks left (79, 57 masked) |
| wave | WavePatch_ComputeNormals | 63 | regs |  | 0x18C | 8 | 2026-12-06 | improved |  | registers only (63, 0 masked) with fabricated row inline; colouring order of SR pointers and col |
| wave | WavePatchInit | 70 | regs |  | 0x948 | 8 | 2026-12-06 | improved |  | registers only; OSPanic message address coloured early (70, 0 regs-masked) |
| waveDraw | AddWaterClipTevStages | 25 | struct | 1 | 0x1D4 | 8 | 2026-12-05 | stuck |  | registers only; (int)stage CSE temp must be created before the (u8)s one |
| wrMainMenu | DrawCharacterSelect | 2 | regs |  | 0x4B4 | 8 | 2026-12-05 | stuck |  | registers only, 1 register (descriptor r5): colour computed before the descriptor store in the original |
| wrMainMenu | CourseSelectMultiplayerUpdate | 2 | struct | 2 | 0x58C | 8 | 2026-12-05 | stuck |  | 2 masked: block after THPMovieUpdate needs its own 0.0f value; zero local is const-propagated |
| wrAnimData | BuildFallenPose | 150 | struct | 2 | 0x2500 | 8 | 2026-12-05 | stuck |  | registers only: skeleton must be a codegen temp after the lookup's mulli; first lfs order (150, 2 masked) |
| wrAudioVisualizer | FFTStereo | 66 | struct | 4 | 0x284 | 8 | 2026-12-06 | stuck |  | registers only, float regs one off; (int) print adds fctiwz |
| wrMainMenu | DrawMultiplayerCharSelectPickPanel | 4 | regs |  | 0x478 | 8 | 2026-12-05 | stuck |  | registers only, 4 lines: labelX/labelY swap |
| wave | WaveLinearizeTexData | 354 | struct | 4 | 0x4B4 | 8 | 2026-12-05 | stuck |  | unrolled loop registers and sched tie on tmp + i (354, 4 masked) |
| wrSetCourse | AddCourseOutBuoys_ByDifficulty | 51 | struct | 5 | 0x150 | 8 | 2026-12-06 | stuck |  | registers only: difficulty/course propagated; def->type print fixes sched only |
| wrRiderStuntPose | BendLegForLeanMaybe | 5 | regs |  | 0x2A0 | 8 | 2026-12-05 | stuck |  | registers only: the CSE temps of dx and e.x swap f28/f31; k * dx for x alone matches (fakematch) |
| wrEffects | UpdateJetSkiNozzleJet | 108 | struct | 6 | 0x8A0 | 8 | 2026-12-05 | stuck |  | volatile FPRs in widening, PAD_STACK(0x14); original loads p1.x, p0.x, p2.x |
| wrAnimData | BuildHoldOnPose | 244 | struct | 10 | 0x2048 | 8 | 2026-12-05 | stuck |  | 244/10: fwd/lenSq fmr copies (first webs outside the coalesce window), upDir.z reload, anim r26 |
| wrCamera | UpdateCameraInputAndTargets | 12 | struct | 12 | 0x650 | 8 | 2026-12-06 | stuck |  | scheduling only: JetSkis address hoisted after PadStatus; code motion visits blocks in dominator order, no body spelling fixes it |
| waveBG | WaveBGDrawVariantA | 13 | regs |  | 0x1244 | 8 | 2026-12-06 | stuck |  | registers only, 13 lines (r9/r10 swap of a's dyA int vs mask byte); no order, decision or spelling found |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeOut | 28 | struct | 21 | 0xA3C | 8 | 2026-12-05 | stuck | day-table-fades | same preheader colouring as FadeIn; same first-pass pick gives 11/9 |
| wrEffects | UpdateJetSkiSprayParticles | 61 | struct | 24 | 0x1D10 | 8 | 2026-12-05 | stuck |  | registers + preheader hoist order: original's speed / 10 waited for a later code motion pass |
| wrRiderPose | BuildRegularPose | 244 | struct | 52 | 0x319C | 8 | 2026-12-06 | stuck |  | colouring: hips colour bases/offsets before hint1, sy*follow first in sched tie; 52 masked |
| waveDraw | WavePatch_ComputeWaterReflectionTexCoords | 93 | struct | 71 | 0x4EC | 8 | 2026-12-05 | stuck |  | setup: window-index lha loses a height tie; loop float regs |
| wrRiderStuntPose | BuildHandstandPose | 301 | struct | 71 | 0xFCC | 8 | 2026-12-05 | stuck |  | elbow-block scheduling and jetSki/handstand/animData/nextFrame regs; lead: &track->frames[frame] before jetSki's copy |
| wave | UpdateJetSkiWake | 119 | regs |  | 0x1254 | 8 | 2026-12-05 | stuck |  | registers only (119, 0 regs-masked); no decl order or creation-order move |
| wave | WaveGenInit | 80 | struct | 1 | 0x139C | 9 | 2026-12-06 | improved |  | registers only, plus the extsh on minOceanAmplitude (80, 1 regs-masked) |
| wrResult | RaceResultsScreenInit | 3 | regs |  | 0x680 | 9 | 2026-12-06 | improved |  | registers only: totalTimeMs r5 vs r3 (3) |
| wave | BuildWavePatchGrid | 150 | struct | 21 | 0xA20 | 9 | 2026-12-06 | improved |  | scheduling only: setup startX/z order, z += 64 vs row++ (150, 21 regs-masked) |
| wrRiderStuntPose | LeanRiderPoseBySlipMaybe | 68 | struct | 2 | 0xBA4 | 9 | 2026-12-06 | stuck | param-needs-body-variable | registers only: lean needs a local's number; (int)moveZ print adds fctiwz |
