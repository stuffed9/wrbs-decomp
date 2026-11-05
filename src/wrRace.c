#include <dolphin.h>
#include <string.h>
#include <placeholder.h>
#include <wr/coursefiles.h>
#include <wr/cpuracerstate.h>
#include <wr/filecontents.h>
#include <wr/gamekind.h>
#include <wr/jetski.h>
#include <wr/racecontext.h>
#include <wr/stuntscore.h>
#include <wr/timerecord.h>

// The race game state: sets up the race from what the menus selected, updates and draws every frame,
// decides when the race is over, and frees everything at the end.

#define DEMO_STATE 2
#define RACE_STATE 5
#define REPLAY_STATE 8
#define OPENING_STATE 9
#define REWARD_STATE 10
#define TUTORIAL_STATE 14

GameKindInfo GameKind = { 1, 1, 1, 3, 0, 0, 5, 3 };

// TODO: no code found that uses these tables; rectangles per window for 2, 3 and 4 players is a guess
s16 lbl_802DFD6C[2][5] = {
    { 0xA, 0xA4, 0x40, 0x40, 0x80 },
    { 0xA, 0x194, 0x40, 0x40, 0x80 },
};
s16 lbl_802DFD80[3][5] = {
    { 0xA, 0xA8, 0x40, 0x40, 0x80 },
    { 0x14A, 0xA8, 0x40, 0x40, 0x80 },
    { 0xAA, 0x198, 0x40, 0x40, 0x80 },
};
s16 lbl_802DFDA0[4][5] = {
    { 0xA, 0xA8, 0x40, 0x40, 0x80 },
    { 0x14A, 0xA8, 0x40, 0x40, 0x80 },
    { 0xA, 0x198, 0x40, 0x40, 0x80 },
    { 0x14A, 0x198, 0x40, 0x40, 0x80 },
};
s16 (*lbl_802DFDC8[3])[5] = { lbl_802DFD6C, lbl_802DFD80, lbl_802DFDA0 };

const s16 ChampionshipPointsPerRank[10] = { 12, 10, 8, 6, 4, 3, 2, 1, 0, 0 };
const s16 ChampionshipQualifyingPoints[3][8] = {
    { 3, 10, 20, 30, 40, 50, 0, 0 },
    { 3, 10, 20, 30, 40, 50, 0, 0 },
    { 3, 10, 20, 30, 40, 50, 0, 0 },
};

extern u8 lbl_80690A08[];
// TODO: only wrMainMenu reads this, so it may belong to wrParticleTypes.c instead
u8* lbl_80690AA8 = lbl_80690A08;
s16 lbl_80690AAC = 5; // 5, 6 or 7 by difficulty
s8 BestChampionshipRank[3] = { -1, -1, -1 };

s16 lbl_80632A70[10][8]; // weather by course and race
s16 lbl_80632B10[3][8]; // finishing rank by difficulty and character
s32 ChampionshipScore[8];
s32 lbl_80632B60[8]; // total time by race
s32 ChampionshipCareerPoints[4];
s32 SavedChampionshipCareerPoints[4];

// Global .sbss comes out in reverse declaration order
s16 ChampionshipPodiumFinishes[3];
s16 WeatherOrRaceIndex;
s16 NumLaps;
s16 RaceControlModeMaybe;
s32 GameStateNonPausedFrameCounter;
s16 EndOfRaceFrameCount;
s16 ChampionshipLost;
s16 lbl_80691864;
s16 KeepCourseDataLoadedMaybe;
s16 lbl_80691860;

extern CourseFiles lbl_802C9FC4[10][21];
extern s16 lbl_802CD2A0[10][3]; // stunt mode weather by course and difficulty
extern RewardCourseFiles lbl_802CD2DC[10][3];
extern FileContents JsrtplusEntryTable[];
extern FileContents lbl_8065CF68[];
extern DVDFileInfo lbl_8065CFA8[];
extern FileContents courseEnvFileContents[];
extern DVDFileInfo courseEnvFileInfo[];
extern u32 jsrtplusFileEntryNum;
extern s32 LoadFileInProgress;

extern JetSki JetSkis[];
extern RaceContext RaceContexts[];
extern CpuRacerState CpuRacerStates[];
extern TimeRecord StuntRecordsNormal[10][3];
extern TimeRecord StuntRecordsHard[10][3];
extern TimeRecord StuntRecordsExpert[10][3];
extern StuntScoreNotification StuntScoreNotifications[];
extern s32 StuntModeScorePlayer1[];
extern CourseSelectDifficultyState CourseSelectStates[3];
extern s16 PlayerCamOverrideMaybe[];
extern u32 ButtonDownBitfield[];
extern void* WavePatchRefractionTexCoordsFunPtr[];
extern Mtx CurViewMtx;

extern s16 GameKind_80690fe6;
extern s16 CourseId;
extern s16 CourseDifficulty;
extern s16 WeatherIndex;
extern s16 IsStuntMode;
extern s16 NumHumanPlayers;
extern s32 NumCharactersInRace;
extern s16 MaxBuoyMisses;
extern s16 UnusedReverseDirectionFlagMaybe;
extern s16 PasswordAcceptedOrDolphinMode;
extern s16 NewBestTimeRank;
extern s16 PlayerWindowToRender;
extern s16 TransitionStateMaybe;
extern s16 MemCardScreenActive;
extern s32 NextGameState;
extern s32 lbl_80690FF0;
extern s32 lbl_80690FEC;
extern s32 lbl_80690FE8;
extern s8 lbl_80690FE4;
extern u32 GameStateFrameCounter;
extern s32 RacePhaseMaybe;
extern char EndOfRacePhase;
extern u32 ScreenTransitionFlags;
extern s32 ScreenTransition;
extern s32 ScreenTransitionNextMenu;
extern s32 ScreenTransitionNextMenuUnusedArg;
extern s32 TutorialPhase;
extern s32 MenuFadeAlpha;
extern s32 ReplayTargetMode;
extern s32 ReplayTargetPlayer;
extern s32 GhostModeMaybe;
extern s32 IsGhostDataLoadedMaybe;
extern s8 WaterReflectionEnabled;
extern s8 lbl_806908B3;
extern s16 lbl_80691100;
extern s16 lbl_80691102;
extern s32 lbl_80691284;
extern s16 lbl_80691460;
extern s16 lbl_8069146A; // the course has deformable objects
extern GXColor lbl_80691DD8;
extern GXColor lbl_8069065C;
extern GXColor lbl_80690660;

