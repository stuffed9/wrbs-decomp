#ifndef WR_WRREPLAY_H
#define WR_WRREPLAY_H

// Functions of wrReplay.c.

#include <dolphin.h>

// Not decompiled yet: these signatures come from their callers.
void SetEndOfRacePhase(s32 phase);
void SetEndOfRaceCameraShot(s32 shot, s16 player);
void InitReplayCameraShotsMaybe_800253d4(void);
void UpdateCameraShotsAndProjection(void);
void GetCubicBezier(Vec* ctrl, Vec* out, f32 t);
void DrawFadeOverlay(void);
f32 CosSmoothstep(f32 x);
void LoadDemoData(void);

#endif // WR_WRREPLAY_H
