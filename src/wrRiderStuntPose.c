#include <dolphin.h>
#include <placeholder.h>
#include <libc/math.h>
#include <libc/string.h>
#include <wr/jetski.h>
#include <wr/rideranim.h>
#include <wr/wrAnim.h>

// The rider's stunt poses: the animation sampled into the pose slot, then bent by the jetski's side slip
// around an event frame of the animation.

extern JetSki JetSkis[];

// The tables below are [character], defined in wrRider.c.
extern u16 lbl_802BCD20[8][21]; // the animation event frames
// TODO: names. How far each stunt leans with the side slip
extern f32 lbl_802BCBC8[8];
extern f32 lbl_802BCBE8[8];
extern f32 lbl_802BCC08[8];
extern f32 lbl_802BCC28[8];
extern f32 lbl_802BCC48[8];
extern f32 lbl_802BCC68[8];

void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 eventFrame, f32 lean);

#define DIMS lbl_805A4640.dims[skeleton]

// The standing stunt: the chest leans with the side slip and keeps less of its height along the jetski's up
// direction with the vertical sway, then the arms and legs are solved again.
// TODO: nonmatching, about 155 wrong lines: the chest block at the top is scheduled and coloured differently
// (the original keeps oldX, the position and the up direction in f27-f31), and one more GPR is used.
// The u8 _[16] is unexplained frame space between the declarations and trackIds.
s32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    JetSki* jetSki = &JetSkis[playerId];
    s32 track;
    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    u8 _[16];
    s32 trackIds[7] = { 8, 9, 10, 13, 16, 12, 15 };
    AnimData* animData = RiderAnimSets[skeleton][ANIM_STANDING];
    BoneFrame full;
    BoneFrame yawOnly;
    BoneFrame trackFull;
    BoneFrame trackYawOnly;
    BoneFrame full2;
    BoneFrame yawOnly2;
    AnimFrame* animFrame;
    s32 nextFrame;
    s32 i;
    u16 eventFrame;
    f32 oldX;
    f32 oldZ;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 oldY;
    f32 k;
    f32 lean;
    f32 x;
    f32 y;
    f32 z;
    f32 moveX;
    f32 moveY;
    f32 moveZ;
    f32 weight;
    f32 t;

    nextFrame = SampleAnimFrameToPoseSlot(playerId, slot, anim, frame);
    oldX = slot->bones[6].pos.x;
    oldY = slot->bones[6].pos.y;
    oldZ = slot->bones[6].pos.z;
    dx = oldX - jetSki->position.x;
    dy = oldY - jetSki->position.y;
    dz = oldZ - jetSki->position.z;
    lean = jetSki->sideSlipMaybe * lbl_802BCC08[jetSki->character];
    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *
        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);
    x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));
    y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));
    z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));
    slot->bones[6].pos.x = x;
    moveX = x - oldX;
    moveY = y - oldY;
    moveZ = z - oldZ;
    slot->bones[6].pos.y = y;
    slot->bones[6].pos.z = z;
    slot->bones[7].pos.x = x;
    slot->bones[7].pos.y = y;
    slot->bones[7].pos.z = z;
    slot->bones[2].pos.x += moveX;
    slot->bones[2].pos.y += moveY;
    slot->bones[2].pos.z += moveZ;
    slot->bones[5].pos.x += moveX;
    slot->bones[5].pos.y += moveY;
    slot->bones[5].pos.z += moveZ;

    // The arms, bent towards the up direction of the shoulders
    SolveTwoBoneIkMaybe(&slot->bones[1].pos.x, &slot->bones[1].pos.y, &slot->bones[1].pos.z, slot->bones[2].pos.x,
                        slot->bones[2].pos.y, slot->bones[2].pos.z, slot->bones[0].pos.x, slot->bones[0].pos.y,
                        slot->bones[0].pos.z, DIMS.unk2C * DIMS.unk2C, DIMS.unk30 * DIMS.unk30, slot->bones[2].up.x,
                        slot->bones[2].up.y, slot->bones[2].up.z);
    SolveTwoBoneIkMaybe(&slot->bones[4].pos.x, &slot->bones[4].pos.y, &slot->bones[4].pos.z, slot->bones[5].pos.x,
                        slot->bones[5].pos.y, slot->bones[5].pos.z, slot->bones[3].pos.x, slot->bones[3].pos.y,
                        slot->bones[3].pos.z, DIMS.unk2C * DIMS.unk2C, DIMS.unk30 * DIMS.unk30, slot->bones[5].up.x,
                        slot->bones[5].up.y, slot->bones[5].up.z);
    slot->bones[2].dir.x = slot->bones[1].pos.x - slot->bones[2].pos.x;
    slot->bones[2].dir.y = slot->bones[1].pos.y - slot->bones[2].pos.y;
    slot->bones[2].dir.z = slot->bones[1].pos.z - slot->bones[2].pos.z;
    slot->bones[5].dir.x = slot->bones[4].pos.x - slot->bones[5].pos.x;
    slot->bones[5].dir.y = slot->bones[4].pos.y - slot->bones[5].pos.y;
    slot->bones[5].dir.z = slot->bones[4].pos.z - slot->bones[5].pos.z;
    slot->bones[1].dir.x = slot->bones[0].pos.x - slot->bones[1].pos.x;
    slot->bones[1].dir.y = slot->bones[0].pos.y - slot->bones[1].pos.y;
    slot->bones[1].dir.z = slot->bones[0].pos.z - slot->bones[1].pos.z;
    slot->bones[4].dir.x = slot->bones[3].pos.x - slot->bones[4].pos.x;
    slot->bones[4].dir.y = slot->bones[3].pos.y - slot->bones[4].pos.y;
    slot->bones[4].dir.z = slot->bones[3].pos.z - slot->bones[4].pos.z;
    OrthonormalizeBoneFrame(&slot->bones[2]);
    OrthonormalizeBoneFrame(&slot->bones[5]);
    OrthonormalizeBoneFrame(&slot->bones[1]);
    OrthonormalizeBoneFrame(&slot->bones[4]);

    // Around the event frames, bone 7 and the legs keep part of the jetski's yaw only
    eventFrame = lbl_802BCD20[jetSki->character][11];
    if (frame <= eventFrame) {
        eventFrame = lbl_802BCD20[jetSki->character][10];
    }
    t = fabsf(eventFrame - frame) / 7.0f;
    weight = 0.75f * (1.0f - t);
    if (t <= 1.0f && animData->tracks[7] != NULL) {
        animFrame = &animData->tracks[7]->frames[frame];
        JetSkiLocalToWorldForAnimation(jetSki, animFrame, &full);
        AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &yawOnly);
        LerpBoneFrame(&slot->bones[7], &full, &yawOnly, weight);
    }
    moveX = slot->bones[6].pos.x - slot->bones[7].pos.x;
    moveY = slot->bones[6].pos.y - slot->bones[7].pos.y;
    moveZ = slot->bones[6].pos.z - slot->bones[7].pos.z;
    slot->bones[7].pos.x += moveX;
    slot->bones[7].pos.y += moveY;
    slot->bones[7].pos.z += moveZ;
    for (i = 0; i < 5; i++) {
        track = trackIds[i];
        if (t <= 1.0f && animData->tracks[track] != NULL) {
            animFrame = &animData->tracks[track]->frames[frame];
            JetSkiLocalToWorldForAnimation(jetSki, animFrame, &trackFull);
            AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &trackYawOnly);
            AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &slot->bones[track]);
            LerpBoneFrame(&slot->bones[track], &trackFull, &trackYawOnly, weight);
        }
        slot->bones[track].pos.x += moveX;
        slot->bones[track].pos.y += moveY;
        slot->bones[track].pos.z += moveZ;
    }
    if (t <= 1.0f && animData->tracks[7] != NULL) {
        animFrame = &animData->tracks[7]->frames[frame];
        JetSkiLocalToWorldForAnimation(jetSki, animFrame, &full2);
        AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &yawOnly2);
        LerpBoneFrame(&slot->bones[7], &full2, &yawOnly2, 0.5f * weight);
    }

    // The legs, bent away from the up direction of the hips
    SolveTwoBoneIkMaybe(&slot->bones[12].pos.x, &slot->bones[12].pos.y, &slot->bones[12].pos.z, slot->bones[13].pos.x,
                        slot->bones[13].pos.y, slot->bones[13].pos.z, slot->bones[11].pos.x, slot->bones[11].pos.y,
                        slot->bones[11].pos.z, DIMS.unk20 * DIMS.unk20, DIMS.unk24 * DIMS.unk24, -slot->bones[13].up.x,
                        -slot->bones[13].up.y, -slot->bones[13].up.z);
    SolveTwoBoneIkMaybe(&slot->bones[15].pos.x, &slot->bones[15].pos.y, &slot->bones[15].pos.z, slot->bones[16].pos.x,
                        slot->bones[16].pos.y, slot->bones[16].pos.z, slot->bones[14].pos.x, slot->bones[14].pos.y,
                        slot->bones[14].pos.z, DIMS.unk20 * DIMS.unk20, DIMS.unk24 * DIMS.unk24, -slot->bones[16].up.x,
                        -slot->bones[16].up.y, -slot->bones[16].up.z);
    slot->bones[13].dir.x = slot->bones[12].pos.x - slot->bones[13].pos.x;
    slot->bones[13].dir.y = slot->bones[12].pos.y - slot->bones[13].pos.y;
    slot->bones[13].dir.z = slot->bones[12].pos.z - slot->bones[13].pos.z;
    slot->bones[12].dir.x = slot->bones[11].pos.x - slot->bones[12].pos.x;
    slot->bones[12].dir.y = slot->bones[11].pos.y - slot->bones[12].pos.y;
    slot->bones[12].dir.z = slot->bones[11].pos.z - slot->bones[12].pos.z;
    slot->bones[16].dir.x = slot->bones[15].pos.x - slot->bones[16].pos.x;
    slot->bones[16].dir.y = slot->bones[15].pos.y - slot->bones[16].pos.y;
    slot->bones[16].dir.z = slot->bones[15].pos.z - slot->bones[16].pos.z;
    slot->bones[15].dir.x = slot->bones[14].pos.x - slot->bones[15].pos.x;
    slot->bones[15].dir.y = slot->bones[14].pos.y - slot->bones[15].pos.y;
    slot->bones[15].dir.z = slot->bones[14].pos.z - slot->bones[15].pos.z;
    OrthonormalizeBoneFrame(&slot->bones[13]);
    OrthonormalizeBoneFrame(&slot->bones[12]);
    OrthonormalizeBoneFrame(&slot->bones[16]);
    OrthonormalizeBoneFrame(&slot->bones[15]);
    if (frame == lbl_802BCD20[jetSki->character][11]) {
        nextFrame = -1;
    }
    return nextFrame;
}

