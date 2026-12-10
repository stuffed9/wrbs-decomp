#ifndef WR_WAVEDRAW_H
#define WR_WAVEDRAW_H

// Functions of waveDraw.c: drawing the water surface.

#include <dolphin.h>
#include <charPipeline/texPalette.h>

typedef struct WavePatch WavePatch;

u8 SampleCourseLightMapAlphaAt(s32 x, s32 z);
void SampleCourseLightMapRGBAt(s32 x, s32 z, u8* rgb);
void SampleCourseLightMapAlphaAtCameras(void);
void InitWaterHeightmapTextures(void);
void FreeWaterRenderingBuffers(void);
void BuildWaterReflectionViewMtx(void);
void SetupWaterHeightmapDraw(void);
void AddWaterClipTevStages(u8 stage, u8 texCoord, u8 texMap);
void LoadWaterClipTexMtxs(Mtx m);
void AddEnvMapTevStage(u8 stage, u8 texCoord, u8 texMap);
s32 AddCourseLightMapTevStage(u8 stage, u8 texCoord, u8 texMap);
void CaptureFramebufferForWaterTransparency(void);
void BlendTexObjData(GXTexObj* a, GXTexObj* b, u8 t, GXTexObj* dst);
void ApplyStrongwaterKeepLightMapPatch(void);
void SaveOrRestoreStrongwaterKeepLightMapPatch(s32 restore);
void ClearEFBRightStripToBlack_OCH(void);
void RenderWaterHeightmapToTexture(void);
void UpdateWaterTexGenMatrices(void);
void DrawWaterReflectionToTexture(void);
void DrawJetSkiShadow(s32 window, GXTexObj* tex, Vec* top, Vec* pos, BOOL full);
void SetupJetSkiShadowDraw(void);
void WavePatch_ApplyFoamAndSprayColorsMaybe_80023734(WavePatch* patch);
void InitWaterRendering(void);
void WavePatch_ComputeRefractionTexCoordsAndTangents(WavePatch* patch);
void WavePatch_ComputeWaterReflectionTexCoords(WavePatch* patch);
void SetupWaterSurfaceDraw(void);

extern GXTexObj CourseLightMapTexObj;
extern Mtx WorldToCourseLightMapTexMtx;
extern Mtx WaterReflectionViewMtx; // the view matrix of the reflection
extern Mtx WorldYToHeightRampTexMtx_Bias5;
extern Mtx WorldXZToWavePatchUVTexMtx;
extern Mtx EnvMapTexMtx;
extern s8 WaterBumpMappingEnabled;
extern s8 WaterReflectionEnabled;
extern s8 IsDrawingWaterHeightmap;
extern s32 CourseMapOffsetZ;
extern s32 CourseMapOffsetX;
extern s32 CourseMapTexelsPerUnitZ;
extern s32 CourseMapTexelsPerUnitX; // texels per world unit, 20.12 fixed point
extern s32 CourseMapHeight;
extern s32 CourseMapWidth;
extern TEXPalettePtr CourseLightMapTexPalette;
extern TEXPalettePtr WeatherWaterTexPalette;

#endif // WR_WAVEDRAW_H
