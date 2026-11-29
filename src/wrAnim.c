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

#define DIMS lbl_805A4640.dims[skeleton]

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
    VEC3_ADD_SCALED(joints[0].targetPos, slot->bones[10].pos, slot->bones[10].dir, DIMS.unk0);
    VEC3_SET(joints[1].targetPos, slot->bones[10].pos);
    VEC3_SET(joints[2].targetPos, slot->bones[9].pos);
    VEC3_SET(joints[3].targetPos, slot->bones[8].pos);
    VEC3_SET(joints[4].targetPos, slot->bones[6].pos);
    VEC3_SET(joints[5].targetPos, slot->bones[13].pos);
    VEC3_SET(joints[6].targetPos, slot->bones[12].pos);
    VEC3_SET(joints[7].targetPos, slot->bones[11].pos);
    VEC3_ADD_SCALED(joints[8].targetPos, slot->bones[11].pos, slot->bones[11].dir, DIMS.unk28);
    VEC3_SET(joints[9].targetPos, slot->bones[2].pos);
    VEC3_SET(joints[10].targetPos, slot->bones[1].pos);
    VEC3_SET(joints[11].targetPos, slot->bones[0].pos);
    VEC3_ADD_SCALED(joints[12].targetPos, slot->bones[0].pos, slot->bones[0].dir, DIMS.unk34);
    VEC3_SET(joints[13].targetPos, slot->bones[16].pos);
    VEC3_SET(joints[14].targetPos, slot->bones[15].pos);
    VEC3_SET(joints[15].targetPos, slot->bones[14].pos);
    VEC3_ADD_SCALED(joints[16].targetPos, slot->bones[14].pos, slot->bones[14].dir, DIMS.unk28);
    VEC3_SET(joints[17].targetPos, slot->bones[5].pos);
    VEC3_SET(joints[18].targetPos, slot->bones[4].pos);
    VEC3_SET(joints[19].targetPos, slot->bones[3].pos);
    VEC3_ADD_SCALED(joints[20].targetPos, slot->bones[3].pos, slot->bones[3].dir, DIMS.unk34);
    VEC3_SET(joints[21].targetPos, slot->bones[19].pos);
    VEC3_ADD_SCALED(joints[26].targetPos, slot->bones[19].pos, slot->bones[19].dir, 10.0f);
    VEC3_SET(joints[22].targetPos, slot->bones[18].pos);
    VEC3_SET(joints[23].targetPos, slot->bones[17].pos);
    if (JetSkis[playerId].dolphinMode == 1) {
        if (JetSkis[playerId].anim == ANIM_REGULAR || JetSkis[playerId].anim == ANIM_HOLD_ON) {
            return;
        }
    }
    joints[24].targetPos.x = slot->bones[17].pos.x + (slot->bones[18].dir.x * DIMS.unk3C) + (slot->bones[17].dir.x * DIMS.unk40);
    joints[24].targetPos.y = slot->bones[17].pos.y + (slot->bones[18].dir.y * DIMS.unk3C) + (slot->bones[17].dir.y * DIMS.unk40);
    joints[24].targetPos.z = slot->bones[17].pos.z + (slot->bones[18].dir.z * DIMS.unk3C) + (slot->bones[17].dir.z * DIMS.unk40);
    joints[25].targetPos.x = (slot->bones[17].pos.x + (slot->bones[18].dir.x * DIMS.unk3C)) - (slot->bones[17].dir.x * DIMS.unk40);
    joints[25].targetPos.y = (slot->bones[17].pos.y + (slot->bones[18].dir.y * DIMS.unk3C)) - (slot->bones[17].dir.y * DIMS.unk40);
    joints[25].targetPos.z = (slot->bones[17].pos.z + (slot->bones[18].dir.z * DIMS.unk3C)) - (slot->bones[17].dir.z * DIMS.unk40);
}

