#include <dolphin.h>
#include <string.h>
#include <libc/math.h>
#include <placeholder.h>
#include <wr/camera.h>
#include <wr/camerashot.h>
#include <wr/cpuracerstate.h>
#include <wr/gamekind.h>
#include <wr/jetski.h>
#include <wr/wrMath.h>
#include <wr/racecontext.h>
#include <wr/replayghost.h>
#include <wr/timerecord.h>
#include <wr/wrMain.h>
#include <wr/wrMemCard.h>
#include <wr/wrMusic.h>
#include <wr/wrReplay.h>
#include <wr/wrReset.h>
#include <wr/wrSaveData.h>
#include <wr/wrSound.h>
#include <wr/wrViewport.h>

// The end of race sequence and the replays: recording and playing back the inputs, the scripted camera shots
// (UpdateCameraMode0 to 17, picked by CameraShot.cameraType) that cut on trigger lines, and the demo data.

#define M_PI 3.14159265358979323846

extern Camera Cameras[];
extern JetSki JetSkis[];
extern RaceContext RaceContexts[];
extern CpuRacerState CpuRacerStates[];
extern int StartingGrid[8];
extern TimeRecord StuntRecordsNormal[10][3];
extern TimeRecord StuntRecordsHard[10][3];
extern TimeRecord StuntRecordsExpert[10][3];
extern TimeRecord BestTimeRecordsNormal[10][3];
extern TimeRecord BestTimeRecordsHard[10][3];
extern TimeRecord BestTimeRecordsExpert[10][3];
extern TimeRecord BestLapRecordsNormal[10];
extern TimeRecord BestLapRecordsHard[10];
extern TimeRecord BestLapRecordsExpert[10];
extern s16 NewBestTimeFlag;
extern s16 NewBestLapFlag;
extern s16 NewStuntRecordFlag;
extern s32 NextGameState;
extern s16 PlayerWindowToRender;
extern s16 CourseId;
extern s16 CourseDifficulty;
extern s16 CurrentWaterLevel;
extern s32 (*GetWaveHeightAt)(s32 x, s32 z);
extern Mtx CurViewMtx;
extern GXRenderModeObj* pRenderMode;
extern s8 FirstChampionshipRace;
extern s8 CameraCutFlag[4];
extern s32 NumCharactersInRace;
extern s16 NumHumanPlayers;
extern s16 GameKind_80690fe6;
extern s16 WeatherOrRaceIndex;
extern s32 CurChampionshipPlaceByRacer[];
extern s32 LoadFileInProgress;
extern char EndOfRacePhase;
extern s16 KeepCourseDataLoadedMaybe;
extern s16 ChampionshipLost;
extern s16 WaterLevelPerLap[];
extern s8 DifficultyLettersNHE[4];
extern s16 IsStuntMode;
extern s16 RankOrder[8];
extern s32 ChampionshipScore[];
extern s32 StuntModeScorePlayer1[];
extern s32 StuntModeRingScorePlayer1[];
extern s32 StuntModeTimeScorePlayer1[];
extern s32 StuntModeStuntScorePlayer1[];
extern s16 StuntModeNumStuntsPlayer[4];
extern s16 PassedRingsPlayer1[4];
extern s32 TutorialPhase;
extern s16 TransitionStateMaybe;
extern s32 RaceMusicTrack;
extern u32 ScreenTransitionFlags;
extern s32 GameStateAfterTransition;
extern s32 ScreenTransition;
extern s32 GhostModeMaybe;
extern s32 IsGhostDataLoadedMaybe;
extern int ReplayTargetPlayer;
extern PADStatus PadStatus[PAD_MAX_CONTROLLERS];
extern ReplayGhostAnimal TimeAttackGhost;
extern WindowViewport* CurWindowViewports;
extern s16 RaceControlModeMaybe;
extern u32 GameStateFrameCounter;
extern BOOL IsRaceEndLeaderboardCameraActive;

// TODO: the .sbss of this unit, from 0x80691180; define them here once the unit's data is split.
extern GXColor FadeOverlayColor;
extern char lbl_80691188;
extern s16 NumReplayCameraShots;
extern s8 IntroCameraActive;
extern s8 IntroCamProjOffsetActive; // the course intro's last shot blends into the race camera's projection
extern u32 ReplayFrame; // of the playback
extern s16 SavedStuntNumStunts[4];
extern s16 SavedPassedRings[4];
extern u32 ReplayNumFrames; // recorded
extern s8 NextDemoDataFile;
extern s32 ReplayEntriesPerPlayer;
extern s16 NumReplayCamTriggers;
extern s32 someSavedRand;
extern s32 SavedFirstChampionshipRace;
extern s8 ReplayCameraSelection;
extern CameraTrigger* ReplayCamTriggers;
extern CameraShot* ReplayCamShots;
extern CameraShot* BuiltinCamShotsPtrMaybe;
extern s32 ReplayTargetMode;

void SaveRaceSnapshot(void);
void LoadReplayCameraFiles(void);
void UpdateCameraShotTriggers(void);
void RestoreRaceSnapshotAndCommitRecords(void);
void UpdateCameraMode0(void);
void UpdateCameraMode1(void);
void UpdateCameraMode2(void);
void UpdateCameraMode3(void);
void UpdateCameraMode4(void);
void UpdateCameraMode5(void);
void UpdateCameraMode6(void);
void UpdateCameraMode7(void);
void UpdateCameraMode8(void);
void UpdateCameraMode9(void);
void UpdateCameraMode10(void);
void UpdateCameraMode11(void);
void UpdateCameraMode12(void);
void UpdateCameraMode13(void);
void UpdateCameraMode14(void);
void UpdateCameraMode15(void);
void UpdateCameraMode16(void);
void UpdateCameraMode17(void);
f32 GetCameraGateBlendFactorMaybe(void);

// A replay camera file, as loaded: its shots, then from the next 32 bytes its triggers
typedef struct ReplayCamFileSlot {
    s16 numShots; // 0x0
    s16 numTriggers; // 0x2
    char originalFilename[28]; // 0x4
    u8 data[0x36A0 - 0x20]; // 0x20
} ReplayCamFileSlot;

// .data, from 0x80254870

#include "wrReplayData.h"

void (*UpdateReplayCameraFunctionArray[18])(void) = {
    UpdateCameraMode0,  UpdateCameraMode1,  UpdateCameraMode2,  UpdateCameraMode3,  UpdateCameraMode4,
    UpdateCameraMode5,  UpdateCameraMode6,  UpdateCameraMode7,  UpdateCameraMode8,  UpdateCameraMode9,
    UpdateCameraMode10, UpdateCameraMode11, UpdateCameraMode12, UpdateCameraMode13, UpdateCameraMode14,
    UpdateCameraMode15, UpdateCameraMode16, UpdateCameraMode17,
};

// The directions from the jetski of cameraType 4 to 7, in its left, up and forward axes, and one more that
// nothing reads. InitReplayCameraShotsMaybe_800253d4 normalizes them.
static Vec CameraMode4Dir = { -50.0f, 100.0f, -200.0f };
static Vec CameraMode5Dir = { 0.0f, 50.0f, 100.0f };
static Vec CameraMode6Dir = { 0.0f, 50.0f, -100.0f };
static Vec CameraMode7Dir = { 0.0f, 200.0f, 0.0f };
static Vec lbl_8025AD18 = { -100.0f, 50.0f, 0.0f };

// .bss, from 0x8039E260

// The recorded pad inputs, 12 minutes at 30 frames a second, split between the players
static PADStatus ReplayRecordBuffer[21600];
static PADStatus* ReplayPlayerInputs[4]; // 0x3F480: where each player's inputs start in ReplayRecordBuffer
// The race state before the end of race sequence, which a replay starts again from
static RaceContext SavedRaceContexts[8]; // 0x3F490
static s32 SavedStartingGrid[8]; // 0x40E70
static CpuRacerState SavedCpuRacerStates[8]; // 0x40E90
// The records as they were before the race: the race's new records only stay once the replay is done
static TimeRecord SavedBestTimeRecords[10][3]; // 0x41190
static TimeRecord SavedBestLapRecords[10]; // 0x41370
static TimeRecord SavedStuntRecords[10][3]; // 0x41410
static TimeRecord NewBestTimeRecords[10][3]; // 0x415F0
static TimeRecord NewBestLapRecords[10]; // 0x417D0
static TimeRecord NewStuntRecords[10][3]; // 0x41870
// The results of the race, saved at the end of it and shown again after the replay
static s32 SavedRankScores[8]; // 0x41A50
static s32 SavedBestLapTimes[8]; // 0x41A70
static s32 SavedTotalTimes[8]; // 0x41A90
static s32 SavedRaceFrames[8]; // 0x41AB0
static s32 SavedLapTimes[9]; // 0x41AD0: player 1's
static s32 SavedRanks[8]; // 0x41AF4
static s16 SavedRankOrder[8]; // 0x41B14
static s16 SavedChampionshipScores[8]; // 0x41B24
static s32 SavedStuntScores[4]; // 0x41B34
static s32 SavedStuntTimeScores[4]; // 0x41B44
static s32 SavedStuntRingScores[4]; // 0x41B54
static s32 SavedStuntStuntScores[4]; // 0x41B64
static s32 SavedRetireStatus[8]; // 0x41B74
static s32 SavedRaceFinished[8]; // 0x41B94
// The camera axes of cameraType 8, 11 and 15, eased towards the jetski's axes each frame
static Vec SmoothedForward[4]; // 0x41BB4
static Vec SmoothedUp[4]; // 0x41BE4
static Vec SmoothedSide[4]; // 0x41C14
extern s16 CurrentShotIndex[];
s16 CurrentShotIndex[4]; // 0x41C44
CameraShot CurrentShots[4]; // 0x41C4C: the shot that each player's window is showing
PADStatus ReplayPrevPads[4]; // 0x41F8C: the pads of the previous frame of the replay, for presses
ReplayCamFileSlot ReplayCamFileSlots[2] ATTRIBUTE_ALIGN(32); // 0x41FC0: the course's replay cameras, then the course intro's

void SetEndOfRacePhase(s8 phase) {
    int i;

    EndOfRacePhase = phase;
    if (phase == 0) {
        ReplayFrame = 0;
    } else if (phase == 1) {
        IntroCameraActive = GameKind_80690fe6 == 0 && (NextGameState == 5 || NextGameState == 8 || NextGameState == 2) && !IsStuntMode;
        ReplayNumFrames = 0;
        SaveRaceSnapshot();
    } else if (phase == 3) {
        IntroCameraActive = GameKind_80690fe6 == 0 && (NextGameState == 5 || NextGameState == 8 || NextGameState == 2) && !IsStuntMode;
        for (i = 0; i < 8; i++) {
            SavedRankOrder[i] = RankOrder[i];
            SavedRankScores[i] = RaceContexts[i].rankScoreMaybe;
            SavedChampionshipScores[i] = ChampionshipScore[i];
            SavedRanks[i] = RaceContexts[i].rank;
            SavedBestLapTimes[i] = RaceContexts[i].bestLapTimeMs;
            SavedTotalTimes[i] = RaceContexts[i].curTotalTimeMs;
            SavedRaceFrames[i] = RaceContexts[i].raceNumFrames;
            SavedRetireStatus[i] = RaceContexts[i].retireStatus;
            SavedRaceFinished[i] = RaceContexts[i].raceFinished;
        }
        for (i = 0; i < 9; i++) {
            SavedLapTimes[i] = RaceContexts[0].lapTimes[i];
        }
        for (i = 0; i < 4; i++) {
            SavedStuntScores[i] = StuntModeScorePlayer1[i];
            SavedStuntRingScores[i] = StuntModeRingScorePlayer1[i];
            SavedStuntStuntScores[i] = StuntModeStuntScorePlayer1[i];
            SavedStuntTimeScores[i] = StuntModeTimeScorePlayer1[i];
            SavedStuntNumStunts[i] = StuntModeNumStuntsPlayer[i];
            SavedPassedRings[i] = PassedRingsPlayer1[i];
        }
        ReplayFrame = 0;
        RestoreRaceSnapshotAndCommitRecords();
    }
}

void SetEndOfRaceCameraShot(s16 shot, s16 player) {
    PlayerCamOverrideMaybe[player] = shot;
    if (shot != -1) {
        if (shot == 4) {
            CurrentShotIndex[player] = 0;
            CurrentShots[player] = EndOfRaceCourseCamShots[CourseId][CourseDifficulty];
        } else {
            CurrentShotIndex[player] = shot;
            CurrentShots[player] = EndOfRaceCamShots[shot];
        }
        CameraCutFlag[player] = 1;
    }
}

void SaveRaceSnapshot(void) {
    someSavedRand = anotherRandNoAdvance();
    memcpy(SavedStartingGrid, StartingGrid, sizeof(SavedStartingGrid));
    memcpy(SavedRaceContexts, RaceContexts, sizeof(SavedRaceContexts));
    memcpy(SavedCpuRacerStates, CpuRacerStates, sizeof(SavedCpuRacerStates));
    if (GameKind.kind == 2) {
        switch (GameKind.difficulty) {
        case 0:
            memcpy(SavedStuntRecords, StuntRecordsNormal, sizeof(SavedStuntRecords));
            break;
        case 1:
            memcpy(SavedStuntRecords, StuntRecordsHard, sizeof(SavedStuntRecords));
            break;
        case 2:
            memcpy(SavedStuntRecords, StuntRecordsExpert, sizeof(SavedStuntRecords));
            break;
        }
    } else {
        switch (GameKind.difficulty) {
        case 0:
            memcpy(SavedBestTimeRecords, BestTimeRecordsNormal, sizeof(SavedBestTimeRecords));
            memcpy(SavedBestLapRecords, BestLapRecordsNormal, sizeof(SavedBestLapRecords));
            break;
        case 1:
            memcpy(SavedBestTimeRecords, BestTimeRecordsHard, sizeof(SavedBestTimeRecords));
            memcpy(SavedBestLapRecords, BestLapRecordsHard, sizeof(SavedBestLapRecords));
            break;
        case 2:
            memcpy(SavedBestTimeRecords, BestTimeRecordsExpert, sizeof(SavedBestTimeRecords));
            memcpy(SavedBestLapRecords, BestLapRecordsExpert, sizeof(SavedBestLapRecords));
            break;
        }
    }
    SavedFirstChampionshipRace = FirstChampionshipRace;
}

void RestoreRaceSnapshotAndCommitRecords(void) {
    anotherSRand(someSavedRand);
    if (NextGameState != 2) {
        memcpy(StartingGrid, SavedStartingGrid, sizeof(SavedStartingGrid));
        memcpy(RaceContexts, SavedRaceContexts, sizeof(SavedRaceContexts));
        memcpy(CpuRacerStates, SavedCpuRacerStates, sizeof(SavedCpuRacerStates));
        if (NewBestTimeFlag) {
            if (GameKind.kind == 1) {
                SaveGhostToCard();
            }
            switch (GameKind.difficulty) {
            case 0:
                setCardData(BestTimeRecordsNormal, 0x5D6, sizeof(BestTimeRecordsNormal));
                memcpy(NewBestTimeRecords, BestTimeRecordsNormal, sizeof(NewBestTimeRecords));
                break;
            case 1:
                setCardData(BestTimeRecordsHard, 0x856, sizeof(BestTimeRecordsHard));
                memcpy(NewBestTimeRecords, BestTimeRecordsHard, sizeof(NewBestTimeRecords));
                break;
            case 2:
                setCardData(BestTimeRecordsExpert, 0xAD6, sizeof(BestTimeRecordsExpert));
                memcpy(NewBestTimeRecords, BestTimeRecordsExpert, sizeof(NewBestTimeRecords));
                break;
            }
        }
        if (NewBestLapFlag) {
            switch (GameKind.difficulty) {
            case 0:
                setCardData(BestLapRecordsNormal, 0x7B6, sizeof(BestLapRecordsNormal));
                memcpy(NewBestLapRecords, BestLapRecordsNormal, sizeof(NewBestLapRecords));
                break;
            case 1:
                setCardData(BestLapRecordsHard, 0xA36, sizeof(BestLapRecordsHard));
                memcpy(NewBestLapRecords, BestLapRecordsHard, sizeof(NewBestLapRecords));
                break;
            case 2:
                setCardData(BestLapRecordsExpert, 0xCB6, sizeof(BestLapRecordsExpert));
                memcpy(NewBestLapRecords, BestLapRecordsExpert, sizeof(NewBestLapRecords));
                break;
            }
        }
        if (NewStuntRecordFlag) {
            switch (GameKind.difficulty) {
            case 0:
                setCardData(StuntRecordsNormal, 0x36, sizeof(StuntRecordsNormal));
                memcpy(NewStuntRecords, StuntRecordsNormal, sizeof(NewStuntRecords));
                break;
            case 1:
                setCardData(StuntRecordsHard, 0x216, sizeof(StuntRecordsHard));
                memcpy(NewStuntRecords, StuntRecordsHard, sizeof(NewStuntRecords));
                break;
            case 2:
                setCardData(StuntRecordsExpert, 0x3F6, sizeof(StuntRecordsExpert));
                memcpy(NewStuntRecords, StuntRecordsExpert, sizeof(NewStuntRecords));
                break;
            }
        }
        FirstChampionshipRace = SavedFirstChampionshipRace;
        if (GameKind.kind == 2) {
            switch (GameKind.difficulty) {
            case 0:
                memcpy(StuntRecordsNormal, SavedStuntRecords, sizeof(SavedStuntRecords));
                break;
            case 1:
                memcpy(StuntRecordsHard, SavedStuntRecords, sizeof(SavedStuntRecords));
                break;
            case 2:
                memcpy(StuntRecordsExpert, SavedStuntRecords, sizeof(SavedStuntRecords));
                break;
            }
        } else {
            switch (GameKind.difficulty) {
            case 0:
                memcpy(BestTimeRecordsNormal, SavedBestTimeRecords, sizeof(SavedBestTimeRecords));
                memcpy(BestLapRecordsNormal, SavedBestLapRecords, sizeof(SavedBestLapRecords));
                break;
            case 1:
                memcpy(BestTimeRecordsHard, SavedBestTimeRecords, sizeof(SavedBestTimeRecords));
                memcpy(BestLapRecordsHard, SavedBestLapRecords, sizeof(SavedBestLapRecords));
                break;
            case 2:
                memcpy(BestTimeRecordsExpert, SavedBestTimeRecords, sizeof(SavedBestTimeRecords));
                memcpy(BestLapRecordsExpert, SavedBestLapRecords, sizeof(SavedBestLapRecords));
                break;
            }
        }
    }
}

void ApplyNewRecordsFromShadow(void) {
    if (NewBestTimeFlag) {
        switch (GameKind.difficulty) {
        case 0:
            memcpy(BestTimeRecordsNormal, NewBestTimeRecords, sizeof(NewBestTimeRecords));
            break;
        case 1:
            memcpy(BestTimeRecordsHard, NewBestTimeRecords, sizeof(NewBestTimeRecords));
            break;
        case 2:
            memcpy(BestTimeRecordsExpert, NewBestTimeRecords, sizeof(NewBestTimeRecords));
            break;
        }
    }
    if (NewBestLapFlag) {
        switch (GameKind.difficulty) {
        case 0:
            memcpy(BestLapRecordsNormal, NewBestLapRecords, sizeof(NewBestLapRecords));
            break;
        case 1:
            memcpy(BestLapRecordsHard, NewBestLapRecords, sizeof(NewBestLapRecords));
            break;
        case 2:
            memcpy(BestLapRecordsExpert, NewBestLapRecords, sizeof(NewBestLapRecords));
            break;
        }
    }
    if (NewStuntRecordFlag) {
        switch (GameKind.difficulty) {
        case 0:
            memcpy(StuntRecordsNormal, NewStuntRecords, sizeof(NewStuntRecords));
            break;
        case 1:
            memcpy(StuntRecordsHard, NewStuntRecords, sizeof(NewStuntRecords));
            break;
        case 2:
            memcpy(StuntRecordsExpert, NewStuntRecords, sizeof(NewStuntRecords));
            break;
        }
    }
}

