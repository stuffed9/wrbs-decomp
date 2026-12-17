#ifndef WR_JETSKI_H
#define WR_JETSKI_H

// Field names come from Ghidra; a Maybe in a name means that it is not certain.

#include <dolphin.h>
#include <wr/qvstruct.h>
#include <version.h>

// A speed in world units per frame, in km/h: the same speed per second at FRAMES_PER_SEC, 25 in PAL
#if VERSION == VERSION_PAL
#define KMH_PER_UNIT 2.25f
#else
#define KMH_PER_UNIT 2.7f
#endif
#define UNITS_TO_KMH(speed) (KMH_PER_UNIT * (speed))
#define KMH_TO_UNITS(speed) ((speed) / KMH_PER_UNIT)

// The physics substeps per frame: a human player's jet ski steps SUBSTEPS times a frame, a CPU's steps once
// with its forces scaled by SUBSTEPS. 5 in PAL: 125 steps a second, near the 120 of the 30 Hz builds.
#if VERSION == VERSION_PAL
#define SUBSTEPS 5
#else
#define SUBSTEPS 4
#endif

// The length of a turbo, from a full meter or a turbo ring, in substeps (name fabricated)
#define TURBO_STEPS (55 * SUBSTEPS)

#define MAX_RACERS 8
#define MAX_HUMAN_PLAYERS 4

typedef struct JetSki JetSki;
typedef struct HullPoint HullPoint;
typedef struct RiderJoint RiderJoint;

typedef enum RiderAnim {
    ANIM_NONE = -1,
    ANIM_JANKY = 0,
    ANIM_GET_UP_FAST = 1,
    ANIM_WAVE_CROWD = 2,
    ANIM_OVERTAKE_WAVE_RIGHT = 3,
    ANIM_OVERTAKE_WAVE_LEFT = 4,
    ANIM_DODGE_LEFT = 5,
    ANIM_DODGE_RIGHT = 6,
    ANIM_CELEBRATE_BIG = 7,
    ANIM_CELEBRATE = 8,
    ANIM_SAD = 9,
    ANIM_RETIRE = 10,
    ANIM_HANDSTAND = 11,
    ANIM_BACKWARDS = 12,
    ANIM_IDLE = 13,
    ANIM_STANDING = 14,
    ANIM_HEEL_CLICKER = 15,
    ANIM_CELEBRATE_SMALL = 16,
    ANIM_LEFT_CANCAN = 17,
    ANIM_RIGHT_CANCAN = 18,
    ANIM_NACNAC = 19,
    ANIM_COWBOY = 20,
    ANIM_BULLET = 21,
    ANIM_SUPERMAN = 22,
    ANIM_FLIP_SUB = 23,
    ANIM_GET_UP_STRUGGLE = 24,
    ANIM_CELEBRATE_WAVE_CROWD = 25,
    ANIM_UNUSED_26 = 26,
    ANIM_UNUSED_27 = 27,
    ANIM_UNUSED_28 = 28,
    ANIM_UNUSED_29 = 29,
    ANIM_REGULAR = 30,
    ANIM_FALLEN = 31,
    ANIM_HOLD_ON = 32,
    ANIM_33 = 33 // TODO: name. Posed like ANIM_REGULAR, from frame 9 of ANIM_JANKY (SampleAnimToPoseSlot)
} RiderAnim;

typedef struct PlayerInput {
    u16 held; // 0x0
    u16 pressed; // 0x2
    u16 released; // 0x4
    u16 prev; // 0x6
    s8 stickX; // 0x8
    s8 stickY; // 0x9
} PlayerInput;

typedef struct MovingAvg30 {
    s32 writeIdx; // 0x0
    f32 avg; // 0x4
    f32 samples[30]; // 0x8
} MovingAvg30;

typedef struct HullConstraint {
    HullPoint* a; // 0x0
    HullPoint* b; // 0x4
    f32 corrFactorMaybe; // 0x8
} HullConstraint;

typedef struct RiderJointLink {
    RiderJoint* a; // 0x0
    RiderJoint* b; // 0x4
    f32 restLength; // 0x8
} RiderJointLink;

typedef struct BoneFrame {
    Vec pos; // 0x0
    Vec dir; // 0xC
    Vec up; // 0x18
} BoneFrame;

typedef struct PoseSlot {
    s32 numBones; // 0x0
    BoneFrame* bones; // 0x4
} PoseSlot;

