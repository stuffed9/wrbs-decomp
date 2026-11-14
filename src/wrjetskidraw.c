#include <dolphin.h>
#include <string.h>
#include <libc/math.h>
#include <placeholder.h>
#include <charPipeline/texPalette.h>
#include <wr/animal.h>
#include <wr/camera.h>
#include <wr/camerashot.h>
#include <wr/course.h>
#include <wr/wrCourseCull.h>
#include <wr/filecontents.h>
#include <wr/jetski.h>
#include <wr/quickview.h>
#include <wr/racecontext.h>
#include <wr/rideranim.h>
#include <wr/waveDraw.h>
#include <wr/weatherparams.h>
#include <wr/wrMain.h>
#include <wr/wrViewport.h>
#include <wr/wrjetskidraw.h>

// Draws the jetskis and their riders (and the rider on the dolphin), in every lod, and loads and
// frees their models: the jetski geometry, the rider skins, and the custom colors of jsrtplus.bin.

extern JetSki JetSkis[];
extern GXTexMapID TexMapIds[];
extern GXTexCoordID TexCoordIds[];
extern s32 jsrtplusFileEntryNum;
extern u32 lbl_80691DAC;
extern s32 LoadFileInProgress;
extern u32 AramAllocCursor;
extern u16 RiderDrawnDrawSyncToken;

extern s16 NumHumanPlayers;
extern s16 GameKind_80690fe6;
extern s32 NextGameState;
extern s32 NumCharactersInRace;
extern s16 PlayerWindowToRender;
extern s16 CourseId;
extern s16 WeatherIndex;
extern s32 CurrentMenu;
extern s32 NextMenu;
extern s32 CharacterSelection;
extern s32 CharacterColor;
extern WeatherParams* CurWeatherParams;
extern Camera Cameras[];
extern RaceContext RaceContexts[];
extern CameraShot CurrentShots[];
extern char EndOfRacePhase;
extern s32 ReplayTargetPlayer;
extern s16 RaceControlModeMaybe;
extern Mtx CurViewMtx;
extern Mtx WorldToCourseMapTexMtx;
extern GXColor JetSkiLight0Color[2];
extern GXColor JetSkiAmbientColor;
extern GXColor JetSkiMatColor;

void SkinRiderVertsToViewSpace(s32 playerIdx);
void DrawJetSkiLod3Unlit(void);
void LoadRiderAnimsFromARAM(void);
void DrawJetSkiLod0(void);
void DrawJetSkiCloseCam(void);
void DrawCloseCamRiderTranslucentParts(void);
void DrawJetSkiLod0Night(void);
void DrawJetSkiCloseCamNight(void);
void DrawCloseCamRiderTranslucentPartsNight(void);
void DrawJetSkiLod0Reward(void);
void DrawRiderOnDolphin(void);
void DrawRiderOnDolphinNight(void);
void DrawRiderOnDolphinCloseCam(void);
void DrawRiderOnDolphinCloseCamNight(void);
void DrawJetSkiLod1Or2(void);
void DrawJetSkiCloseCamLod1Or2(void);
void DrawCloseCamRiderTranslucentPartsLod1Or2(void);
void DrawJetSkiLod1Or2Night(void);
void DrawJetSkiCloseCamLod1Or2Night(void);
void InitJetSkiModelsMultiOrReward(void);
void ReadJetSkiSkinARAM(u8* skin, s32 playerIdx);
void initJetDolphin(void);
void UpdateDolphinModeAnim(void);
void UpdateMenuJetSki(void);

#define M_PI 3.14159265358979323846

// The 3x3 matrix type of later SDKs, for GXLoadNrmMtxImm3x3
typedef f32 Mtx33[3][3];

void MTXMul(Mtx a, Mtx33 b, Mtx ab);

// The header of the files that pack several: a count, then the offset of each file. The last one
// ends at the end of the file.
typedef struct FileOffsetTable {
    u32 count;
    u32 offsets[1];
} FileOffsetTable;

// .data

u32 GXPosMtxIds[10] = {
    GX_PNMTX0, GX_PNMTX1, GX_PNMTX2, GX_PNMTX3, GX_PNMTX4, GX_PNMTX5, GX_PNMTX6, GX_PNMTX7, GX_PNMTX8, GX_PNMTX9,
};

Mtx lbl_8033C968 = {
    { 1.0f, 0.0f, 0.0f, 0.0f },
    { 0.0f, 1.0f, 0.0f, 0.0f },
    { 0.0f, 0.0f, 1.0f, 0.0f },
};

// The jetski drawn with the close camera functions in each window, or -1
s32 CloseCamCharPerWindow[4] = { -1, -1, -1, -1 };

// TPL files of the specular textures: for the other parts, and for the body
u8 JetSkiSpecTexPalette[0x1040] ATTRIBUTE_ALIGN(32) = {
#include "assets/JetSkiSpecTexPalette.inc"
};

u8 JetSkiBodySpecTexPalette[0x1040] ATTRIBUTE_ALIGN(32) = {
#include "assets/JetSkiBodySpecTexPalette.inc"
};

Mtx lbl_8033EA40 = {
    { 1.0f, 0.0f, 0.0f, 0.5f },
    { 0.0f, 1.0f, 0.0f, 0.5f },
    { 0.0f, 0.0f, 1.0f, 0.0f },
};

// From view-space normals to the coordinates of the specular textures
Mtx JetSkiSpecTexMtx = {
    { 0.7f, 0.0f, 0.0f, 0.5f },
    { 0.0f, 0.7f, 0.0f, 0.5f },
    { 0.0f, 0.0f, 0.7f, 0.0f },
};

// The texture matrices of the lod 0 objects
Mtx JetSkiPartSpecTexMtxs[5] = {
    { 0 },
    { 0 },
    {
        { 1.0f, 0.0f, 0.0f, 0.0f },
        { 0.0f, 1.0f, 0.0f, 0.0f },
        { 0.0f, 0.0f, 1.0f, 0.0f },
    },
    {
        { 1.0f, 0.0f, 0.0f, 0.0f },
        { 0.0f, 1.0f, 0.0f, 0.0f },
        { 0.0f, 0.0f, 1.0f, 0.0f },
    },
    {
        { 1.0f, 0.0f, 0.0f, 0.0f },
        { 0.0f, 1.0f, 0.0f, 0.0f },
        { 0.0f, 0.0f, 1.0f, 0.0f },
    },
};

void (*JetSkiDrawFuncs[11])(void) = {
    DrawJetSkiLod0,
    DrawJetSkiCloseCam,
    DrawCloseCamRiderTranslucentParts,
    DrawJetSkiLod0Night,
    DrawJetSkiCloseCamNight,
    DrawCloseCamRiderTranslucentPartsNight,
    DrawJetSkiLod0Reward,
    DrawRiderOnDolphin,
    DrawRiderOnDolphinNight,
    DrawRiderOnDolphinCloseCam,
    DrawRiderOnDolphinCloseCamNight,
};

// The same as the first 6 of JetSkiDrawFuncs, for lods 1 and 2.
void (*JetSkiLod1Or2DrawFuncs[6])(void) = {
    DrawJetSkiLod1Or2,
    DrawJetSkiCloseCamLod1Or2,
    DrawCloseCamRiderTranslucentPartsLod1Or2,
    DrawJetSkiLod1Or2Night,
    DrawJetSkiCloseCamLod1Or2Night,
    DrawCloseCamRiderTranslucentPartsLod1Or2,
};

// .bss, in the order of the original's pool

static Mtx* JetSkiPartModelViewMtxsPerWindow[4]; // 0x0
static Mtx33* JetSkiPartNrmMtxsPerWindow[4]; // 0x10
// TODO: 3, for 4 windows: the next object starts at 0x8C
static Mtx33 ViewNrmMtxPerWindow[3]; // 0x20
static GXLightObj JetSkiLightObjs[2]; // 0x8C
static s32 MenuJetSkiAnimIdx[4]; // 0x10C, TODO: the types of these two are a guess
static s32 MenuJetSkiAnimFrame[4]; // 0x11C
static DVDFileInfo Player1JsrtplusFileInfo; // 0x12C
static FileContents Player1JsrtplusVariants[4]; // 0x168
static FileContents JsrtplusFragments[8]; // 0x188
static GXTexObj JetSkiSpecTexObj; // 0x1C8
static GXTexObj JetSkiBodySpecTexObj; // 0x1E8
static Mtx JetSkiPartMapTexMtxs[5]; // 0x208: from the lod 0 objects to the course map texture

Mtx sJetSkiViewPosMtx[8][20]; // 0x2F8
s8 JetSkiLodPerWindow[4][8]; // 0x20F8
AnimalStruct RiderDolphin; // 0x2118: the dolphin that the rider rides in dolphin mode
Vec JetSkiLight0Pos; // 0x2240: in view space
Vec JetSkiLight1Pos; // 0x224C
AramFile JetSkiGeomAramFiles[32]; // 0x2258: 4 per character, one per lod
AramFile JsrtplusAramFiles[8]; // 0x2358
AramFile RiderSkinAramFiles[8]; // 0x2398
FileContents JsrtplusEntryTable[32]; // 0x23D8
FileContents lbl_8065CF68[8]; // 0x24D8
DVDFileInfo lbl_8065CFA8[8]; // 0x2518

// .sdata

// The bone of each lod 0 object, or -1 for the view matrix
s8 JetSkiLod0ObjBoneIdx[5] = { -1, 10, 17, 18, 19 };

// .sbss

s32 DrawJetSkiCharIdx;
u8 DeferCloseCamRiderPerWindow[4];
extern s32 lbl_80691324;
extern FileContents courseEnvFileContents[];
extern AnimalDefinition* AnimalDefinitions;
extern QvStruct* CurJetSkiQv;
extern QvStruct AnimalQvStructArray[];
extern f32 DolphinAnimTime;
extern Mtx44 FullscreenProjMtxMaybe;
extern Mtx Player1JetSkiReflectionPartMtxs[20];
extern f32 CullWallMaxCamYPerCourse[];
extern s16 CurrentWaterLevel;
extern GXRenderModeObj* pRenderMode;
extern s32 (*GetWaveHeightAt)(s32 x, s32 z);
extern u16 lbl_80691DBE;
extern u16 lbl_80691DC0[4];
extern AnimFrame lbl_805B0140;
extern AnimFrame lbl_805B014C;
extern GeomStruct* DrawJetSkiCurGeom;
extern Scene* DrawJetSkiScene;
extern Scene* CurScenePtr;
extern TEXPalettePtr CurTexPalette;

static TEXPalettePtr JetSkiSpecTpl;
static TEXPalettePtr JetSkiBodySpecTpl;
s32 MenuJetSkiReloadDelay;
u8 MenuJetSkiAlpha;

// TODO: fabricated. It puts the globals in their order of first use, until the functions that use
// them first (DrawJetSkis and the others at the start of the file) are written.
static void PoolOrderPlaceholder(void) {
    sJetSkiViewPosMtx[0][0][0][0] = 0.0f;
    JetSkiLodPerWindow[0][0] = 0;
    RiderDolphin.type = 0;
    JetSkiLight0Pos.x = 0.0f;
    JetSkiLight1Pos.x = 0.0f;
    JetSkiGeomAramFiles[0].aramAddr = 0;
    JsrtplusAramFiles[0].aramAddr = 0;
    RiderSkinAramFiles[0].aramAddr = 0;
    JsrtplusEntryTable[0].addr = NULL;
    lbl_8065CF68[0].addr = NULL;
    lbl_8065CFA8[0].length = 0;
}

#include "wrjetskidraw.fn"

// The up vector of player 1's reflection camera, upside down. It comes after the strings of
// wrjetskidraw.fn.
Vec JetSkiReflectionCamUp = { 0.0f, -1.0f, 0.0f };

// Draws the jetskis in the current window: the close camera's jetski last, then the ones in lod 3
// without lighting.
// TODO: 5 wrong lines: the original reloads DrawJetSkiCharIdx for the compare with PlayerWindowToRender
// (as in DrawJetSkisAllWindows) and sign-extends lodEntry at each use (but as an s8 it costs 25 lines).
void DrawJetSkis(void) {
    s16 anyLod3;
    s32 window;
    s16 lod;

    if (NextGameState == 9) {
        return;
    }
    SetupJetSkiLighting();
    anyLod3 = FALSE;
    for (DrawJetSkiCharIdx = 0; DrawJetSkiCharIdx < NumCharactersInRace; DrawJetSkiCharIdx++) {
        if (JetSkiLodPerWindow[PlayerWindowToRender][DrawJetSkiCharIdx] == -1) {
            continue;
        }
        // TODO: the original reloads DrawJetSkiCharIdx for the ReplayTargetPlayer compare
        // (but not for the CurrentShots index); ours reuses the register.
        if (Cameras[PlayerWindowToRender].camProximity == 3 && (NextGameState == 5 || NextGameState == 14) &&
            RaceControlModeMaybe == 3 && DrawJetSkiCharIdx == PlayerWindowToRender && !RaceContexts[PlayerWindowToRender].raceFinished &&
            !RaceContexts[PlayerWindowToRender].retireStatus) {
            CloseCamCharPerWindow[PlayerWindowToRender] = DrawJetSkiCharIdx;
        } else if (EndOfRacePhase != 3 || DrawJetSkiCharIdx != ReplayTargetPlayer ||
                   (CurrentShots[DrawJetSkiCharIdx].cameraType != 9 &&
                    !CurrentShots[DrawJetSkiCharIdx].hideTargetModelMaybe)) {
            lod = JetSkiLodPerWindow[PlayerWindowToRender][DrawJetSkiCharIdx] % 4;
            if (lod == 0) {
                if (GameKind_80690fe6 == 4 && JetSkis[0].dolphinMode == 1) {
                    if (CourseId == 2 || (CourseId == 6 && WeatherIndex == 16) || (CourseId == 3 && WeatherIndex == 19)) {
                        JetSkiDrawFuncs[8]();
                    } else {
                        JetSkiDrawFuncs[7]();
                    }
                } else if (CourseId == 2 || (CourseId == 6 && WeatherIndex == 16) || (CourseId == 3 && WeatherIndex == 19)) {
                    JetSkiDrawFuncs[3]();
                } else if (NextGameState == 10) {
                    // Each jetski of the reward screen is lit for its own position
                    window = PlayerWindowToRender;
                    PlayerWindowToRender = DrawJetSkiCharIdx;
                    SetupJetSkiLighting();
                    PlayerWindowToRender = window;
                    JetSkiDrawFuncs[6]();
                } else {
                    JetSkiDrawFuncs[0]();
                }
            } else if (lod == 1 || lod == 2) {
                if (CourseId == 2 || (CourseId == 6 && WeatherIndex == 16) || (CourseId == 3 && WeatherIndex == 19)) {
                    JetSkiLod1Or2DrawFuncs[3]();
                } else {
                    JetSkiLod1Or2DrawFuncs[0]();
                }
            } else {
                anyLod3 = TRUE;
            }
        }
    }
    if (anyLod3) {
        GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_REG, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_CLAMP, GX_AF_NONE);
        GXSetChanMatColor(GX_COLOR0A0, JetSkiLight0Color[0]);
        for (DrawJetSkiCharIdx = 0; DrawJetSkiCharIdx < NumCharactersInRace; DrawJetSkiCharIdx++) {
            if (JetSkiLodPerWindow[PlayerWindowToRender][DrawJetSkiCharIdx] % 4 == 3) {
                DrawJetSkiLod3Unlit();
            }
        }
        if (CloseCamCharPerWindow[PlayerWindowToRender] != -1) {
            GXSetChanCtrl(GX_COLOR0, GX_TRUE, GX_SRC_REG, GX_SRC_REG, GX_LIGHT6 | GX_LIGHT7, GX_DF_CLAMP, GX_AF_NONE);
        }
    }
    if (CloseCamCharPerWindow[PlayerWindowToRender] != -1) {
        DrawJetSkiCharIdx = CloseCamCharPerWindow[PlayerWindowToRender];
        if (JetSkiLodPerWindow[PlayerWindowToRender][DrawJetSkiCharIdx] % 4 == 0) {
            GXSetDrawSync(0xB004);
            if (GameKind_80690fe6 == 4 && JetSkis[0].dolphinMode == 1) {
                if (CourseId == 2 || (CourseId == 6 && WeatherIndex == 16) || (CourseId == 3 && WeatherIndex == 19)) {
                    JetSkiDrawFuncs[10]();
                } else {
                    JetSkiDrawFuncs[9]();
                }
            } else if (CourseId == 2 || (CourseId == 6 && WeatherIndex == 16) || (CourseId == 3 && WeatherIndex == 19)) {
                JetSkiDrawFuncs[4]();
            } else {
                JetSkiDrawFuncs[1]();
            }
        }
        DisableChanLighting();
    }
}