int AddMusicTrack(char* filePath);
int FindMusicTrackByPath(char* filePath);
void PlayMusicStream(s32 stream, s32 a, s32 b, s32 flags);
void FadeOutMusic(s32 frames);
void UpdateMusicStream(void);
void LoadSoundStateStack(s32 a, s32 b);
void GetCourseSfxEnvIdsMaybe_8009b9e0(s16 race, s16* waves, s16* weather);
void LoadFileAsync(char* filename, FileContents* dest, DVDFileInfo* fileInfo, DVDCallback callback);
void LoadFileCallback(s32 result, DVDFileInfo* fileInfo);
void CopyFileFragmentFromDVDToSRAM(FileContents* fragment, FileContents* dest, DVDFileInfo* fileInfo, DVDCallback callback);
void SndVolume(s32 a, s32 b, s32 c);
void SndSilence(void);
void ResetSoundQueue(void);
void SetFont(s32 font);
void DrawText(s16 x, s16 y, u32 color, char* str);
void SetEndOfRacePhase(s32 phase);
void SetEndOfRaceCameraShot(s32 shot, s16 player);
void InitReplayCameraShotsMaybe_800253d4(void);
void SelectWindowViewportTable(void);
void LoadDemoData(void);
void LoadWeatherParamsFromARAM(s16 course, s16 weather);
void SetWeather(s16 course, s16 weather);
void InitCourseNST(u8 course);
void InitMultiPlayerBorder(FileContents* file);
void LoadFreeRoamMapTPL(s16 course);
void DrawWater(s16 window);
void DrawRaceHUD(s16 window);
void DrawJetSkiSprayParticles(s32 a);
void DrawJetSkisAllWindows(s16 start, s16 end);
void DrawCloseCamRiderTranslucentAllWindows(s16 start, s16 end);
void UpdateStuntScoreNotifications(s16 player);
void CheckResetRequest(s32 a);
int CheckQuitRaceButtonCombo(void);
int UpdatePauseMenuAndInputsMaybe(void);
int rand(void);

void LCDisable(void);
void HandleDiscError(void);
void BeginFrameGX(void);
void EndFrameAndPresent(void);
void ResetGXDrawState(void);
void Setup2DRenderState(void);
void WaveBGInit(void);
void WaveBGUpdate(void);
void WaveBGDraw(void);
void WaveBGEnd(void);
void InitFreeRoamMap(void);
void InitTutorial(void);
void InitLighthouseEnabled(void);
void InitWaterAndWaves(void);
void InitWaterHeightmapTextures(void);
void InitWaterRendering(void);
void InitBuoysAndCourseObjects(void);
void InitRaceProgressAndScores(void);
void InitAnimalsFromMemInfo(void);
void InitRaceHudState(void);
void InitJetSkis(void);
void InitTimeAttackGhost(void);
void InitCameras(void);
void InitAnimals(void);
void InitJetSkiWaterEffects(void);
void InitFireworks(void);
void InitJetSkiGroundTracks(void);
void InitCpuRacerStates(void);
void InitStartSignal(void);
void InitDeformableObjects(void);
void InitRainDroplets(void);
void WavePatch_ComputeRefractionTexCoordsAndTangents(void);
void WavePatch_ComputeWaterReflectionTexCoords(void);
void InitJetSkiShadow(void);
void InitHudMap(void);
void RewardOverlayInit(void);
void RewardOverlayDraw(void);
void UpdateRaceTutorial(void);
void CommitDeformableObjVerts(void);
void UpdateCpuRacingLineNodes(void);
void UpdateRaceJetSkis(void);
void UpdateTimeAttackGhost(void);
void UpdateCameras(void);
void UpdateCameraShotsAndProjection(void);
void SampleOverlayTexAlphaAtCameras(void);
void UpdateWeatherByLapProgress(void);
void UpdateCourseSceneAndCulling(void);
void UpdateWaterAndWaves(void);
void UpdateRaceLogic(void);
void UpdateCourseObjects(void);
void UpdateAnimals(void);
void SetupWindowViewportAndCamera(void);
void UpdateJetSkiLodsAndViewMatrices(void);
void PrepareManyObjects(void);
void PrepareAnimalsForRender(void);
void UpdateRainDroplets(void);
void UpdateJetSkiWaterEffects(void);
void UpdateFireworks(void);
void UpdateJetSkiGroundTracks(void);
void SkinRiderVertsAllPlayersAfterDrawSync(void);
void SkinRiderVertsPlayer0AfterDrawSync(void);
void UpdateSunVisibility(void);
void UpdateWaterTexGenMatrices(void);
void UpdateDeformableObjVertHeights(void);
void PatchWaveTexFromTexPaletteMaybe_800235cc(void);
void UpdateLighthouseBeam(void);
void UpdateFreeRoamMapIconRotation(void);
void DrawTutorialMenu(void);
void RenderWaterHeightmapToTexture(void);
void RenderP1JetSkiShadowTexture(void);
void DrawWaterReflectionToTexture(void);
void DrawRace_Sky(void);
void DrawFireworks(void);
void DrawCourseGeometry(void);
void DrawJetSkiGroundTracks(void);
void DrawCourseObjects(void);
void DrawAnimals(void);
void DrawDeformableObjsWithoutVtxAlpha(void);
void DrawDeformableObjsWithVtxAlpha(void);
void DrawJetSkis(void);
void DrawJetSkiNozzleJet(void);
void CaptureFramebufferForWaterTransparency(void);
void DrawTimeAttackGhost(void);
void DrawCloseCamRiderTranslucentDeferred(void);
void DrawSprites(void);
void DrawJetSkiWaterEffects(void);
void DrawEnvironmentEffects(void);
void DrawLighthouse(void);
void DrawRainDropletDistortion(void);
void DrawMiniMap(void);
void DrawMultiplayerHUDs(void);
void DrawPauseMenu(void);
void DrawFadeOverlay(void);
void InvokeScreenTransitionFunction(void);
void FreeRaceSounds(void);
void FreeMultiPlayerBorder(void);
void FreeCourseWeatherData(void);
void FreeStartSignal(void);
void FreeDeformableObjects(void);
void FreeCourseNST(void);
void WaveFreeBuffers(void);
void FreeAnimals(void);
void FreeJetSkiWaterEffectsTextures(void);
void FreeFireworks(void);
void FreeJetSkiGroundTracks(void);
void FreeJetSkiMemory(void);
void FreeWaterRenderingBuffers(void);
void FreeRainDroplets(void);
void FreeJumps(void);
void FreeJetSkiShadow(void);
void FreeTutorial(void);
void EndFreeRoamMap(void);
void FreeHudMap(void);
void InitAndLoadAnimals(void);
void LoadJumpsOldFile(void);
void LoadTutorialTPLs(void);
void LoadHudMapTex(void);
void LoadStartSignalFile(void);

void ConfigureRaceCourseAndRules(void);
void InitRaceSessionAndPlayers(void);
void UpdateRaceEnd(void);
void LoadCourseFilesAndRaceAssets(void);

s32 GetWeatherIndexForDifficulty(s16 difficulty, s32 weather) {
    if (difficulty == 2) {
        return weather + 12;
    }
    if (difficulty == 1) {
        return weather + 5;
    }
    // TODO: the only spelling found that gives the extsh and mr, from a permuter hint
    weather = (s16)weather;
    return weather;
}

