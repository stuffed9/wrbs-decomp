#include <dolphin.h>
#include <placeholder.h>
#include <libc/math.h>
#include <libc/string.h>
#include <wr/jetski.h>
#include <wr/racecontext.h>
#include <wr/rideranim.h>
#include <wr/wrAnim.h>
#include <wr/wrRiderSkeleton.h>
#include <wr/wrRider.h>
#include <wr/wrRiderAnim.h>

// The rider's joints: the springs and links between them, the pose sampled for the current animation,
// and the per-frame update that blends the pose and solves the joints against the jetski.

// The jetski's left, up and forward directions, saved while the basis is levelled for the rider
typedef struct JetSkiBasis {
    Vec left; // 0x0
    Vec up; // 0xC
    Vec forward; // 0x18
} JetSkiBasis;

// Counts how many times the current frame was repeated; the frame advances after holdFrames[frame % 2] calls
typedef struct AnimFrameHold {
    u16 count; // 0x0
    u16 pad; // 0x2
    u16 holdFrames[2]; // 0x4
} AnimFrameHold;

extern JetSki JetSkis[];
extern JetSkiBasis SavedJetSkiBasis;
extern const s8 RiderLinkJoints[24][2]; // the two riderJoints of each riderLink
extern RaceContext RaceContexts[];
extern s16 RaceControlModeMaybe;
extern s16 GameKind_80690fe6;
extern s32 NumCharactersInRace;
extern s32 RacePhaseMaybe;
extern s16 NumHumanPlayers;
extern f64 pow(f64 x, f64 y);

// The tables below are [character] unless noted.
// Several are used by the other rider TUs (wrRiderPose, wrRiderPlayer, wrRiderCpu, wrRiderStuntPose).
// TODO: name lbl_802BC9C0 and lbl_802BCA00.
f32 lbl_802BC9C0[2][8] = {
    { 0.57f, 0.7f, 0.47f, 0.77f, 0.47f, 0.7f, 0.47f, 0.77f },
    { 0.47f, 0.7f, 0.4f, 0.6f, 0.4f, 0.5f, 0.4f, 0.5f },
};
f32 lbl_802BCA00[2][8] = {
    { 0.6f, 0.6f, 0.6f, 0.6f, 0.6f, 0.6f, 0.6f, 0.6f },
    { KMH_TO_UNITS(60.0f), KMH_TO_UNITS(60.0f), KMH_TO_UNITS(60.0f), KMH_TO_UNITS(60.0f), KMH_TO_UNITS(60.0f), KMH_TO_UNITS(60.0f), KMH_TO_UNITS(60.0f), KMH_TO_UNITS(60.0f) },
};
f32 IdleMaxAvgSpeed[8] = { KMH_TO_UNITS(4.0f), KMH_TO_UNITS(4.0f), KMH_TO_UNITS(4.0f), KMH_TO_UNITS(4.0f), KMH_TO_UNITS(4.0f), KMH_TO_UNITS(4.0f), KMH_TO_UNITS(4.0f), KMH_TO_UNITS(4.0f) };
// the rider's joint links correct by 0.5 / (1 + 19 * softness) per relaxation step
f32 RiderLinkSoftness[8] = { 0.1f, 0.1f, 0.1f, 0.1f, 0.1f, 0.1f, 0.1f, 0.1f };
f32 RiderSpringGains[7][8] = {
    { 0.8f, 0.8f, 0.8f, 0.8f, 0.8f, 0.8f, 0.8f, 0.8f },
    { 0.7f, 0.7f, 0.7f, 0.7f, 0.7f, 0.7f, 0.7f, 0.7f },
    { 0.4f, 0.4f, 0.4f, 0.4f, 0.4f, 0.4f, 0.4f, 0.4f }, // riderVertSway gain when it drops
    { 0.2f, 0.2f, 0.2f, 0.2f, 0.2f, 0.2f, 0.2f, 0.2f }, // riderVertSway gain when it rises
    { 0.2f, 0.2f, 0.2f, 0.2f, 0.2f, 0.2f, 0.2f, 0.2f }, // riderForeAftSway gain
    { -0.7f, -0.7f, -0.7f, -0.7f, -0.7f, -0.7f, -0.7f, -0.7f },
    { 1.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f },
};
// [anim]
f32 ImpactThresholdAnimScaleMaybe[26] = {
    1.0f, 0.5f, 1.0f, 0.8f, 0.8f, 0.8f, 0.8f, 0.7f, 1.0f, 1.0f, 1.0f, 0.1f, 0.15f,
    0.6f, 0.2f, 0.25f, 0.5f, 0.2f, 0.2f, 0.2f, 0.1f, 0.1f, 0.5f, 0.15f, 0.5f, 1.0f,
};
f32 HandstandSlipLean[8] = { -10.0f, -10.0f, -10.0f, -10.0f, -5.0f, -10.0f, -10.0f, -10.0f };
f32 BackwardsSlipLean[8] = { -5.0f, -1.0f, -0.0f, -1.0f, -5.0f, -1.0f, -0.0f, -1.0f };
f32 StandingSlipLean[8] = { -5.5f, -6.0f, -7.0f, -5.0f, -6.0f, -4.5f, -5.8f, -6.8f };
f32 CowboySlipLean[8] = { -2.0f, -3.0f, -2.0f, -2.0f, -2.0f, -1.0f, -2.0f, -2.0f };
f32 BulletSlipLean[8] = { -4.0f, -4.0f, -4.0f, -4.0f, -4.0f, -4.0f, -4.0f, -9.0f };
f32 FlipSubSlipLean[8] = { -9.0f, -5.0f, -7.0f, -5.0f, -9.0f, -2.0f, -10.0f, -9.0f };
// The frame lists of the unused animations 26 to 29: a count, then triples
s16 UnusedAnim26Loops[18] = { 458, 1, 1, 5, 27, 32, 32, 120, 120, 10, 150, 150, 111, 310, 310, 60, 0, 0 };
s16 UnusedAnim27Loops[24] = { 400, 1, 1, 28, 20, 28, 20, 65, 75, 7, 115, 115, 20, 140, 140, 27, 290, 290, 30, 330, 330, 81, 0, 0 };
s16 UnusedAnim28Loops[20] = { 335, 70, 76, 9, 140, 146, 4, 180, 185, 51, 230, 230, 73, 245, 245, 46, 285, 290, 5, 0 };
s16 UnusedAnim29Loops[6] = { 40, 1, 1, 473, 0, 0 };
s16* UnusedAnimLoops[4] = { UnusedAnim26Loops, UnusedAnim27Loops, UnusedAnim28Loops, UnusedAnim29Loops };
// Animation event frames
u16 RiderAnimEventFrames[8][21] = {
    { 21, 34, 46, 41, 62, 83, 29, 65, 57, 93, 34, 58, 60, 99, 47, 33, 55, 129, 84, 105, 16 },
    { 26, 37, 47, 50, 79, 94, 38, 101, 86, 124, 47, 66, 67, 100, 51, 34, 53, 122, 19, 67, 9 },
    { 22, 34, 43, 37, 63, 76, 30, 70, 64, 97, 29, 56, 58, 98, 34, 30, 50, 105, 29, 89, 9 },
    { 19, 31, 43, 41, 61, 82, 29, 65, 57, 97, 34, 58, 60, 99, 45, 28, 54, 76, 41, 71, 9 },
    { 18, 32, 43, 48, 72, 84, 26, 66, 40, 82, 35, 58, 60, 99, 45, 32, 53, 140, 69, 86, 9 },
    { 30, 42, 51, 47, 68, 84, 45, 90, 52, 99, 34, 58, 60, 99, 45, 33, 54, 143, 84, 101, 10 },
    { 19, 29, 35, 37, 55, 67, 29, 79, 56, 97, 29, 56, 58, 97, 49, 30, 49, 96, 39, 75, 9 },
    { 25, 36, 44, 38, 63, 82, 36, 86, 47, 99, 35, 58, 60, 99, 45, 39, 56, 140, 65, 89, 9 },
};
// [player]
AnimFrameHold AnimFrameHolds[8] = {
    { 0, 0, { 1, 1 } }, { 0, 0, { 1, 1 } }, { 0, 0, { 1, 1 } }, { 0, 0, { 1, 1 } },
    { 0, 0, { 1, 1 } }, { 0, 0, { 1, 1 } }, { 0, 0, { 1, 1 } }, { 0, 0, { 1, 1 } },
};