typedef struct HullPoint {
    Vec pos; // 0x0
    Vec vel; // 0xC
    f32 stationFactorMaybe; // 0x18
    u32 flags; // 0x1C
    Vec groundNormalMaybe; // 0x20
    f32 groundDistMaybe; // 0x2C
    s16 groundSurfaceType; // 0x30
    s16 field7_0x32; // 0x32
} HullPoint;

typedef struct RiderJoint {
    s32 mode; // 0x0
    Vec pos; // 0x4
    Vec targetPos; // 0x10
    Vec delta; // 0x1C
} RiderJoint;

// fabricated names. The bones of a PoseSlot, which are also the tracks of a rider animation.
// A bone starts at its pos and points along its dir to the next joint down the limb.
// Left and right are the rider's, checked in Dolphin.
typedef enum RiderBone {
    BONE_LEFT_FOOT = 0, // ankle to toe
    BONE_LEFT_SHIN = 1,
    BONE_LEFT_THIGH = 2,
    BONE_RIGHT_FOOT = 3,
    BONE_RIGHT_SHIN = 4,
    BONE_RIGHT_THIGH = 5,
    BONE_PELVIS = 6, // points to the middle of the hips
    BONE_ABDOMEN = 7, // the pelvis to JOINT_SPINE, short
    BONE_CHEST = 8, // JOINT_SPINE to the neck, the shoulders hang from it
    BONE_NECK = 9,
    BONE_HEAD = 10, // points where the rider looks
    BONE_LEFT_HAND = 11, // wrist to fingers
    BONE_LEFT_FOREARM = 12,
    BONE_LEFT_UPPER_ARM = 13,
    BONE_RIGHT_HAND = 14,
    BONE_RIGHT_FOREARM = 15,
    BONE_RIGHT_UPPER_ARM = 16,
    BONE_HANDLEBAR = 17, // points from the right grip to the left grip
    BONE_STEERING_COLUMN = 18, // from the front of the jetski up to the handlebar
    BONE_JETSKI = 19,
    NUM_RIDER_BONES = 20
} RiderBone;

// fabricated names. The joints of JetSki.riderJoints, the points of the rider's ragdoll.
typedef enum RiderJointId {
    JOINT_HEAD_FRONT = 0, // a point in front of the face, along BONE_HEAD
    JOINT_HEAD = 1, // the top of the neck
    JOINT_NECK = 2, // the bottom of the neck
    JOINT_SPINE = 3, // between BONE_ABDOMEN and BONE_CHEST
    JOINT_PELVIS = 4,
    JOINT_LEFT_SHOULDER = 5,
    JOINT_LEFT_ELBOW = 6,
    JOINT_LEFT_WRIST = 7,
    JOINT_LEFT_FINGERS = 8, // the end of BONE_LEFT_HAND, mode 2 when it holds the grip
    JOINT_LEFT_HIP = 9,
    JOINT_LEFT_KNEE = 10,
    JOINT_LEFT_ANKLE = 11,
    JOINT_LEFT_TOE = 12, // the end of BONE_LEFT_FOOT
    JOINT_RIGHT_SHOULDER = 13,
    JOINT_RIGHT_ELBOW = 14,
    JOINT_RIGHT_WRIST = 15,
    JOINT_RIGHT_FINGERS = 16, // mode 3 when it holds the grip
    JOINT_RIGHT_HIP = 17,
    JOINT_RIGHT_KNEE = 18,
    JOINT_RIGHT_ANKLE = 19,
    JOINT_RIGHT_TOE = 20,
    JOINT_JETSKI = 21,
    JOINT_STEERING_COLUMN = 22, // its bottom, at the front of the jetski
    JOINT_HANDLEBAR = 23,
    JOINT_LEFT_GRIP = 24,
    JOINT_RIGHT_GRIP = 25,
    JOINT_JETSKI_FRONT = 26, // 10 units ahead of JOINT_JETSKI
    NUM_RIDER_JOINTS = 27
} RiderJointId;

typedef struct JetSkiCollisionProbes {
    Vec pos; // 0x0
    Vec vel; // 0xC
    Vec prevPos; // 0x18
    HullPoint* hullApexPoint; // 0x24
    HullPoint* leftBottomPoint; // 0x28
    HullPoint* rightBottomPoint; // 0x2C
} JetSkiCollisionProbes;