// Records the players' pads in the race (phase 1, before the inputs are read), and plays them back in the replay
// (phase 3, after the inputs are read), with the pad of player 1 choosing the camera.
void RecordOrPlaybackReplayInput(s8 afterInput) {
    int i;

    if (GameKind_80690fe6 == 5 && TutorialPhase != 1) {
        return;
    }
    if (EndOfRacePhase == 1 && afterInput == 1) {
        if (TransitionStateMaybe == -1 && ReplayNumFrames + 1 < ReplayEntriesPerPlayer) {
            ReplayNumFrames++;
            for (i = 0; i < NumHumanPlayers; i++) {
                ReplayPlayerInputs[i][ReplayNumFrames - 1] = PadStatus[i];
                ReplayPlayerInputs[i][ReplayNumFrames - 1].button &= ~PAD_BUTTON_START;
            }
        }
    } else if (EndOfRacePhase == 3 && afterInput == 0) {
        if (ReplayFrame == 15 && RaceMusicTrack >= 0 && (GameKind_80690fe6 == 0 || GameKind_80690fe6 == 1)) {
            RaceMusicTrack = -1;
        }
        if (((PadStatus[0].button & PAD_BUTTON_A) && ScreenTransitionFlags == 0) || ReplayFrame + 1 >= ReplayNumFrames) {
            if (NextGameState == 2) {
                RaceMusicTrack = -1;
                FadeOutMusic(15);
                TransitionStateMaybe = 12;
                GameStateAfterTransition = 0;
                ScreenTransitionFlags = 0x40000000;
                return;
            }
            RaceMusicTrack = -1;
            FadeOutMusic(15);
            RaceContexts[0].raceFinished = 1;
            TransitionStateMaybe = 12;
            GameStateAfterTransition = 6;
            ScreenTransitionFlags = 0x40000000;
            ScreenTransition = 4;
            ApplyNewRecordsFromShadow();
            for (i = 0; i < 8; i++) {
                RankOrder[i] = SavedRankOrder[i];
                RaceContexts[i].rankScoreMaybe = SavedRankScores[i];
                ChampionshipScore[i] = SavedChampionshipScores[i];
                RaceContexts[i].rank = SavedRanks[i];
                RaceContexts[i].bestLapTimeMs = SavedBestLapTimes[i];
                RaceContexts[i].curTotalTimeMs = SavedTotalTimes[i];
                RaceContexts[i].raceNumFrames = SavedRaceFrames[i];
                RaceContexts[i].retireStatus = SavedRetireStatus[i];
                RaceContexts[i].raceFinished = SavedRaceFinished[i];
            }
            for (i = 0; i < 9; i++) {
                RaceContexts[0].lapTimes[i] = SavedLapTimes[i];
            }
            for (i = 0; i < 4; i++) {
                StuntModeScorePlayer1[i] = SavedStuntScores[i];
                StuntModeRingScorePlayer1[i] = SavedStuntRingScores[i];
                StuntModeStuntScorePlayer1[i] = SavedStuntStuntScores[i];
                StuntModeTimeScorePlayer1[i] = SavedStuntTimeScores[i];
                StuntModeNumStuntsPlayer[i] = SavedStuntNumStunts[i];
                PassedRingsPlayer1[i] = SavedPassedRings[i];
            }
            return;
        }
        if (++ReplayFrame >= ReplayNumFrames) {
            return;
        }
        if (NextGameState == 8 && !IntroCameraActive) {
            if (NumHumanPlayers > 1) {
                if ((PadStatus[0].button & PAD_BUTTON_UP) && !(ReplayPrevPads[0].button & PAD_BUTTON_UP)) {
                    ReplayTargetMode--;
                    if (ReplayTargetMode < 0) {
                        ReplayTargetMode = NumHumanPlayers;
                    }
                } else if ((PadStatus[0].button & PAD_BUTTON_DOWN) && !(ReplayPrevPads[0].button & PAD_BUTTON_DOWN)) {
                    ReplayTargetMode++;
                    if (ReplayTargetMode > NumHumanPlayers) {
                        ReplayTargetMode = 0;
                    }
                }
            } else if (GhostModeMaybe == 2 && IsGhostDataLoadedMaybe) {
                if (ReplayTargetMode == 7 && ReplayCameraSelection == 1) {
                    CurrentShots[ReplayTargetPlayer].yaw +=
                        0.1f * (-(180.0f * (PadStatus[0].stickX / 87.0f)) - CurrentShots[ReplayTargetPlayer].yaw);
                }
                if ((PadStatus[0].button & PAD_BUTTON_UP) && !(ReplayPrevPads[0].button & PAD_BUTTON_UP)) {
                    ReplayTargetMode--;
                    if (ReplayTargetMode < 6) {
                        ReplayTargetMode = 7;
                    }
                } else if ((PadStatus[0].button & PAD_BUTTON_DOWN) && !(ReplayPrevPads[0].button & PAD_BUTTON_DOWN)) {
                    ReplayTargetMode++;
                    if (ReplayTargetMode >= 8) {
                        ReplayTargetMode = 6;
                    }
                }
            }
            if (PadStatus[0].substickY > 40 && ReplayCameraSelection != -1) {
                ReplayCameraSelection = -1;
                for (i = 0; i < 4; i++) {
                    if (PlayerCamOverrideMaybe[i] == -1) {
                        CurrentShots[i] = ReplayCamShots[CurrentShotIndex[i]];
                        CameraCutFlag[i] = 1;
                    }
                }
            } else {
                i = 0;
                if (PadStatus[0].substickY < -40 && ReplayCameraSelection != 0) {
                    ReplayCameraSelection = 0;
                } else if (PadStatus[0].substickX < -40 && ReplayCameraSelection != 1) {
                    ReplayCameraSelection = 1;
                } else if (PadStatus[0].substickX > 40 && ReplayCameraSelection != 2) {
                    ReplayCameraSelection = 2;
                } else {
                    i = 4;
                }
                for (; i < 4; i++) {
                    if (PlayerCamOverrideMaybe[i] == -1) {
                        CurrentShots[i] = ReplayCStickCamShots[ReplayCameraSelection];
                        CurrentShots[i].nextShots[0] = ReplayCamShots[CurrentShotIndex[i]].nextShots[0];
                        CurrentShots[i].nextShots[1] = ReplayCamShots[CurrentShotIndex[i]].nextShots[1];
                        CurrentShots[i].nextShots[2] = ReplayCamShots[CurrentShotIndex[i]].nextShots[2];
                        CurrentShots[i].nextShots[3] = ReplayCamShots[CurrentShotIndex[i]].nextShots[3];
                        CurrentShots[i].gates[0] = ReplayCamShots[CurrentShotIndex[i]].gates[0];
                        CurrentShots[i].gates[1] = ReplayCamShots[CurrentShotIndex[i]].gates[1];
                        CurrentShots[i].gates[2] = ReplayCamShots[CurrentShotIndex[i]].gates[2];
                        CurrentShots[i].gates[3] = ReplayCamShots[CurrentShotIndex[i]].gates[3];
                        CameraCutFlag[i] = 1;
                    }
                }
            }
        }
        for (i = 0; i < NumHumanPlayers; i++) {
            ReplayPrevPads[i] = PadStatus[i];
        }
        for (i = 0; i < NumHumanPlayers; i++) {
            PadStatus[i] = ReplayPlayerInputs[i][ReplayFrame - 1];
        }
    }
}

// Sets up the replay: splits the record buffer between the players, loads the camera files, and picks the first shots.
// TODO: registers only (9 lines): in the slot block the original keeps NextGameState in r5 and the slot's fields in
// r4, r5, r6, where ours has r4 and r5, r4, r5. Tried: other spellings of the slot index (if/else, `== 9` alone, no
// slot local), statement orders, every declaration order, rewrite_search, 3 minutes of permuter (noise).
// mwcc_whatif: matches when the pre-colouring scheduler issues the NumReplayCameraShots reload before the numTriggers
// load (ours wins on "more dependent instructions"). Tried for that: every order of the four statements,
// slot[i] instead of slot->, sizeof first, a u32 or index form of the trigger pointer, and again every order with
// ReplayCamFileSlots[i] written out (18 to 37 wrong lines). mwcc_explain: the load of numShots created after the
// address of data would give every register.
// That pick can't happen in our dependence graph: the reload wins only if the `addi` of data is issued after it
// (it is ready 4 cycles earlier with no rival for its unit) or if the block's longest path is exactly one cycle
// longer, so the original's graph differs. Indexed loads are pointer accesses even when written as
// ReplayCamFileSlots[i].numTriggers, so the store to ReplayCamShots always waits on the numTriggers load. Also tried:
// the data address in a local first, slot from `ReplayCamFileSlots + i` or `slot += i`, i set by if/else.
// Confirmed: the original has one node more between the reload and the size's `add`. `(s16)(s32)NumReplayCameraShots`
// in the size matches (an `extsh` that the peephole removes after colouring), but no developer writes it, so it
// stays out. Not it: `(s16)`, `(s32)` or `(u32)` alone (folded), the count in an `s16`/`s32` local or `i`, an inline
// size helper, `slot->numShots`, an `s16`-ed store, nested or chained assignments, volatile counts.
void InitReplayCameraShotsMaybe_800253d4(void) {
    s32 group[4];
    ReplayCamFileSlot* slot;
    f32 scale;
    s16 i;

    FadeOverlayColor.a = 0;
    IntroCamProjOffsetActive = 0;
    ReplayCameraSelection = -1;
    if (GhostModeMaybe == 2 && IsGhostDataLoadedMaybe) {
        ReplayTargetMode = 6;
    } else {
        ReplayTargetMode = 0;
    }
    ReplayTargetPlayer = 0;
    switch (NumHumanPlayers) {
    case 1:
        ReplayEntriesPerPlayer = 21600;
        break;
    case 2:
        ReplayEntriesPerPlayer = 21600 / 2;
        break;
    case 3:
        ReplayEntriesPerPlayer = 21600 / 3;
        break;
    case 4:
        ReplayEntriesPerPlayer = 21600 / 4;
        break;
    }
    for (i = 0; i < NumHumanPlayers; i++) {
        ReplayPlayerInputs[i] = &ReplayRecordBuffer[i * ReplayEntriesPerPlayer];
    }
    PlayerCamOverrideMaybe[0] = -1;
    PlayerCamOverrideMaybe[1] = -1;
    PlayerCamOverrideMaybe[2] = -1;
    PlayerCamOverrideMaybe[3] = -1;
    LoadReplayCameraFiles();
    i = NextGameState == 9 ? 1 : 0;
    slot = &ReplayCamFileSlots[i];
    NumReplayCameraShots = slot->numShots;
    NumReplayCamTriggers = slot->numTriggers;
    ReplayCamShots = (CameraShot*)slot->data;
    ReplayCamTriggers = (CameraTrigger*)((u8*)ReplayCamShots + OSRoundUp32B(NumReplayCameraShots * sizeof(CameraShot)));
    if (NextGameState == 9 || NextGameState == 10 || GameKind_80690fe6 == 5) {
        for (i = 0; i < 4; i++) {
            CurrentShotIndex[i] = 0;
            CurrentShots[i] = ReplayCamShots[CurrentShotIndex[i]];
            CameraCutFlag[i] = 1;
        }
    } else if (IntroCameraActive && EndOfRacePhase != 3) {
        for (i = 0; i < 4; i++) {
            CurrentShotIndex[i] = 0;
            group[i] = (RaceContexts[i].rank >= 1) + (RaceContexts[i].rank >= 7);
            if (CourseId == 1 && CourseDifficulty != 0) {
                CurrentShots[i] = IntroCamShotLists[9][group[i]][CurrentShotIndex[i]];
            } else {
                CurrentShots[i] = IntroCamShotLists[CourseId][group[i]][CurrentShotIndex[i]];
            }
            CameraCutFlag[i] = 1;
        }
        if (CourseId == 1 && CourseDifficulty != 0) {
            BuiltinCamShotsPtrMaybe = IntroCamShotLists[9][group[0]];
            NumReplayCameraShots = IntroCamShotCounts[9][group[0]];
        } else {
            BuiltinCamShotsPtrMaybe = IntroCamShotLists[CourseId][group[0]];
            NumReplayCameraShots = IntroCamShotCounts[CourseId][group[0]];
        }
    } else {
        for (i = 0; i < 4; i++) {
            CurrentShotIndex[i] = 1;
            CurrentShots[i] = ReplayCamShots[CurrentShotIndex[i]];
            CameraCutFlag[i] = 1;
        }
        if (GhostModeMaybe == 2 && IsGhostDataLoadedMaybe) {
            CurrentShots[2] = ReplayCStickCamShots[1];
        }
    }
    if (NextGameState == 9 || KeepCourseDataLoadedMaybe != 1) {
        scale = 1.0f / sqrt(CameraMode4Dir.x * CameraMode4Dir.x + CameraMode4Dir.y * CameraMode4Dir.y +
                             CameraMode4Dir.z * CameraMode4Dir.z);
        CameraMode4Dir.x *= scale;
        CameraMode4Dir.y *= scale;
        CameraMode4Dir.z *= scale;
        scale = 1.0f / sqrt(CameraMode5Dir.x * CameraMode5Dir.x + CameraMode5Dir.y * CameraMode5Dir.y +
                             CameraMode5Dir.z * CameraMode5Dir.z);
        CameraMode5Dir.x *= scale;
        CameraMode5Dir.y *= scale;
        CameraMode5Dir.z *= scale;
        scale = 1.0f / sqrt(CameraMode6Dir.x * CameraMode6Dir.x + CameraMode6Dir.y * CameraMode6Dir.y +
                             CameraMode6Dir.z * CameraMode6Dir.z);
        CameraMode6Dir.x *= scale;
        CameraMode6Dir.y *= scale;
        CameraMode6Dir.z *= scale;
        scale = 1.0f / sqrt(CameraMode7Dir.x * CameraMode7Dir.x + CameraMode7Dir.y * CameraMode7Dir.y +
                             CameraMode7Dir.z * CameraMode7Dir.z);
        CameraMode7Dir.x *= scale;
        CameraMode7Dir.y *= scale;
        CameraMode7Dir.z *= scale;
        scale = 1.0f / sqrt(lbl_8025AD18.x * lbl_8025AD18.x + lbl_8025AD18.y * lbl_8025AD18.y +
                             lbl_8025AD18.z * lbl_8025AD18.z);
        lbl_8025AD18.x *= scale;
        lbl_8025AD18.y *= scale;
        lbl_8025AD18.z *= scale;
    }
}