// Stripped: only its message is left in .data
static void StrippedWeatherCheck(void) { // fabricated
    OSReport("MATCHING WEATHER VARIATION PROBLEM!!!\n");
}

void RaceStateInit(void) {
    s16 waves;
    s16 weather;
    s32 track;
    s16 state;

    GameStateFrameCounter = GameStateNonPausedFrameCounter = 0;
    if (GameKind_80690fe6 != 5) {
        LCDisable();
    }
    lbl_80690FE8 = lbl_80690FEC = 0;
    InitRaceSessionAndPlayers();
    LoadWeatherParamsFromARAM(CourseId, WeatherIndex);
    if (NextGameState != REPLAY_STATE) {
        FadeOutMusic(0);
    }
    LoadSoundStateStack(7, CourseId);

    if (KeepCourseDataLoadedMaybe != 1) {
        GetCourseSfxEnvIdsMaybe_8009b9e0(WeatherOrRaceIndex, &waves, &weather);
        if (NextGameState != REWARD_STATE) {
            if (weather == 2 || weather == 3) {
                if (CourseId == 8) {
                    track = FindMusicTrackByPath("sound/loading3.adp");
                } else if (CourseId == 4 || CourseId == 6) {
                    track = FindMusicTrackByPath("sound/loading6.adp");
                } else if (CourseId == 2) {
                    track = FindMusicTrackByPath("sound/loading9.adp");
                } else {
                    track = FindMusicTrackByPath("sound/loading1.adp");
                }
            } else if (weather == 4) {
                if (CourseId == 8) {
                    track = FindMusicTrackByPath("sound/loading4.adp");
                } else if (CourseId == 4 || CourseId == 6) {
                    track = FindMusicTrackByPath("sound/loading7.adp");
                } else if (CourseId == 2) {
                    track = FindMusicTrackByPath("sound/loadin10.adp");
                } else {
                    track = FindMusicTrackByPath("sound/loading2.adp");
                }
            } else {
                if (CourseId == 8) {
                    track = FindMusicTrackByPath("sound/loading3.adp");
                } else if (CourseId == 4 || CourseId == 6) {
                    track = FindMusicTrackByPath("sound/loading5.adp");
                } else if (CourseId == 2) {
                    track = FindMusicTrackByPath("sound/loading8.adp");
                } else {
                    track = FindMusicTrackByPath("sound/loading.adp");
                }
            }
        } else {
            track = FindMusicTrackByPath("sound/loading.adp");
        }
        if (track < 0) {
            track = AddMusicTrack("sound/loading.adp");
        }
        PlayMusicStream(track, -1, 0, 1);
    }

    if (KeepCourseDataLoadedMaybe != 1) {
        state = NextGameState;
        WaveBGInit();
        memset(courseEnvFileContents, 0, 0x48);
        LoadFileInProgress = 0;
        LoadCourseFilesAndRaceAssets();
        while (LoadFileInProgress != 0) {
            CheckResetRequest(1);
            HandleDiscError();
            BeginFrameGX();
            WaveBGUpdate();
            UpdateMusicStream();
            WaveBGDraw();
            NextGameState = 0;
            EndFrameAndPresent();
            NextGameState = state;
        }
        lbl_80691100 = 1;
        FadeOutMusic(14);
        while (lbl_80691102 != 0) {
            CheckResetRequest(1);
            UpdateMusicStream();
            WaveBGUpdate();
            BeginFrameGX();
            WaveBGDraw();
            ResetGXDrawState();
            NextGameState = 0;
            EndFrameAndPresent();
            NextGameState = state;
        }
        WaveBGEnd();
        if (GameKind_80690fe6 == 4) {
            InitFreeRoamMap();
        }
        if (GameKind_80690fe6 == 5) {
            InitTutorial();
        }
    }

    LoadSoundStateStack(7, CourseId | 0x10000);

    if (NextGameState != OPENING_STATE && (GameKind.kind == 7 || GameKind.kind == 4 || GameKind.kind == 5)) {
        if (JetSkis[0].dolphinMode != 0) {
            lbl_80691284 = 0x1C;
        }
        PlayMusicStream(lbl_80691284, -1, 0, 1);
    }

    if (GameKind_80690fe6 == 3 && KeepCourseDataLoadedMaybe == 0) {
        InitMultiPlayerBorder(&courseEnvFileContents[7]);
    }

    SetWeather(CourseId, WeatherIndex);
    InitLighthouseEnabled();
    InitWaterAndWaves();
    InitWaterHeightmapTextures();
    InitWaterRendering();
    InitCourseNST(CourseId);
    InitBuoysAndCourseObjects();
    InitRaceProgressAndScores();
    InitAnimalsFromMemInfo();
    InitRaceHudState();
    InitJetSkis();
    InitTimeAttackGhost();
    InitCameras();
    InitAnimals();
    InitJetSkiWaterEffects();
    InitFireworks();
    InitJetSkiGroundTracks();
    InitCpuRacerStates();
    InitStartSignal();
    if (GameKind_80690fe6 == 0 && (NextGameState == RACE_STATE || NextGameState == REPLAY_STATE)) {
        lbl_80690FE4 = 0;
    }
    InitDeformableObjects();
    InitRainDroplets();
    WavePatchRefractionTexCoordsFunPtr[0] = WavePatch_ComputeRefractionTexCoordsAndTangents;
    WavePatchRefractionTexCoordsFunPtr[1] = WavePatch_ComputeWaterReflectionTexCoords;
    InitJetSkiShadow();
    InitHudMap();
    if (NextGameState == REWARD_STATE) {
        RewardOverlayInit();
    }

    KeepCourseDataLoadedMaybe = 0;
    switch (GameKind_80690fe6) {
        case 5:
            RaceControlModeMaybe = RacePhaseMaybe = 3;
            break;
        case 4:
        case 7:
            RaceControlModeMaybe = RacePhaseMaybe = 3;
            NumCharactersInRace = 1;
            break;
    }
    GameStateNonPausedFrameCounter = 0;
}

