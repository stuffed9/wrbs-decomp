#include <dolphin.h>
#include <placeholder.h>
#include <libc/math.h>
#include <libc/string.h>
#include <wr/jetski.h>
#include <wr/rideranim.h>
#include <wr/vecmacros.h>
#include <wr/wrAnim.h>
#include <wr/debugprint.h>
#include <wr/wrjetski.h>
#include <wr/wrRider.h>
#include <wr/wrRiderStuntPose.h>
#include <version.h>

// The rider's stunt poses: the animation sampled into the pose slot, then bent by the jetski's side slip
// around an event frame of the animation.

// fabsf as the inline function of MSL's math.h, as in wrRiderPose.c (LeanRiderPoseBySlipMaybe 81 to 76 wrong
// lines against our header's macro).
#undef fabsf
inline float fabsf(float f) { return __fabsf(f); }

void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 eventFrame, f32 lean);

#define DIMS RiderSkeletonDims.dims[skeleton]

// The standing stunt: the pelvis leans with the side slip and keeps less of its height along the jetski's up
// direction with the vertical sway, then the legs and arms are solved again.
// pelvisX/Y/Z hold the pelvis relative to the jetski, then its new position (`+=`), and each move is taken from the
// slot's old position right after it; the print of the lean offset is BuildHandstandPose's, and keeps offX/offY/offZ
// variables. GWRJ01's copy, an earlier version, matches with the same pelvis block
// (variants/wrRiderStuntPose/BuildStandingPose.GWRJ01.c, scored with version_diff.py --against).
// weight holds the side slip's lean, then the event frames' blend weight, as the weight of BuildBackwardsPose,
// BuildCowboyPose and BuildBulletPose holds both (`weight *= sideSlip * lean table`).
// TODO: weight's two values may be a fakematch: a weight local of its own gives f29 where the original has f30,
// unless the abdomen's moves are locals declared between it and t; only the numbering supports the reuse.
// The loop's bone is id and its track pointer is track, as in BuildHandstandPose; each of the three blends has a
// frame pointer of its own, as it has BoneFrames of its own.
// TODO: the three frame pointers and their declaration order (the last blend's first, the reverse of the
// BoneFrames) are a guess that only the registers support: the original colours id (r20) after the loop's
// track * 36 and the arm solves' length addresses, then the last blend's frame pointer (r20), the loop's (r19) and
// the first blend's (r19). One animFrame for all three leaves 12 lines of
// registers wrong, with or without a track pointer.
s32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    JetSki* jetSki = &JetSkis[playerId];
    s32 id;
    s32 i;
    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
#if VERSION >= VERSION_USA
    s32 numTracks;
    u8 _[12]; // TODO: unexplained frame space, like PAD_STACK
    s32 trackIds[7] = { BONE_CHEST, BONE_NECK, BONE_HEAD, BONE_LEFT_UPPER_ARM, BONE_RIGHT_UPPER_ARM, BONE_LEFT_FOREARM, BONE_RIGHT_FOREARM };
#else
    s32 trackIds[4] = { BONE_NECK, BONE_HEAD, BONE_LEFT_UPPER_ARM, BONE_RIGHT_UPPER_ARM };
#endif
    AnimData* animData = RiderAnimSets[skeleton][ANIM_STANDING];
    BoneFrame full;
    BoneFrame yawOnly;
#if VERSION >= VERSION_USA
    BoneFrame trackFull;
    BoneFrame trackYawOnly;
    BoneFrame full2;
    BoneFrame yawOnly2;
    AnimTrack* track;
    AnimFrame* animFrame2;
    AnimFrame* trackFrame;
#endif
    AnimFrame* animFrame;
    s32 nextFrame;
#if VERSION >= VERSION_USA
    u16 eventFrame;
#endif
    f32 pelvisX;
    f32 pelvisY;
    f32 pelvisZ;
    f32 k;
    f32 weight;
    f32 offX;
    f32 offY;
    f32 offZ;
    f32 moveX;
    f32 moveY;
    f32 moveZ;
#if VERSION >= VERSION_USA
    f32 t;
