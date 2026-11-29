#include <dolphin.h>
#include <placeholder.h>
#include <libc/math.h>
#include <libc/string.h>
#include <wr/jetski.h>
#include <wr/rideranim.h>
#include <wr/vecmacros.h>
#include <wr/wrAnim.h>
#include <wr/wrCollision.h>

// Rider skeleton animation: samples AnimData into PoseSlots, blends them and solves the arms and legs.

typedef struct AvgSpeedRing {
    s32 frameCounters[8]; // 0x0
    s32 writeIdx[8]; // 0x20
    f32 samples[8][5]; // 0x40
} AvgSpeedRing;

extern JetSki JetSkis[];
static AvgSpeedRing AvgSpeedRingBuffer;

extern Mtx sJetSkiViewPosMtx[][20];

#define DIMS RiderSkeletonDims.dims[skeleton]

// fabricated, copied from wrRiderPose.c: the original clears the sign bit through memory
static inline f32 AbsF(f32 x) {
    *(s32*)&x &= 0x7FFFFFFF;
    return x;
}

void OrthonormalizeBoneFrame(BoneFrame* bone) {
    f32 lenSq;
    f32 scale;
    f32 sideX;
    f32 sideY;
    f32 sideZ;

    if ((lenSq = bone->dir.x * bone->dir.x + bone->dir.y * bone->dir.y + bone->dir.z * bone->dir.z) != 0.0f) {
        scale = 1.0f / sqrtf(lenSq);
        bone->dir.x *= scale;
        bone->dir.y *= scale;
        bone->dir.z *= scale;

        sideX = bone->up.y * bone->dir.z - bone->up.z * bone->dir.y;
        sideY = bone->up.z * bone->dir.x - bone->up.x * bone->dir.z;
        sideZ = bone->up.x * bone->dir.y - bone->up.y * bone->dir.x;

        bone->up.x = bone->dir.y * sideZ - bone->dir.z * sideY;
        bone->up.y = bone->dir.z * sideX - bone->dir.x * sideZ;
        bone->up.z = bone->dir.x * sideY - bone->dir.y * sideX;

        if ((lenSq = bone->up.x * bone->up.x + bone->up.y * bone->up.y + bone->up.z * bone->up.z) != 0.0f) {
            lenSq = sqrtf(lenSq);
            scale = 1.0f / lenSq;
            bone->up.x *= scale;
            bone->up.y *= scale;
            bone->up.z *= scale;
        }
    }
}

void OrthonormalizePoseSlot(PoseSlot* slot) {
    s32 i;

    for (i = 0; i < slot->numBones; i++) {
        OrthonormalizeBoneFrame(&slot->bones[i]);
    }
}

void JetSkiLocalToWorldForAnimation(JetSki* jetSki, AnimFrame* frame, BoneFrame* out) {
    f32 x;
    f32 y;
    f32 z;

    x = (1.0f / 16) * frame->pos[0];
    y = (1.0f / 16) * frame->pos[1];
    z = (1.0f / 16) * frame->pos[2];
    out->pos.x = jetSki->position.x + (jetSki->leftDir.x * x + jetSki->upDir.x * y + jetSki->forwardDir.x * z);
    out->pos.y = jetSki->position.y + (jetSki->leftDir.y * x + jetSki->upDir.y * y + jetSki->forwardDir.y * z);
    out->pos.z = jetSki->position.z + (jetSki->leftDir.z * x + jetSki->upDir.z * y + jetSki->forwardDir.z * z);

    x = (1.0f / 127) * frame->dir[0];
    y = (1.0f / 127) * frame->dir[1];
    z = (1.0f / 127) * frame->dir[2];
    out->dir.x = jetSki->leftDir.x * x + jetSki->upDir.x * y + jetSki->forwardDir.x * z;
    out->dir.y = jetSki->leftDir.y * x + jetSki->upDir.y * y + jetSki->forwardDir.y * z;
    out->dir.z = jetSki->leftDir.z * x + jetSki->upDir.z * y + jetSki->forwardDir.z * z;

    x = (1.0f / 127) * frame->up[0];
    y = (1.0f / 127) * frame->up[1];
    z = (1.0f / 127) * frame->up[2];
    out->up.x = jetSki->leftDir.x * x + jetSki->upDir.x * y + jetSki->forwardDir.x * z;
    out->up.y = jetSki->leftDir.y * x + jetSki->upDir.y * y + jetSki->forwardDir.y * z;
    out->up.z = jetSki->leftDir.z * x + jetSki->upDir.z * y + jetSki->forwardDir.z * z;
}

void AnimFrameLocalToWorldYawOnly(JetSki* jetSki, AnimFrame* frame, BoneFrame* out) {
    f32 x;
    f32 y;
    f32 z;

    x = (1.0f / 16) * frame->pos[0];
    y = (1.0f / 16) * frame->pos[1];
    z = (1.0f / 16) * frame->pos[2];
    out->pos.x = jetSki->position.x + (jetSki->headingMtx2d[1][0] * x + jetSki->headingMtx2d[0][0] * z);
    out->pos.y = y + jetSki->position.y;
    out->pos.z = jetSki->position.z + (jetSki->headingMtx2d[1][1] * x + jetSki->headingMtx2d[0][1] * z);

    x = (1.0f / 127) * frame->dir[0];
    y = (1.0f / 127) * frame->dir[1];
    z = (1.0f / 127) * frame->dir[2];
    out->dir.x = jetSki->headingMtx2d[1][0] * x + jetSki->headingMtx2d[0][0] * z;
    out->dir.y = y;
    out->dir.z = jetSki->headingMtx2d[1][1] * x + jetSki->headingMtx2d[0][1] * z;

    x = (1.0f / 127) * frame->up[0];
    y = (1.0f / 127) * frame->up[1];
    z = (1.0f / 127) * frame->up[2];
    out->up.x = jetSki->headingMtx2d[1][0] * x + jetSki->headingMtx2d[0][0] * z;
    out->up.y = y;
    out->up.z = jetSki->headingMtx2d[1][1] * x + jetSki->headingMtx2d[0][1] * z;
}

