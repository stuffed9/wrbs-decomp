#include <dolphin.h>
#include <stdlib.h>
#include <charPipeline/texPalette.h>
#include <wr/camera.h>
#include <wr/jetski.h>
#include <wr/quickview.h>
#include <wr/weatherparams.h>
#include <wr/waveDraw.h>
#include <wr/wave.h>
#include <wr/wavepatch.h>
#include <wr/wrMain.h>
#include <wr/course.h>
#include <wr/wrCourse.h>
#include <wr/wrBuoy.h>
#include <wr/wrEffects.h>
#include <wr/wrGhost.h>
#include <wr/wrWeather.h>

// Drawing the water surface: the textures that it samples (heightmap, height ramp, radial gradient,
// the reflection and the copy of the framebuffer for refraction), its TEV setup and texgen matrices,
// and the jetski reflection drawn on it.

#define MAX_ZERO(x) ((x) & ~((x) >> 31))

extern s16 CourseId;
extern s16 WeatherIndex;
extern s16 NumHumanPlayers;
extern s32 NextGameState;
extern Camera Cameras[];
extern JetSki JetSkis[];

// fabricated name
typedef struct CourseXZBounds {
    s32 minX; // 0x0
    s32 maxX; // 0x4
    s32 minZ; // 0x8
    s32 maxZ; // 0xC
} CourseXZBounds;

extern CourseXZBounds CourseBounds[];
extern WeatherParams* CurWeatherParams;
extern GXRenderModeObj* pRenderMode;
extern void* XfbA;
extern void* XfbB;
extern void* XfbToShow;

extern s8 WaterRefractionEnabled;
extern s8 WaterReflectionEnabled;
extern s8 IsDrawingWaterHeightmap;
extern s16 IsDrawingReflection;
extern VisibleCells VisibleCellGrid_Reflection[5];
void DrawAnimalReflections(void);
extern GXTexObj JetSkiShadowTplTexObjs[2];
extern f32 lbl_80691DD0; // scroll of the indirect texture in SetupJetSkiShadowDraw
extern f32 lbl_80253FE8[][2][3]; // indirect texture matrix of each course
extern WavePatch WavePatchArray[];
extern WavePatchRowSpan WavePatchRowSpans[48];
extern s16 PlayerWindowToRender;
extern s16 CurrentWaterLevel;
extern Mtx CurViewMtx;
extern Mtx lbl_8039E134; // the view matrix of the reflection
extern Mtx44 lbl_803462F4; // orthographic projection for the HUD
extern Mtx lbl_802500D0;

extern TEXPalettePtr lbl_80691128;
extern TEXPalettePtr lbl_8069112C;
extern TEXPalettePtr lbl_8069117C;
extern TEXPalettePtr lbl_80691180;
extern s32 lbl_80691140;
extern s8 lbl_8069167C; // set when a small ring is broken in Strongwater Keep
extern void* lbl_8069110C[2]; // 128x128 IA8 textures
extern void* lbl_80691114[2];
extern void* WaterReflectionTexBuffer;
extern u8* HeightRampTexData;
extern u8* WaterHeightmapTexData;

GXTexObj HeightRampTexObj;
GXTexObj WaterHeightmapTexObj;
extern GXTexObj EnvMapTexObj;
extern GXTexObj ProjectedOverlayTexObj;
extern GXTexObj ScreenCopyTexObj;
extern Mtx WorldYToHeightRampTexMtx;
extern Mtx WorldXZToWavePatchUVTexMtx;
extern Mtx WorldYToHeightRampTexMtx_Bias5;
extern Mtx WorldToCourseMapTexMtx;
extern Mtx lbl_8039E200;
extern u8 lbl_803997A0[]; // the save buffer of SaveOrRestoreStrongwaterKeepOverlayTexPatch