#endif

    nextFrame = SampleAnimFrameToPoseSlot(playerId, slot, anim, frame);
    pelvisX = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;
    pelvisY = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;
    pelvisZ = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;
    weight = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];
    offX = weight * jetSki->leftDir.x;
    offY = weight * jetSki->leftDir.y;
    offZ = weight * jetSki->leftDir.z;
    DEBUG_PRINT("off %f %f %f\n", (f64)offX, (f64)offY, (f64)offZ);
    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *
        (pelvisX * jetSki->upDir.x + pelvisY * jetSki->upDir.y + pelvisZ * jetSki->upDir.z);
    pelvisX += offX + (jetSki->position.x + k * jetSki->upDir.x);
    moveX = pelvisX - slot->bones[BONE_PELVIS].pos.x;
    pelvisY += offY + (jetSki->position.y + k * jetSki->upDir.y);
    moveY = pelvisY - slot->bones[BONE_PELVIS].pos.y;
    pelvisZ += offZ + (jetSki->position.z + k * jetSki->upDir.z);
    moveZ = pelvisZ - slot->bones[BONE_PELVIS].pos.z;
    slot->bones[BONE_PELVIS].pos.x = pelvisX;
    slot->bones[BONE_PELVIS].pos.y = pelvisY;
    slot->bones[BONE_PELVIS].pos.z = pelvisZ;
    slot->bones[BONE_ABDOMEN].pos.x = pelvisX;
    slot->bones[BONE_ABDOMEN].pos.y = pelvisY;
    slot->bones[BONE_ABDOMEN].pos.z = pelvisZ;
    slot->bones[BONE_LEFT_THIGH].pos.x += moveX;
    slot->bones[BONE_LEFT_THIGH].pos.y += moveY;
    slot->bones[BONE_LEFT_THIGH].pos.z += moveZ;
    slot->bones[BONE_RIGHT_THIGH].pos.x += moveX;
    slot->bones[BONE_RIGHT_THIGH].pos.y += moveY;
    slot->bones[BONE_RIGHT_THIGH].pos.z += moveZ;

    // The legs, bent towards the up direction of the thighs
    SolveTwoBoneIkMaybe(&slot->bones[BONE_LEFT_SHIN].pos.x, &slot->bones[BONE_LEFT_SHIN].pos.y, &slot->bones[BONE_LEFT_SHIN].pos.z, slot->bones[BONE_LEFT_THIGH].pos.x,
                        slot->bones[BONE_LEFT_THIGH].pos.y, slot->bones[BONE_LEFT_THIGH].pos.z, slot->bones[BONE_LEFT_FOOT].pos.x, slot->bones[BONE_LEFT_FOOT].pos.y,
                        slot->bones[BONE_LEFT_FOOT].pos.z, DIMS.thighLength * DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, slot->bones[BONE_LEFT_THIGH].up.x,
                        slot->bones[BONE_LEFT_THIGH].up.y, slot->bones[BONE_LEFT_THIGH].up.z);
    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_SHIN].pos.x, &slot->bones[BONE_RIGHT_SHIN].pos.y, &slot->bones[BONE_RIGHT_SHIN].pos.z, slot->bones[BONE_RIGHT_THIGH].pos.x,
                        slot->bones[BONE_RIGHT_THIGH].pos.y, slot->bones[BONE_RIGHT_THIGH].pos.z, slot->bones[BONE_RIGHT_FOOT].pos.x, slot->bones[BONE_RIGHT_FOOT].pos.y,
                        slot->bones[BONE_RIGHT_FOOT].pos.z, DIMS.thighLength * DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, slot->bones[BONE_RIGHT_THIGH].up.x,
                        slot->bones[BONE_RIGHT_THIGH].up.y, slot->bones[BONE_RIGHT_THIGH].up.z);
    VEC3_SUB(slot->bones[BONE_LEFT_THIGH].dir, slot->bones[BONE_LEFT_SHIN].pos, slot->bones[BONE_LEFT_THIGH].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_THIGH].dir, slot->bones[BONE_RIGHT_SHIN].pos, slot->bones[BONE_RIGHT_THIGH].pos);
    VEC3_SUB(slot->bones[BONE_LEFT_SHIN].dir, slot->bones[BONE_LEFT_FOOT].pos, slot->bones[BONE_LEFT_SHIN].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_SHIN].dir, slot->bones[BONE_RIGHT_FOOT].pos, slot->bones[BONE_RIGHT_SHIN].pos);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_THIGH]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_THIGH]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_SHIN]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_SHIN]);

#if VERSION >= VERSION_USA
    // Around the event frames, the abdomen and the upper body keep part of the jetski's yaw only
    if (frame <= (eventFrame = RiderAnimEventFrames[jetSki->character][11])) {
        eventFrame = RiderAnimEventFrames[jetSki->character][10];
    }
    t = fabsf(eventFrame - frame) / 7.0f;
    weight = 0.75f * (1.0f - t);
    if (t <= 1.0f && animData->tracks[BONE_ABDOMEN] != NULL) {
        animFrame = &animData->tracks[BONE_ABDOMEN]->frames[frame];
        JetSkiLocalToWorldForAnimation(jetSki, animFrame, &full);
        AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &yawOnly);
        LerpBoneFrame(&slot->bones[BONE_ABDOMEN], &full, &yawOnly, weight);
    }
    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;
    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;
    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;
    slot->bones[BONE_ABDOMEN].pos.x += moveX;
    slot->bones[BONE_ABDOMEN].pos.y += moveY;
    slot->bones[BONE_ABDOMEN].pos.z += moveZ;
    numTracks = 5;
    for (i = 0; i < numTracks; i++) {
        id = trackIds[i];
        if (t <= 1.0f && (track = animData->tracks[id]) != NULL) {
            trackFrame = &track->frames[frame];
            JetSkiLocalToWorldForAnimation(jetSki, trackFrame, &trackFull);
            AnimFrameLocalToWorldYawOnly(jetSki, trackFrame, &trackYawOnly);
            AnimFrameLocalToWorldYawOnly(jetSki, trackFrame, &slot->bones[id]);
            LerpBoneFrame(&slot->bones[id], &trackFull, &trackYawOnly, weight);
        }
        slot->bones[id].pos.x += moveX;
        slot->bones[id].pos.y += moveY;
        slot->bones[id].pos.z += moveZ;
    }
    if (t <= 1.0f && animData->tracks[BONE_ABDOMEN] != NULL) {
        animFrame2 = &animData->tracks[BONE_ABDOMEN]->frames[frame];
        JetSkiLocalToWorldForAnimation(jetSki, animFrame2, &full2);
        AnimFrameLocalToWorldYawOnly(jetSki, animFrame2, &yawOnly2);
        LerpBoneFrame(&slot->bones[BONE_ABDOMEN], &full2, &yawOnly2, 0.5f * weight);
    }
#else
    // The upper body keeps the jetski's yaw only, on the abdomen
    animFrame = &animData->tracks[BONE_CHEST]->frames[frame];
    AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &slot->bones[BONE_CHEST]);
    moveX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_ABDOMEN].dir.x * DIMS.abdomenLength - slot->bones[BONE_CHEST].pos.x;
    moveY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_ABDOMEN].dir.y * DIMS.abdomenLength - slot->bones[BONE_CHEST].pos.y;
    moveZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_ABDOMEN].dir.z * DIMS.abdomenLength - slot->bones[BONE_CHEST].pos.z;
    slot->bones[BONE_CHEST].pos.x += moveX;
    slot->bones[BONE_CHEST].pos.y += moveY;
    slot->bones[BONE_CHEST].pos.z += moveZ;
    for (i = 0; i < 4; i++) {
        id = trackIds[i];
        animFrame = &animData->tracks[id]->frames[frame];
        AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &slot->bones[id]);
        slot->bones[id].pos.x += moveX;
        slot->bones[id].pos.y += moveY;
        slot->bones[id].pos.z += moveZ;
    }
    if (animData->tracks[BONE_ABDOMEN] != NULL) {
        animFrame = &animData->tracks[BONE_ABDOMEN]->frames[frame];
        JetSkiLocalToWorldForAnimation(jetSki, animFrame, &full);
        AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &yawOnly);
        LerpBoneFrame(&slot->bones[BONE_ABDOMEN], &full, &yawOnly, 0.5f);
    }