void ConfigureRaceCourseAndRules(void) {
    s16 difficulty;

    IsStuntMode = GameKind_80690fe6 == 2 || lbl_80691460 == 3;
    CourseId = GameKind.course;
    CourseDifficulty = GameKind.difficulty;
    if (PasswordAcceptedOrDolphinMode != 0 && GameKind.kind != 0) {
        WeatherIndex = GameKind.weather;
    } else if (NextGameState == DEMO_STATE) {
        WeatherIndex = GameKind.weather;
    } else if (GameKind_80690fe6 == 4 || GameKind_80690fe6 == 5) {
        WeatherIndex = 20;
    } else if (IsStuntMode != 0) {
        WeatherIndex = lbl_802CD2A0[CourseId][CourseDifficulty];
    } else {
        WeatherIndex = lbl_80632A70[CourseId][WeatherOrRaceIndex];
    }
    if (WeatherIndex >= 21) {
        WeatherIndex = 0;
    }

    difficulty = CourseDifficulty;
    if (difficulty == 0) {
        GameKind.maxBuoyMisses = 5;
        GameKind.numLaps = 3;
        lbl_80690AAC = 5;
    } else if (difficulty == 1) {
        GameKind.maxBuoyMisses = 5;
        GameKind.numLaps = 3;
        lbl_80690AAC = 6;
    } else {
        lbl_80690AAC = 7;
        if (UnusedReverseDirectionFlagMaybe != 0) {
            GameKind.maxBuoyMisses = 5;
            GameKind.numLaps = 3;
        } else {
            GameKind.maxBuoyMisses = 5;
            GameKind.numLaps = 3;
        }
    }
    MaxBuoyMisses = GameKind.maxBuoyMisses;

    if (GameKind.kind == 0) {
        if (lbl_80690FE4 != 0) {
            NumLaps = GameKind.numLaps;
        }
    } else if (IsStuntMode != 0) {
        lbl_806908B3 = 1;
        NumLaps = 1;
        GameKind.numLaps = 1;
    } else {
        NumLaps = GameKind.numLaps;
    }

    if (NextGameState == REWARD_STATE) {
        WeatherIndex = lbl_802CD2DC[CourseId][difficulty].weather;
        if (ChampionshipLost != 0) {
            NumCharactersInRace = 1;
            GameKind.numCharacters = 1;
        } else {
            NumCharactersInRace = 3;
            GameKind.numCharacters = 3;
        }
    }
    GameKind.weather = WeatherIndex;
}

void InitRaceSessionAndPlayers(void) {
    s16 first;
    s16 second;
    s16 third;
    s32 firstColor;
    s32 secondColor;
    s32 thirdColor;
    int i;
    s16 rank;

    if (NextGameState == DEMO_STATE) {
        LoadDemoData();
        KeepCourseDataLoadedMaybe = 0;
    }
    lbl_806908B3 = 1;
    GameKind_80690fe6 = GameKind.kind;
    NumHumanPlayers = GameKind.numPlayers;
    NumCharactersInRace = GameKind_80690fe6 == 3 ? GameKind.numPlayers : GameKind.numCharacters;
    if (GameKind_80690fe6 == 4 && PasswordAcceptedOrDolphinMode != 0) {
        JetSkis[0].dolphinMode = 1;
    } else {
        JetSkis[0].dolphinMode = 0;
    }
    if (KeepCourseDataLoadedMaybe != 1) {
        ConfigureRaceCourseAndRules();
    }
    lbl_80691860 = 0;
    TransitionStateMaybe = -1;
    if (NextGameState == DEMO_STATE) {
        SetEndOfRacePhase(3);
        InitReplayCameraShotsMaybe_800253d4();
    } else {
        if (EndOfRacePhase == 2) {
            SetEndOfRacePhase(3);
        } else if ((s8)EndOfRacePhase == 0) {
            SetEndOfRacePhase(1);
        }
        InitReplayCameraShotsMaybe_800253d4();
    }
    if ((GameKind_80690fe6 == 1 || GameKind_80690fe6 == 5 || GameKind_80690fe6 == 3 || IsStuntMode != 0)
        && NextGameState != OPENING_STATE) {
        RaceControlModeMaybe = 1;
    } else {
        RaceControlModeMaybe = 0;
    }
    RacePhaseMaybe = 1;
    EndOfRaceFrameCount = 0;
    SelectWindowViewportTable();
    ScreenTransitionFlags = 0x80000001;

    if (NextGameState == REWARD_STATE) {
        first = -1;
        second = -1;
        third = -1;
        firstColor = 0;
        secondColor = 0;
        thirdColor = 0;
        for (i = NumCharactersInRace - 1; i >= 0; i--) {
            JetSkis[i].isCpuControlled = i < NumHumanPlayers ? RacePhaseMaybe == 2 : 1;
            JetSkis[i].skipCpuUpdate = 1;
        }
        for (i = 0; i < 8; i++) {
            rank = lbl_80632B10[GameKind.difficulty][i];
            if (rank == 0) {
                first = JetSkis[i].character;
                firstColor = JetSkis[i].customColorIdx;
            } else if (rank == 1) {
                second = JetSkis[i].character;
                secondColor = JetSkis[i].customColorIdx;
            } else if (rank == 2) {
                third = JetSkis[i].character;
                thirdColor = JetSkis[i].customColorIdx;
            }
        }
        if (first < 0 || second < 0 || third < 0) {
            OSReport("Index: %d %d %d", first, second, third);
            OSPanic("wrRace.c", 1230, "INVALID INDEX!!!\n");
        }
        if (ChampionshipLost != 0) {
            CpuRacerStates[0].character = JetSkis[0].character;
            JetSkis[0].isCpuControlled = 0;
            JetSkis[0].skipCpuUpdate = 0;
        } else {
            CpuRacerStates[0].character = JetSkis[0].character = JetSkis[0].committedCharacter = first;
            JetSkis[0].customColorIdx = firstColor;
            CpuRacerStates[1].character = JetSkis[1].character = JetSkis[1].committedCharacter = second;
            JetSkis[1].customColorIdx = secondColor;
            CpuRacerStates[2].character = JetSkis[2].character = JetSkis[2].committedCharacter = third;
            JetSkis[2].customColorIdx = thirdColor;
            JetSkis[1].isCpuControlled = JetSkis[2].isCpuControlled = 0;
            JetSkis[2].skipCpuUpdate = 0;
        }
        // TODO: only a dead read gives the unrolled empty loop, so this is probably stripped debug code
        for (i = NumCharactersInRace - 1; i >= 0; i--) {
            JetSkis[i].character;
        }
    }
}