// Constants of the other rider TUs, wrCollision and wrjetski, which this file doesn't use: they are at
// the start of its .sdata2.
const f32 AirTrickMinRiseSpeed = 2.0f; // wrRiderPlayer: CAN_START_AIR_TRICK, the minimum velocity.y
const s32 AirTrickMinFramesInAir = 0; // wrRiderPlayer: CAN_START_AIR_TRICK, the minimum numFramesInAir
const s32 AirTrickMinHeight = 50; // wrRiderPlayer: CAN_START_AIR_TRICK, the minimum height above the wave
const s32 AirTrickMinSpeed = 18; // wrRiderPlayer: CAN_START_AIR_TRICK, the minimum curSpeed
const s32 TrickSafeFrame = 30; // wrRiderAnim: a trick crashes when it is interrupted before this frame
const f32 OvertakeWaveWaitFrames = 10.0f; // wrRiderPlayer, wrRiderCpu
const f32 HeadOnWallHitCos = -0.9f; // wrCollision: the cosine of a head-on wall hit
const f32 SpeedLurchMinSpeed = KMH_TO_UNITS(120.0f); // wrRiderPose
const s32 WallHitLookAheadFrames = 15; // wrjetski: the frames that PredictWallHitAhead looks ahead
const f32 CelebrateMaxSideSlip = 0.5f; // wrRiderPlayer: a sideSlipMaybe limit
const f32 OvertakeWaveMaxSideSlip = 0.8f; // wrRiderPlayer, wrRiderCpu: a sideSlipMaybe limit
const f32 DodgeMaxSideSlip = 0.5f; // wrRiderPlayer, wrRiderCpu: a sideSlipMaybe limit
const u16 DebugHeadTurnEnabled = 0; // wrRiderPose: the debug buttons that force the head turn are off


// Not decompiled yet: these signatures come from the calls in this file.
void SetRiderJointModesForAnimFrame(s32 playerId, RiderAnim anim, s32 frame, s32* outBlendA, s32* outBlendB);
void BuildRegularPose(s32 playerId, PoseSlot* slot);
void BuildRegularPoseDolphinMode(s32 playerId, PoseSlot* slot);
void BuildHoldOnPose(s32 playerId, PoseSlot* slot);
void BuildFallenPose(s32 playerId, PoseSlot* slot);
s32 SampleYawOnlyAnimToPoseSlot(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame);
s32 BuildIdlePose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame, s32 blendA, s32 blendB);
s32 BuildPoseFromAnimWithArmIK(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame, s32 blendA, s32 blendB, s32 levelArms);
s32 BuildUnusedAnimPoseStub(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame);
s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame);
s32 BuildBackwardsPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame);
s32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame);
s32 BuildHeelClickerPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame);
s32 BuildCowboyPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame);
s32 BuildBulletPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame);
s32 BuildFlipSubPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame);

void InitHullConstraintRestLengths(JetSki* jetSki) {
    f32* restLen;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 scale;
    HullPoint* a;
    HullPoint* b;
    HullConstraint* constraint;

    scale = 0.5f / (1.0f + jetSki->hullConstraintSoftness * (jetSki->lastHullPointIdx - 1));
    jetSki->minConstraintLen = 99999.9f;
    jetSki->maxConstraintLen = 0.0f;
    constraint = &jetSki->hullConstraintsPtr[jetSki->lastConstraintIdx];
    restLen = &jetSki->hullConstraintRestLenPtr[jetSki->lastConstraintIdx];
    for (; constraint >= jetSki->hullConstraintsPtr; constraint--, restLen--) {
        a = constraint->a;
        b = constraint->b;
        dx = b->pos.x - a->pos.x;
        dy = b->pos.y - a->pos.y;
        dz = b->pos.z - a->pos.z;
        *restLen = sqrtf(dx * dx + dy * dy + dz * dz);
        if (*restLen < jetSki->minConstraintLen) {
            jetSki->minConstraintLen = *restLen;
        }
        if (*restLen > jetSki->maxConstraintLen) {
            jetSki->maxConstraintLen = *restLen;
        }
        constraint->corrFactorMaybe = scale * *restLen;
    }
}

void BuildHullPairConstraints(JetSki* jetSki, s32 first, s32 last) {
    s32 i;
    s32 j;
    HullConstraint* constraint;

    constraint = jetSki->hullConstraintsPtr;
    for (i = first; i <= last - 1; i++) {
        for (j = i + 1; j <= last; j++) {
            constraint->a = &jetSki->hullPointsPtr[i];
            constraint->b = &jetSki->hullPointsPtr[j];
            constraint++;
        }
    }
}

s32 SampleAnimToPoseSlot(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK
    JetSki* jetSki = &JetSkis[playerId];
    AnimFrameHold* hold = &AnimFrameHolds[playerId];
    s32 nextFrame;
    s32 blendA;
    s32 blendB;
    Vec left;
    Vec up;
    Vec forward;
    Vec newLeft;
    Vec newUp;

    SetRiderJointModesForAnimFrame(playerId, anim, frame, &blendA, &blendB);
    switch (anim) {
    case ANIM_REGULAR:
        if (jetSki->dolphinMode == 0) {
            BuildRegularPose(playerId, slot);
        } else {
            BuildRegularPoseDolphinMode(playerId, slot);
        }
        return 0;
    case ANIM_HOLD_ON:
        BuildHoldOnPose(playerId, slot);
        return 0;
    case ANIM_FALLEN:
        BuildFallenPose(playerId, slot);
        return 0;
    case ANIM_GET_UP_FAST:
    case ANIM_WAVE_CROWD:
    case ANIM_GET_UP_STRUGGLE:
        nextFrame = SampleYawOnlyAnimToPoseSlot(playerId, slot, anim, frame);
        break;
    case ANIM_IDLE:
        nextFrame = BuildIdlePose(playerId, slot, anim, frame, blendA, blendB);
        break;
    case ANIM_HANDSTAND:
        nextFrame = BuildHandstandPose(playerId, slot, anim, frame);
        break;
    case ANIM_CELEBRATE_BIG:
    case ANIM_CELEBRATE:
    case ANIM_SAD:
    case ANIM_RETIRE:
    case ANIM_CELEBRATE_WAVE_CROWD:
        memcpy(&left, &jetSki->leftDir, sizeof(Vec));
        memcpy(&up, &jetSki->upDir, sizeof(Vec));
        memcpy(&forward, &jetSki->forwardDir, sizeof(Vec));
        PSVECCrossProduct(&up, &forward, &newLeft);
        newLeft.y *= 0.5f;
        PSVECNormalize(&newLeft, &newLeft);
        PSVECCrossProduct(&forward, &newLeft, &newUp);
        memcpy(&jetSki->leftDir, &newLeft, sizeof(Vec));
        memcpy(&jetSki->upDir, &newUp, sizeof(Vec));
        nextFrame = BuildPoseFromAnimWithArmIK(playerId, slot, anim, frame, blendA, blendB, 1);
        memcpy(&jetSki->leftDir, &left, sizeof(Vec));
        memcpy(&jetSki->upDir, &up, sizeof(Vec));
        break;
    case ANIM_OVERTAKE_WAVE_RIGHT:
    case ANIM_OVERTAKE_WAVE_LEFT:
    case ANIM_DODGE_LEFT:
    case ANIM_DODGE_RIGHT:
        nextFrame = BuildPoseFromAnimWithArmIK(playerId, slot, anim, frame, blendA, blendB, 0);
        break;
    case ANIM_33:
        if (jetSki->dolphinMode == 0) {
            SampleAnimFrameToPoseSlot(playerId, slot, ANIM_JANKY, 9);
        } else {
            BuildRegularPoseDolphinMode(playerId, slot);
        }
        return 0;
    case ANIM_BACKWARDS:
        nextFrame = BuildBackwardsPose(playerId, slot, anim, frame);
        break;
    case ANIM_STANDING:
        nextFrame = BuildStandingPose(playerId, slot, anim, frame);
        break;
    case ANIM_UNUSED_26:
    case ANIM_UNUSED_27:
    case ANIM_UNUSED_28:
    case ANIM_UNUSED_29:
        nextFrame = BuildUnusedAnimPoseStub(playerId, slot, anim, frame);
        break;
    case ANIM_HEEL_CLICKER:
        nextFrame = BuildHeelClickerPose(playerId, slot, anim, frame);
        break;
    case ANIM_COWBOY:
        nextFrame = BuildCowboyPose(playerId, slot, ANIM_COWBOY, frame);
        break;
    case ANIM_BULLET:
        nextFrame = BuildBulletPose(playerId, slot, ANIM_BULLET, frame);
        break;
    case ANIM_FLIP_SUB:
        nextFrame = BuildFlipSubPose(playerId, slot, ANIM_FLIP_SUB, frame);
        break;
    default:
        nextFrame = SampleAnimFrameToPoseSlot(playerId, slot, anim, frame);
        break;
    }
    if (++hold->count < hold->holdFrames[frame % 2]) {
        return frame;
    }
    hold->count = 0;
    return nextFrame;
}

