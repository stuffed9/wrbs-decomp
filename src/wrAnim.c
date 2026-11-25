#include <dolphin.h>
#include <placeholder.h>
#include <libc/math.h>
#include <libc/string.h>
#include <wr/jetski.h>
#include <wr/rideranim.h>
#include <wr/wrAnim.h>
#include <wr/wrCollision.h>

// Rider skeleton animation: samples AnimData into PoseSlots, blends them and solves the arms and legs.

typedef struct AvgSpeedRing {
    s32 frameCounters[8]; // 0x0
    s32 writeIdx[8]; // 0x20
    f32 samples[8][5]; // 0x40
} AvgSpeedRing;

extern JetSki JetSkis[];
extern AvgSpeedRing lbl_805A4A00;

extern Mtx sJetSkiViewPosMtx[][20];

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

// TODO: nonmatching, the frame is 8 bytes too big and the float registers of the hint parameters rotate.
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
    f32 perpX;
    f32 perpY;
    f32 perpZ;
    f32 perpLenSq;
    f32 h;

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
            perpZ = dx * sideY - dy * sideX;
            perpX = dy * sideZ - dz * sideY;
            perpY = dz * sideX - dx * sideZ;
            perpLenSq = perpX * perpX + perpY * perpY + perpZ * perpZ;
            if (perpLenSq != 0.0f) {
                h = sqrtf(heightSq / perpLenSq);
                *outX = midX + h * perpX;
                *outY = midY + h * perpY;
                *outZ = midZ + h * perpZ;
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
    joints[0].targetPos.x = slot->bones[10].pos.x + (slot->bones[10].dir.x * lbl_805A4640.dims[skeleton].unk0);
    joints[0].targetPos.y = slot->bones[10].pos.y + (slot->bones[10].dir.y * lbl_805A4640.dims[skeleton].unk0);
    joints[0].targetPos.z = slot->bones[10].pos.z + (slot->bones[10].dir.z * lbl_805A4640.dims[skeleton].unk0);
    joints[1].targetPos.x = slot->bones[10].pos.x;
    joints[1].targetPos.y = slot->bones[10].pos.y;
    joints[1].targetPos.z = slot->bones[10].pos.z;
    joints[2].targetPos.x = slot->bones[9].pos.x;
    joints[2].targetPos.y = slot->bones[9].pos.y;
    joints[2].targetPos.z = slot->bones[9].pos.z;
    joints[3].targetPos.x = slot->bones[8].pos.x;
    joints[3].targetPos.y = slot->bones[8].pos.y;
    joints[3].targetPos.z = slot->bones[8].pos.z;
    joints[4].targetPos.x = slot->bones[6].pos.x;
    joints[4].targetPos.y = slot->bones[6].pos.y;
    joints[4].targetPos.z = slot->bones[6].pos.z;
    joints[5].targetPos.x = slot->bones[13].pos.x;
    joints[5].targetPos.y = slot->bones[13].pos.y;
    joints[5].targetPos.z = slot->bones[13].pos.z;
    joints[6].targetPos.x = slot->bones[12].pos.x;
    joints[6].targetPos.y = slot->bones[12].pos.y;
    joints[6].targetPos.z = slot->bones[12].pos.z;
    joints[7].targetPos.x = slot->bones[11].pos.x;
    joints[7].targetPos.y = slot->bones[11].pos.y;
    joints[7].targetPos.z = slot->bones[11].pos.z;
    joints[8].targetPos.x = slot->bones[11].pos.x + (slot->bones[11].dir.x * lbl_805A4640.dims[skeleton].unk28);
    joints[8].targetPos.y = slot->bones[11].pos.y + (slot->bones[11].dir.y * lbl_805A4640.dims[skeleton].unk28);
    joints[8].targetPos.z = slot->bones[11].pos.z + (slot->bones[11].dir.z * lbl_805A4640.dims[skeleton].unk28);
    joints[9].targetPos.x = slot->bones[2].pos.x;
    joints[9].targetPos.y = slot->bones[2].pos.y;
    joints[9].targetPos.z = slot->bones[2].pos.z;
    joints[10].targetPos.x = slot->bones[1].pos.x;
    joints[10].targetPos.y = slot->bones[1].pos.y;
    joints[10].targetPos.z = slot->bones[1].pos.z;
    joints[11].targetPos.x = slot->bones[0].pos.x;
    joints[11].targetPos.y = slot->bones[0].pos.y;
    joints[11].targetPos.z = slot->bones[0].pos.z;
    joints[12].targetPos.x = slot->bones[0].pos.x + (slot->bones[0].dir.x * lbl_805A4640.dims[skeleton].unk34);
    joints[12].targetPos.y = slot->bones[0].pos.y + (slot->bones[0].dir.y * lbl_805A4640.dims[skeleton].unk34);
    joints[12].targetPos.z = slot->bones[0].pos.z + (slot->bones[0].dir.z * lbl_805A4640.dims[skeleton].unk34);
    joints[13].targetPos.x = slot->bones[16].pos.x;
    joints[13].targetPos.y = slot->bones[16].pos.y;
    joints[13].targetPos.z = slot->bones[16].pos.z;
    joints[14].targetPos.x = slot->bones[15].pos.x;
    joints[14].targetPos.y = slot->bones[15].pos.y;
    joints[14].targetPos.z = slot->bones[15].pos.z;
    joints[15].targetPos.x = slot->bones[14].pos.x;
    joints[15].targetPos.y = slot->bones[14].pos.y;
    joints[15].targetPos.z = slot->bones[14].pos.z;
    joints[16].targetPos.x = slot->bones[14].pos.x + (slot->bones[14].dir.x * lbl_805A4640.dims[skeleton].unk28);
    joints[16].targetPos.y = slot->bones[14].pos.y + (slot->bones[14].dir.y * lbl_805A4640.dims[skeleton].unk28);
    joints[16].targetPos.z = slot->bones[14].pos.z + (slot->bones[14].dir.z * lbl_805A4640.dims[skeleton].unk28);
    joints[17].targetPos.x = slot->bones[5].pos.x;
    joints[17].targetPos.y = slot->bones[5].pos.y;
    joints[17].targetPos.z = slot->bones[5].pos.z;
    joints[18].targetPos.x = slot->bones[4].pos.x;
    joints[18].targetPos.y = slot->bones[4].pos.y;
    joints[18].targetPos.z = slot->bones[4].pos.z;
    joints[19].targetPos.x = slot->bones[3].pos.x;
    joints[19].targetPos.y = slot->bones[3].pos.y;
    joints[19].targetPos.z = slot->bones[3].pos.z;
    joints[20].targetPos.x = slot->bones[3].pos.x + (slot->bones[3].dir.x * lbl_805A4640.dims[skeleton].unk34);
    joints[20].targetPos.y = slot->bones[3].pos.y + (slot->bones[3].dir.y * lbl_805A4640.dims[skeleton].unk34);
    joints[20].targetPos.z = slot->bones[3].pos.z + (slot->bones[3].dir.z * lbl_805A4640.dims[skeleton].unk34);
    joints[21].targetPos.x = slot->bones[19].pos.x;
    joints[21].targetPos.y = slot->bones[19].pos.y;
    joints[21].targetPos.z = slot->bones[19].pos.z;
    joints[26].targetPos.x = slot->bones[19].pos.x + (10.0f * slot->bones[19].dir.x);
    joints[26].targetPos.y = slot->bones[19].pos.y + (10.0f * slot->bones[19].dir.y);
    joints[26].targetPos.z = slot->bones[19].pos.z + (10.0f * slot->bones[19].dir.z);
    joints[22].targetPos.x = slot->bones[18].pos.x;
    joints[22].targetPos.y = slot->bones[18].pos.y;
    joints[22].targetPos.z = slot->bones[18].pos.z;
    joints[23].targetPos.x = slot->bones[17].pos.x;
    joints[23].targetPos.y = slot->bones[17].pos.y;
    joints[23].targetPos.z = slot->bones[17].pos.z;
    if (JetSkis[playerId].dolphinMode == 1) {
        if (JetSkis[playerId].anim == ANIM_REGULAR || JetSkis[playerId].anim == ANIM_HOLD_ON) {
            return;
        }
    }
    joints[24].targetPos.x = slot->bones[17].pos.x + (slot->bones[18].dir.x * lbl_805A4640.dims[skeleton].unk3C) + (slot->bones[17].dir.x * lbl_805A4640.dims[skeleton].unk40);
    joints[24].targetPos.y = slot->bones[17].pos.y + (slot->bones[18].dir.y * lbl_805A4640.dims[skeleton].unk3C) + (slot->bones[17].dir.y * lbl_805A4640.dims[skeleton].unk40);
    joints[24].targetPos.z = slot->bones[17].pos.z + (slot->bones[18].dir.z * lbl_805A4640.dims[skeleton].unk3C) + (slot->bones[17].dir.z * lbl_805A4640.dims[skeleton].unk40);
    joints[25].targetPos.x = (slot->bones[17].pos.x + (slot->bones[18].dir.x * lbl_805A4640.dims[skeleton].unk3C)) - (slot->bones[17].dir.x * lbl_805A4640.dims[skeleton].unk40);
    joints[25].targetPos.y = (slot->bones[17].pos.y + (slot->bones[18].dir.y * lbl_805A4640.dims[skeleton].unk3C)) - (slot->bones[17].dir.y * lbl_805A4640.dims[skeleton].unk40);
    joints[25].targetPos.z = (slot->bones[17].pos.z + (slot->bones[18].dir.z * lbl_805A4640.dims[skeleton].unk3C)) - (slot->bones[17].dir.z * lbl_805A4640.dims[skeleton].unk40);
}

