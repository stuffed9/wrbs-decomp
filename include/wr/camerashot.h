#ifndef WR_CAMERASHOT_H
#define WR_CAMERASHOT_H

#include <dolphin.h>

// A scripted camera shot: the course intros and the end of race and replay cameras.
typedef struct CameraShot {
    s8 cameraType; // 0x0
    Vec pos; // 0x4
    Vec lookAt; // 0x10
    Vec forward; // 0x1C
    Vec up; // 0x28
    u8 unk34[0x44 - 0x34];
    f32 stickOffsetMaybe; // 0x44
    u8 unk48[0x50 - 0x48];
    f32 fov; // 0x50
    u8 unk54; // 0x54
    s8 hideTargetModelMaybe; // 0x55: for cameraType 9, probably a first-person view
    u8 unk56[0xA0 - 0x56];
    f32 frustumShiftX; // 0xA0
    f32 frustumShiftY; // 0xA4
    f32 field112_0xa8; // 0xA8: copied with the pair above
    f32 field113_0xac; // 0xAC
    u8 unkB0[0xC0 - 0xB0];
    f32 elapsedTimeFrames; // 0xC0
    f32 segDurationSecs0; // 0xC4
    f32 segDurationSecs1; // 0xC8
    f32 segDurationSecs2; // 0xCC
} CameraShot;

#endif // WR_CAMERASHOT_H
