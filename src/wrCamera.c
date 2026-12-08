#include <dolphin.h>
#include <math.h>
#include "placeholder.h"
#include <wr/buoy.h>
#include <wr/camera.h>
#include <wr/cpuracerstate.h>
#include <wr/jetski.h>
#include <wr/racecontext.h>
#include <wr/wrMath.h>
#include <wr/wrCamera.h>
#include <wr/wrSoundQueue.h>

// The race camera: follows the jetski, zooms with the speed and the player's proximity setting.

#define M_PI 3.14159265358979323846

#define NUM_PROXIMITIES 4
#define NUM_COURSES 10

// The part that the camera ends up looking through
typedef struct CameraView {
    Vec camLookAt; // 0x0
    Vec camPos; // 0xC
    Vec camUp; // 0x18
    Vec targetCamUp; // 0x24
    f32 camUpAnimSpeed; // 0x30
    f32 currentFov; // 0x34
    f32 targetFov; // 0x38
    f32 fovAnimSpeed; // 0x3C
    f32 currentOffX; // 0x40
    f32 currentOffY; // 0x44
    f32 targetOffX; // 0x48
    f32 targetOffY; // 0x4C
    f32 offXAnimSpeed; // 0x50
    f32 offYAnimSpeed; // 0x54
} CameraView; // 0x58

typedef struct CameraFollow {
    f32 followTarget[3]; // 0x0: indexed by axisIdx*
    f32 waterLevel; // 0xC
    f32 lookAtYFollowBlendMinY; // 0x10
    f32 lookAtYFollowBlendMaxY; // 0x14
    Vec2 trailAnchorXZ; // 0x18
    f32 trailAnchorDist; // 0x20
    Vec2 jetSkiForwardXZ; // 0x24
    f32 lookAheadScale; // 0x2C
    f32 maxLookAheadDist; // 0x30
    f32 horizSpeed; // 0x34
    f32 lookAheadSpeedScale; // 0x38
    f32 lookAheadSpeedThreshold; // 0x3C
    f32 lookAtYFollowLow; // 0x40
    f32 lookAtYFollowHigh; // 0x44
    f32 currentDistToTarget; // 0x48
    f32 targetDistToTarget; // 0x4C
    f32 distToTargetAnimSpeed; // 0x50
    f32 currentLeftRightAngle; // 0x54
    f32 targetLeftRightAngle; // 0x58
    f32 leftRightAngleAnimSpeedMaybe; // 0x5C
    f32 currentTilt; // 0x60
    f32 targetTilt; // 0x64
    f32 tiltAnimSpeed; // 0x68
    f32 yFollowFactor; // 0x6C
    f32 bankFactor; // 0x70
    s32 axisIdxX; // 0x74
    s32 axisIdxZ; // 0x78
    s32 axisIdxY; // 0x7C
    s32 isMaxProximity; // 0x80
} CameraFollow; // 0x84

typedef struct CameraController {
    CameraView view; // 0x0
    CameraFollow follow; // 0x58
} CameraController; // 0xDC

typedef struct CameraYFollowCurve {
    f32 minY;
    f32 maxY;
    f32 low;
    f32 high;
} CameraYFollowCurve;

extern s16 NumHumanPlayers;
extern s16 CurrentWaterLevel;
extern s16 RaceControlModeMaybe;
extern s16 PlayerWindowToRender;
extern s16 CourseId;
extern s16 GameKind_80690fe6;
extern s16 NumBuoys;
extern s16 StartFinishBuoyIndex;
extern s32 NextGameState;
extern s32 NumCharactersInRace;
extern u8 MultiPitCrewLoaded;
extern s32 (*GetWaveHeightAt)(s32 x, s32 z);
extern GXRenderModeObj* pRenderMode;
extern PADStatus PadStatus[PAD_MAX_CONTROLLERS];
extern s32 PlayerPadIdxMaybe[];
extern JetSki JetSkis[];
extern RaceContext RaceContexts[];
extern Buoy TrackBuoyArray[];
extern CpuRacerState CpuRacerStates[];
extern f32 SinTable[4096];

// Rodata
static const CameraController DefaultCameraController = {
    {
        { 0.0f, 0.0f, 0.0f },
        { 1.0f, 1.0f, 1.0f },
        { 0.0f, 1.0f, 0.0f },
        { 0.0f, 1.0f, 0.0f },
        1.0f,
        80.0f,
        80.0f,
        0.0025f,
        0.0f,
        3.0f,
        0.0f,
        3.0f,
        1.0f,
        1.0f,
    },
    {
        { 0.0f, 0.0f, 0.0f },
        0.0f,
        50.0f,
        300.0f,
        { 1.0f, 1.0f },
        77.0f,
        { 0.0f, 0.0f },
        45.0f,
        45.0f,
        0.0f,
        1.0f,
        40.0f,
        0.7f,
        0.9f,
        120.0f,
        120.0f,
        0.2f,
        0.0f,
        0.0f,
        0.02f,
        25.0f,
        25.0f,
        0.2f,
        0.5f,
        0.15f,
        0,
        2,
        1,
        0,
    },
};

// Data
// The tables are indexed by the proximity setting. Where one has more than 4 values, 4 to 7 are for
// when the turbo is on, and 8 to 11 are the rates for going back to the base value.
static u32 NumCamProximityLevels[4] = { 4, 4, 4, 4 };

static f32 CamFovBase[NUM_PROXIMITIES] = { 55.0f, 55.0f, 55.0f, 60.0f };
static f32 CamFovBoost[NUM_PROXIMITIES * 2] = {
    75.0f, 75.0f, 75.0f, 80.0f,
    90.0f, 90.0f, 95.0f, 100.0f,
};
static f32 CamFovRates[NUM_PROXIMITIES * 3] = {
    0.15f, 0.15f, 0.15f, 0.15f,
    0.45f, 0.45f, 0.45f, 0.45f,
    0.3f, 0.3f, 0.3f, 0.3f,
};
static f32 CamFovAnimSpeeds[NUM_PROXIMITIES] = { 0.2f, 0.2f, 0.2f, 0.2f };
static f32 CamFovBase2P[NUM_PROXIMITIES] = { 60.0f, 60.0f, 60.0f, 65.0f };
static f32 CamFovBoost2P[NUM_PROXIMITIES * 2] = {
    80.0f, 80.0f, 80.0f, 85.0f,
    90.0f, 90.0f, 95.0f, 100.0f,
};
static f32 CamFovRates2P[NUM_PROXIMITIES * 3] = {
    0.15f, 0.15f, 0.15f, 0.15f,
    0.45f, 0.45f, 0.45f, 0.45f,
    0.3f, 0.3f, 0.3f, 0.3f,
};
static f32 CamFovAnimSpeeds2P[NUM_PROXIMITIES] = { 0.2f, 0.2f, 0.2f, 0.2f };
static f32* CamFovBaseTables[4] = { CamFovBase, CamFovBase2P, CamFovBase, CamFovBase };
static f32* CamFovBoostTables[4] = { CamFovBoost, CamFovBoost2P, CamFovBoost, CamFovBoost };
static f32* CamFovRateTables[4] = { CamFovRates, CamFovRates2P, CamFovRates, CamFovRates };
static f32* CamFovAnimSpeedTables[4] = { CamFovAnimSpeeds, CamFovAnimSpeeds2P, CamFovAnimSpeeds, CamFovAnimSpeeds };