s32 SampleAnimFrameToPoseSlot(s32 playerId, PoseSlot* slot, s32 animIdx, s32 frameIdx) {
    JetSki* jetSki;
    AnimData* anim;
    AnimTrack* firstTrack;
    AnimTrack* track;
    BoneFrame* bone;
    s32 i;
    s32 skeleton;
    s32 numTracks;

    jetSki = &JetSkis[playerId];
    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;
    if (animIdx >= 26) {
        return -1;
    }
    anim = RiderAnimSets[skeleton][animIdx];
    numTracks = anim->numTracks;
    i = 0;
    do {
        if ((firstTrack = anim->tracks[i]) != NULL) {
            break;
        }
    } while (i++ < numTracks);
    if (frameIdx >= firstTrack->numFrames) {
        frameIdx = firstTrack->numFrames - 1;
    }
    bone = slot->bones;
    for (i = 0; i < anim->numTracks; i++) {
        track = anim->tracks[i];
        if (track != NULL) {
            JetSkiLocalToWorldForAnimation(jetSki, &track->frames[frameIdx], bone);
        }
        bone++;
    }
    frameIdx++;
    if (frameIdx >= firstTrack->numFrames) {
        frameIdx = -1;
    }
    return frameIdx;
}

s32 SampleAnimFrameToPoseSlotYawOnly(s32 playerId, PoseSlot* slot, s32 animIdx, s32 frameIdx) {
    JetSki* jetSki;
    AnimData* anim;
    AnimTrack* firstTrack;
    AnimTrack* track;
    BoneFrame* bone;
    s32 i;
    s32 skeleton;
    s32 numTracks;

    jetSki = &JetSkis[playerId];
    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;
    if (animIdx >= 26) {
        return -1;
    }
    anim = RiderAnimSets[skeleton][animIdx];
    numTracks = anim->numTracks;
    i = 0;
    do {
        if ((firstTrack = anim->tracks[i]) != NULL) {
            break;
        }
    } while (i++ < numTracks);
    if (frameIdx >= firstTrack->numFrames) {
        frameIdx = firstTrack->numFrames - 1;
    }
    bone = slot->bones;
    for (i = 0; i < anim->numTracks; i++) {
        track = anim->tracks[i];
        if (track != NULL) {
            AnimFrameLocalToWorldYawOnly(jetSki, &track->frames[frameIdx], bone);
        }
        bone++;
    }
    frameIdx++;
    if (frameIdx >= firstTrack->numFrames) {
        frameIdx = -1;
    }
    return frameIdx;
}

// TODO: nonmatching, only hintX and hintZ swap f29/f31 (the original loads hintY, hintX, hintZ); 11 wrong lines.
// Tried: every move of one declaration, the order of the side and perp statements, the cross products negated.
void SolveTwoBoneIkMaybe(f32* outX, f32* outY, f32* outZ, f32 ax, f32 ay, f32 az, f32 bx, f32 by, f32 bz, f32 lenSqA, f32 lenSqB, f32 hintX, f32 hintY, f32 hintZ) {
    f32 dx;
    f32 dy;
    f32 dz;
    f32 distSq;
    f32 t;
    f32 midX;
    f32 midY;
    f32 midZ;
    f32 offX;
    f32 offY;
    f32 offZ;
    f32 heightSq;
    f32 sideX;
    f32 sideY;
    f32 sideZ;
    f32 perpZ;
    f32 perpY;
    f32 perpX;
    f32 perpLenSq;

    dz = bz - az;
    dx = bx - ax;
    dy = by - ay;
    distSq = dx * dx + dy * dy + dz * dz;
    if (!(distSq < 1e-6)) {
        t = (0.5 / distSq) * (distSq + (lenSqA - lenSqB));
        midX = ax + t * dx;
        midY = ay + t * dy;
        midZ = az + t * dz;
        offX = midX - ax;
        offY = midY - ay;
        offZ = midZ - az;
        heightSq = lenSqA - offX * offX - offY * offY - offZ * offZ;
        if (!(heightSq <= 0.0f)) {
            sideX = hintY * dz - hintZ * dy;
            sideY = hintZ * dx - hintX * dz;
            sideZ = hintX * dy - hintY * dx;
            perpX = dy * sideZ - dz * sideY;
            perpY = dz * sideX - dx * sideZ;
            perpZ = dx * sideY - dy * sideX;
            perpLenSq = perpX * perpX + perpY * perpY + perpZ * perpZ;
            if (perpLenSq != 0.0f) {
                t = sqrtf(heightSq / perpLenSq);
                *outX = midX + t * perpX;
                *outY = midY + t * perpY;
                *outZ = midZ + t * perpZ;
                return;
            }
        }
    }
    lenSqA = sqrtf(lenSqA);
    lenSqB = sqrtf(lenSqB);
    t = lenSqA / (lenSqA + lenSqB);
    *outX = ax + t * dx;
    *outY = ay + t * dy;
    *outZ = az + t * dz;
}

void LerpBoneFrame(BoneFrame* out, BoneFrame* a, BoneFrame* b, f32 t) {
    f32 x;
    f32 y;
    f32 z;
    f32 lenSq;
    f32 scale;

    out->pos.x = a->pos.x + t * (b->pos.x - a->pos.x);
    out->pos.y = a->pos.y + t * (b->pos.y - a->pos.y);
    out->pos.z = a->pos.z + t * (b->pos.z - a->pos.z);

    x = a->dir.x + t * (b->dir.x - a->dir.x);
    y = a->dir.y + t * (b->dir.y - a->dir.y);
    z = a->dir.z + t * (b->dir.z - a->dir.z);
    if ((lenSq = x * x + y * y + z * z) != 0.0f) {
        scale = 1.0f / sqrtf(lenSq);
        out->dir.x = scale * x;
        out->dir.y = scale * y;
        out->dir.z = scale * z;

        x = a->up.x + t * (b->up.x - a->up.x);
        y = a->up.y + t * (b->up.y - a->up.y);
        z = a->up.z + t * (b->up.z - a->up.z);
        if ((lenSq = x * x + y * y + z * z) != 0.0f) {
            scale = 1.0f / sqrtf(lenSq);
            out->up.x = scale * x;
            out->up.y = scale * y;
            out->up.z = scale * z;

            x = out->up.y * out->dir.z - out->up.z * out->dir.y;
            y = out->up.z * out->dir.x - out->up.x * out->dir.z;
            z = out->up.x * out->dir.y - out->up.y * out->dir.x;
            if ((lenSq = x * x + y * y + z * z) != 0.0f) {
                scale = 1.0f / sqrtf(lenSq);
                x *= scale;
                y *= scale;
                z *= scale;
                out->up.x = out->dir.y * z - out->dir.z * y;
                out->up.y = out->dir.z * x - out->dir.x * z;
                out->up.z = out->dir.x * y - out->dir.y * x;
            }
        }
    }
}

void BlendPoseSlotsMaybe(PoseSlot* out, PoseSlot* a, PoseSlot* b, f32 t) {
    s32 i;

    for (i = 0; i < out->numBones; i++) {
        LerpBoneFrame(&out->bones[i], &a->bones[i], &b->bones[i], t);
    }
}