s32 BuildBackwardsPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    JetSki* jetSki = &JetSkis[playerId];
    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;
    AnimData* animData;
    s32 eventFrame;
    f32 weight;
    s32 nextFrame;

    if (anim >= 26) {
        return -1;
    }
    eventFrame = lbl_802BCD20[jetSki->character][4];
    animData = RiderAnimSets[skeleton][anim];
    if (frame < eventFrame) {
        if (frame <= eventFrame - 10) {
            weight = 0.0f;
        } else {
            weight = 1.0f - (eventFrame - frame) / 10.0f;
        }
    } else if (frame >= eventFrame + 10) {
        weight = 0.0f;
    } else {
        weight = 1.0f - (frame - eventFrame) / 10.0f;
    }
    nextFrame = SampleAnimFrameToPoseSlot(playerId, slot, anim, frame);
    weight *= jetSki->sideSlipMaybe * lbl_802BCBE8[jetSki->character];
    LeanRiderPoseBySlipMaybe(jetSki, animData, slot, frame, lbl_802BCD20[jetSki->character][4], weight);
    jetSki->riderJoints[4].mode = 1;
    return nextFrame;
}

// TODO: names. The handstand pose blended in and out around the handstand event frames
BoneFrame lbl_805B0F20[20];
PoseSlot lbl_80690888 = { 20, lbl_805B0F20 };