// Projects the jetski shadow textures from the camera, with an indirect texture that wobbles them
void SetupJetSkiShadowDraw(void) {
    Vec pos;
    Vec up;
    Vec target;
    Mtx view;
    Mtx m;
    GXColor color = {0, 0, 0, 128};
    Camera* cam;

    if (JetSkis[0].numSubmergedHullPoints != 0) {
        color.a = 0;
    }
    up.x = 0.0f;
    up.y = 1.0f;
    up.z = 0.0f;
    cam = &Cameras[PlayerWindowToRender];
    pos.x = cam->camPos.x;
    pos.y = cam->camPos.y;
    pos.z = cam->camPos.z;
    target.x = pos.x + cam->camForward.x;
    target.y = pos.y + cam->camForward.y;
    target.z = pos.z + cam->camForward.z;
    C_MTXLookAt(view, &pos, &up, &target);
    MTXLightPerspective(m, Cameras[PlayerWindowToRender].currentFov, 4.0f / 3, -0.5f, -0.5f, 0.5f, 0.5f);
    PSMTXConcat(m, view, m);
    GXLoadTexMtxImm(m, GX_TEXMTX0, GX_MTX3x4);
    MTXTrans(m, 0.0f, lbl_80691DD0, 0.0f);
    GXLoadTexMtxImm(m, GX_TEXMTX1, GX_MTX2x4);
    GXLoadTexObj(&JetSkiShadowTplTexObjs[1], GX_TEXMAP1);
    GXLoadTexObj(&JetSkiShadowTplTexObjs[0], GX_TEXMAP2);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX3x4, GX_TG_POS, GX_TEXMTX0, GX_FALSE, GX_PTIDENTITY);
    GXSetTexCoordGen2(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_TEX0, GX_TEXMTX1, GX_FALSE, GX_PTIDENTITY);
    GXSetTexCoordGen2(GX_TEXCOORD2, GX_TG_MTX3x4, GX_TG_POS, GX_TEXMTX2, GX_FALSE, GX_PTIDENTITY);
    GXSetIndTexOrder(GX_INDTEXSTAGE0, GX_TEXCOORD1, GX_TEXMAP1);
    GXSetIndTexCoordScale(GX_INDTEXSTAGE0, GX_ITS_16, GX_ITS_1);
    GXSetIndTexMtx(GX_ITM_0, lbl_80253FE8[CourseId], 1);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP0, GX_COLOR_NULL);
    GXSetTevOrder(GX_TEVSTAGE2, GX_TEXCOORD2, GX_TEXMAP2, GX_COLOR_NULL);
    GXSetTevOp(GX_TEVSTAGE0, GX_REPLACE);
    GXSetTevOp(GX_TEVSTAGE1, GX_REPLACE);
    GXSetTevColor(GX_TEVREG2, color);
    GXSetTevColorIn(GX_TEVSTAGE2, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE2, GX_CA_ZERO, GX_CA_A2, GX_CA_TEXA, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE2, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG0);
    GXSetTevAlphaOp(GX_TEVSTAGE2, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG0);
    GXSetTevColorIn(GX_TEVSTAGE3, GX_CC_CPREV, GX_CC_C0, GX_CC_A0, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE3, GX_CA_APREV, GX_CA_A0, GX_CA_A0, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE3, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE3, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetAlphaCompare(GX_GREATER, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetZCompLoc(GX_FALSE);
    GXSetZMode(GX_TRUE, GX_LEQUAL, GX_FALSE);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_INDEX16);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
}

// An RGBA8 texture laid over the course, sampled by world position
extern s32 SmthWaveCourseMinX;
extern s32 SmthWaveCourseMinY;
extern s32 SmthWave_K_texW__worldSizeX; // texels per world unit, 20.12 fixed point
extern s32 SmthWave_K_texH__worldSizeZ;
extern s32 SmthWaveTexWidth;
extern s32 SmthWaveTexHeight;
extern s32 SmthWaveTilesPerRow;
extern u8* SmthWaveTexObjDataPtr;

u8 SampleOverlayTexAlphaAt(s32 x, s32 z) {
    s32 u = (SmthWave_K_texW__worldSizeX * (x + SmthWaveCourseMinX)) >> 12;
    s32 v = (SmthWave_K_texH__worldSizeZ * (z + SmthWaveCourseMinY)) >> 12;
    s32 tx;
    s32 ty;

    tx = MAX_ZERO(u);
    tx = SmthWaveTexWidth - 1 - MAX_ZERO(SmthWaveTexWidth - 1 - tx);
    ty = MAX_ZERO(v);
    ty = SmthWaveTexHeight - 1 - MAX_ZERO(SmthWaveTexHeight - 1 - ty);
    return *(SmthWaveTexObjDataPtr + ((tx >> 2) + (ty >> 2) * SmthWaveTilesPerRow) * 64 + (ty & 3) * 8 + (tx & 3) * 2);
}

// TODO: registers differ in the clamp and the texel offsets
void SampleOverlayTexRGBAt(s32 x, s32 z, u8* rgb) {
    s32 u = (SmthWave_K_texW__worldSizeX * (x + SmthWaveCourseMinX)) >> 12;
    s32 v = (SmthWave_K_texH__worldSizeZ * (z + SmthWaveCourseMinY)) >> 12;
    s32 tx;
    s32 ty;
    s32 tile;
    s32 oy;
    s32 ox;
    s32 gb;

    tx = MAX_ZERO(u);
    tx = SmthWaveTexWidth - 1 - MAX_ZERO(SmthWaveTexWidth - 1 - tx);
    ty = MAX_ZERO(v);
    ty = SmthWaveTexHeight - 1 - MAX_ZERO(SmthWaveTexHeight - 1 - ty);
    tile = (tx / 4 + (ty / 4) * (SmthWaveTexWidth / 4)) * 64;
    oy = (ty % 4) * 8;
    ox = (tx % 4) * 2;
    gb = tile + 32;
    rgb[0] = SmthWaveTexObjDataPtr[tile + oy + ox + 1];
    rgb[1] = SmthWaveTexObjDataPtr[gb + oy + ox];
    rgb[2] = SmthWaveTexObjDataPtr[gb + oy + ox + 1];
}