#endif

    // The arms, bent away from the up direction of the upper arms
    SolveTwoBoneIkMaybe(&slot->bones[BONE_LEFT_FOREARM].pos.x, &slot->bones[BONE_LEFT_FOREARM].pos.y, &slot->bones[BONE_LEFT_FOREARM].pos.z, slot->bones[BONE_LEFT_UPPER_ARM].pos.x,
                        slot->bones[BONE_LEFT_UPPER_ARM].pos.y, slot->bones[BONE_LEFT_UPPER_ARM].pos.z, slot->bones[BONE_LEFT_HAND].pos.x, slot->bones[BONE_LEFT_HAND].pos.y,
                        slot->bones[BONE_LEFT_HAND].pos.z, DIMS.upperArmLength * DIMS.upperArmLength, DIMS.forearmLength * DIMS.forearmLength, -slot->bones[BONE_LEFT_UPPER_ARM].up.x,
                        -slot->bones[BONE_LEFT_UPPER_ARM].up.y, -slot->bones[BONE_LEFT_UPPER_ARM].up.z);
    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_FOREARM].pos.x, &slot->bones[BONE_RIGHT_FOREARM].pos.y, &slot->bones[BONE_RIGHT_FOREARM].pos.z, slot->bones[BONE_RIGHT_UPPER_ARM].pos.x,
                        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y, slot->bones[BONE_RIGHT_UPPER_ARM].pos.z, slot->bones[BONE_RIGHT_HAND].pos.x, slot->bones[BONE_RIGHT_HAND].pos.y,
                        slot->bones[BONE_RIGHT_HAND].pos.z, DIMS.upperArmLength * DIMS.upperArmLength, DIMS.forearmLength * DIMS.forearmLength, -slot->bones[BONE_RIGHT_UPPER_ARM].up.x,
                        -slot->bones[BONE_RIGHT_UPPER_ARM].up.y, -slot->bones[BONE_RIGHT_UPPER_ARM].up.z);
    VEC3_SUB(slot->bones[BONE_LEFT_UPPER_ARM].dir, slot->bones[BONE_LEFT_FOREARM].pos, slot->bones[BONE_LEFT_UPPER_ARM].pos);
    VEC3_SUB(slot->bones[BONE_LEFT_FOREARM].dir, slot->bones[BONE_LEFT_HAND].pos, slot->bones[BONE_LEFT_FOREARM].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_UPPER_ARM].dir, slot->bones[BONE_RIGHT_FOREARM].pos, slot->bones[BONE_RIGHT_UPPER_ARM].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_FOREARM].dir, slot->bones[BONE_RIGHT_HAND].pos, slot->bones[BONE_RIGHT_FOREARM].pos);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_UPPER_ARM]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_FOREARM]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_UPPER_ARM]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_FOREARM]);
    if (frame == RiderAnimEventFrames[jetSki->character][11]) {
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
    eventFrame = RiderAnimEventFrames[jetSki->character][4];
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
    weight *= jetSki->sideSlipMaybe * BackwardsSlipLean[jetSki->character];
    LeanRiderPoseBySlipMaybe(jetSki, animData, slot, frame, RiderAnimEventFrames[jetSki->character][4], weight);
    jetSki->riderJoints[JOINT_PELVIS].mode = 1;
    return nextFrame;
}

// The handstand pose blended in and out around the handstand event frames
BoneFrame HandstandPoseBones[20];
PoseSlot HandstandPoseSlot = { 20, HandstandPoseBones };

