#include <dolphin.h>
#include <dolphin/os/OSFastCast.h>
#include <stdlib.h>
#include <math.h>
#include <charPipeline/texPalette.h>
#include <wr/camera.h>
#include <wr/jetski.h>
#include <wr/macros.h>
#include <wr/particle.h>
#include <wr/quickview.h>
#include <wr/weatherparams.h>
#include <wr/waveDraw.h>
#include <wr/wave.h>
#include <wr/wavepatch.h>
#include <wr/wrMain.h>
#include <wr/wrViewport.h>
#include <wr/course.h>
#include <wr/wrCourse.h>
#include <wr/wrBuoy.h>
#include <wr/wrEffects.h>
#include <wr/wrGhost.h>
#include <wr/wrWeather.h>
#include <wr/filecontents.h>
#include <placeholder.h>

// Drawing the water surface: the textures that it samples (heightmap, height ramp, radial gradient,
// the reflection and the copy of the framebuffer for refraction), its TEV setup and texgen matrices.

#define MAX_ZERO(x) (~((x) >> 31) & (x))
#define LERP(a, b, t) ((a) + (t) * ((b) - (a)))
#define COS(deg) SinTable[((s32)((4096 / 360.0f) * (deg)) + 0x400) & 0xFFF]

extern f32 SinTable[4096];
extern f32 RaceProgress; // progress of the race, 0 to 1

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

static CourseXZBounds CourseBounds[10] = {
    { -9161, 8847, -8287, 9814 },
    { -13128, 12156, -3617, 21748 },
    { -10924, 10776, -10828, 10854 },
    { -7017, 7431, -4923, 9547 },
    { -5954, 12156, -6607, 6941 },
    { 99998, 99999, 99998, 99999 },
    { -9939, 10366, -9465, 10782 },
    { -8654, 11338, -11482, 8545 },
    { -12896, 20723, -7397, 18126 },
    { 99998, 99999, 99998, 99999 },
};

// TODO: no code references this; its type and meaning are unknown.
static u32 lbl_80254178[420] = {
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
    0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980, 0xFBFBE980,
};

// The wobble of the refraction, per row of the wave patch, scrolled by one row per frame
static f32 RefractionWobble[16] = {
    -0.032f, -0.024f, -0.016f, -0.008f, 0.0f, 0.008f, 0.016f, 0.024f,
    0.032f, 0.024f, 0.016f, 0.008f, 0.0f, -0.008f, -0.016f, -0.024f,
};

extern WeatherParams* CurWeatherParams;
extern GXRenderModeObj* pRenderMode;
extern void* XfbA;
extern void* XfbB;
extern void* XfbToShow;

extern s16 TransitionStateMaybe;
extern s8 DebugDrawWaterHeightmap; // never set: draws the heightmap instead of the surface
extern s8 lbl_80691138; // never set
extern f64 WaterBumpFrame; // the frame of the bump map animation, 0 to 9, moves by WaterBumpFrameStep per frame
extern f64 WaterBumpFrameStep; // 0.08 or -0.08
extern ParticleSystem* WeatherParticleSystem;
extern s8 WaterRefractionEnabled;
extern s8 WaterReflectionEnabled;
extern s8 IsDrawingWaterHeightmap;
extern s16 IsDrawingReflection;
extern VisibleCells VisibleCellGrid_Reflection[5];
void DrawAnimalReflections(void);
extern WavePatch WavePatchArray[];
extern MtxPtr WavePatchViewMtx;
extern Mtx44Ptr WavePatchProjMtx;
extern WavePatchRowSpan WavePatchRowSpans[48];
extern s16 PlayerWindowToRender;
extern WindowViewport* CurWindowViewports;
extern s32 GameStateFrameCounter;
extern s16 CurrentWaterLevel;
extern Mtx CurViewMtx;
extern Mtx44 ScreenOrthoProjMtx; // orthographic projection for the HUD
extern Mtx IdentityMtx;

extern TEXPalettePtr WaterTexPalette;
extern TEXPalettePtr WaterRainTexPalette;
extern TEXPalettePtr ProjectedOverlayTexPalette;
extern TEXPalettePtr WeatherWaterTexPalette;
extern s32 lbl_80691140;
extern s8 StrongwaterKeepWindowBroken;
extern void* WaterBumpTexBuffers[2];    // 128x128 IA8 textures
extern void* WaterGradientTexBuffers[2]; // the two buffers of the radial gradient texture
extern s8 WaterGradientShownBuffer;      // the buffer that WaterGradientTexObj shows
extern u8* WaterGradientWritePtr;        // where UpdateWaterRadialGradientTexIncremental writes next, in the other buffer
extern s16 WaterGradientNextRow;        // the next row of the other buffer
extern void* WaterReflectionTexBuffer;
extern u8* HeightRampTexData;
extern u8* WaterHeightmapTexData;

extern Vec SunDirection;
extern AramFile TextureBinAramFiles[];
extern s16 KeepCourseDataLoadedMaybe;
extern volatile OSHeapHandle __OSCurrHeap;
extern s8 WaterBumpMappingEnabled;
extern s32 WorldSizeX;
extern s32 WorldSizeZ;
extern s32 lbl_80691150;
void InitWaterRadialGradientTex(void);
void UpdateWaterRadialGradientTexIncremental(void);

// The .bss of the water, from CurWaterGradient to lbl_8039E200 in the original's order: with all of it defined
// here the functions reach it from one pooled base.
static WaterGradientParams CurWaterGradient;
static u8 OverlayTexPatchSave[0x640];          // fabricated name: SaveOrRestoreStrongwaterKeepOverlayTexPatch's buffer
static f32 WaterGradientDistTable[65][65];     // fabricated name: distance from the center
GXTexObj ProjectedOverlayTexObj;
Mtx WorldToCourseMapTexMtx;
GXTexObj lbl_8039E034;
GXTexObj EnvMapTexObj;
GXTexObj ScreenCopyTexObj;
GXTexObj WaterReflectionTexObj;
GXTexObj WaterBumpTexObjs[2];
GXTexObj HeightRampTexObj;
GXTexObj WaterHeightmapTexObj;
Mtx WaterReflectionViewMtx;
Mtx WorldYToHeightRampTexMtx;
Mtx WorldYToHeightRampTexMtx_Bias5;
Mtx WorldXZToWavePatchUVTexMtx;
Mtx lbl_8039E200 ATTRIBUTE_ALIGN(32);
GXTexObj WaterGradientTexObj; // fabricated name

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
    x = (SmthWave_K_texW__worldSizeX * (x + SmthWaveCourseMinX)) >> 12;
    z = (SmthWave_K_texH__worldSizeZ * (z + SmthWaveCourseMinY)) >> 12;
    x = MAX_ZERO(x);
    x = SmthWaveTexWidth - 1 - MAX_ZERO(SmthWaveTexWidth - 1 - x);
    z = MAX_ZERO(z);
    z = SmthWaveTexHeight - 1 - MAX_ZERO(SmthWaveTexHeight - 1 - z);
    return *(SmthWaveTexObjDataPtr + ((x >> 2) + (z >> 2) * SmthWaveTilesPerRow) * 64 + (z & 3) * 8 + (x & 3) * 2);
}

// ox and oy hold the tile's column and row, then the texel's byte offset in the tile.
void SampleOverlayTexRGBAt(s32 x, s32 z, u8* rgb) {
    s32 ox;
    s32 oy;
    s32 tile;
    s32 gb;

    x = (SmthWave_K_texW__worldSizeX * (x + SmthWaveCourseMinX)) >> 12;
    z = (SmthWave_K_texH__worldSizeZ * (z + SmthWaveCourseMinY)) >> 12;
    x = MAX_ZERO(x);
    x = SmthWaveTexWidth - 1 - MAX_ZERO(SmthWaveTexWidth - 1 - x);
    z = MAX_ZERO(z);
    z = SmthWaveTexHeight - 1 - MAX_ZERO(SmthWaveTexHeight - 1 - z);
    ox = x / 4;
    oy = z / 4;
    tile = (ox + oy * (SmthWaveTexWidth / 4)) * 64;
    ox = (x % 4) * 2;
    oy = (z % 4) * 8;
    gb = tile + 32;
    rgb[0] = *(SmthWaveTexObjDataPtr + tile + oy + ox + 1);
    rgb[1] = *(SmthWaveTexObjDataPtr + gb + oy + ox);
    rgb[2] = *(SmthWaveTexObjDataPtr + gb + oy + ox + 1);
}

void SampleOverlayTexAlphaAtCameras(void) {
    s16 i;
    PAD_STACK(0x18);

    for (i = 0; i < NumHumanPlayers; i++) {
        Cameras[i].overlayTexAlphaAtPos = SampleOverlayTexAlphaAt(Cameras[i].camPos.x, Cameras[i].camPos.z);
    }
}

