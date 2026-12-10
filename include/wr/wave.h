#ifndef WR_WAVE_H
#define WR_WAVE_H

// Functions of wave.c.

#include <dolphin.h>
#include <charPipeline/texPalette.h>

void InitOceanWaves(void);
void UpdateOceanRippleSim(void);
void WaveGenInit(s32 course, s32 weather);
void UpdateWaveZones(void);
void WavePatchInit(s32 player, s32 numPatches);
void WaveFreeBuffers(void);
void SetWavePatchPlayerPosMaybe(s32 player, f32 x, f32 z, f32 dirX, f32 dirZ);
void UpdateWavePatches(void);
void DrawWater(s32 window);
void WaveLinearizeTexData(GXTexObj* texObj);
void WaveLoadTPL(TEXPalettePtr* pal, char* path);
void WaveLoadTPLAdd(TEXPalettePtr* pal, const char* path);
void CancelDVDReadByFilename(const char* path);
s32 PollAsyncTexPaletteLoadsMaybe_80011350(void);
void CreateWake(s32 x, s32 z, s32 radius, s32 radiusSpeed, s32 frames, s32 waveHeight, s32 waveLength);

#endif // WR_WAVE_H