// A rider vertex in the skin file, blended from 1 or 2 bones. The file stores offsets, which
// ReadJetSkiSkinARAM turns into pointers.
typedef struct RiderSkinVert {
    u16 numBones; // 0x0
    Vec* pos; // 0x4: numBones entries, in the space of each bone
    Vec* nrm; // 0x8: numBones entries
    u16* boneIdx; // 0xC: numBones entries
    f32* weights; // 0x10: numBones entries, NULL with 1 bone
} RiderSkinVert;

typedef struct JetSki {
    f32 gravityY; // 0x0
    f32 stationFactorNear; // 0x4
    f32 stationFactorFar; // 0x8
    f32 hullVelDamping; // 0xC
    f32 verticalVelocityRetention; // 0x10
    f32 lateralVelocityRetention; // 0x14
    f32 buoyancyForceScale; // 0x18
    f32 buoyancyForceCapScaleMaybe; // 0x1C
    f32 hullConstraintSoftness; // 0x20
    s32 field9_0x24; // 0x24
    u32 lastHullPointIdx; // 0x28
    s32 lastConstraintIdx; // 0x2C
    HullPoint* hullPointsPtr; // 0x30
    HullConstraint* hullConstraintsPtr; // 0x34
    f32* hullConstraintRestLenPtr; // 0x38
    f32 minConstraintLen; // 0x3C
    f32 maxConstraintLen; // 0x40
    Vec position; // 0x44
    Vec hullCenterVel; // 0x50
    Vec hullMoveDir; // 0x5C
    f32 hullSubstepSpeed; // 0x68
    Vec forwardDir; // 0x6C
    Vec upDir; // 0x78
    Vec leftDir; // 0x84
    HullPoint hullPoints[12]; // 0x90
    HullConstraint hullConstraints[66]; // 0x300
    f32 hullConstraintRestLen[66]; // 0x618
    f32 baseStationFactorsMaybe[12]; // 0x720
    RiderJoint riderJoints[NUM_RIDER_JOINTS]; // 0x750
    RiderJointLink riderLinks[24]; // 0xB88
    PlayerInput input; // 0xCA8
    u8 unkCB2[2]; // 0xCB2
    s32 turboMeter; // 0xCB4
    s32 turboFramesLeft; // 0xCB8
    s32 stuntHoldBonusCount; // 0xCBC
    f32 stuntHoldBonusTimer; // 0xCC0
    RiderAnim lastStuntAnim; // 0xCC4
    s32 lastStuntAnimFrame; // 0xCC8
    s32 stuntRepeatCount; // 0xCCC
    s32 smoothedStickX; // 0xCD0
    s32 committedCharacter; // 0xCD4
    s32 character; // 0xCD8
    s32 looseTight; // 0xCDC
    s32 accelSpeed; // 0xCE0
    s32 dragginess; // 0xCE4
    s32 frameNumOnJetSki; // 0xCE8
    Vec velocity; // 0xCEC
    Vec acceleration; // 0xCF8
    f32 curSpeed; // 0xD04
    f32 maxAchievedSpeed; // 0xD08
    f32 avgSpeed; // 0xD0C
    f32 throttleHeld; // 0xD10
    f32 turboBarNormalized; // 0xD14
    Vec throttleForwardComponent; // 0xD18
    Vec smthLeftRightTurnVector; // 0xD24
    f32 turnTightness; // 0xD30
    f32 noThrottleTurnTightness; // 0xD34
    f32 baseSpeedFactor; // 0xD38
    f32 zeroSpeedThrust; // 0xD3C
    f32 maxSpeedModifier; // 0xD40
    f32 zeroSpeedThrustRatio; // 0xD44
    f32 turboEffectModifier; // 0xD48
    f32 peakThrustSpeed; // 0xD4C
    f32 belowPeakCurvePhaseScale; // 0xD50
    f32 belowPeakThrustDip; // 0xD54
    f32 abovePeakCurvePhaseScale; // 0xD58
    f32 abovePeakThrustDrop; // 0xD5C
    Vec prevFramePosition; // 0xD60
    f32 lowSpeedYawForce; // 0xD6C
    f32 field73_0xd70; // 0xD70
    f32 riderVertSwayRest; // 0xD74
    f32 field75_0xd78; // 0xD78
    f32 field76_0xd7c; // 0xD7C
    f32 riderVertSway; // 0xD80
    f32 riderForeAftSway; // 0xD84
    Vec riderAnchorPosMaybe; // 0xD88
    Vec riderAnchorVelMaybe; // 0xD94
    Vec riderAnchorAccelMaybe; // 0xDA0
    f32 impactMagWithBuoys; // 0xDAC
    f32 impactMagWithCourseOutBuoys; // 0xDB0
    f32 impactMagWithOtherJetSki; // 0xDB4
    f32 impactMagWithWallsMaybe; // 0xDB8
    f32 impactMagWithRamps; // 0xDBC
    f32 impactMagWithCourseGround; // 0xDC0
    f32 impactMagWithBreakables; // 0xDC4
    u8 lastWallContactType; // 0xDC8
    u8 lastObjContactType; // 0xDC9
    u8 lastGroundSurfaceType; // 0xDCA
    u8 contactHistoryBits; // 0xDCB
    RiderAnim anim; // 0xDCC
    s32 animFrame; // 0xDD0
    RiderAnim nextAnim; // 0xDD4
    u32 nextAnimFrame; // 0xDD8
    u16 freezeNextAnimFrameInBlend; // 0xDDC
    u16 throtte; // 0xDDE
    s32 simulateHandlebar; // 0xDE0
    s32 stillFramesBeforeIdle; // 0xDE4
    s32 int_0xde8; // 0xDE8
    s32 fallenRecoveryCounter; // 0xDEC
    s32 numSubmergedHullPoints; // 0xDF0
    u16 isWet; // 0xDF4
    u16 justEnteredWater; // 0xDF6
    u16 justLeftWater; // 0xDF8
    u16 wasWet; // 0xDFA
    u16 riderHeadUnderwaterPrev; // 0xDFC
    u16 riderHeadUnderwater; // 0xDFE
    s32 e00_riderOrSkeletonIndexMaybe; // 0xE00
    PoseSlot poseSlots[3]; // 0xE04
    s32 poseSlotPrev; // 0xE1C
    s32 poseSlotCur; // 0xE20
    s32 poseSlotSpare; // 0xE24
    f32 animBlendFactor; // 0xE28
    f32 animBlendStep; // 0xE2C
    f32 headingMtx2d[2][2]; // 0xE30
    s16 getUpHoldTimerMaybe; // 0xE40
    u8 unkE42[2]; // 0xE42
    f32 pitchTorqueOffAxisFalloff; // 0xE44
    f32 pitchTorqueGainFwd; // 0xE48
    f32 pitchTorqueGainBack; // 0xE4C
    s32 holdOnFrames; // 0xE50
    f32 throttleForceScale; // 0xE54
    s32 getUpStruggleFlagMaybe; // 0xE58
    f32 turnBoostMaxSpeed; // 0xE5C
    f32 turnBoostAmount; // 0xE60
    f32 effectiveTurnRate; // 0xE64
    f32 sideSlipGain; // 0xE68
    f32 slipRollGain; // 0xE6C
    f32 slipRollGainBase; // 0xE70
    s32 diveState; // 0xE74
    s32 lastFrameLeft; // 0xE78
    s32 lastFrameRight; // 0xE7C
    s32 lastFrameUp; // 0xE80
    s32 lastFrameDown; // 0xE84
    f32 trickTorque; // 0xE88
    s32 field142_0xe8c; // 0xE8C
    Vec collNormal; // 0xE90
    f32 stickPitchTorque; // 0xE9C
    s32 diveFrameCounter; // 0xEA0
    f32 field146_0xea4; // 0xEA4
    f32 field147_0xea8; // 0xEA8
    f32 hullBuoyancyHeightOffsetMaybe; // 0xEAC
    f32 crouchDipFactor; // 0xEB0
    s16 inputEnabledMaybe; // 0xEB4
    s16 onRamp; // 0xEB6: a hull point touched a ramp OBB this frame
    f32 steerCos; // 0xEB8
    f32 steerSin; // 0xEBC
    f32 lateralVelocityRetentionBase; // 0xEC0
    f32 airSpinAmountMaybe; // 0xEC4
    s32 lastFrameDownWithoutA; // 0xEC8
    u16 stickDirMask; // 0xECC
    u16 stickDirPrevMask; // 0xECE
    u16 stickCircleCountCCW; // 0xED0
    u16 stickCircleCountCW; // 0xED2
    u16 lastNewStickDirMask; // 0xED4
    u16 framesSinceNewStickDir; // 0xED6
    u16 hardStickInput; // 0xED8
    u16 hitOtherJetSkiMaybe; // 0xEDA
    s16 someCommandMaybe_0xedc; // 0xEDC
    u8 unkEDE[2]; // 0xEDE
    s16 trickState; // 0xEE0
    s16 trickLandCelebrateStateMaybe; // 0xEE2
    s16 landingCountdownMaybe; // 0xEE4
    u16 capsizeTimerMaybe; // 0xEE6
    u16 hullStationFactorsModifiedMaybe; // 0xEE8
    u8 unkEEA[2]; // 0xEEA
    JetSkiCollisionProbes collisionProbesMaybe[4]; // 0xEEC
    f32 crashThresholdBuoys; // 0xFAC
    f32 crashThresholdCourseOutBuoys; // 0xFB0
    f32 crashThresholdWalls; // 0xFB4
    f32 crashThresholdGround; // 0xFB8
    f32 crashThresholdRamps; // 0xFBC
    f32 crashThresholdOtherJetSki; // 0xFC0
    s32 numFramesAccelOnGround; // 0xFC4
    MovingAvg30 sideSlipAvg; // 0xFC8
    f32 sideSlipMaybe; // 0x1048
    f32 riderVertSwayRatio; // 0x104C
    f32 riderForeAftSwayRatio; // 0x1050
    s32 crouchFrames; // 0x1054
    f32 crouchBlend; // 0x1058
    s32 shoulderLeanCounter; // 0x105C
    f32 shoulderLeanAmount; // 0x1060
    s32 overtakeWaveState; // 0x1064
    s32 dodgeAnimState; // 0x1068
    s32 speedLurchPhaseMaybe; // 0x106C
    s32 lookAtRacerState; // 0x1070
    s32 lookAtRacerTimer; // 0x1074
    Vec barrelRollImpulsePrev; // 0x1078
    u32 field197_0x1084; // 0x1084
    RiderAnim requestedAnimMaybe; // 0x1088
    u16 dolphinMode; // 0x108C
    u16 isCpuControlled; // 0x108E
    s32 framesBeached; // 0x1090
    s32 upsideDownFlipCount; // 0x1094
    u32 impactSfxMaybe; // 0x1098
    s32 numFramesInAir; // 0x109C
    u16 crashPendingMaybe; // 0x10A0
    u16 fallOntoGroundMaybe; // 0x10A2
    s16 airTrickStarted; // 0x10A4
    u8 unk10A6[2]; // 0x10A6
    s32 animLoopRepeatCount; // 0x10A8
    s32 field211_0x10ac; // 0x10AC
    s32 field212_0x10b0; // 0x10B0
    s16 isUpsideDown; // 0x10B4
    s16 wasUpsideDown; // 0x10B6
    s16 unk10B8; // 0x10B8
    s16 rumbleContactLatch; // 0x10BA
    s32 riderState; // 0x10BC
    void (*riderStateUpdateFunc)(JetSki*, s32); // 0x10C0
    void (*riderStateAnimFrameFunc)(JetSki*, s32, s32); // 0x10C4
    void (*setRiderStateFunc)(JetSki*, s32); // 0x10C8
    s8 smthCanCollide; // 0x10CC
    u8 lightMapAlphaAtPos; // 0x10CD
    u8 unk10CE[2]; // 0x10CE
    QvStruct qvStructs[4]; // 0x10D0
    RiderSkinVert* riderSkinVerts; // 0x1160
    Vec* riderVertViewPos; // 0x1164
    Vec* riderVertViewNormal; // 0x1168
    s32 numRiderVerts; // 0x116C
    s32 customColorIdx; // 0x1170
    s8 skipCpuUpdate; // 0x1174
    u8 unk1175; // 0x1175
    s16 landingSlideFramesLeft; // 0x1176
    s16 landingSlideEndedMaybe; // 0x1178
    s16 landingSlideDuration; // 0x117A
    Vec prevPos; // 0x117C
    Vec prevForwardDir; // 0x1188
    s16 impactStunFramesMaybe; // 0x1194
    s16 leftRollWindupFrames; // 0x1196
    s16 rightRollWindupFrames; // 0x1198
    s16 rollWindupDir; // 0x119A
} JetSki;

// Fails to compile (negative array size) when the size is wrong
typedef char JetSkiSizeCheck[sizeof(JetSki) == 0x119C ? 1 : -1];

#endif // WR_JETSKI_H