void FillRiderJointsFromPoseMaybe(s32 playerId, PoseSlot* slot, RiderJoint* joints) {
    s32 skeleton;

    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;
    VEC3_ADD_SCALED(joints[JOINT_HEAD_FRONT].targetPos, slot->bones[BONE_HEAD].pos, slot->bones[BONE_HEAD].dir, DIMS.headFrontLength);
    VEC3_SET(joints[JOINT_HEAD].targetPos, slot->bones[BONE_HEAD].pos);
    VEC3_SET(joints[JOINT_NECK].targetPos, slot->bones[BONE_NECK].pos);
    VEC3_SET(joints[JOINT_SPINE].targetPos, slot->bones[BONE_CHEST].pos);
    VEC3_SET(joints[JOINT_PELVIS].targetPos, slot->bones[BONE_PELVIS].pos);
    VEC3_SET(joints[JOINT_LEFT_SHOULDER].targetPos, slot->bones[BONE_LEFT_UPPER_ARM].pos);
    VEC3_SET(joints[JOINT_LEFT_ELBOW].targetPos, slot->bones[BONE_LEFT_FOREARM].pos);
    VEC3_SET(joints[JOINT_LEFT_WRIST].targetPos, slot->bones[BONE_LEFT_HAND].pos);
    VEC3_ADD_SCALED(joints[JOINT_LEFT_FINGERS].targetPos, slot->bones[BONE_LEFT_HAND].pos, slot->bones[BONE_LEFT_HAND].dir, DIMS.handLength);
    VEC3_SET(joints[JOINT_LEFT_HIP].targetPos, slot->bones[BONE_LEFT_THIGH].pos);
    VEC3_SET(joints[JOINT_LEFT_KNEE].targetPos, slot->bones[BONE_LEFT_SHIN].pos);
    VEC3_SET(joints[JOINT_LEFT_ANKLE].targetPos, slot->bones[BONE_LEFT_FOOT].pos);
    VEC3_ADD_SCALED(joints[JOINT_LEFT_TOE].targetPos, slot->bones[BONE_LEFT_FOOT].pos, slot->bones[BONE_LEFT_FOOT].dir, DIMS.footLength);
    VEC3_SET(joints[JOINT_RIGHT_SHOULDER].targetPos, slot->bones[BONE_RIGHT_UPPER_ARM].pos);
    VEC3_SET(joints[JOINT_RIGHT_ELBOW].targetPos, slot->bones[BONE_RIGHT_FOREARM].pos);
    VEC3_SET(joints[JOINT_RIGHT_WRIST].targetPos, slot->bones[BONE_RIGHT_HAND].pos);
    VEC3_ADD_SCALED(joints[JOINT_RIGHT_FINGERS].targetPos, slot->bones[BONE_RIGHT_HAND].pos, slot->bones[BONE_RIGHT_HAND].dir, DIMS.handLength);
    VEC3_SET(joints[JOINT_RIGHT_HIP].targetPos, slot->bones[BONE_RIGHT_THIGH].pos);
    VEC3_SET(joints[JOINT_RIGHT_KNEE].targetPos, slot->bones[BONE_RIGHT_SHIN].pos);
    VEC3_SET(joints[JOINT_RIGHT_ANKLE].targetPos, slot->bones[BONE_RIGHT_FOOT].pos);
    VEC3_ADD_SCALED(joints[JOINT_RIGHT_TOE].targetPos, slot->bones[BONE_RIGHT_FOOT].pos, slot->bones[BONE_RIGHT_FOOT].dir, DIMS.footLength);
    VEC3_SET(joints[JOINT_JETSKI].targetPos, slot->bones[BONE_JETSKI].pos);
    VEC3_ADD_SCALED(joints[JOINT_JETSKI_FRONT].targetPos, slot->bones[BONE_JETSKI].pos, slot->bones[BONE_JETSKI].dir, 10.0f);
    VEC3_SET(joints[JOINT_STEERING_COLUMN].targetPos, slot->bones[BONE_STEERING_COLUMN].pos);
    VEC3_SET(joints[JOINT_HANDLEBAR].targetPos, slot->bones[BONE_HANDLEBAR].pos);
    if (JetSkis[playerId].dolphinMode == 1) {
        if (JetSkis[playerId].anim == ANIM_REGULAR || JetSkis[playerId].anim == ANIM_HOLD_ON) {
            return;
        }
    }
    joints[JOINT_LEFT_GRIP].targetPos.x = slot->bones[BONE_HANDLEBAR].pos.x + (slot->bones[BONE_STEERING_COLUMN].dir.x * DIMS.gripOffset) + (slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth);
    joints[JOINT_LEFT_GRIP].targetPos.y = slot->bones[BONE_HANDLEBAR].pos.y + (slot->bones[BONE_STEERING_COLUMN].dir.y * DIMS.gripOffset) + (slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth);
    joints[JOINT_LEFT_GRIP].targetPos.z = slot->bones[BONE_HANDLEBAR].pos.z + (slot->bones[BONE_STEERING_COLUMN].dir.z * DIMS.gripOffset) + (slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth);
    joints[JOINT_RIGHT_GRIP].targetPos.x = (slot->bones[BONE_HANDLEBAR].pos.x + (slot->bones[BONE_STEERING_COLUMN].dir.x * DIMS.gripOffset)) - (slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth);
    joints[JOINT_RIGHT_GRIP].targetPos.y = (slot->bones[BONE_HANDLEBAR].pos.y + (slot->bones[BONE_STEERING_COLUMN].dir.y * DIMS.gripOffset)) - (slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth);
    joints[JOINT_RIGHT_GRIP].targetPos.z = (slot->bones[BONE_HANDLEBAR].pos.z + (slot->bones[BONE_STEERING_COLUMN].dir.z * DIMS.gripOffset)) - (slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth);
}