void InitRiderJointsFromPoseMaybe(s32 playerId, PoseSlot* slot, RiderJoint* joints) {
    s32 skeleton;

    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;
    VEC3_ADD_SCALED(joints[0].pos, slot->bones[10].pos, slot->bones[10].dir, DIMS.unk0);
    VEC3_SET(joints[1].pos, slot->bones[10].pos);
    VEC3_SET(joints[2].pos, slot->bones[9].pos);
    VEC3_SET(joints[3].pos, slot->bones[8].pos);
    VEC3_SET(joints[4].pos, slot->bones[6].pos);
    VEC3_SET(joints[5].pos, slot->bones[13].pos);
    VEC3_SET(joints[6].pos, slot->bones[12].pos);
    VEC3_SET(joints[7].pos, slot->bones[11].pos);
    VEC3_ADD_SCALED(joints[8].pos, slot->bones[11].pos, slot->bones[11].dir, DIMS.unk28);
    VEC3_SET(joints[9].pos, slot->bones[2].pos);
    VEC3_SET(joints[10].pos, slot->bones[1].pos);
    VEC3_SET(joints[11].pos, slot->bones[0].pos);
    VEC3_ADD_SCALED(joints[12].pos, slot->bones[0].pos, slot->bones[0].dir, DIMS.unk34);
    VEC3_SET(joints[13].pos, slot->bones[16].pos);
    VEC3_SET(joints[14].pos, slot->bones[15].pos);
    VEC3_SET(joints[15].pos, slot->bones[14].pos);
    VEC3_ADD_SCALED(joints[16].pos, slot->bones[14].pos, slot->bones[14].dir, DIMS.unk28);
    VEC3_SET(joints[17].pos, slot->bones[5].pos);
    VEC3_SET(joints[18].pos, slot->bones[4].pos);
    VEC3_SET(joints[19].pos, slot->bones[3].pos);
    VEC3_ADD_SCALED(joints[20].targetPos, slot->bones[3].pos, slot->bones[3].dir, DIMS.unk34);
    VEC3_SET(joints[21].pos, slot->bones[19].pos);
    VEC3_ADD_SCALED(joints[26].pos, slot->bones[19].pos, slot->bones[19].dir, 10.0f);
    VEC3_SET(joints[22].pos, slot->bones[18].pos);
    VEC3_SET(joints[23].pos, slot->bones[17].pos);
    joints[24].pos.x = slot->bones[17].pos.x + (slot->bones[18].dir.x * DIMS.unk3C) + (slot->bones[17].dir.x * DIMS.unk40);
    joints[24].pos.y = slot->bones[17].pos.y + (slot->bones[18].dir.y * DIMS.unk3C) + (slot->bones[17].dir.y * DIMS.unk40);
    joints[24].pos.z = slot->bones[17].pos.z + (slot->bones[18].dir.z * DIMS.unk3C) + (slot->bones[17].dir.z * DIMS.unk40);
    joints[25].pos.x = (slot->bones[17].pos.x + (slot->bones[18].dir.x * DIMS.unk3C)) - (slot->bones[17].dir.x * DIMS.unk40);
    joints[25].pos.y = (slot->bones[17].pos.y + (slot->bones[18].dir.y * DIMS.unk3C)) - (slot->bones[17].dir.y * DIMS.unk40);
    joints[25].pos.z = (slot->bones[17].pos.z + (slot->bones[18].dir.z * DIMS.unk3C)) - (slot->bones[17].dir.z * DIMS.unk40);
}

