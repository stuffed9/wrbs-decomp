#include <dolphin.h>
#include <charPipeline/texPalette.h>
#include <math.h>
#include <musyx.h>
#include <stdlib.h>
#include "placeholder.h"
#include <wr/buoy.h>
#include <wr/camera.h>
#include <wr/course.h>
#include <wr/filecontents.h>
#include <wr/jetski.h>
#include <wr/particle.h>
#include <wr/ptclObj.h>
#include <wr/quickview.h>
#include <wr/qvstruct.h>
#include <wr/racecontext.h>
#include <wr/scene.h>
#include <wr/soundstack.h>
#include <wr/weatherparams.h>
#include <wr/wrAmbientSfx.h>
#include <wr/wrSound.h>
#include <wr/wrViewport.h>
#include <wr/wrWeather.h>

// Weather: the sky dome, fog and colors that change with the laps, lightning, the sun's lens flare and the mist.

#define M_PI 3.14159265358979323846

extern s16 CourseId;
extern s16 CourseDifficulty;
extern s16 NumBuoys;
extern s16 NumHumanPlayers;
extern s16 PlayerWindowToRender;
extern s16 IsDrawingReflection;
extern s16 KeepCourseDataLoadedMaybe;
extern s16 TransitionStateMaybe;
extern s16 CurrentWaterLevel;
extern s32 NextGameState;
extern volatile OSHeapHandle __OSCurrHeap;
extern GXRenderModeObj* pRenderMode;
extern FileContents courseEnvFileContents[];
extern TEXPalettePtr CurTexPalette;
extern Scene* CurScenePtr;
extern u32 GXPosMtxIds[];
extern Buoy TrackBuoyArray[];
extern JetSki JetSkis[];
extern RaceContext RaceContexts[];
extern Camera Cameras[];
extern Mtx CurViewMtx;
extern GXColor WhiteColor;
extern GXColor WeatherClearColor; // copy clear color
extern TEXPalettePtr ProjectedOverlayTexPalette;
extern TEXPalettePtr WeatherWaterTexPalette;
extern WindowViewport* CurWindowViewports;
extern f32 (*MistPositionsPerCourse[])[3];
extern u8 MistCountPerCourse[];

static void UpdateLightning(void);
static void ComputeOneOverDistToVert(S16Vec* verts, int numVerts, u32 refVert, f32* dists);
static void DrawQvBillboardObject(PtclObj* obj, Mtx view, Mtx model);
static void DrawFullscreenFlash(u8 alpha);
static void DrawBlinkingRedSkyLights(u8 alpha);
static void DrawLightningBolt(u8 alpha);
static void DrawLightningBoltQuad(void);
static void DrawLightningBolt_800e1698(void);
static void DrawSunLensFlare(void);
static void DrawAspenLakeMistMaybe(u8 alpha);
static void DrawFishSplashes_800e2060(u8 alpha);

static u8 EmbeddedWeatherParticleTexPalette[0x4A2A0] ATTRIBUTE_ALIGN(32) = {
#include "assets/EmbeddedWeatherParticleTexPalette.inc"
};

// Where lightning can strike, per course. y == -1 means that there is no strike there.
static Vec LightningStrikes0[4] = { { 0.0f, -1.0f, 0.0f }, { 0.0f, -1.0f, 0.0f }, { 0.0f, -1.0f, 0.0f }, { 0.0f, -1.0f, 0.0f } };
static Vec LightningStrikes1[4] = { { 0.0f, -1.0f, 0.0f }, { 0.0f, -1.0f, 0.0f }, { 0.0f, -1.0f, 0.0f }, { 0.0f, -1.0f, 0.0f } };
static Vec LightningStrikes2[4] = { { 0.0f, -1.0f, 0.0f }, { 0.0f, -1.0f, 0.0f }, { 0.0f, -1.0f, 0.0f }, { 0.0f, -1.0f, 0.0f } };
static Vec LightningStrikes3[4] = {
    { 2702.822f, 0.0f, 2302.278f },
    { -3633.572f, 0.0f, -5712.522f },
    { 4604.775f, 0.0f, 5192.012f },
    { -4600.989f, 0.0f, 5817.0f },
};
static Vec LightningStrikes4[4] = {
    { 210.207f, 0.0f, 4725.795f },
    { -3910.035f, 0.0f, 5209.924f },
    { -3307.0f, 0.0f, -3402.0f },
    { 6516.554f, 0.0f, 3772.924f },
};
static Vec LightningStrikes5[4] = { { 0.0f, -1.0f, 0.0f }, { 0.0f, -1.0f, 0.0f }, { 0.0f, -1.0f, 0.0f }, { 0.0f, -1.0f, 0.0f } };
static Vec LightningStrikes6[4] = { { 0.0f, -1.0f, 0.0f }, { 0.0f, -1.0f, 0.0f }, { 0.0f, -1.0f, 0.0f }, { 0.0f, -1.0f, 0.0f } };
static Vec LightningStrikes7[4] = {
    { 637.085f, 0.0f, -4520.906f },
    { -2581.05f, 0.0f, -1076.493f },
    { -699.794f, 0.0f, 4909.695f },
    { 3426.394f, 0.0f, -7068.49f },
};
static Vec LightningStrikes8[4] = { { 0.0f, -1.0f, 0.0f }, { 0.0f, -1.0f, 0.0f }, { 0.0f, -1.0f, 0.0f }, { 0.0f, -1.0f, 0.0f } };
static Vec LightningStrikes9[4] = { { 0.0f, -1.0f, 0.0f }, { 0.0f, -1.0f, 0.0f }, { 0.0f, -1.0f, 0.0f }, { 0.0f, -1.0f, 0.0f } };
static Vec* LightningStrikes[10] = {
    LightningStrikes0, LightningStrikes1, LightningStrikes2, LightningStrikes3, LightningStrikes4,
    LightningStrikes5, LightningStrikes6, LightningStrikes7, LightningStrikes8, LightningStrikes9,
};

// What each sky has, by CurWeatherParams->skyId.
// The indices that the code reads: 0 base dome, 2 second dome layer, 3 layers 3 to 8, 9 flashes, 15 rotating layers, 23 sun sprites, 24 sun.
static u8 SkyFeatures0[0x1C] = { 1, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0 };
static u8 SkyFeatures1[0x1C] = { 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0 };
static u8 SkyFeatures2[0x1C] = { 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0 };
static u8 SkyFeatures3[0x1C] = { 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0 };
static u8 SkyFeatures4[0x1C] = { 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0 };
static u8 SkyFeatures5[0x1C] = { 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0 };
static u8 SkyFeatures6[0x1C] = { 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0 };
static u8 SkyFeatures7[0x1C] = { 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0 };
static u8 SkyFeatures8[0x1C] = { 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0 };
static u8 SkyFeatures9[0x1C] = { 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0 };
static u8 SkyFeatures10[0x1C] = { 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0 };
static u8* SkyFeatures[11] = {
    SkyFeatures0, SkyFeatures1, SkyFeatures2, SkyFeatures3, SkyFeatures4, SkyFeatures5,
    SkyFeatures6, SkyFeatures7, SkyFeatures8, SkyFeatures9, SkyFeatures10,
};

// In which laps something happens. Indexed by WeatherParams.*LapTableIdx, then by lap.
static u8 LapEnableTables[6][4] = {
    { 0, 0, 0, 0 }, { 1, 1, 1, 1 }, { 0, 0, 1, 1 }, { 0, 0, 0, 1 }, { 1, 1, 0, 0 }, { 1, 1, 1, 0 },
};

// The sun's lens flare: the position of each sprite along the line through the screen's center, its scale and color
static f32 SunFlareDists[7] = { 0.0f, 0.25f, 0.48f, 0.64f, 0.75f, 1.25f, 1.75f };
static f32 SunFlareScales[7] = { 15.0f, 2.0f, 6.0f, 6.0f, 4.0f, 4.0f, 4.0f };
static GXColor SunFlareColors[7] = {
    { 0xFF, 0xF7, 0x98, 0xFF }, { 0xFE, 0xFF, 0xF3, 0xFF }, { 0xFF, 0xF7, 0x98, 0xFF }, { 0xFF, 0xD8, 0xC5, 0xFF },
    { 0xFF, 0xF7, 0x98, 0xFF }, { 0xFF, 0xF7, 0x98, 0xFF }, { 0xFF, 0xF7, 0x98, 0xFF },
};

// Globals are laid out in reverse declaration order.
s32 WeatherBinARAMAddr;
WeatherParams* CurWeatherParams;
ParticleSystem* WeatherParticleSystem;
f32 RaceProgress; // overall progress of the race, 0 to 1
f32 FogStartZ;
f32 FogEndZ;
u8 RainAlphas[8]; // the rain's tail r, g, b, a, then its head's, as alphas
s16 LightningStrikeAlpha;
s32 CurFogType;
u8 LightningBoltFlipU;
s16 LightningBoltRand;
f32 LightningFlashIntensity;
u8 LightningBoltType;
s16 LightningBoltAlpha;
u8 LightningStrikeTexIdx;
u8 LightningStrikeLap;
u8 LightningStrikeIdx;
u8 LightningStrikeTriggered;
u16 LightningBoltTimer;
s16 DomeFlashAlpha[2];
u8 DomeFlashCountdown[2];
u8 DomeFlashStep[2];
u8 DomeFlashPatternIdx[2];
u16 DomeFlashTimer[2];
f32 WeatherTime;
s16 SkyRedLightAlphaStep;
s16 SkyRedLightAlpha;
f32 SkyRotatingLayerAngle;
u8 SmthAlphaMaybe;
s32 lbl_80691B7C;
s32 WeatherFromLapIdx;
f32 WeatherLapProgress;
s32 WeatherPrevLap;
s32 DomeColorBlendEnabled;
GXColor* DomeVtxColors;
GXColor* DomeTargetVtxColors;
TEXPalettePtr WeatherTexPalette;