// Picks the jetski that the replay follows, runs the camera shot of each window and sets up its view and
// projection, then fades between the shots of the course intro and the ending.
// TODO: r5 and r6 are swapped around the fov check (the window index against the shot's base).
// rewrite_search found nothing; `fov == 0.0f`, `!= 0` in the intro test and dropping the bare block didn't help.
// mwcc_whatif.py: the original's IR doesn't reuse the index of the fov check in the projection calls (it
// converts the shared load of PlayerWindowToRender again); undoing that one CSE matches. A CameraShot* for the
// fov check, an int-typed index there and a volatile IntroCamProjOffsetActive didn't reproduce it, nor did the fov check in
// the MTXPerspective branch, a ternary, `<= 0.0f`, or an if block instead of the continue.
// `CurWindowViewports[(int)PlayerWindowToRender]` in both projection calls also matches (with Cameras cast too it
// doesn't, nor with CurrentShots), so the reversal is one of several IR shapes that give these registers; an `int`
// local for that index or an inline `GetWindowAspect(int window)` didn't, and the cast alone has no reason.
// Also worse: an `aspect` local or a `WindowViewport* vp` set before the `if`, and inline helpers taking an s32 or s16
// window or a viewport pointer (the inline's argument variable adds 0x10 to the frame instead of substituting the cast).
// An `int`, `s32` or `s16` window local assigned before the projection test and read in both calls changes nothing;
// initialised at the bare block's start it is much worse (80).
void UpdateCameraShotsAndProjection(void) {
    f32 len;
    f32 elapsed;
    f32 shotFrames;
    int numWindows;
    int i;

    FadeOverlayColor.a = 0;
    IntroCamProjOffsetActive = 0;
    switch (ReplayTargetMode) {
    case 0:
        // Follow the leader, unless it's close to the jetski followed now
        for (i = 0; i < NumHumanPlayers; i++) {
            if (RaceContexts[i].rank == 0 && ReplayTargetPlayer != i) {
                if ((JetSkis[ReplayTargetPlayer].position.x - JetSkis[i].position.x) * (JetSkis[ReplayTargetPlayer].position.x - JetSkis[i].position.x) +
                        (JetSkis[ReplayTargetPlayer].position.z - JetSkis[i].position.z) * (JetSkis[ReplayTargetPlayer].position.z - JetSkis[i].position.z) >
                    10000.0f) {
                    ReplayTargetPlayer = i;
                }
            }
        }
        break;
    case 1:
    case 2:
    case 3:
    case 4:
        ReplayTargetPlayer = ReplayTargetMode - 1;
        break;
    case 6:
        ReplayTargetPlayer = 0;
        break;
    case 7:
        ReplayTargetPlayer = 1;
        break;
    case 9:
        ReplayTargetPlayer = 2;
        break;
    }
    if (GhostModeMaybe == 2 && IsGhostDataLoadedMaybe && NextGameState == 8) {
        // The time attack ghost takes the place of jetskis 1 and 2
        JetSkis[1].position.x = JetSkis[2].position.x = TimeAttackGhost.modelMtx[0][3];
        JetSkis[1].position.y = JetSkis[2].position.y = TimeAttackGhost.modelMtx[1][3];
        JetSkis[1].position.z = JetSkis[2].position.z = TimeAttackGhost.modelMtx[2][3];
        JetSkis[1].leftDir.x = JetSkis[2].leftDir.x = TimeAttackGhost.modelMtx[0][0];
        JetSkis[1].leftDir.y = JetSkis[2].leftDir.y = TimeAttackGhost.modelMtx[1][0];
        JetSkis[1].leftDir.z = JetSkis[2].leftDir.z = TimeAttackGhost.modelMtx[2][0];
        JetSkis[1].upDir.x = JetSkis[2].upDir.x = TimeAttackGhost.modelMtx[0][1];
        JetSkis[1].upDir.y = JetSkis[2].upDir.y = TimeAttackGhost.modelMtx[1][1];
        JetSkis[1].upDir.z = JetSkis[2].upDir.z = TimeAttackGhost.modelMtx[2][1];
        JetSkis[1].forwardDir.x = JetSkis[2].forwardDir.x = TimeAttackGhost.modelMtx[0][2];
        JetSkis[1].forwardDir.y = JetSkis[2].forwardDir.y = TimeAttackGhost.modelMtx[1][2];
        JetSkis[1].forwardDir.z = JetSkis[2].forwardDir.z = TimeAttackGhost.modelMtx[2][2];
        JetSkis[1].prevFramePosition.x = JetSkis[2].prevFramePosition.x = TimeAttackGhost.prevPos.x;
        JetSkis[1].prevFramePosition.y = JetSkis[2].prevFramePosition.y = TimeAttackGhost.prevPos.y;
        JetSkis[1].prevFramePosition.z = JetSkis[2].prevFramePosition.z = TimeAttackGhost.prevPos.z;
        JetSkis[1].diveState = JetSkis[2].diveState = TimeAttackGhost.stuntState;
        numWindows = 3;
    } else {
        numWindows = NumHumanPlayers;
    }
    for (PlayerWindowToRender = 0; PlayerWindowToRender < numWindows; PlayerWindowToRender++) {
        if (IsRaceEndLeaderboardCameraActive && PlayerCamOverrideMaybe[PlayerWindowToRender] != 4) {
            SetEndOfRaceCameraShot(4, PlayerWindowToRender);
        }
        if (EndOfRacePhase != 3 && EndOfRacePhase != 4 && !IntroCameraActive && NextGameState != 10 && NextGameState != 9 &&
            PlayerCamOverrideMaybe[PlayerWindowToRender] == -1) {
            continue;
        }
        {
            if (CurrentShots[PlayerWindowToRender].segDurationSecs0 == 0.0f) {
                CurrentShots[PlayerWindowToRender].segDurationSecs0 = 1.0f;
            }
            if (!IntroCameraActive && NextGameState != 10 && NextGameState != 9 && PlayerCamOverrideMaybe[PlayerWindowToRender] == -1) {
                UpdateCameraShotTriggers();
            }
            UpdateReplayCameraFunctionArray[CurrentShots[PlayerWindowToRender].cameraType]();
            if (!CurrentShots[PlayerWindowToRender].fov) {
                CurrentShots[PlayerWindowToRender].fov = 30.0f;
            }
            if (IntroCameraActive && NextGameState == 5 && IntroCamProjOffsetActive) {
                Camera_MTXPerspectiveOffset(CurrentShots[PlayerWindowToRender].fov,
                                            CurWindowViewports[PlayerWindowToRender].width / CurWindowViewports[PlayerWindowToRender].height,
                                            10.0f, 16138.0f, ((f32*)CurrentShots[PlayerWindowToRender].nextShots)[0],
                                            ((f32*)CurrentShots[PlayerWindowToRender].nextShots)[1], Cameras[PlayerWindowToRender].projMtx);
            } else {
                MTXPerspective(Cameras[PlayerWindowToRender].projMtx, CurrentShots[PlayerWindowToRender].fov,
                               CurWindowViewports[PlayerWindowToRender].width / CurWindowViewports[PlayerWindowToRender].height, 10.0f, 16138.0f);
            }
            PSMTXCopy(CurViewMtx, Cameras[PlayerWindowToRender].viewMtxMaybe);
            if (CameraCutFlag[PlayerWindowToRender]) {
                Cameras[PlayerWindowToRender].camPosDelta.x = Cameras[PlayerWindowToRender].camPosDelta.y = Cameras[PlayerWindowToRender].camPosDelta.z = 0.0f;
            } else {
                Cameras[PlayerWindowToRender].camPosDelta.x = CurrentShots[PlayerWindowToRender].pos.x - Cameras[PlayerWindowToRender].camPos.x;
                Cameras[PlayerWindowToRender].camPosDelta.y = CurrentShots[PlayerWindowToRender].pos.y - Cameras[PlayerWindowToRender].camPos.y;
                Cameras[PlayerWindowToRender].camPosDelta.z = CurrentShots[PlayerWindowToRender].pos.z - Cameras[PlayerWindowToRender].camPos.z;
            }
            Cameras[PlayerWindowToRender].camPos.x = CurrentShots[PlayerWindowToRender].pos.x;
            Cameras[PlayerWindowToRender].camPos.y = CurrentShots[PlayerWindowToRender].pos.y;
            Cameras[PlayerWindowToRender].camPos.z = CurrentShots[PlayerWindowToRender].pos.z;
            Cameras[PlayerWindowToRender].camForward.x = CurrentShots[PlayerWindowToRender].forward.x;
            Cameras[PlayerWindowToRender].camForward.y = CurrentShots[PlayerWindowToRender].forward.y;
            Cameras[PlayerWindowToRender].camForward.z = CurrentShots[PlayerWindowToRender].forward.z;
            Cameras[PlayerWindowToRender].camUp.x = CurrentShots[PlayerWindowToRender].up.x;
            Cameras[PlayerWindowToRender].camUp.y = CurrentShots[PlayerWindowToRender].up.y;
            Cameras[PlayerWindowToRender].camUp.z = CurrentShots[PlayerWindowToRender].up.z;
            Cameras[PlayerWindowToRender].camLookAt.x = CurrentShots[PlayerWindowToRender].lookAt.x;
            Cameras[PlayerWindowToRender].camLookAt.y = CurrentShots[PlayerWindowToRender].lookAt.y;
            Cameras[PlayerWindowToRender].camLookAt.z = CurrentShots[PlayerWindowToRender].lookAt.z;
            len = sqrtf(Cameras[PlayerWindowToRender].camForward.x * Cameras[PlayerWindowToRender].camForward.x +
                        Cameras[PlayerWindowToRender].camForward.z * Cameras[PlayerWindowToRender].camForward.z);
            Cameras[PlayerWindowToRender].field13_0x70 = Cameras[PlayerWindowToRender].camForward.x / len;
            Cameras[PlayerWindowToRender].field14_0x74 = Cameras[PlayerWindowToRender].camForward.z / len;
            Cameras[PlayerWindowToRender].currentFov = CurrentShots[PlayerWindowToRender].fov;
            Cameras[PlayerWindowToRender].field9_0x60 = Cameras[PlayerWindowToRender].tiltMaybe = 0.0f;
            Cameras[PlayerWindowToRender].nearZ = 10.0f;
            Cameras[PlayerWindowToRender].farZ = 16138.0f;
            CameraCutFlag[PlayerWindowToRender] = 0;
        }
    }
    PlayerWindowToRender = 0;
    if (GhostModeMaybe == 2 && IsGhostDataLoadedMaybe && NextGameState == 8) {
        Cameras[0] = Cameras[ReplayTargetPlayer];
    }
    if (IntroCameraActive) {
        shotFrames = 30.0f * (CurrentShots[0].segDurationSecs0 + CurrentShots[0].segDurationSecs1 + CurrentShots[0].segDurationSecs2);
        for (PlayerWindowToRender = 0; PlayerWindowToRender < NumHumanPlayers; PlayerWindowToRender++) {
            FadeOverlayColor.r = FadeOverlayColor.g = FadeOverlayColor.b = 255;
            elapsed = CurrentShots[PlayerWindowToRender].elapsedTimeFrames;
            if (elapsed < 8.0f && CurrentShotIndex[PlayerWindowToRender] > 0) {
                FadeOverlayColor.a = 255.0f - 255.0f * (elapsed / 8.0f);
            } else if (elapsed > shotFrames - 4.0f && CurrentShotIndex[PlayerWindowToRender] < NumReplayCameraShots - 1) {
                FadeOverlayColor.a = 255.0f - 255.0f * ((shotFrames - elapsed) / 4.0f);
            } else {
                FadeOverlayColor.a = 0;
            }
            if (RaceControlModeMaybe == 0 && GameStateFrameCounter >= 135) {
                RaceControlModeMaybe = 1;
                if (NextGameState != 5) {
                    IntroCameraActive = 0;
                }
            }
            if (NextGameState == 5 &&
                elapsed >= 30.0f * (CurrentShots[PlayerWindowToRender].segDurationSecs0 + CurrentShots[PlayerWindowToRender].segDurationSecs2 +
                                    CurrentShots[PlayerWindowToRender].segDurationSecs1)) {
                if (NumReplayCameraShots - 1 == CurrentShotIndex[PlayerWindowToRender]) {
                    IntroCameraActive = 0;
                } else {
                    CurrentShotIndex[PlayerWindowToRender]++;
                    CurrentShots[PlayerWindowToRender] = BuiltinCamShotsPtrMaybe[CurrentShotIndex[PlayerWindowToRender]];
                    CameraCutFlag[PlayerWindowToRender] = 1;
                    PlaySfx(0xBD, 0x7F, 0x40);
                    UpdateReplayCameraFunctionArray[CurrentShots[PlayerWindowToRender].cameraType]();
                }
            }
        }
    }
    if (NextGameState == 10) {
        shotFrames = 30.0f * (CurrentShots[0].segDurationSecs0 + CurrentShots[0].segDurationSecs1 + CurrentShots[0].segDurationSecs2);
        if (RaceControlModeMaybe == 0 &&
            CurrentShots[PlayerWindowToRender].elapsedTimeFrames >=
                30.0f * (CurrentShots[PlayerWindowToRender].segDurationSecs0 + CurrentShots[PlayerWindowToRender].segDurationSecs2 +
                         CurrentShots[PlayerWindowToRender].segDurationSecs1)) {
            RaceControlModeMaybe = 1;
            IntroCameraActive = 0;
        }
        FadeOverlayColor.r = FadeOverlayColor.g = FadeOverlayColor.b = 255;
        elapsed = CurrentShots[0].elapsedTimeFrames;
        if (elapsed < 8.0f && CurrentShotIndex[0] > 0 && CurrentShotIndex[0] == 1) {
            FadeOverlayColor.a = 255.0f - 255.0f * (elapsed / 8.0f);
        } else if (elapsed > shotFrames - 4.0f && CurrentShotIndex[0] < NumReplayCameraShots - 1 && CurrentShotIndex[0] == 0) {
            FadeOverlayColor.a = 255.0f - 255.0f * ((shotFrames - elapsed) / 4.0f);
        } else {
            FadeOverlayColor.a = 0;
        }
    }
    if (NextGameState == 9 || NextGameState == 10 || lbl_80691188 == 1) {
        if (CurrentShotIndex[PlayerWindowToRender] < NumReplayCameraShots - 1 &&
            CurrentShots[PlayerWindowToRender].elapsedTimeFrames >=
                30.0f * (CurrentShots[PlayerWindowToRender].segDurationSecs0 + CurrentShots[PlayerWindowToRender].segDurationSecs2 +
                         CurrentShots[PlayerWindowToRender].segDurationSecs1)) {
            CurrentShotIndex[PlayerWindowToRender]++;
            CurrentShots[PlayerWindowToRender] = ReplayCamShots[CurrentShotIndex[PlayerWindowToRender]];
            CameraCutFlag[PlayerWindowToRender] = 1;
            UpdateReplayCameraFunctionArray[CurrentShots[PlayerWindowToRender].cameraType]();
        }
    }
}

// The replay camera files were written on a little-endian machine.
// SWAP16 and SWAP32 read the bytes of any 2- or 4-byte lvalue (a float too) as a signed integer and swap them.
#define SWAP16(x) (((*(s16*)&(x) >> 8) & 0xFF) | ((*(s16*)&(x) & 0xFF) << 8))
#define SWAP32(x)                                                                                    \
    (((*(s32*)&(x) >> 24) & 0xFF) | ((*(s32*)&(x) >> 8) & 0xFF00) | ((*(s32*)&(x) << 8) & 0xFF0000) | \
     ((*(s32*)&(x) << 24) & 0xFF000000))
#define SWAP_S16(v) ((v) = SWAP16(v))
#define SWAP_F32(f) (*(s32*)&(f) = SWAP32(f))

// Loads the replay camera shots and triggers for the course, and the course intro's into the second slot.
void LoadReplayCameraFiles(void) {
    char path[52];
    DVDFileInfo fileInfo[2];
    ReplayCamFileSlot* slot;
    s16* numTriggers; // fabricated: the original keeps &slot->numTriggers in a register, but not &slot->numShots
    s16 n;
    s16 i;
    int maxWaterLevel;
    u32 size;
    PAD_STACK(4);

    if (NextGameState != 9 && KeepCourseDataLoadedMaybe == 1) {
        return;
    }
    LoadFileInProgress = 0;
    if (NextGameState == 10) {
        if (ChampionshipLost) {
            sprintf(path, "RepData/reward%da.bin", CourseId);
        } else {
            sprintf(path, "RepData/reward%d.bin", CourseId);
        }
    } else if (GameKind_80690fe6 == 2) {
        sprintf(path, "RepData/repS%c%d.bin", DifficultyLettersNHE[CourseDifficulty], CourseId);
    } else if (CourseId == 2) {
        maxWaterLevel = WaterLevelPerLap[0];
        if (WaterLevelPerLap[1] > maxWaterLevel) {
            maxWaterLevel = WaterLevelPerLap[1];
        }
        if (WaterLevelPerLap[2] > maxWaterLevel) {
            maxWaterLevel = WaterLevelPerLap[2];
        }
        if (maxWaterLevel > 0) {
            sprintf(path, "RepData/rep%c%dH.bin", DifficultyLettersNHE[CourseDifficulty], CourseId);
        } else {
            sprintf(path, "RepData/rep%c%d.bin", DifficultyLettersNHE[CourseDifficulty], CourseId);
        }
    } else {
        sprintf(path, "RepData/rep%c%d.bin", DifficultyLettersNHE[CourseDifficulty], CourseId);
    }
    if (DVDOpen(path, &fileInfo[0]) != TRUE) {
        OSReport("LoadReplay(): File could not be found!\n");
        return;
    }
    size = OSRoundUp32B(fileInfo[0].length);
    LoadFileInProgress++;
    DVDReadAsyncPrio(&fileInfo[0], &ReplayCamFileSlots[0], size, 0, LoadFileCallback, 2);
    if (NextGameState == 9) {
        sprintf(path, "RepData/open%d.bin", CourseId);
        if (DVDOpen(path, &fileInfo[1]) != TRUE) {
            OSReport("LoadReplay(): File could not be found!\n");
            return;
        }
        size = OSRoundUp32B(fileInfo[1].length);
        LoadFileInProgress++;
        DVDReadAsyncPrio(&fileInfo[1], &ReplayCamFileSlots[1], size, 0, LoadFileCallback, 2);
    }
    while (LoadFileInProgress > 0) {
        CheckResetRequest(1);
        HandleDiscError();
    }
    DVDClose(&fileInfo[0]);
    if (NextGameState == 9) {
        DVDClose(&fileInfo[1]);
    }
    for (slot = ReplayCamFileSlots, n = 0; NextGameState == 9 ? n < 2 : n < 1; slot++, n++) {
        numTriggers = &slot->numTriggers;
        SWAP_S16(slot->numShots);
        SWAP_S16(*numTriggers);
        NumReplayCameraShots = slot->numShots;
        NumReplayCamTriggers = *numTriggers;
        ReplayCamShots = (CameraShot*)slot->data;
        ReplayCamTriggers = (CameraTrigger*)((u8*)ReplayCamShots + OSRoundUp32B(NumReplayCameraShots * sizeof(CameraShot)));
        for (i = 0; i < NumReplayCameraShots; i++) {
            SWAP_F32(ReplayCamShots[i].pos.x);
            SWAP_F32(ReplayCamShots[i].pos.y);
            SWAP_F32(ReplayCamShots[i].pos.z);
            SWAP_F32(ReplayCamShots[i].lookAt.x);
            SWAP_F32(ReplayCamShots[i].lookAt.y);
            SWAP_F32(ReplayCamShots[i].lookAt.z);
            SWAP_F32(ReplayCamShots[i].forward.x);
            SWAP_F32(ReplayCamShots[i].forward.y);
            SWAP_F32(ReplayCamShots[i].forward.z);
            SWAP_F32(ReplayCamShots[i].up.x);
            SWAP_F32(ReplayCamShots[i].up.y);
            SWAP_F32(ReplayCamShots[i].up.z);
            SWAP_F32(ReplayCamShots[i].unk34.x);
            SWAP_F32(ReplayCamShots[i].unk34.y);
            SWAP_F32(ReplayCamShots[i].unk34.z);
            SWAP_F32(ReplayCamShots[i].pitch);
            SWAP_F32(ReplayCamShots[i].yaw);
            SWAP_F32(ReplayCamShots[i].roll);
            SWAP_F32(ReplayCamShots[i].distance);
            SWAP_F32(ReplayCamShots[i].fov);
            SWAP_F32(ReplayCamShots[i].rollStart);
            SWAP_F32(ReplayCamShots[i].rollEnd);
            SWAP_F32(ReplayCamShots[i].lookAheadStart);
            SWAP_F32(ReplayCamShots[i].lookAheadEnd);
            SWAP_F32(ReplayCamShots[i].fovStart);
            SWAP_F32(ReplayCamShots[i].fovEnd);
            SWAP_F32(ReplayCamShots[i].ctrlPoints[0].x);
            SWAP_F32(ReplayCamShots[i].ctrlPoints[0].y);
            SWAP_F32(ReplayCamShots[i].ctrlPoints[0].z);
            SWAP_F32(ReplayCamShots[i].ctrlPoints[1].x);
            SWAP_F32(ReplayCamShots[i].ctrlPoints[1].y);
            SWAP_F32(ReplayCamShots[i].ctrlPoints[1].z);
            SWAP_F32(ReplayCamShots[i].ctrlPoints[2].x);
            SWAP_F32(ReplayCamShots[i].ctrlPoints[2].y);
            SWAP_F32(ReplayCamShots[i].ctrlPoints[2].z);
            SWAP_F32(ReplayCamShots[i].ctrlPoints[3].x);
            SWAP_F32(ReplayCamShots[i].ctrlPoints[3].y);
            SWAP_F32(ReplayCamShots[i].ctrlPoints[3].z);
            SWAP_S16(ReplayCamShots[i].nextShots[0]);
            SWAP_S16(ReplayCamShots[i].nextShots[1]);
            SWAP_S16(ReplayCamShots[i].nextShots[2]);
            SWAP_S16(ReplayCamShots[i].nextShots[3]);
            SWAP_S16(ReplayCamShots[i].gates[0]);
            SWAP_S16(ReplayCamShots[i].gates[1]);
            SWAP_S16(ReplayCamShots[i].gates[2]);
            SWAP_S16(ReplayCamShots[i].gates[3]);
            SWAP_F32(ReplayCamShots[i].pitchStart);
            SWAP_F32(ReplayCamShots[i].pitchEnd);
            SWAP_F32(ReplayCamShots[i].yawStart);
            SWAP_F32(ReplayCamShots[i].yawEnd);
            SWAP_F32(ReplayCamShots[i].elapsedTimeFrames);
            SWAP_F32(ReplayCamShots[i].segDurationSecs0);
            SWAP_F32(ReplayCamShots[i].segDurationSecs1);
            SWAP_F32(ReplayCamShots[i].segDurationSecs2);
        }
        for (i = 0; i < NumReplayCamTriggers; i++) {
            SWAP_F32(ReplayCamTriggers[i].centerX);
            SWAP_F32(ReplayCamTriggers[i].centerZ);
            SWAP_F32(ReplayCamTriggers[i].normalX);
            SWAP_F32(ReplayCamTriggers[i].normalZ);
            SWAP_F32(ReplayCamTriggers[i].planeD);
            SWAP_F32(ReplayCamTriggers[i].halfLength);
        }
    }
}

void GetCubicBezier(Vec* ctrl, Vec* out, f32 t) {
    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);
    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);
    f32 b2 = 3.0f * t * t * (1.0f - t);
    f32 b3 = t * t * t;

    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * ctrl[3].x;
    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * ctrl[3].y;
    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * ctrl[3].z;
}

// Moves from ctrlPoints[0] to ctrlPoints[3] in a straight line, between the start and end gates.
void UpdateCameraMode0(void) {
    Vec up = { 0.0f, 1.0f, 0.0f };
    Mtx rot;
    f32 t = GetCameraGateBlendFactorMaybe();
    f32 u = 1.0f - t;
    f32 waveY;
    f32 lookAhead;

    CurrentShots[PlayerWindowToRender].fov =
        u * CurrentShots[PlayerWindowToRender].fovStart + t * CurrentShots[PlayerWindowToRender].fovEnd;
    CurrentShots[PlayerWindowToRender].pos.x = u * CurrentShots[PlayerWindowToRender].ctrlPoints[0].x +
                                               t * CurrentShots[PlayerWindowToRender].ctrlPoints[3].x;
    CurrentShots[PlayerWindowToRender].pos.y = u * CurrentShots[PlayerWindowToRender].ctrlPoints[0].y +
                                               t * CurrentShots[PlayerWindowToRender].ctrlPoints[3].y;
    CurrentShots[PlayerWindowToRender].pos.z = u * CurrentShots[PlayerWindowToRender].ctrlPoints[0].z +
                                               t * CurrentShots[PlayerWindowToRender].ctrlPoints[3].z;
    waveY = 40.0f + (CurrentWaterLevel + GetWaveHeightAt(CurrentShots[PlayerWindowToRender].pos.x,
                                                         CurrentShots[PlayerWindowToRender].pos.z));
    if (CurrentShots[PlayerWindowToRender].followWaves) {
        CurrentShots[PlayerWindowToRender].pos.y += waveY - CurrentWaterLevel;
    }
    if (CurrentShots[PlayerWindowToRender].pos.y < waveY) {
        CurrentShots[PlayerWindowToRender].pos.y = waveY;
    }
    CurrentShots[PlayerWindowToRender].lookAt.x = JetSkis[PlayerWindowToRender].position.x;
    CurrentShots[PlayerWindowToRender].lookAt.y = JetSkis[PlayerWindowToRender].position.y;
    CurrentShots[PlayerWindowToRender].lookAt.z = JetSkis[PlayerWindowToRender].position.z;
    lookAhead = u * CurrentShots[PlayerWindowToRender].lookAheadStart + t * CurrentShots[PlayerWindowToRender].lookAheadEnd;
    CurrentShots[PlayerWindowToRender].lookAt.x += lookAhead * JetSkis[PlayerWindowToRender].forwardDir.x;
    CurrentShots[PlayerWindowToRender].lookAt.z += lookAhead * JetSkis[PlayerWindowToRender].forwardDir.z;
    CurrentShots[PlayerWindowToRender].roll =
        u * CurrentShots[PlayerWindowToRender].rollStart + t * CurrentShots[PlayerWindowToRender].rollEnd;
    C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &up, &CurrentShots[PlayerWindowToRender].lookAt);
    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].roll);
    PSMTXConcat(rot, CurViewMtx, CurViewMtx);
    CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];
    CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];
    CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];
    CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];
    CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];
    CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];
}