// The handstand: between its first and last event frames, the jetski's tracks are sampled, the knees lean with
// the side slip and the vertical sway, and the legs, the spine and the arms are solved again.
// Then it blends in and out of the plain handstand pose.
// TODO: nonmatching, about 580 wrong lines, all scheduling and registers: the knee block (ours keeps one more
// FPR, f21), the order of the loads in the track loops, and the blend, where the original converts the range to
// float twice before the if (once for the test, once for the division) and ours once before and once inside.
// The original also has 4 more bytes between the two track arrays and 4 at the top of the locals.
s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    JetSki* jetSki = &JetSkis[playerId];
    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;
    s32 fullTracks[11] = { 11, 12, 13, 14, 15, 16, 8, 9, 19, 18, 17 };
    s32 yawOnlyTracks[9] = { 0, 1, 2, 3, 4, 5, 6, 7, 10 };
    PoseSlot* handstand = &lbl_80690888;
    AnimData* animData;
    AnimTrack* track;
    s32 nextFrame;
    s32 i;
    s32 id;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 k;
    f32 lean;
    f32 offX;
    f32 offY;
    f32 offZ;
    f32 hint0x;
    f32 hint0y;
    f32 hint0z;
    f32 hint1x;
    f32 hint1y;
    f32 hint1z;
    f32 x;
    f32 y;
    f32 z;
    f32 ex;
    f32 ey;
    f32 ez;
    f32 dist;
    f32 scale;
    f32 moveX;
    f32 moveY;
    f32 moveZ;
    s32 start;
    s32 range;

    if (anim >= 26) {
        return -1;
    }
    animData = RiderAnimSets[skeleton][anim];
    if (frame < lbl_802BCD20[jetSki->character][0] || frame > lbl_802BCD20[jetSki->character][2]) {
        return SampleAnimFrameToPoseSlot(playerId, slot, anim, frame);
    }
    for (i = 0; i < 11; i++) {
        id = fullTracks[i];
        track = animData->tracks[id];
        if (track != NULL) {
            JetSkiLocalToWorldForAnimation(jetSki, &track->frames[frame], &slot->bones[id]);
        }
    }
    for (i = 0; i < 9; i++) {
        id = yawOnlyTracks[i];
        track = animData->tracks[id];
        if (track != NULL) {
            AnimFrameLocalToWorldYawOnly(jetSki, &track->frames[frame], &slot->bones[id]);
        }
    }
    nextFrame = frame + 1;
    if (nextFrame >= animData->tracks[0]->numFrames) {
        nextFrame = -1;
    }

    // The knees lean with the side slip, and lose their height along the jetski's up direction as the
    // vertical sway drops; they stay within reach of the feet
    dx = slot->bones[13].pos.x - jetSki->position.x;
    dy = slot->bones[13].pos.y - jetSki->position.y;
    dz = slot->bones[13].pos.z - jetSki->position.z;
    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);
    lean = jetSki->sideSlipMaybe * lbl_802BCBC8[jetSki->character];
    offX = lean * jetSki->leftDir.x;
    offY = lean * jetSki->leftDir.y;
    offZ = lean * jetSki->leftDir.z;
    hint0x = slot->bones[12].pos.x - 0.5 * (slot->bones[13].pos.x + slot->bones[11].pos.x);
    hint0y = slot->bones[12].pos.y - 0.5 * (slot->bones[13].pos.y + slot->bones[11].pos.y);
    hint0z = slot->bones[12].pos.z - 0.5 * (slot->bones[13].pos.z + slot->bones[11].pos.z);
    hint1x = slot->bones[15].pos.x - 0.5 * (slot->bones[16].pos.x + slot->bones[14].pos.x);
    hint1y = slot->bones[15].pos.y - 0.5 * (slot->bones[16].pos.y + slot->bones[14].pos.y);
    hint1z = slot->bones[15].pos.z - 0.5 * (slot->bones[16].pos.z + slot->bones[14].pos.z);
    x = offX + (jetSki->position.x + dx + k * jetSki->upDir.x);
    slot->bones[12].pos.x = x;
    ex = x - slot->bones[11].pos.x;
    y = offY + (jetSki->position.y + dy + k * jetSki->upDir.y);
    slot->bones[12].pos.y = y;
    ey = y - slot->bones[11].pos.y;
    z = offZ + (jetSki->position.z + dz + k * jetSki->upDir.z);
    slot->bones[12].pos.z = z;
    ez = z - slot->bones[11].pos.z;
    dist = ex * ex + ey * ey + ez * ez;
    if (dist > (DIMS.unk24 + DIMS.unk20) * (DIMS.unk24 + DIMS.unk20)) {
        dist = sqrtf(dist);
        scale = (DIMS.unk24 + DIMS.unk20) / dist;
        slot->bones[12].pos.x = slot->bones[11].pos.x + scale * ex;
        slot->bones[12].pos.y = slot->bones[11].pos.y + scale * ey;
        slot->bones[12].pos.z = slot->bones[11].pos.z + scale * ez;
    }
    dx = slot->bones[16].pos.x - jetSki->position.x;
    dy = slot->bones[16].pos.y - jetSki->position.y;
    dz = slot->bones[16].pos.z - jetSki->position.z;
    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);
    x = offX + (jetSki->position.x + dx + k * jetSki->upDir.x);
    slot->bones[15].pos.x = x;
    ex = x - slot->bones[14].pos.x;
    y = offY + (jetSki->position.y + dy + k * jetSki->upDir.y);
    slot->bones[15].pos.y = y;
    ey = y - slot->bones[14].pos.y;
    z = offZ + (jetSki->position.z + dz + k * jetSki->upDir.z);
    slot->bones[15].pos.z = z;
    ez = z - slot->bones[14].pos.z;
    dist = ex * ex + ey * ey + ez * ez;
    if (dist > (DIMS.unk24 + DIMS.unk20) * (DIMS.unk24 + DIMS.unk20)) {
        dist = sqrtf(dist);
        scale = (DIMS.unk24 + DIMS.unk20) / dist;
        slot->bones[15].pos.x = slot->bones[14].pos.x + scale * ex;
        slot->bones[15].pos.y = slot->bones[14].pos.y + scale * ey;
        slot->bones[15].pos.z = slot->bones[14].pos.z + scale * ez;
    }

    // The hips follow the knees halfway
    moveX = 0.5f * (slot->bones[15].pos.x + (slot->bones[12].pos.x - slot->bones[13].pos.x) - slot->bones[16].pos.x);
    moveY = 0.5f * (slot->bones[15].pos.y + (slot->bones[12].pos.y - slot->bones[13].pos.y) - slot->bones[16].pos.y);
    moveZ = 0.5f * (slot->bones[15].pos.z + (slot->bones[12].pos.z - slot->bones[13].pos.z) - slot->bones[16].pos.z);
    slot->bones[13].pos.x += moveX;
    slot->bones[13].pos.y += moveY;
    slot->bones[13].pos.z += moveZ;
    slot->bones[16].pos.x += moveX;
    slot->bones[16].pos.y += moveY;
    slot->bones[16].pos.z += moveZ;
    SolveTwoBoneIkMaybe(&slot->bones[12].pos.x, &slot->bones[12].pos.y, &slot->bones[12].pos.z, slot->bones[13].pos.x,
                        slot->bones[13].pos.y, slot->bones[13].pos.z, slot->bones[11].pos.x, slot->bones[11].pos.y,
                        slot->bones[11].pos.z, DIMS.unk20 * DIMS.unk20, DIMS.unk24 * DIMS.unk24, hint0x, hint0y, hint0z);
    SolveTwoBoneIkMaybe(&slot->bones[15].pos.x, &slot->bones[15].pos.y, &slot->bones[15].pos.z, slot->bones[16].pos.x,
                        slot->bones[16].pos.y, slot->bones[16].pos.z, slot->bones[14].pos.x, slot->bones[14].pos.y,
                        slot->bones[14].pos.z, DIMS.unk20 * DIMS.unk20, DIMS.unk24 * DIMS.unk24, hint1x, hint1y, hint1z);
    slot->bones[13].dir.x = slot->bones[12].pos.x - slot->bones[13].pos.x;
    slot->bones[13].dir.y = slot->bones[12].pos.y - slot->bones[13].pos.y;
    slot->bones[13].dir.z = slot->bones[12].pos.z - slot->bones[13].pos.z;
    slot->bones[12].dir.x = slot->bones[11].pos.x - slot->bones[12].pos.x;
    slot->bones[12].dir.y = slot->bones[11].pos.y - slot->bones[12].pos.y;
    slot->bones[12].dir.z = slot->bones[11].pos.z - slot->bones[12].pos.z;
    slot->bones[16].dir.x = slot->bones[15].pos.x - slot->bones[16].pos.x;
    slot->bones[16].dir.y = slot->bones[15].pos.y - slot->bones[16].pos.y;
    slot->bones[16].dir.z = slot->bones[15].pos.z - slot->bones[16].pos.z;
    slot->bones[15].dir.x = slot->bones[14].pos.x - slot->bones[15].pos.x;
    slot->bones[15].dir.y = slot->bones[14].pos.y - slot->bones[15].pos.y;
    slot->bones[15].dir.z = slot->bones[14].pos.z - slot->bones[15].pos.z;
    OrthonormalizeBoneFrame(&slot->bones[13]);
    OrthonormalizeBoneFrame(&slot->bones[12]);
    OrthonormalizeBoneFrame(&slot->bones[16]);
    OrthonormalizeBoneFrame(&slot->bones[15]);

    // The spine is rebuilt from the pelvis (bone 8), and the chest follows it
    slot->bones[8].pos.x += moveX;
    slot->bones[8].pos.y += moveY;
    slot->bones[8].pos.z += moveZ;
    slot->bones[7].pos.x = slot->bones[8].pos.x - slot->bones[7].dir.x * DIMS.unk10;
    slot->bones[7].pos.y = slot->bones[8].pos.y - slot->bones[7].dir.y * DIMS.unk10;
    slot->bones[7].pos.z = slot->bones[8].pos.z - slot->bones[7].dir.z * DIMS.unk10;
    slot->bones[9].pos.x = slot->bones[8].pos.x + slot->bones[8].dir.x * (DIMS.unkC + DIMS.unk8);
    slot->bones[9].pos.y = slot->bones[8].pos.y + slot->bones[8].dir.y * (DIMS.unkC + DIMS.unk8);
    slot->bones[9].pos.z = slot->bones[8].pos.z + slot->bones[8].dir.z * (DIMS.unkC + DIMS.unk8);
    slot->bones[10].pos.x = slot->bones[9].pos.x + slot->bones[9].dir.x * DIMS.unk4;
    slot->bones[10].pos.y = slot->bones[9].pos.y + slot->bones[9].dir.y * DIMS.unk4;
    slot->bones[10].pos.z = slot->bones[9].pos.z + slot->bones[9].dir.z * DIMS.unk4;
    moveX = slot->bones[7].pos.x - slot->bones[6].pos.x;
    moveY = slot->bones[7].pos.y - slot->bones[6].pos.y;
    moveZ = slot->bones[7].pos.z - slot->bones[6].pos.z;
    slot->bones[6].pos.x = slot->bones[7].pos.x;
    slot->bones[6].pos.y = slot->bones[7].pos.y;
    slot->bones[6].pos.z = slot->bones[7].pos.z;
    slot->bones[2].pos.x += moveX;
    slot->bones[2].pos.y += moveY;
    slot->bones[2].pos.z += moveZ;
    slot->bones[5].pos.x += moveX;
    slot->bones[5].pos.y += moveY;
    slot->bones[5].pos.z += moveZ;

    // The hands move with the chest, with less height along the jetski's up direction
    dx = slot->bones[0].pos.x + moveX - jetSki->position.x;
    dy = slot->bones[0].pos.y + moveY - jetSki->position.y;
    dz = slot->bones[0].pos.z + moveZ - jetSki->position.z;
    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *
        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);
    slot->bones[0].pos.x = dx + jetSki->position.x + k * jetSki->upDir.x;
    slot->bones[0].pos.y = dy + jetSki->position.y + k * jetSki->upDir.y;
    slot->bones[0].pos.z = dz + jetSki->position.z + k * jetSki->upDir.z;
    dx = slot->bones[3].pos.x + moveX - jetSki->position.x;
    dy = slot->bones[3].pos.y + moveY - jetSki->position.y;
    dz = slot->bones[3].pos.z + moveZ - jetSki->position.z;
    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *
        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);
    slot->bones[3].pos.x = dx + jetSki->position.x + k * jetSki->upDir.x;
    slot->bones[3].pos.y = dy + jetSki->position.y + k * jetSki->upDir.y;
    slot->bones[3].pos.z = dz + jetSki->position.z + k * jetSki->upDir.z;
    SolveTwoBoneIkMaybe(&slot->bones[1].pos.x, &slot->bones[1].pos.y, &slot->bones[1].pos.z, slot->bones[2].pos.x,
                        slot->bones[2].pos.y, slot->bones[2].pos.z, slot->bones[0].pos.x, slot->bones[0].pos.y,
                        slot->bones[0].pos.z, DIMS.unk2C * DIMS.unk2C, DIMS.unk30 * DIMS.unk30, slot->bones[2].up.x,
                        slot->bones[2].up.y, slot->bones[2].up.z);
    SolveTwoBoneIkMaybe(&slot->bones[4].pos.x, &slot->bones[4].pos.y, &slot->bones[4].pos.z, slot->bones[5].pos.x,
                        slot->bones[5].pos.y, slot->bones[5].pos.z, slot->bones[3].pos.x, slot->bones[3].pos.y,
                        slot->bones[3].pos.z, DIMS.unk2C * DIMS.unk2C, DIMS.unk30 * DIMS.unk30, slot->bones[5].up.x,
                        slot->bones[5].up.y, slot->bones[5].up.z);
    slot->bones[2].dir.x = slot->bones[1].pos.x - slot->bones[2].pos.x;
    slot->bones[2].dir.y = slot->bones[1].pos.y - slot->bones[2].pos.y;
    slot->bones[2].dir.z = slot->bones[1].pos.z - slot->bones[2].pos.z;
    slot->bones[5].dir.x = slot->bones[4].pos.x - slot->bones[5].pos.x;
    slot->bones[5].dir.y = slot->bones[4].pos.y - slot->bones[5].pos.y;
    slot->bones[5].dir.z = slot->bones[4].pos.z - slot->bones[5].pos.z;
    slot->bones[1].dir.x = slot->bones[0].pos.x - slot->bones[1].pos.x;
    slot->bones[1].dir.y = slot->bones[0].pos.y - slot->bones[1].pos.y;
    slot->bones[1].dir.z = slot->bones[0].pos.z - slot->bones[1].pos.z;
    slot->bones[4].dir.x = slot->bones[3].pos.x - slot->bones[4].pos.x;
    slot->bones[4].dir.y = slot->bones[3].pos.y - slot->bones[4].pos.y;
    slot->bones[4].dir.z = slot->bones[3].pos.z - slot->bones[4].pos.z;
    OrthonormalizeBoneFrame(&slot->bones[2]);
    OrthonormalizeBoneFrame(&slot->bones[5]);
    OrthonormalizeBoneFrame(&slot->bones[1]);
    OrthonormalizeBoneFrame(&slot->bones[4]);

    // Blend in from the handstand pose until the middle event frame, then back out to it
    if (frame >= lbl_802BCD20[jetSki->character][0] && frame <= lbl_802BCD20[jetSki->character][1]) {
        nextFrame = SampleAnimFrameToPoseSlot(playerId, handstand, ANIM_HANDSTAND, frame);
        start = lbl_802BCD20[jetSki->character][0];
        range = lbl_802BCD20[jetSki->character][1] - start;
        if ((f32)range > 0.0f) {
            BlendPoseSlotsMaybe(slot, handstand, slot, (f32)(frame - start) / (f32)range);
        }
    } else if (frame > lbl_802BCD20[jetSki->character][1] && frame <= lbl_802BCD20[jetSki->character][2]) {
        nextFrame = SampleAnimFrameToPoseSlot(playerId, handstand, ANIM_HANDSTAND, frame);
        if ((f32)(lbl_802BCD20[jetSki->character][2] - lbl_802BCD20[jetSki->character][1]) > 0.0f) {
            BlendPoseSlotsMaybe(slot, slot, handstand,
                                (f32)(frame - lbl_802BCD20[jetSki->character][1]) /
                                    (f32)(lbl_802BCD20[jetSki->character][2] - lbl_802BCD20[jetSki->character][1]));
        }
    }
    return nextFrame;
}

