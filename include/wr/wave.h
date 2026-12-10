#ifndef WR_WAVE_H
#define WR_WAVE_H

// Functions of wave.c.

#include <dolphin.h>
#include <charPipeline/texPalette.h>
#include <wr/wavepatch.h>
#include <wr/wavezone.h>

typedef struct WavePatch WavePatch;
typedef void (*WavePatchFunc)(WavePatch* patch);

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

extern WaveZone WaveZones[12];
extern WavePatch WavePatchArray[4];
extern WavePatchRowSpan WavePatchRowSpans[48];
extern WavePatchFunc WavePatchRefractionTexCoordsFunPtr[];
extern f32 WavePatchScaleNear;
extern f32 WavePatchFarDist; // the far distance of the wave patch scale
extern f32 WavePatchScaleSlope; // per squared distance
// Set by GetWaveHeightAt, next to the height that it returns
extern s32 WaveZoneAndWakeHeightMaybe;
extern s32 JetSkiWakeHeightMaybe;
extern s32 BaseWaveHeightMaybe;
extern MtxPtr WavePatchViewMtx;
extern Mtx44Ptr WavePatchProjMtx;
extern s32 (*GetWaveHeightAt)(s32 x, s32 z);
extern s32 NumWaveZones;

#endif // WR_WAVE_H
