#include <dolphin.h>
#include <placeholder.h>
#include <libc/math.h>
#include <libc/string.h>
#include <wr/jetski.h>
#include <wr/rideranim.h>
#include <wr/vecmacros.h>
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
// TODO: nonmatching, about 150 wrong lines: the chest block at the top is scheduled and coloured differently
// (the original keeps oldX, the position and the up direction in f27-f31), and track takes a saved GPR above
// slot and frame (r26) where the original gives it r20, which shifts slot and frame down by one.
// No declaration position of track or i changes that, nor a numTracks local, nor the arrays declared last;
// reusing playerId for track gives the original's slot and frame registers (152 to 118), but isn't plausible.
// trackIds[i] at each use instead of track fixes slot and frame too (146) but reloads it after each call.
// In the chest block the original gives lean and k volatile registers (f10, f6) where ours gives them f31 and
// f26; locals for the position, lean and k inline, or k as a later web of t didn't fix it.
// The u8 _[16] is unexplained frame space between the declarations and trackIds: no scalar local declared
// there fills any of it.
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
    VEC3_SUB(slot->bones[2].dir, slot->bones[1].pos, slot->bones[2].pos);
    VEC3_SUB(slot->bones[5].dir, slot->bones[4].pos, slot->bones[5].pos);
    VEC3_SUB(slot->bones[1].dir, slot->bones[0].pos, slot->bones[1].pos);
    VEC3_SUB(slot->bones[4].dir, slot->bones[3].pos, slot->bones[4].pos);
    OrthonormalizeBoneFrame(&slot->bones[2]);
    OrthonormalizeBoneFrame(&slot->bones[5]);
    OrthonormalizeBoneFrame(&slot->bones[1]);
    OrthonormalizeBoneFrame(&slot->bones[4]);

    // Around the event frames, bone 7 and the legs keep part of the jetski's yaw only
    if (frame <= (eventFrame = lbl_802BCD20[jetSki->character][11])) {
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
    VEC3_SUB(slot->bones[13].dir, slot->bones[12].pos, slot->bones[13].pos);
    VEC3_SUB(slot->bones[12].dir, slot->bones[11].pos, slot->bones[12].pos);
    VEC3_SUB(slot->bones[16].dir, slot->bones[15].pos, slot->bones[16].pos);
    VEC3_SUB(slot->bones[15].dir, slot->bones[14].pos, slot->bones[15].pos);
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
// TODO: nonmatching, about 510 wrong lines, mostly registers and the scheduling of the knee block and the track
// loops. The original colours the parameters first (frame r31, slot r30, playerId r29) and jetSki last (r22);
// ours colours them in the other order. No declaration order changes that; animData as a re-read of
// RiderAnimSets[skeleton][anim] moves slot and frame to r30/r31 but reloads it in the loops, where the original
// keeps it in r23.
// k is reused for the squared distance, and the knee hint reads the bones through hip/knee/foot: both are
// needed for the original's reloads of the hip's y and z and its FPR count. hip/knee/foot declared between the
// arrays give the original's 4-byte gap there.
s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    JetSki* jetSki = &JetSkis[playerId];
    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;
    s32 fullTracks[11] = { 11, 12, 13, 14, 15, 16, 8, 9, 19, 18, 17 };
    BoneFrame* hip;
    BoneFrame* knee;
    BoneFrame* foot;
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
    f32 scale;
    f32 moveX;
    f32 moveY;
    f32 moveZ;
    s32 start;
    f32 range;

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
    hip = &slot->bones[13];
    knee = &slot->bones[12];
    foot = &slot->bones[11];
    hint0x = knee->pos.x - 0.5 * (hip->pos.x + foot->pos.x);
    hint0y = knee->pos.y - 0.5 * (hip->pos.y + foot->pos.y);
    hint0z = knee->pos.z - 0.5 * (hip->pos.z + foot->pos.z);
    lean = jetSki->sideSlipMaybe * lbl_802BCBC8[jetSki->character];
    offX = lean * jetSki->leftDir.x;
    offY = lean * jetSki->leftDir.y;
    offZ = lean * jetSki->leftDir.z;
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
    k = ex * ex + ey * ey + ez * ez;
    if (k > (DIMS.unk24 + DIMS.unk20) * (DIMS.unk24 + DIMS.unk20)) {
        k = sqrtf(k);
        scale = (DIMS.unk24 + DIMS.unk20) / k;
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
    k = ex * ex + ey * ey + ez * ez;
    if (k > (DIMS.unk24 + DIMS.unk20) * (DIMS.unk24 + DIMS.unk20)) {
        k = sqrtf(k);
        scale = (DIMS.unk24 + DIMS.unk20) / k;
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
    VEC3_SUB(slot->bones[13].dir, slot->bones[12].pos, slot->bones[13].pos);
    VEC3_SUB(slot->bones[12].dir, slot->bones[11].pos, slot->bones[12].pos);
    VEC3_SUB(slot->bones[16].dir, slot->bones[15].pos, slot->bones[16].pos);
    VEC3_SUB(slot->bones[15].dir, slot->bones[14].pos, slot->bones[15].pos);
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
    VEC3_ADD_SCALED(slot->bones[9].pos, slot->bones[8].pos, slot->bones[8].dir, DIMS.unkC + DIMS.unk8);
    VEC3_ADD_SCALED(slot->bones[10].pos, slot->bones[9].pos, slot->bones[9].dir, DIMS.unk4);
    moveX = slot->bones[7].pos.x - slot->bones[6].pos.x;
    moveY = slot->bones[7].pos.y - slot->bones[6].pos.y;
    moveZ = slot->bones[7].pos.z - slot->bones[6].pos.z;
    VEC3_SET(slot->bones[6].pos, slot->bones[7].pos);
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
    VEC3_SUB(slot->bones[2].dir, slot->bones[1].pos, slot->bones[2].pos);
    VEC3_SUB(slot->bones[5].dir, slot->bones[4].pos, slot->bones[5].pos);
    VEC3_SUB(slot->bones[1].dir, slot->bones[0].pos, slot->bones[1].pos);
    VEC3_SUB(slot->bones[4].dir, slot->bones[3].pos, slot->bones[4].pos);
    OrthonormalizeBoneFrame(&slot->bones[2]);
    OrthonormalizeBoneFrame(&slot->bones[5]);
    OrthonormalizeBoneFrame(&slot->bones[1]);
    OrthonormalizeBoneFrame(&slot->bones[4]);

    // Blend in from the handstand pose until the middle event frame, then back out to it
    if (frame >= lbl_802BCD20[jetSki->character][0] && frame <= lbl_802BCD20[jetSki->character][1]) {
        nextFrame = SampleAnimFrameToPoseSlot(playerId, handstand, ANIM_HANDSTAND, frame);
        start = lbl_802BCD20[jetSki->character][0];
        range = lbl_802BCD20[jetSki->character][1] - start;
        if (range > 0.0f) {
            BlendPoseSlotsMaybe(slot, handstand, slot, (frame - start) / range);
        }
    } else if (frame > lbl_802BCD20[jetSki->character][1] && frame <= lbl_802BCD20[jetSki->character][2]) {
        nextFrame = SampleAnimFrameToPoseSlot(playerId, handstand, ANIM_HANDSTAND, frame);
        start = lbl_802BCD20[jetSki->character][1];
        range = lbl_802BCD20[jetSki->character][2] - start;
        if (range > 0.0f) {
            BlendPoseSlotsMaybe(slot, slot, handstand, (frame - start) / range);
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
// TODO: nonmatching, 5 wrong lines: dx and e.x swap f28 and f31 (writing `k * dx` for e.x alone matches, but
// not for e.y and e.z); the order of the float declarations, a Vec for dx/dy/dz and PSVECAdd for newEnd didn't help,
// nor f32 ex/ey/ez, e.x as a later web of swing, bend, t or len, nor computing e and newEnd per component.
void BendLegForLeanMaybe(JetSki* jetSki, BoneFrame* root, BoneFrame* mid, BoneFrame* end, f32 bend, f32 t) {
    Vec newEnd;
    Vec toEnd;
    Vec toMid;
    Vec e;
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
    PAD_STACK(16);

    swing = 0.05f * (bend - 0.01f * t);
    VEC3_SUB(toEnd, end->pos, root->pos);
    VEC3_SUB(toMid, mid->pos, root->pos);
    k = PSVECDotProduct(&toMid, &toEnd);
    k = t * PSVECSquareMag(&toEnd) / k;
    VEC3_SET(dir, root->dir);
    VEC3_SET(up, root->up);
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
    e.x = k * dx;
    e.y = k * dy;
    e.z = k * dz;
    newEnd.x = toEnd.x + e.x;
    newEnd.y = toEnd.y + e.y;
    newEnd.z = toEnd.z + e.z;
    if (PSVECSquareMag(&newEnd) > PSVECSquareMag(&toEnd)) {
        return;
    }
    mid->pos.x += dx;
    mid->pos.y += dy;
    mid->pos.z += dz;
    end->pos.x += e.x;
    end->pos.y += e.y;
    end->pos.z += e.z;
}

// Moves the chest (bone 6) sideways by lean, keeping its distance to the jetski, moves the shoulders with it
// and lifts one hand, then solves the arms; near eventFrame, bone 7 and the legs keep part of the jetski's yaw
// only, and the legs are solved again.
// TODO: nonmatching, about 80 wrong lines, float and GPR registers only: the original keeps lean in f31 (ours
// f28) and rotates the other saved FPRs and r21-r25. The legs' own hip/knee/foot pointers give the original's
// copies (mr r22, r24; mr r21, r23), and the arrays declared after the scalars give its frame layout.
// In the first half the original colours lean, moveX, moveY, moveZ (f31 to f28), ours moveZ, moveX, moveY, lean.
// Reusing offX/hint/dx for the moves, new or reused locals for the chest delta of the second half, and t
// declared earlier didn't help (the chest delta as new locals declared last: 81 to 77).
void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 eventFrame, f32 lean) {
    f32 dx = slot->bones[6].pos.x - jetSki->position.x;
    f32 dy = slot->bones[6].pos.y - jetSki->position.y;
    f32 dz = slot->bones[6].pos.z - jetSki->position.z;
    s32 i;
    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    f32 dist = sqrtf(dx * dx + dy * dy + dz * dz);
    s32 track;
    BoneFrame* root;
    BoneFrame* mid;
    BoneFrame* end;
    BoneFrame* hip;
    BoneFrame* knee;
    BoneFrame* foot;
    AnimFrame* animFrame;
    s32 numTracks;
    f32 newDist;
    f32 offX;
    f32 offY;
    f32 offZ;
    f32 oldX;
    f32 oldY;
    f32 oldZ;
    f32 scale;
    f32 moveX;
    f32 moveZ;
    f32 moveY;
    f32 t;
    f32 lenSqA;
    f32 lenSqB;
    f32 weight;
    f32 hintX;
    f32 hintY;
    f32 hintZ;
    s32 trackIds[7] = { 8, 9, 10, 13, 16, 12, 15 };
    BoneFrame full;
    BoneFrame yawOnly;
    BoneFrame trackFull;
    BoneFrame trackYawOnly;
    BoneFrame full2;
    BoneFrame yawOnly2;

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
    lenSqB = lbl_805A4640.dims[skeleton].unk30 * lbl_805A4640.dims[skeleton].unk30;
    lenSqA = lbl_805A4640.dims[skeleton].unk2C * lbl_805A4640.dims[skeleton].unk2C;
    SolveTwoBoneIkMaybe(&mid->pos.x, &mid->pos.y, &mid->pos.z, root->pos.x, root->pos.y, root->pos.z, end->pos.x,
                        end->pos.y, end->pos.z, lenSqA, lenSqB, hintX, hintY, hintZ);
    VEC3_SUB(root->dir, mid->pos, root->pos);
    OrthonormalizeBoneFrame(root);
    VEC3_SUB(mid->dir, end->pos, mid->pos);
    OrthonormalizeBoneFrame(mid);
    root = &slot->bones[5];
    end = &slot->bones[3];
    mid = &slot->bones[4];
    hintX = mid->pos.x - 0.5 * (root->pos.x + end->pos.x);
    hintY = mid->pos.y - 0.5 * (root->pos.y + end->pos.y);
    hintZ = mid->pos.z - 0.5 * (root->pos.z + end->pos.z);
    SolveTwoBoneIkMaybe(&mid->pos.x, &mid->pos.y, &mid->pos.z, root->pos.x, root->pos.y, root->pos.z, end->pos.x,
                        end->pos.y, end->pos.z, lenSqA, lenSqB, hintX, hintY, hintZ);
    VEC3_SUB(root->dir, mid->pos, root->pos);
    OrthonormalizeBoneFrame(root);
    VEC3_SUB(mid->dir, end->pos, mid->pos);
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
    numTracks = jetSki->anim != ANIM_FLIP_SUB ? 7 : 5;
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
    hip = &slot->bones[13];
    knee = &slot->bones[12];
    foot = &slot->bones[11];
    lenSqA = lbl_805A4640.dims[skeleton].unk20 * lbl_805A4640.dims[skeleton].unk20;
    lenSqB = lbl_805A4640.dims[skeleton].unk24 * lbl_805A4640.dims[skeleton].unk24;
    SolveTwoBoneIkMaybe(&knee->pos.x, &knee->pos.y, &knee->pos.z, hip->pos.x, hip->pos.y, hip->pos.z, foot->pos.x,
                        foot->pos.y, foot->pos.z, lenSqA, lenSqB, hintX, hintY, hintZ);
    VEC3_SUB(hip->dir, knee->pos, hip->pos);
    OrthonormalizeBoneFrame(hip);
    VEC3_SUB(knee->dir, foot->pos, knee->pos);
    OrthonormalizeBoneFrame(knee);
    knee = &slot->bones[15];
    hintX = knee->pos.x - 0.5 * (slot->bones[16].pos.x + slot->bones[14].pos.x);
    hintY = knee->pos.y - 0.5 * (slot->bones[16].pos.y + slot->bones[14].pos.y);
    hintZ = knee->pos.z - 0.5 * (slot->bones[16].pos.z + slot->bones[14].pos.z);
    hip = &slot->bones[16];
    foot = &slot->bones[14];
    SolveTwoBoneIkMaybe(&knee->pos.x, &knee->pos.y, &knee->pos.z, hip->pos.x, hip->pos.y, hip->pos.z, foot->pos.x,
                        foot->pos.y, foot->pos.z, lenSqA, lenSqB, hintX, hintY, hintZ);
    VEC3_SUB(hip->dir, knee->pos, hip->pos);
    OrthonormalizeBoneFrame(hip);
    VEC3_SUB(knee->dir, foot->pos, knee->pos);
    OrthonormalizeBoneFrame(knee);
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
