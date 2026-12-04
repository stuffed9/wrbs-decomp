#include <dolphin.h>
#include <charPipeline/texPalette.h>
#include <wr/filecontents.h>
#include <wr/jetski.h>
#include <wr/racecontext.h>
#include <wr/quickview.h>
#include <wr/wrMain.h>
#include <wr/wrhudmap.h>

// HUD minimap: the course map (OHMaps/CrsNN_D.tpl) in the top-left corner, with an arrow for player 1.

extern s32 NextGameState;
extern char EndOfRacePhase; // char: compared with cmpwi everywhere
extern BOOL IsRaceEndLeaderboardCameraActive;
extern GXRenderModeObj* pRenderMode;
extern Mtx44 ScreenOrthoProjMtx; // orthographic projection for the HUD
extern Mtx IdentityMtx;
extern RaceContext RaceContexts[];
extern JetSki JetSkis[];
extern s32 MenuFadeAlpha;
extern s16 CourseId;
extern s16 CourseDifficulty;
extern s16 GameKind_80690fe6;
extern s16 KeepCourseDataLoadedMaybe;
extern FileContents courseEnvFileContents[];
extern DVDFileInfo courseEnvFileInfo[];

// Screen position of the map, by difficulty and course
static f32 MapPosNormal[10][2] = {
    { 12.0f, 52.0f }, { 5.0f, 14.0f },  { 18.0f, 57.0f }, { 14.0f, 47.0f }, { 12.0f, 58.0f },
    { 14.0f, 47.0f }, { 14.0f, 47.0f }, { 17.0f, 61.0f }, { 13.0f, 62.0f }, { 19.0f, 47.0f },
};
static f32 MapPosHard[10][2] = {
    { 12.0f, 52.0f }, { 11.0f, 56.0f }, { 22.0f, 58.0f }, { 14.0f, 47.0f }, { 11.0f, 54.0f },
    { 14.0f, 47.0f }, { 15.0f, 62.0f }, { 17.0f, 61.0f }, { 13.0f, 62.0f }, { 14.0f, 47.0f },
};
static f32 MapPosExpert[10][2] = {
    { 12.0f, 52.0f }, { 7.0f, 58.0f },  { 19.0f, 62.0f }, { 15.0f, 56.0f }, { 11.0f, 56.0f },
    { 14.0f, 47.0f }, { 10.0f, 60.0f }, { 20.0f, 57.0f }, { 19.0f, 62.0f }, { 14.0f, 47.0f },
};
// Course area covered by the map, in world units (x, z)
static f32 CourseMapOrigin[10][2] = {
    { -8011.0f, -8238.0f }, { -10240.0f, -4096.0f }, { -8192.0f, -12288.0f }, { -6144.0f, -6144.0f },
    { -6144.0f, -6144.0f }, { 0.0f, 0.0f },          { -8192.0f, -8192.0f },  { -6144.0f, -8192.0f },
    { -6144.0f, -6144.0f }, { 0.0f, 0.0f },
};
static f32 CourseMapSize[10][2] = {
    { 16384.0f, 16384.0f }, { 18432.0f, 18432.0f }, { 22528.0f, 22528.0f }, { 14336.0f, 14336.0f },
    { 16384.0f, 16384.0f }, { 1.0f, 1.0f },         { 18432.0f, 18432.0f }, { 16384.0f, 16384.0f },
    { 22528.0f, 22528.0f }, { 1.0f, 1.0f },
};
// Map tint by lap
static GXColor LapColors[3] = {
    { 0x4E, 0x5C, 0xFA, 0xFF },
    { 0xFE, 0xD7, 0x3B, 0xFF },
    { 0xCF, 0x00, 0x29, 0xFF },
};

