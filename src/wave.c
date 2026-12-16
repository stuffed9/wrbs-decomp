#include <dolphin.h>
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <charPipeline/texPalette.h>
#include <placeholder.h>
#include <wr/camera.h>
#include <wr/debugprint.h>
#include <wr/jetski.h>
#include <wr/weatherparams.h>
#include <wr/wave.h>
#include <wr/waveDraw.h>
#include <wr/wavepatch.h>
#include <wr/wavezone.h>
#include <wr/quickview.h>
#include <wr/racecontext.h>
#include <wr/wrCamera.h>
#include <wr/wrjetski.h>
#include <wr/wrjetskidraw.h>
#include <wr/wrLoader.h>
#include <wr/wrMain.h>
#include <wr/wrMath.h>
#include <wr/wrRace.h>
#include <wr/wrRaceLogic.h>
#include <wr/wrWater.h>
#include <wr/wrWeather.h>

// The sea: the ocean ripple simulation, the expanding rings of the wakes, the wake grid of the jetskis,
// the wave zones of a course, and the wave patches (the meshes of the sea around each player) that
// sample all of them.

#define REWARD_STATE 10

#define MAX_ZERO(x) (~((x) >> 31) & (x))
#define CLAMP_MAX(x, max) ((max) - MAX_ZERO((max) - (x)))
#define ABS(x) (((x) ^ ((x) >> 31)) + (((x) >> 31) & 1))
#define BRANCHLESS_MAX(a, b) (((b) & (((a) - (b)) >> 31)) | ((a) & ((((a) - (b)) >> 31) ^ -1)))
// A bound that moves out to v when v is past it: the bound's own term first, unlike BRANCHLESS_MAX
#define GROW_MIN(bound, v) (((bound) & ((((v) - (bound)) >> 31) ^ -1)) | ((v) & (((v) - (bound)) >> 31)))
#define GROW_MAX(bound, v) (((bound) & ((((bound) - (v)) >> 31) ^ -1)) | ((v) & (((bound) - (v)) >> 31)))

typedef struct WaveCell {
    s16 height; // 0x0
    s16 velocity; // 0x2
} WaveCell;

// A random point that pushes the ocean ripple sim down for a few frames
typedef struct OceanSplashSource {
    s16 cell; // 0x0
    s16 framesLeft; // 0x2
} OceanSplashSource;

// An expanding ring of waves
typedef struct Wake {
    s32 x; // 0x0
    s32 z; // 0x4
    s32 radiusX; // 0x8
    s32 radiusZ; // 0xC
    s32 radiusXSpeed; // 0x10
    s32 radiusZSpeed; // 0x14
    s32 unk18; // 0x18
    s32 framesLeft; // 0x1C
    s32 totalFrames; // 0x20
    s32 curWaveHeight; // 0x24
    s32 initWaveHeight; // 0x28
    s32 waveLengthX; // 0x2C
    s32 waveLengthZ; // 0x30
} Wake;

typedef struct JetSkiWakeState {
    WaveCell* grid[4]; // 0x0: per player, maybe
    s16 gridSizeLog2; // 0x10
    s16 gridSize; // 0x12
    s16 gridMask; // 0x14
    s16 diffShift; // 0x16
    s16 sumShift; // 0x18
    s16 dampShift; // 0x1A
    s16 intensityScale; // 0x1C
    s16 forwardOffset; // 0x1E: where the wake starts, -160 = behind the jetski's center
    s16 sharedGridMode; // 0x20: set only in Championship (1 human + 7 AI)
    s32 wakeX[4]; // 0x24
    s32 wakeZ[4]; // 0x34
    s32 smoothX[4]; // 0x44
    s32 smoothZ[4]; // 0x54
    Vec prevForward[4]; // 0x64
} JetSkiWakeState;

typedef struct JetSkiWakeBuffer {
    WaveCell cells[0x10000]; // 0x0
    JetSkiWakeState state; // 0x40000
} JetSkiWakeBuffer;

// The vertices of one ring of a wave patch, counted from its edge
typedef struct WavePatchEdgeRing {
    s32 verts[0x180]; // 0x0
    s32 count; // 0x600
} WavePatchEdgeRing;

#define PI 3.14159f // the original has pi to 6 digits here (0x40490FD0)

// A cell of the 64x128 ocean ripple grid, wrapping around
#define OCEAN_CELL(x, z) (((x) & 0x3F) + ((((z) + ((x) & ~0x3F) + 0x400) & 0x7F) << 6))

static void InitWakes(void);
static void InitJetSkiWake(void);
void UpdateJetSkiWake(void);
void UpdateWakes(void);
static void WavePatch_AddWakeHeights(WavePatch* patch);
static void WavePatch_AddOceanHeights(WavePatch* patch);
static void WavePatch_SetJetSkiWakeHeights(WavePatch* patch);
static void WavePatch_ApplyWaveZones(WavePatch* patch);
static void WavePatch_FadeEdgeRingsMaybe(WavePatch* patch);
static void WavePatch_ComputeNormals(WavePatch* patch);
static void BuildWavePatchGrid();
static void DrawWavePatchGridStrips(s32 index);
static void wavePatchCreateDL(s32 dim);
static f64 sqrt_800118d0(f64 x);

extern Camera* CurWavePatchCamera;

extern s32 FrameCounterMaybe;

// The textures of the ocean ripple amplitude, per course
char* waveAmpPaths[22] = {
    NULL, NULL, NULL, "waveAmp/course03.tpl", "waveAmp/course04.tpl", NULL, NULL, "waveAmp/course07.tpl",
    NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL,
};
extern s32 LastWaveZoneIndex;
extern s32 WavePatternMasks[]; // TODO: defined in the .rodata of this file
extern GXTexObj JetSkiShadowTexObj[];
extern f32 __float_nan[];
extern f32 __float_huge[];

extern s16 NumWakes;
extern s32 NumWavePatches;
extern u8* WaterPatchDisplayListSize; // TODO: this is the display list, and the next one is its size
extern u32 WaterPatchDisplayList;
extern s32* WaveZoneCellPhaseOffsetsBuf;
extern s32* WaveZoneCellAmplitudesBuf;
extern WaveCell* WaveZoneCellsBuf;
extern s32 WaveGridFracZ; // fraction of the cell in WaveZone_SampleStaticGrid, along Z
extern s32 WaveGridFracX; // along X
extern s32 WaveGridCellIdx; // cell index
// The scale of the wave patch vertices, from the center (near) to the edge (far)
extern f32 WavePatchScaleFar;
extern f32 WavePatchFarDistSq;
extern f32 WavePatchNearDist;
extern f32 WavePatchNearDistSq;

// The parameters and state of the ocean ripple sim
// TODO: the name is fabricated; these fields are in the .bss, so they can't be separate scalars
typedef struct OceanRippleSim {
    WaveCell grid[0x2000]; // 0x0, 64x128
    s32 amplitude; // 0x8000
    s32 cellSizeLog2; // 0x8004
    s32 cellSize; // 0x8008
    s32 cellMask; // 0x800C
    TEXPalettePtr waveAmpTexPalette; // 0x8010
    u8* waveAmpTexData; // 0x8014
    OceanSplashSource splashSources[0x200]; // 0x8018
    s32 rngState; // 0x8818
    s32 numSplashSources; // 0x881C
    u8 crestTint[4]; // 0x8820
    s32 unk8824; // 0x8824: the squared inner radius of the crest tint, maybe
    s32 unk8828; // 0x8828: the squared outer radius minus unk8824, maybe
} OceanRippleSim;

// The definition of a wave zone in a course
typedef struct WaveRegionConfig {
    s16 originX; // 0x0
    s16 originZ; // 0x2
    s16 angle1; // 0x4: -1 ends the list
    s16 angle2; // 0x6
    s16 gridWidth; // 0x8
    s16 gridHeight; // 0xA
    s16 targetHeight; // 0xC
    s16 periodParam; // 0xE
    s16 gridStepParam; // 0x10
    s16 sizeParam1; // 0x12
    s16 sizeParam2; // 0x14
    s16 flags; // 0x16
} WaveRegionConfig;

// The waves of one course and weather
typedef struct WaveGenConfig {
    WaveRegionConfig regions[12]; // 0x0
    s16 oceanWaveAmplitude; // 0x120
    s16 oceanSplashSourcesDiv4; // 0x122
    s16 oceanCellSizeLog2Minus6; // 0x124
    s16 unk126; // 0x126
    s16 waterLevelLap0; // 0x128
    s16 waterLevelLap1; // 0x12A
    s16 waterLevelLap2; // 0x12C
    u8 unk12E[0xA]; // 0x12E
} WaveGenConfig;

// The color that the crests of the ocean ripples get, per course and weather
typedef struct OceanCrestTintConfig {
    s16 tintR; // 0x0
    s16 tintG; // 0x2
    s16 tintB; // 0x4
    s16 tintA; // 0x6: no tint if 0
    s16 minOceanAmplitude; // 0x8: no tint if 0, or if the ocean amplitude is smaller
    s16 innerRadiusMaybe; // 0xA
    s16 outerRadiusHalfMaybe; // 0xC
} OceanCrestTintConfig;

// TODO: these tables are in the .rodata of this file
extern WaveGenConfig WaveGenConfigTable[10][30];
extern WaveGenConfig RewardWaveGenConfig;
extern WaveGenConfig EmptyWaveGenConfig;
extern OceanCrestTintConfig OceanCrestTintConfigTable[10][21];
s32 GetWaveHeightAt_SingleZone(s32 x, s32 z);
s32 GetWaveHeightAt_OverlappingZones(s32 x, s32 z);

// The .bss of this file, in order. Every function addresses it from the first object.
// Statics come first, in declaration order, then the globals in order of first use in the file.
static u8 lbl_803463C8[6][0x20];               // 0x0
static OceanRippleSim OceanSim;                // 0xC0
static s16 WakeRadialDistTable[64 * 64];      // 0x88EC
static Wake Wakes[4];                          // 0xA8EC
JetSkiWakeBuffer JetSkiWakeArray;              // 0xA9BC
WaveZone WaveZones[12];                        // 0x4AA50
WavePatch WavePatchArray[4];                   // 0x4B0E0
WavePatchRowSpan WavePatchRowSpans[48];        // 0x4B290
WavePatchEdgeRing WavePatchEdgeRings[5];             // 0x4B410
f32 NormalInvLengthTable[64 * 64];                     // 0x4D224
WavePatchFunc WavePatchRefractionTexCoordsFunPtr[2]; // 0x51224
u8 lbl_803975F4[0x10];                         // 0x5122C
void* lbl_80397604[6];                         // 0x5123C
DVDFileInfo WaveTplFileInfos[8];               // 0x51254, of the async loads
void* WaveTplBuffers[8];                       // 0x51434
char WaveTplPaths[8][0x40];                    // 0x51454

// TODO: fabricated. It puts the globals in their order of first use. Every function is written now, but without it
// 3 functions stop matching, so some global is still used first in the wrong place.
static void PoolOrderPlaceholder(void) {
    JetSkiWakeArray.state.gridSize = 0;
    WaveZones[0].flags = 0;
    WavePatchArray[0].gridDim = 0;
    WavePatchRowSpans[0].start = 0;
    WavePatchEdgeRings[0].count = 0;
    *(s32*)NormalInvLengthTable = 0; // not a float store, which would put 0.0f first in .sdata2
    WavePatchRefractionTexCoordsFunPtr[0] = NULL;
    lbl_803975F4[0] = 0;
    lbl_80397604[0] = NULL;
    WaveTplFileInfos[0].length = 0;
    WaveTplBuffers[0] = NULL;
    WaveTplPaths[0][0] = 0;
}

void InitOceanWaves(void) {
    s32 x;
    s32 z;
    u8 rng;
    f32 amp;
    WaveCell* cell;
    PAD_STACK(16);

    rng = 0xFF;
    for (z = 0; z < 128; z++) {
        for (x = 0; x < 64; x++) {
            cell = &OceanSim.grid[OCEAN_CELL(x, z)];
            amp = 0.5f * ((f32)OceanSim.amplitude * rng / 255.0f);
            rng = rng * 1103515245 + 12345;
            cell->height = 64.0f * (amp * sinf(PI * (0.1f * x)) * sinf(PI * (0.05f * z)));
            cell->velocity = 0;
        }
    }
    if (OceanSim.waveAmpTexPalette == NULL) {
        if (waveAmpPaths[CourseId] != NULL) {
            GXTexObj texObj;

            WaveLoadTPL(&OceanSim.waveAmpTexPalette, waveAmpPaths[CourseId]);
            TEXGetGXTexObjFromPalette(OceanSim.waveAmpTexPalette, &texObj, 0);
            OceanSim.waveAmpTexData = (u8*)((u32)GXGetTexObjData(&texObj) | 0x80000000);
            WaveLinearizeTexData(&texObj);
        }
    }
    InitWakes();
    InitJetSkiWake();
    FrameCounterMaybe = 0;
}

// Exchanges velocity between two neighboring cells of a ripple grid
#define COUPLE_WAVE_CELLS(a, b, diffShift, sumShift)          \
    {                                                         \
        s32 diff = ((b)->height - (a)->height) >> (diffShift); \
        s32 sum = ((b)->height + (a)->height) >> (sumShift);   \
        (a)->velocity += diff - sum;                          \
        (b)->velocity -= diff + sum;                          \
    }

void UpdateOceanRippleSim(void) {
    s32 i;
    s32 x;
    s32 z;
    WaveCell* cell;
    WaveCell* prev;
    WaveCell* cur;
    WaveCell* left;
    WaveCell* right;

    for (x = 0; x < OceanSim.numSplashSources; x++) {
        if (OceanSim.splashSources[x].framesLeft <= 0) {
            OceanSim.rngState = OceanSim.rngState * 1103515245 + 12345;
            OceanSim.splashSources[x].cell = OceanSim.rngState & 0x1FFF;
            OceanSim.rngState = OceanSim.rngState * 1103515245 + 12345;
            OceanSim.splashSources[x].framesLeft = (OceanSim.rngState & 7) + 8;
        }
        cell = &OceanSim.grid[OceanSim.splashSources[x].cell];
        cell->height += OceanSim.amplitude * 2;
        cell->velocity = 0;
        OceanSim.splashSources[x].framesLeft--;
        if (cell->height > (OceanSim.amplitude * 3) << 4) {
            OceanSim.splashSources[x].framesLeft = 0;
        }
    }
    for (i = 0; i < 64; i++) {
        prev = &OceanSim.grid[i];
        cur = prev + 64;
        for (z = 1; z < 128; z++) {
            COUPLE_WAVE_CELLS(prev, cur, 5, 9);
            prev = cur;
            cur += 64;
        }
        cur = &OceanSim.grid[i];
        COUPLE_WAVE_CELLS(prev, cur, 5, 9);
    }
    for (i = 0; i < 128; i++) {
        left = &OceanSim.grid[i << 6];
        right = left + 1;
        for (x = 1; x < 64; x++) {
            COUPLE_WAVE_CELLS(left, right, 5, 9);
            left = right;
            right++;
        }
        right = &OceanSim.grid[((i + 64) & 0x7F) << 6];
        COUPLE_WAVE_CELLS(left, right, 5, 9);
    }
    for (cell = &OceanSim.grid[0x2000 - 1]; cell >= OceanSim.grid; cell--) {
        cell->height += (cell->velocity * 0x2AA) >> 10;
        cell->velocity -= cell->velocity >> 8;
    }
    UpdateWakes();
    UpdateJetSkiWake();
    FrameCounterMaybe++;
}

// fabricated: its result temp gives the 4 bytes (8 with alignment) that the frames of its three callers need;
// x and z are texel coordinates
// TODO: `*(p + z * w + x)` reads like a fakematch; it fixes the index add's order (1 line in each caller) where
// `p[z * w + x]` doesn't. Look for a natural spelling that gives the same order.
static inline s32 WaveAmpAt(s32 x, s32 z) {
    return *(OceanSim.waveAmpTexData + z * CourseMapWidth + x) & 0xF;
}