void DrawCloseCamRiderTranslucentDeferred(void) {
    if (!DeferCloseCamRiderPerWindow[PlayerWindowToRender] || NextGameState == 9 || NextGameState == 10) {
        return;
    }
    SetupJetSkiLighting();
    if (CourseId == 2 || (CourseId == 6 && WeatherIndex == 16) || (CourseId == 3 && WeatherIndex == 19)) {
        JetSkiDrawFuncs[5]();
    } else {
        JetSkiDrawFuncs[2]();
    }
    DisableChanLighting();
}

// TODO: 2 wrong lines: the original reloads DrawJetSkiCharIdx for the compare with
// ReplayTargetPlayer (and indexes CurrentShots with the old value).
void DrawJetSkisAllWindows(s16 start, s16 end) {
    s16 anyLod3;
    s16 lod;

    for (PlayerWindowToRender = start; PlayerWindowToRender < end; PlayerWindowToRender++) {
        SetupWindowViewportAndCamera();
        SetupJetSkiLighting();
        anyLod3 = FALSE;
        for (DrawJetSkiCharIdx = 0; DrawJetSkiCharIdx < NumCharactersInRace; DrawJetSkiCharIdx++) {
            if (JetSkiLodPerWindow[PlayerWindowToRender][DrawJetSkiCharIdx] == -1) {
                continue;
            }
            if (Cameras[PlayerWindowToRender].camProximity == 3 && NextGameState == 5 && RaceControlModeMaybe == 3 &&
                DrawJetSkiCharIdx == PlayerWindowToRender && !RaceContexts[PlayerWindowToRender].raceFinished &&
                !RaceContexts[PlayerWindowToRender].retireStatus) {
                // Drawn last, with the close camera functions
                CloseCamCharPerWindow[PlayerWindowToRender] = DrawJetSkiCharIdx;
            } else if (EndOfRacePhase != 3 || DrawJetSkiCharIdx != ReplayTargetPlayer ||
                       (CurrentShots[DrawJetSkiCharIdx].cameraType != 9 &&
                        !CurrentShots[DrawJetSkiCharIdx].hideTargetModelMaybe)) {
                lod = JetSkiLodPerWindow[PlayerWindowToRender][DrawJetSkiCharIdx] % 4;
                if (lod == 0) {
                    JetSkiDrawFuncs[3]();
                } else if (lod == 1 || lod == 2) {
                    JetSkiLod1Or2DrawFuncs[3]();
                } else {
                    anyLod3 = TRUE;
                }
            }
        }
        if (anyLod3) {
            GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_REG, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_CLAMP, GX_AF_NONE);
            GXSetChanMatColor(GX_COLOR0A0, JetSkiLight0Color[0]);
            for (DrawJetSkiCharIdx = 0; DrawJetSkiCharIdx < NumCharactersInRace; DrawJetSkiCharIdx++) {
                if (JetSkiLodPerWindow[PlayerWindowToRender][DrawJetSkiCharIdx] % 4 == 3) {
                    DrawJetSkiLod3Unlit();
                }
            }
            if (CloseCamCharPerWindow[PlayerWindowToRender] != -1) {
                GXSetChanCtrl(GX_COLOR0, GX_TRUE, GX_SRC_REG, GX_SRC_REG, GX_LIGHT6 | GX_LIGHT7, GX_DF_CLAMP,
                              GX_AF_NONE);
            }
        }
        if (CloseCamCharPerWindow[PlayerWindowToRender] != -1) {
            GXSetChanMatColor(GX_COLOR0A0, JetSkiLight0Color[0]);
            for (DrawJetSkiCharIdx = 0; DrawJetSkiCharIdx < NumCharactersInRace; DrawJetSkiCharIdx++) {
                if (JetSkiLodPerWindow[PlayerWindowToRender][DrawJetSkiCharIdx] % 4 == 3) {
                    DrawJetSkiLod3Unlit();
                }
            }
            DrawJetSkiCharIdx = CloseCamCharPerWindow[PlayerWindowToRender];
            GXSetDrawSync(0xB004);
            if (JetSkiLodPerWindow[PlayerWindowToRender][DrawJetSkiCharIdx] % 4 == 0) {
                JetSkiDrawFuncs[4]();
            } else {
                JetSkiLod1Or2DrawFuncs[4]();
            }
        }
    }
    DisableChanLighting();
}

void DrawCloseCamRiderTranslucentAllWindows(s16 start, s16 end) {
    for (PlayerWindowToRender = start; PlayerWindowToRender < end; PlayerWindowToRender++) {
        if (DeferCloseCamRiderPerWindow[PlayerWindowToRender]) {
            SetupWindowViewportAndCamera();
            SetupJetSkiLighting();
            if (JetSkiLodPerWindow[PlayerWindowToRender][PlayerWindowToRender] % 4 == 0) {
                JetSkiDrawFuncs[5]();
            } else {
                JetSkiLod1Or2DrawFuncs[5]();
            }
        }
    }
    DisableChanLighting();
}

// Two lights far away in the directions of the weather's light positions, and at night the
// ambient color brightened by the overlay texture under the jetski.
void SetupJetSkiLighting(void) {
    GXColor color;
    s16 c;

    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0, GX_TRUE, GX_SRC_REG, GX_SRC_REG, GX_LIGHT6 | GX_LIGHT7, GX_DF_CLAMP, GX_AF_NONE);
    GXSetChanCtrl(GX_ALPHA0, GX_FALSE, GX_SRC_REG, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    JetSkiLight0Pos.x =
        -1048576.0f * (JetSkis[PlayerWindowToRender].position.x - CurWeatherParams->jetSkiLight0Pos.x);
    JetSkiLight0Pos.y =
        -1048576.0f * (100.0f + JetSkis[PlayerWindowToRender].position.y - CurWeatherParams->jetSkiLight0Pos.y);
    JetSkiLight0Pos.z =
        -1048576.0f * (JetSkis[PlayerWindowToRender].position.z - CurWeatherParams->jetSkiLight0Pos.z);
    PSMTXMultVec(CurViewMtx, &JetSkiLight0Pos, &JetSkiLight0Pos);
    JetSkiLight1Pos.x =
        -1048576.0f * (JetSkis[PlayerWindowToRender].position.x - CurWeatherParams->jetSkiLight1Pos.x);
    JetSkiLight1Pos.y =
        -1048576.0f * (100.0f + JetSkis[PlayerWindowToRender].position.y - CurWeatherParams->jetSkiLight1Pos.y);
    JetSkiLight1Pos.z =
        -1048576.0f * (JetSkis[PlayerWindowToRender].position.z - CurWeatherParams->jetSkiLight1Pos.z);
    PSMTXMultVec(CurViewMtx, &JetSkiLight1Pos, &JetSkiLight1Pos);
    GXInitLightPos(&JetSkiLightObjs[0], JetSkiLight0Pos.x, JetSkiLight0Pos.y, JetSkiLight0Pos.z);
    GXInitLightPos(&JetSkiLightObjs[1], JetSkiLight1Pos.x, JetSkiLight1Pos.y, JetSkiLight1Pos.z);
    if (GameKind_80690fe6 != 3 &&
        (CourseId == 2 || (CourseId == 6 && WeatherIndex == 16) || (CourseId == 3 && WeatherIndex == 19))) {
        SampleOverlayTexRGBAt(JetSkis[PlayerWindowToRender].position.x, JetSkis[PlayerWindowToRender].position.z,
                              &color.r);
        c = color.r + JetSkiAmbientColor.r;
        if (c > 255) {
            c = 255;
        }
        color.r = c;
        c = color.g + JetSkiAmbientColor.g;
        if (c > 255) {
            c = 255;
        }
        color.g = c;
        c = color.b + JetSkiAmbientColor.b;
        if (c > 255) {
            c = 255;
        }
        color.b = c;
        GXSetChanAmbColor(GX_COLOR0A0, color);
    } else {
        GXSetChanAmbColor(GX_COLOR0A0, JetSkiAmbientColor);
    }
    JetSkiMatColor.a = 0xFF;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    GXInitLightColor(&JetSkiLightObjs[0], JetSkiLight0Color[0]);
    GXInitLightColor(&JetSkiLightObjs[1], JetSkiLight0Color[1]);
    GXLoadLightObjImm(&JetSkiLightObjs[0], GX_LIGHT6);
    GXLoadLightObjImm(&JetSkiLightObjs[1], GX_LIGHT7);
}

void DisableChanLighting(void) {
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_CLAMP, GX_AF_NONE);
}

// TODO: 1 wrong line. The original starts the submesh offset of the inner loop as a copy of j
// (addi rX, rJ, 0) where we load 0. The permuter matches it by giving j a value before the loop
// (j = GX_PNMTX0, used as an argument); using j for the first loop moves the problem to i, so
// both may have had an earlier use in the original.
void DrawJetSkiLod0Menu(void) {
    s16 i;
    s16 j;
    s16 firstMtx;
    DisplayList* dl;

    CurJetSkiQv = &JetSkis[DrawJetSkiCharIdx].qvStructs[0];
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    firstMtx = DrawJetSkiCharIdx * 20;
    for (i = 0; i < 5; i++) {
        if (JetSkiLod0ObjBoneIdx[i] != -1) {
            GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + JetSkiLod0ObjBoneIdx[i]],
                            GXPosMtxIds[i]);
            GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + JetSkiLod0ObjBoneIdx[i]],
                               GXPosMtxIds[i]);
            MTXMul(JetSkiSpecTexMtx, JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + JetSkiLod0ObjBoneIdx[i]],
                   JetSkiPartSpecTexMtxs[i]);
        } else {
            GXLoadPosMtxImm(CurViewMtx, GX_PNMTX0);
            GXLoadNrmMtxImm3x3(ViewNrmMtxPerWindow[DrawJetSkiCharIdx], GX_PNMTX0);
            MTXMul(JetSkiSpecTexMtx, ViewNrmMtxPerWindow[DrawJetSkiCharIdx], JetSkiPartSpecTexMtxs[i]);
        }
    }
    for (i = 0; i < 5; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        GXLoadTexMtxImm(JetSkiPartSpecTexMtxs[i], GX_TEXMTX6, GX_MTX2x4);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
        if (i == 0) {
            GXSetDrawSync(0xB004);
        }
    }
}

void SkinRiderVertsPlayer0AfterDrawSync(void) {
    u16 token;

    do {
        token = GXReadDrawSync();
    } while (token != RiderDrawnDrawSyncToken && token != 0xB000);
    SkinRiderVertsToViewSpace(0);
    DCStoreRangeNoSync(JetSkis[0].riderVertViewPos, JetSkis[0].numRiderVerts * sizeof(Vec));
    DCStoreRangeNoSync(JetSkis[0].riderVertViewNormal, JetSkis[0].numRiderVerts * sizeof(Vec));
}

// Blends each rider vertex and normal from the view-space matrices of its 1 or 2 bones.
void SkinRiderVertsToViewSpace(s32 playerIdx) {
    u16 i;
    u32 numVerts;
    RiderSkinVert* vert;
    Vec* pos;
    Vec* nrm;
    u16 bone;
    f32 w;
    Vec tmp;

    numVerts = JetSkis[playerIdx].numRiderVerts;
    for (i = 0; i < numVerts; i++) {
        vert = &JetSkis[playerIdx].riderSkinVerts[i];
        pos = &JetSkis[playerIdx].riderVertViewPos[i];
        nrm = &JetSkis[playerIdx].riderVertViewNormal[i];
        bone = vert->boneIdx[0];
        PSMTXMultVec(sJetSkiViewPosMtx[PlayerWindowToRender][bone], &vert->pos[0], pos);
        nrm->x = vert->nrm[0].x * sJetSkiViewPosMtx[PlayerWindowToRender][bone][0][0] +
                 vert->nrm[0].y * sJetSkiViewPosMtx[PlayerWindowToRender][bone][0][1] +
                 vert->nrm[0].z * sJetSkiViewPosMtx[PlayerWindowToRender][bone][0][2];
        nrm->y = vert->nrm[0].x * sJetSkiViewPosMtx[PlayerWindowToRender][bone][1][0] +
                 vert->nrm[0].y * sJetSkiViewPosMtx[PlayerWindowToRender][bone][1][1] +
                 vert->nrm[0].z * sJetSkiViewPosMtx[PlayerWindowToRender][bone][1][2];
        nrm->z = vert->nrm[0].x * sJetSkiViewPosMtx[PlayerWindowToRender][bone][2][0] +
                 vert->nrm[0].y * sJetSkiViewPosMtx[PlayerWindowToRender][bone][2][1] +
                 vert->nrm[0].z * sJetSkiViewPosMtx[PlayerWindowToRender][bone][2][2];
        if (vert->numBones != 1) {
            w = vert->weights[0];
            pos->x *= w;
            pos->y *= w;
            pos->z *= w;
            nrm->x *= w;
            nrm->y *= w;
            nrm->z *= w;
            bone = vert->boneIdx[1];
            PSMTXMultVec(sJetSkiViewPosMtx[PlayerWindowToRender][bone], &vert->pos[1], &tmp);
            w = vert->weights[1];
            pos->x += w * tmp.x;
            pos->y += w * tmp.y;
            pos->z += w * tmp.z;
            tmp.x = vert->nrm[1].x * sJetSkiViewPosMtx[PlayerWindowToRender][bone][0][0] +
                    vert->nrm[1].y * sJetSkiViewPosMtx[PlayerWindowToRender][bone][0][1] +
                    vert->nrm[1].z * sJetSkiViewPosMtx[PlayerWindowToRender][bone][0][2];
            tmp.y = vert->nrm[1].x * sJetSkiViewPosMtx[PlayerWindowToRender][bone][1][0] +
                    vert->nrm[1].y * sJetSkiViewPosMtx[PlayerWindowToRender][bone][1][1] +
                    vert->nrm[1].z * sJetSkiViewPosMtx[PlayerWindowToRender][bone][1][2];
            tmp.z = vert->nrm[1].x * sJetSkiViewPosMtx[PlayerWindowToRender][bone][2][0] +
                    vert->nrm[1].y * sJetSkiViewPosMtx[PlayerWindowToRender][bone][2][1] +
                    vert->nrm[1].z * sJetSkiViewPosMtx[PlayerWindowToRender][bone][2][2];
            nrm->x += w * tmp.x;
            nrm->y += w * tmp.y;
            nrm->z += w * tmp.z;
        }
    }
}

