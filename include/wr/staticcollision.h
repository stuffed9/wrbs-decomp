#ifndef WR_STATICCOLLISION_H
#define WR_STATICCOLLISION_H

// Field names come from Ghidra; a Maybe in a name means that it is not certain.

#include <dolphin.h>
#include <wr/camera.h>

typedef struct StaticCollisionBlock {
    u32 count; // 0x0
    u32 wallGridOffset; // 0x4
    u32 terrainGridOffset; // 0x8
    u32 recPipesOffset; // 0xC
} StaticCollisionBlock;

typedef struct CollisionGridDesc {
    s32 headerOffset; // 0x0
    s32 headerCount; // 0x4
    s32 primitivesOffset; // 0x8
    s32 numPrimitives; // 0xC
    s32 indexListsOffset; // 0x10
    s32 numIndices; // 0x14
    s32 cellsOffset; // 0x18
    s32 numCells; // 0x1C
} CollisionGridDesc;

typedef struct WallGridHeader {
    s32 minX; // 0x0
    s32 maxX; // 0x4
    s32 sizeX; // 0x8
    s32 minZ; // 0xC
    s32 maxZ; // 0x10
    s32 sizeZ; // 0x14
    s32 cellsX; // 0x18
    s32 rowShift; // 0x1C
    s32 cellsZ; // 0x20
    s32 altRowShift; // 0x24
    s32 cellSizeX; // 0x28
    s32 cellShiftX; // 0x2C
    s32 cellSizeZ; // 0x30
    s32 cellShiftZ; // 0x34
    f32 unk38; // 0x38
    s32 columnMajor; // 0x3C
} WallGridHeader;

typedef struct TerrainGridHeader {
    s32 minX; // 0x0
    s32 minZ; // 0x4
    s32 maxX; // 0x8
    s32 maxZ; // 0xC
    s32 sizeX; // 0x10
    s32 sizeZ; // 0x14
    s32 cellsX; // 0x18
    s32 cellsZ; // 0x1C
    s32 rowShift; // 0x20
    s32 altRowShift; // 0x24
    s32 cellSizeX; // 0x28
    s32 cellSizeZ; // 0x2C
    s32 cellShiftX; // 0x30
    s32 cellShiftZ; // 0x34
    s32 columnMajor; // 0x38
} TerrainGridHeader;

typedef struct WallSegment {
    Vec2 start; // 0x0
    Vec2 normal; // 0x8
    Vec2 direction; // 0x10
    f32 length; // 0x18
    u32 surface; // 0x1C
} WallSegment;

typedef struct TerrainTriangle {
    Vec point; // 0x0
    Vec normal; // 0xC
    Vec edge1; // 0x18
    Vec edge2; // 0x24
    Vec edge3; // 0x30
    f32 edge3Dist; // 0x3C
    u32 surface; // 0x40
} TerrainTriangle;

typedef struct RecPipesHeader {
    s16 count; // 0x0
    s16 obbsOffset; // 0x2
    u16 totalSize; // 0x4
    u8 zero[26]; // 0x6
} RecPipesHeader;

// Fails to compile (negative array size) when the size is wrong
typedef char TerrainTriangleSizeCheck[sizeof(TerrainTriangle) == 0x44 ? 1 : -1];

#endif // WR_STATICCOLLISION_H
