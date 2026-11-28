#include <dolphin.h>
#include <dolphin/os/OSFastCast.h>
#include <stdlib.h>
#include <math.h>
#include <charPipeline/texPalette.h>
#include <wr/camera.h>
#include <wr/jetski.h>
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
// the reflection and the copy of the framebuffer for refraction), its TEV setup and texgen matrices,
// and the jetski reflection drawn on it.

#define MAX_ZERO(x) ((x) & ~((x) >> 31))
#define ABS(x) ((x) >= 0 ? (x) : -(x))
#define LERP(a, b, t) ((a) + (t) * ((b) - (a)))
#define COS(deg) SinTable[((s32)((4096 / 360.0f) * (deg)) + 0x400) & 0xFFF]

extern f32 SinTable[4096];
extern f32 lbl_80691BD0; // progress of the race, 0 to 1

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

// The indirect texture matrix of the jet ski shadow, per course
static f32 JetSkiShadowIndTexMtxPerCourse[10][2][3] = {
    { { 1.0f / 128, 0.0f, 0.0f }, { 0.0f, 1.0f / 128, 0.0f } },
    { { 1.0f / 128, 0.0f, 0.0f }, { 0.0f, 1.0f / 128, 0.0f } },
    { { 1.0f / 128, 0.0f, 0.0f }, { 0.0f, 1.0f / 128, 0.0f } },
    { { 1.0f / 128, 0.0f, 0.0f }, { 0.0f, 1.0f / 128, 0.0f } },
    { { 0.0f, 0.0f, 0.0f }, { 0.0f, 0.0f, 0.0f } },
    { { 1.0f / 128, 0.0f, 0.0f }, { 0.0f, 1.0f / 128, 0.0f } },
    { { 1.0f / 128, 0.0f, 0.0f }, { 0.0f, 1.0f / 128, 0.0f } },
    { { 1.0f / 128, 0.0f, 0.0f }, { 0.0f, 1.0f / 128, 0.0f } },
    { { 1.0f / 128, 0.0f, 0.0f }, { 0.0f, 1.0f / 128, 0.0f } },
    { { 1.0f / 128, 0.0f, 0.0f }, { 0.0f, 1.0f / 128, 0.0f } },
};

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
static f32 lbl_80254808[16] = {
    -0.032f, -0.024f, -0.016f, -0.008f, 0.0f, 0.008f, 0.016f, 0.024f,
    0.032f, 0.024f, 0.016f, 0.008f, 0.0f, -0.008f, -0.016f, -0.024f,
};

extern WeatherParams* CurWeatherParams;
extern GXRenderModeObj* pRenderMode;
extern void* XfbA;
extern void* XfbB;
extern void* XfbToShow;

extern s16 TransitionStateMaybe;
extern s8 lbl_80691108; // never set: draws the heightmap instead of the surface
extern s8 lbl_80691138; // never set
extern f64 lbl_80691130; // the frame of the bump map animation, 0 to 9, moves by lbl_806906B0 per frame
extern f64 lbl_806906B0; // 0.08 or -0.08
extern ParticleSystem* WeatherParticleSystem;
extern s8 WaterRefractionEnabled;
extern s8 WaterReflectionEnabled;
extern s8 IsDrawingWaterHeightmap;
extern s16 IsDrawingReflection;
extern VisibleCells VisibleCellGrid_Reflection[5];
void DrawAnimalReflections(void);
extern GXTexObj JetSkiShadowTplTexObjs[2];
extern f32 lbl_80691DD0; // scroll of the indirect texture in SetupJetSkiShadowDraw
extern f32 WavePatchScaleNear;
extern f32 WavePatchScaleSlope;
extern f32 lbl_80690680; // the far distance of the wave patch scale, set in wave.c
extern WavePatch WavePatchArray[];
extern MtxPtr WavePatchViewMtx;
extern Mtx44Ptr WavePatchProjMtx;
extern WavePatchRowSpan WavePatchRowSpans[48];
extern s16 PlayerWindowToRender;
extern WindowViewport* CurWindowViewports;
extern s32 GameStateFrameCounter;
extern s16 CurrentWaterLevel;
extern Mtx CurViewMtx;
extern Mtx44 lbl_803462F4; // orthographic projection for the HUD
extern Mtx IdentityMtx;

extern TEXPalettePtr lbl_80691128;
extern TEXPalettePtr lbl_8069112C;
extern TEXPalettePtr lbl_8069117C;
extern TEXPalettePtr lbl_80691180;
extern s32 lbl_80691140;
extern s8 lbl_8069167C; // set when a small ring is broken in Strongwater Keep
extern void* lbl_8069110C[2]; // 128x128 IA8 textures
extern void* lbl_80691114[2]; // the two buffers of the radial gradient texture
extern s8 lbl_8069111C;       // the buffer that WaterGradientTexObj shows
extern u8* lbl_80691120;      // where UpdateWaterRadialGradientTexIncremental writes next, in the other buffer
extern s16 lbl_80691124;      // the next row of the other buffer
extern void* WaterReflectionTexBuffer;
extern u8* HeightRampTexData;
extern u8* WaterHeightmapTexData;