// Sets up the water textures of the course: the projected overlay texture and its matrix (cast along the sun), the
// distance table of the radial gradient, the environment map, the screen copy and reflection textures, and the
// water effects that the weather enables.
void InitWaterRendering(void) {
    s16 i;
    s16 j;
    f32 sx;
    f32 sz;
    f32 kx;
    f32 kz;
    s32 sizeX;
    s32 sizeZ;

    if (KeepCourseDataLoadedMaybe != 1) {
        TEXGetGXTexObjFromPalette(ProjectedOverlayTexPalette, &ProjectedOverlayTexObj, 0);
        GXInitTexObjWrapMode(&ProjectedOverlayTexObj, GX_CLAMP, GX_CLAMP);
        sizeX = CourseBounds[CourseId].maxX - CourseBounds[CourseId].minX;
        sizeZ = CourseBounds[CourseId].maxZ - CourseBounds[CourseId].minZ;
        sx = 1.0f / sizeX;
        sz = 1.0f / sizeZ;
        kx = -SunDirection.x / SunDirection.y;
        kz = -SunDirection.z / SunDirection.y;
        WorldToCourseMapTexMtx[0][0] = sx;
        WorldToCourseMapTexMtx[0][1] = kx * sx;
        WorldToCourseMapTexMtx[0][2] = 0.0f;
        WorldToCourseMapTexMtx[0][3] = sx * (-CourseBounds[CourseId].minX + kx * -CurrentWaterLevel);
        WorldToCourseMapTexMtx[1][0] = 0.0f;
        WorldToCourseMapTexMtx[1][1] = kz * sz;
        WorldToCourseMapTexMtx[1][2] = sz;
        WorldToCourseMapTexMtx[1][3] = sz * (-CourseBounds[CourseId].minZ + kz * -CurrentWaterLevel);
        WorldToCourseMapTexMtx[2][0] = WorldToCourseMapTexMtx[2][1] = WorldToCourseMapTexMtx[2][2] =
            WorldToCourseMapTexMtx[2][3] = 0.0f;
        WorldSizeX = sizeX;
        WorldSizeZ = sizeZ;
        SmthWaveTexWidth = GXGetTexObjWidth(&ProjectedOverlayTexObj);
        SmthWaveTexHeight = GXGetTexObjHeight(&ProjectedOverlayTexObj);
        SmthWaveTilesPerRow = SmthWaveTexWidth / 4;
        lbl_80691150 = SmthWaveTexWidth / 8;
        SmthWaveTexObjDataPtr = (u8*)((u32)GXGetTexObjData(&ProjectedOverlayTexObj) | 0x80000000);
        SmthWave_K_texW__worldSizeX = 4096.0 * ((f64)SmthWaveTexWidth / WorldSizeX);
        SmthWave_K_texH__worldSizeZ = 4096.0 * ((f64)SmthWaveTexHeight / WorldSizeZ);
        SmthWaveCourseMinX = -CourseBounds[CourseId].minX;
        SmthWaveCourseMinY = -CourseBounds[CourseId].minZ;
        for (i = 0; i <= 64; i++) {
            for (j = 0; j <= 64; j++) {
                WaterGradientDistTable[i][j] = sqrtf(i * i + j * j);
            }
        }
        WaterTexPalette = CopyARAMToSRAM(TextureBinAramFiles[1].aramAddr, TextureBinAramFiles[1].length);
        UnpackTexPalette(WaterTexPalette);
        WaterRainTexPalette = CopyARAMToSRAM(TextureBinAramFiles[2].aramAddr, TextureBinAramFiles[2].length);
        UnpackTexPalette(WaterRainTexPalette);
        if (WaterReflectionTexBuffer == NULL) {
            WaterReflectionTexBuffer =
                OSAllocFromHeap(__OSCurrHeap, pRenderMode->fbWidth / 2 * (pRenderMode->efbHeight / 2) * 2);
        }
        if (WaterBumpTexBuffers[0] == NULL) {
            WaterBumpTexBuffers[0] = OSAllocFromHeap(__OSCurrHeap, 128 * 128 * 2);
        }
        if (WaterBumpTexBuffers[1] == NULL) {
            WaterBumpTexBuffers[1] = OSAllocFromHeap(__OSCurrHeap, 128 * 128 * 2);
        }
        if (WaterGradientTexBuffers[0] == NULL) {
            WaterGradientTexBuffers[0] = OSAllocFromHeap(__OSCurrHeap, 0x10000);
        }
        if (WaterGradientTexBuffers[1] == NULL) {
            WaterGradientTexBuffers[1] = OSAllocFromHeap(__OSCurrHeap, 0x10000);
        }
        TEXGetGXTexObjFromPalette(WeatherWaterTexPalette, &lbl_8039E034, 0);
        GXInitTexObjWrapMode(&lbl_8039E034, GX_CLAMP, GX_CLAMP);
        TEXGetGXTexObjFromPalette(WaterTexPalette, &EnvMapTexObj, 10);
        GXInitTexObjWrapMode(&EnvMapTexObj, GX_MIRROR, GX_MIRROR);
        GXInitTexObj(&ScreenCopyTexObj, XfbB, pRenderMode->fbWidth, pRenderMode->efbHeight, GX_TF_RGB565, GX_CLAMP,
                     GX_CLAMP, GX_FALSE);
        GXInitTexObjLOD(&ScreenCopyTexObj, GX_LINEAR, GX_LINEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
        GXInitTexObj(&WaterReflectionTexObj, WaterReflectionTexBuffer, pRenderMode->fbWidth / 2,
                     pRenderMode->efbHeight / 2, GX_TF_RGB565, GX_CLAMP, GX_CLAMP, GX_FALSE);
        GXInitTexObjLOD(&WaterReflectionTexObj, GX_LINEAR, GX_LINEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE,
                        GX_ANISO_1);
        GXInitTexObj(&WaterBumpTexObjs[0], WaterBumpTexBuffers[0], 128, 128, GX_TF_IA8, GX_REPEAT, GX_REPEAT, GX_FALSE);
        GXInitTexObjLOD(&WaterBumpTexObjs[0], GX_LINEAR, GX_LINEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
        GXInitTexObj(&WaterBumpTexObjs[1], WaterBumpTexBuffers[1], 128, 128, GX_TF_IA8, GX_REPEAT, GX_REPEAT, GX_FALSE);
        GXInitTexObjLOD(&WaterBumpTexObjs[1], GX_LINEAR, GX_LINEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
        if (CourseId == 3) {
            SaveOrRestoreStrongwaterKeepOverlayTexPatch(0);
        }
    }
    if (CourseId == 3 && KeepCourseDataLoadedMaybe == 1) {
        SaveOrRestoreStrongwaterKeepOverlayTexPatch(1);
    }
    WaterRefractionEnabled = CurWeatherParams->waterRefractionEnabled;
    WaterReflectionEnabled = CurWeatherParams->waterReflectionEnabled;
    WaterBumpMappingEnabled = CurWeatherParams->waterBumpMappingEnabled;
    if (NumHumanPlayers > 1 && NextGameState != 8 && NextGameState != 9) {
        WaterReflectionEnabled = FALSE;
    }
    InitWaterRadialGradientTex();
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
    if (WaterTexPalette != NULL) {
        TEXReleasePalette(&WaterTexPalette);
    }
    if (WaterRainTexPalette != NULL) {
        TEXReleasePalette(&WaterRainTexPalette);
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
    if (WaterBumpTexBuffers[0] != NULL) {
        OSFree(WaterBumpTexBuffers[0]);
    }
    if (WaterBumpTexBuffers[1] != NULL) {
        OSFree(WaterBumpTexBuffers[1]);
    }
    if (WaterGradientTexBuffers[0] != NULL) {
        OSFree(WaterGradientTexBuffers[0]);
    }
    if (WaterGradientTexBuffers[1] != NULL) {
        OSFree(WaterGradientTexBuffers[1]);
    }
    WaterTexPalette = NULL;
    WaterRainTexPalette = NULL;
    ProjectedOverlayTexPalette = NULL;
    WeatherWaterTexPalette = NULL;
    lbl_80691140 = 0;
    WaterReflectionTexBuffer = NULL;
    HeightRampTexData = NULL;
    WaterHeightmapTexData = NULL;
    WaterBumpTexBuffers[0] = NULL;
    WaterBumpTexBuffers[1] = NULL;
    WaterGradientTexBuffers[0] = NULL;
    WaterGradientTexBuffers[1] = NULL;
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
    C_MTXLookAt(WaterReflectionViewMtx, &pos, &up, &target);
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

// A texgen matrix that maps world x and z in [min, max] to s and t in [0, 1].
// fabricated: inlined in UpdateWaterTexGenMatrices for CourseBounds, which loads all four bounds before the first store
// and has a larger frame than the code written out (the WavePatch bounds are written out there and read late).
static inline void SetXZTexMtx(Mtx m, s32 minX, s32 maxX, s32 minZ, s32 maxZ) {
    f32 sz;
    f32 sx;

    sx = 1.0f / (maxX - minX);
    sz = 1.0f / (maxZ - minZ);

    m[0][0] = sx;
    m[0][1] = 0.0f;
    m[0][2] = 0.0f;
    m[0][3] = sx * -minX;
    m[1][0] = 0.0f;
    m[1][1] = 0.0f;
    m[1][2] = sz;
    m[1][3] = sz * -minZ;
    m[2][0] = m[2][1] = m[2][2] = m[2][3] = 0.0f;
}

void UpdateWaterTexGenMatrices(void) {
    f32 lo;
    f32 range;
    f32 sx;
    f32 sz;
    PAD_STACK(4);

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

    sx = 1.0f / (WavePatchArray[PlayerWindowToRender].maxX - WavePatchArray[PlayerWindowToRender].minX);
    sz = 1.0f / (WavePatchArray[PlayerWindowToRender].maxZ - WavePatchArray[PlayerWindowToRender].minZ);
    WorldXZToWavePatchUVTexMtx[0][0] = sx;
    WorldXZToWavePatchUVTexMtx[0][1] = 0.0f;
    WorldXZToWavePatchUVTexMtx[0][2] = 0.0f;
    WorldXZToWavePatchUVTexMtx[0][3] = sx * -WavePatchArray[PlayerWindowToRender].minX;
    WorldXZToWavePatchUVTexMtx[1][0] = 0.0f;
    WorldXZToWavePatchUVTexMtx[1][1] = 0.0f;
    WorldXZToWavePatchUVTexMtx[1][2] = sz;
    WorldXZToWavePatchUVTexMtx[1][3] = sz * -WavePatchArray[PlayerWindowToRender].minZ;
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

    SetXZTexMtx(WorldToCourseMapTexMtx, CourseBounds[CourseId].minX, CourseBounds[CourseId].maxX, CourseBounds[CourseId].minZ,
                CourseBounds[CourseId].maxZ);
}

void SetupWaterHeightmapDraw(void) {
    GXLoadPosMtxImm(CurViewMtx, GX_PNMTX0);
    GXSetCurrentMtx(GX_PNMTX0);
    GXSetNumChans(0);
    GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_POS, GX_TEXMTX0);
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

// TODO: the original zero-extends stage into r31 at the start and keeps each stage in r30.
// int s = stage; u8 cur; with cur = s; and cur = s + 1; gives the instructions but swaps r30/r31 (no declaration order helps);
// cur = ++s; for the second stage leaves only addi r0 + clrlwi r30, r0 for addi r30 + clrlwi r30, r30, but these locals look invented.
// With the int/u8 pair mwcc_explain says that the per-stage truncations are CSE temps, which take r31 before s
// does, and that no declaration order fixes it (22 wrong lines against 25). Also tried: stage + 1 written in
// each call, (u8)(stage + 1), stage = stage + 1, stage += 1, ++stage in the first call, u8 cur = stage / stage + 1.
// With int s, declaring coord1 before map0 gives the four coord/map registers (16 wrong lines, registers only, also
// with (u8)s and (u8)(s + 1) written in each call): s then needs a number above the two CSE temps, like a later web
// or a temp; s = stage as a later web of an int used first for texCoord folds the double zero-extension away (30).
// The order coord1 before map0 alone, on the code as it is, gives 28. rewrite_search found nothing.
// GXTevStageID s = stage; with cur = s; and cur = stage + 1; makes s the CSE temp of (int)stage (shared with
// stage + 1, as in ParseJsrtplusHeader), 16 wrong lines, 10 with coord1 before map0, but that temp is created
// after the one of (u8)s and still takes r30; an int s or a param of another type is worse.
// Why: a CSE temp is created at the first statement that reuses it (IRO_CommonSubs), so (u8)s, reused by the
// second call, is made before (int)stage, reused only by stage + 1; the original needs the reverse order.
// Also no better: the stage code in an inline helper with a u8 or int stage, a u8 tev[2] array (18-28).
// Nor (2026-12) anything that reuses (int)stage before the first call, to create its temp first: the second
// stage computed at the top (u8, int or GXTevStageID next = s + 1 or stage + 1, then cur = next), u8 stage0/stage1
// locals from s, or & 0xFF masks (16-35). The callers zero-extend the argument, so the parameter is a u8.
void AddWaterClipTevStages(u8 stage, u8 texCoord, u8 texMap) {
    GXTexCoordID coord0 = TexCoordIds[texCoord];
    GXTexMapID map0 = TexMapIds[texMap];
    GXTexCoordID coord1 = TexCoordIds[texCoord + 1];
    GXTexMapID map1 = TexMapIds[texMap + 1];

    GXSetTexCoordGen(coord0, GX_TG_MTX2x4, GX_TG_POS, GX_TEXMTX6);
    GXSetTexCoordGen(coord1, GX_TG_MTX2x4, GX_TG_POS, GX_TEXMTX7);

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

void AddEnvMapTevStage(u8 stage, u8 texCoord, u8 texMap) {
    GXSetTexCoordGen(TexCoordIds[texCoord], GX_TG_MTX2x4, GX_TG_NRM, GX_TEXMTX5);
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
    GXSetTexCoordGen(TexCoordIds[texCoord], GX_TG_MTX2x4, GX_TG_POS, GX_TEXMTX5);
    GXLoadTexObj(&ProjectedOverlayTexObj, TexMapIds[texMap]);
    return added;
}

// Builds the tangent and binormal of a vertex from its normal, then removes their component along the
// view direction (the third row of the view matrix).
// fabricated: the same code is inlined twice in WavePatch_ComputeRefractionTexCoordsAndTangents
static inline void ComputeWaveTangents(Vec* nbt) {
    f32 d;

    nbt[2].x = 0.0f;
    nbt[2].y = -nbt[0].z;
    nbt[2].z = nbt[0].y;
    nbt[1].x = nbt[0].y * nbt[2].z - nbt[0].z * nbt[2].y;
    nbt[1].y = nbt[0].z * nbt[2].x;
    nbt[1].z = -nbt[0].y * nbt[2].x;
    d = -(nbt[1].x * WavePatchViewMtx[2][0] + nbt[1].y * WavePatchViewMtx[2][1] + nbt[1].z * WavePatchViewMtx[2][2]);
    nbt[1].x += nbt[0].x * d;
    nbt[1].y += nbt[0].y * d;
    nbt[1].z += nbt[0].z * d;
    d = -(nbt[2].x * WavePatchViewMtx[2][0] + nbt[2].y * WavePatchViewMtx[2][1] + nbt[2].z * WavePatchViewMtx[2][2]);
    nbt[2].x += nbt[0].x * d;
    nbt[2].y += nbt[0].y * d;
    nbt[2].z += nbt[0].z * d;
}

// Texture coordinates into the copy of the framebuffer for each vertex of the patch: the vertex is pushed
// against its normal (more with distance, up to 5000), with a wobble from RefractionWobble that moves by one row
// per frame, then projected with the camera; coordinates past the viewport are pulled halfway back.
// Also computes the tangents for bump mapping.
// TODO: 79 wrong lines (57 with registers masked). Two statement orders took it there from 96 (69): distortZ after
// halfH (89, 58; every order of that block was tried, and none of the line before) and then nearW right after
// nearH (79, 57; it was after offsetY; no order of the statements from p00 to offsetX beats it). mwcc_whatif
// --greedy now gets to 53 (29 masked) with seven scheduler picks only: in the setup after sinf (the efbHeight
// conversion's store before the 2.0f load, the fbWidth load before the viewport height load, nearLeft's fsubs
// before a conversion's store, the tiltMaybe load before the conversion constant), in the distortion block (a
// store of the conversion before the reload of halfW, a tie by generation order) and the loop tie below.
// mwcc_sched can't tell for the block after sinf (the original's order needs a dependence that ours has: the
// viewport width load is on our critical path and not on the original's). The rest was measured before this.
// nearW uses WINDOW_ASPECT, whose (int) cast makes UpdateCameraShotsAndProjection match.
// The setup before the loops is scheduled differently and its registers differ (88 wrong lines, 58 with
// registers masked), in the halfW/centerX/halfH/distortion block and in the block after sinf; in the loop
// only the register of w and the place of the halfW reload differ. Moving the distortion lines, swapping
// px/py or dropping w didn't help, and the permuter (3 minutes) gave only noise (WavePatchViewMtx[2][0] read
// through an inline, distortX moved after centerX). All instructions are there: mwcc_whatif names only scheduler
// picks (the width load of nearW before the fbWidth load of scaleX, by path length) and a CSE of pRenderMode at
// scaleX. Also tried: moving the p00..p12 loads, scaleX/offsetX before scaleY, nearTop, fovScale, halfH or centerX
// to other places, LERP inline in distortX/distortZ, a `Vec cam` as in the reflection function (worse);
// rewrite_search found nothing. PAD_STACK stands for 0xC bytes at the bottom of the frame that no helper
// tried (sinf/cosf wrappers, other shapes of ComputeWaveTangents) explains. A `Vec d` (or `Vec view`) in place of
// dx/dy/dz (vx/vy/vz) gives the same code without the pad, as the Vec locals did in the reflection function next
// door, but nothing tells which one.
// mwcc_whatif --greedy: three scheduler picks give 61 (44 masked): the fbWidth load of scaleX before the viewport
// width load of nearW, the store of scaleY's efbHeight conversion before the tiltMaybe load, and in the loop py's
// add before w = -vz's fneg (a tie broken by source order). Also tried for that tie: w = -vz after the two sums,
// px and py with / -vz and no w, py first, py's sum before w (all worse); and the distortion lines after halfW,
// centerX or halfH, halfH before centerX or first (worse). No declaration moved up to six places helps.
// Swapping the factors of scaleY or scaleX gives the same code, and the terms of offsetY or offsetX one line
// worse. Undoing the CSE of pRenderMode at scaleX (shared with scaleY) gives 77 (47 masked), but nothing in the
// source between them would stop it.
// mwcc_sched: the halfW/centerX/halfH block is in the original's order once its registers are: the pass after
// colouring, run with the original's registers, gives it. In the block after sinf, ours issues the viewport height
// load before the mulli of the Cameras index (both passes) because the load is on the critical path (to scaleX
// through two fdivs), where the reflection function's setup loses its pick at a tie by height: not the same cause.
// Also tried (2026-12-06): WINDOW_ASPECT without its (int) cast, a tan local (same code), a Camera pointer (102)
// and a WindowViewport pointer (188); 3000 sampled orders of nearW..offsetX with nearW free to move (none
// better); print_probe (no dead read helps). In the original the fmuls of nearH waits for the sinf/cosf fdivs
// before the viewport width load issues, so that load can't be on its critical path as it is on ours.
void WavePatch_ComputeRefractionTexCoordsAndTangents(WavePatch* patch) {
    f32 halfW;
    f32 offsetX;
    f32 offsetY;
    f32 camX;
    f32 camY;
    f32 camZ;
    f32 halfH;
    f32 centerX;
    f32 centerY;
    f32 distortX;
    f32 distortZ;
    f32 distortion;
    f32 top;
    f32 nearZ;
    f32 halfFov;
    f32 nearH;
    f32 nearW;
    f32 nearTop;
    f32 nearLeft;
    f32 scaleX;
    f32 scaleY;
    f32 p00;
    f32 p02;
    f32 p11;
    f32 p12;
    f32 fovScale;
    f32 wobble;
    s32 i;
    s32 n;
    s32 j;
    Vec* v;
    Vec* nbt;
    f32* uv;
    f32 depth;
    f32 x;
    f32 y;
    f32 z;
    f32 vx;
    f32 vy;
    f32 vz;
    f32 w;
    f32 px;
    f32 py;
    f32 dx;
    f32 dy;
    f32 dz;
    PAD_STACK(0xC);

    if (!WaterRefractionEnabled) {
        if (WaterBumpMappingEnabled) {
            n = patch->gridDim;
            for (i = 0; i < n; i++) {
                for (j = 0; j < n; j++) {
                    if (patch->vertsCur[i * n + j].y < -5000.0f) {
                        continue;
                    }
                    nbt = &patch->nbtCur[(i * n + j) * 3];
                    if (nbt[0].x != 0.0f || nbt[0].y != 0.0f || nbt[0].z != 0.0f) {
                        ComputeWaveTangents(nbt);
                    }
                }
            }
        }
    } else {
        distortion = LERP(CurWeatherParams->refractionDistortion[0], CurWeatherParams->refractionDistortion[1],
                          RaceProgress);
        distortX = 4.0f * (WavePatchViewMtx[2][0] * distortion);
        halfW = 0.5f * CurWindowViewports[PlayerWindowToRender].width / pRenderMode->fbWidth;
        centerX = halfW + CurWindowViewports[PlayerWindowToRender].left / pRenderMode->fbWidth;
        halfH = 0.5f * CurWindowViewports[PlayerWindowToRender].height / pRenderMode->efbHeight;
        distortZ = 4.0f * (WavePatchViewMtx[2][2] * distortion);
        if (NumHumanPlayers == 2 && NextGameState != 8 && NextGameState != 9) {
            top = PlayerWindowToRender == 0 ? -(pRenderMode->xfbHeight >> 2) : pRenderMode->xfbHeight >> 2;
            centerY = PlayerWindowToRender == 0 ? 0.25f : 0.75f;
        } else {
            top = CurWindowViewports[PlayerWindowToRender].top;
            centerY = halfH + top / pRenderMode->efbHeight;
        }
        camX = Cameras[PlayerWindowToRender].camPos.x;
        camY = Cameras[PlayerWindowToRender].camPos.y;
        camZ = Cameras[PlayerWindowToRender].camPos.z;
        nearZ = Cameras[PlayerWindowToRender].nearZ;
        halfFov = 3.14159f * (0.5f * Cameras[PlayerWindowToRender].currentFov) / 180.0f;
        nearH = nearZ * (sinf(halfFov) / cosf(halfFov));
        nearW = nearH * WINDOW_ASPECT(PlayerWindowToRender);
        p00 = WavePatchProjMtx[0][0];
        p02 = WavePatchProjMtx[0][2];
        p11 = WavePatchProjMtx[1][1];
        p12 = WavePatchProjMtx[1][2];
        nearTop = nearH + Cameras[PlayerWindowToRender].tiltMaybe;
        scaleY = (1.0f / -(2.0f * nearH)) * (CurWindowViewports[PlayerWindowToRender].height / pRenderMode->efbHeight);
        offsetY = -nearTop * scaleY + top / pRenderMode->efbHeight;
        nearLeft = Cameras[PlayerWindowToRender].field9_0x60 - nearW;
        scaleX = (1.0f / (2.0f * nearW)) * (CurWindowViewports[PlayerWindowToRender].width / pRenderMode->fbWidth);
        offsetX = -nearLeft * scaleX + CurWindowViewports[PlayerWindowToRender].left / pRenderMode->fbWidth;
        fovScale = (NumHumanPlayers > 1 ? 0.0f : 1.0f) * Cameras[PlayerWindowToRender].currentFov / 80.0f;
        n = patch->gridDim;
        for (i = 0; i < n; i++) {
            wobble = RefractionWobble[(GameStateFrameCounter + i) & 15];
            for (j = 0; j < n; j++) {
                v = &patch->vertsCur[i * n + j];
                if (v->y < -5000.0f) {
                    continue;
                }
                nbt = &patch->nbtCur[(i * n + j) * 3];
                uv = &patch->tex0Cur[(i * n + j) * 2];
                dx = v->x - camX;
                dy = v->y - camY;
                dz = v->z - camZ;
                depth = -(dx * WavePatchViewMtx[2][0] + dy * WavePatchViewMtx[2][1] + dz * WavePatchViewMtx[2][2]);
                if (depth < 0.0f) {
                    continue;
                }
                if (WaterBumpMappingEnabled && (nbt[0].x != 0.0f || nbt[0].y != 0.0f || nbt[0].z != 0.0f)) {
                    ComputeWaveTangents(nbt);
                }
                depth *= 1.0f / 20000;
                if (depth > 0.25f) {
                    depth = 0.25f;
                }
                x = v->x - depth * fovScale * (3500.0f * (nbt[0].x + distortX * wobble));
                y = v->y;
                z = v->z - depth * fovScale * (3500.0f * (nbt[0].z + distortZ * wobble));
                vx = WavePatchViewMtx[0][0] * x + WavePatchViewMtx[0][1] * y + WavePatchViewMtx[0][2] * z +
                     WavePatchViewMtx[0][3];
                vy = WavePatchViewMtx[1][0] * x + WavePatchViewMtx[1][1] * y + WavePatchViewMtx[1][2] * z +
                     WavePatchViewMtx[1][3];
                vz = WavePatchViewMtx[2][0] * x + WavePatchViewMtx[2][1] * y + WavePatchViewMtx[2][2] * z +
                     WavePatchViewMtx[2][3];
                if (vz < -nearZ) {
                    w = -vz;
                    px = (p00 * vx + p02 * vz) / w;
                    py = (p11 * vy + p12 * vz) / w;
                    uv[0] = centerX + px * halfW;
                    uv[1] = centerY + -py * halfH;
                    if (uv[0] < centerX - halfW) {
                        uv[0] -= 0.5f * (uv[0] - (centerX - halfW));
                    } else if (uv[0] > centerX + halfW) {
                        uv[0] -= 0.5f * (uv[0] - (centerX + halfW));
                    }
                    if (uv[1] < centerY - halfH) {
                        uv[1] -= 0.5f * (uv[1] - (centerY - halfH));
                    } else if (uv[1] > centerY + halfH) {
                        uv[1] -= 0.5f * (uv[1] - (centerY + halfH));
                    }
                } else {
                    uv[0] = offsetX + vx * scaleX;
                    uv[1] = offsetY + vy * scaleY;
                }
            }
        }
    }
}

void CaptureFramebufferForWaterTransparency(void) {
    if (WaterRefractionEnabled) {
        GXSetTexCopySrc(0, 0, pRenderMode->fbWidth, pRenderMode->efbHeight);
        GXSetTexCopyDst(pRenderMode->fbWidth, pRenderMode->efbHeight, GX_TF_RGB565, GX_FALSE);
        GXCopyTex(XfbToShow == XfbB ? XfbA : XfbB, GX_FALSE);
        GXInitTexObjData(&ScreenCopyTexObj, XfbToShow == XfbB ? XfbA : XfbB);
    }
}

// Texture coordinates into the reflection texture for each vertex of the patch: the eye vector is reflected on
// the vertex normal (tilted less with distance, up to 3500), and the reflected point is projected with the
// camera, or mapped onto the near plane when it is behind it.
// TODO: 93 wrong lines (71 with registers masked), frame right. Left: the setup after cosf is scheduled
// differently (the original loads PlayerWindowToRender for top before the efbHeight conversion), the float
// registers in the loop, and the order of the projection's products. mwcc_whatif --greedy gets to about 57 (43
// masked) by keeping the copy that value numbering makes of the setup's PlayerWindowToRender (for the loop's
// currentFov), loads of the conversion constant and of 1.0f again at scaleX, plus scheduler picks. No order of
// the setup statements (3000 sampled) or of the declarations helps, nor a fov local in the loop, a Camera
// pointer (after the calls or before the loop), a GXRenderModeObj pointer local (worse), a Vec for halfW/halfH,
// left/top or scaleX/scaleY (same code, a bigger frame), scaleY's ratio in a variable first, or other operand
// orders and casts in the setup. Only scaleY with its factors swapped, `(480.0f / efbHeight) * (1.0f / -(...))`,
// helps the setup (88, 59 masked), but its fmuls then takes its operands in the other order than the original's.
// Why the setup differs (Scheduler.c, MachineSimulation603.c): the 603 model's five-entry completion queue fills
// behind each fdivs, and where the original issues the lha of PlayerWindowToRender for top before the lhz of
// efbHeight, neither is on the critical path, each has one dependent waiting only on it, and the lhz wins by height.
// The original's lha had a second such dependent that its final code doesn't show (a copy coalesced later: the kept
// value-numbering copy that mwcc_whatif names is one). Not found: an s16 or s32 window local, or a Camera pointer,
// for top, left or the loop's currentFov in any combination (93 at best, 98 with the pad shrunk to fit them).
// The vertex is read through v (a pos local copied from it kept pos.x in its own register: 121 lines).
// nx and nz are named locals: the clamp's copy back (`fmr f12, f5`) stays only for a named local, where a Vec
// member or an inline helper's parameter merges it. PAD_STACK stands for 32 bytes below the spilled locals; two
// Vecs and 8 bytes fit (an inline abs helper's two results give the 8), but nothing tells which.
// Also tried (2026-12): halfW (with left, scaleX) right after halfH, or the x lines before the y ones, which helped
// the refraction function (101-103 here); w first, view.y first, operand orders of the projection (92-100).
// mwcc_sched can't judge the setup by statement orders: its block holds code hoisted out of the loop.
void WavePatch_ComputeWaterReflectionTexCoords(WavePatch* patch) {
    Vec cam;
    f32 nearZ;
    f32 halfFov;
    f32 halfH;
    f32 halfW;
    f32 negNearZ;
    f32 left;
    f32 top;
    f32 scaleX;
    f32 scaleY;
    f32 p00;
    f32 p02;
    f32 p11;
    f32 p12;
    s32 i;
    s32 j;
    s32 n;
    Vec* v;
    Vec* normal;
    f32* uv;
    f32 depth;
    f32 k;
    f32 nx;
    f32 nz;
    Vec d;
    f32 dot;
    Vec r;
    Vec view;
    f32 w;
    PAD_STACK(32);

    if (WaterReflectionEnabled) {
        cam.x = Cameras[PlayerWindowToRender].camPos.x;
        cam.y = Cameras[PlayerWindowToRender].camPos.y;
        cam.z = Cameras[PlayerWindowToRender].camPos.z;
        nearZ = Cameras[PlayerWindowToRender].nearZ;
        halfFov = 3.14159f * (0.5f * Cameras[PlayerWindowToRender].currentFov) / 180.0f;
        halfH = nearZ * (sinf(halfFov) / cosf(halfFov));
        negNearZ = -nearZ;
        top = halfH + Cameras[PlayerWindowToRender].tiltMaybe;
        scaleY = (1.0f / -(2.0f * halfH)) * (480.0f / pRenderMode->efbHeight);
        halfW = halfH * ((f32)pRenderMode->fbWidth / (f32)pRenderMode->xfbHeight);
        left = Cameras[PlayerWindowToRender].field9_0x60 - halfW;
        scaleX = (1.0f / (2.0f * halfW)) * ((f32)pRenderMode->fbWidth / (f32)pRenderMode->fbWidth);
        p00 = WavePatchProjMtx[0][0];
        p02 = WavePatchProjMtx[0][2];
        p11 = WavePatchProjMtx[1][1];
        p12 = WavePatchProjMtx[1][2];
        n = patch->gridDim;
        for (i = 0; i < n; i++) {
            for (j = 0; j < n; j++) {
                v = &patch->vertsCur[i * n + j];
                if (v->y < -5000.0f) {
                    continue;
                }
                normal = &patch->nbtCur[(i * n + j) * 3];
                uv = &patch->tex1Cur[(i * n + j) * 2];
                view.x = v->x - cam.x;
                view.y = v->y - cam.y;
                view.z = v->z - cam.z;
                depth = -(view.x * WavePatchViewMtx[2][0] + view.y * WavePatchViewMtx[2][1] +
                          view.z * WavePatchViewMtx[2][2]);
                if (depth < 0.0f) {
                    continue;
                }
                if (depth > 3500.0f) {
                    depth = 3500.0f;
                }
                k = depth / 3500.0f;
                nx = k * (0.15f * normal->x * Cameras[PlayerWindowToRender].currentFov / 80.0f);
                nz = k * (0.15f * normal->z * Cameras[PlayerWindowToRender].currentFov / 80.0f);
                if (ABS(nx) > 0.03f) {
                    nx = nx < 0.0f ? -0.03f : 0.03f;
                }
                if (ABS(nz) > 0.03f) {
                    nz = nz < 0.0f ? -0.03f : 0.03f;
                }
                d.x = cam.x - v->x;
                d.z = cam.z - v->z;
                d.y = cam.y - (CurrentWaterLevel + k * (CurrentWaterLevel - v->y));
                dot = 2.0f * (d.x * nx + d.y * normal->y + d.z * nz);
                r.x = nx * dot - d.x;
                r.y = -(normal->y * dot - d.y);
                r.z = nz * dot - d.z;
                view.z = WavePatchViewMtx[2][0] * r.x + WavePatchViewMtx[2][1] * r.y + WavePatchViewMtx[2][2] * r.z;
                view.x = -(WavePatchViewMtx[0][0] * r.x + WavePatchViewMtx[0][1] * r.y + WavePatchViewMtx[0][2] * r.z);
                view.y = WavePatchViewMtx[1][0] * r.x + WavePatchViewMtx[1][1] * r.y + WavePatchViewMtx[1][2] * r.z;
                if (view.z < negNearZ) {
                    view.x = p00 * view.x + p02 * view.z;
                    view.y = p11 * view.y + p12 * view.z;
                    w = 1.0f / -view.z;
                    uv[0] = 0.5f * (1.0f + view.x * w);
                    uv[1] = 0.5f * (1.0f - view.y * w);
                } else {
                    uv[0] = scaleX * (view.x - left);
                    uv[1] = scaleY * (view.y - top);
                }
            }
        }
    }
}

// Fills the EFB to the right of x = 479 with black, past the 480 texels that the reflection texture copies
void ClearEFBRightStripToBlack_OCH(void) {
    GXColor black;

    GXSetScissor(0, 0, pRenderMode->fbWidth, pRenderMode->xfbHeight);
    GXSetViewport(0.0f, 0.0f, pRenderMode->fbWidth, pRenderMode->xfbHeight, 0.0f, 1.0f);
    GXSetProjection(ScreenOrthoProjMtx, GX_ORTHOGRAPHIC);
    GXLoadPosMtxImm(IdentityMtx, GX_PNMTX0);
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

// Sets up the GX state to draw the water surface: the lighting, the TEV stages, the texgens and their matrices,
// and the textures.
// TODO: the frame: _pad1, _pad2 and PAD_STACK stand for 0x2C bytes that the original has and we can't explain.
//   PAD_STACK's 0x24 sit between the GXColor argument copies at the bottom and the Mtx locals. An inline
//   `Lerp(a, b, t)` for the three float LERPs gives the frame size (16 bytes each) but puts its slots below the
//   argument copies, and a u8 inline for the color LERPs stores each result through the stack.
void SetupWaterSurfaceDraw(void) {
    static f32 fadeThresholds[3] = { 0.05f, 0.1f, 0.7f };
    static f32 indTexMtx[2][3] = { { 0.5f, 0.0f, 0.0f }, { 0.0f, 0.5f, 0.0f } };
    GXColor ambient;
    GXColor light;
    GXColor matColor = { 0xFF, 0xFF, 0xFF, 0xFF };
    Vec lightPos = { 0.0f, 0.0f, 0.0f };
    Vec lightDir = { 0.0f, 0.0f, -1.0f };
    GXLightObj lightObj;
    Mtx lightNrmMtx;
    u8 _pad1[4]; // see the TODO
    GXTexObj bumpTexCur;
    GXTexObj bumpTexNext;
    GXTexObj flatTex;
    GXTexObj rainTex;
    GXTexObj overlayTex;
    GXColor kColorCourse;
    u8 _pad2[4]; // see the TODO
    GXColor kColorRain;
    Mtx m2;
    Mtx m;
    Mtx viewRot;
    s16 bumpIdx;
    u8 bumpBlend;
    f32 dist;
    f32 amount;
    f32 k;
    s16 stage;
    s8 useAltOverlay;
    s16 gradCoord;
    s16 courseCoord;
    s16 texCoord;
    s16 flatCoord;
    GXTevColorArg colorB;
    GXTevColorArg colorC;

    PAD_STACK(0x24);

    useAltOverlay = CurWeatherParams->particleType != 1 && lbl_80691138;
    if (DebugDrawWaterHeightmap) {
        SetupWaterHeightmapDraw();
        return;
    }

    // The bump map is blended between two frames of an animated texture
    if (WaterBumpMappingEnabled) {
        UpdateWaterRadialGradientTexIncremental();
        bumpIdx = WaterBumpFrame;
        bumpBlend = 128.0 * (WaterBumpFrame - bumpIdx);
        TEXGetGXTexObjFromPalette(WaterTexPalette, &bumpTexCur, bumpIdx);
        TEXGetGXTexObjFromPalette(WaterTexPalette, &bumpTexNext, bumpIdx + 1 >= 10 ? bumpIdx : bumpIdx + 1);
        BlendTexObjData(&bumpTexCur, &bumpTexNext, bumpBlend, &WaterBumpTexObjs[GameStateFrameCounter & 1]);
        if (PlayerWindowToRender == 0 && TransitionStateMaybe == -1) {
            WaterBumpFrame += WaterBumpFrameStep;
            if (WaterBumpFrameStep > 0.0) {
                if (WaterBumpFrame >= 9.0) {
                    WaterBumpFrame = 8.92;
                    WaterBumpFrameStep = -0.08;
                }
            } else {
                if (WaterBumpFrame <= 0.0) {
                    WaterBumpFrame = 0.0;
                    WaterBumpFrameStep = 0.08;
                }
            }
        }
    } else {
        TEXGetGXTexObjFromPalette(WaterTexPalette, &flatTex, 11);
        GXInitTexObjWrapMode(&flatTex, GX_CLAMP, GX_CLAMP);
    }
    if (useAltOverlay) {
        TEXGetGXTexObjFromPalette(WaterTexPalette, &flatTex, 11);
        GXInitTexObjWrapMode(&flatTex, GX_CLAMP, GX_CLAMP);
    }
    if (CurWeatherParams->particleType == 1 && WeatherParticleSystem->drawFraction > fadeThresholds[0]) {
        TEXGetGXTexObjFromPalette(WaterRainTexPalette, &rainTex, (u32)GameStateFrameCounter % 12);
        GXInitTexObjWrapMode(&rainTex, GX_REPEAT, GX_REPEAT);
    }
    TEXGetGXTexObjFromPalette(WeatherWaterTexPalette, &overlayTex, 1);
    GXInitTexObjWrapMode(&overlayTex, GX_REPEAT, GX_REPEAT);

    // The colors of the light that makes the water shine, and the ambient
    ambient.r = LERP(CurWeatherParams->waterAmbientColor[0].r, CurWeatherParams->waterAmbientColor[1].r, RaceProgress);
    ambient.g = LERP(CurWeatherParams->waterAmbientColor[0].g, CurWeatherParams->waterAmbientColor[1].g, RaceProgress);
    ambient.b = LERP(CurWeatherParams->waterAmbientColor[0].b, CurWeatherParams->waterAmbientColor[1].b, RaceProgress);
    ambient.a = LERP(CurWeatherParams->waterAmbientColor[0].a, CurWeatherParams->waterAmbientColor[1].a, RaceProgress);
    light.r = LERP(CurWeatherParams->waterLightColor[0].r, CurWeatherParams->waterLightColor[1].r, RaceProgress);
    light.g = LERP(CurWeatherParams->waterLightColor[0].g, CurWeatherParams->waterLightColor[1].g, RaceProgress);
    light.b = LERP(CurWeatherParams->waterLightColor[0].b, CurWeatherParams->waterLightColor[1].b, RaceProgress);
    light.a = LERP(CurWeatherParams->waterLightColor[0].a, CurWeatherParams->waterLightColor[1].a, RaceProgress);
    light.r -= ambient.r;
    light.g -= ambient.g;
    light.b -= ambient.b;
    light.a -= ambient.a;

    PSMTXInverse(CurViewMtx, lightNrmMtx);
    PSMTXTranspose(lightNrmMtx, lightNrmMtx);
    PSMTXMultVec(lightNrmMtx, &lightDir, &lightDir);
    GXLoadPosMtxImm(CurViewMtx, GX_PNMTX0);
    GXLoadNrmMtxImm(lightNrmMtx, GX_PNMTX0);
    GXSetCurrentMtx(GX_PNMTX0);
    lightPos.x = Cameras[PlayerWindowToRender].camPos.x;
    lightPos.y = CurrentWaterLevel;
    lightPos.z = Cameras[PlayerWindowToRender].camPos.z;
    PSMTXMultVec(CurViewMtx, &lightPos, &lightPos);
    GXInitLightPos(&lightObj, lightPos.x, lightPos.y, lightPos.z);
    GXInitLightDir(&lightObj, lightDir.x, lightDir.y, lightDir.z);
    GXInitLightSpot(&lightObj, 45.0f, GX_SP_OFF);
    dist = Cameras[PlayerWindowToRender].camPos.y - CurrentWaterLevel;
    dist = dist < 1.0f ? 1.0f : dist;
    GXInitLightDistAttn(&lightObj,
                        dist * LERP(CurWeatherParams->waterLightDistAttn[0], CurWeatherParams->waterLightDistAttn[1], RaceProgress) / 50.0f,
                        0.01f, GX_DA_STEEP);
    GXInitLightColor(&lightObj, light);
    GXLoadLightObjImm(&lightObj, GX_LIGHT0);

    GXSetNumChans(2);
    GXSetChanCtrl(GX_COLOR0, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanCtrl(GX_ALPHA0, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanCtrl(GX_COLOR1, GX_TRUE, GX_SRC_REG, GX_SRC_REG, GX_LIGHT0, GX_DF_NONE, GX_AF_SPOT);
    GXSetChanCtrl(GX_ALPHA1, GX_TRUE, GX_SRC_REG, GX_SRC_REG, GX_LIGHT0, GX_DF_NONE, GX_AF_SPOT);
    GXSetChanAmbColor(GX_COLOR1A1, ambient);
    GXSetChanMatColor(GX_COLOR1A1, matColor);

    // The texgens: the main texture, the reflection, the bump map or the normal, the course map, the overlay
    texCoord = 1;
    GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
    if (WaterReflectionEnabled) {
        texCoord = 2;
        GXSetTexCoordGen(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_TEX1, GX_IDENTITY);
    }
    if (WaterBumpMappingEnabled) {
        gradCoord = texCoord;
        GXSetTexCoordGen(texCoord++, GX_TG_MTX2x4, GX_TG_POS, GX_TEXMTX0);
        GXSetTexCoordGen(texCoord++, GX_TG_MTX2x4, GX_TG_BINRM, GX_TEXMTX1);
        GXSetTexCoordGen(texCoord++, GX_TG_MTX2x4, GX_TG_TANGENT, GX_TEXMTX1);
        GXSetTexCoordGen(texCoord++, GX_TG_MTX2x4, GX_TG_NRM, GX_TEXMTX2);
    } else {
        gradCoord = texCoord;
        GXSetTexCoordGen(texCoord++, GX_TG_MTX2x4, GX_TG_NRM, GX_TEXMTX0);
    }
    courseCoord = texCoord;
    GXSetTexCoordGen(texCoord++, GX_TG_MTX2x4, GX_TG_POS, GX_TEXMTX3);
    if (!useAltOverlay) {
        flatCoord = texCoord;
        GXSetTexCoordGen(texCoord++, GX_TG_MTX2x4, GX_TG_POS, GX_TEXMTX4);
    } else {
        flatCoord = texCoord;
        GXSetTexCoordGen(texCoord++, GX_TG_MTX2x4, GX_TG_NRM, GX_TEXMTX4);
    }
    GXSetNumTexGens(texCoord);

    // The TEV stages
    GXSetTevOrder(GX_TEVSTAGE0, courseCoord, GX_TEXMAP4, GX_COLOR_NULL);
    if (CourseId == 2 || (CurWeatherParams->skyId != 1 && CurWeatherParams->skyId != 3 && CurWeatherParams->skyId != 8 &&
                          CurWeatherParams->skyId != 9)) {
        GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
    } else {
        GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO);
    }
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_TEXA);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG2);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG2);
    stage = 1;
    if (WaterRefractionEnabled) {
        GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR1A1);
        GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
        GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_RASA, GX_CA_RASA, GX_CA_ZERO);
        GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG1);
        GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_2, GX_TRUE, GX_TEVPREV);
        stage = 2;
    }
    if (WaterReflectionEnabled) {
        if (WaterRefractionEnabled) {
            GXSetTevOrder(stage, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR_NULL);
            GXSetTevColorIn(stage, GX_CC_TEXC, GX_CC_C1, GX_CC_APREV, GX_CC_ZERO);
            GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
            GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        } else {
            GXSetTevOrder(stage, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR_NULL);
            GXSetTevColorIn(stage, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
            GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
            GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        }
        stage++;
    }
    if (WaterRefractionEnabled || WaterReflectionEnabled) {
        if (WaterReflectionEnabled) {
            GXSetTevOrder(stage, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR1A1);
            GXSetTevColorIn(stage, GX_CC_ZERO, GX_CC_CPREV, GX_CC_RASC, GX_CC_ZERO);
            GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
            GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        } else {
            GXSetTevOrder(stage, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR1A1);
            GXSetTevColorIn(stage, GX_CC_ZERO, GX_CC_C1, GX_CC_RASC, GX_CC_ZERO);
            GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
            GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        }
    } else {
        GXSetTevOrder(stage, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR1A1);
        GXSetTevColorIn(stage, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_RASC);
        GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
        GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    }
    if (WaterBumpMappingEnabled) {
        GXSetNumIndStages(1);
        GXSetIndTexOrder(GX_INDTEXSTAGE0, gradCoord, GX_TEXMAP2);
        stage++;
        GXSetTevIndBumpST(stage, GX_INDTEXSTAGE0, GX_ITM_0);
        GXSetIndTexMtx(GX_ITM_0, indTexMtx, 0);
        GXSetIndTexCoordScale(GX_INDTEXSTAGE0, GX_ITS_1, GX_ITS_1);
        GXSetTevOrder(stage, gradCoord + 1, GX_TEXMAP3 | GX_TEX_DISABLE, GX_COLOR_NULL);
        GXSetTevColorIn(stage, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO);
        GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
        GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG0);
        GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG0);
        stage++;
        GXSetTevOrder(stage, gradCoord + 2, GX_TEXMAP3 | GX_TEX_DISABLE, GX_COLOR_NULL);
        GXSetTevColorIn(stage, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO);
        GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
        GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG0);
        GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG0);
        stage++;
        GXSetTevOrder(stage, gradCoord + 3, GX_TEXMAP3, GX_COLOR_NULL);
        GXSetTevColorIn(stage, GX_CC_CPREV, GX_CC_TEXC, GX_CC_TEXA, GX_CC_ZERO);
        GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
        GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        stage++;
    } else {
        stage++;
        GXSetTevOrder(stage, gradCoord, GX_TEXMAP2, GX_COLOR_NULL);
        GXSetTevColorIn(stage, GX_CC_CPREV, GX_CC_TEXC, GX_CC_TEXA, GX_CC_ZERO);
        GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
        GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        stage++;
    }
    if (useAltOverlay) {
        GXSetTevOrder(stage, flatCoord, GX_TEXMAP6, GX_COLOR_NULL);
        GXSetTevColorIn(stage, GX_CC_CPREV, GX_CC_TEXC, GX_CC_TEXA, GX_CC_ZERO);
        GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
        GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        stage++;
    }
    if ((CourseId == 0 || CourseId == 1 || CourseId == 7 || CourseId == 8) && !useAltOverlay) {
        if (CourseId == 7) {
            kColorCourse.a = (CurrentWaterLevel + 287) * 255 / 317;
            GXSetTevKColor(GX_KCOLOR2, kColorCourse);
            GXSetTevKColorSel(stage, GX_TEV_KCSEL_K2_A);
            GXSetTevOrder(stage, courseCoord, GX_TEXMAP5, GX_COLOR_NULL);
            GXSetTevColorIn(stage, GX_CC_ZERO, GX_CC_ONE, GX_CC_TEXC, GX_CC_QUARTER);
            GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
            GXSetTevColorOp(stage, GX_TEV_SUB, GX_TB_ZERO, GX_CS_SCALE_4, GX_TRUE, GX_TEVREG0);
            GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            stage++;
            GXSetTevOrder(stage, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR_NULL);
            GXSetTevColorIn(stage, GX_CC_C1, GX_CC_CPREV, GX_CC_C0, GX_CC_ZERO);
            GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
            GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            stage++;
            if (CourseId != 8) {
                if (CurWeatherParams->skyId != 1 && CurWeatherParams->skyId != 3 && CurWeatherParams->skyId != 8 &&
                    CurWeatherParams->skyId != 9) {
                    GXSetTevOrder(stage, flatCoord, GX_TEXMAP6, GX_COLOR_NULL);
                    GXSetTevColorIn(stage, GX_CC_TEXC, GX_CC_ZERO, GX_CC_C0, GX_CC_CPREV);
                    GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
                    GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
                    GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
                    stage++;
                }
            }
        } else {
            GXSetTevOrder(stage, courseCoord, GX_TEXMAP5, GX_COLOR_NULL);
            GXSetTevColorIn(stage, GX_CC_CPREV, GX_CC_C1, GX_CC_TEXC, GX_CC_ZERO);
            GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_TEXA);
            GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG0);
            stage++;
            if (CourseId != 8) {
                if (CurWeatherParams->skyId != 1 && CurWeatherParams->skyId != 3 && CurWeatherParams->skyId != 8 &&
                    CurWeatherParams->skyId != 9) {
                    GXSetTevOrder(stage, flatCoord, GX_TEXMAP6, GX_COLOR_NULL);
                    GXSetTevColorIn(stage, GX_CC_ZERO, GX_CC_TEXC, GX_CC_A0, GX_CC_CPREV);
                    GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
                    GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
                    GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
                    stage++;
                }
            }
        }
    }
    if (CurWeatherParams->particleType == 1) {
        amount = WeatherParticleSystem->drawFraction;
        if (amount > fadeThresholds[0] && !useAltOverlay) {
            if (amount >= fadeThresholds[2]) {
                k = 1.0f;
                colorB = GX_CC_TEXC;
                colorC = GX_CC_TEXC;
            } else if (amount >= fadeThresholds[1]) {
                colorB = GX_CC_TEXA;
                colorC = GX_CC_TEXC;
                k = (amount - fadeThresholds[1]) /
                    (fadeThresholds[2] - fadeThresholds[1]);
            } else {
                colorB = GX_CC_ZERO;
                colorC = GX_CC_TEXA;
                k = (amount - fadeThresholds[0]) /
                    (fadeThresholds[1] - fadeThresholds[0]);
            }
            kColorRain.r = kColorRain.g = kColorRain.b = 255.0f * k;
            GXSetTevKColor(GX_KCOLOR0, kColorRain);
            GXSetTevKColorSel(stage, GX_TEV_KCSEL_K0);
            GXSetTevOrder(stage, flatCoord, GX_TEXMAP7, GX_COLOR_NULL);
            GXSetTevColorIn(stage, colorB, colorC, GX_CC_QUARTER, GX_CC_ZERO);
            GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
            GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_DIVIDE_2, GX_TRUE, GX_TEVREG0);
            GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            stage++;
            GXSetTevOrder(stage, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR_NULL);
            GXSetTevColorIn(stage, GX_CC_ZERO, GX_CC_C0, GX_CC_A2, GX_CC_CPREV);
            GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
            GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            stage++;
        }
    }
    GXSetTevOrder(stage, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR0A0);
    GXSetTevColorIn(stage, GX_CC_CPREV, GX_CC_RASC, GX_CC_RASA, GX_CC_ZERO);
    GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
    GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    stage++;
    if (CourseId == 2 || (NextGameState == 10 && (CourseId == 8 || CourseId == 3)) || (CourseId == 6 && WeatherIndex == 16) ||
        (CourseId == 3 && WeatherIndex == 19)) {
        GXSetTevOrder(stage, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR_NULL);
        GXSetTevColorIn(stage, GX_CC_C2, GX_CC_ZERO, GX_CC_ZERO, GX_CC_CPREV);
        GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
        GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        stage++;
    } else {
        if (CurWeatherParams->skyId != 1 && CurWeatherParams->skyId != 3 && CurWeatherParams->skyId != 8 &&
            CurWeatherParams->skyId != 9) {
            GXSetTevOrder(stage, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR_NULL);
            GXSetTevColorIn(stage, GX_CC_ZERO, GX_CC_C2, GX_CC_CPREV, GX_CC_ZERO);
            GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
            GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            stage++;
        }
    }
    GXSetNumTevStages(stage);

    // The texgen matrices
    PSMTXCopy(CurViewMtx, viewRot);
    viewRot[0][3] = viewRot[1][3] = viewRot[2][3] = 0.0f;
    if (WaterBumpMappingEnabled) {
        m[0][0] = 1.0f;
        m[0][1] = 0.0f;
        m[0][2] = 0.0f;
        m[0][3] = 0.0f;
        m[1][0] = 0.0f;
        m[1][1] = 0.0f;
        m[1][2] = -1.0f;
        m[1][3] = 0.0f;
        m[2][0] = 0.0f;
        m[2][1] = 1.0f;
        m[2][2] = 0.0f;
        m[2][3] = 0.0f;
        MTXScale(m2, 1.0f / LERP(CurWeatherParams->waterBumpTexSizeU[0], CurWeatherParams->waterBumpTexSizeU[1], RaceProgress),
                 -1.0f / LERP(CurWeatherParams->waterBumpTexSizeV[0], CurWeatherParams->waterBumpTexSizeV[1], RaceProgress), 1.0f);
        PSMTXConcat(m2, m, m2);
        GXLoadTexMtxImm(m2, GX_TEXMTX0, GX_MTX2x4);
        MTXScale(m2, 0.8f, -0.8f, 0.0f);
        PSMTXConcat(m2, viewRot, m);
        GXLoadTexMtxImm(m, GX_TEXMTX1, GX_MTX2x4);
        MTXTrans(m, 0.5f, 0.5f, 0.0f);
        MTXScale(m2, 0.4f, -0.4f, 0.0f);
        PSMTXConcat(m, m2, m);
        PSMTXConcat(m, viewRot, m2);
        MTXScale(m, 2.0f, 0.92f, 2.0f);
        PSMTXConcat(m2, m, m2);
        GXLoadTexMtxImm(m2, GX_TEXMTX2, GX_MTX2x4);
    } else {
        m[0][0] = 2.0f;
        m[0][1] = 0.0f;
        m[0][2] = 0.0f;
        m[0][3] = 0.5f;
        m[1][0] = 0.0f;
        m[1][1] = 0.0f;
        m[1][2] = 2.0f;
        m[1][3] = 0.5f;
        m[2][0] = 0.0f;
        m[2][1] = 1.0f;
        m[2][2] = 0.0f;
        m[2][3] = 0.0f;
        GXLoadTexMtxImm(m, GX_TEXMTX0, GX_MTX2x4);
    }
    if (useAltOverlay) {
        m[0][0] = 2.0f;
        m[0][1] = 0.0f;
        m[0][2] = 0.0f;
        m[0][3] = 0.5f;
        m[1][0] = 0.0f;
        m[1][1] = 0.0f;
        m[1][2] = 2.0f;
        m[1][3] = 0.5f;
        m[2][0] = 0.0f;
        m[2][1] = 1.0f;
        m[2][2] = 0.0f;
        m[2][3] = 0.0f;
        GXLoadTexMtxImm(m, GX_TEXMTX4, GX_MTX2x4);
    }
    GXLoadTexMtxImm(WorldToCourseMapTexMtx, GX_TEXMTX3, GX_MTX2x4);
    if (!useAltOverlay) {
        m[0][0] = 1.0f;
        m[0][1] = 0.0f;
        m[0][2] = 0.0f;
        m[0][3] = 0.0f;
        m[1][0] = 0.0f;
        m[1][1] = 0.0f;
        m[1][2] = -1.0f;
        m[1][3] = 0.0f;
        m[2][0] = 0.0f;
        m[2][1] = 1.0f;
        m[2][2] = 0.0f;
        m[2][3] = 0.0f;
        MTXScale(m2, 1.0f / 120, 1.0f / 120, 1.0f);
        PSMTXConcat(m2, m, m2);
        GXLoadTexMtxImm(m2, GX_TEXMTX4, GX_MTX2x4);
    }

    // The textures
    GXLoadTexObj(&ScreenCopyTexObj, GX_TEXMAP0);
    if (WaterReflectionEnabled) {
        GXLoadTexObj(&WaterReflectionTexObj, GX_TEXMAP1);
    }
    if (WaterBumpMappingEnabled) {
        GXLoadTexObj(&WaterBumpTexObjs[GameStateFrameCounter & 1], GX_TEXMAP2);
        GXLoadTexObj(&WaterGradientTexObj, GX_TEXMAP3);
    } else {
        GXLoadTexObj(&flatTex, GX_TEXMAP2);
    }
    GXLoadTexObj(&ProjectedOverlayTexObj, GX_TEXMAP4);
    GXLoadTexObj(&lbl_8039E034, GX_TEXMAP5);
    if (useAltOverlay) {
        GXLoadTexObj(&flatTex, GX_TEXMAP6);
    } else {
        GXLoadTexObj(&overlayTex, GX_TEXMAP6);
        if (CurWeatherParams->particleType == 1 && WeatherParticleSystem->drawFraction > fadeThresholds[0]) {
            GXLoadTexObj(&rainTex, GX_TEXMAP7);
        }
    }
    GXSetZCompLoc(GX_TRUE);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetBlendMode(GX_BM_NONE, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
}

