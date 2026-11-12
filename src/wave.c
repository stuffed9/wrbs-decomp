#include <dolphin.h>
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <charPipeline/texPalette.h>
#include <placeholder.h>
#include <wr/wave.h>
#include <wr/wavepatch.h>
#include <wr/wavezone.h>
#include <wr/quickview.h>
#include <wr/wrLoader.h>
#include <wr/wrMain.h>

// The sea: the ocean ripple simulation, the expanding rings of the wakes, the wake grid of the jetskis,
// the wave zones of a course, and the wave patches (the meshes of the sea around each player) that
// sample all of them.

#define REWARD_STATE 10

#define MAX_ZERO(x) ((x) & ~((x) >> 31))
#define ABS(x) (((x) ^ ((x) >> 31)) + (((x) >> 31) & 1))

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

typedef void (*WavePatchFunc)(WavePatch* patch);

extern s32 NextGameState;
extern s16 GameKind_80690fe6;
extern s32 NumCharactersInRace;
extern s16 NumHumanPlayers;
extern s16 CurrentWaterLevel;
extern f32 SinTable[4096];
extern f32 __float_nan[];
extern f32 __float_huge[];

extern s16 NumWakes;
extern s32 NumWavePatches;
extern u8* WaterPatchDisplayListSize; // TODO: this is the display list, and the next one is its size
extern u32 WaterPatchDisplayList;
extern s32* WaveZoneCellPhaseOffsetsBuf;
extern s32* WaveZoneCellAmplitudesBuf;
extern WaveCell* WaveZoneCellsBuf;
extern s32 lbl_8069103C; // fraction of the cell in WaveZone_SampleStaticGrid, along Z
extern s32 lbl_80691040; // along X
extern s32 lbl_80691044; // cell index

// The parameters and state of the ocean ripple sim
// TODO: the name is fabricated; these fields are in the .bss, so they can't be separate scalars
typedef struct OceanRippleSim {
    s32 amplitude; // 0x0
    s32 cellSizeLog2; // 0x4
    s32 cellSize; // 0x8
    s32 cellMask; // 0xC
    TEXPalettePtr waveAmpTexPalette; // 0x10
    u8* waveAmpTexData; // 0x14
    OceanSplashSource splashSources[0x200]; // 0x18
    s32 rngState; // 0x818
    s32 numSplashSources; // 0x81C
    u8 crestTint[4]; // 0x820
    s32 unk824; // 0x824
    s32 unk828; // 0x828
} OceanRippleSim;

// The .bss of this file, in order. Every function addresses it from the first object.
// Statics come first, in declaration order, then the globals in order of first use in the file.
static u8 lbl_803463C8[6][0x20];               // 0x0
static WaveCell OceanRippleGrid[0x2000];       // 0xC0, 64x128
static OceanRippleSim OceanSim;                // 0x80C0
static s16 WakeRadialDistTable[64 * 64];      // 0x88EC
static Wake Wakes[4];                          // 0xA8EC
extern WavePatchFunc WavePatchRefractionTexCoordsFunPtr[];
JetSkiWakeBuffer JetSkiWakeArray;              // 0xA9BC
WaveZone WaveZones[12];                        // 0x4AA50
WavePatch WavePatchArray[4];                   // 0x4B0E0
WavePatchRowSpan WavePatchRowSpans[48];        // 0x4B290
WavePatchEdgeRing lbl_803917D8[5];             // 0x4B410
f32 lbl_803935EC[64 * 64];                     // 0x4D224
WavePatchFunc WavePatchRefractionTexCoordsFunPtr[2]; // 0x51224
u8 lbl_803975F4[0x10];                         // 0x5122C
void* lbl_80397604[6];                         // 0x5123C
DVDFileInfo WaveTplFileInfos[8];               // 0x51254, of the async loads
void* WaveTplBuffers[8];                       // 0x51434
char WaveTplPaths[8][0x40];                    // 0x51454