s32 BuildHeelClickerPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    if (anim >= 26) {
        return -1;
    }
    return SampleAnimFrameToPoseSlot(playerId, slot, anim, frame);
}

s32 BuildCowboyPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    JetSki* jetSki = &JetSkis[playerId];
    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;
    AnimData* animData;
    s32 eventFrame;
    f32 weight;
    s32 nextFrame;

    if (anim != ANIM_COWBOY) {
        return -1;
    }
    eventFrame = lbl_802BCD20[jetSki->character][14];
    animData = RiderAnimSets[skeleton][anim];
    if (frame < eventFrame) {
        if (frame <= eventFrame - 5) {
            weight = 0.0f;
        } else {
            weight = 1.0f - (eventFrame - frame) / 10.0f;
        }
    } else if (frame >= eventFrame + 5) {
        weight = 0.0f;
    } else {
        weight = 1.0f - (frame - eventFrame) / 10.0f;
    }
    nextFrame = SampleAnimFrameToPoseSlot(playerId, slot, anim, frame);
    weight *= jetSki->sideSlipMaybe * lbl_802BCC28[jetSki->character];
    if (weight > 4.0f) {
        weight = 4.0f;
    } else if (weight < -4.0f) {
        weight = -4.0f;
    }
    LeanRiderPoseBySlipMaybe(jetSki, animData, slot, frame, lbl_802BCD20[jetSki->character][14], weight);
    return nextFrame;
}