void SkinRiderVertsAllPlayersAfterDrawSync(void) {
    u16 token;

    for (PlayerWindowToRender = 0; PlayerWindowToRender < NumCharactersInRace; PlayerWindowToRender++) {
        if (NextGameState == 10 || JetSkiLodPerWindow[PlayerWindowToRender][PlayerWindowToRender] % 4 == 0) {
            do {
                token = GXReadDrawSync();
            } while (token != (&RiderDrawnDrawSyncToken)[PlayerWindowToRender] && token != 0xB000);
            SkinRiderVertsToViewSpace(PlayerWindowToRender);
            DCStoreRangeNoSync(JetSkis[PlayerWindowToRender].riderVertViewPos,
                               JetSkis[PlayerWindowToRender].numRiderVerts * sizeof(Vec));
            DCStoreRangeNoSync(JetSkis[PlayerWindowToRender].riderVertViewNormal,
                               JetSkis[PlayerWindowToRender].numRiderVerts * sizeof(Vec));
        }
    }
    PlayerWindowToRender = 0;
}

void InitJetSkiSpecTextures(void) {
    JetSkiSpecTpl = (TEXPalettePtr)JetSkiSpecTexPalette;
    UnpackTexPalette(JetSkiSpecTpl);
    TEXGetGXTexObjFromPalette(JetSkiSpecTpl, &JetSkiSpecTexObj, 0);
    GXInitTexObjWrapMode(&JetSkiSpecTexObj, GX_CLAMP, GX_CLAMP);
    JetSkiBodySpecTpl = (TEXPalettePtr)JetSkiBodySpecTexPalette;
    UnpackTexPalette(JetSkiBodySpecTpl);
    TEXGetGXTexObjFromPalette(JetSkiBodySpecTpl, &JetSkiBodySpecTexObj, 0);
    GXInitTexObjWrapMode(&JetSkiBodySpecTexObj, GX_CLAMP, GX_CLAMP);
}

void InitJetSkiMemory(void) {
    u16 i;

    for (i = 0; i < NumHumanPlayers; i++) {
        if (GameKind_80690fe6 == 3) {
            JetSkiPartModelViewMtxsPerWindow[i] = OSAlloc(20 * sizeof(Mtx) * NumHumanPlayers);
            JetSkiPartNrmMtxsPerWindow[i] = OSAlloc(20 * sizeof(Mtx33) * NumHumanPlayers);
        } else {
            JetSkiPartModelViewMtxsPerWindow[i] = OSAlloc(8 * 20 * sizeof(Mtx));
            JetSkiPartNrmMtxsPerWindow[i] = OSAlloc(8 * 20 * sizeof(Mtx33));
        }
        if (JetSkiPartModelViewMtxsPerWindow[i] == NULL || JetSkiPartNrmMtxsPerWindow[i] == NULL) {
            OSPanic(__FILE__, 1546, "InitJetSkiMemory(): Can't allocate sJetSkiViewPosMtx memory");
        }
    }
    for (i = 0; i < NumCharactersInRace; i++) {
        JetSkis[i].poseSlots[0].numBones = JetSkis[i].poseSlots[1].numBones = JetSkis[i].poseSlots[2].numBones = 20;
        // TODO: the size of a Mtx per bone, not a BoneFrame
        JetSkis[i].poseSlots[0].bones = OSAlloc(20 * sizeof(Mtx));
        JetSkis[i].poseSlots[1].bones = OSAlloc(20 * sizeof(Mtx));
        JetSkis[i].poseSlots[2].bones = OSAlloc(20 * sizeof(Mtx));
        if (JetSkis[i].poseSlots[0].bones == NULL || JetSkis[i].poseSlots[1].bones == NULL ||
            JetSkis[i].poseSlots[2].bones == NULL) {
            OSPanic(__FILE__, 1581, "InitJetSkiMemory(): Can't allocate memory for mtx tables");
        }
    }
}

// Chooses the lod of each jetski in the current window (-1 when it is hidden), and computes the
// view matrices of their parts and the reflection matrices of player 1's jetski.
// TODO: 209 wrong lines: the original keeps hidden in a stack slot (its frame is 8 bytes bigger),
// and registers.
void UpdateJetSkiLodsAndViewMatrices(void) {
    s32 i;
    s16 j;
    s8 hidden;
    BOOL outOfView;
    BOOL occluded;
    f32 dist;
    Camera* cam;
    Camera reflCam;
    Mtx reflView;
    Vec eye;
    Vec target;
    Mtx m;
    Mtx t;
    s32 waterY;

    memset(CloseCamCharPerWindow, -1, sizeof(CloseCamCharPerWindow));
    memset(DeferCloseCamRiderPerWindow, 0, sizeof(DeferCloseCamRiderPerWindow));
    if (NumHumanPlayers == 1) {
        for (i = 0; i < NumCharactersInRace; i++) {
            if (i == 0) {
                JetSkiLodPerWindow[PlayerWindowToRender][i] = JetSkis[i].character * 4;
                continue;
            }
            hidden = TRUE;
            outOfView = TRUE;
            dist = Cameras[0].camForward.x * (JetSkis[i].position.x - Cameras[0].camPos.x) +
                   Cameras[0].camForward.y * (JetSkis[i].position.y - Cameras[0].camPos.y) +
                   Cameras[0].camForward.z * (JetSkis[i].position.z - Cameras[0].camPos.z);
            if (!(dist < 0.0f) &&
                (VisibleCellGrid[PlayerWindowToRender][(s32)(32768.0f + (JetSkis[i].position.z - CourseCenterZ)) >> 11] &
                 (1 << ((s32)(32768.0f + (JetSkis[i].position.x - CourseCenterXZ)) >> 11)))) {
                outOfView = FALSE;
            }
            if (!outOfView && !IsLineOccludedByCullWalls(&Cameras[0], JetSkis[i].position.x, JetSkis[i].position.z)) {
                hidden = FALSE;
            }
            if (RaceControlModeMaybe != 3) {
                JetSkiLodPerWindow[PlayerWindowToRender][i] = JetSkis[i].character * 4 + 1;
            } else if (NextGameState == 10) {
                JetSkiLodPerWindow[PlayerWindowToRender][i] = JetSkis[i].character * 4;
            } else if (hidden) {
                JetSkiLodPerWindow[PlayerWindowToRender][i] = -1;
            } else {
                JetSkiLodPerWindow[PlayerWindowToRender][i] = JetSkis[i].character * 4;
                if (dist > 1000.0f) {
                    JetSkiLodPerWindow[PlayerWindowToRender][i] += 3;
                } else if (dist > 250.0f) {
                    JetSkiLodPerWindow[PlayerWindowToRender][i] += 2;
                } else {
                    JetSkiLodPerWindow[PlayerWindowToRender][i] += 1;
                }
            }
        }
    } else if (NumHumanPlayers >= 2) {
        cam = &Cameras[PlayerWindowToRender];
        for (i = 0; i < NumCharactersInRace; i++) {
            if (i == PlayerWindowToRender) {
                JetSkiLodPerWindow[PlayerWindowToRender][i] = NumHumanPlayers <= 2 ? JetSkis[i].character * 4 : JetSkis[i].character * 4 + 1;
                continue;
            }
            hidden = TRUE;
            outOfView = TRUE;
            dist = cam->camForward.x * (JetSkis[i].position.x - cam->camPos.x) +
                   cam->camForward.y * (JetSkis[i].position.y - cam->camPos.y) +
                   cam->camForward.z * (JetSkis[i].position.z - cam->camPos.z);
            if (!(dist < 0.0f) &&
                (VisibleCellGrid[PlayerWindowToRender][(s32)(32768.0f + (JetSkis[i].position.z - CourseCenterZ)) >> 11] &
                 (1 << ((s32)(32768.0f + (JetSkis[i].position.x - CourseCenterXZ)) >> 11)))) {
                outOfView = FALSE;
            }
            if (!outOfView) {
                occluded = FALSE;
                if (12.0f + JetSkis[i].position.y < CullWallMaxCamYPerCourse[CourseId] &&
                    IsLineOccludedByCullWalls(cam, JetSkis[i].position.x, JetSkis[i].position.z)) {
                    occluded = TRUE;
                }
                if (!occluded) {
                    hidden = FALSE;
                }
            }
            if (RaceControlModeMaybe != 3) {
                JetSkiLodPerWindow[PlayerWindowToRender][i] = JetSkis[i].character * 4 + 1;
            } else if (hidden) {
                JetSkiLodPerWindow[PlayerWindowToRender][i] = -1;
            } else {
                JetSkiLodPerWindow[PlayerWindowToRender][i] = JetSkis[i].character * 4;
                if (dist > 1000.0f) {
                    JetSkiLodPerWindow[PlayerWindowToRender][i] += 3;
                } else if (dist > 250.0f) {
                    JetSkiLodPerWindow[PlayerWindowToRender][i] += 2;
                } else {
                    JetSkiLodPerWindow[PlayerWindowToRender][i] += 1;
                }
            }
        }
    }

    // The camera reflected in the water. The matrix is not used.
    reflCam = Cameras[PlayerWindowToRender];
    reflCam.camPos.y = CurrentWaterLevel - (Cameras[PlayerWindowToRender].camPos.y - CurrentWaterLevel);
    reflCam.camUp.y = -Cameras[PlayerWindowToRender].camUp.y;
    reflCam.camForward.y = -Cameras[PlayerWindowToRender].camForward.y;
    reflCam.camLookAt.y = CurrentWaterLevel - (Cameras[PlayerWindowToRender].camLookAt.y - CurrentWaterLevel);
    C_MTXLookAt(reflView, &reflCam.camPos, &reflCam.camUp, &reflCam.camLookAt);

    if (NumHumanPlayers <= 2 || NextGameState == 10) {
        ViewNrmMtxPerWindow[PlayerWindowToRender][0][0] = CurViewMtx[0][0];
        ViewNrmMtxPerWindow[PlayerWindowToRender][0][1] = CurViewMtx[0][1];
        ViewNrmMtxPerWindow[PlayerWindowToRender][0][2] = CurViewMtx[0][2];
        ViewNrmMtxPerWindow[PlayerWindowToRender][1][0] = CurViewMtx[1][0];
        ViewNrmMtxPerWindow[PlayerWindowToRender][1][1] = CurViewMtx[1][1];
        ViewNrmMtxPerWindow[PlayerWindowToRender][1][2] = CurViewMtx[1][2];
        ViewNrmMtxPerWindow[PlayerWindowToRender][2][0] = CurViewMtx[2][0];
        ViewNrmMtxPerWindow[PlayerWindowToRender][2][1] = CurViewMtx[2][1];
        ViewNrmMtxPerWindow[PlayerWindowToRender][2][2] = CurViewMtx[2][2];
    }
    if (NumHumanPlayers == 1) {
        MTXPerspective(FullscreenProjMtxMaybe, Cameras[PlayerWindowToRender].currentFov,
                       (f32)pRenderMode->fbWidth / (f32)pRenderMode->xfbHeight, Cameras[PlayerWindowToRender].nearZ,
                       Cameras[PlayerWindowToRender].farZ);
    }
    for (i = 0; i < NumCharactersInRace; i++) {
        if (JetSkiLodPerWindow[PlayerWindowToRender][i] == -1) {
            continue;
        }
        for (j = 0; j < 20; j++) {
            PSMTXConcat(CurViewMtx, sJetSkiViewPosMtx[i][j], JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][i * 20 + j]);
            JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][i * 20 + j][0][0] =
                JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][i * 20 + j][0][0];
            JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][i * 20 + j][0][1] =
                JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][i * 20 + j][0][1];
            JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][i * 20 + j][0][2] =
                JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][i * 20 + j][0][2];
            JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][i * 20 + j][1][0] =
                JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][i * 20 + j][1][0];
            JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][i * 20 + j][1][1] =
                JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][i * 20 + j][1][1];
            JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][i * 20 + j][1][2] =
                JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][i * 20 + j][1][2];
            JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][i * 20 + j][2][0] =
                JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][i * 20 + j][2][0];
            JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][i * 20 + j][2][1] =
                JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][i * 20 + j][2][1];
            JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][i * 20 + j][2][2] =
                JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][i * 20 + j][2][2];
        }
    }
    if (JetSkis[0].dolphinMode) {
        UpdateDolphinModeAnim();
    }
    // Player 1's jetski reflected in the water under it
    if (NumHumanPlayers == 1 && PlayerWindowToRender == 0) {
        waterY = CurrentWaterLevel + GetWaveHeightAt(JetSkis[0].position.x, JetSkis[0].position.z);
        eye.x = Cameras[0].camPos.x;
        eye.y = -(Cameras[0].camPos.y - waterY);
        eye.z = Cameras[0].camPos.z;
        target.x = eye.x + Cameras[0].camForward.x;
        target.y = eye.y - Cameras[0].camForward.y;
        target.z = eye.z + Cameras[0].camForward.z;
        C_MTXLookAt(m, &eye, &JetSkiReflectionCamUp, &target);
        MTXTrans(t, 0.0f, -(f32)waterY, 0.0f);
        PSMTXConcat(m, t, m);
        for (i = 0; i < 20; i++) {
            PSMTXConcat(m, sJetSkiViewPosMtx[0][i], Player1JetSkiReflectionPartMtxs[i]);
        }
    }
}