// Moves along the Bezier curve of ctrlPoints, between the start and end gates.
void UpdateCameraMode1(void) {
    Vec up = { 0.0f, 1.0f, 0.0f };
    Mtx rot;
    f32 t = GetCameraGateBlendFactorMaybe();
    f32 u = 1.0f - t;
    f32 waveY;
    f32 lookAhead;

    CurrentShots[PlayerWindowToRender].fov = u * CurrentShots[PlayerWindowToRender].fovStart + t * CurrentShots[PlayerWindowToRender].fovEnd;
    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &CurrentShots[PlayerWindowToRender].pos, t);
    waveY = 40.0f + (CurrentWaterLevel + GetWaveHeightAt(CurrentShots[PlayerWindowToRender].pos.x, CurrentShots[PlayerWindowToRender].pos.z));
    if (CurrentShots[PlayerWindowToRender].followWaves) {
        CurrentShots[PlayerWindowToRender].pos.y += waveY - CurrentWaterLevel;
    }
    if (CurrentShots[PlayerWindowToRender].pos.y < waveY) {
        CurrentShots[PlayerWindowToRender].pos.y = waveY;
    }
    CurrentShots[PlayerWindowToRender].lookAt.x = JetSkis[PlayerWindowToRender].position.x;
    CurrentShots[PlayerWindowToRender].lookAt.y = JetSkis[PlayerWindowToRender].position.y;
    CurrentShots[PlayerWindowToRender].lookAt.z = JetSkis[PlayerWindowToRender].position.z;
    lookAhead = u * CurrentShots[PlayerWindowToRender].lookAheadStart + t * CurrentShots[PlayerWindowToRender].lookAheadEnd;
    CurrentShots[PlayerWindowToRender].lookAt.x += lookAhead * JetSkis[PlayerWindowToRender].forwardDir.x;
    CurrentShots[PlayerWindowToRender].lookAt.z += lookAhead * JetSkis[PlayerWindowToRender].forwardDir.z;
    CurrentShots[PlayerWindowToRender].roll = u * CurrentShots[PlayerWindowToRender].rollStart + t * CurrentShots[PlayerWindowToRender].rollEnd;
    C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &up, &CurrentShots[PlayerWindowToRender].lookAt);
    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].roll);
    PSMTXConcat(rot, CurViewMtx, CurViewMtx);
    CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];
    CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];
    CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];
    CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];
    CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];
    CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];
}

// Stays at ctrlPoints[0] and follows the jetski.
void UpdateCameraMode2(void) {
    Vec up = { 0.0f, 1.0f, 0.0f };
    Mtx rot;
    f32 t = GetCameraGateBlendFactorMaybe();
    f32 u = 1.0f - t;
    f32 waveY;
    f32 lookAhead;

    CurrentShots[PlayerWindowToRender].fov = u * CurrentShots[PlayerWindowToRender].fovStart + t * CurrentShots[PlayerWindowToRender].fovEnd;
    CurrentShots[PlayerWindowToRender].pos = CurrentShots[PlayerWindowToRender].ctrlPoints[0];
    waveY = 40.0f + (CurrentWaterLevel + GetWaveHeightAt(CurrentShots[PlayerWindowToRender].pos.x, CurrentShots[PlayerWindowToRender].pos.z));
    if (CurrentShots[PlayerWindowToRender].followWaves) {
        CurrentShots[PlayerWindowToRender].pos.y += waveY - CurrentWaterLevel;
    }
    if (CurrentShots[PlayerWindowToRender].pos.y < waveY) {
        CurrentShots[PlayerWindowToRender].pos.y = waveY;
    }
    CurrentShots[PlayerWindowToRender].lookAt.x = JetSkis[PlayerWindowToRender].position.x;
    CurrentShots[PlayerWindowToRender].lookAt.y = JetSkis[PlayerWindowToRender].position.y;
    CurrentShots[PlayerWindowToRender].lookAt.z = JetSkis[PlayerWindowToRender].position.z;
    lookAhead = u * CurrentShots[PlayerWindowToRender].lookAheadStart + t * CurrentShots[PlayerWindowToRender].lookAheadEnd;
    CurrentShots[PlayerWindowToRender].lookAt.x += lookAhead * JetSkis[PlayerWindowToRender].forwardDir.x;
    CurrentShots[PlayerWindowToRender].lookAt.z += lookAhead * JetSkis[PlayerWindowToRender].forwardDir.z;
    if (CurrentShots[PlayerWindowToRender].lookAt.x == CurrentShots[PlayerWindowToRender].pos.x && CurrentShots[PlayerWindowToRender].lookAt.z == CurrentShots[PlayerWindowToRender].pos.z) {
        CurrentShots[PlayerWindowToRender].lookAt.x += 1.0f;
    }
    CurrentShots[PlayerWindowToRender].roll = u * CurrentShots[PlayerWindowToRender].rollStart + t * CurrentShots[PlayerWindowToRender].rollEnd;
    C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &up, &CurrentShots[PlayerWindowToRender].lookAt);
    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].roll);
    PSMTXConcat(rot, CurViewMtx, CurViewMtx);
    CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];
    CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];
    CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];
    CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];
    CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];
    CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];
}

// fabricated: a one-parameter inline around each sinf and cosf call explains the frames of
// UpdateCameraMode3 and 10 exactly (4 bytes per call); without it they need PAD_STACK.
// TODO: find what the developers really called through.
static f32 Sin(f32 x) {
    return sinf(x);
}

static f32 Cos(f32 x) {
    return cosf(x);
}

// Orbits the jetski.
void UpdateCameraMode3(void) {
    f32 prevY = CurrentShots[PlayerWindowToRender].pos.y;
    f32 waveY;

    CurrentShots[PlayerWindowToRender].fov = CurrentShots[PlayerWindowToRender].fovStart;
    CurrentShots[PlayerWindowToRender].yaw += 1.5f;
    if (CurrentShots[PlayerWindowToRender].yaw >= 360.0f) {
        CurrentShots[PlayerWindowToRender].yaw -= 360.0f;
    }
    CurrentShots[PlayerWindowToRender].lookAt.x = JetSkis[PlayerWindowToRender].position.x;
    CurrentShots[PlayerWindowToRender].lookAt.y = 25.0f + JetSkis[PlayerWindowToRender].position.y;
    CurrentShots[PlayerWindowToRender].lookAt.z = JetSkis[PlayerWindowToRender].position.z;
    CurrentShots[PlayerWindowToRender].up.x = 0.0f;
    CurrentShots[PlayerWindowToRender].up.y = 1.0f;
    CurrentShots[PlayerWindowToRender].up.z = 0.0f;
    CurrentShots[PlayerWindowToRender].pos.x = Sin(3.14159f * CurrentShots[PlayerWindowToRender].yaw / 180.0f);
    CurrentShots[PlayerWindowToRender].pos.y = 0.0f;
    CurrentShots[PlayerWindowToRender].pos.z = Cos(3.14159f * CurrentShots[PlayerWindowToRender].yaw / 180.0f);
    CurrentShots[PlayerWindowToRender].pos.x *= Cos(3.14159f * CurrentShots[PlayerWindowToRender].pitch / 180.0f);
    CurrentShots[PlayerWindowToRender].pos.y = Sin(3.14159f * CurrentShots[PlayerWindowToRender].pitch / 180.0f);
    CurrentShots[PlayerWindowToRender].pos.z *= Cos(3.14159f * CurrentShots[PlayerWindowToRender].pitch / 180.0f);
    CurrentShots[PlayerWindowToRender].pos.x *= CurrentShots[PlayerWindowToRender].distance;
    CurrentShots[PlayerWindowToRender].pos.y *= CurrentShots[PlayerWindowToRender].distance;
    CurrentShots[PlayerWindowToRender].pos.z *= CurrentShots[PlayerWindowToRender].distance;
    CurrentShots[PlayerWindowToRender].pos.x += JetSkis[PlayerWindowToRender].position.x;
    CurrentShots[PlayerWindowToRender].pos.y += JetSkis[PlayerWindowToRender].position.y;
    CurrentShots[PlayerWindowToRender].pos.z += JetSkis[PlayerWindowToRender].position.z;
    if (!CameraCutFlag[PlayerWindowToRender]) {
        CurrentShots[PlayerWindowToRender].pos.y = prevY + 0.03f * (CurrentShots[PlayerWindowToRender].pos.y - prevY);
    }
    waveY = 40.0f + (CurrentWaterLevel + GetWaveHeightAt(CurrentShots[PlayerWindowToRender].pos.x, CurrentShots[PlayerWindowToRender].pos.z));
    if (CurrentShots[PlayerWindowToRender].pos.y < waveY) {
        CurrentShots[PlayerWindowToRender].pos.y = waveY;
    }
    C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &CurrentShots[PlayerWindowToRender].up, &CurrentShots[PlayerWindowToRender].lookAt);
    CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];
    CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];
    CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];
    CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];
    CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];
    CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];
}

// Rides along behind and above the jetski, looking past it.
void UpdateCameraMode4(void) {
    f32 waveY;

    CurrentShots[PlayerWindowToRender].fov = CurrentShots[PlayerWindowToRender].fovStart;
    CurrentShots[PlayerWindowToRender].pos.x = JetSkis[PlayerWindowToRender].position.x + CurrentShots[PlayerWindowToRender].distance * (CameraMode4Dir.x * JetSkis[PlayerWindowToRender].leftDir.x + CameraMode4Dir.y * JetSkis[PlayerWindowToRender].upDir.x +
                                                  CameraMode4Dir.z * JetSkis[PlayerWindowToRender].forwardDir.x);
    CurrentShots[PlayerWindowToRender].pos.y = JetSkis[PlayerWindowToRender].position.y + CurrentShots[PlayerWindowToRender].distance * (CameraMode4Dir.x * JetSkis[PlayerWindowToRender].leftDir.y + CameraMode4Dir.y * JetSkis[PlayerWindowToRender].upDir.y +
                                                  CameraMode4Dir.z * JetSkis[PlayerWindowToRender].forwardDir.y);
    CurrentShots[PlayerWindowToRender].pos.z = JetSkis[PlayerWindowToRender].position.z + CurrentShots[PlayerWindowToRender].distance * (CameraMode4Dir.x * JetSkis[PlayerWindowToRender].leftDir.z + CameraMode4Dir.y * JetSkis[PlayerWindowToRender].upDir.z +
                                                  CameraMode4Dir.z * JetSkis[PlayerWindowToRender].forwardDir.z);
    waveY = 40.0f + (CurrentWaterLevel + GetWaveHeightAt(CurrentShots[PlayerWindowToRender].pos.x, CurrentShots[PlayerWindowToRender].pos.z));
    if (CurrentShots[PlayerWindowToRender].pos.y < waveY) {
        CurrentShots[PlayerWindowToRender].pos.y = waveY;
    }
    CurrentShots[PlayerWindowToRender].lookAt.x = 10.0f * JetSkis[PlayerWindowToRender].forwardDir.x + CurrentShots[PlayerWindowToRender].pos.x;
    CurrentShots[PlayerWindowToRender].lookAt.y = 10.0f * JetSkis[PlayerWindowToRender].forwardDir.y + CurrentShots[PlayerWindowToRender].pos.y;
    CurrentShots[PlayerWindowToRender].lookAt.z = 10.0f * JetSkis[PlayerWindowToRender].forwardDir.z + CurrentShots[PlayerWindowToRender].pos.z;
    CurrentShots[PlayerWindowToRender].up.x = JetSkis[PlayerWindowToRender].upDir.x;
    CurrentShots[PlayerWindowToRender].up.y = JetSkis[PlayerWindowToRender].upDir.y;
    CurrentShots[PlayerWindowToRender].up.z = JetSkis[PlayerWindowToRender].upDir.z;
    C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &CurrentShots[PlayerWindowToRender].up, &CurrentShots[PlayerWindowToRender].lookAt);
    CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];
    CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];
    CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];
    CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];
    CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];
    CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];
}

// Rides along in front of the jetski, looking back at it.
void UpdateCameraMode5(void) {
    f32 waveY;

    CurrentShots[PlayerWindowToRender].fov = CurrentShots[PlayerWindowToRender].fovStart;
    CurrentShots[PlayerWindowToRender].pos.x = JetSkis[PlayerWindowToRender].position.x + CurrentShots[PlayerWindowToRender].distance * (CameraMode5Dir.x * JetSkis[PlayerWindowToRender].leftDir.x + CameraMode5Dir.y * JetSkis[PlayerWindowToRender].upDir.x +
                                                  CameraMode5Dir.z * JetSkis[PlayerWindowToRender].forwardDir.x);
    CurrentShots[PlayerWindowToRender].pos.y = JetSkis[PlayerWindowToRender].position.y + CurrentShots[PlayerWindowToRender].distance * (CameraMode5Dir.x * JetSkis[PlayerWindowToRender].leftDir.y + CameraMode5Dir.y * JetSkis[PlayerWindowToRender].upDir.y +
                                                  CameraMode5Dir.z * JetSkis[PlayerWindowToRender].forwardDir.y);
    CurrentShots[PlayerWindowToRender].pos.z = JetSkis[PlayerWindowToRender].position.z + CurrentShots[PlayerWindowToRender].distance * (CameraMode5Dir.x * JetSkis[PlayerWindowToRender].leftDir.z + CameraMode5Dir.y * JetSkis[PlayerWindowToRender].upDir.z +
                                                  CameraMode5Dir.z * JetSkis[PlayerWindowToRender].forwardDir.z);
    waveY = 40.0f + (CurrentWaterLevel + GetWaveHeightAt(CurrentShots[PlayerWindowToRender].pos.x, CurrentShots[PlayerWindowToRender].pos.z));
    if (CurrentShots[PlayerWindowToRender].pos.y < waveY) {
        CurrentShots[PlayerWindowToRender].pos.y = waveY;
    }
    CurrentShots[PlayerWindowToRender].lookAt.x = -10.0f * JetSkis[PlayerWindowToRender].forwardDir.x + CurrentShots[PlayerWindowToRender].pos.x;
    CurrentShots[PlayerWindowToRender].lookAt.y = -10.0f * JetSkis[PlayerWindowToRender].forwardDir.y + CurrentShots[PlayerWindowToRender].pos.y;
    CurrentShots[PlayerWindowToRender].lookAt.z = -10.0f * JetSkis[PlayerWindowToRender].forwardDir.z + CurrentShots[PlayerWindowToRender].pos.z;
    CurrentShots[PlayerWindowToRender].up.x = JetSkis[PlayerWindowToRender].upDir.x;
    CurrentShots[PlayerWindowToRender].up.y = JetSkis[PlayerWindowToRender].upDir.y;
    CurrentShots[PlayerWindowToRender].up.z = JetSkis[PlayerWindowToRender].upDir.z;
    C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &CurrentShots[PlayerWindowToRender].up, &CurrentShots[PlayerWindowToRender].lookAt);
    CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];
    CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];
    CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];
    CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];
    CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];
    CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];
}

// Rides along behind the jetski, looking ahead.
void UpdateCameraMode6(void) {
    f32 waveY;

    CurrentShots[PlayerWindowToRender].fov = CurrentShots[PlayerWindowToRender].fovStart;
    CurrentShots[PlayerWindowToRender].pos.x = JetSkis[PlayerWindowToRender].position.x + CurrentShots[PlayerWindowToRender].distance * (CameraMode6Dir.x * JetSkis[PlayerWindowToRender].leftDir.x + CameraMode6Dir.y * JetSkis[PlayerWindowToRender].upDir.x +
                                                  CameraMode6Dir.z * JetSkis[PlayerWindowToRender].forwardDir.x);
    CurrentShots[PlayerWindowToRender].pos.y = JetSkis[PlayerWindowToRender].position.y + CurrentShots[PlayerWindowToRender].distance * (CameraMode6Dir.x * JetSkis[PlayerWindowToRender].leftDir.y + CameraMode6Dir.y * JetSkis[PlayerWindowToRender].upDir.y +
                                                  CameraMode6Dir.z * JetSkis[PlayerWindowToRender].forwardDir.y);
    CurrentShots[PlayerWindowToRender].pos.z = JetSkis[PlayerWindowToRender].position.z + CurrentShots[PlayerWindowToRender].distance * (CameraMode6Dir.x * JetSkis[PlayerWindowToRender].leftDir.z + CameraMode6Dir.y * JetSkis[PlayerWindowToRender].upDir.z +
                                                  CameraMode6Dir.z * JetSkis[PlayerWindowToRender].forwardDir.z);
    waveY = 40.0f + (CurrentWaterLevel + GetWaveHeightAt(CurrentShots[PlayerWindowToRender].pos.x, CurrentShots[PlayerWindowToRender].pos.z));
    if (CurrentShots[PlayerWindowToRender].pos.y < waveY) {
        CurrentShots[PlayerWindowToRender].pos.y = waveY;
    }
    CurrentShots[PlayerWindowToRender].lookAt.x = 10.0f * JetSkis[PlayerWindowToRender].forwardDir.x + CurrentShots[PlayerWindowToRender].pos.x;
    CurrentShots[PlayerWindowToRender].lookAt.y = 10.0f * JetSkis[PlayerWindowToRender].forwardDir.y + CurrentShots[PlayerWindowToRender].pos.y;
    CurrentShots[PlayerWindowToRender].lookAt.z = 10.0f * JetSkis[PlayerWindowToRender].forwardDir.z + CurrentShots[PlayerWindowToRender].pos.z;
    CurrentShots[PlayerWindowToRender].up.x = JetSkis[PlayerWindowToRender].upDir.x;
    CurrentShots[PlayerWindowToRender].up.y = JetSkis[PlayerWindowToRender].upDir.y;
    CurrentShots[PlayerWindowToRender].up.z = JetSkis[PlayerWindowToRender].upDir.z;
    C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &CurrentShots[PlayerWindowToRender].up, &CurrentShots[PlayerWindowToRender].lookAt);
    CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];
    CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];
    CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];
    CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];
    CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];
    CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];
}