extern Vec SunDirection;
extern AramFile lbl_803462B4[];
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
GXTexObj lbl_8039E0B4[2];
GXTexObj HeightRampTexObj;
GXTexObj WaterHeightmapTexObj;
Mtx lbl_8039E134;
Mtx WorldYToHeightRampTexMtx;
Mtx WorldYToHeightRampTexMtx_Bias5;
Mtx WorldXZToWavePatchUVTexMtx;
Mtx lbl_8039E200 ATTRIBUTE_ALIGN(32);
GXTexObj WaterGradientTexObj; // fabricated name

// Draws the jetski reflection texture on a 16x16 piece of the wave patch, around the point halfway
// between pos and where the segment from top to pos crosses the water.
// TODO: the parameter names are guesses, and height is never read.
// TODO: registers differ in the sqrtf result, the binary search and the grid clamp, and the stack slots
// of a few int-to-float temps; `_` is 0x18 bytes of unknown locals between view and up.
// The original's conversion slots of originX/originZ/x0/z0 (bottom up: z0 f2i, z0 i2f, x0 f2i, X half,
// originX f2i, Z half, originZ f2i, x0 i2f) don't follow statement order: reordering those four
// statements, hoisting them above the search, and naming projCenter + scale * d didn't line them up.
void DrawJetSkiShadow(s32 window, GXTexObj* tex, Vec* top, Vec* pos, BOOL full, f32 height) {
    WavePatch* patch;
    f32 t;
    f32 hitX;
    f32 hitZ;
    f32 dx;
    f32 dz;
    s32 distSq;
    f32 mid;
    f32 lo;
    f32 hi;
    f32 scale;
    s32 originX;
    s32 originZ;
    s32 x0;
    s32 z0;
    s32 i;
    s32 j;
    s32 row;
    s32 nextRow;
    f32 x;
    f32 z;
    Mtx m;
    Mtx proj;
    Mtx tmp;
    Mtx view;
    u8 _[0x18];
    Vec up;
    Vec a;
    Vec b;
    Vec eye;
    Vec target;
    f32 dist;

    if (pos->y > top->y || top->y < CurrentWaterLevel) {
        return;
    }
    patch = &WavePatchArray[window];
    t = (top->y - CurrentWaterLevel) / (top->y - pos->y);
    hitX = top->x - t * (top->x - pos->x);
    hitZ = top->z - t * (top->z - pos->z);
    hitX = 0.5f * (hitX + pos->x);
    hitZ = 0.5f * (hitZ + pos->z);
    dx = hitX - patch->projCenterX;
    dz = hitZ - patch->projCenterZ;
    distSq = dx * dx + dz * dz;
    dist = sqrtf(distSq);

    // Find the distance in the patch whose projection is dist (see the patch scale in wave.c)
    lo = 0.0f;
    hi = 8.0f * lbl_80690680;
    for (;;) {
        mid = 0.5f * (hi + lo);
        if (mid * (WavePatchScaleNear + mid * (WavePatchScaleSlope * mid)) < dist) {
            lo = mid;
        } else {
            hi = mid;
        }
        if (hi - lo < 1.0f) {
            break;
        }
    }
    scale = 0.5f * (hi + lo) / dist;

    originX = patch->gridCenterX - (patch->gridDim / 2) * 64;
    originZ = patch->gridCenterZ - (patch->gridDim / 2) * 64;
    x0 = ((s32)(patch->projCenterX + scale * dx - originX) >> 6) - 8;
    z0 = ((s32)(patch->projCenterZ + scale * dz - originZ) >> 6) - 8;
    x0 = MAX_ZERO(x0);
    z0 = MAX_ZERO(z0);
    x0 = patch->gridDim - 16 - MAX_ZERO(patch->gridDim - 16 - x0);
    z0 = patch->gridDim - 16 - MAX_ZERO(patch->gridDim - 16 - z0);

    if (full) {
        up.x = 0.0f;
        up.y = 0.0f;
        up.z = -1.0f;
        target.x = JetSkis[window].position.x;
        target.y = 20.0f + JetSkis[window].position.y;
        target.z = JetSkis[window].position.z;
        eye.x = target.x;
        eye.y = 50.0f + target.y;
        eye.z = target.z;
        a.x = JetSkis[window].forwardDir.z;
        a.y = -JetSkis[window].forwardDir.x;
        a.z = 0.0f;
        PSVECNormalize(&a, &a);
        b.x = -JetSkis[window].forwardDir.x;
        b.y = -JetSkis[window].forwardDir.z;
        b.z = 0.0f;
        PSVECNormalize(&b, &b);

        // Rotate around the jetski so that the texture follows its heading
        x = JetSkis[window].position.x;
        z = JetSkis[window].position.z;
        MTXScale(m, 0.0f, 0.0f, 0.0f);
        m[0][0] = a.x;
        m[0][2] = a.y;
        m[1][1] = 1.0f;
        m[2][0] = b.x;
        m[2][2] = b.y;
        m[0][3] = a.x * -x + a.y * -z;
        m[2][3] = b.x * -x + b.y * -z;
        m[0][3] += x;
        m[2][3] += z;

        C_MTXLookAt(view, &eye, &up, &target);
        MTXLightPerspective(proj, 45.0f, 1.0f, 0.5f, -0.5f, 0.5f, 0.5f);
        PSMTXConcat(proj, view, tmp);
        PSMTXConcat(tmp, m, proj);
        GXLoadTexMtxImm(proj, GX_TEXMTX2, GX_MTX3x4);
    }

    GXLoadTexObj(tex, GX_TEXMAP0);
    GXSetNumTexGens(full ? 3 : 1);
    GXSetNumTevStages(full ? 4 : 1);
    if (full) {
        GXSetNumIndStages(1);
        GXSetTevIndirect(GX_TEVSTAGE1, GX_INDTEXSTAGE0, GX_ITF_8, GX_ITB_ST, GX_ITM_0, GX_ITW_0, GX_ITW_0, GX_TRUE,
                         GX_FALSE, GX_ITBA_OFF);
    }

    GXSetArray(GX_VA_POS, &patch->vertsCur[x0 + z0 * patch->gridDim], sizeof(Vec));
    for (j = 0; j < 16; j++) {
        row = patch->gridDim * j;
        nextRow = patch->gridDim + row;
        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 32);
        for (i = 0; i < 16; i++) {
            GXPosition1x16(row + i);
            GXTexCoord2f32(i / 15.0f, j / 16.0f);
            GXPosition1x16(nextRow + i);
            GXTexCoord2f32(i / 15.0f, (j + 1) / 16.0f);
        }
    }
    if (full) {
        GXSetNumIndStages(0);
        GXSetTevDirect(GX_TEVSTAGE1);
    }
}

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
    GXSetIndTexMtx(GX_ITM_0, JetSkiShadowIndTexMtxPerCourse[CourseId], 1);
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

