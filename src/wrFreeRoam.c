#include <dolphin.h>
#include <charPipeline/texPalette.h>
#include <math.h>
#include "placeholder.h"

// Free roam minimap and compass overlay.
// The textures come from the TPL "misc/mapNN.tpl" of the course.

typedef struct FileContents {
    void* addr;
    u32 length;
} FileContents;

typedef struct JetSki {
    u8 unk0[0x44];
    Vec position; // 0x44
    u8 unk50[0x6C - 0x50];
    Vec forward; // 0x6C
    u8 unk78[0x119C - 0x78];
} JetSki;

// Texture indices in the TPL
enum {
    MAP_TEX_ICON,     // the pulsing marker for the jetski
    MAP_TEX_MAP,      // the course map
    MAP_TEX_COMPASS1, // compass strip, repeats horizontally
    MAP_TEX_COMPASS2, // compass strip, repeats horizontally
    MAP_TEX_BAR,      // compass bar
    MAP_TEX_BG,       // background of the map
    MAP_TEX_COUNT
};

// Per course: area of the map in world units
typedef struct FreeRoamMapBounds {
    f32 minX;
    f32 minZ;
    f32 maxX;
    f32 maxZ;
} FreeRoamMapBounds;

extern JetSki JetSkis[];
extern s16 CourseId;
extern u32 ButtonDownBitfield[];
extern GXRenderModeObj* pRenderMode;

// Textures: pulsing icon colors, then the texcoords for the indexed quads
static GXColor lbl_80690C08 = { 0x50, 0x50, 0x50, 0xFF };
static GXColor lbl_80690C0C = { 0xFF, 0xC8, 0x00, 0xFF };
static u8 lbl_80690C10[8] = { 0, 0, 0, 1, 1, 1, 1, 0 };

static char* FreeRoamMapTplArray[9] = {
    "misc/map00.tpl", "misc/map01.tpl", "misc/map02.tpl", "misc/map03.tpl", "misc/map04.tpl",
    "misc/map00.tpl", "misc/map06.tpl", "misc/map07.tpl", "misc/map08.tpl",
};
// TODO: fabricated name, this data follows the path table in .data (the real object boundary is unknown)
static FreeRoamMapBounds FreeRoamMapBoundsArray[9] = {
    { -11823.0f, -9537.0f, 14405.0f, 10129.0f },
    { -9661.0f, -4993.0f, 8009.0f, 18564.0f },
    { -10622.0f, -17215.0f, 10120.0f, 10445.0f },
    { -12819.0f, -5836.0f, 8630.0f, 10252.0f },
    { -8334.0f, -7835.0f, 15232.0f, 9830.0f },
    { 0.0f, 0.0f, 0.0f, 0.0f },
    { -11229.0f, -7946.0f, 12339.0f, 9723.0f },
    { -7992.0f, -11568.0f, 6407.0f, 7623.0f },
    { -10977.0f, -17096.0f, 19896.0f, 24050.0f },
};
// Degrees to subtract from the jetski heading and the map, per course
static f32 FreeRoamMapRotAdjusts[9] = { 0.0f, 90.0f, -90.0f, 180.0f, 0.0f, 0.0f, 0.0f, 90.0f, 90.0f };

static DVDFileInfo FreeRoamMapFileInfo;
static GXTexObj FreeRoamMapTexObjs[MAP_TEX_COUNT];

// Globals are laid out in reverse declaration order.
f32 PulseAnimStep;
f32 lbl_80691C08;     // icon pulse, 0 to 1
GXColor lbl_80691C04; // icon color
f32 FreeRoamMapIconRotDegrees;
f32 lbl_80691BFC; // compass scroll
s32 lbl_80691BF8; // overlay alpha step
s32 lbl_80691BF4; // overlay alpha
TEXPalettePtr FreeRoamMapTEXPalettePtr;
FileContents FreeRoamMapTplFileContents;

void LoadFileAsync(char* filename, FileContents* dest, DVDFileInfo* fileInfo, DVDCallback callback);
void LoadFileCallback(s32 result, DVDFileInfo* fileInfo);
void UnpackTexPalette(TEXPalettePtr pal);

void LoadFreeRoamMapTPL(s32 course) {
    LoadFileAsync(FreeRoamMapTplArray[course], &FreeRoamMapTplFileContents, &FreeRoamMapFileInfo, LoadFileCallback);
}

