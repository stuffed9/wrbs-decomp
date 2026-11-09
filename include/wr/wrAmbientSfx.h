#ifndef WR_WRAMBIENTSFX_H
#define WR_WRAMBIENTSFX_H

// Functions of wrAmbientSfx.c.

#include <dolphin.h>

void StartRainSfxLoop(void);
void UpdateBackgroundLoopSfxMaybe_8003cd84(f32 input);
void StopRainSfxLoop(void);
void ResumeRainSfxLoop(void);
void EndRainSfxLoop(void);
void LoadCourseSrmFilesToAram(void);
void LoadCourseSrmData(s32 course);
u32 GetAmbientZoneAtPos(f32 x, f32 y, f32 z);
f32 GetAmbientZoneReverb(s32 zone, u8 unscaled);
void UpdateAmbientZoneCrossfadeMaybe_8003d584(s32 zone);
void StopCourseSrmSfxLoopGroups(void);
void ResumeCourseSrmSfxLoopGroups(void);
void FreeCourseSrmData(void);

#endif // WR_WRAMBIENTSFX_H