void InitRiderJointsFromPoseMaybe(s32 playerId, PoseSlot* slot, RiderJoint* joints) {
    s32 skeleton;

    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;
    joints[0].pos.x = slot->bones[10].pos.x + (slot->bones[10].dir.x * lbl_805A4640.dims[skeleton].unk0);
    joints[0].pos.y = slot->bones[10].pos.y + (slot->bones[10].dir.y * lbl_805A4640.dims[skeleton].unk0);
    joints[0].pos.z = slot->bones[10].pos.z + (slot->bones[10].dir.z * lbl_805A4640.dims[skeleton].unk0);
    joints[1].pos.x = slot->bones[10].pos.x;
    joints[1].pos.y = slot->bones[10].pos.y;
    joints[1].pos.z = slot->bones[10].pos.z;
    joints[2].pos.x = slot->bones[9].pos.x;
    joints[2].pos.y = slot->bones[9].pos.y;
    joints[2].pos.z = slot->bones[9].pos.z;
    joints[3].pos.x = slot->bones[8].pos.x;
    joints[3].pos.y = slot->bones[8].pos.y;
    joints[3].pos.z = slot->bones[8].pos.z;
    joints[4].pos.x = slot->bones[6].pos.x;
    joints[4].pos.y = slot->bones[6].pos.y;
    joints[4].pos.z = slot->bones[6].pos.z;
    joints[5].pos.x = slot->bones[13].pos.x;
    joints[5].pos.y = slot->bones[13].pos.y;
    joints[5].pos.z = slot->bones[13].pos.z;
    joints[6].pos.x = slot->bones[12].pos.x;
    joints[6].pos.y = slot->bones[12].pos.y;
    joints[6].pos.z = slot->bones[12].pos.z;
    joints[7].pos.x = slot->bones[11].pos.x;
    joints[7].pos.y = slot->bones[11].pos.y;
    joints[7].pos.z = slot->bones[11].pos.z;
    joints[8].pos.x = slot->bones[11].pos.x + (slot->bones[11].dir.x * lbl_805A4640.dims[skeleton].unk28);
    joints[8].pos.y = slot->bones[11].pos.y + (slot->bones[11].dir.y * lbl_805A4640.dims[skeleton].unk28);
    joints[8].pos.z = slot->bones[11].pos.z + (slot->bones[11].dir.z * lbl_805A4640.dims[skeleton].unk28);
    joints[9].pos.x = slot->bones[2].pos.x;
    joints[9].pos.y = slot->bones[2].pos.y;
    joints[9].pos.z = slot->bones[2].pos.z;
    joints[10].pos.x = slot->bones[1].pos.x;
    joints[10].pos.y = slot->bones[1].pos.y;
    joints[10].pos.z = slot->bones[1].pos.z;
    joints[11].pos.x = slot->bones[0].pos.x;
    joints[11].pos.y = slot->bones[0].pos.y;
    joints[11].pos.z = slot->bones[0].pos.z;
    joints[12].pos.x = slot->bones[0].pos.x + (slot->bones[0].dir.x * lbl_805A4640.dims[skeleton].unk34);
    joints[12].pos.y = slot->bones[0].pos.y + (slot->bones[0].dir.y * lbl_805A4640.dims[skeleton].unk34);
    joints[12].pos.z = slot->bones[0].pos.z + (slot->bones[0].dir.z * lbl_805A4640.dims[skeleton].unk34);
    joints[13].pos.x = slot->bones[16].pos.x;
    joints[13].pos.y = slot->bones[16].pos.y;
    joints[13].pos.z = slot->bones[16].pos.z;
    joints[14].pos.x = slot->bones[15].pos.x;
    joints[14].pos.y = slot->bones[15].pos.y;
    joints[14].pos.z = slot->bones[15].pos.z;
    joints[15].pos.x = slot->bones[14].pos.x;
    joints[15].pos.y = slot->bones[14].pos.y;
    joints[15].pos.z = slot->bones[14].pos.z;
    joints[16].pos.x = slot->bones[14].pos.x + (slot->bones[14].dir.x * lbl_805A4640.dims[skeleton].unk28);
    joints[16].pos.y = slot->bones[14].pos.y + (slot->bones[14].dir.y * lbl_805A4640.dims[skeleton].unk28);
    joints[16].pos.z = slot->bones[14].pos.z + (slot->bones[14].dir.z * lbl_805A4640.dims[skeleton].unk28);
    joints[17].pos.x = slot->bones[5].pos.x;
    joints[17].pos.y = slot->bones[5].pos.y;
    joints[17].pos.z = slot->bones[5].pos.z;
    joints[18].pos.x = slot->bones[4].pos.x;
    joints[18].pos.y = slot->bones[4].pos.y;
    joints[18].pos.z = slot->bones[4].pos.z;
    joints[19].pos.x = slot->bones[3].pos.x;
    joints[19].pos.y = slot->bones[3].pos.y;
    joints[19].pos.z = slot->bones[3].pos.z;
    joints[20].targetPos.x = slot->bones[3].pos.x + (slot->bones[3].dir.x * lbl_805A4640.dims[skeleton].unk34);
    joints[20].targetPos.y = slot->bones[3].pos.y + (slot->bones[3].dir.y * lbl_805A4640.dims[skeleton].unk34);
    joints[20].targetPos.z = slot->bones[3].pos.z + (slot->bones[3].dir.z * lbl_805A4640.dims[skeleton].unk34);
    joints[21].pos.x = slot->bones[19].pos.x;
    joints[21].pos.y = slot->bones[19].pos.y;
    joints[21].pos.z = slot->bones[19].pos.z;
    joints[26].pos.x = slot->bones[19].pos.x + (10.0f * slot->bones[19].dir.x);
    joints[26].pos.y = slot->bones[19].pos.y + (10.0f * slot->bones[19].dir.y);
    joints[26].pos.z = slot->bones[19].pos.z + (10.0f * slot->bones[19].dir.z);
    joints[22].pos.x = slot->bones[18].pos.x;
    joints[22].pos.y = slot->bones[18].pos.y;
    joints[22].pos.z = slot->bones[18].pos.z;
    joints[23].pos.x = slot->bones[17].pos.x;
    joints[23].pos.y = slot->bones[17].pos.y;
    joints[23].pos.z = slot->bones[17].pos.z;
    joints[24].pos.x = slot->bones[17].pos.x + (slot->bones[18].dir.x * lbl_805A4640.dims[skeleton].unk3C) + (slot->bones[17].dir.x * lbl_805A4640.dims[skeleton].unk40);
    joints[24].pos.y = slot->bones[17].pos.y + (slot->bones[18].dir.y * lbl_805A4640.dims[skeleton].unk3C) + (slot->bones[17].dir.y * lbl_805A4640.dims[skeleton].unk40);
    joints[24].pos.z = slot->bones[17].pos.z + (slot->bones[18].dir.z * lbl_805A4640.dims[skeleton].unk3C) + (slot->bones[17].dir.z * lbl_805A4640.dims[skeleton].unk40);
    joints[25].pos.x = (slot->bones[17].pos.x + (slot->bones[18].dir.x * lbl_805A4640.dims[skeleton].unk3C)) - (slot->bones[17].dir.x * lbl_805A4640.dims[skeleton].unk40);
    joints[25].pos.y = (slot->bones[17].pos.y + (slot->bones[18].dir.y * lbl_805A4640.dims[skeleton].unk3C)) - (slot->bones[17].dir.y * lbl_805A4640.dims[skeleton].unk40);
    joints[25].pos.z = (slot->bones[17].pos.z + (slot->bones[18].dir.z * lbl_805A4640.dims[skeleton].unk3C)) - (slot->bones[17].dir.z * lbl_805A4640.dims[skeleton].unk40);
}