GXColor FogColor = { 0xFF, 0xFF, 0xFF, 0x00 };
GXColor JetSkiLight0Color[2] = { { 0xFF, 0xFF, 0xFF, 0xFF }, { 0xFF, 0xFF, 0xFF, 0xFF } };
GXColor JetSkiAmbientColor = { 0xFF, 0xFF, 0xFF, 0xFF };
GXColor JetSkiMatColor = { 0xFF, 0xFF, 0xFF, 0xFF };

static u8 DomeFlashPattern0[8] = { 5, 2, 2, 5, 3, 4, 0, 0 };
static u8 DomeFlashPattern1[8] = { 7, 2, 2, 3, 3, 6, 4, 2 };
static u8* DomeFlashPatterns[2] = { DomeFlashPattern0, DomeFlashPattern1 };
static u8 SunFlareTexIdx[8] = { 3, 2, 1, 0, 1, 0, 2, 0 };
static u8 SunFlareTexCoords[8] = { 0, 0, 0, 1, 1, 1, 1, 0 };
static u8 LightningTexCoords[8] = { 0, 0, 0, 1, 1, 1, 1, 0 };
static u8 MistTexCoords[8] = { 0, 0, 0, 1, 1, 1, 1, 0 };
static u8 FishSplashTexCoords[8] ATTRIBUTE_ALIGN(32) = { 0, 0, 0, 1, 1, 1, 1, 0 };

static WeatherParams WeatherParamsBuffer;
static GXTexObj WeatherTexObjs[15];
static QvStruct WeatherDomeQvStruct;
static GXColor DomeOrigVtxColors[61];
static f32 DomeVtxDists[61];
static u32 SunVisible[4];
static Vec SunPosition;
Vec SunDirection;
Vec WeatherWind;
S16Vec LightningBoltVerts[4];

void InitWeatherParticleTextures(void) {
    int i;

    WeatherTexPalette = (TEXPalettePtr)EmbeddedWeatherParticleTexPalette;
    UnpackTexPalette(WeatherTexPalette);
    if (WeatherTexPalette->numDescriptors < 15) {
        OSPanic(__FILE__, 500, "blah.tpl doesn't contain enough textures!\n");
    }
    for (i = 0; i < 15; i++) {
        TEXGetGXTexObjFromPalette(WeatherTexPalette, &WeatherTexObjs[i], i);
    }
}

void LoadWeatherParamsFromARAM(s32 course, s32 weather) {
    u32 offset;

    if (NextGameState == 10) {
        weather = 21;
    }
    if (KeepCourseDataLoadedMaybe == 0) {
        offset = (weather + (course << 5)) << 9;
        DCInvalidateRange(&WeatherParamsBuffer, sizeof(WeatherParams));
        ARStartDMA(ARAM_DIR_ARAM_TO_MRAM, (u32)&WeatherParamsBuffer, WeatherBinARAMAddr + offset, sizeof(WeatherParams));
        while (ARGetDMAStatus() != 0) {
        }
    }
    CurWeatherParams = &WeatherParamsBuffer;
}

static GXFogType FogTypes[6] = { GX_FOG_NONE, GX_FOG_LIN, GX_FOG_EXP, GX_FOG_EXP2, GX_FOG_REVEXP, GX_FOG_REVEXP2 };

// fabricated: its pointer parameter is the 4-byte object under SetWeather's two GXColor argument copies
static inline void SetSunPosition(Vec* pos) {
    SunPosition = *pos;
    PSVECNormalize(&SunPosition, &SunDirection);
}

void SetWeather(s16 course, s16 weather) {
    Vec pos;
    Vec params;
    u32* offsets;
    int i;
    f32 tmp;
    f32 fog;
    u32 offs0;
    u32 offs1;
    u32 offs2;
    u32 offs3;
    PAD_STACK(0x10);

    if (KeepCourseDataLoadedMaybe == 0) {
        if (CourseId == 3 && NextGameState == 10) {
            CurWeatherParams->skyId = 10;
        }
        tmp = CurWeatherParams->jetSkiLight0Pos.y;
        CurWeatherParams->jetSkiLight0Pos.y = CurWeatherParams->jetSkiLight0Pos.z;
        CurWeatherParams->jetSkiLight0Pos.z = -tmp;
        tmp = CurWeatherParams->jetSkiLight1Pos.y;
        CurWeatherParams->jetSkiLight1Pos.y = CurWeatherParams->jetSkiLight1Pos.z;
        CurWeatherParams->jetSkiLight1Pos.z = -tmp;
        tmp = CurWeatherParams->windStart.y;
        CurWeatherParams->windStart.y = CurWeatherParams->windStart.z;
        CurWeatherParams->windStart.z = -tmp;
        tmp = CurWeatherParams->windEnd.y;
        CurWeatherParams->windEnd.y = CurWeatherParams->windEnd.z;
        CurWeatherParams->windEnd.z = -tmp;
        CurFogType = FogTypes[CurWeatherParams->fogType];
        QvLoadMode = 0;
        offsets = (u32*)courseEnvFileContents[1].addr + 1;
        offs0 = *offsets++;
        offs1 = *offsets++;
        offs2 = *offsets++;
        offs3 = *offsets;
        WeatherDomeQvStruct.scenePtr = (Scene*)((u8*)courseEnvFileContents[1].addr + offs0);
        WeatherDomeQvStruct.sceneSizeBytes = offs1 - offs0;
        WeatherDomeQvStruct.texPalette = (TEXPalettePtr)((u8*)courseEnvFileContents[1].addr + offs1);
        UnpackTexPalette(WeatherDomeQvStruct.texPalette);
        WeatherWaterTexPalette = (TEXPalettePtr)((u8*)courseEnvFileContents[1].addr + offs2);
        UnpackTexPalette(WeatherWaterTexPalette);
        ProjectedOverlayTexPalette = (TEXPalettePtr)((u8*)courseEnvFileContents[1].addr + offs3);
        UnpackTexPalette(ProjectedOverlayTexPalette);
        if (QvInitDynamicNODVDLOAD(&WeatherDomeQvStruct) < 0) {
            OSPanic(__FILE__, 722, "SetWeather: error loading weather dome\n");
        }
        DomeColorBlendEnabled = 0;
        if (CurWeatherParams->domeColorRefVertex != 0) {
            Scene* scene;
            GeomStruct* dome;
            int numVerts;
            int numColors;

            CurWeatherParams->domeColorRefVertex--;
            DomeColorBlendEnabled = 1;
            scene = WeatherDomeQvStruct.scenePtr;
            dome = (GeomStruct*)scene->objectPtrArray[0];
            numVerts = dome->numVerts;
            ComputeOneOverDistToVert(dome->verts.s16, numVerts, CurWeatherParams->domeColorRefVertex, DomeVtxDists);
            DomeVtxColors = dome->clr[0].data;
            numColors = dome->clr[0].count;
            for (i = 0; i < numColors; i++) {
                DomeOrigVtxColors[i] = DomeVtxColors[i];
            }
            DomeTargetVtxColors = ((GeomStruct*)scene->objectPtrArray[1])->clr[0].data;
        }
        WeatherParticleSystem = NULL;
        if (CurWeatherParams->particleType != 0 && CurWeatherParams->particleType != 6) {
            WeatherParticleSystem = PSCreate(PSDescriptorsByType[CurWeatherParams->particleType], &pos, &params);
            WeatherParticleSystem->drawFraction = CurWeatherParams->particleDensityPerLap[0];
            if (CurWeatherParams->particleType == 1) {
                StartRainSfxLoop();
            }
        }
        if (CourseId == 4 && CurWeatherParams->skyId == 3 && CourseDifficulty == 1) {
            LightningStrikeIdx = 2;
        } else {
            LightningStrikeIdx = rand() & 3;
            if (CourseId == 4 && LightningStrikeIdx == 2) {
                LightningStrikeIdx = 0;
            }
        }
        LightningStrikeTexIdx = (rand() & 3) + 6;
        LightningStrikeLap = CurWeatherParams->lightningBoltLap;
    }
    SetWeatherSoundParams(CurWeatherParams->soundParams);
    CurWeatherParams->fogType = CurFogType;
    if (CurWeatherParams->fogType != 0) {
        fog = CurWeatherParams->fogStartPerLap[0];
        FogStartZ = (1.0f - fog) * Cameras[PlayerWindowToRender].nearZ + fog * Cameras[PlayerWindowToRender].farZ;
        fog = CurWeatherParams->fogEndPerLap[0];
        FogEndZ = (1.0f - fog) * Cameras[PlayerWindowToRender].nearZ + fog * Cameras[PlayerWindowToRender].farZ;
        FogColor.r = CurWeatherParams->fogColorPerLap[0].r;
        FogColor.g = CurWeatherParams->fogColorPerLap[0].g;
        FogColor.b = CurWeatherParams->fogColorPerLap[0].b;
    }
    WhiteColor = CurWeatherParams->ambientColorPerLap[0];
    WhiteColor.a = 0xFF;
    GXSetChanAmbColor(GX_COLOR0A0, WhiteColor);
    LightningStrikeTriggered = 0;
    WeatherPrevLap = 1;
    WeatherLapProgress = 0.0f;
    WeatherFromLapIdx = 0;
    lbl_80691B7C = 0;
    RaceProgress = 0.0f;
    LightningBoltTimer = (u8)rand() + 0x100;
    LightningBoltAlpha = 0;
    LightningBoltType = rand() & 3;
    SkyRotatingLayerAngle = 0.0f;
    SkyRedLightAlpha = 0;
    SkyRedLightAlphaStep = 8;
    WeatherTime = 0.0f;
    JetSkiLight0Color[0].r = CurWeatherParams->jetSkiLight0Color[0].r;
    JetSkiLight0Color[0].g = CurWeatherParams->jetSkiLight0Color[0].g;
    JetSkiLight0Color[0].b = CurWeatherParams->jetSkiLight0Color[0].b;
    JetSkiLight0Color[1].r = CurWeatherParams->jetSkiLight1Color[0].r;
    JetSkiLight0Color[1].g = CurWeatherParams->jetSkiLight1Color[0].g;
    JetSkiLight0Color[1].b = CurWeatherParams->jetSkiLight1Color[0].b;
    JetSkiAmbientColor.r = CurWeatherParams->jetSkiAmbientColor[0].r;
    JetSkiAmbientColor.g = CurWeatherParams->jetSkiAmbientColor[0].g;
    JetSkiAmbientColor.b = CurWeatherParams->jetSkiAmbientColor[0].b;
    JetSkiMatColor.r = CurWeatherParams->jetSkiMatColor[0].r;
    JetSkiMatColor.g = CurWeatherParams->jetSkiMatColor[0].g;
    JetSkiMatColor.b = CurWeatherParams->jetSkiMatColor[0].b;
    WeatherClearColor.r = CurWeatherParams->clearColor[0].r;
    WeatherClearColor.g = CurWeatherParams->clearColor[0].g;
    WeatherClearColor.b = CurWeatherParams->clearColor[0].b;
    ((GeomStruct*)WeatherDomeQvStruct.scenePtr->objectPtrArray[2])->texAnimTimer = 0;
    for (i = 0; i < 2; i++) {
        DomeFlashTimer[i] = rand() & 0x7F;
        DomeFlashPatternIdx[i] = (u8)i;
        DomeFlashStep[i] = 0;
    }
    SetSunPosition(&((PtclObj*)WeatherDomeQvStruct.scenePtr->objectPtrArray[23])->particles[0].position);
    WeatherClearColor = CurWeatherParams->clearColor[0];
    GXSetCopyClear(WeatherClearColor, 0xFFFFFF);
}

