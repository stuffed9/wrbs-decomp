#include <dolphin.h>
#include <placeholder.h>
#include <libc/math.h>
#include <libc/string.h>
#include <wr/jetski.h>
#include <wr/rideranim.h>
#include <wr/vecmacros.h>
#include <wr/wrAnim.h>
#include <wr/debugprint.h>

// The rider's stunt poses: the animation sampled into the pose slot, then bent by the jetski's side slip
// around an event frame of the animation.

// fabsf as the inline function of MSL's math.h, as in wrRiderPose.c (LeanRiderPoseBySlipMaybe 81 to 76 wrong
// lines against our header's macro).
#undef fabsf
inline float fabsf(float f) { return __fabsf(f); }

extern JetSki JetSkis[];

// The tables below are [character], defined in wrRider.c.
extern u16 RiderAnimEventFrames[8][21]; // the animation event frames
// How far each stunt leans with the side slip
extern f32 HandstandSlipLean[8];
extern f32 BackwardsSlipLean[8];
extern f32 StandingSlipLean[8];
extern f32 CowboySlipLean[8];
extern f32 BulletSlipLean[8];
extern f32 FlipSubSlipLean[8];

void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 eventFrame, f32 lean);

#define DIMS RiderSkeletonDims.dims[skeleton]

// The standing stunt: the pelvis leans with the side slip and keeps less of its height along the jetski's up
// direction with the vertical sway, then the legs and arms are solved again.
// TODO: nonmatching, 84 wrong lines (28 with registers masked), registers only: with the original's registers,
// the scheduler gives the pelvis block the original's order (`mwcc_sched.py`). The original keeps oldX, the
// position and the up direction in f27-f31 and gives lean and k volatile registers (f10, f6), where ours gives
// them f31 and f26 and oldX f1; locals for the position, lean and k inline, k as a later web of t, offX/offY/offZ
// locals as in LeanRiderPoseBySlipMaybe, or a Vec for oldX/oldY/oldZ (also with the print), dx/dy/dz or
// moveX/moveY/moveZ didn't fix it, nor did a print of a cast of oldX, oldY, lean or k after the leg solves.
// `mwcc_explain.py`: no declaration order and no single renumbering gives the FPRs (112 of 142), so the float
// graph itself differs. GPRs: only the CSE temps of track, track * 36 and the second abdomen block's two slot
// addresses are off (r20/r21/r25).
// The print of track (the dead read keeps track a named local numbered after the later animFrame webs, 152 to 94)
// and i declared after track (94 to 83) gave the rest of the GPRs. A read of trackIds[i] there does nothing, one of
// animData->tracks[track] 86. `print_probe.py` finds no second print that helps (casts of dx/dy/lean in the
// pelvis block lower the count to 79 but raise the lines with registers masked to 40).
// The pelvis built in steps (position + k * up, then + lean * left, then + dx) gives 79 with the same 33 masked,
// lean is computed after k (83 to 84, 33 to 28 masked): the original loads the side slip after the adds of k's dot
// product. On it, the steps give 80 with 28 masked but need `pelvis.x = lean * left.x + pelvis.x`, kept out.
// Also tried on it: about 10000 sampled orders of the pelvis block (best 77 with 34 masked, the pelvis's y after
// its z), the dot product into k first then k scaled (79 and 41 masked), oldX, oldY or oldZ read again from the
// slot for dx and moveX instead of a local, with the moves before the stores (108 to 160).
// `mwcc_whatif.py`: in the scheduling before colouring, the original issues the loads of oldZ and leftDir before
// the products of k, where ours picks those on the longer path; lean and k still get f31 and f26.
// The GPRs left (r20/r21 in the track loop) and the weight/moveY swap (f29/f30) come right when the compiler
// computes track * 36 again for LerpBoneFrame instead of reusing the one of the call before it (`mwcc_whatif.py`:
// 78), but `slot->bones + track` in either call, weight computed later (also with the first Lerp's weight written
// out, as in LeanRiderPoseBySlipMaybe: 106), oldX left as the slot's reread (90) or declared last (92), or the moves
// after all three pelvis stores change nothing.
// Tried before the print: `s32 track[1]`, an inline helper for the loop body, reusing playerId or skeleton for
// track, trackIds[i] at each use, an AnimTrack* local, an s32 eventFrame, `s16 nextFrame` (two extra extsh).
// Second target: GWRJ01's copy is an earlier version of the function (variants/wrRiderStuntPose/
// BuildStandingPose.GWRJ01.c, scored with version_diff.py --against). Its pelvis block is the same code, and our spelling
// of it gives the same wrong float registers there (80 wrong, 34 masked, the rest of the function matches), so the
// cause is in the pelvis block itself, not in the event-frame code that only GWRE01 has. Its frame hints at no Vec
// pelvis and no numTracks local. On GWRJ01, k or lean inline or set from an inline helper move lean or k into a
// volatile register (k inline: 78 and 21 masked, but the products then read up.x * k), none of which helps here
// (98 to 124); statement orders (3000 sampled) and Vecs for the old position, dx/dy/dz or the moves don't fix it there.
// 2026-12-08: the pelvis block has no expression propagation to undo (lean and k are read three times, dx/dy/dz
// twice), and `mwcc_whatif.py` finds no propagation, CSE, value numbering or kept copy that brings it closer.
s32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    JetSki* jetSki = &JetSkis[playerId];
    s32 track;
    s32 i;
    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    Vec pelvis; // the pelvis's new position
    s32 numTracks;
    s32 trackIds[7] = { BONE_CHEST, BONE_NECK, BONE_HEAD, BONE_LEFT_UPPER_ARM, BONE_RIGHT_UPPER_ARM, BONE_LEFT_FOREARM, BONE_RIGHT_FOREARM };
    AnimData* animData = RiderAnimSets[skeleton][ANIM_STANDING];
    BoneFrame full;
    BoneFrame yawOnly;
    BoneFrame trackFull;
    BoneFrame trackYawOnly;
    BoneFrame full2;
    BoneFrame yawOnly2;
    AnimFrame* animFrame;
    s32 nextFrame;
    u16 eventFrame;
    f32 oldX;
    f32 oldZ;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 oldY;
    f32 k;
    f32 lean;
    f32 moveX;
    f32 moveY;
    f32 moveZ;
    f32 weight;
    f32 t;

    nextFrame = SampleAnimFrameToPoseSlot(playerId, slot, anim, frame);
    oldX = slot->bones[BONE_PELVIS].pos.x;
    oldY = slot->bones[BONE_PELVIS].pos.y;
    oldZ = slot->bones[BONE_PELVIS].pos.z;
    dx = oldX - jetSki->position.x;
    dy = oldY - jetSki->position.y;
    dz = oldZ - jetSki->position.z;
    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *
        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);
    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];
    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));
    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));
    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));
    slot->bones[BONE_PELVIS].pos.x = pelvis.x;
    moveX = pelvis.x - oldX;
    moveY = pelvis.y - oldY;
    moveZ = pelvis.z - oldZ;
    slot->bones[BONE_PELVIS].pos.y = pelvis.y;
    slot->bones[BONE_PELVIS].pos.z = pelvis.z;
    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;
    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;
    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;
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
        track = trackIds[i];
        DEBUG_PRINT("track %d\n", (int)track);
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
    if (t <= 1.0f && animData->tracks[BONE_ABDOMEN] != NULL) {
        animFrame = &animData->tracks[BONE_ABDOMEN]->frames[frame];
        JetSkiLocalToWorldForAnimation(jetSki, animFrame, &full2);
        AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &yawOnly2);
        LerpBoneFrame(&slot->bones[BONE_ABDOMEN], &full2, &yawOnly2, 0.5f * weight);
    }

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
// TODO: nonmatching, 296 wrong lines (67 with registers masked): the scheduling of the left elbow block
// (lines from dx to the store of y) and the registers of jetSki (r22 in the original), handstand, animData and
// nextFrame. The elbow positions are stored in the statements that compute them: the original's first elbow block
// ends after the store of y (its fsubs for ex comes after that store), and the compiler cuts a block only at a
// statement start once it holds 100 instructions; as separate statements the cut fell before the store (334 and 96
// masked with this declaration order). The f32 declaration order was found by search (346 to 301 masked).
// The current statement order beat 2000 sampled orders of the block. `mwcc_whatif.py` still names a copy that the
// original keeps, the hint's reuse of the shoulder's x loaded for dx (to 256 masked, structure unchanged), with no
// spelling found. jetSki declared after animData and assigned first gives every GPR (284) but 80 masked: the
// original computes jetSki straight into r22 and reads skeleton through it, and no placement found does both.
// The original colours the parameters first (frame r31, slot r30, playerId r29) and jetSki last; the dead read of
// a table indexed by playerId at the end keeps playerId live across the last calls as in the original (the
// compiler computes liveness before it deletes dead instructions). JetSkis[playerId].character in the blend block
// also gives the parameters their registers but recomputes the jetski's address there. A one-use inline wrapper
// for the handstand SampleAnimFrameToPoseSlot calls fixes slot and frame but not playerId.
// k is reused for the squared distance, and the elbow hint reads the bones through shoulder/elbow/hand: both are
// needed for the original's reloads of the shoulder's y and z and its FPR count (the hint through an inline
// helper with Vec pointers, as KneeOffset in wrAnim.c, is much worse). shoulder/elbow/hand declared between the
// arrays give the original's 4-byte gap there.
// In the two track loops, the frame's address in an animFrame local, as in BuildStandingPose, gives the original's
// order (its add before the copy of jetSki to r3; 301 to 297, 71 to 67 masked), and hint1y declared before hint1z 296.
// On it: lean moved after k or before dx is worse with registers masked (67 to 111 and 75; moved with
// offX/offY/offZ, 353 wrong lines), and
// `mwcc_sched.py` finds no statement order of the elbow block that gives the original's; jetSki declared after
// animData still gives every GPR but 76 masked.
// Also tried (2026-12-06, no gain): ex after the store of y, or ex/ey/ez after the store of z (85 masked);
// hint1 before lean (78); k as the dot product then k = (sway - 1) * k, and lean as table * slip (same code);
// jetSki, or jetSki and skeleton, declared with their initializers at each later place (274/76 at best).
// `mwcc_whatif.py --greedy` stops at 60 masked after one kept copy and seven scheduler picks, so the elbow
// block's dependence graph differs; joining ey to the y statement, so the cut falls before z, is worse (97).
// The parameters' registers are right now; the GPRs left are jetSki, handstand, animData and nextFrame, and no
// single graph edit (drop, degree, unlink, neighbours, link) on the last round gives them: only jetSki numbered
// between animData and track, the declaration order above.
// 2026-12-08: the IR forwards offX's product into the x statement (offX is read once in that block), so offX
// becomes a CSE temp (f11) while offY/offZ stay named; the original's f6/f7/f8 for them hint that it didn't, but
// reversing that propagation alone gives 312/67, and offsets in a Vec are much worse (510). The kept copy that
// `mwcc_whatif.py` names is the hint's shoulder x, value-numbered to the dx load; an inline f32 hint helper (whose
// parameter copy would keep it) is worse (364). Also no gain: the right hint through the pointers or elbow only,
// offZ before offY, the elbow position's adds in other groupings, lean written into each offset, the pointers
// assigned before dx or k (see the ledger). `mwcc_sched.py`'s best orders compiled: 294/72 at best.
// LeanRiderPoseBySlipMaybe has the same `offX = lean * jetSki->leftDir.x;` read once before any store, and there
// the original does forward it (reversing that propagation moves instructions, 68/2 to 76/8), so offX's
// propagation here is likely the original's too, and f6/f7/f8 are not evidence against it.
s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    JetSki* jetSki = &JetSkis[playerId];
    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;
    s32 fullTracks[11] = { BONE_LEFT_HAND, BONE_LEFT_FOREARM, BONE_LEFT_UPPER_ARM, BONE_RIGHT_HAND,
                           BONE_RIGHT_FOREARM, BONE_RIGHT_UPPER_ARM, BONE_CHEST, BONE_NECK,
                           BONE_JETSKI, BONE_STEERING_COLUMN, BONE_HANDLEBAR };
    BoneFrame* shoulder;
    BoneFrame* elbow;
    BoneFrame* hand;
    s32 yawOnlyTracks[9] = { BONE_LEFT_FOOT, BONE_LEFT_SHIN, BONE_LEFT_THIGH, BONE_RIGHT_FOOT, BONE_RIGHT_SHIN,
                             BONE_RIGHT_THIGH, BONE_PELVIS, BONE_ABDOMEN, BONE_HEAD };
    PoseSlot* handstand = &HandstandPoseSlot;
    AnimData* animData;
    AnimTrack* track;
    AnimFrame* animFrame;
    s32 nextFrame;
    s32 i;
    s32 id;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 k;
    f32 offX;
    f32 offY;
    f32 ey;
    f32 ez;
    f32 hint0x;
    f32 hint0y;
    f32 x;
    f32 y;
    f32 z;
    f32 ex;
    f32 offZ;
    f32 hint0z;
    f32 hint1x;
    f32 hint1y;
    f32 hint1z;
    f32 scale;
    f32 moveX;
    f32 moveY;
    f32 lean;
    f32 moveZ;
    s32 start;
    f32 range;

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
    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);
    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];
    elbow = &slot->bones[BONE_LEFT_FOREARM];
    hand = &slot->bones[BONE_LEFT_HAND];
    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);
    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);
    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);
    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];
    offX = lean * jetSki->leftDir.x;
    offY = lean * jetSki->leftDir.y;
    offZ = lean * jetSki->leftDir.z;
    hint1x = slot->bones[BONE_RIGHT_FOREARM].pos.x - 0.5 * (slot->bones[BONE_RIGHT_UPPER_ARM].pos.x + slot->bones[BONE_RIGHT_HAND].pos.x);
    hint1y = slot->bones[BONE_RIGHT_FOREARM].pos.y - 0.5 * (slot->bones[BONE_RIGHT_UPPER_ARM].pos.y + slot->bones[BONE_RIGHT_HAND].pos.y);
    hint1z = slot->bones[BONE_RIGHT_FOREARM].pos.z - 0.5 * (slot->bones[BONE_RIGHT_UPPER_ARM].pos.z + slot->bones[BONE_RIGHT_HAND].pos.z);
    x = slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * jetSki->upDir.x);
    ex = x - slot->bones[BONE_LEFT_HAND].pos.x;
    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * jetSki->upDir.y);
    ey = y - slot->bones[BONE_LEFT_HAND].pos.y;
    z = slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + k * jetSki->upDir.z);
    ez = z - slot->bones[BONE_LEFT_HAND].pos.z;
    k = ex * ex + ey * ey + ez * ez;
    if (k > (DIMS.forearmLength + DIMS.upperArmLength) * (DIMS.forearmLength + DIMS.upperArmLength)) {
        k = sqrtf(k);
        scale = (DIMS.forearmLength + DIMS.upperArmLength) / k;
        slot->bones[BONE_LEFT_FOREARM].pos.x = slot->bones[BONE_LEFT_HAND].pos.x + scale * ex;
        slot->bones[BONE_LEFT_FOREARM].pos.y = slot->bones[BONE_LEFT_HAND].pos.y + scale * ey;
        slot->bones[BONE_LEFT_FOREARM].pos.z = slot->bones[BONE_LEFT_HAND].pos.z + scale * ez;
    }
    dx = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - jetSki->position.x;
    dy = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - jetSki->position.y;
    dz = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - jetSki->position.z;
    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);
    x = slot->bones[BONE_RIGHT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * jetSki->upDir.x);
    ex = x - slot->bones[BONE_RIGHT_HAND].pos.x;
    y = slot->bones[BONE_RIGHT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * jetSki->upDir.y);
    ey = y - slot->bones[BONE_RIGHT_HAND].pos.y;
    z = slot->bones[BONE_RIGHT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + k * jetSki->upDir.z);
    ez = z - slot->bones[BONE_RIGHT_HAND].pos.z;
    k = ex * ex + ey * ey + ez * ez;
    if (k > (DIMS.forearmLength + DIMS.upperArmLength) * (DIMS.forearmLength + DIMS.upperArmLength)) {
        k = sqrtf(k);
        scale = (DIMS.forearmLength + DIMS.upperArmLength) / k;
        slot->bones[BONE_RIGHT_FOREARM].pos.x = slot->bones[BONE_RIGHT_HAND].pos.x + scale * ex;
        slot->bones[BONE_RIGHT_FOREARM].pos.y = slot->bones[BONE_RIGHT_HAND].pos.y + scale * ey;
        slot->bones[BONE_RIGHT_FOREARM].pos.z = slot->bones[BONE_RIGHT_HAND].pos.z + scale * ez;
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
    // A dead use of playerId here keeps it live across the calls above, like the original; any read of a table
    // indexed by playerId matches as well.
    DEBUG_PRINT("slip lean %f\n", HandstandSlipLean[playerId]);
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
// TODO: nonmatching, 5 wrong lines: dx and e.x swap f28 and f31 (writing `k * dx` for e.x alone matches, but
// not for e.y and e.z); the order of the float declarations, a Vec for dx/dy/dz and PSVECAdd for newEnd didn't help,
// nor f32 ex/ey/ez, e.x as a later web of swing, bend, t or len, nor computing e and newEnd per component.
// The IR optimizer's first pass makes the CSE temps of dx, dy, dz and e.x, in that order, and its second those
// of e.y and e.z; replaying the colouring, the original's numbers are those of e.x's temp made right after dy's
// and dx's after e.y's, as if dx's CSE came only in the second pass.
// Also no help: a Vec d declared last with PAD_STACK(4) (same frame, same 5 lines), a newMid Vec, scaling newDir
// by len in place, the operand orders of e and newEnd, interleaving the e/newEnd/mid/end statements, the if as
// a block instead of the early return, nor any of the 1296 legal orders of the dx..newEnd.z statements
// (try_variants --permute-block), nor len inlined, `dx * k`, `len * newDir.x`, or k in one statement.
// e.y and e.z are propagated only in the IR's second pass (e is scalarized, and only its member at offset 0 reads
// as a plain variable in the first), e.x in the first. In the match with `k * dx` for e.x alone, dx's CSE temp is
// made where dx is propagated into newEnd.x, after dy's and dz's, and there is no e.x temp. Dead reads of dx, dy,
// dz or e.x to delay a propagation by one pass change the frame and the code (48 lines or more).
// rewrite_search.py finds nothing (432 rewrites); the end updated before the mid, inside the if or not, is worse.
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
// TODO: nonmatching, 68 wrong lines, float and GPR registers only: the original keeps lean in f31 (ours f28) and
// moveZ in f28 (ours f31), and the arms' later webs of lenSqA and of the bone pointers (r21-r23) differ.
// The arms' own shoulder/elbow/hand pointers give the original's copies (mr r22, r24; mr r21, r23), and the
// arrays declared after the scalars give its frame layout; moveY declared before moveX and moveZ gives moveX and
// moveY their registers (76 to 68).
// Replaying the colouring: lean coloured first (as a parameter that stays above 31 neighbours into a third
// simplify pass) gives it f31 but not the others, so more than lean differs in the float graph.
// Reusing offX/hint/dx for the moves, new or reused locals for the pelvis delta of the second half, and t
// declared earlier didn't help (the pelvis delta as new locals declared last: 81 to 77).
// Nor did weight computed earlier (after t, used by the first LerpBoneFrame or not), or moveZ/lenSqA declared
// last; replaying the colouring with lean numbered just below moveZ fixes lean and moveZ but moves lenSqA and
// lenSqB (9 to 8 wrong float registers).
// The annealing search's solutions all number lenSqB, moveZ, the arms' lenSqA and the second moveZ below lean,
// which no local can be: with the parameter renamed and `f32 lean = leanArg;` declared just before moveZ, lean
// and moveZ take their registers and the entry fmr its place (68 to 47, 45 with lenSqB declared before lenSqA),
// so the original's lean is coloured like a local numbered between moveX and moveZ; but a plain copy of a
// parameter is a fakematch, and a cast from another type would add an instruction (frsp for a double).
// Replaying lean kept to a third simplify pass with moveZ numbered below lenSqB leaves 6 of 9 float registers.
// LoadSndFileAsync's parameter also needs a body variable (only a copy gives one, kept there as a marked
// fakematch; docs/matching/regalloc-parameters.md). loadBinScene's lead, a parameter written by an inline that the
// function is split into, doesn't fit here: nothing writes lean, and an inline's copy of its parameter is an @
// object numbered after every named local, not between moveX and moveZ. GC/1.0 and 1.1 compile it the same.
// rewrite_search.py finds nothing (2000 rewrites).
// A `DEBUG_PRINT("move z %d\n", (int)moveZ);` after the second moveZ, with lenSqB declared before lenSqA and
// moveZ, moveY, moveX in that order, gives 39 wrong lines and gives lean and moveZ their registers without the
// copy, but the cast compiles to an fctiwz and stfd that the original doesn't have, so it is not the source;
// (void), (float), (f64) or no cast give 79 (see the ledger).
// 2026-12-08: offX's propagation into the pelvis's += is the original's (reversing it: 76/8). The lead now:
// `mwcc_whatif.py` keeping the copy of the second moveX from its CSE temp (moveX is read once in its block, by the
// abdomen's +=, so it is propagated there and the CSE leaves `moveX = temp`, which the backend's copy propagation
// removes) gives every instruction and lean's f31 (55 wrong lines, 0 masked; the copy of 1.0f that value numbering
// makes for the loop test, kept, does the same). Not propagating moveX at all gives 68: only the kept copy helps. No spelling
// found keeps it: the abdomen's += and the moves in other orders or interleaved, weight at each place around them,
// an inline helper for the bones' += (see the ledger).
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
    f32 moveY;
    f32 moveX;
    f32 moveZ;
    f32 t;
    f32 lenSqA;
    f32 lenSqB;
    f32 weight;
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
    end = &slot->bones[BONE_LEFT_FOOT];
    mid = &slot->bones[BONE_LEFT_SHIN];
    root = &slot->bones[BONE_LEFT_THIGH];
    hintX = mid->pos.x - 0.5 * (root->pos.x + end->pos.x);
    hintY = mid->pos.y - 0.5 * (root->pos.y + end->pos.y);
    hintZ = mid->pos.z - 0.5 * (root->pos.z + end->pos.z);
    lenSqB = RiderSkeletonDims.dims[skeleton].shinLength * RiderSkeletonDims.dims[skeleton].shinLength;
    lenSqA = RiderSkeletonDims.dims[skeleton].thighLength * RiderSkeletonDims.dims[skeleton].thighLength;
    SolveTwoBoneIkMaybe(&mid->pos.x, &mid->pos.y, &mid->pos.z, root->pos.x, root->pos.y, root->pos.z, end->pos.x,
                        end->pos.y, end->pos.z, lenSqA, lenSqB, hintX, hintY, hintZ);
    VEC3_SUB(root->dir, mid->pos, root->pos);
    OrthonormalizeBoneFrame(root);
    VEC3_SUB(mid->dir, end->pos, mid->pos);
    OrthonormalizeBoneFrame(mid);
    root = &slot->bones[BONE_RIGHT_THIGH];
    end = &slot->bones[BONE_RIGHT_FOOT];
    mid = &slot->bones[BONE_RIGHT_SHIN];
    hintX = mid->pos.x - 0.5 * (root->pos.x + end->pos.x);
    hintY = mid->pos.y - 0.5 * (root->pos.y + end->pos.y);
    hintZ = mid->pos.z - 0.5 * (root->pos.z + end->pos.z);
    SolveTwoBoneIkMaybe(&mid->pos.x, &mid->pos.y, &mid->pos.z, root->pos.x, root->pos.y, root->pos.z, end->pos.x,
                        end->pos.y, end->pos.z, lenSqA, lenSqB, hintX, hintY, hintZ);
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
    lenSqA = RiderSkeletonDims.dims[skeleton].upperArmLength * RiderSkeletonDims.dims[skeleton].upperArmLength;
    lenSqB = RiderSkeletonDims.dims[skeleton].forearmLength * RiderSkeletonDims.dims[skeleton].forearmLength;
    SolveTwoBoneIkMaybe(&elbow->pos.x, &elbow->pos.y, &elbow->pos.z, shoulder->pos.x, shoulder->pos.y, shoulder->pos.z, hand->pos.x,
                        hand->pos.y, hand->pos.z, lenSqA, lenSqB, hintX, hintY, hintZ);
    VEC3_SUB(shoulder->dir, elbow->pos, shoulder->pos);
    OrthonormalizeBoneFrame(shoulder);
    VEC3_SUB(elbow->dir, hand->pos, elbow->pos);
    OrthonormalizeBoneFrame(elbow);
    elbow = &slot->bones[BONE_RIGHT_FOREARM];
    hintX = elbow->pos.x - 0.5 * (slot->bones[BONE_RIGHT_UPPER_ARM].pos.x + slot->bones[BONE_RIGHT_HAND].pos.x);
    hintY = elbow->pos.y - 0.5 * (slot->bones[BONE_RIGHT_UPPER_ARM].pos.y + slot->bones[BONE_RIGHT_HAND].pos.y);
    hintZ = elbow->pos.z - 0.5 * (slot->bones[BONE_RIGHT_UPPER_ARM].pos.z + slot->bones[BONE_RIGHT_HAND].pos.z);
    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];
    hand = &slot->bones[BONE_RIGHT_HAND];
    SolveTwoBoneIkMaybe(&elbow->pos.x, &elbow->pos.y, &elbow->pos.z, shoulder->pos.x, shoulder->pos.y, shoulder->pos.z, hand->pos.x,
                        hand->pos.y, hand->pos.z, lenSqA, lenSqB, hintX, hintY, hintZ);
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