// TODO: the original frame is 0x10 bigger and converts x before z, and the registers differ
void SampleOverlayTexAlphaAtCameras(void) {
    s16 i;

    for (i = 0; i < NumHumanPlayers; i++) {
        Cameras[i].overlayTexAlphaAtPos = SampleOverlayTexAlphaAt(Cameras[i].camPos.x, Cameras[i].camPos.z);
    }
}

void InitWaterHeightmapTextures(void) {
    s16 x;
    s16 c;
    s16 row;
    s16 i;

    if (HeightRampTexData == NULL) {
        HeightRampTexData = OSAlloc(256 * 4);
    }
    if (WaterHeightmapTexData == NULL) {
        WaterHeightmapTexData = OSAlloc(480 * 480);
    }
    GXInitTexObj(&HeightRampTexObj, HeightRampTexData, 256, 4, GX_TF_I8, GX_CLAMP, GX_REPEAT, GX_FALSE);
    GXInitTexObjLOD(&HeightRampTexObj, GX_NEAR, GX_NEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
    // A ramp from 0 to 255, in I8 tiles of 8x4 texels
    i = 0;
    for (x = 0; x < 256; x += 8) {
        for (row = 0; row < 4; row++) {
            for (c = x; c < x + 8; c++, i++) {
                HeightRampTexData[i] = c;
            }
        }
    }
    DCStoreRangeNoSync(HeightRampTexData, 256 * 4);
    GXInitTexObj(&WaterHeightmapTexObj, WaterHeightmapTexData, 480, 480, GX_TF_I8, GX_CLAMP, GX_CLAMP, GX_FALSE);
    GXInitTexObjLOD(&WaterHeightmapTexObj, GX_LINEAR, GX_LINEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
}

void FreeWaterRenderingBuffers(void) {
    if (lbl_80691128 != NULL) {
        TEXReleasePalette(&lbl_80691128);
    }
    if (lbl_8069112C != NULL) {
        TEXReleasePalette(&lbl_8069112C);
    }
    if (WaterReflectionTexBuffer != NULL) {
        OSFree(WaterReflectionTexBuffer);
    }
    if (HeightRampTexData != NULL) {
        OSFree(HeightRampTexData);
    }
    if (WaterHeightmapTexData != NULL) {
        OSFree(WaterHeightmapTexData);
    }
    if (lbl_8069110C[0] != NULL) {
        OSFree(lbl_8069110C[0]);
    }
    if (lbl_8069110C[1] != NULL) {
        OSFree(lbl_8069110C[1]);
    }
    if (lbl_80691114[0] != NULL) {
        OSFree(lbl_80691114[0]);
    }
    if (lbl_80691114[1] != NULL) {
        OSFree(lbl_80691114[1]);
    }
    lbl_80691128 = NULL;
    lbl_8069112C = NULL;
    lbl_8069117C = NULL;
    lbl_80691180 = NULL;
    lbl_80691140 = 0;
    WaterReflectionTexBuffer = NULL;
    HeightRampTexData = NULL;
    WaterHeightmapTexData = NULL;
    lbl_8069110C[0] = NULL;
    lbl_8069110C[1] = NULL;
    lbl_80691114[0] = NULL;
    lbl_80691114[1] = NULL;
}

// The camera mirrored in the plane of the water
void BuildWaterReflectionViewMtx(void) {
    Camera* cam = &Cameras[PlayerWindowToRender];
    Vec pos;
    Vec up;
    Vec target;

    pos.x = cam->camPos.x;
    pos.y = CurrentWaterLevel - (cam->camPos.y - CurrentWaterLevel);
    pos.z = cam->camPos.z;
    up.x = cam->camUp.x;
    up.y = -cam->camUp.y;
    up.z = cam->camUp.z;
    target.x = cam->camLookAt.x;
    target.y = CurrentWaterLevel - (cam->camLookAt.y - CurrentWaterLevel);
    target.z = cam->camLookAt.z;
    C_MTXLookAt(lbl_8039E134, &pos, &up, &target);
}

// Draws the water seen from above into WaterHeightmapTexData, one texel per world unit
void RenderWaterHeightmapToTexture(void) {
    Vec pos;
    Vec target;
    Vec up;
    Mtx savedView;
    Mtx44 proj;
    f32 w;
    f32 d;

    if (WaterReflectionEnabled) {
        IsDrawingWaterHeightmap = TRUE;
        w = WavePatchArray[PlayerWindowToRender].maxX - WavePatchArray[PlayerWindowToRender].minX;
        d = WavePatchArray[PlayerWindowToRender].maxZ - WavePatchArray[PlayerWindowToRender].minZ;
        GXSetScissor(0, 0, 480, 480);
        GXSetViewport(0.0f, 0.0f, 480.0f, 480.0f, 0.0f, 1.0f);
        MTXOrtho(proj, d / 2, -d / 2, -w / 2, w / 2, 1.0f, 20000.0f);
        GXSetProjection(proj, GX_ORTHOGRAPHIC);
        GXSetCullMode(GX_CULL_NONE);
        GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
        GXSetZCompLoc(GX_TRUE);
        PSMTXCopy(Cameras[PlayerWindowToRender].viewMtxMaybe, savedView);
        pos.x = w / 2 + WavePatchArray[PlayerWindowToRender].minX;
        pos.y = 10000.0f;
        pos.z = d / 2 + WavePatchArray[PlayerWindowToRender].minZ;
        up.x = 0.0f;
        up.y = 0.0f;
        up.z = -1.0f;
        target.x = pos.x;
        target.y = pos.y - 10.0f;
        target.z = pos.z;
        C_MTXLookAt(CurViewMtx, &pos, &up, &target);
        ResetGXDrawState();
        DrawWater(PlayerWindowToRender);
        PSMTXCopy(savedView, Cameras[PlayerWindowToRender].viewMtxMaybe);
        GXSetZCompLoc(GX_TRUE);
        if (CourseId == 2) {
            GXColor clearColor = {0, 0, 0, 255};

            GXSetCopyClear(clearColor, 0xFFFFFF);
        }
        GXSetTexCopySrc(0, 0, 480, 480);
        GXSetTexCopyDst(480, 480, GX_CTF_R8, GX_FALSE);
        GXCopyTex(WaterHeightmapTexData, GX_TRUE);
        IsDrawingWaterHeightmap = FALSE;
        GXSetCullMode(GX_CULL_FRONT);
        GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
        GXPixModeSync();
    }
}

// TODO: the original reaches the matrices from the TU's pooled .bss base (CurWaterGradient), which needs
// the .bss laid out in the original's order (first use in code, so DrawJetSkiShadow and the other
// functions above must come first); the frame is 0x10 smaller
void UpdateWaterTexGenMatrices(void) {
    f32 lo;
    f32 range;
    f32 sx;
    f32 sz;
    WavePatch* patch;
    CourseXZBounds* bounds;

    // t = (y - lo) / range, for the heights within 128 of the water level
    lo = CurrentWaterLevel - 128;
    range = (CurrentWaterLevel + 128) - lo;
    WorldYToHeightRampTexMtx[0][0] = 0.0f;
    WorldYToHeightRampTexMtx[0][1] = 1.0f / range;
    WorldYToHeightRampTexMtx[0][2] = 0.0f;
    WorldYToHeightRampTexMtx[0][3] = -lo / range;
    WorldYToHeightRampTexMtx[1][0] = 0.0f;
    WorldYToHeightRampTexMtx[1][1] = 0.0f;
    WorldYToHeightRampTexMtx[1][2] = 0.0f;
    WorldYToHeightRampTexMtx[1][3] = 0.0f;
    WorldYToHeightRampTexMtx[2][0] = WorldYToHeightRampTexMtx[2][1] = WorldYToHeightRampTexMtx[2][2] = WorldYToHeightRampTexMtx[2][3] = 0.0f;

    // The same, 5 units lower
    lo = CurrentWaterLevel - 133;
    range = (CurrentWaterLevel + 123) - lo;
    WorldYToHeightRampTexMtx_Bias5[0][0] = 0.0f;
    WorldYToHeightRampTexMtx_Bias5[0][1] = 1.0f / range;
    WorldYToHeightRampTexMtx_Bias5[0][2] = 0.0f;
    WorldYToHeightRampTexMtx_Bias5[0][3] = -lo / range;
    WorldYToHeightRampTexMtx_Bias5[1][0] = 0.0f;
    WorldYToHeightRampTexMtx_Bias5[1][1] = 0.0f;
    WorldYToHeightRampTexMtx_Bias5[1][2] = 0.0f;
    WorldYToHeightRampTexMtx_Bias5[1][3] = 0.0f;
    WorldYToHeightRampTexMtx_Bias5[2][0] = WorldYToHeightRampTexMtx_Bias5[2][1] = WorldYToHeightRampTexMtx_Bias5[2][2] = WorldYToHeightRampTexMtx_Bias5[2][3] = 0.0f;

    patch = &WavePatchArray[PlayerWindowToRender];
    sx = 1.0f / (patch->maxX - patch->minX);
    WorldXZToWavePatchUVTexMtx[0][0] = sx;
    WorldXZToWavePatchUVTexMtx[0][1] = 0.0f;
    sz = 1.0f / (patch->maxZ - patch->minZ);
    WorldXZToWavePatchUVTexMtx[0][2] = 0.0f;
    WorldXZToWavePatchUVTexMtx[0][3] = sx * -patch->minX;
    WorldXZToWavePatchUVTexMtx[1][0] = 0.0f;
    WorldXZToWavePatchUVTexMtx[1][1] = 0.0f;
    WorldXZToWavePatchUVTexMtx[1][2] = sz;
    WorldXZToWavePatchUVTexMtx[1][3] = sz * -patch->minZ;
    WorldXZToWavePatchUVTexMtx[2][0] = WorldXZToWavePatchUVTexMtx[2][1] = WorldXZToWavePatchUVTexMtx[2][2] = WorldXZToWavePatchUVTexMtx[2][3] = 0.0f;

    lbl_8039E200[0][0] = 0.5f * CurViewMtx[0][0];
    lbl_8039E200[0][1] = 0.5f * CurViewMtx[0][1] + 0.2f * CurViewMtx[2][0];
    lbl_8039E200[0][2] = 0.5f * CurViewMtx[0][2];
    lbl_8039E200[0][3] = 0.5f + JetSkis[0].position.x / 10000.0f;
    lbl_8039E200[1][0] = 0.5f * CurViewMtx[1][0];
    lbl_8039E200[1][1] = 0.5f * CurViewMtx[1][1] + 0.2f * CurViewMtx[2][2];
    lbl_8039E200[1][2] = 0.5f * CurViewMtx[1][2];
    lbl_8039E200[1][3] = 0.5f + JetSkis[0].position.z / 10000.0f;
    lbl_8039E200[2][0] = lbl_8039E200[2][1] = lbl_8039E200[2][2] = lbl_8039E200[2][3] = 0.0f;

    bounds = &CourseBounds[CourseId];
    sx = 1.0f / (bounds->maxX - bounds->minX);
    WorldToCourseMapTexMtx[0][0] = sx;
    WorldToCourseMapTexMtx[0][1] = 0.0f;
    sz = 1.0f / (bounds->maxZ - bounds->minZ);
    WorldToCourseMapTexMtx[0][2] = 0.0f;
    WorldToCourseMapTexMtx[0][3] = sx * -bounds->minX;
    WorldToCourseMapTexMtx[1][0] = 0.0f;
    WorldToCourseMapTexMtx[1][1] = 0.0f;
    WorldToCourseMapTexMtx[1][2] = sz;
    WorldToCourseMapTexMtx[1][3] = sz * -bounds->minZ;
    WorldToCourseMapTexMtx[2][0] = WorldToCourseMapTexMtx[2][1] = WorldToCourseMapTexMtx[2][2] = WorldToCourseMapTexMtx[2][3] = 0.0f;
}

void SetupWaterHeightmapDraw(void) {
    GXLoadPosMtxImm(CurViewMtx, GX_PNMTX0);
    GXSetCurrentMtx(GX_PNMTX0);
    GXSetNumChans(0);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_POS, GX_TEXMTX0, GX_FALSE, GX_PTIDENTITY);
    GXSetNumTexGens(1);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR_NULL);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetNumTevStages(1);
    GXLoadTexMtxImm(WorldYToHeightRampTexMtx, GX_TEXMTX0, GX_MTX2x4);
    GXLoadTexObj(&HeightRampTexObj, GX_TEXMAP0);
    GXSetZCompLoc(GX_TRUE);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetBlendMode(GX_BM_NONE, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
}

// TODO: the original zero-extends stage into r31 at the start and keeps each stage in r30
void AddWaterClipTevStages(u8 stage, u8 texCoord, u8 texMap) {
    GXTexCoordID coord0 = TexCoordIds[texCoord];
    GXTexCoordID coord1 = TexCoordIds[texCoord + 1];
    GXTexMapID map0 = TexMapIds[texMap];
    GXTexMapID map1 = TexMapIds[texMap + 1];

    GXSetTexCoordGen2(coord0, GX_TG_MTX2x4, GX_TG_POS, GX_TEXMTX6, GX_FALSE, GX_PTIDENTITY);
    GXSetTexCoordGen2(coord1, GX_TG_MTX2x4, GX_TG_POS, GX_TEXMTX7, GX_FALSE, GX_PTIDENTITY);

    GXSetTevOrder(stage, coord0, map0, GX_COLOR_NULL);
    GXSetTevColorIn(stage, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_CPREV);
    GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_TEXA);
    GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG2);
    GXSetTevSwapMode(stage, GX_TEV_SWAP0, GX_TEV_SWAP0);

    stage++;
    GXSetTevOrder(stage, coord1, map1, GX_COLOR_NULL);
    GXSetTevColorIn(stage, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_CPREV);
    GXSetTevAlphaIn(stage, GX_CA_A2, GX_CA_TEXA, GX_CA_APREV, GX_CA_ZERO);
    GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(stage, GX_TEV_COMP_A8_GT, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevSwapMode(stage, GX_TEV_SWAP0, GX_TEV_SWAP0);

    GXLoadTexObj(&HeightRampTexObj, map0);
    GXLoadTexObj(&WaterHeightmapTexObj, map1);
}