s32 BuildBulletPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    JetSki* jetSki = &JetSkis[playerId];
    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;
    AnimData* animData;
    s32 eventFrame;
    f32 weight;
    s32 nextFrame;

    if (anim != ANIM_BULLET) {
        return -1;
    }
    eventFrame = lbl_802BCD20[jetSki->character][15];
    animData = RiderAnimSets[skeleton][anim];
    if (frame < eventFrame) {
        if (frame <= eventFrame - 5) {
            weight = 0.0f;
        } else {
            weight = 1.0f - (eventFrame - frame) / 10.0f;
        }
    } else if (frame >= eventFrame + 5) {
        weight = 0.0f;
    } else {
        weight = 1.0f - (frame - eventFrame) / 10.0f;
    }
    nextFrame = SampleAnimFrameToPoseSlot(playerId, slot, anim, frame);
    weight *= jetSki->sideSlipMaybe * lbl_802BCC48[jetSki->character];
    if (weight > 5.0f) {
        weight = 5.0f;
    } else if (weight < -5.0f) {
        weight = -5.0f;
    }
    LeanRiderPoseBySlipMaybe(jetSki, animData, slot, frame, lbl_802BCD20[jetSki->character][15], weight);
    jetSki->riderJoints[3].mode = 1;
    jetSki->riderJoints[4].mode = 1;
    return nextFrame;
}