void WriteRiderJointsToPoseSlot(s32 playerId) {
    JetSki* jetSki;
    PoseSlot* slot;

    jetSki = &JetSkis[playerId];
    slot = &jetSki->poseSlots[jetSki->poseSlotCur];
    VEC3_SET(slot->bones[10].pos, jetSki->riderJoints[1].pos);
    VEC3_SET(slot->bones[9].pos, jetSki->riderJoints[2].pos);
    VEC3_SET(slot->bones[8].pos, jetSki->riderJoints[3].pos);
    VEC3_SET(slot->bones[7].pos, jetSki->riderJoints[4].pos);
    VEC3_SET(slot->bones[6].pos, jetSki->riderJoints[4].pos);
    VEC3_SET(slot->bones[13].pos, jetSki->riderJoints[5].pos);
    VEC3_SET(slot->bones[12].pos, jetSki->riderJoints[6].pos);
    VEC3_SET(slot->bones[11].pos, jetSki->riderJoints[7].pos);
    VEC3_SET(slot->bones[2].pos, jetSki->riderJoints[9].pos);
    VEC3_SET(slot->bones[1].pos, jetSki->riderJoints[10].pos);
    VEC3_SET(slot->bones[0].pos, jetSki->riderJoints[11].pos);
    VEC3_SET(slot->bones[16].pos, jetSki->riderJoints[13].pos);
    VEC3_SET(slot->bones[15].pos, jetSki->riderJoints[14].pos);
    VEC3_SET(slot->bones[14].pos, jetSki->riderJoints[15].pos);
    VEC3_SET(slot->bones[5].pos, jetSki->riderJoints[17].pos);
    VEC3_SET(slot->bones[4].pos, jetSki->riderJoints[18].pos);
    VEC3_SET(slot->bones[3].pos, jetSki->riderJoints[19].pos);
    VEC3_SET(slot->bones[19].pos, jetSki->riderJoints[21].pos);
    VEC3_SET(slot->bones[18].pos, jetSki->riderJoints[22].pos);
    VEC3_SET(slot->bones[17].pos, jetSki->riderJoints[23].pos);
    VEC3_SUB(slot->bones[10].dir, jetSki->riderJoints[0].pos, jetSki->riderJoints[1].pos);
    VEC3_SUB(slot->bones[9].dir, jetSki->riderJoints[1].pos, jetSki->riderJoints[2].pos);
    VEC3_SUB(slot->bones[8].dir, jetSki->riderJoints[2].pos, jetSki->riderJoints[3].pos);
    VEC3_SUB(slot->bones[7].dir, jetSki->riderJoints[3].pos, jetSki->riderJoints[4].pos);
    slot->bones[6].dir.x = (0.5 * (jetSki->riderJoints[9].pos.x + jetSki->riderJoints[17].pos.x)) - jetSki->riderJoints[4].pos.x;
    slot->bones[6].dir.y = (0.5 * (jetSki->riderJoints[9].pos.y + jetSki->riderJoints[17].pos.y)) - jetSki->riderJoints[4].pos.y;
    slot->bones[6].dir.z = (0.5 * (jetSki->riderJoints[9].pos.z + jetSki->riderJoints[17].pos.z)) - jetSki->riderJoints[4].pos.z;
    VEC3_SUB(slot->bones[13].dir, jetSki->riderJoints[6].pos, jetSki->riderJoints[5].pos);
    VEC3_SUB(slot->bones[12].dir, jetSki->riderJoints[7].pos, jetSki->riderJoints[6].pos);
    VEC3_SUB(slot->bones[11].dir, jetSki->riderJoints[8].pos, jetSki->riderJoints[7].pos);
    VEC3_SUB(slot->bones[2].dir, jetSki->riderJoints[10].pos, jetSki->riderJoints[9].pos);
    VEC3_SUB(slot->bones[1].dir, jetSki->riderJoints[11].pos, jetSki->riderJoints[10].pos);
    VEC3_SUB(slot->bones[0].dir, jetSki->riderJoints[12].pos, jetSki->riderJoints[11].pos);
    VEC3_SUB(slot->bones[16].dir, jetSki->riderJoints[14].pos, jetSki->riderJoints[13].pos);
    VEC3_SUB(slot->bones[15].dir, jetSki->riderJoints[15].pos, jetSki->riderJoints[14].pos);
    VEC3_SUB(slot->bones[14].dir, jetSki->riderJoints[16].pos, jetSki->riderJoints[15].pos);
    VEC3_SUB(slot->bones[5].dir, jetSki->riderJoints[18].pos, jetSki->riderJoints[17].pos);
    VEC3_SUB(slot->bones[4].dir, jetSki->riderJoints[19].pos, jetSki->riderJoints[18].pos);
    VEC3_SUB(slot->bones[3].dir, jetSki->riderJoints[20].pos, jetSki->riderJoints[19].pos);
    VEC3_SUB(slot->bones[19].dir, jetSki->riderJoints[26].pos, jetSki->riderJoints[21].pos);
    VEC3_SUB(slot->bones[18].dir, jetSki->riderJoints[23].pos, jetSki->riderJoints[22].pos);
    VEC3_SUB(slot->bones[17].dir, jetSki->riderJoints[24].pos, jetSki->riderJoints[25].pos);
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
// registers follow. Copying b8's position into y, z, x first (`y = b8->pos.y;` ...) takes it to 21, but no
// other order of the copies does, so it looks like chance; reordering the six subtractions, Vec locals with
// VEC3_SUB and a Vec copy of b8->pos all made it worse.
void ConstrainPoseSegmentLengthMaybe(JetSki* jetSki) {
    BoneFrame* bones;
    BoneFrame* b7;
    BoneFrame* b8;
    BoneFrame* b9;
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
    b8 = &bones[8];
    b7 = &bones[7];
    b9 = &bones[9];
    ay = bones[13].pos.y - b8->pos.y;
    by = bones[16].pos.y - b8->pos.y;
    bz = bones[16].pos.z - b8->pos.z;
    az = bones[13].pos.z - b8->pos.z;
    ax = bones[13].pos.x - b8->pos.x;
    bx = bones[16].pos.x - b8->pos.x;
    nx = bz * ay - by * az;
    ny = bx * az - bz * ax;
    nz = by * ax - bx * ay;
    lenSq = sqrtf(nx * nx + ny * ny + nz * nz);
    scale = 1.0f / lenSq;
    b8->up.x = scale * nx;
    b8->up.y = scale * ny;
    b8->up.z = scale * nz;

    x = b8->pos.x + 0.25 * (b9->pos.x - b8->pos.x) - b7->pos.x;
    y = b8->pos.y + 0.25 * (b9->pos.y - b8->pos.y) - b7->pos.y;
    z = b8->pos.z + 0.25 * (b9->pos.z - b8->pos.z) - b7->pos.z;
    lenSq = sqrtf(x * x + y * y + z * z);
    scale = DIMS.unk10 / lenSq;
    b8->pos.x = b7->pos.x + scale * x;
    b8->pos.y = b7->pos.y + scale * y;
    b8->pos.z = b7->pos.z + scale * z;
    VEC3_SUB(b8->dir, b9->pos, b8->pos);
    VEC3_SUB(b7->dir, b8->pos, b7->pos);
}

// TODO: nonmatching, 47 wrong lines: the frame is 0x18 too small (0x90 for 0xA8), lenSq/offY get other float
// registers and schedule, and the straight-arm hint builds the slot address with addi/lwzx (the original: add, then
// lwz 0xe08), loads bones[2] before bones[0], and reads bones[4] without the original's lfsu. A BoneFrame* bones
// local gets the address right but schedules the floats worse (59). Tried: inline helpers for the whole arm, the
// hint and the length, a Vec for dx/dy/dz (worse), mid bone pointers, every move of one declaration, block-scope
// dx/dy/dz/t/invT and a named len (no frame change). Lead: `static inline f32 VecMag(f32 x, f32 y, f32 z)` with a
// `len` local gives the frame (30 lines), but its slot lands between AbsF's and sqrtf's (sqrtf's y at 0x4C, the
// original's 0x58): the 12 bytes per arm are made after both arms' AbsF and sqrtf slots.
void SolveArmElbowsMaybe(JetSki* jetSki, Vec* root, Vec* gripA, Vec* gripB) {
    Vec* shoulderA;
    Vec* elbowA;
    Vec* handA;
    Vec* shoulderB;
    Vec* elbowB;
    Vec* handB;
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

    shoulderA = &jetSki->riderJoints[9].pos;
    elbowA = &jetSki->riderJoints[10].pos;
    handA = &jetSki->riderJoints[11].pos;
    shoulderB = &jetSki->riderJoints[17].pos;
    elbowB = &jetSki->riderJoints[18].pos;
    handB = &jetSki->riderJoints[19].pos;
    lenSqA = lbl_805A4640.dims[jetSki->e00_riderOrSkeletonIndexMaybe].unk2C * lbl_805A4640.dims[jetSki->e00_riderOrSkeletonIndexMaybe].unk2C;
    lenSqB = lbl_805A4640.dims[jetSki->e00_riderOrSkeletonIndexMaybe].unk30 * lbl_805A4640.dims[jetSki->e00_riderOrSkeletonIndexMaybe].unk30;
    VEC3_SUB(off, jetSki->riderJoints[4].pos, *root);
    if (jetSki->anim != ANIM_REGULAR || !(jetSki->curSpeed > KMH_TO_UNITS(20.0f))) {
        shoulderA->x = gripA->x + off.x;
        shoulderA->y = gripA->y + off.y;
        shoulderA->z = gripA->z + off.z;
        shoulderB->x = gripB->x + off.x;
        shoulderB->y = gripB->y + off.y;
        shoulderB->z = gripB->z + off.z;

        if (jetSki->anim != ANIM_REGULAR) {
            dx = handA->x - shoulderA->x;
            dy = handA->y - shoulderA->y;
            bone = &jetSki->poseSlots[jetSki->poseSlotCur].bones[2];
            dz = handA->z - shoulderA->z;
            t = AbsF(dx * bone->up.x + dy * bone->up.y + dz * bone->up.z);
            t /= sqrtf(dx * dx + dy * dy + dz * dz);
            invT = 1.0 - t;
            hint.x = t * (elbowA->x - 0.5 * (shoulderA->x + handA->x)) + invT * bone->up.x;
            hint.y = t * (elbowA->y - 0.5 * (shoulderA->y + handA->y)) + invT * bone->up.y;
            hint.z = t * (elbowA->z - 0.5 * (shoulderA->z + handA->z)) + invT * bone->up.z;
        } else {
            slot = &jetSki->poseSlots[jetSki->poseSlotCur];
            hint.x = slot->bones[1].pos.x - 0.5 * (slot->bones[2].pos.x + slot->bones[0].pos.x);
            hint.y = slot->bones[1].pos.y - 0.5 * (slot->bones[2].pos.y + slot->bones[0].pos.y);
            hint.z = slot->bones[1].pos.z - 0.5 * (slot->bones[2].pos.z + slot->bones[0].pos.z);
        }
        SolveTwoBoneIkMaybe(&elbowA->x, &elbowA->y, &elbowA->z, shoulderA->x, shoulderA->y, shoulderA->z, handA->x, handA->y, handA->z, lenSqA, lenSqB, hint.x, hint.y, hint.z);

        if (jetSki->anim != ANIM_REGULAR) {
            dx = handB->x - shoulderB->x;
            dy = handB->y - shoulderB->y;
            bone = &jetSki->poseSlots[jetSki->poseSlotCur].bones[5];
            dz = handB->z - shoulderB->z;
            t = AbsF(dx * bone->up.x + dy * bone->up.y + dz * bone->up.z);
            t /= sqrtf(dx * dx + dy * dy + dz * dz);
            invT = 1.0 - t;
            hint.x = t * (elbowB->x - 0.5 * (shoulderB->x + handB->x)) + invT * bone->up.x;
            hint.y = t * (elbowB->y - 0.5 * (shoulderB->y + handB->y)) + invT * bone->up.y;
            hint.z = t * (elbowB->z - 0.5 * (shoulderB->z + handB->z)) + invT * bone->up.z;
        } else {
            slot = &jetSki->poseSlots[jetSki->poseSlotCur];
            hint.x = slot->bones[4].pos.x - 0.5 * (slot->bones[5].pos.x + slot->bones[3].pos.x);
            hint.y = slot->bones[4].pos.y - 0.5 * (slot->bones[5].pos.y + slot->bones[3].pos.y);
            hint.z = slot->bones[4].pos.z - 0.5 * (slot->bones[5].pos.z + slot->bones[3].pos.z);
        }
        SolveTwoBoneIkMaybe(&elbowB->x, &elbowB->y, &elbowB->z, shoulderB->x, shoulderB->y, shoulderB->z, handB->x, handB->y, handB->z, lenSqA, lenSqB, hint.x, hint.y, hint.z);

        bone = &jetSki->poseSlots[jetSki->poseSlotPrev].bones[1];
        VEC3_SET(bone->pos, *elbowA);
        bone = &jetSki->poseSlots[jetSki->poseSlotPrev].bones[4];
        VEC3_SET(bone->pos, *elbowB);
    }
}

void PullTorsoWhenArmsOverstretchedMaybe(JetSki* jetSki) {
    Vec* chest;
    Vec* waist;
    Vec* shoulderA;
    Vec* handA;
    Vec* shoulderB;
    Vec* handB;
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
    shoulderA = &jetSki->riderJoints[9].pos;
    handA = &jetSki->riderJoints[11].pos;
    shoulderB = &jetSki->riderJoints[17].pos;
    handB = &jetSki->riderJoints[19].pos;
    x = shoulderA->x - handA->x;
    y = shoulderA->y - handA->y;
    z = shoulderA->z - handA->z;
    distA = sqrtf(x * x + y * y + z * z);
    x = shoulderB->x - handB->x;
    y = shoulderB->y - handB->y;
    z = shoulderB->z - handB->z;
    distB = sqrtf(x * x + y * y + z * z);
    limit = 0.9f * (DIMS.unk2C + DIMS.unk30);
    if (distA < limit && distB < limit) {
        return;
    }
    excessA = distA - limit;
    excessB = distB - limit;
    excess = excessA > excessB ? excessA : excessB;
    chest = &jetSki->riderJoints[4].pos;
    waist = &jetSki->riderJoints[3].pos;
    x = chest->x - waist->x;
    y = chest->y - waist->y;
    z = chest->z - waist->z;
    distA = sqrtf(x * x + y * y + z * z);
    scale = excess / distA;
    x *= scale;
    y *= scale;
    z *= scale;
    for (i = 0; i < 18; i++) {
        if (!(i == 7 || i == 8 || i == 15 || i == 16 || i == 10 || i == 11 || i == 12)) {
            jetSki->riderJoints[i].pos.x += x;
            jetSki->riderJoints[i].pos.y += y;
            jetSki->riderJoints[i].pos.z += z;
        }
    }
}

// TODO: nonmatching, float registers and scheduling (x/y in f8/f7 for f7/f8, reach f9 for f4, tip r4 for r7, the
// joint 12 load later); 19 wrong lines. Tried: no reach local, the tip pointer before reach or before the speed
// test, every order of the x/y/z and dx/dy/dz declarations, Vec locals for the target and the difference, the operand orders of
// the target sums, x = pos; x += dir * reach; the permuter (3 minutes, nothing).
void PinHandToPoseAtLowSpeedMaybe(JetSki* jetSki) {
    BoneFrame* bones;
    PoseSlot* slot;
    BoneFrame* prevBones;
    Vec* tip;
    Vec* hand;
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
    reach = DIMS.unk34;
    tip = &jetSki->riderJoints[12].pos;
    x = bones[0].pos.x + bones[0].dir.x * reach;
    y = bones[0].pos.y + bones[0].dir.y * reach;
    z = bones[0].pos.z + bones[0].dir.z * reach;
    dx = tip->x - x;
    dy = tip->y - y;
    dz = tip->z - z;
    if (dx * bones[19].up.x + dy * bones[19].up.y + dz * bones[19].up.z >= 0.0) {
        return;
    }
    tip->x = x;
    tip->y = y;
    tip->z = z;
    hand = &jetSki->riderJoints[11].pos;
    bones = slot->bones;
    VEC3_SET(*hand, bones[0].pos);
    prevBones = jetSki->poseSlots[jetSki->poseSlotPrev].bones;
    VEC3_SET(prevBones[0].pos, *hand);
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
    reach = dims->unk30 + (dims->unk14 + dims->unk2C);
    terrainDist = ProbeTerrainTriangle(&jetSki->hullPoints[1]);
    if (terrainDist < 0.0f || terrainDist > (reach + dist) - 10.0f) {
        jetSki->fallOntoGroundMaybe = 0;
        return;
    }
    jetSki->fallOntoGroundMaybe = 1;
}
