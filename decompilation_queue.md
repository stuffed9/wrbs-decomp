# Decompilation queue

The nonmatching game functions, with how often each was attempted, so that a session doesn't start on the same hard functions as the last one.
It is written by `tools/decomp_queue.py` (see its docstring and the `decomp-queue` skill): don't edit the table by hand, use `record`.
`wrong` is the count of wrong asm lines with symbol names masked, `kind` and `left` are those of `tools/near_misses.py` (`left`: for `struct`, the lines still wrong with registers and `r1` offsets masked).
`status`: `open` (not tried, or worth another try), `improved` (the last attempt lowered the count), `stuck` (no new idea left), `data-blocked` (only data differs, such as pool offsets or labels, until the unit's data is split).
The reasons a function doesn't match go in the `TODO` above it in the source, not in `note`.

87 functions: 0 open, 21 improved, 66 stuck, 0 data-blocked.

| unit | function | wrong | kind | left | size | attempts | last | status | group | note |
|---|---|---|---|---|---|---|---|---|---|---|
| wrCamera | UpdateCameraInputAndTargets | 33 | struct | 17 | 0x650 | 4 | 2026-12-03 | stuck |  | lfsu/CSE of &CamYFollowCurves, not one whatif decision |
| image | LoadMenuSprite | 67 | struct | 18 | 0x2BC | 4 | 2026-12-01 | stuck |  | guard compares i; not the call-argument/deeper-loop rule |
| wrjetskidraw | DrawJetSkiCloseCam | 18 | regs |  | 0x734 | 4 | 2026-12-04 | stuck |  | registers only, objects 2-4 loop; setupDL without dl gives the registers but loses an addi |
| wrReplay | UpdateCameraMode13 | 183 | struct | 44 | 0x92C | 4 | 2026-12-01 | stuck |  | weight product trees differ in the original; not a store or call |
| wave | UpdateJetSkiWake | 245 | struct | 44 | 0x1254 | 4 | 2026-12-01 | stuck |  | registers only; first border loop's scheduling follows its registers |
| wrMain | main | 60 | struct | 56 | 0x600 | 4 | 2026-12-01 | stuck |  | NextGameState reload after the join; no new lead |
| wave | WavePatchInit | 77 | regs |  | 0x948 | 4 | 2026-12-01 | stuck |  | registers only |
| wrTutorial | ShowTutorialControlHints | 11 | struct | 2 | 0xFC | 5 | 2026-12-04 | improved |  | registers plus one lbzu (alpha pointer local) |
| wave | UpdateWaveZones | 45 | struct | 2 | 0xA8C | 5 | 2026-12-04 | improved |  | registers: preheader sched pick plus the column/row/damping loops |
| wrAnimData | BuildFallenPose | 150 | struct | 2 | 0x2500 | 5 | 2026-12-01 | improved |  | registers only (skeleton r30 vs r23, slot r29 vs r30); first lfs order |
| wave | WavePatch_AddOceanHeights | 86 | struct | 4 | 0x400 | 5 | 2026-12-02 | improved |  | registers: patch r29, n r30, base r31; crest tint |
| wrAnim | SolveKneesMaybe | 13 | struct | 4 | 0x5AC | 5 | 2026-12-04 | improved |  | 33 to 13: first block only, lengths loaded in another order; frame right |
| wrRaceLogic | UpdatePlayerStuntModeProgress | 68 | struct | 4 | 0x152C | 5 | 2026-12-04 | improved |  | registers; fmr in LineCrossFracMs d2 abs, bonus-arg extsh, sqrtf slot |
| waveBG | WaveBGDrawVariantC | 24 | struct | 6 | 0xECC | 5 | 2026-12-04 | improved |  | progress written out + PAD_STACK(4): frame right, 6 with registers masked; li 0; add. test and extsh. left |
| wrStream | AdpDecodeStereo | 7 | regs |  | 0x178 | 5 | 2026-12-04 | improved |  | registers only (header byte loaded into the local, not r0 then extsb) |
| wrCourse | DrawSprites | 10 | regs |  | 0x98C | 5 | 2026-12-04 | improved |  | registers only: dist2 (IR CSE) coloured after the scale chain |
| wrResult | DrawChampionshipResultsVariant | 20 | regs |  | 0x524 | 5 | 2026-12-01 | improved |  | registers only: two swaps, no declaration order fixes them |
| wrGroundTracks | UpdateJetSkiGroundTracks | 155 | struct | 28 | 0xB08 | 5 | 2026-12-04 | improved |  | frame 0x10 too big plus registers; float test fixed |
| wrAudioVisualizer | AudioVisualizerDrawTexturedSpan | 69 | regs |  | 0x1F0 | 5 | 2026-12-03 | improved |  | registers only (out r3 vs r31), frame right |
| wave | WavePatch_ComputeNormals | 65 | struct | 1 | 0x18C | 5 | 2026-12-04 | stuck | temp-numbered-later | registers only; colouring graph differs |
| waveDraw | AddWaterClipTevStages | 25 | struct | 1 | 0x1D4 | 5 | 2026-12-04 | stuck | temp-numbered-later | registers only; GXTevStageID s lead gives 10 with invented locals |
| wrRaceLogic | AwardStuntTurboMaybe | 8 | struct | 1 | 0x7DC | 5 | 2026-12-04 | stuck |  | registers only, cancan mr; reusing anim for turbo frames matches (fakematch, not kept) |
| wrCollision | InitWallCollisionGrid | 2 | regs |  | 0x34 | 5 | 2026-11-30 | stuck |  | registers only: one GPR |
| wrSndArchive | LoadSndFileAsync | 2 | regs |  | 0x134 | 5 | 2026-11-30 | stuck |  | prologue copy of name |
| wrMainMenu | CourseSelectCycleCourse | 2 | regs |  | 0x13C | 5 | 2026-12-04 | stuck |  | registers only: inDifficulty interference (r12) |
| wrCourseCull | IsCullCellInFrustum | 6 | struct | 2 | 0x274 | 5 | 2026-12-01 | stuck |  | minX/minZ propagated into maxX/maxZ, 2 fmr; AABB3 bounds removes them but miscolours |
| binView | loadBinScene | 18 | struct | 2 | 0x2A0 | 5 | 2026-12-04 | stuck |  | registers only: size/string base r30/r29 |
| wrAmbientSfx | LoadCourseSrmData | 13 | struct | 2 | 0x2D4 | 5 | 2026-12-01 | stuck |  | registers + schedule; pointer loads can't be split by type |
| waveJetSkiShadow | DrawJetSkiShadow | 2 | frame |  | 0x84C | 5 | 2026-12-04 | stuck |  | frame only: sqrtf slot 0x34 vs 0x38, needs one hoisted loop temp fewer |
| wrRiderStuntPose | LeanRiderPoseBySlipMaybe | 68 | struct | 2 | 0xBA4 | 5 | 2026-12-04 | stuck |  | registers only: lean/moveZ swap, arm webs |
| binView | SetMaterialTevStages | 2 | regs |  | 0xE2C | 5 | 2026-12-04 | stuck |  | registers only: env bit r4 vs r0, one pre-colouring scheduler pick |
| wrBuoy | BuildProgressGates | 3 | struct | 3 | 0x23C | 5 | 2026-12-04 | stuck |  | 3 lines: .x/.z store addressing, address addi folded into stfsu |
| wave | UpdateOceanRippleSim | 3 | regs |  | 0x80C | 5 | 2026-12-04 | stuck |  | registers only: one unrolled diff r27/r28 |
| wrAnimal | RegisterAnimalPrisms | 4 | regs |  | 0x164 | 5 | 2026-12-04 | stuck | temp-numbered-later | registers only: type needs a second read in its block; only an invented copy matches |
| wrMemCard | DrawMemCardMessageBox | 24 | struct | 4 | 0x1FC | 5 | 2026-12-04 | stuck |  | registers only; the whatif pick can't happen in our dependence graph, the original's graph differs |
| wrAudioVisualizer | FFTStereo | 66 | struct | 4 | 0x284 | 5 | 2026-12-04 | stuck |  | registers only, plus the first swap's temp slot |
| wrjetski | ReseedHullIfMisoriented | 4 | struct | 4 | 0x454 | 5 | 2026-11-30 | stuck |  | 2 loads a slot off, first pass |
| wrMainMenu | DrawMultiplayerCharSelectPickPanel | 4 | regs |  | 0x478 | 5 | 2026-12-04 | stuck |  | registers only, 4 lines: labelX/labelY swap |
| wave | WaveLinearizeTexData | 327 | struct | 4 | 0x4B4 | 5 | 2026-12-04 | stuck |  | registers only, i in r23; graph differs |
| wrCourse | InitCourseNST | 4 | struct | 4 | 0xF98 | 5 | 2026-12-04 | stuck |  | spilled-k reload reg (r0 vs r3), k-loop end scheduling |
| wrSetCourse | AddCourseOutBuoys_ByDifficulty | 51 | struct | 5 | 0x150 | 5 | 2026-12-04 | stuck |  | registers only (5 masked): CourseDifficulty/CourseId CSE temps must be coloured first |
| wrRiderStuntPose | BendLegForLeanMaybe | 5 | regs |  | 0x2A0 | 5 | 2026-12-04 | stuck |  | registers only: dx/e.x swap f28/f31; k*dx for x only matches (fakematch) |
| wrjetski | GetJetSkiStartMatrix | 5 | regs |  | 0x600 | 5 | 2026-11-30 | stuck |  | index/base swapped volatile regs |
| wrjetskidraw | UpdateJetSkiLodsAndViewMatrices | 5 | struct | 5 | 0xA0C | 5 | 2026-12-04 | stuck |  | frame layout only; inline reflection helper fixes the frame, loop counter regs then off (11) |
| wrAnim | PinLeftFootToPoseAtLowSpeedMaybe | 6 | regs |  | 0x114 | 5 | 2026-12-04 | stuck |  | registers only: x/y f7/f8, right-operand-first CSE temp order |
| wrMainMenu | GetCourseMovieFilePath | 16 | struct | 6 | 0x1C4 | 5 | 2026-12-04 | stuck |  | lwzx vs add+lwz (3 lookups) plus one register at the top; a dead read gives lwzx but changes the string numbering |
| wrAudioVisualizer | AudioVisualizerDrawTexturedQuad | 6 | regs |  | 0x35C | 5 | 2026-12-04 | stuck |  | registers only: setup loads r17-r19 |
| wrMainMenu | PickWeatherVariantPerCourse | 51 | struct | 7 | 0x1FC | 5 | 2026-12-04 | stuck |  | extsh of race before the memset; the kept copies are stand-ins |
| wrRider | SolveHandlebarPoleJointsMaybe | 72 | struct | 7 | 0x534 | 5 | 2026-12-04 | stuck |  | float registers; m products vs dx/dy/dz generation-order tie (7 masked) |
| wrMainMenu | RecordsCycleCourse | 25 | struct | 8 | 0xC4 | 5 | 2026-12-04 | stuck |  | registers only; kept copy is a stand-in for an extra live value |
| wrReplay | InitReplayCameraShotsMaybe_800253d4 | 9 | regs |  | 0xAE4 | 5 | 2026-12-04 | stuck |  | registers only; the whatif pick can't happen in our dependence graph, the original's graph differs |
| wrMemCard | VerifyAndRepairCardSaveFile | 46 | struct | 9 | 0xF3C | 5 | 2026-11-30 | stuck |  | registers, extra copy; frame: unrolled loop's i slot |
| wrResult | RaceResultsScreenInit | 26 | struct | 10 | 0x680 | 5 | 2026-12-03 | stuck |  | [3u] gives 16; r28 (&ChampionshipCareerPoints across a call) unexplained |
| wrjetskishadow | RenderP1JetSkiShadowTexture | 10 | regs |  | 0x794 | 5 | 2026-12-04 | stuck |  | registers only (r28-r30 rotation in the last draw loop) |
| wrReplay | UpdateCameraShotsAndProjection | 12 | regs |  | 0xB18 | 5 | 2026-12-01 | stuck |  | registers only; (int) cast on the window index matches, no natural spelling |
| wrCollision | InitTerrainCollisionGrid | 15 | struct | 13 | 0x50 | 5 | 2026-12-04 | stuck |  | lis scheduled early; 15 masked, 13 with registers masked |
| wrRaceSfx | EvalSfxCurve | 13 | regs |  | 0x150 | 5 | 2026-11-30 | stuck |  | see TODO |
| wrAudioVisualizer | AudioVisualizerDrawLine | 79 | struct | 13 | 0x1B8 | 5 | 2026-12-04 | stuck |  | registers only; the loop count stays live through its loop in the original, no spelling found |
| wrCollision | CollideProbeWithCourseOutBuoys | 30 | struct | 16 | 0x2C0 | 5 | 2026-12-01 | stuck |  | fmr on sqrtf paths only; sum needs an earlier web of its variable |
| wrStatus | DrawTurboHUD | 17 | regs |  | 0x374 | 5 | 2026-11-29 | stuck | turbo-smoothing | StepToward inline; registers only: player r28 vs r29 |
| wrWeather | DrawSunLensFlare | 17 | regs |  | 0x5A8 | 5 | 2026-12-04 | stuck |  | registers only, step order right; strength-reduced ptrs coloured before dist/alpha |
| wrhudmap | DrawMiniMap | 17 | regs |  | 0x6BC | 5 | 2026-12-04 | stuck |  | float registers only; a real generation-order tie, which no single expression can give |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeIn | 28 | struct | 21 | 0xA14 | 5 | 2026-12-03 | stuck | day-table-fades | preheader: spill-round colouring (address vs x reloads), see TODO |
| waveBG | WaveBGSimulateRippleGrid | 30 | regs |  | 0x7DC | 5 | 2026-12-04 | stuck |  | registers only (row pass); PAD_STACK(8) unexplained |
| wave | WaveGenInit | 96 | struct | 4 | 0x139C | 6 | 2026-12-03 | improved |  | registers only, first-loop scheduling (corner args inline) |
| wrAnimData | BuildHoldOnPose | 246 | struct | 12 | 0x2048 | 6 | 2026-12-03 | improved |  | fwd fmr + right-leg lenSq fmr + upDir.z reload + mx/sx sched tie + anim r25/r26; float regs |
| wrCollision | CheckCollisionWithBreakables | 19 | regs |  | 0xC2C | 6 | 2026-12-04 | improved |  | registers only (kind 4 px/py/pz/dist rotation); 19 masked, 0 with registers masked |
| wrEffects | UpdateJetSkiSprayParticles | 64 | struct | 27 | 0x1D10 | 6 | 2026-12-03 | improved |  | registers + preheader hoist order; screen box structure right |
| waveBG | WaveBGUpdateLoadingScreen | 44 | regs |  | 0x72C | 6 | 2026-12-04 | improved |  | registers only: (void)x dead read keeps ring x (104 to 44); clamp temps and dy left |
| wrMainMenu | CourseSelectMultiplayerUpdate | 2 | struct | 2 | 0x58C | 6 | 2026-12-04 | stuck |  | 2 masked: the early 0.0f load kept in f0; whatif finds no decision |
| wrSound | InitSound | 23 | struct | 3 | 0x1DC | 6 | 2026-12-04 | stuck |  | outputMode is a temp in the original; ternary gives the body but one saved register fewer |
| wrMainMenu | DrawCharacterSelect | 6 | struct | 4 | 0x4B4 | 6 | 2026-12-03 | stuck |  | PAD_STACK(12) = any single-use named local; 1 register |
| waveBG | WaveBGDrawVariantA | 159 | struct | 4 | 0x1244 | 6 | 2026-12-04 | stuck |  | registers only (80 GPR values); 4 masked lines in the inner-loop preheader |
| binView | SetAnimatedMaterialTextures | 12 | struct | 6 | 0x5A0 | 6 | 2026-12-03 | stuck |  | lhzx comes from the backend, not the IR; add in saved regs unexplained |
| wrRaceLogic | UpdateRaceLogic | 232 | struct | 7 | 0x13C8 | 6 | 2026-12-04 | stuck |  | registers only, pool base r31 |
| waveBG | WaveBG_AddRippleFromTexture | 8 | regs |  | 0x210 | 6 | 2026-12-04 | stuck |  | registers only: gx and the texel row swap r10/r11 |
| wrParticleTypes | DrawTumblingParticles | 26 | struct | 11 | 0x348 | 6 | 2026-12-01 | stuck |  | unknown if-body; original reads particles[i] first in MTXRotRad's args |
| wrTutorial | SetupTutorialMenuScreenSprites | 14 | regs |  | 0x7F8 | 6 | 2026-12-04 | stuck |  | registers only; n + (n - 1) bound fixes regs but gives add;subi |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeOut | 28 | struct | 21 | 0xA3C | 6 | 2026-12-03 | stuck | day-table-fades | preheader: spill-round colouring (address vs x reloads), see TODO |
| wrRiderStuntPose | BuildStandingPose | 152 | struct | 33 | 0x86C | 6 | 2026-12-03 | stuck |  | registers only; frame pad explained (Vec pelvis + numTracks); track needs numbering between animFrame webs and CSE temps |
| wrRaceLogic | UpdatePlayerRaceProgress | 422 | struct | 48 | 0x1700 | 6 | 2026-12-03 | stuck |  | frame 0x48 short (kinds known, not which) + registers |
| wrEffects | UpdateJetSkiNozzleJet | 108 | struct | 6 | 0x8A0 | 7 | 2026-12-03 | improved |  | volatile FPRs in widening, PAD_STACK(0x14) |
| wave | BuildWavePatchGrid | 180 | struct | 46 | 0xA20 | 7 | 2026-12-03 | improved |  | scheduling only: setup tie startX/z, first vertex loads, z+=64 vs row++; frame matches |
| wrRiderPose | BuildRegularPose | 244 | struct | 52 | 0x319C | 7 | 2026-12-03 | improved |  | frame right; colouring drives sched after bob call and hips, 52 masked |
| wrRiderStuntPose | BuildHandstandPose | 301 | struct | 71 | 0xFCC | 7 | 2026-12-03 | improved |  | elbow-block scheduling and jetSki/handstand/animData/nextFrame regs left |
| waveDraw | WavePatch_ComputeRefractionTexCoordsAndTangents | 88 | struct | 58 | 0x9DC | 7 | 2026-12-03 | stuck |  | setup after sinf: viewport load on critical path; halfW block regs only; loop tie |
| waveDraw | WavePatch_ComputeWaterReflectionTexCoords | 93 | struct | 71 | 0x4EC | 7 | 2026-12-03 | stuck |  | setup: window-index lha loses a height tie (needs a coalesced dependent); loop float regs |