// Copies a part of the jetski model file to ARAM: its header is a count, then the file offset of
// each of its 48 entries. Part 0 is the jetski geometry (4 lods per character), 1 and 2 the
// jsrtplus colors, 3 the rider skins.
// TODO: 94 wrong lines. The original doesn't strength-reduce JsrtplusAramFiles[i - 32] and
// RiderSkinAramFiles[i - 40]: writing them [(s32)(i - 32)] leaves 6 lines, as if the index were
// signed, but i is unsigned (cmplwi).
void CopyJsrgeousToARAM(FileContents* file, s32 part) {
    u32 i;
    u32 start;
    u32 end;
    u32 size;

    if (part < 0 || part > 3) {
        return;
    }
    if (part == 0) {
        DCStoreRange(file->addr, file->length);
        for (i = 0; i < 32; i++) {
            start = *(u32*)((u8*)file->addr + i * 4 + 4);
            size = OSRoundUp32B(*(u32*)((u8*)file->addr + (i + 1) * 4 + 4) - start);
            JetSkiGeomAramFiles[i].length = size;
            JetSkiGeomAramFiles[i].aramAddr = AramAllocCursor;
            ARStartDMAWrite((u32)file->addr + start, AramAllocCursor, size);
            while (ARGetDMAStatus()) {
            }
            AramAllocCursor += size;
        }
    } else if (part == 1) {
        for (i = 32; i < 36; i++) {
            start = *(u32*)((u8*)file->addr + i * 4 + 4);
            size = OSRoundUp32B(*(u32*)((u8*)file->addr + (i + 1) * 4 + 4) - start);
            JsrtplusAramFiles[i - 32].length = size;
            JsrtplusAramFiles[i - 32].aramAddr = AramAllocCursor;
            ARStartDMAWrite((u32)file->addr + start, AramAllocCursor, size);
            while (ARGetDMAStatus()) {
            }
            AramAllocCursor += size;
        }
    } else if (part == 2) {
        for (i = 36; i < 40; i++) {
            start = *(u32*)((u8*)file->addr + i * 4 + 4);
            size = OSRoundUp32B(*(u32*)((u8*)file->addr + (i + 1) * 4 + 4) - start);
            JsrtplusAramFiles[i - 32].length = size;
            JsrtplusAramFiles[i - 32].aramAddr = AramAllocCursor;
            ARStartDMAWrite((u32)file->addr + start, AramAllocCursor, size);
            while (ARGetDMAStatus()) {
            }
            AramAllocCursor += size;
        }
    } else {
        for (i = 40; i < 48; i++) {
            start = *(u32*)((u8*)file->addr + i * 4 + 4);
            end = *(u32*)((u8*)file->addr + (i + 1) * 4 + 4);
            if (i == 47) {
                end = file->length;
            }
            size = OSRoundUp32B(end - start);
            RiderSkinAramFiles[i - 40].length = size;
            RiderSkinAramFiles[i - 40].aramAddr = AramAllocCursor;
            ARStartDMAWrite((u32)file->addr + start, AramAllocCursor, size);
            while (ARGetDMAStatus()) {
            }
            AramAllocCursor += size;
        }
    }
}

// The header of jsrtplus.bin: a count, then the file offset of each of its 32 entries
// (8 characters, 4 colors each). The last one ends at the end of the file.
// TODO: 22 wrong lines. The original recomputes the load offsets from i in each iteration (we
// step a pointer), and compares i == 31 signed (cmpwi), as if i were copied to an int first.
void ParseJsrtplusHeader(FileContents* file) {
    u32 start;
    u16 i;
    u32 end;

    for (i = 0; i < 32; i++) {
        start = ((u32*)file->addr)[i + 1];
        if (i == 31) {
            end = lbl_80691DAC;
        } else {
            end = ((u32*)file->addr)[i + 1 + 1];
        }
        JsrtplusEntryTable[i].length = OSRoundUp32B(end - start);
        JsrtplusEntryTable[i].addr = (void*)start;
    }
}

void InitJetSkiModels(void) {
    if (NumHumanPlayers > 1 || NextGameState == 10) {
        InitJetSkiModelsMultiOrReward();
    } else {
        initJetDolphin();
    }
}

// Loads the jetski models in single player: lod 0 and 1 for player 1 (not lod 2), lods 1 to 3 for
// the others.
void initJetDolphin(void) {
    s16 i;
    s16 lod;
    s16 firstLod;
    s16 idx;

    for (i = 0; i < NumCharactersInRace; i++) {
        memset(JetSkis[i].qvStructs, 0, 3 * sizeof(QvStruct));
        JetSkis[i].riderSkinVerts = NULL;
        JetSkis[i].riderVertViewNormal = NULL;
        JetSkis[i].riderVertViewPos = NULL;
        JetSkis[i].numRiderVerts = 0;
    }
    QvLoadMode = QV_MODE_JETSKI;
    for (i = 0; i < NumCharactersInRace; i++) {
        firstLod = i == 0 ? 0 : 1;
        idx = JetSkis[i].character * 4;
        idx = i == 0 ? idx : idx + 1;
        for (lod = firstLod; lod < 4; lod++, idx++) {
            if (i == 0 && lod == 2) {
                continue;
            }
            // lod 3 and the night races
            lbl_80691324 = (lod == 3 || (CourseId == 2 || (CourseId == 6 && WeatherIndex == 16) ||
                                         (CourseId == 3 && WeatherIndex == 19)))
                               ? 1
                               : 0;
            CurJetSkiQv = &JetSkis[i].qvStructs[lod];
            if (lod == firstLod) {
                if (NextGameState == 2) {
                    CurJetSkiQv->texPalette = lbl_8065CF68[i].addr;
                } else {
                    CurJetSkiQv->texPalette =
                        CopyARAMToSRAM(JsrtplusAramFiles[idx / 4].aramAddr, JsrtplusAramFiles[idx / 4].length);
                }
                UnpackTexPalette(CurJetSkiQv->texPalette);
            } else {
                CurJetSkiQv->texPalette = JetSkis[i].qvStructs[firstLod].texPalette;
            }
            CurJetSkiQv->sceneSizeBytes = JetSkiGeomAramFiles[idx].length;
            CurJetSkiQv->scenePtr = CopyARAMToSRAM(JetSkiGeomAramFiles[idx].aramAddr, CurJetSkiQv->sceneSizeBytes);
            if (QvInitDynamicNODVDLOAD(CurJetSkiQv) != 0) {
                OSReport("QvInitDynamicNODVDLOAD failed for jetski geom lod0/lod1: %d\n", idx);
                OSPanic(__FILE__, 1942, "QvInitDynamicNODVDLOAD failed for jetski geom");
            }
            if (i == 0 && lod == firstLod) {
                ReadJetSkiSkinARAM(
                    CopyARAMToSRAM(RiderSkinAramFiles[idx / 4].aramAddr, RiderSkinAramFiles[idx / 4].length), i);
            }
        }
    }
    QvLoadMode = 0;
    if (GameKind_80690fe6 == 4 && JetSkis[0].dolphinMode == 1) {
        InitRiderDolphin();
    }
}

void InitJetSkiModelsMultiOrReward(void) {
    s16 i;
    s16 lod;
    s16 firstLod;
    s16 idx;

    for (i = 0; i < NumCharactersInRace; i++) {
        memset(JetSkis[i].qvStructs, 0, 3 * sizeof(QvStruct));
        JetSkis[i].riderSkinVerts = NULL;
        JetSkis[i].riderVertViewNormal = NULL;
        JetSkis[i].riderVertViewPos = NULL;
        JetSkis[i].numRiderVerts = 0;
    }
    lbl_80691324 = 1;
    QvLoadMode = QV_MODE_JETSKI;
    firstLod = (NumHumanPlayers == 2 || NextGameState == 10) ? 0 : 1;
    for (i = 0; i < NumCharactersInRace; i++) {
        idx = firstLod + JetSkis[i].character * 4;
        for (lod = firstLod; lod < 4; lod++, idx++) {
            CurJetSkiQv = &JetSkis[i].qvStructs[lod];
            if (lod == firstLod) {
                if (NextGameState == 10) {
                    CurJetSkiQv->texPalette =
                        CopyARAMToSRAM(JsrtplusAramFiles[idx / 4].aramAddr, JsrtplusAramFiles[idx / 4].length);
                } else {
                    CurJetSkiQv->texPalette = courseEnvFileContents[i + 2].addr;
                }
                UnpackTexPalette(CurJetSkiQv->texPalette);
            } else {
                CurJetSkiQv->texPalette = JetSkis[i].qvStructs[firstLod].texPalette;
            }
            CurJetSkiQv->sceneSizeBytes = JetSkiGeomAramFiles[idx].length;
            CurJetSkiQv->scenePtr = CopyARAMToSRAM(JetSkiGeomAramFiles[idx].aramAddr, CurJetSkiQv->sceneSizeBytes);
            if (QvInitDynamicNODVDLOAD(CurJetSkiQv) != 0) {
                OSReport("QvInitDynamicNODVDLOAD failed for jetski geom lod0: %d\n", idx);
                OSPanic(__FILE__, 2045, "QvInitDynamicNODVDLOAD failed for jetski geom");
            }
            if (lod == 0) {
                ReadJetSkiSkinARAM(
                    CopyARAMToSRAM(RiderSkinAramFiles[idx / 4].aramAddr, RiderSkinAramFiles[idx / 4].length), i);
            }
        }
    }
    QvLoadMode = 0;
}

// Turns the offsets in the rider skin file into pointers, and checks it against the rider geometry.
// TODO: registers only: the original keeps skin in r31 and playerIdx * sizeof(JetSki) in r29 (we
// swap them), and rotates i, offset and vert in the loop.
void ReadJetSkiSkinARAM(u8* skin, s32 playerIdx) {
    Scene* scene;
    GeomStruct* geom;
    s32 numVerts;
    RiderSkinVert* vert;
    s32 i;
    s32 offset;
    PAD_STACK(0x50);

    scene = JetSkis[playerIdx].qvStructs[0].scenePtr;
    if (scene == NULL) {
        OSPanic(__FILE__, 2078, "ReadJetSkiSkinARAM(): Scene pointer is NULL!!!");
    }
    geom = (GeomStruct*)scene->objectPtrArray[0];
    if (geom == NULL) {
        OSPanic(__FILE__, 2083, "ReadJetSkiSkinARAM(): Object pointer is null!!!");
    }
    numVerts = geom->numVerts;
    if (numVerts <= 0) {
        OSPanic(__FILE__, 2088, "ReadJetSkiSkinARAM(): Vertex number is wrong!!");
    }
    JetSkis[playerIdx].riderVertViewPos = geom->verts.f32;
    JetSkis[playerIdx].riderVertViewNormal = geom->nrm.data;
    JetSkis[playerIdx].numRiderVerts = geom->numVerts;
    if (numVerts != JetSkis[playerIdx].numRiderVerts) {
        OSReport("ReadJetSkiSkinARAM: Number of vertices in skin does not match with geometry!!!");
        OSPanic(__FILE__, 2108, "ReadJetSkiSkinARAM: Number of vertices in skin does not match with geometry!!!");
    }
    JetSkis[playerIdx].riderSkinVerts = (RiderSkinVert*)(skin + 4);
    offset = JetSkis[playerIdx].numRiderVerts * sizeof(RiderSkinVert);
    for (i = 0; i < JetSkis[playerIdx].numRiderVerts; i++) {
        vert = (RiderSkinVert*)(skin + 4 + i * sizeof(RiderSkinVert));
        vert->pos = (Vec*)(skin + 4 + offset);
        offset += vert->numBones * sizeof(Vec);
        vert->nrm = (Vec*)(skin + 4 + offset);
        offset += vert->numBones * sizeof(Vec);
        vert->boneIdx = (u16*)(skin + 4 + offset);
        offset += vert->numBones * sizeof(u16);
        if (vert->numBones == 1) {
            vert->weights = NULL;
            offset += 2;
        } else {
            offset += vert->numBones % 2 != 0 ? 2 : 0;
            vert->weights = (f32*)(skin + 4 + offset);
            offset += vert->numBones * sizeof(f32);
        }
    }
}

void FreeJetSkiMemory(void) {
    u16 i;
    u16 j;

    for (i = 0; i < NumHumanPlayers; i++) {
        if (JetSkiPartModelViewMtxsPerWindow[i] != NULL) {
            OSFree(JetSkiPartModelViewMtxsPerWindow[i]);
            JetSkiPartModelViewMtxsPerWindow[i] = NULL;
        }
        if (JetSkiPartNrmMtxsPerWindow[i] != NULL) {
            OSFree(JetSkiPartNrmMtxsPerWindow[i]);
            JetSkiPartNrmMtxsPerWindow[i] = NULL;
        }
    }
    for (i = 0; i < 8; i++) {
        for (j = 0; j < 3; j++) {
            if (JetSkis[i].poseSlots[j].bones != NULL) {
                OSFree(JetSkis[i].poseSlots[j].bones);
                JetSkis[i].poseSlots[j].bones = NULL;
            }
        }
    }
    for (i = 0; i < 8; i++) {
        // The lods can share a palette
        if (JetSkis[i].qvStructs[0].texPalette != NULL) {
            OSFree(JetSkis[i].qvStructs[0].texPalette);
            JetSkis[i].qvStructs[0].texPalette = JetSkis[i].qvStructs[1].texPalette =
                JetSkis[i].qvStructs[2].texPalette = JetSkis[i].qvStructs[3].texPalette = NULL;
        }
        if (JetSkis[i].qvStructs[1].texPalette != NULL) {
            OSFree(JetSkis[i].qvStructs[1].texPalette);
            JetSkis[i].qvStructs[1].texPalette = JetSkis[i].qvStructs[2].texPalette =
                JetSkis[i].qvStructs[3].texPalette = NULL;
        }
        if (JetSkis[i].qvStructs[2].texPalette != NULL) {
            OSFree(JetSkis[i].qvStructs[2].texPalette);
            JetSkis[i].qvStructs[2].texPalette = JetSkis[i].qvStructs[3].texPalette = NULL;
        }
        if (JetSkis[i].qvStructs[3].texPalette != NULL) {
            OSFree(JetSkis[i].qvStructs[3].texPalette);
            JetSkis[i].qvStructs[3].texPalette = NULL;
        }
        FreeQvStruct(&JetSkis[i].qvStructs[0]);
        FreeQvStruct(&JetSkis[i].qvStructs[1]);
        FreeQvStruct(&JetSkis[i].qvStructs[2]);
        FreeQvStruct(&JetSkis[i].qvStructs[3]);
        if (JetSkis[i].riderSkinVerts != NULL) {
            OSFree((u8*)JetSkis[i].riderSkinVerts - 4);
            JetSkis[i].riderSkinVerts = NULL;
        }
    }
    for (i = 0; i < 8; i++) {
        for (j = 0; j < 26; j++) {
            if (RiderAnimSets[i][j] != NULL) {
                OSFree((u8*)RiderAnimSets[i][j] - 8);
            }
            RiderAnimSets[i][j] = NULL;
        }
    }
    if (JetSkis[0].dolphinMode == 1) {
        if (RiderDolphin.mtxs[0] != NULL) {
            OSFree(RiderDolphin.mtxs[0]);
        }
        RiderDolphin.mtxs[0] = NULL;
    }
}

void AddJetSkiSpecularStageBodyOther(s32 stage, s32 texCoord, s32 texMap) {
    GXLoadTexObj(&JetSkiSpecTexObj, TexMapIds[texMap]);
    GXSetTexCoordGen2(TexCoordIds[texCoord], GX_TG_MTX2x4, GX_TG_NRM, GX_TEXMTX6, GX_FALSE, GX_PTIDENTITY);
    GXSetTevOrder(stage, TexCoordIds[texCoord], TexMapIds[texMap], GX_COLOR_NULL);
    GXSetTevColorIn(stage, GX_CC_ZERO, GX_CC_ONE, GX_CC_CPREV, GX_CC_TEXA);
    GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_APREV);
    GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevSwapMode(stage, GX_TEV_SWAP0, GX_TEV_SWAP0);
}

