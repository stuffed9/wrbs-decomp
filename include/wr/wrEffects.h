#ifndef WR_WREFFECTS_H
#define WR_WREFFECTS_H

// Functions of wrEffects.c.

#include <dolphin.h>

// Not decompiled yet: these signatures come from their callers.
void InitRainDroplets(void);
void FreeRainDroplets(void);
void ClearRainDroplets(void);
s8 SpawnRainDroplet(s16 x, s16 y, s16 lifetime);
void UpdateRainDroplets(void);
void DrawRainDropletDistortion(void);
void InitJetSkiWaterEffects(void);
void FreeJetSkiWaterEffectsTextures(void);
void UpdateJetSkiWaterEffects(void);
void DrawJetSkiWaterEffects(void);
void DrawJetSkiSprayParticles(s32 a);
void DrawJetSkiNozzleJet(void);
void InitFireworks(void);
void FreeFireworks(void);
void UpdateFireworks(void);
void DrawFireworks(void);

#endif // WR_WREFFECTS_H