static S16Vec SunFlareVerts[4] = { { -10, -10, -100 }, { -10, 10, -100 }, { 10, 10, -100 }, { 10, -10, -100 } };
// TODO: unused here; a 640x480 screen quad, probably for a stripped function
static S16Vec ScreenQuadVerts[4] = { { 0, 0, -100 }, { 0, 480, -100 }, { 640, 480, -100 }, { 640, 0, -100 } };
static Vec2 LightningBoltSizes[4] = { { 150.0f, 1000.0f }, { 150.0f, 1000.0f }, { 150.0f, 1000.0f }, { 1200.0f, 500.0f } };
static GXColor LightningBoltColors[4] = { { 0xFF, 0xFF, 0xFF, 0xFF }, { 0xFF, 0xFF, 0xFF, 0xFF }, { 0xFF, 0xFF, 0xFF, 0xFF }, { 0xFF, 0xFF, 0xFF, 0xFF } };
static S16Vec LightningStrikeVerts[4] = { { -100, 1000, 0 }, { -100, -1000, 0 }, { 100, -1000, 0 }, { 100, 1000, 0 } };
static GXColor LightningStrikeColors[4] = { { 0xFF, 0xFF, 0xFF, 0xFF }, { 0xFF, 0xFF, 0xFF, 0xFF }, { 0xFF, 0xFF, 0xFF, 0xFF }, { 0xFF, 0xFF, 0xFF, 0xFF } };
static S16Vec MistVerts[4] = { { -250, 200, 0 }, { -250, -100, 0 }, { 250, -100, 0 }, { 250, 200, 0 } };
static s32 RedSkyLightCounts[10] = { 0, 0, 5, 0, 0, 0, 0, 0, 0, 0 };
static Vec RedSkyLights2[5] = {
    { -260.781f, 559.85f, -2849.19f },
    { 941.83f, 505.281f, 2638.594f },
    { 2586.697f, 118.952f, -1045.763f },
    { -1103.449f, 298.269f, -2616.663f },
    { -779.64f, 596.624f, -2694.173f },
};
static Vec* RedSkyLightPositions[10] = { NULL, NULL, RedSkyLights2, NULL, NULL, NULL, NULL, NULL, NULL, NULL };
// TODO: the first quad is unused here, probably for a stripped function
static Vec FishSplashVerts[2][4] ATTRIBUTE_ALIGN(32) = {
    {
        { 4863.167f, 3062.348f, 4138.118f },
        { 4863.167f, -255.48f, 4138.118f },
        { 5775.328f, -255.48f, 11567.07f },
        { 5775.328f, 3062.348f, 11567.07f },
    },
    {
        { 5024.909f, 3062.348f, 4513.673f },
        { 5024.909f, -255.48f, 4513.673f },
        { 5483.062f, -255.48f, 7498.027f },
        { 5483.062f, 3062.348f, 7498.027f },
    },
};

void FreeCourseWeatherData(void) {
    FreeAllParticleSystems();
    if (courseEnvFileContents[1].addr != NULL) {
        OSFreeToHeap(__OSCurrHeap, courseEnvFileContents[1].addr);
    }
    courseEnvFileContents[1].addr = NULL;
    if (WeatherDomeQvStruct.setupDLListP != NULL) {
        OSFreeToHeap(__OSCurrHeap, WeatherDomeQvStruct.setupDLListP);
    }
    memset(&WeatherDomeQvStruct, 0, sizeof(QvStruct));
    EndRainSfxLoop();
}

#define BLEND_U8(a, b) ((u8)(((u32)((invT * ((a) << 8)) + (t * ((b) << 8)))) >> 16))
#define LERP_U8(a, b) ((u8)(0.5f + (((f32)(a) * inv) + ((f32)(b) * RaceProgress))))

