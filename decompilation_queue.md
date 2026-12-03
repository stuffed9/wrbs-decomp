# Decompilation queue

The nonmatching game functions, with how often each was attempted, so that a session doesn't start on the same hard functions as the last one.
It is written by `tools/decomp_queue.py` (see its docstring and the `decomp-queue` skill): don't edit the table by hand, use `record`.
`wrong` is the count of wrong asm lines with symbol names masked, `kind` and `left` are those of `tools/near_misses.py` (`left`: for `struct`, the lines still wrong with registers and `r1` offsets masked).
`status`: `open` (not tried, or worth another try), `improved` (the last attempt lowered the count), `stuck` (no new idea left), `data-blocked` (only data differs, such as pool offsets or labels, until the unit's data is split).
The reasons a function doesn't match go in the `TODO` above it in the source, not in `note`.

111 functions: 2 open, 31 improved, 78 stuck, 0 data-blocked.

| unit | function | wrong | kind | left | size | attempts | last | status | group | note |
|---|---|---|---|---|---|---|---|---|---|---|
| waveBG | WaveBG_AddRippleFromTexture | 43 | struct | 2 | 0x210 | 3 | 2026-11-29 | stuck |  | registers only: saved regs claimed in another order |
| wrStatus | DrawMultiplayerHUDs | 2 | struct | 2 | 0x3F4 | 3 | 2026-11-29 | stuck |  | frame only |
| wrStatus | DrawTimeAttackRaceHUD | 3 | regs |  | 0x5DC | 3 | 2026-11-29 | stuck | buoy-miss-slide-reload | registers only: index reg of lbl_802E3794 |
| wrStatus | DrawChampionshipRaceHUD | 3 | regs |  | 0x6F0 | 3 | 2026-11-30 | stuck | buoy-miss-slide-reload | IR reuses frames load |
| wrAnimal | RegisterAnimalPrisms | 4 | regs |  | 0x164 | 3 | 2026-11-29 | stuck |  | registers only; defs local no help |
| wrMemCard | DrawMemCardMessageBox | 24 | struct | 4 | 0x1FC | 3 | 2026-11-30 | stuck |  | regs only, scheduler tie |
| wrStatus | DrawCourseOutCountdownHUD | 4 | regs |  | 0x4AC | 3 | 2026-11-30 | stuck |  | y offset load order |
| wave | WaveLinearizeTexData | 327 | struct | 4 | 0x4B4 | 3 | 2026-11-29 | stuck |  | registers only, i in r23 |
| wrMainMenu | GetCourseMovieFilePath | 16 | struct | 6 | 0x1C4 | 3 | 2026-11-29 | stuck |  | lwzx vs add+lwz only |
| wave | WavePatch_ApplyWaveZones | 17 | struct | 7 | 0x36C | 3 | 2026-11-29 | stuck |  | plain added = h converts twice (17); nested assign is a fakematch |
| wrMainMenu | RecordsCycleCourse | 25 | struct | 8 | 0xC4 | 3 | 2026-11-29 | stuck |  | registers; whatif: original keeps start's extsh copy |
| wrStatus | UpdateCourseOutCountdown | 27 | struct | 8 | 0x2B8 | 3 | 2026-11-29 | stuck |  | TODO in the source |
| wrAnim | ConstrainPoseSegmentLengthMaybe | 79 | struct | 10 | 0x2A8 | 3 | 2026-11-29 | stuck |  | bone pointer locals 79 to 73, not kept |
| wrBuoy | InitDeformableObjects | 10 | regs |  | 0x360 | 3 | 2026-11-29 | stuck |  | declaration orders all score the same, see TODO |
| wrjetskishadow | RenderP1JetSkiShadowTexture | 10 | regs |  | 0x794 | 3 | 2026-11-30 | stuck |  | regs only, r28-r30 rotation |
| wrSound | LoadSoundVolumeTables | 11 | regs |  | 0xE8 | 3 | 2026-11-29 | stuck |  | registers only (i/file r6/r7) |
| wave | WaveZone_SampleSimHeight | 25 | struct | 14 | 0x1C0 | 3 | 2026-11-29 | stuck |  | frac mask placement |
| wrjetskidraw | DrawJetSkiCloseCam | 18 | regs |  | 0x734 | 3 | 2026-11-29 | stuck |  | registers only, objects 2-4 loop |
| wrCourseCull | IsLineOccludedByCullWalls | 20 | regs |  | 0xFC | 3 | 2026-11-30 | stuck |  | float regs only |
| wrJetSkiCpu | CpuComputeAimPoint | 24 | struct | 24 | 0x554 | 3 | 2026-11-30 | stuck |  | switch compare tree + 16-byte slot shift |
| wrAudioVisualizer | AudioVisualizerDrawLine | 90 | struct | 25 | 0x1B8 | 3 | 2026-11-29 | stuck |  | structure differs; 87 to 90 from texel offset fix |
| wrAnimUnk_80048B34 | ComputeRiderRestOffsetsMaybe | 87 | struct | 47 | 0x36C | 3 | 2026-11-30 | stuck |  | scheduling before colouring blocks 2,4 |
| wrMainMenu | CourseSelectMultiplayerUpdate | 35 | struct | 14 | 0x58C | 4 | 2026-11-30 | open |  | buttons exprprop lead in TODO |
| wrMainMenu | DrawMultiplayerCustomColorSwatches | 65 | struct | 53 | 0x270 | 4 | 2026-12-01 | open |  | call-argument start rule: x set before the row test gives 65 to 39 masked, see TODO |
| wave | UpdateWaveZones | 70 | struct | 2 | 0xA8C | 4 | 2026-11-30 | improved |  | 2 pre-colouring sched picks left, registers |
| wrRiderStuntPose | LeanRiderPoseBySlipMaybe | 68 | struct | 2 | 0xBA4 | 4 | 2026-11-30 | improved |  | regs only |
| wrAudioVisualizer | FFTStereo | 66 | struct | 4 | 0x284 | 4 | 2026-11-30 | improved |  | registers only: float regs off by one |
| wrAnim | SolveKneesMaybe | 33 | struct | 4 | 0x5AC | 4 | 2026-12-01 | improved |  | frame right, registers only (bones base r5/r3, first block float regs) |
| waveBG | WaveBGUpdateTitleScreen | 13 | struct | 4 | 0x754 | 4 | 2026-11-30 | improved |  | pulse step only (needs an assign-in-if) |
| waveDraw | WavePatch_ApplyFoamAndSprayColorsMaybe_80023734 | 38 | struct | 5 | 0x2F8 | 4 | 2026-11-30 | improved |  | see TODO |
| wrjetskidraw | UpdateJetSkiLodsAndViewMatrices | 5 | struct | 5 | 0xA0C | 4 | 2026-12-01 | improved |  | frame layout only (m/t r1 offsets) |
| wrAnim | PinLeftFootToPoseAtLowSpeedMaybe | 6 | regs |  | 0x114 | 4 | 2026-11-30 | improved |  | regs only x/y f7/f8 |
| wrAudioVisualizer | AudioVisualizerDrawTexturedQuad | 6 | regs |  | 0x35C | 4 | 2026-11-30 | improved |  | registers only: setup loads r17-r19 |
| wrStatus | UpdateWrongWayArrow | 9 | struct | 7 | 0x6C0 | 4 | 2026-11-30 | improved |  | only prev/prev2 wraps (cast form matches, not committed) |
| wrSetCourse | InitBuoys_800c0688 | 8 | regs |  | 0xA4C | 4 | 2026-11-30 | improved |  | regs only f5/f7 |
| wrCourse | DrawSprites | 10 | regs |  | 0x98C | 4 | 2026-11-29 | improved |  | registers only: float regs of the distance scale |
| wrWeather | DrawSunLensFlare | 17 | regs |  | 0x5A8 | 4 | 2026-11-30 | improved |  | loop step order fixed (15 to 17), registers only |
| waveBG | WaveBGUpdateLoadingScreen | 104 | struct | 22 | 0x72C | 4 | 2026-12-03 | improved |  | ring x folded into index (original keeps it in r24); then clamp regs, see TODO |
| wrGroundTracks | UpdateJetSkiGroundTracks | 157 | struct | 28 | 0xB08 | 4 | 2026-12-01 | improved |  | frame 0x10 too big, every test's code matches with registers masked |
| wrStream | AdpDecodeStereo | 38 | regs |  | 0x178 | 4 | 2026-11-30 | improved |  | regs only |
| waveBG | WaveBGDrawVariantA | 232 | struct | 44 | 0x1244 | 4 | 2026-12-02 | improved |  | 44 masked: inner-loop scheduling only, block cuts 2 instrs early in the first vertex (see TODO) |
| wave | WavePatch_ComputeNormals | 65 | struct | 1 | 0x18C | 4 | 2026-12-01 | stuck |  | registers only; colouring graph differs |
| waveDraw | AddWaterClipTevStages | 25 | struct | 1 | 0x1D4 | 4 | 2026-12-01 | stuck |  | registers only; s needs a later number than the CSE temps |
| wrRaceLogic | AwardStuntTurboMaybe | 8 | struct | 1 | 0x7DC | 4 | 2026-12-01 | stuck |  | registers only, cancan branch mr |
| wrMainMenu | CourseSelectCycleCourse | 2 | regs |  | 0x13C | 4 | 2026-11-30 | stuck |  | registers only: inDifficulty interference |
| binView | loadBinScene | 18 | struct | 2 | 0x2A0 | 4 | 2026-11-30 | stuck |  | registers only: size/string base r30/r29 |
| wrSpatialSound | UpdateSoundSpatialization | 16 | struct | 2 | 0x354 | 4 | 2026-11-30 | stuck |  | regs only pan/inst |
| waveJetSkiShadow | DrawJetSkiShadow | 2 | frame |  | 0x84C | 4 | 2026-11-30 | stuck |  | frame only: sqrtf slot 0x38 vs 0x34 |
| binView | SetMaterialTevStages | 2 | regs |  | 0xE2C | 4 | 2026-11-30 | stuck |  | one scheduling tie: neg vs key&0x80 |
| wrTutorial | ShowTutorialControlHints | 13 | struct | 3 | 0xFC | 4 | 2026-11-30 | stuck |  | see TODO |
| wrBuoy | BuildProgressGates | 3 | struct | 3 | 0x23C | 4 | 2026-12-03 | stuck |  | whatif: buoy not copy propagated into the inner break arm |
| wave | UpdateOceanRippleSim | 3 | regs |  | 0x80C | 4 | 2026-11-30 | stuck |  | registers only: one unrolled diff r27/r28 |
| wrMainMenu | DrawMultiplayerCharSelectPickPanel | 4 | regs |  | 0x478 | 4 | 2026-12-01 | stuck |  | registers only, 4 lines |
| wrjetski | ResetJetSki | 4 | struct | 4 | 0x730 | 4 | 2026-11-30 | stuck |  | scheduling, rescheduled after colouring |
| wrCourse | InitCourseNST | 4 | struct | 4 | 0xF98 | 4 | 2026-11-30 | stuck |  | spilled-k reload reg, k-loop end scheduling |
| wrSetCourse | AddCourseOutBuoys_ByDifficulty | 51 | struct | 5 | 0x150 | 4 | 2026-11-30 | stuck |  | see TODO |
| wrParticleTypes | MoveTumblingParticles | 5 | regs |  | 0x1B4 | 4 | 2026-11-29 | stuck |  | r0/r5 swap only |
| wrRiderStuntPose | BendLegForLeanMaybe | 5 | regs |  | 0x2A0 | 4 | 2026-11-29 | stuck |  | registers only: dx/e.x swap |
| wrjetskidraw | ParseJsrtplusHeader | 6 | regs |  | 0x74 | 4 | 2026-12-01 | stuck |  | registers only (n / file->addr swap r7/r8) |
| wrMainMenu | PickWeatherVariantPerCourse | 51 | struct | 7 | 0x1FC | 4 | 2026-11-30 | stuck |  | bcopy lead: race-loop entry copies kept (51 to 19) |
| wrRider | SolveHandlebarPoleJointsMaybe | 72 | struct | 7 | 0x534 | 4 | 2026-11-30 | stuck |  | float regs, steering column CSE temps |
| wrReplay | InitReplayCameraShotsMaybe_800253d4 | 9 | regs |  | 0xAE4 | 4 | 2026-11-30 | stuck |  | registers; pre-colouring scheduler order |
| wrAudioVisualizer | AudioSettingsComputeSpeakerLevels | 10 | regs |  | 0x2AC | 4 | 2026-11-30 | stuck |  | case 1 r3/r6 |
| waveBG | WaveBGDrawVariantC | 22 | struct | 10 | 0xECC | 4 | 2026-11-30 | stuck |  | li 0; add. third loop test, plus frame |
| wrCollision | InitTerrainCollisionGrid | 15 | struct | 13 | 0x50 | 4 | 2026-11-30 | stuck |  | lis scheduled early (block boundary?) |
| wrCamera | UpdateCameraInputAndTargets | 33 | struct | 17 | 0x650 | 4 | 2026-12-03 | stuck |  | lfsu/CSE of &CamYFollowCurves, not one whatif decision |
| wrhudmap | DrawMiniMap | 17 | regs |  | 0x6BC | 4 | 2026-11-30 | stuck |  | float regs, two scheduler ties |
| image | LoadMenuSprite | 67 | struct | 18 | 0x2BC | 4 | 2026-12-01 | stuck |  | guard compares i; not the call-argument/deeper-loop rule |
| wrRaceLogic | UpdatePlayerStuntModeProgress | 120 | struct | 19 | 0x152C | 4 | 2026-12-01 | stuck |  | registers; i/j lap-count lead in TODO |
| waveBG | WaveBGSimulateRippleGrid | 30 | regs |  | 0x7DC | 4 | 2026-12-01 | stuck |  | registers only (row pass); PAD_STACK(8) unexplained |
| wrReplay | UpdateCameraMode13 | 183 | struct | 44 | 0x92C | 4 | 2026-12-01 | stuck |  | weight product trees differ in the original; not a store or call |
| wave | UpdateJetSkiWake | 245 | struct | 44 | 0x1254 | 4 | 2026-12-01 | stuck |  | registers only; first border loop's scheduling follows its registers |
| wrMain | main | 60 | struct | 56 | 0x600 | 4 | 2026-12-01 | stuck |  | NextGameState reload after the join; no new lead |
| wave | WavePatchInit | 77 | regs |  | 0x948 | 4 | 2026-12-01 | stuck |  | registers only |
| wrCollision | CheckCollisionWithBreakables | 22 | struct | 1 | 0xC2C | 5 | 2026-12-01 | improved |  | kind 4 saved-register rotation, side fmuls operand swap, one extsh |
| wrBuoy | UpdateDeformableObjVertHeights | 2 | struct | 2 | 0x510 | 5 | 2026-12-01 | improved |  | 15.0f load scheduled earlier in the original |
| wrAnimData | BuildFallenPose | 150 | struct | 2 | 0x2500 | 5 | 2026-12-01 | improved |  | registers only (skeleton r30 vs r23, slot r29 vs r30); first lfs order |
| wave | WavePatch_AddOceanHeights | 86 | struct | 4 | 0x400 | 5 | 2026-12-02 | improved |  | registers: patch r29, n r30, base r31; crest tint |
| wrRaceLogic | UpdateRaceLogic | 232 | struct | 7 | 0x13C8 | 5 | 2026-12-01 | improved |  | frame right (OSTime local); registers only, pool base r31 |
| wrResult | DrawChampionshipResultsVariant | 20 | regs |  | 0x524 | 5 | 2026-12-01 | improved |  | registers only: two swaps, no declaration order fixes them |
| wrAudioVisualizer | AudioVisualizerDrawTexturedSpan | 69 | regs |  | 0x1F0 | 5 | 2026-12-03 | improved |  | registers only (out r3 vs r31), frame right |
| wrCollision | InitWallCollisionGrid | 2 | regs |  | 0x34 | 5 | 2026-11-30 | stuck |  | registers only: one GPR |
| wrSndArchive | LoadSndFileAsync | 2 | regs |  | 0x134 | 5 | 2026-11-30 | stuck |  | prologue copy of name |
| wrCourseCull | IsCullCellInFrustum | 6 | struct | 2 | 0x274 | 5 | 2026-12-01 | stuck |  | minX/minZ propagated into maxX/maxZ, 2 fmr; AABB3 bounds removes them but miscolours |
| wrAmbientSfx | LoadCourseSrmData | 13 | struct | 2 | 0x2D4 | 5 | 2026-12-01 | stuck |  | registers + schedule; pointer loads can't be split by type |
| wrSound | InitSound | 24 | struct | 4 | 0x1DC | 5 | 2026-12-01 | stuck |  | registers + ARAM base store order; not the waveBG cause |
| wrjetski | ReseedHullIfMisoriented | 4 | struct | 4 | 0x454 | 5 | 2026-11-30 | stuck |  | 2 loads a slot off, first pass |
| wrjetski | GetJetSkiStartMatrix | 5 | regs |  | 0x600 | 5 | 2026-11-30 | stuck |  | index/base swapped volatile regs |
| wrMemCard | VerifyAndRepairCardSaveFile | 46 | struct | 9 | 0xF3C | 5 | 2026-11-30 | stuck |  | registers, extra copy; frame: unrolled loop's i slot |
| wrResult | RaceResultsScreenInit | 26 | struct | 10 | 0x680 | 5 | 2026-12-03 | stuck |  | [3u] gives 16; r28 (&ChampionshipCareerPoints across a call) unexplained |
| wrReplay | UpdateCameraShotsAndProjection | 12 | regs |  | 0xB18 | 5 | 2026-12-01 | stuck |  | registers only; (int) cast on the window index matches, no natural spelling |
| wrRaceSfx | EvalSfxCurve | 13 | regs |  | 0x150 | 5 | 2026-11-30 | stuck |  | see TODO |
| wrTutorial | SetupTutorialMenuScreenSprites | 14 | regs |  | 0x7F8 | 5 | 2026-11-30 | stuck |  | see TODO |
| wrCollision | CollideProbeWithCourseOutBuoys | 30 | struct | 16 | 0x2C0 | 5 | 2026-12-01 | stuck |  | fmr on sqrtf paths only; sum needs an earlier web of its variable |
| wrStatus | DrawTurboHUD | 17 | regs |  | 0x374 | 5 | 2026-11-29 | stuck | turbo-smoothing | StepToward inline; registers only: player r28 vs r29 |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeIn | 28 | struct | 21 | 0xA14 | 5 | 2026-12-03 | stuck | day-table-fades | preheader: spill-round colouring (address vs x reloads), see TODO |
| wrRiderStuntPose | BuildStandingPose | 152 | struct | 33 | 0x86C | 5 | 2026-12-01 | stuck |  | track coloured before slot/frame; pelvis-block scheduling |
| wave | WaveGenInit | 96 | struct | 4 | 0x139C | 6 | 2026-12-03 | improved |  | registers only, first-loop scheduling (corner args inline) |
| wrAnimData | BuildHoldOnPose | 246 | struct | 12 | 0x2048 | 6 | 2026-12-03 | improved |  | fwd fmr + right-leg lenSq fmr + upDir.z reload + mx/sx sched tie + anim r25/r26; float regs |
| wrEffects | UpdateJetSkiSprayParticles | 64 | struct | 27 | 0x1D10 | 6 | 2026-12-03 | improved |  | registers + preheader hoist order; screen box structure right |
| wrMainMenu | DrawCharacterSelect | 6 | struct | 4 | 0x4B4 | 6 | 2026-12-03 | stuck |  | PAD_STACK(12) = any single-use named local; 1 register |
| binView | SetAnimatedMaterialTextures | 12 | struct | 6 | 0x5A0 | 6 | 2026-12-03 | stuck |  | lhzx comes from the backend, not the IR; add in saved regs unexplained |
| wrParticleTypes | DrawTumblingParticles | 26 | struct | 11 | 0x348 | 6 | 2026-12-01 | stuck |  | unknown if-body; original reads particles[i] first in MTXRotRad's args |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeOut | 28 | struct | 21 | 0xA3C | 6 | 2026-12-03 | stuck | day-table-fades | preheader: spill-round colouring (address vs x reloads), see TODO |
| wrRaceLogic | UpdatePlayerRaceProgress | 422 | struct | 48 | 0x1700 | 6 | 2026-12-03 | stuck |  | frame 0x48 short (kinds known, not which) + registers |
| wrEffects | UpdateJetSkiNozzleJet | 108 | struct | 6 | 0x8A0 | 7 | 2026-12-03 | improved |  | volatile FPRs in widening, PAD_STACK(0x14) |
| wave | BuildWavePatchGrid | 180 | struct | 46 | 0xA20 | 7 | 2026-12-03 | improved |  | scheduling only: setup tie startX/z, first vertex loads, z+=64 vs row++; frame matches |
| wrRiderPose | BuildRegularPose | 244 | struct | 52 | 0x319C | 7 | 2026-12-03 | improved |  | frame right; colouring drives sched after bob call and hips, 52 masked |
| wrRiderStuntPose | BuildHandstandPose | 301 | struct | 71 | 0xFCC | 7 | 2026-12-03 | improved |  | elbow-block scheduling and jetSki/handstand/animData/nextFrame regs left |
| waveDraw | WavePatch_ComputeRefractionTexCoordsAndTangents | 88 | struct | 58 | 0x9DC | 7 | 2026-12-03 | stuck |  | setup after sinf: viewport load on critical path; halfW block regs only; loop tie |
| waveDraw | WavePatch_ComputeWaterReflectionTexCoords | 93 | struct | 71 | 0x4EC | 7 | 2026-12-03 | stuck |  | setup: window-index lha loses a height tie (needs a coalesced dependent); loop float regs |