void SetRiderJointModesForAnim(s32 playerId, RiderAnim anim) {
    JetSki* jetSki = &JetSkis[playerId];
    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK
    RiderJoint* joint;
    s32 blendA;
    s32 blendB;

    jetSki->simulateHandlebar = IS_UNUSED_ANIM(anim) ? FALSE : TRUE;
    if (anim == ANIM_FALLEN || anim == ANIM_HOLD_ON || anim == ANIM_STANDING || (anim >= ANIM_UNUSED_26 && anim <= ANIM_UNUSED_29)) {
        for (joint = &jetSki->riderJoints[JOINT_RIGHT_TOE]; joint >= jetSki->riderJoints; joint--) {
            joint->mode = 0;
        }
        jetSki->holdOnFrames = anim == ANIM_HOLD_ON ? 0 : jetSki->holdOnFrames;
    } else {
        for (joint = &jetSki->riderJoints[JOINT_RIGHT_TOE]; joint >= jetSki->riderJoints; joint--) {
            joint->mode = 1;
        }
    }
    switch (anim) {
    case ANIM_NONE:
    case ANIM_REGULAR:
    case ANIM_33:
        if (jetSki->dolphinMode != 0) {
            jetSki->riderJoints[JOINT_RIGHT_HIP].mode = 0;
            jetSki->riderJoints[JOINT_LEFT_HIP].mode = 0;
            jetSki->riderJoints[JOINT_PELVIS].mode = 0;
            jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode = 0;
            jetSki->riderJoints[JOINT_LEFT_FINGERS].mode = 0;
        }
        break;
    case ANIM_HOLD_ON:
        jetSki->riderJoints[JOINT_PELVIS].mode = 5;
        jetSki->riderJoints[JOINT_RIGHT_HIP].mode = 5;
        jetSki->riderJoints[JOINT_LEFT_HIP].mode = 5;
        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].mode = 5;
        jetSki->riderJoints[JOINT_LEFT_SHOULDER].mode = 5;
        jetSki->riderJoints[JOINT_LEFT_FINGERS].mode = 2;
        jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode = 3;
        break;
    case ANIM_IDLE:
        jetSki->riderJoints[JOINT_RIGHT_TOE].mode = 0;
        jetSki->riderJoints[JOINT_RIGHT_ANKLE].mode = 0;
        jetSki->riderJoints[JOINT_LEFT_TOE].mode = 0;
        jetSki->riderJoints[JOINT_LEFT_ANKLE].mode = 0;
        jetSki->riderJoints[JOINT_LEFT_FINGERS].mode = 2;
        jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode = 3;
        break;
    case ANIM_HANDSTAND:
        jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode = 0;
        jetSki->riderJoints[JOINT_LEFT_FINGERS].mode = 0;
        jetSki->riderJoints[JOINT_RIGHT_HIP].mode = 0;
        jetSki->riderJoints[JOINT_LEFT_HIP].mode = 0;
        jetSki->simulateHandlebar = FALSE;
        break;
    case ANIM_STANDING:
        jetSki->simulateHandlebar = FALSE;
        break;
    case ANIM_GET_UP_FAST:
    case ANIM_GET_UP_STRUGGLE:
        jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode = 0;
        jetSki->riderJoints[JOINT_LEFT_FINGERS].mode = 0;
        jetSki->riderJoints[JOINT_RIGHT_KNEE].mode = 0;
        jetSki->riderJoints[JOINT_RIGHT_TOE].mode = 0;
        jetSki->riderJoints[JOINT_RIGHT_ANKLE].mode = 0;
        jetSki->riderJoints[JOINT_RIGHT_HIP].mode = 0;
        jetSki->riderJoints[JOINT_LEFT_KNEE].mode = 0;
        jetSki->riderJoints[JOINT_LEFT_TOE].mode = 0;
        jetSki->riderJoints[JOINT_LEFT_ANKLE].mode = 0;
        jetSki->riderJoints[JOINT_LEFT_HIP].mode = 0;
        jetSki->riderJoints[JOINT_PELVIS].mode = 0;
        jetSki->riderJoints[JOINT_HEAD].mode = 0;
        jetSki->riderJoints[JOINT_HEAD_FRONT].mode = 0;
        break;
    case ANIM_CELEBRATE:
        jetSki->riderJoints[JOINT_RIGHT_TOE].mode = 0;
        jetSki->riderJoints[JOINT_RIGHT_ANKLE].mode = 0;
        jetSki->riderJoints[JOINT_LEFT_TOE].mode = 0;
        jetSki->riderJoints[JOINT_LEFT_ANKLE].mode = 0;
        jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode = 3;
        break;
    case ANIM_COWBOY:
    case ANIM_BULLET:
        jetSki->simulateHandlebar = FALSE;
        jetSki->riderJoints[JOINT_RIGHT_WRIST].mode = 0;
        jetSki->riderJoints[JOINT_LEFT_WRIST].mode = 0;
        // fallthrough
    case ANIM_BACKWARDS:
    case ANIM_FLIP_SUB:
        jetSki->riderJoints[JOINT_RIGHT_HIP].mode = 0;
        jetSki->riderJoints[JOINT_LEFT_HIP].mode = 0;
        jetSki->riderJoints[JOINT_PELVIS].mode = 0;
        jetSki->riderJoints[JOINT_RIGHT_KNEE].mode = 0;
        jetSki->riderJoints[JOINT_LEFT_KNEE].mode = 0;
        break;
    case ANIM_CELEBRATE_BIG:
        jetSki->riderJoints[JOINT_RIGHT_TOE].mode = 0;
        jetSki->riderJoints[JOINT_RIGHT_ANKLE].mode = 0;
        jetSki->riderJoints[JOINT_LEFT_TOE].mode = 0;
        jetSki->riderJoints[JOINT_LEFT_ANKLE].mode = 0;
        break;
    case ANIM_SAD:
        jetSki->riderJoints[JOINT_RIGHT_TOE].mode = 0;
        jetSki->riderJoints[JOINT_RIGHT_ANKLE].mode = 0;
        jetSki->riderJoints[JOINT_LEFT_TOE].mode = 0;
        jetSki->riderJoints[JOINT_LEFT_ANKLE].mode = 0;
        jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode = 3;
        break;
    case ANIM_RETIRE:
        jetSki->riderJoints[JOINT_RIGHT_KNEE].mode = 0;
        jetSki->riderJoints[JOINT_RIGHT_TOE].mode = 0;
        jetSki->riderJoints[JOINT_RIGHT_ANKLE].mode = 0;
        jetSki->riderJoints[JOINT_LEFT_KNEE].mode = 0;
        jetSki->riderJoints[JOINT_LEFT_TOE].mode = 0;
        jetSki->riderJoints[JOINT_LEFT_ANKLE].mode = 0;
        break;
    case ANIM_HEEL_CLICKER:
        jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode = 0;
        jetSki->riderJoints[JOINT_LEFT_FINGERS].mode = 0;
        jetSki->riderJoints[JOINT_RIGHT_HIP].mode = 0;
        jetSki->riderJoints[JOINT_LEFT_HIP].mode = 0;
        jetSki->riderJoints[JOINT_PELVIS].mode = 0;
        jetSki->simulateHandlebar = FALSE;
        break;
    }
    SetRiderJointModesForAnimFrame(playerId, anim, jetSki->animFrame, &blendA, &blendB);
}