void WriteRiderJointsToPoseSlot(s32 playerId) {
    JetSki* jetSki;
    PoseSlot* slot;

    jetSki = &JetSkis[playerId];
    slot = &jetSki->poseSlots[jetSki->poseSlotCur];
    slot->bones[10].pos.x = jetSki->riderJoints[1].pos.x;
    slot->bones[10].pos.y = jetSki->riderJoints[1].pos.y;
    slot->bones[10].pos.z = jetSki->riderJoints[1].pos.z;
    slot->bones[9].pos.x = jetSki->riderJoints[2].pos.x;
    slot->bones[9].pos.y = jetSki->riderJoints[2].pos.y;
    slot->bones[9].pos.z = jetSki->riderJoints[2].pos.z;
    slot->bones[8].pos.x = jetSki->riderJoints[3].pos.x;
    slot->bones[8].pos.y = jetSki->riderJoints[3].pos.y;
    slot->bones[8].pos.z = jetSki->riderJoints[3].pos.z;
    slot->bones[7].pos.x = jetSki->riderJoints[4].pos.x;
    slot->bones[7].pos.y = jetSki->riderJoints[4].pos.y;
    slot->bones[7].pos.z = jetSki->riderJoints[4].pos.z;
    slot->bones[6].pos.x = jetSki->riderJoints[4].pos.x;
    slot->bones[6].pos.y = jetSki->riderJoints[4].pos.y;
    slot->bones[6].pos.z = jetSki->riderJoints[4].pos.z;
    slot->bones[13].pos.x = jetSki->riderJoints[5].pos.x;
    slot->bones[13].pos.y = jetSki->riderJoints[5].pos.y;
    slot->bones[13].pos.z = jetSki->riderJoints[5].pos.z;
    slot->bones[12].pos.x = jetSki->riderJoints[6].pos.x;
    slot->bones[12].pos.y = jetSki->riderJoints[6].pos.y;
    slot->bones[12].pos.z = jetSki->riderJoints[6].pos.z;
    slot->bones[11].pos.x = jetSki->riderJoints[7].pos.x;
    slot->bones[11].pos.y = jetSki->riderJoints[7].pos.y;
    slot->bones[11].pos.z = jetSki->riderJoints[7].pos.z;
    slot->bones[2].pos.x = jetSki->riderJoints[9].pos.x;
    slot->bones[2].pos.y = jetSki->riderJoints[9].pos.y;
    slot->bones[2].pos.z = jetSki->riderJoints[9].pos.z;
    slot->bones[1].pos.x = jetSki->riderJoints[10].pos.x;
    slot->bones[1].pos.y = jetSki->riderJoints[10].pos.y;
    slot->bones[1].pos.z = jetSki->riderJoints[10].pos.z;
    slot->bones[0].pos.x = jetSki->riderJoints[11].pos.x;
    slot->bones[0].pos.y = jetSki->riderJoints[11].pos.y;
    slot->bones[0].pos.z = jetSki->riderJoints[11].pos.z;
    slot->bones[16].pos.x = jetSki->riderJoints[13].pos.x;
    slot->bones[16].pos.y = jetSki->riderJoints[13].pos.y;
    slot->bones[16].pos.z = jetSki->riderJoints[13].pos.z;
    slot->bones[15].pos.x = jetSki->riderJoints[14].pos.x;
    slot->bones[15].pos.y = jetSki->riderJoints[14].pos.y;
    slot->bones[15].pos.z = jetSki->riderJoints[14].pos.z;
    slot->bones[14].pos.x = jetSki->riderJoints[15].pos.x;
    slot->bones[14].pos.y = jetSki->riderJoints[15].pos.y;
    slot->bones[14].pos.z = jetSki->riderJoints[15].pos.z;
    slot->bones[5].pos.x = jetSki->riderJoints[17].pos.x;
    slot->bones[5].pos.y = jetSki->riderJoints[17].pos.y;
    slot->bones[5].pos.z = jetSki->riderJoints[17].pos.z;
    slot->bones[4].pos.x = jetSki->riderJoints[18].pos.x;
    slot->bones[4].pos.y = jetSki->riderJoints[18].pos.y;
    slot->bones[4].pos.z = jetSki->riderJoints[18].pos.z;
    slot->bones[3].pos.x = jetSki->riderJoints[19].pos.x;
    slot->bones[3].pos.y = jetSki->riderJoints[19].pos.y;
    slot->bones[3].pos.z = jetSki->riderJoints[19].pos.z;
    slot->bones[19].pos.x = jetSki->riderJoints[21].pos.x;
    slot->bones[19].pos.y = jetSki->riderJoints[21].pos.y;
    slot->bones[19].pos.z = jetSki->riderJoints[21].pos.z;
    slot->bones[18].pos.x = jetSki->riderJoints[22].pos.x;
    slot->bones[18].pos.y = jetSki->riderJoints[22].pos.y;
    slot->bones[18].pos.z = jetSki->riderJoints[22].pos.z;
    slot->bones[17].pos.x = jetSki->riderJoints[23].pos.x;
    slot->bones[17].pos.y = jetSki->riderJoints[23].pos.y;
    slot->bones[17].pos.z = jetSki->riderJoints[23].pos.z;
    slot->bones[10].dir.x = jetSki->riderJoints[0].pos.x - jetSki->riderJoints[1].pos.x;
    slot->bones[10].dir.y = jetSki->riderJoints[0].pos.y - jetSki->riderJoints[1].pos.y;
    slot->bones[10].dir.z = jetSki->riderJoints[0].pos.z - jetSki->riderJoints[1].pos.z;
    slot->bones[9].dir.x = jetSki->riderJoints[1].pos.x - jetSki->riderJoints[2].pos.x;
    slot->bones[9].dir.y = jetSki->riderJoints[1].pos.y - jetSki->riderJoints[2].pos.y;
    slot->bones[9].dir.z = jetSki->riderJoints[1].pos.z - jetSki->riderJoints[2].pos.z;
    slot->bones[8].dir.x = jetSki->riderJoints[2].pos.x - jetSki->riderJoints[3].pos.x;
    slot->bones[8].dir.y = jetSki->riderJoints[2].pos.y - jetSki->riderJoints[3].pos.y;
    slot->bones[8].dir.z = jetSki->riderJoints[2].pos.z - jetSki->riderJoints[3].pos.z;
    slot->bones[7].dir.x = jetSki->riderJoints[3].pos.x - jetSki->riderJoints[4].pos.x;
    slot->bones[7].dir.y = jetSki->riderJoints[3].pos.y - jetSki->riderJoints[4].pos.y;
    slot->bones[7].dir.z = jetSki->riderJoints[3].pos.z - jetSki->riderJoints[4].pos.z;
    slot->bones[6].dir.x = (0.5 * (jetSki->riderJoints[9].pos.x + jetSki->riderJoints[17].pos.x)) - jetSki->riderJoints[4].pos.x;
    slot->bones[6].dir.y = (0.5 * (jetSki->riderJoints[9].pos.y + jetSki->riderJoints[17].pos.y)) - jetSki->riderJoints[4].pos.y;
    slot->bones[6].dir.z = (0.5 * (jetSki->riderJoints[9].pos.z + jetSki->riderJoints[17].pos.z)) - jetSki->riderJoints[4].pos.z;
    slot->bones[13].dir.x = jetSki->riderJoints[6].pos.x - jetSki->riderJoints[5].pos.x;
    slot->bones[13].dir.y = jetSki->riderJoints[6].pos.y - jetSki->riderJoints[5].pos.y;
    slot->bones[13].dir.z = jetSki->riderJoints[6].pos.z - jetSki->riderJoints[5].pos.z;
    slot->bones[12].dir.x = jetSki->riderJoints[7].pos.x - jetSki->riderJoints[6].pos.x;
    slot->bones[12].dir.y = jetSki->riderJoints[7].pos.y - jetSki->riderJoints[6].pos.y;
    slot->bones[12].dir.z = jetSki->riderJoints[7].pos.z - jetSki->riderJoints[6].pos.z;
    slot->bones[11].dir.x = jetSki->riderJoints[8].pos.x - jetSki->riderJoints[7].pos.x;
    slot->bones[11].dir.y = jetSki->riderJoints[8].pos.y - jetSki->riderJoints[7].pos.y;
    slot->bones[11].dir.z = jetSki->riderJoints[8].pos.z - jetSki->riderJoints[7].pos.z;
    slot->bones[2].dir.x = jetSki->riderJoints[10].pos.x - jetSki->riderJoints[9].pos.x;
    slot->bones[2].dir.y = jetSki->riderJoints[10].pos.y - jetSki->riderJoints[9].pos.y;
    slot->bones[2].dir.z = jetSki->riderJoints[10].pos.z - jetSki->riderJoints[9].pos.z;
    slot->bones[1].dir.x = jetSki->riderJoints[11].pos.x - jetSki->riderJoints[10].pos.x;
    slot->bones[1].dir.y = jetSki->riderJoints[11].pos.y - jetSki->riderJoints[10].pos.y;
    slot->bones[1].dir.z = jetSki->riderJoints[11].pos.z - jetSki->riderJoints[10].pos.z;
    slot->bones[0].dir.x = jetSki->riderJoints[12].pos.x - jetSki->riderJoints[11].pos.x;
    slot->bones[0].dir.y = jetSki->riderJoints[12].pos.y - jetSki->riderJoints[11].pos.y;
    slot->bones[0].dir.z = jetSki->riderJoints[12].pos.z - jetSki->riderJoints[11].pos.z;
    slot->bones[16].dir.x = jetSki->riderJoints[14].pos.x - jetSki->riderJoints[13].pos.x;
    slot->bones[16].dir.y = jetSki->riderJoints[14].pos.y - jetSki->riderJoints[13].pos.y;
    slot->bones[16].dir.z = jetSki->riderJoints[14].pos.z - jetSki->riderJoints[13].pos.z;
    slot->bones[15].dir.x = jetSki->riderJoints[15].pos.x - jetSki->riderJoints[14].pos.x;
    slot->bones[15].dir.y = jetSki->riderJoints[15].pos.y - jetSki->riderJoints[14].pos.y;
    slot->bones[15].dir.z = jetSki->riderJoints[15].pos.z - jetSki->riderJoints[14].pos.z;
    slot->bones[14].dir.x = jetSki->riderJoints[16].pos.x - jetSki->riderJoints[15].pos.x;
    slot->bones[14].dir.y = jetSki->riderJoints[16].pos.y - jetSki->riderJoints[15].pos.y;
    slot->bones[14].dir.z = jetSki->riderJoints[16].pos.z - jetSki->riderJoints[15].pos.z;
    slot->bones[5].dir.x = jetSki->riderJoints[18].pos.x - jetSki->riderJoints[17].pos.x;
    slot->bones[5].dir.y = jetSki->riderJoints[18].pos.y - jetSki->riderJoints[17].pos.y;
    slot->bones[5].dir.z = jetSki->riderJoints[18].pos.z - jetSki->riderJoints[17].pos.z;
    slot->bones[4].dir.x = jetSki->riderJoints[19].pos.x - jetSki->riderJoints[18].pos.x;
    slot->bones[4].dir.y = jetSki->riderJoints[19].pos.y - jetSki->riderJoints[18].pos.y;
    slot->bones[4].dir.z = jetSki->riderJoints[19].pos.z - jetSki->riderJoints[18].pos.z;
    slot->bones[3].dir.x = jetSki->riderJoints[20].pos.x - jetSki->riderJoints[19].pos.x;
    slot->bones[3].dir.y = jetSki->riderJoints[20].pos.y - jetSki->riderJoints[19].pos.y;
    slot->bones[3].dir.z = jetSki->riderJoints[20].pos.z - jetSki->riderJoints[19].pos.z;
    slot->bones[19].dir.x = jetSki->riderJoints[26].pos.x - jetSki->riderJoints[21].pos.x;
    slot->bones[19].dir.y = jetSki->riderJoints[26].pos.y - jetSki->riderJoints[21].pos.y;
    slot->bones[19].dir.z = jetSki->riderJoints[26].pos.z - jetSki->riderJoints[21].pos.z;
    slot->bones[18].dir.x = jetSki->riderJoints[23].pos.x - jetSki->riderJoints[22].pos.x;
    slot->bones[18].dir.y = jetSki->riderJoints[23].pos.y - jetSki->riderJoints[22].pos.y;
    slot->bones[18].dir.z = jetSki->riderJoints[23].pos.z - jetSki->riderJoints[22].pos.z;
    slot->bones[17].dir.x = jetSki->riderJoints[24].pos.x - jetSki->riderJoints[25].pos.x;
    slot->bones[17].dir.y = jetSki->riderJoints[24].pos.y - jetSki->riderJoints[25].pos.y;
    slot->bones[17].dir.z = jetSki->riderJoints[24].pos.z - jetSki->riderJoints[25].pos.z;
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

// TODO: nonmatching, the load order of the first two edge vectors differs.
void ConstrainPoseSegmentLengthMaybe(JetSki* jetSki) {
    BoneFrame* bones;
    BoneFrame* b8;
    BoneFrame* b7;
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
    scale = lbl_805A4640.dims[skeleton].unk10 / lenSq;
    b8->pos.x = b7->pos.x + scale * x;
    b8->pos.y = b7->pos.y + scale * y;
    b8->pos.z = b7->pos.z + scale * z;
    b8->dir.x = b9->pos.x - b8->pos.x;
    b8->dir.y = b9->pos.y - b8->pos.y;
    b8->dir.z = b9->pos.z - b8->pos.z;
    b7->dir.x = b8->pos.x - b7->pos.x;
    b7->dir.y = b8->pos.y - b7->pos.y;
    b7->dir.z = b8->pos.z - b7->pos.z;
}

// TODO: nonmatching, the frame is 0x48 too small, so something inlined or a struct on the stack is missing.
void SolveArmElbowsMaybe(JetSki* jetSki, Vec* root, Vec* gripA, Vec* gripB) {
    Vec* elbowA;
    Vec* handA;
    Vec* shoulderB;
    Vec* elbowB;
    Vec* handB;
    Vec* shoulderA;
    BoneFrame* bones;
    BoneFrame* bone;
    f32 offX;
    f32 offY;
    f32 offZ;
    f32 lenSqA;
    f32 lenSqB;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 dot;
    f32 t;
    f32 invT;
    f32 hintX;
    f32 hintY;
    f32 hintZ;

    elbowA = &jetSki->riderJoints[10].pos;
    handA = &jetSki->riderJoints[11].pos;
    shoulderB = &jetSki->riderJoints[17].pos;
    elbowB = &jetSki->riderJoints[18].pos;
    handB = &jetSki->riderJoints[19].pos;
    offX = jetSki->riderJoints[4].pos.x - root->x;
    shoulderA = &jetSki->riderJoints[9].pos;
    lenSqA = lbl_805A4640.dims[jetSki->e00_riderOrSkeletonIndexMaybe].unk2C * lbl_805A4640.dims[jetSki->e00_riderOrSkeletonIndexMaybe].unk2C;
    lenSqB = lbl_805A4640.dims[jetSki->e00_riderOrSkeletonIndexMaybe].unk30 * lbl_805A4640.dims[jetSki->e00_riderOrSkeletonIndexMaybe].unk30;
    offY = jetSki->riderJoints[4].pos.y - root->y;
    offZ = jetSki->riderJoints[4].pos.z - root->z;
    if (jetSki->anim != ANIM_REGULAR || !(jetSki->curSpeed > KMH_TO_UNITS(20.0f))) {
        shoulderA->x = gripA->x + offX;
        shoulderA->y = gripA->y + offY;
        shoulderA->z = gripA->z + offZ;
        shoulderB->x = gripB->x + offX;
        shoulderB->y = gripB->y + offY;
        shoulderB->z = gripB->z + offZ;

        if (jetSki->anim != ANIM_REGULAR) {
            dx = handA->x - shoulderA->x;
            dy = handA->y - shoulderA->y;
            bone = &jetSki->poseSlots[jetSki->poseSlotCur].bones[2];
            dz = handA->z - shoulderA->z;
            dot = dx * bone->up.x + dy * bone->up.y + dz * bone->up.z;
            *(s32*)&dot &= 0x7FFFFFFF;
            t = dot / sqrtf(dx * dx + dy * dy + dz * dz);
            invT = 1.0 - t;
            hintX = t * (elbowA->x - 0.5 * (shoulderA->x + handA->x)) + invT * bone->up.x;
            hintY = t * (elbowA->y - 0.5 * (shoulderA->y + handA->y)) + invT * bone->up.y;
            hintZ = t * (elbowA->z - 0.5 * (shoulderA->z + handA->z)) + invT * bone->up.z;
        } else {
            bones = jetSki->poseSlots[jetSki->poseSlotCur].bones;
            hintX = bones[1].pos.x - 0.5 * (bones[2].pos.x + bones[0].pos.x);
            hintY = bones[1].pos.y - 0.5 * (bones[2].pos.y + bones[0].pos.y);
            hintZ = bones[1].pos.z - 0.5 * (bones[2].pos.z + bones[0].pos.z);
        }
        SolveTwoBoneIkMaybe(&elbowA->x, &elbowA->y, &elbowA->z, shoulderA->x, shoulderA->y, shoulderA->z, handA->x, handA->y, handA->z, lenSqA, lenSqB, hintX, hintY, hintZ);

        if (jetSki->anim != ANIM_REGULAR) {
            dx = handB->x - shoulderB->x;
            dy = handB->y - shoulderB->y;
            bone = &jetSki->poseSlots[jetSki->poseSlotCur].bones[5];
            dz = handB->z - shoulderB->z;
            dot = dx * bone->up.x + dy * bone->up.y + dz * bone->up.z;
            *(s32*)&dot &= 0x7FFFFFFF;
            t = dot / sqrtf(dx * dx + dy * dy + dz * dz);
            invT = 1.0 - t;
            hintX = t * (elbowB->x - 0.5 * (shoulderB->x + handB->x)) + invT * bone->up.x;
            hintY = t * (elbowB->y - 0.5 * (shoulderB->y + handB->y)) + invT * bone->up.y;
            hintZ = t * (elbowB->z - 0.5 * (shoulderB->z + handB->z)) + invT * bone->up.z;
        } else {
            bones = jetSki->poseSlots[jetSki->poseSlotCur].bones;
            hintX = bones[4].pos.x - 0.5 * (bones[5].pos.x + bones[3].pos.x);
            hintY = bones[4].pos.y - 0.5 * (bones[5].pos.y + bones[3].pos.y);
            hintZ = bones[4].pos.z - 0.5 * (bones[5].pos.z + bones[3].pos.z);
        }
        SolveTwoBoneIkMaybe(&elbowB->x, &elbowB->y, &elbowB->z, shoulderB->x, shoulderB->y, shoulderB->z, handB->x, handB->y, handB->z, lenSqA, lenSqB, hintX, hintY, hintZ);

        bones = jetSki->poseSlots[jetSki->poseSlotPrev].bones;
        bones[1].pos.x = elbowA->x;
        bones[1].pos.y = elbowA->y;
        bones[1].pos.z = elbowA->z;
        bones = jetSki->poseSlots[jetSki->poseSlotPrev].bones;
        bones[4].pos.x = elbowB->x;
        bones[4].pos.y = elbowB->y;
        bones[4].pos.z = elbowB->z;
    }
}

// TODO: nonmatching, the frame is 8 bytes too small and the float registers differ.
void PullTorsoWhenArmsOverstretchedMaybe(JetSki* jetSki) {
    RiderDims* dims;
    RiderJoint* joint;
    Vec* armB;
    Vec* handB;
    f32 x;
    f32 y;
    f32 z;
    f32 distA;
    f32 distB;
    f32 limit;
    f32 excess;
    f32 scale;
    s32 i;

    armB = &jetSki->riderJoints[17].pos;
    handB = &jetSki->riderJoints[19].pos;
    x = jetSki->riderJoints[9].pos.x - jetSki->riderJoints[11].pos.x;
    y = jetSki->riderJoints[9].pos.y - jetSki->riderJoints[11].pos.y;
    z = jetSki->riderJoints[9].pos.z - jetSki->riderJoints[11].pos.z;
    distA = sqrtf(x * x + y * y + z * z);
    x = armB->x - handB->x;
    y = armB->y - handB->y;
    z = armB->z - handB->z;
    distB = sqrtf(x * x + y * y + z * z);
    dims = &lbl_805A4640.dims[jetSki->e00_riderOrSkeletonIndexMaybe];
    limit = 0.9f * (dims->unk2C + dims->unk30);
    if (distA >= limit || distB >= limit) {
        excess = distB - limit;
        if (distA - limit > excess) {
            excess = distA - limit;
        }
        x = jetSki->riderJoints[4].pos.x - jetSki->riderJoints[3].pos.x;
        y = jetSki->riderJoints[4].pos.y - jetSki->riderJoints[3].pos.y;
        z = jetSki->riderJoints[4].pos.z - jetSki->riderJoints[3].pos.z;
        distA = sqrtf(x * x + y * y + z * z);
        scale = excess / distA;
        x *= scale;
        y *= scale;
        z *= scale;
        joint = jetSki->riderJoints;
        for (i = 0; i < 24; i++) {
            if (!(i >= 7 && i <= 8) && !(i >= 15 && i <= 16) && !(i >= 10 && i <= 12)) {
                joint->pos.x += x;
                joint->pos.y += y;
                joint->pos.z += z;
            }
            joint++;
        }
    }
}

// TODO: nonmatching, the load order differs and the original goes through pointers to joints 11 and 12.
void PinHandToPoseAtLowSpeedMaybe(JetSki* jetSki) {
    PoseSlot* slot;
    BoneFrame* bones;
    BoneFrame* prevBones;
    f32 reach;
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
    reach = lbl_805A4640.dims[skeleton].unk34;
    x = bones[0].pos.x + bones[0].dir.x * reach;
    y = bones[0].pos.y + bones[0].dir.y * reach;
    z = bones[0].pos.z + bones[0].dir.z * reach;
    if ((jetSki->riderJoints[12].pos.x - x) * bones[19].up.x + (jetSki->riderJoints[12].pos.y - y) * bones[19].up.y + (jetSki->riderJoints[12].pos.z - z) * bones[19].up.z >= 0.0) {
        return;
    }
    jetSki->riderJoints[12].pos.x = x;
    jetSki->riderJoints[12].pos.y = y;
    jetSki->riderJoints[12].pos.z = z;
    bones = slot->bones;
    jetSki->riderJoints[11].pos.x = bones[0].pos.x;
    jetSki->riderJoints[11].pos.y = bones[0].pos.y;
    jetSki->riderJoints[11].pos.z = bones[0].pos.z;
    prevBones = jetSki->poseSlots[jetSki->poseSlotPrev].bones;
    prevBones[0].pos.x = jetSki->riderJoints[11].pos.x;
    prevBones[0].pos.y = jetSki->riderJoints[11].pos.y;
    prevBones[0].pos.z = jetSki->riderJoints[11].pos.z;
}

// TODO: only registers differ (r6 and r7 swap): the original builds &lbl_805A4A00 before the JetSkis offset.
// Declaration and statement orders, a ring pointer for every access and no jetSki/idx locals don't fix it;
// the permuter's best (8 lines) reads only writeIdx through a ring pointer.
void UpdateAvgSpeedRingBuffer(s32 playerId) {
    s32 idx;
    JetSki* jetSki;
    f32 sample;

    jetSki = &JetSkis[playerId];
    if (++lbl_805A4A00.frameCounters[playerId] == 10) {
        idx = lbl_805A4A00.writeIdx[playerId];
        sample = jetSki->curSpeed / 5.0f;
        lbl_805A4A00.frameCounters[playerId] = 0;
        lbl_805A4A00.writeIdx[playerId] = (idx + 1) % 5;
        jetSki->avgSpeed += sample - lbl_805A4A00.samples[playerId][idx];
        lbl_805A4A00.samples[playerId][idx] = sample;
    }
}

// TODO: nonmatching, the original walks three pointers through the arrays; the real loop shape is unknown.
void ResetSomething_8004d27c(void) {
    AvgSpeedRing* ring;
    s32* writeIdx;
    f32* samples;
    s32 i;

    ring = &lbl_805A4A00;
    writeIdx = ring->writeIdx;
    samples = ring->samples[0];
    for (i = 0; i < 8; i++) {
        ring->frameCounters[i] = 0;
        writeIdx[i] = 0;
        samples[i * 5] = 0.0f;
        samples[i * 5 + 1] = 0.0f;
        samples[i * 5 + 2] = 0.0f;
        samples[i * 5 + 3] = 0.0f;
        samples[i * 5 + 4] = 0.0f;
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
    dims = &lbl_805A4640.dims[skeleton];
    reach = dims->unk30 + (dims->unk14 + dims->unk2C);
    terrainDist = ProbeTerrainTriangle(&jetSki->hullPoints[1]);
    if (terrainDist < 0.0f || terrainDist > (reach + dist) - 10.0f) {
        jetSki->fallOntoGroundMaybe = 0;
        return;
    }
    jetSki->fallOntoGroundMaybe = 1;
}