// Fills the 128x128 RGBA8 radial gradient texture of the water from the weather's gradient: the color
// blends between the three stops by the distance from the center, and the alpha falls off as a cosine
// up to alphaRadius.
void InitWaterRadialGradientTex(void) {
    f32 val;
    f32 colors[3][3];
    u8* dst;
    s16 by;
    s16 bx;
    s16 y;
    s16 x;
    s16 i;
    f32 dist;
    f32 t;

    WaterGradientShownBuffer = 0;
    WaterGradientNextRow = 0;
    WaterGradientWritePtr = WaterGradientTexBuffers[WaterGradientShownBuffer ^ 1];
    CurWaterGradient = CurWeatherParams->waterGradient[0];
    GXInitTexObj(&WaterGradientTexObj, WaterGradientTexBuffers[WaterGradientShownBuffer], 128, 128, GX_TF_RGBA8, GX_CLAMP, GX_CLAMP, GX_FALSE);
    GXInitTexObjLOD(&WaterGradientTexObj, GX_LINEAR, GX_LINEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
    dst = WaterGradientTexBuffers[WaterGradientShownBuffer];
    for (i = 0; i < 3; i++) {
        colors[i][0] = CurWaterGradient.stops[i].color.r;
        colors[i][1] = CurWaterGradient.stops[i].color.g;
        colors[i][2] = CurWaterGradient.stops[i].color.b;
    }
    for (by = 0; by < 128; by += 4) {
        for (bx = 0; bx < 128; bx += 4) {
            for (y = by; y < by + 4; y++) {
                for (x = bx; x < bx + 4; x++) {
                    dist = WaterGradientDistTable[ABS(y - 64)][ABS(x - 64)] / 128.0f;
                    if (dist >= CurWaterGradient.alphaRadius) {
                        dst[0] = 0;
                    } else {
                        val = 127.5f * (CurWaterGradient.alphaScale *
                                        (1.0f - COS((180.0f / 3.14159f) * (3.14159f * (1.0f - dist / CurWaterGradient.alphaRadius)))));
                        val = val > 255.0f ? 255.0f : val;
                        OSf32tou8(&val, dst);
                    }
                    for (i = 0; i < 3; i++) {
                        if (dist <= CurWaterGradient.stops[i].dist) {
                            break;
                        }
                    }
                    if (i == 3) {
                        t = 1.0f;
                    } else if (i == 0) {
                        t = 0.0f;
                    } else if (0.0f == CurWaterGradient.stops[i].dist - CurWaterGradient.stops[i - 1].dist) {
                        t = 0.5f;
                    } else {
                        t = (dist - CurWaterGradient.stops[i - 1].dist) /
                            (CurWaterGradient.stops[i].dist - CurWaterGradient.stops[i - 1].dist);
                    }
                    if (i == 3) {
                        i--;
                    } else if (i == 0) {
                        i++;
                    }
                    val = t * colors[i][0] + (1.0f - t) * colors[i - 1][0];
                    OSf32tou8(&val, dst + 1);
                    val = t * colors[i][1] + (1.0f - t) * colors[i - 1][1];
                    OSf32tou8(&val, dst + 32);
                    val = t * colors[i][2] + (1.0f - t) * colors[i - 1][2];
                    OSf32tou8(&val, dst + 33);
                    dst += 2;
                }
            }
            dst += 32;
        }
    }
    DCStoreRangeNoSync(WaterGradientTexBuffers[WaterGradientShownBuffer], 128 * 128 * 4);
}

// Fills 4 rows of the hidden buffer of the radial gradient texture per call, like InitWaterRadialGradientTex.
// When the buffer is full it is shown, and CurWaterGradient moves towards the second gradient of the weather
// by the progress of the race.
void UpdateWaterRadialGradientTexIncremental(void) {
    f32 val;
    f32 colors[3][3];
    s16 bx;
    s16 y;
    s16 x;
    s16 i;
    s16 n;
    f32 dist;
    f32 t;

    for (i = 0; i < 3; i++) {
        colors[i][0] = CurWaterGradient.stops[i].color.r;
        colors[i][1] = CurWaterGradient.stops[i].color.g;
        colors[i][2] = CurWaterGradient.stops[i].color.b;
    }
    for (n = 0; n < 1 && WaterGradientNextRow < 128; n++) {
        for (bx = 0; bx < 128; bx += 4) {
            for (y = WaterGradientNextRow; y < WaterGradientNextRow + 4; y++) {
                for (x = bx; x < bx + 4; x++) {
                    dist = WaterGradientDistTable[ABS(y - 64)][ABS(x - 64)] / 128.0f;
                    if (dist >= CurWaterGradient.alphaRadius) {
                        WaterGradientWritePtr[0] = 0;
                    } else {
                        val = 127.5f * (CurWaterGradient.alphaScale *
                                        (1.0f - COS((180.0f / 3.14159f) * (3.14159f * (1.0f - dist / CurWaterGradient.alphaRadius)))));
                        val = val > 255.0f ? 255.0f : val;
                        OSf32tou8(&val, WaterGradientWritePtr);
                    }
                    for (i = 0; i < 3; i++) {
                        if (dist <= CurWaterGradient.stops[i].dist) {
                            break;
                        }
                    }
                    if (i == 3) {
                        t = 1.0f;
                    } else if (i == 0) {
                        t = 0.0f;
                    } else if (0.0f == CurWaterGradient.stops[i].dist - CurWaterGradient.stops[i - 1].dist) {
                        t = 0.5f;
                    } else {
                        t = (dist - CurWaterGradient.stops[i - 1].dist) /
                            (CurWaterGradient.stops[i].dist - CurWaterGradient.stops[i - 1].dist);
                    }
                    if (i == 3) {
                        i--;
                    } else if (i == 0) {
                        i++;
                    }
                    val = t * colors[i][0] + (1.0f - t) * colors[i - 1][0];
                    OSf32tou8(&val, WaterGradientWritePtr + 1);
                    val = t * colors[i][1] + (1.0f - t) * colors[i - 1][1];
                    OSf32tou8(&val, WaterGradientWritePtr + 32);
                    val = t * colors[i][2] + (1.0f - t) * colors[i - 1][2];
                    OSf32tou8(&val, WaterGradientWritePtr + 33);
                    WaterGradientWritePtr += 2;
                }
            }
            WaterGradientWritePtr += 32;
        }
        WaterGradientNextRow += 4;
    }
    if (WaterGradientNextRow >= 128) {
        GXInitTexObj(&WaterGradientTexObj, WaterGradientTexBuffers[WaterGradientShownBuffer ^ 1], 128, 128, GX_TF_RGBA8, GX_CLAMP, GX_CLAMP, GX_FALSE);
        GXInitTexObjLOD(&WaterGradientTexObj, GX_LINEAR, GX_LINEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
        WaterGradientWritePtr = WaterGradientTexBuffers[WaterGradientShownBuffer];
        WaterGradientNextRow = 0;
        DCStoreRangeNoSync(WaterGradientTexBuffers[WaterGradientShownBuffer ^ 1], 128 * 128 * 4);
        WaterGradientShownBuffer ^= 1;
        CurWaterGradient.alphaScale = LERP(CurWeatherParams->waterGradient[0].alphaScale,
                                           CurWeatherParams->waterGradient[1].alphaScale, RaceProgress);
        CurWaterGradient.alphaRadius = LERP(CurWeatherParams->waterGradient[0].alphaRadius,
                                            CurWeatherParams->waterGradient[1].alphaRadius, RaceProgress);
        for (i = 0; i < 3; i++) {
            CurWaterGradient.stops[i].color.r = LERP(CurWeatherParams->waterGradient[0].stops[i].color.r,
                                                     CurWeatherParams->waterGradient[1].stops[i].color.r, RaceProgress);
            CurWaterGradient.stops[i].color.g = LERP(CurWeatherParams->waterGradient[0].stops[i].color.g,
                                                     CurWeatherParams->waterGradient[1].stops[i].color.g, RaceProgress);
            CurWaterGradient.stops[i].color.b = LERP(CurWeatherParams->waterGradient[0].stops[i].color.b,
                                                     CurWeatherParams->waterGradient[1].stops[i].color.b, RaceProgress);
            CurWaterGradient.stops[i].dist = LERP(CurWeatherParams->waterGradient[0].stops[i].dist,
                                                  CurWeatherParams->waterGradient[1].stops[i].dist, RaceProgress);
        }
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
void SaveOrRestoreStrongwaterKeepOverlayTexPatch(s32 restore) {
    u8* save = OverlayTexPatchSave;
    s16 dx;
    s16 dy;
    u8* tex;
    u8* buf;
    GXTexObj texObj;
    s16 y;
    s16 x;
    s32 bufTilesPerRow;

    bufTilesPerRow = (GXGetTexObjWidth(&texObj) + 3) / 4;
    for (y = 0; y < 14; y++) {
        for (x = 0; x < 17; x++) {
            dx = x + 147;
            dy = y + 120;
            tex = SmthWaveTexObjDataPtr + ((dx >> 2) + (dy >> 2) * SmthWaveTilesPerRow) * 64 + (dy & 3) * 8 + (dx & 3) * 2;
            buf = save + ((x >> 2) + (y >> 2) * bufTilesPerRow) * 64 + (y & 3) * 8 + (x & 3) * 2;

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

// Copies the colors of a 17x14 patch from the second texture of ProjectedOverlayTexPalette into the overlay
// texture, after the window of Strongwater Keep is broken
void ApplyStrongwaterKeepOverlayTexPatch(void) {
    s16 dx;
    s16 dy;
    u8* d;
    u8* s;
    GXTexObj texObj;
    u8* src;
    s32 srcTilesPerRow;
    s32 token;
    s16 y;
    s16 x;

    if (StrongwaterKeepWindowBroken) {
        TEXGetGXTexObjFromPalette(ProjectedOverlayTexPalette, &texObj, 1);
        src = (u8*)((u32)GXGetTexObjData(&texObj) | 0x80000000);
        srcTilesPerRow = (GXGetTexObjWidth(&texObj) + 3) / 4;
        do {
            token = GXReadDrawSync();
        } while (token != 0xB003 && token != 0xB000);
        for (y = 0; y < 14; y++) {
            for (x = 0; x < 17; x++) {
                dx = x + 147;
                dy = y + 120;
                d = SmthWaveTexObjDataPtr + ((dx >> 2) + (dy >> 2) * SmthWaveTilesPerRow) * 64 + (dy & 3) * 8 + (dx & 3) * 2;
                s = src + ((x >> 2) + (y >> 2) * srcTilesPerRow) * 64 + (y & 3) * 8 + (x & 3) * 2;

                d[1] = s[1];
                d[32] = s[32];
                d[33] = s[33];
            }
        }
        StrongwaterKeepWindowBroken = 0;
        DCStoreRangeNoSync(SmthWaveTexObjDataPtr, SmthWaveTexWidth * SmthWaveTexHeight * 4);
    }
}

// Colors the inner vertices of the patch by their height, from waveColorLow to waveColorHigh, with
// random alpha on the high ones
// rowVerts is never read: a leftover that keeps the row's address in a register of its own (see addressing.md).
// The (u8) casts give the original's `clrlwi` before each add, which `r = MAX_ZERO(c); r += ...` and u8 temps don't.
void WavePatch_ApplyFoamAndSprayColorsMaybe_80023734(WavePatch* patch) {
    WavePatchRowSpan* span;
    Vec* v;
    Vec* rowVerts;
    s32 start;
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

    range = CurWeatherParams->waveColorMaxY - CurWeatherParams->waveColorMinY;
    dr = CurWeatherParams->waveColorHigh.r - CurWeatherParams->waveColorLow.r;
    dg = CurWeatherParams->waveColorHigh.g - CurWeatherParams->waveColorLow.g;
    db = CurWeatherParams->waveColorHigh.b - CurWeatherParams->waveColorLow.b;
    da = CurWeatherParams->waveColorHigh.a - CurWeatherParams->waveColorLow.a;
    span = &WavePatchRowSpans[1];
    for (row = 1; row < patch->gridDim - 1; row++, span++) {
        start = span->start + 1;
        end = start + span->width - 2;
        v = rowVerts = &patch->vertsCur[row * patch->gridDim];
        v += start;
        for (col = start; col < end; v++, col++) {
            c = dr * (v->y - CurWeatherParams->waveColorMinY) / range;
            c = dr - MAX_ZERO(dr - c);
            c = MAX_ZERO(c);
            r = (u8)c + CurWeatherParams->waveColorLow.r;
            c = dg * (v->y - CurWeatherParams->waveColorMinY) / range;
            c = dg - MAX_ZERO(dg - c);
            c = MAX_ZERO(c);
            g = (u8)c + CurWeatherParams->waveColorLow.g;
            c = db * (v->y - CurWeatherParams->waveColorMinY) / range;
            c = db - MAX_ZERO(db - c);
            c = MAX_ZERO(c);
            b = (u8)c + CurWeatherParams->waveColorLow.b;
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
            patch->colorsCur[col + row * patch->gridDim] = (r << 24) + (g << 16) + (b << 8) + alpha;
        }
    }
}