// By course and difficulty
char* HudMapFilepaths[11][3] = {
    { "OHMaps/Crs00_0.tpl", NULL, NULL },
    { "OHMaps/Crs01_0.tpl", "OHMaps/Crs01_1.tpl", "OHMaps/Crs01_2.tpl" },
    { "OHMaps/Crs02_0.tpl", "OHMaps/Crs02_1.tpl", "OHMaps/Crs02_2.tpl" },
    { NULL, NULL, "OHMaps/Crs03_2.tpl" },
    { "OHMaps/Crs04_0.tpl", "OHMaps/Crs04_1.tpl", "OHMaps/Crs04_2.tpl" },
    { NULL, NULL, NULL },
    { NULL, "OHMaps/Crs06_1.tpl", "OHMaps/Crs06_2.tpl" },
    { "OHMaps/Crs07_0.tpl", "OHMaps/Crs07_1.tpl", "OHMaps/Crs07_2.tpl" },
    { "OHMaps/Crs08_0.tpl", "OHMaps/Crs08_1.tpl", "OHMaps/Crs08_2.tpl" },
    { NULL, NULL, NULL },
    { NULL, NULL, NULL },
};

// TPL file with the 15x15 IA4 arrow texture
static u8 MiniMapArrowTexPalette[0x140] ATTRIBUTE_ALIGN(32) = {
#include "assets/MiniMapArrowTexPalette.inc"
};

// Rotates the arrow texture around its center
static Mtx ArrowTexMtx = {
    { 1.0f, 0.0f, 0.0f, 0.0f },
    { 0.0f, 1.0f, 0.0f, 0.0f },
    { 0.0f, 0.0f, 1.0f, 0.0f },
};

static GXColor MapKColor = { 0xF5, 0xF5, 0xFF, 0xFF };
static GXColor ArrowColor = { 0xFF, 0xFF, 0xFF, 0xFF };

static GXTexObj ArrowTexObj;
static GXTexObj HudMapTexObj;

static TEXPalettePtr ArrowTexPalette;
static f32 ArrowTexWidth;
static f32 ArrowTexHeight;
static TEXPalettePtr HudMapTexPalette;
static f32 HudMapTexWidth;
static f32 HudMapTexHeight;
s32 HudMapFallY; // vertical offset of the map, set by wrStatus

