# Decompilation queue

The nonmatching game functions, with how often each was attempted, so that a session doesn't start on the same hard functions as the last one.
It is written by `tools/decomp_queue.py` (see its docstring and the `decomp-queue` skill): don't edit the table by hand, use `record`.
`wrong` is the count of wrong asm lines with symbol names masked, `kind` and `left` are those of `tools/near_misses.py` (`left`: for `struct`, the lines still wrong with registers and `r1` offsets masked).
`status`: `open` (not tried, or worth another try), `improved` (the last attempt lowered the count), `stuck` (no new idea left), `data-blocked` (only data differs, such as pool offsets or labels, until the unit's data is split).
The reasons a function doesn't match go in the `TODO` above it in the source, not in `note`.

434 functions: 377 open, 15 improved, 35 stuck, 7 data-blocked.

| unit | function | wrong | kind | left | size | attempts | last | status | group | note |
|---|---|---|---|---|---|---|---|---|---|---|
| wrCollision | GetPointPenetrationInWorldOBBs | 104 | struct | 33 | 0x1EC | 0 |  | open |  |  |
| wrRainDroplets | DrawRainDropletDistortion | 42 | struct | 34 | 0x474 | 0 |  | open |  |  |
| waveDraw | WavePatch_ApplyFoamAndSprayColorsMaybe_80023734 | 88 | struct | 37 | 0x2F8 | 0 |  | open |  |  |
| wrEffects | UpdateRetireSplashParticles | 79 | struct | 37 | 0x3E8 | 0 |  | open |  |  |
| wrCollision | CollideHullWithWorldOBBs | 255 | struct | 37 | 0x4E8 | 0 |  | open |  |  |
| wrjetski | IntegrateHullPointsAndConstraints | 107 | struct | 41 | 0x428 | 0 |  | open |  |  |
| wrJetSkiCpu | CheckCpuLookaheadOutsideCorridorMaybe | 91 | struct | 42 | 0x2B8 | 0 |  | open |  |  |
| wrRaceSfx | UpdateRacerSfxParamsMaybe | 114 | struct | 42 | 0x3E4 | 0 |  | open |  |  |
| wrCollision | CollideHullWithAnimalOBBs | 288 | struct | 45 | 0x4E8 | 0 |  | open |  |  |
| wrJetSkiCpu | CpuUpdateRecoveryAndRacerProximity | 48 | struct | 45 | 0x628 | 0 |  | open |  |  |
| wrRainDroplets | PlayRetireSplashEffect | 61 | struct | 49 | 0x2C4 | 0 |  | open |  |  |
| soundstack | PushAsyncLoadedSoundGroup | 91 | struct | 55 | 0x260 | 0 |  | open |  |  |
| wrEffects | DrawJetSkiWakes | 131 | struct | 99 | 0x58C | 0 |  | open |  |  |
| wrJetSkiCpu | CpuComputeAimPoint | 194 | struct | 110 | 0x554 | 0 |  | open |  |  |
| wrJetSkiCpu | CpuComputeSteeringInput | 131 | struct | 111 | 0x5C8 | 0 |  | open |  |  |
| wrEffects | InitJetSkiWaterEffects | 106 | struct | 116 | 0x540 | 0 |  | open |  |  |
| wrCollision | PredictWallHitAhead | 268 | struct | 246 | 0x520 | 0 |  | open |  |  |
| wrRainDroplets | UpdateRainDroplets | 449 | struct | 325 | 0x870 | 0 |  | open |  |  |
| wrSetCourse | InitBuoys_800c0688 | 218 | struct | 325 | 0xA4C | 0 |  | open |  |  |
| wrGroundTracks | UpdateJetSkiGroundTracks | 725 | struct | 341 | 0xB08 | 0 |  | open |  |  |
| soundstack | LoadSoundStateStack | 549 | struct | 419 | 0xEAC | 0 |  | open |  |  |
| wrCollision | CollideProbeWithBuoys | 855 | struct | 487 | 0x9BC | 0 |  | open |  |  |
| wrCollision | CheckCollisionWithBreakables | 709 | struct | 489 | 0xC2C | 0 |  | open |  |  |
| editMesh | DrawQvGeomSubMeshRangeSorted | 15 | struct | 1 | 0x110 | 1 |  | open |  | TODO in the source |
| wrMainMenu | CourseSelectCycleWeather | 2 | struct | 1 | 0x124 | 1 |  | open |  | TODO in the source |
| waveDraw | AddEnvMapTevStage | 2 | struct | 1 | 0x128 | 1 |  | open |  | TODO in the source |
| binView | GetSizeOfSetupDLListP | 3 | struct | 1 | 0x1D0 | 1 |  | open |  | TODO in the source |
| waveDraw | AddWaterClipTevStages | 25 | struct | 1 | 0x1D4 | 1 |  | open |  | TODO in the source |
| wrJetSkiCpu | CpuUpdatePostFinishThrottle | 1 | struct | 1 | 0x250 | 1 |  | open |  | TODO in the source |
| wrjetskidraw | DrawJetSkiLod0Reward | 1 | struct | 1 | 0x258 | 1 |  | open |  | TODO in the source |
| wrjetskidraw | DrawJetSkiLod0Menu | 1 | struct | 1 | 0x26C | 1 |  | open |  | TODO in the source |
| wrjetskidraw | DrawJetSkiLod3Unlit | 1 | struct | 1 | 0x2A4 | 1 |  | open |  | TODO in the source |
| wrjetskidraw | DrawJetSkiLod0Night | 1 | struct | 1 | 0x2AC | 1 |  | open |  | TODO in the source |
| wrAnimal | Vec2ToAngleDeg | 8 | struct | 1 | 0x2BC | 1 |  | open |  | TODO in the source |
| wrjetskidraw | DrawJetSkiLod1Or2Night | 1 | struct | 1 | 0x2EC | 1 |  | open |  | TODO in the source |
| editMesh | EditMeshMakeObjSetupDL | 32 | struct | 1 | 0x2F8 | 1 |  | open |  | TODO in the source |
| wrjetskidraw | DrawJetSkiLod0 | 1 | struct | 1 | 0x318 | 1 |  | open |  | TODO in the source |
| waveBG | WaveBGUpdateProgressiveScanPrompt | 4 | struct | 1 | 0x360 | 1 |  | open |  | TODO in the source |
| wrjetskidraw | DrawJetSkiLod1Or2 | 1 | struct | 1 | 0x36C | 1 |  | open |  | TODO in the source |
| wrjetskidraw | DrawJetSkisAllWindows | 2 | struct | 1 | 0x388 | 1 |  | open |  | TODO in the source |
| wrjetskidraw | DrawRiderOnDolphinNight | 34 | struct | 1 | 0x3B8 | 1 |  | open |  | TODO in the source |
| wrjetskidraw | DrawCloseCamRiderTranslucentParts | 8 | struct | 1 | 0x410 | 1 |  | open |  | TODO in the source |
| wrjetskidraw | DrawCloseCamRiderTranslucentPartsNight | 8 | struct | 1 | 0x410 | 1 |  | open |  | TODO in the source |
| wrjetskidraw | DrawRiderOnDolphin | 1 | struct | 1 | 0x424 | 1 |  | open |  | TODO in the source |
| wrjetskidraw | DrawCloseCamRiderTranslucentPartsLod1Or2 | 1 | struct | 1 | 0x440 | 1 |  | open |  | TODO in the source |
| wrStatus | DrawLapTextMultiplayerHUD | 63 | struct | 1 | 0x458 | 1 |  | open |  | TODO in the source |
| wrjetskidraw | DrawJetSkis | 2 | struct | 1 | 0x4BC | 1 |  | open |  | TODO in the source |
| wrjetskidraw | DrawJetSkiCloseCamNight | 13 | struct | 1 | 0x698 | 1 |  | open |  | TODO in the source |
| wrjetski | PlayerControlJetSki | 11 | struct | 1 | 0x6B8 | 1 |  | open |  | TODO in the source |
| wrjetskidraw | DrawJetSkiCloseCamLod1Or2Night | 1 | struct | 1 | 0x6B8 | 1 |  | open |  | TODO in the source |
| wrjetskidraw | DrawJetSkiCloseCam | 27 | struct | 1 | 0x734 | 1 |  | open |  | TODO in the source |
| wrjetskidraw | DrawJetSkiCloseCamLod1Or2 | 1 | struct | 1 | 0x738 | 1 |  | open |  | TODO in the source |
| wrRaceLogic | AwardStuntTurboMaybe | 12 | struct | 1 | 0x7DC | 1 |  | open |  | TODO in the source |
| wrAnimal | UpdateFishAnimal | 3 | struct | 1 | 0xDD8 | 1 |  | open |  | TODO in the source |
| wrjetski | UpdateJetSkiPhysicsParamsAndTricks | 2 | struct | 1 | 0x1B88 | 1 |  | open |  | TODO in the source |
| wrTutorial | TutorialCheckSuccessConditionsMaybe_800e5298 | 1 | struct | 1 | 0x1D88 | 1 |  | open |  | TODO in the source |
| wrAnim | UpdateAvgSpeedRingBuffer | 9 | struct | 2 | 0xA0 | 1 |  | open |  | TODO in the source |
| wrMainMenu | HasUnlockedCourseVariantForWeatherMaybe | 10 | struct | 2 | 0xC4 | 1 |  | open |  | TODO in the source |
| wrAnim | SampleAnimFrameToPoseSlot | 12 | struct | 2 | 0x10C | 1 |  | open |  | TODO in the source |
| wrAnim | SampleAnimFrameToPoseSlotYawOnly | 12 | struct | 2 | 0x10C | 1 |  | open |  | TODO in the source |
| wrBuoy | LinkBreakablesToWaveZones | 2 | struct | 2 | 0x148 | 1 |  | open |  | TODO in the source |
| soundstack | LoadSoundBanksToAram | 2 | regs |  | 0x184 | 1 |  | open |  | TODO in the source |
| MTHPMain | MTHPCalcNeedMemory | 11 | struct | 2 | 0x1DC | 1 |  | open |  | TODO in the source |
| wrBuoy | CheckPlayerTurboRings | 3 | struct | 2 | 0x23C | 1 |  | open |  | TODO in the source |
| wrRider | UpdateRiderSwayAndLeanMaybe | 2 | regs |  | 0x254 | 1 |  | open |  | TODO in the source |
| wrCourseCull | IsCullCellInFrustum | 6 | struct | 2 | 0x274 | 1 |  | open |  | TODO in the source |
| wave | UpdateWavePatches | 3 | struct | 2 | 0x280 | 1 |  | open |  | TODO in the source |
| wrAmbientSfx | LoadCourseSrmData | 16 | struct | 2 | 0x2D4 | 1 |  | open |  | TODO in the source |
| wrRider | LevelBasisRollWhenSlow | 7 | struct | 2 | 0x3E4 | 1 |  | open |  | TODO in the source |
| wrParticleTypes | DrawSnowParticles | 2 | regs |  | 0x410 | 1 |  | open |  | TODO in the source |
| wrNameEntry | PasswordEntryDraw | 2 | struct | 2 | 0x454 | 1 |  | open |  | TODO in the source |
| wrAnimData | BuildFallenPose | 696 | struct | 2 | 0x2500 | 1 |  | open |  | TODO in the source |
| wrAnimData | SetRiderJointModesForAnimFrame | 2 | struct | 2 | 0x6BD8 | 1 |  | open |  | TODO in the source |
| wrjetskidraw | FreePlayer1RiderModel | 3 | struct | 3 | 0xEC | 1 |  | open |  | TODO in the source |
| wave | InitJetSkiWake | 17 | struct | 3 | 0x124 | 1 |  | open |  | TODO in the source |
| wave | InitOceanWaves | 31 | struct | 3 | 0x21C | 1 |  | open |  | TODO in the source |
| wrMainMenu | RumbleFeatureUpdate | 7 | struct | 3 | 0x2D8 | 1 |  | open |  | TODO in the source |
| binView | PrepareSceneObjectsMaybe | 3 | struct | 3 | 0x320 | 1 |  | open |  | TODO in the source |
| wrMemCard | DrawSaveSlotPanel | 18 | struct | 3 | 0x364 | 1 |  | open |  | TODO in the source |
| wave | WavePatch_ApplyWaveZones | 47 | struct | 3 | 0x36C | 1 |  | open |  | TODO in the source |
| wrTutorial | SetupTutorialMenuScreenSprites | 19 | struct | 3 | 0x7F8 | 1 |  | open |  | TODO in the source |
| wrRiderAnim | CheckJetSkiCrash | 3 | struct | 3 | 0x894 | 1 |  | open |  | TODO in the source |
| wrMainMenu | IsWeatherAvailableForCourse | 11 | struct | 4 | 0xC0 | 1 |  | open |  | TODO in the source |
| wrMainMenu | CourseSelectCycleCourse | 30 | struct | 4 | 0x13C | 1 |  | open |  | TODO in the source |
| wrAnimal | RegisterAnimalPrisms | 4 | regs |  | 0x164 | 1 |  | open |  | TODO in the source |
| wrMemCard | DrawMemCardMessageBox | 24 | struct | 4 | 0x1FC | 1 |  | open |  | TODO in the source |
| wrJetSkiCpu | CpuUpdateNodeLineDistancesAndDirections | 4 | struct | 4 | 0x238 | 1 |  | open |  | TODO in the source |
| wrMainMenu | MainMenuGameModeListDraw | 4 | struct | 4 | 0x23C | 1 |  | open |  | TODO in the source |
| wrRiderPose | UpdateLookAtNearestRacerMaybe | 4 | struct | 4 | 0x298 | 1 |  | open |  | TODO in the source |
| binView | loadBinScene | 55 | struct | 4 | 0x2A0 | 1 |  | open |  | TODO in the source |
| wrParticleTypes | RespawnRainParticles | 19 | struct | 4 | 0x328 | 1 |  | open |  | TODO in the source |
| wrBuoy | DrawBuoyArrows | 17 | struct | 4 | 0x3E4 | 1 |  | open |  | TODO in the source |
| wrjetski | ReseedHullIfMisoriented | 4 | struct | 4 | 0x454 | 1 |  | open |  | TODO in the source |
| wrStatus | DrawCourseOutCountdownHUD | 4 | regs |  | 0x4AC | 1 |  | open |  | TODO in the source |
| wave | WaveLinearizeTexData | 364 | struct | 4 | 0x4B4 | 1 |  | open |  | TODO in the source |
| wrResult | DrawChampionshipResultsVariant | 25 | struct | 4 | 0x524 | 1 |  | open |  | TODO in the source |
| wrStatus | DrawHeadIconGridHUD | 4 | regs |  | 0x56C | 1 |  | open |  | TODO in the source |
| wrAnimal | AnimalFollowBuoyPath | 4 | regs |  | 0x674 | 1 |  | open |  | TODO in the source |
| wrGuiDrawText | DrawTextRightAligned | 82 | struct | 4 | 0x7A8 | 1 |  | open |  | TODO in the source |
| wrGuiDrawText | DrawTextScaledRightAligned | 127 | struct | 4 | 0xAA8 | 1 |  | open |  | TODO in the source |
| wrMainMenu | CharacterSelectUpdate | 4 | struct | 4 | 0xD2C | 1 |  | open |  | TODO in the source |
| wrCollision | InitWallCollisionGrid | 9 | struct | 5 | 0x34 | 1 |  | open |  | TODO in the source |
| wrSound | LoadSoundVolumeTables | 16 | struct | 5 | 0xE8 | 1 |  | open |  | TODO in the source |
| wrRiderPlayer | RiderUpdateHangingMaybe | 5 | frame |  | 0x114 | 1 |  | open |  | TODO in the source |
| wrRiderPlayer | InitRiderStatePlayer | 5 | frame |  | 0x11C | 1 |  | open |  | TODO in the source |
| wrBuoy | DrawStaticBreakableGeometry | 16 | struct | 5 | 0x12C | 1 |  | open |  | TODO in the source |
| wrParticleTypes | MoveTumblingParticles | 5 | regs |  | 0x1B4 | 1 |  | open |  | TODO in the source |
| wrMainMenu | MainMenuDraw | 5 | frame |  | 0x1CC | 1 |  | open |  | TODO in the source |
| wrGhost | DrawAnimalModel | 13 | struct | 5 | 0x1F4 | 1 |  | open |  | TODO in the source |
| wrBuoy | PrepareBuoys | 35 | struct | 5 | 0x22C | 1 |  | open |  | TODO in the source |
| wrMainMenu | RecordsDrawCourseList | 5 | frame |  | 0x290 | 1 |  | open |  | TODO in the source |
| wrRiderStuntPose | BendLegForLeanMaybe | 5 | regs |  | 0x2A0 | 1 |  | open |  | TODO in the source |
| wrStatus | DrawLapBannerAndRivalSplit | 5 | regs |  | 0x34C | 1 |  | open |  | TODO in the source |
| binView | GetFrustumPlanes | 5 | regs |  | 0x37C | 1 |  | open |  | TODO in the source |
| wave | DrawWater | 10 | struct | 5 | 0x49C | 1 |  | open |  | TODO in the source |
| wrjetski | GetJetSkiStartMatrix | 5 | regs |  | 0x600 | 1 |  | open |  | TODO in the source |
| wrGuiDrawText | DrawTextCenteredX | 83 | struct | 5 | 0x7F4 | 1 |  | open |  | TODO in the source |
| wrBuoy | CommitDeformableObjVerts | 6 | regs |  | 0x7C | 1 |  | open |  | TODO in the source |
| wrSetCourse | InitJumpQv | 6 | regs |  | 0xD8 | 1 |  | open |  | TODO in the source |
| MTHPMain | MTHPSetBuffer | 28 | struct | 6 | 0x270 | 1 |  | open |  | TODO in the source |
| wrCollision | CollideHullWithStaticWalls | 6 | frame |  | 0x278 | 1 |  | open |  | TODO in the source |
| wrjetskidraw | UpdateDolphinModeAnim | 22 | struct | 6 | 0x3D8 | 1 |  | open |  | TODO in the source |
| wrRiderCpu | RiderUpdateNormalCpu | 6 | struct | 6 | 0x49C | 1 |  | open |  | TODO in the source |
| binView | SetAnimatedMaterialTextures | 67 | struct | 6 | 0x5A0 | 1 |  | open |  | TODO in the source |
| wrTutorial | ShowTutorialControlHints | 20 | struct | 7 | 0xFC | 1 |  | open |  | TODO in the source |
| wrRiderPlayer | RiderUpdateCapsized | 7 | frame |  | 0x100 | 1 |  | open |  | TODO in the source |
| wrStatus | UpdateStuntScoreNotifications | 63 | struct | 7 | 0x1B0 | 1 |  | open |  | TODO in the source |
| wrResult | NewRecordScreenInit | 7 | struct | 7 | 0x1B8 | 1 |  | open |  | TODO in the source |
| wave | WaveZone_SampleSimHeight | 37 | struct | 7 | 0x1C0 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawExhibitionCourseSelect | 7 | struct | 7 | 0x1F0 | 1 |  | open |  | TODO in the source |
| wrRider | InitRiderJointLinks | 9 | struct | 7 | 0x1F8 | 1 |  | open |  | TODO in the source |
| wrMainMenu | PickWeatherVariantPerCourse | 51 | struct | 7 | 0x1FC | 1 |  | open |  | TODO in the source |
| waveBG | WaveBG_AddRippleFromTexture | 48 | struct | 7 | 0x210 | 1 |  | open |  | TODO in the source |
| waveBG | WaveBGEnd | 7 | regs |  | 0x2B8 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawMaskedFrameBufCopy | 7 | frame |  | 0x2E4 | 1 |  | open |  | TODO in the source |
| wrStatus | DrawTurboHUD | 31 | struct | 7 | 0x374 | 1 |  | open |  | TODO in the source |
| wrRider | SolveHandlebarPoleJointsMaybe | 96 | struct | 7 | 0x534 | 1 |  | open |  | TODO in the source |
| wrStatus | DrawTurboMultiplayerHUD | 15 | struct | 7 | 0x660 | 1 |  | open |  | TODO in the source |
| binView | SetMaterialTevStages | 32 | struct | 7 | 0xE2C | 1 |  | open |  | TODO in the source |
| wrMemCard | MemCardUpdate | 19 | struct | 7 | 0x1060 | 1 |  | open |  | TODO in the source |
| waveDraw | SampleOverlayTexRGBAt | 27 | struct | 8 | 0x100 | 1 |  | open |  | TODO in the source |
| wrMemCard | DrawSaveSlotSelect | 34 | struct | 8 | 0x1B4 | 1 |  | open |  | TODO in the source |
| wrSound | InitSound | 25 | struct | 8 | 0x1DC | 1 |  | open |  | TODO in the source |
| wrTutorial | ShowTutorialLessonClearedIcons | 45 | struct | 8 | 0x1EC | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawTimeAttackCourseSelectFadeOut | 8 | regs |  | 0x444 | 1 |  | open |  | TODO in the source |
| wrWeather | SetWeather | 23 | struct | 8 | 0x5F8 | 1 |  | open |  | TODO in the source |
| wrStatus | DrawPlayerMultiplayerHUD | 8 | struct | 8 | 0xBF4 | 1 |  | open |  | TODO in the source |
| wrMemCard | SaveConfirmPopupDraw | 26 | struct | 9 | 0x1B0 | 1 |  | open |  | TODO in the source |
| waveBG | WaveBGSpawnSweepingWaveFront | 8 | struct | 9 | 0x1EC | 1 |  | open |  | TODO in the source |
| wrStatus | DrawWrongWayArrow | 9 | frame |  | 0x218 | 1 |  | open |  | TODO in the source |
| wrStatus | DrawLapSplitDiff | 9 | frame |  | 0x254 | 1 |  | open |  | TODO in the source |
| wrParticleTypes | SpawnJetSkiSparkleParticles | 37 | struct | 9 | 0x2F4 | 1 |  | open |  | TODO in the source |
| wrStatus | DrawRaceHUD | 9 | frame |  | 0x334 | 1 |  | open |  | TODO in the source |
| wrRiderPose | ComputeRiderLeanPoseBlendMaybe | 20 | struct | 9 | 0x724 | 1 |  | open |  | TODO in the source |
| wrMusic | OnMusicStreamStatusFetched | 14 | struct | 10 | 0x3C | 1 |  | open |  | TODO in the source |
| mathUnk_80099F88 | MTXLookAt2 | 26 | struct | 10 | 0x1B8 | 1 |  | open |  | TODO in the source |
| wrMainMenu | AudioSettingsDraw | 10 | frame |  | 0x1E4 | 1 |  | open |  | TODO in the source |
| wave | GetWakeHeightAt | 82 | struct | 10 | 0x208 | 1 |  | open |  | TODO in the source |
| wrStatus | DrawStuntTimeCountdownHUD | 10 | struct | 10 | 0x25C | 1 |  | open |  | TODO in the source |
| wrAnim | ConstrainPoseSegmentLengthMaybe | 127 | struct | 10 | 0x2A8 | 1 |  | open |  | TODO in the source |
| wrBuoy | InitDeformableObjects | 10 | regs |  | 0x360 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawCourseIcons | 10 | struct | 10 | 0x398 | 1 |  | open |  | TODO in the source |
| wrCourse | DrawCourseGeometry | 144 | struct | 10 | 0x468 | 1 |  | open |  | TODO in the source |
| wrResult | RaceResultsScreenInit | 26 | struct | 10 | 0x680 | 1 |  | open |  | TODO in the source |
| wrCourseCull | UpdateCourseCulling_80090044 | 31 | struct | 10 | 0x6A4 | 1 |  | open |  | TODO in the source |
| wrjetskishadow | RenderP1JetSkiShadowTexture | 10 | regs |  | 0x794 | 1 |  | open |  | TODO in the source |
| wrEffects | UpdateJetSkiNozzleJet | 136 | struct | 10 | 0x8A0 | 1 |  | open |  | TODO in the source |
| wrMainMenu | AudioSettingsUpdate | 14 | struct | 10 | 0xA84 | 1 |  | open |  | TODO in the source |
| wrBuoy | DrawDeformableObjsWithVtxAlpha | 11 | frame |  | 0xB0 | 1 |  | open |  | TODO in the source |
| wrBuoy | DrawDeformableObjsWithoutVtxAlpha | 11 | frame |  | 0xB0 | 1 |  | open |  | TODO in the source |
| wrMainMenu | GetCourseMovieFilePath | 28 | struct | 11 | 0x1C4 | 1 |  | open |  | TODO in the source |
| wrRiderPose | ApplyRiderBobMaybe | 22 | struct | 11 | 0x1EC | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawFreeRoamCourseSelect | 16 | struct | 11 | 0x210 | 1 |  | open |  | TODO in the source |
| binView | BinViewMakeObjSetupDL | 51 | struct | 11 | 0x2D8 | 1 |  | open |  | TODO in the source |
| wrEffects | DrawRetireSplashParticles | 14 | struct | 11 | 0x49C | 1 |  | open |  | TODO in the source |
| waveBG | DrawOceanWaterMeshStrip_800156f8 | 35 | struct | 11 | 0x504 | 1 |  | open |  | TODO in the source |
| wrjetskidraw | ParseJsrtplusHeader | 19 | struct | 12 | 0x74 | 1 |  | open |  | TODO in the source |
| mathUnk_80099F88 | Camera_MTXPerspectiveOffset | 15 | struct | 12 | 0xB0 | 1 |  | open |  | TODO in the source |
| wrAnimal | VerifyQuickViewScene | 12 | struct | 12 | 0xB8 | 1 |  | open |  | TODO in the source |
| wrMainMenu | RecordsCycleCourse | 29 | struct | 12 | 0xC0 | 1 |  | open |  | TODO in the source |
| wave | WavePatch_ComputeNormals | 74 | struct | 12 | 0x18C | 1 |  | open |  | TODO in the source |
| wrMusic | PlayMusicStream | 12 | regs |  | 0x190 | 1 |  | open |  | TODO in the source |
| wrMainMenu | InitCourseMenu | 12 | struct | 12 | 0x1A4 | 1 |  | open |  | TODO in the source |
| editMesh | GetSetupDLSizeForObject | 12 | regs |  | 0x254 | 1 |  | open |  | TODO in the source |
| wrMainMenu | RecordsMenuDraw | 12 | frame |  | 0x348 | 1 |  | open |  | TODO in the source |
| wrMainMenu | MultiplayerCharacterSelectDraw | 12 | struct | 12 | 0x42C | 1 |  | open |  | TODO in the source |
| waveDraw | DrawJetSkiShadow | 50 | struct | 12 | 0x84C | 1 |  | open |  | TODO in the source |
| wrReplay | UpdateCameraShotsAndProjection | 12 | regs |  | 0xB18 | 1 |  | open |  | TODO in the source |
| wrAudioVisualizer | AudioVisualizerDrawWaveform | 13 | regs |  | 0x124 | 1 |  | open |  | TODO in the source |
| wrResult | DrawGameOverScreen | 40 | struct | 13 | 0x270 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawStuntModeCourseSelect | 32 | struct | 13 | 0x288 | 1 |  | open |  | TODO in the source |
| wrBuoy | CheckPlayerStuntRings | 36 | struct | 13 | 0x388 | 1 |  | open |  | TODO in the source |
| wrBuoy | PrepareBreakables | 30 | struct | 13 | 0x388 | 1 |  | open |  | TODO in the source |
| wrStatus | DrawMultiplayerHUDs | 13 | struct | 13 | 0x3F4 | 1 |  | open |  | TODO in the source |
| waveDraw | SampleOverlayTexAlphaAtCameras | 42 | struct | 14 | 0x110 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawFreeRoamCourseSelectFadeOut | 14 | frame |  | 0x278 | 1 |  | open |  | TODO in the source |
| wrMemCard | DrawTexturedPanelWithOverlayMaybe_800d5574 | 14 | regs |  | 0x2C4 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawExhibitionCourseSelectFadeOut | 14 | frame |  | 0x2E0 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawStuntModeCourseSelectFadeOut | 14 | frame |  | 0x2E0 | 1 |  | open |  | TODO in the source |
| wrCourse | DrawSprites | 168 | struct | 14 | 0x98C | 1 |  | open |  | TODO in the source |
| wrAnim | PinHandToPoseAtLowSpeedMaybe | 45 | struct | 15 | 0x114 | 1 |  | open |  | TODO in the source |
| wrStatus | DrawClassificationRaceTime | 15 | frame |  | 0x26C | 1 |  | open |  | TODO in the source |
| wrStatus | UpdateCourseOutCountdown | 34 | struct | 15 | 0x2B8 | 1 |  | open |  | TODO in the source |
| wrRiderAnim | SmthAnim_8007153c | 15 | struct | 15 | 0x450 | 1 |  | open |  | TODO in the source |
| wrMainMenu | ExitPasswordMenu | 23 | struct | 16 | 0x1E0 | 1 |  | open |  | TODO in the source |
| wrAnim | SolveTwoBoneIkMaybe | 49 | struct | 16 | 0x2C0 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawChampionshipCourseIcons | 16 | struct | 16 | 0x480 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawMultiplayerCourseSelect | 17 | struct | 17 | 0x200 | 1 |  | open |  | TODO in the source |
| wrPause | UpdatePauseMenuAndInputsMaybe | 70 | struct | 17 | 0x348 | 1 |  | open |  | TODO in the source |
| wrCollision | SegmentsIntersect2D | 18 | regs |  | 0xB8 | 1 |  | open |  | TODO in the source |
| image | LoadMenuSprite | 67 | struct | 18 | 0x2BC | 1 |  | open |  | TODO in the source |
| wrParticleTypes | LaunchPSFireworkShells | 54 | struct | 18 | 0x2D0 | 1 |  | open |  | TODO in the source |
| wrCourse | SpriteInit | 119 | struct | 18 | 0x4A0 | 1 |  | open |  | TODO in the source |
| wrNameEntry | PasswordEntryUpdate | 38 | struct | 18 | 0x564 | 1 |  | open |  | TODO in the source |
| wrStream | AdpDecodeStereo | 69 | struct | 19 | 0x178 | 1 |  | open |  | TODO in the source |
| wrAnimal | UpdateAnimalMtx | 19 | regs |  | 0x1E8 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawMultiplayerStuntModeCourseSelect | 39 | struct | 19 | 0x2A4 | 1 |  | open |  | TODO in the source |
| wrWeather | DrawLightningBolt | 51 | struct | 19 | 0x428 | 1 |  | open |  | TODO in the source |
| wrMainMenu | AudioSettingsDrawSpeakers | 40 | struct | 19 | 0x4AC | 1 |  | open |  | TODO in the source |
| waveBG | WaveBGDrawVariantD | 19 | struct | 19 | 0x724 | 1 |  | open |  | TODO in the source |
| wrCourseCull | IsLineOccludedByCullWalls | 20 | regs |  | 0xFC | 1 |  | open |  | TODO in the source |
| wrAudioVisualizer | AudioVisualizerDrawSpectrumBars | 66 | struct | 20 | 0x25C | 1 |  | open |  | TODO in the source |
| wrParticleTypes | DrawTumblingParticles | 57 | struct | 20 | 0x348 | 1 |  | open |  | TODO in the source |
| wrSndArchive | LoadSndFileAsync | 23 | struct | 21 | 0x134 | 1 |  | open |  | TODO in the source |
| wrMainMenu | CourseSelectMultiplayerUpdate | 102 | struct | 21 | 0x58C | 1 |  | open |  | TODO in the source |
| wrRaceLogic | FindRacingLineBuoyIndexAheadOfPlayer | 22 | frame |  | 0x1E4 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawStuntModeCourseSelectFadeIn | 22 | struct | 22 | 0x2EC | 1 |  | open |  | TODO in the source |
| wrJetSkiCpu | GetCpuRubberBandSpeedFactor | 99 | struct | 22 | 0x3C0 | 1 |  | open |  | TODO in the source |
| wrjetski | UpdateJetSkiAfterMove | 61 | struct | 22 | 0xC80 | 1 |  | open |  | TODO in the source |
| waveDraw | SetupWaterSurfaceDraw | 59 | struct | 22 | 0x1B2C | 1 |  | open |  | TODO in the source |
| wrAnimal | DrawAnimal | 23 | regs |  | 0x214 | 1 |  | open |  | TODO in the source |
| wrRider | TriggerRivalBumpDodgeMaybe | 24 | struct | 23 | 0x2A4 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawChampionshipMenuCourseSelect | 23 | struct | 23 | 0x338 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawTimeAttackCourseSelect | 23 | struct | 23 | 0x350 | 1 |  | open |  | TODO in the source |
| wrNameEntry | GenerateResultPasswordCode | 23 | regs |  | 0x570 | 1 |  | open |  | TODO in the source |
| editMesh | DrawQvGeomSubMeshes | 24 | regs |  | 0xFC | 1 |  | open |  | TODO in the source |
| waveBG | WaveBG_AddRippleRect | 54 | struct | 24 | 0x208 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawChampionshipMenuCourseSelectFadeOut | 28 | struct | 24 | 0x420 | 1 |  | open |  | TODO in the source |
| wrStatus | DrawChampionshipRaceEndClassificationHUD | 24 | regs |  | 0x688 | 1 |  | open |  | TODO in the source |
| wrSndArchive | LoadSndFile | 25 | struct | 25 | 0x16C | 1 |  | open |  | TODO in the source |
| wrAnimal | InitAnimalsFromMemInfo | 34 | struct | 25 | 0x17C | 1 |  | open |  | TODO in the source |
| wrRaceLogic | UpdatePassiveTurboRecharge | 29 | struct | 25 | 0x180 | 1 |  | open |  | TODO in the source |
| wrStatus | ClassifyRacerBehindDistance | 25 | struct | 25 | 0x284 | 1 |  | open |  | TODO in the source |
| wrParticleTypes | DrawJetSkiSparkleParticles | 26 | struct | 25 | 0x3C0 | 1 |  | open |  | TODO in the source |
| wrBuoy | UpdateBuoys | 27 | struct | 26 | 0x28C | 1 |  | open |  | TODO in the source |
| wrStatus | DrawStartLights | 26 | frame |  | 0x3B4 | 1 |  | open |  | TODO in the source |
| wrMainMenu | RumbleFeatureDraw | 26 | frame |  | 0x40C | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawCharacterSelectTransitionToCustomize | 28 | struct | 26 | 0x49C | 1 |  | open |  | TODO in the source |
| wrResult | DrawChampionshipResultsScreen | 99 | struct | 27 | 0x530 | 1 |  | open |  | TODO in the source |
| wrWeather | DrawSunLensFlare | 27 | regs |  | 0x5A8 | 1 |  | open |  | TODO in the source |
| waveBG | WaveBGInit | 35 | struct | 27 | 0x1088 | 1 |  | open |  | TODO in the source |
| waveBG | WaveBG_AddRippleCircle | 81 | struct | 28 | 0x24C | 1 |  | open |  | TODO in the source |
| wrjetskidraw | CopyJsrgeousToARAM | 94 | struct | 28 | 0x290 | 1 |  | open |  | TODO in the source |
| wave | WavePatch_FadeEdgeRingsMaybe | 29 | regs |  | 0x208 | 1 |  | open |  | TODO in the source |
| wrReplay | InitReplayCameraShotsMaybe_800253d4 | 51 | struct | 29 | 0xAE4 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawCharacterSelect | 32 | struct | 30 | 0x4B4 | 1 |  | open |  | TODO in the source |
| waveBG | WaveBGDrawVariantB | 114 | struct | 30 | 0xD60 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawTimeAttackCourseSelectFadeIn | 32 | struct | 32 | 0x458 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawChampionshipMenuCourseSelectFadeIn | 32 | struct | 33 | 0x434 | 1 |  | open |  | TODO in the source |
| waveDraw | UpdateWaterRadialGradientTexIncremental | 198 | struct | 33 | 0x5B8 | 1 |  | open |  | TODO in the source |
| wrRiderStuntPose | BuildStandingPose | 157 | struct | 33 | 0x86C | 1 |  | open |  | TODO in the source |
| mathUnk_80099F88 | MakeTRMtx | 54 | struct | 35 | 0x128 | 1 |  | open |  | TODO in the source |
| wrMemCard | DrawSaveMenuScreen | 35 | struct | 35 | 0x318 | 1 |  | open |  | TODO in the source |
| waveDraw | InitWaterRadialGradientTex | 164 | struct | 35 | 0x440 | 1 |  | open |  | TODO in the source |
| wrTutorial | UpdateTutorialMenu | 128 | struct | 35 | 0xC88 | 1 |  | open |  | TODO in the source |
| wrRiderStuntPose | LeanRiderPoseBySlipMaybe | 228 | struct | 36 | 0xBA4 | 1 |  | open |  | TODO in the source |
| wrParticleTypes | RespawnSnowParticles | 110 | struct | 37 | 0x4A8 | 1 |  | open |  | TODO in the source |
| wrMain | WaveRaceHWInit | 231 | struct | 37 | 0x70C | 1 |  | open |  | TODO in the source |
| wrMainMenu | PickChampionshipWeatherForecast | 42 | struct | 38 | 0x178 | 1 |  | open |  | TODO in the source |
| wrBuoy | BuildProgressGates | 49 | struct | 38 | 0x23C | 1 |  | open |  | TODO in the source |
| wave | WavePatch_SetJetSkiWakeHeights | 144 | struct | 38 | 0x348 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawChampionshipDayWeatherTable | 63 | struct | 39 | 0x960 | 1 |  | open |  | TODO in the source |
| wrStatus | DrawLapSplitVsRecord | 41 | struct | 41 | 0x364 | 1 |  | open |  | TODO in the source |
| wrAudioVisualizer | AudioVisualizerUpdateZoomWaveform | 104 | struct | 42 | 0x304 | 1 |  | open |  | TODO in the source |
| wrBuoy | LoadRaceBuoysFromBuiltinTables | 137 | struct | 42 | 0x450 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawWeatherSelectorFadeIn | 77 | struct | 42 | 0x61C | 1 |  | open |  | TODO in the source |
| wrBuoy | PrepareRacerAheadIndicator | 150 | struct | 42 | 0x620 | 1 |  | open |  | TODO in the source |
| wrRaceLogic | UpdatePlayerStuntModeProgress | 531 | struct | 42 | 0x152C | 1 |  | open |  | TODO in the source |
| wrAudioVisualizer | AudioVisualizerDrawLine | 98 | struct | 43 | 0x1B8 | 1 |  | open |  | TODO in the source |
| wrAudioVisualizer | FFTStereo | 108 | struct | 43 | 0x284 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawWeatherSelector | 83 | struct | 44 | 0x5C4 | 1 |  | open |  | TODO in the source |
| MTHPMain | MTHPAdvanceFrameAndDecode | 118 | struct | 46 | 0x268 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawMultiplayerCharSelectPickPanel | 50 | struct | 46 | 0x478 | 1 |  | open |  | TODO in the source |
| wrFreeRoam | DrawFreeRoamMapMaybe | 156 | struct | 46 | 0x644 | 1 |  | open |  | TODO in the source |
| wrRider | UpdateRiderJointSpringsMaybe | 258 | struct | 46 | 0x6A4 | 1 |  | open |  | TODO in the source |
| wave | WavePatchInit | 130 | struct | 46 | 0x948 | 1 |  | open |  | TODO in the source |
| wrAudioVisualizer | AudioSettingsComputeSpeakerLevels | 66 | struct | 48 | 0x2AC | 1 |  | open |  | TODO in the source |
| wrMainMenu | MenuDraw | 49 | struct | 49 | 0x140 | 1 |  | open |  | TODO in the source |
| wrMemCard | CreateCardSaveFile | 51 | struct | 51 | 0x704 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawMultiplayerCustomColorSwatches | 75 | struct | 52 | 0x270 | 1 |  | open |  | TODO in the source |
| wrReplay | UpdateCameraMode16 | 67 | struct | 52 | 0xBEC | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawCharacterCustomize | 53 | frame |  | 0x5C8 | 1 |  | open |  | TODO in the source |
| wrMainMenu | RecordsDrawTimeAttack | 55 | frame |  | 0xB90 | 1 |  | open |  | TODO in the source |
| wrRaceLogic | UpdateRaceLogic | 489 | struct | 55 | 0x13C8 | 1 |  | open |  | TODO in the source |
| wrMain | main | 62 | struct | 56 | 0x600 | 1 |  | open |  | TODO in the source |
| mathUnk_80099F88 | BuildAxisAngleRotationMtx | 97 | struct | 57 | 0x1A8 | 1 |  | open |  | TODO in the source |
| wrjetskidraw | ReadJetSkiSkinARAM | 58 | regs |  | 0x1D8 | 1 |  | open |  | TODO in the source |
| wrRaceLogic | UpdatePlayerCoursePosition | 123 | struct | 58 | 0x4A0 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawCharacterCustomizeFadeOut | 58 | frame |  | 0x6C4 | 1 |  | open |  | TODO in the source |
| waveDraw | WavePatch_ComputeRefractionTexCoordsAndTangents | 100 | struct | 58 | 0x9DC | 1 |  | open |  | TODO in the source |
| wrAnim | ResetSomething_8004d27c | 53 | struct | 60 | 0xF8 | 1 |  | open |  | TODO in the source |
| wrParticleTypes | DrawRainParticles | 90 | struct | 60 | 0x550 | 1 |  | open |  | TODO in the source |
| wrReplay | UpdateCameraMode13 | 169 | struct | 60 | 0x92C | 1 |  | open |  | TODO in the source |
| wrMainMenu | RecordsDrawStuntScores | 61 | struct | 61 | 0x6E8 | 1 |  | open |  | TODO in the source |
| wrRiderAnim | PickFinishOrRetireAnimMaybe | 174 | struct | 64 | 0x698 | 1 |  | open |  | TODO in the source |
| wrAnimData | BuildHoldOnPose | 407 | struct | 65 | 0x2048 | 1 |  | open |  | TODO in the source |
| wrParticleTypes | MoveRainParticles | 175 | struct | 66 | 0x2B4 | 1 |  | open |  | TODO in the source |
| wave | WavePatch_AddOceanHeights | 183 | struct | 66 | 0x400 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawWeatherSelectorFadeOut | 97 | struct | 66 | 0x648 | 1 |  | open |  | TODO in the source |
| waveBG | WaveBGUpdateLoadingScreen | 150 | struct | 67 | 0x72C | 1 |  | open |  | TODO in the source |
| waveBG | WaveBGUpdateTitleScreen | 152 | struct | 67 | 0x754 | 1 |  | open |  | TODO in the source |
| wrMemCard | VerifyAndRepairCardSaveFile | 150 | struct | 69 | 0xF3C | 1 |  | open |  | TODO in the source |
| wrAnim | SolveArmElbowsMaybe | 216 | struct | 71 | 0x5AC | 1 |  | open |  | TODO in the source |
| waveBG | WaveBGSimulateRippleGrid | 427 | struct | 73 | 0x7DC | 1 |  | open |  | TODO in the source |
| wrStatus | UpdateWrongWayArrow | 127 | struct | 75 | 0x6C0 | 1 |  | open |  | TODO in the source |
| wrAnimData | BuildRegularPoseDolphinMode | 87 | struct | 75 | 0xBF8 | 1 |  | open |  | TODO in the source |
| wrBuoy | UpdateDeformableObjVertHeights | 167 | struct | 77 | 0x510 | 1 |  | open |  | TODO in the source |
| wrParticleTypes | MoveSnowParticles | 120 | struct | 79 | 0x214 | 1 |  | open |  | TODO in the source |
| wrjetski | ApplyForcesAndStepJetSkiPhysics | 213 | struct | 79 | 0x18FC | 1 |  | open |  | TODO in the source |
| waveBG | WaveBGUpdateRippleEmitters | 164 | struct | 82 | 0x754 | 1 |  | open |  | TODO in the source |
| wrMainMenu | MainMenuSubmenuDraw | 88 | struct | 83 | 0x798 | 1 |  | open |  | TODO in the source |
| wrjetskidraw | LerpAnimFrame | 84 | regs |  | 0x520 | 1 |  | open |  | TODO in the source |
| wrBuoy | PrepareRedYellowBuoyArrows | 128 | struct | 85 | 0x578 | 1 |  | open |  | TODO in the source |
| wrMainMenu | MultiplayerCharacterSelectUpdate | 199 | struct | 90 | 0x9B8 | 1 |  | open |  | TODO in the source |
| wrAudioVisualizer | AudioVisualizerDrawTexturedSpan | 120 | struct | 92 | 0x1F0 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawExhibitionCourseSelectFadeIn | 106 | struct | 94 | 0x2EC | 1 |  | open |  | TODO in the source |
| wrAnimal | UpdateBirdAnimal | 149 | struct | 95 | 0x1140 | 1 |  | open |  | TODO in the source |
| wrParticleTypes | DrawSplashParticles | 117 | struct | 96 | 0x408 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawFreeRoamCourseSelectFadeIn | 106 | struct | 98 | 0x284 | 1 |  | open |  | TODO in the source |
| wrAnimData | CopyAnimFromARAMToSRAM | 138 | struct | 98 | 0x2D4 | 1 |  | open |  | TODO in the source |
| wrWater | ApplyHullBuoyancy | 223 | struct | 98 | 0xEA4 | 1 |  | open |  | TODO in the source |
| wrRaceLogic | UpdatePlayerRaceProgress | 528 | struct | 99 | 0x1700 | 1 |  | open |  | TODO in the source |
| wave | UpdateWaveZones | 359 | struct | 100 | 0xA8C | 1 |  | open |  | TODO in the source |
| wrCourse | InitCourseNST | 178 | struct | 104 | 0xF98 | 1 |  | open |  | TODO in the source |
| wrRiderPlayer | RiderUpdateNormal | 152 | struct | 106 | 0x15D8 | 1 |  | open |  | TODO in the source |
| wrAnim | PullTorsoWhenArmsOverstretchedMaybe | 188 | struct | 114 | 0x348 | 1 |  | open |  | TODO in the source |
| wave | GetWaveHeightAt_OverlappingZones | 245 | struct | 116 | 0x61C | 1 |  | open |  | TODO in the source |
| wave | GetWaveHeightAt_SingleZone | 249 | struct | 116 | 0x6E4 | 1 |  | open |  | TODO in the source |
| wrAnimData | BuildPoseFromAnimWithArmIK | 308 | struct | 117 | 0xE44 | 1 |  | open |  | TODO in the source |
| wrMemCard | MemCardDraw | 124 | struct | 125 | 0x88C | 1 |  | open |  | TODO in the source |
| wrjetskidraw | UpdateJetSkiLodsAndViewMatrices | 208 | struct | 125 | 0xA0C | 1 |  | open |  | TODO in the source |
| wrGhost | UpdateGhostAnimal | 283 | struct | 127 | 0xE0C | 1 |  | open |  | TODO in the source |
| wrAudioVisualizer | AudioVisualizerDrawTexturedQuad | 245 | struct | 134 | 0x35C | 1 |  | open |  | TODO in the source |
| wrjetskidraw | UpdateMenuJetSki | 187 | struct | 135 | 0x574 | 1 |  | open |  | TODO in the source |
| wrRaceLogic | InitRaceProgressAndScores | 307 | struct | 136 | 0xC18 | 1 |  | open |  | TODO in the source |
| wave | UpdateOceanRippleSim | 138 | regs |  | 0x80C | 1 |  | open |  | TODO in the source |
| wrRiderStuntPose | BuildHandstandPose | 579 | struct | 138 | 0xFCC | 1 |  | open |  | TODO in the source |
| waveBG | WaveBG_SpawnSplashParticlesMaybe | 154 | struct | 140 | 0x3BC | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeIn | 181 | struct | 144 | 0xA14 | 1 |  | open |  | TODO in the source |
| waveDraw | InitWaterRendering | 156 | struct | 145 | 0x6F0 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeOut | 201 | struct | 145 | 0xA3C | 1 |  | open |  | TODO in the source |
| wrStatus | UpdateHeadIconGridAnim | 207 | struct | 149 | 0x6B0 | 1 |  | open |  | TODO in the source |
| wave | WaveGenInit | 316 | struct | 158 | 0x139C | 1 |  | open |  | TODO in the source |
| waveDraw | UpdateWaterTexGenMatrices | 186 | struct | 177 | 0x338 | 1 |  | open |  | TODO in the source |
| waveDraw | WavePatch_ComputeWaterReflectionTexCoords | 261 | struct | 205 | 0x4EC | 1 |  | open |  | TODO in the source |
| wave | BuildWavePatchGrid | 382 | struct | 209 | 0xA20 | 1 |  | open |  | TODO in the source |
| wrAudioVisualizer | AudioVisualizerDraw | 258 | struct | 209 | 0xAD0 | 1 |  | open |  | TODO in the source |
| wrResult | DrawNewRecordScreen | 322 | struct | 214 | 0x940 | 1 |  | open |  | TODO in the source |
| wrGuiDrawText | DrawTextScaledCentered | 218 | struct | 216 | 0xB50 | 1 |  | open |  | TODO in the source |
| wrEffects | UpdateJetSkiWakes | 432 | struct | 217 | 0xDE4 | 1 |  | open |  | TODO in the source |
| wrRaceSfx | UpdateRaceSfx | 244 | struct | 227 | 0xCDC | 1 |  | open |  | TODO in the source |
| wrAnimUnk_80048B34 | ComputeRiderRestOffsetsMaybe | 224 | struct | 228 | 0x36C | 1 |  | open |  | TODO in the source |
| waveBG | WaveBGDrawVariantC | 348 | struct | 248 | 0xECC | 1 |  | open |  | TODO in the source |
| wrAnimUnk_80048B34 | ComputeRiderSegmentLengths | 538 | struct | 256 | 0x10D0 | 1 |  | open |  | TODO in the source |
| wrMainMenu | DrawMultiplayerCharSelectCustomizePanel | 271 | struct | 273 | 0xBE4 | 1 |  | open |  | TODO in the source |
| wrEffects | UpdateJetSkiSprayParticles | 276 | struct | 277 | 0x1D10 | 1 |  | open |  | TODO in the source |
| waveBG | WaveBG_DrawWaterMeshMaybe | 333 | struct | 282 | 0x458 | 1 |  | open |  | TODO in the source |
| waveBG | WaveBGDrawVariantA | 476 | struct | 282 | 0x1244 | 1 |  | open |  | TODO in the source |
| waveBG | DrawTexQuadOnWater | 577 | struct | 342 | 0x8F0 | 1 |  | open |  | TODO in the source |
| waveBG | DrawTintedWaterEffectPanel_80016de8 | 452 | struct | 380 | 0x758 | 1 |  | open |  | TODO in the source |
| waveBG | DrawScreenSpaceWaterOverlay | 593 | struct | 423 | 0x8FC | 1 |  | open |  | TODO in the source |
| waveBG | DrawScreenSpaceWaterTint | 593 | struct | 423 | 0x96C | 1 |  | open |  | TODO in the source |
| waveBG | DrawRippledTileOverlay | 665 | struct | 473 | 0xBC0 | 1 |  | open |  | TODO in the source |
| wrNameEntry | EndOfChallengeScreenUpdate | 632 | struct | 503 | 0xC50 | 1 |  | open |  | TODO in the source |
| wrReplay | LoadReplayCameraFiles | 754 | struct | 585 | 0xCB4 | 1 |  | open |  | TODO in the source |
| wrRiderPose | BuildRegularPose | 1474 | struct | 720 | 0x319C | 1 |  | open |  | TODO in the source |
| wave | UpdateJetSkiWake | 1827 | struct | 725 | 0x1254 | 1 |  | open |  | TODO in the source |
| wrCollision | CollideProbeWithBreakableSpheres | 15 | struct | 1 | 0x2D0 | 1 | 2026-11-23 | improved |  | float regs only |
| wrJetSkiCpu | CpuCheckNearRampOBB | 10 | struct | 3 | 0x1D8 | 1 | 2026-11-23 | improved |  | registers only, first loop |
| wrEffects | DrawJetSkiNozzleJet | 4 | struct | 4 | 0x520 | 1 | 2026-11-23 | improved |  | loop init/step order |
| wrSetCourse | AddCourseOutBuoys_ByDifficulty | 51 | struct | 5 | 0x150 | 1 | 2026-11-23 | improved |  | def/buoy order, regs |
| wrGroundTracks | DrawJetSkiGroundTracks | 33 | struct | 7 | 0x750 | 1 | 2026-11-23 | improved |  | firstVtx extsh, start clamp |
| wrWeather | UpdateWeatherByLapProgress | 118 | struct | 7 | 0xEC0 | 1 | 2026-11-23 | improved |  | regs + dome loop counter init |
| wrAudioVisualizer | AudioVisualizerUpdateFire | 61 | struct | 10 | 0x1CC | 1 | 2026-11-23 | improved |  | blur sum order |
| wrNameEntry | NameEntryDraw | 31 | struct | 11 | 0x4BC | 1 | 2026-11-23 | improved |  | registers, timer clrlwi, fmuls order |
| wrjetski | RecomputeJetSkiBasisFromHullPoints | 89 | struct | 12 | 0x500 | 1 | 2026-11-23 | improved |  | sqrtf register coalescing |
| wrCollision | CollideProbeWithCourseOutBuoys | 114 | struct | 17 | 0x2C0 | 1 | 2026-11-23 | improved |  | probe pos locals |
| wrCollision | CollideProbeWithAnimalSpheres | 59 | struct | 35 | 0x25C | 1 | 2026-11-23 | improved |  | probe pos locals |
| wrAudioVisualizer | AudioVisualizerUpdate | 36 | regs |  | 0x414 | 1 | 2026-11-23 | improved | texel-copy-loop | registers only, GetTexel colouring |
| wrRiderReward | RiderLoopingAnimFrameReward | 4 | struct | 1 | 0x8C | 1 |  | stuck | rider-anim-last-frame | RIDER_ANIM_LAST_FRAME register difference |
| wrRiderCpu | RiderDodgeAnimFrameCpu | 4 | struct | 1 | 0xF0 | 1 |  | stuck | rider-anim-last-frame | RIDER_ANIM_LAST_FRAME register difference |
| wrRiderCpu | RiderOvertakeWaveAnimFrameCpu | 4 | struct | 1 | 0xF0 | 1 |  | stuck | rider-anim-last-frame | RIDER_ANIM_LAST_FRAME register difference |
| wrRiderPlayer | RiderDodgeAnimFrame | 4 | struct | 1 | 0xF0 | 1 |  | stuck | rider-anim-last-frame | RIDER_ANIM_LAST_FRAME register difference |
| wrRiderPlayer | RiderOvertakeWaveAnimFrame | 4 | struct | 1 | 0xF0 | 1 |  | stuck | rider-anim-last-frame | RIDER_ANIM_LAST_FRAME register difference |
| wrRiderCpu | RiderChampIntroAnimFrameCpu | 4 | struct | 1 | 0x130 | 1 |  | stuck | rider-anim-last-frame | RIDER_ANIM_LAST_FRAME register difference |
| wrRiderPlayer | RiderChampIntroAnimFrameMaybe_80076220 | 4 | struct | 1 | 0x16C | 1 |  | stuck | rider-anim-last-frame | RIDER_ANIM_LAST_FRAME register difference |
| wrRiderReward | RiderIntroWaveAnimFrameReward | 4 | struct | 1 | 0x16C | 1 |  | stuck | rider-anim-last-frame | RIDER_ANIM_LAST_FRAME register difference |
| wrRiderReward | RiderStuntAnimFrameReward | 4 | struct | 1 | 0x2D4 | 1 |  | stuck | rider-anim-last-frame | RIDER_ANIM_LAST_FRAME register difference |
| wrRiderPlayer | RiderStuntAnimFrame | 21 | struct | 1 | 0x790 | 1 |  | stuck | rider-anim-last-frame | RIDER_ANIM_LAST_FRAME register difference |
| wrStatus | DrawChampionshipRaceHUD | 3 | regs |  | 0x6F0 | 1 | 2026-11-23 | stuck | buoy-miss-slide-reload | registers only: index reg of lbl_802E3794 |
| wrAudioVisualizer | AudioVisualizerPurpleWhitePalette | 29 | struct | 4 | 0x1EC | 1 |  | stuck | palettes | shared TODO above AudioVisualizerPurpleWhitePalette |
| wrAudioVisualizer | AudioVisualizerRedYellowPalette | 29 | struct | 4 | 0x1EC | 1 |  | stuck | palettes | shared TODO above AudioVisualizerPurpleWhitePalette |
| wrAudioVisualizer | AudioVisualizerRandomGradientPalette | 26 | struct | 4 | 0x204 | 1 |  | stuck | palettes | shared TODO above AudioVisualizerPurpleWhitePalette |
| wrjetski | ResetJetSki | 4 | struct | 4 | 0x730 | 1 | 2026-11-23 | stuck |  | registers or scheduling only |
| wrMainMenu | DrawFreeRoamCourseSelectWeatherFadeIn | 10 | frame |  | 0x12C | 1 |  | stuck | weather-fades | shared TODO: frames 0x20 too small |
| wrMainMenu | DrawStuntModeCourseSelectWeatherFadeIn | 30 | struct | 10 | 0x150 | 1 |  | stuck | weather-fades | shared TODO: frames 0x20 too small |
| wrCamera | GetFallenCamBehindDirMaybe | 42 | struct | 12 | 0x1A4 | 1 | 2026-11-23 | stuck |  | registers and fneg scheduling |
| wrjetski | CollideRacersWithEachOther | 101 | struct | 12 | 0x6FC | 1 | 2026-11-23 | stuck |  | float regs; field load order |
| wrMainMenu | DrawFreeRoamCourseSelectWeatherFadeOut | 39 | struct | 14 | 0x150 | 1 |  | stuck | weather-fades | shared TODO: frames 0x20 too small |
| wrMainMenu | DrawStuntModeCourseSelectWeatherFadeOut | 35 | struct | 14 | 0x174 | 1 |  | stuck | weather-fades | shared TODO: frames 0x20 too small |
| wrAnimal | CountCourseAnimalBuoys | 14 | regs |  | 0x220 | 1 | 2026-11-23 | stuck |  | registers only |
| wrCollision | InitTerrainCollisionGrid | 16 | struct | 16 | 0x50 | 1 | 2026-11-23 | stuck |  | scheduling; see loads-stores-cse.md |
| wrMainMenu | DrawExhibitionCourseSelectWeatherFadeIn | 16 | struct | 16 | 0x114 | 1 |  | stuck | weather-fades | shared TODO: frames 0x20 too small |
| wrSetCourse | LoadRaceBuoysFromBlock | 228 | struct | 16 | 0x6AC | 1 | 2026-11-23 | stuck |  | count re-read after loops |
| wrAudioVisualizer | AudioVisualizerPurpleCyanPalette | 45 | struct | 17 | 0x240 | 1 |  | stuck | palettes | shared TODO above AudioVisualizerPurpleWhitePalette |
| wrCamera | UpdateCameraInputAndTargets | 33 | struct | 17 | 0x650 | 1 | 2026-11-23 | stuck |  | hoist order; lfsu merge |
| wrMainMenu | DrawExhibitionCourseSelectWeatherFadeOut | 20 | struct | 20 | 0x138 | 1 |  | stuck | weather-fades | shared TODO: frames 0x20 too small |
| wrAudioVisualizer | AudioVisualizerUpdateSpectrum | 148 | struct | 26 | 0x2B8 | 1 | 2026-11-23 | stuck | blur-loops | registers, below pointer induction |
| waveDraw | InitWaterHeightmapTextures | 4 | struct | 4 | 0x170 | 1 | 2026-11-23 | data-blocked |  | waveDraw .bss pool offsets |
| wrAnimal | InitAndLoadAnimals | 6 | struct | 6 | 0x138 | 1 | 2026-11-23 | data-blocked |  | wrAnimal .data not split |
| wrMainMenu | EnterInitialMenu | 6 | struct | 6 | 0x220 | 1 | 2026-11-23 | data-blocked |  | wrMainMenu .data string offsets |
| wrAnimal | AllocateAnimalMatrixMemory | 8 | struct | 8 | 0x160 | 1 | 2026-11-23 | data-blocked |  | wrAnimal .data not split |
| wrMainMenu | MainMenuApplySubmenuSelection | 11 | struct | 11 | 0x2B4 | 1 | 2026-11-23 | data-blocked |  | wrMainMenu .data not split (string pool offsets) |
| wrAnimal | InitAnimalsFromAnimalBuoys | 19 | struct | 18 | 0x198 | 1 | 2026-11-23 | data-blocked |  | wrAnimal .data not split |
| wrAnimal | UpdateObjectAnimal | 21 | struct | 21 | 0x6DC | 1 | 2026-11-23 | data-blocked |  | wrAnimal .data not split |
| wrSpatialSound | UpdateSoundSpatialization | 16 | struct | 2 | 0x354 | 2 | 2026-11-23 | improved |  | inst/pan registers swapped, 2 lines besides |
| wrRaceSfx | CalcPositionalSfxParamsMaybe_8003b16c | 9 | regs |  | 0x320 | 2 | 2026-11-23 | improved |  | registers only |
| wrAudioVisualizer | AudioVisualizerInit | 12 | regs |  | 0x28C | 2 | 2026-11-23 | improved | texel-copy-loop | registers only, GetTexel colouring |
| wrStatus | DrawTimeAttackRaceHUD | 3 | regs |  | 0x5DC | 2 | 2026-11-23 | stuck | buoy-miss-slide-reload | registers only: index reg of lbl_802E3794 |
| wrRaceSfx | EvalSfxCurve | 13 | regs |  | 0x150 | 2 | 2026-11-23 | stuck |  | registers or scheduling only |
| wrhudmap | DrawMiniMap | 17 | regs |  | 0x6BC | 2 | 2026-11-23 | stuck |  | registers or scheduling only |
| wrAudioVisualizer | AudioVisualizerUpdateBlurWaveform | 128 | struct | 19 | 0x2B8 | 2 | 2026-11-23 | stuck | blur-loops | registers, below pointer induction |
| wrCollision | InitStaticCollisionFromEnvFile | 21 | struct | 21 | 0x148 | 2 | 2026-11-23 | stuck |  | TODO in the source |
| wrEffects | SpawnRetireSplashParticles | 64 | struct | 37 | 0x290 | 2 | 2026-11-23 | stuck |  | TODO in the source |
