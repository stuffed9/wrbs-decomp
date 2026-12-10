#ifndef WR_WRJETSKICPU_H
#define WR_WRJETSKICPU_H

// Functions of wrJetSkiCpu.c.

#include <dolphin.h>
#include <wr/cpuracerstate.h>

typedef struct CpuSegment2D CpuSegment2D;
typedef struct JetSki JetSki;

void InitCpuRacerStates(void);
void AssignRandomCpuProfiles(void);
void UpdateCpuRacingLineNodes(void);
void CpuStartCountdownThrottle(void);
void CpuUpdateRacer(s32 racer);
void CpuFullDrive(void);
void CpuUpdateTargetNode(void);
void CpuRefreshTargetNodeInfo(void);
void CpuUpdateRecoveryAndRacerProximity(void);
void CpuCheckNearRampOBB(void);
void CpuUpdateRecoveryButtons(void);
void CpuUpdatePostFinishThrottle(void);
void CpuAdjustPitchForWaveAndWater(void);
void CpuAdjustAimToAvoidPlayer(void);
s16 CheckCpuLookaheadOutsideCorridorMaybe(f32* outDot);
void CpuComputeSteeringInput(void);
void CpuApplyStuckRecoverySteering(f32 steer);
void CpuUpdateGroundReferenceDirection(void);
void Normalize2D(f32* x, f32* z);
void CpuUpdateNodeLineDistancesAndDirections(void);
f32 DistPointToLine2D(f32 px, f32 pz, f32 ax, f32 az, f32 bx, f32 bz);
int CheckPointOrientation(f32 px, f32 pz, f32 ax, f32 az, f32 bx, f32 bz);
void ComputeSegment2DDirAndLength(CpuSegment2D* seg);
void CpuUpdateAimPoint(void);
void CpuComputeAimPoint(s32 nearTarget);
f32 GetCpuRubberBandSpeedFactor(JetSki* jetSki, s32 racer);

extern const f32 RewardVoiceLineTimes[10][9]; // the times of the announcer voice lines, per course (seconds)
extern CpuRacerState CpuRacerStates[8];
extern s32 CpuProfile0Character;

#endif // WR_WRJETSKICPU_H