void InitFreeRoamMap(void) {
    s32 i;

    FreeRoamMapTEXPalettePtr = FreeRoamMapTplFileContents.addr;
    UnpackTexPalette(FreeRoamMapTEXPalettePtr);
    for (i = 0; i < MAP_TEX_COUNT; i++) {
        TEXGetGXTexObjFromPalette(FreeRoamMapTEXPalettePtr, &FreeRoamMapTexObjs[i], i);
        GXInitTexObjLOD(&FreeRoamMapTexObjs[i], GX_NEAR, GX_NEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE,
                        GX_ANISO_1);
    }
    GXInitTexObjWrapMode(&FreeRoamMapTexObjs[MAP_TEX_ICON], GX_CLAMP, GX_CLAMP);
    GXInitTexObjWrapMode(&FreeRoamMapTexObjs[MAP_TEX_COMPASS1], GX_REPEAT, GX_CLAMP);
    GXInitTexObjWrapMode(&FreeRoamMapTexObjs[MAP_TEX_COMPASS2], GX_REPEAT, GX_CLAMP);
    lbl_80691BF8 = 0;
    lbl_80691BF4 = 0;
    lbl_80691C04 = lbl_80690C08;
    lbl_80691C08 = 0.0f;
    PulseAnimStep = 0.0625f;
}

void EndFreeRoamMap(void) {
    if (FreeRoamMapTEXPalettePtr != NULL) {
        TEXReleasePalette(&FreeRoamMapTEXPalettePtr);
        FreeRoamMapTEXPalettePtr = NULL;
    }
}

void UpdateFreeRoamMapIconRotation(void) {
    Vec forward;
    Vec north = { 1.0f, 0.0f, 0.0f }; // direction of "north" on the map
    f32 deg;
    f32 inv;
    s32 dpad;

    PAD_STACK(4);

    // Any d-pad direction toggles the overlay
    dpad = ButtonDownBitfield[0] & 0xF;
    if (dpad != 0 && lbl_80691BF4 == 0) {
        lbl_80691BF8 = 0x20;
    }
    if (dpad != 0 && lbl_80691BF4 == 0xFF) {
        lbl_80691BF8 = -0x20;
    }
    if (lbl_80691BF8 > 0) {
        if (lbl_80691BF4 + lbl_80691BF8 < 0xFF) {
            lbl_80691BF4 += lbl_80691BF8;
        } else {
            lbl_80691BF4 = 0xFF;
        }
    } else if (lbl_80691BF4 + lbl_80691BF8 > 0) {
        lbl_80691BF4 += lbl_80691BF8;
    } else {
        lbl_80691BF4 = 0;
    }

    forward.x = JetSkis[0].forward.x;
    forward.y = 0.0f;
    forward.z = JetSkis[0].forward.z;
    if (forward.x || forward.z) {
        PSVECNormalize(&forward, &forward);
        deg = 57.29578f * acosf(PSVECDotProduct(&forward, &north));
        if (forward.z < 0.0f) {
            deg = 360.0f - deg;
        }
        deg -= FreeRoamMapRotAdjusts[CourseId];
        FreeRoamMapIconRotDegrees = -deg;
        lbl_80691BFC = 0.03125f + deg / 360.0f;
    }

    inv = 1.0f - lbl_80691C08;
    lbl_80691C04.r = lbl_80690C08.r * inv + lbl_80690C0C.r * lbl_80691C08;
    lbl_80691C04.g = lbl_80690C08.g * inv + lbl_80690C0C.g * lbl_80691C08;
    lbl_80691C04.b = lbl_80690C08.b * inv + lbl_80690C0C.b * lbl_80691C08;
    lbl_80691C08 += PulseAnimStep;
    if (lbl_80691C08 >= 1.0f || lbl_80691C08 <= 0.0f) {
        PulseAnimStep = -PulseAnimStep;
    }
}