void AddJetSkiSpecularStageBody(s32 stage, s32 texCoord, s32 texMap) {
    GXLoadTexObj(&JetSkiBodySpecTexObj, TexMapIds[texMap]);
    GXSetTexCoordGen2(TexCoordIds[texCoord], GX_TG_MTX2x4, GX_TG_NRM, GX_TEXMTX6, GX_FALSE, GX_PTIDENTITY);
    GXSetTevOrder(stage, TexCoordIds[texCoord], TexMapIds[texMap], GX_COLOR_NULL);
    GXSetTevColorIn(stage, GX_CC_ZERO, GX_CC_ONE, GX_CC_CPREV, GX_CC_TEXA);
    GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_APREV);
    GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevSwapMode(stage, GX_TEV_SWAP0, GX_TEV_SWAP0);
}

// C_MTXConcat with a 3x3 b: rotates the 3x3 part of a by b, and keeps the translation of a.
void MTXMul(Mtx a, Mtx33 b, Mtx ab) {
    Mtx mTmp;
    MtxPtr m;

    if (ab == a || ab == (MtxPtr)b) {
        m = mTmp;
    } else {
        m = ab;
    }

    m[0][0] = a[0][0] * b[0][0] + a[0][1] * b[1][0] + a[0][2] * b[2][0];
    m[0][1] = a[0][0] * b[0][1] + a[0][1] * b[1][1] + a[0][2] * b[2][1];
    m[0][2] = a[0][0] * b[0][2] + a[0][1] * b[1][2] + a[0][2] * b[2][2];
    m[0][3] = a[0][3];

    m[1][0] = a[1][0] * b[0][0] + a[1][1] * b[1][0] + a[1][2] * b[2][0];
    m[1][1] = a[1][0] * b[0][1] + a[1][1] * b[1][1] + a[1][2] * b[2][1];
    m[1][2] = a[1][0] * b[0][2] + a[1][1] * b[1][2] + a[1][2] * b[2][2];
    m[1][3] = a[1][3];

    m[2][0] = a[2][0] * b[0][0] + a[2][1] * b[1][0] + a[2][2] * b[2][0];
    m[2][1] = a[2][0] * b[0][1] + a[2][1] * b[1][1] + a[2][2] * b[2][1];
    m[2][2] = a[2][0] * b[0][2] + a[2][1] * b[1][2] + a[2][2] * b[2][2];
    m[2][3] = a[2][3];

    if (m == mTmp) {
        PSMTXCopy(m, ab);
    }
}

void LoadMenuJetSkiIfNeeded(void) {
    MenuJetSkiAlpha = 0xFF;
    MenuJetSkiReloadDelay = 0;
    if (NextMenu == 1 && (CurrentMenu == 0 || CurrentMenu == 4 || CurrentMenu == 14 || CurrentMenu == 15)) {
        CharacterSelection = JetSkis[0].character;
        CharacterColor = JetSkis[0].customColorIdx;
        LoadMenuJetSkiModel();
        MenuJetSkiAnimFrame[0] = 0;
        MenuJetSkiAnimIdx[0] = 0;
        InitMenuJetSki();
    }
}

void FreeCharacterSelectRiderDataMaybe(void) {
    if (CurrentMenu == 2 && NextMenu == 1) {
        CopyToARAMSync(Player1JsrtplusVariants[JetSkis[0].customColorIdx].addr, &JsrtplusAramFiles[JetSkis[0].character]);
        FreeJsrtplusFileContents();
    } else if (NextMenu != 2) {
        if (Player1JsrtplusVariants[JetSkis[0].customColorIdx].addr != NULL) {
            CopyToARAMSync(Player1JsrtplusVariants[JetSkis[0].customColorIdx].addr, &JsrtplusAramFiles[JetSkis[0].character]);
        }
        FreePlayer1RiderModel();
        FreeMenuJetSki();
        FreeJsrtplusFileContents();
    }
}

// The menu jetski (character select): two light positions per character, in the world
Vec MenuJetSkiLightPos[8][2] = {
    { { -100.0f, 120.0f, 10.0f }, { 170.0f, 20.0f, 30.0f } },
    { { -630.0f, 230.0f, 30.0f }, { 2260.0f, -840.0f, 850.0f } },
    { { -560.0f, 270.0f, -90.0f }, { 210.0f, 40.0f, 400.0f } },
    { { -350.0f, 250.0f, 50.0f }, { 2620.0f, -650.0f, 2040.0f } },
    { { -710.0f, 180.0f, 180.0f }, { 360.0f, 0.0f, 90.0f } },
    { { -240.0f, 230.0f, 40.0f }, { 410.0f, -150.0f, 60.0f } },
    { { -430.0f, 180.0f, -180.0f }, { 310.0f, 40.0f, 90.0f } },
    { { -180.0f, 150.0f, 30.0f }, { 280.0f, -90.0f, 100.0f } },
};

// Per character: the colors of the two lights, the ambient color and the material color
GXColor MenuJetSkiColors[8][4] = {
    { { 0xFF, 0xFF, 0xFF, 0xFF }, { 0x6E, 0xB4, 0xD2, 0xFF }, { 0x7D, 0x78, 0x78, 0xFF }, { 0xFF, 0xFF, 0xFF, 0xFF } },
    { { 0xFF, 0xFF, 0xFF, 0xFF }, { 0x64, 0x8C, 0xA0, 0xFF }, { 0x5A, 0x5A, 0x5A, 0xFF }, { 0xFF, 0xFF, 0xFF, 0xFF } },
    { { 0xD7, 0xC8, 0xC8, 0xFF }, { 0x32, 0x46, 0x50, 0xFF }, { 0x73, 0x6E, 0x6E, 0xFF }, { 0xFF, 0xFF, 0xFF, 0xFF } },
    { { 0xFF, 0xFF, 0xFF, 0xFF }, { 0x4B, 0x6E, 0x78, 0xFF }, { 0x73, 0x73, 0x73, 0xFF }, { 0xFF, 0xFF, 0xFF, 0xFF } },
    { { 0xFF, 0xFF, 0xFF, 0xFF }, { 0x3C, 0x64, 0x82, 0xFF }, { 0x50, 0x46, 0x46, 0xFF }, { 0xFF, 0xFF, 0xFF, 0xFF } },
    { { 0xFF, 0xFA, 0xFA, 0xFF }, { 0x78, 0xD2, 0xFF, 0xFF }, { 0x73, 0x6E, 0x6E, 0xFF }, { 0xFF, 0xFF, 0xFF, 0xFF } },
    { { 0xFF, 0xFF, 0xFF, 0xFF }, { 0x32, 0x8C, 0xA0, 0xFF }, { 0x96, 0x8C, 0x8C, 0xFF }, { 0xFF, 0xFF, 0xFF, 0xFF } },
    { { 0xFF, 0xFF, 0xFF, 0xFF }, { 0x96, 0xA0, 0xAA, 0xFF }, { 0x60, 0x5A, 0x5A, 0xFF }, { 0xFF, 0xFF, 0xFF, 0xFF } },
};

f32 MenuJetSkiViewport[6] = { 292.0f, 60.0f, 320.0f, 420.0f, 0.0f, 1.0f };
f32 MenuJetSkiScissor[4] = { 292.0f, 60.0f, 320.0f, 420.0f };

void DrawMenuJetSki(void) {
    u16 character;
    Vec pos0;
    Vec pos1;
    GXColor light0Color;
    GXColor light1Color;
    Vec light0Pos;
    Vec light1Pos;
    f32 viewport[6];
    u32 scissor[4];

    character = JetSkis[0].character;
    if (MenuJetSkiReloadDelay > 0) {
        return;
    }
    PlayerWindowToRender = NextGameState == 4 ? 0 : PlayerWindowToRender;
    DrawJetSkiCharIdx = 0;
    PSMTXCopy(Cameras[0].viewMtxMaybe, CurViewMtx);
    GXGetScissor(&scissor[0], &scissor[1], &scissor[2], &scissor[3]);
    GXGetViewportv(viewport);
    GXSetProjection(Cameras[0].projMtx, GX_PERSPECTIVE);
    GXSetViewport(MenuJetSkiViewport[0], MenuJetSkiViewport[1], MenuJetSkiViewport[2], MenuJetSkiViewport[3],
                  MenuJetSkiViewport[4], MenuJetSkiViewport[5]);
    GXSetScissor(MenuJetSkiScissor[0], MenuJetSkiScissor[1], MenuJetSkiScissor[2], MenuJetSkiScissor[3]);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetZCompLoc(GX_TRUE);
    GXSetCullMode(GX_CULL_BACK);
    light0Color = MenuJetSkiColors[character][0];
    light1Color = MenuJetSkiColors[character][1];
    JetSkiAmbientColor = MenuJetSkiColors[character][2];
    JetSkiMatColor = MenuJetSkiColors[character][3];
    JetSkiMatColor.a = MenuJetSkiAlpha;
    light0Pos = MenuJetSkiLightPos[character][0];
    light1Pos = MenuJetSkiLightPos[character][1];
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0, GX_TRUE, GX_SRC_REG, GX_SRC_REG, GX_LIGHT6 | GX_LIGHT7, GX_DF_CLAMP, GX_AF_NONE);
    GXSetChanCtrl(GX_ALPHA0, GX_FALSE, GX_SRC_REG, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    pos0.x = -1048576.0f * (sJetSkiViewPosMtx[0][19][0][3] - light0Pos.x);
    pos0.y = -1048576.0f * (100.0f + sJetSkiViewPosMtx[0][19][1][3] - light0Pos.y);
    pos0.z = -1048576.0f * (sJetSkiViewPosMtx[0][19][2][3] - light0Pos.z);
    PSMTXMultVec(Cameras[0].viewMtxMaybe, &pos0, &pos0);
    pos1.x = -1048576.0f * (sJetSkiViewPosMtx[0][19][0][3] - light1Pos.x);
    pos1.y = -1048576.0f * (100.0f + sJetSkiViewPosMtx[0][19][1][3] - light1Pos.y);
    pos1.z = -1048576.0f * (sJetSkiViewPosMtx[0][19][2][3] - light1Pos.z);
    PSMTXMultVec(Cameras[0].viewMtxMaybe, &pos1, &pos1);
    GXInitLightPos(&JetSkiLightObjs[0], pos0.x, pos0.y, pos0.z);
    GXInitLightPos(&JetSkiLightObjs[1], pos1.x, pos1.y, pos1.z);
    GXSetChanAmbColor(GX_COLOR0A0, JetSkiAmbientColor);
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    GXInitLightColor(&JetSkiLightObjs[0], light0Color);
    GXInitLightColor(&JetSkiLightObjs[1], light1Color);
    GXLoadLightObjImm(&JetSkiLightObjs[0], GX_LIGHT6);
    GXLoadLightObjImm(&JetSkiLightObjs[1], GX_LIGHT7);
    DrawJetSkiLod0Menu();
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_CLAMP, GX_AF_NONE);
    GXSetScissor(scissor[0], scissor[1], scissor[2], scissor[3]);
    GXSetViewport(viewport[0], viewport[1], viewport[2], viewport[3], viewport[4], viewport[5]);
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
}

// The menu jetski's camera
Vec MenuJetSkiCamPos = { -180.0f, 16.0f, 330.0f };
Vec MenuJetSkiCamTarget = { -6.0f, 9.0f, -2.0f };
Vec MenuJetSkiCamUp = { 0.0f, 1.0f, 0.0f };

// Animates the rider of the menu jetski with two idle animations in turn, reloads the model when
// the character changes and the texture palette when the color changes.
// TODO: 187 wrong lines. The original doesn't unroll the two loops that copy the 3x3 part of a
// matrix (s16 counters; a chained init keeps them but changes their setup), and its frame is 8
// bytes bigger.
void UpdateMenuJetSki(void) {
    s16 i;
    s16 j;
    AnimFrame* frame;
    Mtx m;
    Mtx rot;

    if (CurrentMenu == 1 && NextMenu == -1 && CharacterSelection != JetSkis[0].character) {
        CharacterSelection = JetSkis[0].character;
        FreePlayer1RiderModel();
        MenuJetSkiReloadDelay = 2;
    }
    if (MenuJetSkiReloadDelay > 0) {
        MenuJetSkiReloadDelay--;
        if (MenuJetSkiReloadDelay == 0) {
            LoadMenuJetSkiModel();
            MenuJetSkiAnimFrame[0] = 0;
            MenuJetSkiAnimIdx[0] = 0;
        } else {
            return;
        }
    }
    C_MTXLookAt(Cameras[0].viewMtxMaybe, &MenuJetSkiCamPos, &MenuJetSkiCamUp, &MenuJetSkiCamTarget);
    for (i = 0; i < 3; i++) {
        ViewNrmMtxPerWindow[0][i][0] = Cameras[0].viewMtxMaybe[i][0];
        ViewNrmMtxPerWindow[0][i][1] = Cameras[0].viewMtxMaybe[i][1];
        ViewNrmMtxPerWindow[0][i][2] = Cameras[0].viewMtxMaybe[i][2];
    }
    MTXPerspective(Cameras[0].projMtx, 20.0f, 320.0f / 420.0f, 1.0f, 1000.0f);
    MTXRotRad(rot, 'y', (f32)(-M_PI / 2));
    for (i = 0; i < 20; i++) {
        frame = &RiderAnimSets[0][MenuJetSkiAnimIdx[0]]->tracks[i]->frames[MenuJetSkiAnimFrame[0]];
        m[0][2] = (1.0f / 127) * frame->dir[0];
        m[1][2] = (1.0f / 127) * frame->dir[1];
        m[2][2] = (1.0f / 127) * frame->dir[2];
        m[0][1] = (1.0f / 127) * frame->up[0];
        m[1][1] = (1.0f / 127) * frame->up[1];
        m[2][1] = (1.0f / 127) * frame->up[2];
        m[0][0] = m[1][1] * m[2][2] - m[2][1] * m[1][2];
        m[1][0] = m[2][1] * m[0][2] - m[0][1] * m[2][2];
        m[2][0] = m[0][1] * m[1][2] - m[1][1] * m[0][2];
        m[0][3] = (1.0f / 16) * frame->pos[0];
        m[1][3] = (1.0f / 16) * frame->pos[1];
        m[2][3] = (1.0f / 16) * frame->pos[2];
        PSMTXConcat(rot, m, sJetSkiViewPosMtx[0][i]);
        PSMTXConcat(Cameras[0].viewMtxMaybe, sJetSkiViewPosMtx[0][i], JetSkiPartModelViewMtxsPerWindow[0][i]);
        for (j = 0; j < 3; j++) {
            JetSkiPartNrmMtxsPerWindow[0][i][j][0] = JetSkiPartModelViewMtxsPerWindow[0][i][j][0];
            JetSkiPartNrmMtxsPerWindow[0][i][j][1] = JetSkiPartModelViewMtxsPerWindow[0][i][j][1];
            JetSkiPartNrmMtxsPerWindow[0][i][j][2] = JetSkiPartModelViewMtxsPerWindow[0][i][j][2];
        }
    }
    lbl_80691DBE = lbl_80691DC0[0] ? 1 : lbl_80691DBE;
    if (++MenuJetSkiAnimFrame[0] >= RiderAnimSets[0][MenuJetSkiAnimIdx[0]]->tracks[0]->numFrames) {
        MenuJetSkiAnimIdx[0] ^= 1;
        MenuJetSkiAnimFrame[0] = 0;
        lbl_80691DC0[0] = 0;
    }
    {
        u16 token;

        do {
            token = GXReadDrawSync();
        } while (token != RiderDrawnDrawSyncToken && token != 0xB000);
    }
    DrawJetSkiScene = JetSkis[0].qvStructs[0].scenePtr;
    DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[0];
    JetSkis[0].riderVertViewPos = DrawJetSkiCurGeom->verts.f32;
    JetSkis[0].riderVertViewNormal = DrawJetSkiCurGeom->nrm.data;
    SkinRiderVertsToViewSpace(0);
    DCStoreRange(JetSkis[0].riderVertViewPos, JetSkis[0].numRiderVerts * sizeof(Vec));
    DCStoreRange(JetSkis[0].riderVertViewNormal, JetSkis[0].numRiderVerts * sizeof(Vec));
    if (CurrentMenu == 2 && NextMenu == -1 && CharacterColor != JetSkis[0].customColorIdx) {
        CharacterColor = JetSkis[0].customColorIdx;
        memcpy(CurJetSkiQv->texPalette, Player1JsrtplusVariants[CharacterColor].addr,
               Player1JsrtplusVariants[CharacterColor].length);
        DCStoreRange(CurJetSkiQv->texPalette, Player1JsrtplusVariants[CharacterColor].length);
        UnpackTexPalette(CurJetSkiQv->texPalette);
    }
}