void RaceStateUpdate(void) {
    s32 i;

    if (CheckQuitRaceButtonCombo() != 0) {
        return;
    }
    if (GameKind_80690fe6 == 5 && (TutorialPhase == 0 || (ScreenTransitionFlags & 0x40000000))) {
        UpdateRaceTutorial();
        if (TutorialPhase == 0) {
            return;
        }
    }
    if (NextGameState != REWARD_STATE && UpdatePauseMenuAndInputsMaybe() != 0) {
        return;
    }
    if (TransitionStateMaybe == 12) {
        return;
    }
    PlayerWindowToRender = 0;
    GameStateNonPausedFrameCounter++;
    if (lbl_8069146A != 0) {
        CommitDeformableObjVerts();
    }
    UpdateCpuRacingLineNodes();
    UpdateRaceJetSkis();
    UpdateTimeAttackGhost();
    UpdateCameras();
    UpdateRaceEnd();
    UpdateCameraShotsAndProjection();
    SampleOverlayTexAlphaAtCameras();
    UpdateWeatherByLapProgress();
    UpdateCourseSceneAndCulling();
    UpdateWaterAndWaves();
    UpdateRaceLogic();
    UpdateCourseObjects();
    UpdateAnimals();
    PlayerWindowToRender = 0;
    SetupWindowViewportAndCamera();
    UpdateJetSkiLodsAndViewMatrices();
    PrepareManyObjects();
    PrepareAnimalsForRender();
    UpdateRainDroplets();
    UpdateJetSkiWaterEffects();
    UpdateFireworks();
    UpdateJetSkiGroundTracks();
    if (NextGameState == REWARD_STATE) {
        SkinRiderVertsAllPlayersAfterDrawSync();
    } else {
        SkinRiderVertsPlayer0AfterDrawSync();
    }
    UpdateSunVisibility();
    UpdateWaterTexGenMatrices();
    if (lbl_8069146A != 0) {
        UpdateDeformableObjVertHeights();
    }
    if (IsStuntMode != 0) {
        for (i = 0; i < NumHumanPlayers; i++) {
            UpdateStuntScoreNotifications(i);
        }
    }
    PatchWaveTexFromTexPaletteMaybe_800235cc();
    UpdateLighthouseBeam();
    if (GameKind_80690fe6 == 5) {
        UpdateRaceTutorial();
    }
    if (GameKind_80690fe6 == 4) {
        UpdateFreeRoamMapIconRotation();
    }
}

void DefaultStateUpdate(void) {
    s32 i;

    PAD_STACK(8);

    if (CheckQuitRaceButtonCombo() != 0) {
        return;
    }
    if (NextGameState != REWARD_STATE && UpdatePauseMenuAndInputsMaybe() != 0) {
        return;
    }
    PlayerWindowToRender = 0;
    GameStateNonPausedFrameCounter++;
    if (lbl_8069146A != 0) {
        CommitDeformableObjVerts();
    }
    UpdateRaceJetSkis();
    UpdateCameras();
    UpdateRaceEnd();
    UpdateCameraShotsAndProjection();
    SampleOverlayTexAlphaAtCameras();
    UpdateWeatherByLapProgress();
    UpdateCourseSceneAndCulling();
    UpdateWaterAndWaves();
    UpdateRaceLogic();
    UpdateCourseObjects();
    UpdateAnimals();
    for (PlayerWindowToRender = 0; PlayerWindowToRender < NumHumanPlayers; PlayerWindowToRender++) {
        SetupWindowViewportAndCamera();
        UpdateJetSkiLodsAndViewMatrices();
        PrepareManyObjects();
        PrepareAnimalsForRender();
    }
    if (IsStuntMode != 0) {
        for (i = 0; i < NumHumanPlayers; i++) {
            UpdateStuntScoreNotifications(i);
        }
    }
    PlayerWindowToRender = 0;
    UpdateJetSkiWaterEffects();
    UpdateFireworks();
    UpdateJetSkiGroundTracks();
    UpdateSunVisibility();
    if (lbl_8069146A != 0) {
        UpdateDeformableObjVertHeights();
    }
    PatchWaveTexFromTexPaletteMaybe_800235cc();
    UpdateLighthouseBeam();
    SkinRiderVertsAllPlayersAfterDrawSync();
}

