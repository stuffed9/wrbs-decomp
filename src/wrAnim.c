#include <dolphin.h>
#include <libc/math.h>
#include <libc/string.h>
#include <wr/jetski.h>
#include <wr/rideranim.h>

// Rider skeleton animation: samples AnimData into PoseSlots, blends them and solves the arms and legs.
// TODO: not written yet: FillRiderJointsFromPoseMaybe, InitRiderJointsFromPoseMaybe,
// WriteRiderJointsToPoseSlot, FinalizePoseSlotMaybe, SolveArmElbowsMaybe.

typedef struct AvgSpeedRing {
    s32 frameCounters[8]; // 0x0
    s32 writeIdx[8]; // 0x20
    f32 samples[8][5]; // 0x40
} AvgSpeedRing;

extern JetSki JetSkis[];
extern AvgSpeedRing lbl_805A4A00;

f32 ProbeTerrainTriangle(HullPoint* probe);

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

// TODO: only registers differ (12 lines): the first track and loop counter swap.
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
    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    if (animIdx >= 26) {
        return -1;
    }
    anim = RiderAnimSets[skeleton][animIdx];
    numTracks = anim->numTracks;
    i = 0;
    do {
        firstTrack = anim->tracks[i];
        if (firstTrack != NULL) {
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

// TODO: only registers differ, like SampleAnimFrameToPoseSlot.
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
    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    if (animIdx >= 26) {
        return -1;
    }
    anim = RiderAnimSets[skeleton][animIdx];
    numTracks = anim->numTracks;
    i = 0;
    do {
        firstTrack = anim->tracks[i];
        if (firstTrack != NULL) {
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
    if (jetSki->curSpeed >= 11.111111f) {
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

// TODO: only registers differ (r6 and r7 swap).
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