s32 SetRiderAnim(s32 playerId, RiderAnim anim, s32 frame, s16 freezeNextFrame, f32 blendStep) {
    JetSki* jetSki = &JetSkis[playerId];

    if (blendStep == 1.0f) {
        if (jetSki->anim == anim) {
            return -1;
        }
        jetSki->anim = anim;
        jetSki->nextAnim = ANIM_NONE;
        jetSki->animFrame = frame;
        jetSki->stillFramesBeforeIdle = 0;
        jetSki->animBlendFactor = 0.0f;
        SetRiderJointModesForAnim(playerId, anim);
        return 0;
    }
    if (jetSki->nextAnim == anim) {
        return -1;
    }
    jetSki->nextAnim = anim;
    jetSki->nextAnimFrame = frame;
    jetSki->stillFramesBeforeIdle = 0;
    jetSki->animBlendStep = blendStep;
    jetSki->animBlendFactor = blendStep;
    jetSki->freezeNextAnimFrameInBlend = freezeNextFrame;
    SetRiderJointModesForAnim(playerId, ANIM_NONE);
    return 0;
}

void UpdateRiderJointSpringsMaybe(s32 playerId) {
    JetSki* jetSki = &JetSkis[playerId];
    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;
    s32 lastFrame;
    RiderJoint* joint;
    s32 pinned;
    f32 dist;
    f32 upX;
    f32 upY;
    f32 upZ;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 fade;
    f32 k;
    f32 height;
    f32 minHeight;

    lastFrame = RIDER_ANIM_LAST_FRAME(skeleton, jetSki->anim);
    fade = (f32)(lastFrame - jetSki->animFrame) / 10.0f;
    if (fade < 0.0f) {
        fade = 0.0f;
    }
    if (fade > 1.0f) {
        fade = 1.0f;
    }
    upX = jetSki->upDir.x;
    upY = jetSki->upDir.y;
    upZ = jetSki->upDir.z;
    if ((jetSki->numSubmergedHullPoints <= 0 && jetSki->impactMagWithCourseGround == 0.0f && jetSki->impactMagWithRamps == 0.0f &&
         jetSki->curSpeed >= KMH_TO_UNITS(40.0f)) ||
        jetSki->anim == ANIM_CELEBRATE_SMALL || jetSki->anim == ANIM_SUPERMAN || jetSki->anim == ANIM_HEEL_CLICKER ||
        jetSki->anim == ANIM_LEFT_CANCAN || jetSki->anim == ANIM_RIGHT_CANCAN || jetSki->anim == ANIM_NACNAC ||
        jetSki->anim == ANIM_FALLEN || jetSki->anim == ANIM_HOLD_ON ||
        (jetSki->anim == ANIM_HANDSTAND &&
         (jetSki->animFrame <= RiderAnimEventFrames[jetSki->character][0] || jetSki->animFrame >= RiderAnimEventFrames[jetSki->character][2]))) {
        pinned = 1;
    } else {
        pinned = 0;
    }

    for (joint = &jetSki->riderJoints[JOINT_RIGHT_TOE]; joint >= jetSki->riderJoints; joint--) {
        if (pinned) {
            if (joint->mode == 2) {
                joint->pos = jetSki->riderJoints[JOINT_LEFT_GRIP].pos;
            } else if (joint->mode == 3) {
                joint->pos = jetSki->riderJoints[JOINT_RIGHT_GRIP].pos;
            } else {
                joint->pos = joint->targetPos;
            }
            continue;
        }
        switch (joint->mode) {
        case 0:
            joint->pos = joint->targetPos;
            break;
        case 1:
            if (jetSki->anim == ANIM_REGULAR && jetSki->dolphinMode == 0) {
                joint->pos = joint->targetPos;
                break;
            }
            dx = joint->targetPos.x - joint->pos.x;
            dy = joint->targetPos.y - joint->pos.y;
            dz = joint->targetPos.z - joint->pos.z;
            if ((dist = dx * dx + dy * dy + dz * dz) > 2500.0f) {
                k = 50.0f / sqrtf(dist);
                dx *= k;
                dy *= k;
                dz *= k;
                joint->pos.x = joint->targetPos.x - dx;
                joint->pos.y = joint->targetPos.y - dy;
                joint->pos.z = joint->targetPos.z - dz;
            }
            if ((k = upX * joint->delta.x + upY * joint->delta.y + upZ * joint->delta.z) < 0.0f) {
                k *= RiderSpringGains[1][jetSki->character];
            } else {
                k *= 0.0f;
            }
            k += (RiderSpringGains[0][jetSki->character] - 1.0f) * (upX * dx + upY * dy + upZ * dz);
            if (jetSki->anim != ANIM_REGULAR && jetSki->anim != ANIM_IDLE && jetSki->anim != ANIM_HANDSTAND &&
                jetSki->anim != ANIM_STANDING) {
                k *= 0.7f;
            }
            if (jetSki->anim == ANIM_BACKWARDS || jetSki->anim == ANIM_FLIP_SUB || jetSki->dolphinMode == 1) {
                k *= 0.7f;
                if (joint == &jetSki->riderJoints[JOINT_SPINE]) {
                    k *= 0.4f;
                }
            }
            k *= fade;
            joint->pos.x += dx + k * upX;
            joint->pos.y += dy + k * upY;
            joint->pos.z += dz + k * upZ;
            break;
        case 2:
            joint->pos = jetSki->riderJoints[JOINT_LEFT_GRIP].pos;
            break;
        case 3:
            joint->pos = jetSki->riderJoints[JOINT_RIGHT_GRIP].pos;
            break;
        case 4:
        case 5:
            dx = joint->targetPos.x - joint->pos.x;
            dy = joint->targetPos.y - joint->pos.y;
            dz = joint->targetPos.z - joint->pos.z;
            if ((k = upX * joint->delta.x + upY * joint->delta.y + upZ * joint->delta.z) < 0.0f) {
                k *= RiderSpringGains[1][jetSki->character];
            } else {
                k *= 0.0f;
            }
            k += (RiderSpringGains[0][jetSki->character] - 1.0f) * (upX * dx + upY * dy + upZ * dz);
            joint->pos.x += dx + k * upX;
            joint->pos.y += dy + k * upY;
            joint->pos.z += dz + k * upZ;
            height = upX * (joint->pos.x - jetSki->position.x) + upY * (joint->pos.y - jetSki->position.y) +
                     upZ * (joint->pos.z - jetSki->position.z);
            if (joint->mode == 4) {
                minHeight = RiderRestOffsets[jetSki->character][0].z;
            } else {
                minHeight = 3.0f + RiderRestOffsets[jetSki->character][0].z;
            }
            if (height < minHeight) {
                minHeight -= height;
                joint->pos.x += minHeight * upX;
                joint->pos.y += minHeight * upY;
                joint->pos.z += minHeight * upZ;
            }
            break;
        }
    }
}

