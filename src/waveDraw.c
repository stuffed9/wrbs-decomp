#include <dolphin.h>
#include <charPipeline/texPalette.h>
#include <wr/camera.h>
#include <wr/quickview.h>
#include <wr/weatherparams.h>
#include <wr/waveDraw.h>

// Drawing the water surface: the textures that it samples (heightmap, height ramp, radial gradient,
// the reflection and the copy of the framebuffer for refraction), its TEV setup and texgen matrices,
// and the jetski reflection drawn on it.

#define MAX_ZERO(x) ((x) & ~((x) >> 31))

extern s16 CourseId;
extern s16 WeatherIndex;
extern s16 NumHumanPlayers;
extern s32 NextGameState;
extern Camera Cameras[];
extern WeatherParams* CurWeatherParams;
extern GXRenderModeObj* pRenderMode;
extern void* XfbA;
extern void* XfbB;
extern void* XfbToShow;

extern s8 WaterRefractionEnabled;
extern s16 PlayerWindowToRender;
extern s16 CurrentWaterLevel;
extern Mtx CurViewMtx;
extern Mtx lbl_8039E134; // the view matrix of the reflection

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

// Copies the colors of a 17x14 patch from the second texture of lbl_8069117C into the overlay
// texture, after a small ring is broken in Strongwater Keep
// TODO: the original frame is 8 bytes bigger, and it computes (dy >> 2) in the inner loop and copies the
// GXReadDrawSync token once more
void ApplyStrongwaterKeepOverlayTexPatch(void) {
    GXTexObj texObj;
    u8* src;
    s32 srcTilesPerRow;
    u16 token;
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
            s16 dy = y + 120;

            for (x = 0; x < 17; x++) {
                s16 dx = x + 147;
                u8* s = src + ((x >> 2) + (y >> 2) * srcTilesPerRow) * 64 + (y & 3) * 8 + (x & 3) * 2;
                u8* d = SmthWaveTexObjDataPtr + ((dx >> 2) + (dy >> 2) * SmthWaveTilesPerRow) * 64 + (dy & 3) * 8 + (dx & 3) * 2;

                d[1] = s[1];
                d[32] = s[32];
                d[33] = s[33];
            }
        }
        lbl_8069167C = 0;
        DCStoreRangeNoSync(SmthWaveTexObjDataPtr, SmthWaveTexWidth * SmthWaveTexHeight * 4);
    }
}