static f32 CamDistBase[NUM_PROXIMITIES] = { 210.0f, 170.0f, 150.0f, 120.0f };
static f32 CamDistBoost[NUM_PROXIMITIES * 2] = {
    155.0f, 140.0f, 115.0f, 90.0f,
    130.0f, 90.0f, 80.0f, 75.0f,
};
static f32 CamDistRates[NUM_PROXIMITIES * 3] = {
    0.34f, 0.23f, 0.26f, 0.23f,
    1.01f, 0.68f, 0.79f, 0.68f,
    0.68f, 0.45f, 0.53f, 0.45f,
};
static f32 CamDistAnimSpeeds[NUM_PROXIMITIES] = { 0.2f, 0.2f, 0.2f, 0.2f };
static f32 CamDistBase2P[NUM_PROXIMITIES] = { 260.0f, 225.0f, 210.0f, 180.0f };
static f32 CamDistBoost2P[NUM_PROXIMITIES * 2] = {
    195.0f, 180.0f, 155.0f, 140.0f,
    170.0f, 140.0f, 130.0f, 120.0f,
};
static f32 CamDistRates2P[NUM_PROXIMITIES * 3] = {
    0.34f, 0.23f, 0.26f, 0.23f,
    1.01f, 0.68f, 0.79f, 0.68f,
    0.68f, 0.45f, 0.53f, 0.45f,
};
static f32 CamDistAnimSpeeds2P[NUM_PROXIMITIES] = { 0.2f, 0.2f, 0.2f, 0.2f };
static f32* CamDistBaseTables[4] = { CamDistBase, CamDistBase2P, CamDistBase, CamDistBase };
static f32* CamDistBoostTables[4] = { CamDistBoost, CamDistBoost2P, CamDistBoost, CamDistBoost };
static f32* CamDistRateTables[4] = { CamDistRates, CamDistRates2P, CamDistRates, CamDistRates };
static f32* CamDistAnimSpeedTables[4] = { CamDistAnimSpeeds, CamDistAnimSpeeds2P, CamDistAnimSpeeds, CamDistAnimSpeeds };

static f32 CamTiltBase[NUM_PROXIMITIES] = { 23.0f, 23.0f, 23.0f, 23.0f };
static f32 CamTiltBoost[NUM_PROXIMITIES * 2] = {
    28.0f, 28.0f, 28.0f, 28.0f,
    30.0f, 27.0f, 35.0f, 35.0f,
};
static f32 CamTiltRates[NUM_PROXIMITIES * 3] = {
    0.04f, 0.04f, 0.04f, 0.04f,
    0.11f, 0.11f, 0.11f, 0.11f,
    0.08f, 0.08f, 0.08f, 0.08f,
};
static f32 CamTiltAnimSpeeds[NUM_PROXIMITIES] = { 0.2f, 0.2f, 0.2f, 0.2f };
static f32 CamTiltBase2P[NUM_PROXIMITIES] = { 20.0f, 20.0f, 20.0f, 20.0f };
static f32 CamTiltBoost2P[NUM_PROXIMITIES * 2] = {
    25.0f, 25.0f, 25.0f, 25.0f,
    30.0f, 27.0f, 35.0f, 35.0f,
};
static f32 CamTiltRates2P[NUM_PROXIMITIES * 3] = {
    0.04f, 0.04f, 0.04f, 0.04f,
    0.11f, 0.11f, 0.11f, 0.11f,
    0.08f, 0.08f, 0.08f, 0.08f,
};
static f32 CamTiltAnimSpeeds2P[NUM_PROXIMITIES] = { 0.2f, 0.2f, 0.2f, 0.2f };
static f32* CamTiltBaseTables[4] = { CamTiltBase, CamTiltBase2P, CamTiltBase, CamTiltBase };
static f32* CamTiltBoostTables[4] = { CamTiltBoost, CamTiltBoost2P, CamTiltBoost, CamTiltBoost };
static f32* CamTiltRateTables[4] = { CamTiltRates, CamTiltRates2P, CamTiltRates, CamTiltRates };
static f32* CamTiltAnimSpeedTables[4] = { CamTiltAnimSpeeds, CamTiltAnimSpeeds2P, CamTiltAnimSpeeds, CamTiltAnimSpeeds };

static f32 CamYOffsetBase[NUM_PROXIMITIES] = { -25.0f, -12.0f, -15.0f, -10.0f };
static f32 CamYOffsetBoost[NUM_PROXIMITIES * 2] = {
    -5.0f, 0.0f, 10.0f, 12.0f,
    0.0f, 10.0f, 25.0f, 20.0f,
};
static f32 CamYOffsetRates[NUM_PROXIMITIES * 3] = {
    0.15f, 0.11f, 0.19f, 0.17f,
    0.45f, 0.34f, 0.56f, 0.5f,
    0.3f, 0.23f, 0.38f, 0.33f,
};
static f32 CamYOffsetAnimSpeeds[NUM_PROXIMITIES] = { 0.02f, 0.02f, 0.02f, 0.02f };
static f32 CamYOffsetBase2P[NUM_PROXIMITIES] = { -50.0f, -35.0f, -40.0f, -35.0f };
static f32 CamYOffsetBoost2P[NUM_PROXIMITIES * 2] = {
    -30.0f, -15.0f, -20.0f, -15.0f,
    -10.0f, 5.0f, 0.0f, 5.0f,
};
static f32 CamYOffsetRates2P[NUM_PROXIMITIES * 3] = {
    0.15f, 0.11f, 0.19f, 0.17f,
    0.45f, 0.34f, 0.56f, 0.5f,
    0.3f, 0.23f, 0.38f, 0.33f,
};
static f32 CamYOffsetAnimSpeeds2P[NUM_PROXIMITIES] = { 0.02f, 0.02f, 0.02f, 0.02f };
static f32* CamYOffsetBaseTables[4] = { CamYOffsetBase, CamYOffsetBase2P, CamYOffsetBase, CamYOffsetBase };
static f32* CamYOffsetBoostTables[4] = { CamYOffsetBoost, CamYOffsetBoost2P, CamYOffsetBoost, CamYOffsetBoost };
static f32* CamYOffsetRateTables[4] = { CamYOffsetRates, CamYOffsetRates2P, CamYOffsetRates, CamYOffsetRates };
static f32* CamYOffsetAnimSpeedTables[4] = {
    CamYOffsetAnimSpeeds, CamYOffsetAnimSpeeds2P, CamYOffsetAnimSpeeds, CamYOffsetAnimSpeeds
};