// fabricated name. wrRiderSkeleton computes the same value
static inline f32 RiderLinkRelaxGain(JetSki* jetSki) {
    return 0.5f / (1.0f + 19.0f * RiderLinkSoftness[jetSki->character]);
}

void RelaxRiderJointLinks(s32 playerId) {
    JetSki* jetSki = &JetSkis[playerId];
    f32 gain;
    RiderJoint* joint;
    RiderJoint* a;
    RiderJoint* b;
    RiderJointLink* link;
    s32 iterations;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 dist;
    f32 k;

    if (jetSki->anim == ANIM_HANDSTAND && jetSki->animFrame == RiderAnimEventFrames[jetSki->character][1]) {
        return;
    }
    gain = RiderLinkRelaxGain(jetSki);
    if (playerId < NumHumanPlayers) {
        iterations = 8;
    } else {
        iterations = 3;
    }
    if (jetSki->anim == ANIM_REGULAR) {
        iterations = 1;
    }
    for (; iterations != 0; iterations--) {
        for (joint = &jetSki->riderJoints[JOINT_RIGHT_TOE]; joint >= jetSki->riderJoints; joint--) {
            joint->delta.x = joint->delta.y = joint->delta.z = 0.0f;
        }
        for (link = &jetSki->riderLinks[23]; link >= jetSki->riderLinks; link--) {
            a = link->a;
            b = link->b;
            dx = b->pos.x - a->pos.x;
            dy = b->pos.y - a->pos.y;
            dz = b->pos.z - a->pos.z;
            if ((dist = dx * dx + dy * dy + dz * dz) != 0.0f) {
                dist = sqrtf(dist);
                k = link->restLength / dist - gain;
                if (a->mode == 0 || a->mode == 2 || a->mode == 3) {
                    k *= 2.0f;
                    b->delta.x += k * dx;
                    b->delta.y += k * dy;
                    b->delta.z += k * dz;
                } else if (b->mode == 0 || b->mode == 2 || b->mode == 3) {
                    k *= 2.0f;
                    a->delta.x -= k * dx;
                    a->delta.y -= k * dy;
                    a->delta.z -= k * dz;
                } else {
                    dx *= k;
                    dy *= k;
                    dz *= k;
                    b->delta.x += dx;
                    b->delta.y += dy;
                    b->delta.z += dz;
                    a->delta.x -= dx;
                    a->delta.y -= dy;
                    a->delta.z -= dz;
                }
            }
        }
        for (joint = &jetSki->riderJoints[JOINT_RIGHT_TOE]; joint >= jetSki->riderJoints; joint--) {
            joint->pos.x += joint->delta.x;
            joint->pos.y += joint->delta.y;
            joint->pos.z += joint->delta.z;
        }
    }
}

void UpdateRiderSwayAndLeanMaybe(s32 playerId) {
    JetSki* jetSki = &JetSkis[playerId];
    f32 delta;
    f32 target;
    f32 stickScale;

    jetSki->sideSlipMaybe = jetSki->sideSlipGain *
                            (jetSki->leftDir.x * jetSki->riderAnchorVelMaybe.x + jetSki->leftDir.y * jetSki->riderAnchorVelMaybe.y +
                             jetSki->leftDir.z * jetSki->riderAnchorVelMaybe.z);
    if (jetSki->diveState != 0) {
        jetSki->sideSlipMaybe *= 0.7f;
    }
    if (jetSki->sideSlipMaybe < -1.0f) {
        jetSki->sideSlipMaybe = -1.0f;
    } else if (jetSki->sideSlipMaybe > 1.0f) {
        jetSki->sideSlipMaybe = 1.0f;
    }

    delta = jetSki->riderVertSwayRest +
            -2.5f * (jetSki->upDir.x * jetSki->riderAnchorAccelMaybe.x + jetSki->upDir.y * jetSki->riderAnchorAccelMaybe.y +
                     jetSki->upDir.z * jetSki->riderAnchorAccelMaybe.z) -
            jetSki->riderVertSway;
    if (delta < 0.0f) {
        jetSki->riderVertSway += delta * RiderSpringGains[2][jetSki->character];
    } else {
        jetSki->riderVertSway += delta * RiderSpringGains[3][jetSki->character];
    }
    jetSki->riderVertSway = jetSki->riderVertSway < 10.0f ? 10.0f : jetSki->riderVertSway;
    jetSki->riderVertSwayRatio = jetSki->riderVertSway / jetSki->riderVertSwayRest;

    target = RiderRestOffsets[jetSki->character][2].x +
             5.0f * (jetSki->forwardDir.x * jetSki->riderAnchorAccelMaybe.x + jetSki->forwardDir.y * jetSki->riderAnchorAccelMaybe.y +
                     jetSki->forwardDir.z * jetSki->riderAnchorAccelMaybe.z);
    stickScale = powf(0.75f, jetSki->crouchBlend);
    delta = target - jetSki->riderForeAftSway;
    jetSki->riderForeAftSway += delta * RiderSpringGains[4][jetSki->character] +
                                stickScale * (s8)jetSki->input.stickY / 40.0f;
    jetSki->riderForeAftSwayRatio = jetSki->riderForeAftSway / RiderRestOffsets[jetSki->character][2].x;
}

// fabricated: the crouch dip's step up to 1, in UpdateRiderPoseAndJoints. A small static function is compiled
// where it is defined even when every call is inlined (the linker strips the copy), and the original's 0.01f
// is here in .sdata2, between UpdateRiderSwayAndLeanMaybe's constants and SolveHandlebarPoleJointsMaybe's.
static void RaiseCrouchDip(JetSki* jetSki) {
    // TODO: an assignment in a ternary. The original compares the sum in its register and loads the field again in
    // the other arm, which only the sum as the test gives (UpdateBreakables' asm tests a compound assignment too).
    // Two statements, an if, a comma, a macro or an inline MinF: 4 to 44 lines.
    jetSki->crouchDipFactor = (jetSki->crouchDipFactor += 0.01f) > 1.0f ? 1.0f : jetSki->crouchDipFactor;
}