// The handstand: between its first and last event frames, the jetski's tracks are sampled, the elbows lean with
// the side slip and the vertical sway, and the arms, the spine and the legs are solved again.
// Then it blends in and out of the plain handstand pose.
// skeleton is read before the track arrays are filled, and jetSki is declared after handstand and animData: the
// original numbers jetSki's register below theirs, so the arrays and dist are declared in a block after the read.
// The print of the lean offset keeps offX a variable: without it the IR's expression propagation moves
// `lean * jetSki->leftDir.x` into the left elbow's x and makes it a CSE temp that takes offX's register.
// The elbow is stored inside the expressions for ex, ey and ez, as BuildHoldOnPose stores its steering base, which
// cuts the scheduler's block where the original's is (accepted by the user, 2026-12-11).
s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    s32 skeleton;
    PoseSlot* handstand = &HandstandPoseSlot;
    AnimData* animData;
    JetSki* jetSki = &JetSkis[playerId];
    BoneFrame* shoulder;
    BoneFrame* elbow;
    BoneFrame* hand;
    AnimTrack* track;
    AnimFrame* animFrame;
    s32 nextFrame;
    s32 i;
    s32 id;
    f32 dx;
    f32 k;
    f32 dy;
    f32 dz;
    f32 rdx;
    f32 rk;
    f32 rdy;
    f32 rdz;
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
    f32 ex;
    f32 ey;
    f32 ez;
    f32 scale;
    f32 moveX;
    f32 moveY;
    f32 moveZ;
    s32 start;
    f32 range;

    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;
    {
        s32 fullTracks[11] = { BONE_LEFT_HAND, BONE_LEFT_FOREARM, BONE_LEFT_UPPER_ARM, BONE_RIGHT_HAND,
                               BONE_RIGHT_FOREARM, BONE_RIGHT_UPPER_ARM, BONE_CHEST, BONE_NECK,
                               BONE_JETSKI, BONE_STEERING_COLUMN, BONE_HANDLEBAR };
        f32 dist;
        s32 yawOnlyTracks[9] = { BONE_LEFT_FOOT, BONE_LEFT_SHIN, BONE_LEFT_THIGH, BONE_RIGHT_FOOT, BONE_RIGHT_SHIN,
                                 BONE_RIGHT_THIGH, BONE_PELVIS, BONE_ABDOMEN, BONE_HEAD };

        if (anim >= 26) {
            return -1;
        }
        animData = RiderAnimSets[skeleton][anim];
        if (frame < RiderAnimEventFrames[jetSki->character][0] || frame > RiderAnimEventFrames[jetSki->character][2]) {
            return SampleAnimFrameToPoseSlot(playerId, slot, anim, frame);
        }
        for (i = 0; i < 11; i++) {
            id = fullTracks[i];
            track = animData->tracks[id];
            if (track != NULL) {
                animFrame = &track->frames[frame];
                JetSkiLocalToWorldForAnimation(jetSki, animFrame, &slot->bones[id]);
            }
        }
        for (i = 0; i < 9; i++) {
            id = yawOnlyTracks[i];
            track = animData->tracks[id];
            if (track != NULL) {
                animFrame = &track->frames[frame];
                AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &slot->bones[id]);
            }
        }
        nextFrame = frame + 1;
        if (nextFrame >= animData->tracks[0]->numFrames) {
            nextFrame = -1;
        }

        // The elbows lean with the side slip, and lose their height along the jetski's up direction as the
        // vertical sway drops; they stay within reach of the hands
        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;
        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;
        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;
        shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];
        elbow = &slot->bones[BONE_LEFT_FOREARM];
        hand = &slot->bones[BONE_LEFT_HAND];
        hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);
        hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);
        hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);
        shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];
        elbow = &slot->bones[BONE_RIGHT_FOREARM];
        hand = &slot->bones[BONE_RIGHT_HAND];
        hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);
        hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);
        hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);
        lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];
        offX = lean * jetSki->leftDir.x;
        offY = lean * jetSki->leftDir.y;
        offZ = lean * jetSki->leftDir.z;
        DEBUG_PRINT("off %f %f %f\n", (f64)offX, (f64)offY, (f64)offZ);
        k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);
        ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;
        ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;
        ez = (slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + k * jetSki->upDir.z)) - slot->bones[BONE_LEFT_HAND].pos.z;
        if (ex * ex + ey * ey + ez * ez > (DIMS.forearmLength + DIMS.upperArmLength) * (DIMS.forearmLength + DIMS.upperArmLength)) {
            dist = sqrtf(ex * ex + ey * ey + ez * ez);
            scale = (DIMS.forearmLength + DIMS.upperArmLength) / dist;
            slot->bones[BONE_LEFT_FOREARM].pos.x = slot->bones[BONE_LEFT_HAND].pos.x + scale * ex;
            slot->bones[BONE_LEFT_FOREARM].pos.y = slot->bones[BONE_LEFT_HAND].pos.y + scale * ey;
            slot->bones[BONE_LEFT_FOREARM].pos.z = slot->bones[BONE_LEFT_HAND].pos.z + scale * ez;
        }
        rdx = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - jetSki->position.x;
        rdy = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - jetSki->position.y;
        rdz = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - jetSki->position.z;
        rk = (jetSki->riderVertSwayRatio - 1.0f) * (rdx * jetSki->upDir.x + rdy * jetSki->upDir.y + rdz * jetSki->upDir.z);
        ex = (slot->bones[BONE_RIGHT_FOREARM].pos.x = offX + (jetSki->position.x + rdx + rk * jetSki->upDir.x)) - slot->bones[BONE_RIGHT_HAND].pos.x;
        ey = (slot->bones[BONE_RIGHT_FOREARM].pos.y = offY + (jetSki->position.y + rdy + rk * jetSki->upDir.y)) - slot->bones[BONE_RIGHT_HAND].pos.y;
        ez = (slot->bones[BONE_RIGHT_FOREARM].pos.z = offZ + (jetSki->position.z + rdz + rk * jetSki->upDir.z)) - slot->bones[BONE_RIGHT_HAND].pos.z;
        if (ex * ex + ey * ey + ez * ez > (DIMS.forearmLength + DIMS.upperArmLength) * (DIMS.forearmLength + DIMS.upperArmLength)) {
            dist = sqrtf(ex * ex + ey * ey + ez * ez);
            scale = (DIMS.forearmLength + DIMS.upperArmLength) / dist;
            slot->bones[BONE_RIGHT_FOREARM].pos.x = slot->bones[BONE_RIGHT_HAND].pos.x + scale * ex;
            slot->bones[BONE_RIGHT_FOREARM].pos.y = slot->bones[BONE_RIGHT_HAND].pos.y + scale * ey;
            slot->bones[BONE_RIGHT_FOREARM].pos.z = slot->bones[BONE_RIGHT_HAND].pos.z + scale * ez;
        }
    }

    // The shoulders follow the elbows halfway
    moveX = 0.5f * (slot->bones[BONE_RIGHT_FOREARM].pos.x + (slot->bones[BONE_LEFT_FOREARM].pos.x - slot->bones[BONE_LEFT_UPPER_ARM].pos.x) - slot->bones[BONE_RIGHT_UPPER_ARM].pos.x);
    moveY = 0.5f * (slot->bones[BONE_RIGHT_FOREARM].pos.y + (slot->bones[BONE_LEFT_FOREARM].pos.y - slot->bones[BONE_LEFT_UPPER_ARM].pos.y) - slot->bones[BONE_RIGHT_UPPER_ARM].pos.y);
    moveZ = 0.5f * (slot->bones[BONE_RIGHT_FOREARM].pos.z + (slot->bones[BONE_LEFT_FOREARM].pos.z - slot->bones[BONE_LEFT_UPPER_ARM].pos.z) - slot->bones[BONE_RIGHT_UPPER_ARM].pos.z);
    slot->bones[BONE_LEFT_UPPER_ARM].pos.x += moveX;
    slot->bones[BONE_LEFT_UPPER_ARM].pos.y += moveY;
    slot->bones[BONE_LEFT_UPPER_ARM].pos.z += moveZ;
    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x += moveX;
    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y += moveY;
    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z += moveZ;
    SolveTwoBoneIkMaybe(&slot->bones[BONE_LEFT_FOREARM].pos.x, &slot->bones[BONE_LEFT_FOREARM].pos.y, &slot->bones[BONE_LEFT_FOREARM].pos.z, slot->bones[BONE_LEFT_UPPER_ARM].pos.x,
                        slot->bones[BONE_LEFT_UPPER_ARM].pos.y, slot->bones[BONE_LEFT_UPPER_ARM].pos.z, slot->bones[BONE_LEFT_HAND].pos.x, slot->bones[BONE_LEFT_HAND].pos.y,
                        slot->bones[BONE_LEFT_HAND].pos.z, DIMS.upperArmLength * DIMS.upperArmLength, DIMS.forearmLength * DIMS.forearmLength, hint0x, hint0y, hint0z);
    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_FOREARM].pos.x, &slot->bones[BONE_RIGHT_FOREARM].pos.y, &slot->bones[BONE_RIGHT_FOREARM].pos.z, slot->bones[BONE_RIGHT_UPPER_ARM].pos.x,
                        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y, slot->bones[BONE_RIGHT_UPPER_ARM].pos.z, slot->bones[BONE_RIGHT_HAND].pos.x, slot->bones[BONE_RIGHT_HAND].pos.y,
                        slot->bones[BONE_RIGHT_HAND].pos.z, DIMS.upperArmLength * DIMS.upperArmLength, DIMS.forearmLength * DIMS.forearmLength, hint1x, hint1y, hint1z);
    VEC3_SUB(slot->bones[BONE_LEFT_UPPER_ARM].dir, slot->bones[BONE_LEFT_FOREARM].pos, slot->bones[BONE_LEFT_UPPER_ARM].pos);
    VEC3_SUB(slot->bones[BONE_LEFT_FOREARM].dir, slot->bones[BONE_LEFT_HAND].pos, slot->bones[BONE_LEFT_FOREARM].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_UPPER_ARM].dir, slot->bones[BONE_RIGHT_FOREARM].pos, slot->bones[BONE_RIGHT_UPPER_ARM].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_FOREARM].dir, slot->bones[BONE_RIGHT_HAND].pos, slot->bones[BONE_RIGHT_FOREARM].pos);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_UPPER_ARM]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_FOREARM]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_UPPER_ARM]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_FOREARM]);

    // The spine is rebuilt from the chest, and the pelvis follows it
    slot->bones[BONE_CHEST].pos.x += moveX;
    slot->bones[BONE_CHEST].pos.y += moveY;
    slot->bones[BONE_CHEST].pos.z += moveZ;
    slot->bones[BONE_ABDOMEN].pos.x = slot->bones[BONE_CHEST].pos.x - slot->bones[BONE_ABDOMEN].dir.x * DIMS.abdomenLength;
    slot->bones[BONE_ABDOMEN].pos.y = slot->bones[BONE_CHEST].pos.y - slot->bones[BONE_ABDOMEN].dir.y * DIMS.abdomenLength;
    slot->bones[BONE_ABDOMEN].pos.z = slot->bones[BONE_CHEST].pos.z - slot->bones[BONE_ABDOMEN].dir.z * DIMS.abdomenLength;
    VEC3_ADD_SCALED(slot->bones[BONE_NECK].pos, slot->bones[BONE_CHEST].pos, slot->bones[BONE_CHEST].dir, DIMS.chestToShoulderLine + DIMS.shoulderLineToNeck);
    VEC3_ADD_SCALED(slot->bones[BONE_HEAD].pos, slot->bones[BONE_NECK].pos, slot->bones[BONE_NECK].dir, DIMS.neckLength);
    moveX = slot->bones[BONE_ABDOMEN].pos.x - slot->bones[BONE_PELVIS].pos.x;
    moveY = slot->bones[BONE_ABDOMEN].pos.y - slot->bones[BONE_PELVIS].pos.y;
    moveZ = slot->bones[BONE_ABDOMEN].pos.z - slot->bones[BONE_PELVIS].pos.z;
    VEC3_SET(slot->bones[BONE_PELVIS].pos, slot->bones[BONE_ABDOMEN].pos);
    slot->bones[BONE_LEFT_THIGH].pos.x += moveX;
    slot->bones[BONE_LEFT_THIGH].pos.y += moveY;
    slot->bones[BONE_LEFT_THIGH].pos.z += moveZ;
    slot->bones[BONE_RIGHT_THIGH].pos.x += moveX;
    slot->bones[BONE_RIGHT_THIGH].pos.y += moveY;
    slot->bones[BONE_RIGHT_THIGH].pos.z += moveZ;

    // The feet move with the pelvis, with less height along the jetski's up direction
    dx = slot->bones[BONE_LEFT_FOOT].pos.x + moveX - jetSki->position.x;
    dy = slot->bones[BONE_LEFT_FOOT].pos.y + moveY - jetSki->position.y;
    dz = slot->bones[BONE_LEFT_FOOT].pos.z + moveZ - jetSki->position.z;
    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *
        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);
    slot->bones[BONE_LEFT_FOOT].pos.x = dx + jetSki->position.x + k * jetSki->upDir.x;
    slot->bones[BONE_LEFT_FOOT].pos.y = dy + jetSki->position.y + k * jetSki->upDir.y;
    slot->bones[BONE_LEFT_FOOT].pos.z = dz + jetSki->position.z + k * jetSki->upDir.z;
    dx = slot->bones[BONE_RIGHT_FOOT].pos.x + moveX - jetSki->position.x;
    dy = slot->bones[BONE_RIGHT_FOOT].pos.y + moveY - jetSki->position.y;
    dz = slot->bones[BONE_RIGHT_FOOT].pos.z + moveZ - jetSki->position.z;
    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *
        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);
    slot->bones[BONE_RIGHT_FOOT].pos.x = dx + jetSki->position.x + k * jetSki->upDir.x;
    slot->bones[BONE_RIGHT_FOOT].pos.y = dy + jetSki->position.y + k * jetSki->upDir.y;
    slot->bones[BONE_RIGHT_FOOT].pos.z = dz + jetSki->position.z + k * jetSki->upDir.z;
    SolveTwoBoneIkMaybe(&slot->bones[BONE_LEFT_SHIN].pos.x, &slot->bones[BONE_LEFT_SHIN].pos.y, &slot->bones[BONE_LEFT_SHIN].pos.z, slot->bones[BONE_LEFT_THIGH].pos.x,
                        slot->bones[BONE_LEFT_THIGH].pos.y, slot->bones[BONE_LEFT_THIGH].pos.z, slot->bones[BONE_LEFT_FOOT].pos.x, slot->bones[BONE_LEFT_FOOT].pos.y,
                        slot->bones[BONE_LEFT_FOOT].pos.z, DIMS.thighLength * DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, slot->bones[BONE_LEFT_THIGH].up.x,
                        slot->bones[BONE_LEFT_THIGH].up.y, slot->bones[BONE_LEFT_THIGH].up.z);
    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_SHIN].pos.x, &slot->bones[BONE_RIGHT_SHIN].pos.y, &slot->bones[BONE_RIGHT_SHIN].pos.z, slot->bones[BONE_RIGHT_THIGH].pos.x,
                        slot->bones[BONE_RIGHT_THIGH].pos.y, slot->bones[BONE_RIGHT_THIGH].pos.z, slot->bones[BONE_RIGHT_FOOT].pos.x, slot->bones[BONE_RIGHT_FOOT].pos.y,
                        slot->bones[BONE_RIGHT_FOOT].pos.z, DIMS.thighLength * DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, slot->bones[BONE_RIGHT_THIGH].up.x,
                        slot->bones[BONE_RIGHT_THIGH].up.y, slot->bones[BONE_RIGHT_THIGH].up.z);
    VEC3_SUB(slot->bones[BONE_LEFT_THIGH].dir, slot->bones[BONE_LEFT_SHIN].pos, slot->bones[BONE_LEFT_THIGH].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_THIGH].dir, slot->bones[BONE_RIGHT_SHIN].pos, slot->bones[BONE_RIGHT_THIGH].pos);
    VEC3_SUB(slot->bones[BONE_LEFT_SHIN].dir, slot->bones[BONE_LEFT_FOOT].pos, slot->bones[BONE_LEFT_SHIN].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_SHIN].dir, slot->bones[BONE_RIGHT_FOOT].pos, slot->bones[BONE_RIGHT_SHIN].pos);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_THIGH]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_THIGH]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_SHIN]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_SHIN]);

    // Blend in from the handstand pose until the middle event frame, then back out to it
    if (frame >= RiderAnimEventFrames[jetSki->character][0] && frame <= RiderAnimEventFrames[jetSki->character][1]) {
        nextFrame = SampleAnimFrameToPoseSlot(playerId, handstand, ANIM_HANDSTAND, frame);
        start = RiderAnimEventFrames[jetSki->character][0];
        range = RiderAnimEventFrames[jetSki->character][1] - start;
        if (range > 0.0f) {
            BlendPoseSlotsMaybe(slot, handstand, slot, (frame - start) / range);
        }
    } else if (frame > RiderAnimEventFrames[jetSki->character][1] && frame <= RiderAnimEventFrames[jetSki->character][2]) {
        nextFrame = SampleAnimFrameToPoseSlot(playerId, handstand, ANIM_HANDSTAND, frame);
        start = RiderAnimEventFrames[jetSki->character][1];
        range = RiderAnimEventFrames[jetSki->character][2] - start;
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
    eventFrame = RiderAnimEventFrames[jetSki->character][14];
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
    weight *= jetSki->sideSlipMaybe * CowboySlipLean[jetSki->character];
    if (weight > 4.0f) {
        weight = 4.0f;
    } else if (weight < -4.0f) {
        weight = -4.0f;
    }
    LeanRiderPoseBySlipMaybe(jetSki, animData, slot, frame, RiderAnimEventFrames[jetSki->character][14], weight);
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
    eventFrame = RiderAnimEventFrames[jetSki->character][15];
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
    weight *= jetSki->sideSlipMaybe * BulletSlipLean[jetSki->character];
    if (weight > 5.0f) {
        weight = 5.0f;
    } else if (weight < -5.0f) {
        weight = -5.0f;
    }
    LeanRiderPoseBySlipMaybe(jetSki, animData, slot, frame, RiderAnimEventFrames[jetSki->character][15], weight);
    jetSki->riderJoints[JOINT_SPINE].mode = 1;
    jetSki->riderJoints[JOINT_PELVIS].mode = 1;
    return nextFrame;
}