void LoadWaterClipTexMtxs(Mtx m) {
    Mtx tmp;

    PSMTXConcat(WorldYToHeightRampTexMtx, m, tmp);
    GXLoadTexMtxImm(tmp, GX_TEXMTX6, GX_MTX2x4);
    PSMTXConcat(WorldXZToWavePatchUVTexMtx, m, tmp);
    GXLoadTexMtxImm(tmp, GX_TEXMTX7, GX_MTX2x4);
}

// TODO: the original loads the first TexCoordIds[texCoord] into r0, then moves it to r3
void AddEnvMapTevStage(u8 stage, u8 texCoord, u8 texMap) {
    GXSetTexCoordGen2(TexCoordIds[texCoord], GX_TG_MTX2x4, GX_TG_NRM, GX_TEXMTX5, GX_FALSE, GX_PTIDENTITY);
    GXSetTevKColorSel(stage, GX_TEV_KCSEL_3_8);
    GXSetTevOrder(stage, TexCoordIds[texCoord], TexMapIds[texMap], GX_COLOR_NULL);
    GXSetTevColorIn(stage, GX_CC_CPREV, GX_CC_TEXC, GX_CC_KONST, GX_CC_ZERO);
    GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_APREV);
    GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevSwapMode(stage, GX_TEV_SWAP0, GX_TEV_SWAP0);
    GXLoadTexObj(&EnvMapTexObj, TexMapIds[texMap]);
}