// TODO: fabricated. It puts the globals in their order until the functions that use them first are written.
// Remove it when the file is complete.
static void PoolOrderPlaceholder(void) {
    JetSkiWakeArray.state.gridSize = 0;
    WaveZones[0].flags = 0;
    WavePatchArray[0].gridDim = 0;
    WavePatchRowSpans[0].start = 0;
    lbl_803917D8[0].count = 0;
    lbl_803935EC[0] = 0;
    WavePatchRefractionTexCoordsFunPtr[0] = NULL;
    lbl_803975F4[0] = 0;
    lbl_80397604[0] = NULL;
    WaveTplFileInfos[0].length = 0;
    WaveTplBuffers[0] = NULL;
    WaveTplPaths[0][0] = 0;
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

// TODO: same instructions as the original, but the registers differ (82 lines).
s32 GetWakeHeightAt(s32 x, s32 z) {
    s32 i;
    s32 left;
    s32 height;
    s32 dx;
    s32 dz;
    s32 cellX;
    s32 cellZ;
    s32 fracX;
    s32 fracZ;
    s32 d11;
    s32 dist;
    s32 phase;
    s32 amp;

    if (NumWakes == 0) {
        return 0;
    }
    for (i = height = 0, left = NumWakes; i < 4 && left != 0; i++) {
        if (Wakes[i].framesLeft > 0) {
            dx = ABS(x - Wakes[i].x) << 6;
            dz = ABS(z - Wakes[i].z) << 6;
            cellX = dx / Wakes[i].radiusX;
            cellZ = dz / Wakes[i].radiusZ;
            if (cellX < 63 && cellZ < 63) {
                fracX = ((dx % Wakes[i].radiusX) << 6) / Wakes[i].radiusX;
                fracZ = ((dz % Wakes[i].radiusZ) << 6) / Wakes[i].radiusZ;
                d11 = WakeRadialDistTable[(cellZ + 1) * 64 + cellX + 1];
                if (d11 >= 0) {
                    dist = (fracZ * (d11 * fracX) + fracZ * ((64 - fracX) * WakeRadialDistTable[(cellZ + 1) * 64 + cellX]) +
                            (64 - fracZ) * (fracX * WakeRadialDistTable[cellZ * 64 + cellX + 1]) +
                            (64 - fracZ) * ((64 - fracX) * WakeRadialDistTable[cellZ * 64 + cellX])) /
                           4096;
                    phase = ((0x400 - dist) * Wakes[i].radiusX / Wakes[i].waveLengthX) * 4;
                    if (phase <= 0x3000) {
                        if (phase > 0x2000) {
                            amp = Wakes[i].curWaveHeight * (0x3000 - phase) / 4096;
                        } else {
                            amp = Wakes[i].curWaveHeight;
                        }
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

// TODO: the original sets dampShift to 5 first (one register with diffShift's 5), and its first two branches
// are empty jumps; ours sets 5 in each branch (17 lines).
static void InitJetSkiWake(void) {
    s16 dampShift;

    memset(&JetSkiWakeArray, 0, sizeof(JetSkiWakeArray));
    JetSkiWakeArray.state.intensityScale = 24;
    JetSkiWakeArray.state.forwardOffset = -160;
    JetSkiWakeArray.state.sharedGridMode = GameKind_80690fe6 == 0;
    JetSkiWakeArray.state.diffShift = 5;
    JetSkiWakeArray.state.sumShift = 9;
    if (JetSkiWakeArray.state.sharedGridMode) {
        dampShift = 5;
    } else if (NumCharactersInRace == 1) {
        dampShift = 5;
    } else {
        dampShift = 4;
    }
    JetSkiWakeArray.state.dampShift = dampShift;
    JetSkiWakeArray.state.gridSizeLog2 = 8 - (NumHumanPlayers > 1);
    JetSkiWakeArray.state.gridSize = 1 << JetSkiWakeArray.state.gridSizeLog2;
    JetSkiWakeArray.state.gridMask = JetSkiWakeArray.state.gridSize - 1;
    JetSkiWakeArray.state.grid[0] = JetSkiWakeArray.cells;
    JetSkiWakeArray.state.grid[1] = JetSkiWakeArray.state.grid[0] + 0x4000;
    JetSkiWakeArray.state.grid[2] = JetSkiWakeArray.state.grid[1] + 0x4000;
    JetSkiWakeArray.state.grid[3] = JetSkiWakeArray.state.grid[2] + 0x4000;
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
        lbl_80691040 = zone->worldToGridX_X * gx + zone->worldToGridX_Z * gz;
        cellX = lbl_80691040 >> 6;
        lbl_8069103C = zone->worldToGridZ_X * gx + zone->worldToGridZ_Z * gz;
        cellZ = lbl_8069103C >> 6;
        if (cellX < 0 || cellX > zone->gridWidth - 2) {
            return 0;
        }
        if (cellZ < 0 || cellZ > zone->gridHeight - 2) {
            return 0;
        }
        lbl_80691044 = cellX + zone->gridWidth * cellZ;
        lbl_80691040 &= 0x3F;
        lbl_8069103C &= 0x3F;
    }
    cell = &grid[lbl_80691044];
    return ((64 - lbl_8069103C) * (cell[0] * (64 - lbl_80691040) + cell[1] * lbl_80691040) +
            lbl_8069103C * ((64 - lbl_80691040) * cell[zone->gridWidth]) +
            lbl_8069103C * (lbl_80691040 * cell[zone->gridWidth + 1])) >>
           12;
}

// TODO: the original converts fx to int twice early and schedules the loads differently (37 lines).
s32 WaveZone_SampleSimHeight(WaveZone* zone, s32 x, s32 z) {
    s32 gx;
    s32 gz;
    f32 fx;
    s32 iz;
    s32 cellX;
    s32 cellZ;
    s32 fracX;
    s32 fracZ;
    WaveCell* cell;

    if (x < zone->minX || x > zone->maxX || z < zone->minZ || z > zone->maxZ || zone->currentWaveHeight < 1.0f) {
        return -10000;
    }
    gx = (x - zone->originX) << 6;
    gz = (z - zone->originZ) << 6;
    fx = zone->worldToGridX_X * gx + zone->worldToGridX_Z * gz;
    cellX = ((s32)fx >> 6) + zone->gridPadding;
    iz = zone->worldToGridZ_X * gx + zone->worldToGridZ_Z * gz;
    cellZ = (iz >> 6) + zone->gridPadding;
    if (cellX < 0 || cellX > zone->paddedGridWidth - 2) {
        return -10000;
    }
    if (cellZ < 0 || cellZ > zone->paddedGridHeight - 2) {
        return -10000;
    }
    cell = (WaveCell*)zone->cells + zone->paddedGridWidth * cellZ + cellX;
    fracX = (s32)fx & 0x3F;
    fracZ = iz & 0x3F;
    return ((64 - fracZ) * (cell[0].height * (64 - fracX) + cell[1].height * fracX) +
            fracZ * ((64 - fracX) * cell[zone->paddedGridWidth].height) +
            fracZ * (fracX * cell[zone->paddedGridWidth + 1].height)) >>
           18;
}

// TODO: the original keeps &OceanSim.waveAmpTexPalette in a register and addresses waveAmpTexData from the
// pool again, which suggests that OceanRippleSim is not the right grouping (5 lines).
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

// TODO: float registers differ (29 lines).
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
        for (i = 0; i < lbl_803917D8[ring].count; i++) {
            v = lbl_803917D8[ring].verts[i];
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
                verts[v].y = CurrentWaterLevel + (ring - 1) * (verts[v].y - CurrentWaterLevel) * 0.25f;
            }
        }
    }
}

// TODO: scheduling and registers differ, the original's frame is 8 bytes smaller (74 lines).
static void WavePatch_ComputeNormals(WavePatch* patch) {
    s32 row;
    s32 col;
    s32 start;
    s32 end;
    s32 i;
    s32 dim = patch->gridDim;
    Vec* verts;
    Vec* n;
    f32 dx;
    f32 dz;
    f32 scale;
    s32 ix;
    s32 iz;

    for (row = 1; row < patch->gridDim - 1; row++) {
        i = row * patch->gridDim;
        start = WavePatchRowSpans[row].start + 1;
        end = start + WavePatchRowSpans[row].width - 2;
        verts = &patch->vertsCur[i];
        n = &patch->nbtCur[i * 3];
        for (col = start; col < end; col++) {
            dx = 0.5f * (verts[col - 1].y - verts[col + 1].y) / 64.0f;
            dz = 0.5f * (verts[col - dim].y - verts[col + dim].y) / 64.0f;
            ix = 31.0f * dx;
            iz = 31.0f * dz;
            scale = lbl_803935EC[(63 - MAX_ZERO(63 - ABS(iz))) * 64 + (63 - MAX_ZERO(63 - ABS(ix)))];
            n[col * 3].x = scale * dx;
            n[col * 3].y = scale;
            n[col * 3].z = scale * dz;
        }
    }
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