// Swings the knee (mid) of a leg sideways by bend, and moves the foot (end) with it as long as the leg doesn't
// get longer.
// TODO: may be a fakematch (accepted by the user, 2026-12-10): the foot print matches (5 wrong lines to 0, registers only), but it spells the offset
// `k * dx` where `e.x` was just set (`end->pos.x + e.x` gives 9), and it prints x alone (y or z too give 9 to 20).
// It must read dx inside a larger expression right after `e.x = k * dx;`: `-(k * dx)`, `(double)(k * dx)` or
// `(k * dx) * (k * dx)` match too, a bare `k * dx` gives 20, and before the e.x line 67.
// Without it, dx and e.x swap f28 and f31: the original makes e.x's CSE temp first and dx's after dz's.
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
    len = RiderSkeletonDims.dims[skeleton].thighLength;
    dx = (root->pos.x + newDir.x * len) - mid->pos.x;
    dy = (root->pos.y + newDir.y * len) - mid->pos.y;
    dz = (root->pos.z + newDir.z * len) - mid->pos.z;
    e.x = k * dx;
    DEBUG_PRINT("foot x %f\n", end->pos.x + k * dx);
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

// Moves the pelvis sideways by lean, keeping its distance to the jetski, moves the hips with it and lifts one
// foot, then solves the legs; near eventFrame, the abdomen and the upper body keep part of the jetski's yaw
// only, and the arms are solved again.
void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 eventFrame, f32 lean) {
    f32 dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;
    f32 dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;
    f32 dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;
    s32 i;
    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    f32 dist = sqrtf(dx * dx + dy * dy + dz * dz);
    s32 track;
    BoneFrame* root;
    BoneFrame* mid;
    BoneFrame* end;
    BoneFrame* shoulder;
    BoneFrame* elbow;
    BoneFrame* hand;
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
    f32 moveZ;
    f32 moveY;
    f32 moveX;
    f32 t;
    f32 shinLenSq;
    f32 thighLenSq;
    f32 upperArmLenSq;
    f32 forearmLenSq;
    f32 hintX;
    f32 hintY;
    f32 hintZ;
    s32 trackIds[7] = { BONE_CHEST, BONE_NECK, BONE_HEAD, BONE_LEFT_UPPER_ARM, BONE_RIGHT_UPPER_ARM, BONE_LEFT_FOREARM, BONE_RIGHT_FOREARM };
    BoneFrame full;
    BoneFrame yawOnly;
    BoneFrame trackFull;
    BoneFrame trackYawOnly;
    BoneFrame full2;
    BoneFrame yawOnly2;

    offX = lean * jetSki->leftDir.x;
    offY = lean * jetSki->leftDir.y;
    offZ = lean * jetSki->leftDir.z;
    oldX = slot->bones[BONE_PELVIS].pos.x;
    oldY = slot->bones[BONE_PELVIS].pos.y;
    oldZ = slot->bones[BONE_PELVIS].pos.z;
    slot->bones[BONE_PELVIS].pos.x += offX;
    slot->bones[BONE_PELVIS].pos.y += offY;
    slot->bones[BONE_PELVIS].pos.z += offZ;
    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;
    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;
    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;
    newDist = sqrtf(dx * dx + dy * dy + dz * dz);
    scale = dist / newDist;
    slot->bones[BONE_PELVIS].pos.x = jetSki->position.x + dx * scale;
    slot->bones[BONE_PELVIS].pos.y = jetSki->position.y + dy * scale;
    slot->bones[BONE_PELVIS].pos.z = jetSki->position.z + dz * scale;
    moveX = slot->bones[BONE_PELVIS].pos.x - oldX;
    moveY = slot->bones[BONE_PELVIS].pos.y - oldY;
    moveZ = slot->bones[BONE_PELVIS].pos.z - oldZ;
    if (jetSki->anim == ANIM_BACKWARDS && jetSki->animFrame >= RiderAnimEventFrames[jetSki->character][4] - 5 &&
        jetSki->animFrame <= RiderAnimEventFrames[jetSki->character][4] + 5) {
        dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;
        dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;
        dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;
        // TODO: the negative lean pushes the pelvis out instead of pulling it in (maybe a bug)
        if (lean > 0.01f) {
            scale = 1.0 - 0.005 * (lean - 0.01f);
        } else if (lean < -0.01f) {
            scale = 1.0 - 0.005 * (0.01f + lean);
        } else {
            scale = 1.0f;
        }
        slot->bones[BONE_PELVIS].pos.x = jetSki->position.x + dx * scale;
        slot->bones[BONE_PELVIS].pos.y = jetSki->position.y + dy * scale;
        slot->bones[BONE_PELVIS].pos.z = jetSki->position.z + dz * scale;
        moveX = slot->bones[BONE_PELVIS].pos.x - oldX;
        moveY = slot->bones[BONE_PELVIS].pos.y - oldY;
        moveZ = slot->bones[BONE_PELVIS].pos.z - oldZ;
        if (lean > 0.01f) {
            BendLegForLeanMaybe(jetSki, &slot->bones[BONE_LEFT_THIGH], &slot->bones[BONE_LEFT_SHIN], &slot->bones[BONE_LEFT_FOOT], lean, 1.0f);
        }
        if (lean < -0.01f) {
            BendLegForLeanMaybe(jetSki, &slot->bones[BONE_RIGHT_THIGH], &slot->bones[BONE_RIGHT_SHIN], &slot->bones[BONE_RIGHT_FOOT], lean, -1.0f);
        }
    }
    slot->bones[BONE_LEFT_THIGH].pos.x += moveX;
    slot->bones[BONE_LEFT_THIGH].pos.y += moveY;
    slot->bones[BONE_LEFT_THIGH].pos.z += moveZ;
    slot->bones[BONE_RIGHT_THIGH].pos.x += moveX;
    slot->bones[BONE_RIGHT_THIGH].pos.y += moveY;
    slot->bones[BONE_RIGHT_THIGH].pos.z += moveZ;
    if (lean < 0.0f) {
        slot->bones[BONE_RIGHT_FOOT].pos.x -= lean * jetSki->upDir.x;
        slot->bones[BONE_RIGHT_FOOT].pos.y -= lean * jetSki->upDir.y;
        slot->bones[BONE_RIGHT_FOOT].pos.z -= lean * jetSki->upDir.z;
    } else {
        slot->bones[BONE_LEFT_FOOT].pos.x += lean * jetSki->upDir.x;
        slot->bones[BONE_LEFT_FOOT].pos.y += lean * jetSki->upDir.y;
        slot->bones[BONE_LEFT_FOOT].pos.z += lean * jetSki->upDir.z;
    }

    // The legs
    root = &slot->bones[BONE_LEFT_THIGH];
    mid = &slot->bones[BONE_LEFT_SHIN];
    end = &slot->bones[BONE_LEFT_FOOT];
    hintX = mid->pos.x - 0.5 * (root->pos.x + end->pos.x);
    hintY = mid->pos.y - 0.5 * (root->pos.y + end->pos.y);
    hintZ = mid->pos.z - 0.5 * (root->pos.z + end->pos.z);
    shinLenSq = RiderSkeletonDims.dims[skeleton].shinLength * RiderSkeletonDims.dims[skeleton].shinLength;
    thighLenSq = RiderSkeletonDims.dims[skeleton].thighLength * RiderSkeletonDims.dims[skeleton].thighLength;
    SolveTwoBoneIkMaybe(&mid->pos.x, &mid->pos.y, &mid->pos.z, root->pos.x, root->pos.y, root->pos.z, end->pos.x,
                        end->pos.y, end->pos.z, thighLenSq, shinLenSq, hintX, hintY, hintZ);
    VEC3_SUB(root->dir, mid->pos, root->pos);
    OrthonormalizeBoneFrame(root);
    VEC3_SUB(mid->dir, end->pos, mid->pos);
    OrthonormalizeBoneFrame(mid);
    root = &slot->bones[BONE_RIGHT_THIGH];
    mid = &slot->bones[BONE_RIGHT_SHIN];
    end = &slot->bones[BONE_RIGHT_FOOT];
    hintX = mid->pos.x - 0.5 * (root->pos.x + end->pos.x);
    hintY = mid->pos.y - 0.5 * (root->pos.y + end->pos.y);
    hintZ = mid->pos.z - 0.5 * (root->pos.z + end->pos.z);
    SolveTwoBoneIkMaybe(&mid->pos.x, &mid->pos.y, &mid->pos.z, root->pos.x, root->pos.y, root->pos.z, end->pos.x,
                        end->pos.y, end->pos.z, thighLenSq, shinLenSq, hintX, hintY, hintZ);
    VEC3_SUB(root->dir, mid->pos, root->pos);
    OrthonormalizeBoneFrame(root);
    VEC3_SUB(mid->dir, end->pos, mid->pos);
    OrthonormalizeBoneFrame(mid);

    // Near the event frame, the abdomen and the upper body keep part of the jetski's yaw only
    t = fabsf(eventFrame - frame) / 10.0f;
    if (t <= 1.0f && anim->tracks[BONE_ABDOMEN] != NULL) {
        animFrame = &anim->tracks[BONE_ABDOMEN]->frames[frame];
        JetSkiLocalToWorldForAnimation(jetSki, animFrame, &full);
        AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &yawOnly);
        LerpBoneFrame(&slot->bones[BONE_ABDOMEN], &full, &yawOnly, 0.75f * (1.0f - t));
    }
    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;
    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;
    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;
    slot->bones[BONE_ABDOMEN].pos.x += moveX;
    slot->bones[BONE_ABDOMEN].pos.y += moveY;
    slot->bones[BONE_ABDOMEN].pos.z += moveZ;
    numTracks = jetSki->anim != ANIM_FLIP_SUB ? 7 : 5;
    for (i = 0; i < numTracks; i++) {
        track = trackIds[i];
        if (t <= 1.0f && anim->tracks[track] != NULL) {
            animFrame = &anim->tracks[track]->frames[frame];
            JetSkiLocalToWorldForAnimation(jetSki, animFrame, &trackFull);
            AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &trackYawOnly);
            AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &slot->bones[track]);
            LerpBoneFrame(&slot->bones[track], &trackFull, &trackYawOnly, 0.75f * (1.0f - t));
        }
        slot->bones[track].pos.x += moveX;
        slot->bones[track].pos.y += moveY;
        slot->bones[track].pos.z += moveZ;
    }
    if (t <= 1.0f && anim->tracks[BONE_ABDOMEN] != NULL) {
        animFrame = &anim->tracks[BONE_ABDOMEN]->frames[frame];
        JetSkiLocalToWorldForAnimation(jetSki, animFrame, &full2);
        AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &yawOnly2);
        LerpBoneFrame(&slot->bones[BONE_ABDOMEN], &full2, &yawOnly2, 0.375f * (1.0f - t));
    }

    // The arms
    hintX = slot->bones[BONE_LEFT_FOREARM].pos.x - 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.x + slot->bones[BONE_LEFT_HAND].pos.x);
    hintY = slot->bones[BONE_LEFT_FOREARM].pos.y - 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.y + slot->bones[BONE_LEFT_HAND].pos.y);
    hintZ = slot->bones[BONE_LEFT_FOREARM].pos.z - 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.z + slot->bones[BONE_LEFT_HAND].pos.z);
    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];
    elbow = &slot->bones[BONE_LEFT_FOREARM];
    hand = &slot->bones[BONE_LEFT_HAND];
    upperArmLenSq = RiderSkeletonDims.dims[skeleton].upperArmLength * RiderSkeletonDims.dims[skeleton].upperArmLength;
    forearmLenSq = RiderSkeletonDims.dims[skeleton].forearmLength * RiderSkeletonDims.dims[skeleton].forearmLength;
    SolveTwoBoneIkMaybe(&elbow->pos.x, &elbow->pos.y, &elbow->pos.z, shoulder->pos.x, shoulder->pos.y, shoulder->pos.z, hand->pos.x,
                        hand->pos.y, hand->pos.z, upperArmLenSq, forearmLenSq, hintX, hintY, hintZ);
    VEC3_SUB(shoulder->dir, elbow->pos, shoulder->pos);
    OrthonormalizeBoneFrame(shoulder);
    VEC3_SUB(elbow->dir, hand->pos, elbow->pos);
    OrthonormalizeBoneFrame(elbow);
    elbow = &slot->bones[BONE_RIGHT_FOREARM];
    hintX = slot->bones[BONE_RIGHT_FOREARM].pos.x - 0.5 * (slot->bones[BONE_RIGHT_UPPER_ARM].pos.x + slot->bones[BONE_RIGHT_HAND].pos.x);
    hintY = elbow->pos.y - 0.5 * (slot->bones[BONE_RIGHT_UPPER_ARM].pos.y + slot->bones[BONE_RIGHT_HAND].pos.y);
    hintZ = elbow->pos.z - 0.5 * (slot->bones[BONE_RIGHT_UPPER_ARM].pos.z + slot->bones[BONE_RIGHT_HAND].pos.z);
    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];
    hand = &slot->bones[BONE_RIGHT_HAND];
    SolveTwoBoneIkMaybe(&elbow->pos.x, &elbow->pos.y, &elbow->pos.z, shoulder->pos.x, shoulder->pos.y, shoulder->pos.z, hand->pos.x,
                        hand->pos.y, hand->pos.z, upperArmLenSq, forearmLenSq, hintX, hintY, hintZ);
    VEC3_SUB(shoulder->dir, elbow->pos, shoulder->pos);
    OrthonormalizeBoneFrame(shoulder);
    VEC3_SUB(elbow->dir, hand->pos, elbow->pos);
    OrthonormalizeBoneFrame(elbow);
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
    eventFrame = RiderAnimEventFrames[jetSki->character][16];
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
    weight *= jetSki->sideSlipMaybe * FlipSubSlipLean[jetSki->character];
    if (weight > 4.0f) {
        weight = 4.0f;
    } else if (weight < -4.0f) {
        weight = -4.0f;
    }
    LeanRiderPoseBySlipMaybe(jetSki, animData, slot, frame, RiderAnimEventFrames[jetSki->character][16], weight);
    return nextFrame;
}
