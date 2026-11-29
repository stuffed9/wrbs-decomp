# Decompilation queue

The nonmatching game functions, with how often each was attempted, so that a session doesn't start on the same hard functions as the last one.
It is written by `tools/decomp_queue.py` (see its docstring and the `decomp-queue` skill): don't edit the table by hand, use `record`.
`wrong` is the count of wrong asm lines with symbol names masked, `kind` and `left` are those of `tools/near_misses.py` (`left`: for `struct`, the lines still wrong with registers and `r1` offsets masked).
`status`: `open` (not tried, or worth another try), `improved` (the last attempt lowered the count), `stuck` (no new idea left), `data-blocked` (only data differs, such as pool offsets or labels, until the unit's data is split).
The reasons a function doesn't match go in the `TODO` above it in the source, not in `note`.

151 functions: 2 open, 62 improved, 87 stuck, 0 data-blocked.

| unit | function | wrong | kind | left | size | attempts | last | status | group | note |
|---|---|---|---|---|---|---|---|---|---|---|
| waveBG | WaveBGSimulateRippleGrid | 61 | regs |  | 0x7DC | 2 | 2026-11-28 | improved |  | TODO in the source |
| wave | UpdateJetSkiWake | 1826 | struct | 723 | 0x1254 | 2 | 2026-11-29 | improved |  | rlwimi vs slwi; or, registers |
| waveBG | WaveBGUpdateProgressiveScanPrompt | 4 | struct | 1 | 0x360 | 2 | 2026-11-25 | stuck |  | only a cast fixes the missing CSE |
| wrMainMenu | CharacterSelectUpdate | 1 | struct | 1 | 0xD2C | 2 | 2026-11-25 | stuck |  | one clrlwi before PlaySfx |
| wrMainMenu | CourseSelectCycleCourse | 30 | struct | 4 | 0x13C | 2 | 2026-11-26 | stuck |  | hoisted CourseInDifficulty load |
| wrMainMenu | AudioSettingsUpdate | 11 | struct | 7 | 0xA84 | 2 | 2026-11-27 | stuck |  | frame 8 short, r30/r31 |
| binView | SetMaterialTevStages | 32 | struct | 7 | 0xE2C | 2 | 2026-11-27 | stuck |  | registers; li copy |
| waveDraw | SampleOverlayTexRGBAt | 27 | struct | 8 | 0x100 | 2 | 2026-11-27 | stuck |  | tx%4 vs ty%4 order, registers |
| wrMainMenu | InitCourseMenu | 12 | struct | 12 | 0x1A4 | 2 | 2026-11-27 | stuck |  | frame-only: 8 bytes below the GXColor arg copies |
| waveDraw | SampleOverlayTexAlphaAtCameras | 42 | struct | 14 | 0x110 | 2 | 2026-11-28 | stuck |  | frame 0x10 short, inline lead in TODO |
| wrCollision | InitTerrainCollisionGrid | 16 | struct | 16 | 0x50 | 2 | 2026-11-29 | stuck |  | header sum in r3, add forced last |
| wrCollision | InitStaticCollisionFromEnvFile | 21 | struct | 21 | 0x148 | 2 | 2026-11-23 | stuck |  | TODO in the source |
| wrStatus | DrawChampionshipRaceEndClassificationHUD | 24 | regs |  | 0x688 | 2 | 2026-11-28 | stuck |  | registers only, i/x swap |
| wrMainMenu | DrawMultiplayerCustomColorSwatches | 88 | struct | 45 | 0x270 | 2 | 2026-11-29 | stuck |  | frame 8 short, arrays 0xc low |
| wrMainMenu | RecordsDrawTimeAttack | 55 | frame |  | 0xB90 | 2 | 2026-11-29 | stuck |  | frame 8 short |
| wrMainMenu | RecordsDrawStuntScores | 61 | struct | 61 | 0x6E8 | 2 | 2026-11-29 | stuck |  | frame 0x28 short |
| waveBG | WaveBGUpdateLoadingScreen | 150 | struct | 67 | 0x72C | 2 | 2026-11-28 | stuck |  | TODO in the source |
| wrMainMenu | MainMenuSubmenuDraw | 81 | struct | 76 | 0x798 | 2 | 2026-11-29 | stuck |  | frame 0x10 short |
| wave | UpdateOceanRippleSim | 138 | regs |  | 0x80C | 2 | 2026-11-29 | stuck |  | registers only |
| wave | BuildWavePatchGrid | 382 | struct | 209 | 0xA20 | 2 | 2026-11-29 | stuck |  | -y < 0.95f negates y |
| wrReplay | LoadReplayCameraFiles | 754 | struct | 585 | 0xCB4 | 2 | 2026-11-29 | stuck |  | byte swap gives stwbrx |
| waveBG | WaveBGUpdateTitleScreen | 43 | struct | 4 | 0x754 | 3 | 2026-11-29 | open |  | pulse step reload (plain += for the assignment in the if), row0/row1 regs |
| wave | GetWakeHeightAt | 14 | struct | 2 | 0x208 | 3 | 2026-11-29 | improved |  | registers only |
| wrAmbientSfx | LoadCourseSrmData | 13 | struct | 2 | 0x2D4 | 3 | 2026-11-30 | improved |  | r4/r5 swap + one tie |
| wave | WavePatch_SetJetSkiWakeHeights | 48 | struct | 2 | 0x348 | 3 | 2026-11-29 | improved |  | registers only: hoisted index adds order |
| wrAudioVisualizer | AudioVisualizerDrawTexturedQuad | 22 | struct | 2 | 0x35C | 3 | 2026-11-30 | improved |  | regs only |
| wrMainMenu | DrawWeatherSelectorFadeIn | 30 | struct | 2 | 0x61C | 3 | 2026-11-29 | improved |  | extsh in MenuPulseColor blue, then regs |
| waveJetSkiShadow | DrawJetSkiShadow | 2 | frame |  | 0x84C | 3 | 2026-11-30 | improved |  | only sqrtf slot left |
| wrMainMenu | DrawChampionshipDayWeatherTable | 5 | struct | 2 | 0x960 | 3 | 2026-11-30 | improved |  | lis scheduling 2nd loop |
| wrMainMenu | AudioSettingsDraw | 3 | frame |  | 0x1E4 | 3 | 2026-11-28 | improved |  | PAD_STACK(4); color copy 4 bytes off |
| wrWeather | SetWeather | 4 | struct | 4 | 0x5F8 | 3 | 2026-11-29 | improved |  | frame-only: GXColor copies 4 bytes low |
| wrCollision | CollideProbeWithBuoys | 4 | regs |  | 0x9BC | 3 | 2026-11-29 | improved |  | registers only: TrackBuoyArray/NumBuoys r5/r7 |
| wave | UpdateWaveZones | 163 | struct | 4 | 0xA8C | 3 | 2026-11-30 | improved |  | regs + preheader scheduling |
| wave | WavePatch_AddOceanHeights | 131 | struct | 6 | 0x400 | 3 | 2026-11-30 | improved |  | see TODO |
| binView | SetAnimatedMaterialTextures | 17 | struct | 6 | 0x5A0 | 3 | 2026-11-30 | improved |  | see TODO |
| wave | WaveGenInit | 104 | struct | 6 | 0x139C | 3 | 2026-11-29 | improved |  | registers, one extsh., two float consts swapped |
| wrMainMenu | PickWeatherVariantPerCourse | 51 | struct | 7 | 0x1FC | 3 | 2026-11-29 | improved |  | s16 variant (count up, structure right); race extsh before memset, frame |
| wrMainMenu | DrawWeatherSelector | 25 | struct | 8 | 0x5C4 | 3 | 2026-11-29 | improved |  | extsh in MenuPulseColor blue, then regs |
| wrStatus | UpdateWrongWayArrow | 15 | struct | 8 | 0x6C0 | 3 | 2026-11-29 | improved |  | wrap shapes fixed; float regs in plane test |
| waveBG | WaveBGDrawVariantC | 22 | struct | 10 | 0xECC | 3 | 2026-11-30 | improved |  | see TODO |
| wrMainMenu | DrawExhibitionCourseSelect | 11 | struct | 11 | 0x1F0 | 3 | 2026-11-28 | improved |  | CopyMovieFrame: copy above white like the original, frame-only |
| wrMainMenu | DrawFreeRoamCourseSelect | 11 | struct | 11 | 0x210 | 3 | 2026-11-30 | improved |  | frame only |
| wrMainMenu | PickChampionshipWeatherForecast | 20 | struct | 12 | 0x178 | 3 | 2026-11-30 | improved |  | 2 extra saved regs r30/r31 |
| wrAudioVisualizer | AudioVisualizerDrawSpectrumBars | 44 | struct | 13 | 0x25C | 3 | 2026-11-29 | improved |  | texel offset fix, see TODO |
| wrMainMenu | DrawStuntModeCourseSelect | 13 | struct | 13 | 0x288 | 3 | 2026-11-30 | improved |  | frame only |
| waveBG | WaveBG_DrawWaterMeshMaybe | 14 | regs |  | 0x458 | 3 | 2026-11-29 | improved |  | registers only: hoisted float consts f28/f29 swap, clamp temp |
| wrMainMenu | DrawMultiplayerStuntModeCourseSelect | 15 | struct | 15 | 0x2A4 | 3 | 2026-11-30 | improved |  | frame only, 0x28 dead bytes below white |
| wrWeather | DrawSunLensFlare | 15 | regs |  | 0x5A8 | 3 | 2026-11-29 | improved |  | registers only, first loop |
| wrRaceLogic | InitRaceProgressAndScores | 137 | struct | 15 | 0xC18 | 3 | 2026-11-30 | improved |  | SetTurboMeter(int) fix raised count 122->137; see TODO |
| wrRaceLogic | UpdatePlayerStuntModeProgress | 120 | struct | 19 | 0x152C | 3 | 2026-11-30 | improved |  | see TODO |
| wrRaceLogic | UpdateRaceLogic | 266 | struct | 27 | 0x13C8 | 3 | 2026-11-30 | improved |  | see TODO |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeIn | 42 | struct | 28 | 0xA14 | 3 | 2026-11-30 | improved |  | first loop setup scheduling |
| wrMainMenu | DrawCharacterSelect | 32 | struct | 30 | 0x4B4 | 3 | 2026-11-29 | improved |  | uses CopyMovieFrame now; frame 0x10 short |
| wrAudioVisualizer | FFTStereo | 96 | struct | 40 | 0x284 | 3 | 2026-11-29 | improved |  | frame 0x18 short, float regs reversed |
| wrGroundTracks | UpdateJetSkiGroundTracks | 192 | struct | 45 | 0xB08 | 3 | 2026-11-30 | improved |  | see TODO |
| waveBG | DrawScreenSpaceWaterOverlay | 74 | struct | 46 | 0x8FC | 3 | 2026-11-30 | improved | water-clip | scheduling + kept 255 copy |
| waveBG | DrawScreenSpaceWaterTint | 74 | struct | 46 | 0x96C | 3 | 2026-11-30 | improved | water-clip | scheduling + kept 255 copy |
| wrRaceLogic | UpdatePlayerRaceProgress | 428 | struct | 48 | 0x1700 | 3 | 2026-11-30 | improved |  | frame 0x48 short, regs |
| waveBG | DrawTexQuadOnWater | 143 | struct | 51 | 0x8F0 | 3 | 2026-11-30 | improved | water-clip | see TODO |
| waveBG | DrawRippledTileOverlay | 101 | struct | 54 | 0xBC0 | 3 | 2026-11-30 | improved | water-clip | see TODO |
| waveBG | DrawTintedWaterEffectPanel_80016de8 | 115 | struct | 61 | 0x758 | 3 | 2026-11-30 | improved | water-clip | see TODO |
| wrAnimData | BuildHoldOnPose | 402 | struct | 62 | 0x2048 | 3 | 2026-11-30 | improved |  | see TODO |
| wrCollision | CollideProbeWithCourseOutBuoys | 66 | regs |  | 0x2C0 | 3 | 2026-11-30 | improved |  | registers only; structure fixed (16 masked to 0), count 30 to 66 |
| wrStatus | UpdateStuntScoreNotifications | 67 | regs |  | 0x1B0 | 3 | 2026-11-29 | improved |  | registers only, structure exact |
| waveBG | WaveBGDrawVariantA | 241 | struct | 69 | 0x1244 | 3 | 2026-11-29 | improved |  | wobble written out like VariantB; TODO in the source |
| wave | WavePatchInit | 81 | regs |  | 0x948 | 3 | 2026-11-30 | improved |  | saved-register order |
| wrAudioVisualizer | AudioVisualizerDrawTexturedSpan | 105 | struct | 96 | 0x1F0 | 3 | 2026-11-29 | improved |  | texel offset fix, see TODO |
| waveDraw | WavePatch_ComputeWaterReflectionTexCoords | 172 | struct | 99 | 0x4EC | 3 | 2026-11-30 | improved |  | operand orders fixed; setup schedule, float regs, clamp fmr |
| wrjetskidraw | UpdateJetSkiLodsAndViewMatrices | 194 | struct | 116 | 0xA0C | 3 | 2026-11-30 | improved |  | hidden in stack slot, 12-byte gap, bone loop |
| wave | WavePatch_ComputeNormals | 65 | struct | 1 | 0x18C | 3 | 2026-11-29 | stuck |  | registers only: one unmerged copy of start into col |
| waveDraw | AddWaterClipTevStages | 25 | struct | 1 | 0x1D4 | 3 | 2026-11-30 | stuck |  | regs only stage r30/r31 |
| wrRaceLogic | AwardStuntTurboMaybe | 8 | struct | 1 | 0x7DC | 3 | 2026-11-29 | stuck |  | JETSKI_ANIM_LAST_FRAME makes it worse |
| waveBG | WaveBG_AddRippleFromTexture | 43 | struct | 2 | 0x210 | 3 | 2026-11-29 | stuck |  | registers only: saved regs claimed in another order |
| wrCourseCull | IsCullCellInFrustum | 6 | struct | 2 | 0x274 | 3 | 2026-11-30 | stuck |  | minX/minZ exprprop into maxX/maxZ |
| binView | loadBinScene | 18 | struct | 2 | 0x2A0 | 3 | 2026-11-29 | stuck |  | registers only: size/string base regs swapped |
| wrStatus | DrawMultiplayerHUDs | 2 | struct | 2 | 0x3F4 | 3 | 2026-11-29 | stuck |  | frame only |
| wrAnimData | BuildFallenPose | 696 | struct | 2 | 0x2500 | 3 | 2026-11-30 | stuck |  | regs only; skeleton exprprop |
| wrBuoy | BuildProgressGates | 3 | struct | 3 | 0x23C | 3 | 2026-11-29 | stuck |  | addi folded into stfsu |
| wrStatus | DrawTimeAttackRaceHUD | 3 | regs |  | 0x5DC | 3 | 2026-11-29 | stuck | buoy-miss-slide-reload | registers only: index reg of lbl_802E3794 |
| wrStatus | DrawChampionshipRaceHUD | 3 | regs |  | 0x6F0 | 3 | 2026-11-30 | stuck | buoy-miss-slide-reload | IR reuses frames load |
| wrAnimal | RegisterAnimalPrisms | 4 | regs |  | 0x164 | 3 | 2026-11-29 | stuck |  | registers only; defs local no help |
| wrMemCard | DrawMemCardMessageBox | 24 | struct | 4 | 0x1FC | 3 | 2026-11-30 | stuck |  | regs only, scheduler tie |
| wrMainMenu | DrawMultiplayerCharSelectPickPanel | 4 | regs |  | 0x478 | 3 | 2026-11-29 | stuck |  | registers only: labelX/labelY r0/r4 |
| wrStatus | DrawCourseOutCountdownHUD | 4 | regs |  | 0x4AC | 3 | 2026-11-30 | stuck |  | y offset load order |
| wave | WaveLinearizeTexData | 327 | struct | 4 | 0x4B4 | 3 | 2026-11-29 | stuck |  | registers only, i in r23 |
| wrCollision | InitWallCollisionGrid | 9 | struct | 5 | 0x34 | 3 | 2026-11-30 | stuck |  | header load propagated |
| wrjetskidraw | ParseJsrtplusHeader | 6 | regs |  | 0x74 | 3 | 2026-11-29 | stuck |  | registers only |
| wrMainMenu | GetCourseMovieFilePath | 16 | struct | 6 | 0x1C4 | 3 | 2026-11-29 | stuck |  | lwzx vs add+lwz only |
| wave | WavePatch_ApplyWaveZones | 17 | struct | 7 | 0x36C | 3 | 2026-11-29 | stuck |  | plain added = h converts twice (17); nested assign is a fakematch |
| wrMainMenu | RecordsCycleCourse | 25 | struct | 8 | 0xC4 | 3 | 2026-11-29 | stuck |  | registers; whatif: original keeps start's extsh copy |
| wrStatus | UpdateCourseOutCountdown | 27 | struct | 8 | 0x2B8 | 3 | 2026-11-29 | stuck |  | TODO in the source |
| wrReplay | InitReplayCameraShotsMaybe_800253d4 | 9 | regs |  | 0xAE4 | 3 | 2026-11-29 | stuck |  | registers; whatif: one sched pick (sched#71) |
| wrAnim | ConstrainPoseSegmentLengthMaybe | 79 | struct | 10 | 0x2A8 | 3 | 2026-11-29 | stuck |  | bone pointer locals 79 to 73, not kept |
| wrBuoy | InitDeformableObjects | 10 | regs |  | 0x360 | 3 | 2026-11-29 | stuck |  | declaration orders all score the same, see TODO |
| wrResult | RaceResultsScreenInit | 26 | struct | 10 | 0x680 | 3 | 2026-11-30 | stuck |  | IR CSE of &CCP[..] |
| wrjetskishadow | RenderP1JetSkiShadowTexture | 10 | regs |  | 0x794 | 3 | 2026-11-30 | stuck |  | regs only, r28-r30 rotation |
| wrSound | LoadSoundVolumeTables | 11 | regs |  | 0xE8 | 3 | 2026-11-29 | stuck |  | registers only (i/file r6/r7) |
| wrReplay | UpdateCameraShotsAndProjection | 12 | regs |  | 0xB18 | 3 | 2026-11-30 | stuck |  | IR CSE of window index |
| wave | WaveZone_SampleSimHeight | 25 | struct | 14 | 0x1C0 | 3 | 2026-11-29 | stuck |  | frac mask placement |
| wrjetskidraw | UpdateMenuJetSki | 68 | struct | 17 | 0x574 | 3 | 2026-11-30 | stuck |  | bone loop strength reduction; frame 8 big |
| wrCamera | UpdateCameraInputAndTargets | 33 | struct | 17 | 0x650 | 3 | 2026-11-30 | stuck |  | lfsu/CSE of &CamYFollowCurves |
| image | LoadMenuSprite | 67 | struct | 18 | 0x2BC | 3 | 2026-11-30 | stuck |  | loop guard i folded to 0 |
| wrjetskidraw | DrawJetSkiCloseCam | 18 | regs |  | 0x734 | 3 | 2026-11-29 | stuck |  | registers only, objects 2-4 loop |
| wrCourseCull | IsLineOccludedByCullWalls | 20 | regs |  | 0xFC | 3 | 2026-11-30 | stuck |  | float regs only |
| wrJetSkiCpu | CpuComputeAimPoint | 24 | struct | 24 | 0x554 | 3 | 2026-11-30 | stuck |  | switch compare tree + 16-byte slot shift |
| wrAudioVisualizer | AudioVisualizerDrawLine | 90 | struct | 25 | 0x1B8 | 3 | 2026-11-29 | stuck |  | structure differs; 87 to 90 from texel offset fix |
| waveDraw | UpdateWaterTexGenMatrices | 36 | struct | 26 | 0x338 | 3 | 2026-11-29 | stuck |  | scheduling of the WavePatch block (inline arg temps) |
| wrAnim | SolveKneesMaybe | 47 | struct | 36 | 0x5AC | 3 | 2026-11-29 | stuck |  | frame 0x18 short, float registers; VecMag inline lead in TODO |
| wrReplay | UpdateCameraMode13 | 183 | struct | 44 | 0x92C | 3 | 2026-11-30 | stuck |  | Bezier weight CSE, frame 8 big |
| wrAnimUnk_80048B34 | ComputeRiderRestOffsetsMaybe | 87 | struct | 47 | 0x36C | 3 | 2026-11-30 | stuck |  | scheduling before colouring blocks 2,4 |
| wrMain | main | 60 | struct | 56 | 0x600 | 3 | 2026-11-30 | stuck |  | NextGameState CSE across if/else |
| waveDraw | WavePatch_ComputeRefractionTexCoordsAndTangents | 88 | struct | 58 | 0x9DC | 3 | 2026-11-30 | stuck |  | setup scheduling only |
| wrRiderPose | BuildRegularPose | 699 | struct | 403 | 0x319C | 3 | 2026-11-30 | stuck |  | frame 0x20 short; scheduling |
| wrMainMenu | CourseSelectMultiplayerUpdate | 35 | struct | 14 | 0x58C | 4 | 2026-11-30 | open |  | buttons exprprop lead in TODO |
| wrRiderStuntPose | LeanRiderPoseBySlipMaybe | 68 | struct | 2 | 0xBA4 | 4 | 2026-11-30 | improved |  | regs only |
| wrCollision | CheckCollisionWithBreakables | 29 | struct | 3 | 0xC2C | 4 | 2026-11-29 | improved |  | 3 lines regs masked: side/across fmr, kind 4 regs, extsh |
| waveDraw | WavePatch_ApplyFoamAndSprayColorsMaybe_80023734 | 38 | struct | 5 | 0x2F8 | 4 | 2026-11-30 | improved |  | see TODO |
| wrAnim | PinLeftFootToPoseAtLowSpeedMaybe | 6 | regs |  | 0x114 | 4 | 2026-11-30 | improved |  | regs only x/y f7/f8 |
| wrSetCourse | InitBuoys_800c0688 | 8 | regs |  | 0xA4C | 4 | 2026-11-30 | improved |  | regs only f5/f7 |
| wrCourse | DrawSprites | 10 | regs |  | 0x98C | 4 | 2026-11-29 | improved |  | registers only: float regs of the distance scale |
| wrMainMenu | DrawWeatherSelectorFadeOut | 49 | struct | 27 | 0x648 | 4 | 2026-11-29 | improved |  | extsh in MenuPulseColor blue, then regs |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeOut | 42 | struct | 28 | 0xA3C | 4 | 2026-11-30 | improved |  | see TODO |
| wrStream | AdpDecodeStereo | 38 | regs |  | 0x178 | 4 | 2026-11-30 | improved |  | regs only |
| wave | GetWaveHeightAt_OverlappingZones | 163 | struct | 41 | 0x61C | 4 | 2026-11-30 | improved |  | see TODO |
| wave | GetWaveHeightAt_SingleZone | 162 | struct | 43 | 0x6E4 | 4 | 2026-11-30 | improved |  | see TODO |
| wrEffects | UpdateJetSkiSprayParticles | 257 | struct | 250 | 0x1D10 | 4 | 2026-11-30 | improved |  | see TODO |
| wrCollision | CollideProbeWithBreakableSpheres | 12 | struct | 1 | 0x2D0 | 4 | 2026-11-29 | stuck |  | float regs: push fmr; nested assignment rejected |
| wrSpatialSound | UpdateSoundSpatialization | 16 | struct | 2 | 0x354 | 4 | 2026-11-30 | stuck |  | regs only pan/inst |
| wrTutorial | ShowTutorialControlHints | 13 | struct | 3 | 0xFC | 4 | 2026-11-30 | stuck |  | see TODO |
| wrSound | InitSound | 24 | struct | 4 | 0x1DC | 4 | 2026-11-30 | stuck |  | VN copy of SOUND_ARAM_BASE |
| wrResult | DrawChampionshipResultsVariant | 25 | struct | 4 | 0x524 | 4 | 2026-11-30 | stuck |  | JetSkis SR start value mulli |
| wrjetski | ResetJetSki | 4 | struct | 4 | 0x730 | 4 | 2026-11-30 | stuck |  | scheduling, rescheduled after colouring |
| wrCourse | InitCourseNST | 4 | struct | 4 | 0xF98 | 4 | 2026-11-30 | stuck |  | spilled-k reload reg, k-loop end scheduling |
| wrSetCourse | AddCourseOutBuoys_ByDifficulty | 51 | struct | 5 | 0x150 | 4 | 2026-11-30 | stuck |  | see TODO |
| wrParticleTypes | MoveTumblingParticles | 5 | regs |  | 0x1B4 | 4 | 2026-11-29 | stuck |  | r0/r5 swap only |
| wrRiderStuntPose | BendLegForLeanMaybe | 5 | regs |  | 0x2A0 | 4 | 2026-11-29 | stuck |  | registers only: dx/e.x swap |
| wrBuoy | UpdateDeformableObjVertHeights | 14 | struct | 6 | 0x510 | 4 | 2026-11-30 | stuck |  | j=0 folded into update ptr; reg swap |
| wrRider | SolveHandlebarPoleJointsMaybe | 72 | struct | 7 | 0x534 | 4 | 2026-11-30 | stuck |  | float regs, steering column CSE temps |
| wrAudioVisualizer | AudioSettingsComputeSpeakerLevels | 10 | regs |  | 0x2AC | 4 | 2026-11-30 | stuck |  | case 1 r3/r6 |
| wrhudmap | DrawMiniMap | 17 | regs |  | 0x6BC | 4 | 2026-11-30 | stuck |  | float regs, two scheduler ties |
| wrRiderStuntPose | BuildStandingPose | 152 | struct | 33 | 0x86C | 4 | 2026-11-30 | stuck |  | see TODO |
| wrRiderStuntPose | BuildHandstandPose | 509 | struct | 106 | 0xFCC | 4 | 2026-11-30 | stuck |  | see TODO |
| wrEffects | UpdateJetSkiNozzleJet | 128 | struct | 6 | 0x8A0 | 5 | 2026-11-30 | improved |  | see TODO |
| wrSndArchive | LoadSndFileAsync | 2 | regs |  | 0x134 | 5 | 2026-11-30 | stuck |  | prologue copy of name |
| wrjetski | ReseedHullIfMisoriented | 4 | struct | 4 | 0x454 | 5 | 2026-11-30 | stuck |  | 2 loads a slot off, first pass |
| wrjetski | GetJetSkiStartMatrix | 5 | regs |  | 0x600 | 5 | 2026-11-30 | stuck |  | index/base swapped volatile regs |
| wrMemCard | VerifyAndRepairCardSaveFile | 46 | struct | 9 | 0xF3C | 5 | 2026-11-30 | stuck |  | registers, extra copy; frame: unrolled loop's i slot |
| wrParticleTypes | DrawTumblingParticles | 26 | struct | 11 | 0x348 | 5 | 2026-11-30 | stuck |  | preheader cloned mulli |
| wrRaceSfx | EvalSfxCurve | 13 | regs |  | 0x150 | 5 | 2026-11-30 | stuck |  | see TODO |
| wrTutorial | SetupTutorialMenuScreenSprites | 14 | regs |  | 0x7F8 | 5 | 2026-11-30 | stuck |  | see TODO |
| wrStatus | DrawTurboHUD | 17 | regs |  | 0x374 | 5 | 2026-11-29 | stuck | turbo-smoothing | StepToward inline; registers only: player r28 vs r29 |