// TODO: registers differ in the clamp and the texel offsets, and the original computes tx % 4 before ty % 4.
// Tried: the order of the ox/oy statements and declarations, no gb, no locals at all, ox/oy without the
// scale, and rewrite_search (only narrower tx types, which make the structure worse).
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

// TODO: the original frame is 0x10 bigger, with x's conversion slot below z's, and the registers of the inlined
// clamp differ. Tried: explicit casts, s32 locals for x and z, a Camera pointer, `s32 i`.
// A `static inline s32 ClampTexCoord(s32 v, s32 max)` for the clamps of SampleOverlayTexAlphaAt gave 42 to 35 but a
// frame 0x10 too big (0x58) and one more saved register; it may still be a lead for a smaller inline.
void SampleOverlayTexAlphaAtCameras(void) {
    s16 i;

    for (i = 0; i < NumHumanPlayers; i++) {
        Cameras[i].overlayTexAlphaAtPos = SampleOverlayTexAlphaAt(Cameras[i].camPos.x, Cameras[i].camPos.z);
    }
}

// Sets up the water textures of the course: the projected overlay texture and its matrix (cast along the sun), the
// distance table of the radial gradient, the environment map, the screen copy and reflection textures, and the
// water effects that the weather enables.
// TODO: 107 lines with the .bss pool laid out; the rest has the original's operations, not yet checked line by line.
void InitWaterRendering(void) {
    s16 i;
    s16 j;
    f32 kx;
    f32 kz;
    f32 sx;
    f32 sz;
    s32 sizeX;
    s32 sizeZ;

    if (KeepCourseDataLoadedMaybe != 1) {
        TEXGetGXTexObjFromPalette(lbl_8069117C, &ProjectedOverlayTexObj, 0);
        GXInitTexObjWrapMode(&ProjectedOverlayTexObj, GX_CLAMP, GX_CLAMP);
        sizeX = CourseBounds[CourseId].maxX - CourseBounds[CourseId].minX;
        kx = -SunDirection.x / SunDirection.y;
        sizeZ = CourseBounds[CourseId].maxZ - CourseBounds[CourseId].minZ;
        sx = 1.0f / sizeX;
        WorldToCourseMapTexMtx[0][0] = sx;
        kz = -SunDirection.z / SunDirection.y;
        WorldToCourseMapTexMtx[0][1] = kx * sx;
        WorldToCourseMapTexMtx[0][2] = 0.0f;
        sz = 1.0f / sizeZ;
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
        lbl_80691128 = CopyARAMToSRAM(lbl_803462B4[1].aramAddr, lbl_803462B4[1].length);
        UnpackTexPalette(lbl_80691128);
        lbl_8069112C = CopyARAMToSRAM(lbl_803462B4[2].aramAddr, lbl_803462B4[2].length);
        UnpackTexPalette(lbl_8069112C);
        if (WaterReflectionTexBuffer == NULL) {
            WaterReflectionTexBuffer =
                OSAllocFromHeap(__OSCurrHeap, pRenderMode->fbWidth / 2 * (pRenderMode->efbHeight / 2) * 2);
        }
        if (lbl_8069110C[0] == NULL) {
            lbl_8069110C[0] = OSAllocFromHeap(__OSCurrHeap, 128 * 128 * 2);
        }
        if (lbl_8069110C[1] == NULL) {
            lbl_8069110C[1] = OSAllocFromHeap(__OSCurrHeap, 128 * 128 * 2);
        }
        if (lbl_80691114[0] == NULL) {
            lbl_80691114[0] = OSAllocFromHeap(__OSCurrHeap, 0x10000);
        }
        if (lbl_80691114[1] == NULL) {
            lbl_80691114[1] = OSAllocFromHeap(__OSCurrHeap, 0x10000);
        }
        TEXGetGXTexObjFromPalette(lbl_80691180, &lbl_8039E034, 0);
        GXInitTexObjWrapMode(&lbl_8039E034, GX_CLAMP, GX_CLAMP);
        TEXGetGXTexObjFromPalette(lbl_80691128, &EnvMapTexObj, 10);
        GXInitTexObjWrapMode(&EnvMapTexObj, GX_MIRROR, GX_MIRROR);
        GXInitTexObj(&ScreenCopyTexObj, XfbB, pRenderMode->fbWidth, pRenderMode->efbHeight, GX_TF_RGB565, GX_CLAMP,
                     GX_CLAMP, GX_FALSE);
        GXInitTexObjLOD(&ScreenCopyTexObj, GX_LINEAR, GX_LINEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
        GXInitTexObj(&WaterReflectionTexObj, WaterReflectionTexBuffer, pRenderMode->fbWidth / 2,
                     pRenderMode->efbHeight / 2, GX_TF_RGB565, GX_CLAMP, GX_CLAMP, GX_FALSE);
        GXInitTexObjLOD(&WaterReflectionTexObj, GX_LINEAR, GX_LINEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE,
                        GX_ANISO_1);
        GXInitTexObj(&lbl_8039E0B4[0], lbl_8069110C[0], 128, 128, GX_TF_IA8, GX_REPEAT, GX_REPEAT, GX_FALSE);
        GXInitTexObjLOD(&lbl_8039E0B4[0], GX_LINEAR, GX_LINEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
        GXInitTexObj(&lbl_8039E0B4[1], lbl_8069110C[1], 128, 128, GX_TF_IA8, GX_REPEAT, GX_REPEAT, GX_FALSE);
        GXInitTexObjLOD(&lbl_8039E0B4[1], GX_LINEAR, GX_LINEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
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

// TODO: the .bss pool is laid out, but the code still differs (the .data pool starts at CourseBounds in the
// original, see todo.md); the frame is 0x10 smaller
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

// TODO: the original zero-extends stage into r31 at the start and keeps each stage in r30.
// int s = stage; u8 cur; with cur = s; and cur = s + 1; gives the instructions but swaps r30/r31 (no declaration order helps);
// cur = ++s; for the second stage leaves only addi r0 + clrlwi r30, r0 for addi r30 + clrlwi r30, r30, but these locals look invented
void AddWaterClipTevStages(u8 stage, u8 texCoord, u8 texMap) {
    GXTexCoordID coord0 = TexCoordIds[texCoord];
    GXTexMapID map0 = TexMapIds[texMap];
    GXTexCoordID coord1 = TexCoordIds[texCoord + 1];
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

// TODO: the original loads the first TexCoordIds[texCoord] into r0, then moves it to r3; tried a local (enum, int, u32, s32: 46 wrong) and casts on the first argument, rewrite_search finds nothing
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
// against its normal (more with distance, up to 5000), with a wobble from lbl_80254808 that moves by one row
// per frame, then projected with the camera; coordinates past the viewport are pulled halfway back.
// Also computes the tangents for bump mapping.
// TODO: the setup before the loops is scheduled differently and its registers differ (100 wrong lines, 58 with
// registers masked); the loops match. PAD_STACK stands for 0x20 bytes at the bottom of the frame that no
// helper tried (sinf/cosf wrappers, other shapes of ComputeWaveTangents) explains.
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
    f32 k;
    f32 x;
    f32 y;
    f32 z;
    f32 vx;
    f32 vy;
    f32 vz;
    f32 w;
    PAD_STACK(0x20);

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
                          lbl_80691BD0);
        distortX = 4.0f * (WavePatchViewMtx[2][0] * distortion);
        distortZ = 4.0f * (WavePatchViewMtx[2][2] * distortion);
        halfW = 0.5f * CurWindowViewports[PlayerWindowToRender].width / pRenderMode->fbWidth;
        centerX = halfW + CurWindowViewports[PlayerWindowToRender].left / pRenderMode->fbWidth;
        halfH = 0.5f * CurWindowViewports[PlayerWindowToRender].height / pRenderMode->efbHeight;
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
        p00 = WavePatchProjMtx[0][0];
        p02 = WavePatchProjMtx[0][2];
        p11 = WavePatchProjMtx[1][1];
        p12 = WavePatchProjMtx[1][2];
        nearTop = nearH + Cameras[PlayerWindowToRender].tiltMaybe;
        scaleY = (1.0f / -(2.0f * nearH)) * (CurWindowViewports[PlayerWindowToRender].height / pRenderMode->efbHeight);
        offsetY = -nearTop * scaleY + top / pRenderMode->efbHeight;
        nearW = nearH *
                (CurWindowViewports[PlayerWindowToRender].width / CurWindowViewports[PlayerWindowToRender].height);
        nearLeft = Cameras[PlayerWindowToRender].field9_0x60 - nearW;
        scaleX = (1.0f / (2.0f * nearW)) * (CurWindowViewports[PlayerWindowToRender].width / pRenderMode->fbWidth);
        offsetX = -nearLeft * scaleX + CurWindowViewports[PlayerWindowToRender].left / pRenderMode->fbWidth;
        fovScale = (NumHumanPlayers > 1 ? 0.0f : 1.0f) * Cameras[PlayerWindowToRender].currentFov / 80.0f;
        n = patch->gridDim;
        for (i = 0; i < n; i++) {
            wobble = lbl_80254808[(GameStateFrameCounter + i) & 15];
            for (j = 0; j < n; j++) {
                v = &patch->vertsCur[i * n + j];
                if (v->y < -5000.0f) {
                    continue;
                }
                nbt = &patch->nbtCur[(i * n + j) * 3];
                uv = &patch->tex0Cur[(i * n + j) * 2];
                depth = -((v->x - camX) * WavePatchViewMtx[2][0] + (v->y - camY) * WavePatchViewMtx[2][1] +
                          (v->z - camZ) * WavePatchViewMtx[2][2]);
                if (depth < 0.0f) {
                    continue;
                }
                if (WaterBumpMappingEnabled && (nbt[0].x != 0.0f || nbt[0].y != 0.0f || nbt[0].z != 0.0f)) {
                    ComputeWaveTangents(nbt);
                }
                k = depth * (1.0f / 20000);
                if (k > 0.25f) {
                    k = 0.25f;
                }
                x = v->x - k * fovScale * (3500.0f * (nbt[0].x + distortX * wobble));
                y = v->y;
                z = v->z - k * fovScale * (3500.0f * (nbt[0].z + distortZ * wobble));
                vx = WavePatchViewMtx[0][0] * x + WavePatchViewMtx[0][1] * y + WavePatchViewMtx[0][2] * z +
                     WavePatchViewMtx[0][3];
                vy = WavePatchViewMtx[1][0] * x + WavePatchViewMtx[1][1] * y + WavePatchViewMtx[1][2] * z +
                     WavePatchViewMtx[1][3];
                vz = WavePatchViewMtx[2][0] * x + WavePatchViewMtx[2][1] * y + WavePatchViewMtx[2][2] * z +
                     WavePatchViewMtx[2][3];
                if (vz < -nearZ) {
                    w = -vz;
                    uv[0] = centerX + (p00 * vx + p02 * vz) / w * halfW;
                    uv[1] = centerY + -((p11 * vy + p12 * vz) / w) * halfH;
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
// TODO: the original saves f14 to f31 in a 0x140 frame (ours: f14 to f22, 0xF8) and its float registers differ;
// the control flow and the operations match.
void WavePatch_ComputeWaterReflectionTexCoords(WavePatch* patch) {
    f32 camX;
    f32 camY;
    f32 camZ;
    f32 nearZ;
    f32 halfFov;
    f32 halfH;
    f32 halfW;
    f32 negNearZ;
    f32 top;
    f32 left;
    f32 scaleX;
    f32 scaleY;
    f32 p00;
    f32 p02;
    f32 p11;
    f32 p12;
    s32 n;
    s32 i;
    s32 j;
    Vec* v;
    Vec* normal;
    f32* uv;
    f32 x;
    f32 y;
    f32 z;
    f32 depth;
    f32 k;
    f32 nx;
    f32 nz;
    f32 ny;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 dot;
    f32 rx;
    f32 ry;
    f32 rz;
    f32 vx;
    f32 vy;
    f32 vz;
    f32 w;

    if (WaterReflectionEnabled) {
        camX = Cameras[PlayerWindowToRender].camPos.x;
        camY = Cameras[PlayerWindowToRender].camPos.y;
        camZ = Cameras[PlayerWindowToRender].camPos.z;
        nearZ = Cameras[PlayerWindowToRender].nearZ;
        halfFov = 3.14159f * (0.5f * Cameras[PlayerWindowToRender].currentFov) / 180.0f;
        halfH = nearZ * (sinf(halfFov) / cosf(halfFov));
        halfW = halfH * ((f32)pRenderMode->fbWidth / (f32)pRenderMode->xfbHeight);
        negNearZ = -nearZ;
        top = halfH + Cameras[PlayerWindowToRender].tiltMaybe;
        left = Cameras[PlayerWindowToRender].field9_0x60 - halfW;
        scaleY = (1.0f / -(2.0f * halfH)) * (480.0f / pRenderMode->efbHeight);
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
                x = v->x;
                y = v->y;
                z = v->z;
                normal = &patch->nbtCur[(i * n + j) * 3];
                uv = &patch->tex1Cur[(i * n + j) * 2];
                depth = -((x - camX) * WavePatchViewMtx[2][0] + (y - camY) * WavePatchViewMtx[2][1] +
                          (z - camZ) * WavePatchViewMtx[2][2]);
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
                dx = camX - x;
                dz = camZ - z;
                ny = normal->y;
                dy = camY - (CurrentWaterLevel + k * (CurrentWaterLevel - y));
                dot = 2.0f * (dx * nx + dy * ny + dz * nz);
                rx = nx * dot - dx;
                ry = -(ny * dot - dy);
                rz = nz * dot - dz;
                vz = WavePatchViewMtx[2][0] * rx + WavePatchViewMtx[2][1] * ry + WavePatchViewMtx[2][2] * rz;
                vx = -(WavePatchViewMtx[0][0] * rx + WavePatchViewMtx[0][1] * ry + WavePatchViewMtx[0][2] * rz);
                vy = WavePatchViewMtx[1][0] * rx + WavePatchViewMtx[1][1] * ry + WavePatchViewMtx[1][2] * rz;
                if (vz < negNearZ) {
                    w = 1.0f / -vz;
                    uv[0] = 0.5f * (1.0f + (p00 * vx + p02 * vz) * w);
                    uv[1] = 0.5f * (1.0f - (p11 * vy + p12 * vz) * w);
                } else {
                    uv[0] = scaleX * (vx - left);
                    uv[1] = scaleY * (vy - top);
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
    GXSetProjection(lbl_803462F4, GX_ORTHOGRAPHIC);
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
// TODO: every instruction matches apart from:
// - the .data pool offsets: the original's pool starts at CourseBounds, 0xF0 bytes after ours, because
//   JetSkiShadowIndTexMtxPerCourse is probably in another TU (see todo.md).
// - the registers: the original keeps the .bss pool in r30 and the 0x4330 of the int-to-float conversions in
//   r28, ours the other way round (both are compiler temps, so the pool layout may decide it); and
//   `addi r5, r25, 0` where ours has `mr r5, r25` for nextIdx.
//   Declaring useAltOverlay after stage lowered the count from 53 to 43; rewrite_search found nothing else.
// - the frame: _pad1, _pad2 and PAD_STACK stand for 0x2C bytes that the original has and we can't explain.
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
    s32 nextIdx;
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
    if (lbl_80691108) {
        SetupWaterHeightmapDraw();
        return;
    }

    // The bump map is blended between two frames of an animated texture
    if (WaterBumpMappingEnabled) {
        UpdateWaterRadialGradientTexIncremental();
        bumpIdx = lbl_80691130;
        bumpBlend = 128.0 * (lbl_80691130 - bumpIdx);
        TEXGetGXTexObjFromPalette(lbl_80691128, &bumpTexCur, bumpIdx);
        nextIdx = bumpIdx + 1 >= 10 ? bumpIdx : bumpIdx + 1;
        TEXGetGXTexObjFromPalette(lbl_80691128, &bumpTexNext, nextIdx);
        BlendTexObjData(&bumpTexCur, &bumpTexNext, bumpBlend, &lbl_8039E0B4[GameStateFrameCounter & 1]);
        if (PlayerWindowToRender == 0 && TransitionStateMaybe == -1) {
            lbl_80691130 += lbl_806906B0;
            if (lbl_806906B0 > 0.0) {
                if (lbl_80691130 >= 9.0) {
                    lbl_80691130 = 8.92;
                    lbl_806906B0 = -0.08;
                }
            } else {
                if (lbl_80691130 <= 0.0) {
                    lbl_80691130 = 0.0;
                    lbl_806906B0 = 0.08;
                }
            }
        }
    } else {
        TEXGetGXTexObjFromPalette(lbl_80691128, &flatTex, 11);
        GXInitTexObjWrapMode(&flatTex, GX_CLAMP, GX_CLAMP);
    }
    if (useAltOverlay) {
        TEXGetGXTexObjFromPalette(lbl_80691128, &flatTex, 11);
        GXInitTexObjWrapMode(&flatTex, GX_CLAMP, GX_CLAMP);
    }
    if (CurWeatherParams->particleType == 1 && WeatherParticleSystem->drawFraction > fadeThresholds[0]) {
        TEXGetGXTexObjFromPalette(lbl_8069112C, &rainTex, (u32)GameStateFrameCounter % 12);
        GXInitTexObjWrapMode(&rainTex, GX_REPEAT, GX_REPEAT);
    }
    TEXGetGXTexObjFromPalette(lbl_80691180, &overlayTex, 1);
    GXInitTexObjWrapMode(&overlayTex, GX_REPEAT, GX_REPEAT);

    // The colors of the light that makes the water shine, and the ambient
    ambient.r = LERP(CurWeatherParams->waterAmbientColor[0].r, CurWeatherParams->waterAmbientColor[1].r, lbl_80691BD0);
    ambient.g = LERP(CurWeatherParams->waterAmbientColor[0].g, CurWeatherParams->waterAmbientColor[1].g, lbl_80691BD0);
    ambient.b = LERP(CurWeatherParams->waterAmbientColor[0].b, CurWeatherParams->waterAmbientColor[1].b, lbl_80691BD0);
    ambient.a = LERP(CurWeatherParams->waterAmbientColor[0].a, CurWeatherParams->waterAmbientColor[1].a, lbl_80691BD0);
    light.r = LERP(CurWeatherParams->waterLightColor[0].r, CurWeatherParams->waterLightColor[1].r, lbl_80691BD0);
    light.g = LERP(CurWeatherParams->waterLightColor[0].g, CurWeatherParams->waterLightColor[1].g, lbl_80691BD0);
    light.b = LERP(CurWeatherParams->waterLightColor[0].b, CurWeatherParams->waterLightColor[1].b, lbl_80691BD0);
    light.a = LERP(CurWeatherParams->waterLightColor[0].a, CurWeatherParams->waterLightColor[1].a, lbl_80691BD0);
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
                        dist * LERP(CurWeatherParams->waterLightDistAttn[0], CurWeatherParams->waterLightDistAttn[1], lbl_80691BD0) / 50.0f,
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
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    if (WaterReflectionEnabled) {
        texCoord = 2;
        GXSetTexCoordGen2(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_TEX1, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    }
    if (WaterBumpMappingEnabled) {
        gradCoord = texCoord;
        GXSetTexCoordGen2(texCoord++, GX_TG_MTX2x4, GX_TG_POS, GX_TEXMTX0, GX_FALSE, GX_PTIDENTITY);
        GXSetTexCoordGen2(texCoord++, GX_TG_MTX2x4, GX_TG_BINRM, GX_TEXMTX1, GX_FALSE, GX_PTIDENTITY);
        GXSetTexCoordGen2(texCoord++, GX_TG_MTX2x4, GX_TG_TANGENT, GX_TEXMTX1, GX_FALSE, GX_PTIDENTITY);
        GXSetTexCoordGen2(texCoord++, GX_TG_MTX2x4, GX_TG_NRM, GX_TEXMTX2, GX_FALSE, GX_PTIDENTITY);
    } else {
        gradCoord = texCoord;
        GXSetTexCoordGen2(texCoord++, GX_TG_MTX2x4, GX_TG_NRM, GX_TEXMTX0, GX_FALSE, GX_PTIDENTITY);
    }
    courseCoord = texCoord;
    GXSetTexCoordGen2(texCoord++, GX_TG_MTX2x4, GX_TG_POS, GX_TEXMTX3, GX_FALSE, GX_PTIDENTITY);
    if (!useAltOverlay) {
        flatCoord = texCoord;
        GXSetTexCoordGen2(texCoord++, GX_TG_MTX2x4, GX_TG_POS, GX_TEXMTX4, GX_FALSE, GX_PTIDENTITY);
    } else {
        flatCoord = texCoord;
        GXSetTexCoordGen2(texCoord++, GX_TG_MTX2x4, GX_TG_NRM, GX_TEXMTX4, GX_FALSE, GX_PTIDENTITY);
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
        MTXScale(m2, 1.0f / LERP(CurWeatherParams->waterBumpTexSizeU[0], CurWeatherParams->waterBumpTexSizeU[1], lbl_80691BD0),
                 -1.0f / LERP(CurWeatherParams->waterBumpTexSizeV[0], CurWeatherParams->waterBumpTexSizeV[1], lbl_80691BD0), 1.0f);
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
        GXLoadTexObj(&lbl_8039E0B4[GameStateFrameCounter & 1], GX_TEXMAP2);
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
// TODO: only float registers: dist and inv get f11 and the hoisted 0.0f and 255.0f get f9 and f10, the original has dist and inv in f9.
// Tried: dist *= or /= in a second statement, (1.0f / 128) first, dist or all floats in the block, float declaration orders, the clamp as an if, 0.0f on the right.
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
    f32 inv;
    f32 t;

    lbl_8069111C = 0;
    lbl_80691124 = 0;
    lbl_80691120 = lbl_80691114[lbl_8069111C ^ 1];
    CurWaterGradient = CurWeatherParams->waterGradient[0];
    GXInitTexObj(&WaterGradientTexObj, lbl_80691114[lbl_8069111C], 128, 128, GX_TF_RGBA8, GX_CLAMP, GX_CLAMP, GX_FALSE);
    GXInitTexObjLOD(&WaterGradientTexObj, GX_LINEAR, GX_LINEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
    dst = lbl_80691114[lbl_8069111C];
    for (i = 0; i < 3; i++) {
        colors[i][0] = CurWaterGradient.stops[i].color.r;
        colors[i][1] = CurWaterGradient.stops[i].color.g;
        colors[i][2] = CurWaterGradient.stops[i].color.b;
    }
    for (by = 0; by < 128; by += 4) {
        for (bx = 0; bx < 128; bx += 4) {
            for (y = by; y < by + 4; y++) {
                for (x = bx; x < bx + 4; x++) {
                    dist = WaterGradientDistTable[ABS(y - 64)][ABS(x - 64)] * (1.0f / 128);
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
                    inv = 1.0f - t;
                    val = t * colors[i][0] + inv * colors[i - 1][0];
                    OSf32tou8(&val, dst + 1);
                    val = t * colors[i][1] + inv * colors[i - 1][1];
                    OSf32tou8(&val, dst + 32);
                    val = t * colors[i][2] + inv * colors[i - 1][2];
                    OSf32tou8(&val, dst + 33);
                    dst += 2;
                }
            }
            dst += 32;
        }
    }
    DCStoreRangeNoSync(lbl_80691114[lbl_8069111C], 128 * 128 * 4);
}

// Fills 4 rows of the hidden buffer of the radial gradient texture per call, like InitWaterRadialGradientTex.
// When the buffer is full it is shown, and CurWaterGradient moves towards the second gradient of the weather
// by the progress of the race.
// TODO: registers: n and x swapped, and the float registers of InitWaterRadialGradientTex (see its TODO, the same tries).
void UpdateWaterRadialGradientTexIncremental(void) {
    f32 val;
    f32 colors[3][3];
    s16 bx;
    s16 y;
    s16 n;
    s16 i;
    s16 x;
    f32 dist;
    f32 inv;
    f32 t;

    for (i = 0; i < 3; i++) {
        colors[i][0] = CurWaterGradient.stops[i].color.r;
        colors[i][1] = CurWaterGradient.stops[i].color.g;
        colors[i][2] = CurWaterGradient.stops[i].color.b;
    }
    for (n = 0; n < 1 && lbl_80691124 < 128; n++) {
        for (bx = 0; bx < 128; bx += 4) {
            for (y = lbl_80691124; y < lbl_80691124 + 4; y++) {
                for (x = bx; x < bx + 4; x++) {
                    dist = WaterGradientDistTable[ABS(y - 64)][ABS(x - 64)] * (1.0f / 128);
                    if (dist >= CurWaterGradient.alphaRadius) {
                        lbl_80691120[0] = 0;
                    } else {
                        val = 127.5f * (CurWaterGradient.alphaScale *
                                        (1.0f - COS((180.0f / 3.14159f) * (3.14159f * (1.0f - dist / CurWaterGradient.alphaRadius)))));
                        val = val > 255.0f ? 255.0f : val;
                        OSf32tou8(&val, lbl_80691120);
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
                    inv = 1.0f - t;
                    val = t * colors[i][0] + inv * colors[i - 1][0];
                    OSf32tou8(&val, lbl_80691120 + 1);
                    val = t * colors[i][1] + inv * colors[i - 1][1];
                    OSf32tou8(&val, lbl_80691120 + 32);
                    val = t * colors[i][2] + inv * colors[i - 1][2];
                    OSf32tou8(&val, lbl_80691120 + 33);
                    lbl_80691120 += 2;
                }
            }
            lbl_80691120 += 32;
        }
        lbl_80691124 += 4;
    }
    if (lbl_80691124 >= 128) {
        GXInitTexObj(&WaterGradientTexObj, lbl_80691114[lbl_8069111C ^ 1], 128, 128, GX_TF_RGBA8, GX_CLAMP, GX_CLAMP, GX_FALSE);
        GXInitTexObjLOD(&WaterGradientTexObj, GX_LINEAR, GX_LINEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
        lbl_80691120 = lbl_80691114[lbl_8069111C];
        lbl_80691124 = 0;
        DCStoreRangeNoSync(lbl_80691114[lbl_8069111C ^ 1], 128 * 128 * 4);
        lbl_8069111C ^= 1;
        CurWaterGradient.alphaScale = LERP(CurWeatherParams->waterGradient[0].alphaScale,
                                           CurWeatherParams->waterGradient[1].alphaScale, lbl_80691BD0);
        CurWaterGradient.alphaRadius = LERP(CurWeatherParams->waterGradient[0].alphaRadius,
                                            CurWeatherParams->waterGradient[1].alphaRadius, lbl_80691BD0);
        for (i = 0; i < 3; i++) {
            CurWaterGradient.stops[i].color.r = LERP(CurWeatherParams->waterGradient[0].stops[i].color.r,
                                                     CurWeatherParams->waterGradient[1].stops[i].color.r, lbl_80691BD0);
            CurWaterGradient.stops[i].color.g = LERP(CurWeatherParams->waterGradient[0].stops[i].color.g,
                                                     CurWeatherParams->waterGradient[1].stops[i].color.g, lbl_80691BD0);
            CurWaterGradient.stops[i].color.b = LERP(CurWeatherParams->waterGradient[0].stops[i].color.b,
                                                     CurWeatherParams->waterGradient[1].stops[i].color.b, lbl_80691BD0);
            CurWaterGradient.stops[i].dist = LERP(CurWeatherParams->waterGradient[0].stops[i].dist,
                                                  CurWeatherParams->waterGradient[1].stops[i].dist, lbl_80691BD0);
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

// Copies the colors of a 17x14 patch from the second texture of lbl_8069117C into the overlay
// texture, after a small ring is broken in Strongwater Keep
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

    if (lbl_8069167C) {
        TEXGetGXTexObjFromPalette(lbl_8069117C, &texObj, 1);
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
        lbl_8069167C = 0;
        DCStoreRangeNoSync(SmthWaveTexObjDataPtr, SmthWaveTexWidth * SmthWaveTexHeight * 4);
    }
}

// Colors the inner vertices of the patch by their height, from waveColorLow to waveColorHigh, with
// random alpha on the high ones
// TODO: not matched (88 wrong lines, 37 with registers masked). The original loads and subtracts the color deltas in the
// order dg, range, dr, da, db like ours, but interleaves the loads differently, and the row setup (r28 = col base, three
// adds) and the stw/fsubs order of the int-to-float conversions differ. rewrite_search only reorders the deltas (88 to 62) with
// no support from the asm.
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
            patch->colorsCur[col + row * patch->gridDim] = (r << 24) + (g << 16) + (b << 8) + alpha;
        }
    }
}