// Swings the elbow (mid) of an arm sideways by bend, and moves the hand (end) with it as long as the arm doesn't
// get longer. TODO: the name says leg, but LeanRiderPoseBySlipMaybe passes the arms (bones 2, 1, 0 and 5, 4, 3)
// and the length is the upper arm of the arm IK.
// TODO: nonmatching, 5 wrong lines: dx and ex swap f28 and f31 (writing `k * dx` for ex alone matches, but
// not for ey and ez).
void BendLegForLeanMaybe(JetSki* jetSki, BoneFrame* root, BoneFrame* mid, BoneFrame* end, f32 bend, f32 t) {
    Vec newEnd;
    Vec toEnd;
    Vec toMid;
    u8 _[12];
    Vec side;
    Vec up;
    Vec dir;
    Vec newDir;
    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    f32 swing;
    f32 k;
    f32 len;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 ex;
    f32 ey;
    f32 ez;
    PAD_STACK(16);

    swing = 0.05f * (bend - 0.01f * t);
    toEnd.x = end->pos.x - root->pos.x;
    toEnd.y = end->pos.y - root->pos.y;
    toEnd.z = end->pos.z - root->pos.z;
    toMid.x = mid->pos.x - root->pos.x;
    toMid.y = mid->pos.y - root->pos.y;
    toMid.z = mid->pos.z - root->pos.z;
    k = PSVECDotProduct(&toMid, &toEnd);
    k = t * PSVECSquareMag(&toEnd) / k;
    dir.x = root->dir.x;
    dir.y = root->dir.y;
    dir.z = root->dir.z;
    up.x = root->up.x;
    up.y = root->up.y;
    up.z = root->up.z;
    PSVECCrossProduct(&up, &dir, &side);
    PSVECNormalize(&side, &side);
    newDir.x = dir.x + swing * side.x;
    newDir.y = dir.y + swing * side.y;
    newDir.z = dir.z + swing * side.z;
    PSVECNormalize(&newDir, &newDir);
    len = lbl_805A4640.dims[skeleton].unk2C;
    dx = (root->pos.x + newDir.x * len) - mid->pos.x;
    dy = (root->pos.y + newDir.y * len) - mid->pos.y;
    dz = (root->pos.z + newDir.z * len) - mid->pos.z;
    ex = k * dx;
    ey = k * dy;
    ez = k * dz;
    newEnd.x = toEnd.x + ex;
    newEnd.y = toEnd.y + ey;
    newEnd.z = toEnd.z + ez;
    if (PSVECSquareMag(&newEnd) > PSVECSquareMag(&toEnd)) {
        return;
    }
    mid->pos.x += dx;
    mid->pos.y += dy;
    mid->pos.z += dz;
    end->pos.x += ex;
    end->pos.y += ey;
    end->pos.z += ez;
}