void InitRiderJointsFromPoseMaybe(s32 playerId, PoseSlot* slot, RiderJoint* joints) {
    s32 skeleton;

    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;
    VEC3_ADD_SCALED(joints[JOINT_HEAD_FRONT].pos, slot->bones[BONE_HEAD].pos, slot->bones[BONE_HEAD].dir, DIMS.headFrontLength);
    VEC3_SET(joints[JOINT_HEAD].pos, slot->bones[BONE_HEAD].pos);
    VEC3_SET(joints[JOINT_NECK].pos, slot->bones[BONE_NECK].pos);
    VEC3_SET(joints[JOINT_SPINE].pos, slot->bones[BONE_CHEST].pos);
    VEC3_SET(joints[JOINT_PELVIS].pos, slot->bones[BONE_PELVIS].pos);
    VEC3_SET(joints[JOINT_LEFT_SHOULDER].pos, slot->bones[BONE_LEFT_UPPER_ARM].pos);
    VEC3_SET(joints[JOINT_LEFT_ELBOW].pos, slot->bones[BONE_LEFT_FOREARM].pos);
    VEC3_SET(joints[JOINT_LEFT_WRIST].pos, slot->bones[BONE_LEFT_HAND].pos);
    VEC3_ADD_SCALED(joints[JOINT_LEFT_FINGERS].pos, slot->bones[BONE_LEFT_HAND].pos, slot->bones[BONE_LEFT_HAND].dir, DIMS.handLength);
    VEC3_SET(joints[JOINT_LEFT_HIP].pos, slot->bones[BONE_LEFT_THIGH].pos);
    VEC3_SET(joints[JOINT_LEFT_KNEE].pos, slot->bones[BONE_LEFT_SHIN].pos);
    VEC3_SET(joints[JOINT_LEFT_ANKLE].pos, slot->bones[BONE_LEFT_FOOT].pos);
    VEC3_ADD_SCALED(joints[JOINT_LEFT_TOE].pos, slot->bones[BONE_LEFT_FOOT].pos, slot->bones[BONE_LEFT_FOOT].dir, DIMS.footLength);
    VEC3_SET(joints[JOINT_RIGHT_SHOULDER].pos, slot->bones[BONE_RIGHT_UPPER_ARM].pos);
    VEC3_SET(joints[JOINT_RIGHT_ELBOW].pos, slot->bones[BONE_RIGHT_FOREARM].pos);
    VEC3_SET(joints[JOINT_RIGHT_WRIST].pos, slot->bones[BONE_RIGHT_HAND].pos);
    VEC3_ADD_SCALED(joints[JOINT_RIGHT_FINGERS].pos, slot->bones[BONE_RIGHT_HAND].pos, slot->bones[BONE_RIGHT_HAND].dir, DIMS.handLength);
    VEC3_SET(joints[JOINT_RIGHT_HIP].pos, slot->bones[BONE_RIGHT_THIGH].pos);
    VEC3_SET(joints[JOINT_RIGHT_KNEE].pos, slot->bones[BONE_RIGHT_SHIN].pos);
    VEC3_SET(joints[JOINT_RIGHT_ANKLE].pos, slot->bones[BONE_RIGHT_FOOT].pos);
    VEC3_ADD_SCALED(joints[JOINT_RIGHT_TOE].targetPos, slot->bones[BONE_RIGHT_FOOT].pos, slot->bones[BONE_RIGHT_FOOT].dir, DIMS.footLength);
    VEC3_SET(joints[JOINT_JETSKI].pos, slot->bones[BONE_JETSKI].pos);
    VEC3_ADD_SCALED(joints[JOINT_JETSKI_FRONT].pos, slot->bones[BONE_JETSKI].pos, slot->bones[BONE_JETSKI].dir, 10.0f);
    VEC3_SET(joints[JOINT_STEERING_COLUMN].pos, slot->bones[BONE_STEERING_COLUMN].pos);
    VEC3_SET(joints[JOINT_HANDLEBAR].pos, slot->bones[BONE_HANDLEBAR].pos);
    joints[JOINT_LEFT_GRIP].pos.x = slot->bones[BONE_HANDLEBAR].pos.x + (slot->bones[BONE_STEERING_COLUMN].dir.x * DIMS.gripOffset) + (slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth);
    joints[JOINT_LEFT_GRIP].pos.y = slot->bones[BONE_HANDLEBAR].pos.y + (slot->bones[BONE_STEERING_COLUMN].dir.y * DIMS.gripOffset) + (slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth);
    joints[JOINT_LEFT_GRIP].pos.z = slot->bones[BONE_HANDLEBAR].pos.z + (slot->bones[BONE_STEERING_COLUMN].dir.z * DIMS.gripOffset) + (slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth);
    joints[JOINT_RIGHT_GRIP].pos.x = (slot->bones[BONE_HANDLEBAR].pos.x + (slot->bones[BONE_STEERING_COLUMN].dir.x * DIMS.gripOffset)) - (slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth);
    joints[JOINT_RIGHT_GRIP].pos.y = (slot->bones[BONE_HANDLEBAR].pos.y + (slot->bones[BONE_STEERING_COLUMN].dir.y * DIMS.gripOffset)) - (slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth);
    joints[JOINT_RIGHT_GRIP].pos.z = (slot->bones[BONE_HANDLEBAR].pos.z + (slot->bones[BONE_STEERING_COLUMN].dir.z * DIMS.gripOffset)) - (slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth);
}

