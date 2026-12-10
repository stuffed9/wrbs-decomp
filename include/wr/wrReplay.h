#ifndef WR_WRREPLAY_H
#define WR_WRREPLAY_H

// Functions of wrReplay.c.

#include <dolphin.h>
#include <wr/camerashot.h>

void SetEndOfRacePhase(s8 phase);
void SetEndOfRaceCameraShot(s16 shot, s16 player);
void InitReplayCameraShotsMaybe_800253d4(void);
void UpdateCameraShotsAndProjection(void);
void GetCubicBezier(Vec* ctrl, Vec* out, f32 t);
void DrawFadeOverlay(void);
f32 CosSmoothstep(f32 x);
void LoadDemoData(void);
void RecordOrPlaybackReplayInput(s8 afterInput);

extern s16 PlayerCamOverrideMaybe[];
extern s16 CurrentShotIndex[];
extern CameraShot CurrentShots[4];
extern s8 ReplayCameraSelection;
extern char EndOfRacePhase; // char: compared with cmpwi everywhere
extern s8 IntroCameraActive;
extern s16 NumReplayCameraShots;
extern int ReplayTargetPlayer;
extern s32 ReplayTargetMode;

#endif // WR_WRREPLAY_H
