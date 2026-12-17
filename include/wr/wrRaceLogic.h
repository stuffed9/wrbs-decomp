#ifndef WR_WRRACELOGIC_H
#define WR_WRRACELOGIC_H

// Functions of wrRaceLogic.c.

#include <dolphin.h>
#include <wr/jetski.h>
#include <wr/racecontext.h>
#include <wr/timerecord.h>
#include <version.h>

typedef struct Buoy Buoy;
typedef struct JetSki JetSki;
typedef struct RaceContext RaceContext;

s32 CheckTurboMeterBecameFull(s32 racer);
void SetTurboMeter(int player, s32 value);
void FlushPendingTurboMeterGain(s32 racer);
s32 AddTurboMeter(int racer, s32 amount);
void InitRaceProgressAndScores(void);
void UpdatePassiveTurboRecharge(void);
void UpdateRaceLogic(void);
void UpdatePlayerCoursePosition(s16 player);
s16 FindRacingLineBuoyIndexAheadOfPlayer(s16 player, Buoy* fromBuoys, s16 fromNumBuoys, Buoy* buoys, s16 numBuoys);
void UpdatePlayerRaceProgress(s16 player);
void UpdatePlayerStuntModeProgress(s16 player);
s16 PointsShareAABB(f32 x1, f32 z1, f32 x2, f32 z2);
void RetirePlayer(RaceContext* ctx);
void AwardStuntTurboMaybe(JetSki* jetSki, s32 racer, s32 anim, s32 frame);

#if VERSION == VERSION_JPN
extern s8 DolphinConditionFull; // set when a stunt mode run fulfils the dolphin's condition (JP's printf says so)
#endif
extern RaceContext RaceContexts[MAX_RACERS];
extern s32 StuntModeScorePlayer1[MAX_HUMAN_PLAYERS];
extern s32 StuntModeStuntScorePlayer1[MAX_HUMAN_PLAYERS];
extern s32 StuntModeRingScorePlayer1[MAX_HUMAN_PLAYERS];
extern s32 StuntModeTimeScorePlayer1[MAX_HUMAN_PLAYERS];
extern s32 NewStuntRecordPlace[MAX_HUMAN_PLAYERS]; // [player], 1 to 3, 0 for none
extern TimeRecord BestTimeRecordsNormal[10][3];
extern TimeRecord BestLapRecordsNormal[10];
extern TimeRecord BestLapRecordsHard[10];
extern TimeRecord BestLapRecordsExpert[10];
extern int StartingGrid[MAX_RACERS];
extern TimeRecord StuntRecordsNormal[10][3];
extern TimeRecord StuntRecordsHard[10][3];
extern TimeRecord StuntRecordsExpert[10][3];
extern s32 BestTimeLapSplitsMs[10][9];
extern TimeRecord BestTimeRecordsHard[10][3];
extern TimeRecord BestTimeRecordsExpert[10][3];
extern s16 RankOrder[MAX_RACERS];
extern s16 MaxBuoyMisses;
extern s8 RaceTimerHeld; // until the start countdown's go
extern s8 RecordsEnabled; // only ever set to 1
extern s16 UnusedReverseDirectionFlagMaybe;
extern s16 StuntModeNumStuntsPlayer[MAX_HUMAN_PLAYERS];
extern s16 PassedRingsPlayer1[MAX_HUMAN_PLAYERS];
extern s32 NewLapRecordThisFrame;
extern s32 NewTimeRecordPlace; // 1 to 3, 0 for none
extern s16 NewStuntRecordRank;
extern s16 NewBestTimeRank;
extern s16 NewStuntRecordFlag;
extern s16 NewBestTimeFlag;
extern s16 NewBestLapFlag;
extern s32 CurrentLapRecordMs;
extern s8 CurrentLapIdxMaybe;
extern s8 StrongwaterKeepGateOpening; // when lap 1 ends; Free Roam's layout has no gate
extern s16 StartGridSideFlippedMaybe;

#endif // WR_WRRACELOGIC_H