static void WavePatch_AddOceanHeights(WavePatch* patch) {
    s32 n = patch->gridDim * patch->gridDim;
    s32 i;
    s32 x;
    s32 z;
    s32 fracX;
    s32 cellX;
    s32 cellZ;
    s32 fracZ;
    s32 h;
    s32 crest;
    s32 r;
    s32 g;
    s32 b;
    s32 a;

    for (i = 0; i < n; i++) {
        patch->colorsCur[i] = 0xFFFFFF00;
    }
    WavePatch_SetJetSkiWakeHeights(patch);
    for (i = 0; i < n; i++) {
        if (patch->vertsCur[i].y < -5000.0f) {
            continue;
        }
        x = patch->vertsCur[i].x;
        z = patch->vertsCur[i].z;
        cellX = x >> OceanSim.cellSizeLog2;
        cellZ = z >> OceanSim.cellSizeLog2;
        fracX = x & OceanSim.cellMask;
        fracZ = z & OceanSim.cellMask;
        h = (OceanSim.cellSize - fracZ) * ((OceanSim.cellSize - fracX) * OceanSim.grid[OCEAN_CELL(cellX, cellZ)].height);
        h += (OceanSim.cellSize - fracZ) * (fracX * OceanSim.grid[OCEAN_CELL(cellX + 1, cellZ)].height);
        h += fracZ * ((OceanSim.cellSize - fracX) * OceanSim.grid[OCEAN_CELL(cellX, cellZ + 1)].height);
        h += fracZ * (fracX * OceanSim.grid[OCEAN_CELL(cellX + 1, cellZ + 1)].height);
        if (OceanSim.waveAmpTexData != NULL) {
            x = (CourseMapTexelsPerUnitX * (x + CourseMapOffsetX)) >> 12;
            z = (CourseMapTexelsPerUnitZ * (z + CourseMapOffsetZ)) >> 12;
            x = MAX_ZERO(x);
            x = CLAMP_MAX(x, CourseMapWidth - 1);
            z = MAX_ZERO(z);
            z = CLAMP_MAX(z, CourseMapHeight - 1);
            h = h * WaveAmpAt(x, z) >> 4;
        }
        h /= (OceanSim.cellSize * OceanSim.cellSize) << 6;
        if (OceanSim.crestTint[3] != 0 && h > 0) {
            r = patch->colorsCur[i] >> 24;
            g = (patch->colorsCur[i] >> 16) & 0xFF;
            b = (patch->colorsCur[i] >> 8) & 0xFF;
            a = patch->colorsCur[i] & 0xFF;
            crest = h * 255 / (OceanSim.amplitude * 3 >> 2);
            crest = CLAMP_MAX(crest, 255);
            r += OceanSim.crestTint[0] * crest >> 8;
            g += OceanSim.crestTint[1] * crest >> 8;
            b += OceanSim.crestTint[2] * crest >> 8;
            a += OceanSim.crestTint[3] * crest >> 8;
            r = CLAMP_MAX(r, 255);
            g = CLAMP_MAX(g, 255);
            b = CLAMP_MAX(b, 255);
            a = CLAMP_MAX(a, 255);
            patch->colorsCur[i] = (r << 24) | (g << 16) | (b << 8) | a;
        }
        patch->vertsCur[i].y += CurrentWaterLevel + h;
    }
    WavePatch_AddWakeHeights(patch);
}

static void InitWakes(void) {
    s32 x;
    s32 z;
    f32 fx;
    f32 fz;
    f32 dist;

    for (z = 0; z < 64; z++) {
        for (x = 0; x < 64; x++) {
            fx = x / 63.0f;
            fz = z / 63.0f;
            dist = sqrtf(fx * fx + fz * fz);
            if (dist > 1.0f) {
                dist = -1.0f;
            }
            WakeRadialDistTable[z * 64 + x] = 0.5f + 1024.0f * dist;
        }
    }
    memset(Wakes, 0, sizeof(Wakes));
    NumWakes = 0;
}

void UpdateWakes(void) {
    s32 i;

    for (i = 0; i < 4; i++) {
        if (Wakes[i].framesLeft > 0) {
            Wakes[i].radiusX += Wakes[i].radiusXSpeed;
            Wakes[i].radiusZ += Wakes[i].radiusZSpeed;
            Wakes[i].framesLeft--;
            if (Wakes[i].framesLeft < Wakes[i].totalFrames / 3) {
                Wakes[i].curWaveHeight = Wakes[i].initWaveHeight * Wakes[i].framesLeft / (Wakes[i].totalFrames / 3);
            }
            if (Wakes[i].framesLeft < 1) {
                NumWakes--;
            }
        }
    }
}

void CreateWake(s32 x, s32 z, s32 radius, s32 radiusSpeed, s32 frames, s32 waveHeight, s32 waveLength) {
    s32 i;

    if (NextGameState == REWARD_STATE) {
        return;
    }
    for (i = 0; i < 4; i++) {
        if (Wakes[i].framesLeft <= 0) {
            Wakes[i].x = x;
            Wakes[i].z = z;
            Wakes[i].radiusX = radius;
            Wakes[i].radiusZ = radius;
            Wakes[i].radiusXSpeed = radiusSpeed;
            Wakes[i].radiusZSpeed = radiusSpeed;
            Wakes[i].totalFrames = frames;
            Wakes[i].framesLeft = frames;
            Wakes[i].initWaveHeight = waveHeight;
            Wakes[i].curWaveHeight = waveHeight;
            Wakes[i].waveLengthZ = waveLength;
            Wakes[i].waveLengthX = waveLength;
            NumWakes++;
            return;
        }
    }
}

s32 GetWakeHeightAt(s32 x, s32 z) {
    Wake* w;
    s32 relX;
    s32 relZ;
    s32 fracX;
    s32 i;
    s32 left;
    s32 height;
    s32 dx;
    s32 dz;
    s32 cellX;
    s32 cellZ;
    s32 fracZ;
    s32 d11;
    s32 dist;
    s32 phase;
    s32 amp;

    if (NumWakes == 0) {
        return 0;
    }
    for (i = height = 0, left = NumWakes; i < 4 && left != 0; i++) {
        w = &Wakes[i];
        if (w->framesLeft > 0) {
            relX = x - w->x;
            relZ = z - w->z;
            dx = ABS(relX) << 6;
            dz = ABS(relZ) << 6;
            cellX = dx / w->radiusX;
            cellZ = dz / w->radiusZ;
            if (cellX < 63 && cellZ < 63) {
                fracX = ((dx % w->radiusX) << 6) / w->radiusX;
                fracZ = ((dz % w->radiusZ) << 6) / w->radiusZ;
                d11 = WakeRadialDistTable[((cellZ + 1) << 6) + cellX + 1];
                if (d11 >= 0) {
                    dist = fracZ * (d11 * fracX);
                    dist += fracZ * ((64 - fracX) * WakeRadialDistTable[((cellZ + 1) << 6) + cellX]);
                    dist += (64 - fracZ) * (fracX * WakeRadialDistTable[(cellZ << 6) + cellX + 1]);
                    dist += (64 - fracZ) * ((64 - fracX) * WakeRadialDistTable[(cellZ << 6) + cellX]);
                    dist /= 4096;
                    phase = ((0x400 - dist) * w->radiusX / w->waveLengthX) * 4;
                    if (phase <= 0x3000) {
                        amp = phase > 0x2000 ? w->curWaveHeight * (0x3000 - phase) / 4096 : w->curWaveHeight;
                        left--;
                        height += amp * SinTable[phase & 0xFFF];
                    }
                }
            }
        }
    }
    return height;
}

static void WavePatch_AddWakeHeights(WavePatch* patch) {
    s32 i;
    s32 n = patch->gridDim * patch->gridDim;

    if (NumWakes == 0) {
        return;
    }
    for (i = 0; i < n; i++) {
        if (!(patch->vertsCur[i].y < -5000.0f)) {
            patch->vertsCur[i].y += GetWakeHeightAt(patch->vertsCur[i].x, patch->vertsCur[i].z);
        }
    }
}

static void InitJetSkiWake(void) {
    memset(&JetSkiWakeArray, 0, sizeof(JetSkiWakeArray));
    JetSkiWakeArray.state.intensityScale = 24;
    JetSkiWakeArray.state.forwardOffset = -160;
    JetSkiWakeArray.state.sharedGridMode = GameKind_80690fe6 == 0;
    JetSkiWakeArray.state.diffShift = 5;
    JetSkiWakeArray.state.sumShift = 9;
    JetSkiWakeArray.state.dampShift = JetSkiWakeArray.state.sharedGridMode ? 5 : (NumCharactersInRace == 1 ? 5 : 4);
    JetSkiWakeArray.state.gridSizeLog2 = 8 - (NumHumanPlayers > 1);
    JetSkiWakeArray.state.gridSize = 1 << JetSkiWakeArray.state.gridSizeLog2;
    JetSkiWakeArray.state.gridMask = JetSkiWakeArray.state.gridSize - 1;
    JetSkiWakeArray.state.grid[0] = JetSkiWakeArray.cells;
    JetSkiWakeArray.state.grid[1] = JetSkiWakeArray.state.grid[0] + 0x4000;
    JetSkiWakeArray.state.grid[2] = JetSkiWakeArray.state.grid[1] + 0x4000;
    JetSkiWakeArray.state.grid[3] = JetSkiWakeArray.state.grid[2] + 0x4000;
}

// A cell of the 256x256 jetski wake grid of single player, wrapping around
#define WAKE_CELL(x, z) ((((z) & 0xFF) << 8) + ((x) & 0xFF))

// TODO: registers only (32 lines, 23 with symbol names masked, 0 with registers masked too). Left: cellZ (r28 in
// the original), grid (r30) and case 0's and case 3's CSE temps. The original's gridSizeLog2 loads in cases 0 and 3
// take r24, which cellZ holds in ours: mwcc_explain's graph edits get the temps with cellZ not live beside those
// loads, but cellZ and grid stay wrong; no declaration order, renumbering in the bands (--bands) or link set does it.
// Tried for it: statement orders in cases 0 and 3, the switch on one expression, fracX/fracZ or a corner local,
// cellX/cellZ written out in the cases, an inline cell index helper, block locals in the intensity block, amount as
// an expression or intensity scaled in place (all worse, the ledger has them).
// The graph must differ, not the numbering: the case temps leave the simplifier in its first scan (degree 24), so
// they are coloured after cellZ (degree 41, second scan) whatever the numbering, and the original colours them
// first. mwcc_explain's --degree-search gives every register when cellZ, amount and grid leave in the first scan
// (fewer neighbours: 13, 47 and 62 fewer) with amount numbered above grid; moves of the three alone (to any band)
// don't, and --bands says a value has another kind (a named local where the original has an expression, or the
// reverse). Tried for it on 2026-12-17 (all worse, in the ledger): amount moved after x/z, cellX/cellZ, before or
// after the switch; inline helpers for the cells and deposits (frame grows); all 24 case orders and all 1296
// statement orders of the four cases; the 700 orders of the block before the switch; row or column locals for the
// cells' shared terms; mask/shift locals; a JetSkiWakeState pointer; a JetSki pointer; the isWet test wrapping the
// body; x or z shifted in place into the cell coordinates; print_probe (plain, --arith, --early): nothing.
// Three spellings rest on the count alone:
// - the 1-player column loop's own counter col, declared between i and j (or before i), and its own above/below
//   pair (86 to 23): every register of that loop. A pair shared with the row loop gives 345; counting with j and i
//   87, with n or k and j 49 and 64 (the outer counter coloured after j). UpdateOceanRippleSim gives its two
//   coupling passes pairs of their own too.
// - n, the 4-player column loop's own counter declared after line (j there: 37).
// - diff and sum declared in the function, as UpdateWaveZones does, for every coupling but the 1-player column
//   loop's, which keeps COUPLE_WAVE_CELLS's block locals. The 1-player row loop must keep the function's diff and
//   sum (the macro there: 32); the 4-player loops tie with the macro in some couplings but not all of them.
// The float turnF converted after the prevForward stores gives the original's FPRs (turn = 999.0f - 1000.0f * dot
// there: 91); the clamp in two statements and `intensity +=` give the turn web and intensity their registers.
// The structure came from three changes: the first border loop indexes the cells (the second keeps its pointers,
// both loops alike were worse), parity inside the player loop, and the loop counters.
// operand_flow.py's "other" reads of cellZ in the switch's cases are its linear scan crossing case labels, not a
// second copy: cellZ is one value in r28 in the original.
// 2026-12-17 sweep (in the ledger): grid declared in the player loop with its initializer (27), the player loop's
// or the intensity block's locals declared in their block (88); the cell helper with its coordinates as parameters
// (WaveLinearizeTexData's substitution) is the WakeCellIndex entry above (61).
// 2026-12-17 (block-local sweep): every subset of x, z, cellX, cellZ, cell0..cell2 and amount declared in the
// `intensity > 0` block (255): none below 23 (cellX and cellZ there 87, the cells 46, all of them 88).
// 2026-12-17 (fresh rewrite of the intensity block from the asm alone): the same shape as this one, but for the
// quarter of the cell as one expression (32, rlwinm); the quarter needs the in-place steps (every 2- or 3-statement
// spelling 30 to 35), and cells[3], cell[2] arrays or a deposit loop over cells[3] change the code (249 to 270).
void UpdateJetSkiWake(void) {
    s32 i;
    s32 col;
    s32 j;
    s32 line;
    s32 n;
    s32 diff;
    s32 sum;
    WaveCell* prev;
    WaveCell* cur;
    WaveCell* here;
    WaveCell* next;
    WaveCell* a;
    WaveCell* b;
    WaveCell* c;
    WaveCell* d;
    s32 dx;
    s32 dz;
    f32 turnF;
    s32 turn;
    s32 intensity;
    f32 scale;
    s32 x;
    s32 z;
    s32 cellX;
    s32 cellZ;
    s32 cell0;
    s32 cell1;
    s32 cell2;
    WaveCell* grid;
    s32 amount;
    s32 x0;
    s32 z0;
    s32 parity;
    s32 k;
    WaveCell* above;
    WaveCell* below;

    for (i = 0; i < NumCharactersInRace; i++) {
        grid = JetSkiWakeArray.cells;
        if (!JetSkis[i].isWet) {
            continue;
        }
        if (JetSkiWakeArray.state.sharedGridMode && i != 0) {
            dx = JetSkis[i].position.x - JetSkis[0].position.x;
            dz = JetSkis[i].position.z - JetSkis[0].position.z;
            if (dx * dx + dz * dz > 0x400000) {
                continue;
            }
            intensity = 0;
        } else {
            if (FrameCounterMaybe == 0) {
                JetSkiWakeArray.state.prevForward[i].x = JetSkis[i].forwardDir.x;
                JetSkiWakeArray.state.prevForward[i].y = JetSkis[i].forwardDir.y;
                JetSkiWakeArray.state.prevForward[i].z = JetSkis[i].forwardDir.z;
            }
            turnF = 999.0f - 1000.0f * (JetSkiWakeArray.state.prevForward[i].x * JetSkis[i].forwardDir.x +
                                        JetSkiWakeArray.state.prevForward[i].y * JetSkis[i].forwardDir.y +
                                        JetSkiWakeArray.state.prevForward[i].z * JetSkis[i].forwardDir.z);
            JetSkiWakeArray.state.prevForward[i].x = JetSkis[i].forwardDir.x;
            JetSkiWakeArray.state.prevForward[i].y = JetSkis[i].forwardDir.y;
            JetSkiWakeArray.state.prevForward[i].z = JetSkis[i].forwardDir.z;
            turn = turnF;
            turn = MAX_ZERO(turn);
            turn = CLAMP_MAX(turn, 8);
            intensity = ((turn << 8) * 10) / JetSkiWakeArray.state.intensityScale;
            scale = 1.0f - (1.0f / 16) * turn;
            JetSkiWakeArray.state.wakeX[i] = JetSkis[i].position.x + scale * (JetSkiWakeArray.state.forwardOffset * JetSkis[i].forwardDir.x);
            JetSkiWakeArray.state.wakeZ[i] = JetSkis[i].position.z + scale * (JetSkiWakeArray.state.forwardOffset * JetSkis[i].forwardDir.z);
            JetSkiWakeArray.state.smoothX[i] += (JetSkiWakeArray.state.wakeX[i] - JetSkiWakeArray.state.smoothX[i]) >> 3;
            JetSkiWakeArray.state.smoothZ[i] += (JetSkiWakeArray.state.wakeZ[i] - JetSkiWakeArray.state.smoothZ[i]) >> 3;
            grid = JetSkiWakeArray.state.grid[i];
        }
        // TODO: in the shared grid mode, scale is left over from the previous jetski
        intensity += 256.0f * (JetSkis[i].hullSubstepSpeed - 2.0f);
        if (intensity > 0) {
            amount = intensity * JetSkiWakeArray.state.intensityScale / 10;
            x = JetSkis[i].position.x + scale * (JetSkiWakeArray.state.forwardOffset * JetSkis[i].forwardDir.x);
            z = JetSkis[i].position.z + scale * (JetSkiWakeArray.state.forwardOffset * JetSkis[i].forwardDir.z);
            cellX = x >> 5;
            cellZ = z >> 5;
            x &= 0x1F;
            z &= 0x1F;
            x >>= 4;
            z >>= 4;
            x |= z << 1;
            switch (x) {
            case 0:
                cell0 = ((cellZ & JetSkiWakeArray.state.gridMask) << JetSkiWakeArray.state.gridSizeLog2) + (cellX & JetSkiWakeArray.state.gridMask);
                cell1 = (((cellZ + 1) & JetSkiWakeArray.state.gridMask) << JetSkiWakeArray.state.gridSizeLog2) + (cellX & JetSkiWakeArray.state.gridMask);
                cell2 = ((cellZ & JetSkiWakeArray.state.gridMask) << JetSkiWakeArray.state.gridSizeLog2) + ((cellX + 1) & JetSkiWakeArray.state.gridMask);
                break;
            case 1:
                cell0 = ((cellZ & JetSkiWakeArray.state.gridMask) << JetSkiWakeArray.state.gridSizeLog2) + ((cellX + 1) & JetSkiWakeArray.state.gridMask);
                cell1 = ((cellZ & JetSkiWakeArray.state.gridMask) << JetSkiWakeArray.state.gridSizeLog2) + (cellX & JetSkiWakeArray.state.gridMask);
                cell2 = (((cellZ + 1) & JetSkiWakeArray.state.gridMask) << JetSkiWakeArray.state.gridSizeLog2) + ((cellX + 1) & JetSkiWakeArray.state.gridMask);
                break;
            case 2:
                cell0 = (((cellZ + 1) & JetSkiWakeArray.state.gridMask) << JetSkiWakeArray.state.gridSizeLog2) + (cellX & JetSkiWakeArray.state.gridMask);
                cell1 = (((cellZ + 1) & JetSkiWakeArray.state.gridMask) << JetSkiWakeArray.state.gridSizeLog2) + ((cellX + 1) & JetSkiWakeArray.state.gridMask);
                cell2 = ((cellZ & JetSkiWakeArray.state.gridMask) << JetSkiWakeArray.state.gridSizeLog2) + (cellX & JetSkiWakeArray.state.gridMask);
                break;
            case 3:
                cell0 = (((cellZ + 1) & JetSkiWakeArray.state.gridMask) << JetSkiWakeArray.state.gridSizeLog2) + ((cellX + 1) & JetSkiWakeArray.state.gridMask);
                cell1 = ((cellZ & JetSkiWakeArray.state.gridMask) << JetSkiWakeArray.state.gridSizeLog2) + ((cellX + 1) & JetSkiWakeArray.state.gridMask);
                cell2 = (((cellZ + 1) & JetSkiWakeArray.state.gridMask) << JetSkiWakeArray.state.gridSizeLog2) + (cellX & JetSkiWakeArray.state.gridMask);
                break;
            }
            if (grid[cell0].height < 0x1800) {
                grid[cell0].height += amount;
                grid[cell0].velocity = 0;
            }
            if (grid[cell1].height < 0x1800) {
                grid[cell1].height += amount;
                grid[cell1].velocity = 0;
            }
            if (grid[cell2].height < 0x1800) {
                grid[cell2].height += amount;
                grid[cell2].velocity = 0;
            }
        }
    }
    if (NumHumanPlayers == 1) {
        // Only the 128x128 cells around the jetski move, inside a still border
        x0 = ((JetSkiWakeArray.state.wakeX[0] >> 5) - 64) & 0xFF;
        z0 = ((JetSkiWakeArray.state.wakeZ[0] >> 5) - 64) & 0xFF;
        for (i = -1; i < 129; i++) {
            JetSkiWakeArray.cells[WAKE_CELL(x0 + 128, z0 + i)].height = 0;
            JetSkiWakeArray.cells[WAKE_CELL(x0 - 1, z0 + i)].height = 0;
            JetSkiWakeArray.cells[WAKE_CELL(x0 + i, z0 + 128)].height = 0;
            JetSkiWakeArray.cells[WAKE_CELL(x0 + i, z0 - 1)].height = 0;
            JetSkiWakeArray.cells[WAKE_CELL(x0 + 128, z0 + i)].velocity = 0;
            JetSkiWakeArray.cells[WAKE_CELL(x0 - 1, z0 + i)].velocity = 0;
            JetSkiWakeArray.cells[WAKE_CELL(x0 + i, z0 + 128)].velocity = 0;
            JetSkiWakeArray.cells[WAKE_CELL(x0 + i, z0 - 1)].velocity = 0;
        }
        for (col = 0; col < 128; col++) {
            below = &JetSkiWakeArray.cells[WAKE_CELL(x0 + col, z0 - 1)];
            for (j = 0; j <= 128; j++) {
                above = below;
                below = &JetSkiWakeArray.cells[WAKE_CELL(x0 + col, z0 + j)];
                COUPLE_WAVE_CELLS(above, below, JetSkiWakeArray.state.diffShift, JetSkiWakeArray.state.sumShift);
            }
        }
        for (j = 0; j < 128; j++) {
            cur = &JetSkiWakeArray.cells[WAKE_CELL(x0 - 1, z0 + j)];
            for (i = 0; i <= 128; i++) {
                prev = cur;
                cur = &JetSkiWakeArray.cells[WAKE_CELL(x0 + i, z0 + j)];
                diff = (cur->height - prev->height) >> JetSkiWakeArray.state.diffShift;
                sum = (cur->height + prev->height) >> JetSkiWakeArray.state.sumShift;
                prev->velocity += diff - sum;
                cur->velocity -= diff + sum;
            }
        }
        for (k = -1; k < 129; k++) {
            a = &JetSkiWakeArray.cells[WAKE_CELL(x0 + 128, z0 + k)];
            b = &JetSkiWakeArray.cells[WAKE_CELL(x0 - 1, z0 + k)];
            c = &JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 + 128)];
            d = &JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 - 1)];
            d->height = c->height = b->height = a->height = 0;
            d->velocity = c->velocity = b->velocity = a->velocity = 0;
        }
        for (i = 0; i < 128; i++) {
            for (j = 0; j < 128; j++) {
                cur = &JetSkiWakeArray.cells[WAKE_CELL(x0 + j, z0 + i)];
                cur->height += cur->velocity;
                cur->velocity -= cur->velocity >> JetSkiWakeArray.state.dampShift;
            }
        }
        return;
    }
    // With 4 players, the columns and the rows are coupled on alternate frames
    for (i = 0; i < NumHumanPlayers; i++) {
        parity = FrameCounterMaybe & 1;
        if (NumHumanPlayers < 4 || parity == 0) {
            for (line = 0; line < JetSkiWakeArray.state.gridSize; line++) {
                here = &JetSkiWakeArray.state.grid[i][line];
                next = here + JetSkiWakeArray.state.gridSize;
                for (n = 1; n < JetSkiWakeArray.state.gridSize; n++) {
                    diff = (next->height - here->height) >> JetSkiWakeArray.state.diffShift;
                    sum = (next->height + here->height) >> JetSkiWakeArray.state.sumShift;
                    here->velocity += diff - sum;
                    next->velocity -= diff + sum;
                    here = next;
                    next += JetSkiWakeArray.state.gridSize;
                }
                // TODO: this wraps to the grid of player 1 for every player, maybe a bug
                next = &JetSkiWakeArray.cells[line];
                diff = (next->height - here->height) >> JetSkiWakeArray.state.diffShift;
                sum = (next->height + here->height) >> JetSkiWakeArray.state.sumShift;
                here->velocity += diff - sum;
                next->velocity -= diff + sum;
            }
        }
        if (NumHumanPlayers < 4 || parity == 1) {
            for (line = 0; line < JetSkiWakeArray.state.gridSize; line++) {
                here = &JetSkiWakeArray.state.grid[i][line << JetSkiWakeArray.state.gridSizeLog2];
                next = here + 1;
                for (j = 1; j < JetSkiWakeArray.state.gridSize; j++) {
                    diff = (next->height - here->height) >> JetSkiWakeArray.state.diffShift;
                    sum = (next->height + here->height) >> JetSkiWakeArray.state.sumShift;
                    here->velocity += diff - sum;
                    next->velocity -= diff + sum;
                    here = next;
                    next++;
                }
                next = &JetSkiWakeArray.state.grid[i][line << JetSkiWakeArray.state.gridSizeLog2];
                diff = (next->height - here->height) >> JetSkiWakeArray.state.diffShift;
                sum = (next->height + here->height) >> JetSkiWakeArray.state.sumShift;
                here->velocity += diff - sum;
                next->velocity -= diff + sum;
            }
        }
        for (cur = JetSkiWakeArray.state.grid[i] + JetSkiWakeArray.state.gridSize * JetSkiWakeArray.state.gridSize - 1; cur >= JetSkiWakeArray.state.grid[i]; cur--) {
            cur->height += cur->velocity;
            cur->velocity -= cur->velocity >> JetSkiWakeArray.state.dampShift;
        }
    }
}


