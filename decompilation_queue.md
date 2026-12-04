# Decompilation queue

The nonmatching game functions, with how often each was attempted, so that a session doesn't start on the same hard functions as the last one.
It is written by `tools/decomp_queue.py` (see its docstring and the `decomp-queue` skill): don't edit the table by hand, use `record`.
`wrong` is the count of wrong asm lines with symbol names masked, `kind` and `left` are those of `tools/near_misses.py` (`left`: for `struct`, the lines still wrong with registers and `r1` offsets masked).
`status`: `open` (not tried, or worth another try), `improved` (the last attempt lowered the count), `stuck` (no new idea left), `data-blocked` (only data differs, such as pool offsets or labels, until the unit's data is split).
The reasons a function doesn't match go in the `TODO` above it in the source, not in `note`.

81 functions: 0 open, 14 improved, 67 stuck, 0 data-blocked.

| unit | function | wrong | kind | left | size | attempts | last | status | group | note |
|---|---|---|---|---|---|---|---|---|---|---|
| binView | SetMaterialTevStages | 2 | regs |  | 0xE2C | 5 | 2026-12-04 | stuck |  | registers only: env bit r4 vs r0, one pre-colouring scheduler pick |
| wave | UpdateOceanRippleSim | 3 | regs |  | 0x80C | 5 | 2026-12-04 | stuck |  | registers only: one unrolled diff r27/r28 |
| wrMemCard | DrawMemCardMessageBox | 24 | struct | 4 | 0x1FC | 5 | 2026-12-04 | stuck |  | registers only; the whatif pick can't happen in our dependence graph, the original's graph differs |
| wrjetski | ReseedHullIfMisoriented | 4 | struct | 4 | 0x454 | 5 | 2026-11-30 | stuck |  | 2 loads a slot off, first pass |
| wrMainMenu | DrawMultiplayerCharSelectPickPanel | 4 | regs |  | 0x478 | 5 | 2026-12-04 | stuck |  | registers only, 4 lines: labelX/labelY swap |
| wrSetCourse | AddCourseOutBuoys_ByDifficulty | 51 | struct | 5 | 0x150 | 5 | 2026-12-04 | stuck |  | registers only (5 masked): CourseDifficulty/CourseId CSE temps must be coloured first |
| wrjetski | GetJetSkiStartMatrix | 5 | regs |  | 0x600 | 5 | 2026-11-30 | stuck |  | index/base swapped volatile regs |
| wrMainMenu | GetCourseMovieFilePath | 16 | struct | 6 | 0x1C4 | 5 | 2026-12-04 | stuck |  | lwzx vs add+lwz (3 lookups) plus one register at the top; a dead read gives lwzx but changes the string numbering |
| wrMainMenu | PickWeatherVariantPerCourse | 51 | struct | 7 | 0x1FC | 5 | 2026-12-04 | stuck |  | extsh of race before the memset; the kept copies are stand-ins |
| wrReplay | InitReplayCameraShotsMaybe_800253d4 | 9 | regs |  | 0xAE4 | 5 | 2026-12-04 | stuck |  | registers only; the whatif pick can't happen in our dependence graph, the original's graph differs |
| wrMemCard | VerifyAndRepairCardSaveFile | 46 | struct | 9 | 0xF3C | 5 | 2026-11-30 | stuck |  | registers, extra copy; frame: unrolled loop's i slot |
| wrjetskishadow | RenderP1JetSkiShadowTexture | 10 | regs |  | 0x794 | 5 | 2026-12-04 | stuck |  | registers only (r28-r30 rotation in the last draw loop) |
| wrCollision | InitTerrainCollisionGrid | 15 | struct | 13 | 0x50 | 5 | 2026-12-04 | stuck |  | lis scheduled early; 15 masked, 13 with registers masked |
| wrRaceSfx | EvalSfxCurve | 13 | regs |  | 0x150 | 5 | 2026-11-30 | stuck |  | see TODO |
| wrAudioVisualizer | AudioVisualizerDrawLine | 79 | struct | 13 | 0x1B8 | 5 | 2026-12-04 | stuck |  | registers only; the loop count stays live through its loop in the original, no spelling found |
| wrCollision | CollideProbeWithCourseOutBuoys | 30 | struct | 16 | 0x2C0 | 5 | 2026-12-01 | stuck |  | fmr on sqrtf paths only; sum needs an earlier web of its variable |
| wrStatus | DrawTurboHUD | 17 | regs |  | 0x374 | 5 | 2026-11-29 | stuck | turbo-smoothing | StepToward inline; registers only: player r28 vs r29 |
| wrWeather | DrawSunLensFlare | 17 | regs |  | 0x5A8 | 5 | 2026-12-04 | stuck |  | registers only, step order right; strength-reduced ptrs coloured before dist/alpha |
| wrCamera | UpdateCameraInputAndTargets | 33 | struct | 17 | 0x650 | 5 | 2026-12-04 | stuck |  | lfsu: orig shares &CamYFollowCurves via backend VN, not IR CSE |
| wrhudmap | DrawMiniMap | 17 | regs |  | 0x6BC | 5 | 2026-12-04 | stuck |  | float registers only; a real generation-order tie, which no single expression can give |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeIn | 28 | struct | 21 | 0xA14 | 5 | 2026-12-03 | stuck | day-table-fades | preheader: spill-round colouring (address vs x reloads), see TODO |
| waveBG | WaveBGSimulateRippleGrid | 30 | regs |  | 0x7DC | 5 | 2026-12-04 | stuck |  | registers only (row pass); PAD_STACK(8) unexplained |
| wrReplay | UpdateCameraMode13 | 183 | struct | 44 | 0x92C | 5 | 2026-12-04 | stuck |  | pos/cur weight trees same before CSE, orig reuses only u*u, 3s, b2, b3; cause in Mode13, not GetCubicBezier |
| wave | UpdateJetSkiWake | 245 | struct | 44 | 0x1254 | 5 | 2026-12-04 | stuck |  | registers only; border loop's zero needs a reg other than r0 |
| wrMain | main | 60 | struct | 56 | 0x600 | 5 | 2026-12-04 | stuck |  | RACE/REPLAY NextGameState reload needs an IR kill with no natural spelling; rest is dtk relocations |
| wave | WavePatchInit | 77 | regs |  | 0x948 | 5 | 2026-12-04 | stuck |  | registers only; no new idea |
| wrAudioVisualizer | AudioVisualizerDrawTexturedSpan | 2 | struct | 1 | 0x1F0 | 6 | 2026-12-04 | improved |  | one copy left: out copied into the loop pointer, original adds x straight in |
| wave | UpdateWaveZones | 33 | struct | 2 | 0xA8C | 6 | 2026-12-04 | improved |  | registers: preheader andc sched pick, column and row loops |
| wrGroundTracks | UpdateJetSkiGroundTracks | 129 | struct | 2 | 0xB08 | 6 | 2026-12-04 | improved |  | frame right; registers only + test 8's li/addi zero copies (mixed if/ternary tests kept for the frame) |
| wrRaceLogic | UpdatePlayerStuntModeProgress | 39 | struct | 3 | 0x152C | 6 | 2026-12-04 | improved |  | registers; extsh on bonus arg, sqrtf slot one word low; PAD_STACK(16) after inline removed |
| wave | WaveGenInit | 96 | struct | 4 | 0x139C | 6 | 2026-12-03 | improved |  | registers only, first-loop scheduling (corner args inline) |
| wrAnimData | BuildHoldOnPose | 246 | struct | 12 | 0x2048 | 6 | 2026-12-03 | improved |  | fwd fmr + right-leg lenSq fmr + upDir.z reload + mx/sx sched tie + anim r25/r26; float regs |
| wrCollision | CheckCollisionWithBreakables | 19 | regs |  | 0xC2C | 6 | 2026-12-04 | improved |  | registers only (kind 4 px/py/pz/dist rotation); 19 masked, 0 with registers masked |
| wrEffects | UpdateJetSkiSprayParticles | 64 | struct | 27 | 0x1D10 | 6 | 2026-12-03 | improved |  | registers + preheader hoist order; screen box structure right |
| waveBG | WaveBGUpdateLoadingScreen | 44 | regs |  | 0x72C | 6 | 2026-12-04 | improved |  | registers only: (void)x dead read keeps ring x (104 to 44); clamp temps and dy left |
| wave | WavePatch_ComputeNormals | 65 | struct | 1 | 0x18C | 6 | 2026-12-04 | stuck |  | registers only; colouring graph differs |
| waveDraw | AddWaterClipTevStages | 25 | struct | 1 | 0x1D4 | 6 | 2026-12-04 | stuck |  | registers only: original zero-extends stage at entry (clrlwi r31) where ours copies it |
| wrRaceLogic | AwardStuntTurboMaybe | 8 | struct | 1 | 0x7DC | 6 | 2026-12-04 | stuck |  | registers only, cancan mr |
| wrCollision | InitWallCollisionGrid | 2 | regs |  | 0x34 | 6 | 2026-12-04 | stuck | extra-live-value | registers only: a hidden value in r4 lives across the prims and lists loads |
| wrTutorial | ShowTutorialControlHints | 11 | struct | 2 | 0xFC | 6 | 2026-12-04 | stuck |  | registers plus lbzu: IR propagates alpha into the load; x/index numbering too |
| wrSndArchive | LoadSndFileAsync | 2 | regs |  | 0x134 | 6 | 2026-12-04 | stuck |  | prologue copy of name first, original last: must be a body assignment into a later variable |
| wrMainMenu | CourseSelectCycleCourse | 2 | regs |  | 0x13C | 6 | 2026-12-04 | stuck | extra-live-value | registers only (r12): extra neighbour deleted by the peephole after colouring; only a long long fakematch gives it |
| wrCourseCull | IsCullCellInFrustum | 6 | struct | 2 | 0x274 | 6 | 2026-12-04 | stuck |  | minX/minZ expressions propagated into maxX/maxZ, 2 fmr; no natural second read in block 1 |
| binView | loadBinScene | 18 | struct | 2 | 0x2A0 | 6 | 2026-12-04 | stuck |  | registers only: size/string base r30/r29; 2nd loop's i needs a number between params |
| wrAmbientSfx | LoadCourseSrmData | 13 | struct | 2 | 0x2D4 | 6 | 2026-12-04 | stuck |  | registers + schedule; the shared node is the pointer load itself, no cast or local splits it |
| wrMainMenu | CourseSelectMultiplayerUpdate | 2 | struct | 2 | 0x58C | 6 | 2026-12-04 | stuck |  | 2 masked: the early 0.0f load kept in f0; whatif finds no decision |
| waveJetSkiShadow | DrawJetSkiShadow | 2 | frame |  | 0x84C | 6 | 2026-12-04 | stuck |  | frame only: sqrtf slot 0x34 vs 0x38; the two hoisted unroll temps can't be reduced to one by spelling |
| wrRiderStuntPose | LeanRiderPoseBySlipMaybe | 68 | struct | 2 | 0xBA4 | 6 | 2026-12-04 | stuck |  | registers only: lean wants a local's number (only a same-type copy fakematch gives it) |
| wrAnimData | BuildFallenPose | 150 | struct | 2 | 0x2500 | 6 | 2026-12-04 | stuck |  | registers only: skeleton must be numbered after the lookup's mulli temp; first lfs order |
| wrSound | InitSound | 23 | struct | 3 | 0x1DC | 6 | 2026-12-04 | stuck |  | outputMode is a temp in the original; ternary gives the body but one saved register fewer |
| wrBuoy | BuildProgressGates | 3 | struct | 3 | 0x23C | 6 | 2026-12-04 | stuck |  | stfsu fold on .x; three unrelated whatif reversals each match (numbering at the peephole) |
| wrAnimal | RegisterAnimalPrisms | 4 | regs |  | 0x164 | 6 | 2026-12-04 | stuck |  | registers only: type load goes into the type*56 CSE in IR pass 2; only an invented copy does that |
| wrAudioVisualizer | FFTStereo | 66 | struct | 4 | 0x284 | 6 | 2026-12-04 | stuck |  | registers only, plus the first swap's temp slot (swap temps look like later webs of one variable) |
| wave | WaveLinearizeTexData | 327 | struct | 4 | 0x4B4 | 6 | 2026-12-04 | stuck |  | 4 structural lines + registers; width spread over many registers |
| wrMainMenu | DrawCharacterSelect | 6 | struct | 4 | 0x4B4 | 6 | 2026-12-03 | stuck |  | PAD_STACK(12) = any single-use named local; 1 register |
| wrCourse | InitCourseNST | 4 | struct | 4 | 0xF98 | 6 | 2026-12-04 | stuck | extra-live-value | spilled k's reload gets r0, not r3: needs a use that can't take r0 or a value beside it |
| waveBG | WaveBGDrawVariantA | 159 | struct | 4 | 0x1244 | 6 | 2026-12-04 | stuck |  | registers only (80 GPR values); 4 masked lines in the inner-loop preheader |
| wrRiderStuntPose | BendLegForLeanMaybe | 5 | regs |  | 0x2A0 | 6 | 2026-12-04 | stuck |  | registers only: dx/e.x CSE temps created in the wrong order; no statement order fixes it |
| wrjetskidraw | UpdateJetSkiLodsAndViewMatrices | 5 | struct | 5 | 0xA0C | 6 | 2026-12-04 | stuck |  | frame layout only; block-scope m/t don't move slots |
| wrAnim | PinLeftFootToPoseAtLowSpeedMaybe | 6 | regs |  | 0x114 | 6 | 2026-12-04 | stuck |  | registers only: x/y f7/f8, CSE temp creation order |
| wrAudioVisualizer | AudioVisualizerDrawTexturedQuad | 6 | regs |  | 0x35C | 6 | 2026-12-04 | stuck |  | registers only: setup loads r17-r19; order already right, numbering |
| binView | SetAnimatedMaterialTextures | 12 | struct | 6 | 0x5A0 | 6 | 2026-12-03 | stuck |  | lhzx comes from the backend, not the IR; add in saved regs unexplained |
| wrStream | AdpDecodeStereo | 7 | regs |  | 0x178 | 6 | 2026-12-04 | stuck |  | registers only; orig keeps header byte in an unpropagated s8 local (whatif), no natural spelling |
| wrRider | SolveHandlebarPoleJointsMaybe | 72 | struct | 7 | 0x534 | 6 | 2026-12-04 | stuck |  | float registers; greedy whatif gains 1 line per step, propagation not the cause |
| wrRaceLogic | UpdateRaceLogic | 232 | struct | 7 | 0x13C8 | 6 | 2026-12-04 | stuck |  | registers only, pool base r31 |
| wrMainMenu | RecordsCycleCourse | 25 | struct | 8 | 0xC4 | 6 | 2026-12-04 | stuck | extra-live-value | registers only; the kept copy of start gets its source's register, so its mr is deleted after colouring |
| waveBG | WaveBG_AddRippleFromTexture | 8 | regs |  | 0x210 | 6 | 2026-12-04 | stuck |  | registers only: gx and the texel row swap r10/r11 |
| wrResult | RaceResultsScreenInit | 26 | struct | 10 | 0x680 | 6 | 2026-12-04 | stuck | ir-cse-not-done | [3u] plus a cast on the index gives 13 (4 masked); r28, r0, r5 unexplained |
| wrParticleTypes | DrawTumblingParticles | 26 | struct | 11 | 0x348 | 6 | 2026-12-01 | stuck |  | unknown if-body; original reads particles[i] first in MTXRotRad's args |
| wrReplay | UpdateCameraShotsAndProjection | 12 | regs |  | 0xB18 | 6 | 2026-12-04 | stuck | ir-cse-not-done | registers only; (int) cast on the viewport index matches (an explicit cast splits the CSE), no natural spelling |
| wrTutorial | SetupTutorialMenuScreenSprites | 14 | regs |  | 0x7F8 | 6 | 2026-12-04 | stuck |  | registers only; n + (n - 1) bound fixes regs but gives add;subi |
| image | LoadMenuSprite | 65 | struct | 16 | 0x2BC | 6 | 2026-12-04 | stuck |  | HudDataFile: a sizes local gives the single load but long-lived values colour first |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeOut | 28 | struct | 21 | 0xA3C | 6 | 2026-12-03 | stuck | day-table-fades | preheader: spill-round colouring (address vs x reloads), see TODO |
| wrRiderStuntPose | BuildStandingPose | 152 | struct | 33 | 0x86C | 6 | 2026-12-03 | stuck |  | registers only; frame pad explained (Vec pelvis + numTracks); track needs numbering between animFrame webs and CSE temps |
| wrEffects | UpdateJetSkiNozzleJet | 108 | struct | 6 | 0x8A0 | 7 | 2026-12-03 | improved |  | volatile FPRs in widening, PAD_STACK(0x14) |
| wave | BuildWavePatchGrid | 180 | struct | 46 | 0xA20 | 7 | 2026-12-03 | improved |  | scheduling only: setup tie startX/z, first vertex loads, z+=64 vs row++; frame matches |
| wrRaceLogic | UpdatePlayerRaceProgress | 401 | struct | 47 | 0x1700 | 7 | 2026-12-04 | improved |  | crossing fraction/side products with dx/dz offsets (optimizecomm); frame 0x50 short + registers |
| wrRiderPose | BuildRegularPose | 244 | struct | 52 | 0x319C | 7 | 2026-12-03 | improved |  | frame right; colouring drives sched after bob call and hips, 52 masked |
| wrRiderStuntPose | BuildHandstandPose | 301 | struct | 71 | 0xFCC | 7 | 2026-12-03 | improved |  | elbow-block scheduling and jetSki/handstand/animData/nextFrame regs left |
| waveDraw | WavePatch_ComputeRefractionTexCoordsAndTangents | 88 | struct | 58 | 0x9DC | 7 | 2026-12-03 | stuck |  | setup after sinf: viewport load on critical path; halfW block regs only; loop tie |
| waveDraw | WavePatch_ComputeWaterReflectionTexCoords | 93 | struct | 71 | 0x4EC | 7 | 2026-12-03 | stuck |  | setup: window-index lha loses a height tie (needs a coalesced dependent); loop float regs |