s32 AddProjectedOverlayStageMaybe_8001f69c(u8 stage, u8 texCoord, u8 texMap) {
    s32 added = FALSE;

    if (CourseId == 2 || (NextGameState == 10 && (CourseId == 8 || CourseId == 3)) ||
        (CourseId == 6 && WeatherIndex == 16) || (CourseId == 3 && WeatherIndex == 19)) {
        GXSetTevOrder(stage, TexCoordIds[texCoord], TexMapIds[texMap], GX_COLOR_NULL);
        GXSetTevColorIn(stage, GX_CC_CPREV, GX_CC_TEXC, GX_CC_HALF, GX_CC_ZERO);
        GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_APREV);
        GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        added = TRUE;
        GXSetTevSwapMode(stage, GX_TEV_SWAP0, GX_TEV_SWAP0);
    } else {
        u8 sky = CurWeatherParams->skyId;

        if (sky != 1 && sky != 3 && sky != 8 && sky != 9) {
            GXSetTevOrder(stage, TexCoordIds[texCoord], TexMapIds[texMap], GX_COLOR_NULL);
            GXSetTevColorIn(stage, GX_CC_ZERO, GX_CC_TEXC, GX_CC_CPREV, GX_CC_ZERO);
            GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_APREV);
            GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            added = TRUE;
            GXSetTevSwapMode(stage, GX_TEV_SWAP0, GX_TEV_SWAP0);
        }
    }
    if (!added) {
        return added;
    }
    GXSetTexCoordGen2(TexCoordIds[texCoord], GX_TG_MTX2x4, GX_TG_POS, GX_TEXMTX5, GX_FALSE, GX_PTIDENTITY);
    GXLoadTexObj(&ProjectedOverlayTexObj, TexMapIds[texMap]);
    return added;
}

