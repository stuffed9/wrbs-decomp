#include <dolphin.h>
#include <placeholder.h>
#include <libc/math.h>
#include <libc/string.h>
#include <wr/jetski.h>
#include <wr/racecontext.h>
#include <wr/rideranim.h>
#include <wr/wrAnim.h>
#include <wr/wrAnimUnk_80048B34.h>
#include <wr/wrRider.h>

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

// The animations 26 to 29 have no data: BuildUnusedAnimPoseStub builds them
#define IS_UNUSED_ANIM(anim) ((anim) >= ANIM_UNUSED_26 && (anim) <= ANIM_UNUSED_29)

extern JetSki JetSkis[];
extern JetSkiBasis SavedJetSkiBasis;
extern AnimFrameHold lbl_802BCE70[]; // TODO: name. [player], all { 0, 0, { 1, 1 } }
extern const s8 lbl_8016FA60[24][2]; // TODO: name. The two riderJoints of each riderLink
extern RaceContext RaceContexts[];
extern s16 RaceControlModeMaybe;
extern s16 GameKind_80690fe6;
extern s32 NumCharactersInRace;


// Not decompiled yet: these signatures come from the calls in this file.
void BlendRiderPoseMaybe(s32 playerId, RiderAnim anim, s32 frame, s32* outA, s32* outB);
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
    u8 _[8];
    JetSki* jetSki = &JetSkis[playerId];
    AnimFrameHold* hold = &lbl_802BCE70[playerId];
    s32 nextFrame;
    s32 blendA;
    s32 blendB;
    Vec left;
    Vec up;
    Vec forward;
    Vec newLeft;
    Vec newUp;

    BlendRiderPoseMaybe(playerId, anim, frame, &blendA, &blendB);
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
    u8 _[8];
    RiderJoint* joint;
    s32 blendA;
    s32 blendB;

    jetSki->simulateHandlebar = IS_UNUSED_ANIM(anim) ? FALSE : TRUE;
    if (anim == ANIM_FALLEN || anim == ANIM_HOLD_ON || anim == ANIM_STANDING || (anim >= ANIM_UNUSED_26 && anim <= ANIM_UNUSED_29)) {
        for (joint = &jetSki->riderJoints[20]; joint >= jetSki->riderJoints; joint--) {
            joint->mode = 0;
        }
        jetSki->holdOnFrames = anim == ANIM_HOLD_ON ? 0 : jetSki->holdOnFrames;
    } else {
        for (joint = &jetSki->riderJoints[20]; joint >= jetSki->riderJoints; joint--) {
            joint->mode = 1;
        }
    }
    switch (anim) {
    case ANIM_NONE:
    case ANIM_REGULAR:
    case ANIM_33:
        if (jetSki->dolphinMode != 0) {
            jetSki->riderJoints[17].mode = 0;
            jetSki->riderJoints[9].mode = 0;
            jetSki->riderJoints[4].mode = 0;
            jetSki->riderJoints[16].mode = 0;
            jetSki->riderJoints[8].mode = 0;
        }
        break;
    case ANIM_HOLD_ON:
        jetSki->riderJoints[4].mode = 5;
        jetSki->riderJoints[17].mode = 5;
        jetSki->riderJoints[9].mode = 5;
        jetSki->riderJoints[13].mode = 5;
        jetSki->riderJoints[5].mode = 5;
        jetSki->riderJoints[8].mode = 2;
        jetSki->riderJoints[16].mode = 3;
        break;
    case ANIM_IDLE:
        jetSki->riderJoints[20].mode = 0;
        jetSki->riderJoints[19].mode = 0;
        jetSki->riderJoints[12].mode = 0;
        jetSki->riderJoints[11].mode = 0;
        jetSki->riderJoints[8].mode = 2;
        jetSki->riderJoints[16].mode = 3;
        break;
    case ANIM_HANDSTAND:
        jetSki->riderJoints[16].mode = 0;
        jetSki->riderJoints[8].mode = 0;
        jetSki->riderJoints[17].mode = 0;
        jetSki->riderJoints[9].mode = 0;
        jetSki->simulateHandlebar = FALSE;
        break;
    case ANIM_STANDING:
        jetSki->simulateHandlebar = FALSE;
        break;
    case ANIM_GET_UP_FAST:
    case ANIM_GET_UP_STRUGGLE:
        jetSki->riderJoints[16].mode = 0;
        jetSki->riderJoints[8].mode = 0;
        jetSki->riderJoints[18].mode = 0;
        jetSki->riderJoints[20].mode = 0;
        jetSki->riderJoints[19].mode = 0;
        jetSki->riderJoints[17].mode = 0;
        jetSki->riderJoints[10].mode = 0;
        jetSki->riderJoints[12].mode = 0;
        jetSki->riderJoints[11].mode = 0;
        jetSki->riderJoints[9].mode = 0;
        jetSki->riderJoints[4].mode = 0;
        jetSki->riderJoints[1].mode = 0;
        jetSki->riderJoints[0].mode = 0;
        break;
    case ANIM_CELEBRATE:
        jetSki->riderJoints[20].mode = 0;
        jetSki->riderJoints[19].mode = 0;
        jetSki->riderJoints[12].mode = 0;
        jetSki->riderJoints[11].mode = 0;
        jetSki->riderJoints[16].mode = 3;
        break;
    case ANIM_COWBOY:
    case ANIM_BULLET:
        jetSki->simulateHandlebar = FALSE;
        jetSki->riderJoints[15].mode = 0;
        jetSki->riderJoints[7].mode = 0;
        // fallthrough
    case ANIM_BACKWARDS:
    case ANIM_FLIP_SUB:
        jetSki->riderJoints[17].mode = 0;
        jetSki->riderJoints[9].mode = 0;
        jetSki->riderJoints[4].mode = 0;
        jetSki->riderJoints[18].mode = 0;
        jetSki->riderJoints[10].mode = 0;
        break;
    case ANIM_CELEBRATE_BIG:
        jetSki->riderJoints[20].mode = 0;
        jetSki->riderJoints[19].mode = 0;
        jetSki->riderJoints[12].mode = 0;
        jetSki->riderJoints[11].mode = 0;
        break;
    case ANIM_SAD:
        jetSki->riderJoints[20].mode = 0;
        jetSki->riderJoints[19].mode = 0;
        jetSki->riderJoints[12].mode = 0;
        jetSki->riderJoints[11].mode = 0;
        jetSki->riderJoints[16].mode = 3;
        break;
    case ANIM_RETIRE:
        jetSki->riderJoints[18].mode = 0;
        jetSki->riderJoints[20].mode = 0;
        jetSki->riderJoints[19].mode = 0;
        jetSki->riderJoints[10].mode = 0;
        jetSki->riderJoints[12].mode = 0;
        jetSki->riderJoints[11].mode = 0;
        break;
    case ANIM_HEEL_CLICKER:
        jetSki->riderJoints[16].mode = 0;
        jetSki->riderJoints[8].mode = 0;
        jetSki->riderJoints[17].mode = 0;
        jetSki->riderJoints[9].mode = 0;
        jetSki->riderJoints[4].mode = 0;
        jetSki->simulateHandlebar = FALSE;
        break;
    }
    BlendRiderPoseMaybe(playerId, anim, jetSki->animFrame, &blendA, &blendB);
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

