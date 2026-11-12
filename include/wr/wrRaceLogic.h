#ifndef WR_WRRACELOGIC_H
#define WR_WRRACELOGIC_H

// Functions of wrRaceLogic.c.

#include <dolphin.h>

typedef struct Buoy Buoy;
typedef struct JetSki JetSki;
typedef struct RaceContext RaceContext;

s32 CheckTurboMeterBecameFull(s32 racer);
void SetTurboMeter(s32 player, s32 value);
void FlushPendingTurboMeterGain(s32 racer);
s32 AddTurboMeter(s32 racer, s32 amount);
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

#endif // WR_WRRACELOGIC_H