void UpdateWeatherByLapProgress(void) {
    Vec buoyDelta;
    Vec toJetSki;
    Vec proj;
    Vec dir;
    f32 progress;
    f32 invProgress;
    f32 inv;
    f32 fog;
    f32 blend;
    f32 amount;
    s32 lap;
    s32 nextLap;
    u32 t;
    u32 invT;
    s32 i;
    s32 j;
    GeomStruct* geom;
    s32 buoy;
    s32 prevBuoy;
    u32 vt;
    u32 invVt;
    WeatherParams* p;
    AnimatedMaterial* mat;
    s32 maxTime;
    PAD_STACK(8);

    if (TransitionStateMaybe != -1) {
        return;
    }
    if (NumBuoys < 2) {
        UpdateParticleSystems();
        UpdateLightning();
        if (CurWeatherParams->skyId == 10) {
            geom = (GeomStruct*)WeatherDomeQvStruct.scenePtr->objectPtrArray[19];
            geom->texAnimTimer = (geom->texAnimTimer + 16) % 57600;
        }
        if (WeatherParticleSystem != NULL && CurWeatherParams->particleType == 1) {
            UpdateBackgroundLoopSfxMaybe_8003cd84(WeatherParticleSystem->drawFraction);
        }
        return;
    }

    p = CurWeatherParams;
    progress = 0.0f;
    if (RaceContexts[0].currentLap > 0) {
        buoy = RaceContexts[0].nextBuoy;
        if (buoy == 1 && TrackBuoyArray[0].forwardDirXZ.x * JetSkis[0].position.x + TrackBuoyArray[0].forwardDirXZ.y * JetSkis[0].position.z + TrackBuoyArray[0].forwardPlaneD < progress) {
            buoy = 0;
        }
        if (buoy != 0) {
            prevBuoy = buoy - 1;
        } else {
            prevBuoy = NumBuoys - 1;
        }
        if (RaceContexts[0].currentLap > WeatherPrevLap) {
            WeatherLapProgress = 0.0f;
        }
        buoyDelta.x = TrackBuoyArray[buoy].position.x - TrackBuoyArray[prevBuoy].position.x;
        buoyDelta.y = 0.0f;
        buoyDelta.z = TrackBuoyArray[buoy].position.z - TrackBuoyArray[prevBuoy].position.z;
        toJetSki.x = JetSkis[0].position.x - TrackBuoyArray[prevBuoy].position.x;
        toJetSki.y = 0.0f;
        toJetSki.z = JetSkis[0].position.z - TrackBuoyArray[prevBuoy].position.z;
        PSVECNormalize(&buoyDelta, &dir);
        PSVECScale(&dir, &proj, PSVECDotProduct(&dir, &toJetSki));
        if (0.0f != buoyDelta.x) {
            progress = ((f32)prevBuoy + (proj.x / buoyDelta.x)) / (f32)NumBuoys;
        } else {
            progress = ((f32)prevBuoy + (proj.z / buoyDelta.z)) / (f32)NumBuoys;
        }
        if (WeatherLapProgress > progress || RaceContexts[0].currentLapForBuoys < RaceContexts[0].currentLap || progress - WeatherLapProgress > 0.5f) {
            progress = WeatherLapProgress;
        }
        WeatherLapProgress = progress;
    }

    i = RaceContexts[0].currentLap - 1;
    if (i < 0) {
        lap = 0;
    } else {
        lap = i;
    }
    if (RaceContexts[0].currentLap < 4) {
        nextLap = RaceContexts[0].currentLap;
    } else {
        nextLap = 3;
    }
    WeatherPrevLap = RaceContexts[0].currentLap;
    if (lap < WeatherFromLapIdx) {
        progress = 0.0f;
        lap = WeatherFromLapIdx;
        nextLap = WeatherFromLapIdx + 1;
    }
    if (progress > 1.0f) {
        progress = 1.0f;
    }
    invProgress = 1.0f - progress;
    t = 256.0f * progress;
    invT = 0x100 - t;

    WhiteColor.r = BLEND_U8(p->ambientColorPerLap[lap].r, p->ambientColorPerLap[nextLap].r);
    WhiteColor.g = BLEND_U8(p->ambientColorPerLap[lap].g, p->ambientColorPerLap[nextLap].g);
    WhiteColor.b = BLEND_U8(p->ambientColorPerLap[lap].b, p->ambientColorPerLap[nextLap].b);
    GXSetChanAmbColor(GX_COLOR0A0, WhiteColor);

    if (p->fogType != 0) {
        FogColor.r = BLEND_U8(p->fogColorPerLap[lap].r, p->fogColorPerLap[nextLap].r);
        FogColor.g = BLEND_U8(p->fogColorPerLap[lap].g, p->fogColorPerLap[nextLap].g);
        FogColor.b = BLEND_U8(p->fogColorPerLap[lap].b, p->fogColorPerLap[nextLap].b);
        fog = invProgress * p->fogStartPerLap[lap] + progress * p->fogStartPerLap[nextLap];
        FogStartZ = (1.0f - fog) * Cameras[0].nearZ + fog * Cameras[0].farZ;
        fog = invProgress * p->fogEndPerLap[lap] + progress * p->fogEndPerLap[nextLap];
        FogEndZ = (1.0f - fog) * Cameras[0].nearZ + fog * Cameras[0].farZ;
        p->fogType = FogStartZ != FogEndZ ? p->fogType : 0;
    }

    if (WeatherParticleSystem != NULL) {
        WeatherParticleSystem->drawFraction = invProgress * p->particleDensityPerLap[lap] + p->particleDensityPerLap[nextLap] * progress;
        if (CurWeatherParams->particleType == 1) {
            UpdateBackgroundLoopSfxMaybe_8003cd84(WeatherParticleSystem->drawFraction);
        }
    }
    UpdateParticleSystems();
    SkyRotatingLayerAngle += p->skyRotationSpeed;

    if (DomeColorBlendEnabled != 0) {
        blend = invProgress * p->domeColorBlendPerLap[lap] + progress * p->domeColorBlendPerLap[nextLap];

        for (j = 0; j < 61; j++) {
            amount = blend + DomeVtxDists[j];
            amount = amount < 0.0f ? 0.0f : (amount > 1.0f ? 1.0f : amount);
            vt = 256.0f * amount;
            invVt = 0x100 - vt;
            DomeVtxColors[j].r = (invVt * DomeOrigVtxColors[j].r + vt * DomeTargetVtxColors[j].r) >> 8;
            DomeVtxColors[j].g = (invVt * DomeOrigVtxColors[j].g + vt * DomeTargetVtxColors[j].g) >> 8;
            DomeVtxColors[j].b = (invVt * DomeOrigVtxColors[j].b + vt * DomeTargetVtxColors[j].b) >> 8;
        }
        DCStoreRange(DomeVtxColors, 61 * sizeof(GXColor));
    }
    WeatherFromLapIdx = lap;

    geom = (GeomStruct*)WeatherDomeQvStruct.scenePtr->objectPtrArray[2];
    mat = (AnimatedMaterial*)WeatherDomeQvStruct.scenePtr->materialArray[geom->subMeshes[0].materialIdx];
    maxTime = mat->keys[mat->numKeys - 1].time[0] * 16;
    geom->texAnimTimer += 16;
    if (geom->texAnimTimer > maxTime) {
        geom->texAnimTimer = maxTime;
    }
    if (CurWeatherParams->skyId == 10) {
        geom = (GeomStruct*)WeatherDomeQvStruct.scenePtr->objectPtrArray[19];
        geom->texAnimTimer = (geom->texAnimTimer + 16) % 57600;
    }

    SmthAlphaMaybe = BLEND_U8(p->envEffectAlphaPerLap[lap], p->envEffectAlphaPerLap[nextLap]);
    RaceProgress = ((f32)lap + progress) / 3.0f;
    if (RaceProgress > 1.0f) {
        RaceProgress = 1.0f;
    }
    inv = 1.0f - RaceProgress;
    RainAlphas[0] = LERP_U8(p->rainTailAlphas[0].r, p->rainTailAlphas[1].r);
    RainAlphas[1] = LERP_U8(p->rainTailAlphas[0].g, p->rainTailAlphas[1].g);
    RainAlphas[2] = LERP_U8(p->rainTailAlphas[0].b, p->rainTailAlphas[1].b);
    RainAlphas[3] = LERP_U8(p->rainTailAlphas[0].a, p->rainTailAlphas[1].a);
    RainAlphas[4] = LERP_U8(p->rainHeadAlphas[0].r, p->rainHeadAlphas[1].r);
    RainAlphas[5] = LERP_U8(p->rainHeadAlphas[0].g, p->rainHeadAlphas[1].g);
    RainAlphas[6] = LERP_U8(p->rainHeadAlphas[0].b, p->rainHeadAlphas[1].b);
    RainAlphas[7] = LERP_U8(p->rainHeadAlphas[0].a, p->rainHeadAlphas[1].a);
    WeatherWind.x = p->windStart.x * inv + p->windEnd.x * RaceProgress;
    WeatherWind.y = p->windStart.y * inv + p->windEnd.y * RaceProgress;
    WeatherWind.z = p->windStart.z * inv + p->windEnd.z * RaceProgress;
    JetSkiLight0Color[0].r = LERP_U8(p->jetSkiLight0Color[0].r, p->jetSkiLight0Color[1].r);
    JetSkiLight0Color[0].g = LERP_U8(p->jetSkiLight0Color[0].g, p->jetSkiLight0Color[1].g);
    JetSkiLight0Color[0].b = LERP_U8(p->jetSkiLight0Color[0].b, p->jetSkiLight0Color[1].b);
    JetSkiLight0Color[1].r = LERP_U8(p->jetSkiLight1Color[0].r, p->jetSkiLight1Color[1].r);
    JetSkiLight0Color[1].g = LERP_U8(p->jetSkiLight1Color[0].g, p->jetSkiLight1Color[1].g);
    JetSkiLight0Color[1].b = LERP_U8(p->jetSkiLight1Color[0].b, p->jetSkiLight1Color[1].b);
    JetSkiAmbientColor.r = LERP_U8(p->jetSkiAmbientColor[0].r, p->jetSkiAmbientColor[1].r);
    JetSkiAmbientColor.g = LERP_U8(p->jetSkiAmbientColor[0].g, p->jetSkiAmbientColor[1].g);
    JetSkiAmbientColor.b = LERP_U8(p->jetSkiAmbientColor[0].b, p->jetSkiAmbientColor[1].b);
    JetSkiMatColor.r = LERP_U8(p->jetSkiMatColor[0].r, p->jetSkiMatColor[1].r);
    JetSkiMatColor.g = LERP_U8(p->jetSkiMatColor[0].g, p->jetSkiMatColor[1].g);
    JetSkiMatColor.b = LERP_U8(p->jetSkiMatColor[0].b, p->jetSkiMatColor[1].b);
    WeatherClearColor.r = LERP_U8(p->clearColor[0].r, p->clearColor[1].r);
    WeatherClearColor.g = LERP_U8(p->clearColor[0].g, p->clearColor[1].g);
    WeatherClearColor.b = LERP_U8(p->clearColor[0].b, p->clearColor[1].b);
    UpdateLightning();
    WeatherTime += 0.01f;
    if (CourseId == 2) {
        SkyRedLightAlpha += SkyRedLightAlphaStep;
        if (SkyRedLightAlpha > 0xFF) {
            SkyRedLightAlpha = 0xFF;
            SkyRedLightAlphaStep = -SkyRedLightAlphaStep;
            return;
        }
        if (SkyRedLightAlpha < 0) {
            SkyRedLightAlpha = 0;
            SkyRedLightAlphaStep = -SkyRedLightAlphaStep;
        }
    }
}

