#ifndef WR_WRWATER_H
#define WR_WRWATER_H

// Functions of wrWater.c.

#include <dolphin.h>

typedef struct JetSki JetSki;

void InitWaterAndWaves(void);
void UpdateWaterAndWaves(void);
void ApplySubmergedHullKeelDamping(JetSki* jetSki);
void ApplyHullBuoyancy(JetSki* jetSki, u16 isCpuControlled, s32 player, f32 heightOffset);

extern f32 HullBuoyancyForceTotal[8];
extern s32 WaveBounceFramesLeft[8];
extern s16 WaterLevelPerLap[];
extern s16 CurrentWaterLevel;

#endif // WR_WRWATER_H