static void WavePatch_SetJetSkiWakeHeights(WavePatch* patch) {
    s32 n = patch->gridDim * patch->gridDim;
    s32 i;

    if (NumHumanPlayers == 1) {
        s32 z;
        s32 dx;
        s32 dz;
        s32 cellX;
        s32 cellZ;
        s32 fracX;
        s32 fracZ;
        s32 x;
        s32 h;
        for (i = 0; i < n; i++) {
            if (!(patch->vertsCur[i].y < -5000.0f)) {
                x = patch->vertsCur[i].x;
                z = patch->vertsCur[i].z;
                dx = JetSkiWakeArray.state.smoothX[0] - (s32)patch->vertsCur[i].x;
                dz = JetSkiWakeArray.state.smoothZ[0] - (s32)patch->vertsCur[i].z;
                if (dx * dx + dz * dz <= 0x400000) {
                    cellX = x >> 5;
                    cellZ = z >> 5;
                    fracX = x & 0x1F;
                    fracZ = z & 0x1F;
                    h = (32 - fracZ) * ((32 - fracX) * JetSkiWakeArray.cells[((cellZ & 0xFF) << 8) + (cellX & 0xFF)].height);
                    h += (32 - fracZ) * (fracX * JetSkiWakeArray.cells[((cellZ & 0xFF) << 8) + ((cellX + 1) & 0xFF)].height);
                    h += fracZ * ((32 - fracX) * JetSkiWakeArray.cells[(((cellZ + 1) & 0xFF) << 8) + (cellX & 0xFF)].height);
                    h += fracZ * (fracX * JetSkiWakeArray.cells[(((cellZ + 1) & 0xFF) << 8) + ((cellX + 1) & 0xFF)].height);
                    h = 0x300000 - h;
                    patch->vertsCur[i].y = (0x300000 - MAX_ZERO(h)) / 262144.0f;
                }
            }
        }
    } else {
        s32 x;
        s32 z;
        s32 dx;
        s32 dz;
        s32 cellX;
        s32 cellZ;
        s32 fracX;
        s32 fracZ;
        s32 invFracX;
        s32 invFracZ;
        s32 cell0;
        s32 cell1;
        s32 cell2;
        s32 cell3;
        s32 j;
        s32 sum;
        s32 h;
        WaveCell* grid;
        for (i = 0; i < n; i++) {
            if (!(patch->vertsCur[i].y < -5000.0f)) {
                x = patch->vertsCur[i].x;
                z = patch->vertsCur[i].z;
                cellX = x >> 5;
                cellZ = z >> 5;
                fracX = x & 0x1F;
                fracZ = z & 0x1F;
                invFracX = 32 - fracX;
                invFracZ = 32 - fracZ;
                cell0 = ((cellZ & JetSkiWakeArray.state.gridMask) << JetSkiWakeArray.state.gridSizeLog2) + (cellX & JetSkiWakeArray.state.gridMask);
                cell1 = ((cellZ & JetSkiWakeArray.state.gridMask) << JetSkiWakeArray.state.gridSizeLog2) + ((cellX + 1) & JetSkiWakeArray.state.gridMask);
                cell2 = (((cellZ + 1) & JetSkiWakeArray.state.gridMask) << JetSkiWakeArray.state.gridSizeLog2) + (cellX & JetSkiWakeArray.state.gridMask);
                cell3 = (((cellZ + 1) & JetSkiWakeArray.state.gridMask) << JetSkiWakeArray.state.gridSizeLog2) + ((cellX + 1) & JetSkiWakeArray.state.gridMask);
                for (j = sum = 0; j < NumHumanPlayers; j++) {
                    dx = JetSkiWakeArray.state.smoothX[j] - x;
                    dz = JetSkiWakeArray.state.smoothZ[j] - z;
                    grid = JetSkiWakeArray.state.grid[j];
                    if (dx * dx + dz * dz <= 0x400000) {
                        sum += invFracZ * (invFracX * grid[cell0].height);
                        sum += invFracZ * (fracX * grid[cell1].height);
                        sum += fracZ * (invFracX * grid[cell2].height);
                        sum += fracZ * (fracX * grid[cell3].height);
                    }
                }
                sum /= 1024;
                h = 0xC00 - sum;
                patch->vertsCur[i].y = (0xC00 - MAX_ZERO(h)) / 256.0f;
            }
        }
    }
    WavePatch_ApplyFoamAndSprayColorsMaybe_80023734(patch);
}

s32 SegmentsIntersect(f32 x0, f32 z0, f32 x1, f32 z1, f32 x2, f32 z2, f32 x3, f32 z3) {
    f32 nx;
    f32 nz;
    f32 side2;
    f32 side3;
    PAD_STACK(8);

    nx = z1 - z0;
    nz = x0 - x1;
    side2 = nx * (x2 - x0) + nz * (z2 - z0);
    side3 = nx * (x3 - x0) + nz * (z3 - z0);
    if ((side2 < 0.0f && side3 < 0.0f) || (side2 > 0.0f && side3 > 0.0f)) {
        return 0;
    }
    nx = z3 - z2;
    nz = x2 - x3;
    side2 = nx * (x0 - x2) + nz * (z0 - z2);
    side3 = nx * (x1 - x2) + nz * (z1 - z2);
    if ((side2 < 0.0f && side3 < 0.0f) || (side2 > 0.0f && side3 > 0.0f)) {
        return 0;
    }
    return 1;
}

// fabricated
static inline WaveGenConfig* GetWaveGenConfig(s32 course, s32 weather) {
    return course >= 10 ? &EmptyWaveGenConfig : &WaveGenConfigTable[course][weather];
}