void CaptureFramebufferForWaterTransparency(void) {
    if (WaterRefractionEnabled) {
        GXSetTexCopySrc(0, 0, pRenderMode->fbWidth, pRenderMode->efbHeight);
        GXSetTexCopyDst(pRenderMode->fbWidth, pRenderMode->efbHeight, GX_TF_RGB565, GX_FALSE);
        GXCopyTex(XfbToShow == XfbB ? XfbA : XfbB, GX_FALSE);
        GXInitTexObjData(&ScreenCopyTexObj, XfbToShow == XfbB ? XfbA : XfbB);
    }
}

// Fills the EFB to the right of x = 479 with black, past the 480 texels that the reflection texture copies
void ClearEFBRightStripToBlack_OCH(void) {
    GXColor black;

    GXSetScissor(0, 0, pRenderMode->fbWidth, pRenderMode->xfbHeight);
    GXSetViewport(0.0f, 0.0f, pRenderMode->fbWidth, pRenderMode->xfbHeight, 0.0f, 1.0f);
    GXSetProjection(lbl_803462F4, GX_ORTHOGRAPHIC);
    GXLoadPosMtxImm(lbl_802500D0, GX_PNMTX0);
    GXSetCullMode(GX_CULL_NONE);
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    GXSetZCompLoc(GX_TRUE);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_REG, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    black.r = black.g = black.b = 0;
    black.a = 255;
    GXSetChanMatColor(GX_COLOR0A0, black);
    GXSetNumTexGens(0);
    GXSetNumTevStages(1);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR0A0);
    GXSetTevOp(GX_TEVSTAGE0, GX_PASSCLR);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2s16(479, 0);
    GXPosition2s16(479, pRenderMode->xfbHeight);
    GXPosition2s16(pRenderMode->fbWidth, pRenderMode->xfbHeight);
    GXPosition2s16(pRenderMode->fbWidth, 0);
    GXEnd();
    GXSetCullMode(GX_CULL_FRONT);
    GXSetBlendMode(GX_BM_NONE, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
}