// Used while Camera.unk148 counts down
static f32 CamSettleFov[NUM_PROXIMITIES] = { 55.0f, 55.0f, 55.0f, 60.0f };
static f32 CamSettleFovRate[NUM_PROXIMITIES] = { 0.0f, 0.0f, 0.0f, 0.0f };
static f32 CamSettleDist[NUM_PROXIMITIES] = { 300.0f, 300.0f, 300.0f, 300.0f };
static f32 CamSettleDistRate[NUM_PROXIMITIES] = { 10.0f, 10.0f, 10.0f, 10.0f };
static f32 CamSettleTilt[NUM_PROXIMITIES] = { 15.0f, 15.0f, 15.0f, 15.0f };
static f32 CamSettleTiltRate[NUM_PROXIMITIES] = { 1.0f, 1.0f, 1.0f, 1.0f };
static f32 CamSettleYOffset[NUM_PROXIMITIES] = { -25.0f, -10.0f, -15.0f, -10.0f };
static f32 CamSettleYOffsetRate[NUM_PROXIMITIES] = { 1.0f, 1.0f, 1.0f, 1.0f };

// Degrees of camera roll per frame left of the wobble
static f32 CameraImpactWobbleBuoys[32] = {
    0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f,
    0.0f, -1.0f, 0.0f, 2.0f, 0.0f, -3.0f, 0.0f, 4.0f,
    0.0f, -5.0f, 0.0f, 6.0f, 0.0f, -7.0f, 0.0f, 8.0f,
    0.0f, -9.0f, 0.0f, 10.0f, 0.0f, -11.0f, 0.0f, 12.0f,
};
static f32 CameraImpactWobbleCourseOutBuoys[32] = {
    0.0f, 1.0f, 0.0f, -2.0f, 0.0f, 3.0f, 0.0f, -4.0f,
    0.0f, 5.0f, 0.0f, -6.0f, 0.0f, 7.0f, 0.0f, -8.0f,
    0.0f, 9.0f, 0.0f, -10.0f, 0.0f, 11.0f, 0.0f, -12.0f,
    0.0f, 13.0f, 0.0f, -14.0f, 0.0f, -15.0f, 0.0f, 16.0f,
};
static f32 CameraImpactWobbleOtherJetSki[32] = {
    0.0f, 1.0f, 0.0f, -2.0f, 0.0f, 3.0f, 0.0f, -4.0f,
    0.0f, 5.0f, 0.0f, -6.0f, 0.0f, 7.0f, 0.0f, -8.0f,
    0.0f, 9.0f, 0.0f, -10.0f, 0.0f, 11.0f, 0.0f, -12.0f,
    0.0f, 13.0f, 0.0f, -14.0f, 0.0f, -15.0f, 0.0f, 16.0f,
};
static f32 CameraImpactWobbleWalls[32] = {
    -1.0f, 1.0f, -1.0f, 1.0f, -1.0f, 1.0f, -2.0f, 2.0f,
    -2.0f, 2.0f, -3.0f, 3.0f, -4.0f, 4.0f, -5.0f, 5.0f,
    -6.0f, 6.0f, -7.0f, 7.0f, -8.0f, 8.0f, -9.0f, 9.0f,
    -10.0f, 10.0f, -11.0f, 12.0f, -13.0f, 14.0f, -15.0f, 16.0f,
};
static f32 CameraImpactWobbleRamps[32] = {
    0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f,
    0.0f, 0.0f, 0.0f, 0.0f, -1.0f, 0.0f, 2.0f, 4.0f,
    2.0f, 0.0f, -2.0f, -6.0f, -3.0f, 0.0f, 3.0f, 8.0f,
    4.0f, 0.0f, -4.0f, -10.0f, -5.0f, 0.0f, 6.0f, 12.0f,
};
static f32 CameraImpactWobbleCourseGround[32] = {
    0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f,
    0.0f, 0.0f, 0.0f, 1.0f, 0.0f, -2.0f, 0.0f, 3.0f,
    0.0f, -4.0f, 0.0f, 5.0f, 0.0f, -6.0f, 0.0f, 7.0f,
    0.0f, -8.0f, 0.0f, 9.0f, 0.0f, -10.0f, 0.0f, 10.0f,
};
static f32 CameraImpactWobbleBreakables[32] = {
    0.0f, 1.0f, 0.0f, -2.0f, 0.0f, 3.0f, 0.0f, -4.0f,
    0.0f, 5.0f, 0.0f, -6.0f, 0.0f, 7.0f, 0.0f, -8.0f,
    0.0f, 9.0f, 0.0f, -10.0f, 0.0f, 11.0f, 0.0f, -12.0f,
    0.0f, -13.0f, 0.0f, 14.0f, 0.0f, -15.0f, 0.0f, 16.0f,
};
static f32* CameraImpactWobbleCurves[7] = {
    CameraImpactWobbleBuoys,
    CameraImpactWobbleCourseOutBuoys,
    CameraImpactWobbleOtherJetSki,
    CameraImpactWobbleWalls,
    CameraImpactWobbleRamps,
    CameraImpactWobbleCourseGround,
    CameraImpactWobbleBreakables,
};