static void UpdateLightning(void) {
    int i;

    for (i = 0; i < 2; i++) {
        DomeFlashAlpha[i] -= 0x20;
        if (DomeFlashAlpha[i] < 0) {
            DomeFlashAlpha[i] = 0;
        }
        if (DomeFlashTimer[i] != 0) {
            DomeFlashTimer[i]--;
        } else if (DomeFlashStep[i] == 0) {
            DomeFlashStep[i] = 2;
            DomeFlashCountdown[i] = DomeFlashPatterns[DomeFlashPatternIdx[i]][1];
        } else if (DomeFlashStep[i] == DomeFlashPatterns[DomeFlashPatternIdx[i]][0]) {
            if (SkyFeatures[CurWeatherParams->skyId][9] != 0 && LapEnableTables[CurWeatherParams->domeFlashLapTableIdx][RaceContexts[0].currentLap] != 0 && (u8)rand() >= 0x89) {
                u8 vol = (rand() & 0xF) + 0x70;
                u16 pitch = (rand() & 0x1FF) + 0x1F00;

                SndFXCtrl14(PlaySfx(0x31, vol, 0xFF), 0x84, pitch);
            }
            DomeFlashTimer[i] = CurWeatherParams->lightningIntervalPerLap[RaceContexts[0].currentLap] + (rand() & 0x7F);
            DomeFlashStep[i] = 0;
            DomeFlashAlpha[i] = 0xFF;
        } else {
            if (--DomeFlashCountdown[i] == 0) {
                DomeFlashCountdown[i] = DomeFlashPatterns[DomeFlashPatternIdx[i]][DomeFlashStep[i]];
                DomeFlashStep[i]++;
            }
        }
    }
    if (LightningBoltTimer == 0) {
        if (LightningBoltAlpha == 0) {
            if (LapEnableTables[CurWeatherParams->lightningBoltLapTableIdx][RaceContexts[0].currentLap] != 0) {
                u8 vol = (rand() & 0xF) + 0x60;
                u16 pitch = (rand() & 0x1FF) + 0x1F00;

                SndFXCtrl14(PlaySfx(0x2F, vol, 0xFF), 0x84, pitch);
            }
            LightningFlashIntensity = 0.5f + (rand() & 0xFF) / 1024.0f;
            LightningBoltAlpha = 0xFF;
            LightningBoltType = rand() & 3;
            LightningBoltFlipU ^= 1;
            LightningBoltRand = rand();
        } else {
            LightningBoltAlpha -= 0x15;
            if (LightningBoltAlpha <= 0) {
                LightningBoltTimer = CurWeatherParams->lightningIntervalPerLap[RaceContexts[0].currentLap] + (u8)rand();
                LightningBoltAlpha = 0;
            }
        }
    } else {
        LightningBoltTimer--;
    }
    if (LightningStrikeAlpha != 0) {
        if (LightningStrikeAlpha == 0xFF) {
            u16 pitch = (rand() & 0x1FF) + 0x1F00;

            SndFXCtrl14(PlaySfx(0x2F, 0x7F, 0xFF), 0x84, pitch);
        }
        LightningStrikeAlpha -= 0x10;
        if (LightningStrikeAlpha <= 0) {
            LightningStrikeAlpha = 0;
        }
    }
}

// TODO: the 4 bytes of padding are a guess
void DrawRace_Sky(void) {
    Mtx view;
    Mtx trans;
    Mtx model;
    u8 _[4]; // TODO: unexplained frame space, like PAD_STACK
    Mtx rot;
    Mtx rotView;
    Vec sunDir;
    Vec camDir;
    GXColor flash = { 0xFF, 0xFF, 0xFF, 0xFF };
    GXColor tevColor;
    GXFogAdjTable fogAdj;
    f32 dot;
    u8 skyId;
    u8 savedAlpha;

    GXSetCurrentMtx(GX_PNMTX0);
    if (CurWeatherParams->fogType != 0) {
        WindowViewport* viewport = &CurWindowViewports[PlayerWindowToRender];

        GXInitFogAdjTable(&fogAdj, viewport->width, Cameras[PlayerWindowToRender].projMtx);
        GXSetFogRangeAdj(GX_TRUE, viewport->left + viewport->width / 2.0f, &fogAdj);
    }
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    MTXTrans(trans, Cameras[PlayerWindowToRender].camPos.x, Cameras[PlayerWindowToRender].camPos.y, Cameras[PlayerWindowToRender].camPos.z);
    PSMTXConcat(CurViewMtx, trans, view);
    GXLoadPosMtxImm(view, GX_PNMTX0);
    tevColor = FogColor;
    if (CurWeatherParams->fogType != 0) {
        f32 farZ = Cameras[PlayerWindowToRender].farZ;
        f32 z;
        f32 fog;

        z = farZ < FogStartZ ? FogStartZ : (farZ > FogEndZ ? FogEndZ : farZ);
        fog = 1.0f - powf(2.0f, -8.0f * ((z - FogStartZ) / (FogEndZ - FogStartZ)));
        tevColor.a = 0.5f + 255.0f * fog;
    }
    GXSetTevColor(GX_TEVREG2, tevColor);
    GXSetFog(GX_FOG_NONE, 0.0f, 0.0f, 0.0f, 0.0f, FogColor);
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    GXSetZCompLoc(GX_TRUE);
    if ((CourseId != 2 || IsDrawingReflection == 0) && SkyFeatures[CurWeatherParams->skyId][0] != 0 && CurWeatherParams->drawDomeBase != 0) {
        DrawQvObject(&WeatherDomeQvStruct, 0);
    }
    skyId = CurWeatherParams->skyId;
    if (skyId == 10) {
        DrawQvObjectRange(&WeatherDomeQvStruct, 9, 14);
        if (CourseId == 8) {
            savedAlpha = tevColor.a;
            tevColor.a = 0;
            GXSetTevColor(GX_TEVREG2, tevColor);
            DrawQvObject(&WeatherDomeQvStruct, 19);
            tevColor.a = savedAlpha;
            GXSetTevColor(GX_TEVREG2, tevColor);
        }
    } else if ((skyId == 2 && CourseId == 7) || (skyId == 2 && CourseId == 1)) {
        PtclObj* obj = (PtclObj*)WeatherDomeQvStruct.scenePtr->objectPtrArray[23];

        PSMTXIdentity(model);
        DrawQvBillboardObject(obj, view, model);
    }
    GXSetTevColor(GX_TEVREG2, tevColor);
    if (SkyFeatures[CurWeatherParams->skyId][2] != 0 && CurWeatherParams->drawDomeBase != 0) {
        DrawQvObject(&WeatherDomeQvStruct, 2);
    }
    GXSetTevColor(GX_TEVREG2, tevColor);
    if (SkyFeatures[CurWeatherParams->skyId][3] != 0 && CurWeatherParams->drawDomeLayers3to8 != 0) {
        DrawQvObjectRange(&WeatherDomeQvStruct, 3, 8);
    }
    GXSetTevColor(GX_TEVREG2, tevColor);
    MTXRotRad(rot, 'y', (f32)(M_PI / 180.0) * SkyRotatingLayerAngle);
    PSMTXConcat(view, rot, rotView);
    GXLoadPosMtxImm(rotView, GX_PNMTX0);
    if (SkyFeatures[CurWeatherParams->skyId][15] != 0 && CourseId != 2 && CurWeatherParams->drawDomeLayers3to8 != 0) {
        DrawQvObjectRange(&WeatherDomeQvStruct, 15, 20);
    }
    GXLoadPosMtxImm(view, GX_PNMTX0);
    GXSetTevColor(GX_TEVREG2, tevColor);
    if (SkyFeatures[CurWeatherParams->skyId][24] != 0 && (CourseId != 1 || CurWeatherParams->skyId != 7) && (CourseId != 7 || CurWeatherParams->skyId != 2) && (CourseId != 1 || CurWeatherParams->skyId != 2)) {
        sunDir = SunDirection;
        sunDir.y = 0.0f;
        PSVECNormalize(&sunDir, &sunDir);
        camDir.x = Cameras[PlayerWindowToRender].camForward.x;
        camDir.z = Cameras[PlayerWindowToRender].camForward.z;
        camDir.y = 0.0f;
        PSVECNormalize(&camDir, &camDir);
        dot = sunDir.x * camDir.x + sunDir.z * camDir.z;
        if (dot > 0.0f) {
            f32 scale = 1.5f * (dot * (dot * (dot * dot)));

            if (CourseId != 2) {
                MTXScale(model, scale, scale, 1.0f);
            } else {
                MTXScale(model, 1.0f, 1.0f, 1.0f);
            }
            DrawQvBillboardObject((PtclObj*)WeatherDomeQvStruct.scenePtr->objectPtrArray[24], view, model);
        }
    }
    if (SkyFeatures[CurWeatherParams->skyId][23] != 0 && (CourseId != 1 || CurWeatherParams->skyId != 7) && (CourseId != 7 || CurWeatherParams->skyId != 2) && (CourseId != 1 || CurWeatherParams->skyId != 2)) {
        PtclObj* obj = (PtclObj*)WeatherDomeQvStruct.scenePtr->objectPtrArray[23];

        PSMTXIdentity(model);
        DrawQvBillboardObject(obj, view, model);
    }
    tevColor.a = 0;
    GXSetTevColor(GX_TEVREG2, tevColor);
    {
        u8 hasFlashes = SkyFeatures[CurWeatherParams->skyId][9];

        if (hasFlashes != 0 && LapEnableTables[CurWeatherParams->domeFlashLapTableIdx][RaceContexts[PlayerWindowToRender].currentLap] != 0) {
            GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_REG, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
            if ((DomeFlashTimer[0] == 0 && ((DomeFlashStep[0] - 1) & 1)) || DomeFlashAlpha[0] != 0) {
                if (DomeFlashAlpha[0] != 0) {
                    flash.a = DomeFlashAlpha[0];
                } else {
                    flash.a = 0xFF;
                }
                GXSetChanMatColor(GX_COLOR0A0, flash);
                DrawQvObject(&WeatherDomeQvStruct, 21);
                DrawQvObjectRange(&WeatherDomeQvStruct, 9, 14);
            }
            if ((DomeFlashTimer[1] == 0 && ((DomeFlashStep[1] - 1) & 1)) || DomeFlashAlpha[1] != 0) {
                if (DomeFlashAlpha[1] != 0) {
                    flash.a = DomeFlashAlpha[1];
                } else {
                    flash.a = 0xFF;
                }
                GXSetChanMatColor(GX_COLOR0A0, flash);
                DrawQvObject(&WeatherDomeQvStruct, 22);
                DrawQvObjectRange(&WeatherDomeQvStruct, 9, 14);
            }
            GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
        } else if (hasFlashes == 0 && IsDrawingReflection == 0) {
            DrawBlinkingRedSkyLights(SkyRedLightAlpha);
        }
    }
    if (LightningBoltAlpha != 0 && LapEnableTables[CurWeatherParams->lightningBoltLapTableIdx][RaceContexts[PlayerWindowToRender].currentLap] != 0) {
        DrawLightningBolt(LightningBoltAlpha);
        DrawFullscreenFlash(0.5f + (f32)LightningBoltAlpha * LightningFlashIntensity);
    }
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetFog(CurWeatherParams->fogType, FogStartZ, FogEndZ, Cameras[PlayerWindowToRender].nearZ, Cameras[PlayerWindowToRender].farZ, FogColor);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
}