// Draws the course mirrored in the plane of the water into WaterReflectionTexBuffer, at half resolution
void DrawWaterReflectionToTexture(void) {
    Camera savedCam;
    Mtx savedView;

    if (WaterReflectionEnabled) {
        if (CourseId == 2) {
            ClearEFBRightStripToBlack_OCH();
        }
        IsDrawingReflection = TRUE;
        GXSetScissor(0, 0, pRenderMode->fbWidth / 2 * 2, pRenderMode->efbHeight / 2 * 2);
        GXSetViewport(0.0f, 0.0f, pRenderMode->fbWidth / 2 * 2, pRenderMode->efbHeight / 2 * 2, 0.0f, 1.0f);
        GXSetProjection(Cameras[PlayerWindowToRender].projMtx, GX_PERSPECTIVE);
        GXSetCullMode(GX_CULL_FRONT);
        GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
        savedCam = Cameras[PlayerWindowToRender];
        PSMTXCopy(Cameras[PlayerWindowToRender].viewMtxMaybe, savedView);
        Cameras[PlayerWindowToRender].camPos.y = CurrentWaterLevel - (Cameras[PlayerWindowToRender].camPos.y - CurrentWaterLevel);
        Cameras[PlayerWindowToRender].camUp.y = -Cameras[PlayerWindowToRender].camUp.y;
        Cameras[PlayerWindowToRender].camForward.y = -Cameras[PlayerWindowToRender].camForward.y;
        Cameras[PlayerWindowToRender].camLookAt.y = CurrentWaterLevel - (Cameras[PlayerWindowToRender].camLookAt.y - CurrentWaterLevel);
        C_MTXLookAt(CurViewMtx, &Cameras[PlayerWindowToRender].camPos, &Cameras[PlayerWindowToRender].camUp, &Cameras[PlayerWindowToRender].camLookAt);
        PSMTXCopy(CurViewMtx, Cameras[PlayerWindowToRender].viewMtxMaybe);
        ResetGXDrawState();
        VisibleCellGrid = VisibleCellGrid_Reflection;
        UpdateCourseCulling_80090044();
        DrawRace_Sky();
        ResetGXDrawState();
        DrawFireworks();
        DrawCourseGeometry();
        ResetGXDrawState();
        DrawCourseObjects();
        DrawAnimalReflections();
        DrawSprites();
        DrawTimeAttackGhost();
        Cameras[PlayerWindowToRender] = savedCam;
        PSMTXCopy(savedView, Cameras[PlayerWindowToRender].viewMtxMaybe);
        ResetGXDrawState();
        GXSetZCompLoc(GX_TRUE);
        GXSetTexCopySrc(0, 0, pRenderMode->fbWidth / 2 * 2, pRenderMode->efbHeight / 2 * 2);
        GXSetTexCopyDst(pRenderMode->fbWidth / 2, pRenderMode->efbHeight / 2, GX_TF_RGB565, GX_TRUE);
        GXCopyTex(WaterReflectionTexBuffer, GX_TRUE);
        IsDrawingReflection = FALSE;
        VisibleCellGrid = VisibleCellGrid_Main;
    }
}

// dst = a + (b - a) * t / 128, for 128x128 IA8 textures
void BlendTexObjData(GXTexObj* a, GXTexObj* b, u8 t, GXTexObj* dst) {
    u32 n;
    u8* pa;
    u8* pb;
    u8* pd;
    u8 invT;

    invT = 128 - t;
    pa = (u8*)((u32)GXGetTexObjData(a) | 0x80000000);
    pb = (u8*)((u32)GXGetTexObjData(b) | 0x80000000);
    pd = (u8*)((u32)GXGetTexObjData(dst) | 0x80000000);
    n = 128 * 128 * 2;

    while (n--) {
        *pd++ = (*pa++ * invT + *pb++ * t) >> 7;
    }
    DCStoreRange((void*)((u32)GXGetTexObjData(dst) | 0x80000000), 128 * 128 * 2);
}

// Saves the colors of the 17x14 patch of the overlay texture that ApplyStrongwaterKeepOverlayTexPatch
// changes, or restores them
// TODO: texObj is never initialized, so the width of the save buffer is garbage (a game bug?)
// TODO: frame-only, the original has texObj at 0xC instead of 0x10
void SaveOrRestoreStrongwaterKeepOverlayTexPatch(s32 restore) {
    u8* save = lbl_803997A0;
    GXTexObj texObj;
    s16 y;
    s16 x;
    s32 bufTilesPerRow;

    bufTilesPerRow = (GXGetTexObjWidth(&texObj) + 3) / 4;
    for (y = 0; y < 14; y++) {
        for (x = 0; x < 17; x++) {
            s16 dx = x + 147;
            s16 dy = y + 120;
            u8* tex = SmthWaveTexObjDataPtr + ((dx >> 2) + (dy >> 2) * SmthWaveTilesPerRow) * 64 + (dy & 3) * 8 + (dx & 3) * 2;
            u8* buf = save + ((x >> 2) + (y >> 2) * bufTilesPerRow) * 64 + (y & 3) * 8 + (x & 3) * 2;

            if (restore) {
                tex[1] = buf[1];
                tex[32] = buf[32];
                tex[33] = buf[33];
            } else {
                buf[1] = tex[1];
                buf[32] = tex[32];
                buf[33] = tex[33];
            }
        }
    }
    DCStoreRangeNoSync(SmthWaveTexObjDataPtr, SmthWaveTexWidth * SmthWaveTexHeight * 4);
}