void DefaultStateDraw(void) {
    s32 state;

    PlayerWindowToRender = 0;
    state = NextGameState;
    if (GameKind_80690fe6 == 5 && TutorialPhase == 0) {
        ResetGXDrawState();
        DrawTutorialMenu();
        return;
    }
    if (WaterReflectionEnabled) {
        RenderWaterHeightmapToTexture();
        ResetGXDrawState();
        RenderP1JetSkiShadowTexture();
        ResetGXDrawState();
        GXSetCopyClear(lbl_80691DD8, 0xFFFFFF);
        DrawWaterReflectionToTexture();
        ResetGXDrawState();
    }
    PlayerWindowToRender = 0;
    SetupWindowViewportAndCamera();
    DrawRace_Sky();
    ResetGXDrawState();
    DrawFireworks();
    DrawCourseGeometry();
    ResetGXDrawState();
    DrawJetSkiGroundTracks();
    ResetGXDrawState();
    DrawCourseObjects();
    ResetGXDrawState();
    DrawAnimals();
    ResetGXDrawState();
    if (lbl_8069146A != 0) {
        DrawDeformableObjsWithoutVtxAlpha();
        ResetGXDrawState();
    }
    DrawJetSkis();
    ResetGXDrawState();
    GXLoadPosMtxImm(CurViewMtx, GX_PNMTX0);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetCullMode(GX_CULL_BACK);
    GXSetZMode(GX_TRUE, GX_LESS, GX_FALSE);
    GXSetZCompLoc(GX_TRUE);
    GXSetAlphaCompare(GX_GREATER, 0, GX_AOP_AND, GX_GREATER, 0);
    DrawJetSkiSprayParticles(0);
    DrawJetSkiNozzleJet();
    GXSetCullMode(GX_CULL_FRONT);
    GXSetBlendMode(GX_BM_NONE, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    ResetGXDrawState();
    CaptureFramebufferForWaterTransparency();
    ResetGXDrawState();
    SetupWindowViewportAndCamera();
    DrawWater(PlayerWindowToRender);
    ResetGXDrawState();
    DrawTimeAttackGhost();
    ResetGXDrawState();
    DrawCloseCamRiderTranslucentDeferred();
    ResetGXDrawState();
    if (lbl_8069146A != 0) {
        DrawDeformableObjsWithVtxAlpha();
        ResetGXDrawState();
    }
    DrawSprites();
    DrawJetSkiWaterEffects();
    ResetGXDrawState();
    DrawEnvironmentEffects();
    ResetGXDrawState();
    GXSetDrawSync(0xB003);
    DrawLighthouse();
    if (NumHumanPlayers == 1) {
        DrawRainDropletDistortion();
        ResetGXDrawState();
    }
    DrawRaceHUD(PlayerWindowToRender);
    ResetGXDrawState();
    if (NextGameState == REWARD_STATE) {
        RewardOverlayDraw();
    }
    if (GameKind_80690fe6 == 5) {
        DrawTutorialMenu();
    }
    if (GameKind_80690fe6 != 2 && GameKind_80690fe6 != 5) {
        DrawMiniMap();
    }
    if (GhostModeMaybe == 2 && IsGhostDataLoadedMaybe != 0 && NextGameState == REPLAY_STATE) {
        char* names[9] = {
            "Follow Leader", "Follow Player 1", "Follow Player 2", "Follow Player 3", "Follow Player 4",
            "", "Follow Player", "Follow Ghost", "Ghost Camera",
        };

        SetFont(0);
        Setup2DRenderState();
        DrawText(20, 400, -1, names[ReplayTargetMode]);
    }
    if (TransitionStateMaybe != -1 && TransitionStateMaybe != 12) {
        DrawPauseMenu();
    }
    DrawFadeOverlay();
    if (NextGameState != OPENING_STATE) {
        if ((TransitionStateMaybe == 12 || (ScreenTransitionFlags & 0x80000000))
            && (NextGameState != TUTORIAL_STATE || MemCardScreenActive == 0)) {
            InvokeScreenTransitionFunction();
        }
        if (NextGameState != state) {
            GXSetCopyClear(lbl_8069065C, 0xFFFFFF);
        } else if (WaterReflectionEnabled) {
            GXSetCopyClear(lbl_80690660, 0xFFFFFF);
        }
    }
}

void RaceStateDraw(void) {
    GXColor fogColor = { 0, 0, 0, 0xFF };
    s32 state;
    s32 start;
    s32 end;

    state = NextGameState;
    if (state == REPLAY_STATE) {
        start = ReplayTargetPlayer;
        end = start + 1;
    } else {
        start = 0;
        end = NumHumanPlayers;
    }
    PlayerWindowToRender = start;
    if (WaterReflectionEnabled) {
        RenderWaterHeightmapToTexture();
        ResetGXDrawState();
        GXSetCopyClear(lbl_80691DD8, 0xFFFFFF);
        DrawWaterReflectionToTexture();
        ResetGXDrawState();
    } else {
        GXSetCopyClear(lbl_80691DD8, 0xFFFFFF);
    }
    for (PlayerWindowToRender = start; PlayerWindowToRender < end; PlayerWindowToRender++) {
        SetupWindowViewportAndCamera();
        DrawRace_Sky();
        ResetGXDrawState();
    }
    for (PlayerWindowToRender = start; PlayerWindowToRender < end; PlayerWindowToRender++) {
        SetupWindowViewportAndCamera();
        DrawFireworks();
        ResetGXDrawState();
    }
    for (PlayerWindowToRender = start; PlayerWindowToRender < end; PlayerWindowToRender++) {
        SetupWindowViewportAndCamera();
        DrawCourseGeometry();
        ResetGXDrawState();
    }
    for (PlayerWindowToRender = start; PlayerWindowToRender < end; PlayerWindowToRender++) {
        SetupWindowViewportAndCamera();
        DrawJetSkiGroundTracks();
        ResetGXDrawState();
    }
    for (PlayerWindowToRender = start; PlayerWindowToRender < end; PlayerWindowToRender++) {
        SetupWindowViewportAndCamera();
        DrawCourseObjects();
        ResetGXDrawState();
    }
    for (PlayerWindowToRender = start; PlayerWindowToRender < end; PlayerWindowToRender++) {
        SetupWindowViewportAndCamera();
        DrawAnimals();
        ResetGXDrawState();
    }
    DrawJetSkisAllWindows(start, end);
    ResetGXDrawState();
    for (PlayerWindowToRender = start; PlayerWindowToRender < end; PlayerWindowToRender++) {
        SetupWindowViewportAndCamera();
        GXLoadPosMtxImm(CurViewMtx, GX_PNMTX0);
        GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
        GXSetCullMode(GX_CULL_BACK);
        GXSetZMode(GX_TRUE, GX_LESS, GX_FALSE);
        GXSetZCompLoc(GX_TRUE);
        GXSetAlphaCompare(GX_GREATER, 0, GX_AOP_AND, GX_GREATER, 0);
        DrawJetSkiSprayParticles(0);
        DrawJetSkiNozzleJet();
        GXSetCullMode(GX_CULL_FRONT);
        GXSetBlendMode(GX_BM_NONE, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
        GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
        ResetGXDrawState();
    }
    PlayerWindowToRender = start;
    CaptureFramebufferForWaterTransparency();
    ResetGXDrawState();
    for (PlayerWindowToRender = start; PlayerWindowToRender < end; PlayerWindowToRender++) {
        SetupWindowViewportAndCamera();
        DrawWater(PlayerWindowToRender);
        ResetGXDrawState();
    }
    DrawCloseCamRiderTranslucentAllWindows(start, end);
    ResetGXDrawState();
    for (PlayerWindowToRender = start; PlayerWindowToRender < end; PlayerWindowToRender++) {
        if (lbl_8069146A != 0) {
            SetupWindowViewportAndCamera();
            DrawDeformableObjsWithVtxAlpha();
            ResetGXDrawState();
        }
    }
    for (PlayerWindowToRender = start; PlayerWindowToRender < end; PlayerWindowToRender++) {
        SetupWindowViewportAndCamera();
        DrawJetSkiWaterEffects();
        ResetGXDrawState();
    }
    for (PlayerWindowToRender = start; PlayerWindowToRender < end; PlayerWindowToRender++) {
        SetupWindowViewportAndCamera();
        DrawEnvironmentEffects();
        ResetGXDrawState();
    }
    GXSetDrawSync(0xB003);
    for (PlayerWindowToRender = start; PlayerWindowToRender < end; PlayerWindowToRender++) {
        SetupWindowViewportAndCamera();
        DrawLighthouse();
        ResetGXDrawState();
    }
    GXSetFog(GX_FOG_NONE, 0.0f, 0.0f, 0.0f, 0.0f, fogColor);
    for (PlayerWindowToRender = start; PlayerWindowToRender < end; PlayerWindowToRender++) {
        SetupWindowViewportAndCamera();
        DrawRaceHUD(PlayerWindowToRender);
        ResetGXDrawState();
    }
    if (NextGameState != REPLAY_STATE) {
        DrawMultiplayerHUDs();
    }
    if (NextGameState == REPLAY_STATE) {
        char* names[5] = {
            "Follow Leader", "Follow Player 1", "Follow Player 2", "Follow Player 3", "Follow Player 4",
        };

        SetFont(0);
        Setup2DRenderState();
        DrawText(20, 400, -1, names[ReplayTargetMode]);
    }
    if (TransitionStateMaybe != -1 && TransitionStateMaybe != 12) {
        DrawPauseMenu();
    }
    if (NextGameState != OPENING_STATE) {
        if (TransitionStateMaybe == 12 || (ScreenTransitionFlags & 0x80000000)) {
            InvokeScreenTransitionFunction();
        }
        if (NextGameState != state) {
            GXSetCopyClear(lbl_8069065C, 0xFFFFFF);
        } else if (WaterReflectionEnabled) {
            GXSetCopyClear(lbl_80690660, 0xFFFFFF);
        }
    }
}

void DefaultStateEnd(void) {
    MenuFadeAlpha = 0xFF;
    if (NextGameState == REPLAY_STATE) {
        SndSilence();
        ResetSoundQueue();
    }
    if (KeepCourseDataLoadedMaybe == 1) {
        return;
    }
    FreeRaceSounds();
    if (GameKind_80690fe6 == 3) {
        FreeMultiPlayerBorder();
    }
    FreeCourseWeatherData();
    FreeStartSignal();
    if (lbl_8069146A != 0) {
        FreeDeformableObjects();
    }
    FreeCourseNST();
    WaveFreeBuffers();
    FreeAnimals();
    FreeJetSkiWaterEffectsTextures();
    FreeFireworks();
    FreeJetSkiGroundTracks();
    FreeJetSkiMemory();
    FreeWaterRenderingBuffers();
    FreeRainDroplets();
    FreeJumps();
    FreeJetSkiShadow();
    FreeTutorial();
    EndFreeRoamMap();
    FreeHudMap();
}

void UpdateRaceEnd(void) {
    s16 finished = 0;
    s16 retired = 0;
    s16 j;
    s16 i;
    s16 k;
    s16 score;
    s16 rank;
    s32 lastLap;
    s32 count;
    s32 n;
    s16 done;

    if (GameKind_80690fe6 == 0 && PlayerCamOverrideMaybe[0] == -1) {
        if (RaceContexts[0].raceFinished) {
            if (ChampionshipScore[0] + ChampionshipPointsPerRank[RaceContexts[0].rank]
                < ChampionshipQualifyingPoints[CourseDifficulty][WeatherOrRaceIndex]) {
                SetEndOfRaceCameraShot(0, 0);
            } else if (RaceContexts[0].rank == 0) {
                SetEndOfRaceCameraShot(2, 0);
            } else {
                SetEndOfRaceCameraShot(3, 0);
            }
            // Racers that haven't finished get an estimated total time
            for (i = 0; i < 8; i++) {
                RaceContexts[i].curTotalTimeMs = 0;
                for (j = 0; j < NumLaps; j++) {
                    if (RaceContexts[i].lapTimes[j] == 0) {
                        count = 0;
                        lastLap = 0;
                        while (RaceContexts[i].lapTimes[count] != 0) {
                            lastLap = RaceContexts[i].lapTimes[count];
                            count++;
                        }
                        if (count > 0) {
                            lastLap /= count;
                        } else {
                            lastLap = RaceContexts[0].curTotalTimeMs / j + 100000;
                        }
                        RaceContexts[i].curTotalTimeMs += RaceContexts[i].rank * 5000 + lastLap;
                    } else {
                        RaceContexts[i].curTotalTimeMs += RaceContexts[i].lapTimes[j];
                    }
                }
            }
        } else if (RaceContexts[0].retireStatus) {
            SetEndOfRaceCameraShot(1, 0);
        }
    } else if (GameKind_80690fe6 == 1 && PlayerCamOverrideMaybe[0] == -1) {
        if (RaceContexts[0].raceFinished) {
            if (NewBestTimeRank == 0) {
                SetEndOfRaceCameraShot(2, 0);
            } else if (NewBestTimeRank > 0) {
                SetEndOfRaceCameraShot(3, 0);
            } else {
                SetEndOfRaceCameraShot(0, 0);
            }
        } else if (RaceContexts[0].retireStatus) {
            SetEndOfRaceCameraShot(1, 0);
        }
    } else if (GameKind_80690fe6 == 4 && PlayerCamOverrideMaybe[0] == -1) {
        if (RaceContexts[0].retireStatus) {
            SetEndOfRaceCameraShot(1, 0);
        }
    } else if (GameKind_80690fe6 == 3) {
        for (i = 0; i < NumHumanPlayers; i++) {
            if (PlayerCamOverrideMaybe[i] == -1) {
                if (RaceContexts[i].raceFinished) {
                    if (RaceContexts[i].rank == 0) {
                        SetEndOfRaceCameraShot(2, i);
                    } else if (RaceContexts[i].rank < NumHumanPlayers - 1) {
                        SetEndOfRaceCameraShot(3, i);
                    } else {
                        SetEndOfRaceCameraShot(0, i);
                    }
                } else if (RaceContexts[i].retireStatus) {
                    SetEndOfRaceCameraShot(1, i);
                }
            }
        }
    } else if (GameKind_80690fe6 == 2 && PlayerCamOverrideMaybe[0] == -1) {
        if (RaceContexts[0].raceFinished) {
            score = StuntModeScorePlayer1[0];
            rank = -1;
            for (i = 0; i < 4; i++) {
                if (StuntScoreNotifications[i].kind != 0) {
                    score += StuntScoreNotifications[i].points;
                    if (score > 99999) {
                        score = 99999;
                    }
                }
            }
            switch (GameKind.difficulty) {
                case 0:
                    for (k = 0; k < 3; k++) {
                        if (score > StuntRecordsNormal[CourseId][k].timeMs) {
                            rank = k;
                            break;
                        }
                    }
                    break;
                case 1:
                    for (k = 0; k < 3; k++) {
                        if (score > StuntRecordsHard[CourseId][k].timeMs) {
                            rank = k;
                            break;
                        }
                    }
                    break;
                case 2:
                    for (k = 0; k < 3; k++) {
                        if (score > StuntRecordsExpert[CourseId][k].timeMs) {
                            rank = k;
                            break;
                        }
                    }
                    break;
            }
            if (rank == 0) {
                SetEndOfRaceCameraShot(2, 0);
            } else if (rank > 0) {
                SetEndOfRaceCameraShot(3, 0);
            } else {
                SetEndOfRaceCameraShot(0, 0);
            }
        } else if (RaceContexts[0].retireStatus) {
            SetEndOfRaceCameraShot(1, 0);
        }
    }

    if (NumHumanPlayers == 1) {
        if (RaceContexts[0].raceFinished) {
            EndOfRaceFrameCount++;
            if (GameKind.kind == 0 && EndOfRaceFrameCount == 1) {
                CourseSelectStates[GameKind.difficulty].champCourseRaced[GameKind.course] = 1;
                lbl_80632B60[WeatherOrRaceIndex] = RaceContexts[0].curTotalTimeMs;
            }
            done = 0;
            for (n = 0; n < NumCharactersInRace; n++) {
                done += RaceContexts[n].raceFinished || RaceContexts[n].retireStatus;
            }
            if ((IsStuntMode && EndOfRaceFrameCount >= 165)
                || (EndOfRaceFrameCount > 450
                    && (GameKind_80690fe6 != 0 || done >= NumCharactersInRace || EndOfRaceFrameCount >= 3600
                        || GameStateFrameCounter >= 18000))
                || (EndOfRaceFrameCount >= 150 && (ButtonDownBitfield[0] & PAD_BUTTON_A))) {
                if ((u16)GameKind_80690fe6 <= 1 || IsStuntMode) {
                    if (EndOfRacePhase == 1) {
                        SetEndOfRacePhase(2);
                        KeepCourseDataLoadedMaybe = 1;
                        lbl_80690FF0 = 8;
                        ScreenTransitionFlags = 0x40000000;
                        TransitionStateMaybe = 12;
                        if (GameKind_80690fe6 != 0 && GameKind_80690fe6 != 1) {
                            FadeOutMusic(10);
                        }
                        SndVolume(0, 300, 4);
                        SndVolume(0, 300, 0xFE);
                    } else if (EndOfRacePhase == 3) {
                        lbl_80690FF0 = lbl_80690FEC = 6;
                        ScreenTransitionFlags = 0x40000000;
                        ScreenTransition = 4;
                        TransitionStateMaybe = 12;
                    }
                } else {
                    ScreenTransitionFlags = 0x40000000;
                    lbl_80690FF0 = lbl_80690FEC;
                    TransitionStateMaybe = 12;
                    FadeOutMusic(10);
                    SndVolume(0, 300, 4);
                    SndVolume(0, 300, 0xFE);
                }
            }
        } else if (RaceContexts[0].retireStatus && JetSkis[0].getUpHoldTimerMaybe == -1) {
            if (NextGameState != REPLAY_STATE) {
                FadeOutMusic(10);
                SndVolume(0, 300, 4);
            }
            switch (GameKind_80690fe6) {
                case 5:
                    lbl_80690FF0 = 4;
                    ScreenTransitionFlags = 0x40000000;
                    TransitionStateMaybe = 12;
                    GameKind.kind = 0;
                    GameKind.numCharacters = 8;
                    break;
                case 4:
                    ScreenTransitionFlags = 0x60000000;
                    lbl_80690FF0 = 4;
                    ScreenTransitionNextMenu = 4;
                    ScreenTransitionNextMenuUnusedArg = 1;
                    TransitionStateMaybe = 12;
                    GameKind.kind = 4;
                    break;
                case 0:
                    lbl_80632B60[WeatherOrRaceIndex] = RaceContexts[0].curTotalTimeMs;
                    lbl_80691860 = 1;
                    lbl_80690FF0 = 6;
                    ScreenTransitionFlags = 0x40000000;
                    ScreenTransition = 4;
                    TransitionStateMaybe = 12;
                    break;
                default:
                    lbl_80691860 = 1;
                    lbl_80690FF0 = 6;
                    ScreenTransitionFlags = 0x40000000;
                    ScreenTransition = 4;
                    TransitionStateMaybe = 12;
                    break;
            }
        }
    } else {
        for (i = 0; i < NumCharactersInRace; i++) {
            if (RaceContexts[i].raceFinished && JetSkis[i].getUpHoldTimerMaybe == -1) {
                finished++;
            } else if (RaceContexts[i].retireStatus) {
                retired++;
            }
        }
        if (retired + finished >= NumHumanPlayers) {
            EndOfRaceFrameCount++;
            if ((retired >= NumHumanPlayers && EndOfRaceFrameCount >= 155) || EndOfRaceFrameCount >= 155) {
                FadeOutMusic(10);
                SndVolume(0, 300, 4);
                if (EndOfRacePhase == 1) {
                    SetEndOfRacePhase(2);
                    KeepCourseDataLoadedMaybe = 1;
                    lbl_80690FF0 = 8;
                    ScreenTransitionFlags = 0x40000000;
                    TransitionStateMaybe = 12;
                } else if (EndOfRacePhase == 3) {
                    lbl_80690FF0 = lbl_80690FEC = 6;
                    ScreenTransitionFlags = 0x40000000;
                    ScreenTransition = 4;
                    TransitionStateMaybe = 12;
                }
            }
        }
    }
}

// The demo's first load uses each character's first color
static s8 lbl_80690AB5 = 1;

void LoadCourseFilesAndRaceAssets(void) {
    char* envFile;
    char* weatherFile;
    s32 i;
    s32 color;

    if (NextGameState == REWARD_STATE) {
        envFile = lbl_802CD2DC[CourseId][CourseDifficulty].envFile;
        weatherFile = lbl_802CD2DC[CourseId][CourseDifficulty].weatherFile;
    } else {
        envFile = IsStuntMode != 0 ? lbl_802C9FC4[CourseId][WeatherIndex].stuntEnvFile
                                   : lbl_802C9FC4[CourseId][WeatherIndex].normalEnvFile;
        weatherFile = lbl_802C9FC4[CourseId][WeatherIndex].weatherFile;
    }
    LoadFileAsync(envFile, &courseEnvFileContents[0], &courseEnvFileInfo[0], LoadFileCallback);
    LoadFileAsync(weatherFile, &courseEnvFileContents[1], &courseEnvFileInfo[1], LoadFileCallback);

    if (NumHumanPlayers > 1) {
        DVDFastOpen(jsrtplusFileEntryNum, &courseEnvFileInfo[2]);
        for (i = 1; i < NumCharactersInRace; i++) {
            memcpy(&courseEnvFileInfo[i + 2], &courseEnvFileInfo[2], sizeof(DVDFileInfo));
        }
        for (i = 0; i < NumCharactersInRace; i++) {
            CopyFileFragmentFromDVDToSRAM(&JsrtplusEntryTable[JetSkis[i].customColorIdx + JetSkis[i].character * 4],
                                          &courseEnvFileContents[i + 2], &courseEnvFileInfo[i + 2], LoadFileCallback);
        }
    } else if (NextGameState == DEMO_STATE) {
        DVDFastOpen(jsrtplusFileEntryNum, &lbl_8065CFA8[0]);
        for (i = 1; i < NumCharactersInRace; i++) {
            memcpy(&lbl_8065CFA8[i], &lbl_8065CFA8[0], sizeof(DVDFileInfo));
        }
        if (lbl_80690AB5) {
            // TODO: the chained init is from the permuter; lbl_80690AB5 shares the register of i
            for (i = lbl_80690AB5 = 0; i < NumCharactersInRace; i++) {
                CopyFileFragmentFromDVDToSRAM(&JsrtplusEntryTable[JetSkis[i].character * 4], &lbl_8065CF68[i],
                                              &lbl_8065CFA8[i], LoadFileCallback);
            }
        } else {
            for (i = 0; i < NumCharactersInRace; i++) {
                color = rand() % 4;
                CopyFileFragmentFromDVDToSRAM(&JsrtplusEntryTable[color + JetSkis[i].character * 4],
                                              &lbl_8065CF68[i], &lbl_8065CFA8[i], LoadFileCallback);
            }
        }
    }

    if (GameKind_80690fe6 == 3) {
        LoadFileAsync("Misc/multi.tpl", &courseEnvFileContents[7], &courseEnvFileInfo[7], LoadFileCallback);
    }
    InitAndLoadAnimals();
    if (GameKind_80690fe6 != 2) {
        LoadJumpsOldFile();
    }
    if (GameKind_80690fe6 == 5) {
        LoadTutorialTPLs();
    }
    if (GameKind_80690fe6 == 4) {
        LoadFreeRoamMapTPL(CourseId);
    } else {
        LoadHudMapTex();
    }
    if (NextGameState == REWARD_STATE) {
        LoadFileAsync("Misc/reward.tpl", &courseEnvFileContents[11], &courseEnvFileInfo[11], LoadFileCallback);
    }
    LoadStartSignalFile();
    LoadSoundStateStack(6, JetSkis[0].character);
}
