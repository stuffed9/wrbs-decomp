#ifndef WR_CAMERASHOT_H
#define WR_CAMERASHOT_H

#include <dolphin.h>

// A scripted camera shot: the course intros and the end of race and replay cameras.
// The shot moves from a start to an end value of some fields (the *Start/*End pairs) as it plays.
typedef struct CameraShot {
    s8 cameraType; // 0x0: which UpdateCameraModeN runs it
    Vec pos; // 0x4
    Vec lookAt; // 0x10
    Vec forward; // 0x1C
    Vec up; // 0x28
    Vec unk34; // 0x34
    f32 pitch; // 0x40: degrees, for the orbit of cameraType 3
    f32 yaw; // 0x44: degrees, turns each frame in cameraType 3
    f32 roll; // 0x48: degrees, around the view axis
    f32 distance; // 0x4C: from the jetski, for cameraType 3 to 7
    f32 fov; // 0x50
    s8 followWaves; // 0x54: lifts pos.y with the wave height under it
    s8 hideTargetModelMaybe; // 0x55: for cameraType 9, probably a first-person view
    f32 rollStart; // 0x58
    f32 rollEnd; // 0x5C
    f32 lookAheadStart; // 0x60: how far ahead of the jetski lookAt is
    f32 lookAheadEnd; // 0x64
    f32 fovStart; // 0x68
    f32 fovEnd; // 0x6C
    Vec ctrlPoints[4]; // 0x70: the path of pos, a cubic Bezier for some types
    s16 nextShots[4]; // 0xA0: the shot to cut to when the jetski crosses gates[i], -1 for none.
                      // cameraType 12 stores two floats here through a cast, the offX and offY of
                      // Camera_MTXPerspectiveOffset: a union member doesn't make MWCC reload PlayerWindowToRender after the store.
    s16 gates[4]; // 0xA8: indexes into ReplayCamTriggers, -1 for none; 0 and 1 start the shot, 2 and 3 end it
    f32 pitchStart; // 0xB0
    f32 pitchEnd; // 0xB4
    f32 yawStart; // 0xB8
    f32 yawEnd; // 0xBC
    f32 elapsedTimeFrames; // 0xC0
    f32 segDurationSecs0; // 0xC4: three durations that add up to the shot length
    f32 segDurationSecs1; // 0xC8
    f32 segDurationSecs2; // 0xCC
} CameraShot;

// Fails to compile (negative array size) when the size is wrong
typedef char CameraShotSizeCheck[sizeof(CameraShot) == 0xD0 ? 1 : -1];

// A line on the water that switches the replay camera shot when a jetski crosses it.
typedef struct CameraTrigger {
    f32 centerX; // 0x0
    f32 centerZ; // 0x4
    f32 normalX; // 0x8
    f32 normalZ; // 0xC
    f32 planeD; // 0x10: the line is normalX * x + normalZ * z + planeD = 0
    f32 halfLength; // 0x14
} CameraTrigger;

#endif // WR_CAMERASHOT_H