// TODO: 9 lines left: the original sets up the counter (`li r0, 3; mtctr`) before the JetSkis address.
void InitRiderJointLinks(s32 playerId) {
    JetSki* jetSki = &JetSkis[playerId];
    RiderJointLink* links = jetSki->riderLinks;
    int i;

    for (i = 0; i < 24; i++) {
        links[i].a = &jetSki->riderJoints[lbl_8016FA60[i][0]];
        links[i].b = &jetSki->riderJoints[lbl_8016FA60[i][1]];
    }
    ComputeRiderSegmentLengths(playerId);
    ComputeRiderRestOffsetsMaybe(playerId);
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

// TODO: the loop's `other` pointer and `nearest` swap registers (the original adds JetSkis@l straight
// into r30), and the Vec locals sit 8 bytes higher than ours. The frame is 0x10 bigger than our
// locals explain, hence the `u8 _[16]`.
void TriggerRivalBumpDodgeMaybe(s32 playerId) {
    JetSki* jetSki = &JetSkis[playerId];
    f32 minDist = 100.0f;
    u8 _[16];
    s32 nearest;
    s32 i;
    JetSki* other;
    JetSki* rival;
    f32 dist;
    f32 dot;
    f32 speedDiff;
    Vec forward;
    Vec toRival;
    Vec cross;

    if ((GameKind_80690fe6 != 0 && GameKind_80690fe6 != 3) || jetSki->impactMagWithOtherJetSki < 0.1f * jetSki->crashThresholdOtherJetSki ||
        jetSki->impactMagWithOtherJetSki > 1.5f * jetSki->crashThresholdOtherJetSki || jetSki->curSpeed < KMH_TO_UNITS(60.0f) || jetSki->dolphinMode ||
        jetSki->overtakeWaveState != 0 || jetSki->dodgeAnimState != 0) {
        return;
    }
    for (i = 0, other = JetSkis; i < NumCharactersInRace; i++, other++) {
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