// TODO: matches with symbol names masked, but three spellings rest on the compiler alone. GetWaveGenConfig is a guess
// for the dead word at the bottom of the frame, suggested by the course test that the panic above makes redundant.
// `edge` and its `/=` give the original's order of the hoisted 7.0f and 0.5f (written inline: 7 masked wrong lines).
// `zone` declared first only keeps its register number off a stored float's, which stops the peephole's addi
// sinking (declared third: 9); 15 of the 18 places for it match.
void WaveGenInit(s32 course, s32 weather) {
    WaveZone* zone;
    WaveZone* other;
    WaveGenConfig* cfg;
    WaveRegionConfig* region;
    OceanCrestTintConfig* tint;
    s32 n;
    s32 numCells;
    s32 numPaddedCells;
    s32* phaseBuf;
    s32* ampBuf;
    WaveCell* cellBuf;
    s32 i;
    s32 j;
    s32 k;
    s32 l;
    s32 bit;
    s32 col;
    s32 row;
    s32 hit;
    s32 cornerX[4];
    s32 cornerZ[4];
    s32 xs[4];
    s32 zs[4];
    s32 xs2[4];
    s32 zs2[4];
    f32 phase;
    f32 t;
    f32 edge;
    f32 ampZ;
    f32 ampX;

    if (NextGameState == REWARD_STATE) {
        cfg = &RewardWaveGenConfig;
    } else {
        if (course < 0 || course >= 10 || weather < 0 || weather >= 21) {
            OSPanic(__FILE__, 1890, "WaveGenInit: course index or variation index is invalid!!!\n");
        }
        cfg = GetWaveGenConfig(course, weather);
    }
    memset(WaveZones, 0, sizeof(WaveZones));
    numCells = 0;
    numPaddedCells = 0;
    region = cfg->regions;
    for (n = 0; region->angle1 != -1 && n < 12; n++) {
        zone = &WaveZones[n];
        zone->gridPadding = region->flags & 0xF;
        if (zone->gridPadding) {
            zone->gridPadding += 8;
        }
        if (zone->gridPadding > 15) {
            zone->gridPadding += 8;
        }
        numCells += region->gridWidth * region->gridHeight;
        if (zone->gridPadding) {
            numPaddedCells += (region->gridWidth + zone->gridPadding * 2) *
                              (region->gridHeight + zone->gridPadding * 2);
        }
        region++;
    }
    if (WaveZoneCellPhaseOffsetsBuf != NULL) {
        OSFreeToHeap(__OSCurrHeap, WaveZoneCellPhaseOffsetsBuf);
    }
    if (WaveZoneCellAmplitudesBuf != NULL) {
        OSFreeToHeap(__OSCurrHeap, WaveZoneCellAmplitudesBuf);
    }
    if (WaveZoneCellsBuf != NULL) {
        OSFreeToHeap(__OSCurrHeap, WaveZoneCellsBuf);
    }
    if (n != 0) {
        WaveZoneCellPhaseOffsetsBuf = OSAllocFromHeap(__OSCurrHeap, numCells * sizeof(s32));
        WaveZoneCellAmplitudesBuf = OSAllocFromHeap(__OSCurrHeap, numCells * sizeof(s32));
        WaveZoneCellsBuf = numPaddedCells != 0 ? OSAllocFromHeap(__OSCurrHeap, numPaddedCells * sizeof(WaveCell)) : NULL;
        if (WaveZoneCellPhaseOffsetsBuf == NULL || WaveZoneCellAmplitudesBuf == NULL || (numPaddedCells != 0 && WaveZoneCellsBuf == NULL)) {
            OSPanic(__FILE__, 1937, "WaveGenInit: error, cannot allocate memory\n");
        }
        memset(WaveZoneCellPhaseOffsetsBuf, 0, numCells * sizeof(s32));
        memset(WaveZoneCellAmplitudesBuf, 0, numCells * sizeof(s32));
        memset(WaveZoneCellsBuf, 0, numPaddedCells * sizeof(WaveCell));
    }
    phaseBuf = WaveZoneCellPhaseOffsetsBuf;
    ampBuf = WaveZoneCellAmplitudesBuf;
    cellBuf = WaveZoneCellsBuf;
    for (n = NumWaveZones = 0; cfg->regions[n].angle1 != -1 && NumWaveZones < 12; n++) {
        region = &cfg->regions[n];
        zone = &WaveZones[NumWaveZones];
        zone->originX = region->originX;
        zone->originZ = region->originZ;
        zone->angle1 = region->angle1;
        zone->angle2 = region->angle2;
        zone->gridWidth = region->gridWidth;
        zone->gridHeight = region->gridHeight;
        zone->paddedGridWidth = region->gridWidth + zone->gridPadding * 2;
        zone->paddedGridHeight = region->gridHeight + zone->gridPadding * 2;
        zone->targetWaveHeight = 36.0f * (region->targetHeight / 256.0f);
        zone->wavePeriodMaybe = region->periodParam / 256.0f;
        zone->wavePeriodBase = region->periodParam / 256.0f;
        zone->periodNumeratorMaybe = region->gridStepParam / 256.0f;
        zone->phaseWrap = 0.5f * region->sizeParam1;
        zone->field21_0x40 = 0.5f * region->sizeParam2;
        zone->flags = region->flags;
        zone->currentWaveHeight = (zone->flags & 0x100) ? 0.0f : zone->targetWaveHeight;
        zone->sinAngle1Scaled = 64.0f * sinf(PI * zone->angle1 / 180.0f);
        zone->cosAngle1Scaled = 64.0f * cosf(PI * zone->angle1 / 180.0f);
        zone->sinAngle2Scaled = 64.0f * sinf(PI * zone->angle2 / 180.0f);
        zone->cosAngle2Scaled = 64.0f * cosf(PI * zone->angle2 / 180.0f);
        zone->phase = 0.0f;
        zone->phaseIndex = 1024.0f * zone->phase;
        zone->gridIndexMaskMaybe = 1024.0f * zone->phaseWrap;
        zone->patternOrLimit = 1024.0f * zone->field21_0x40;
        // Round the phase period up to a power of 2
        for (bit = 1; (zone->gridIndexMaskMaybe - 1) >> bit != 0; bit++) {
        }
        zone->gridIndexMaskMaybe = 1 << bit;
        zone->phaseWrap = zone->gridIndexMaskMaybe >> 10;
        zone->gridIndexMaskMaybe--;
        if (zone->flags & 0x800) {
            zone->phase = zone->field21_0x40;
        }
        if (zone->phaseWrap == 16.0f) {
            zone->patternOrLimit = 2.0f * zone->field21_0x40 - 1.0f;
            for (i = 0; WavePatternMasks[i] != 0; i++) {
            }
            if (zone->patternOrLimit >= i) {
                zone->patternOrLimit = i - 1;
            }
        }
        zone->cellPhaseOffsets = phaseBuf;
        zone->cellAmplitudes = ampBuf;
        zone->cells = cellBuf;
        zone->worldToGridX_X = (f32)zone->cosAngle2Scaled /
                               (f32)(zone->sinAngle1Scaled * zone->cosAngle2Scaled - zone->cosAngle1Scaled * zone->sinAngle2Scaled);
        zone->worldToGridX_Z = (f32)-zone->sinAngle2Scaled /
                               (f32)(zone->sinAngle1Scaled * zone->cosAngle2Scaled - zone->cosAngle1Scaled * zone->sinAngle2Scaled);
        zone->worldToGridZ_X = (f32)-zone->cosAngle1Scaled /
                               (f32)(zone->sinAngle1Scaled * zone->cosAngle2Scaled - zone->cosAngle1Scaled * zone->sinAngle2Scaled);
        zone->worldToGridZ_Z = (f32)zone->sinAngle1Scaled /
                               (f32)(zone->sinAngle1Scaled * zone->cosAngle2Scaled - zone->cosAngle1Scaled * zone->sinAngle2Scaled);
        cornerX[0] = zone->originX - zone->sinAngle1Scaled * zone->gridPadding - zone->sinAngle2Scaled * zone->gridPadding;
        cornerZ[0] = zone->originZ - zone->cosAngle1Scaled * zone->gridPadding - zone->cosAngle2Scaled * zone->gridPadding;
        cornerX[1] = cornerX[0] + zone->sinAngle1Scaled * (zone->gridWidth + zone->gridPadding * 2);
        cornerZ[1] = cornerZ[0] + zone->cosAngle1Scaled * (zone->gridWidth + zone->gridPadding * 2);
        cornerX[2] = cornerX[0] + zone->sinAngle2Scaled * (zone->gridHeight + zone->gridPadding * 2);
        cornerZ[2] = cornerZ[0] + zone->cosAngle2Scaled * (zone->gridHeight + zone->gridPadding * 2);
        cornerX[3] = cornerX[0] + zone->sinAngle1Scaled * (zone->gridWidth + zone->gridPadding * 2) +
                     zone->sinAngle2Scaled * (zone->gridHeight + zone->gridPadding * 2);
        cornerZ[3] = cornerZ[0] + zone->cosAngle1Scaled * (zone->gridWidth + zone->gridPadding * 2) +
                     zone->cosAngle2Scaled * (zone->gridHeight + zone->gridPadding * 2);
        zone->centerX = 0.5f * (cornerX[0] + cornerX[3]);
        zone->centerZ = 0.5f * (cornerZ[0] + cornerZ[3]);
        zone->minX = zone->maxX = cornerX[0];
        zone->minZ = zone->maxZ = cornerZ[0];
        for (i = 1; i < 4; i++) {
            if (zone->minX > cornerX[i]) {
                zone->minX = cornerX[i];
            } else if (zone->maxX < cornerX[i]) {
                zone->maxX = cornerX[i];
            }
            if (zone->minZ > cornerZ[i]) {
                zone->minZ = cornerZ[i];
            } else if (zone->maxZ < cornerZ[i]) {
                zone->maxZ = cornerZ[i];
            }
        }
        phaseBuf += zone->gridWidth * zone->gridHeight;
        ampBuf += zone->gridWidth * zone->gridHeight;
        if (zone->gridPadding) {
            cellBuf += zone->paddedGridWidth * zone->paddedGridHeight;
        }
        NumWaveZones++;
        for (col = 0; col < zone->gridWidth; col++) {
            phase = 0.0f;
            for (row = 0; row < zone->gridHeight; row++) {
                zone->cellPhaseOffsets[col + row * zone->gridWidth] = 1024.0f * phase;
                phase += 64.0f / (36.0f * zone->periodNumeratorMaybe);
            }
        }
        // The waves fade in and out at the edges of the zone
        for (row = 0; row < zone->gridHeight; row++) {
            ampZ = (f32)row / (zone->gridHeight - 1);
            if (zone->gridPadding) {
                if (ampZ < 0.2f) {
                    ampZ = ampZ / 0.2f;
                } else if (ampZ > 0.5) {
                    edge = (region->flags >> 4) & 7;
                    edge /= 7.0f;
                    t = (ampZ - 0.5f) / 0.5f;
                    ampZ = (1.0f - t) + t * edge;
                } else {
                    ampZ = 1.0f;
                }
            } else if (ampZ < 0.2f) {
                ampZ = ampZ / 0.2f;
            } else if (ampZ > 0.8f) {
                ampZ = 1.0f - (ampZ - 0.8f) / 0.2f;
            } else {
                ampZ = 1.0f;
            }
            for (col = 0; col < zone->gridWidth; col++) {
                ampX = (f32)col / (zone->gridWidth - 1);
                if (zone->gridPadding) {
                    ampX = 1.0f;
                } else if (ampX < 0.2f) {
                    ampX = ampX / 0.2f;
                } else if (ampX > 0.8f) {
                    ampX = 1.0f - (ampX - 0.8f) / 0.2f;
                } else {
                    ampX = 1.0f;
                }
                if (ampZ < ampX) {
                    ampX = ampZ;
                }
                zone->cellAmplitudes[col + row * zone->gridWidth] = 1024.0f * ampX;
            }
        }
    }
    OceanSim.amplitude = cfg->oceanWaveAmplitude;
    CurrentWaterLevel = cfg->waterLevelLap0;
    WaterLevelPerLap[0] = cfg->waterLevelLap0;
    WaterLevelPerLap[1] = cfg->waterLevelLap1;
    WaterLevelPerLap[2] = cfg->waterLevelLap2;
    memset(OceanSim.splashSources, 0, sizeof(OceanSim.splashSources));
    OceanSim.rngState = 0;
    OceanSim.numSplashSources = cfg->oceanSplashSourcesDiv4 * 4;
    OceanSim.numSplashSources = MAX_ZERO(OceanSim.numSplashSources);
    OceanSim.numSplashSources = CLAMP_MAX(OceanSim.numSplashSources, 0x200);
    OceanSim.cellSizeLog2 = cfg->oceanCellSizeLog2Minus6 + 6;
    OceanSim.cellSize = 1 << OceanSim.cellSizeLog2;
    OceanSim.cellMask = OceanSim.cellSize - 1;
    if (CourseId >= 10 || WeatherIndex >= 21 || OceanSim.amplitude < 2 ||
        OceanCrestTintConfigTable[CourseId][WeatherIndex].minOceanAmplitude == 0 ||
        OceanSim.amplitude < OceanCrestTintConfigTable[CourseId][WeatherIndex].minOceanAmplitude ||
        KeepCourseDataLoadedMaybe == 1) {
        OceanSim.crestTint[0] = OceanSim.crestTint[1] = OceanSim.crestTint[2] = OceanSim.crestTint[3] = 0;
        OceanSim.unk8824 = OceanSim.unk8828 = 0;
    } else {
        tint = &OceanCrestTintConfigTable[CourseId][WeatherIndex];
        OceanSim.crestTint[0] = tint->tintR;
        OceanSim.crestTint[1] = tint->tintG;
        OceanSim.crestTint[2] = tint->tintB;
        OceanSim.crestTint[3] = tint->tintA;
        OceanSim.unk8824 = tint->innerRadiusMaybe;
        OceanSim.unk8828 = tint->outerRadiusHalfMaybe * 2;
        if (OceanSim.unk8828 <= OceanSim.unk8824) {
            OceanSim.unk8828 = OceanSim.unk8824 + 1;
        }
        OceanSim.unk8824 *= OceanSim.unk8824;
        OceanSim.unk8828 *= OceanSim.unk8828;
        OceanSim.unk8828 -= OceanSim.unk8824;
        if (OceanSim.cellSize < 64) {
            OceanSim.unk8824 = OceanSim.unk8828 = 0;
        }
    }
    // Overlapping zones need the slower height function, which adds them up
    GetWaveHeightAt = GetWaveHeightAt_SingleZone;
    LastWaveZoneIndex = 0;
    for (i = 0; i < NumWaveZones; i++) {
        zone = &WaveZones[i];
        zone->overlapCount = 0;
        for (j = 0; j < NumWaveZones; j++) {
            other = &WaveZones[j];
            if (i == j) {
                continue;
            }
            xs[0] = zone->originX - zone->sinAngle1Scaled * zone->gridPadding - zone->sinAngle2Scaled * zone->gridPadding;
            zs[0] = zone->originZ - zone->cosAngle1Scaled * zone->gridPadding - zone->cosAngle2Scaled * zone->gridPadding;
            xs[1] = xs[0] + zone->sinAngle1Scaled * (zone->gridWidth + zone->gridPadding * 2);
            zs[1] = zs[0] + zone->cosAngle1Scaled * (zone->gridWidth + zone->gridPadding * 2);
            xs[2] = xs[0] + zone->sinAngle1Scaled * (zone->gridWidth + zone->gridPadding * 2) +
                            zone->sinAngle2Scaled * (zone->gridHeight + zone->gridPadding * 2);
            zs[2] = zs[0] + zone->cosAngle1Scaled * (zone->gridWidth + zone->gridPadding * 2) +
                            zone->cosAngle2Scaled * (zone->gridHeight + zone->gridPadding * 2);
            xs[3] = xs[0] + zone->sinAngle2Scaled * (zone->gridHeight + zone->gridPadding * 2);
            zs[3] = zs[0] + zone->cosAngle2Scaled * (zone->gridHeight + zone->gridPadding * 2);
            xs2[0] = other->originX - other->sinAngle1Scaled * other->gridPadding - other->sinAngle2Scaled * other->gridPadding;
            zs2[0] = other->originZ - other->cosAngle1Scaled * other->gridPadding - other->cosAngle2Scaled * other->gridPadding;
            xs2[1] = xs2[0] + other->sinAngle1Scaled * (other->gridWidth + other->gridPadding * 2);
            zs2[1] = zs2[0] + other->cosAngle1Scaled * (other->gridWidth + other->gridPadding * 2);
            xs2[2] = xs2[0] + other->sinAngle1Scaled * (other->gridWidth + other->gridPadding * 2) +
                              other->sinAngle2Scaled * (other->gridHeight + other->gridPadding * 2);
            zs2[2] = zs2[0] + other->cosAngle1Scaled * (other->gridWidth + other->gridPadding * 2) +
                              other->cosAngle2Scaled * (other->gridHeight + other->gridPadding * 2);
            xs2[3] = xs2[0] + other->sinAngle2Scaled * (other->gridHeight + other->gridPadding * 2);
            zs2[3] = zs2[0] + other->cosAngle2Scaled * (other->gridHeight + other->gridPadding * 2);
            for (k = hit = 0; k < 4 && !hit; k++) {
                for (l = 0; l < 4; l++) {
                    if (SegmentsIntersect(xs[k], zs[k], xs[(k + 1) % 4], zs[(k + 1) % 4], xs2[l], zs2[l], xs2[(l + 1) % 4], zs2[(l + 1) % 4])) {
                        hit = 1;
                        break;
                    }
                }
            }
            if (hit) {
                zone->overlapCount++;
                GetWaveHeightAt = GetWaveHeightAt_OverlappingZones;
            }
        }
    }
}

// The 0-based index of a lap count, never below 0
// fabricated
static inline s32 LapIndex(s32 lap) {
    return MAX_ZERO(lap - 1);
}