void LoadMenuJetSkiModel(void) {
    QvStruct* qv;
    u16 idx;

    QvLoadMode = QV_MODE_JETSKI;
    lbl_80691324 = 1;
    qv = JetSkis[0].qvStructs;
    idx = JetSkis[0].character * 4;
    memset(qv, 0, 3 * sizeof(QvStruct));
    CurJetSkiQv = qv;
    qv->sceneSizeBytes = JetSkiGeomAramFiles[idx].length;
    CurJetSkiQv->scenePtr = CopyARAMToSRAM(JetSkiGeomAramFiles[idx].aramAddr, JetSkiGeomAramFiles[idx].length);
    CurJetSkiQv->texPalette = CopyARAMToSRAM(JsrtplusAramFiles[idx / 4].aramAddr, JsrtplusAramFiles[idx / 4].length);
    UnpackTexPalette(CurJetSkiQv->texPalette);
    if (QvInitDynamicNODVDLOAD(CurJetSkiQv) != 0) {
        OSPanic(__FILE__, 4242, "QvInitDynamicNODVDLOAD failed in InitMenuJetSki");
    }
    QvLoadMode = 0;
    JetSkis[0].riderSkinVerts = NULL;
    JetSkis[0].riderVertViewNormal = NULL;
    JetSkis[0].riderVertViewPos = NULL;
    JetSkis[0].numRiderVerts = 0;
    ReadJetSkiSkinARAM(CopyARAMToSRAM(RiderSkinAramFiles[idx / 4].aramAddr, RiderSkinAramFiles[idx / 4].length), 0);
    LoadRiderAnimsFromARAM();
}

// TODO: 3 wrong lines: the original copies the NULL for RiderAnimSets from the 0 of i, after the
// address of RiderAnimSets.
void FreePlayer1RiderModel(void) {
    u16 token;
    u16 i;

    do {
        token = GXReadDrawSync();
    } while (token != 0xB004 && token != 0xB000);
    if (JetSkis[0].qvStructs[0].texPalette != NULL) {
        OSFree(JetSkis[0].qvStructs[0].texPalette);
        JetSkis[0].qvStructs[0].texPalette = NULL;
    }
    FreeQvStruct(&JetSkis[0].qvStructs[0]);
    if (JetSkis[0].riderSkinVerts != NULL) {
        OSFree((u8*)JetSkis[0].riderSkinVerts - 4);
        JetSkis[0].riderSkinVerts = NULL;
    }
    for (i = 0; i < 2; i++) {
        if (RiderAnimSets[0][i] != NULL) {
            OSFree((u8*)RiderAnimSets[0][i] - 8);
        }
        RiderAnimSets[0][i] = NULL;
    }
}

void InitMenuJetSki(void) {
    u16 i;

    JetSkiPartModelViewMtxsPerWindow[0] = OSAlloc(20 * sizeof(Mtx));
    JetSkiPartNrmMtxsPerWindow[0] = OSAlloc(20 * sizeof(Mtx33));
    if (JetSkiPartModelViewMtxsPerWindow[0] == NULL || JetSkiPartNrmMtxsPerWindow[0] == NULL) {
        OSPanic(__FILE__, 4330, "InitMenuJetSki(): Can't allocate sJetSkiViewPosMtx memory");
    }
    for (i = 0; i < 20; i++) {
        PSMTXIdentity(sJetSkiViewPosMtx[0][i]);
    }
}

void FreeMenuJetSki(void) {
    if (JetSkiPartModelViewMtxsPerWindow[0] != NULL) {
        OSFree(JetSkiPartModelViewMtxsPerWindow[0]);
        JetSkiPartModelViewMtxsPerWindow[0] = NULL;
    }
    if (JetSkiPartNrmMtxsPerWindow[0] != NULL) {
        OSFree(JetSkiPartNrmMtxsPerWindow[0]);
        JetSkiPartNrmMtxsPerWindow[0] = NULL;
    }
}

void FreeJsrtplusFileContents(void) {
    if (Player1JsrtplusVariants[0].addr != NULL) {
        OSFree(Player1JsrtplusVariants[0].addr);
        Player1JsrtplusVariants[0].addr = NULL;
    }
    memset(Player1JsrtplusVariants, 0, sizeof(Player1JsrtplusVariants));
}

// Loads the 4 colors of player 1's character in one read: they are next to each other in the file.
void LoadPlayer1JsrtplusVariants(void) {
    FileContents fragment;

    fragment.addr = JsrtplusEntryTable[JetSkis[0].character * 4].addr;
    fragment.length = JsrtplusEntryTable[JetSkis[0].character * 4].length * 4;
    DVDFastOpen(jsrtplusFileEntryNum, &Player1JsrtplusFileInfo);
    CopyFileFragmentFromDVDToSRAM(&fragment, &Player1JsrtplusVariants[0], &Player1JsrtplusFileInfo, LoadFileCallback);
}

void SplitPlayer1JsrtplusVariants(void) {
    s16 i;

    // TODO: the casts are needed for srawi and for the operand order of the add: the original's
    // type for these is probably not FileContents but a struct of a u32 address and an s32 length.
    Player1JsrtplusVariants[0].length = (s32)Player1JsrtplusVariants[0].length >> 2;
    for (i = 0; i < 3; i++) {
        Player1JsrtplusVariants[i + 1].length = Player1JsrtplusVariants[i].length;
        Player1JsrtplusVariants[i + 1].addr =
            (void*)(Player1JsrtplusVariants[0].length + (u32)Player1JsrtplusVariants[i].addr);
    }
}

void LoadJsrtplusVariant0AllCharacters(void) {
    s16 i;

    LoadFileInProgress = 0;
    DVDFastOpen(jsrtplusFileEntryNum, &lbl_8065CFA8[0]);
    for (i = 1; i < 8; i++) {
        memcpy(&lbl_8065CFA8[i], &lbl_8065CFA8[0], sizeof(DVDFileInfo));
    }
    for (i = 0; i < 8; i++) {
        JsrtplusFragments[i].addr = JsrtplusEntryTable[i * 4].addr;
        JsrtplusFragments[i].length = JsrtplusEntryTable[i * 4].length;
        CopyFileFragmentFromDVDToSRAM(&JsrtplusFragments[i], &lbl_8065CF68[i], &lbl_8065CFA8[i], LoadFileCallback);
    }
}

void FreeJsrtplusAllCharacters(BOOL copyToARAM) {
    s16 i;

    if (copyToARAM) {
        for (i = 0; i < 8; i++) {
            DCStoreRange(lbl_8065CF68[i].addr, lbl_8065CF68[i].length);
            ARStartDMAWrite((u32)lbl_8065CF68[i].addr, JsrtplusAramFiles[i].aramAddr, lbl_8065CF68[i].length);
            while (ARGetDMAStatus()) {
            }
        }
    }
    for (i = 0; i < 8; i++) {
        if (lbl_8065CF68[i].addr != NULL) {
            OSFree(lbl_8065CF68[i].addr);
        }
        lbl_8065CF68[i].addr = NULL;
        lbl_8065CF68[i].length = 0;
    }
}

// TODO: 1 wrong line, the submesh offset as in DrawJetSkiLod0Menu.
void DrawJetSkiLod0(void) {
    s16 i;
    s16 j;
    s16 firstMtx;
    DisplayList* dl;

    CurJetSkiQv = &JetSkis[DrawJetSkiCharIdx].qvStructs[0];
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    firstMtx = DrawJetSkiCharIdx * 20;
    for (i = 0; i < 5; i++) {
        if (JetSkiLod0ObjBoneIdx[i] != -1) {
            GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + JetSkiLod0ObjBoneIdx[i]],
                            GXPosMtxIds[i]);
            GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + JetSkiLod0ObjBoneIdx[i]],
                               GXPosMtxIds[i]);
            PSMTXConcat(WorldToCourseMapTexMtx, sJetSkiViewPosMtx[DrawJetSkiCharIdx][JetSkiLod0ObjBoneIdx[i]],
                        JetSkiPartMapTexMtxs[i]);
            MTXMul(JetSkiSpecTexMtx, JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + JetSkiLod0ObjBoneIdx[i]],
                   JetSkiPartSpecTexMtxs[i]);
        } else {
            GXLoadPosMtxImm(CurViewMtx, GX_PNMTX0);
            GXLoadNrmMtxImm3x3(ViewNrmMtxPerWindow[DrawJetSkiCharIdx], GX_PNMTX0);
            PSMTXConcat(WorldToCourseMapTexMtx, lbl_8033C968, JetSkiPartMapTexMtxs[i]);
            MTXMul(JetSkiSpecTexMtx, ViewNrmMtxPerWindow[DrawJetSkiCharIdx], JetSkiPartSpecTexMtxs[i]);
        }
    }
    for (i = 0; i < 5; i++) {
        // In the first-person view of the replay, only the handlebars
        if (!(EndOfRacePhase == 3 && DrawJetSkiCharIdx == 0 && CurrentShots[0].hideTargetModelMaybe &&
              JetSkiLod0ObjBoneIdx[i] != 17 && JetSkiLod0ObjBoneIdx[i] != 18 && JetSkiLod0ObjBoneIdx[i] != 19)) {
            DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
            dl = &DrawJetSkiCurGeom->setup;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXLoadTexMtxImm(JetSkiPartMapTexMtxs[i], GX_TEXMTX5, GX_MTX2x4);
            GXLoadTexMtxImm(JetSkiPartSpecTexMtxs[i], GX_TEXMTX6, GX_MTX2x4);
            for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
                dl = DrawJetSkiCurGeom->subMeshes[j].dl;
                GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
                GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
            }
            if (i == 0) {
                GXSetDrawSync(0xB004);
            }
        }
    }
}