void DrawEnvironmentEffects(void) {
    if (CourseId == 4 && CurWeatherParams->skyId == 7) {
        DrawFishSplashes_800e2060(SmthAlphaMaybe);
    }
    if (CurWeatherParams->envEffectEnabled != 0 && SmthAlphaMaybe != 0) {
        DrawAspenLakeMistMaybe(SmthAlphaMaybe);
    }
    if (LightningStrikeLap == RaceContexts[PlayerWindowToRender].currentLap) {
        DrawLightningBolt_800e1698();
    }
    DrawParticleSystems();
    if (SkyFeatures[CurWeatherParams->skyId][24] != 0 && CurWeatherParams->fogType == 0 && CourseId != 2 && NumHumanPlayers == 1) {
        DrawSunLensFlare();
    }
    if (LightningStrikeTriggered != 0 && LightningStrikeAlpha != 0) {
        DrawFullscreenFlash(0.5f + 0.75f * (f32)LightningStrikeAlpha);
    }
    GXSetProjection(Cameras[PlayerWindowToRender].projMtx, GX_PERSPECTIVE);
}

static void ComputeOneOverDistToVert(S16Vec* verts, int numVerts, u32 refVert, f32* dists) {
    S16Vec* ref = &verts[refVert];
    f32 maxDist = 0.0f;
    int i;
    int j;
    PAD_STACK(0x10);

    for (i = 0; i < numVerts; i++) {
        f32 fx;
        f32 fy;
        f32 fz;

        dists[i] = 0.0f;
        fx = verts[i].x - ref->x;
        fy = verts[i].y - ref->y;
        fz = verts[i].z - ref->z;
        if (fx + fy + fz != 0.0f) {
            dists[i] = sqrtf(fz * fz + (fx * fx + fy * fy));
        }
        if (dists[i] > maxDist) {
            maxDist = dists[i];
        }
    }
    for (j = 0; j < numVerts; j++) {
        dists[j] = 1.0f - (dists[j] / maxDist);
    }
}

static void DrawFullscreenFlash(u8 alpha) {
    Mtx44 ortho;
    Mtx identity;
    GXColor color = { 0xFF, 0xFF, 0xFF, 0xFF };

    color.a = alpha;
    GXSetTevColor(GX_TEVREG0, color);
    MTXOrtho(ortho, 240.0f, -240.0f, -320.0f, 320.0f, 0.0f, 1.0f);
    GXSetProjection(ortho, GX_ORTHOGRAPHIC);
    PSMTXIdentity(identity);
    identity[2][2] = -1.0f;
    GXLoadPosMtxImm(identity, GX_PNMTX0);
    GXSetNumChans(1);
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetNumTexGens(0);
    GXSetNumTevStages(1);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_C0);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_A0);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2s16(-320, 240);
    GXPosition2s16(-320, -240);
    GXPosition2s16(320, -240);
    GXPosition2s16(320, 240);
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetProjection(Cameras[PlayerWindowToRender].projMtx, GX_PERSPECTIVE);
}

static void DrawQvBillboardObject(PtclObj* obj, Mtx view, Mtx model) {
    Mtx invView;
    Mtx billboard;
    Mtx mtx;
    int i;
    Ptcl* ptcl;

    CurTexPalette = WeatherDomeQvStruct.texPalette;
    CurScenePtr = WeatherDomeQvStruct.scenePtr;
    PSMTXTranspose(view, invView);
    PSMTXCopy(invView, billboard);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
    GXSetVtxDesc(GX_VA_CLR0, GX_INDEX8);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_U8, 0);
    GXSetCurrentMtx(GX_PNMTX1);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetAlphaCompare(GX_GREATER, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetZCompLoc(GX_FALSE);
    SetMaterialTextures(-2, 0);
    QvLoadMode = 0;
    for (i = 0; i < obj->numParticles; i++) {
        ptcl = &obj->particles[i];
        if (!(ptcl->flags & 1)) {
            SetMaterialTextures(ptcl->materialIdx, 0);
            SetMaterialTevStages(-2, -2);
            SetMaterialTevStages(ptcl->materialIdx, 0);
            billboard[0][0] = ptcl->scaleX * invView[0][0];
            billboard[1][0] = ptcl->scaleX * invView[1][0];
            billboard[2][0] = ptcl->scaleX * invView[2][0];
            billboard[0][1] = ptcl->scaleY * invView[0][1];
            billboard[1][1] = ptcl->scaleY * invView[1][1];
            billboard[2][1] = ptcl->scaleY * invView[2][1];
            billboard[0][3] = ptcl->position.x;
            billboard[1][3] = ptcl->position.y;
            billboard[2][3] = ptcl->position.z;
            PSMTXConcat(view, billboard, mtx);
            PSMTXConcat(mtx, model, mtx);
            GXLoadPosMtxImm(mtx, GX_PNMTX1);
            GXSetArray(GX_VA_CLR0, ptcl->cornerColors, 4);
            GXBegin(GX_QUADS, GX_VTXFMT0, 4);
            GXPosition3f32(-0.5f, 0.5f, 0.0f);
            GXColor1x8(0);
            GXTexCoord2u8(0, 1);
            GXPosition3f32(-0.5f, -0.5f, 0.0f);
            GXColor1x8(1);
            GXTexCoord2u8(0, 0);
            GXPosition3f32(0.5f, -0.5f, 0.0f);
            GXColor1x8(2);
            GXTexCoord2u8(1, 0);
            GXPosition3f32(0.5f, 0.5f, 0.0f);
            GXColor1x8(3);
            GXTexCoord2u8(1, 1);
        }
    }
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXSetZCompLoc(GX_TRUE);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_NEVER, 7);
    GXSetCurrentMtx(GX_PNMTX0);
}

void UpdateSunVisibility(void) {
    Vec sunDir;
    Vec camDir;
    f32 proj[7];
    f32 viewport[6] = { 0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 1.0f };
    Mtx trans;
    Mtx view;
    u32 z;
    Vec screen;
    int i;

    viewport[2] = pRenderMode->fbWidth;
    viewport[3] = pRenderMode->xfbHeight;
    for (i = 0; i < NumHumanPlayers; i++) {
        SunVisible[i] = FALSE;
        sunDir = SunPosition;
        sunDir.y = 0.0f;
        PSVECNormalize(&sunDir, &sunDir);
        camDir.x = Cameras[i].camForward.x;
        camDir.y = 0.0f;
        camDir.z = Cameras[i].camForward.z;
        PSVECNormalize(&camDir, &camDir);
        if (!(PSVECDotProduct(&sunDir, &camDir) < 0.0f)) {
            proj[0] = 0.0f;
            proj[1] = Cameras[i].projMtx[0][0];
            proj[2] = Cameras[i].projMtx[0][2];
            proj[3] = Cameras[i].projMtx[1][1];
            proj[4] = Cameras[i].projMtx[1][2];
            proj[5] = Cameras[i].projMtx[2][2];
            proj[6] = Cameras[i].projMtx[2][3];
            MTXTrans(trans, Cameras[i].camPos.x, Cameras[i].camPos.y, Cameras[i].camPos.z);
            PSMTXConcat(CurViewMtx, trans, view);
            GXProject(SunPosition.x, SunPosition.y, SunPosition.z, view, proj, viewport, &screen.x, &screen.y, &screen.z);
            if (!(screen.x < 0.0f || screen.x >= pRenderMode->fbWidth || screen.y < 0.0f || screen.y >= pRenderMode->efbHeight)) {
                GXPeekZ(screen.x, screen.y, &z);
                if (z >= 0xFFFFFF) {
                    SunVisible[i] = TRUE;
                }
            }
        }
    }
}

