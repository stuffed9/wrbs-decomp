#ifndef WR_REPLAYGHOST_H
#define WR_REPLAYGHOST_H

// Field names come from Ghidra; a Maybe in a name means that it is not certain.

#include <dolphin.h>

typedef struct ReplayGhostPoint {
    s16 posX; // 0x0
    s16 posY; // 0x2
    s16 posZ; // 0x4
    u8 diveState; // 0x6
    u8 _pad; // 0x7
} ReplayGhostPoint;

typedef struct ReplayGhostAnimal {
    Vec pos; // 0x0
    Vec prevPos; // 0xC
    Vec vel; // 0x18
    Vec bezierCtrlPoints[4]; // 0x24
    Vec forward; // 0x54
    Vec up; // 0x60
    Mtx modelMtx; // 0x6C
    Mtx modelViewMtx; // 0x9C
    Mtx modelViewMtxReflection; // 0xCC
    s32 animalIdx; // 0xFC
    s32 field12_0x100; // 0x100
    s32 field13_0x104; // 0x104
    s32 stuntState; // 0x108
    f32 stuntProgress; // 0x10C
    s32 hidden; // 0x110
    GXColor matColor; // 0x114
} ReplayGhostAnimal;

// Fails to compile (negative array size) when the size is wrong
typedef char ReplayGhostAnimalSizeCheck[sizeof(ReplayGhostAnimal) == 0x118 ? 1 : -1];

#endif // WR_REPLAYGHOST_H