static CameraYFollowCurve CamYFollowCurves[NUM_PROXIMITIES][NUM_COURSES] = {
    {
        { 100.0f, 450.0f, 0.6f, 1.1f },
        { 100.0f, 450.0f, 0.6f, 1.1f },
        { 100.0f, 450.0f, 0.6f, 1.1f },
        { 100.0f, 450.0f, 0.6f, 1.1f },
        { 100.0f, 450.0f, 0.6f, 1.1f },
        { 100.0f, 450.0f, 0.6f, 1.1f },
        { 100.0f, 450.0f, 0.76f, 1.1f },
        { 100.0f, 450.0f, 0.6f, 1.1f },
        { 100.0f, 450.0f, 0.6f, 1.1f },
        { 0.0f, 0.0f, 0.0f, 0.0f },
    },
    {
        { 150.0f, 500.0f, 0.6f, 1.0f },
        { 150.0f, 500.0f, 0.6f, 1.0f },
        { 150.0f, 500.0f, 0.6f, 1.0f },
        { 150.0f, 500.0f, 0.6f, 1.0f },
        { 150.0f, 500.0f, 0.6f, 1.0f },
        { 150.0f, 500.0f, 0.6f, 1.0f },
        { 150.0f, 500.0f, 0.6f, 1.0f },
        { 150.0f, 500.0f, 0.6f, 1.0f },
        { 150.0f, 500.0f, 0.6f, 1.0f },
        { 0.0f, 0.0f, 0.0f, 0.0f },
    },
    {
        { 150.0f, 500.0f, 0.6f, 1.0f },
        { 150.0f, 500.0f, 0.6f, 1.0f },
        { 150.0f, 500.0f, 0.6f, 1.0f },
        { 150.0f, 500.0f, 0.6f, 1.0f },
        { 150.0f, 500.0f, 0.6f, 1.0f },
        { 150.0f, 500.0f, 0.6f, 1.0f },
        { 150.0f, 500.0f, 0.6f, 1.0f },
        { 150.0f, 500.0f, 0.6f, 1.0f },
        { 150.0f, 500.0f, 0.6f, 1.0f },
        { 0.0f, 0.0f, 0.0f, 0.0f },
    },
    {
        { 100.0f, 500.0f, 0.6f, 0.9f },
        { 100.0f, 500.0f, 0.6f, 0.9f },
        { 100.0f, 500.0f, 0.6f, 0.9f },
        { 100.0f, 500.0f, 0.6f, 0.9f },
        { 100.0f, 500.0f, 0.6f, 0.9f },
        { 100.0f, 500.0f, 0.6f, 0.9f },
        { 100.0f, 500.0f, 0.6f, 0.9f },
        { 100.0f, 500.0f, 0.6f, 0.9f },
        { 100.0f, 500.0f, 0.6f, 0.9f },
        { 0.0f, 0.0f, 0.0f, 0.0f },
    },
};

static f32 CamWaterClearancePushUp[4] = { 0.0f, 0.0f, 0.0f, 0.0f };

// Sdata
s16 CamProximityRepeatFrames[4] = { 0, 0, 0, 0 };

// Bss
static CameraController CameraControllers[4];
Camera Cameras[4];

void ResetCameraProximities(void) {
    Cameras[0].camProximity = 1;
    Cameras[1].camProximity = 1;
    Cameras[2].camProximity = 1;
    Cameras[3].camProximity = 1;
}

void InitCameras(void) {
    s16 i;
    s16 tables = NumHumanPlayers - 1;

    for (i = 0; i < NumHumanPlayers; i++) {
        Cameras[i].fallenCamActive = 0;
        Cameras[i].prevImpactMag = 0.0f;
        Cameras[i].impactWobbleFramesLeft = 0;
        Cameras[i].impactKind = 0;
        Cameras[i].catchUpWarnCooldown = 0;
        Cameras[i].catchUpWarnFrames = 0;
        Cameras[i].racerCatchingUp[0] = 0;
        Cameras[i].racerCatchingUp[1] = 0;
        Cameras[i].racerCatchingUp[2] = 0;
        Cameras[i].racerCatchingUp[3] = 0;
        Cameras[i].racerCatchingUp[4] = 0;
        Cameras[i].racerCatchingUp[5] = 0;
        Cameras[i].racerCatchingUp[6] = 0;
        Cameras[i].racerCatchingUp[7] = 0;
        Cameras[i].field52_0x14c = 0;
        Cameras[i].field53_0x150 = 0;
        Cameras[i].nearZ = 10.0f;
        Cameras[i].farZ = 16138.0f;
        CameraControllers[i].view = DefaultCameraController.view;
        CameraControllers[i].follow = DefaultCameraController.follow;
        CameraControllers[i].follow.waterLevel = CurrentWaterLevel;
        CameraControllers[i].follow.trailAnchorXZ.x = Cameras[i].jetSkiPos.x - 100.0f * Cameras[i].jetSkiForward.x;
        CameraControllers[i].follow.trailAnchorXZ.y = Cameras[i].jetSkiPos.z - 100.0f * Cameras[i].jetSkiForward.z;
        CameraControllers[i].view.currentFov = CameraControllers[i].view.targetFov =
            CamFovBaseTables[tables][Cameras[i].camProximity];
        CameraControllers[i].view.fovAnimSpeed = CamFovAnimSpeedTables[tables][Cameras[i].camProximity];
        CameraControllers[i].follow.currentDistToTarget = CameraControllers[i].follow.targetDistToTarget =
            CamDistBaseTables[tables][Cameras[i].camProximity];
        CameraControllers[i].follow.distToTargetAnimSpeed = CamDistAnimSpeedTables[tables][Cameras[i].camProximity];
        CameraControllers[i].follow.currentTilt = CameraControllers[i].follow.targetTilt =
            CamTiltBaseTables[tables][Cameras[i].camProximity];
        CameraControllers[i].follow.tiltAnimSpeed = CamTiltAnimSpeedTables[tables][Cameras[i].camProximity];
        Cameras[i].followTargetYOffset = Cameras[i].targetFollowTargetYOffset =
            CamYOffsetBaseTables[tables][Cameras[i].camProximity];
        Cameras[i].followTargetYOffsetAnimSpeed = CamYOffsetAnimSpeedTables[tables][Cameras[i].camProximity];
        Cameras[i].prevHorizSpeed = CameraControllers[i].follow.horizSpeed;
        CopyCamPosToCamera(i);
        CameraUpdateForwardAndUp(&Cameras[i]);
        BuildCameraViewAndProjMtx(i);
    }
}

void UpdateCameras(void) {
    int i;
    f32 prevX;
    f32 prevY;
    f32 prevZ;

    UpdateCameraInputAndTargets();

    for (i = 0; i < NumHumanPlayers; i++) {
        prevX = Cameras[i].camPos.x;
        prevY = Cameras[i].camPos.y;
        prevZ = Cameras[i].camPos.z;
        CameraControllers[i].follow.followTarget[0] = Cameras[i].jetSkiPos.x;
        CameraControllers[i].follow.followTarget[1] = Cameras[i].jetSkiPos.y + Cameras[i].followTargetYOffset;
        CameraControllers[i].follow.followTarget[2] = Cameras[i].jetSkiPos.z;
        CameraControllers[i].follow.waterLevel = CurrentWaterLevel;
        CameraControllers[i].follow.jetSkiForwardXZ.x = Cameras[i].jetSkiForward.x;
        CameraControllers[i].follow.jetSkiForwardXZ.y = Cameras[i].jetSkiForward.z;
        Cameras[i].prevHorizSpeed = CameraControllers[i].follow.horizSpeed;
        CameraControllers[i].follow.horizSpeed = sqrtf(Cameras[i].jetSkiVelXZ.x * Cameras[i].jetSkiVelXZ.x
                                                       + Cameras[i].jetSkiVelXZ.y * Cameras[i].jetSkiVelXZ.y);
        UpdateCameraFollowJetSki(i);
        UpdateCameraImpactWobble(i);
        CopyCamPosToCamera(i);
        {
            s32 surface = CurrentWaterLevel + GetWaveHeightAt(Cameras[i].camPos.x, Cameras[i].camPos.z);
            s32 minY = surface + 40;
            f32 push = Cameras[i].camPos.y < minY ? minY - Cameras[i].camPos.y : 0.0f;
            CamWaterClearancePushUp[i] = CamWaterClearancePushUp[i] + 0.08f * (push - CamWaterClearancePushUp[i]);
        }
        Cameras[i].camPos.y = Cameras[i].camPos.y + CamWaterClearancePushUp[i];
        Cameras[i].camPosDelta.x = Cameras[i].camPos.x - prevX;
        Cameras[i].camPosDelta.y = Cameras[i].camPos.y - prevY;
        Cameras[i].camPosDelta.z = Cameras[i].camPos.z - prevZ;
        CameraUpdateForwardAndUp(&Cameras[i]);
        BuildCameraViewAndProjMtx(i);
    }
}

