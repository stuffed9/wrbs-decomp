#ifndef WR_CAMERA_H
#define WR_CAMERA_H

// Field names come from Ghidra; a Maybe in a name means that it is not certain.

#include <dolphin.h>

typedef struct Vec2 {
    f32 x;
    f32 y;
} Vec2;

typedef struct Camera {
    Vec jetSkiPos; // 0x0
    Vec2 jetSkiVelXZ; // 0xC
    Vec jetSkiForward; // 0x14
    Vec camPos; // 0x20
    Vec camPosDelta; // 0x2C
    Vec camForward; // 0x38
    Vec camUp; // 0x44
    Vec camLookAt; // 0x50
    f32 currentFov; // 0x5C
    f32 field9_0x60; // 0x60
    f32 tiltMaybe; // 0x64
    f32 nearZ; // 0x68
    f32 farZ; // 0x6C
    f32 field13_0x70; // 0x70
    f32 field14_0x74; // 0x74
    u8 overlayTexAlphaAtPos; // 0x78
    u8 camProximity; // 0x79
    u8 isMaxCamProximity; // 0x7A
    u8 fallenCamActive; // 0x7B
    Vec2 nextBuoyXZ; // 0x7C
    f32 followTargetYOffset; // 0x84
    f32 targetFollowTargetYOffset; // 0x88
    f32 followTargetYOffsetAnimSpeed; // 0x8C
    f32 prevHorizSpeed; // 0x90
    Mtx viewMtxMaybe; // 0x94
    Mtx44 projMtx; // 0xC4
    f32 prevImpactMag; // 0x104
    s32 impactKind; // 0x108
    s32 impactWobbleFramesLeft; // 0x10C
    s32 catchUpWarnFrames; // 0x110
    s32 racerCatchingUp[8]; // 0x114
    s32 catchUpWarnCooldown; // 0x134
    u8 aa; // 0x138
    u8 unk139[15]; // 0x139
    s32 unk148; // 0x148
    s32 field52_0x14c; // 0x14C
    s32 field53_0x150; // 0x150
} Camera;

// Fails to compile (negative array size) when the size is wrong
typedef char CameraSizeCheck[sizeof(Camera) == 0x154 ? 1 : -1];

#endif // WR_CAMERA_H