// TODO: float registers only (17 lines), in the arrowX/arrowY math: the original schedules
// `HudMapTexHeight / 2.0f` before `(position.z - centerZ) * ratio` and colours the temps another
// way. Same asm with: the `+` operands swapped, `* 0.5f`, any pair of single-use locals (center,
// half size, position, offset, map coordinate) or none, the statements interleaved. Worse: an
// inline helper (same code, frame +0x10), `ratio * offset`, the ratios as locals, x/y reused for
// the arrow, ArrowColor.a set earlier. rewrite_search and a 35-minute permuter run found nothing.
// mwcc_whatif: before scheduling, the original has each `(position - center) * ratio` product before
// the half size (two scheduler ties), then only registers differ (14). Lead, not kept (reads worse):
// the product assigned to arrowX/arrowY first, then `arrowX = x + (HudMapTexWidth / 2.0f + arrowX);`
// gives that order (17 masked wrong lines to 14); dx/dz locals for the products cost frame space.
// Why no single expression gives it: the front end puts the cheaper operand of `+` on the left (the half size
// costs less than the product) and code generation evaluates the left one first; the product comes first only
// when it is computed in an earlier statement that isn't propagated. offsetX/offsetZ locals in place of
// centerX/centerZ keep the frame but are propagated (17). Reversing the one tie left gives 15, not a match.
void DrawMiniMap(void) {
    f32 arrowX;
    f32 arrowY;
    f32 x;
    f32 y;
    f32 sizeX;
    f32 sizeZ;
    f32 originX;
    f32 originZ;
    s16 lap;
    // Two single-use float locals are needed for the stack frame size; which ones is a guess
    f32 centerX;
    f32 centerZ;

    if (NextGameState != 5 || EndOfRacePhase == 3 || HudMapTexPalette == NULL || IsRaceEndLeaderboardCameraActive == TRUE) {
        HudMapFallY = 0;
        return;
    }

    GXSetProjection(ScreenOrthoProjMtx, GX_ORTHOGRAPHIC);
    GXLoadPosMtxImm(IdentityMtx, GX_PNMTX0);
    GXSetViewport(0.0f, 0.0f, pRenderMode->fbWidth, pRenderMode->xfbHeight, 0.0f, 1.0f);
    GXSetScissor(0, 0, pRenderMode->fbWidth, pRenderMode->xfbHeight);
    GXSetCullMode(GX_CULL_NONE);
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);

    if (RaceContexts[0].currentLap <= 0) {
        lap = 0;
    } else if (RaceContexts[0].currentLap >= 3) {
        lap = 2;
    } else {
        lap = RaceContexts[0].currentLap - 1;
    }
    LapColors[lap].a = MenuFadeAlpha;
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanMatColor(GX_COLOR0A0, LapColors[lap]);
    GXSetNumTexGens(1);
    GXSetNumTevStages(1);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXLoadTexObj(&HudMapTexObj, GX_TEXMAP0);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_TEXA, GX_CA_RASA, GX_CA_ZERO);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_KONST, GX_CC_RASC, GX_CC_TEXC, GX_CC_ZERO);
    GXSetTevKColor(GX_KCOLOR3, MapKColor);
    GXSetTevKColorSel(GX_TEVSTAGE0, GX_TEV_KCSEL_K3);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_F32, 0);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);

    switch (CourseDifficulty) {
    case 0:
        x = MapPosNormal[CourseId][0];
        y = MapPosNormal[CourseId][1];
        break;
    case 1:
        x = MapPosHard[CourseId][0];
        y = MapPosHard[CourseId][1];
        break;
    case 2:
        x = MapPosExpert[CourseId][0];
        y = MapPosExpert[CourseId][1];
        break;
    }

    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2f32(x, y + HudMapFallY);
    GXTexCoord2f32(0.0f, 0.0f);
    GXPosition2f32(x, y + HudMapTexHeight + HudMapFallY);
    GXTexCoord2f32(0.0f, 1.0f);
    GXPosition2f32(x + HudMapTexWidth, y + HudMapTexHeight + HudMapFallY);
    GXTexCoord2f32(1.0f, 1.0f);
    GXPosition2f32(x + HudMapTexWidth, y + HudMapFallY);
    GXTexCoord2f32(1.0f, 0.0f);
    GXEnd();

    if (CourseId == 7 && CourseDifficulty == 2) {
        sizeX = 25625.0f;
        sizeZ = 25614.0f;
        originX = -10283.0f;
        originZ = -14337.0f;
    } else {
        sizeX = CourseMapSize[CourseId][0];
        sizeZ = CourseMapSize[CourseId][1];
        originX = CourseMapOrigin[CourseId][0];
        originZ = CourseMapOrigin[CourseId][1];
    }
    centerX = originX + sizeX / 2.0f;
    centerZ = originZ + sizeZ / 2.0f;
    arrowX = x + (HudMapTexWidth / 2.0f + (JetSkis[0].position.x - centerX) * (HudMapTexWidth / sizeX));
    arrowY = y + (HudMapTexHeight / 2.0f + (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / sizeZ));
    ArrowColor.a = MenuFadeAlpha;
    GXSetChanMatColor(GX_COLOR0A0, ArrowColor);
    GXLoadTexObj(&ArrowTexObj, GX_TEXMAP0);
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_TEXMTX0, GX_FALSE, GX_PTIDENTITY);
    ArrowTexMtx[0][0] = -JetSkis[0].headingMtx2d[1][0];
    ArrowTexMtx[0][1] = -JetSkis[0].headingMtx2d[1][1];
    ArrowTexMtx[1][0] = -JetSkis[0].headingMtx2d[0][0];
    ArrowTexMtx[1][1] = -JetSkis[0].headingMtx2d[0][1];
    ArrowTexMtx[0][3] = 0.5f + -0.5f * (ArrowTexMtx[0][0] + ArrowTexMtx[0][1]);
    ArrowTexMtx[1][3] = 0.5f + -0.5f * (ArrowTexMtx[1][0] + ArrowTexMtx[1][1]);
    GXLoadTexMtxImm(ArrowTexMtx, GX_TEXMTX0, GX_MTX2x4);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_F32, 0);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);

    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2f32(arrowX - ArrowTexWidth / 2.0f, HudMapFallY + (arrowY - ArrowTexHeight / 2.0f));
    GXTexCoord2f32(0.0f, 0.0f);
    GXPosition2f32(arrowX - ArrowTexWidth / 2.0f, HudMapFallY + (arrowY + ArrowTexHeight / 2.0f));
    GXTexCoord2f32(0.0f, 1.0f);
    GXPosition2f32(arrowX + ArrowTexWidth / 2.0f, HudMapFallY + (arrowY + ArrowTexHeight / 2.0f));
    GXTexCoord2f32(1.0f, 1.0f);
    GXPosition2f32(arrowX + ArrowTexWidth / 2.0f, HudMapFallY + (arrowY - ArrowTexHeight / 2.0f));
    GXTexCoord2f32(1.0f, 0.0f);
    GXEnd();
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
}