void UpdateCameraImpactWobble(s32 player) {
    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK
    Camera* cam = &Cameras[player];
    CameraController* ctrl = &CameraControllers[player];
    f32 mag = 0.0f;
    s32 kind;
    Vec up;
    Mtx rot;

    if (JetSkis[player].impactMagWithBuoys) {
        mag = JetSkis[player].impactMagWithBuoys;
        kind = 0;
    } else if (JetSkis[player].impactMagWithCourseOutBuoys) {
        mag = JetSkis[player].impactMagWithCourseOutBuoys;
        kind = 1;
    } else if (JetSkis[player].impactMagWithOtherJetSki) {
        mag = JetSkis[player].impactMagWithOtherJetSki;
        kind = 2;
    } else if (JetSkis[player].impactMagWithWallsMaybe) {
        mag = JetSkis[player].impactMagWithWallsMaybe;
        kind = 3;
    } else if (JetSkis[player].impactMagWithRamps) {
        mag = JetSkis[player].impactMagWithRamps;
        kind = 4;
    } else if (JetSkis[player].impactMagWithCourseGround) {
        mag = JetSkis[player].impactMagWithCourseGround;
        kind = 5;
    } else if (JetSkis[player].impactMagWithBreakables) {
        mag = JetSkis[player].impactMagWithBreakables;
        kind = 6;
    }

    if (0.0f == cam->prevImpactMag && mag && cam->impactWobbleFramesLeft == 0) {
        cam->impactKind = kind;
        cam->impactWobbleFramesLeft = (s32)(0.5f + mag) * 2;
    }

    if (cam->impactWobbleFramesLeft != 0) {
        up.x = ctrl->view.camUp.x;
        up.y = ctrl->view.camUp.y;
        up.z = ctrl->view.camUp.z;
        MTXRotRad(rot, 'z',
                  (f32)(M_PI / 180.0) * CameraImpactWobbleCurves[cam->impactKind][cam->impactWobbleFramesLeft]);
        MTXMultVec(rot, &up, &up);
        ctrl->view.camUp.x = up.x;
        ctrl->view.camUp.y = up.y;
        ctrl->view.camUp.z = up.z;
        cam->impactWobbleFramesLeft--;
    }

    cam->prevImpactMag = mag;
}