// TODO: the print and LapIndex are kept for the compiler's sake alone. The print's NumLaps - lap gives the andc of
// the lap clamp a second dependent, so that it is scheduled before the lis of JetSkis (lap + 1 alone doesn't), and
// LapIndex's parameter is the 4 bytes of frame that a PAD_STACK(4) held before.
// A wave zone with flag 0x800 waits for a player to cross its trigger line, then runs one wave from it.
// Bit 8 + lap of the flags turns a zone off in that lap.
void UpdateWaveZones(void) {
    s32 i;
    s32 j;
    WaveCell* cell;
    s32 col;
    s32 row;
    s32 maxLap;
    WaveZone* zone;
    JetSki* ski;
    Vec v;
    Vec dir;
    Vec mid;
    Vec vel;
    f32 t;
    f32 period;
    f32 prevPhase;
    f32 side0;
    f32 side1;
    f32 speed;
    f32 target;
    s32* amp;
    s32* ph;
    s32 diff;
    s32 sum;
    WaveCell* left;
    WaveCell* right;
    WaveCell* prev;
    WaveCell* cur;
    s32 p;
    s32 lap;

    maxLap = -1;
    for (i = 0; i < NumHumanPlayers; i++) {
        maxLap = BRANCHLESS_MAX(maxLap, RaceContexts[i].currentLap);
    }
    lap = LapIndex(maxLap);
    DEBUG_PRINT("lap %d, %d to go\n", lap + 1, NumLaps - lap);
    for (i = 0; i < NumWaveZones; i++) {
        zone = &WaveZones[i];
        if (zone->flags & 0x800) {
            if (!(zone->flags & 0x1000) && !((zone->flags >> (lap + 8)) & 1)) {
                v.x = zone->sinAngle2Scaled;
                v.y = 0.0f;
                v.z = zone->cosAngle2Scaled;
                dir.x = zone->sinAngle1Scaled;
                dir.y = 0.0f;
                dir.z = zone->cosAngle1Scaled;
                for (j = 0; j < NumHumanPlayers; j++) {
                    ski = &JetSkis[j];
                    side0 = v.x * (ski->prevPos.x - zone->originX) + v.z * (ski->prevPos.z - zone->originZ);
                    side1 = v.x * (ski->position.x - zone->originX) + v.z * (ski->position.z - zone->originZ);
                    if (side0 < 0.0f && 0.0f < side1) {
                        mid.x = 0.5f * (ski->prevPos.x + ski->position.x) - zone->originX;
                        mid.z = 0.5f * (ski->prevPos.z + ski->position.z) - zone->originZ;
                        t = (mid.x * dir.x + mid.z * dir.z) / 4096.0f;
                        if (-zone->gridPadding < t && t < zone->gridWidth + zone->gridPadding) {
                            break;
                        }
                    }
                }
                if (j < NumHumanPlayers) {
                    zone->flags |= 0x1000;
                    ski = &JetSkis[j];
                    zone->currentWaveHeight = 0.0f;
                    zone->phase = zone->field21_0x40 - 1.0675f;
                    v.x = ski->position.x - ski->prevPos.x;
                    v.y = ski->position.y - ski->prevPos.y;
                    v.z = ski->position.z - ski->prevPos.z;
                    speed = 30.0f * VECMag(&v) / 36.0f;
                    period = zone->periodNumeratorMaybe / (0.01f + speed);
                    if (period < 0.8f * zone->wavePeriodBase) {
                        period = 0.8f * zone->wavePeriodBase;
                    } else if (period > 1.2f * zone->wavePeriodBase) {
                        period = 1.2f * zone->wavePeriodBase;
                    }
                    zone->wavePeriodMaybe = period;
                    zone->triggerPlayerIndex = j;
                }
            }
            if ((zone->flags & 0x1000) && zone->wavePeriodMaybe) {
                prevPhase = zone->phase;
                ski = &JetSkis[zone->triggerPlayerIndex];
                vel.x = ski->position.x - ski->prevPos.x;
                vel.y = ski->position.y - ski->prevPos.y;
                vel.z = ski->position.z - ski->prevPos.z;
                speed = 30.0f * VECMag(&vel) / 36.0f;
                target = zone->periodNumeratorMaybe / (0.01f + 1.03f * speed);
                if (target < 0.8f * zone->wavePeriodBase) {
                    target = 0.8f * zone->wavePeriodBase;
                } else if (target > 1.2f * zone->wavePeriodBase) {
                    target = 1.2f * zone->wavePeriodBase;
                }
                zone->wavePeriodMaybe += 0.1f * (target - zone->wavePeriodMaybe);
                zone->currentWaveHeight += 0.05f * (zone->targetWaveHeight - zone->currentWaveHeight);
                zone->phase -= (1.0f / 30) / zone->wavePeriodMaybe;
                if (zone->phase < 0.0f) {
                    zone->phase += zone->phaseWrap;
                }
                if (zone->phase <= zone->field21_0x40 && zone->field21_0x40 < prevPhase) {
                    zone->flags &= ~0x1000;
                    zone->phase = zone->field21_0x40;
                }
            }
        }
        if (!(zone->flags & 0x800)) {
            if (zone->wavePeriodMaybe) {
                zone->phase -= (1.0f / 30) / zone->wavePeriodMaybe;
            }
            if (zone->phase < 0.0f) {
                zone->phase += zone->phaseWrap;
            }
        }
        zone->phaseIndex = 1024.0f * zone->phase;
        if ((zone->flags >> (lap + 8)) & 1) {
            zone->currentWaveHeight = 0.99f * zone->currentWaveHeight;
        } else if (zone->currentWaveHeight < zone->targetWaveHeight) {
            zone->currentWaveHeight += 0.01f * (zone->targetWaveHeight - zone->currentWaveHeight);
        }
        if (zone->gridPadding != 0 && !(zone->currentWaveHeight < 1.0f)) {
            amp = zone->cellAmplitudes;
            ph = zone->cellPhaseOffsets;
            cell = (WaveCell*)zone->cells + zone->paddedGridWidth * zone->gridPadding + zone->gridPadding;
            for (row = 0; row < zone->gridHeight; row++) {
                for (col = 0; col < zone->gridWidth; col++, amp++, ph++, cell++) {
                    if (*amp == 0) {
                        continue;
                    }
                    p = zone->gridIndexMaskMaybe & (*ph + zone->phaseIndex);
                    if (zone->patternOrLimit < 64) {
                        if ((WavePatternMasks[zone->patternOrLimit] >> (31 - (p >> 9))) & 1) {
                            cell->height += ((s32)(zone->currentWaveHeight * ((*amp >> 4) * SinTable[(p * 4) & 0xFFF])) - cell->height) >> 3;
                            cell->velocity = 0;
                        }
                    } else if (p < zone->patternOrLimit) {
                        cell->height += ((s32)(zone->currentWaveHeight * ((*amp >> 4) * SinTable[(p * 4) & 0xFFF])) - cell->height) >> 3;
                        cell->velocity = 0;
                    }
                }
                cell += zone->gridPadding * 2;
            }
            if (NumHumanPlayers < 4 || !(FrameCounterMaybe & 1)) {
                for (col = 0; col < zone->paddedGridWidth; col++) {
                    prev = (WaveCell*)zone->cells + col;
                    cur = prev + zone->paddedGridWidth;
                    for (row = 1; row < zone->paddedGridHeight; row++) {
                        diff = (cur->height - prev->height) >> 5;
                        sum = (cur->height + prev->height) >> 9;
                        prev->velocity += diff - sum;
                        cur->velocity -= diff + sum;
                        prev = cur;
                        cur += zone->paddedGridWidth;
                    }
                }
            }
            if (NumHumanPlayers < 4 || (FrameCounterMaybe & 1) == 1) {
                for (row = 0; row < zone->paddedGridHeight; row++) {
                    left = (WaveCell*)zone->cells + row * zone->paddedGridWidth;
                    right = left + 1;
                    for (col = 1; col < zone->paddedGridWidth; col++) {
                        diff = (right->height - left->height) >> 5;
                        sum = (right->height + left->height) >> 9;
                        left->velocity += diff - sum;
                        right->velocity -= diff + sum;
                        left = right;
                        right++;
                    }
                }
            }
            cur = (WaveCell*)zone->cells + zone->paddedGridWidth + 1;
            for (row = 1; row < zone->paddedGridHeight - 1; row++) {
                for (col = 1; col < zone->paddedGridWidth - 1; col++) {
                    cur->height += (cur->velocity * 0x2AA) >> 10;
                    cur->velocity -= cur->velocity >> 7;
                    cur++;
                }
                cur += 2;
            }
        }
    }
}

s32 WaveZone_SampleStaticGrid(WaveZone* zone, s32* grid, s32 x, s32 z, s32 reuse) {
    s32 gx;
    s32 gz;
    s32 cellX;
    s32 cellZ;
    s32* cell;

    if (reuse == 0) {
        if (x < zone->minX || x > zone->maxX || z < zone->minZ || z > zone->maxZ || zone->currentWaveHeight < 1.0f) {
            return 0;
        }
        gx = (x - zone->originX) << 6;
        gz = (z - zone->originZ) << 6;
        WaveGridFracX = zone->worldToGridX_X * gx + zone->worldToGridX_Z * gz;
        cellX = WaveGridFracX >> 6;
        WaveGridFracZ = zone->worldToGridZ_X * gx + zone->worldToGridZ_Z * gz;
        cellZ = WaveGridFracZ >> 6;
        if (cellX < 0 || cellX > zone->gridWidth - 2) {
            return 0;
        }
        if (cellZ < 0 || cellZ > zone->gridHeight - 2) {
            return 0;
        }
        WaveGridCellIdx = cellX + zone->gridWidth * cellZ;
        WaveGridFracX &= 0x3F;
        WaveGridFracZ &= 0x3F;
    }
    cell = &grid[WaveGridCellIdx];
    return ((64 - WaveGridFracZ) * (cell[0] * (64 - WaveGridFracX) + cell[1] * WaveGridFracX) +
            WaveGridFracZ * ((64 - WaveGridFracX) * cell[zone->gridWidth]) +
            WaveGridFracZ * (WaveGridFracX * cell[zone->gridWidth + 1])) >>
           12;
}

s32 WaveZone_SampleSimHeight(WaveZone* zone, s32 x, s32 z) {
    s32 gx;
    s32 gz;
    f32 fx;
    s32 cellX;
    s32 iz;
    s32 cellZ;
    s32 fracZ;
    s32 fracX;
    WaveCell* cell;

    if (x < zone->minX || x > zone->maxX || z < zone->minZ || z > zone->maxZ || zone->currentWaveHeight < 1.0f) {
        return -10000;
    }
    gx = (x - zone->originX) << 6;
    gz = (z - zone->originZ) << 6;
    fx = zone->worldToGridX_X * gx + zone->worldToGridX_Z * gz;
    fracX = fx;
    iz = zone->worldToGridZ_X * gx + zone->worldToGridZ_Z * gz;
    fracZ = iz;
    cellX = fracX >> 6;
    cellX += zone->gridPadding;
    cellZ = fracZ >> 6;
    cellZ += zone->gridPadding;
    if (cellX < 0 || cellX > zone->paddedGridWidth - 2) {
        return -10000;
    }
    if (cellZ < 0 || cellZ > zone->paddedGridHeight - 2) {
        return -10000;
    }
    fracX &= 0x3F;
    fracZ &= 0x3F;
    cell = (WaveCell*)zone->cells + zone->paddedGridWidth * cellZ + cellX;
    return ((64 - fracZ) * (cell[0].height * (64 - fracX) + cell[1].height * fracX) +
            fracZ * ((64 - fracX) * cell[zone->paddedGridWidth].height) +
            fracZ * (fracX * cell[zone->paddedGridWidth + 1].height)) >>
           18;
}

static void WavePatch_ApplyWaveZones(WavePatch* patch) {
    u8* c;
    s32 i;
    s32 col;
    Vec* v;
    s32 row;
    WaveZone* zone;
    Vec* verts;
    u8* colors;
    f32 added;
    s32 h;
    s32 amp;
    s32 phase;
    s32 foam;

    for (i = 0; i < NumWaveZones; i++) {
        zone = &WaveZones[i];
        if (zone->currentWaveHeight < 1.0f || zone->maxX < patch->minX || zone->minX > patch->maxX || zone->maxZ < patch->minZ ||
            zone->minZ > patch->maxZ) {
            continue;
        }
        verts = patch->vertsCur;
        colors = (u8*)patch->colorsCur;
        for (row = 0; row < patch->gridDim; row++) {
            for (col = 0; col < patch->gridDim; col++) {
                v = &verts[col];
                c = &colors[col * 4];
                added = 0.0f;
                if (v->y < -5000.0f) {
                    continue;
                }
                if (zone->gridPadding != 0) {
                    h = WaveZone_SampleSimHeight(zone, v->x, v->z);
                    if (h > -5000) {
                        v->y += added = h;
                    }
                } else {
                    amp = WaveZone_SampleStaticGrid(zone, zone->cellAmplitudes, v->x, v->z, 0);
                    if (amp != 0) {
                        phase = zone->phaseIndex + WaveZone_SampleStaticGrid(zone, zone->cellPhaseOffsets, v->x, v->z, 1);
                        phase %= zone->gridIndexMaskMaybe;
                        if (phase < zone->patternOrLimit) {
                            v->y += added = zone->currentWaveHeight * ((1.0f / 1024) * amp * SinTable[(phase * 4) & 0xFFF]);
                        }
                    }
                }
                if ((zone->flags & 0x80) && added > 0.1f * zone->currentWaveHeight) {
                    foam = 255 - (s32)(255.0f * (added - 0.1f * zone->currentWaveHeight) / ((0.95f - 0.1f) * zone->currentWaveHeight));
                    foam = 255 - MAX_ZERO(foam);
                    c[0] = BRANCHLESS_MAX(c[0], foam);
                    c[1] = BRANCHLESS_MAX(c[1], foam);
                    c[2] = BRANCHLESS_MAX(c[2], foam);
                    foam >>= 1;
                    c[3] = BRANCHLESS_MAX(c[3], foam);
                }
            }
            verts += patch->gridDim;
            colors += patch->gridDim * 4;
        }
    }
}

// fabricated: the inline's result temp gives the frame slot of the original
static inline f32 InvSqrtf(f32 x) {
    return 1.0f / sqrtf(x);
}

// fabricated: OSAlloc is a macro, but each call of an inline leaves a 4-byte slot that the original's frame has.
// It takes a count and an element size, like calloc: with the byte size as its parameter, the five parameter
// variables hold the products and push the OSPanic message's address out of r22 (39 wrong lines to 70).
static inline void* WaveAlloc(s32 count, u32 size) {
    return OSAllocFromHeap(__OSCurrHeap, count * size);
}

// TODO: the 8 bytes above rings are unexplained: a `WavePatchRowSpan* span = &WavePatchRowSpans[i];` for the
// span loop's stores keeps a 4-byte slot there with the same code, but nothing was found for the other 4
// (PAD_STACK(8) after the declarations puts it under rings: 2 lines).
// The frame needs the six inline result temps of WaveAlloc and InvSqrtf under sqrtf's y at 0x28.
void WavePatchInit(s32 player, s32 numPatches) {
    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK
    s8 rings[48][48];
    s32 dim;
    s32 size;
    s32 j;
    s32 i;
    s32 row;
    s32 col;
    s32 ring;

    if (numPatches < 1) {
        numPatches = 1;
    } else if (numPatches > 4) {
        numPatches = 4;
    }
    NumWavePatches = numPatches;
    if (numPatches == 1) {
        size = 48;
    } else if (numPatches == 2) {
        size = 48;
    } else {
        size = 24;
    }
    dim = size & ~3;
    for (i = 0; i < NumWavePatches; i++) {
        WavePatchArray[i].gridDim = dim;
        WavePatchArray[i].numVerts = dim * dim;
        for (j = 0; j < 2; j++) {
            if (WavePatchArray[i].vertsBuf[j] == NULL) {
                WavePatchArray[i].vertsBuf[j] = WaveAlloc(WavePatchArray[i].numVerts, sizeof(Vec));
            }
            if (WavePatchArray[i].nbtBuf[j] == NULL) {
                WavePatchArray[i].nbtBuf[j] = WaveAlloc(WavePatchArray[i].numVerts, sizeof(Vec) * 3);
            }
            if (WavePatchArray[i].texBuf[j][0] == NULL) {
                WavePatchArray[i].texBuf[j][0] = WaveAlloc(WavePatchArray[i].numVerts, sizeof(f32) * 2);
            }
            if (WavePatchArray[i].texBuf[j][1] == NULL) {
                WavePatchArray[i].texBuf[j][1] = WaveAlloc(WavePatchArray[i].numVerts, sizeof(f32) * 2);
            }
            if (WavePatchArray[i].colorsBuf[j] == NULL) {
                WavePatchArray[i].colorsBuf[j] = WaveAlloc(WavePatchArray[i].numVerts, sizeof(u32));
            }
            if (WavePatchArray[i].vertsBuf[j] == NULL || WavePatchArray[i].nbtBuf[j] == NULL ||
                WavePatchArray[i].texBuf[j][0] == NULL || WavePatchArray[i].texBuf[j][1] == NULL ||
                WavePatchArray[i].colorsBuf[j] == NULL) {
                OSPanic(__FILE__, 2852, "WavePatchInit: error, cannot allocate memory!!\n");
            }
            memset(WavePatchArray[i].vertsBuf[j], 0, WavePatchArray[i].numVerts * sizeof(Vec));
            memset(WavePatchArray[i].nbtBuf[j], 0, WavePatchArray[i].numVerts * sizeof(Vec) * 3);
            memset(WavePatchArray[i].texBuf[j][0], 0, WavePatchArray[i].numVerts * sizeof(f32) * 2);
            memset(WavePatchArray[i].texBuf[j][1], 0, WavePatchArray[i].numVerts * sizeof(f32) * 2);
            memset(WavePatchArray[i].colorsBuf[j], 0, WavePatchArray[i].numVerts * sizeof(u32));
        }
    }
    for (i = 0; i < NumWavePatches; i++) {
        WavePatchArray[i].charaZ_64 = 0;
        WavePatchArray[i].charaX_64 = 0;
        WavePatchArray[i].gridDim = dim;
        WavePatchArray[i].numVerts = dim * dim;
        WavePatchArray[i].vertsCur = WavePatchArray[i].vertsBuf[0];
        WavePatchArray[i].nbtCur = WavePatchArray[i].nbtBuf[0];
        WavePatchArray[i].tex0Cur = WavePatchArray[i].texBuf[0][0];
        WavePatchArray[i].tex1Cur = WavePatchArray[i].texBuf[0][1];
        WavePatchArray[i].colorsCur = WavePatchArray[i].colorsBuf[0];
    }
    for (; i < 4; i++) {
        memset(&WavePatchArray[i], 0, sizeof(WavePatch));
    }

    // The rows of the circular footprint, mirrored around the middle
    for (i = dim / 2 - 1; i >= 0; i--) {
        s32 half = dim / 2;
        s32 dz = half - (i + 1);
        s32 w = 0.5 + sqrt_800118d0(half * half - dz * dz);

        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;
        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;
    }
    for (i = 0; i < NumWavePatches; i++) {
        for (j = 0; j < WavePatchArray[i].numVerts; j++) {
            WavePatchArray[i].vertsBuf[1][j].x = 0.0f;
            WavePatchArray[i].vertsBuf[0][j].x = 0.0f;
            WavePatchArray[i].vertsBuf[1][j].y = -10000.0f;
            WavePatchArray[i].vertsBuf[0][j].y = -10000.0f;
            WavePatchArray[i].vertsBuf[1][j].z = 0.0f;
            WavePatchArray[i].vertsBuf[0][j].z = 0.0f;
        }
    }

    // Number the 5 outer rings of the footprint, from 1 at the edge
    memset(rings, 0, sizeof(rings));
    for (row = 0; row < dim; row++) {
        for (col = WavePatchRowSpans[row].start + WavePatchRowSpans[row].width - 1; col >= WavePatchRowSpans[row].start; col--) {
            rings[row][col] = -1;
        }
    }
    for (ring = 0; ring < 5; ring++) {
        for (row = 0; row < dim; row++) {
            for (col = WavePatchRowSpans[row].start + WavePatchRowSpans[row].width - 1; col >= WavePatchRowSpans[row].start; col--) {
                if (rings[row][col] == -1) {
                    if (row == 0 || row == dim - 1 || col == 0 || col == dim - 1) {
                        rings[row][col] = ring + 1;
                    } else if (ring == rings[row - 1][col - 1] || ring == rings[row - 1][col] || ring == rings[row - 1][col + 1] ||
                               ring == rings[row][col - 1] || ring == rings[row][col + 1] || ring == rings[row + 1][col - 1] ||
                               ring == rings[row + 1][col] || ring == rings[row + 1][col + 1]) {
                        rings[row][col] = ring + 1;
                    }
                }
            }
        }
    }
    memset(WavePatchEdgeRings, -1, sizeof(WavePatchEdgeRings));
    WavePatchEdgeRings[0].count = 0;
    WavePatchEdgeRings[1].count = 0;
    WavePatchEdgeRings[2].count = 0;
    WavePatchEdgeRings[3].count = 0;
    WavePatchEdgeRings[4].count = 0;
    for (row = 0; row < dim; row++) {
        for (col = 0; col < dim; col++) {
            ring = rings[row][col] - 1;
            if (ring >= 0) {
                WavePatchEdgeRings[ring].verts[WavePatchEdgeRings[ring].count] = row * dim + col;
                WavePatchEdgeRings[ring].count++;
            }
        }
    }

    // 1 / the length of the normal (dx, 1, dz), with dx and dz in steps of 1/31
    for (row = 0; row < 64; row++) {
        for (col = 0; col < 64; col++) {
            NormalInvLengthTable[row * 64 + col] = InvSqrtf(1.0f + (col * col) / 961.0f + (row * row) / 961.0f);
        }
    }
    WavePatchRefractionTexCoordsFunPtr[0] = NULL;
    WavePatchRefractionTexCoordsFunPtr[1] = NULL;
    lbl_80397604[0] = lbl_803463C8[0];
    lbl_80397604[1] = lbl_803463C8[1];
    lbl_80397604[2] = lbl_803463C8[2];
    lbl_80397604[3] = lbl_803463C8[3];
    lbl_80397604[4] = lbl_803463C8[4];
    lbl_80397604[5] = lbl_803463C8[5];
    wavePatchCreateDL(dim);
}