// TODO: nonmatching. The original has 4 bytes of unknown stack space between `color` and `proj`, and schedules the
// pos.x / pos.y computation differently (the UpdateFreeRoamMapIconRotation and DrawFreeRoamCompass frames also have 4 unknown bytes).
void DrawFreeRoamMapMaybe(s32 y) {
    Mtx posMtx;
    Mtx44 proj;
    GXColor color = { 0xFF, 0xFF, 0xFF, 0xFF };
    Vec pos;
    Mtx rot;
    Mtx trans;
    Mtx tmp;
    GXTexObj* mapTex = &FreeRoamMapTexObjs[MAP_TEX_MAP];
    s16 mapW;
    s16 mapH;
    s16 left;
    s16 right;
    s16 bottom;
    s16 mapX;
    s16 mapY;
    s16 iconX0;
    s16 iconX1;
    s16 iconY0;
    s16 iconY1;

    mapW = GXGetTexObjWidth(mapTex);
    mapH = GXGetTexObjHeight(mapTex);
    left = pRenderMode->fbWidth / 2 - mapW / 2;
    right = pRenderMode->fbWidth / 2 + mapW / 2;
    bottom = mapH + 0x34;

    MTXOrtho(proj, 0.0f, pRenderMode->xfbHeight, 0.0f, pRenderMode->fbWidth, 1.0f, 1000.0f);
    GXSetProjection(proj, GX_ORTHOGRAPHIC);
    GXSetCullMode(GX_CULL_NONE);
    MTXTrans(posMtx, 0.0f, 0.0f, -10.0f);
    GXLoadPosMtxImm(posMtx, GX_PNMTX0);
    GXSetCurrentMtx(GX_PNMTX0);
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
    color.a = lbl_80691BF4;
    GXSetNumChans(1);
    GXSetChanMatColor(GX_COLOR0A0, color);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_REG, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetNumTexGens(1);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    GXSetNumTevStages(1);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevOp(GX_TEVSTAGE0, GX_REPLACE);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
    GXSetVtxDesc(GX_VA_TEX0, GX_INDEX8);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_U8, 0);
    GXSetArray(GX_VA_TEX0, lbl_80690C10, 2);

    // Background
    GXLoadTexObj(&FreeRoamMapTexObjs[MAP_TEX_BG], GX_TEXMAP0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2s16(0x12, y + 0x194);
    GXTexCoord1x8(0);
    GXPosition2s16(0x12, y + 0x1C1);
    GXTexCoord1x8(1);
    GXPosition2s16(0x6D, y + 0x1C1);
    GXTexCoord1x8(2);
    GXPosition2s16(0x6D, y + 0x194);
    GXTexCoord1x8(3);

    // The map
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
    GXLoadTexObj(mapTex, GX_TEXMAP0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2s16(left, y + 0x34);
    GXTexCoord1x8(0);
    GXPosition2s16(left, bottom + y);
    GXTexCoord1x8(1);
    GXPosition2s16(right, bottom + y);
    GXTexCoord1x8(2);
    GXPosition2s16(right, y + 0x34);
    GXTexCoord1x8(3);

    // The icon texture rotates with the jetski
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_TEXMTX0, GX_FALSE, GX_PTIDENTITY);
    MTXTrans(trans, -0.5f, -0.5f, 0.0f);
    MTXRotRad(rot, 'z', 0.017453292f * FreeRoamMapIconRotDegrees);
    PSMTXConcat(rot, trans, tmp);
    MTXTrans(trans, 0.5f, 0.5f, 0.0f);
    PSMTXConcat(trans, tmp, rot);
    GXLoadTexMtxImm(rot, GX_TEXMTX0, GX_MTX2x4);

    // Jetski position on the map, in 0..1
    pos.x = JetSkis[0].position.x;
    pos.y = 0.0f;
    pos.z = JetSkis[0].position.z;
    pos.x = (pos.x - FreeRoamMapBoundsArray[CourseId].minX) /
            (FreeRoamMapBoundsArray[CourseId].maxX - FreeRoamMapBoundsArray[CourseId].minX);
    pos.y = (pos.z - FreeRoamMapBoundsArray[CourseId].minZ) /
            (FreeRoamMapBoundsArray[CourseId].maxZ - FreeRoamMapBoundsArray[CourseId].minZ);
    pos.z = 0.0f;
    MTXTrans(trans, -0.5f, -0.5f, 0.0f);
    MTXRotRad(rot, 'z', 0.017453292f * -FreeRoamMapRotAdjusts[CourseId]);
    PSMTXConcat(rot, trans, tmp);
    MTXTrans(trans, 0.5f, 0.5f, 0.0f);
    PSMTXConcat(trans, tmp, rot);
    PSMTXMultVec(rot, &pos, &pos);

    mapX = 0.5f + pos.x * mapW;
    mapY = 0.5f + pos.y * mapH;
    iconX0 = mapX + left - 0x10;
    iconX1 = mapX + left + 0x10;
    iconY0 = mapY + 0x24;
    iconY1 = mapY + 0x44;
    // Keep the icon inside the map
    if (iconX0 < left) {
        iconX0 = left;
        iconX1 = left + 0x20;
    } else if (iconX1 > right) {
        iconX0 = right - 0x20;
        iconX1 = right;
    }
    if (iconY0 < 0x34) {
        iconY0 = 0x34;
        iconY1 = 0x54;
    } else if (iconY1 > bottom) {
        iconY0 = bottom - 0x20;
        iconY1 = bottom;
    }

    color = lbl_80691C04;
    color.a = lbl_80691BF4;
    GXSetChanMatColor(GX_COLOR0A0, color);
    GXLoadTexObj(&FreeRoamMapTexObjs[MAP_TEX_ICON], GX_TEXMAP0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2s16(iconX0, iconY0 + y);
    GXTexCoord1x8(0);
    GXPosition2s16(iconX0, iconY1 + y);
    GXTexCoord1x8(1);
    GXPosition2s16(iconX1, iconY1 + y);
    GXTexCoord1x8(2);
    GXPosition2s16(iconX1, iconY0 + y);
    GXTexCoord1x8(3);

    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetCullMode(GX_CULL_FRONT);
}

void DrawFreeRoamCompass(s32 y) {
    Mtx texMtx;
    Mtx44 proj;
    Mtx posMtx;
    GXTexObj* barTex;
    s16 barW;
    s16 barH;
    s16 left;
    s16 right;

    PAD_STACK(4);
    MTXOrtho(proj, 0.0f, pRenderMode->xfbHeight, 0.0f, pRenderMode->fbWidth, 1.0f, 1000.0f);
    GXSetProjection(proj, GX_ORTHOGRAPHIC);
    MTXTrans(posMtx, 0.0f, 0.0f, -10.0f);
    GXLoadPosMtxImm(posMtx, GX_PNMTX0);
    GXSetCurrentMtx(GX_PNMTX0);
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetCullMode(GX_CULL_NONE);
    GXSetNumChans(0);
    GXSetNumTexGens(1);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_TEXMTX0, GX_FALSE, GX_PTIDENTITY);
    MTXTrans(texMtx, lbl_80691BFC, 0.0f, 0.0f);
    GXLoadTexMtxImm(texMtx, GX_TEXMTX0, GX_MTX2x4);
    GXSetNumTevStages(1);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR_NULL);
    GXSetTevOp(GX_TEVSTAGE0, GX_REPLACE);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);

    // The scrolling strips, left and right of the center
    GXLoadTexObj(&FreeRoamMapTexObjs[MAP_TEX_COMPASS1], GX_TEXMAP0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2s16(0xF0, y + 0x20);
    GXTexCoord2f32(-0.15625f, 0.0f);
    GXPosition2s16(0xF0, y + 0x40);
    GXTexCoord2f32(-0.15625f, 1.0f);
    GXPosition2s16(0x190, y + 0x40);
    GXTexCoord2f32(0.15625f, 1.0f);
    GXPosition2s16(0x190, y + 0x20);
    GXTexCoord2f32(0.15625f, 0.0f);

    GXLoadTexObj(&FreeRoamMapTexObjs[MAP_TEX_COMPASS2], GX_TEXMAP0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2s16(0x130, y + 0x24);
    GXTexCoord2f32(-0.03125f, 0.0f);
    GXPosition2s16(0x130, y + 0x44);
    GXTexCoord2f32(-0.03125f, 1.0f);
    GXPosition2s16(0x150, y + 0x44);
    GXTexCoord2f32(0.03125f, 1.0f);
    GXPosition2s16(0x150, y + 0x24);
    GXTexCoord2f32(0.03125f, 0.0f);

    // The bar over them, centered
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    barTex = &FreeRoamMapTexObjs[MAP_TEX_BAR];
    GXLoadTexObj(barTex, GX_TEXMAP0);
    barW = GXGetTexObjWidth(barTex);
    barH = GXGetTexObjHeight(barTex);
    left = pRenderMode->fbWidth / 2 - barW / 2;
    right = pRenderMode->fbWidth / 2 + barW / 2;
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2s16(left, y + 0x14);
    GXTexCoord2f32(0.0f, 0.0f);
    GXPosition2s16(left, (s16)(barH + 0x14) + y);
    GXTexCoord2f32(0.0f, 1.0f);
    GXPosition2s16(right, (s16)(barH + 0x14) + y);
    GXTexCoord2f32(1.0f, 1.0f);
    GXPosition2s16(right, y + 0x14);
    GXTexCoord2f32(1.0f, 0.0f);

    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetCullMode(GX_CULL_FRONT);
}