void LoadHudMapTex(void) {
    // No minimap in multiplayer (game kinds 3-5)
    if (KeepCourseDataLoadedMaybe == 1 || (u16)(GameKind_80690fe6 - 3) <= 2) {
        return;
    }
    LoadFileAsync(HudMapFilepaths[CourseId][CourseDifficulty], &courseEnvFileContents[6], &courseEnvFileInfo[6],
                  LoadFileCallback);
}

void InitHudMap(void) {
    TEXDescriptorPtr desc;

    // No minimap in multiplayer (game kinds 3-5)
    if (KeepCourseDataLoadedMaybe == 1 || (u16)(GameKind_80690fe6 - 3) <= 2) {
        return;
    }
    HudMapTexPalette = courseEnvFileContents[6].addr;
    UnpackTexPalette(HudMapTexPalette);
    if (HudMapTexPalette->numDescriptors != 1) {
        OSReport("Can't allocate memory for %d GXTexObj!!!\n", HudMapTexPalette->numDescriptors);
        OSPanic(__FILE__, 281, "Memory allocation failed");
    }
    desc = TEXGet(HudMapTexPalette, 0);
    GXInitTexObj(&HudMapTexObj, desc->textureHeader->data, desc->textureHeader->width, desc->textureHeader->height,
                 desc->textureHeader->format, GX_CLAMP, GX_CLAMP, GX_FALSE);
    GXInitTexObjLOD(&HudMapTexObj, GX_LINEAR, GX_LINEAR, desc->textureHeader->minLOD, desc->textureHeader->maxLOD,
                    desc->textureHeader->LODBias, GX_FALSE, desc->textureHeader->edgeLODEnable, GX_ANISO_1);
    HudMapTexWidth = GXGetTexObjWidth(&HudMapTexObj);
    HudMapTexHeight = GXGetTexObjHeight(&HudMapTexObj);
    if (CourseId == 7 && CourseDifficulty == 2) {
        HudMapTexWidth = HudMapTexHeight = 137.0f;
    }
}

void FreeHudMap(void) {
    if (HudMapTexPalette) {
        OSFree(HudMapTexPalette);
        HudMapTexPalette = NULL;
    }
}

void InitMiniMapArrowTexture(void) {
    ArrowTexPalette = (TEXPalettePtr)MiniMapArrowTexPalette;
    UnpackTexPalette(ArrowTexPalette);
    TEXGetGXTexObjFromPalette(ArrowTexPalette, &ArrowTexObj, 0);
    GXInitTexObjWrapMode(&ArrowTexObj, GX_CLAMP, GX_CLAMP);
    ArrowTexWidth = GXGetTexObjWidth(&ArrowTexObj);
    ArrowTexHeight = GXGetTexObjHeight(&ArrowTexObj);
}
