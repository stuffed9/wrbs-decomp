#ifndef WR_WAVEUNK_8001D2E0_H
#define WR_WAVEUNK_8001D2E0_H

// Functions of waveUnk_8001D2E0.c.

#include <dolphin.h>

typedef struct WavePatch WavePatch;

// Not decompiled yet: these signatures come from their callers.
void SampleOverlayTexAlphaAtCameras(void);
void InitWaterRendering(void);
void InitWaterHeightmapTextures(void);
void FreeWaterRenderingBuffers(void);
void BuildWaterReflectionViewMtx(void);
void RenderWaterHeightmapToTexture(void);
void UpdateWaterTexGenMatrices(void);
void AddWaterClipTevStages(u8 stage, u8 texCoord, u8 texMap);
void LoadWaterClipTexMtxs(Mtx m);
s32 AddEnvMapTevStage(u8 stage, u8 texCoord, u8 texMap);
s32 AddProjectedOverlayStageMaybe_8001f69c(u8 stage, u8 texCoord, u8 texMap);
void WavePatch_ComputeRefractionTexCoordsAndTangents(WavePatch* patch);
void CaptureFramebufferForWaterTransparency(void);
void WavePatch_ComputeWaterReflectionTexCoords(WavePatch* patch);
void DrawWaterReflectionToTexture(void);
void PatchWaveTexFromTexPaletteMaybe_800235cc(void);

#endif // WR_WAVEUNK_8001D2E0_H