// Looks straight down at the jetski from above.
void UpdateCameraMode7(void) {
    f32 waveY;

    CurrentShots[PlayerWindowToRender].fov = CurrentShots[PlayerWindowToRender].fovStart;
    CurrentShots[PlayerWindowToRender].pos.x = JetSkis[PlayerWindowToRender].position.x + CurrentShots[PlayerWindowToRender].distance * (CameraMode7Dir.x * JetSkis[PlayerWindowToRender].leftDir.x + CameraMode7Dir.y * JetSkis[PlayerWindowToRender].upDir.x +
                                                  CameraMode7Dir.z * JetSkis[PlayerWindowToRender].forwardDir.x);
    CurrentShots[PlayerWindowToRender].pos.y = JetSkis[PlayerWindowToRender].position.y + CurrentShots[PlayerWindowToRender].distance * (CameraMode7Dir.x * JetSkis[PlayerWindowToRender].leftDir.y + CameraMode7Dir.y * JetSkis[PlayerWindowToRender].upDir.y +
                                                  CameraMode7Dir.z * JetSkis[PlayerWindowToRender].forwardDir.y);
    CurrentShots[PlayerWindowToRender].pos.z = JetSkis[PlayerWindowToRender].position.z + CurrentShots[PlayerWindowToRender].distance * (CameraMode7Dir.x * JetSkis[PlayerWindowToRender].leftDir.z + CameraMode7Dir.y * JetSkis[PlayerWindowToRender].upDir.z +
                                                  CameraMode7Dir.z * JetSkis[PlayerWindowToRender].forwardDir.z);
    waveY = 40.0f + (CurrentWaterLevel + GetWaveHeightAt(CurrentShots[PlayerWindowToRender].pos.x, CurrentShots[PlayerWindowToRender].pos.z));
    if (CurrentShots[PlayerWindowToRender].pos.y < waveY) {
        CurrentShots[PlayerWindowToRender].pos.y = waveY;
    }
    CurrentShots[PlayerWindowToRender].lookAt.x = 100.0f * JetSkis[PlayerWindowToRender].forwardDir.x + JetSkis[PlayerWindowToRender].position.x;
    CurrentShots[PlayerWindowToRender].lookAt.y = 100.0f * JetSkis[PlayerWindowToRender].forwardDir.y + JetSkis[PlayerWindowToRender].position.y;
    CurrentShots[PlayerWindowToRender].lookAt.z = 100.0f * JetSkis[PlayerWindowToRender].forwardDir.z + JetSkis[PlayerWindowToRender].position.z;
    CurrentShots[PlayerWindowToRender].up.x = JetSkis[PlayerWindowToRender].forwardDir.x;
    CurrentShots[PlayerWindowToRender].up.y = JetSkis[PlayerWindowToRender].forwardDir.y;
    CurrentShots[PlayerWindowToRender].up.z = JetSkis[PlayerWindowToRender].forwardDir.z;
    C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &CurrentShots[PlayerWindowToRender].up, &CurrentShots[PlayerWindowToRender].lookAt);
    CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];
    CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];
    CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];
    CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];
    CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];
    CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];
}

// Rides along beside the jetski at distance, looking at it, with the side direction eased.
void UpdateCameraMode8(void) {
    Vec side;
    Vec up = { 0.0f, 1.0f, 0.0f };
    f32 scale;
    f32 waveY;

    CurrentShots[PlayerWindowToRender].fov = CurrentShots[PlayerWindowToRender].fovStart;
    side.x = JetSkis[PlayerWindowToRender].forwardDir.x;
    side.z = JetSkis[PlayerWindowToRender].forwardDir.z;
    side.y = 0.0f;
    PSVECCrossProduct(&side, &up, &side);
    scale = 1.0f / sqrtf(side.x * side.x + side.z * side.z);
    side.x *= scale;
    side.z *= scale;
    if (!CameraCutFlag[PlayerWindowToRender]) {
        if (JetSkis[PlayerWindowToRender].diveState == 4) {
            side = SmoothedForward[PlayerWindowToRender];
        } else {
            side.x -= SmoothedForward[PlayerWindowToRender].x;
            side.z -= SmoothedForward[PlayerWindowToRender].z;
            side.x = 0.2f * side.x + SmoothedForward[PlayerWindowToRender].x;
            side.z = 0.2f * side.z + SmoothedForward[PlayerWindowToRender].z;
        }
    }
    SmoothedForward[PlayerWindowToRender] = side;
    CurrentShots[PlayerWindowToRender].pos.x = JetSkis[PlayerWindowToRender].position.x + side.x * CurrentShots[PlayerWindowToRender].distance;
    CurrentShots[PlayerWindowToRender].pos.y = 50.0f + JetSkis[PlayerWindowToRender].position.y;
    CurrentShots[PlayerWindowToRender].pos.z = JetSkis[PlayerWindowToRender].position.z + side.z * CurrentShots[PlayerWindowToRender].distance;
    waveY = 40.0f + (CurrentWaterLevel + GetWaveHeightAt(CurrentShots[PlayerWindowToRender].pos.x, CurrentShots[PlayerWindowToRender].pos.z));
    if (CurrentShots[PlayerWindowToRender].pos.y < waveY) {
        CurrentShots[PlayerWindowToRender].pos.y = waveY;
    }
    CurrentShots[PlayerWindowToRender].lookAt.x = JetSkis[PlayerWindowToRender].position.x;
    CurrentShots[PlayerWindowToRender].lookAt.y = JetSkis[PlayerWindowToRender].position.y;
    CurrentShots[PlayerWindowToRender].lookAt.z = JetSkis[PlayerWindowToRender].position.z;
    CurrentShots[PlayerWindowToRender].up.x = 0.0f;
    CurrentShots[PlayerWindowToRender].up.y = 1.0f;
    CurrentShots[PlayerWindowToRender].up.z = 0.0f;
    C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &CurrentShots[PlayerWindowToRender].up, &CurrentShots[PlayerWindowToRender].lookAt);
    CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];
    CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];
    CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];
    CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];
    CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];
    CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];
}

// On the rider's head, turned by yaw: a first-person view.
void UpdateCameraMode9(void) {
    Mtx rot;
    f32 upX;
    f32 upY;
    f32 upZ;
    f32 waveY;

    if (CameraCutFlag[PlayerWindowToRender]) {
        CurrentShots[PlayerWindowToRender].pitch = CurrentShots[PlayerWindowToRender].yaw = CurrentShots[PlayerWindowToRender].roll = 0.0f;
    }
    CurrentShots[PlayerWindowToRender].fov = CurrentShots[PlayerWindowToRender].fovStart;
    CurrentShots[PlayerWindowToRender].pos.x = JetSkis[PlayerWindowToRender].position.x + (upX = 60.0f * JetSkis[PlayerWindowToRender].upDir.x);
    CurrentShots[PlayerWindowToRender].pos.y = JetSkis[PlayerWindowToRender].position.y + (upY = 60.0f * JetSkis[PlayerWindowToRender].upDir.y);
    CurrentShots[PlayerWindowToRender].pos.z = JetSkis[PlayerWindowToRender].position.z + (upZ = 60.0f * JetSkis[PlayerWindowToRender].upDir.z);
    if (ReplayTargetMode == 7 && ReplayCameraSelection == 1) {
        CurrentShots[PlayerWindowToRender].pos.x -= upX;
        CurrentShots[PlayerWindowToRender].pos.y -= upY;
        CurrentShots[PlayerWindowToRender].pos.z -= upZ;
    }
    waveY = 10.0f + (40.0f + (CurrentWaterLevel + GetWaveHeightAt(CurrentShots[PlayerWindowToRender].pos.x, CurrentShots[PlayerWindowToRender].pos.z)));
    if (CurrentShots[PlayerWindowToRender].pos.y < waveY) {
        CurrentShots[PlayerWindowToRender].pos.y = waveY;
    }
    CurrentShots[PlayerWindowToRender].lookAt.x = 10.0f * JetSkis[PlayerWindowToRender].forwardDir.x;
    CurrentShots[PlayerWindowToRender].lookAt.y = 10.0f * JetSkis[PlayerWindowToRender].forwardDir.y;
    CurrentShots[PlayerWindowToRender].lookAt.z = 10.0f * JetSkis[PlayerWindowToRender].forwardDir.z;
    CurrentShots[PlayerWindowToRender].up.x = JetSkis[PlayerWindowToRender].upDir.x;
    CurrentShots[PlayerWindowToRender].up.y = JetSkis[PlayerWindowToRender].upDir.y;
    CurrentShots[PlayerWindowToRender].up.z = JetSkis[PlayerWindowToRender].upDir.z;
    MTXRotRad(rot, 'y', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].yaw);
    PSMTXMultVec(rot, &CurrentShots[PlayerWindowToRender].lookAt, &CurrentShots[PlayerWindowToRender].lookAt);
    CurrentShots[PlayerWindowToRender].lookAt.x += CurrentShots[PlayerWindowToRender].pos.x;
    CurrentShots[PlayerWindowToRender].lookAt.y += CurrentShots[PlayerWindowToRender].pos.y;
    CurrentShots[PlayerWindowToRender].lookAt.z += CurrentShots[PlayerWindowToRender].pos.z;
    PSMTXMultVec(rot, &CurrentShots[PlayerWindowToRender].up, &CurrentShots[PlayerWindowToRender].up);
    C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &CurrentShots[PlayerWindowToRender].up, &CurrentShots[PlayerWindowToRender].lookAt);
    CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];
    CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];
    CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];
    CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];
    CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];
    CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];
    CurrentShots[PlayerWindowToRender].lookAt.x = 10.0f * CurrentShots[PlayerWindowToRender].forward.x + CurrentShots[PlayerWindowToRender].pos.x;
    CurrentShots[PlayerWindowToRender].lookAt.y = 10.0f * CurrentShots[PlayerWindowToRender].forward.y + CurrentShots[PlayerWindowToRender].pos.y;
    CurrentShots[PlayerWindowToRender].lookAt.z = 10.0f * CurrentShots[PlayerWindowToRender].forward.z + CurrentShots[PlayerWindowToRender].pos.z;
}

// Stays at ctrlPoints[0] and looks along pitch and yaw, then cuts to the next shot when its time is up.
void UpdateCameraMode10(void) {
    Mtx rot;
    f32 waveY;

    if (CameraCutFlag[PlayerWindowToRender]) {
        CurrentShots[PlayerWindowToRender].elapsedTimeFrames = 0.0f;
    }
    CurrentShots[PlayerWindowToRender].fov = CurrentShots[PlayerWindowToRender].fovStart;
    CurrentShots[PlayerWindowToRender].pos = CurrentShots[PlayerWindowToRender].ctrlPoints[0];
    waveY = 40.0f + (CurrentWaterLevel + GetWaveHeightAt(CurrentShots[PlayerWindowToRender].pos.x, CurrentShots[PlayerWindowToRender].pos.z));
    if (CurrentShots[PlayerWindowToRender].followWaves) {
        CurrentShots[PlayerWindowToRender].pos.y += waveY - CurrentWaterLevel;
    }
    if (CurrentShots[PlayerWindowToRender].pos.y < waveY) {
        CurrentShots[PlayerWindowToRender].pos.y = waveY;
    }
    CurrentShots[PlayerWindowToRender].up.x = 0.0f;
    CurrentShots[PlayerWindowToRender].up.y = 1.0f;
    CurrentShots[PlayerWindowToRender].up.z = 0.0f;
    CurrentShots[PlayerWindowToRender].lookAt.x = Sin(3.14159f * CurrentShots[PlayerWindowToRender].yaw / 180.0f);
    CurrentShots[PlayerWindowToRender].lookAt.y = 0.0f;
    CurrentShots[PlayerWindowToRender].lookAt.z = Cos(3.14159f * CurrentShots[PlayerWindowToRender].yaw / 180.0f);
    CurrentShots[PlayerWindowToRender].lookAt.x *= Cos(3.14159f * CurrentShots[PlayerWindowToRender].pitch / 180.0f);
    CurrentShots[PlayerWindowToRender].lookAt.y = Sin(3.14159f * CurrentShots[PlayerWindowToRender].pitch / 180.0f);
    CurrentShots[PlayerWindowToRender].lookAt.z *= Cos(3.14159f * CurrentShots[PlayerWindowToRender].pitch / 180.0f);
    CurrentShots[PlayerWindowToRender].lookAt.x += CurrentShots[PlayerWindowToRender].pos.x;
    CurrentShots[PlayerWindowToRender].lookAt.y += CurrentShots[PlayerWindowToRender].pos.y;
    CurrentShots[PlayerWindowToRender].lookAt.z += CurrentShots[PlayerWindowToRender].pos.z;
    C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &CurrentShots[PlayerWindowToRender].up, &CurrentShots[PlayerWindowToRender].lookAt);
    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].roll);
    PSMTXConcat(rot, CurViewMtx, CurViewMtx);
    CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];
    CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];
    CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];
    CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];
    CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];
    CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];
    CurrentShots[PlayerWindowToRender].elapsedTimeFrames += 1.0f;
    if (NextGameState == 9 || NextGameState == 10 || lbl_80691188 == 1) {
        if (CurrentShotIndex[PlayerWindowToRender] < NumReplayCameraShots - 1 &&
            CurrentShots[PlayerWindowToRender].elapsedTimeFrames >= 30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs2) {
            CurrentShotIndex[PlayerWindowToRender]++;
            CurrentShots[PlayerWindowToRender] = ReplayCamShots[CurrentShotIndex[PlayerWindowToRender]];
            CameraCutFlag[PlayerWindowToRender] = 1;
            UpdateReplayCameraFunctionArray[CurrentShots[PlayerWindowToRender].cameraType]();
        }
    }
}

// Rides along with the jetski at ctrlPoints[0] in its side, up and forward axes, looking along pitch and yaw in them.
// The axes are the jetski's own with followWaves, else level ones, and are eased; while it dives or flies they're kept.
void UpdateCameraMode11(void) {
    Vec dir;
    Vec up = { 0.0f, 1.0f, 0.0f };
    Vec forward;
    Vec side;
    Mtx rot;
    f32 scale;
    f32 waveY;

    PAD_STACK(4);

    CurrentShots[PlayerWindowToRender].fov = CurrentShots[PlayerWindowToRender].fovStart;
    if ((JetSkis[PlayerWindowToRender].diveState != 2 && JetSkis[PlayerWindowToRender].diveState != 1 && JetSkis[PlayerWindowToRender].diveState != 4) ||
        CameraCutFlag[PlayerWindowToRender]) {
        if (CurrentShots[PlayerWindowToRender].followWaves) {
            forward.x = JetSkis[PlayerWindowToRender].forwardDir.x;
            forward.y = JetSkis[PlayerWindowToRender].forwardDir.y;
            forward.z = JetSkis[PlayerWindowToRender].forwardDir.z;
            up.x = JetSkis[PlayerWindowToRender].upDir.x;
            up.y = JetSkis[PlayerWindowToRender].upDir.y;
            up.z = JetSkis[PlayerWindowToRender].upDir.z;
            side.x = -JetSkis[PlayerWindowToRender].leftDir.x;
            side.y = -JetSkis[PlayerWindowToRender].leftDir.y;
            side.z = -JetSkis[PlayerWindowToRender].leftDir.z;
        } else {
            dir.x = JetSkis[PlayerWindowToRender].forwardDir.x;
            dir.z = JetSkis[PlayerWindowToRender].forwardDir.z;
            dir.y = 0.0f;
            PSVECCrossProduct(&dir, &up, &side);
            scale = 1.0f / sqrtf(side.x * side.x + side.z * side.z);
            side.x *= scale;
            side.z *= scale;
            up.x = 0.0f;
            up.y = 1.0f;
            up.z = 0.0f;
            forward.x = side.z;
            forward.y = 0.0f;
            forward.z = -side.x;
        }
    } else {
        up.x = 0.0f;
        up.y = 1.0f;
        up.z = 0.0f;
        scale = 1.0f / sqrtf(SmoothedSide[PlayerWindowToRender].x * SmoothedSide[PlayerWindowToRender].x +
                             SmoothedSide[PlayerWindowToRender].z * SmoothedSide[PlayerWindowToRender].z);
        side.x = scale * SmoothedSide[PlayerWindowToRender].x;
        side.z = scale * SmoothedSide[PlayerWindowToRender].z;
        side.y = 0.0f;
        scale = 1.0f / sqrtf(SmoothedForward[PlayerWindowToRender].x * SmoothedForward[PlayerWindowToRender].x +
                             SmoothedForward[PlayerWindowToRender].z * SmoothedForward[PlayerWindowToRender].z);
        forward.x = scale * SmoothedForward[PlayerWindowToRender].x;
        forward.z = scale * SmoothedForward[PlayerWindowToRender].z;
        forward.y = 0.0f;
    }
    if (!CameraCutFlag[PlayerWindowToRender]) {
        forward.x -= SmoothedForward[PlayerWindowToRender].x;
        forward.y -= SmoothedForward[PlayerWindowToRender].y;
        forward.z -= SmoothedForward[PlayerWindowToRender].z;
        forward.x = 0.2f * forward.x + SmoothedForward[PlayerWindowToRender].x;
        forward.y = 0.2f * forward.y + SmoothedForward[PlayerWindowToRender].y;
        forward.z = 0.2f * forward.z + SmoothedForward[PlayerWindowToRender].z;
        up.x -= SmoothedUp[PlayerWindowToRender].x;
        up.y -= SmoothedUp[PlayerWindowToRender].y;
        up.z -= SmoothedUp[PlayerWindowToRender].z;
        up.x = 0.2f * up.x + SmoothedUp[PlayerWindowToRender].x;
        up.y = 0.2f * up.y + SmoothedUp[PlayerWindowToRender].y;
        up.z = 0.2f * up.z + SmoothedUp[PlayerWindowToRender].z;
        side.x -= SmoothedSide[PlayerWindowToRender].x;
        side.y -= SmoothedSide[PlayerWindowToRender].y;
        side.z -= SmoothedSide[PlayerWindowToRender].z;
        side.x = 0.2f * side.x + SmoothedSide[PlayerWindowToRender].x;
        side.y = 0.2f * side.y + SmoothedSide[PlayerWindowToRender].y;
        side.z = 0.2f * side.z + SmoothedSide[PlayerWindowToRender].z;
    }
    SmoothedForward[PlayerWindowToRender] = forward;
    SmoothedUp[PlayerWindowToRender] = up;
    SmoothedSide[PlayerWindowToRender] = side;
    CurrentShots[PlayerWindowToRender].pos.x = JetSkis[PlayerWindowToRender].position.x + side.x * CurrentShots[PlayerWindowToRender].ctrlPoints[0].x +
                                               up.x * CurrentShots[PlayerWindowToRender].ctrlPoints[0].y + forward.x * CurrentShots[PlayerWindowToRender].ctrlPoints[0].z;
    CurrentShots[PlayerWindowToRender].pos.y = JetSkis[PlayerWindowToRender].position.y + side.y * CurrentShots[PlayerWindowToRender].ctrlPoints[0].x +
                                               up.y * CurrentShots[PlayerWindowToRender].ctrlPoints[0].y + forward.y * CurrentShots[PlayerWindowToRender].ctrlPoints[0].z;
    CurrentShots[PlayerWindowToRender].pos.z = JetSkis[PlayerWindowToRender].position.z + side.z * CurrentShots[PlayerWindowToRender].ctrlPoints[0].x +
                                               up.z * CurrentShots[PlayerWindowToRender].ctrlPoints[0].y + forward.z * CurrentShots[PlayerWindowToRender].ctrlPoints[0].z;
    waveY = 10.0f + (CurrentWaterLevel + GetWaveHeightAt(CurrentShots[PlayerWindowToRender].pos.x, CurrentShots[PlayerWindowToRender].pos.z));
    if (CurrentShots[PlayerWindowToRender].pos.y < waveY) {
        CurrentShots[PlayerWindowToRender].pos.y = waveY;
    }
    CurrentShots[PlayerWindowToRender].lookAt.x = Sin(3.14159f * CurrentShots[PlayerWindowToRender].yaw / 180.0f);
    CurrentShots[PlayerWindowToRender].lookAt.y = 0.0f;
    CurrentShots[PlayerWindowToRender].lookAt.z = Cos(3.14159f * CurrentShots[PlayerWindowToRender].yaw / 180.0f);
    CurrentShots[PlayerWindowToRender].lookAt.x *= Cos(3.14159f * CurrentShots[PlayerWindowToRender].pitch / 180.0f);
    CurrentShots[PlayerWindowToRender].lookAt.y = Sin(3.14159f * CurrentShots[PlayerWindowToRender].pitch / 180.0f);
    CurrentShots[PlayerWindowToRender].lookAt.z *= Cos(3.14159f * CurrentShots[PlayerWindowToRender].pitch / 180.0f);
    dir.x = side.x * CurrentShots[PlayerWindowToRender].lookAt.x + up.x * CurrentShots[PlayerWindowToRender].lookAt.y + forward.x * CurrentShots[PlayerWindowToRender].lookAt.z;
    dir.y = side.y * CurrentShots[PlayerWindowToRender].lookAt.x + up.y * CurrentShots[PlayerWindowToRender].lookAt.y + forward.y * CurrentShots[PlayerWindowToRender].lookAt.z;
    dir.z = side.z * CurrentShots[PlayerWindowToRender].lookAt.x + up.z * CurrentShots[PlayerWindowToRender].lookAt.y + forward.z * CurrentShots[PlayerWindowToRender].lookAt.z;
    CurrentShots[PlayerWindowToRender].lookAt.x = dir.x + CurrentShots[PlayerWindowToRender].pos.x;
    CurrentShots[PlayerWindowToRender].lookAt.y = dir.y + CurrentShots[PlayerWindowToRender].pos.y;
    CurrentShots[PlayerWindowToRender].lookAt.z = dir.z + CurrentShots[PlayerWindowToRender].pos.z;
    CurrentShots[PlayerWindowToRender].up.x = up.x;
    CurrentShots[PlayerWindowToRender].up.y = up.y;
    CurrentShots[PlayerWindowToRender].up.z = up.z;
    C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &CurrentShots[PlayerWindowToRender].up, &CurrentShots[PlayerWindowToRender].lookAt);
    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].roll);
    PSMTXConcat(rot, CurViewMtx, CurViewMtx);
    CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];
    CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];
    CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];
    CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];
    CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];
    CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];
}

