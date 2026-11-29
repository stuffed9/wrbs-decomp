# Decompilation queue

The nonmatching game functions, with how often each was attempted, so that a session doesn't start on the same hard functions as the last one.
It is written by `tools/decomp_queue.py` (see its docstring and the `decomp-queue` skill): don't edit the table by hand, use `record`.
`wrong` is the count of wrong asm lines with symbol names masked, `kind` and `left` are those of `tools/near_misses.py` (`left`: for `struct`, the lines still wrong with registers and `r1` offsets masked).
`status`: `open` (not tried, or worth another try), `improved` (the last attempt lowered the count), `stuck` (no new idea left), `data-blocked` (only data differs, such as pool offsets or labels, until the unit's data is split).
The reasons a function doesn't match go in the `TODO` above it in the source, not in `note`.

249 functions: 2 open, 140 improved, 107 stuck, 0 data-blocked.

| unit | function | wrong | kind | left | size | attempts | last | status | group | note |
|---|---|---|---|---|---|---|---|---|---|---|
| wrCollision | GetPointPenetrationInWorldOBBs | 99 | struct | 28 | 0x1EC | 1 | 2026-11-23 | improved |  |  |
| wrJetSkiCpu | CpuUpdateRecoveryAndRacerProximity | 31 | struct | 29 | 0x628 | 1 | 2026-11-24 | improved |  | frame split 4+4, stale CpuJetSki |
| wrCollision | CheckCollisionWithBreakables | 378 | struct | 119 | 0xC2C | 1 | 2026-11-25 | improved |  | kind 3 sign flag |
| wrjetski | ResetJetSki | 4 | struct | 4 | 0x730 | 1 | 2026-11-23 | stuck |  | registers or scheduling only |
| wrCamera | GetFallenCamBehindDirMaybe | 42 | struct | 12 | 0x1A4 | 1 | 2026-11-23 | stuck |  | registers and fneg scheduling |
| wrCollision | InitTerrainCollisionGrid | 16 | struct | 16 | 0x50 | 1 | 2026-11-23 | stuck |  | scheduling; see loads-stores-cse.md |
| wrSetCourse | LoadRaceBuoysFromBlock | 228 | struct | 16 | 0x6AC | 1 | 2026-11-23 | stuck |  | count re-read after loops |
| wrCamera | UpdateCameraInputAndTargets | 33 | struct | 17 | 0x650 | 1 | 2026-11-23 | stuck |  | hoist order; lfsu merge |
| wrCollision | CollideProbeWithAnimalSpheres | 59 | struct | 35 | 0x25C | 2 | 2026-11-29 | open |  | dist declared first: no change |
| wrCollision | CollideProbeWithBuoys | 322 | struct | 59 | 0x9BC | 2 | 2026-11-29 | open |  | dist declared first: no change |
| wave | WavePatch_ComputeNormals | 65 | struct | 1 | 0x18C | 2 | 2026-11-27 | improved |  | 1 line with regs masked: col=start copy |
| MTHPMain | MTHPSetBuffer | 3 | struct | 1 | 0x270 | 2 | 2026-11-25 | improved |  | one ySize copy |
| editMesh | EditMeshMakeObjSetupDL | 32 | struct | 1 | 0x2F8 | 2 | 2026-11-25 | improved |  | local copy of obj: 2 lines left, see TODO |
| wrSndArchive | LoadSndFileAsync | 2 | regs |  | 0x134 | 2 | 2026-11-28 | improved |  | prologue copy order only |
| waveBG | WaveBG_AddRippleRect | 24 | struct | 2 | 0x208 | 2 | 2026-11-28 | improved |  | TODO in the source |
| waveBG | WaveBG_AddRippleFromTexture | 43 | struct | 2 | 0x210 | 2 | 2026-11-27 | improved |  | PAD_STACK(8); registers left |
| binView | loadBinScene | 18 | struct | 2 | 0x2A0 | 2 | 2026-11-26 | improved |  | size/string base regs swapped |
| binView | BinViewMakeObjSetupDL | 2 | struct | 2 | 0x2D8 | 2 | 2026-11-27 | improved |  | one mr of records2End left |
| wave | WavePatch_SetJetSkiWakeHeights | 51 | struct | 2 | 0x348 | 2 | 2026-11-29 | improved |  | order of four hoisted index adds |
| wrSpatialSound | UpdateSoundSpatialization | 16 | struct | 2 | 0x354 | 2 | 2026-11-23 | improved |  | inst/pan registers swapped, 2 lines besides |
| wave | WavePatch_ApplyWaveZones | 39 | struct | 2 | 0x36C | 2 | 2026-11-26 | improved |  | col increment order, registers |
| wrEffects | UpdateRetireSplashParticles | 52 | struct | 2 | 0x3E8 | 2 | 2026-11-29 | improved |  | registers only, p stepping order |
| wrRiderStuntPose | LeanRiderPoseBySlipMaybe | 81 | struct | 2 | 0xBA4 | 2 | 2026-11-29 | improved |  | registers only |
| soundstack | LoadSoundStateStack | 11 | struct | 2 | 0xEAC | 2 | 2026-11-29 | improved |  | registers only: last loop's entry pointers |
| wrTutorial | ShowTutorialControlHints | 13 | struct | 3 | 0xFC | 2 | 2026-11-26 | improved |  | registers, addi vs lbzu for alpha |
| mathUnk_80099F88 | MTXLookAt2 | 3 | frame |  | 0x1B8 | 2 | 2026-11-27 | improved |  | frame-only, 8 bytes |
| wrNameEntry | NameEntryDraw | 13 | struct | 3 | 0x4BC | 2 | 2026-11-29 | improved |  | registers only: first-loop tile in r0, r0/r5 swap |
| wrStatus | DrawTurboMultiplayerHUD | 7 | struct | 3 | 0x660 | 2 | 2026-11-27 | improved | turbo-smoothing | meter mr, in-place fneg |
| wrStatus | UpdateHeadIconGridAnim | 35 | struct | 3 | 0x6B0 | 2 | 2026-11-29 | improved |  | see TODO |
| wrAnim | PinHandToPoseAtLowSpeedMaybe | 23 | struct | 4 | 0x114 | 2 | 2026-11-28 | improved |  | TODO in the source |
| wrSound | InitSound | 24 | struct | 4 | 0x1DC | 2 | 2026-11-27 | improved |  | registers only: outputMode li |
| waveBG | WaveBG_AddRippleCircle | 50 | struct | 4 | 0x24C | 2 | 2026-11-28 | improved |  | TODO in the source |
| wrMainMenu | DrawChampionshipMenuCourseSelect | 4 | struct | 4 | 0x338 | 2 | 2026-11-28 | improved | movie-white-low | PAD_STACK frame; white 8 bytes low |
| wrMainMenu | DrawTimeAttackCourseSelect | 4 | struct | 4 | 0x350 | 2 | 2026-11-28 | improved | movie-white-low | PAD_STACK frame; white 8 bytes low |
| wrRaceSfx | UpdateRacerSfxParamsMaybe | 4 | regs |  | 0x3E4 | 2 | 2026-11-29 | improved |  | registers only: f0/f1 swap in dry branch |
| wrMainMenu | DrawChampionshipMenuCourseSelectFadeIn | 4 | struct | 4 | 0x434 | 2 | 2026-11-28 | improved | movie-white-low | PAD_STACK frame; white 8 bytes low |
| wrMainMenu | DrawTimeAttackCourseSelectFadeIn | 4 | struct | 4 | 0x458 | 2 | 2026-11-28 | improved | movie-white-low | PAD_STACK frame; white 8 bytes low |
| wrMainMenu | DrawMultiplayerCharSelectPickPanel | 4 | regs |  | 0x478 | 2 | 2026-11-29 | improved |  | registers only: labelX/labelY |
| wrMainMenu | DrawCharacterSelectTransitionToCustomize | 4 | struct | 4 | 0x49C | 2 | 2026-11-28 | improved |  | white+copy 8 low, CopyMovieFrame family |
| wrParticleTypes | DrawRainParticles | 20 | struct | 4 | 0x550 | 2 | 2026-11-28 | improved |  | registers only |
| wrMainMenu | DrawWeatherSelectorFadeIn | 36 | struct | 4 | 0x61C | 2 | 2026-11-29 | improved |  | extsh'd i copy |
| waveBG | WaveBGDrawVariantB | 107 | struct | 4 | 0xD60 | 2 | 2026-11-28 | improved |  | TODO in the source |
| wrRaceSfx | UpdateRaceSfx | 25 | struct | 5 | 0xCDC | 2 | 2026-11-29 | improved |  | rank loop lhau vs lha+addi, then regs; stack pads |
| wave | WaveGenInit | 131 | struct | 5 | 0x139C | 2 | 2026-11-29 | improved |  | registers, extsh. test |
| wrMainMenu | GetCourseMovieFilePath | 16 | struct | 6 | 0x1C4 | 2 | 2026-11-27 | improved |  | lwzx vs add+lwz only |
| wrBuoy | UpdateDeformableObjVertHeights | 93 | struct | 6 | 0x510 | 2 | 2026-11-29 | improved |  | PAD_STACK(8); regs, last loop pointer |
| wrMainMenu | PickWeatherVariantPerCourse | 24 | struct | 7 | 0x1FC | 2 | 2026-11-27 | improved |  | s32 variant; race extsh placement, frame |
| waveDraw | WavePatch_ApplyFoamAndSprayColorsMaybe_80023734 | 42 | struct | 7 | 0x2F8 | 2 | 2026-11-29 | improved |  | registers, start+1 copied into col |
| wrCourse | InitCourseNST | 9 | struct | 7 | 0xF98 | 2 | 2026-11-29 | improved |  | registers only, PAD_STACK(0x48) |
| wrMainMenu | RecordsCycleCourse | 25 | struct | 8 | 0xC4 | 2 | 2026-11-27 | improved |  | registers only; split-off blr merged |
| wrBuoy | CheckPlayerStuntRings | 19 | struct | 8 | 0x388 | 2 | 2026-11-28 | improved |  | registers only |
| wrStatus | UpdateWrongWayArrow | 18 | struct | 8 | 0x6C0 | 2 | 2026-11-29 | improved |  | wrap spellings, see TODO |
| waveBG | WaveBGInit | 8 | regs |  | 0x1088 | 2 | 2026-11-28 | improved |  | registers only (r24/r25) |
| wrReplay | InitReplayCameraShotsMaybe_800253d4 | 9 | regs |  | 0xAE4 | 2 | 2026-11-28 | improved |  | registers only |
| wrMemCard | VerifyAndRepairCardSaveFile | 46 | struct | 9 | 0xF3C | 2 | 2026-11-29 | improved |  | regs, extra copy, frame 8 big |
| wrMainMenu | DrawWeatherSelector | 41 | struct | 10 | 0x5C4 | 2 | 2026-11-29 | improved |  | extsh'd i copy |
| wrSound | LoadSoundVolumeTables | 11 | regs |  | 0xE8 | 2 | 2026-11-26 | improved |  | registers only (i/file r6/r7) |
| wrBuoy | DrawStaticBreakableGeometry | 11 | regs |  | 0x12C | 2 | 2026-11-26 | improved |  | registers in the second loop |
| wrBuoy | UpdateBuoys | 12 | struct | 11 | 0x28C | 2 | 2026-11-28 | improved |  | r1 offsets of the Vec locals only |
| wrCollision | CollideProbeWithBreakableSpheres | 11 | regs |  | 0x2D0 | 2 | 2026-11-29 | improved |  | registers only: pen not in sqrt's f3 |
| wrRider | UpdateRiderJointSpringsMaybe | 86 | struct | 11 | 0x6A4 | 2 | 2026-11-29 | improved |  | skeleton load order, sqrtf slot, float regs |
| wrMainMenu | DrawStuntModeCourseSelectWeatherFadeIn | 12 | regs |  | 0x150 | 2 | 2026-11-29 | improved | weather-fades | registers only (r6/r7 swap) |
| wrMainMenu | DrawStuntModeCourseSelectWeatherFadeOut | 12 | regs |  | 0x174 | 2 | 2026-11-29 | improved | weather-fades | registers only (r6/r7 swap) |
| wrStream | AdpDecodeStereo | 65 | struct | 12 | 0x178 | 2 | 2026-11-28 | improved |  | TODO in the source |
| wrjetski | ApplyForcesAndStepJetSkiPhysics | 18 | struct | 12 | 0x18FC | 2 | 2026-11-29 | improved |  | sqrtf slot offsets, fadds order, t reuse |
| waveDraw | InitWaterRadialGradientTex | 14 | regs |  | 0x440 | 2 | 2026-11-26 | improved | water-gradient | float regs (dist f11 vs f9) |
| wrMainMenu | CourseSelectMultiplayerUpdate | 35 | struct | 14 | 0x58C | 2 | 2026-11-28 | improved |  | buttons pointer; &GameKind not kept |
| wrMainMenu | DrawMultiplayerStuntModeCourseSelect | 32 | struct | 15 | 0x2A4 | 2 | 2026-11-28 | improved |  | TODO in the source |
| wrRiderAnim | PickFinishOrRetireAnimMaybe | 52 | struct | 15 | 0x698 | 2 | 2026-11-29 | improved |  | unrolled-loop constant placement, PAD_STACK(4) |
| wrAnim | SolveTwoBoneIkMaybe | 27 | struct | 16 | 0x2C0 | 2 | 2026-11-28 | improved |  | TODO in the source |
| wrCollision | CollideProbeWithCourseOutBuoys | 30 | struct | 16 | 0x2C0 | 2 | 2026-11-29 | improved |  | root not in the sum's register |
| wrGuiDrawText | DrawTextScaledCentered | 26 | struct | 16 | 0xB50 | 2 | 2026-11-29 | improved |  | registers and scheduling of the color bytes |
| editMesh | DrawQvGeomSubMeshes | 17 | regs |  | 0xFC | 2 | 2026-11-28 | improved |  | TODO in the source |
| wrjetskidraw | UpdateMenuJetSki | 68 | struct | 17 | 0x574 | 2 | 2026-11-29 | improved |  | bone loop i*0x30 setup, frame 8 big |
| wrRiderPlayer | RiderStuntAnimFrame | 17 | regs |  | 0x790 | 2 | 2026-11-29 | improved | rider-anim-last-frame | registers only (r6/r7 swap) |
| wrJetSkiCpu | GetCpuRubberBandSpeedFactor | 95 | struct | 18 | 0x3C0 | 2 | 2026-11-25 | improved |  | full/onRamp helper gives the mr; registers left |
| waveDraw | UpdateWaterRadialGradientTexIncremental | 21 | regs |  | 0x5B8 | 2 | 2026-11-26 | improved | water-gradient | float regs (dist f11 vs f9) |
| wrMainMenu | DrawFreeRoamCourseSelectFadeIn | 22 | struct | 22 | 0x284 | 2 | 2026-11-28 | improved |  | CopyMovieFrame: copy above white like the original |
| wave | UpdateWaveZones | 240 | struct | 25 | 0xA8C | 2 | 2026-11-29 | improved |  | fmr before period clamps, regs |
| wrGhost | UpdateGhostAnimal | 25 | regs |  | 0xE0C | 2 | 2026-11-29 | improved |  | GPRs only (address temps) |
| waveDraw | UpdateWaterTexGenMatrices | 36 | struct | 26 | 0x338 | 2 | 2026-11-29 | improved |  | scheduling of one inlined helper call |
| wrMainMenu | PickChampionshipWeatherForecast | 35 | struct | 28 | 0x178 | 2 | 2026-11-28 | improved |  | frame 0x18 short, saved regs |
| waveBG | WaveBGUpdateTitleScreen | 29 | regs |  | 0x754 | 2 | 2026-11-29 | improved |  | registers only, four corner stores |
| wrRaceLogic | InitRaceProgressAndScores | 145 | struct | 29 | 0xC18 | 2 | 2026-11-29 | improved |  | registers only, frame matches |
| wrAnimData | BuildPoseFromAnimWithArmIK | 227 | struct | 31 | 0xE44 | 2 | 2026-11-29 | improved |  | arm IK loads, jetSki copy, regs |
| wrEffects | UpdateJetSkiWakes | 184 | struct | 32 | 0xDE4 | 2 | 2026-11-29 | improved |  | induction variables, copies |
| wrRiderStuntPose | BuildStandingPose | 152 | struct | 33 | 0x86C | 2 | 2026-11-29 | improved |  | track register, chest scheduling |
| wrAnimUnk_80048B34 | ComputeRiderSegmentLengths | 35 | regs |  | 0x10D0 | 2 | 2026-11-29 | improved |  | registers only: r6/r7 swap |
| wrAnim | SolveArmElbowsMaybe | 47 | struct | 36 | 0x5AC | 2 | 2026-11-29 | improved |  | frame 0x18 short, float scheduling |
| wrRaceLogic | UpdatePlayerStuntModeProgress | 162 | struct | 38 | 0x152C | 2 | 2026-11-29 | improved |  | frame 8 short, s16 extsh argument |
| waveBG | WaveBG_DrawWaterMeshMaybe | 113 | struct | 39 | 0x458 | 2 | 2026-11-28 | improved |  | TODO in the source |
| wave | WavePatchInit | 110 | struct | 39 | 0x948 | 2 | 2026-11-29 | improved |  | frame 0x18 short |
| waveBG | WaveBGDrawVariantC | 89 | struct | 39 | 0xECC | 2 | 2026-11-28 | improved |  | TODO in the source |
| wrAnimData | CopyAnimFromARAMToSRAM | 106 | struct | 45 | 0x2D4 | 2 | 2026-11-29 | improved |  | 8x unrolled loop scheduling, saved regs |
| wrGroundTracks | UpdateJetSkiGroundTracks | 229 | struct | 45 | 0xB08 | 2 | 2026-11-29 | improved |  | address CSE, frame 0x10 big, regs |
| wave | WavePatch_AddOceanHeights | 144 | struct | 46 | 0x400 | 2 | 2026-11-29 | improved |  | frame 8 short, tint scheduling |
| wrAnimUnk_80048B34 | ComputeRiderRestOffsetsMaybe | 87 | struct | 47 | 0x36C | 2 | 2026-11-29 | improved |  | float colouring, shifts blocks 2 and 4 |
| waveBG | WaveBGUpdateRippleEmitters | 97 | struct | 47 | 0x754 | 2 | 2026-11-28 | improved |  | TODO in the source |
| waveBG | DrawScreenSpaceWaterOverlay | 80 | struct | 51 | 0x8FC | 2 | 2026-11-28 | improved | water-clip | TODO in the source |
| waveBG | DrawScreenSpaceWaterTint | 80 | struct | 51 | 0x96C | 2 | 2026-11-28 | improved | water-clip | TODO in the source |
| waveBG | DrawTexQuadOnWater | 150 | struct | 54 | 0x8F0 | 2 | 2026-11-28 | improved | water-clip | TODO in the source |
| mathUnk_80099F88 | BuildAxisAngleRotationMtx | 88 | struct | 56 | 0x1A8 | 2 | 2026-11-27 | improved |  | extra FPR saved |
| wrMain | main | 60 | struct | 56 | 0x600 | 2 | 2026-11-29 | improved |  | NextGameState reload after join |
| waveDraw | WavePatch_ComputeRefractionTexCoordsAndTangents | 88 | struct | 58 | 0x9DC | 2 | 2026-11-29 | improved |  | pre-loop scheduling and registers |
| waveBG | DrawRippledTileOverlay | 107 | struct | 59 | 0xBC0 | 2 | 2026-11-28 | improved | water-clip | TODO in the source |
| waveBG | WaveBGSimulateRippleGrid | 61 | regs |  | 0x7DC | 2 | 2026-11-28 | improved |  | TODO in the source |
| waveBG | DrawTintedWaterEffectPanel_80016de8 | 121 | struct | 66 | 0x758 | 2 | 2026-11-28 | improved | water-clip | TODO in the source |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeIn | 92 | struct | 66 | 0xA14 | 2 | 2026-11-29 | improved |  | spill order and scheduling |
| wave | GetWaveHeightAt_OverlappingZones | 207 | struct | 82 | 0x61C | 2 | 2026-11-29 | improved |  | frame 8 short, scheduling |
| wave | GetWaveHeightAt_SingleZone | 207 | struct | 82 | 0x6E4 | 2 | 2026-11-29 | improved |  | frame 8 short, scheduling |
| waveBG | WaveBGDrawVariantA | 247 | struct | 87 | 0x1244 | 2 | 2026-11-28 | improved |  | TODO in the source |
| wrFreeRoam | DrawFreeRoamMapMaybe | 88 | regs |  | 0x644 | 2 | 2026-11-29 | improved |  | registers only |
| wrMainMenu | DrawExhibitionCourseSelectFadeIn | 108 | struct | 96 | 0x2EC | 2 | 2026-11-28 | improved |  | CopyMovieFrame: copy above white like the original |
| waveDraw | WavePatch_ComputeWaterReflectionTexCoords | 172 | struct | 99 | 0x4EC | 2 | 2026-11-29 | improved |  | float regs, setup scheduling, clamp fmr copy |
| wrRiderPlayer | RiderUpdateNormal | 146 | struct | 100 | 0x15D8 | 2 | 2026-11-26 | improved |  | blend local like RiderUpdateNormalCpu |
| wrRaceLogic | UpdatePlayerRaceProgress | 477 | struct | 100 | 0x1700 | 2 | 2026-11-29 | improved |  | frame 0x48 short, registers |
| wrRiderStuntPose | BuildHandstandPose | 519 | struct | 116 | 0xFCC | 2 | 2026-11-29 | improved |  | registers, knee scheduling |
| wrWeather | UpdateWeatherByLapProgress | 118 | regs |  | 0xEC0 | 2 | 2026-11-29 | improved |  | registers only: p in r31 vs r25 |
| wrAudioVisualizer | AudioVisualizerDrawTexturedQuad | 192 | struct | 129 | 0x35C | 2 | 2026-11-28 | improved |  | TODO in the source |
| wrEffects | UpdateJetSkiSprayParticles | 262 | struct | 269 | 0x1D10 | 2 | 2026-11-29 | improved |  | registers, scheduling, spills |
| wrRiderPose | BuildRegularPose | 706 | struct | 411 | 0x319C | 2 | 2026-11-29 | improved |  | scheduling+regs; frame 0x38 short, Vec fillers |
| wave | UpdateJetSkiWake | 1826 | struct | 723 | 0x1254 | 2 | 2026-11-29 | improved |  | rlwimi vs slwi; or, registers |
| editMesh | DrawQvGeomSubMeshRangeSorted | 15 | struct | 1 | 0x110 | 2 | 2026-11-25 | stuck |  | registers only |
| wrMainMenu | CourseSelectCycleWeather | 2 | struct | 1 | 0x124 | 2 | 2026-11-25 | stuck |  | one extsh |
| waveDraw | AddEnvMapTevStage | 2 | struct | 1 | 0x128 | 2 | 2026-11-25 | stuck |  | TODO in the source |
| waveDraw | AddWaterClipTevStages | 25 | struct | 1 | 0x1D4 | 2 | 2026-11-25 | stuck |  | registers only; near-match needs invented locals |
| waveBG | WaveBGUpdateProgressiveScanPrompt | 4 | struct | 1 | 0x360 | 2 | 2026-11-25 | stuck |  | only a cast fixes the missing CSE |
| wrMainMenu | CharacterSelectUpdate | 1 | struct | 1 | 0xD2C | 2 | 2026-11-25 | stuck |  | one clrlwi before PlaySfx |
| wrAnimal | UpdateFishAnimal | 3 | struct | 1 | 0xDD8 | 2 | 2026-11-25 | stuck |  | registers only, abs via mr |
| wrAnim | UpdateAvgSpeedRingBuffer | 9 | struct | 2 | 0xA0 | 2 | 2026-11-25 | stuck |  | registers only |
| wrBuoy | CheckPlayerTurboRings | 3 | struct | 2 | 0x23C | 2 | 2026-11-25 | stuck |  | addi r0; mr for the ring pointer |
| wrCourseCull | IsCullCellInFrustum | 6 | struct | 2 | 0x274 | 2 | 2026-11-25 | stuck |  | fmr copies of minX/minZ |
| wrAmbientSfx | LoadCourseSrmData | 16 | struct | 2 | 0x2D4 | 2 | 2026-11-25 | stuck |  | registers only |
| wrAnimData | BuildFallenPose | 696 | struct | 2 | 0x2500 | 2 | 2026-11-26 | stuck |  | registers only, colouring order of skeleton |
| wrjetskidraw | FreePlayer1RiderModel | 3 | struct | 3 | 0xEC | 2 | 2026-11-26 | stuck |  | NULL copied from i's zero |
| binView | PrepareSceneObjectsMaybe | 3 | struct | 3 | 0x320 | 2 | 2026-11-26 | stuck |  | 0 copied from j |
| wrStatus | DrawTimeAttackRaceHUD | 3 | regs |  | 0x5DC | 2 | 2026-11-23 | stuck | buoy-miss-slide-reload | registers only: index reg of lbl_802E3794 |
| wrStatus | DrawChampionshipRaceHUD | 3 | regs |  | 0x6F0 | 2 | 2026-11-29 | stuck | buoy-miss-slide-reload | registers only: index reuses frames (CSE) |
| wrSetCourse | InitBuoys_800c0688 | 69 | struct | 3 | 0xA4C | 2 | 2026-11-29 | stuck |  | registers only; tries in TODO |
| wrMainMenu | CourseSelectCycleCourse | 30 | struct | 4 | 0x13C | 2 | 2026-11-26 | stuck |  | hoisted CourseInDifficulty load |
| wrMemCard | DrawMemCardMessageBox | 24 | struct | 4 | 0x1FC | 2 | 2026-11-26 | stuck |  | registers only |
| wrJetSkiCpu | CpuUpdateNodeLineDistancesAndDirections | 4 | struct | 4 | 0x238 | 2 | 2026-11-26 | stuck |  | addi/lwz order in segments 2, 3 |
| wrjetski | ReseedHullIfMisoriented | 4 | struct | 4 | 0x454 | 2 | 2026-11-26 | stuck |  | scheduling only |
| wrStatus | DrawCourseOutCountdownHUD | 4 | regs |  | 0x4AC | 2 | 2026-11-26 | stuck |  | registers only |
| wrStatus | DrawHeadIconGridHUD | 4 | regs |  | 0x56C | 2 | 2026-11-26 | stuck |  | registers only |
| wrAnimal | AnimalFollowBuoyPath | 4 | regs |  | 0x674 | 2 | 2026-11-26 | stuck |  | float regs only |
| wrCollision | InitWallCollisionGrid | 9 | struct | 5 | 0x34 | 2 | 2026-11-26 | stuck |  | scheduling only |
| wrSetCourse | AddCourseOutBuoys_ByDifficulty | 51 | struct | 5 | 0x150 | 2 | 2026-11-29 | stuck |  | def/buoy order, regs |
| wrBuoy | PrepareBuoys | 35 | struct | 5 | 0x22C | 2 | 2026-11-26 | stuck |  | registers + frame 8 short |
| binView | GetFrustumPlanes | 5 | regs |  | 0x37C | 2 | 2026-11-26 | stuck |  | float regs x vs forward.x |
| wrjetski | GetJetSkiStartMatrix | 5 | regs |  | 0x600 | 2 | 2026-11-26 | stuck |  | buoy index/base regs |
| wrBuoy | CommitDeformableObjVerts | 6 | regs |  | 0x7C | 2 | 2026-11-26 | stuck |  | counter/size regs swapped |
| wrSetCourse | InitJumpQv | 6 | regs |  | 0xD8 | 2 | 2026-11-26 | stuck |  | registers only |
| wrCollision | CollideHullWithStaticWalls | 6 | frame |  | 0x278 | 2 | 2026-11-26 | stuck |  | frame-only, 8 too big |
| wrCollision | PredictWallHitAhead | 6 | frame |  | 0x520 | 2 | 2026-11-29 | stuck |  | frame-only: inline sqrtf slots |
| binView | SetAnimatedMaterialTextures | 67 | struct | 6 | 0x5A0 | 2 | 2026-11-26 | stuck |  | registers, lhz vs lhzx for colorIdx |
| wrResult | NewRecordScreenInit | 7 | struct | 7 | 0x1B8 | 2 | 2026-11-26 | stuck |  | unrolled loop guard placement |
| wrRider | InitRiderJointLinks | 9 | struct | 7 | 0x1F8 | 2 | 2026-11-27 | stuck |  | scheduling of the loop counter setup |
| wrMainMenu | AudioSettingsUpdate | 11 | struct | 7 | 0xA84 | 2 | 2026-11-27 | stuck |  | frame 8 short, r30/r31 |
| binView | SetMaterialTevStages | 32 | struct | 7 | 0xE2C | 2 | 2026-11-27 | stuck |  | registers; li copy |
| waveDraw | SampleOverlayTexRGBAt | 27 | struct | 8 | 0x100 | 2 | 2026-11-27 | stuck |  | tx%4 vs ty%4 order, registers |
| wrMusic | OnMusicStreamStatusFetched | 14 | struct | 10 | 0x3C | 2 | 2026-11-27 | stuck |  | dead v<0 compare, see TODO |
| wrBuoy | InitDeformableObjects | 10 | regs |  | 0x360 | 2 | 2026-11-27 | stuck |  | registers only |
| wrResult | RaceResultsScreenInit | 26 | struct | 10 | 0x680 | 2 | 2026-11-27 | stuck |  | registers: r28 base for ChampionshipCareerPoints |
| wrjetskishadow | RenderP1JetSkiShadowTexture | 10 | regs |  | 0x794 | 2 | 2026-11-27 | stuck |  | registers only, last draw loop |
| wrRiderPose | ApplyRiderBobMaybe | 24 | struct | 11 | 0x1EC | 2 | 2026-11-27 | stuck |  | float regs/scheduling of the return |
| wrMainMenu | DrawFreeRoamCourseSelect | 16 | struct | 11 | 0x210 | 2 | 2026-11-27 | stuck |  | frame 0x30 short; inline lead in DrawExhibitionCourseSelect TODO |
| wrMusic | PlayMusicStream | 12 | regs |  | 0x190 | 2 | 2026-11-27 | stuck |  | registers only |
| wrMainMenu | InitCourseMenu | 12 | struct | 12 | 0x1A4 | 2 | 2026-11-27 | stuck |  | frame-only: 8 bytes below the GXColor arg copies |
| editMesh | GetSetupDLSizeForObject | 12 | regs |  | 0x254 | 2 | 2026-11-27 | stuck |  | registers only: obj ranks above locals |
| waveJetSkiShadow | DrawJetSkiShadow | 50 | struct | 12 | 0x84C | 2 | 2026-11-29 | stuck |  | sqrtf and conversion slots, regs |
| wrReplay | UpdateCameraShotsAndProjection | 12 | regs |  | 0xB18 | 2 | 2026-11-27 | stuck |  | registers only |
| wrMainMenu | DrawStuntModeCourseSelect | 32 | struct | 13 | 0x288 | 2 | 2026-11-27 | stuck |  | frame 0x38; inline lead in TODO |
| waveDraw | SampleOverlayTexAlphaAtCameras | 42 | struct | 14 | 0x110 | 2 | 2026-11-28 | stuck |  | frame 0x10 short, inline lead in TODO |
| wrhudmap | DrawMiniMap | 17 | regs |  | 0x6BC | 2 | 2026-11-23 | stuck |  | registers or scheduling only |
| wrCollision | SegmentsIntersect2D | 18 | regs |  | 0xB8 | 2 | 2026-11-28 | stuck |  | float registers only |
| image | LoadMenuSprite | 67 | struct | 18 | 0x2BC | 2 | 2026-11-28 | stuck |  | loop guard not folded in the original |
| wrWeather | DrawLightningBolt | 51 | struct | 19 | 0x428 | 2 | 2026-11-28 | stuck |  | MTXTrans args scheduled before corner stores in orig |
| wrCourseCull | IsLineOccludedByCullWalls | 20 | regs |  | 0xFC | 2 | 2026-11-28 | stuck |  | TODO in the source |
| wrCollision | InitStaticCollisionFromEnvFile | 21 | struct | 21 | 0x148 | 2 | 2026-11-23 | stuck |  | TODO in the source |
| wrJetSkiCpu | CpuComputeAimPoint | 24 | struct | 24 | 0x554 | 2 | 2026-11-29 | stuck |  | switch compare tree: case 5-20 body, see TODO |
| wrStatus | DrawChampionshipRaceEndClassificationHUD | 24 | regs |  | 0x688 | 2 | 2026-11-28 | stuck |  | registers only, i/x swap |
| wrAnimal | InitAnimalsFromMemInfo | 34 | struct | 25 | 0x17C | 2 | 2026-11-28 | stuck |  | TODO in the source |
| wrMainMenu | DrawCharacterSelect | 32 | struct | 30 | 0x4B4 | 2 | 2026-11-29 | stuck |  | frame-only |
| wrMainMenu | DrawChampionshipDayWeatherTable | 63 | struct | 39 | 0x960 | 2 | 2026-11-29 | stuck |  | spills |
| wrReplay | UpdateCameraMode13 | 183 | struct | 44 | 0x92C | 2 | 2026-11-29 | stuck |  | Bezier weight CSE, frame 8 big |
| wrMainMenu | DrawMultiplayerCustomColorSwatches | 88 | struct | 45 | 0x270 | 2 | 2026-11-29 | stuck |  | frame 8 short, arrays 0xc low |
| wrMemCard | CreateCardSaveFile | 51 | struct | 51 | 0x704 | 2 | 2026-11-29 | stuck |  | frame-only, 0x38 short |
| wrMainMenu | RecordsDrawTimeAttack | 55 | frame |  | 0xB90 | 2 | 2026-11-29 | stuck |  | frame 8 short |
| wrRaceLogic | UpdateRaceLogic | 489 | struct | 55 | 0x13C8 | 2 | 2026-11-29 | stuck |  | pool base r31, record addressing |
| wrMainMenu | RecordsDrawStuntScores | 61 | struct | 61 | 0x6E8 | 2 | 2026-11-29 | stuck |  | frame 0x28 short |
| wrAnimData | BuildHoldOnPose | 407 | struct | 65 | 0x2048 | 2 | 2026-11-29 | stuck |  | only fakematches found |
| waveBG | WaveBGUpdateLoadingScreen | 150 | struct | 67 | 0x72C | 2 | 2026-11-28 | stuck |  | TODO in the source |
| wrMainMenu | MainMenuSubmenuDraw | 81 | struct | 76 | 0x798 | 2 | 2026-11-29 | stuck |  | frame 0x10 short |
| wrjetskidraw | UpdateJetSkiLodsAndViewMatrices | 208 | struct | 125 | 0xA0C | 2 | 2026-11-29 | stuck |  | hidden in a stack slot, bone loop guard |
| wave | UpdateOceanRippleSim | 138 | regs |  | 0x80C | 2 | 2026-11-29 | stuck |  | registers only |
| wave | BuildWavePatchGrid | 382 | struct | 209 | 0xA20 | 2 | 2026-11-29 | stuck |  | -y < 0.95f negates y |
| wrReplay | LoadReplayCameraFiles | 754 | struct | 585 | 0xCB4 | 2 | 2026-11-29 | stuck |  | byte swap gives stwbrx |
| wrGhost | DrawAnimalModel | 1 | struct | 1 | 0x1F4 | 3 | 2026-11-29 | improved |  | 1 line: induction init slwi vs copy |
| wave | GetWakeHeightAt | 14 | struct | 2 | 0x208 | 3 | 2026-11-29 | improved |  | registers only |
| wrCourse | SpriteInit | 2 | struct | 2 | 0x4A0 | 3 | 2026-11-29 | improved |  | add; lwz vs lwzx |
| wrCourse | DrawSprites | 12 | struct | 2 | 0x98C | 3 | 2026-11-29 | improved |  | float regs, sqrtf slot |
| wrMainMenu | AudioSettingsDraw | 3 | frame |  | 0x1E4 | 3 | 2026-11-28 | improved |  | PAD_STACK(4); color copy 4 bytes off |
| wrStatus | DrawTurboHUD | 24 | struct | 3 | 0x374 | 3 | 2026-11-27 | improved | turbo-smoothing | meter mr, in-place fneg |
| wrCourse | DrawCourseGeometry | 3 | regs |  | 0x468 | 3 | 2026-11-29 | improved |  | registers only: add operand order |
| wrMainMenu | DrawMultiplayerCourseSelect | 4 | struct | 4 | 0x200 | 3 | 2026-11-28 | improved | movie-white-low | PAD_STACK frame; white 8 bytes low |
| wrMainMenu | DrawStuntModeCourseSelectFadeIn | 4 | struct | 4 | 0x2EC | 3 | 2026-11-28 | improved | movie-white-low | PAD_STACK frame; white 8 bytes low |
| wrNameEntry | PasswordEntryUpdate | 4 | struct | 4 | 0x564 | 3 | 2026-11-29 | improved |  | savedCleared slot 0xC vs 0x8, one lbz/sth order |
| wrWeather | SetWeather | 4 | struct | 4 | 0x5F8 | 3 | 2026-11-29 | improved |  | frame-only: GXColor copies 4 bytes low |
| wrRiderPose | ComputeRiderLeanPoseBlendMaybe | 6 | frame |  | 0x724 | 3 | 2026-11-29 | improved |  | frame-only: inline temps 16 low |
| wrAudioVisualizer | AudioVisualizerUpdateZoomWaveform | 51 | struct | 9 | 0x304 | 3 | 2026-11-29 | improved | blur-loops | nine-term sum order; PAD_STACK(8) |
| wrAudioVisualizer | AudioSettingsComputeSpeakerLevels | 10 | regs |  | 0x2AC | 3 | 2026-11-29 | improved |  | registers only: case 1 r3/r6 |
| wrMainMenu | DrawExhibitionCourseSelect | 11 | struct | 11 | 0x1F0 | 3 | 2026-11-28 | improved |  | CopyMovieFrame: copy above white like the original, frame-only |
| wrAudioVisualizer | AudioVisualizerDrawSpectrumBars | 44 | struct | 13 | 0x25C | 3 | 2026-11-29 | improved |  | texel offset fix, see TODO |
| wrAudioVisualizer | AudioVisualizerUpdateSpectrum | 77 | struct | 13 | 0x2B8 | 3 | 2026-11-29 | improved | blur-loops | nine-term sum order (texel offset fix) |
| wrTutorial | SetupTutorialMenuScreenSprites | 14 | regs |  | 0x7F8 | 3 | 2026-11-29 | improved |  | registers only, r4/r5 around the hide loop |
| wrWeather | DrawSunLensFlare | 15 | regs |  | 0x5A8 | 3 | 2026-11-29 | improved |  | registers only, first loop |
| wrMainMenu | DrawWeatherSelectorFadeOut | 55 | struct | 29 | 0x648 | 3 | 2026-11-29 | improved |  | see TODO |
| wrAudioVisualizer | FFTStereo | 96 | struct | 40 | 0x284 | 3 | 2026-11-29 | improved |  | frame 0x18 short, float regs reversed |
| wrStatus | UpdateStuntScoreNotifications | 67 | regs |  | 0x1B0 | 3 | 2026-11-29 | improved |  | registers only, structure exact |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeOut | 114 | struct | 67 | 0xA3C | 3 | 2026-11-29 | improved |  | see TODO |
| wrAudioVisualizer | AudioVisualizerDrawTexturedSpan | 105 | struct | 96 | 0x1F0 | 3 | 2026-11-29 | improved |  | texel offset fix, see TODO |
| wrRaceLogic | UpdatePassiveTurboRecharge | 1 | struct | 1 | 0x180 | 3 | 2026-11-29 | stuck |  | one extsh before AddTurboMeter |
| wrRaceLogic | AwardStuntTurboMaybe | 8 | struct | 1 | 0x7DC | 3 | 2026-11-29 | stuck |  | JETSKI_ANIM_LAST_FRAME makes it worse |
| waveDraw | SetupWaterSurfaceDraw | 37 | struct | 1 | 0x1B2C | 3 | 2026-11-29 | stuck |  | registers only: pool base/0x4330 regs swapped; frame pads |
| wrStatus | DrawMultiplayerHUDs | 2 | struct | 2 | 0x3F4 | 3 | 2026-11-29 | stuck |  | frame only |
| wrParticleTypes | DrawSnowParticles | 2 | regs |  | 0x410 | 3 | 2026-11-28 | stuck |  | registers only (mullw operands) |
| wrBuoy | BuildProgressGates | 3 | struct | 3 | 0x23C | 3 | 2026-11-29 | stuck |  | addi folded into stfsu |
| wrMemCard | DrawSaveSlotPanel | 13 | struct | 3 | 0x364 | 3 | 2026-11-29 | stuck |  | x vs slot*4 registers, x += 0x1B folded |
| wrAnimal | RegisterAnimalPrisms | 4 | regs |  | 0x164 | 3 | 2026-11-29 | stuck |  | registers only; defs local no help |
| wave | WaveLinearizeTexData | 327 | struct | 4 | 0x4B4 | 3 | 2026-11-29 | stuck |  | registers only, i in r23 |
| wrResult | DrawChampionshipResultsVariant | 25 | struct | 4 | 0x524 | 3 | 2026-11-29 | stuck |  | preheader mulli: index was a copy of the counter |
| wrParticleTypes | MoveTumblingParticles | 5 | regs |  | 0x1B4 | 3 | 2026-11-28 | stuck |  | r0/r5 swap only |
| wrRiderStuntPose | BendLegForLeanMaybe | 5 | regs |  | 0x2A0 | 3 | 2026-11-29 | stuck |  | f28/f31 swap only |
| wrGuiDrawText | DrawTextCenteredX | 11 | struct | 5 | 0x7F4 | 3 | 2026-11-29 | stuck |  | registers and scheduling of the color bytes |
| wrjetskidraw | ParseJsrtplusHeader | 6 | regs |  | 0x74 | 3 | 2026-11-29 | stuck |  | registers only |
| wrRider | SolveHandlebarPoleJointsMaybe | 72 | struct | 7 | 0x534 | 3 | 2026-11-29 | stuck |  | float registers only (orig saves f27) |
| wrStatus | UpdateCourseOutCountdown | 27 | struct | 8 | 0x2B8 | 3 | 2026-11-29 | stuck |  | TODO in the source |
| wrAnim | ConstrainPoseSegmentLengthMaybe | 79 | struct | 10 | 0x2A8 | 3 | 2026-11-29 | stuck |  | bone pointer locals 79 to 73, not kept |
| wrEffects | UpdateJetSkiNozzleJet | 136 | struct | 10 | 0x8A0 | 3 | 2026-11-29 | stuck |  | float registers rotated, extra fmr |
| wrResult | DrawChampionshipResultsScreen | 11 | regs |  | 0x530 | 3 | 2026-11-29 | stuck |  | registers only: color/rank r18/r19 |
| wrRaceSfx | EvalSfxCurve | 13 | regs |  | 0x150 | 3 | 2026-11-29 | stuck |  | registers or scheduling only |
| wrBuoy | PrepareBreakables | 30 | struct | 13 | 0x388 | 3 | 2026-11-29 | stuck |  | shared-locals idea didn't help |
| wave | WaveZone_SampleSimHeight | 25 | struct | 14 | 0x1C0 | 3 | 2026-11-29 | stuck |  | frac mask placement |
| wrjetskidraw | UpdateDolphinModeAnim | 14 | regs |  | 0x3D8 | 3 | 2026-11-29 | stuck |  | registers only, dolphin/i swapped |
| wrjetskidraw | DrawJetSkiCloseCam | 18 | regs |  | 0x734 | 3 | 2026-11-29 | stuck |  | registers only, objects 2-4 loop |
| wrParticleTypes | DrawTumblingParticles | 49 | struct | 19 | 0x348 | 3 | 2026-11-28 | stuck |  | TODO in the source |
| wrAudioVisualizer | AudioVisualizerDrawLine | 90 | struct | 25 | 0x1B8 | 3 | 2026-11-29 | stuck |  | structure differs; 87 to 90 from texel offset fix |
| wrAudioVisualizer | AudioVisualizerUpdateBlurWaveform | 80 | struct | 9 | 0x2B8 | 4 | 2026-11-29 | improved | blur-loops | nine-term sum order (texel offset fix) |