void WaveFreeBuffers(void) {
    s32 i;
    s32 j;

    for (i = 0; i < NumWavePatches; i++) {
        for (j = 0; j < 2; j++) {
            if (WavePatchArray[i].vertsBuf[j] != NULL) {
                OSFree(WavePatchArray[i].vertsBuf[j]);
            }
            if (WavePatchArray[i].nbtBuf[j] != NULL) {
                OSFree(WavePatchArray[i].nbtBuf[j]);
            }
            if (WavePatchArray[i].texBuf[j][0] != NULL) {
                OSFree(WavePatchArray[i].texBuf[j][0]);
            }
            if (WavePatchArray[i].texBuf[j][1] != NULL) {
                OSFree(WavePatchArray[i].texBuf[j][1]);
            }
            WavePatchArray[i].vertsBuf[j] = NULL;
            WavePatchArray[i].nbtBuf[j] = NULL;
            WavePatchArray[i].texBuf[j][0] = NULL;
            WavePatchArray[i].texBuf[j][1] = NULL;
            if (WavePatchArray[i].colorsBuf[j] != NULL) {
                OSFree(WavePatchArray[i].colorsBuf[j]);
            }
            WavePatchArray[i].colorsBuf[j] = NULL;
        }
    }
    if (OceanSim.waveAmpTexPalette != NULL) {
        TEXReleasePalette(&OceanSim.waveAmpTexPalette);
        OceanSim.waveAmpTexPalette = NULL;
        OceanSim.waveAmpTexData = NULL;
    }
    if (WaterPatchDisplayListSize != NULL) {
        OSFree(WaterPatchDisplayListSize);
        WaterPatchDisplayListSize = NULL;
        WaterPatchDisplayList = 0;
    }
    if (WaveZoneCellPhaseOffsetsBuf != NULL) {
        OSFree(WaveZoneCellPhaseOffsetsBuf);
    }
    if (WaveZoneCellAmplitudesBuf != NULL) {
        OSFree(WaveZoneCellAmplitudesBuf);
    }
    if (WaveZoneCellsBuf != NULL) {
        OSFree(WaveZoneCellsBuf);
    }
    WaveZoneCellPhaseOffsetsBuf = NULL;
    WaveZoneCellAmplitudesBuf = NULL;
    WaveZoneCellsBuf = NULL;
}

void SetWavePatchPlayerPosMaybe(s32 player, f32 x, f32 z, f32 dirX, f32 dirZ) {
    if (player < 0) {
        player = 0;
    } else if (player >= NumWavePatches) {
        player = NumWavePatches - 1;
    }
    WavePatchArray[player].charaX_64 = (s32)x & ~0x3F;
    WavePatchArray[player].charaZ_64 = (s32)z & ~0x3F;
}

void UpdateWavePatches(void) {
    s32 i;
    s32 buf = GameStateFrameCounter & 1;
    WavePatch* patch;

    for (i = 0; i < NumWavePatches; i++) {
        WavePatchArray[i].vertsCur = WavePatchArray[i].vertsBuf[buf];
        WavePatchArray[i].nbtCur = WavePatchArray[i].nbtBuf[buf];
        WavePatchArray[i].tex0Cur = WavePatchArray[i].texBuf[buf][0];
        WavePatchArray[i].tex1Cur = WavePatchArray[i].texBuf[buf][1];
        WavePatchArray[i].colorsCur = WavePatchArray[i].colorsBuf[buf];
    }
    for (i = 0; i < NumWavePatches; i++) {
        patch = &WavePatchArray[i];
        CurWavePatchCamera = &Cameras[i];
        WavePatchProjMtx = Cameras[i].projMtx;
        PlayerWindowToRender = i;
        WavePatchViewMtx = Cameras[i].viewMtxMaybe;
        BuildWavePatchGrid(patch, (s16)i);
        WavePatch_AddOceanHeights(patch);
        WavePatch_ApplyWaveZones(patch);
        WavePatch_ComputeNormals(patch);
        WavePatch_FadeEdgeRingsMaybe(patch);
        if (WavePatchRefractionTexCoordsFunPtr[0] != NULL) {
            WavePatchRefractionTexCoordsFunPtr[0](patch);
        }
        if (WavePatchRefractionTexCoordsFunPtr[1] != NULL) {
            WavePatchRefractionTexCoordsFunPtr[1](patch);
        }
    }
    PlayerWindowToRender = 0;
    for (i = 0; i < NumWavePatches; i++) {
        DCStoreRangeNoSync(WavePatchArray[i].vertsCur, WavePatchArray[i].numVerts * sizeof(Vec));
        DCStoreRangeNoSync(WavePatchArray[i].nbtCur, WavePatchArray[i].numVerts * sizeof(Vec) * 3);
        DCStoreRangeNoSync(WavePatchArray[i].tex0Cur, WavePatchArray[i].numVerts * sizeof(f32) * 2);
        DCStoreRangeNoSync(WavePatchArray[i].tex1Cur, WavePatchArray[i].numVerts * sizeof(f32) * 2);
        DCStoreRangeNoSync(WavePatchArray[i].colorsCur, WavePatchArray[i].numVerts * sizeof(u32));
    }
}

void DrawWater(s32 index) {
    s32 window;
    s32 stage;
    Vec top;
    Vec pos;

    if (index < 0) {
        index = 0;
    } else if (index >= NumWavePatches) {
        index = NumWavePatches - 1;
    }
    window = index;
    if (IsDrawingWaterHeightmap) {
        SetupWaterHeightmapDraw();
    } else {
        SetupWaterSurfaceDraw();
    }
    GXClearVtxDesc();
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
    GXSetArray(GX_VA_POS, WavePatchArray[window].vertsCur, sizeof(Vec));
    GXSetVtxDesc(GX_VA_POS, GX_INDEX16);
    if (IsDrawingWaterHeightmap) {
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
        GXSetArray(GX_VA_TEX0, WavePatchArray[window].tex0Cur, sizeof(f32) * 2);
        GXSetVtxDesc(GX_VA_TEX0, GX_INDEX16);
    } else {
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
        GXSetArray(GX_VA_CLR0, WavePatchArray[window].colorsCur, sizeof(u32));
        GXSetVtxDesc(GX_VA_CLR0, GX_INDEX16);
        if (WaterBumpMappingEnabled) {
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_NBT, GX_NRM_NBT, GX_F32, 0);
            GXSetArray(GX_VA_NBT, WavePatchArray[window].nbtCur, sizeof(Vec) * 3);
            GXSetVtxDesc(GX_VA_NBT, GX_INDEX16);
        } else {
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_NBT, GX_NRM_XYZ, GX_F32, 0);
            GXSetArray(GX_VA_NRM, WavePatchArray[window].nbtCur, sizeof(Vec) * 3);
            GXSetVtxDesc(GX_VA_NRM, GX_INDEX16);
        }
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
        GXSetArray(GX_VA_TEX0, WavePatchArray[window].tex0Cur, sizeof(f32) * 2);
        GXSetVtxDesc(GX_VA_TEX0, GX_INDEX16);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX1, GX_TEX_ST, GX_F32, 0);
        GXSetArray(GX_VA_TEX1, WavePatchArray[window].tex1Cur, sizeof(f32) * 2);
        GXSetVtxDesc(GX_VA_TEX1, GX_INDEX16);
    }
    if (IsDrawingWaterHeightmap) {
        DrawWavePatchGridStrips(window);
    } else {
        GXCallDisplayList(WaterPatchDisplayListSize, WaterPatchDisplayList);
    }
    for (stage = GX_TEVSTAGE0; stage < GX_TEVSTAGE8; stage++) {
        GXSetTevOrder(stage, stage, stage, GX_COLOR0A0);
        GXSetTevDirect(stage);
    }
    for (stage = GX_TEVSTAGE8; stage < GX_MAX_TEVSTAGE; stage++) {
        GXSetTevOrder(stage, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR_NULL);
        GXSetTevDirect(stage);
    }
    GXSetNumIndStages(0);
    GXSetChanCtrl(GX_COLOR0, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_CLAMP, GX_AF_NONE);
    GXSetChanCtrl(GX_ALPHA0, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_CLAMP, GX_AF_NONE);
    if (NumHumanPlayers != 1 || CurWeatherParams->jetSkiReflectionAlpha == 0 || IsDrawingWaterHeightmap ||
        JetSkiLodPerWindow[PlayerWindowToRender][PlayerWindowToRender] == -1 || NextGameState == 9) {
        return;
    }
    SetupJetSkiShadowDraw();
    pos.x = JetSkis[PlayerWindowToRender].position.x;
    pos.y = 20.0f + JetSkis[PlayerWindowToRender].position.y;
    pos.z = JetSkis[PlayerWindowToRender].position.z;
    top.x = pos.x;
    top.y = 50.0f + pos.y;
    top.z = pos.z;
    DrawJetSkiShadow(window, &JetSkiShadowTexObj[PlayerWindowToRender], &top, &pos,
                     JetSkiLodPerWindow[PlayerWindowToRender][PlayerWindowToRender] % 4 != 2);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_TEXMTX0, GX_FALSE, GX_PTIDENTITY);
    GXSetTexCoordGen2(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_TEX1, GX_TEXMTX1, GX_FALSE, GX_PTIDENTITY);
    GXSetTexCoordGen2(GX_TEXCOORD2, GX_TG_MTX2x4, GX_TG_TEX2, GX_TEXMTX2, GX_FALSE, GX_PTIDENTITY);
    GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR_NULL);
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetZCompLoc(GX_TRUE);
}

// Each vertex is 5 indices: position, normal, color, texcoord 0 and 1
static void wavePatchCreateDL(s32 dim) {
    s32 size;
    s32 row;
    s32 r;
    s32 i0;
    s32 i1;
    s32 j;

    for (row = size = 0; row < dim; row++) {
        size += WavePatchRowSpans[row].width * 20 + 32;
    }
    size = OSRoundUp32B(size);
    if (WaterPatchDisplayListSize != NULL) {
        return;
    }
    if ((WaterPatchDisplayListSize = OSAlloc(size)) == NULL) {
        OSPanic(__FILE__, 3824, "wavePatchCreateDL: error, cannot allocate memory for display list\n");
    }
    DCInvalidateRange(WaterPatchDisplayListSize, size);
    GXBeginDisplayList(WaterPatchDisplayListSize, size);
    for (row = 0; row < dim / 2; row++) {
        i0 = WavePatchRowSpans[row].start + row * dim;
        i1 = i0 + dim;
        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, WavePatchRowSpans[row].width * 2);
        for (j = 0; j < WavePatchRowSpans[row].width; j++) {
            GXPosition1x16(i0 + j);
            GXNormal1x16(i0 + j);
            GXColor1x16(i0 + j);
            GXTexCoord1x16(i0 + j);
            GXTexCoord1x16(i0 + j);
            GXPosition1x16(i1 + j);
            GXNormal1x16(i1 + j);
            GXColor1x16(i1 + j);
            GXTexCoord1x16(i1 + j);
            GXTexCoord1x16(i1 + j);
        }
        if (row != dim / 2 - 1) {
            r = dim - row - 1;
            i0 = WavePatchRowSpans[r].start + r * dim;
            i1 = i0 - dim;
            GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, WavePatchRowSpans[r].width * 2);
            for (j = 0; j < WavePatchRowSpans[r].width; j++) {
                GXPosition1x16(i1 + j);
                GXNormal1x16(i1 + j);
                GXColor1x16(i1 + j);
                GXTexCoord1x16(i1 + j);
                GXTexCoord1x16(i1 + j);
                GXPosition1x16(i0 + j);
                GXNormal1x16(i0 + j);
                GXColor1x16(i0 + j);
                GXTexCoord1x16(i0 + j);
                GXTexCoord1x16(i0 + j);
            }
        }
    }
    WaterPatchDisplayList = GXEndDisplayList();
}

static void DrawWavePatchGridStrips(s32 index) {
    s32 dim;
    s32 row;
    s32 r;
    s32 i0;
    s32 i1;
    s32 j;

    dim = WavePatchArray[index].gridDim;
    for (row = 0; row < dim - 1; row++) {
        r = row > dim / 2 ? row + 1 : row;
        i0 = WavePatchRowSpans[r].start + row * dim;
        i1 = i0 + dim;
        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, WavePatchRowSpans[r].width * 2);
        for (j = 0; j < WavePatchRowSpans[r].width; j++) {
            GXPosition1x16(i0 + j);
            GXTexCoord1x16(i0 + j);
            GXPosition1x16(i1 + j);
            GXTexCoord1x16(i1 + j);
        }
    }
}

static void WavePatch_FadeEdgeRingsMaybe(WavePatch* patch) {
    s32 i;
    s32 ring;
    s32 v;
    f32 scale;
    Vec* verts = patch->vertsCur;
    Vec* nbt = patch->nbtCur;
    u32* colors = patch->colorsCur;

    for (ring = 0; ring < 5; ring++) {
        scale = 1.0f + 0.25f * (5 - ring);
        for (i = 0; i < WavePatchEdgeRings[ring].count; i++) {
            v = WavePatchEdgeRings[ring].verts[i];
            if (ring < 2) {
                if (ring == 0) {
                    verts[v].x = patch->projCenterX + 4.0f * (verts[v].x - patch->projCenterX);
                    verts[v].z = patch->projCenterZ + 4.0f * (verts[v].z - patch->projCenterZ);
                } else {
                    verts[v].x = patch->projCenterX + scale * (verts[v].x - patch->projCenterX);
                    verts[v].z = patch->projCenterZ + scale * (verts[v].z - patch->projCenterZ);
                }
                verts[v].y = CurrentWaterLevel;
                nbt[v * 3].x = 0.0f;
                nbt[v * 3].y = 1.0f;
                nbt[v * 3].z = 0.0f;
                colors[v] = 0;
            } else {
                verts[v].x = patch->projCenterX + scale * (verts[v].x - patch->projCenterX);
                verts[v].z = patch->projCenterZ + scale * (verts[v].z - patch->projCenterZ);
                verts[v].y = CurrentWaterLevel + (ring - 1) * (verts[v].y - CurrentWaterLevel) / 4;
            }
        }
    }
}