// TODO: 66 lines left with symbols masked, float registers only (0 with registers masked). The handlebar's offset from
// the steering column is written out in the two conditions, as perp was before, because the original generates the
// perp products before the offset (mwcc_sched: ties that go to the one generated first); dx/dy/dz assigned before the
// `if` gave 72 (7 with registers masked) and the frame had three slots for perp. The original keeps the column's x/y
// in f0/f1 and its z in f27, colX/colZ in f28/f29; ours puts the column's x/y in f28/f29. mwcc_explain: the column
// loads are IR CSE temps coloured late (#193 of 215) and no declaration order gives them (sideX, sideY, sideZ is the best).
// mwcc_whatif --greedy reaches 59 (3 with registers masked) by computing the y and z offsets again in the inner
// `if` and two scheduler ties. Also tried with this form: the terms of the condition in other orders (worse
// structure), each product's operands swapped (same code), dx/dy/dz assigned at the top of both branches (same
// code), col inline in side, Vec* or RiderJoint* locals for the joints, f32 locals for the column, every order of the
// col/dir/side statements (3000 sampled, best 68 with worse structure), rewrite_search. Assigning dx/dy/dz inside the
// condition gives 59 (named locals give the offsets the original's f0-f2) but is a fakematch.
// The registers follow from the condition's six fsubs (the perp terms and the offsets), which ours issues offset
// first: mwcc_sched finds only scheduler ties, which the original won with each perp before its offset. But each
// fmuls reads the offset first, and code generation evaluates the left operand first (emit_binary_fpr_instruction)
// after optimizecomm put the cheaper offset on the left, so in one expression the offset is always generated
// first, in every spelling above (the fakematch too). So the original's offsets were probably variables set after
// the perp terms; perp then offset locals before the `if` give 83 (13 masked), and every order of those and the side
// statements (3000 sampled) at best 72 (7 masked). Also tried: the three terms of the sum in every order, with
// and without parentheses (63 at best, 2 masked); perp locals with the offset written out (79, 10 masked).
// The original issues perp.y, d.y, perp.x, d.x, perp.z, d.z (ours d.x, perp.x, d.y, perp.y, d.z, perp.z); the masked count can't
// see it, as every one is an fsubs. A static inline dot product with perp as arguments and the offset in its body
// (assigning its parameters or not, or Dot3(d, perp) with either argument order) does generate each perp first, but
// each expression argument leaves a frame slot (0x58 against 0x40, 80 wrong lines). perp then d locals: the perp
// statements are forward-propagated into the condition, so d is generated first again (83); perp stored in colX/colY/colZ
// gives 67. Code generation evaluates the right operand first only when it holds a call
// (emit_binary_fpr_instruction), so with d on the left of each fmuls, as in the original, perp must be computed
// before the condition in statements that aren't propagated into it.
// A fresh rewrite from the asm alone (2026-12-08) computed the same, with perp in locals and dx/dy/dz before the
// `if` (72, 7 with registers masked, as above); its names are used here. perp split into `=` and `-=` statements,
// with dx/dy/dz after them, gives 65 (0 masked) and asm_equiv proves it EQUIVALENT: perp is computed in statements
// that aren't propagated into the test, but the split is a fakematch (in the ledger, with the rewrite).
void SolveHandlebarPoleJointsMaybe(s32 playerId) {
    JetSki* jetSki = &JetSkis[playerId];
    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    f32 dot;
    f32 len;
    f32 k;
    f32 dy;
    f32 dx;
    f32 dz;
    f32 sideX;
    f32 sideY;
    f32 sideZ;
    f32 dirX;
    f32 dirY;
    f32 dirZ;
    f32 colZ;
    f32 colY;
    f32 colX;

    jetSki->riderJoints[JOINT_JETSKI].pos = jetSki->riderJoints[JOINT_JETSKI].targetPos;
    jetSki->riderJoints[JOINT_JETSKI_FRONT].pos = jetSki->riderJoints[JOINT_JETSKI_FRONT].targetPos;
    jetSki->riderJoints[JOINT_STEERING_COLUMN].pos = jetSki->riderJoints[JOINT_STEERING_COLUMN].targetPos;
    switch (jetSki->simulateHandlebar) {
    case 0:
        jetSki->riderJoints[JOINT_HANDLEBAR].pos = jetSki->riderJoints[JOINT_HANDLEBAR].targetPos;
        jetSki->riderJoints[JOINT_LEFT_GRIP].pos = jetSki->riderJoints[JOINT_LEFT_GRIP].targetPos;
        jetSki->riderJoints[JOINT_RIGHT_GRIP].pos = jetSki->riderJoints[JOINT_RIGHT_GRIP].targetPos;
        break;
    case 1:
        dx = jetSki->riderJoints[JOINT_HANDLEBAR].targetPos.x - jetSki->riderJoints[JOINT_HANDLEBAR].pos.x;
        dy = jetSki->riderJoints[JOINT_HANDLEBAR].targetPos.y - jetSki->riderJoints[JOINT_HANDLEBAR].pos.y;
        dz = jetSki->riderJoints[JOINT_HANDLEBAR].targetPos.z - jetSki->riderJoints[JOINT_HANDLEBAR].pos.z;
        if ((k = jetSki->upDir.x * jetSki->riderJoints[JOINT_HANDLEBAR].delta.x + jetSki->upDir.y * jetSki->riderJoints[JOINT_HANDLEBAR].delta.y +
                 jetSki->upDir.z * jetSki->riderJoints[JOINT_HANDLEBAR].delta.z) < 0.0f) {
            k *= 0.8f;
        } else {
            k *= 0.0f;
        }
        k += (RiderSpringGains[0][jetSki->character] - 1.0f) * (jetSki->upDir.x * dx + jetSki->upDir.y * dy + jetSki->upDir.z * dz);
        if (k < -3.0f) {
            k = -3.0f;
        }
        jetSki->riderJoints[JOINT_HANDLEBAR].pos.x += dx + k * jetSki->upDir.x;
        jetSki->riderJoints[JOINT_HANDLEBAR].pos.y += dy + k * jetSki->upDir.y;
        jetSki->riderJoints[JOINT_HANDLEBAR].pos.z += dz + k * jetSki->upDir.z;
        break;
    }

    if (jetSki->simulateHandlebar != 0) {
        colX = jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x - jetSki->riderJoints[JOINT_JETSKI_FRONT].pos.x;
        colY = jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y - jetSki->riderJoints[JOINT_JETSKI_FRONT].pos.y;
        colZ = jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z - jetSki->riderJoints[JOINT_JETSKI_FRONT].pos.z;
        dirX = jetSki->riderJoints[JOINT_JETSKI_FRONT].pos.x - jetSki->riderJoints[JOINT_JETSKI].pos.x;
        dirY = jetSki->riderJoints[JOINT_JETSKI_FRONT].pos.y - jetSki->riderJoints[JOINT_JETSKI].pos.y;
        dirZ = jetSki->riderJoints[JOINT_JETSKI_FRONT].pos.z - jetSki->riderJoints[JOINT_JETSKI].pos.z;
        sideX = colY * dirZ - colZ * dirY;
        sideY = colZ * dirX - colX * dirZ;
        sideZ = colX * dirY - colY * dirX;
        if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (dirY * sideZ - dirZ * sideY) +
                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (dirZ * sideX - dirX * sideZ) +
                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (dirX * sideY - dirY * sideX) <
            0.0f) {
            if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * dirX +
                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * dirY +
                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * dirZ <
                0.0f) {
                len = -RiderSkeletonDims.dims[skeleton].steeringColumnLength;
            } else {
                len = RiderSkeletonDims.dims[skeleton].steeringColumnLength;
            }
        } else {
            dx = jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x;
            dy = jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y;
            dz = jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z;
            len = 1.0f / sqrtf(sideX * sideX + sideY * sideY + sideZ * sideZ);
            sideX *= len;
            sideY *= len;
            sideZ *= len;
            dot = dx * sideX + dy * sideY + dz * sideZ;
            jetSki->riderJoints[JOINT_HANDLEBAR].pos.x = jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x + (dx - dot * sideX);
            jetSki->riderJoints[JOINT_HANDLEBAR].pos.y = jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y + (dy - dot * sideY);
            jetSki->riderJoints[JOINT_HANDLEBAR].pos.z = jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z + (dz - dot * sideZ);
            dirX = jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x;
            dirY = jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y;
            dirZ = jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z;
            len = RiderSkeletonDims.dims[skeleton].steeringColumnLength;
        }
        len /= sqrtf(dirX * dirX + dirY * dirY + dirZ * dirZ);
        jetSki->riderJoints[JOINT_HANDLEBAR].pos.x = jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x + len * dirX;
        jetSki->riderJoints[JOINT_HANDLEBAR].pos.y = jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y + len * dirY;
        jetSki->riderJoints[JOINT_HANDLEBAR].pos.z = jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z + len * dirZ;
        dx = jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - jetSki->riderJoints[JOINT_HANDLEBAR].targetPos.x;
        dy = jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - jetSki->riderJoints[JOINT_HANDLEBAR].targetPos.y;
        dz = jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - jetSki->riderJoints[JOINT_HANDLEBAR].targetPos.z;
        jetSki->riderJoints[JOINT_LEFT_GRIP].pos.x = jetSki->riderJoints[JOINT_LEFT_GRIP].targetPos.x + dx;
        jetSki->riderJoints[JOINT_LEFT_GRIP].pos.y = jetSki->riderJoints[JOINT_LEFT_GRIP].targetPos.y + dy;
        jetSki->riderJoints[JOINT_LEFT_GRIP].pos.z = jetSki->riderJoints[JOINT_LEFT_GRIP].targetPos.z + dz;
        jetSki->riderJoints[JOINT_RIGHT_GRIP].pos.x = jetSki->riderJoints[JOINT_RIGHT_GRIP].targetPos.x + dx;
        jetSki->riderJoints[JOINT_RIGHT_GRIP].pos.y = jetSki->riderJoints[JOINT_RIGHT_GRIP].targetPos.y + dy;
        jetSki->riderJoints[JOINT_RIGHT_GRIP].pos.z = jetSki->riderJoints[JOINT_RIGHT_GRIP].targetPos.z + dz;
    }
}