// Moves along the Bezier curve of ctrlPoints, easing in and out over segDurationSecs0.
/// In the course intro, the last shot ends on the race camera, so that the race starts without a cut.
void UpdateCameraMode12(void) {
    Vec up = { 0.0f, 1.0f, 0.0f };
    Mtx rot;
    f32 t;
    f32 u;
    f32 waveY;
    f32 lookAhead;

    if (CameraCutFlag[PlayerWindowToRender]) {
        CurrentShots[PlayerWindowToRender].elapsedTimeFrames = 0.0f;
        CurrentShots[PlayerWindowToRender].segDurationSecs2 = 0.0f;
        CurrentShots[PlayerWindowToRender].segDurationSecs1 = 0.0f;
    }
    if (IntroCameraActive && NextGameState == 5) {
        if (NumReplayCameraShots - 1 == CurrentShotIndex[PlayerWindowToRender]) {
            CurrentShots[PlayerWindowToRender].ctrlPoints[3].x = Cameras[PlayerWindowToRender].camPos.x;
            CurrentShots[PlayerWindowToRender].ctrlPoints[3].y = Cameras[PlayerWindowToRender].camPos.y;
            CurrentShots[PlayerWindowToRender].ctrlPoints[3].z = Cameras[PlayerWindowToRender].camPos.z;
            CurrentShots[PlayerWindowToRender].fovEnd = Cameras[PlayerWindowToRender].currentFov;
        }
    }
    t = CurrentShots[PlayerWindowToRender].elapsedTimeFrames / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);
    if (t < 0.0f) {
        t = 0.0f;
    } else if (t > 1.0f) {
        t = 1.0f;
    }
    t = CosSmoothstep(t);
    if (IntroCameraActive && NextGameState == 5) {
        if (NumReplayCameraShots - 1 == CurrentShotIndex[PlayerWindowToRender]) {
            ((f32*)CurrentShots[PlayerWindowToRender].nextShots)[0] = t * Cameras[PlayerWindowToRender].field9_0x60;
            ((f32*)CurrentShots[PlayerWindowToRender].nextShots)[1] = t * Cameras[PlayerWindowToRender].tiltMaybe;
            IntroCamProjOffsetActive = 1;
        }
    }
    u = 1.0f - t;
    CurrentShots[PlayerWindowToRender].fov = u * CurrentShots[PlayerWindowToRender].fovStart + t * CurrentShots[PlayerWindowToRender].fovEnd;
    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &CurrentShots[PlayerWindowToRender].pos, t);
    waveY = 40.0f + (CurrentWaterLevel + GetWaveHeightAt(CurrentShots[PlayerWindowToRender].pos.x, CurrentShots[PlayerWindowToRender].pos.z));
    if (CurrentShots[PlayerWindowToRender].followWaves) {
        CurrentShots[PlayerWindowToRender].pos.y += waveY - CurrentWaterLevel;
    }
    if (CurrentShots[PlayerWindowToRender].pos.y < waveY) {
        CurrentShots[PlayerWindowToRender].pos.y = waveY;
    }
    CurrentShots[PlayerWindowToRender].lookAt.x = JetSkis[PlayerWindowToRender].position.x;
    CurrentShots[PlayerWindowToRender].lookAt.y = JetSkis[PlayerWindowToRender].position.y;
    CurrentShots[PlayerWindowToRender].lookAt.z = JetSkis[PlayerWindowToRender].position.z;
    lookAhead = u * CurrentShots[PlayerWindowToRender].lookAheadStart + t * CurrentShots[PlayerWindowToRender].lookAheadEnd;
    CurrentShots[PlayerWindowToRender].lookAt.x += lookAhead * JetSkis[PlayerWindowToRender].forwardDir.x;
    CurrentShots[PlayerWindowToRender].lookAt.z += lookAhead * JetSkis[PlayerWindowToRender].forwardDir.z;
    if (IntroCameraActive && NextGameState == 5 && NumReplayCameraShots - 1 == CurrentShotIndex[PlayerWindowToRender]) {
        CurrentShots[PlayerWindowToRender].lookAt.x = t * Cameras[PlayerWindowToRender].camLookAt.x + u * CurrentShots[PlayerWindowToRender].lookAt.x;
        CurrentShots[PlayerWindowToRender].lookAt.y = t * Cameras[PlayerWindowToRender].camLookAt.y + u * CurrentShots[PlayerWindowToRender].lookAt.y;
        CurrentShots[PlayerWindowToRender].lookAt.z = t * Cameras[PlayerWindowToRender].camLookAt.z + u * CurrentShots[PlayerWindowToRender].lookAt.z;
    }
    CurrentShots[PlayerWindowToRender].roll = u * CurrentShots[PlayerWindowToRender].rollStart + t * CurrentShots[PlayerWindowToRender].rollEnd;
    if (CurrentShots[PlayerWindowToRender].lookAt.x == CurrentShots[PlayerWindowToRender].pos.x && CurrentShots[PlayerWindowToRender].lookAt.z == CurrentShots[PlayerWindowToRender].pos.z) {
        CurrentShots[PlayerWindowToRender].lookAt.x += 1.0f;
    }
    C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &up, &CurrentShots[PlayerWindowToRender].lookAt);
    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].roll);
    PSMTXConcat(rot, CurViewMtx, CurViewMtx);
    CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];
    CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];
    CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];
    CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];
    CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];
    CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];
    CurrentShots[PlayerWindowToRender].elapsedTimeFrames += 1.0f;
    if (CurrentShots[PlayerWindowToRender].elapsedTimeFrames >= 30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0) {
        CurrentShots[PlayerWindowToRender].elapsedTimeFrames = 30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0;
    }
}

/// Moves along the Bezier curve of ctrlPoints like cameraType 12, but looks along the curve, turned by pitch, yaw and roll.
// TODO: 183 wrong lines. The CSE of the Bezier weights differs: for cur (s again) the original reuses u*u, 3*s, b2
// and b3 of the pos call and recomputes (3*s)*u, b0 = u*(u*u) and b1 = u*(3*s*u), where ours reuses all four
// weights. That is also the frame's 8 extra bytes: cur's unused b0 and b1 keep slots in ours.
// mwcc_whatif.py: undoing those three CSEs gives 3 wrong lines, and also not propagating next into its test
// (so next is computed in f1 like the original) matches.
// GetCubicBezier with a threeT local scored 169 here, but Mode16 needs 3.0f * t; a `u = 1.0f - t` local in it
// scored 125 but breaks GetCubicBezier itself and four other modes; t reused for next (`t += ...`) changed nothing.
// No store or call between the two calls can give that split: the reused and the recomputed products read the
// same variables, so in the original the recomputed trees differed from the pos call's (a type or operand order), or
// the pos call's were reuses themselves (IRO_CommonSubs never reuses a reuse, nor a subtree of a reused tree).
// The IR dump (mwcc_explain.py --ir 2) has the pos and cur weight trees identical before the CSE pass, all in one
// block each and depending only on s, so no kill can split them: in the original cur's b0, b1 and (3*s)*u had no
// CSE entry or other trees. GetCubicBezier is right (Mode1, 12, 16, 17 and UpdateGhostAnimal match with it), so the
// cause is in this function. No change: cur's s through a local copy (propagated before the CSE), b0 as
// u*(u*u), b's declared then assigned; worse: prev and cur swapped (221), weights inline without b locals (228),
// b's in order b3..b0 (239), b1 as 3t*(u*u) (265), next >= 1 (185).
// TODO: t is clamped to at most 1 - 1 / (30 * segDurationSecs0), so the t >= 1.0f branch can only run with a
// negative segDurationSecs0 (Mode16 tests s > 0.999999f instead): a possible game bug.
void UpdateCameraMode13(void) {
    Vec up = { 0.0f, 1.0f, 0.0f };
    Mtx rot;
    Vec cur;
    Vec prev;
    f32 t;
    f32 s;
    f32 u;
    f32 next;
    f32 waveY;

    if (CameraCutFlag[PlayerWindowToRender]) {
        CurrentShots[PlayerWindowToRender].elapsedTimeFrames = 0.0f;
    }
    if (IntroCameraActive && NextGameState == 5) {
        if (NumReplayCameraShots - 1 == CurrentShotIndex[PlayerWindowToRender]) {
            CurrentShots[PlayerWindowToRender].ctrlPoints[3].x = Cameras[PlayerWindowToRender].camPos.x;
            CurrentShots[PlayerWindowToRender].ctrlPoints[3].y = Cameras[PlayerWindowToRender].camPos.y;
            CurrentShots[PlayerWindowToRender].ctrlPoints[3].z = Cameras[PlayerWindowToRender].camPos.z;
            CurrentShots[PlayerWindowToRender].fovEnd = Cameras[PlayerWindowToRender].currentFov;
        }
    }
    t = (CurrentShots[PlayerWindowToRender].elapsedTimeFrames - 30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs1) /
        (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);
    if (t < 0.0f) {
        t = 0.0f;
    } else if (t > 1.0f - 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0)) {
        t = 1.0f - 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);
    }
    s = CosSmoothstep(t);
    if (IntroCameraActive && NextGameState == 5) {
        if (NumReplayCameraShots - 1 == CurrentShotIndex[PlayerWindowToRender]) {
            ((f32*)CurrentShots[PlayerWindowToRender].nextShots)[0] = s * Cameras[PlayerWindowToRender].field9_0x60;
            ((f32*)CurrentShots[PlayerWindowToRender].nextShots)[1] = s * Cameras[PlayerWindowToRender].tiltMaybe;
            IntroCamProjOffsetActive = 1;
        }
    }
    u = 1.0f - s;
    CurrentShots[PlayerWindowToRender].fov = u * CurrentShots[PlayerWindowToRender].fovStart + s * CurrentShots[PlayerWindowToRender].fovEnd;
    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &CurrentShots[PlayerWindowToRender].pos, s);
    waveY = 40.0f + (CurrentWaterLevel + GetWaveHeightAt(CurrentShots[PlayerWindowToRender].pos.x, CurrentShots[PlayerWindowToRender].pos.z));
    if (CurrentShots[PlayerWindowToRender].followWaves) {
        CurrentShots[PlayerWindowToRender].pos.y += waveY - CurrentWaterLevel;
    }
    if (CurrentShots[PlayerWindowToRender].pos.y < waveY) {
        CurrentShots[PlayerWindowToRender].pos.y = waveY;
    }
    if (t >= 1.0f) {
        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &prev, CosSmoothstep(t - 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0)));
        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);
        CurrentShots[PlayerWindowToRender].lookAt.x = CurrentShots[PlayerWindowToRender].pos.x + (cur.x - prev.x);
        CurrentShots[PlayerWindowToRender].lookAt.y = CurrentShots[PlayerWindowToRender].pos.y + (cur.y - prev.y);
        CurrentShots[PlayerWindowToRender].lookAt.z = CurrentShots[PlayerWindowToRender].pos.z + (cur.z - prev.z);
    } else {
        next = t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);
        if (next > 1.0f) {
            next = 1.0f;
        }
        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));
    }
    CurrentShots[PlayerWindowToRender].pitch = u * CurrentShots[PlayerWindowToRender].pitchStart + s * CurrentShots[PlayerWindowToRender].pitchEnd;
    CurrentShots[PlayerWindowToRender].yaw = u * CurrentShots[PlayerWindowToRender].yawStart + s * CurrentShots[PlayerWindowToRender].yawEnd;
    CurrentShots[PlayerWindowToRender].roll = u * CurrentShots[PlayerWindowToRender].rollStart + s * CurrentShots[PlayerWindowToRender].rollEnd;
    C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &up, &CurrentShots[PlayerWindowToRender].lookAt);
    MTXRotRad(rot, 'y', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].yaw);
    PSMTXConcat(rot, CurViewMtx, CurViewMtx);
    MTXRotRad(rot, 'x', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].pitch);
    PSMTXConcat(rot, CurViewMtx, CurViewMtx);
    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].roll);
    PSMTXConcat(rot, CurViewMtx, CurViewMtx);
    CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];
    CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];
    CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];
    CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];
    CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];
    CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];
    CurrentShots[PlayerWindowToRender].lookAt.x = 1000.0f * -CurViewMtx[2][0] + CurrentShots[PlayerWindowToRender].pos.x;
    CurrentShots[PlayerWindowToRender].lookAt.y = 1000.0f * -CurViewMtx[2][1] + CurrentShots[PlayerWindowToRender].pos.y;
    CurrentShots[PlayerWindowToRender].lookAt.z = 1000.0f * -CurViewMtx[2][2] + CurrentShots[PlayerWindowToRender].pos.z;
    if (IntroCameraActive && NextGameState == 5 && NumReplayCameraShots - 1 == CurrentShotIndex[PlayerWindowToRender]) {
        CurrentShots[PlayerWindowToRender].lookAt.x = s * Cameras[PlayerWindowToRender].camLookAt.x + u * CurrentShots[PlayerWindowToRender].lookAt.x;
        CurrentShots[PlayerWindowToRender].lookAt.y = s * Cameras[PlayerWindowToRender].camLookAt.y + u * CurrentShots[PlayerWindowToRender].lookAt.y;
        CurrentShots[PlayerWindowToRender].lookAt.z = s * Cameras[PlayerWindowToRender].camLookAt.z + u * CurrentShots[PlayerWindowToRender].lookAt.z;
        C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &up, &CurrentShots[PlayerWindowToRender].lookAt);
        CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];
        CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];
        CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];
        CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];
        CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];
        CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];
    }
    CurrentShots[PlayerWindowToRender].elapsedTimeFrames += 1.0f;
}

// Stays at ctrlPoints[0] and pans from the start to the end angles, easing in and out.
void UpdateCameraMode14(void) {
    Mtx rot;
    f32 t;
    f32 u;
    f32 waveY;

    if (CameraCutFlag[PlayerWindowToRender]) {
        CurrentShots[PlayerWindowToRender].elapsedTimeFrames = 0.0f;
    }
    t = (CurrentShots[PlayerWindowToRender].elapsedTimeFrames - 30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs1) /
        (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);
    if (t < 0.0f) {
        t = 0.0f;
    } else if (t > 1.0f) {
        t = 1.0f;
    }
    t = CosSmoothstep(t);
    u = 1.0f - t;
    CurrentShots[PlayerWindowToRender].fov = u * CurrentShots[PlayerWindowToRender].fovStart + t * CurrentShots[PlayerWindowToRender].fovEnd;
    CurrentShots[PlayerWindowToRender].pos = CurrentShots[PlayerWindowToRender].ctrlPoints[0];
    waveY = 40.0f + (CurrentWaterLevel + GetWaveHeightAt(CurrentShots[PlayerWindowToRender].pos.x, CurrentShots[PlayerWindowToRender].pos.z));
    if (CurrentShots[PlayerWindowToRender].followWaves) {
        CurrentShots[PlayerWindowToRender].pos.y += waveY - CurrentWaterLevel;
    }
    if (CurrentShots[PlayerWindowToRender].pos.y < waveY) {
        CurrentShots[PlayerWindowToRender].pos.y = waveY;
    }
    CurrentShots[PlayerWindowToRender].pitch = u * CurrentShots[PlayerWindowToRender].pitchStart + t * CurrentShots[PlayerWindowToRender].pitchEnd;
    CurrentShots[PlayerWindowToRender].yaw = u * CurrentShots[PlayerWindowToRender].yawStart + t * CurrentShots[PlayerWindowToRender].yawEnd;
    CurrentShots[PlayerWindowToRender].roll = u * CurrentShots[PlayerWindowToRender].rollStart + t * CurrentShots[PlayerWindowToRender].rollEnd;
    CurrentShots[PlayerWindowToRender].up.x = 0.0f;
    CurrentShots[PlayerWindowToRender].up.y = 1.0f;
    CurrentShots[PlayerWindowToRender].up.z = 0.0f;
    CurrentShots[PlayerWindowToRender].lookAt.x = Sin(3.14159f * CurrentShots[PlayerWindowToRender].yaw / 180.0f);
    CurrentShots[PlayerWindowToRender].lookAt.y = 0.0f;
    CurrentShots[PlayerWindowToRender].lookAt.z = Cos(3.14159f * CurrentShots[PlayerWindowToRender].yaw / 180.0f);
    CurrentShots[PlayerWindowToRender].lookAt.x *= Cos(3.14159f * CurrentShots[PlayerWindowToRender].pitch / 180.0f);
    CurrentShots[PlayerWindowToRender].lookAt.y = Sin(3.14159f * CurrentShots[PlayerWindowToRender].pitch / 180.0f);
    CurrentShots[PlayerWindowToRender].lookAt.z *= Cos(3.14159f * CurrentShots[PlayerWindowToRender].pitch / 180.0f);
    CurrentShots[PlayerWindowToRender].lookAt.x += CurrentShots[PlayerWindowToRender].pos.x;
    CurrentShots[PlayerWindowToRender].lookAt.y += CurrentShots[PlayerWindowToRender].pos.y;
    CurrentShots[PlayerWindowToRender].lookAt.z += CurrentShots[PlayerWindowToRender].pos.z;
    C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &CurrentShots[PlayerWindowToRender].up, &CurrentShots[PlayerWindowToRender].lookAt);
    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].roll);
    PSMTXConcat(rot, CurViewMtx, CurViewMtx);
    CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];
    CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];
    CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];
    CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];
    CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];
    CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];
    CurrentShots[PlayerWindowToRender].elapsedTimeFrames += 1.0f;
}

