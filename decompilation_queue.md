# Decompilation queue

The nonmatching game functions, with how often each was attempted, so that a session doesn't start on the same hard functions as the last one.
It is written by `tools/decomp_queue.py` (see its docstring and the `decomp-queue` skill): don't edit the table by hand, use `record`.
`wrong` is the count of wrong asm lines with symbol names masked, `kind` and `left` are those of `tools/near_misses.py` (`left`: for `struct`, the lines still wrong with registers and `r1` offsets masked).
`status`: `open` (not tried, or worth another try), `improved` (the last attempt lowered the count), `stuck` (no new idea left), `data-blocked` (only data differs, such as pool offsets or labels, until the unit's data is split).
The reasons a function doesn't match go in the `TODO` above it in the source, not in `note`.

66 functions: 1 open, 15 improved, 50 stuck, 0 data-blocked.

| unit | function | wrong | kind | left | size | attempts | last | status | group | note |
|---|---|---|---|---|---|---|---|---|---|---|
| wrjetskishadow | RenderP1JetSkiShadowTexture | 10 | regs |  | 0x794 | 6 | 2026-12-04 | stuck |  | registers only (r28-r30 rotation in the last draw loop) |
| wrParticleTypes | DrawTumblingParticles | 26 | struct | 11 | 0x348 | 6 | 2026-12-01 | stuck |  | unknown if-body; original reads particles[i] first in MTXRotRad's args |
| wrCollision | InitTerrainCollisionGrid | 15 | struct | 13 | 0x50 | 6 | 2026-12-04 | stuck |  | lis scheduled early; lookup in its own block for the first scheduler only |
| image | LoadMenuSprite | 65 | struct | 16 | 0x2BC | 6 | 2026-12-04 | stuck |  | HudDataFile: a sizes local gives the single load but long-lived values colour first |
| wrCollision | CollideProbeWithCourseOutBuoys | 30 | struct | 16 | 0x2C0 | 6 | 2026-12-04 | stuck |  | fmr on sqrtf paths only; sum and dist are one web |
| wrStatus | DrawTurboHUD | 17 | regs |  | 0x374 | 6 | 2026-12-04 | stuck | turbo-smoothing | registers only: player r28 vs r29, pool base must stay live past &TurboPipsShown[player] |
| wrCamera | UpdateCameraInputAndTargets | 33 | struct | 17 | 0x650 | 6 | 2026-12-04 | stuck |  | orig doesn't IR-CSE &CamYFollowCurves[p][c] across test/low/curve; backend VN shares the base |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeIn | 28 | struct | 21 | 0xA14 | 6 | 2026-12-04 | stuck | day-table-fades | preheader: spill-round colouring (address vs x reloads), first-pass graph differs |
| wrRiderStuntPose | BuildStandingPose | 152 | struct | 33 | 0x86C | 6 | 2026-12-03 | stuck |  | registers only; frame pad explained (Vec pelvis + numTracks); track needs numbering between animFrame webs and CSE temps |
| wrReplay | UpdateCameraMode13 | 183 | struct | 44 | 0x92C | 6 | 2026-12-04 | stuck |  | weights CSE: a helper with caller's u matches (fakematch); next needs later web |
| wave | WavePatchInit | 77 | regs |  | 0x948 | 6 | 2026-12-04 | stuck |  | registers only; message colour order |
| waveDraw | WavePatch_ComputeRefractionTexCoordsAndTangents | 96 | struct | 69 | 0x9DC | 7 | 2026-12-03 | open |  | setup after sinf: viewport load on critical path; halfW block regs only; loop tie |
| wave | WaveGenInit | 91 | struct | 1 | 0x139C | 7 | 2026-12-04 | improved |  | registers only (1 masked: extsh.); first-loop zone/gridPadding swap, cellSize CSE lead |
| wrMainMenu | DrawCharacterSelect | 2 | regs |  | 0x4B4 | 7 | 2026-12-05 | improved |  | registers only, 1 register (descriptor r5); fabricated arrow helper fills the slot, PAD_STACK(8) |
| binView | SetAnimatedMaterialTextures | 7 | struct | 2 | 0x5A0 | 7 | 2026-12-05 | improved |  | registers + hoisted float order; dead reads through both keys after GXSetTevColor (user to rule) |
| wrGroundTracks | UpdateJetSkiGroundTracks | 25 | struct | 2 | 0xB08 | 7 | 2026-12-05 | improved |  | registers only: b6's temp coloured after test 8's inline flags (r7 vs r0), giving mr for addi |
| wave | WaveLinearizeTexData | 354 | struct | 4 | 0x4B4 | 7 | 2026-12-05 | improved |  | pointer index fixed add operand order (327 to 354, 4 masked kept); sched tie, i r3 vs r23, mullw order needs a row local (+8 frame) |
| wrEffects | UpdateJetSkiNozzleJet | 108 | struct | 6 | 0x8A0 | 7 | 2026-12-03 | improved |  | volatile FPRs in widening, PAD_STACK(0x14) |
| wrAnimData | BuildHoldOnPose | 244 | struct | 10 | 0x2048 | 7 | 2026-12-05 | improved |  | 244/10: fwd/lenSq exprprop (no natural blocker), upDir.z reload, anim r26; thighs per axis |
| waveBG | WaveBGDrawVariantA | 13 | regs |  | 0x1244 | 7 | 2026-12-05 | improved |  | registers only, 13 lines (r9/r10 swap); every instruction and slot matches |
| wrEffects | UpdateJetSkiSprayParticles | 61 | struct | 24 | 0x1D10 | 7 | 2026-12-05 | improved |  | registers + preheader hoist order; w-loop li fixed (61 masked, 24 regs-masked) |
| wrRaceLogic | UpdatePlayerStuntModeProgress | 28 | regs |  | 0x152C | 7 | 2026-12-05 | improved |  | registers only: buoy/buoyIdx CSE temps swapped; frame right via fabricated inlines (28 masked, 0 regs-masked) |
| wave | BuildWavePatchGrid | 180 | struct | 46 | 0xA20 | 7 | 2026-12-03 | improved |  | scheduling only: setup tie startX/z, first vertex loads, z+=64 vs row++; frame matches |
| wrRaceLogic | UpdatePlayerRaceProgress | 397 | struct | 47 | 0x1700 | 7 | 2026-12-04 | improved |  | crossing fraction in place (dot /=), 397 masked, 47 regs-masked; frame 0x50 short |
| wrRiderPose | BuildRegularPose | 244 | struct | 52 | 0x319C | 7 | 2026-12-03 | improved |  | frame right; colouring drives sched after bob call and hips, 52 masked |
| wrRiderStuntPose | BuildHandstandPose | 301 | struct | 71 | 0xFCC | 7 | 2026-12-03 | improved |  | elbow-block scheduling and jetSki/handstand/animData/nextFrame regs left |
| wave | UpdateJetSkiWake | 119 | regs |  | 0x1254 | 7 | 2026-12-05 | improved |  | registers only (119 masked, 0 regs-masked); own here/next pair in 4-player loops; rest unrelated |
| wave | WavePatch_ComputeNormals | 65 | struct | 1 | 0x18C | 7 | 2026-12-05 | stuck |  | registers only; colouring graph differs (span pointer live beside verts), not numbering |
| waveDraw | AddWaterClipTevStages | 25 | struct | 1 | 0x1D4 | 7 | 2026-12-05 | stuck |  | registers only; (int)stage CSE temp must be created before the (u8)s one (CSE temps made at first reuse) |
| wrRaceLogic | AwardStuntTurboMaybe | 8 | struct | 1 | 0x7DC | 7 | 2026-12-05 | stuck |  | registers only, cancan mr; only anim = turboFramesLeft fakematch matches |
| wrCollision | InitWallCollisionGrid | 2 | regs |  | 0x34 | 7 | 2026-12-05 | stuck | dead-carry-instruction | registers only (2): hidden r4 value is a dead srawi defining a local declared first/second (test local = fakematch) |
| wrTutorial | ShowTutorialControlHints | 11 | struct | 2 | 0xFC | 7 | 2026-12-05 | stuck |  | registers plus lbzu: alpha exprprop'd, no type or natural second read keeps it |
| wrMainMenu | CourseSelectCycleCourse | 2 | regs |  | 0x13C | 7 | 2026-12-05 | stuck | dead-carry-instruction | registers only (r12): needs a dead srawi beside the course load; the loop IR deletes dead stores/empty ifs |
| binView | loadBinScene | 18 | struct | 2 | 0x2A0 | 7 | 2026-12-05 | stuck | param-needs-body-variable | registers only: size must be an @ object; param copy + fresh counter = 1 line (fakematch) |
| wrAmbientSfx | LoadCourseSrmData | 13 | struct | 2 | 0x2D4 | 7 | 2026-12-05 | stuck |  | registers + i = 0 schedule; only (scale = 127.0f) * fakematch fixes schedule (7, regs only) |
| wrMainMenu | CourseSelectMultiplayerUpdate | 2 | struct | 2 | 0x58C | 7 | 2026-12-05 | stuck |  | 2 masked: block after THPMovieUpdate needs its own 0.0f value; zero local is const-propagated |
| waveJetSkiShadow | DrawJetSkiShadow | 2 | frame |  | 0x84C | 7 | 2026-12-05 | stuck |  | frame only: needs one optimizer temp fewer under sqrtf |
| wave | UpdateWaveZones | 33 | struct | 2 | 0xA8C | 7 | 2026-12-04 | stuck |  | registers: preheader andc sched pick, column and row loops |
| wrRiderStuntPose | LeanRiderPoseBySlipMaybe | 68 | struct | 2 | 0xBA4 | 7 | 2026-12-05 | stuck | param-needs-body-variable | registers only: lean needs a local's number; param copy gives 47/44 (fakematch) |
| binView | SetMaterialTevStages | 2 | regs |  | 0xE2C | 7 | 2026-12-05 | stuck |  | registers only: env bit r4 vs r0; needs one node more on the env chain, no peephole-folded spelling gives it |
| wrAnimData | BuildFallenPose | 150 | struct | 2 | 0x2500 | 7 | 2026-12-05 | stuck |  | registers only: skeleton must be a codegen temp after the lookup's mulli; first lfs order (150, 2 masked) |
| wrSound | InitSound | 23 | struct | 3 | 0x1DC | 7 | 2026-12-05 | stuck |  | registers only; outputMode is a temp in the original; r29-r31 claim order, not the VN copy |
| wrAnimal | RegisterAnimalPrisms | 4 | regs |  | 0x164 | 7 | 2026-12-05 | stuck | local-propagated-in-pass-2 | registers only: type propagation skipped in IR pass 1; only a dead read/copy (fakematch) does it |
| wrMemCard | DrawMemCardMessageBox | 24 | struct | 4 | 0x1FC | 7 | 2026-12-05 | stuck |  | registers plus one kept copy; .g load waits on .r store (sched deps per object, not field) |
| wrAudioVisualizer | FFTStereo | 66 | struct | 4 | 0x284 | 7 | 2026-12-05 | stuck |  | registers + first swap temp slot: w.re/w.im numbered like struct-split/later-web @ objects |
| wrjetski | ReseedHullIfMisoriented | 4 | struct | 4 | 0x454 | 7 | 2026-12-05 | stuck |  | scheduling tie only, 4 lines: optimizecomm fixes the tree |
| wrMainMenu | DrawMultiplayerCharSelectPickPanel | 4 | regs |  | 0x478 | 7 | 2026-12-05 | stuck |  | registers only, 4 lines: labelX/labelY swap |
| wrMain | main | 8 | struct | 4 | 0x600 | 7 | 2026-12-05 | stuck |  | NextGameState reload in RACE/REPLAY needs an IR kill; 8 lines (4 masked) + 2 for the first .data name |
| wrCourse | InitCourseNST | 4 | struct | 4 | 0xF98 | 7 | 2026-12-05 | stuck |  | spilled k's reload gets r0; what took r0 was live across the reload, not a dead def |
| wrSetCourse | AddCourseOutBuoys_ByDifficulty | 51 | struct | 5 | 0x150 | 7 | 2026-12-05 | stuck |  | registers only (5 masked): difficulty/course never propagated; a dead read only delays to pass 2 |
| wrRiderStuntPose | BendLegForLeanMaybe | 5 | regs |  | 0x2A0 | 7 | 2026-12-05 | stuck |  | registers only: dx/e.x CSE order; not the pass-delay cause |
| wrjetskidraw | UpdateJetSkiLodsAndViewMatrices | 5 | struct | 5 | 0xA0C | 7 | 2026-12-05 | stuck |  | frame layout only: m/t must be inline locals but the counter must be a later web |
| wrAnim | PinLeftFootToPoseAtLowSpeedMaybe | 6 | regs |  | 0x114 | 7 | 2026-12-05 | stuck | local-propagated-in-pass-2 | registers only: dx propagated into the test only in IR pass 2; only a dead read/copy (fakematch) does it |
| wrAudioVisualizer | AudioVisualizerDrawTexturedQuad | 6 | regs |  | 0x35C | 7 | 2026-12-04 | stuck |  | registers only: setup loads r17-r19 rotate; no declaration placement helps |
| wrStream | AdpDecodeStereo | 7 | regs |  | 0x178 | 7 | 2026-12-05 | stuck |  | registers only; orig extends an unpropagated s8 local; every type tried is propagated |
| wrMainMenu | PickWeatherVariantPerCourse | 51 | struct | 7 | 0x1FC | 7 | 2026-12-05 | stuck |  | extsh of race before the memset; structural |
| wrRider | SolveHandlebarPoleJointsMaybe | 72 | struct | 7 | 0x534 | 7 | 2026-12-05 | stuck |  | float registers; not the pass-delay cause (dead reads give 76-82) |
| wrRaceLogic | UpdateRaceLogic | 232 | struct | 7 | 0x13C8 | 7 | 2026-12-05 | stuck |  | registers only: pool base leaves simplify one pass early (degree 25, needs 29) |
| wrMainMenu | RecordsCycleCourse | 25 | struct | 8 | 0xC4 | 7 | 2026-12-05 | stuck |  | registers + setup order: needs the kept copy of start; lead: a second definition of start |
| waveBG | WaveBG_AddRippleFromTexture | 8 | regs |  | 0x210 | 7 | 2026-12-05 | stuck |  | registers only: original keeps texX as a named local (whatif 27 to 0), no plain spelling yet |
| wrResult | RaceResultsScreenInit | 26 | struct | 10 | 0x680 | 7 | 2026-12-04 | stuck |  | [3u] plus a cast gives 13 (4 masked); r28 means the original graph had extra neighbours |
| wrTutorial | SetupTutorialMenuScreenSprites | 14 | regs |  | 0x7F8 | 7 | 2026-12-05 | stuck |  | matches only with i < (n = LPG[group]) in the loop test; left out pending the user's ruling |
| wrCollision | CheckCollisionWithBreakables | 19 | regs |  | 0xC2C | 7 | 2026-12-05 | stuck |  | registers only (kind 4 px/py/pz/dist rotation); kind 3 dz web must be a later web of a float first used after kind 2's pz |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeOut | 28 | struct | 21 | 0xA3C | 7 | 2026-12-04 | stuck | day-table-fades | same preheader colouring as FadeIn |
| waveBG | WaveBGUpdateLoadingScreen | 44 | regs |  | 0x72C | 7 | 2026-12-04 | stuck |  | registers only: clamp temps, dy and ring angle |
| waveDraw | WavePatch_ComputeWaterReflectionTexCoords | 93 | struct | 71 | 0x4EC | 7 | 2026-12-03 | stuck |  | setup: window-index lha loses a height tie (needs a coalesced dependent); loop float regs |