static void WavePatch_ComputeNormals(WavePatch* patch) {
    Vec* nrm;
    s32 col;
    s32 row;
    Vec* verts;
    Vec* n;
    s32 end;
    s32 i;
    s32 start;
    s32 ix;
    s32 iz;
    f32 dx;
    f32 dz;
    f32 scale;
    s32 dim = patch->gridDim;

    for (row = 1; row < patch->gridDim - 1; row++) {
        i = row * patch->gridDim;
        start = WavePatchRowSpans[row].start + 1;
        end = start + WavePatchRowSpans[row].width - 2;
        verts = &patch->vertsCur[i];
        n = &patch->nbtCur[i * 3];
        nrm = &n[start * 3];
        for (col = start; col < end; col++, nrm += 3) {
            dx = 0.5f * (verts[col - 1].y - verts[col + 1].y) / 64.0f;
            dz = 0.5f * (verts[col - dim].y - verts[col + dim].y) / 64.0f;
            ix = 31.0f * dx;
            iz = 31.0f * dz;
            ix = ABS(ix);
            iz = ABS(iz);
            ix = CLAMP_MAX(ix, 63);
            iz = CLAMP_MAX(iz, 63);
            scale = NormalInvLengthTable[(iz << 6) + ix];
            nrm->x = scale * dx;
            nrm->y = scale;
            nrm->z = scale * dz;
        }
    }
}

// Centers the wave patch on the sea in front of the camera, and lays its vertices on a disc that gets
// sparser away from the center
// The row loop's three pairs of offset locals (vx/vz, ix/iz, offX/offZ in the inner loop's block) and the order
// of the declarations come from the colouring only (mwcc_explain); the names are ours.
// The point straight ahead is computed into dx/dz and made relative in place (dx -= centerX) before blend: that
// keeps the expression propagation from moving it into the lerp, so blend's temps are made after the reads of fwd.
// z = startZ + (row << 6) in the body steps z before row as in the original (a z += 64 in the for comes after it).
// The prototype has no parameters because the caller passes an s16 (its extsh is in r4) that the definition
// doesn't take: a register parameter would keep a frame slot, and the original has none.
// The thresholds are named locals because the original negates them with fneg at run time: copy propagation
// puts the constant in after the front end has folded the literals, and the IR folds `straightDown -
// blendStart` but not a float negation (`-0.95f`, `-(0.95f)`, `0.0f - 0.95f` fold, `-y < 0.95f` negates y).
// TODO: the frame has two placeholders: 24 bytes declared between dir and fwd, and 8 bytes in up's block made
// after up (PAD_STACK). A named f32 local whose reads are all propagated keeps a 4-byte slot (the thresholds do):
// `f32 camX = camPos.x; f32 camZ = camPos.z;` at the top of the dir.y block, read only in the first center
// point, fill the 8 bytes exactly with the same code, but the blend block would still read camPos.x directly.
static void BuildWavePatchGrid(WavePatch* patch) {
    f32 halfFov;
    f32 c;
    f32 straightDown = 0.95f;
    f32 blendStart = 0.1f;
    f32 farStart = 0.75f;
    Vec dir;
    u8 _[24]; // TODO: unexplained frame space, like PAD_STACK
    Vec fwd;
    f32 d;
    f32 h;
    f32 t;
    f32 centerX;
    f32 centerZ;
    f32 tanHalfFov;
    f32 blend;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 dist;
    s32 half;
    s32 col;
    s32 row;
    s32 startX;
    s32 x;
    Vec* verts;
    s32 end;
    s32 start;
    s32 z;
    s32 startZ;
    Vec* v;
    s32 ix;
    s32 iz;
    s32 vx;
    s32 vz;
    f32 scale;

    dist = 1.0f;
    patch->projCenterX = patch->gridCenterX = CurWavePatchCamera->camPos.x;
    patch->projCenterZ = patch->gridCenterZ = CurWavePatchCamera->camPos.z;
    halfFov = PI * CurWavePatchCamera->currentFov / 360.0f;
    c = cosf(halfFov);
    tanHalfFov = sinf(halfFov) / c;
    if (CurWavePatchCamera->camForward.y > -straightDown) {
        Vec up = { 0.0f, 1.0f, 0.0f };

        PAD_STACK(8);

        fwd.x = CurWavePatchCamera->camForward.x;
        fwd.y = CurWavePatchCamera->camForward.y;
        fwd.z = CurWavePatchCamera->camForward.z;
        d = PSVECDotProduct(&fwd, &up);
        up.x -= d * fwd.x;
        up.y -= d * fwd.y;
        up.z -= d * fwd.z;
        PSVECNormalize(&up, &up);
        // The direction to the bottom edge of the view
        if (NumHumanPlayers > 2) {
            dir.x = fwd.x - up.x * tanHalfFov;
            dir.y = fwd.y - up.y * tanHalfFov;
            dir.z = fwd.z - up.z * tanHalfFov;
        } else {
            dir.x = fwd.x - 0.8f * (up.x * tanHalfFov);
            dir.y = fwd.y - 0.8f * (up.y * tanHalfFov);
            dir.z = fwd.z - 0.8f * (up.z * tanHalfFov);
        }
        if (dir.y < -0.05f) {
            h = CurWavePatchCamera->camPos.y - CurrentWaterLevel;
            blend = 0.0f;
            t = h / -dir.y;
            centerX = CurWavePatchCamera->camPos.x + t * dir.x;
            centerZ = CurWavePatchCamera->camPos.z + t * dir.z;
            if (CurWavePatchCamera->camForward.y < -blendStart) {
                // Move the center toward the point straight ahead as the camera looks down
                t = h / -fwd.y;
                dx = CurWavePatchCamera->camPos.x + t * fwd.x;
                dz = CurWavePatchCamera->camPos.z + t * fwd.z;
                dx -= centerX;
                dz -= centerZ;
                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - blendStart);
                blend = blend * blend;
                centerX += blend * dx;
                centerZ += blend * dz;
            }
            fwd.y = 0.0f;
            PSVECNormalize(&fwd, &fwd);
            dx = CurWavePatchCamera->camPos.x - centerX;
            dy = CurWavePatchCamera->camPos.y - CurrentWaterLevel;
            dz = CurWavePatchCamera->camPos.z - centerZ;
            d = sqrtf(dx * dx + dy * dy + dz * dz);
            dist = d / 400.0f;
            dist *= 1.0f - 0.5f * blend;
            patch->projCenterX = centerX;
            patch->projCenterZ = centerZ;
            t = 1.0f - blend;
            patch->gridCenterX = patch->projCenterX + 0.3f * (64.0f * (patch->gridDim * (fwd.x * t)));
            patch->gridCenterZ = patch->projCenterZ + 0.3f * (64.0f * (patch->gridDim * (fwd.z * t)));
        }
    } else {
        t = (CurWavePatchCamera->camPos.y - CurrentWaterLevel) / -CurWavePatchCamera->camForward.y;
        patch->projCenterX = patch->gridCenterX = CurWavePatchCamera->camPos.x + t * CurWavePatchCamera->camForward.x;
        patch->projCenterZ = patch->gridCenterZ = CurWavePatchCamera->camPos.z + t * CurWavePatchCamera->camForward.z;
        dx = CurWavePatchCamera->camPos.x - patch->projCenterX;
        dy = CurWavePatchCamera->camPos.y - CurrentWaterLevel;
        dz = CurWavePatchCamera->camPos.z - patch->projCenterZ;
        dist = 0.5f * sqrtf(dx * dx + dy * dy + dz * dz) / 400.0f;
    }
    if (dist < 0.125f) {
        dist = 0.125f;
    } else if (dist > 4.0f) {
        dist = 4.0f;
    }
    if (NumHumanPlayers > 2) {
        dist *= 2.0f;
    }
    WavePatchScaleNear = dist * tanHalfFov / 0.75f;
    WavePatchScaleFar = 2.0f * dist * tanHalfFov / 0.75f;
    WavePatchNearDist = 0.0f;
    WavePatchFarDist = 1000.0f;
    if (CurWavePatchCamera->camForward.y < -farStart) {
        t = (-CurWavePatchCamera->camForward.y - farStart) / (straightDown - farStart);
        t = t > 1.0f ? 1.0 : t * t;
        WavePatchScaleFar += t * (WavePatchScaleNear - WavePatchScaleFar);
    }
    WavePatchFarDistSq = 1000000.0f;
    WavePatchNearDistSq = 0.0f;
    WavePatchScaleSlope = (WavePatchScaleFar - WavePatchScaleNear) / 1000000.0f;
    half = (patch->gridDim / 2) << 6;
    startX = patch->gridCenterX - half;
    startZ = patch->gridCenterZ - half;
    patch->minX = patch->maxX = patch->projCenterX;
    patch->minZ = patch->maxZ = patch->projCenterZ;
    for (row = 0; row < patch->gridDim; row++) {
        start = WavePatchRowSpans[row].start;
        end = start + WavePatchRowSpans[row].width;
        col = start;
        x = startX + (col << 6);
        z = startZ + (row << 6);
        verts = &patch->vertsCur[row * patch->gridDim];
        verts[col].y = 0.0f;
        vx = x - patch->projCenterX;
        vz = z - patch->projCenterZ;
        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);
        verts[col].x = patch->projCenterX + vx * scale;
        verts[col].z = patch->projCenterZ + vz * scale;
        ix = verts[col].x;
        iz = verts[col].z;
        patch->minX = GROW_MIN(patch->minX, ix);
        patch->maxX = GROW_MAX(patch->maxX, ix);
        patch->minZ = GROW_MIN(patch->minZ, iz);
        patch->maxZ = GROW_MAX(patch->maxZ, iz);
        for (col++, x += 64; col < end; col++, x += 64) {
            s32 offX;
            s32 offZ;

            v = &verts[col];
            v->y = 0.0f;
            offX = x - patch->projCenterX;
            offZ = z - patch->projCenterZ;
            scale = WavePatchScaleNear + WavePatchScaleSlope * (offX * offX + offZ * offZ);
            v->x = patch->projCenterX + offX * scale;
            v->z = patch->projCenterZ + offZ * scale;
        }
        v = &verts[col - 1];
        ix = v->x;
        iz = v->z;
        patch->minX = GROW_MIN(patch->minX, ix);
        patch->maxX = GROW_MAX(patch->maxX, ix);
        patch->minZ = GROW_MIN(patch->minZ, iz);
        patch->maxZ = GROW_MAX(patch->maxZ, iz);
    }
}

s32 GetWaveHeightAt_OverlappingZones(s32 x, s32 z) {
    s32 cellX;
    s32 worldX;
    s32 worldZ;
    s32 cellZ;
    s32 fracX;
    s32 fracZ;
    s32 invFracX;
    s32 invFracZ;
    s32 h;
    s32 dx;
    s32 dz;
    s32 cell0;
    s32 cell1;
    s32 cell2;
    s32 cell3;
    s32 i;
    s32 amp;
    s32 phase;
    s32 count;
    WaveCell* grid;
    WaveZone* zone;

    cellX = x >> OceanSim.cellSizeLog2;
    cellZ = z >> OceanSim.cellSizeLog2;
    fracX = x & OceanSim.cellMask;
    fracZ = z & OceanSim.cellMask;
    h = (OceanSim.cellSize - fracZ) * ((OceanSim.cellSize - fracX) * OceanSim.grid[OCEAN_CELL(cellX, cellZ)].height);
    h += (OceanSim.cellSize - fracZ) * (fracX * OceanSim.grid[OCEAN_CELL(cellX + 1, cellZ)].height);
    h += fracZ * ((OceanSim.cellSize - fracX) * OceanSim.grid[OCEAN_CELL(cellX, cellZ + 1)].height);
    h += fracZ * (fracX * OceanSim.grid[OCEAN_CELL(cellX + 1, cellZ + 1)].height);
    if (OceanSim.waveAmpTexData != NULL) {
        worldX = x;
        worldZ = z;
        x = (CourseMapTexelsPerUnitX * (x + CourseMapOffsetX)) >> 12;
        z = (CourseMapTexelsPerUnitZ * (z + CourseMapOffsetZ)) >> 12;
        x = MAX_ZERO(x);
        x = CLAMP_MAX(x, CourseMapWidth - 1);
        z = MAX_ZERO(z);
        z = CLAMP_MAX(z, CourseMapHeight - 1);
        h = h * WaveAmpAt(x, z) >> 4;
        x = worldX;
        z = worldZ;
    }
    BaseWaveHeightMaybe = (f32)h / (f32)((OceanSim.cellSize * OceanSim.cellSize) << 6);

    if (NumHumanPlayers == 1) {
        dx = JetSkiWakeArray.state.smoothX[0] - x;
        dz = JetSkiWakeArray.state.smoothZ[0] - z;
        if (dx * dx + dz * dz > 0x400000) {
            JetSkiWakeHeightMaybe = 0;
        } else {
            cellX = x >> 5;
            cellZ = z >> 5;
            fracX = x & 0x1F;
            fracZ = z & 0x1F;
            invFracX = 32 - fracX;
            invFracZ = 32 - fracZ;
            h = invFracZ * (invFracX * JetSkiWakeArray.cells[((cellZ & 0xFF) << 8) + (cellX & 0xFF)].height);
            h += invFracZ * (fracX * JetSkiWakeArray.cells[((cellZ & 0xFF) << 8) + ((cellX + 1) & 0xFF)].height);
            h += fracZ * (invFracX * JetSkiWakeArray.cells[(((cellZ + 1) & 0xFF) << 8) + (cellX & 0xFF)].height);
            h += fracZ * (fracX * JetSkiWakeArray.cells[(((cellZ + 1) & 0xFF) << 8) + ((cellX + 1) & 0xFF)].height);
            h = 0x300000 - h;
            JetSkiWakeHeightMaybe = (0x300000 - MAX_ZERO(h)) / 262144.0f;
        }
    } else {
        cellX = x >> 5;
        cellZ = z >> 5;
        fracX = x & 0x1F;
        fracZ = z & 0x1F;
        invFracX = 32 - fracX;
        invFracZ = 32 - fracZ;
        cell0 = ((cellZ & JetSkiWakeArray.state.gridMask) << JetSkiWakeArray.state.gridSizeLog2) + (cellX & JetSkiWakeArray.state.gridMask);
        cell1 = ((cellZ & JetSkiWakeArray.state.gridMask) << JetSkiWakeArray.state.gridSizeLog2) + ((cellX + 1) & JetSkiWakeArray.state.gridMask);
        cell2 = (((cellZ + 1) & JetSkiWakeArray.state.gridMask) << JetSkiWakeArray.state.gridSizeLog2) + (cellX & JetSkiWakeArray.state.gridMask);
        cell3 = (((cellZ + 1) & JetSkiWakeArray.state.gridMask) << JetSkiWakeArray.state.gridSizeLog2) + ((cellX + 1) & JetSkiWakeArray.state.gridMask);
        for (i = JetSkiWakeHeightMaybe = 0; i < NumHumanPlayers; i++) {
            dx = JetSkiWakeArray.state.smoothX[i] - x;
            dz = JetSkiWakeArray.state.smoothZ[i] - z;
            grid = JetSkiWakeArray.state.grid[i];
            if (dx * dx + dz * dz <= 0x400000) {
                h = invFracZ * (invFracX * grid[cell0].height);
                h += invFracZ * (fracX * grid[cell1].height);
                h += fracZ * (invFracX * grid[cell2].height);
                h += fracZ * (fracX * grid[cell3].height);
                JetSkiWakeHeightMaybe += h / 1024.0f;
            }
        }
        JetSkiWakeHeightMaybe >>= 8;
        JetSkiWakeHeightMaybe = 12 - MAX_ZERO(12 - JetSkiWakeHeightMaybe);
    }

    WaveZoneAndWakeHeightMaybe = 0;
    for (i = count = 0; i < NumWaveZones; i++) {
        zone = &WaveZones[i];
        if (zone->gridPadding != 0) {
            h = WaveZone_SampleSimHeight(zone, x, z);
            if (h > -5000) {
                count++;
                WaveZoneAndWakeHeightMaybe += h;
                if (count > zone->overlapCount) {
                    break;
                }
            }
        } else {
            amp = WaveZone_SampleStaticGrid(zone, zone->cellAmplitudes, x, z, 0);
            if (amp != 0) {
                phase = zone->phaseIndex + WaveZone_SampleStaticGrid(zone, zone->cellPhaseOffsets, x, z, 1);
                phase %= zone->gridIndexMaskMaybe;
                if (phase < zone->patternOrLimit) {
                    WaveZoneAndWakeHeightMaybe += zone->currentWaveHeight * ((1.0f / 1024) * amp * SinTable[(phase * 4) & 0xFFF]);
                }
                count++;
                if (count > zone->overlapCount) {
                    break;
                }
            }
        }
    }
    WaveZoneAndWakeHeightMaybe += GetWakeHeightAt(x, z);
    return BaseWaveHeightMaybe + JetSkiWakeHeightMaybe + WaveZoneAndWakeHeightMaybe;
}