// Like cameraType 11, and zooms from fovStart to fovEnd, easing in and out, after segDurationSecs1.
void UpdateCameraMode15(void) {
    Vec dir;
    Vec up = { 0.0f, 1.0f, 0.0f };
    Vec forward;
    Vec side;
    Mtx rot;
    f32 scale;
    f32 t;
    f32 waveY;

    if (CameraCutFlag[PlayerWindowToRender]) {
        CurrentShots[PlayerWindowToRender].elapsedTimeFrames = 0.0f;
        CurrentShots[PlayerWindowToRender].segDurationSecs2 = 0.0f;
    }
    t = (CurrentShots[PlayerWindowToRender].elapsedTimeFrames - 30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs1) / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);
    if (t < 0.0f) {
        t = 0.0f;
    }
    t = CosSmoothstep(t);
    CurrentShots[PlayerWindowToRender].fov = (1.0f - t) * CurrentShots[PlayerWindowToRender].fovStart + t * CurrentShots[PlayerWindowToRender].fovEnd;
    if ((JetSkis[PlayerWindowToRender].diveState != 2 && JetSkis[PlayerWindowToRender].diveState != 1 && JetSkis[PlayerWindowToRender].diveState != 4) ||
        CameraCutFlag[PlayerWindowToRender]) {
        if (CurrentShots[PlayerWindowToRender].followWaves) {
            forward.x = JetSkis[PlayerWindowToRender].forwardDir.x;
            forward.y = JetSkis[PlayerWindowToRender].forwardDir.y;
            forward.z = JetSkis[PlayerWindowToRender].forwardDir.z;
            up.x = JetSkis[PlayerWindowToRender].upDir.x;
            up.y = JetSkis[PlayerWindowToRender].upDir.y;
            up.z = JetSkis[PlayerWindowToRender].upDir.z;
            side.x = -JetSkis[PlayerWindowToRender].leftDir.x;
            side.y = -JetSkis[PlayerWindowToRender].leftDir.y;
            side.z = -JetSkis[PlayerWindowToRender].leftDir.z;
        } else {
            dir.x = JetSkis[PlayerWindowToRender].forwardDir.x;
            dir.z = JetSkis[PlayerWindowToRender].forwardDir.z;
            dir.y = 0.0f;
            PSVECCrossProduct(&dir, &up, &side);
            scale = 1.0f / sqrtf(side.x * side.x + side.z * side.z);
            side.x *= scale;
            side.z *= scale;
            up.x = 0.0f;
            up.y = 1.0f;
            up.z = 0.0f;
            forward.x = side.z;
            forward.y = 0.0f;
            forward.z = -side.x;
        }
    } else {
        up.x = 0.0f;
        up.y = 1.0f;
        up.z = 0.0f;
        scale = 1.0f / sqrtf(SmoothedSide[PlayerWindowToRender].x * SmoothedSide[PlayerWindowToRender].x +
                             SmoothedSide[PlayerWindowToRender].z * SmoothedSide[PlayerWindowToRender].z);
        side.x = scale * SmoothedSide[PlayerWindowToRender].x;
        side.z = scale * SmoothedSide[PlayerWindowToRender].z;
        side.y = 0.0f;
        scale = 1.0f / sqrtf(SmoothedForward[PlayerWindowToRender].x * SmoothedForward[PlayerWindowToRender].x +
                             SmoothedForward[PlayerWindowToRender].z * SmoothedForward[PlayerWindowToRender].z);
        forward.x = scale * SmoothedForward[PlayerWindowToRender].x;
        forward.z = scale * SmoothedForward[PlayerWindowToRender].z;
        forward.y = 0.0f;
    }
    if (!CameraCutFlag[PlayerWindowToRender]) {
        forward.x -= SmoothedForward[PlayerWindowToRender].x;
        forward.y -= SmoothedForward[PlayerWindowToRender].y;
        forward.z -= SmoothedForward[PlayerWindowToRender].z;
        forward.x = 0.2f * forward.x + SmoothedForward[PlayerWindowToRender].x;
        forward.y = 0.2f * forward.y + SmoothedForward[PlayerWindowToRender].y;
        forward.z = 0.2f * forward.z + SmoothedForward[PlayerWindowToRender].z;
        up.x -= SmoothedUp[PlayerWindowToRender].x;
        up.y -= SmoothedUp[PlayerWindowToRender].y;
        up.z -= SmoothedUp[PlayerWindowToRender].z;
        up.x = 0.2f * up.x + SmoothedUp[PlayerWindowToRender].x;
        up.y = 0.2f * up.y + SmoothedUp[PlayerWindowToRender].y;
        up.z = 0.2f * up.z + SmoothedUp[PlayerWindowToRender].z;
        side.x -= SmoothedSide[PlayerWindowToRender].x;
        side.y -= SmoothedSide[PlayerWindowToRender].y;
        side.z -= SmoothedSide[PlayerWindowToRender].z;
        side.x = 0.2f * side.x + SmoothedSide[PlayerWindowToRender].x;
        side.y = 0.2f * side.y + SmoothedSide[PlayerWindowToRender].y;
        side.z = 0.2f * side.z + SmoothedSide[PlayerWindowToRender].z;
    }
    SmoothedForward[PlayerWindowToRender] = forward;
    SmoothedUp[PlayerWindowToRender] = up;
    SmoothedSide[PlayerWindowToRender] = side;
    CurrentShots[PlayerWindowToRender].pos.x = JetSkis[PlayerWindowToRender].position.x + side.x * CurrentShots[PlayerWindowToRender].ctrlPoints[0].x +
                                               up.x * CurrentShots[PlayerWindowToRender].ctrlPoints[0].y + forward.x * CurrentShots[PlayerWindowToRender].ctrlPoints[0].z;
    CurrentShots[PlayerWindowToRender].pos.y = JetSkis[PlayerWindowToRender].position.y + side.y * CurrentShots[PlayerWindowToRender].ctrlPoints[0].x +
                                               up.y * CurrentShots[PlayerWindowToRender].ctrlPoints[0].y + forward.y * CurrentShots[PlayerWindowToRender].ctrlPoints[0].z;
    CurrentShots[PlayerWindowToRender].pos.z = JetSkis[PlayerWindowToRender].position.z + side.z * CurrentShots[PlayerWindowToRender].ctrlPoints[0].x +
                                               up.z * CurrentShots[PlayerWindowToRender].ctrlPoints[0].y + forward.z * CurrentShots[PlayerWindowToRender].ctrlPoints[0].z;
    waveY = 10.0f + (CurrentWaterLevel + GetWaveHeightAt(CurrentShots[PlayerWindowToRender].pos.x, CurrentShots[PlayerWindowToRender].pos.z));
    if (CurrentShots[PlayerWindowToRender].pos.y < waveY) {
        CurrentShots[PlayerWindowToRender].pos.y = waveY;
    }
    CurrentShots[PlayerWindowToRender].lookAt.x = Sin(3.14159f * CurrentShots[PlayerWindowToRender].yaw / 180.0f);
    CurrentShots[PlayerWindowToRender].lookAt.y = 0.0f;
    CurrentShots[PlayerWindowToRender].lookAt.z = Cos(3.14159f * CurrentShots[PlayerWindowToRender].yaw / 180.0f);
    CurrentShots[PlayerWindowToRender].lookAt.x *= Cos(3.14159f * CurrentShots[PlayerWindowToRender].pitch / 180.0f);
    CurrentShots[PlayerWindowToRender].lookAt.y = Sin(3.14159f * CurrentShots[PlayerWindowToRender].pitch / 180.0f);
    CurrentShots[PlayerWindowToRender].lookAt.z *= Cos(3.14159f * CurrentShots[PlayerWindowToRender].pitch / 180.0f);
    dir.x = side.x * CurrentShots[PlayerWindowToRender].lookAt.x + up.x * CurrentShots[PlayerWindowToRender].lookAt.y + forward.x * CurrentShots[PlayerWindowToRender].lookAt.z;
    dir.y = side.y * CurrentShots[PlayerWindowToRender].lookAt.x + up.y * CurrentShots[PlayerWindowToRender].lookAt.y + forward.y * CurrentShots[PlayerWindowToRender].lookAt.z;
    dir.z = side.z * CurrentShots[PlayerWindowToRender].lookAt.x + up.z * CurrentShots[PlayerWindowToRender].lookAt.y + forward.z * CurrentShots[PlayerWindowToRender].lookAt.z;
    CurrentShots[PlayerWindowToRender].lookAt.x = dir.x + CurrentShots[PlayerWindowToRender].pos.x;
    CurrentShots[PlayerWindowToRender].lookAt.y = dir.y + CurrentShots[PlayerWindowToRender].pos.y;
    CurrentShots[PlayerWindowToRender].lookAt.z = dir.z + CurrentShots[PlayerWindowToRender].pos.z;
    CurrentShots[PlayerWindowToRender].up.x = up.x;
    CurrentShots[PlayerWindowToRender].up.y = up.y;
    CurrentShots[PlayerWindowToRender].up.z = up.z;
    C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &CurrentShots[PlayerWindowToRender].up, &CurrentShots[PlayerWindowToRender].lookAt);
    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].roll);
    PSMTXConcat(rot, CurViewMtx, CurViewMtx);
    CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];
    CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];
    CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];
    CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];
    CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];
    CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];
    CurrentShots[PlayerWindowToRender].elapsedTimeFrames += 1.0f;
    if (CurrentShots[PlayerWindowToRender].elapsedTimeFrames >= 30.0f * (CurrentShots[PlayerWindowToRender].segDurationSecs0 + CurrentShots[PlayerWindowToRender].segDurationSecs1)) {
        CurrentShots[PlayerWindowToRender].elapsedTimeFrames = 30.0f * (CurrentShots[PlayerWindowToRender].segDurationSecs0 + CurrentShots[PlayerWindowToRender].segDurationSecs1);
    }
}


// Moves along the Bezier curve of ctrlPoints in the jetski's frame like cameraType 17, looking along the curve like
// cameraType 13, turned by pitch, yaw and roll.
void UpdateCameraMode16(void) {
    static Vec startSide[4];
    static Vec startForward[4];
    static Vec startPos[4];
    f32 len;
    f32 t;
    f32 s;
    f32 u;
    f32 next;
    f32 waveY;
    Vec up = { 0.0f, 1.0f, 0.0f };
    Mtx rot;
    Vec points[4];
    Vec side;
    Vec forward;
    Vec origin;
    Vec prev;
    Vec cur;

    side.x = -JetSkis[PlayerWindowToRender].leftDir.x;
    side.y = 0.0f;
    side.z = -JetSkis[PlayerWindowToRender].leftDir.z;
    len = sqrtf(side.x * side.x + side.z * side.z);
    side.x /= len;
    side.z /= len;
    PSVECCrossProduct(&up, &side, &forward);
    origin.x = JetSkis[PlayerWindowToRender].position.x;
    origin.y = JetSkis[PlayerWindowToRender].position.y;
    origin.z = JetSkis[PlayerWindowToRender].position.z;
    if (CameraCutFlag[PlayerWindowToRender]) {
        CurrentShots[PlayerWindowToRender].elapsedTimeFrames = 0.0f;
        startSide[PlayerWindowToRender] = side;
        startForward[PlayerWindowToRender] = forward;
        startPos[PlayerWindowToRender].x = JetSkis[PlayerWindowToRender].position.x;
        startPos[PlayerWindowToRender].y = JetSkis[PlayerWindowToRender].position.y;
        startPos[PlayerWindowToRender].z = JetSkis[PlayerWindowToRender].position.z;
    }
    if (IntroCameraActive && NextGameState == 5) {
        side = startSide[PlayerWindowToRender];
        forward = startForward[PlayerWindowToRender];
        origin = startPos[PlayerWindowToRender];
    }
    points[0].x = origin.x + (side.x * CurrentShots[PlayerWindowToRender].ctrlPoints[0].x + up.x * CurrentShots[PlayerWindowToRender].ctrlPoints[0].y + forward.x * CurrentShots[PlayerWindowToRender].ctrlPoints[0].z);
    points[0].y = origin.y + (side.y * CurrentShots[PlayerWindowToRender].ctrlPoints[0].x + up.y * CurrentShots[PlayerWindowToRender].ctrlPoints[0].y + forward.y * CurrentShots[PlayerWindowToRender].ctrlPoints[0].z);
    points[0].z = origin.z + (side.z * CurrentShots[PlayerWindowToRender].ctrlPoints[0].x + up.z * CurrentShots[PlayerWindowToRender].ctrlPoints[0].y + forward.z * CurrentShots[PlayerWindowToRender].ctrlPoints[0].z);
    points[1].x = origin.x + (side.x * CurrentShots[PlayerWindowToRender].ctrlPoints[1].x + up.x * CurrentShots[PlayerWindowToRender].ctrlPoints[1].y + forward.x * CurrentShots[PlayerWindowToRender].ctrlPoints[1].z);
    points[1].y = origin.y + (side.y * CurrentShots[PlayerWindowToRender].ctrlPoints[1].x + up.y * CurrentShots[PlayerWindowToRender].ctrlPoints[1].y + forward.y * CurrentShots[PlayerWindowToRender].ctrlPoints[1].z);
    points[1].z = origin.z + (side.z * CurrentShots[PlayerWindowToRender].ctrlPoints[1].x + up.z * CurrentShots[PlayerWindowToRender].ctrlPoints[1].y + forward.z * CurrentShots[PlayerWindowToRender].ctrlPoints[1].z);
    points[2].x = origin.x + (side.x * CurrentShots[PlayerWindowToRender].ctrlPoints[2].x + up.x * CurrentShots[PlayerWindowToRender].ctrlPoints[2].y + forward.x * CurrentShots[PlayerWindowToRender].ctrlPoints[2].z);
    points[2].y = origin.y + (side.y * CurrentShots[PlayerWindowToRender].ctrlPoints[2].x + up.y * CurrentShots[PlayerWindowToRender].ctrlPoints[2].y + forward.y * CurrentShots[PlayerWindowToRender].ctrlPoints[2].z);
    points[2].z = origin.z + (side.z * CurrentShots[PlayerWindowToRender].ctrlPoints[2].x + up.z * CurrentShots[PlayerWindowToRender].ctrlPoints[2].y + forward.z * CurrentShots[PlayerWindowToRender].ctrlPoints[2].z);
    points[3].x = origin.x + (side.x * CurrentShots[PlayerWindowToRender].ctrlPoints[3].x + up.x * CurrentShots[PlayerWindowToRender].ctrlPoints[3].y + forward.x * CurrentShots[PlayerWindowToRender].ctrlPoints[3].z);
    points[3].y = origin.y + (side.y * CurrentShots[PlayerWindowToRender].ctrlPoints[3].x + up.y * CurrentShots[PlayerWindowToRender].ctrlPoints[3].y + forward.y * CurrentShots[PlayerWindowToRender].ctrlPoints[3].z);
    points[3].z = origin.z + (side.z * CurrentShots[PlayerWindowToRender].ctrlPoints[3].x + up.z * CurrentShots[PlayerWindowToRender].ctrlPoints[3].y + forward.z * CurrentShots[PlayerWindowToRender].ctrlPoints[3].z);
    if (IntroCameraActive && NextGameState == 5 && NumReplayCameraShots - 1 == CurrentShotIndex[PlayerWindowToRender]) {
        points[3].x = Cameras[PlayerWindowToRender].camPos.x;
        points[3].y = Cameras[PlayerWindowToRender].camPos.y;
        points[3].z = Cameras[PlayerWindowToRender].camPos.z;
        CurrentShots[PlayerWindowToRender].fovEnd = Cameras[PlayerWindowToRender].currentFov;
    }
    t = (CurrentShots[PlayerWindowToRender].elapsedTimeFrames - 30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs1) /
        (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);
    if (t < 0.0f) {
        t = 0.0f;
    } else if (t > 1.0f) {
        t = 1.0f;
    }
    s = CosSmoothstep(t);
    if (IntroCameraActive && NextGameState == 5) {
        if (NumReplayCameraShots - 1 == CurrentShotIndex[PlayerWindowToRender]) {
            ((f32*)CurrentShots[PlayerWindowToRender].nextShots)[0] = s * Cameras[PlayerWindowToRender].field9_0x60;
            ((f32*)CurrentShots[PlayerWindowToRender].nextShots)[1] = s * Cameras[PlayerWindowToRender].tiltMaybe;
            IntroCamProjOffsetActive = 1;
        }
    }
    u = 1.0f - s;
    CurrentShots[PlayerWindowToRender].fov = u * CurrentShots[PlayerWindowToRender].fovStart + s * CurrentShots[PlayerWindowToRender].fovEnd;
    GetCubicBezier(points, &CurrentShots[PlayerWindowToRender].pos, s);
    waveY = 40.0f + (CurrentWaterLevel + GetWaveHeightAt(CurrentShots[PlayerWindowToRender].pos.x, CurrentShots[PlayerWindowToRender].pos.z));
    if (CurrentShots[PlayerWindowToRender].followWaves) {
        CurrentShots[PlayerWindowToRender].pos.y += waveY - CurrentWaterLevel;
    }
    if (CurrentShots[PlayerWindowToRender].pos.y < waveY) {
        CurrentShots[PlayerWindowToRender].pos.y = waveY;
    }
    if (s > 0.999999f) {
        GetCubicBezier(points, &prev, CosSmoothstep(t - 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0)));
        cur = CurrentShots[PlayerWindowToRender].pos;
        CurrentShots[PlayerWindowToRender].lookAt.x = cur.x + CurrentShots[PlayerWindowToRender].pos.x - prev.x;
        CurrentShots[PlayerWindowToRender].lookAt.y = cur.y + CurrentShots[PlayerWindowToRender].pos.y - prev.y;
        CurrentShots[PlayerWindowToRender].lookAt.z = cur.z + CurrentShots[PlayerWindowToRender].pos.z - prev.z;
    } else {
        next = t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);
        if (next > 1.0f) {
            next = 1.0f;
        }
        GetCubicBezier(points, &CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));
    }
    CurrentShots[PlayerWindowToRender].pitch = u * CurrentShots[PlayerWindowToRender].pitchStart + s * CurrentShots[PlayerWindowToRender].pitchEnd;
    CurrentShots[PlayerWindowToRender].yaw = u * CurrentShots[PlayerWindowToRender].yawStart + s * CurrentShots[PlayerWindowToRender].yawEnd;
    CurrentShots[PlayerWindowToRender].roll = u * CurrentShots[PlayerWindowToRender].rollStart + s * CurrentShots[PlayerWindowToRender].rollEnd;
    C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &up, &CurrentShots[PlayerWindowToRender].lookAt);
    MTXRotRad(rot, 'y', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].yaw);
    PSMTXConcat(rot, CurViewMtx, CurViewMtx);
    MTXRotRad(rot, 'x', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].pitch);
    PSMTXConcat(rot, CurViewMtx, CurViewMtx);
    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].roll);
    PSMTXConcat(rot, CurViewMtx, CurViewMtx);
    CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];
    CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];
    CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];
    CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];
    CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];
    CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];
    CurrentShots[PlayerWindowToRender].lookAt.x = 1000.0f * -CurViewMtx[2][0] + CurrentShots[PlayerWindowToRender].pos.x;
    CurrentShots[PlayerWindowToRender].lookAt.y = 1000.0f * -CurViewMtx[2][1] + CurrentShots[PlayerWindowToRender].pos.y;
    CurrentShots[PlayerWindowToRender].lookAt.z = 1000.0f * -CurViewMtx[2][2] + CurrentShots[PlayerWindowToRender].pos.z;
    if (IntroCameraActive && NextGameState == 5 && NumReplayCameraShots - 1 == CurrentShotIndex[PlayerWindowToRender]) {
        CurrentShots[PlayerWindowToRender].lookAt.x = s * Cameras[PlayerWindowToRender].camLookAt.x + origin.x * u;
        CurrentShots[PlayerWindowToRender].lookAt.y = s * Cameras[PlayerWindowToRender].camLookAt.y + origin.y * u;
        CurrentShots[PlayerWindowToRender].lookAt.z = s * Cameras[PlayerWindowToRender].camLookAt.z + origin.z * u;
        C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &up, &CurrentShots[PlayerWindowToRender].lookAt);
        CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];
        CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];
        CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];
        CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];
        CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];
        CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];
    }
    CurrentShots[PlayerWindowToRender].elapsedTimeFrames += 1.0f;
}