// Copies the colors of a 17x14 patch from the second texture of lbl_8069117C into the overlay
// texture, after a small ring is broken in Strongwater Keep
// TODO: the original has texObj at 0x8 instead of 0xC, and the registers of the inner loop differ
void ApplyStrongwaterKeepOverlayTexPatch(void) {
    GXTexObj texObj;
    u8* src;
    s32 srcTilesPerRow;
    s32 token;
    s16 y;
    s16 x;

    if (lbl_8069167C) {
        TEXGetGXTexObjFromPalette(lbl_8069117C, &texObj, 1);
        src = (u8*)((u32)GXGetTexObjData(&texObj) | 0x80000000);
        srcTilesPerRow = (GXGetTexObjWidth(&texObj) + 3) / 4;
        do {
            token = GXReadDrawSync();
        } while (token != 0xB003 && token != 0xB000);
        for (y = 0; y < 14; y++) {
            for (x = 0; x < 17; x++) {
                s16 dx = x + 147;
                s16 dy = y + 120;
                u8* d = SmthWaveTexObjDataPtr + ((dx >> 2) + (dy >> 2) * SmthWaveTilesPerRow) * 64 + (dy & 3) * 8 + (dx & 3) * 2;
                u8* s = src + ((x >> 2) + (y >> 2) * srcTilesPerRow) * 64 + (y & 3) * 8 + (x & 3) * 2;

                d[1] = s[1];
                d[32] = s[32];
                d[33] = s[33];
            }
        }
        lbl_8069167C = 0;
        DCStoreRangeNoSync(SmthWaveTexObjDataPtr, SmthWaveTexWidth * SmthWaveTexHeight * 4);
    }
}

// Colors the inner vertices of the patch by their height, from waveColorLow to waveColorHigh, with
// random alpha on the high ones
void WavePatch_ApplyFoamAndSprayColorsMaybe_80023734(WavePatch* patch) {
    WavePatchRowSpan* span;
    Vec* v;
    s32 row;
    s32 col;
    s32 end;
    s32 dr;
    s32 dg;
    s32 db;
    s32 da;
    s32 range;
    s32 c;
    s32 a;
    u8 r;
    u8 g;
    u8 b;
    u8 alpha;

    span = &WavePatchRowSpans[1];
    dg = CurWeatherParams->waveColorHigh.g - CurWeatherParams->waveColorLow.g;
    range = CurWeatherParams->waveColorMaxY - CurWeatherParams->waveColorMinY;
    dr = CurWeatherParams->waveColorHigh.r - CurWeatherParams->waveColorLow.r;
    da = CurWeatherParams->waveColorHigh.a - CurWeatherParams->waveColorLow.a;
    db = CurWeatherParams->waveColorHigh.b - CurWeatherParams->waveColorLow.b;
    for (row = 1; row < patch->gridDim - 1; row++, span++) {
        col = span->start + 1;
        end = col + span->width - 2;
        v = patch->vertsCur + row * patch->gridDim + col;
        for (; col < end; col++, v++) {
            c = dr * (v->y - CurWeatherParams->waveColorMinY) / range;
            c = dr - MAX_ZERO(dr - c);
            c = MAX_ZERO(c);
            r = c + CurWeatherParams->waveColorLow.r;
            c = dg * (v->y - CurWeatherParams->waveColorMinY) / range;
            c = dg - MAX_ZERO(dg - c);
            c = MAX_ZERO(c);
            g = c + CurWeatherParams->waveColorLow.g;
            c = db * (v->y - CurWeatherParams->waveColorMinY) / range;
            c = db - MAX_ZERO(db - c);
            c = MAX_ZERO(c);
            b = c + CurWeatherParams->waveColorLow.b;
            a = da * (v->y - CurWeatherParams->waveColorMinY) / range;
            if (a > 128) {
                a += rand() % 64 - 32;
            }
            c = da - MAX_ZERO(da - a);
            if (c < 0) {
                alpha = 0;
            } else {
                alpha = c + CurWeatherParams->waveColorLow.a;
            }
            ((u32*)patch->colorsCur)[col + row * patch->gridDim] = (r << 24) + (g << 16) + (b << 8) + alpha;
        }
    }
}
