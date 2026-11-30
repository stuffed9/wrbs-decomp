#include <dolphin.h>
#include <string.h>
#include <placeholder.h>
#include <wr/coursefiles.h>
#include <wr/cpuracerstate.h>
#include <wr/filecontents.h>
#include <wr/gamekind.h>
#include <wr/guitext.h>
#include <wr/jetski.h>
#include <wr/racecontext.h>
#include <wr/stuntscore.h>
#include <wr/timerecord.h>
#include <musyx.h>
#include <stdlib.h>
#include <wr/image.h>
#include <wr/soundstack.h>
#include <wr/wave.h>
#include <wr/waveBG.h>
#include <wr/waveDraw.h>
#include <wr/wrAnimal.h>
#include <wr/wrBuoy.h>
#include <wr/wrCamera.h>
#include <wr/wrCourse.h>
#include <wr/wrEffects.h>
#include <wr/wrRainDroplets.h>
#include <wr/wrFreeRoam.h>
#include <wr/wrGhost.h>
#include <wr/wrGroundTracks.h>
#include <wr/wrJetSkiCpu.h>
#include <wr/wrLighthouse.h>
#include <wr/wrMain.h>
#include <wr/wrMainMenu.h>
#include <wr/wrMusic.h>
#include <wr/wrPause.h>
#include <wr/wrRace.h>
#include <wr/wrRaceLogic.h>
#include <wr/wrReplay.h>
#include <wr/wrReset.h>
#include <wr/wrReward.h>
#include <wr/wrSetCourse.h>
#include <wr/wrSound.h>
#include <wr/wrSoundQueue.h>
#include <wr/wrStatus.h>
#include <wr/wrTransition.h>
#include <wr/wrTutorial.h>
#include <wr/wrViewport.h>
#include <wr/wrWater.h>
#include <wr/wrWeather.h>
#include <wr/wrhudmap.h>
#include <wr/wrjetski.h>
#include <wr/wrjetskidraw.h>
#include <wr/wrjetskishadow.h>

// The race game state: sets up the race from what the menus selected, updates and draws every frame,
// decides when the race is over, and frees everything at the end.

#define DEMO_STATE 2
#define RACE_STATE 5
#define REPLAY_STATE 8
#define OPENING_STATE 9
#define REWARD_STATE 10
#define TUTORIAL_STATE 14

GameKindInfo GameKind = { 1, 1, 1, 3, 0, 0, 5, 3 };

// No code reads these tables. Each row is x, y, 64, 64, 0x80: a 64x64 box at the bottom left of each
// player's window, for 2, 3 and 4 players.
// TODO: what the box was for (a hud map?) is unknown
s16 UnusedWindowBoxes2P[2][5] = {
    { 0xA, 0xA4, 0x40, 0x40, 0x80 },
    { 0xA, 0x194, 0x40, 0x40, 0x80 },
};
s16 UnusedWindowBoxes3P[3][5] = {
    { 0xA, 0xA8, 0x40, 0x40, 0x80 },
    { 0x14A, 0xA8, 0x40, 0x40, 0x80 },
    { 0xAA, 0x198, 0x40, 0x40, 0x80 },
};
s16 UnusedWindowBoxes4P[4][5] = {
    { 0xA, 0xA8, 0x40, 0x40, 0x80 },
    { 0x14A, 0xA8, 0x40, 0x40, 0x80 },
    { 0xA, 0x198, 0x40, 0x40, 0x80 },
    { 0x14A, 0x198, 0x40, 0x40, 0x80 },
};
s16 (*UnusedWindowBoxTables[3])[5] = { UnusedWindowBoxes2P, UnusedWindowBoxes3P, UnusedWindowBoxes4P };

const s16 ChampionshipPointsPerRank[10] = { 12, 10, 8, 6, 4, 3, 2, 1, 0, 0 };
const s16 ChampionshipQualifyingPoints[3][8] = {
    { 3, 10, 20, 30, 40, 50, 0, 0 },
    { 3, 10, 20, 30, 40, 50, 0, 0 },
    { 3, 10, 20, 30, 40, 50, 0, 0 },
};

extern u8 DefaultForecast[]; // race i has weather type i, up to 4: for the modes where the player picks the weather
// TODO: only wrMainMenu reads this, so it may belong to wrParticleTypes.c instead
u8* WeatherForecast = DefaultForecast; // the weather type of each race
s16 NumChampionshipRaces = 5; // 5, 6 or 7 by difficulty
s8 BestChampionshipRank[3] = { -1, -1, -1 };

s16 CourseVariantPerRace[10][8]; // the weather variant by course and race, picked from WeatherForecast
s16 ChampionshipStandings[3][8]; // the final place by difficulty and racer, 0-based
s32 ChampionshipScore[8];
s32 ChampionshipRaceTimes[8]; // total time by race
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
s16 ChampionshipWon; // finished the championship on the podium
s16 KeepCourseDataLoadedMaybe;
s16 PlayerRetired; // single player: the player retired from the race