// The original sets up the JetSkis address before the loop, ahead of every address that the backend's code motion
// hoists, so the source sets it there: `skis` is that guess (12 to 3).
// TODO: 3 wrong lines: with `skis`, the turbo test adds the field offset to the index (`addi; lwzx`) where the
// original adds the row first (`add; lwz 0xcb8`), which needs `JetSkis` itself as the base (refs/mwcc Operands_Add:
// a base in a register plus the index makes an indexed operand). With `JetSkis` read directly (12) the address is
// hoisted after PadStatus's: code motion always visits the stick read's blocks before the turbo test's.
// Matches (0) with `JetSkis` read directly and any read of a JetSkis field at a constant index before the loop
// (`DEBUG_PRINT("turbo %d", JetSkis[0].turboFramesLeft);`, `JetSkis[1]...`, `JetSkis[0].anim`): its `lis; addi`
// stays in the entry block, value numbering replaces the hoisted copy with it, and the dead load goes. Left out
// (2026-12-08) as a dead read with no meaning there (player 0, where the loop reads PlayerWindowToRender's ski;
// that index is 25). Real code that reads JetSkis before the loop and is then dropped would fit; none known.
// Also 0, fakematches: the row pointer in a variable that the IR can't propagate, `(ski = &skis[...])->turbo...`
// or `ski = skis; ski += PlayerWindowToRender;`. Tried (no gain): inline helpers on the row pointer or the index,
// `skis + i`, `&JetSkis[0]`, an outer `ski`, `skis` or `ski = &JetSkis[...]` assigned in the loop (propagated: 12).
// The y-follow lookup matches with proximity read again into the s16 local and the full expression in each arm:
// the test reads the field through the propagated expression and the arms through proximity, so the IR shares no
// address between them and only the backend's value numbering shares the row.
void UpdateCameraInputAndTargets(void) {
    s16 i;
    s16 tables = NumHumanPlayers - 1;
    JetSki* skis = JetSkis;
    PAD_STACK(0x24);

    for (i = 0; i < NumHumanPlayers; i++) {
        CameraFollow* follow;
        s16 prevProximity;
        s16 proximity;
        s16 boostIdx;
        s16 canControl;

        prevProximity = proximity = Cameras[i].camProximity;
        follow = &CameraControllers[i].follow;
        canControl = RaceControlModeMaybe != 0 && !(RaceContexts[i].raceFinished || RaceContexts[i].retireStatus);

        if (PadStatus[PlayerPadIdxMaybe[i]].substickY > 12 && canControl) {
            if (++CamProximityRepeatFrames[i] > 20 && proximity != NumCamProximityLevels[tables] - 1) {
                CamProximityRepeatFrames[i] = 0;
                proximity++;
            }
        } else if (PadStatus[PlayerPadIdxMaybe[i]].substickY < -12 && canControl) {
            if (++CamProximityRepeatFrames[i] > 20 && proximity != 0) {
                CamProximityRepeatFrames[i] = 0;
                proximity--;
            }
        } else {
            CamProximityRepeatFrames[i] = 20;
        }

        proximity = NextGameState == 10 ? 1 : proximity;
        if (proximity > NumCamProximityLevels[tables] - 1) {
            proximity = 0;
        } else if (proximity < 0) {
            proximity = NumCamProximityLevels[tables] - 1;
        }
        boostIdx = Cameras[i].camProximity = proximity;

        UpdateRacerCatchingUpWarning(i);

        if (skis[PlayerWindowToRender].turboFramesLeft != 0) {
            boostIdx += 4;
        }

        follow->isMaxProximity = Cameras[i].isMaxCamProximity = Cameras[i].camProximity == 3 ? 1 : 0;

        if (RaceControlModeMaybe == 3 && !RaceContexts[i].raceFinished && !RaceContexts[i].retireStatus) {
            s8 stick = PadStatus[PlayerPadIdxMaybe[i]].substickX;
            follow->targetLeftRightAngle = (stick > 12 || stick < -12) ? -stick : 0.0f;
        }

        if (prevProximity != Cameras[i].camProximity) {
            CameraControllers[i].view.targetFov = CamFovBaseTables[tables][Cameras[i].camProximity];
            follow->targetDistToTarget = CamDistBaseTables[tables][Cameras[i].camProximity];
            follow->targetTilt = CamTiltBaseTables[tables][Cameras[i].camProximity];
            Cameras[i].targetFollowTargetYOffset = CamYOffsetBaseTables[tables][Cameras[i].camProximity];
        } else if (Cameras[i].unk148 != 0) {
            if (CameraControllers[i].view.targetFov < CamSettleFov[Cameras[i].camProximity]) {
                CameraControllers[i].view.targetFov += CamSettleFovRate[Cameras[i].camProximity];
            }
            if (follow->targetDistToTarget > CamSettleDist[Cameras[i].camProximity]) {
                follow->targetDistToTarget -= CamSettleDistRate[Cameras[i].camProximity];
            }
            if (follow->targetTilt < CamSettleTilt[Cameras[i].camProximity]) {
                follow->targetTilt += CamSettleTiltRate[Cameras[i].camProximity];
            }
            if (Cameras[i].targetFollowTargetYOffset < CamSettleYOffset[Cameras[i].camProximity]) {
                Cameras[i].targetFollowTargetYOffset += CamSettleYOffsetRate[Cameras[i].camProximity];
            }
            Cameras[i].unk148--;
        } else if (CameraControllers[i].follow.horizSpeed > Cameras[i].prevHorizSpeed
                   && CameraControllers[i].follow.horizSpeed > 1.0f) {
            if (CameraControllers[i].view.targetFov < CamFovBoostTables[tables][boostIdx]) {
                CameraControllers[i].view.targetFov += CamFovRateTables[tables][boostIdx];
            }
            if (follow->targetDistToTarget > CamDistBoostTables[tables][boostIdx]) {
                follow->targetDistToTarget -= CamDistRateTables[tables][boostIdx];
            }
            if (follow->targetTilt < CamTiltBoostTables[tables][boostIdx]) {
                follow->targetTilt += CamTiltRateTables[tables][boostIdx];
            }
            if (Cameras[i].targetFollowTargetYOffset < CamYOffsetBoostTables[tables][boostIdx]) {
                Cameras[i].targetFollowTargetYOffset += CamYOffsetRateTables[tables][boostIdx];
            }
        } else {
            s16 rateIdx = Cameras[i].camProximity + 8;

            if (CameraControllers[i].view.targetFov > CamFovBaseTables[tables][Cameras[i].camProximity]) {
                CameraControllers[i].view.targetFov -= CamFovRateTables[tables][rateIdx];
            }
            if (follow->targetDistToTarget < CamDistBaseTables[tables][Cameras[i].camProximity]) {
                follow->targetDistToTarget += CamDistRateTables[tables][rateIdx];
            }
            if (follow->targetTilt > CamTiltBaseTables[tables][Cameras[i].camProximity]) {
                follow->targetTilt -= CamTiltRateTables[tables][rateIdx];
            }
            if (Cameras[i].targetFollowTargetYOffset > CamYOffsetBaseTables[tables][Cameras[i].camProximity]) {
                Cameras[i].targetFollowTargetYOffset -= CamYOffsetRateTables[tables][rateIdx];
            }
        }

        proximity = Cameras[i].camProximity;
        if (CameraControllers[i].follow.followTarget[1] < CamYFollowCurves[proximity][CourseId].minY) {
            CameraControllers[i].follow.yFollowFactor = CamYFollowCurves[proximity][CourseId].low;
        } else if (CameraControllers[i].follow.followTarget[1] > CamYFollowCurves[proximity][CourseId].maxY) {
            CameraControllers[i].follow.yFollowFactor = CamYFollowCurves[proximity][CourseId].high;
        } else {
            CameraControllers[i].follow.yFollowFactor =
                CamYFollowCurves[proximity][CourseId].low
                + (CameraControllers[i].follow.followTarget[1] - CamYFollowCurves[proximity][CourseId].minY)
                      / (CamYFollowCurves[proximity][CourseId].maxY - CamYFollowCurves[proximity][CourseId].minY)
                      * (CamYFollowCurves[proximity][CourseId].high - CamYFollowCurves[proximity][CourseId].low);
        }
    }
}