// The jetski of the close camera: the handlebars in lod 0, the rest in lod 1, and the translucent
// parts of the rider now or, in most animations, after everything else.
// TODO: the submesh offset as in DrawJetSkiLod0Menu, and registers in the loops of objects 2 to 4
// or 10 to 16.
void DrawJetSkiCloseCam(void) {
    s16 i;
    s16 j;
    s16 firstMtx;
    DisplayList* dl;
    Mtx texMtx;

    CurJetSkiQv = &JetSkis[DrawJetSkiCharIdx].qvStructs[0];
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    firstMtx = DrawJetSkiCharIdx * 20;
    for (i = 2; i < 5; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + JetSkiLod0ObjBoneIdx[i]],
                        GXPosMtxIds[i]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + JetSkiLod0ObjBoneIdx[i]],
                           GXPosMtxIds[i]);
        PSMTXConcat(WorldToCourseMapTexMtx, sJetSkiViewPosMtx[DrawJetSkiCharIdx][JetSkiLod0ObjBoneIdx[i]],
                    JetSkiPartMapTexMtxs[i]);
        MTXMul(JetSkiSpecTexMtx, JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + JetSkiLod0ObjBoneIdx[i]],
               JetSkiPartSpecTexMtxs[i]);
    }
    for (i = 2; i < 5; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        GXLoadTexMtxImm(JetSkiPartMapTexMtxs[i], GX_TEXMTX5, GX_MTX2x4);
        GXLoadTexMtxImm(JetSkiPartSpecTexMtxs[i], GX_TEXMTX6, GX_MTX2x4);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    CurJetSkiQv = &JetSkis[DrawJetSkiCharIdx].qvStructs[1];
    firstMtx = DrawJetSkiCharIdx * 20;
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    for (i = 0; i < 10; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
    }
    for (i = 0; i < 6; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        PSMTXConcat(WorldToCourseMapTexMtx, sJetSkiViewPosMtx[DrawJetSkiCharIdx][i], texMtx);
        GXLoadTexMtxImm(texMtx, GX_TEXMTX5, GX_MTX2x4);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    if (JetSkis[DrawJetSkiCharIdx].anim != ANIM_FALLEN && JetSkis[DrawJetSkiCharIdx].anim != ANIM_HOLD_ON &&
        JetSkis[DrawJetSkiCharIdx].diveState != 3) {
        DeferCloseCamRiderPerWindow[PlayerWindowToRender] = TRUE;
        return;
    }
    JetSkiMatColor.a = 0x80;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    for (i = 6; i < 8; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    JetSkiMatColor.a = 0x60;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    for (i = 8; i < 10; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    JetSkiMatColor.a = 0x40;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    firstMtx = DrawJetSkiCharIdx * 20;
    for (i = 10; i < 17; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
    }
    for (i = 10; i < 17; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    JetSkiMatColor.a = 0xFF;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
}

// The objects 6 to 16 of the close camera's jetski, translucent
// TODO: the submesh offset as in DrawJetSkiLod0Menu, and the registers of the last loop.
void DrawCloseCamRiderTranslucentParts(void) {
    s16 i;
    s16 j;
    s16 firstMtx;
    DisplayList* dl;

    DrawJetSkiCharIdx = CloseCamCharPerWindow[PlayerWindowToRender];
    CurJetSkiQv = &JetSkis[DrawJetSkiCharIdx].qvStructs[1];
    firstMtx = DrawJetSkiCharIdx * 20;
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    for (i = 6; i < 10; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
    }
    JetSkiMatColor.a = 0x80;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    for (i = 6; i < 8; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    JetSkiMatColor.a = 0x60;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    for (i = 8; i < 10; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    JetSkiMatColor.a = 0x40;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    firstMtx = DrawJetSkiCharIdx * 20;
    for (i = 10; i < 17; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
    }
    for (i = 10; i < 17; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    JetSkiMatColor.a = 0xFF;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
}

// TODO: 1 wrong line, the submesh offset as in DrawJetSkiLod0Menu.
void DrawJetSkiLod0Night(void) {
    s16 i;
    s16 j;
    s16 firstMtx;
    DisplayList* dl;

    CurJetSkiQv = &JetSkis[DrawJetSkiCharIdx].qvStructs[0];
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    firstMtx = DrawJetSkiCharIdx * 20;
    for (i = 0; i < 5; i++) {
        if (JetSkiLod0ObjBoneIdx[i] != -1) {
            GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + JetSkiLod0ObjBoneIdx[i]],
                            GXPosMtxIds[i]);
            GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + JetSkiLod0ObjBoneIdx[i]],
                               GXPosMtxIds[i]);
            MTXMul(JetSkiSpecTexMtx, JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + JetSkiLod0ObjBoneIdx[i]],
                   JetSkiPartSpecTexMtxs[i]);
        } else {
            GXLoadPosMtxImm(CurViewMtx, GX_PNMTX0);
            GXLoadNrmMtxImm3x3(ViewNrmMtxPerWindow[DrawJetSkiCharIdx], GX_PNMTX0);
            MTXMul(JetSkiSpecTexMtx, ViewNrmMtxPerWindow[DrawJetSkiCharIdx], JetSkiPartSpecTexMtxs[i]);
        }
    }
    for (i = 0; i < 5; i++) {
        // In the first-person view of the replay, only the handlebars
        if (!(EndOfRacePhase == 3 && DrawJetSkiCharIdx == 0 && CurrentShots[0].hideTargetModelMaybe &&
              JetSkiLod0ObjBoneIdx[i] != 17 && JetSkiLod0ObjBoneIdx[i] != 18 && JetSkiLod0ObjBoneIdx[i] != 19)) {
            DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
            dl = &DrawJetSkiCurGeom->setup;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXLoadTexMtxImm(JetSkiPartSpecTexMtxs[i], GX_TEXMTX6, GX_MTX2x4);
            for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
                dl = DrawJetSkiCurGeom->subMeshes[j].dl;
                GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
                GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
            }
            if (i == 0) {
                GXSetDrawSync(0xB004);
            }
        }
    }
}

// TODO: 1 wrong line, the submesh offset as in DrawJetSkiLod0Menu.
void DrawJetSkiLod0Reward(void) {
    s16 i;
    s16 j;
    s16 firstMtx;
    DisplayList* dl;

    CurJetSkiQv = &JetSkis[DrawJetSkiCharIdx].qvStructs[0];
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    firstMtx = DrawJetSkiCharIdx * 20;
    for (i = 0; i < 5; i++) {
        if (JetSkiLod0ObjBoneIdx[i] != -1) {
            GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + JetSkiLod0ObjBoneIdx[i]],
                            GXPosMtxIds[i]);
            GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + JetSkiLod0ObjBoneIdx[i]],
                               GXPosMtxIds[i]);
            MTXMul(JetSkiSpecTexMtx, JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + JetSkiLod0ObjBoneIdx[i]],
                   JetSkiPartSpecTexMtxs[i]);
        } else {
            GXLoadPosMtxImm(CurViewMtx, GX_PNMTX0);
            GXLoadNrmMtxImm3x3(ViewNrmMtxPerWindow[PlayerWindowToRender], GX_PNMTX0);
            MTXMul(JetSkiSpecTexMtx, ViewNrmMtxPerWindow[PlayerWindowToRender], JetSkiPartSpecTexMtxs[i]);
        }
    }
    for (i = 0; i < 5; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        GXLoadTexMtxImm(JetSkiPartSpecTexMtxs[i], GX_TEXMTX6, GX_MTX2x4);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
        if (i == 0) {
            GXSetDrawSync(0xB004);
        }
    }
}