// TODO: only registers are left: in the first loop the original has dist r28, ids r26, colors r25, alpha r27
// (ours r26, r27, r28, r25), and the second loop's ids pointer is r25 (ours r26).
// `dist++, scl++, i++` puts their steps before the strength-reduced ones like the original (15 wrong lines to 17,
// 0 with registers masked either way). mwcc_explain.py: no declaration order fixes it; the annealing search wants the
// first loop's colors pointer and the second loop's ids pointer numbered among the named locals, and alpha before dist.
// Tried: scl/dist/alpha declaration orders, alpha as int/s16, alpha computed in the loop, indexed arrays (much worse:
// dist and scl share one pointer), stepped `color` or `id` pointers in either loop (much worse: the colors base is
// no longer shared with the second loop), `color = &SunFlareColors[i]` in the second loop (4 lines worse), dist/scl
// stepped in the body, rewrite_search, the permuter (4 min).
// Also tried (2026-12): every other step order (`i++, scl++, dist++` scores 13 but puts the steps in another order:
// a wrong structure), dist/scl/alpha declared in the if block, a GXColor pointer stepped in both loops (64), dist or
// scl alone indexed, alpha as f32 (same) or written in the loop, i as u32/s16/u8, a separate counter j for either
// loop (same), inline helpers for either loop's body, GC/1.0, 1.1 and 1.2.5n (same). The colouring pushes the
// named locals first, so the strength-reduced ids/colors pointers are coloured before dist and alpha; the original
// colours them after, which needs dist and alpha in a later simplify pass (a higher degree) or created as temps.
// `color = &SunFlareColors[i];` for the GXColor4u8 calls fills the frame without PAD_STACK, with the same instructions.
static void DrawSunLensFlare(void) {
    Vec sunDir;
    Vec camDir;
    f32 proj[7];
    f32 viewport[6];
    Mtx scale;
    Mtx trans;
    Mtx mtx;
    Mtx44 ortho;
    Vec sunScreen;
    Vec toCenter;
    Vec center = { 320.0f, 240.0f, 0.0f };
    f32 dot;
    Camera* cam;
    WindowViewport* vp;
    f32* dist;
    f32* scl;
    u8 alpha;
    int i;
    int w;
    PAD_STACK(4);

    center.x = pRenderMode->fbWidth / 2;
    center.y = pRenderMode->xfbHeight / 2;
    sunDir = SunPosition;
    sunDir.y = 0.0f;
    PSVECNormalize(&sunDir, &sunDir);
    cam = &Cameras[PlayerWindowToRender];
    camDir.x = cam->camForward.x;
    camDir.y = 0.0f;
    camDir.z = cam->camForward.z;
    PSVECNormalize(&camDir, &camDir);
    dot = PSVECDotProduct(&sunDir, &camDir);
    proj[0] = 0.0f;
    w = PlayerWindowToRender;
    cam = &Cameras[w];
    vp = &CurWindowViewports[w];
    proj[1] = cam->projMtx[0][0];
    proj[2] = cam->projMtx[0][2];
    proj[3] = cam->projMtx[1][1];
    proj[4] = cam->projMtx[1][2];
    proj[5] = cam->projMtx[2][2];
    proj[6] = cam->projMtx[2][3];
    viewport[0] = vp->left;
    viewport[1] = vp->top;
    viewport[2] = vp->width;
    viewport[3] = vp->height;
    viewport[4] = vp->nearZ;
    viewport[5] = vp->farZ;
    MTXTrans(trans, cam->camPos.x, cam->camPos.y, cam->camPos.z);
    PSMTXConcat(CurViewMtx, trans, mtx);
    GXProject(SunPosition.x, SunPosition.y, SunPosition.z, mtx, proj, viewport, &sunScreen.x, &sunScreen.y, &sunScreen.z);
    PSVECSubtract(&center, &sunScreen, &toCenter);
    MTXOrtho(ortho, 0.0f, pRenderMode->xfbHeight, 0.0f, pRenderMode->fbWidth, 1.0f, 5000.0f);
    GXSetProjection(ortho, GX_ORTHOGRAPHIC);
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetNumTexGens(1);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    GXSetNumTevStages(1);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_INDEX8);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
    GXSetArray(GX_VA_POS, SunFlareVerts, 6);
    GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxDesc(GX_VA_TEX0, GX_INDEX8);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_U8, 0);
    GXSetArray(GX_VA_TEX0, SunFlareTexCoords, 2);
    if (SunVisible[PlayerWindowToRender] != 0) {
        alpha = 0.5f + (dot * (dot * (dot * (255.0f * dot * dot))));
        dist = SunFlareDists;
        scl = SunFlareScales;
        for (i = 0; i < 6; dist++, scl++, i++) {
            MTXTrans(trans, sunScreen.x + toCenter.x * *dist, sunScreen.y + toCenter.y * *dist, 0.0f);
            MTXScale(scale, *scl, *scl, 1.0f);
            PSMTXConcat(trans, scale, mtx);
            GXLoadPosMtxImm(mtx, GXPosMtxIds[i]);
            SunFlareColors[i].a = alpha;
        }
        for (i = 0; i < 6; i++) {
            GXLoadTexObj(&WeatherTexObjs[SunFlareTexIdx[i]], GX_TEXMAP0);
            GXSetCurrentMtx(GXPosMtxIds[i]);
            GXBegin(GX_QUADS, GX_VTXFMT0, 4);
            GXPosition1x8(0);
            GXColor4u8(SunFlareColors[i].r, SunFlareColors[i].g, SunFlareColors[i].b, SunFlareColors[i].a);
            GXTexCoord1x8(0);
            GXPosition1x8(1);
            GXColor4u8(SunFlareColors[i].r, SunFlareColors[i].g, SunFlareColors[i].b, SunFlareColors[i].a);
            GXTexCoord1x8(1);
            GXPosition1x8(2);
            GXColor4u8(SunFlareColors[i].r, SunFlareColors[i].g, SunFlareColors[i].b, SunFlareColors[i].a);
            GXTexCoord1x8(2);
            GXPosition1x8(3);
            GXColor4u8(SunFlareColors[i].r, SunFlareColors[i].g, SunFlareColors[i].b, SunFlareColors[i].a);
            GXTexCoord1x8(3);
        }
    }
    GXSetCurrentMtx(GX_PNMTX0);
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetProjection(Cameras[PlayerWindowToRender].projMtx, GX_PERSPECTIVE);
}

static void DrawLightningBolt(u8 alpha) {
    Mtx trans;
    Mtx mtx;
    Vec dir;
    Vec up = { 0.0f, 1.0f, 0.0f };
    Vec right;
    Vec corners[4];
    s32 i;

    if (alpha == 0xFF && IsDrawingReflection == 0) {
        dir.x = Cameras[PlayerWindowToRender].field13_0x70;
        dir.y = 0.0f;
        dir.z = Cameras[PlayerWindowToRender].field14_0x74;
        PSVECCrossProduct(&dir, &up, &right);
        if (0.0f == right.x && 0.0f == right.y && 0.0f == right.z) {
            return;
        }
        PSVECNormalize(&right, &right);
        corners[0].x = -right.x * LightningBoltSizes[LightningBoltType].x;
        corners[0].y = up.y * LightningBoltSizes[LightningBoltType].y;
        corners[0].z = -right.z * LightningBoltSizes[LightningBoltType].x;
        corners[1].x = -right.x * LightningBoltSizes[LightningBoltType].x;
        corners[1].y = -up.y * LightningBoltSizes[LightningBoltType].y;
        corners[1].z = -right.z * LightningBoltSizes[LightningBoltType].x;
        corners[2].x = right.x * LightningBoltSizes[LightningBoltType].x;
        corners[2].y = -up.y * LightningBoltSizes[LightningBoltType].y;
        corners[2].z = right.z * LightningBoltSizes[LightningBoltType].x;
        corners[3].x = right.x * LightningBoltSizes[LightningBoltType].x;
        corners[3].y = up.y * LightningBoltSizes[LightningBoltType].y;
        corners[3].z = right.z * LightningBoltSizes[LightningBoltType].x;
        MTXTrans(mtx, 4096.0f * dir.x, 0.0f, 4096.0f * dir.z);
        PSMTXMultVecArray(mtx, corners, corners, 4);
        for (i = 0; i < 4; i++) {
            LightningBoltVerts[i].x = 0.5f + corners[i].x;
            LightningBoltVerts[i].y = 0.5f + corners[i].y;
            LightningBoltVerts[i].z = 0.5f + corners[i].z;
        }
        DCStoreRange(LightningBoltVerts, sizeof(LightningBoltVerts));
    }
    GXSetCurrentMtx(GX_PNMTX0);
    if (LightningBoltType != 3) {
        MTXTrans(trans, Cameras[PlayerWindowToRender].camPos.x, CurrentWaterLevel + 1000, Cameras[PlayerWindowToRender].camPos.z);
    } else {
        MTXTrans(trans, Cameras[PlayerWindowToRender].camPos.x, CurrentWaterLevel + 1200, Cameras[PlayerWindowToRender].camPos.z);
    }
    PSMTXConcat(CurViewMtx, trans, mtx);
    GXLoadPosMtxImm(mtx, GX_PNMTX0);
    LightningBoltColors[3].a = alpha;
    LightningBoltColors[2].a = alpha;
    LightningBoltColors[1].a = alpha;
    LightningBoltColors[0].a = alpha;
    DCStoreRange(LightningBoltColors, sizeof(LightningBoltColors));
    GXSetArray(GX_VA_POS, LightningBoltVerts, 6);
    GXSetArray(GX_VA_CLR0, LightningBoltColors, 4);
    GXLoadTexObj(WeatherTexObjs + 10 + LightningBoltType, GX_TEXMAP0);
    GXSetCullMode(GX_CULL_NONE);
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    DrawLightningBoltQuad();
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetCullMode(GX_CULL_FRONT);
}