void UpdateCameraFollowJetSki(s32 player) {
    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK
    CameraController* ctrl = &CameraControllers[player];
    Camera* cam = &Cameras[player];
    CameraFollow* follow = &ctrl->follow;
    Vec2 dir;
    f32 lenSq;
    f32 scale;
    f32 yFollow;
    f32 height;
    f32 tmp;
    f32 t;
    PAD_STACK(0x18);

    ctrl->follow.currentDistToTarget = ctrl->follow.currentDistToTarget
                                       + ctrl->follow.distToTargetAnimSpeed
                                             * (ctrl->follow.targetDistToTarget - ctrl->follow.currentDistToTarget);
    ctrl->follow.currentTilt =
        ctrl->follow.currentTilt + ctrl->follow.tiltAnimSpeed * (ctrl->follow.targetTilt - ctrl->follow.currentTilt);
    cam->followTargetYOffset = cam->followTargetYOffset
                               + cam->followTargetYOffsetAnimSpeed
                                     * (cam->targetFollowTargetYOffset - cam->followTargetYOffset);
    ctrl->follow.currentLeftRightAngle = ctrl->follow.currentLeftRightAngle
                                         + 0.025f
                                               * (ctrl->follow.targetLeftRightAngle - ctrl->follow.currentLeftRightAngle);

    if (GameKind_80690fe6 == 2 || GameKind_80690fe6 == 7 || GameKind_80690fe6 == 4
        || (JetSkis[player].anim != ANIM_FALLEN && cam->fallenCamActive == 0) || RaceContexts[player].raceFinished
        || RaceContexts[player].retireStatus) {
        dir.x = follow->trailAnchorXZ.x - follow->followTarget[0];
        dir.y = follow->trailAnchorXZ.y - follow->followTarget[2];
    } else {
        GetFallenCamBehindDirMaybe(player, &dir);
    }

    lenSq = dir.x * dir.x + dir.y * dir.y;
    scale = follow->trailAnchorDist / sqrtf(lenSq);
    follow->trailAnchorXZ.x = follow->followTarget[follow->axisIdxX] + dir.x * scale;
    follow->trailAnchorXZ.y = follow->followTarget[follow->axisIdxZ] + dir.y * scale;

    {
        f32 yaw = follow->currentLeftRightAngle + atan2(dir.y, dir.x);
        f32 horiz = follow->currentDistToTarget * SinTable[((s32)((4096 / 360.0f) * follow->currentTilt) + 0x400) & 0xFFF];

        ctrl->view.camPos.x =
            follow->followTarget[0] + horiz * SinTable[((s32)((4096 / 360.0f) * yaw) + 0x400) & 0xFFF];
        ctrl->view.camPos.z = follow->followTarget[2] + horiz * SinTable[(s32)((4096 / 360.0f) * yaw) & 0xFFF];
    }
    height = follow->followTarget[follow->axisIdxY] - follow->waterLevel;
    height = follow->waterLevel + height * follow->yFollowFactor;
    tmp = follow->currentDistToTarget * SinTable[(s32)((4096 / 360.0f) * follow->currentTilt) & 0xFFF];
    ctrl->view.camPos.y = tmp + height;

    t = follow->horizSpeed * follow->lookAheadSpeedScale;
    t = t < follow->lookAheadSpeedThreshold ? t / follow->lookAheadSpeedThreshold : 1.0f;
    t = (3.0f - 2.0f * t) * (t * t);
    {
        f32 aheadX = follow->jetSkiForwardXZ.x * t;
        f32 aheadZ = follow->jetSkiForwardXZ.y * t;
        f32 side = -(dir.x * aheadX + dir.y * aheadZ) / lenSq;

        dir.x = follow->lookAheadScale * (aheadX + dir.x * side);
        dir.y = follow->lookAheadScale * (aheadZ + dir.y * side);
    }

    // TODO: weird that tmp is reused.
    tmp = sqrtf(dir.x * dir.x + dir.y * dir.y);
    if (tmp > follow->maxLookAheadDist) {
        f32 clamp = follow->maxLookAheadDist / tmp;
        dir.x *= clamp;
        dir.y *= clamp;
    }
    ctrl->view.camLookAt.x = follow->followTarget[0] + dir.x;
    ctrl->view.camLookAt.z = follow->followTarget[2] + dir.y;

    if (follow->isMaxProximity != 0) {
        ctrl->view.targetCamUp.x = 5.0f * dir.x * follow->bankFactor;
        ctrl->view.targetCamUp.y = follow->maxLookAheadDist;
        ctrl->view.targetCamUp.z = 5.0f * dir.y * follow->bankFactor;
    } else {
        ctrl->view.targetCamUp.x = 0.0f;
        ctrl->view.targetCamUp.y = 1.0f;
        ctrl->view.targetCamUp.z = 0.0f;
    }

    if (follow->followTarget[1] <= follow->lookAtYFollowBlendMinY) {
        yFollow = follow->lookAtYFollowLow;
    } else if (follow->followTarget[1] >= follow->lookAtYFollowBlendMaxY) {
        yFollow = follow->lookAtYFollowHigh;
    } else {
        f32 blend = (follow->followTarget[1] - follow->lookAtYFollowBlendMinY)
                    / (follow->lookAtYFollowBlendMaxY - follow->lookAtYFollowBlendMinY);
        yFollow = follow->lookAtYFollowLow + blend * blend * (follow->lookAtYFollowHigh - follow->lookAtYFollowLow);
    }
    ctrl->view.camLookAt.y = follow->waterLevel + yFollow * (follow->followTarget[1] - follow->waterLevel);

    ctrl->view.camUp.x = ctrl->view.camUp.x + ctrl->view.camUpAnimSpeed * (ctrl->view.targetCamUp.x - ctrl->view.camUp.x);
    ctrl->view.camUp.y = ctrl->view.camUp.y + ctrl->view.camUpAnimSpeed * (ctrl->view.targetCamUp.y - ctrl->view.camUp.y);
    ctrl->view.camUp.z = ctrl->view.camUp.z + ctrl->view.camUpAnimSpeed * (ctrl->view.targetCamUp.z - ctrl->view.camUp.z);
    ctrl->view.currentFov = ctrl->view.currentFov + ctrl->view.fovAnimSpeed * (ctrl->view.targetFov - ctrl->view.currentFov);
    ctrl->view.currentOffX =
        ctrl->view.currentOffX + ctrl->view.offXAnimSpeed * (ctrl->view.targetOffX - ctrl->view.currentOffX);
    ctrl->view.currentOffY =
        ctrl->view.currentOffY + ctrl->view.offYAnimSpeed * (ctrl->view.targetOffY - ctrl->view.currentOffY);
}

void GetFallenCamBehindDirMaybe(s32 player, Vec2* out) {
    Camera* cam = &Cameras[player];
    CameraFollow* follow = &CameraControllers[player].follow;

    if (JetSkis[player].anim == ANIM_FALLEN) {
        Vec2 toAnchor;
        f32 buoyX;
        f32 buoyZ;

        if (cam->fallenCamActive == 0) {
            s16 nearest;
            s16 next;
            Buoy* buoy;

            cam->fallenCamActive = 1;
            nearest = FindNearestBuoy(follow->followTarget[0], follow->followTarget[2]);
            next = nearest;
            next++;
            if (next >= NumBuoys) {
                next = StartFinishBuoyIndex;
            }
            buoy = &TrackBuoyArray[next];
            cam->nextBuoyXZ.x = buoy->position.x;
            cam->nextBuoyXZ.y = buoy->position.z;
        }
        toAnchor.x = follow->trailAnchorXZ.x - follow->followTarget[0];
        toAnchor.y = follow->trailAnchorXZ.y - follow->followTarget[2];
        buoyX = -(cam->nextBuoyXZ.x - follow->followTarget[0]);
        buoyZ = -(cam->nextBuoyXZ.y - follow->followTarget[2]);
        out->x = toAnchor.x + (buoyX - toAnchor.x) / 60.0f;
        out->y = toAnchor.y + (buoyZ - toAnchor.y) / 60.0f;
    } else if (cam->fallenCamActive != 0) {
        Vec2 toAnchor; // unused, needed for the stack frame size
        f32 anchorX;
        f32 anchorZ;
        f32 buoyX;
        f32 buoyZ;

        if (follow->horizSpeed > 6.0f) {
            cam->fallenCamActive = 0;
        }
        anchorX = follow->trailAnchorXZ.x - follow->followTarget[0];
        anchorZ = follow->trailAnchorXZ.y - follow->followTarget[2];
        buoyX = -(cam->nextBuoyXZ.x - follow->followTarget[0]);
        buoyZ = -(cam->nextBuoyXZ.y - follow->followTarget[2]);
        out->x = anchorX + (buoyX - anchorX) / 60.0f;
        out->y = anchorZ + (buoyZ - anchorZ) / 60.0f;
    }
}