// TODO: the submesh offset as in DrawJetSkiLod0Menu, and registers in the loops of objects 2 to 4
// or 10 to 16.
void DrawJetSkiCloseCamNight(void) {
    s16 i;
    s16 j;
    s16 firstMtx;
    DisplayList* dl;

    CurJetSkiQv = &JetSkis[DrawJetSkiCharIdx].qvStructs[0];
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    firstMtx = DrawJetSkiCharIdx * 20;
    for (i = 2; i < 5; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + JetSkiLod0ObjBoneIdx[i]],
                        GXPosMtxIds[i]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + JetSkiLod0ObjBoneIdx[i]],
                           GXPosMtxIds[i]);
        MTXMul(JetSkiSpecTexMtx, JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + JetSkiLod0ObjBoneIdx[i]],
               JetSkiPartSpecTexMtxs[i]);
    }
    for (i = 2; i < 5; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        GXLoadTexMtxImm(JetSkiPartSpecTexMtxs[i], GX_TEXMTX6, GX_MTX2x4);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    CurJetSkiQv = &JetSkis[DrawJetSkiCharIdx].qvStructs[1];
    firstMtx = DrawJetSkiCharIdx * 20;
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    for (i = 0; i < 10; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
    }
    for (i = 0; i < 6; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    if (JetSkis[DrawJetSkiCharIdx].anim != ANIM_FALLEN && JetSkis[DrawJetSkiCharIdx].anim != ANIM_HOLD_ON &&
        JetSkis[DrawJetSkiCharIdx].diveState != 3) {
        DeferCloseCamRiderPerWindow[PlayerWindowToRender] = TRUE;
        return;
    }
    JetSkiMatColor.a = 0x80;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    for (i = 6; i < 8; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    JetSkiMatColor.a = 0x60;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    for (i = 8; i < 10; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    JetSkiMatColor.a = 0x40;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    firstMtx = DrawJetSkiCharIdx * 20;
    for (i = 10; i < 17; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
    }
    for (i = 10; i < 17; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    JetSkiMatColor.a = 0xFF;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
}

// TODO: the submesh offset as in DrawJetSkiLod0Menu, and the registers of the last loop.
void DrawCloseCamRiderTranslucentPartsNight(void) {
    s16 i;
    s16 j;
    s16 firstMtx;
    DisplayList* dl;

    DrawJetSkiCharIdx = CloseCamCharPerWindow[PlayerWindowToRender];
    CurJetSkiQv = &JetSkis[DrawJetSkiCharIdx].qvStructs[1];
    firstMtx = DrawJetSkiCharIdx * 20;
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    for (i = 6; i < 10; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
    }
    JetSkiMatColor.a = 0x80;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    for (i = 6; i < 8; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    JetSkiMatColor.a = 0x60;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    for (i = 8; i < 10; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    JetSkiMatColor.a = 0x40;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    firstMtx = DrawJetSkiCharIdx * 20;
    for (i = 10; i < 17; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
    }
    for (i = 10; i < 17; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    JetSkiMatColor.a = 0xFF;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
}

// TODO: 1 wrong line, the submesh offset as in DrawJetSkiLod0Menu.
void DrawJetSkiLod1Or2(void) {
    s16 i;
    s16 j;
    s16 firstMtx;
    DisplayList* dl;
    Mtx texMtx;

    CurJetSkiQv = &JetSkis[DrawJetSkiCharIdx].qvStructs[(s16)(JetSkiLodPerWindow[PlayerWindowToRender][DrawJetSkiCharIdx] % 4)];
    firstMtx = DrawJetSkiCharIdx * 20;
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    for (i = 0; i < 10; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
    }
    for (i = 0; i < 10; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        PSMTXConcat(WorldToCourseMapTexMtx, sJetSkiViewPosMtx[DrawJetSkiCharIdx][i], texMtx);
        GXLoadTexMtxImm(texMtx, GX_TEXMTX5, GX_MTX2x4);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    firstMtx = DrawJetSkiCharIdx * 20;
    for (i = 10; i < 20; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
    }
    for (i = 10; i < DrawJetSkiScene->numObjects; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        PSMTXConcat(WorldToCourseMapTexMtx, sJetSkiViewPosMtx[DrawJetSkiCharIdx][i], texMtx);
        GXLoadTexMtxImm(texMtx, GX_TEXMTX5, GX_MTX2x4);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
}

// TODO: 1 wrong line, the submesh offset as in DrawJetSkiLod0Menu.
void DrawJetSkiCloseCamLod1Or2(void) {
    s16 i;
    s16 j;
    s16 firstMtx;
    DisplayList* dl;
    Mtx texMtx;

    CurJetSkiQv = &JetSkis[DrawJetSkiCharIdx].qvStructs[(s16)(JetSkiLodPerWindow[PlayerWindowToRender][DrawJetSkiCharIdx] % 4)];
    firstMtx = DrawJetSkiCharIdx * 20;
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    for (i = 0; i < 6; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
    }
    for (i = 0; i < 6; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        PSMTXConcat(WorldToCourseMapTexMtx, sJetSkiViewPosMtx[DrawJetSkiCharIdx][i], texMtx);
        GXLoadTexMtxImm(texMtx, GX_TEXMTX5, GX_MTX2x4);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    firstMtx = DrawJetSkiCharIdx * 20;
    for (i = 17; i < 20; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
    }
    for (i = 17; i < 20; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        PSMTXConcat(WorldToCourseMapTexMtx, sJetSkiViewPosMtx[DrawJetSkiCharIdx][i], texMtx);
        GXLoadTexMtxImm(texMtx, GX_TEXMTX5, GX_MTX2x4);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    if (JetSkis[DrawJetSkiCharIdx].anim != ANIM_FALLEN && JetSkis[DrawJetSkiCharIdx].anim != ANIM_HOLD_ON &&
        JetSkis[DrawJetSkiCharIdx].diveState != 3) {
        DeferCloseCamRiderPerWindow[PlayerWindowToRender] = TRUE;
        return;
    }
    firstMtx = DrawJetSkiCharIdx * 20;
    for (i = 6; i < 10; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
    }
    JetSkiMatColor.a = 0x80;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    for (i = 6; i < 8; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    JetSkiMatColor.a = 0x60;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    for (i = 8; i < 10; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    firstMtx = DrawJetSkiCharIdx * 20;
    for (i = 10; i < 17; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
    }
    JetSkiMatColor.a = 0x40;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    for (i = 10; i < 17; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    JetSkiMatColor.a = 0xFF;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
}

// TODO: 1 wrong line, the submesh offset as in DrawJetSkiLod0Menu.
void DrawCloseCamRiderTranslucentPartsLod1Or2(void) {
    s16 i;
    s16 j;
    s16 firstMtx;
    DisplayList* dl;

    DrawJetSkiCharIdx = CloseCamCharPerWindow[PlayerWindowToRender];
    CurJetSkiQv = &JetSkis[DrawJetSkiCharIdx].qvStructs[(s16)(JetSkiLodPerWindow[PlayerWindowToRender][DrawJetSkiCharIdx] % 4)];
    firstMtx = DrawJetSkiCharIdx * 20;
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    for (i = 6; i < 10; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
    }
    JetSkiMatColor.a = 0x80;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    for (i = 6; i < 8; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    JetSkiMatColor.a = 0x60;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    for (i = 8; i < 10; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    JetSkiMatColor.a = 0x40;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    firstMtx = DrawJetSkiCharIdx * 20;
    for (i = 10; i < 17; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
    }
    for (i = 10; i < 17; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    JetSkiMatColor.a = 0xFF;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
}

// TODO: 1 wrong line, the submesh offset as in DrawJetSkiLod0Menu.
void DrawJetSkiLod1Or2Night(void) {
    s16 i;
    s16 j;
    s16 firstMtx;
    DisplayList* dl;

    CurJetSkiQv = &JetSkis[DrawJetSkiCharIdx].qvStructs[(s16)(JetSkiLodPerWindow[PlayerWindowToRender][DrawJetSkiCharIdx] % 4)];
    firstMtx = DrawJetSkiCharIdx * 20;
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    for (i = 0; i < 10; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
    }
    for (i = 0; i < 10; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    firstMtx = DrawJetSkiCharIdx * 20;
    for (i = 10; i < 20; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
    }
    for (i = 10; i < DrawJetSkiScene->numObjects; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
}

// TODO: 1 wrong line, the submesh offset as in DrawJetSkiLod0Menu.
void DrawJetSkiCloseCamLod1Or2Night(void) {
    s16 i;
    s16 j;
    s16 firstMtx;
    DisplayList* dl;

    CurJetSkiQv = &JetSkis[DrawJetSkiCharIdx].qvStructs[(s16)(JetSkiLodPerWindow[PlayerWindowToRender][DrawJetSkiCharIdx] % 4)];
    firstMtx = DrawJetSkiCharIdx * 20;
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    for (i = 0; i < 6; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
    }
    for (i = 0; i < 6; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    firstMtx = DrawJetSkiCharIdx * 20;
    for (i = 17; i < 20; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
    }
    for (i = 17; i < 20; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    if (JetSkis[DrawJetSkiCharIdx].anim != ANIM_FALLEN && JetSkis[DrawJetSkiCharIdx].anim != ANIM_HOLD_ON &&
        JetSkis[DrawJetSkiCharIdx].diveState != 3) {
        DeferCloseCamRiderPerWindow[PlayerWindowToRender] = TRUE;
        return;
    }
    firstMtx = DrawJetSkiCharIdx * 20;
    for (i = 6; i < 10; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
    }
    JetSkiMatColor.a = 0x80;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    for (i = 6; i < 8; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    JetSkiMatColor.a = 0x60;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    for (i = 8; i < 10; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    firstMtx = DrawJetSkiCharIdx * 20;
    for (i = 10; i < 17; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
    }
    JetSkiMatColor.a = 0x40;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    for (i = 10; i < 17; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    JetSkiMatColor.a = 0xFF;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
}

// TODO: 1 wrong line: the submesh offset as in DrawJetSkiLod0Menu.
void DrawJetSkiLod3Unlit(void) {
    s16 j;
    s16 i;
    s16 firstMtx;
    DisplayList* dl;

    CurJetSkiQv = &JetSkis[DrawJetSkiCharIdx].qvStructs[(s16)(JetSkiLodPerWindow[PlayerWindowToRender][DrawJetSkiCharIdx] % 4)];
    firstMtx = DrawJetSkiCharIdx * 20;
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    for (i = 0; i < 10; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
    }
    for (i = 0; i < 10; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    firstMtx = DrawJetSkiCharIdx * 20;
    for (i = 10; i < 20; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
    }
    for (i = 10; i < DrawJetSkiScene->numObjects; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
}

// LerpBoneFrame (wrAnim.c) for the packed frames of an animation: lerps the position and the two
// directions, normalizes them and makes them orthogonal again.
// TODO: float registers only.
void LerpAnimFrame(AnimFrame* out, AnimFrame* a, AnimFrame* b, f32 t) {
    f32 dx;
    f32 dy;
    f32 dz;
    f32 ux;
    f32 uy;
    f32 uz;
    f32 sy;
    f32 sx;
    f32 sz;
    f32 lenSq;
    f32 scale;

    out->pos[0] = a->pos[0] + t * (b->pos[0] - a->pos[0]);
    out->pos[1] = a->pos[1] + t * (b->pos[1] - a->pos[1]);
    out->pos[2] = a->pos[2] + t * (b->pos[2] - a->pos[2]);

    dx = a->dir[0] + t * (b->dir[0] - a->dir[0]);
    dy = a->dir[1] + t * (b->dir[1] - a->dir[1]);
    dz = a->dir[2] + t * (b->dir[2] - a->dir[2]);
    if ((lenSq = dx * dx + dy * dy + dz * dz) != 0.0f) {
        scale = 1.0f / sqrtf(lenSq);
        dx *= scale;
        dy *= scale;
        dz *= scale;

        ux = a->up[0] + t * (b->up[0] - a->up[0]);
        uy = a->up[1] + t * (b->up[1] - a->up[1]);
        uz = a->up[2] + t * (b->up[2] - a->up[2]);
        if ((lenSq = ux * ux + uy * uy + uz * uz) != 0.0f) {
            scale = 1.0f / sqrtf(lenSq);
            ux *= scale;
            uy *= scale;
            uz *= scale;

            sx = uy * dz - uz * dy;
            sy = uz * dx - ux * dz;
            sz = ux * dy - uy * dx;
            if ((lenSq = sx * sx + sy * sy + sz * sz) != 0.0f) {
                scale = 1.0f / sqrtf(lenSq);
                sx *= scale;
                sy *= scale;
                sz *= scale;
                out->up[0] = (dy * sz - dz * sy) / (1.0f / 127);
                out->up[1] = (dz * sx - dx * sz) / (1.0f / 127);
                out->up[2] = (dx * sy - dy * sx) / (1.0f / 127);
                out->dir[0] = dx / (1.0f / 127);
                out->dir[1] = dy / (1.0f / 127);
                out->dir[2] = dz / (1.0f / 127);
            }
        }
    }
}

// Advances the animation of the dolphin that the rider rides, at the jetski's speed, and builds
// its part matrices on the jetski's bone 19.
// TODO: the original doesn't reload dolphin->type for numFrames after the store to DolphinAnimTime
// (RiderDolphin.type read directly is worse), and registers.
void UpdateDolphinModeAnim(void) {
    AnimalStruct* dolphin;
    AnimFrame* frame;
    f32 speed;
    s32 numFrames;
    f32 frac;
    s32 i;
    AnimData** anims;
    AnimFrame* frames;
    AnimFrame tmp;
    Mtx base;
    Mtx m;

    dolphin = &RiderDolphin;
    anims = AnimalDefinitions[dolphin->type].anims;
    speed = (5.0f + JetSkis[0].curSpeed) / 25.0f;
    if (speed > 1.0f) {
        speed = 1.0f;
    }
    DolphinAnimTime += speed;
    numFrames = AnimalDefinitions[dolphin->type].anims[dolphin->animIdx]->tracks[0]->numFrames;
    if (DolphinAnimTime >= numFrames) {
        DolphinAnimTime = 0.0f;
    }
    dolphin->animFrame = DolphinAnimTime;
    frac = DolphinAnimTime - dolphin->animFrame;
    frame = &tmp;
    PSMTXCopy(JetSkiPartModelViewMtxsPerWindow[0][19], base);
    for (i = 0; i < 6; i++) {
        frames = anims[dolphin->animIdx]->tracks[i]->frames;
        if (frac == 0.0f) {
            frame = &frames[dolphin->animFrame];
        } else {
            LerpAnimFrame(frame, &frames[dolphin->animFrame], &frames[(dolphin->animFrame + 1) % numFrames], frac);
        }
        if (i == 0) {
            memcpy(&lbl_805B014C, frame, sizeof(AnimFrame));
        } else if (i == 1) {
            memcpy(&lbl_805B0140, frame, sizeof(AnimFrame));
        }
        m[0][2] = (1.0f / 127) * frame->dir[0];
        m[1][2] = (1.0f / 127) * frame->dir[1];
        m[2][2] = (1.0f / 127) * frame->dir[2];
        m[0][1] = (1.0f / 127) * frame->up[0];
        m[1][1] = (1.0f / 127) * frame->up[1];
        m[2][1] = (1.0f / 127) * frame->up[2];
        m[0][0] = m[1][1] * m[2][2] - m[2][1] * m[1][2];
        m[1][0] = m[2][1] * m[0][2] - m[0][1] * m[2][2];
        m[2][0] = m[0][1] * m[1][2] - m[1][1] * m[0][2];
        m[0][3] = (1.0f / 16) * frame->pos[0];
        m[1][3] = (1.0f / 16) * frame->pos[1];
        m[2][3] = (1.0f / 16) * frame->pos[2];
        PSMTXConcat(base, m, dolphin->mtxs[PlayerWindowToRender][i]);
    }
}

// The rider in lod 0 (objects 0 and 1 of the jetski model), and the dolphin
// TODO: 1 wrong line: the submesh offset as in DrawJetSkiLod0Menu.
void DrawRiderOnDolphin(void) {
    s16 j;
    s16 i;
    s16 firstMtx;
    DisplayList* dl;
    Mtx texMtx; // unused, needed for the stack frame size

    CurJetSkiQv = &JetSkis[DrawJetSkiCharIdx].qvStructs[0];
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    firstMtx = DrawJetSkiCharIdx * 20;
    for (i = 0; i < 2; i++) {
        if (JetSkiLod0ObjBoneIdx[i] != -1) {
            GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + JetSkiLod0ObjBoneIdx[i]],
                            GXPosMtxIds[i]);
            GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + JetSkiLod0ObjBoneIdx[i]],
                               GXPosMtxIds[i]);
            PSMTXConcat(WorldToCourseMapTexMtx, sJetSkiViewPosMtx[DrawJetSkiCharIdx][JetSkiLod0ObjBoneIdx[i]],
                        JetSkiPartMapTexMtxs[i]);
            MTXMul(JetSkiSpecTexMtx, JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + JetSkiLod0ObjBoneIdx[i]],
                   JetSkiPartSpecTexMtxs[i]);
        } else {
            GXLoadPosMtxImm(CurViewMtx, GX_PNMTX0);
            GXLoadNrmMtxImm3x3(ViewNrmMtxPerWindow[DrawJetSkiCharIdx], GX_PNMTX0);
            PSMTXConcat(WorldToCourseMapTexMtx, lbl_8033C968, JetSkiPartMapTexMtxs[i]);
            MTXMul(JetSkiSpecTexMtx, ViewNrmMtxPerWindow[DrawJetSkiCharIdx], JetSkiPartSpecTexMtxs[i]);
        }
    }
    for (i = 0; i < 2; i++) {
        // In the first-person view of the replay, only the handlebars
        if (!(EndOfRacePhase == 3 && DrawJetSkiCharIdx == 0 && CurrentShots[0].hideTargetModelMaybe &&
              JetSkiLod0ObjBoneIdx[i] != 17 && JetSkiLod0ObjBoneIdx[i] != 18 && JetSkiLod0ObjBoneIdx[i] != 19)) {
            DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
            dl = &DrawJetSkiCurGeom->setup;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXLoadTexMtxImm(JetSkiPartMapTexMtxs[i], GX_TEXMTX5, GX_MTX2x4);
            GXLoadTexMtxImm(JetSkiPartSpecTexMtxs[i], GX_TEXMTX6, GX_MTX2x4);
            for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
                dl = DrawJetSkiCurGeom->subMeshes[j].dl;
                GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
                GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
            }
            if (i == 0) {
                GXSetDrawSync(0xB004);
            }
        }
    }
    CurJetSkiQv = &AnimalQvStructArray[1];
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    for (i = 0; i < DrawJetSkiScene->numObjects; i++) {
        GXLoadPosMtxImm(RiderDolphin.mtxs[0][i], GXPosMtxIds[i]);
    }
    for (i = 0; i < DrawJetSkiScene->numObjects; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
}

// TODO: registers.
void DrawRiderOnDolphinNight(void) {
    s16 i;
    s16 j;
    s16 firstMtx;
    DisplayList* dl;

    CurJetSkiQv = &JetSkis[DrawJetSkiCharIdx].qvStructs[0];
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    firstMtx = DrawJetSkiCharIdx * 20;
    for (i = 0; i < 2; i++) {
        if (JetSkiLod0ObjBoneIdx[i] != -1) {
            GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + JetSkiLod0ObjBoneIdx[i]],
                            GXPosMtxIds[i]);
            GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + JetSkiLod0ObjBoneIdx[i]],
                               GXPosMtxIds[i]);
            MTXMul(JetSkiSpecTexMtx, JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + JetSkiLod0ObjBoneIdx[i]],
                   JetSkiPartSpecTexMtxs[i]);
        } else {
            GXLoadPosMtxImm(CurViewMtx, GX_PNMTX0);
            GXLoadNrmMtxImm3x3(ViewNrmMtxPerWindow[DrawJetSkiCharIdx], GX_PNMTX0);
            MTXMul(JetSkiSpecTexMtx, ViewNrmMtxPerWindow[DrawJetSkiCharIdx], JetSkiPartSpecTexMtxs[i]);
        }
    }
    for (i = 0; i < 2; i++) {
        // In the first-person view of the replay, only the handlebars
        if (!(EndOfRacePhase == 3 && DrawJetSkiCharIdx == 0 && CurrentShots[0].hideTargetModelMaybe &&
              JetSkiLod0ObjBoneIdx[i] != 17 && JetSkiLod0ObjBoneIdx[i] != 18 && JetSkiLod0ObjBoneIdx[i] != 19)) {
            DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
            dl = &DrawJetSkiCurGeom->setup;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXLoadTexMtxImm(JetSkiPartSpecTexMtxs[i], GX_TEXMTX6, GX_MTX2x4);
            for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
                dl = DrawJetSkiCurGeom->subMeshes[j].dl;
                GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
                GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
            }
            if (i == 0) {
                GXSetDrawSync(0xB004);
            }
        }
    }
    CurJetSkiQv = &AnimalQvStructArray[1];
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    for (i = 0; i < DrawJetSkiScene->numObjects; i++) {
        GXLoadPosMtxImm(RiderDolphin.mtxs[0][i], GXPosMtxIds[i]);
    }
    for (i = 0; i < DrawJetSkiScene->numObjects; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
}

// The dolphin, and the rider of the close camera in lod 1
void DrawRiderOnDolphinCloseCam(void) {
    s16 i;
    s16 j;
    s16 firstMtx;
    DisplayList* dl;
    Mtx texMtx;

    CurJetSkiQv = &AnimalQvStructArray[1];
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    for (i = 0; i < DrawJetSkiScene->numObjects; i++) {
        GXLoadPosMtxImm(RiderDolphin.mtxs[0][i], GXPosMtxIds[i]);
    }
    for (i = 0; i < DrawJetSkiScene->numObjects; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    // Lod 0, then lod 1 over it
    CurJetSkiQv = &JetSkis[DrawJetSkiCharIdx].qvStructs[0];
    firstMtx = DrawJetSkiCharIdx * 20;
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    CurJetSkiQv = &JetSkis[DrawJetSkiCharIdx].qvStructs[1];
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    for (i = 0; i < 10; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
    }
    for (i = 0; i < 6; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        PSMTXConcat(WorldToCourseMapTexMtx, sJetSkiViewPosMtx[DrawJetSkiCharIdx][i], texMtx);
        GXLoadTexMtxImm(texMtx, GX_TEXMTX5, GX_MTX2x4);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    if (JetSkis[DrawJetSkiCharIdx].anim != ANIM_FALLEN && JetSkis[DrawJetSkiCharIdx].anim != ANIM_HOLD_ON &&
        JetSkis[DrawJetSkiCharIdx].diveState != 3) {
        DeferCloseCamRiderPerWindow[PlayerWindowToRender] = TRUE;
        return;
    }
    JetSkiMatColor.a = 0x80;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    for (i = 6; i < 8; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    JetSkiMatColor.a = 0x60;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    for (i = 8; i < 10; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    JetSkiMatColor.a = 0x40;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    firstMtx = DrawJetSkiCharIdx * 20;
    for (i = 10; i < 17; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
    }
    for (i = 10; i < 17; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    JetSkiMatColor.a = 0xFF;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
}

void DrawRiderOnDolphinCloseCamNight(void) {
    s16 i;
    s16 j;
    s16 firstMtx;
    DisplayList* dl;

    CurJetSkiQv = &AnimalQvStructArray[1];
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    for (i = 0; i < DrawJetSkiScene->numObjects; i++) {
        GXLoadPosMtxImm(RiderDolphin.mtxs[0][i], GXPosMtxIds[i]);
    }
    for (i = 0; i < DrawJetSkiScene->numObjects; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    // Lod 0, then lod 1 over it
    CurJetSkiQv = &JetSkis[DrawJetSkiCharIdx].qvStructs[0];
    firstMtx = DrawJetSkiCharIdx * 20;
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    CurJetSkiQv = &JetSkis[DrawJetSkiCharIdx].qvStructs[1];
    DrawJetSkiScene = CurScenePtr = CurJetSkiQv->scenePtr;
    CurTexPalette = CurJetSkiQv->texPalette;
    for (i = 0; i < 10; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i]);
    }
    for (i = 0; i < 6; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    if (JetSkis[DrawJetSkiCharIdx].anim != ANIM_FALLEN && JetSkis[DrawJetSkiCharIdx].anim != ANIM_HOLD_ON &&
        JetSkis[DrawJetSkiCharIdx].diveState != 3) {
        DeferCloseCamRiderPerWindow[PlayerWindowToRender] = TRUE;
        return;
    }
    JetSkiMatColor.a = 0x80;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    for (i = 6; i < 8; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    JetSkiMatColor.a = 0x60;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    for (i = 8; i < 10; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    JetSkiMatColor.a = 0x40;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
    firstMtx = DrawJetSkiCharIdx * 20;
    for (i = 10; i < 17; i++) {
        GXLoadPosMtxImm(JetSkiPartModelViewMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
        GXLoadNrmMtxImm3x3(JetSkiPartNrmMtxsPerWindow[PlayerWindowToRender][firstMtx + i], GXPosMtxIds[i % 10]);
    }
    for (i = 10; i < 17; i++) {
        DrawJetSkiCurGeom = (GeomStruct*)DrawJetSkiScene->objectPtrArray[i];
        dl = &DrawJetSkiCurGeom->setup;
        GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
        for (j = 0; j < DrawJetSkiCurGeom->numSubMeshes; j++) {
            dl = DrawJetSkiCurGeom->subMeshes[j].dl;
            GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXCallDisplayList(DrawJetSkiCurGeom->subMeshes[j].dl->data, DrawJetSkiCurGeom->subMeshes[j].dl->size);
        }
    }
    JetSkiMatColor.a = 0xFF;
    GXSetChanMatColor(GX_COLOR0A0, JetSkiMatColor);
}