extern CourseFiles CourseVariantFiles[10][21];
extern s16 StuntCourseVariants[10][3]; // stunt mode weather variant by course and difficulty
extern RewardCourseFiles RewardVariantFiles[10][3];
extern FileContents JsrtplusEntryTable[];
extern FileContents JsrtplusFileContents[];
extern DVDFileInfo JsrtplusFileInfos[];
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
extern s32 GameStateAfterTransition; // NextGameState when a transition with flag 0x40000000 ends
extern s32 RaceEndGameState; // UpdateRaceEnd's next state for the other modes; 0, or RESULT_STATE after a replay
extern s32 lbl_80690FE8; // TODO: written (0, or RESULT_STATE) but never read
extern s8 FirstChampionshipRace; // the next championship race is the first (or a demo): reset the grid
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
extern int ReplayTargetPlayer;
extern s32 GhostModeMaybe;
extern s32 IsGhostDataLoadedMaybe;
extern s8 WaterReflectionEnabled;
extern s8 RecordsEnabled; // only ever set to 1
extern s16 WaveBGFadingOut;
extern s16 WaveBGActive; // 1 until the wave background has faded out
extern s32 RaceMusicTrack; // the music stream of the race, or -1
extern s16 VersusStuntMode; // 3 in a versus stunt match, else 0
extern s16 DeformableObjsAllocated; // set by InitDeformableObjects and never cleared
extern GXColor WeatherClearColor; // the copy clear color, set by wrWeather
extern GXColor BlackColor;
extern GXColor GrayColor;