void WriteRiderJointsToPoseSlot(s32 playerId) {
    JetSki* jetSki;
    PoseSlot* slot;

    jetSki = &JetSkis[playerId];
    slot = &jetSki->poseSlots[jetSki->poseSlotCur];
    VEC3_SET(slot->bones[BONE_HEAD].pos, jetSki->riderJoints[JOINT_HEAD].pos);
    VEC3_SET(slot->bones[BONE_NECK].pos, jetSki->riderJoints[JOINT_NECK].pos);
    VEC3_SET(slot->bones[BONE_CHEST].pos, jetSki->riderJoints[JOINT_SPINE].pos);
    VEC3_SET(slot->bones[BONE_ABDOMEN].pos, jetSki->riderJoints[JOINT_PELVIS].pos);
    VEC3_SET(slot->bones[BONE_PELVIS].pos, jetSki->riderJoints[JOINT_PELVIS].pos);
    VEC3_SET(slot->bones[BONE_LEFT_UPPER_ARM].pos, jetSki->riderJoints[JOINT_LEFT_SHOULDER].pos);
    VEC3_SET(slot->bones[BONE_LEFT_FOREARM].pos, jetSki->riderJoints[JOINT_LEFT_ELBOW].pos);
    VEC3_SET(slot->bones[BONE_LEFT_HAND].pos, jetSki->riderJoints[JOINT_LEFT_WRIST].pos);
    VEC3_SET(slot->bones[BONE_LEFT_THIGH].pos, jetSki->riderJoints[JOINT_LEFT_HIP].pos);
    VEC3_SET(slot->bones[BONE_LEFT_SHIN].pos, jetSki->riderJoints[JOINT_LEFT_KNEE].pos);
    VEC3_SET(slot->bones[BONE_LEFT_FOOT].pos, jetSki->riderJoints[JOINT_LEFT_ANKLE].pos);
    VEC3_SET(slot->bones[BONE_RIGHT_UPPER_ARM].pos, jetSki->riderJoints[JOINT_RIGHT_SHOULDER].pos);
    VEC3_SET(slot->bones[BONE_RIGHT_FOREARM].pos, jetSki->riderJoints[JOINT_RIGHT_ELBOW].pos);
    VEC3_SET(slot->bones[BONE_RIGHT_HAND].pos, jetSki->riderJoints[JOINT_RIGHT_WRIST].pos);
    VEC3_SET(slot->bones[BONE_RIGHT_THIGH].pos, jetSki->riderJoints[JOINT_RIGHT_HIP].pos);
    VEC3_SET(slot->bones[BONE_RIGHT_SHIN].pos, jetSki->riderJoints[JOINT_RIGHT_KNEE].pos);
    VEC3_SET(slot->bones[BONE_RIGHT_FOOT].pos, jetSki->riderJoints[JOINT_RIGHT_ANKLE].pos);
    VEC3_SET(slot->bones[BONE_JETSKI].pos, jetSki->riderJoints[JOINT_JETSKI].pos);
    VEC3_SET(slot->bones[BONE_STEERING_COLUMN].pos, jetSki->riderJoints[JOINT_STEERING_COLUMN].pos);
    VEC3_SET(slot->bones[BONE_HANDLEBAR].pos, jetSki->riderJoints[JOINT_HANDLEBAR].pos);
    VEC3_SUB(slot->bones[BONE_HEAD].dir, jetSki->riderJoints[JOINT_HEAD_FRONT].pos, jetSki->riderJoints[JOINT_HEAD].pos);
    VEC3_SUB(slot->bones[BONE_NECK].dir, jetSki->riderJoints[JOINT_HEAD].pos, jetSki->riderJoints[JOINT_NECK].pos);
    VEC3_SUB(slot->bones[BONE_CHEST].dir, jetSki->riderJoints[JOINT_NECK].pos, jetSki->riderJoints[JOINT_SPINE].pos);
    VEC3_SUB(slot->bones[BONE_ABDOMEN].dir, jetSki->riderJoints[JOINT_SPINE].pos, jetSki->riderJoints[JOINT_PELVIS].pos);
    slot->bones[BONE_PELVIS].dir.x = (0.5 * (jetSki->riderJoints[JOINT_LEFT_HIP].pos.x + jetSki->riderJoints[JOINT_RIGHT_HIP].pos.x)) - jetSki->riderJoints[JOINT_PELVIS].pos.x;
    slot->bones[BONE_PELVIS].dir.y = (0.5 * (jetSki->riderJoints[JOINT_LEFT_HIP].pos.y + jetSki->riderJoints[JOINT_RIGHT_HIP].pos.y)) - jetSki->riderJoints[JOINT_PELVIS].pos.y;
    slot->bones[BONE_PELVIS].dir.z = (0.5 * (jetSki->riderJoints[JOINT_LEFT_HIP].pos.z + jetSki->riderJoints[JOINT_RIGHT_HIP].pos.z)) - jetSki->riderJoints[JOINT_PELVIS].pos.z;
    VEC3_SUB(slot->bones[BONE_LEFT_UPPER_ARM].dir, jetSki->riderJoints[JOINT_LEFT_ELBOW].pos, jetSki->riderJoints[JOINT_LEFT_SHOULDER].pos);
    VEC3_SUB(slot->bones[BONE_LEFT_FOREARM].dir, jetSki->riderJoints[JOINT_LEFT_WRIST].pos, jetSki->riderJoints[JOINT_LEFT_ELBOW].pos);
    VEC3_SUB(slot->bones[BONE_LEFT_HAND].dir, jetSki->riderJoints[JOINT_LEFT_FINGERS].pos, jetSki->riderJoints[JOINT_LEFT_WRIST].pos);
    VEC3_SUB(slot->bones[BONE_LEFT_THIGH].dir, jetSki->riderJoints[JOINT_LEFT_KNEE].pos, jetSki->riderJoints[JOINT_LEFT_HIP].pos);
    VEC3_SUB(slot->bones[BONE_LEFT_SHIN].dir, jetSki->riderJoints[JOINT_LEFT_ANKLE].pos, jetSki->riderJoints[JOINT_LEFT_KNEE].pos);
    VEC3_SUB(slot->bones[BONE_LEFT_FOOT].dir, jetSki->riderJoints[JOINT_LEFT_TOE].pos, jetSki->riderJoints[JOINT_LEFT_ANKLE].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_UPPER_ARM].dir, jetSki->riderJoints[JOINT_RIGHT_ELBOW].pos, jetSki->riderJoints[JOINT_RIGHT_SHOULDER].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_FOREARM].dir, jetSki->riderJoints[JOINT_RIGHT_WRIST].pos, jetSki->riderJoints[JOINT_RIGHT_ELBOW].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_HAND].dir, jetSki->riderJoints[JOINT_RIGHT_FINGERS].pos, jetSki->riderJoints[JOINT_RIGHT_WRIST].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_THIGH].dir, jetSki->riderJoints[JOINT_RIGHT_KNEE].pos, jetSki->riderJoints[JOINT_RIGHT_HIP].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_SHIN].dir, jetSki->riderJoints[JOINT_RIGHT_ANKLE].pos, jetSki->riderJoints[JOINT_RIGHT_KNEE].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_FOOT].dir, jetSki->riderJoints[JOINT_RIGHT_TOE].pos, jetSki->riderJoints[JOINT_RIGHT_ANKLE].pos);
    VEC3_SUB(slot->bones[BONE_JETSKI].dir, jetSki->riderJoints[JOINT_JETSKI_FRONT].pos, jetSki->riderJoints[JOINT_JETSKI].pos);
    VEC3_SUB(slot->bones[BONE_STEERING_COLUMN].dir, jetSki->riderJoints[JOINT_HANDLEBAR].pos, jetSki->riderJoints[JOINT_STEERING_COLUMN].pos);
    VEC3_SUB(slot->bones[BONE_HANDLEBAR].dir, jetSki->riderJoints[JOINT_LEFT_GRIP].pos, jetSki->riderJoints[JOINT_RIGHT_GRIP].pos);
}

