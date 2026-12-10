#ifndef WR_WAVEZONE_H
#define WR_WAVEZONE_H

// Field names come from Ghidra; a Maybe in a name means that it is not certain.

#include <dolphin.h>

typedef struct WaveZone {
    s32 originX; // 0x0
    s32 originZ; // 0x4
    s32 centerX; // 0x8
    s32 centerZ; // 0xC
    s16 angle1; // 0x10
    s16 angle2; // 0x12
    s16 sinAngle1Scaled; // 0x14
    s16 cosAngle1Scaled; // 0x16
    s16 sinAngle2Scaled; // 0x18
    s16 cosAngle2Scaled; // 0x1A
    s16 gridWidth; // 0x1C
    s16 gridHeight; // 0x1E
    s16 paddedGridWidth; // 0x20
    s16 paddedGridHeight; // 0x22
    f32 currentWaveHeight; // 0x24
    f32 targetWaveHeight; // 0x28
    f32 wavePeriodMaybe; // 0x2C
    f32 wavePeriodBase; // 0x30
    f32 periodNumeratorMaybe; // 0x34
    f32 phase; // 0x38
    f32 phaseWrap; // 0x3C
    f32 field21_0x40; // 0x40
    s32 phaseIndex; // 0x44
    s32 gridIndexMaskMaybe; // 0x48
    s32 patternOrLimit; // 0x4C
    s32 minX; // 0x50
    s32 maxX; // 0x54
    s32 minZ; // 0x58
    s32 maxZ; // 0x5C
    f32 worldToGridX_X; // 0x60
    f32 worldToGridX_Z; // 0x64
    f32 worldToGridZ_X; // 0x68
    f32 worldToGridZ_Z; // 0x6C
    s32* cellPhaseOffsets; // 0x70
    s32* cellAmplitudes; // 0x74
    void* cells; // 0x78
    s32 overlapCount; // 0x7C
    s32 gridPadding; // 0x80
    s32 flags; // 0x84
    s32 triggerPlayerIndex; // 0x88
} WaveZone;

// Fails to compile (negative array size) when the size is wrong
typedef char WaveZoneSizeCheck[sizeof(WaveZone) == 0x8C ? 1 : -1];

#endif // WR_WAVEZONE_H