s16 FindNearestBuoy(f32 x, f32 z) {
    f32 dx = x - TrackBuoyArray[0].position.x;
    f32 dz = z - TrackBuoyArray[0].position.z;
    f32 best = dx * dx + dz * dz;
    s16 nearest = 0;
    s16 i;

    for (i = 1; i < NumBuoys; i++) {
        f32 d;

        dx = x - TrackBuoyArray[i].position.x;
        dz = z - TrackBuoyArray[i].position.z;
        d = dx * dx + dz * dz;
        if (d < best) {
            best = d;
            nearest = i;
        }
    }
    return nearest;
}

void CopyCamPosToCamera(s32 player) {
    CameraController* ctrl = &CameraControllers[player];

    Cameras[player].camLookAt.x = ctrl->view.camLookAt.x;
    Cameras[player].camLookAt.y = ctrl->view.camLookAt.y;
    Cameras[player].camLookAt.z = ctrl->view.camLookAt.z;
    Cameras[player].camPos.x = ctrl->view.camPos.x;
    Cameras[player].camPos.y = ctrl->view.camPos.y;
    Cameras[player].camPos.z = ctrl->view.camPos.z;
    Cameras[player].camUp.x = ctrl->view.camUp.x;
    Cameras[player].camUp.y = ctrl->view.camUp.y;
    Cameras[player].camUp.z = ctrl->view.camUp.z;
    Cameras[player].currentFov = ctrl->view.currentFov;
    Cameras[player].field9_0x60 = ctrl->view.currentOffX;
    Cameras[player].tiltMaybe = ctrl->view.currentOffY;
}

void CameraUpdateForwardAndUp(Camera* cam) {
    f32 xzSq;
    f32 lenSq;
    f32 scale;
    f32 dot;

    cam->camForward.x = cam->camLookAt.x - cam->camPos.x;
    cam->camForward.y = cam->camLookAt.y - cam->camPos.y;
    cam->camForward.z = cam->camLookAt.z - cam->camPos.z;

    xzSq = cam->camForward.x * cam->camForward.x + cam->camForward.z * cam->camForward.z;
    lenSq = xzSq + cam->camForward.y * cam->camForward.y;

    scale = 1.0f / sqrtf(xzSq);
    cam->field13_0x70 = cam->camForward.x * scale;
    cam->field14_0x74 = cam->camForward.z * scale;

    scale = 1.0f / sqrtf(lenSq);
    cam->camForward.x *= scale;
    cam->camForward.y *= scale;
    cam->camForward.z *= scale;

    dot = (cam->camUp.z * cam->camForward.z + (cam->camUp.x * cam->camForward.x + cam->camUp.y * cam->camForward.y))
          / lenSq;
    cam->camUp.x -= cam->camForward.x * dot;
    cam->camUp.y -= cam->camForward.y * dot;
    cam->camUp.z -= cam->camForward.z * dot;

    scale = 1.0f / (cam->camUp.z * cam->camUp.z + (cam->camUp.x * cam->camUp.x + cam->camUp.y * cam->camUp.y));
    cam->camUp.x *= scale;
    cam->camUp.y *= scale;
    cam->camUp.z *= scale;
}

void BuildCameraViewAndProjMtx(s32 player) {
    Vec pos;
    Vec target;
    Vec up;

    pos.x = Cameras[player].camPos.x;
    pos.y = Cameras[player].camPos.y;
    pos.z = Cameras[player].camPos.z;
    target.x = Cameras[player].camLookAt.x;
    target.y = Cameras[player].camLookAt.y;
    target.z = Cameras[player].camLookAt.z;
    up.x = Cameras[player].camUp.x;
    up.y = Cameras[player].camUp.y;
    up.z = Cameras[player].camUp.z;
    C_MTXLookAt(Cameras[player].viewMtxMaybe, &pos, &up, &target);
    Camera_MTXPerspectiveOffset(Cameras[player].currentFov, (f32)pRenderMode->fbWidth / (f32)pRenderMode->xfbHeight,
                                Cameras[player].nearZ, Cameras[player].farZ, Cameras[player].field9_0x60,
                                Cameras[player].tiltMaybe, Cameras[player].projMtx);
}

s32 UpdateRacerCatchingUpWarning(s32 player) {
    s32 i;
    s32 j;
    s32 warning;
    s32 anyCatchingUp;
    PAD_STACK(8);

    if (RaceContexts[player].rank > 6) {
        return 0;
    }

    if (Cameras[player].catchUpWarnCooldown != 0) {
        Cameras[player].catchUpWarnCooldown--;
        return 0;
    }

    anyCatchingUp = 0;
    for (i = 0; i < NumCharactersInRace; i++) {
        anyCatchingUp |= Cameras[player].racerCatchingUp[i];
    }

    warning = 0;
    for (j = 0; j < NumCharactersInRace; j++) {
        if (Cameras[player].racerCatchingUp[j] != 0) {
            if (CpuRacerStates[j].closeBehindP1) {
                if (Cameras[player].catchUpWarnFrames >= 6) {
                    if (Cameras[player].catchUpWarnFrames < 90) {
                        Cameras[player].catchUpWarnFrames++;
                    }
                    warning = 1;
                } else {
                    Cameras[player].catchUpWarnFrames++;
                }
            } else {
                Cameras[player].racerCatchingUp[j] = 0;
            }
        } else if (UNITS_TO_KMH(JetSkis[player].curSpeed) > 70.0f) {
            if ((CpuRacerStates[j].prevFarBehindP1_b & CpuRacerStates[j].closeBehindP1_b)
                && JetSkis[player].anim == ANIM_REGULAR && anyCatchingUp == 0 && !MultiPitCrewLoaded) {
                QueueVoiceSfx(0x18, 0, 7, 0, 10, 0);
            }
            if ((CpuRacerStates[j].prevFarBehindP1 & CpuRacerStates[j].closeBehindP1)
                && JetSkis[player].anim == ANIM_REGULAR) {
                Cameras[player].racerCatchingUp[j] = 1;
            }
        }
    }

    if (Cameras[player].catchUpWarnFrames > 0 && Cameras[player].catchUpWarnFrames < 90) {
        Cameras[player].catchUpWarnFrames++;
        warning = 1;
    }
    if (warning == 0 && Cameras[player].catchUpWarnFrames >= 90) {
        Cameras[player].catchUpWarnFrames = 0;
        Cameras[player].catchUpWarnCooldown = 150;
    }
    return warning;
}