// Moves along the Bezier curve of ctrlPoints like cameraType 12, with the points in the frame of the jetski as it was
// when the shot started (its side, up and forward axes, from its position).
void UpdateCameraMode17(void) {
    static Vec startSide[4];
    static Vec startForward[4];
    static Vec startPos[4];
    f32 len;
    f32 t;
    f32 u;
    f32 waveY;
    f32 lookAhead;
    Vec up = { 0.0f, 1.0f, 0.0f };
    Mtx rot;
    Vec points[4];
    Vec side;
    Vec forward;
    Vec origin;

    side.x = -JetSkis[PlayerWindowToRender].leftDir.x;
    side.y = 0.0f;
    side.z = -JetSkis[PlayerWindowToRender].leftDir.z;
    len = sqrtf(side.x * side.x + side.z * side.z);
    side.x /= len;
    side.z /= len;
    PSVECCrossProduct(&up, &side, &forward);
    origin.x = JetSkis[PlayerWindowToRender].position.x;
    origin.y = JetSkis[PlayerWindowToRender].position.y;
    origin.z = JetSkis[PlayerWindowToRender].position.z;
    if (CameraCutFlag[PlayerWindowToRender]) {
        CurrentShots[PlayerWindowToRender].elapsedTimeFrames = 0.0f;
        startSide[PlayerWindowToRender] = side;
        startForward[PlayerWindowToRender] = forward;
        startPos[PlayerWindowToRender].x = JetSkis[PlayerWindowToRender].position.x;
        startPos[PlayerWindowToRender].y = JetSkis[PlayerWindowToRender].position.y;
        startPos[PlayerWindowToRender].z = JetSkis[PlayerWindowToRender].position.z;
    }
    if (IntroCameraActive && NextGameState == 5) {
        side = startSide[PlayerWindowToRender];
        forward = startForward[PlayerWindowToRender];
        origin = startPos[PlayerWindowToRender];
    }
    points[0].x = origin.x + (side.x * CurrentShots[PlayerWindowToRender].ctrlPoints[0].x + up.x * CurrentShots[PlayerWindowToRender].ctrlPoints[0].y + forward.x * CurrentShots[PlayerWindowToRender].ctrlPoints[0].z);
    points[0].y = origin.y + (side.y * CurrentShots[PlayerWindowToRender].ctrlPoints[0].x + up.y * CurrentShots[PlayerWindowToRender].ctrlPoints[0].y + forward.y * CurrentShots[PlayerWindowToRender].ctrlPoints[0].z);
    points[0].z = origin.z + (side.z * CurrentShots[PlayerWindowToRender].ctrlPoints[0].x + up.z * CurrentShots[PlayerWindowToRender].ctrlPoints[0].y + forward.z * CurrentShots[PlayerWindowToRender].ctrlPoints[0].z);
    points[1].x = origin.x + (side.x * CurrentShots[PlayerWindowToRender].ctrlPoints[1].x + up.x * CurrentShots[PlayerWindowToRender].ctrlPoints[1].y + forward.x * CurrentShots[PlayerWindowToRender].ctrlPoints[1].z);
    points[1].y = origin.y + (side.y * CurrentShots[PlayerWindowToRender].ctrlPoints[1].x + up.y * CurrentShots[PlayerWindowToRender].ctrlPoints[1].y + forward.y * CurrentShots[PlayerWindowToRender].ctrlPoints[1].z);
    points[1].z = origin.z + (side.z * CurrentShots[PlayerWindowToRender].ctrlPoints[1].x + up.z * CurrentShots[PlayerWindowToRender].ctrlPoints[1].y + forward.z * CurrentShots[PlayerWindowToRender].ctrlPoints[1].z);
    points[2].x = origin.x + (side.x * CurrentShots[PlayerWindowToRender].ctrlPoints[2].x + up.x * CurrentShots[PlayerWindowToRender].ctrlPoints[2].y + forward.x * CurrentShots[PlayerWindowToRender].ctrlPoints[2].z);
    points[2].y = origin.y + (side.y * CurrentShots[PlayerWindowToRender].ctrlPoints[2].x + up.y * CurrentShots[PlayerWindowToRender].ctrlPoints[2].y + forward.y * CurrentShots[PlayerWindowToRender].ctrlPoints[2].z);
    points[2].z = origin.z + (side.z * CurrentShots[PlayerWindowToRender].ctrlPoints[2].x + up.z * CurrentShots[PlayerWindowToRender].ctrlPoints[2].y + forward.z * CurrentShots[PlayerWindowToRender].ctrlPoints[2].z);
    points[3].x = origin.x + (side.x * CurrentShots[PlayerWindowToRender].ctrlPoints[3].x + up.x * CurrentShots[PlayerWindowToRender].ctrlPoints[3].y + forward.x * CurrentShots[PlayerWindowToRender].ctrlPoints[3].z);
    points[3].y = origin.y + (side.y * CurrentShots[PlayerWindowToRender].ctrlPoints[3].x + up.y * CurrentShots[PlayerWindowToRender].ctrlPoints[3].y + forward.y * CurrentShots[PlayerWindowToRender].ctrlPoints[3].z);
    points[3].z = origin.z + (side.z * CurrentShots[PlayerWindowToRender].ctrlPoints[3].x + up.z * CurrentShots[PlayerWindowToRender].ctrlPoints[3].y + forward.z * CurrentShots[PlayerWindowToRender].ctrlPoints[3].z);
    if (IntroCameraActive && NextGameState == 5 && NumReplayCameraShots - 1 == CurrentShotIndex[PlayerWindowToRender]) {
        points[3].x = Cameras[PlayerWindowToRender].camPos.x;
        points[3].y = Cameras[PlayerWindowToRender].camPos.y;
        points[3].z = Cameras[PlayerWindowToRender].camPos.z;
        CurrentShots[PlayerWindowToRender].fovEnd = Cameras[PlayerWindowToRender].currentFov;
    }
    t = (CurrentShots[PlayerWindowToRender].elapsedTimeFrames - 30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs1) /
        (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);
    if (t < 0.0f) {
        t = 0.0f;
    } else if (t > 1.0f) {
        t = 1.0f;
    }
    t = CosSmoothstep(t);
    if (IntroCameraActive && NextGameState == 5) {
        if (NumReplayCameraShots - 1 == CurrentShotIndex[PlayerWindowToRender]) {
            ((f32*)CurrentShots[PlayerWindowToRender].nextShots)[0] = t * Cameras[PlayerWindowToRender].field9_0x60;
            ((f32*)CurrentShots[PlayerWindowToRender].nextShots)[1] = t * Cameras[PlayerWindowToRender].tiltMaybe;
            IntroCamProjOffsetActive = 1;
        }
    }
    u = 1.0f - t;
    CurrentShots[PlayerWindowToRender].fov = u * CurrentShots[PlayerWindowToRender].fovStart + t * CurrentShots[PlayerWindowToRender].fovEnd;
    GetCubicBezier(points, &CurrentShots[PlayerWindowToRender].pos, t);
    waveY = 40.0f + (CurrentWaterLevel + GetWaveHeightAt(CurrentShots[PlayerWindowToRender].pos.x, CurrentShots[PlayerWindowToRender].pos.z));
    if (CurrentShots[PlayerWindowToRender].followWaves) {
        CurrentShots[PlayerWindowToRender].pos.y += waveY - CurrentWaterLevel;
    }
    if (CurrentShots[PlayerWindowToRender].pos.y < waveY) {
        CurrentShots[PlayerWindowToRender].pos.y = waveY;
    }
    CurrentShots[PlayerWindowToRender].lookAt.x = JetSkis[PlayerWindowToRender].position.x;
    CurrentShots[PlayerWindowToRender].lookAt.y = JetSkis[PlayerWindowToRender].position.y;
    CurrentShots[PlayerWindowToRender].lookAt.z = JetSkis[PlayerWindowToRender].position.z;
    lookAhead = u * CurrentShots[PlayerWindowToRender].lookAheadStart + t * CurrentShots[PlayerWindowToRender].lookAheadEnd;
    CurrentShots[PlayerWindowToRender].lookAt.x += lookAhead * JetSkis[PlayerWindowToRender].forwardDir.x;
    CurrentShots[PlayerWindowToRender].lookAt.z += lookAhead * JetSkis[PlayerWindowToRender].forwardDir.z;
    if (IntroCameraActive && NextGameState == 5 && NumReplayCameraShots - 1 == CurrentShotIndex[PlayerWindowToRender]) {
        CurrentShots[PlayerWindowToRender].lookAt.x = t * Cameras[PlayerWindowToRender].camLookAt.x + u * CurrentShots[PlayerWindowToRender].lookAt.x;
        CurrentShots[PlayerWindowToRender].lookAt.y = t * Cameras[PlayerWindowToRender].camLookAt.y + u * CurrentShots[PlayerWindowToRender].lookAt.y;
        CurrentShots[PlayerWindowToRender].lookAt.z = t * Cameras[PlayerWindowToRender].camLookAt.z + u * CurrentShots[PlayerWindowToRender].lookAt.z;
    }
    CurrentShots[PlayerWindowToRender].roll = u * CurrentShots[PlayerWindowToRender].rollStart + t * CurrentShots[PlayerWindowToRender].rollEnd;
    if (CurrentShots[PlayerWindowToRender].lookAt.x == CurrentShots[PlayerWindowToRender].pos.x && CurrentShots[PlayerWindowToRender].lookAt.z == CurrentShots[PlayerWindowToRender].pos.z) {
        CurrentShots[PlayerWindowToRender].lookAt.x += 1.0f;
    }
    C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &up, &CurrentShots[PlayerWindowToRender].lookAt);
    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].roll);
    PSMTXConcat(rot, CurViewMtx, CurViewMtx);
    CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];
    CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];
    CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];
    CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];
    CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];
    CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];
    CurrentShots[PlayerWindowToRender].elapsedTimeFrames += 1.0f;
}

void UpdateCameraShotTriggers(void) {
    s16 i;
    s16 gate;
    s16 crossed;
    f32 x;
    f32 z;
    f32 d[2];
    CameraTrigger* trigger;
    f32 denom;
    f32 t;
    f32 ex;
    f32 ez;
    f32 bestT = 2.0f;

    d[1] = JetSkis[PlayerWindowToRender].position.z - JetSkis[PlayerWindowToRender].prevFramePosition.z;
    d[0] = JetSkis[PlayerWindowToRender].position.x - JetSkis[PlayerWindowToRender].prevFramePosition.x;
    z = JetSkis[PlayerWindowToRender].prevFramePosition.z;
    x = JetSkis[PlayerWindowToRender].prevFramePosition.x;

    for (i = 0; i < 4; i++) {
        if (i == 0) {
            gate = CurrentShots[PlayerWindowToRender].gates[2];
        } else if (i == 1) {
            gate = CurrentShots[PlayerWindowToRender].gates[0];
        } else if (i == 2) {
            gate = CurrentShots[PlayerWindowToRender].gates[3];
        } else {
            gate = CurrentShots[PlayerWindowToRender].gates[1];
        }
        if (gate != -1) {
            trigger = &ReplayCamTriggers[gate];
            denom = trigger->normalX * d[0] + trigger->normalZ * d[1];
            if (denom != 0.0f) {
                t = -(trigger->planeD + (trigger->normalX * x + trigger->normalZ * z)) / denom;
                if (t >= 0.0f && t <= 1.0f && t < bestT) {
                    ex = (x + t * d[0]) - trigger->centerX;
                    ez = (z + t * d[1]) - trigger->centerZ;
                    if (ex * ex + ez * ez <= trigger->halfLength * trigger->halfLength) {
                        bestT = t;
                        crossed = i;
                    }
                }
            }
        }
    }
    if (bestT > 1.0f) {
        return;
    }
    if (crossed == 0) {
        CurrentShotIndex[PlayerWindowToRender] = CurrentShots[PlayerWindowToRender].nextShots[2];
    } else if (crossed == 1) {
        CurrentShotIndex[PlayerWindowToRender] = CurrentShots[PlayerWindowToRender].nextShots[0];
    } else if (crossed == 2) {
        CurrentShotIndex[PlayerWindowToRender] = CurrentShots[PlayerWindowToRender].nextShots[3];
    } else {
        CurrentShotIndex[PlayerWindowToRender] = CurrentShots[PlayerWindowToRender].nextShots[1];
    }
    if (ReplayCameraSelection == -1) {
        CurrentShots[PlayerWindowToRender] = ReplayCamShots[CurrentShotIndex[PlayerWindowToRender]];
        CameraCutFlag[PlayerWindowToRender] = 1;
    } else {
        CurrentShots[PlayerWindowToRender].nextShots[0] = ReplayCamShots[CurrentShotIndex[PlayerWindowToRender]].nextShots[0];
        CurrentShots[PlayerWindowToRender].nextShots[1] = ReplayCamShots[CurrentShotIndex[PlayerWindowToRender]].nextShots[1];
        CurrentShots[PlayerWindowToRender].nextShots[2] = ReplayCamShots[CurrentShotIndex[PlayerWindowToRender]].nextShots[2];
        CurrentShots[PlayerWindowToRender].nextShots[3] = ReplayCamShots[CurrentShotIndex[PlayerWindowToRender]].nextShots[3];
        CurrentShots[PlayerWindowToRender].gates[0] = ReplayCamShots[CurrentShotIndex[PlayerWindowToRender]].gates[0];
        CurrentShots[PlayerWindowToRender].gates[1] = ReplayCamShots[CurrentShotIndex[PlayerWindowToRender]].gates[1];
        CurrentShots[PlayerWindowToRender].gates[2] = ReplayCamShots[CurrentShotIndex[PlayerWindowToRender]].gates[2];
        CurrentShots[PlayerWindowToRender].gates[3] = ReplayCamShots[CurrentShotIndex[PlayerWindowToRender]].gates[3];
    }
}

// How far the jetski is from the start gates to the end gates of the current shot, from 0 to 1.
f32 GetCameraGateBlendFactorMaybe(void) {
    CameraTrigger* trigger;
    f32 x;
    f32 z;
    f32 toStart;
    f32 toEnd;
    f32 d;

    if (CurrentShots[PlayerWindowToRender].gates[0] == -1 || CurrentShots[PlayerWindowToRender].gates[2] == -1) {
        return 0.0f;
    }
    trigger = &ReplayCamTriggers[CurrentShots[PlayerWindowToRender].gates[0]];
    x = JetSkis[PlayerWindowToRender].position.x;
    z = JetSkis[PlayerWindowToRender].position.z;
    toStart = trigger->planeD + (trigger->normalX * x + trigger->normalZ * z);
    if (toStart < 0.0f) {
        toStart = -toStart;
    }
    if (CurrentShots[PlayerWindowToRender].gates[1] != -1) {
        trigger = &ReplayCamTriggers[CurrentShots[PlayerWindowToRender].gates[1]];
        d = trigger->planeD + (trigger->normalX * x + trigger->normalZ * z);
        if (d < 0.0f) {
            d = -d;
        }
        if (d < toStart) {
            toStart = d;
        }
    }
    trigger = &ReplayCamTriggers[CurrentShots[PlayerWindowToRender].gates[2]];
    toEnd = trigger->planeD + (trigger->normalX * x + trigger->normalZ * z);
    if (toEnd < 0.0f) {
        toEnd = -toEnd;
    }
    if (CurrentShots[PlayerWindowToRender].gates[3] != -1) {
        trigger = &ReplayCamTriggers[CurrentShots[PlayerWindowToRender].gates[3]];
        d = trigger->planeD + (trigger->normalX * x + trigger->normalZ * z);
        if (d < 0.0f) {
            d = -d;
        }
        if (d < toEnd) {
            toEnd = d;
        }
    }
    return toStart / (toStart + toEnd);
}

void DrawFadeOverlay(void) {
    Mtx mv;
    Mtx44 proj;

    if (FadeOverlayColor.a != 0) {
        GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
        GXSetZCompLoc(GX_TRUE);
        GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
        GXSetCullMode(GX_CULL_NONE);
        GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
        PSMTXIdentity(mv);
        GXLoadPosMtxImm(mv, GX_PNMTX0);
        MTXOrtho(proj, 240.0f, -240.0f, -320.0f, 320.0f, 0.0f, 1.0f);
        GXSetProjection(proj, GX_ORTHOGRAPHIC);
        GXSetViewport(0.0f, 0.0f, pRenderMode->fbWidth, pRenderMode->efbHeight, 0.0f, 1.0f);
        GXSetScissor(0, 0, pRenderMode->fbWidth, pRenderMode->efbHeight);
        GXSetNumChans(1);
        GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_REG, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
        GXSetChanMatColor(GX_COLOR0A0, FadeOverlayColor);
        GXSetNumTexGens(0);
        GXSetNumTevStages(1);
        GXSetTevOp(GX_TEVSTAGE0, GX_PASSCLR);
        GXClearVtxDesc();
        GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
        GXBegin(GX_QUADS, GX_VTXFMT0, 4);
        GXPosition2s16(-320, 240);
        GXPosition2s16(-320, -240);
        GXPosition2s16(320, -240);
        GXPosition2s16(320, 240);
        GXEnd();
        GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
        GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
        GXSetCullMode(GX_CULL_FRONT);
    }
}

// Eases x from 0 to 1 with half a cosine wave.
f32 CosSmoothstep(f32 x) {
    f32 y = 0.5f + 0.5f * cosf(3.14159f + 3.14159f * x);

    if (y < 0.0f) {
        return 0.0f;
    }
    if (y > 1.0f) {
        y = 1.0f;
    }
    return y;
}

static char* DemoDataFiles[3] = {
    "RepData/demoDL0.bin",
    "RepData/demoSI0.bin",
    "RepData/demoMF0.bin",
};

// Loads the next of the three attract mode demos: the jetskis, the recorded inputs and the race settings.
void LoadDemoData(void) {
    DVDFileInfo fileInfo;
    u8* data;
    u32 offset;
    s32 i;

    ReplayEntriesPerPlayer = 21600;
    ReplayPlayerInputs[0] = ReplayRecordBuffer;
    data = OSAllocFromHeap(__OSCurrHeap, 110 * 1024);
    if (data == NULL) {
        OSReport("LoadDemoData: failed to allocate 110k!\n");
        return;
    }
    if (!DVDOpen(DemoDataFiles[NextDemoDataFile], &fileInfo)) {
        OSReport("LoadDemoData: file does not exist!\n");
        return;
    }
    NextDemoDataFile = (NextDemoDataFile + 1) % 3;
    LoadFileInProgress = 0;
    LoadFileInProgress++;
    DVDReadAsyncPrio(&fileInfo, data, fileInfo.length, 0, LoadFileCallback, 2);
    while (LoadFileInProgress > 0) {
        CheckResetRequest(1);
        HandleDiscError();
    }
    DVDClose(&fileInfo);
    FirstChampionshipRace = 1;
    memcpy(&NumCharactersInRace, data, sizeof(NumCharactersInRace));
    memcpy(JetSkis, data + 0x20, NumCharactersInRace * sizeof(JetSki));
    offset = OSRoundUp32B(NumCharactersInRace * sizeof(JetSki)) + 0x20;
    for (i = 0; i < NumCharactersInRace; i++) {
        JetSkis[i].riderSkinVerts = NULL;
        JetSkis[i].riderVertViewPos = NULL;
        JetSkis[i].riderVertViewNormal = NULL;
        JetSkis[i].poseSlots[0].bones = NULL;
        JetSkis[i].poseSlots[1].bones = NULL;
        JetSkis[i].poseSlots[2].bones = NULL;
    }
    memcpy(&ReplayNumFrames, data + offset, sizeof(ReplayNumFrames));
    offset += 0x20;
    memcpy(ReplayPlayerInputs[0], data + offset, ReplayNumFrames * sizeof(PADStatus));
    offset += OSRoundUp32B(ReplayNumFrames * sizeof(PADStatus));
    memcpy(&GameKind, data + offset, 0x12); // TODO: GameKindInfo may be 0x12 bytes
    GameKind_80690fe6 = GameKind.kind;
    NumHumanPlayers = GameKind.numPlayers;
    NumCharactersInRace = GameKind.numCharacters;
    CourseId = GameKind.course;
    CourseDifficulty = GameKind.difficulty;
    memcpy(&WeatherOrRaceIndex, &data[offset + 0x20], sizeof(WeatherOrRaceIndex));
    memcpy(&someSavedRand, &data[offset + 0x40], sizeof(someSavedRand));
    memcpy(CurChampionshipPlaceByRacer, &data[offset + 0x60], 8 * sizeof(s32));
    OSFreeToHeap(__OSCurrHeap, data);
}