// TODO: the 0xC bytes of padding are a guess
static void DrawLightningBolt_800e1698(void) {
    Mtx trans;
    Mtx invView;
    Mtx mtx;
    u8 idx;
    f32 dx;
    f32 dz;
    PAD_STACK(0xC);

    if (LightningStrikeTriggered == 0 || LightningStrikeAlpha != 0) {
        idx = LightningStrikeIdx;
        if (-1.0f != LightningStrikes[CourseId][idx].y) {
            dx = LightningStrikes[CourseId][idx].x - JetSkis[PlayerWindowToRender].position.x;
            dz = LightningStrikes[CourseId][idx].z - JetSkis[PlayerWindowToRender].position.z;
            if (!(dx * dx + dz * dz > 25000000.0f)) {
                if (LightningStrikeTriggered == 0) {
                    LightningStrikeAlpha = 0xFF;
                    LightningStrikeTriggered = 1;
                }
                GXSetFog(GX_FOG_NONE, 0.0f, 0.0f, 0.0f, 0.0f, FogColor);
                PSMTXTranspose(CurViewMtx, invView);
                MTXTrans(trans, LightningStrikes[CourseId][idx].x, 1000.0f + LightningStrikes[CourseId][idx].y, LightningStrikes[CourseId][idx].z);
                PSMTXConcat(trans, invView, mtx);
                PSMTXConcat(CurViewMtx, mtx, trans);
                GXLoadPosMtxImm(trans, GX_PNMTX0);
                LightningStrikeColors[3].a = LightningStrikeAlpha;
                LightningStrikeColors[2].a = LightningStrikeAlpha;
                LightningStrikeColors[1].a = LightningStrikeAlpha;
                LightningStrikeColors[0].a = LightningStrikeAlpha;
                DCStoreRange(LightningStrikeColors, sizeof(LightningStrikeColors));
                GXLoadTexObj(&WeatherTexObjs[LightningStrikeTexIdx], GX_TEXMAP0);
                GXSetArray(GX_VA_POS, LightningStrikeVerts, 6);
                GXSetArray(GX_VA_CLR0, LightningStrikeColors, 4);
                DrawLightningBoltQuad();
            }
        }
    }
}

static void DrawLightningBoltQuad(void) {
    u8 texIdx[4] = { 0, 1, 2, 3 };

    GXSetZCompLoc(GX_TRUE);
    GXSetAlphaCompare(GX_GREATER, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetNumTexGens(1);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    GXSetNumTevStages(1);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_INDEX8);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
    GXSetVtxDesc(GX_VA_CLR0, GX_INDEX8);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxDesc(GX_VA_TEX0, GX_INDEX8);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_U8, 0);
    GXSetArray(GX_VA_TEX0, LightningTexCoords, 2);
    if (LightningBoltFlipU != 0) {
        texIdx[0] = 3;
        texIdx[1] = 2;
        texIdx[2] = 1;
        texIdx[3] = 0;
    }
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition1x8(0);
    GXColor1x8(0);
    GXTexCoord1x8(texIdx[0]);
    GXPosition1x8(1);
    GXColor1x8(1);
    GXTexCoord1x8(texIdx[1]);
    GXPosition1x8(2);
    GXColor1x8(2);
    GXTexCoord1x8(texIdx[2]);
    GXPosition1x8(3);
    GXColor1x8(3);
    GXTexCoord1x8(texIdx[3]);
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
}

static void DrawAspenLakeMistMaybe(u8 alpha) {
    Mtx invView;
    Mtx texMtx;
    Mtx mtx;
    GXColor color = { 0xFF, 0xFF, 0xFF, 0xFF };
    int i;

    GXSetFog(GX_FOG_NONE, 0.0f, 0.0f, 0.0f, 0.0f, FogColor);
    PSMTXTranspose(CurViewMtx, invView);
    color.a = alpha;
    GXSetTevColor(GX_TEVREG0, color);
    GXSetNumTexGens(2);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_TEXMTX0, GX_FALSE, GX_PTIDENTITY);
    GXSetTexCoordGen2(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_TEX1, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    MTXTrans(texMtx, 0.0f, WeatherTime, 0.0f);
    GXLoadTexMtxImm(texMtx, GX_TEXMTX0, GX_MTX2x4);
    GXLoadTexObj(&WeatherTexObjs[4], GX_TEXMAP0);
    GXLoadTexObj(&WeatherTexObjs[5], GX_TEXMAP1);
    GXSetNumTevStages(2);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_TEXC, GX_CC_C0, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_TEXA, GX_CA_A0, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevOp(GX_TEVSTAGE1, GX_MODULATE);
    GXSetZMode(GX_TRUE, GX_LESS, GX_FALSE);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_INDEX8);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
    GXSetArray(GX_VA_POS, MistVerts, 6);
    GXSetVtxDesc(GX_VA_TEX0, GX_INDEX8);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_U8, 0);
    GXSetArray(GX_VA_TEX0, MistTexCoords, 2);
    GXSetVtxDesc(GX_VA_TEX1, GX_INDEX8);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX1, GX_TEX_ST, GX_U8, 0);
    GXSetArray(GX_VA_TEX1, MistTexCoords, 2);
    for (i = 0; i < MistCountPerCourse[CourseId]; i++) {
        if ((1 << ((s32)(32768.0f + (MistPositionsPerCourse[CourseId][i][0] - CourseCenterXZ)) >> 11)) & VisibleCellGrid[PlayerWindowToRender][(s32)(32768.0f + (MistPositionsPerCourse[CourseId][i][2] - CourseCenterZ)) >> 11]) {
            invView[0][3] = MistPositionsPerCourse[CourseId][i][0];
            invView[1][3] = MistPositionsPerCourse[CourseId][i][1];
            invView[2][3] = MistPositionsPerCourse[CourseId][i][2];
            PSMTXConcat(CurViewMtx, invView, mtx);
            GXLoadPosMtxImm(mtx, GX_PNMTX0);
            GXBegin(GX_QUADS, GX_VTXFMT0, 4);
            GXPosition1x8(0);
            GXTexCoord1x8(0);
            GXTexCoord1x8(0);
            GXPosition1x8(1);
            GXTexCoord1x8(1);
            GXTexCoord1x8(1);
            GXPosition1x8(2);
            GXTexCoord1x8(2);
            GXTexCoord1x8(2);
            GXPosition1x8(3);
            GXTexCoord1x8(3);
            GXTexCoord1x8(3);
        }
    }
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXSetFog(CurWeatherParams->fogType, FogStartZ, FogEndZ, Cameras[PlayerWindowToRender].nearZ, Cameras[PlayerWindowToRender].farZ, FogColor);
}

static void DrawBlinkingRedSkyLights(u8 alpha) {
    Vec* pos;
    int i;

    if (RedSkyLightCounts[CourseId] != 0) {
        pos = RedSkyLightPositions[CourseId];
        GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
        GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
        GXSetNumTexGens(0);
        GXSetNumChans(1);
        GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
        GXSetNumTevStages(1);
        GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
        GXSetTevOp(GX_TEVSTAGE0, GX_PASSCLR);
        GXClearVtxDesc();
        GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
        GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
        GXSetPointSize(24, GX_TO_ONE);
        GXBegin(GX_POINTS, GX_VTXFMT0, RedSkyLightCounts[CourseId]);
        for (i = 0; i < RedSkyLightCounts[CourseId]; i++) {
            GXPosition3f32(pos[i].x, pos[i].y, pos[i].z);
            GXColor4u8(0xFF, 0, 0, SkyRedLightAlpha);
        }
        GXSetPointSize(6, GX_TO_ONE);
        GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    }
}

static void DrawFishSplashes_800e2060(u8 alpha) {
    GXColor color = { 0xFF, 0xFF, 0xFF, 0xFF };

    GXLoadTexObj(&WeatherTexObjs[14], GX_TEXMAP0);
    GXSetCullMode(GX_CULL_NONE);
    GXSetZMode(GX_TRUE, GX_LESS, GX_FALSE);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetAlphaCompare(GX_GREATER, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetNumChans(0);
    GXSetNumTexGens(1);
    GXSetNumTevStages(1);
    color.a = alpha;
    GXSetTevColor(GX_TEVREG0, color);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_A0, GX_CA_TEXA, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_INDEX8);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
    GXSetArray(GX_VA_POS, FishSplashVerts[1], 12);
    GXSetVtxDesc(GX_VA_TEX0, GX_INDEX8);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_U8, 0);
    GXSetArray(GX_VA_TEX0, FishSplashTexCoords, 2);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition1x8(0);
    GXTexCoord1x8(0);
    GXPosition1x8(1);
    GXTexCoord1x8(1);
    GXPosition1x8(2);
    GXTexCoord1x8(2);
    GXPosition1x8(3);
    GXTexCoord1x8(3);
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetCullMode(GX_CULL_FRONT);
}