s32 GetWeatherIndexForDifficulty(s16 difficulty, s32 weather) {
    s16 w;

    if (difficulty == 2) {
        return weather + 12;
    }
    if (difficulty == 1) {
        return weather + 5;
    }
    w = weather;
    // TODO: probably a stripped debug check; any compare of w matches, so the condition is a guess
    if (w < 0) {
    }
    return w;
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
    lbl_80690FE8 = RaceEndGameState = 0;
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
        WaveBGFadingOut = 1;
        FadeOutMusic(14);
        while (WaveBGActive != 0) {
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
            RaceMusicTrack = 0x1C;
        }
        PlayMusicStream(RaceMusicTrack, -1, 0, 1);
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
        FirstChampionshipRace = 0;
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

    IsStuntMode = GameKind_80690fe6 == 2 || VersusStuntMode == 3;
    CourseId = GameKind.course;
    CourseDifficulty = GameKind.difficulty;
    if (PasswordAcceptedOrDolphinMode != 0 && GameKind.kind != 0) {
        WeatherIndex = GameKind.weather;
    } else if (NextGameState == DEMO_STATE) {
        WeatherIndex = GameKind.weather;
    } else if (GameKind_80690fe6 == 4 || GameKind_80690fe6 == 5) {
        WeatherIndex = 20;
    } else if (IsStuntMode != 0) {
        WeatherIndex = StuntCourseVariants[CourseId][CourseDifficulty];
    } else {
        WeatherIndex = CourseVariantPerRace[CourseId][WeatherOrRaceIndex];
    }
    if (WeatherIndex >= 21) {
        WeatherIndex = 0;
    }

    difficulty = CourseDifficulty;
    if (difficulty == 0) {
        GameKind.maxBuoyMisses = 5;
        GameKind.numLaps = 3;
        NumChampionshipRaces = 5;
    } else if (difficulty == 1) {
        GameKind.maxBuoyMisses = 5;
        GameKind.numLaps = 3;
        NumChampionshipRaces = 6;
    } else {
        NumChampionshipRaces = 7;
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
        if (FirstChampionshipRace != 0) {
            NumLaps = GameKind.numLaps;
        }
    } else if (IsStuntMode != 0) {
        RecordsEnabled = 1;
        NumLaps = 1;
        GameKind.numLaps = 1;
    } else {
        NumLaps = GameKind.numLaps;
    }

    if (NextGameState == REWARD_STATE) {
        WeatherIndex = RewardVariantFiles[CourseId][difficulty].weather;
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
    RecordsEnabled = 1;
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
    PlayerRetired = 0;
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
            rank = ChampionshipStandings[GameKind.difficulty][i];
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
    if (DeformableObjsAllocated != 0) {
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
    if (DeformableObjsAllocated != 0) {
        UpdateDeformableObjVertHeights();
    }
    if (IsStuntMode != 0) {
        for (i = 0; i < NumHumanPlayers; i++) {
            UpdateStuntScoreNotifications(i);
        }
    }
    ApplyStrongwaterKeepOverlayTexPatch();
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
    if (DeformableObjsAllocated != 0) {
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
    if (DeformableObjsAllocated != 0) {
        UpdateDeformableObjVertHeights();
    }
    ApplyStrongwaterKeepOverlayTexPatch();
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
        GXSetCopyClear(WeatherClearColor, 0xFFFFFF);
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
    if (DeformableObjsAllocated != 0) {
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
    if (DeformableObjsAllocated != 0) {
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
            GXSetCopyClear(BlackColor, 0xFFFFFF);
        } else if (WaterReflectionEnabled) {
            GXSetCopyClear(GrayColor, 0xFFFFFF);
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
        GXSetCopyClear(WeatherClearColor, 0xFFFFFF);
        DrawWaterReflectionToTexture();
        ResetGXDrawState();
    } else {
        GXSetCopyClear(WeatherClearColor, 0xFFFFFF);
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
        if (DeformableObjsAllocated != 0) {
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
            GXSetCopyClear(BlackColor, 0xFFFFFF);
        } else if (WaterReflectionEnabled) {
            GXSetCopyClear(GrayColor, 0xFFFFFF);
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
    if (DeformableObjsAllocated != 0) {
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
                ChampionshipRaceTimes[WeatherOrRaceIndex] = RaceContexts[0].curTotalTimeMs;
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
                        GameStateAfterTransition = 8;
                        ScreenTransitionFlags = 0x40000000;
                        TransitionStateMaybe = 12;
                        if (GameKind_80690fe6 != 0 && GameKind_80690fe6 != 1) {
                            FadeOutMusic(10);
                        }
                        SndVolume(0, 300, 4);
                        SndVolume(0, 300, 0xFE);
                    } else if (EndOfRacePhase == 3) {
                        GameStateAfterTransition = RaceEndGameState = 6;
                        ScreenTransitionFlags = 0x40000000;
                        ScreenTransition = 4;
                        TransitionStateMaybe = 12;
                    }
                } else {
                    ScreenTransitionFlags = 0x40000000;
                    GameStateAfterTransition = RaceEndGameState;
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
                    GameStateAfterTransition = 4;
                    ScreenTransitionFlags = 0x40000000;
                    TransitionStateMaybe = 12;
                    GameKind.kind = 0;
                    GameKind.numCharacters = 8;
                    break;
                case 4:
                    ScreenTransitionFlags = 0x60000000;
                    GameStateAfterTransition = 4;
                    ScreenTransitionNextMenu = 4;
                    ScreenTransitionNextMenuUnusedArg = 1;
                    TransitionStateMaybe = 12;
                    GameKind.kind = 4;
                    break;
                case 0:
                    ChampionshipRaceTimes[WeatherOrRaceIndex] = RaceContexts[0].curTotalTimeMs;
                    PlayerRetired = 1;
                    GameStateAfterTransition = 6;
                    ScreenTransitionFlags = 0x40000000;
                    ScreenTransition = 4;
                    TransitionStateMaybe = 12;
                    break;
                default:
                    PlayerRetired = 1;
                    GameStateAfterTransition = 6;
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
                    GameStateAfterTransition = 8;
                    ScreenTransitionFlags = 0x40000000;
                    TransitionStateMaybe = 12;
                } else if (EndOfRacePhase == 3) {
                    GameStateAfterTransition = RaceEndGameState = 6;
                    ScreenTransitionFlags = 0x40000000;
                    ScreenTransition = 4;
                    TransitionStateMaybe = 12;
                }
            }
        }
    }
}

// The demo's first load uses each character's first color
static s8 FirstDemo = 1; // the first demo uses each character's first color, the others random ones

void LoadCourseFilesAndRaceAssets(void) {
    char* envFile;
    char* weatherFile;
    s32 i;
    s32 color;

    if (NextGameState == REWARD_STATE) {
        envFile = RewardVariantFiles[CourseId][CourseDifficulty].envFile;
        weatherFile = RewardVariantFiles[CourseId][CourseDifficulty].weatherFile;
    } else {
        envFile = IsStuntMode != 0 ? CourseVariantFiles[CourseId][WeatherIndex].stuntEnvFile
                                   : CourseVariantFiles[CourseId][WeatherIndex].normalEnvFile;
        weatherFile = CourseVariantFiles[CourseId][WeatherIndex].weatherFile;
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
        DVDFastOpen(jsrtplusFileEntryNum, &JsrtplusFileInfos[0]);
        for (i = 1; i < NumCharactersInRace; i++) {
            memcpy(&JsrtplusFileInfos[i], &JsrtplusFileInfos[0], sizeof(DVDFileInfo));
        }
        if (FirstDemo) {
            // TODO: the chained init is from the permuter; FirstDemo shares the register of i
            for (i = FirstDemo = 0; i < NumCharactersInRace; i++) {
                CopyFileFragmentFromDVDToSRAM(&JsrtplusEntryTable[JetSkis[i].character * 4], &JsrtplusFileContents[i],
                                              &JsrtplusFileInfos[i], LoadFileCallback);
            }
        } else {
            for (i = 0; i < NumCharactersInRace; i++) {
                color = rand() % 4;
                CopyFileFragmentFromDVDToSRAM(&JsrtplusEntryTable[color + JetSkis[i].character * 4],
                                              &JsrtplusFileContents[i], &JsrtplusFileInfos[i], LoadFileCallback);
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
