#ifndef WR_WRJETSKI_H
#define WR_WRJETSKI_H

// Functions of wrjetski.c.

#include <dolphin.h>
#include <wr/jetski.h>

typedef struct JetSki JetSki;

void UpdateRaceJetSkis(void);
void TranslateHullPoints(f32 x, f32 y, f32 z, JetSki* jetSki);
void InitJetSkis(void);

extern const f32 TipOverMinUpY[8]; // the upDir.y below which the rider falls off, without the triggers held
extern const f32 StandingFallMinUpY[8]; // in a handstand or standing
extern const f32 BackwardsFallMinUpY[8]; // riding backwards or in a flip sub
extern const f32 WetTipOverMinUpY[8];
extern const f32 CrouchStickLimit[8];
extern const f32 ThrottleStickLimit[8];
extern const f32 RampRollTrickTorque[8];
extern const f32 FlipTrickTorque[8];
extern f32 ImpactThresholdsYellowRedBuoysAndBreakables[MAX_RACERS];
extern f32 ImpactThresholdsCourseOutBuoys[MAX_RACERS];
extern f32 ImpactThresholdsOtherJetSkis[MAX_RACERS];
extern f32 ImpactThresholdsWalls[MAX_RACERS];
extern f32 ImpactThresholdsRampsMaybe[MAX_RACERS];
extern f32 ImpactThresholdsCourseGroundMaybe[MAX_RACERS];
extern JetSki JetSkis[MAX_RACERS];
extern s16 IsMeterTurboActive[MAX_RACERS];
extern s32 RacePhaseMaybe;
extern s32 NumCharactersInRace;
extern const u32 NoCrashFramesAfterImpactMaybe;
extern const f32 JetSkiHitCrashMinKmh; // 40.0f: the speed in km/h above which a hit by another jetski crashes

#endif // WR_WRJETSKI_H