void InitRiderJointLinks(s32 playerId) {
    JetSki* jetSki = &JetSkis[playerId];
    RiderJointLink* link = jetSki->riderLinks;
    int i;

    for (i = 0; i < 24; i++) {
        link->a = &jetSki->riderJoints[RiderLinkJoints[i][0]];
        link->b = &jetSki->riderJoints[RiderLinkJoints[i][1]];
        link++;
    }
    ComputeRiderSegmentLengths(playerId);
    ComputeRiderRestOffsets(playerId);
    jetSki->crouchBlend = 0.0f;
}

void TriggerOvertakeWaveMaybe(JetSki* jetSki, JetSki* other) {
    f32 speedDiff = jetSki->curSpeed - other->curSpeed;
    s32 character = jetSki->character;
    s32 otherCharacter = other->character;
    Vec forward;
    Vec toOther;
    Vec cross;
    f32 dist;
    f32 dot;

    if (RaceControlModeMaybe != 3 || character == otherCharacter || jetSki->overtakeWaveState != 0 || speedDiff < KMH_TO_UNITS(10.0f) || RaceContexts[otherCharacter].raceFinished) {
        return;
    }
    toOther.x = other->position.x - jetSki->position.x;
    toOther.y = 0.0f;
    toOther.z = other->position.z - jetSki->position.z;
    dist = VECMag(&toOther);
    if (dist > 1000.0f || dist < 0.1f) {
        return;
    }
    toOther.x /= dist;
    toOther.y /= dist;
    toOther.z /= dist;
    forward.x = jetSki->forwardDir.x;
    forward.y = 0.0f;
    forward.z = jetSki->forwardDir.z;
    PSVECNormalize(&forward, &forward);
    dot = PSVECDotProduct(&forward, &toOther);
    PSVECCrossProduct(&forward, &toOther, &cross);
    if (dot <= 0.3f && dot > -0.3f) {
        if (cross.y < 0.0f) {
            jetSki->overtakeWaveState = 1;
        } else {
            jetSki->overtakeWaveState = 2;
        }
    }
}

void TriggerRivalBumpDodgeMaybe(s32 playerId) {
    JetSki* other;
    f32 minDist = 100.0f;
    s32 i;
    s32 nearest;
    JetSki* rival;
    JetSki* jetSki = &JetSkis[playerId];
    f32 dist;
    f32 dot;
    f32 speedDiff;
    Vec forward;
    Vec toRival;
    Vec cross;
    PAD_STACK(8);

    if ((GameKind_80690fe6 != 0 && GameKind_80690fe6 != 3) || jetSki->impactMagWithOtherJetSki < 0.1f * jetSki->crashThresholdOtherJetSki ||
        jetSki->impactMagWithOtherJetSki > 1.5f * jetSki->crashThresholdOtherJetSki || jetSki->curSpeed < KMH_TO_UNITS(60.0f) || jetSki->dolphinMode ||
        jetSki->overtakeWaveState != 0 || jetSki->dodgeAnimState != 0) {
        return;
    }
    for (i = 0; i < NumCharactersInRace; i++) {
        other = &JetSkis[i];
        if (playerId != other->character) {
            toRival.x = other->position.x - jetSki->position.x;
            toRival.y = 0.0f;
            toRival.z = other->position.z - jetSki->position.z;
            dist = VECMag(&toRival);
            if (minDist > dist) {
                minDist = dist;
                nearest = i;
            }
        }
    }
    if (!(minDist < 100.0f)) {
        return;
    }
    rival = &JetSkis[nearest];
    speedDiff = fabsf(jetSki->curSpeed - rival->curSpeed);
    dot = jetSki->forwardDir.x * rival->forwardDir.x + jetSki->forwardDir.z * rival->forwardDir.z;
    if (speedDiff > KMH_TO_UNITS(20.0f) || dot < 0.7f) {
        return;
    }
    toRival.x = rival->position.x - jetSki->position.x;
    toRival.y = 0.0f;
    toRival.z = rival->position.z - jetSki->position.z;
    toRival.x /= minDist;
    toRival.z /= minDist;
    forward.x = jetSki->forwardDir.x;
    forward.y = 0.0f;
    forward.z = jetSki->forwardDir.z;
    PSVECNormalize(&forward, &forward);
    PSVECCrossProduct(&forward, &toRival, &cross);
    if (jetSki->sideSlipMaybe < 0.5f && jetSki->sideSlipMaybe > -0.5f) {
        if (cross.y > 0.0f) {
            jetSki->dodgeAnimState = 1;
        } else {
            jetSki->dodgeAnimState = 2;
        }
    }
    if (rival->sideSlipMaybe < 0.5f && rival->sideSlipMaybe > -0.5f && rival->curSpeed >= KMH_TO_UNITS(60.0f) && rival->dodgeAnimState == 0) {
        if (cross.y > 0.0f) {
            rival->dodgeAnimState = 2;
        } else {
            rival->dodgeAnimState = 1;
        }
    }
}

void UpdateRiderPoseAndJoints(s32 playerId) {
    JetSki* jetSki = &JetSkis[playerId];
    s32 slot;
    s32 i;
    RiderJoint* joint;
    PoseSlot* pose;
    Vec root;
    Vec hipA;
    Vec hipB;
    s32 blendA;
    s32 blendB;
    PAD_STACK(8);

    if (RacePhaseMaybe == 0) {
        FinalizePoseSlotMaybe(playerId, &jetSki->poseSlots[jetSki->poseSlotCur]);
        return;
    }
    slot = jetSki->poseSlotPrev;
    jetSki->poseSlotPrev = jetSki->poseSlotCur;
    jetSki->poseSlotCur = jetSki->poseSlotSpare;
    jetSki->poseSlotSpare = slot;

    UpdateRiderSwayAndLeanMaybe(playerId);
    SaveJetSkiBasis(playerId);
    LevelBasisRollWhenSlow(playerId);
    LevelBasisPitchWhenSlow(playerId);
    UpdateAvgSpeedRingBuffer(playerId);
    if ((GameKind_80690fe6 == 0 || GameKind_80690fe6 == 3) && jetSki->dolphinMode == 0 && RaceContexts[playerId].rank == 1) {
        for (i = 0; i < NumCharactersInRace; i++) {
            if (RaceContexts[i].rank == 0) {
                TriggerOvertakeWaveMaybe(jetSki, &JetSkis[i]);
                break;
            }
        }
    }
    TriggerRivalBumpDodgeMaybe(playerId);
    UpdateRiderAnimation(playerId);
    if (jetSki->anim == ANIM_IDLE) {
        SetRiderJointModesForAnimFrame(playerId, jetSki->anim, jetSki->animFrame, &blendA, &blendB);
    }

    FillRiderJointsFromPoseMaybe(playerId, &jetSki->poseSlots[jetSki->poseSlotCur], jetSki->riderJoints);
    root.x = jetSki->riderJoints[JOINT_PELVIS].targetPos.x;
    root.y = jetSki->riderJoints[JOINT_PELVIS].targetPos.y;
    root.z = jetSki->riderJoints[JOINT_PELVIS].targetPos.z;
    hipA.x = jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x;
    hipA.y = jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y;
    hipA.z = jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z;
    hipB.x = jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x;
    hipB.y = jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y;
    hipB.z = jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z;
    SolveHandlebarPoleJointsMaybe(playerId);
    if (jetSki->crouchDipFactor < 1.0f) {
        if (jetSki->input.held & 0x200) {
            RaiseCrouchDip(jetSki);
        } else {
            jetSki->crouchDipFactor = 1.0f;
        }
    }
    UpdateRiderJointSpringsMaybe(playerId);
    if (jetSki->anim == ANIM_REGULAR || jetSki->anim == ANIM_IDLE) {
        LowerTorsoWhenLegsOverstretchedMaybe(jetSki);
        PinLeftFootToPoseAtLowSpeedMaybe(jetSki);
    }
    RelaxRiderJointLinks(playerId);
    SolveKneesMaybe(jetSki, &root, &hipA, &hipB);

    FillRiderJointsFromPoseMaybe(playerId, &jetSki->poseSlots[jetSki->poseSlotPrev], jetSki->riderJoints);
    for (joint = &jetSki->riderJoints[JOINT_JETSKI_FRONT]; joint >= jetSki->riderJoints; joint--) {
        joint->delta.x = joint->pos.x - joint->targetPos.x;
        joint->delta.y = joint->pos.y - joint->targetPos.y;
        joint->delta.z = joint->pos.z - joint->targetPos.z;
    }
    WriteRiderJointsToPoseSlot(playerId);
    pose = &jetSki->poseSlots[jetSki->poseSlotCur];
    ConstrainPoseSegmentLengthMaybe(jetSki);
    OrthonormalizePoseSlot(pose);
    FinalizePoseSlotMaybe(playerId, pose);
    RestoreJetSkiBasis(playerId);
}