// Moves the chest (bone 6) sideways by lean, keeping its distance to the jetski, moves the shoulders with it
// and lifts one hand, then solves the arms; near eventFrame, bone 7 and the legs keep part of the jetski's yaw
// only, and the legs are solved again.
// TODO: nonmatching, about 230 wrong lines. Every slot from trackIds down is 8 bytes higher than in the original
// (8 unexplained bytes above trackIds in the original, 8 below the BoneFrames in ours), and the leg IK blocks are
// scheduled differently: the original reloads the root and end positions for the call, as if the hints read
// slot->bones[] and the arguments read pointer locals, and copies two of the pointers (mr r22, r24; mr r21, r23).
void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 eventFrame, f32 lean) {
    f32 dx = slot->bones[6].pos.x - jetSki->position.x;
    f32 dy = slot->bones[6].pos.y - jetSki->position.y;
    f32 dz = slot->bones[6].pos.z - jetSki->position.z;
    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    f32 dist = sqrtf(dx * dx + dy * dy + dz * dz);
    s32 trackIds[7] = { 8, 9, 10, 13, 16, 12, 15 };
    BoneFrame full;
    BoneFrame yawOnly;
    BoneFrame trackFull;
    BoneFrame trackYawOnly;
    BoneFrame full2;
    BoneFrame yawOnly2;
    BoneFrame* root;
    BoneFrame* mid;
    BoneFrame* end;
    AnimFrame* animFrame;
    s32 numTracks;
    s32 i;
    s32 track;
    f32 newDist;
    f32 offX;
    f32 offY;
    f32 offZ;
    f32 oldX;
    f32 oldY;
    f32 oldZ;
    f32 scale;
    f32 moveX;
    f32 moveY;
    f32 moveZ;
    f32 t;
    f32 lenSqA;
    f32 lenSqB;
    f32 weight;
    f32 hintX;
    f32 hintY;
    f32 hintZ;

    offX = lean * jetSki->leftDir.x;
    offY = lean * jetSki->leftDir.y;
    offZ = lean * jetSki->leftDir.z;
    oldX = slot->bones[6].pos.x;
    oldY = slot->bones[6].pos.y;
    oldZ = slot->bones[6].pos.z;
    slot->bones[6].pos.x += offX;
    slot->bones[6].pos.y += offY;
    slot->bones[6].pos.z += offZ;
    dx = slot->bones[6].pos.x - jetSki->position.x;
    dy = slot->bones[6].pos.y - jetSki->position.y;
    dz = slot->bones[6].pos.z - jetSki->position.z;
    newDist = sqrtf(dx * dx + dy * dy + dz * dz);
    scale = dist / newDist;
    slot->bones[6].pos.x = jetSki->position.x + dx * scale;
    slot->bones[6].pos.y = jetSki->position.y + dy * scale;
    slot->bones[6].pos.z = jetSki->position.z + dz * scale;
    moveX = slot->bones[6].pos.x - oldX;
    moveY = slot->bones[6].pos.y - oldY;
    moveZ = slot->bones[6].pos.z - oldZ;
    if (jetSki->anim == ANIM_BACKWARDS && jetSki->animFrame >= lbl_802BCD20[jetSki->character][4] - 5 &&
        jetSki->animFrame <= lbl_802BCD20[jetSki->character][4] + 5) {
        dx = slot->bones[6].pos.x - jetSki->position.x;
        dy = slot->bones[6].pos.y - jetSki->position.y;
        dz = slot->bones[6].pos.z - jetSki->position.z;
        // TODO: the negative lean pushes the chest out instead of pulling it in (maybe a bug)
        if (lean > 0.01f) {
            scale = 1.0 - 0.955 * (lean - 0.01f);
        } else if (lean < -0.01f) {
            scale = 1.0 - 0.955 * (0.01f + lean);
        } else {
            scale = 1.0f;
        }
        slot->bones[6].pos.x = jetSki->position.x + dx * scale;
        slot->bones[6].pos.y = jetSki->position.y + dy * scale;
        slot->bones[6].pos.z = jetSki->position.z + dz * scale;
        moveX = slot->bones[6].pos.x - oldX;
        moveY = slot->bones[6].pos.y - oldY;
        moveZ = slot->bones[6].pos.z - oldZ;
        if (lean > 0.01f) {
            BendLegForLeanMaybe(jetSki, &slot->bones[2], &slot->bones[1], &slot->bones[0], lean, 1.0f);
        }
        if (lean < -0.01f) {
            BendLegForLeanMaybe(jetSki, &slot->bones[5], &slot->bones[4], &slot->bones[3], lean, -1.0f);
        }
    }
    slot->bones[2].pos.x += moveX;
    slot->bones[2].pos.y += moveY;
    slot->bones[2].pos.z += moveZ;
    slot->bones[5].pos.x += moveX;
    slot->bones[5].pos.y += moveY;
    slot->bones[5].pos.z += moveZ;
    if (lean < 0.0f) {
        slot->bones[3].pos.x -= lean * jetSki->upDir.x;
        slot->bones[3].pos.y -= lean * jetSki->upDir.y;
        slot->bones[3].pos.z -= lean * jetSki->upDir.z;
    } else {
        slot->bones[0].pos.x += lean * jetSki->upDir.x;
        slot->bones[0].pos.y += lean * jetSki->upDir.y;
        slot->bones[0].pos.z += lean * jetSki->upDir.z;
    }

    // The arms
    end = slot->bones;
    mid = &slot->bones[1];
    root = &slot->bones[2];
    hintX = mid->pos.x - 0.5 * (root->pos.x + end->pos.x);
    hintY = mid->pos.y - 0.5 * (root->pos.y + end->pos.y);
    hintZ = mid->pos.z - 0.5 * (root->pos.z + end->pos.z);
    lenSqA = lbl_805A4640.dims[skeleton].unk2C * lbl_805A4640.dims[skeleton].unk2C;
    lenSqB = lbl_805A4640.dims[skeleton].unk30 * lbl_805A4640.dims[skeleton].unk30;
    SolveTwoBoneIkMaybe(&mid->pos.x, &mid->pos.y, &mid->pos.z, root->pos.x, root->pos.y, root->pos.z, end->pos.x,
                        end->pos.y, end->pos.z, lenSqA, lenSqB, hintX, hintY, hintZ);
    root->dir.x = mid->pos.x - root->pos.x;
    root->dir.y = mid->pos.y - root->pos.y;
    root->dir.z = mid->pos.z - root->pos.z;
    OrthonormalizeBoneFrame(root);
    mid->dir.x = end->pos.x - mid->pos.x;
    mid->dir.y = end->pos.y - mid->pos.y;
    mid->dir.z = end->pos.z - mid->pos.z;
    OrthonormalizeBoneFrame(mid);
    root = &slot->bones[5];
    end = &slot->bones[3];
    mid = &slot->bones[4];
    hintX = mid->pos.x - 0.5 * (root->pos.x + end->pos.x);
    hintY = mid->pos.y - 0.5 * (root->pos.y + end->pos.y);
    hintZ = mid->pos.z - 0.5 * (root->pos.z + end->pos.z);
    SolveTwoBoneIkMaybe(&mid->pos.x, &mid->pos.y, &mid->pos.z, root->pos.x, root->pos.y, root->pos.z, end->pos.x,
                        end->pos.y, end->pos.z, lenSqA, lenSqB, hintX, hintY, hintZ);
    root->dir.x = mid->pos.x - root->pos.x;
    root->dir.y = mid->pos.y - root->pos.y;
    root->dir.z = mid->pos.z - root->pos.z;
    OrthonormalizeBoneFrame(root);
    mid->dir.x = end->pos.x - mid->pos.x;
    mid->dir.y = end->pos.y - mid->pos.y;
    mid->dir.z = end->pos.z - mid->pos.z;
    OrthonormalizeBoneFrame(mid);

    // Near the event frame, bone 7 and the legs keep part of the jetski's yaw only
    t = fabsf(eventFrame - frame) / 10.0f;
    if (t <= 1.0f && anim->tracks[7] != NULL) {
        animFrame = &anim->tracks[7]->frames[frame];
        JetSkiLocalToWorldForAnimation(jetSki, animFrame, &full);
        AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &yawOnly);
        LerpBoneFrame(&slot->bones[7], &full, &yawOnly, 0.75f * (1.0f - t));
    }
    moveX = slot->bones[6].pos.x - slot->bones[7].pos.x;
    moveY = slot->bones[6].pos.y - slot->bones[7].pos.y;
    moveZ = slot->bones[6].pos.z - slot->bones[7].pos.z;
    slot->bones[7].pos.x += moveX;
    slot->bones[7].pos.y += moveY;
    slot->bones[7].pos.z += moveZ;
    if (jetSki->anim != ANIM_FLIP_SUB) {
        numTracks = 7;
    } else {
        numTracks = 5;
    }
    weight = 0.75f * (1.0f - t);
    for (i = 0; i < numTracks; i++) {
        track = trackIds[i];
        if (t <= 1.0f && anim->tracks[track] != NULL) {
            animFrame = &anim->tracks[track]->frames[frame];
            JetSkiLocalToWorldForAnimation(jetSki, animFrame, &trackFull);
            AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &trackYawOnly);
            AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &slot->bones[track]);
            LerpBoneFrame(&slot->bones[track], &trackFull, &trackYawOnly, weight);
        }
        slot->bones[track].pos.x += moveX;
        slot->bones[track].pos.y += moveY;
        slot->bones[track].pos.z += moveZ;
    }
    if (t <= 1.0f && anim->tracks[7] != NULL) {
        animFrame = &anim->tracks[7]->frames[frame];
        JetSkiLocalToWorldForAnimation(jetSki, animFrame, &full2);
        AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &yawOnly2);
        LerpBoneFrame(&slot->bones[7], &full2, &yawOnly2, 0.375f * (1.0f - t));
    }

    // The legs
    hintX = slot->bones[12].pos.x - 0.5 * (slot->bones[13].pos.x + slot->bones[11].pos.x);
    hintY = slot->bones[12].pos.y - 0.5 * (slot->bones[13].pos.y + slot->bones[11].pos.y);
    hintZ = slot->bones[12].pos.z - 0.5 * (slot->bones[13].pos.z + slot->bones[11].pos.z);
    root = &slot->bones[13];
    end = &slot->bones[11];
    mid = &slot->bones[12];
    lenSqA = lbl_805A4640.dims[skeleton].unk20 * lbl_805A4640.dims[skeleton].unk20;
    lenSqB = lbl_805A4640.dims[skeleton].unk24 * lbl_805A4640.dims[skeleton].unk24;
    SolveTwoBoneIkMaybe(&mid->pos.x, &mid->pos.y, &mid->pos.z, root->pos.x, root->pos.y, root->pos.z, end->pos.x,
                        end->pos.y, end->pos.z, lenSqA, lenSqB, hintX, hintY, hintZ);
    root->dir.x = mid->pos.x - root->pos.x;
    root->dir.y = mid->pos.y - root->pos.y;
    root->dir.z = mid->pos.z - root->pos.z;
    OrthonormalizeBoneFrame(root);
    mid->dir.x = end->pos.x - mid->pos.x;
    mid->dir.y = end->pos.y - mid->pos.y;
    mid->dir.z = end->pos.z - mid->pos.z;
    OrthonormalizeBoneFrame(mid);
    hintX = slot->bones[15].pos.x - 0.5 * (slot->bones[16].pos.x + slot->bones[14].pos.x);
    hintY = slot->bones[15].pos.y - 0.5 * (slot->bones[16].pos.y + slot->bones[14].pos.y);
    hintZ = slot->bones[15].pos.z - 0.5 * (slot->bones[16].pos.z + slot->bones[14].pos.z);
    mid = &slot->bones[15];
    root = &slot->bones[16];
    end = &slot->bones[14];
    SolveTwoBoneIkMaybe(&mid->pos.x, &mid->pos.y, &mid->pos.z, root->pos.x, root->pos.y, root->pos.z, end->pos.x,
                        end->pos.y, end->pos.z, lenSqA, lenSqB, hintX, hintY, hintZ);
    root->dir.x = mid->pos.x - root->pos.x;
    root->dir.y = mid->pos.y - root->pos.y;
    root->dir.z = mid->pos.z - root->pos.z;
    OrthonormalizeBoneFrame(root);
    mid->dir.x = end->pos.x - mid->pos.x;
    mid->dir.y = end->pos.y - mid->pos.y;
    mid->dir.z = end->pos.z - mid->pos.z;
    OrthonormalizeBoneFrame(mid);
}

s32 BuildFlipSubPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    JetSki* jetSki = &JetSkis[playerId];
    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;
    AnimData* animData;
    s32 eventFrame;
    f32 weight;
    s32 nextFrame;

    if (anim != ANIM_FLIP_SUB) {
        return -1;
    }
    eventFrame = lbl_802BCD20[jetSki->character][16];
    animData = RiderAnimSets[skeleton][anim];
    if (frame < eventFrame) {
        if (frame <= eventFrame - 5) {
            weight = 0.0f;
        } else {
            weight = 1.0f - (eventFrame - frame) / 10.0f;
        }
    } else if (frame >= eventFrame + 5) {
        weight = 0.0f;
    } else {
        weight = 1.0f - (frame - eventFrame) / 10.0f;
    }
    nextFrame = SampleAnimFrameToPoseSlot(playerId, slot, anim, frame);
    weight *= jetSki->sideSlipMaybe * lbl_802BCC68[jetSki->character];
    if (weight > 4.0f) {
        weight = 4.0f;
    } else if (weight < -4.0f) {
        weight = -4.0f;
    }
    LeanRiderPoseBySlipMaybe(jetSki, animData, slot, frame, lbl_802BCD20[jetSki->character][16], weight);
    return nextFrame;
}
