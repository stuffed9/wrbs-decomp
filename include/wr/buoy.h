#ifndef WR_BUOY_H
#define WR_BUOY_H

// Field names come from Ghidra; a Maybe in a name means that it is not certain.

#include <dolphin.h>
#include <wr/camera.h>
#include <wr/qvstruct.h>

typedef struct WorldOBB WorldOBB;

typedef enum BuoyType {
    RED_BUOY = 0, // passed on its right
    YELLOW_BUOY = 1, // passed on its left
    STUNT_CHECKPOINT = 2,
    START_FINISH_LINE = 3,
    RACING_LINE = 4,
    BUOY_TYPE_5 = 5,
    BUOY_TYPE_6 = 6,
    BUOY_TYPE_8 = 8,
    BUOY_TYPE_9 = 9,
    BUOY_TYPE_16 = 16,
    BUOY_TYPE_17 = 17
} BuoyType;

typedef struct Buoy {
    Vec position; // 0x0
    Vec linePoint1; // 0xC
    Vec linePoint2; // 0x18
    Vec2 initPosition; // 0x24
    Vec2 linePoint1InitXZ; // 0x2C
    Vec2 linePoint2InitXZ; // 0x34
    Vec velocity; // 0x3C
    Vec linePoint1Vel; // 0x48
    Vec linePoint2Vel; // 0x54
    Vec linePoint3; // 0x60
    Vec2 linePoint3InitXZ; // 0x6C
    Vec linePoint3Vel; // 0x74
    Vec topPointMaybe; // 0x80
    f32 yawDeg; // 0x8C
    Vec2 forwardDirXZ; // 0x90
    f32 forwardPlaneD; // 0x98
    Vec2 sideDirXZ; // 0x9C
    Vec2 offsetDirXZ; // 0xA4
    f32 distToNextCourse; // 0xAC
    f32 halfWidth; // 0xB0
    f32 distToNext; // 0xB4
    f32 angleToNextDegMaybe; // 0xB8
    Vec2 dirFromPrevXZ; // 0xBC
    Vec2 offsetDirFromPathXZ; // 0xC4
    s16 type; // 0xCC, ::BuoyType
    s16 isLine; // 0xCE
    s16 nextCourseIdx; // 0xD0
    s16 field27_0xd2; // 0xD2
    s16 prevCourseIdx; // 0xD4
    s16 nextBuoyIndex; // 0xD6
    s16 prevBuoyIndex; // 0xD8
    s16 rawNextIdx; // 0xDA
    s16 rawPrevIdx; // 0xDC
    s16 noCollisionMaybe; // 0xDE
    s16 chainGroup; // 0xE0
    s16 isCollidable; // 0xE2
    s16 isTrackBuoy; // 0xE4
    s16 laneNextIdx[8]; // 0xE6
    u8 unkF6[2]; // 0xF6
    s16 field40_0xf8; // 0xF8
    s16 lanePrevIdx[8]; // 0xFA
    u8 unk10A[2]; // 0x10A
    f32 halfWidthMaybe; // 0x10C
    f32 angle_0x110; // 0x110
    f32 gateDirX; // 0x114
    f32 gateDirZ; // 0x118
    s16 subtypeMaybe; // 0x11C
    s16 qvObjId; // 0x11E
    QvStruct* qvStruct; // 0x120
    WorldOBB* obbTemplates; // 0x124
    s16 firstOBBIdx; // 0x128
    s16 numOBBs; // 0x12A
    Mtx matrix; // 0x12C
    Vec dirToNextTrackBuoy; // 0x15C
} Buoy;

// Fails to compile (negative array size) when the size is wrong
typedef char BuoySizeCheck[sizeof(Buoy) == 0x168 ? 1 : -1];

#endif // WR_BUOY_H