void LevelBasisRollWhenSlow(s32 playerId) {
    JetSki* jetSki = &JetSkis[playerId];
    Vec flat;
    Vec v;
    f32 scale;
    f32 t;

    if (sqrtf(jetSki->velocity.x * jetSki->velocity.x + jetSki->velocity.z * jetSki->velocity.z) >= KMH_TO_UNITS(5.0)) {
        return;
    }
    flat.x = jetSki->leftDir.x;
    flat.y = 0.0f;
    flat.z = jetSki->leftDir.z;
    scale = 1.0f / sqrtf(flat.x * flat.x + flat.z * flat.z);
    flat.x *= scale;
    flat.z *= scale;
    t = 1.0 - pow(jetSki->leftDir.x * flat.x + jetSki->leftDir.z * flat.z, 8.0);
    v.x = 0.7 * jetSki->leftDir.x + t * flat.x;
    v.y = 0.7 * jetSki->leftDir.y + t * flat.y;
    v.z = 0.7 * jetSki->leftDir.z + t * flat.z;
    scale = 1.0f / sqrtf(v.x * v.x + v.y * v.y + v.z * v.z);
    scale = 0.1f * scale;
    v.x = 0.9f * jetSki->leftDir.x + scale * v.x;
    v.y = 0.9f * jetSki->leftDir.y + scale * v.y;
    v.z = 0.9f * jetSki->leftDir.z + scale * v.z;
    scale = 1.0f / sqrtf(v.x * v.x + v.y * v.y + v.z * v.z);
    jetSki->leftDir.x = scale * v.x;
    jetSki->leftDir.y = scale * v.y;
    jetSki->leftDir.z = scale * v.z;
    v.x = jetSki->forwardDir.y * jetSki->leftDir.z - jetSki->forwardDir.z * jetSki->leftDir.y;
    v.y = jetSki->forwardDir.z * jetSki->leftDir.x - jetSki->forwardDir.x * jetSki->leftDir.z;
    v.z = jetSki->forwardDir.x * jetSki->leftDir.y - jetSki->forwardDir.y * jetSki->leftDir.x;
    scale = 1.0f / sqrtf(v.x * v.x + v.y * v.y + v.z * v.z);
    jetSki->upDir.x = scale * v.x;
    jetSki->upDir.y = scale * v.y;
    jetSki->upDir.z = scale * v.z;
}

void SaveJetSkiBasis(s32 playerId) {
    JetSki* jetSki = &JetSkis[playerId];

    SavedJetSkiBasis.left.x = jetSki->leftDir.x;
    SavedJetSkiBasis.left.y = jetSki->leftDir.y;
    SavedJetSkiBasis.left.z = jetSki->leftDir.z;
    SavedJetSkiBasis.up.x = jetSki->upDir.x;
    SavedJetSkiBasis.up.y = jetSki->upDir.y;
    SavedJetSkiBasis.up.z = jetSki->upDir.z;
    SavedJetSkiBasis.forward.x = jetSki->forwardDir.x;
    SavedJetSkiBasis.forward.y = jetSki->forwardDir.y;
    SavedJetSkiBasis.forward.z = jetSki->forwardDir.z;
}

void RestoreJetSkiBasis(s32 playerId) {
    JetSkis[playerId].leftDir.x = SavedJetSkiBasis.left.x;
    JetSkis[playerId].leftDir.y = SavedJetSkiBasis.left.y;
    JetSkis[playerId].leftDir.z = SavedJetSkiBasis.left.z;
    JetSkis[playerId].upDir.x = SavedJetSkiBasis.up.x;
    JetSkis[playerId].upDir.y = SavedJetSkiBasis.up.y;
    JetSkis[playerId].upDir.z = SavedJetSkiBasis.up.z;
    JetSkis[playerId].forwardDir.x = SavedJetSkiBasis.forward.x;
    JetSkis[playerId].forwardDir.y = SavedJetSkiBasis.forward.y;
    JetSkis[playerId].forwardDir.z = SavedJetSkiBasis.forward.z;
}

void LevelBasisPitchWhenSlow(s32 playerId) {
    JetSki* jetSki = &JetSkis[playerId];
    Vec flat;
    Vec v;
    f32 scale;
    f32 t;
    PAD_STACK(8);

    if (sqrtf(jetSki->velocity.x * jetSki->velocity.x + jetSki->velocity.z * jetSki->velocity.z) >= KMH_TO_UNITS(5.0)) {
        return;
    }
    flat.x = jetSki->forwardDir.x;
    flat.y = 0.0f;
    flat.z = jetSki->forwardDir.z;
    scale = 1.0f / sqrtf(flat.x * flat.x + flat.z * flat.z);
    flat.x *= scale;
    flat.z *= scale;
    t = 1.0 - pow(jetSki->forwardDir.x * flat.x + jetSki->forwardDir.z * flat.z, 6.0);
    v.x = 0.9 * jetSki->forwardDir.x + t * flat.x;
    v.y = 0.9 * jetSki->forwardDir.y + t * flat.y;
    v.z = 0.9 * jetSki->forwardDir.z + t * flat.z;
    scale = 1.0f / sqrtf(v.x * v.x + v.y * v.y + v.z * v.z);
    jetSki->forwardDir.x = scale * v.x;
    jetSki->forwardDir.y = scale * v.y;
    jetSki->forwardDir.z = scale * v.z;
    v.x = jetSki->forwardDir.y * jetSki->leftDir.z - jetSki->forwardDir.z * jetSki->leftDir.y;
    v.y = jetSki->forwardDir.z * jetSki->leftDir.x - jetSki->forwardDir.x * jetSki->leftDir.z;
    v.z = jetSki->forwardDir.x * jetSki->leftDir.y - jetSki->forwardDir.y * jetSki->leftDir.x;
    scale = 1.0f / sqrtf(v.x * v.x + v.y * v.y + v.z * v.z);
    jetSki->upDir.x = scale * v.x;
    jetSki->upDir.y = scale * v.y;
    jetSki->upDir.z = scale * v.z;
}
