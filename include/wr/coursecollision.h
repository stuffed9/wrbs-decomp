#ifndef WR_COURSECOLLISION_H
#define WR_COURSECOLLISION_H

// Field names come from Ghidra; a Maybe in a name means that it is not certain.

#include <dolphin.h>
#include <wr/qvstruct.h>

typedef struct AABB2 {
    f32 minX; // 0x0
    f32 maxX; // 0x4
    f32 minZ; // 0x8
    f32 maxZ; // 0xC
} AABB2;

typedef struct WorldOBB {
    Vec corner; // 0x0
    Vec axes[3]; // 0xC
    f32 extents[3]; // 0x30
    s16 isRamp; // 0x3C
    s16 surfaceType; // 0x3E
} WorldOBB;

typedef struct JumpDefinition {
    s16 objIdx; // 0x0
    s16 numOBBs; // 0x2
    WorldOBB* obbs; // 0x4
    char* name; // 0x8
} JumpDefinition;

typedef struct StartLineCollisionInfo {
    s16 numOBBs; // 0x0
    u16 _padding; // 0x2
    WorldOBB* obbs; // 0x4
    s16 width; // 0x8
    s16 poleRadius; // 0xA
    s16 poleHeight; // 0xC
    s16 subtype3BuoysAtZeroY; // 0xE
} StartLineCollisionInfo;

typedef struct CourseOutBuoy {
    Vec position; // 0x0
    f32 aabbSize; // 0xC
    s32 type; // 0x10, ::CourseOutBuoyType
    u32 field3_0x14; // 0x14
    Mtx mtx; // 0x18
    QvStruct* qv; // 0x48
    s16 objIdx; // 0x4C
    u8 unk4E[2]; // 0x4E
} CourseOutBuoy;

// Fails to compile (negative array size) when the size is wrong
typedef char CourseOutBuoySizeCheck[sizeof(CourseOutBuoy) == 0x50 ? 1 : -1];

#endif // WR_COURSECOLLISION_H