s32 GetWaveHeightAt_SingleZone(s32 x, s32 z) {
    s32 cellX;
    s32 worldX;
    s32 worldZ;
    s32 cellZ;
    s32 fracX;
    s32 fracZ;
    s32 invFracX;
    s32 invFracZ;
    s32 h;
    s32 dx;
    s32 dz;
    s32 cell0;
    s32 cell1;
    s32 cell2;
    s32 cell3;
    s32 i;
    s32 amp;
    s32 phase;
    WaveCell* grid;
    WaveZone* zone;

    cellX = x >> OceanSim.cellSizeLog2;
    cellZ = z >> OceanSim.cellSizeLog2;
    fracX = x & OceanSim.cellMask;
    fracZ = z & OceanSim.cellMask;
    h = (OceanSim.cellSize - fracZ) * ((OceanSim.cellSize - fracX) * OceanSim.grid[OCEAN_CELL(cellX, cellZ)].height);
    h += (OceanSim.cellSize - fracZ) * (fracX * OceanSim.grid[OCEAN_CELL(cellX + 1, cellZ)].height);
    h += fracZ * ((OceanSim.cellSize - fracX) * OceanSim.grid[OCEAN_CELL(cellX, cellZ + 1)].height);
    h += fracZ * (fracX * OceanSim.grid[OCEAN_CELL(cellX + 1, cellZ + 1)].height);
    if (OceanSim.waveAmpTexData != NULL) {
        worldX = x;
        worldZ = z;
        x = (CourseMapTexelsPerUnitX * (x + CourseMapOffsetX)) >> 12;
        z = (CourseMapTexelsPerUnitZ * (z + CourseMapOffsetZ)) >> 12;
        x = MAX_ZERO(x);
        x = CLAMP_MAX(x, CourseMapWidth - 1);
        z = MAX_ZERO(z);
        z = CLAMP_MAX(z, CourseMapHeight - 1);
        h = h * WaveAmpAt(x, z) >> 4;
        x = worldX;
        z = worldZ;
    }
    BaseWaveHeightMaybe = (f32)h / (f32)((OceanSim.cellSize * OceanSim.cellSize) << 6);

    if (NumHumanPlayers == 1) {
        dx = JetSkiWakeArray.state.smoothX[0] - x;
        dz = JetSkiWakeArray.state.smoothZ[0] - z;
        if (dx * dx + dz * dz > 0x400000) {
            JetSkiWakeHeightMaybe = 0;
        } else {
            cellX = x >> 5;
            cellZ = z >> 5;
            fracX = x & 0x1F;
            fracZ = z & 0x1F;
            invFracX = 32 - fracX;
            invFracZ = 32 - fracZ;
            h = invFracZ * (invFracX * JetSkiWakeArray.cells[((cellZ & 0xFF) << 8) + (cellX & 0xFF)].height);
            h += invFracZ * (fracX * JetSkiWakeArray.cells[((cellZ & 0xFF) << 8) + ((cellX + 1) & 0xFF)].height);
            h += fracZ * (invFracX * JetSkiWakeArray.cells[(((cellZ + 1) & 0xFF) << 8) + (cellX & 0xFF)].height);
            h += fracZ * (fracX * JetSkiWakeArray.cells[(((cellZ + 1) & 0xFF) << 8) + ((cellX + 1) & 0xFF)].height);
            h = 0x300000 - h;
            JetSkiWakeHeightMaybe = (0x300000 - MAX_ZERO(h)) / 262144.0f;
        }
    } else {
        cellX = x >> 5;
        cellZ = z >> 5;
        fracX = x & 0x1F;
        fracZ = z & 0x1F;
        invFracX = 32 - fracX;
        invFracZ = 32 - fracZ;
        cell0 = ((cellZ & JetSkiWakeArray.state.gridMask) << JetSkiWakeArray.state.gridSizeLog2) + (cellX & JetSkiWakeArray.state.gridMask);
        cell1 = ((cellZ & JetSkiWakeArray.state.gridMask) << JetSkiWakeArray.state.gridSizeLog2) + ((cellX + 1) & JetSkiWakeArray.state.gridMask);
        cell2 = (((cellZ + 1) & JetSkiWakeArray.state.gridMask) << JetSkiWakeArray.state.gridSizeLog2) + (cellX & JetSkiWakeArray.state.gridMask);
        cell3 = (((cellZ + 1) & JetSkiWakeArray.state.gridMask) << JetSkiWakeArray.state.gridSizeLog2) + ((cellX + 1) & JetSkiWakeArray.state.gridMask);
        for (i = JetSkiWakeHeightMaybe = 0; i < NumHumanPlayers; i++) {
            dx = JetSkiWakeArray.state.smoothX[i] - x;
            dz = JetSkiWakeArray.state.smoothZ[i] - z;
            grid = JetSkiWakeArray.state.grid[i];
            if (dx * dx + dz * dz <= 0x400000) {
                h = invFracZ * (invFracX * grid[cell0].height);
                h += invFracZ * (fracX * grid[cell1].height);
                h += fracZ * (invFracX * grid[cell2].height);
                h += fracZ * (fracX * grid[cell3].height);
                JetSkiWakeHeightMaybe += h / 1024.0f;
            }
        }
        JetSkiWakeHeightMaybe >>= 8;
        JetSkiWakeHeightMaybe = 12 - MAX_ZERO(12 - JetSkiWakeHeightMaybe);
    }

    WaveZoneAndWakeHeightMaybe = 0;
    for (i = LastWaveZoneIndex; i < NumWaveZones; i++) {
        zone = &WaveZones[i];
        if (zone->gridPadding != 0) {
            h = WaveZone_SampleSimHeight(zone, x, z);
            if (h > -5000) {
                WaveZoneAndWakeHeightMaybe = h;
                LastWaveZoneIndex = i;
                break;
            }
        } else {
            amp = WaveZone_SampleStaticGrid(zone, zone->cellAmplitudes, x, z, 0);
            if (amp != 0) {
                phase = zone->phaseIndex + WaveZone_SampleStaticGrid(zone, zone->cellPhaseOffsets, x, z, 1);
                phase %= zone->gridIndexMaskMaybe;
                if (phase < zone->patternOrLimit) {
                    WaveZoneAndWakeHeightMaybe = zone->currentWaveHeight * ((1.0f / 1024) * amp * SinTable[(phase * 4) & 0xFFF]);
                }
                LastWaveZoneIndex = i;
                break;
            }
        }
    }
    if (i != LastWaveZoneIndex) {
        for (i = 0; i < LastWaveZoneIndex; i++) {
            zone = &WaveZones[i];
            if (zone->gridPadding != 0) {
                h = WaveZone_SampleSimHeight(zone, x, z);
                if (h > -5000) {
                    WaveZoneAndWakeHeightMaybe = h;
                    LastWaveZoneIndex = i;
                    break;
                }
            } else {
                amp = WaveZone_SampleStaticGrid(zone, zone->cellAmplitudes, x, z, 0);
                if (amp != 0) {
                    phase = zone->phaseIndex + WaveZone_SampleStaticGrid(zone, zone->cellPhaseOffsets, x, z, 1);
                    phase %= zone->gridIndexMaskMaybe;
                    if (phase < zone->patternOrLimit) {
                        WaveZoneAndWakeHeightMaybe = zone->currentWaveHeight * ((1.0f / 1024) * amp * SinTable[(phase * 4) & 0xFFF]);
                    }
                    LastWaveZoneIndex = i;
                    break;
                }
            }
        }
    }
    WaveZoneAndWakeHeightMaybe += GetWakeHeightAt(x, z);
    return BaseWaveHeightMaybe + JetSkiWakeHeightMaybe + WaveZoneAndWakeHeightMaybe;
}

void WaveLoadTPL(TEXPalettePtr* pal, char* path) {
    DVDFileInfo info;
    s32 length;

    if (pal == NULL || path == NULL) {
        OSPanic(__FILE__, 5462, "WaveLoadTPL: error, invalid parameters\n");
    }
    if (strstr(path, ".cmp") != NULL) {
        LoaderAddFile(path, (void**)pal, NULL, 0);
        while (!LoaderIsQueueEmpty()) {
            HandleDiscError();
            VIWaitForRetrace();
        }
        UnpackTexPalette(*pal);
        return;
    }
    if (!DVDOpen(path, &info)) {
        OSReport("WaveLoadTPL: error, cannot open %s\n", path);
        OSPanic(__FILE__, 5508, "");
    }
    length = info.length;
    if ((*pal = OSAlloc(length)) == NULL) {
        OSReport("WaveLoadTPL: error, cannot allocate memory for %s\n", path);
        OSPanic(__FILE__, 5518, "");
    }
    if (!DVDReadAsyncPrio(&info, *pal, length, 0, NULL, 2)) {
        OSReport("WaveLoadTPL: error, cannot read from %s\n", path);
        OSPanic(__FILE__, 5525, "");
    }
    while (DVDGetCommandBlockStatus(&info.cb) != 0) {
        HandleDiscError();
        VIWaitForRetrace();
    }
    DVDClose(&info);
    UnpackTexPalette(*pal);
}

// TODO: stripped by the linker, only its string is left in .data. What it did is a guess from its name.
static void WaveLoadTPLFree(s32 a, s32 b) {
    OSReport("WaveLoadTPLFree: canceling %d %d\n", a, b);
}

void WaveLoadTPLAdd(TEXPalettePtr* pal, const char* path) {
    s32 i;
    DVDFileInfo* info;
    s32 length;

    if (pal == NULL || path == NULL) {
        OSPanic(__FILE__, 5598, "WaveLoadTPLAdd: error, invalid parameters\n");
    }
    for (i = 0; i < 8; i++) {
        if (WaveTplBuffers[i] == NULL) {
            break;
        }
    }
    if (i == 8) {
        OSPanic(__FILE__, 5612, "WaveLoadTPLAdd: cannot start another async load, increase the buffer size\n");
    }
    strcpy(WaveTplPaths[i], path);
    info = &WaveTplFileInfos[i];
    if (!DVDOpen((char*)path, info)) {
        OSReport("WaveLoadTPLAdd: error, cannot open %s\n", path);
        OSPanic(__FILE__, 5624, "");
    }
    length = info->length;
    if ((*pal = OSAlloc(OSRoundUp32B(length))) == NULL) {
        OSReport("WaveLoadTPLAdd: error, cannot allocate memory for %s\n", path);
        OSPanic(__FILE__, 5634, "");
    }
    WaveTplBuffers[i] = *pal;
    if (!DVDReadAsyncPrio(info, *pal, length, 0, NULL, 2)) {
        OSReport("WaveLoadTPL: error, cannot initiate read from %s\n", path);
        OSPanic(__FILE__, 5644, "");
    }
}


void CancelDVDReadByFilename(const char* path) {
    s32 i;

    if (path == NULL) {
        return;
    }
    for (i = 0; i < 8; i++) {
        if (strcmp(path, WaveTplPaths[i]) == 0 && WaveTplBuffers[i] != NULL) {
            DVDCancel(&WaveTplFileInfos[i].cb);
            WaveTplBuffers[i] = NULL;
            return;
        }
    }
}

s32 PollAsyncTexPaletteLoadsMaybe_80011350(void) {
    s32 i;
    s32 pending;

    for (i = 0; i < 8; i++) {
        if (WaveTplBuffers[i] != NULL && DVDGetCommandBlockStatus(&WaveTplFileInfos[i].cb) == 0) {
            DVDClose(&WaveTplFileInfos[i]);
            UnpackTexPalette(WaveTplBuffers[i]);
            WaveTplBuffers[i] = NULL;
        }
    }
    for (i = pending = 0; i < 8; i++) {
        if (WaveTplBuffers[i] != NULL) {
            pending++;
        }
    }
    return pending;
}

// fabricated: the original's mullw has the row first, which the front end gives only to a row that is a plain
// variable or an inline's parameter when the product is parsed (optimizecomm puts the cheaper operand first), and its
// frame has no slot for a local row; x and y given as expressions are substituted with no temp or slot
static inline void CopyTexel(u8* dst, s32 width, s32 x, s32 y, u8* src) {
    dst[y * width + x] = *src;
}

// Untiles an 8-bit texture (8x4 texel tiles) into rows, so the CPU can sample it
// TODO: same instructions and operands (tree_diff.py) apart from the address of tmp + i, which the scheduler places
// 3 lines early (a tie that it breaks by generation order), and the registers: i is in r23 in the original, r3 here.
// The original generates the load of src[i] after the store's address. A store always generates its right side
// first (generate_assignment), and a compiler patched to generate the address first gives the original's
// instructions (0 masked, 304 wrong lines) but breaks 325 matched functions of the game (2026-12-17), so the source
// does it, not the compiler. Only a one-byte struct copy loads after the address, and it walks tmp + i as a pointer.
// The address held in a local or an inline's temp costs a frame slot (the original's 8 bytes of locals are texObj's
// home and the unroller's iteration count), and a local kept in a register (its propagation blocked) generates its
// statement first: y kept, 169 lines wrong with registers masked.
// Even with the patched compiler i stays coloured fifth: after the first simplify scan it has 30 neighbours, and 28
// or fewer would let it leave in the second scan (replay "degree r33 -2" gives i r25, 116 still wrong); no
// declaration order, type or ledger spelling moves it there either.
// The loop in a fabricated inline helper, Untile8(data, tmp, width, size), gives 309 wrong lines (4 with registers
// masked): its i is numbered after the IR's CSE temps and coloured later (r10); rejected by the user (2026-12-09), as
// the count is its only evidence (and 337 with the patched compiler).
// Also the same or worse: locals for i / 32, i % 32, x or width / 8, size > i, ++i, a u8 local for tmp[i], a void*
// tmp, u16 or u32 width or size, (s32)size as the bound, data fetched before width, the row term distributed, a src
// pointer walked with *src++, a dst pointer advanced in the helper, and dead prints of the texel x and y.
// 2026-12-17 (sweep): locals declared inside the loop body (tile, pix, width / 8, x and y, a src pointer), so
// that the IR's loop-invariant pass leaves them to the backend: 354 to 359, or 310 with 239 masked (x, y).
// 2026-12-17 (later-web sweep): i has no earlier value that fits its name, so it can't be a later web; i in a block
// around the loop (354/4), with a block-local `tilesPerRow = width / 8` (347/19), width divided in place (356/11).
// 2026-12-17 (fresh rewrite from the asm): reaches this shape, but written out, `data[x + y * width] = tmp[i]`, the
// product comes out as width * y (354/4, tree_diff: 1 swapped): y costs 2 to the front end and width 1, so
// optimizecomm swaps them, and only a plain variable (CopyTexel's y) ties with width. Row-major `data[y * width + x]`
// gives 327/4 but swaps the product and each x's two terms (tree_diff: 10 swapped), so the count is register luck.
// The helper's parameter order changes nothing (120 orders, all 354/4); a height local, or the bound written
// width * height, is worse (365 to 372).
void WaveLinearizeTexData(GXTexObj* texObj) {
    s32 width;
    u8* tmp;
    u8* data;
    s32 size;
    s32 i;

    if (texObj == NULL) {
        OSPanic(__FILE__, 5723, "WaveLinearizeTexData: error, invalid parameters\n");
    }
    if (GXGetTexObjFmt(texObj) != GX_TF_I8 && GXGetTexObjFmt(texObj) != GX_TF_IA4) {
        OSPanic(__FILE__, 5727, "WaveLinearizeTexData: error, invalid texture format (must be IA4 or I8)\n");
    }
    width = GXGetTexObjWidth(texObj);
    size = width * GXGetTexObjHeight(texObj);
    if ((tmp = OSAlloc(size)) == NULL) {
        OSPanic(__FILE__, 5735, "WaveLinearizeTexData: error, cannot allocate memory to arrange texture data\n");
    }
    data = (u8*)GXGetTexObjData(texObj) + 0x80000000;
    memcpy(tmp, data, size);
    for (i = 0; i < size; i++) {
        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i / 32) / (width / 8)) * 4,
                  tmp + i);
    }
    OSFree(tmp);
}

// TODO: the original's 0.0 of this copy comes right after WavePatchInit's constants in .sdata2, while the copy
// is the last function of the file. An inline compiled where WavePatchInit calls it without inlining it puts
// the constant there, but its code too. See "Not solved" in docs/matching/data-and-sections.md.
static f64 sqrt_800118d0(f64 x) {
    if (x > 0.0) {
        f64 guess = __frsqrte(x);
        guess = 0.5 * guess * (3.0 - guess * guess * x);
        guess = 0.5 * guess * (3.0 - guess * guess * x);
        guess = 0.5 * guess * (3.0 - guess * guess * x);
        guess = 0.5 * guess * (3.0 - guess * guess * x);
        return x * guess;
    } else if (x) {
        return *__float_nan;
    }
    return *__float_huge;
}