void FinalizePoseSlotMaybe(s32 playerId, PoseSlot* slot) {
    Mtx* out;
    BoneFrame* bone;
    f32 lenSq;
    f32 scale;
    f32 sideX;
    f32 sideY;
    f32 sideZ;
    s32 i;
    PAD_STACK(8);

    out = sJetSkiViewPosMtx[playerId];
    for (i = 0; i < 20; i++) {
        bone = &slot->bones[i];
        if ((lenSq = bone->dir.x * bone->dir.x + bone->dir.y * bone->dir.y + bone->dir.z * bone->dir.z) == 0.0f) {
            return;
        }
        scale = 1.0f / sqrtf(lenSq);
        (*out)[0][2] = bone->dir.x *= scale;
        (*out)[1][2] = bone->dir.y *= scale;
        (*out)[2][2] = bone->dir.z *= scale;

        sideX = bone->up.y * bone->dir.z - bone->up.z * bone->dir.y;
        sideY = bone->up.z * bone->dir.x - bone->up.x * bone->dir.z;
        sideZ = bone->up.x * bone->dir.y - bone->up.y * bone->dir.x;

        bone->up.x = bone->dir.y * sideZ - bone->dir.z * sideY;
        bone->up.y = bone->dir.z * sideX - bone->dir.x * sideZ;
        bone->up.z = bone->dir.x * sideY - bone->dir.y * sideX;

        if ((lenSq = bone->up.x * bone->up.x + bone->up.y * bone->up.y + bone->up.z * bone->up.z) == 0.0f) {
            return;
        }
        lenSq = sqrtf(lenSq);
        scale = 1.0f / lenSq;
        (*out)[0][1] = bone->up.x *= scale;
        (*out)[1][1] = bone->up.y *= scale;
        (*out)[2][1] = bone->up.z *= scale;
        (*out)[0][0] = bone->up.y * bone->dir.z - bone->up.z * bone->dir.y;
        (*out)[1][0] = bone->up.z * bone->dir.x - bone->up.x * bone->dir.z;
        (*out)[2][0] = bone->up.x * bone->dir.y - bone->up.y * bone->dir.x;
        (*out)[0][3] = bone->pos.x;
        (*out)[1][3] = bone->pos.y;
        (*out)[2][3] = bone->pos.z;
        out++;
    }
}

// TODO: nonmatching, 79 wrong lines: the load order of the first two edge vectors differs, and the float
// registers follow. Copying chest's position into y, z, x first (`y = chest->pos.y;` ...) takes it to 21, but no
// other order of the copies does, so it looks like chance; reordering the six subtractions, Vec locals with
// VEC3_SUB and a Vec copy of chest->pos all made it worse.
void ConstrainPoseSegmentLengthMaybe(JetSki* jetSki) {
    BoneFrame* bones;
    BoneFrame* abdomen;
    BoneFrame* chest;
    BoneFrame* neck;
    f32 ax;
    f32 ay;
    f32 az;
    f32 bx;
    f32 by;
    f32 bz;
    f32 nx;
    f32 ny;
    f32 nz;
    f32 lenSq;
    f32 scale;
    f32 x;
    f32 y;
    f32 z;
    s32 skeleton;

    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    bones = jetSki->poseSlots[jetSki->poseSlotCur].bones;
    chest = &bones[BONE_CHEST];
    abdomen = &bones[BONE_ABDOMEN];
    neck = &bones[BONE_NECK];
    ay = bones[BONE_LEFT_UPPER_ARM].pos.y - chest->pos.y;
    by = bones[BONE_RIGHT_UPPER_ARM].pos.y - chest->pos.y;
    bz = bones[BONE_RIGHT_UPPER_ARM].pos.z - chest->pos.z;
    az = bones[BONE_LEFT_UPPER_ARM].pos.z - chest->pos.z;
    ax = bones[BONE_LEFT_UPPER_ARM].pos.x - chest->pos.x;
    bx = bones[BONE_RIGHT_UPPER_ARM].pos.x - chest->pos.x;
    nx = bz * ay - by * az;
    ny = bx * az - bz * ax;
    nz = by * ax - bx * ay;
    lenSq = sqrtf(nx * nx + ny * ny + nz * nz);
    scale = 1.0f / lenSq;
    chest->up.x = scale * nx;
    chest->up.y = scale * ny;
    chest->up.z = scale * nz;

    x = chest->pos.x + 0.25 * (neck->pos.x - chest->pos.x) - abdomen->pos.x;
    y = chest->pos.y + 0.25 * (neck->pos.y - chest->pos.y) - abdomen->pos.y;
    z = chest->pos.z + 0.25 * (neck->pos.z - chest->pos.z) - abdomen->pos.z;
    lenSq = sqrtf(x * x + y * y + z * z);
    scale = DIMS.abdomenLength / lenSq;
    chest->pos.x = abdomen->pos.x + scale * x;
    chest->pos.y = abdomen->pos.y + scale * y;
    chest->pos.z = abdomen->pos.z + scale * z;
    VEC3_SUB(chest->dir, neck->pos, chest->pos);
    VEC3_SUB(abdomen->dir, chest->pos, abdomen->pos);
}

// TODO: nonmatching, 47 wrong lines: the frame is 0x18 too small (0x90 for 0xA8), lenSq/offY get other float
// registers and schedule, and the straight-leg hint builds the slot address with addi/lwzx (the original: add, then
// lwz 0xe08), loads bones[BONE_LEFT_THIGH] before bones[BONE_LEFT_FOOT], and reads bones[BONE_RIGHT_SHIN] without the original's lfsu. A BoneFrame* bones
// local gets the address right but schedules the floats worse (59). Tried: inline helpers for the whole leg, the
// hint and the length, a Vec for dx/dy/dz (worse), mid bone pointers, every move of one declaration, block-scope
// dx/dy/dz/t/invT and a named len (no frame change). Lead: `static inline f32 VecMag(f32 x, f32 y, f32 z)` with a
// `len` local gives the frame (30 lines), but its slot lands between AbsF's and sqrtf's (sqrtf's y at 0x4C, the
// original's 0x58): the 12 bytes per leg are made after both legs' AbsF and sqrtf slots.
void SolveKneesMaybe(JetSki* jetSki, Vec* root, Vec* hipTargetA, Vec* hipTargetB) {
    Vec* hipA;
    Vec* kneeA;
    Vec* ankleA;
    Vec* hipB;
    Vec* kneeB;
    Vec* ankleB;
    BoneFrame* bone;
    PoseSlot* slot;
    Vec off;
    f32 lenSqA;
    f32 lenSqB;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 t;
    f32 invT;
    Vec hint;

    hipA = &jetSki->riderJoints[JOINT_LEFT_HIP].pos;
    kneeA = &jetSki->riderJoints[JOINT_LEFT_KNEE].pos;
    ankleA = &jetSki->riderJoints[JOINT_LEFT_ANKLE].pos;
    hipB = &jetSki->riderJoints[JOINT_RIGHT_HIP].pos;
    kneeB = &jetSki->riderJoints[JOINT_RIGHT_KNEE].pos;
    ankleB = &jetSki->riderJoints[JOINT_RIGHT_ANKLE].pos;
    lenSqA = RiderSkeletonDims.dims[jetSki->e00_riderOrSkeletonIndexMaybe].thighLength * RiderSkeletonDims.dims[jetSki->e00_riderOrSkeletonIndexMaybe].thighLength;
    lenSqB = RiderSkeletonDims.dims[jetSki->e00_riderOrSkeletonIndexMaybe].shinLength * RiderSkeletonDims.dims[jetSki->e00_riderOrSkeletonIndexMaybe].shinLength;
    VEC3_SUB(off, jetSki->riderJoints[JOINT_PELVIS].pos, *root);
    if (jetSki->anim != ANIM_REGULAR || !(jetSki->curSpeed > KMH_TO_UNITS(20.0f))) {
        hipA->x = hipTargetA->x + off.x;
        hipA->y = hipTargetA->y + off.y;
        hipA->z = hipTargetA->z + off.z;
        hipB->x = hipTargetB->x + off.x;
        hipB->y = hipTargetB->y + off.y;
        hipB->z = hipTargetB->z + off.z;

        if (jetSki->anim != ANIM_REGULAR) {
            dx = ankleA->x - hipA->x;
            dy = ankleA->y - hipA->y;
            bone = &jetSki->poseSlots[jetSki->poseSlotCur].bones[BONE_LEFT_THIGH];
            dz = ankleA->z - hipA->z;
            t = AbsF(dx * bone->up.x + dy * bone->up.y + dz * bone->up.z);
            t /= sqrtf(dx * dx + dy * dy + dz * dz);
            invT = 1.0 - t;
            hint.x = t * (kneeA->x - 0.5 * (hipA->x + ankleA->x)) + invT * bone->up.x;
            hint.y = t * (kneeA->y - 0.5 * (hipA->y + ankleA->y)) + invT * bone->up.y;
            hint.z = t * (kneeA->z - 0.5 * (hipA->z + ankleA->z)) + invT * bone->up.z;
        } else {
            slot = &jetSki->poseSlots[jetSki->poseSlotCur];
            hint.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + slot->bones[BONE_LEFT_FOOT].pos.x);
            hint.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + slot->bones[BONE_LEFT_FOOT].pos.y);
            hint.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + slot->bones[BONE_LEFT_FOOT].pos.z);
        }
        SolveTwoBoneIkMaybe(&kneeA->x, &kneeA->y, &kneeA->z, hipA->x, hipA->y, hipA->z, ankleA->x, ankleA->y, ankleA->z, lenSqA, lenSqB, hint.x, hint.y, hint.z);

        if (jetSki->anim != ANIM_REGULAR) {
            dx = ankleB->x - hipB->x;
            dy = ankleB->y - hipB->y;
            bone = &jetSki->poseSlots[jetSki->poseSlotCur].bones[BONE_RIGHT_THIGH];
            dz = ankleB->z - hipB->z;
            t = AbsF(dx * bone->up.x + dy * bone->up.y + dz * bone->up.z);
            t /= sqrtf(dx * dx + dy * dy + dz * dz);
            invT = 1.0 - t;
            hint.x = t * (kneeB->x - 0.5 * (hipB->x + ankleB->x)) + invT * bone->up.x;
            hint.y = t * (kneeB->y - 0.5 * (hipB->y + ankleB->y)) + invT * bone->up.y;
            hint.z = t * (kneeB->z - 0.5 * (hipB->z + ankleB->z)) + invT * bone->up.z;
        } else {
            slot = &jetSki->poseSlots[jetSki->poseSlotCur];
            hint.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + slot->bones[BONE_RIGHT_FOOT].pos.x);
            hint.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + slot->bones[BONE_RIGHT_FOOT].pos.y);
            hint.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + slot->bones[BONE_RIGHT_FOOT].pos.z);
        }
        SolveTwoBoneIkMaybe(&kneeB->x, &kneeB->y, &kneeB->z, hipB->x, hipB->y, hipB->z, ankleB->x, ankleB->y, ankleB->z, lenSqA, lenSqB, hint.x, hint.y, hint.z);

        bone = &jetSki->poseSlots[jetSki->poseSlotPrev].bones[BONE_LEFT_SHIN];
        VEC3_SET(bone->pos, *kneeA);
        bone = &jetSki->poseSlots[jetSki->poseSlotPrev].bones[BONE_RIGHT_SHIN];
        VEC3_SET(bone->pos, *kneeB);
    }
}

void LowerTorsoWhenLegsOverstretchedMaybe(JetSki* jetSki) {
    Vec* pelvis;
    Vec* spine;
    Vec* hipA;
    Vec* ankleA;
    Vec* hipB;
    Vec* ankleB;
    f32 x;
    f32 y;
    f32 z;
    f32 distA;
    f32 distB;
    f32 limit;
    f32 excessA;
    f32 excessB;
    f32 excess;
    f32 scale;
    s32 skeleton;
    s32 i;

    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    hipA = &jetSki->riderJoints[JOINT_LEFT_HIP].pos;
    ankleA = &jetSki->riderJoints[JOINT_LEFT_ANKLE].pos;
    hipB = &jetSki->riderJoints[JOINT_RIGHT_HIP].pos;
    ankleB = &jetSki->riderJoints[JOINT_RIGHT_ANKLE].pos;
    x = hipA->x - ankleA->x;
    y = hipA->y - ankleA->y;
    z = hipA->z - ankleA->z;
    distA = sqrtf(x * x + y * y + z * z);
    x = hipB->x - ankleB->x;
    y = hipB->y - ankleB->y;
    z = hipB->z - ankleB->z;
    distB = sqrtf(x * x + y * y + z * z);
    limit = 0.9f * (DIMS.thighLength + DIMS.shinLength);
    if (distA < limit && distB < limit) {
        return;
    }
    excessA = distA - limit;
    excessB = distB - limit;
    excess = excessA > excessB ? excessA : excessB;
    pelvis = &jetSki->riderJoints[JOINT_PELVIS].pos;
    spine = &jetSki->riderJoints[JOINT_SPINE].pos;
    x = pelvis->x - spine->x;
    y = pelvis->y - spine->y;
    z = pelvis->z - spine->z;
    distA = sqrtf(x * x + y * y + z * z);
    scale = excess / distA;
    x *= scale;
    y *= scale;
    z *= scale;
    // all but the hands and the lower legs
    for (i = 0; i < JOINT_RIGHT_KNEE; i++) {
        if (!(i == JOINT_LEFT_WRIST || i == JOINT_LEFT_FINGERS || i == JOINT_RIGHT_WRIST || i == JOINT_RIGHT_FINGERS ||
              i == JOINT_LEFT_KNEE || i == JOINT_LEFT_ANKLE || i == JOINT_LEFT_TOE)) {
            jetSki->riderJoints[i].pos.x += x;
            jetSki->riderJoints[i].pos.y += y;
            jetSki->riderJoints[i].pos.z += z;
        }
    }
}

// TODO: nonmatching, float registers and scheduling (x/y in f8/f7 for f7/f8, reach f9 for f4, toe r4 for r7, the
// left toe joint's load later); 19 wrong lines. Tried: no reach local, the toe pointer before reach or before the speed
// test, every order of the x/y/z and dx/dy/dz declarations, Vec locals for the target and the difference, the operand orders of
// the target sums, x = pos; x += dir * reach; the permuter (3 minutes, nothing).
void PinLeftFootToPoseAtLowSpeedMaybe(JetSki* jetSki) {
    BoneFrame* bones;
    PoseSlot* slot;
    BoneFrame* prevBones;
    Vec* toe;
    Vec* ankle;
    f32 reach;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 x;
    f32 y;
    f32 z;
    s32 skeleton;

    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    slot = &jetSki->poseSlots[jetSki->poseSlotCur];
    if (jetSki->curSpeed >= KMH_TO_UNITS(30.0f)) {
        return;
    }
    bones = slot->bones;
    reach = DIMS.footLength;
    toe = &jetSki->riderJoints[JOINT_LEFT_TOE].pos;
    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;
    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;
    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;
    dx = toe->x - x;
    dy = toe->y - y;
    dz = toe->z - z;
    if (dx * bones[BONE_JETSKI].up.x + dy * bones[BONE_JETSKI].up.y + dz * bones[BONE_JETSKI].up.z >= 0.0) {
        return;
    }
    toe->x = x;
    toe->y = y;
    toe->z = z;
    ankle = &jetSki->riderJoints[JOINT_LEFT_ANKLE].pos;
    bones = slot->bones;
    VEC3_SET(*ankle, bones[BONE_LEFT_FOOT].pos);
    prevBones = jetSki->poseSlots[jetSki->poseSlotPrev].bones;
    VEC3_SET(prevBones[BONE_LEFT_FOOT].pos, *ankle);
}

// TODO: only idx's register differs (r9 for r6); 3 wrong lines. idx is a compiler temp in the original: the
// permuter matched with `idx = inline_fn(playerId)` returning writeIdx[playerId] (or an identity inline around the
// read), which has no other evidence. Tried: every declaration order, idx and sample in the if block, a slot or row
// pointer, a helper that pushes the sample, the stores in other orders without idx.
void UpdateAvgSpeedRingBuffer(s32 playerId) {
    s32 idx;
    JetSki* jetSki;
    f32 sample;

    jetSki = &JetSkis[playerId];
    if (++AvgSpeedRingBuffer.frameCounters[playerId] == 10) {
        idx = AvgSpeedRingBuffer.writeIdx[playerId];
        sample = jetSki->curSpeed / 5.0f;
        AvgSpeedRingBuffer.frameCounters[playerId] = 0;
        AvgSpeedRingBuffer.writeIdx[playerId] = (idx + 1) % 5;
        jetSki->avgSpeed += sample - AvgSpeedRingBuffer.samples[playerId][idx];
        AvgSpeedRingBuffer.samples[playerId][idx] = sample;
    }
}

void ResetAvgSpeedRingBuffer(void) {
    s32* counter;
    s32* idx;
    f32* sample;
    s32 i;
    s32 j;

    counter = AvgSpeedRingBuffer.frameCounters;
    idx = AvgSpeedRingBuffer.writeIdx;
    sample = AvgSpeedRingBuffer.samples[0];
    for (i = 0; i < 8; i++, counter++, idx++, sample += 5) {
        *counter = 0;
        *idx = 0;
        for (j = 0; j < 5; j++) {
            sample[j] = 0.0f;
        }
    }
}

void BlendThreeKeyPosesToBoneMaybe(JetSki* jetSki, BoneFrame* out, AnimFrame* frame, AnimFrame* frameA, AnimFrame* frameB, f32 tA, f32 tB) {
    BoneFrame prev;
    BoneFrame boneA;
    BoneFrame boneB;

    JetSkiLocalToWorldForAnimation(jetSki, frame, out);
    if (tA != 0.0f) {
        memcpy(&prev, out, sizeof(BoneFrame));
        JetSkiLocalToWorldForAnimation(jetSki, frameA, &boneA);
        LerpBoneFrame(out, &prev, &boneA, tA);
    }
    if (tB != 0.0f) {
        memcpy(&prev, out, sizeof(BoneFrame));
        JetSkiLocalToWorldForAnimation(jetSki, frameB, &boneB);
        LerpBoneFrame(out, &prev, &boneB, tB);
    }
}

void BlendThreeKeyPosesToBoneYawOnly(JetSki* jetSki, BoneFrame* out, AnimFrame* frame, AnimFrame* frameA, AnimFrame* frameB, f32 tA, f32 tB) {
    BoneFrame prev;
    BoneFrame boneA;
    BoneFrame boneB;

    AnimFrameLocalToWorldYawOnly(jetSki, frame, out);
    if (tA != 0.0f) {
        memcpy(&prev, out, sizeof(BoneFrame));
        AnimFrameLocalToWorldYawOnly(jetSki, frameA, &boneA);
        LerpBoneFrame(out, &prev, &boneA, tA);
    }
    if (tB != 0.0f) {
        memcpy(&prev, out, sizeof(BoneFrame));
        AnimFrameLocalToWorldYawOnly(jetSki, frameB, &boneB);
        LerpBoneFrame(out, &prev, &boneB, tB);
    }
}

void StartFallMaybe(JetSki* jetSki) {
    RiderDims* dims;
    f32 x;
    f32 y;
    f32 z;
    f32 dist;
    f32 reach;
    f32 terrainDist;
    s32 skeleton;

    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    x = jetSki->hullPoints[1].pos.x - 0.5 * (jetSki->hullPoints[2].pos.x + jetSki->hullPoints[0].pos.x);
    y = jetSki->hullPoints[1].pos.y - 0.5 * (jetSki->hullPoints[2].pos.y + jetSki->hullPoints[0].pos.y);
    z = jetSki->hullPoints[1].pos.z - 0.5 * (jetSki->hullPoints[2].pos.z + jetSki->hullPoints[0].pos.z);
    dist = sqrtf(x * x + y * y + z * z);
    dims = &DIMS;
    reach = dims->shinLength + (dims->pelvisToHipLine + dims->thighLength);
    terrainDist = ProbeTerrainTriangle(&jetSki->hullPoints[1]);
    if (terrainDist < 0.0f || terrainDist > (reach + dist) - 10.0f) {
        jetSki->fallOntoGroundMaybe = 0;
        return;
    }
    jetSki->fallOntoGroundMaybe = 1;
}
