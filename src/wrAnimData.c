#include <dolphin.h>
#include <placeholder.h>
#include <libc/math.h>
#include <libc/string.h>
#include <wr/filecontents.h>
#include <wr/gamekind.h>
#include <wr/jetski.h>
#include <wr/wrMath.h>
#include <wr/rideranim.h>
#include <wr/vecmacros.h>
#include <wr/wrAnim.h>
#include <wr/wrAnimData.h>
#include <wr/wrjetski.h>
#include <wr/wrMain.h>
#include <wr/wrRider.h>

// The rider's poses built from the animations, and the copies of the animations between ARAM and main memory.

AramFile JsranimAramTable[8][26]; // [character][anim]
AramFile MenuanimAramTable[8][2]; // [character][anim]
static u8* CopiedAnim; // The animation being copied to main memory

extern PoseSlot DolphinBlendPoseSlot; // A second pose to blend with

#define DIMS RiderSkeletonDims.dims[skeleton]

// fabricated: the macros below spell out the repeated blocks of the pose builders
// pushes joint j away from joint `from` by d
#define PUSH_JOINT(j, from, d)                                                       \
    dx = jetSki->riderJoints[j].targetPos.x - jetSki->riderJoints[from].targetPos.x; \
    dy = jetSki->riderJoints[j].targetPos.y - jetSki->riderJoints[from].targetPos.y; \
    dz = jetSki->riderJoints[j].targetPos.z - jetSki->riderJoints[from].targetPos.z; \
    t = (d) / sqrtf(dx * dx + dy * dy + dz * dz);                                    \
    jetSki->riderJoints[j].targetPos.x += t * dx;                                    \
    jetSki->riderJoints[j].targetPos.y += t * dy;                                    \
    jetSki->riderJoints[j].targetPos.z += t * dz
// the bone starts at joint j
#define SET_BONE_POS(b, j) VEC3_SET(slot->bones[b].pos, jetSki->riderJoints[j].targetPos)
// the bone points from joint `from` to joint `to`
#define SET_BONE_DIR(b, to, from) \
    VEC3_SUB(slot->bones[b].dir, jetSki->riderJoints[to].targetPos, jetSki->riderJoints[from].targetPos)
// the bone points from its start to the start of bone `next`
#define SET_BONE_DIR_FROM_BONES(b, next) VEC3_SUB(slot->bones[b].dir, slot->bones[next].pos, slot->bones[b].pos)
// joint n heads where its velocity takes it, damped, and drops by `drop`
#define SPRING_JOINT(n, drop)                                                                                 \
    jetSki->riderJoints[n].targetPos.x = jetSki->riderJoints[n].pos.x + 0.82f * jetSki->riderJoints[n].delta.x; \
    jetSki->riderJoints[n].targetPos.y = (drop) + (jetSki->riderJoints[n].pos.y + 0.82f * jetSki->riderJoints[n].delta.y); \
    jetSki->riderJoints[n].targetPos.z = jetSki->riderJoints[n].pos.z + 0.82f * jetSki->riderJoints[n].delta.z
// the modes of the toe and finger joints and the two blend flags for one range of frames of
// SetRiderJointModesForAnimFrame.
// Only the values that differ from the defaults set at its top make code: the original stores them in this order
// and never stores a default, so the source was probably generated from a table or written with a macro like this.
#define MODES(leftToe, rightToe, leftFingers, rightFingers, blendA, blendB) \
    {                                                                       \
        if ((leftToe) != 4) {                                               \
            joints[JOINT_LEFT_TOE].mode = (leftToe);                        \
        }                                                                   \
        if ((rightToe) != 4) {                                              \
            joints[JOINT_RIGHT_TOE].mode = (rightToe);                      \
        }                                                                   \
        if ((leftFingers) != 2) {                                           \
            joints[JOINT_LEFT_FINGERS].mode = (leftFingers);                \
        }                                                                   \
        if ((rightFingers) != 3) {                                          \
            joints[JOINT_RIGHT_FINGERS].mode = (rightFingers);              \
        }                                                                   \
        if ((blendA) != 1) {                                                \
            *outBlendA = (blendA);                                          \
        }                                                                   \
        if ((blendB) != 1) {                                                \
            *outBlendB = (blendB);                                          \
        }                                                                   \
    }

// fabricated, copied from wrRiderPose.c: the original clears the sign bit through memory
static inline f32 AbsF(f32 x) {
    *(s32*)&x &= 0x7FFFFFFF;
    return x;
}

void CopyAnimFromARAMToSRAM(s32 skeleton, s32 anim, AramFile* file);

// TODO: the animations 26 to 29 have no data, and this looks like a leftover: it transforms uninitialized frames,
// passes the slot itself as the bones in the loop, and reads numFrames[15] after the loop (see ../docs/maybe bugs.md).
s32 BuildUnusedAnimPoseStub(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    AnimFrame frame17;
    AnimFrame frames[15];
    s32 numFrames[4] = { 576, 406, 341, 54 };
    BoneFrame* bone;
    JetSki* jetSki = &JetSkis[playerId];
    s32 i;

    i = anim - ANIM_UNUSED_26;
    if (frame >= numFrames[i]) {
        frame = numFrames[i] - 1;
    }
    JetSkiLocalToWorldForAnimation(jetSki, &frames[1], &slot->bones[BONE_JETSKI]);
    JetSkiLocalToWorldForAnimation(jetSki, &frames[0], &slot->bones[BONE_STEERING_COLUMN]);
    JetSkiLocalToWorldForAnimation(jetSki, &frame17, &slot->bones[BONE_HANDLEBAR]);
    bone = (BoneFrame*)slot;
    for (i = 0; i <= 14; i++) {
        JetSkiLocalToWorldForAnimation(jetSki, &frames[i], bone);
        bone++;
    }
    if (++frame >= numFrames[i]) {
        frame = -1;
    }
    return frame;
}

// fabricated: puts the joint at len from its parent, in the same direction
static inline void SetJointLength(RiderJoint* joint, RiderJoint* parent, f32 len) {
    f32 dx = joint->targetPos.x - parent->targetPos.x;
    f32 dy = joint->targetPos.y - parent->targetPos.y;
    f32 dz = joint->targetPos.z - parent->targetPos.z;
    f32 t;

    if (dx * dx + dy * dy + dz * dz != 0.0f) {
        t = len / sqrtf(dx * dx + dy * dy + dz * dz);
        joint->targetPos.x = parent->targetPos.x + t * dx;
        joint->targetPos.y = parent->targetPos.y + t * dy;
        joint->targetPos.z = parent->targetPos.z + t * dz;
    }
}

// The rider has fallen off: the joints fall and drift with their velocities, are pushed apart and kept at the
// lengths of the bones, and the bones take the joints' positions.
// TODO: every instruction matches but the first load (position.x before riderJoints[JOINT_PELVIS].pos.x), and the
// callee-saved registers rotate: the original has jetSki in r31, slot in r30, anim in r24 and skeleton in r23,
// ours has skeleton in r30 and slot in r29 (150 wrong lines, 2 with registers masked).
// skeleton read through JetSkis[playerId] and the anim lookup through jetSki keep MWCC from propagating
// skeleton's expression into the lookup (skeleton is no longer read in its block), which `mwcc_whatif.py` named
// as the original's decision: with skeleton read in both, it became a CSE temp in r31 (696 masked to 150).
// The two reads of one field are odd; `anim = RiderAnimSets[skeleton = ...][1]` does the same but is a fakematch.
// What is left: replaying the colouring with skeleton numbered as a codegen temp after the anim lookup's
// (`--replay "move r35 after r100"`) gives every register, but a named local and every @ object are numbered
// before all codegen temps, and skeleton is loaded before them, so no spelling we know gives that.
// As a named local it has 33 neighbours, too many to be coloured late; as a later web of playerId (fakematch)
// it took r29.
// Not it: declaration order, initializers, the type of skeleton (s16 adds an extsh, u8 a clrlwi, int and u32 change
// nothing), skeleton assigned before jetSki, an `anims` local, a pelvis joint pointer, other float locals
// or no t for the first distance, block-local PUSH_JOINT, SET_JOINT_LENGTH as a macro, the anim lookup and its
// three calls as an inline helper (no change); the permuter (5 min) gave noise.
// Replaying the colouring, skeleton has to be numbered after the temp of the anim lookup's `mulli` exactly: just
// after the @ objects or the lookup's first temps leaves jetSki in r30.
// `mwcc_whatif.py` (2026-12) finds only the first load's order and recomputing JetSkis@ha for skeleton's line
// (19 wrong lines, 10 masked: an extra lis).
// Also not it: skeleton assigned after the anim lookup (696), after the three calls or before the neck (a second
// load, 10 masked), no skeleton local with DIMS through jetSki (228), the anim lookup written in each call, skeleton
// as a block local, any mix of jetSki-> and JetSkis[playerId]. in the two lookups, i or playerId reused for it;
// for the first load, `-position.x + pelvis.x`, `-(position.x - pelvis.x)`, JetSkis[playerId] in either operand.
// The anim lookup before skeleton's own read (any order of jetSki, the lookup and skeleton, 696 or 698): the
// backend's value numbering turns skeleton's load into a copy of the lookup's, and copy propagation then keeps
// skeleton in the lookup's load temp (named locals aren't protected from it), but that temp is numbered just before
// the lookup's mulli and takes r31; one number later would give every register.
// The first load: a float subtraction generates its left operand first unless the right one has a call
// (emit_binary_fpr_instruction), so the original read position.x before the subtraction; also not it: `dx -=`,
// position read into dx, dy, dz first, sqrtf or the sum in t (variants/ has them); `register` on skeleton or jetSki
// (no change).
// 2026-12-09 replays: skeleton numbered anywhere from just after the lookup's mulli to before the tail loop's temps
// gives every register; so does skeleton as an @ object with the lookup's RiderAnimSets lis, addi and mulli numbered
// below it, or skeleton not live beside those three (`unlink`, also with the add for the mulli). So the original's
// long-lived e00 value seems to start after the lookup has computed its address, yet in the same register as the
// one load the lookup reads: two values that colouring gave r23 and whose copy the peephole deleted, or a value
// created in a way we don't know. Both anim and skeleton numbered after the mulli (anim first) works too, which is
// what BuildHoldOnPose wants for its jet ski anim.
// Also not it: skeleton declared first (696), a `track` local for the three calls, the three calls as a loop (not
// unrolled), the joint loop with an index, BuildHoldOnPose's `anim = RiderAnimSets[skeleton][0];` after the calls
// (a dead store, removed), the lookup or e00 read through inline getters (62 wrong lines with registers masked).
// 2026-12-10, why the copy route fails: skeleton has 33 neighbours (12 machine registers, slot, joint, jetSki, anim,
// the lookup's and the calls' temps, the joint loop's), and a node leaves the first simplify scan only below 29.
// Replays also give every register with skeleton numbered just above anim (declared before it) and 5 neighbours
// fewer: the joint loop's 5 values or the lookup's 4 temps and the first slot->bones load. A second value for the
// lookup alone (a temp or local that dies at the mulli) gets a volatile register (r0, as `skeleton` re-read after the
// first call shows: 10 wrong lines, 3 masked, skeleton r24 and anim r23), so the original's mulli reads the long-lived
// value itself, from its one load at the top. Only a number after the mulli gives that, and named locals and @
// objects are all numbered before the codegen temps.
// Also not it (2026-12-10): `int`, `u32`, `long`, `unsigned` skeleton in the plain form (696) or the current one
// (150); the lookup as `*(RiderAnimSets[x] + 1)` or `RiderAnimSets[0][x * 26 + 1]`; `anim = ...` inside the first
// call's argument; `jetSki = JetSkis + playerId` (variants/ has them).
void BuildFallenPose(s32 playerId, PoseSlot* slot) {
    AnimData* anim;
    JetSki* jetSki;
    RiderJoint* joint;
    s32 skeleton;
    int i;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 mx;
    f32 my;
    f32 mz;
    f32 sx;
    f32 sy;
    f32 sz;
    f32 t;

    jetSki = &JetSkis[playerId];
    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;
    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];
    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, &slot->bones[BONE_JETSKI]);
    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_STEERING_COLUMN]->frames, &slot->bones[BONE_STEERING_COLUMN]);
    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, &slot->bones[BONE_HANDLEBAR]);
    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;
    dy = jetSki->riderJoints[JOINT_PELVIS].pos.y - jetSki->position.y;
    dz = jetSki->riderJoints[JOINT_PELVIS].pos.z - jetSki->position.z;
    t = sqrt(dx * dx + dy * dy + dz * dz);
    if (t > 999999.0f) {
        return;
    }

    // The joints fall; those very high up bounce down
    for (joint = &jetSki->riderJoints[JOINT_RIGHT_TOE]; joint >= jetSki->riderJoints; joint--) {
        if (joint->pos.y > 16000.0f && joint->delta.y > 0.0f) {
            joint->delta.y = -3.0 * joint->delta.y;
            joint->delta.x = 0.3 * joint->delta.x;
            joint->delta.z = 0.3 * joint->delta.z;
        }
        joint->targetPos.x = joint->pos.x + 0.95f * joint->delta.x;
        joint->targetPos.y = -14.0 + (joint->pos.y + 0.95f * joint->delta.y);
        joint->targetPos.z = joint->pos.z + 0.95f * joint->delta.z;
        if (joint->targetPos.y < -16000.0f) {
            joint->targetPos.y = -16000.0f;
        }
        joint->mode = 1;
    }

    // The neck and the shoulders
    dx = jetSki->riderJoints[JOINT_HEAD].targetPos.x - jetSki->riderJoints[JOINT_SPINE].targetPos.x;
    dy = jetSki->riderJoints[JOINT_HEAD].targetPos.y - jetSki->riderJoints[JOINT_SPINE].targetPos.y;
    dz = jetSki->riderJoints[JOINT_HEAD].targetPos.z - jetSki->riderJoints[JOINT_SPINE].targetPos.z;
    t = (DIMS.chestToShoulderLine + DIMS.shoulderLineToNeck) / sqrtf(dx * dx + dy * dy + dz * dz);
    dx *= t;
    dy *= t;
    dz *= t;
    jetSki->riderJoints[JOINT_HEAD].targetPos.x = jetSki->riderJoints[JOINT_SPINE].targetPos.x + dx;
    jetSki->riderJoints[JOINT_HEAD].targetPos.y = jetSki->riderJoints[JOINT_SPINE].targetPos.y + dy;
    jetSki->riderJoints[JOINT_HEAD].targetPos.z = jetSki->riderJoints[JOINT_SPINE].targetPos.z + dz;
    jetSki->riderJoints[JOINT_PELVIS].targetPos.x = jetSki->riderJoints[JOINT_SPINE].targetPos.x - slot->bones[BONE_ABDOMEN].dir.x * DIMS.abdomenLength;
    jetSki->riderJoints[JOINT_PELVIS].targetPos.y = jetSki->riderJoints[JOINT_SPINE].targetPos.y - slot->bones[BONE_ABDOMEN].dir.y * DIMS.abdomenLength;
    jetSki->riderJoints[JOINT_PELVIS].targetPos.z = jetSki->riderJoints[JOINT_SPINE].targetPos.z - slot->bones[BONE_ABDOMEN].dir.z * DIMS.abdomenLength;
    t = DIMS.chestToShoulderLine / (DIMS.chestToShoulderLine + DIMS.shoulderLineToNeck);
    mx = jetSki->riderJoints[JOINT_SPINE].targetPos.x + t * dx;
    my = jetSki->riderJoints[JOINT_SPINE].targetPos.y + t * dy;
    mz = jetSki->riderJoints[JOINT_SPINE].targetPos.z + t * dz;
    sx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;
    sy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y;
    sz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;
    t = DIMS.shoulderHalfWidth / sqrtf(sx * sx + sy * sy + sz * sz);
    sx *= t;
    sy *= t;
    sz *= t;
    jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x = mx + sx;
    jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y = my + sy;
    jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z = mz + sz;
    jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x = mx - sx;
    jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y = my - sy;
    jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z = mz - sz;

    // The hips
    dx = 0.5 * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - jetSki->riderJoints[JOINT_HEAD].targetPos.x;
    dy = 0.5 * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - jetSki->riderJoints[JOINT_HEAD].targetPos.y;
    dz = 0.5 * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - jetSki->riderJoints[JOINT_HEAD].targetPos.z;
    t = DIMS.pelvisToHipLine / sqrtf(dx * dx + dy * dy + dz * dz);
    mx = jetSki->riderJoints[JOINT_PELVIS].targetPos.x + t * dx;
    my = jetSki->riderJoints[JOINT_PELVIS].targetPos.y + t * dy;
    mz = jetSki->riderJoints[JOINT_PELVIS].targetPos.z + t * dz;
    sx = jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x - jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x;
    sy = jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y - jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y;
    sz = jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z - jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z;
    t = DIMS.hipHalfWidth / sqrtf(sx * sx + sy * sy + sz * sz);
    sx *= t;
    sy *= t;
    sz *= t;
    jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x = mx + sx;
    jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y = my + sy;
    jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z = mz + sz;
    jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x = mx - sx;
    jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y = my - sy;
    jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z = mz - sz;

    // The limbs are pushed away from the body: the arms from the other hip and the neck, the legs from the neck
    PUSH_JOINT(JOINT_LEFT_ELBOW, JOINT_RIGHT_HIP, 2.0f);
    PUSH_JOINT(JOINT_LEFT_WRIST, JOINT_RIGHT_HIP, 4.0f);
    PUSH_JOINT(JOINT_LEFT_FINGERS, JOINT_RIGHT_HIP, 6.0f);
    PUSH_JOINT(JOINT_RIGHT_ELBOW, JOINT_LEFT_HIP, 2.0f);
    PUSH_JOINT(JOINT_RIGHT_WRIST, JOINT_LEFT_HIP, 4.0f);
    PUSH_JOINT(JOINT_RIGHT_FINGERS, JOINT_LEFT_HIP, 6.0f);
    PUSH_JOINT(JOINT_LEFT_KNEE, JOINT_HEAD, 2.0f);
    PUSH_JOINT(JOINT_LEFT_ANKLE, JOINT_HEAD, 4.0f);
    PUSH_JOINT(JOINT_LEFT_TOE, JOINT_HEAD, 6.0f);
    PUSH_JOINT(JOINT_RIGHT_KNEE, JOINT_HEAD, 2.0f);
    PUSH_JOINT(JOINT_RIGHT_ANKLE, JOINT_HEAD, 4.0f);
    PUSH_JOINT(JOINT_RIGHT_TOE, JOINT_HEAD, 6.0f);

    // Then each joint is put at its bone's length from its parent
    SetJointLength(&jetSki->riderJoints[JOINT_HEAD_FRONT], &jetSki->riderJoints[JOINT_HEAD], DIMS.headFrontLength);
    SetJointLength(&jetSki->riderJoints[JOINT_LEFT_ELBOW], &jetSki->riderJoints[JOINT_LEFT_SHOULDER], DIMS.upperArmLength);
    SetJointLength(&jetSki->riderJoints[JOINT_RIGHT_ELBOW], &jetSki->riderJoints[JOINT_RIGHT_SHOULDER], DIMS.upperArmLength);
    SetJointLength(&jetSki->riderJoints[JOINT_LEFT_WRIST], &jetSki->riderJoints[JOINT_LEFT_ELBOW], DIMS.forearmLength);
    SetJointLength(&jetSki->riderJoints[JOINT_RIGHT_WRIST], &jetSki->riderJoints[JOINT_RIGHT_ELBOW], DIMS.forearmLength);
    SetJointLength(&jetSki->riderJoints[JOINT_LEFT_FINGERS], &jetSki->riderJoints[JOINT_LEFT_WRIST], DIMS.handLength);
    SetJointLength(&jetSki->riderJoints[JOINT_RIGHT_FINGERS], &jetSki->riderJoints[JOINT_RIGHT_WRIST], DIMS.handLength);
    SetJointLength(&jetSki->riderJoints[JOINT_LEFT_KNEE], &jetSki->riderJoints[JOINT_LEFT_HIP], DIMS.thighLength);
    SetJointLength(&jetSki->riderJoints[JOINT_RIGHT_KNEE], &jetSki->riderJoints[JOINT_RIGHT_HIP], DIMS.thighLength);
    SetJointLength(&jetSki->riderJoints[JOINT_LEFT_ANKLE], &jetSki->riderJoints[JOINT_LEFT_KNEE], DIMS.shinLength);
    SetJointLength(&jetSki->riderJoints[JOINT_RIGHT_ANKLE], &jetSki->riderJoints[JOINT_RIGHT_KNEE], DIMS.shinLength);
    SetJointLength(&jetSki->riderJoints[JOINT_LEFT_TOE], &jetSki->riderJoints[JOINT_LEFT_ANKLE], DIMS.footLength);
    SetJointLength(&jetSki->riderJoints[JOINT_RIGHT_TOE], &jetSki->riderJoints[JOINT_RIGHT_ANKLE], DIMS.footLength);

    // The bones start at the joints and point at the next ones
    SET_BONE_POS(BONE_HEAD, JOINT_HEAD);
    slot->bones[BONE_PELVIS].pos.x = slot->bones[BONE_ABDOMEN].pos.x = jetSki->riderJoints[JOINT_PELVIS].targetPos.x;
    slot->bones[BONE_PELVIS].pos.y = slot->bones[BONE_ABDOMEN].pos.y = jetSki->riderJoints[JOINT_PELVIS].targetPos.y;
    slot->bones[BONE_PELVIS].pos.z = slot->bones[BONE_ABDOMEN].pos.z = jetSki->riderJoints[JOINT_PELVIS].targetPos.z;
    SET_BONE_POS(BONE_CHEST, JOINT_SPINE);
    SET_BONE_POS(BONE_NECK, JOINT_NECK);
    SET_BONE_POS(BONE_LEFT_UPPER_ARM, JOINT_LEFT_SHOULDER);
    SET_BONE_POS(BONE_LEFT_FOREARM, JOINT_LEFT_ELBOW);
    SET_BONE_POS(BONE_LEFT_HAND, JOINT_LEFT_WRIST);
    SET_BONE_POS(BONE_LEFT_THIGH, JOINT_LEFT_HIP);
    SET_BONE_POS(BONE_LEFT_SHIN, JOINT_LEFT_KNEE);
    SET_BONE_POS(BONE_LEFT_FOOT, JOINT_LEFT_ANKLE);
    SET_BONE_POS(BONE_RIGHT_UPPER_ARM, JOINT_RIGHT_SHOULDER);
    SET_BONE_POS(BONE_RIGHT_FOREARM, JOINT_RIGHT_ELBOW);
    SET_BONE_POS(BONE_RIGHT_HAND, JOINT_RIGHT_WRIST);
    SET_BONE_POS(BONE_RIGHT_THIGH, JOINT_RIGHT_HIP);
    SET_BONE_POS(BONE_RIGHT_SHIN, JOINT_RIGHT_KNEE);
    SET_BONE_POS(BONE_RIGHT_FOOT, JOINT_RIGHT_ANKLE);
    SET_BONE_DIR(BONE_HEAD, JOINT_HEAD_FRONT, JOINT_HEAD);
    SET_BONE_DIR(BONE_NECK, JOINT_HEAD, JOINT_NECK);
    SET_BONE_DIR(BONE_CHEST, JOINT_NECK, JOINT_SPINE);
    SET_BONE_DIR(BONE_ABDOMEN, JOINT_SPINE, JOINT_PELVIS);
    slot->bones[BONE_PELVIS].dir.x = 0.5 * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - jetSki->riderJoints[JOINT_PELVIS].targetPos.x;
    slot->bones[BONE_PELVIS].dir.y = 0.5 * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - jetSki->riderJoints[JOINT_PELVIS].targetPos.y;
    slot->bones[BONE_PELVIS].dir.z = 0.5 * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - jetSki->riderJoints[JOINT_PELVIS].targetPos.z;
    SET_BONE_DIR(BONE_LEFT_UPPER_ARM, JOINT_LEFT_ELBOW, JOINT_LEFT_SHOULDER);
    SET_BONE_DIR(BONE_LEFT_FOREARM, JOINT_LEFT_WRIST, JOINT_LEFT_ELBOW);
    SET_BONE_DIR(BONE_LEFT_HAND, JOINT_LEFT_FINGERS, JOINT_LEFT_WRIST);
    SET_BONE_DIR(BONE_LEFT_THIGH, JOINT_LEFT_KNEE, JOINT_LEFT_HIP);
    SET_BONE_DIR(BONE_LEFT_SHIN, JOINT_LEFT_ANKLE, JOINT_LEFT_KNEE);
    SET_BONE_DIR(BONE_LEFT_FOOT, JOINT_LEFT_TOE, JOINT_LEFT_ANKLE);
    SET_BONE_DIR(BONE_RIGHT_UPPER_ARM, JOINT_RIGHT_ELBOW, JOINT_RIGHT_SHOULDER);
    SET_BONE_DIR(BONE_RIGHT_FOREARM, JOINT_RIGHT_WRIST, JOINT_RIGHT_ELBOW);
    SET_BONE_DIR(BONE_RIGHT_HAND, JOINT_RIGHT_FINGERS, JOINT_RIGHT_WRIST);
    SET_BONE_DIR(BONE_RIGHT_THIGH, JOINT_RIGHT_KNEE, JOINT_RIGHT_HIP);
    SET_BONE_DIR(BONE_RIGHT_SHIN, JOINT_RIGHT_ANKLE, JOINT_RIGHT_KNEE);
    SET_BONE_DIR(BONE_RIGHT_FOOT, JOINT_RIGHT_TOE, JOINT_RIGHT_ANKLE);
    for (i = 0; i < 17; i++) {
        VEC3_SET(slot->bones[i].up, jetSki->poseSlots[0].bones[i].up);
    }
    OrthonormalizePoseSlot(slot);
}


// The rider holds on: the hands go to the targets of the finger joints, the feet to those of the ankles, and
// the body follows the joint springs, whose velocities are damped first.
// The steering column's base is stored into the bone inside the expression of its direction, like the handlebar
// and the hands below: the original computes the handlebar target first and keeps the base in a temp for the store
// (19 wrong lines; 95 with a cx local assigned first, 35 with the base written twice, which the IR then shares as a
// common subexpression, or assigned to cx inside the expression). The right upper arm's vector is in vx, vy, vz, with its squared length written out: the length that
// keeps the shoulders apart is then that vector's, not the shoulders' (see ../docs/maybe bugs.md), and no float
// variable is used before dx, as the original's numbering of the later webs needs (the same 19 as an unused cx
// assigned at the top).
// The pelvis frames loop over their own `bone`: with `i`, its later web was coloured before anim, which took r25.
// upZ is a local: the original keeps upDir.z in a register across the pos.z store through slot->bones, which no
// load of a field survives (it loads forwardDir.z, upDir.x and upDir.y again after the stores).
// The dot products are assigned in their tests, so that the clamps need no fmr; the squared lengths are written
// out (the same code as assigned in the test), and the reach tests repeat the length expression with no `reach`
// local, as BuildPoseFromAnimWithArmIK does.
// The thighs are placed one axis at a time (scale, then store): with all three scaled first, the scheduler issued
// `sx *= t` before mx (a tie that the original broke the other way).
// The steering column's clamped forward component is in t, which puts the first use of t above that of vx: the
// later webs of t are then made before those of vx, vy, vz, as the pelvis direction needs (150 to 106 wrong lines).
// The shoulder test has its differences in sx, sy, sz (the left shoulder's side), which gives the original's
// operand order of the products (106 to 99; written in one expression, leftDir came first either way).
// TODO: registers only, 19 wrong lines with symbols masked: the loads of the left shoulder target x and y kept for
// the swap (IR common subexpressions, f6/f5 where the original has f5/f6: the original made the x one first), and
// the upper arm offsets, whose target loads the original numbers before the handlebar's dir loads:
// `pos.x = target.x + (sx = 5.0f * dir.x)` gives that (19 to 6 on 2026-12-10), but it nests an assignment to a
// local in arithmetic: not kept. The left target's loads are IR common subexpressions made in the reverse order of
// the shoulder test's tree: its terms written y, x, z give them the original's registers, but swap the products
// and the registers of sx and sy (20). No order of the shoulder lines helps (try_variants --permute-block), nor the
// differences read from the targets or written in the test, nor the left target read inside the `if`.
// The two clusters are separate (mwcc_whatif, mwcc_explain --bands, 2026-12-16): the shoulder test's is fixed by
// not propagating sx's expression into its product (19 to 13), which the original does when sx has a second read
// in the test's block, a store through a pointer between, or a global in its expression; the upper arm's needs the
// target loads before the offsets' in the IR, which only the nested assignment gives.
// The earlier DEBUG_PRINT tries of sx were real calls (this file doesn't include wr/debugprint.h).
// Stripped, `DEBUG_PRINT("shoulders x %f\n", (f64)sx);` after the differences fixes the shoulder test (13; sx, sy
// and sz printed: 18; a plain `sx` argument is dropped before the propagation: 76), and with the upper arm offsets
// assigned inside the stores (`... targetPos.x + (sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x)`) the function
// matches (0 with symbols masked, 2026-12-16; with sx, sy, sz printed: 5).
// Not kept: the nested assignment is to a local in arithmetic, and a print of the x alone is a weak reason.
// Nor do the test as a dot product inline (56, 73), the difference computed with or without cx, the offsets' operand
// orders, or all three offsets computed first (27).
// The steering's nested store (accepted by the user, 2026-12-10) is a guess backed by the compiler (mwcc_explain wanted the base as a temp made after
// the target's) and by this function's other nested stores; the plain form, a cx local stored after dx, is 95.
// Tried: the three jet ski bones as a loop over BONE_JETSKI..BONE_HANDLEBAR (not unrolled, 349), or with [1]
// written in each call (351); upDir.z read through JetSkis[playerId] (a store kills it too, 472); the leg and arm
// tests with the sum assigned before the `if` (right leg: an fmr and a `b` around sqrtf); each block of v in the
// later webs of c, d, m or s, or the pelvis direction in fresh locals (no change, or worse); the steering's up in t
// (113, 7 left); the steering target in d or c with `d -= c` after the base (59 at best), the base read back from
// the bone (215); and before 2026-12-07 (other source): f32 hint locals for the IK calls; lenSq for the first sum
// and for both arms; `fwd` as a ternary or with the pos.z store moved; the pos.z store before dz; the clamps as
// MinF/MaxF inlines or `>=` (variants/ has them).
void BuildHoldOnPose(s32 playerId, PoseSlot* slot) {
    Vec toHip;
    AnimData* anim;
    AnimTrack* track;
    s32 bone;
    JetSki* jetSki;
    RiderJoint* joint;
    s32 skeleton;
    s32 i;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 mx;
    f32 my;
    f32 mz;
    f32 fwd;
    f32 up;
    f32 vx;
    f32 upZ;
    f32 vy;
    f32 vz;
    f32 t;
    f32 cx;
    f32 cy;
    f32 cz;
    f32 sx;
    f32 sy;
    f32 sz;
    PAD_STACK(4);

    jetSki = &JetSkis[playerId];
    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;
    if (jetSki->fallOntoGroundMaybe) {
        SampleAnimFrameToPoseSlot(playerId, slot, ANIM_JANKY, 12);
        return;
    }
    for (joint = &jetSki->riderJoints[JOINT_JETSKI_FRONT]; joint >= jetSki->riderJoints; joint--) {
        joint->delta.x *= 0.7f;
        joint->delta.y *= 0.7f;
        joint->delta.z *= 0.7f;
    }
    anim = RiderAnimSets[skeleton][1];
    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, &slot->bones[BONE_JETSKI]);
    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_STEERING_COLUMN]->frames, &slot->bones[BONE_STEERING_COLUMN]);
    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, &slot->bones[BONE_HANDLEBAR]);
    anim = RiderAnimSets[skeleton][0];

    // The steering column sits at the rider's rest offset and points at the handlebar joint, but always back and
    // never down
    // TODO assignment inside expression, feels wrong (see above)
    dx = -4.0f * jetSki->upDir.x + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.x + 0.94f * jetSki->riderJoints[JOINT_HANDLEBAR].delta.x) - (slot->bones[BONE_STEERING_COLUMN].pos.x = jetSki->position.x + jetSki->upDir.x * RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.x * RiderRestOffsets[jetSki->character][3].x);
    dy = -4.0f * jetSki->upDir.y + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y + 0.94f * jetSki->riderJoints[JOINT_HANDLEBAR].delta.y) - (slot->bones[BONE_STEERING_COLUMN].pos.y = jetSki->position.y + jetSki->upDir.y * RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.y * RiderRestOffsets[jetSki->character][3].x);
    upZ = jetSki->upDir.z;
    dz = -4.0f * upZ + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z + 0.94f * jetSki->riderJoints[JOINT_HANDLEBAR].delta.z) - (slot->bones[BONE_STEERING_COLUMN].pos.z = jetSki->position.z + upZ * RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.z * RiderRestOffsets[jetSki->character][3].x);
    if ((t = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z) > -0.1f) {
        t = -0.1f;
    }
    vx = t * jetSki->forwardDir.x;
    vy = t * jetSki->forwardDir.y;
    vz = t * jetSki->forwardDir.z;
    if ((up = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * upZ) < 0.0f) {
        up = 0.0f;
    }
    vx += up * jetSki->upDir.x;
    vy += up * jetSki->upDir.y;
    vz += up * upZ;
    t = 1.0f / sqrtf(vx * vx + vy * vy + vz * vz);
    // TODO assignment inside expression, feels wrong
    slot->bones[BONE_HANDLEBAR].pos.x = slot->bones[BONE_STEERING_COLUMN].pos.x + DIMS.steeringColumnLength * (slot->bones[BONE_STEERING_COLUMN].dir.x = t * vx);
    slot->bones[BONE_HANDLEBAR].pos.y = slot->bones[BONE_STEERING_COLUMN].pos.y + DIMS.steeringColumnLength * (slot->bones[BONE_STEERING_COLUMN].dir.y = t * vy);
    slot->bones[BONE_HANDLEBAR].pos.z = slot->bones[BONE_STEERING_COLUMN].pos.z + DIMS.steeringColumnLength * (slot->bones[BONE_STEERING_COLUMN].dir.z = t * vz);
    OrthonormalizeBoneFrame(&slot->bones[BONE_STEERING_COLUMN]);

    // The hand targets
    if (jetSki->dolphinMode == 0) {
        sx = slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth;
        sy = slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth;
        sz = slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth;
        mx = slot->bones[BONE_HANDLEBAR].pos.x - slot->bones[BONE_JETSKI].dir.x * DIMS.gripOffset;
        my = slot->bones[BONE_HANDLEBAR].pos.y - slot->bones[BONE_JETSKI].dir.y * DIMS.gripOffset;
        mz = slot->bones[BONE_HANDLEBAR].pos.z - slot->bones[BONE_JETSKI].dir.z * DIMS.gripOffset;
        jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.x = mx + sx;
        jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.y = my + sy;
        jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.z = mz + sz;
        jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.x = mx - sx;
        jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.y = my - sy;
        jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.z = mz - sz;
    } else {
        JetSkiLocalToWorldForAnimation(jetSki, &anim->tracks[BONE_LEFT_HAND]->frames[5], &slot->bones[BONE_LEFT_HAND]);
        JetSkiLocalToWorldForAnimation(jetSki, &anim->tracks[BONE_RIGHT_HAND]->frames[5], &slot->bones[BONE_RIGHT_HAND]);
        VEC3_SET(jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos, slot->bones[BONE_LEFT_HAND].pos);
        VEC3_SET(jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos, slot->bones[BONE_RIGHT_HAND].pos);
    }

    // The shoulders follow their joints, kept within reach of the hands
    SPRING_JOINT(JOINT_LEFT_SHOULDER, -4.0f);
    SPRING_JOINT(JOINT_RIGHT_SHOULDER, -4.0f);
    cx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;
    cy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;
    cz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;
    sx = cx - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;
    sy = cy - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y;
    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;
    if (sx * jetSki->leftDir.x + sy * jetSki->leftDir.y + sz * jetSki->leftDir.z < 0.0f) {
        VEC3_SET(jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos, jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos);
        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x = cx;
        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y = cy;
        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z = cz;
    }
    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;
    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;
    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;
    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;
    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;
    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;
    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - sx;
    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - sy;
    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - sz;
    for (i = 0; i < 3; i++) {
        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.x;
        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.y;
        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.z;
        if (dx * dx + dy * dy + dz * dz > (DIMS.upperArmLength + (DIMS.handLength + DIMS.forearmLength) - 2.0f) * (DIMS.upperArmLength + (DIMS.handLength + DIMS.forearmLength) - 2.0f)) {
            t = (DIMS.upperArmLength + (DIMS.handLength + DIMS.forearmLength) - 2.0f) / sqrtf(dx * dx + dy * dy + dz * dz);
            slot->bones[BONE_LEFT_UPPER_ARM].pos.x = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.x + t * dx;
            slot->bones[BONE_LEFT_UPPER_ARM].pos.y = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.y + t * dy;
            slot->bones[BONE_LEFT_UPPER_ARM].pos.z = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.z + t * dz;
        } else if (dx * dx + dy * dy + dz * dz < DIMS.forearmLength * DIMS.forearmLength) {
            t = DIMS.forearmLength / sqrtf(dx * dx + dy * dy + dz * dz);
            slot->bones[BONE_LEFT_UPPER_ARM].pos.x = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.x + t * dx;
            slot->bones[BONE_LEFT_UPPER_ARM].pos.y = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.y + t * dy;
            slot->bones[BONE_LEFT_UPPER_ARM].pos.z = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.z + t * dz;
        }
        vx = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.x;
        vy = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.y;
        vz = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.z;
        if (vx * vx + vy * vy + vz * vz > (DIMS.upperArmLength + (DIMS.handLength + DIMS.forearmLength) - 2.0f) * (DIMS.upperArmLength + (DIMS.handLength + DIMS.forearmLength) - 2.0f)) {
            t = (DIMS.upperArmLength + (DIMS.handLength + DIMS.forearmLength) - 2.0f) / sqrtf(vx * vx + vy * vy + vz * vz);
            slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.x + t * vx;
            slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.y + t * vy;
            slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.z + t * vz;
        } else if (vx * vx + vy * vy + vz * vz < DIMS.forearmLength * DIMS.forearmLength) {
            t = DIMS.forearmLength / sqrtf(vx * vx + vy * vy + vz * vz);
            slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.x + t * vx;
            slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.y + t * vy;
            slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.z + t * vz;
        }
        // The shoulders are kept apart, but with the length of the right upper arm to its target (see ../docs/maybe bugs.md)
        dx = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - slot->bones[BONE_LEFT_UPPER_ARM].pos.x;
        dy = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - slot->bones[BONE_LEFT_UPPER_ARM].pos.y;
        dz = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - slot->bones[BONE_LEFT_UPPER_ARM].pos.z;
        t = DIMS.shoulderHalfWidth / sqrtf(vx * vx + vy * vy + vz * vz);
        dx *= t;
        dy *= t;
        dz *= t;
        mx = 0.5f * (slot->bones[BONE_LEFT_UPPER_ARM].pos.x + slot->bones[BONE_RIGHT_UPPER_ARM].pos.x);
        slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = mx + dx;
        my = 0.5f * (slot->bones[BONE_LEFT_UPPER_ARM].pos.y + slot->bones[BONE_RIGHT_UPPER_ARM].pos.y);
        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = my + dy;
        mz = 0.5f * (slot->bones[BONE_LEFT_UPPER_ARM].pos.z + slot->bones[BONE_RIGHT_UPPER_ARM].pos.z);
        slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = mz + dz;
        slot->bones[BONE_LEFT_UPPER_ARM].pos.x = mx - dx;
        slot->bones[BONE_LEFT_UPPER_ARM].pos.y = my - dy;
        slot->bones[BONE_LEFT_UPPER_ARM].pos.z = mz - dz;
    }

    // The pelvis follows its joint; when it is too low or too far forward, the bones from the pelvis to the right
    // upper arm take a frame of the animation
    SPRING_JOINT(JOINT_PELVIS, -4.0f);
    VEC3_SUB(toHip, jetSki->riderJoints[JOINT_PELVIS].targetPos, jetSki->position);
    PSVECNormalize(&toHip, &toHip);
    up = toHip.x * jetSki->upDir.x + toHip.y * jetSki->upDir.y + toHip.z * jetSki->upDir.z;
    fwd = toHip.x * jetSki->forwardDir.x + toHip.y * jetSki->forwardDir.y + toHip.z * jetSki->forwardDir.z;
    if (up <= 0.1f || fwd >= -0.1f) {
        for (bone = BONE_PELVIS; bone <= BONE_RIGHT_UPPER_ARM; bone++) {
            track = anim->tracks[bone];
            JetSkiLocalToWorldForAnimation(jetSki, &track->frames[12], &slot->bones[bone]);
        }
        VEC3_SET(jetSki->riderJoints[JOINT_PELVIS].targetPos, slot->bones[BONE_PELVIS].pos);
    }

    // The spine, the neck and the head
    vx = mx - jetSki->riderJoints[JOINT_PELVIS].targetPos.x;
    vy = my - jetSki->riderJoints[JOINT_PELVIS].targetPos.y;
    vz = mz - jetSki->riderJoints[JOINT_PELVIS].targetPos.z;
    slot->bones[BONE_CHEST].up.x = vy * dz - vz * dy;
    slot->bones[BONE_CHEST].up.y = vz * dx - vx * dz;
    slot->bones[BONE_CHEST].up.z = vx * dy - vy * dx;
    slot->bones[BONE_CHEST].dir.x = dy * slot->bones[BONE_CHEST].up.z - dz * slot->bones[BONE_CHEST].up.y;
    slot->bones[BONE_CHEST].dir.y = dz * slot->bones[BONE_CHEST].up.x - dx * slot->bones[BONE_CHEST].up.z;
    slot->bones[BONE_CHEST].dir.z = dx * slot->bones[BONE_CHEST].up.y - dy * slot->bones[BONE_CHEST].up.x;
    OrthonormalizeBoneFrame(&slot->bones[BONE_CHEST]);
    slot->bones[BONE_CHEST].pos.x = mx - slot->bones[BONE_CHEST].dir.x * DIMS.chestToShoulderLine;
    slot->bones[BONE_CHEST].pos.y = my - slot->bones[BONE_CHEST].dir.y * DIMS.chestToShoulderLine;
    slot->bones[BONE_CHEST].pos.z = mz - slot->bones[BONE_CHEST].dir.z * DIMS.chestToShoulderLine;
    slot->bones[BONE_PELVIS].pos.x = slot->bones[BONE_ABDOMEN].pos.x = slot->bones[BONE_CHEST].pos.x - slot->bones[BONE_CHEST].dir.x * DIMS.abdomenLength;
    slot->bones[BONE_PELVIS].pos.y = slot->bones[BONE_ABDOMEN].pos.y = slot->bones[BONE_CHEST].pos.y - slot->bones[BONE_CHEST].dir.y * DIMS.abdomenLength;
    slot->bones[BONE_PELVIS].pos.z = slot->bones[BONE_ABDOMEN].pos.z = slot->bones[BONE_CHEST].pos.z - slot->bones[BONE_CHEST].dir.z * DIMS.abdomenLength;
    slot->bones[BONE_NECK].pos.x = mx + slot->bones[BONE_CHEST].dir.x * DIMS.shoulderLineToNeck;
    slot->bones[BONE_NECK].pos.y = my + slot->bones[BONE_CHEST].dir.y * DIMS.shoulderLineToNeck;
    slot->bones[BONE_NECK].pos.z = mz + slot->bones[BONE_CHEST].dir.z * DIMS.shoulderLineToNeck;
    VEC3_ADD_SCALED(slot->bones[BONE_HEAD].pos, slot->bones[BONE_NECK].pos, slot->bones[BONE_NECK].dir, DIMS.neckLength);
    slot->bones[BONE_HEAD].dir.x = jetSki->headingMtx2d[0][0];
    slot->bones[BONE_HEAD].dir.y = 0.0f;
    slot->bones[BONE_HEAD].dir.z = jetSki->headingMtx2d[0][1];
    slot->bones[BONE_HEAD].up.x = 0.0f;
    slot->bones[BONE_HEAD].up.y = 1.0f;
    slot->bones[BONE_HEAD].up.z = 0.0f;

    // The arms
    vx = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.x - slot->bones[BONE_LEFT_UPPER_ARM].pos.x;
    vy = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.y - slot->bones[BONE_LEFT_UPPER_ARM].pos.y;
    vz = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.z - slot->bones[BONE_LEFT_UPPER_ARM].pos.z;
    t = DIMS.handLength / sqrtf(vx * vx + vy * vy + vz * vz);
    // TODO assignment inside expression, feels wrong
    slot->bones[BONE_LEFT_HAND].pos.x = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.x - (slot->bones[BONE_LEFT_HAND].dir.x = t * vx);
    slot->bones[BONE_LEFT_HAND].pos.y = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.y - (slot->bones[BONE_LEFT_HAND].dir.y = t * vy);
    slot->bones[BONE_LEFT_HAND].pos.z = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.z - (slot->bones[BONE_LEFT_HAND].dir.z = t * vz);
    vx = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.x - slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;
    vy = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.y - slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;
    vz = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.z - slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;
    t = DIMS.handLength / sqrtf(vx * vx + vy * vy + vz * vz);
    // TODO assignment inside expression, feels wrong
    slot->bones[BONE_RIGHT_HAND].pos.x = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.x - (slot->bones[BONE_RIGHT_HAND].dir.x = t * vx);
    slot->bones[BONE_RIGHT_HAND].pos.y = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.y - (slot->bones[BONE_RIGHT_HAND].dir.y = t * vy);
    slot->bones[BONE_RIGHT_HAND].pos.z = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.z - (slot->bones[BONE_RIGHT_HAND].dir.z = t * vz);
    slot->bones[BONE_LEFT_HAND].up.x = slot->bones[BONE_RIGHT_HAND].up.x = slot->bones[BONE_JETSKI].up.x;
    slot->bones[BONE_LEFT_HAND].up.y = slot->bones[BONE_RIGHT_HAND].up.y = slot->bones[BONE_JETSKI].up.y;
    slot->bones[BONE_LEFT_HAND].up.z = slot->bones[BONE_RIGHT_HAND].up.z = slot->bones[BONE_JETSKI].up.z;
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_HAND]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_HAND]);
    t = 1.0f / sqrtf(dx * dx + dy * dy + dz * dz);
    dx *= t;
    dy *= t;
    dz *= t;
    SolveTwoBoneIkMaybe(&slot->bones[BONE_LEFT_FOREARM].pos.x, &slot->bones[BONE_LEFT_FOREARM].pos.y, &slot->bones[BONE_LEFT_FOREARM].pos.z,
                        slot->bones[BONE_LEFT_UPPER_ARM].pos.x, slot->bones[BONE_LEFT_UPPER_ARM].pos.y, slot->bones[BONE_LEFT_UPPER_ARM].pos.z,
                        slot->bones[BONE_LEFT_HAND].pos.x, slot->bones[BONE_LEFT_HAND].pos.y, slot->bones[BONE_LEFT_HAND].pos.z,
                        DIMS.upperArmLength * DIMS.upperArmLength, DIMS.forearmLength * DIMS.forearmLength,
                        slot->bones[BONE_CHEST].up.x - dx, slot->bones[BONE_CHEST].up.y - dy, slot->bones[BONE_CHEST].up.z - dz);
    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_FOREARM].pos.x, &slot->bones[BONE_RIGHT_FOREARM].pos.y, &slot->bones[BONE_RIGHT_FOREARM].pos.z,
                        slot->bones[BONE_RIGHT_UPPER_ARM].pos.x, slot->bones[BONE_RIGHT_UPPER_ARM].pos.y, slot->bones[BONE_RIGHT_UPPER_ARM].pos.z,
                        slot->bones[BONE_RIGHT_HAND].pos.x, slot->bones[BONE_RIGHT_HAND].pos.y, slot->bones[BONE_RIGHT_HAND].pos.z,
                        DIMS.upperArmLength * DIMS.upperArmLength, DIMS.forearmLength * DIMS.forearmLength,
                        slot->bones[BONE_CHEST].up.x + dx, slot->bones[BONE_CHEST].up.y + dy, slot->bones[BONE_CHEST].up.z + dz);
    SET_BONE_DIR_FROM_BONES(BONE_LEFT_UPPER_ARM, BONE_LEFT_FOREARM);
    SET_BONE_DIR_FROM_BONES(BONE_LEFT_FOREARM, BONE_LEFT_HAND);
    SET_BONE_DIR_FROM_BONES(BONE_RIGHT_UPPER_ARM, BONE_RIGHT_FOREARM);
    SET_BONE_DIR_FROM_BONES(BONE_RIGHT_FOREARM, BONE_RIGHT_HAND);
    slot->bones[BONE_LEFT_UPPER_ARM].up.x = slot->bones[BONE_LEFT_FOREARM].up.x = slot->bones[BONE_LEFT_HAND].up.x;
    slot->bones[BONE_LEFT_UPPER_ARM].up.y = slot->bones[BONE_LEFT_FOREARM].up.y = slot->bones[BONE_LEFT_HAND].up.y;
    slot->bones[BONE_LEFT_UPPER_ARM].up.z = slot->bones[BONE_LEFT_FOREARM].up.z = slot->bones[BONE_LEFT_HAND].up.z;
    slot->bones[BONE_RIGHT_UPPER_ARM].up.x = slot->bones[BONE_RIGHT_FOREARM].up.x = slot->bones[BONE_RIGHT_HAND].up.x;
    slot->bones[BONE_RIGHT_UPPER_ARM].up.y = slot->bones[BONE_RIGHT_FOREARM].up.y = slot->bones[BONE_RIGHT_HAND].up.y;
    slot->bones[BONE_RIGHT_UPPER_ARM].up.z = slot->bones[BONE_RIGHT_FOREARM].up.z = slot->bones[BONE_RIGHT_HAND].up.z;
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_UPPER_ARM]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_UPPER_ARM]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_FOREARM]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_FOREARM]);

    // The pelvis points between the hip joints
    SPRING_JOINT(JOINT_LEFT_HIP, -4.0f);
    SPRING_JOINT(JOINT_RIGHT_HIP, -4.0f);
    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;
    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;
    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;
    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);
    slot->bones[BONE_PELVIS].dir.x = t * vx;
    slot->bones[BONE_PELVIS].dir.y = t * vy;
    slot->bones[BONE_PELVIS].dir.z = t * vz;
    slot->bones[BONE_PELVIS].up.x = slot->bones[BONE_PELVIS].dir.y * slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_PELVIS].dir.z * slot->bones[BONE_HANDLEBAR].dir.y;
    slot->bones[BONE_PELVIS].up.y = slot->bones[BONE_PELVIS].dir.z * slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_PELVIS].dir.x * slot->bones[BONE_HANDLEBAR].dir.z;
    slot->bones[BONE_PELVIS].up.z = slot->bones[BONE_PELVIS].dir.x * slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_PELVIS].dir.y * slot->bones[BONE_HANDLEBAR].dir.x;
    sx = slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.z - slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.y;
    sy = slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z;
    sz = slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x;
    t = DIMS.hipHalfWidth / sqrtf(sx * sx + sy * sy + sz * sz);
    mx = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x;
    sx *= t;
    slot->bones[BONE_LEFT_THIGH].pos.x = mx + sx;
    my = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y;
    sy *= t;
    slot->bones[BONE_LEFT_THIGH].pos.y = my + sy;
    mz = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z;
    sz *= t;
    slot->bones[BONE_LEFT_THIGH].pos.z = mz + sz;
    slot->bones[BONE_RIGHT_THIGH].pos.x = mx - sx;
    slot->bones[BONE_RIGHT_THIGH].pos.y = my - sy;
    slot->bones[BONE_RIGHT_THIGH].pos.z = mz - sz;
    OrthonormalizeBoneFrame(&slot->bones[BONE_PELVIS]);

    // The legs: the feet go to the ankle joints, spread a little
    SPRING_JOINT(JOINT_LEFT_ANKLE, -2.0f);
    SPRING_JOINT(JOINT_RIGHT_ANKLE, -2.0f);
    vx = slot->bones[BONE_LEFT_THIGH].pos.x - slot->bones[BONE_RIGHT_THIGH].pos.x;
    vy = slot->bones[BONE_LEFT_THIGH].pos.y - slot->bones[BONE_RIGHT_THIGH].pos.y;
    vz = slot->bones[BONE_LEFT_THIGH].pos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;
    t = 0.5f / sqrtf(vx * vx + vy * vy + vz * vz);
    vx *= t;
    vy *= t;
    vz *= t;
    jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.x += vx;
    jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.y += vy;
    jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.z += vz;
    jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.x -= vx;
    jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.y -= vy;
    jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z -= vz;
    vx = jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.x - slot->bones[BONE_LEFT_THIGH].pos.x;
    vy = jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.y - slot->bones[BONE_LEFT_THIGH].pos.y;
    vz = jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.z - slot->bones[BONE_LEFT_THIGH].pos.z;
    if (vx * vx + vy * vy + vz * vz > (DIMS.thighLength + DIMS.shinLength - 2.0f) * (DIMS.thighLength + DIMS.shinLength - 2.0f)) {
        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(vx * vx + vy * vy + vz * vz);
        vx *= t;
        vy *= t;
        vz *= t;
    }
    slot->bones[BONE_LEFT_FOOT].pos.x = slot->bones[BONE_LEFT_THIGH].pos.x + vx;
    slot->bones[BONE_LEFT_FOOT].pos.y = slot->bones[BONE_LEFT_THIGH].pos.y + vy;
    slot->bones[BONE_LEFT_FOOT].pos.z = slot->bones[BONE_LEFT_THIGH].pos.z + vz;
    vx = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.x - slot->bones[BONE_RIGHT_THIGH].pos.x;
    vy = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.y - slot->bones[BONE_RIGHT_THIGH].pos.y;
    vz = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;
    if (vx * vx + vy * vy + vz * vz > (DIMS.thighLength + DIMS.shinLength - 2.0f) * (DIMS.thighLength + DIMS.shinLength - 2.0f)) {
        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(vx * vx + vy * vy + vz * vz);
        vx *= t;
        vy *= t;
        vz *= t;
    }
    slot->bones[BONE_RIGHT_FOOT].pos.x = slot->bones[BONE_RIGHT_THIGH].pos.x + vx;
    slot->bones[BONE_RIGHT_FOOT].pos.y = slot->bones[BONE_RIGHT_THIGH].pos.y + vy;
    slot->bones[BONE_RIGHT_FOOT].pos.z = slot->bones[BONE_RIGHT_THIGH].pos.z + vz;
    t = 0.1f / sqrtf(sx * sx + sy * sy + sz * sz);
    sx *= t;
    sy *= t;
    sz *= t;
    SolveTwoBoneIkMaybe(&slot->bones[BONE_LEFT_SHIN].pos.x, &slot->bones[BONE_LEFT_SHIN].pos.y, &slot->bones[BONE_LEFT_SHIN].pos.z,
                        slot->bones[BONE_LEFT_THIGH].pos.x, slot->bones[BONE_LEFT_THIGH].pos.y, slot->bones[BONE_LEFT_THIGH].pos.z,
                        slot->bones[BONE_LEFT_FOOT].pos.x, slot->bones[BONE_LEFT_FOOT].pos.y, slot->bones[BONE_LEFT_FOOT].pos.z,
                        DIMS.thighLength * DIMS.thighLength, DIMS.shinLength * DIMS.shinLength,
                        slot->bones[BONE_PELVIS].up.x + sx, slot->bones[BONE_PELVIS].up.y + sy, slot->bones[BONE_PELVIS].up.z + sz);
    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_SHIN].pos.x, &slot->bones[BONE_RIGHT_SHIN].pos.y, &slot->bones[BONE_RIGHT_SHIN].pos.z,
                        slot->bones[BONE_RIGHT_THIGH].pos.x, slot->bones[BONE_RIGHT_THIGH].pos.y, slot->bones[BONE_RIGHT_THIGH].pos.z,
                        slot->bones[BONE_RIGHT_FOOT].pos.x, slot->bones[BONE_RIGHT_FOOT].pos.y, slot->bones[BONE_RIGHT_FOOT].pos.z,
                        DIMS.thighLength * DIMS.thighLength, DIMS.shinLength * DIMS.shinLength,
                        slot->bones[BONE_PELVIS].up.x - sx, slot->bones[BONE_PELVIS].up.y - sy, slot->bones[BONE_PELVIS].up.z - sz);
    slot->bones[BONE_LEFT_FOOT].dir.x = slot->bones[BONE_LEFT_THIGH].dir.x = slot->bones[BONE_LEFT_SHIN].pos.x - slot->bones[BONE_LEFT_THIGH].pos.x;
    slot->bones[BONE_LEFT_FOOT].dir.y = slot->bones[BONE_LEFT_THIGH].dir.y = slot->bones[BONE_LEFT_SHIN].pos.y - slot->bones[BONE_LEFT_THIGH].pos.y;
    slot->bones[BONE_LEFT_FOOT].dir.z = slot->bones[BONE_LEFT_THIGH].dir.z = slot->bones[BONE_LEFT_SHIN].pos.z - slot->bones[BONE_LEFT_THIGH].pos.z;
    slot->bones[BONE_RIGHT_FOOT].dir.x = slot->bones[BONE_RIGHT_THIGH].dir.x = slot->bones[BONE_RIGHT_SHIN].pos.x - slot->bones[BONE_RIGHT_THIGH].pos.x;
    slot->bones[BONE_RIGHT_FOOT].dir.y = slot->bones[BONE_RIGHT_THIGH].dir.y = slot->bones[BONE_RIGHT_SHIN].pos.y - slot->bones[BONE_RIGHT_THIGH].pos.y;
    slot->bones[BONE_RIGHT_FOOT].dir.z = slot->bones[BONE_RIGHT_THIGH].dir.z = slot->bones[BONE_RIGHT_SHIN].pos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;
    SET_BONE_DIR_FROM_BONES(BONE_LEFT_SHIN, BONE_LEFT_FOOT);
    SET_BONE_DIR_FROM_BONES(BONE_RIGHT_SHIN, BONE_RIGHT_FOOT);
    slot->bones[BONE_LEFT_FOOT].up.x = slot->bones[BONE_LEFT_THIGH].up.x = slot->bones[BONE_LEFT_SHIN].up.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + slot->bones[BONE_LEFT_FOOT].pos.x);
    slot->bones[BONE_LEFT_FOOT].up.y = slot->bones[BONE_LEFT_THIGH].up.y = slot->bones[BONE_LEFT_SHIN].up.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + slot->bones[BONE_LEFT_FOOT].pos.y);
    slot->bones[BONE_LEFT_FOOT].up.z = slot->bones[BONE_LEFT_THIGH].up.z = slot->bones[BONE_LEFT_SHIN].up.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + slot->bones[BONE_LEFT_FOOT].pos.z);
    slot->bones[BONE_RIGHT_FOOT].up.x = slot->bones[BONE_RIGHT_THIGH].up.x = slot->bones[BONE_RIGHT_SHIN].up.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + slot->bones[BONE_RIGHT_FOOT].pos.x);
    slot->bones[BONE_RIGHT_FOOT].up.y = slot->bones[BONE_RIGHT_THIGH].up.y = slot->bones[BONE_RIGHT_SHIN].up.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + slot->bones[BONE_RIGHT_FOOT].pos.y);
    slot->bones[BONE_RIGHT_FOOT].up.z = slot->bones[BONE_RIGHT_THIGH].up.z = slot->bones[BONE_RIGHT_SHIN].up.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + slot->bones[BONE_RIGHT_FOOT].pos.z);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_THIGH]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_THIGH]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_SHIN]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_SHIN]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_FOOT]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_FOOT]);
}

s32 SampleYawOnlyAnimToPoseSlot(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    return SampleAnimFrameToPoseSlotYawOnly(playerId, slot, anim, frame);
}

// The rider on a dolphin: the body follows one frame of the dolphin's animation and the hands another.
void BuildRegularPoseDolphinMode(s32 playerId, PoseSlot* slot) {
    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK
    Vec left;
    Vec offset;
    volatile s8 isArm;
    BoneFrame body;
    Vec gripLeft;
    BoneFrame grip;
    JetSki* jetSki;
    s32 key;
    PoseSlot* blendSlot;
    BoneFrame* boneB;
    BoneFrame* boneA;
    BoneFrame* boneC;
    BoneFrame* head;
    BoneFrame* chest;
    BoneFrame* neck;
    s32 skeleton;
    s32 i;
    s32 angle;
    f32 blend;
    f32 t;
    f32 fwdLenSq;
    f32 upScale;
    f32 sinA;
    f32 leftLenSq;
    f32 cosA;
    f32 hintx;
    f32 hinty;
    f32 hintz;

    jetSki = &JetSkis[playerId];
    blendSlot = &DolphinBlendPoseSlot;
    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    if (jetSki->requestedAnimMaybe >= 0) {
        jetSki->requestedAnimMaybe = -2;
        jetSki->getUpHoldTimerMaybe = 180;
    } else if (jetSki->requestedAnimMaybe == -2) {
        if (jetSki->getUpHoldTimerMaybe > 0) {
            jetSki->getUpHoldTimerMaybe--;
        } else {
            jetSki->getUpHoldTimerMaybe--;
            jetSki->requestedAnimMaybe = ANIM_NONE;
        }
    }
    if (jetSki->sideSlipMaybe < 0.0f) {
        blend = -jetSki->sideSlipMaybe;
        key = 7;
    } else {
        key = 6;
        blend = jetSki->sideSlipMaybe;
    }
    blend *= 1.5f;
    if (blend > 1.0f) {
        blend = 1.0f;
    }
    SampleAnimFrameToPoseSlot(playerId, slot, ANIM_JANKY, 5);
    SampleAnimFrameToPoseSlot(playerId, blendSlot, ANIM_JANKY, key);
    BlendPoseSlotsMaybe(slot, slot, blendSlot, blend);

    // The body moves with the dolphin, but not the arms
    JetSkiLocalToWorldForAnimation(jetSki, &DolphinSaddleFrame, &body);
    left.x = body.up.y * body.dir.z - body.up.z * body.dir.y;
    left.y = body.up.z * body.dir.x - body.up.x * body.dir.z;
    left.z = body.up.x * body.dir.y - body.up.y * body.dir.x;
    PSVECNormalize(&left, &left);
    offset.x = body.pos.x + (left.x * DolphinRiderBodyOffsets[jetSki->character].x + body.up.x * DolphinRiderBodyOffsets[jetSki->character].y + body.dir.x * DolphinRiderBodyOffsets[jetSki->character].z) - slot->bones[BONE_PELVIS].pos.x;
    offset.y = body.pos.y + (left.y * DolphinRiderBodyOffsets[jetSki->character].x + body.up.y * DolphinRiderBodyOffsets[jetSki->character].y + body.dir.y * DolphinRiderBodyOffsets[jetSki->character].z) - slot->bones[BONE_PELVIS].pos.y;
    offset.z = body.pos.z + (left.z * DolphinRiderBodyOffsets[jetSki->character].x + body.up.z * DolphinRiderBodyOffsets[jetSki->character].y + body.dir.z * DolphinRiderBodyOffsets[jetSki->character].z) - slot->bones[BONE_PELVIS].pos.z;
    if (PSVECSquareMag(&offset) < 10000.0f) {
        for (i = 0; i < 17; i++) {
            if (!(isArm = i == 11 || i == 14 || i == 12 || i == 15)) {
                slot->bones[i].pos.x += offset.x;
                slot->bones[i].pos.y += offset.y;
                slot->bones[i].pos.z += offset.z;
            }
        }
    }

    // The hands hold the dolphin
    JetSkiLocalToWorldForAnimation(jetSki, &DolphinGripFrame, &grip);
    gripLeft.x = grip.up.y * grip.dir.z - grip.up.z * grip.dir.y;
    gripLeft.y = grip.up.z * grip.dir.x - grip.up.x * grip.dir.z;
    gripLeft.z = grip.up.x * grip.dir.y - grip.up.y * grip.dir.x;
    PSVECNormalize(&gripLeft, &gripLeft);
    slot->bones[BONE_RIGHT_HAND].pos.x = grip.pos.x + (gripLeft.x * DolphinRiderRightHandOffsets[jetSki->character].x + grip.up.x * DolphinRiderRightHandOffsets[jetSki->character].y + grip.dir.x * DolphinRiderRightHandOffsets[jetSki->character].z);
    slot->bones[BONE_RIGHT_HAND].pos.y = grip.pos.y + (gripLeft.y * DolphinRiderRightHandOffsets[jetSki->character].x + grip.up.y * DolphinRiderRightHandOffsets[jetSki->character].y + grip.dir.y * DolphinRiderRightHandOffsets[jetSki->character].z);
    slot->bones[BONE_RIGHT_HAND].pos.z = grip.pos.z + (gripLeft.z * DolphinRiderRightHandOffsets[jetSki->character].x + grip.up.z * DolphinRiderRightHandOffsets[jetSki->character].y + grip.dir.z * DolphinRiderRightHandOffsets[jetSki->character].z);
    VEC3_ADD_SCALED(jetSki->riderJoints[JOINT_RIGHT_GRIP].targetPos, slot->bones[BONE_RIGHT_HAND].pos, slot->bones[BONE_RIGHT_HAND].dir, DIMS.handLength);
    jetSki->riderJoints[JOINT_RIGHT_WRIST].mode = 0;
    boneB = &slot->bones[BONE_RIGHT_UPPER_ARM];
    boneA = &slot->bones[BONE_RIGHT_FOREARM];
    boneC = &slot->bones[BONE_RIGHT_HAND];
    hintx = (-jetSki->forwardDir.x - jetSki->upDir.x) - jetSki->leftDir.x * DolphinRiderElbowOut[jetSki->character];
    hinty = (-jetSki->forwardDir.y - jetSki->upDir.y) - jetSki->leftDir.y * DolphinRiderElbowOut[jetSki->character];
    hintz = (-jetSki->forwardDir.z - jetSki->upDir.z) - jetSki->leftDir.z * DolphinRiderElbowOut[jetSki->character];
    SolveTwoBoneIkMaybe(&boneA->pos.x, &boneA->pos.y, &boneA->pos.z, boneB->pos.x, boneB->pos.y, boneB->pos.z,
                        boneC->pos.x, boneC->pos.y, boneC->pos.z, DIMS.upperArmLength * DIMS.upperArmLength, DIMS.forearmLength * DIMS.forearmLength,
                        hintx, hinty, hintz);
    VEC3_SUB(boneB->dir, boneA->pos, boneB->pos);
    VEC3_SET(boneB->up, jetSki->forwardDir);
    OrthonormalizeBoneFrame(boneB);
    VEC3_SUB(boneA->dir, boneC->pos, boneA->pos);
    VEC3_SET(boneA->up, jetSki->upDir);
    OrthonormalizeBoneFrame(boneA);
    slot->bones[BONE_LEFT_HAND].pos.x = grip.pos.x + (gripLeft.x * DolphinRiderLeftHandOffsets[jetSki->character].x + grip.up.x * DolphinRiderLeftHandOffsets[jetSki->character].y + grip.dir.x * DolphinRiderLeftHandOffsets[jetSki->character].z);
    slot->bones[BONE_LEFT_HAND].pos.y = grip.pos.y + (gripLeft.y * DolphinRiderLeftHandOffsets[jetSki->character].x + grip.up.y * DolphinRiderLeftHandOffsets[jetSki->character].y + grip.dir.y * DolphinRiderLeftHandOffsets[jetSki->character].z);
    slot->bones[BONE_LEFT_HAND].pos.z = grip.pos.z + (gripLeft.z * DolphinRiderLeftHandOffsets[jetSki->character].x + grip.up.z * DolphinRiderLeftHandOffsets[jetSki->character].y + grip.dir.z * DolphinRiderLeftHandOffsets[jetSki->character].z);
    VEC3_ADD_SCALED(jetSki->riderJoints[JOINT_LEFT_GRIP].targetPos, slot->bones[BONE_LEFT_HAND].pos, slot->bones[BONE_LEFT_HAND].dir, DIMS.handLength);
    jetSki->riderJoints[JOINT_LEFT_WRIST].mode = 0;
    boneB = &slot->bones[BONE_LEFT_UPPER_ARM];
    boneA = &slot->bones[BONE_LEFT_FOREARM];
    boneC = &slot->bones[BONE_LEFT_HAND];
    hintx = (-jetSki->forwardDir.x - jetSki->upDir.x) + jetSki->leftDir.x * DolphinRiderElbowOut[jetSki->character];
    hinty = (-jetSki->forwardDir.y - jetSki->upDir.y) + jetSki->leftDir.y * DolphinRiderElbowOut[jetSki->character];
    hintz = (-jetSki->forwardDir.z - jetSki->upDir.z) + jetSki->leftDir.z * DolphinRiderElbowOut[jetSki->character];
    SolveTwoBoneIkMaybe(&boneA->pos.x, &boneA->pos.y, &boneA->pos.z, boneB->pos.x, boneB->pos.y, boneB->pos.z,
                        boneC->pos.x, boneC->pos.y, boneC->pos.z, DIMS.upperArmLength * DIMS.upperArmLength, DIMS.forearmLength * DIMS.forearmLength,
                        hintx, hinty, hintz);
    VEC3_SUB(boneB->dir, boneA->pos, boneB->pos);
    VEC3_SET(boneB->up, jetSki->forwardDir);
    OrthonormalizeBoneFrame(boneB);
    VEC3_SUB(boneA->dir, boneC->pos, boneA->pos);
    VEC3_SET(boneA->up, jetSki->upDir);
    OrthonormalizeBoneFrame(boneA);
    jetSki->riderJoints[JOINT_RIGHT_TOE].mode = 1;
    jetSki->riderJoints[JOINT_LEFT_TOE].mode = 1;
    jetSki->riderJoints[JOINT_LEFT_ANKLE].mode = 1;
    jetSki->riderJoints[JOINT_RIGHT_ANKLE].mode = 1;

    // The neck and the head, which turns with the stick
    chest = &slot->bones[BONE_CHEST];
    neck = &slot->bones[BONE_NECK];
    head = &slot->bones[BONE_HEAD];
    t = DIMS.chestToShoulderLine + DIMS.shoulderLineToNeck;
    neck->pos.x = chest->pos.x + t * chest->dir.x;
    neck->pos.y = chest->pos.y + t * chest->dir.y;
    neck->pos.z = chest->pos.z + t * chest->dir.z;
    VEC3_ADD_SCALED(head->pos, neck->pos, neck->dir, DIMS.neckLength);
    angle = roundToInt(1.2f * jetSki->smoothedStickX) + 0x400;
    fwdLenSq = jetSki->forwardDir.x * jetSki->forwardDir.x + jetSki->forwardDir.z * jetSki->forwardDir.z;
    leftLenSq = jetSki->leftDir.x * jetSki->leftDir.x + jetSki->leftDir.z * jetSki->leftDir.z;
    if (jetSki->upDir.y > 0.0f) {
        upScale = 0.1f;
    } else {
        upScale = 1.0f;
    }
    if (AbsF(fwdLenSq) > 0.0001f) {
        if (AbsF(leftLenSq) > 0.0001f) {
            sinA = SinTable[angle & 0xFFF] / sqrtf(fwdLenSq);
            cosA = SinTable[(angle + 0x400) & 0xFFF] / sqrtf(leftLenSq);
            head->dir.x = sinA * jetSki->forwardDir.x + cosA * jetSki->leftDir.x;
            head->dir.y = upScale * (sinA * jetSki->forwardDir.y + cosA * jetSki->leftDir.y);
            head->dir.z = sinA * jetSki->forwardDir.z + cosA * jetSki->leftDir.z;
            head->up.x = upScale * jetSki->upDir.x;
            head->up.y = 1.0f + upScale * jetSki->upDir.y - upScale;
            head->up.z = upScale * jetSki->upDir.z;
            OrthonormalizeBoneFrame(head);
        }
    }
}

// Samples the animation; with blendA/blendB, the arms are pulled within reach of the chest and solved with IK.
// The legs are solved with IK too. With levelArms, the thighs and the bones from the pelvis up keep only the jet
// ski yaw (TODO: so levelArms may be the wrong name).
s32 BuildPoseFromAnimWithArmIK(s32 playerId, PoseSlot* slot, RiderAnim animIdx, s32 frame, s32 blendA, s32 blendB, s32 levelArms) {
    JetSki* jetSki;
    AnimData* anim;
    AnimTrack* track;
    AnimFrame* animFrame;
    BoneFrame* boneB;
    BoneFrame* boneA;
    BoneFrame* boneC;
    BoneFrame* chest;
    BoneFrame* leftUpperArm;
    BoneFrame* rightUpperArm;
    s32 skeleton;
    s32 i;
    s32 numTracks;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 len;
    f32 t;
    f32 ox;
    f32 oy;
    f32 oz;
    f32 lenSqA;
    f32 lenSqB;
    f32 hintx;
    f32 hinty;
    f32 hintz;

    jetSki = &JetSkis[playerId];
    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;
    if (animIdx >= 26) {
        return -1;
    }
    anim = RiderAnimSets[skeleton][animIdx];
    numTracks = anim->numTracks;
    i = 0;
    do {
        if ((track = anim->tracks[i]) != NULL) {
            break;
        }
    } while (i++ < numTracks);
    if (frame >= track->numFrames) {
        frame = track->numFrames - 1;
    }
    for (i = 0; i < 20; i++) {
        track = anim->tracks[i];
        animFrame = &track->frames[frame];
        switch (i) {
        case BONE_LEFT_FOOT:
        case BONE_LEFT_SHIN:
        case BONE_RIGHT_FOOT:
        case BONE_RIGHT_SHIN:
        case BONE_HANDLEBAR:
        case BONE_STEERING_COLUMN:
        case BONE_JETSKI:
            JetSkiLocalToWorldForAnimation(jetSki, animFrame, &slot->bones[i]);
            break;
        case BONE_LEFT_THIGH:
        case BONE_RIGHT_THIGH:
        case BONE_PELVIS:
        case BONE_ABDOMEN:
        case BONE_CHEST:
        case BONE_NECK:
        case BONE_HEAD:
        case BONE_LEFT_HAND:
        case BONE_LEFT_FOREARM:
        case BONE_LEFT_UPPER_ARM:
        case BONE_RIGHT_HAND:
        case BONE_RIGHT_FOREARM:
        case BONE_RIGHT_UPPER_ARM:
            if (levelArms) {
                AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &slot->bones[i]);
            } else {
                JetSkiLocalToWorldForAnimation(jetSki, animFrame, &slot->bones[i]);
            }
            break;
        }
    }

    for (i = 3; i != 0; i--) {
        if (blendA) {
            track = anim->tracks[BONE_LEFT_HAND];
            animFrame = &track->frames[frame];
            JetSkiLocalToWorldForAnimation(jetSki, animFrame, &slot->bones[BONE_LEFT_HAND]);
            track = anim->tracks[BONE_LEFT_FOREARM];
            animFrame = &track->frames[frame];
            JetSkiLocalToWorldForAnimation(jetSki, animFrame, &slot->bones[BONE_LEFT_FOREARM]);
            dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_LEFT_HAND].pos.x;
            dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_LEFT_HAND].pos.y;
            dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_LEFT_HAND].pos.z;
            if ((len = dx * dx + dy * dy + dz * dz) > (DIMS.forearmLength + DIMS.upperArmLength) * (DIMS.forearmLength + DIMS.upperArmLength)) {
                t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(len);
                slot->bones[BONE_LEFT_UPPER_ARM].pos.x = slot->bones[BONE_LEFT_HAND].pos.x + t * dx;
                slot->bones[BONE_LEFT_UPPER_ARM].pos.y = slot->bones[BONE_LEFT_HAND].pos.y + t * dy;
                slot->bones[BONE_LEFT_UPPER_ARM].pos.z = slot->bones[BONE_LEFT_HAND].pos.z + t * dz;
            }
            dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x;
            dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y;
            dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z;
            t = DIMS.chestToShoulder / sqrtf(dx * dx + dy * dy + dz * dz);
            slot->bones[BONE_LEFT_UPPER_ARM].pos.x = slot->bones[BONE_CHEST].pos.x + t * dx;
            slot->bones[BONE_LEFT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * dy;
            slot->bones[BONE_LEFT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * dz;
        }
        if (blendB) {
            track = anim->tracks[BONE_RIGHT_HAND];
            animFrame = &track->frames[frame];
            JetSkiLocalToWorldForAnimation(jetSki, animFrame, &slot->bones[BONE_RIGHT_HAND]);
            track = anim->tracks[BONE_RIGHT_FOREARM];
            animFrame = &track->frames[frame];
            JetSkiLocalToWorldForAnimation(jetSki, animFrame, &slot->bones[BONE_RIGHT_FOREARM]);
            dx = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - slot->bones[BONE_RIGHT_HAND].pos.x;
            dy = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - slot->bones[BONE_RIGHT_HAND].pos.y;
            dz = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - slot->bones[BONE_RIGHT_HAND].pos.z;
            if ((len = dx * dx + dy * dy + dz * dz) > (DIMS.forearmLength + DIMS.upperArmLength) * (DIMS.forearmLength + DIMS.upperArmLength)) {
                t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(len);
                slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = slot->bones[BONE_RIGHT_HAND].pos.x + t * dx;
                slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_RIGHT_HAND].pos.y + t * dy;
                slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_RIGHT_HAND].pos.z + t * dz;
            }
            dx = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x;
            dy = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y;
            dz = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z;
            t = DIMS.chestToShoulder / sqrtf(dx * dx + dy * dy + dz * dz);
            slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = slot->bones[BONE_CHEST].pos.x + t * dx;
            slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * dy;
            slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * dz;
        }
        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;
        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;
        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;
        t = DIMS.shoulderHalfWidth / sqrtf(dx * dx + dy * dy + dz * dz);
        dx *= t;
        dy *= t;
        dz *= t;
        ox = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.x + slot->bones[BONE_RIGHT_UPPER_ARM].pos.x);
        slot->bones[BONE_LEFT_UPPER_ARM].pos.x = ox + dx;
        oy = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.y + slot->bones[BONE_RIGHT_UPPER_ARM].pos.y);
        slot->bones[BONE_LEFT_UPPER_ARM].pos.y = oy + dy;
        oz = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.z + slot->bones[BONE_RIGHT_UPPER_ARM].pos.z);
        slot->bones[BONE_LEFT_UPPER_ARM].pos.z = oz + dz;
        slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = ox - dx;
        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = oy - dy;
        slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = oz - dz;
    }
    if (blendA) {
        SolveTwoBoneIkMaybe(&slot->bones[BONE_LEFT_FOREARM].pos.x, &slot->bones[BONE_LEFT_FOREARM].pos.y, &slot->bones[BONE_LEFT_FOREARM].pos.z,
                            slot->bones[BONE_LEFT_UPPER_ARM].pos.x, slot->bones[BONE_LEFT_UPPER_ARM].pos.y, slot->bones[BONE_LEFT_UPPER_ARM].pos.z,
                            slot->bones[BONE_LEFT_HAND].pos.x, slot->bones[BONE_LEFT_HAND].pos.y, slot->bones[BONE_LEFT_HAND].pos.z,
                            DIMS.upperArmLength * DIMS.upperArmLength, DIMS.forearmLength * DIMS.forearmLength,
                            slot->bones[BONE_LEFT_FOREARM].pos.x - 0.5 * (slot->bones[BONE_LEFT_HAND].pos.x + slot->bones[BONE_LEFT_UPPER_ARM].pos.x),
                            slot->bones[BONE_LEFT_FOREARM].pos.y - 0.5 * (slot->bones[BONE_LEFT_HAND].pos.y + slot->bones[BONE_LEFT_UPPER_ARM].pos.y),
                            slot->bones[BONE_LEFT_FOREARM].pos.z - 0.5 * (slot->bones[BONE_LEFT_HAND].pos.z + slot->bones[BONE_LEFT_UPPER_ARM].pos.z));
        SET_BONE_DIR_FROM_BONES(BONE_LEFT_UPPER_ARM, BONE_LEFT_FOREARM);
        OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_UPPER_ARM]);
        SET_BONE_DIR_FROM_BONES(BONE_LEFT_FOREARM, BONE_LEFT_HAND);
        OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_FOREARM]);
    }
    if (blendB) {
        SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_FOREARM].pos.x, &slot->bones[BONE_RIGHT_FOREARM].pos.y, &slot->bones[BONE_RIGHT_FOREARM].pos.z,
                            slot->bones[BONE_RIGHT_UPPER_ARM].pos.x, slot->bones[BONE_RIGHT_UPPER_ARM].pos.y, slot->bones[BONE_RIGHT_UPPER_ARM].pos.z,
                            slot->bones[BONE_RIGHT_HAND].pos.x, slot->bones[BONE_RIGHT_HAND].pos.y, slot->bones[BONE_RIGHT_HAND].pos.z,
                            DIMS.upperArmLength * DIMS.upperArmLength, DIMS.forearmLength * DIMS.forearmLength,
                            slot->bones[BONE_RIGHT_FOREARM].pos.x - 0.5 * (slot->bones[BONE_RIGHT_HAND].pos.x + slot->bones[BONE_RIGHT_UPPER_ARM].pos.x),
                            slot->bones[BONE_RIGHT_FOREARM].pos.y - 0.5 * (slot->bones[BONE_RIGHT_HAND].pos.y + slot->bones[BONE_RIGHT_UPPER_ARM].pos.y),
                            slot->bones[BONE_RIGHT_FOREARM].pos.z - 0.5 * (slot->bones[BONE_RIGHT_HAND].pos.z + slot->bones[BONE_RIGHT_UPPER_ARM].pos.z));
        SET_BONE_DIR_FROM_BONES(BONE_RIGHT_UPPER_ARM, BONE_RIGHT_FOREARM);
        OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_UPPER_ARM]);
        SET_BONE_DIR_FROM_BONES(BONE_RIGHT_FOREARM, BONE_RIGHT_HAND);
        OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_FOREARM]);
    }

    // The chest faces between the hands: its up is the cross product of the shoulders' offsets from it
    chest = &slot->bones[BONE_CHEST];
    leftUpperArm = &slot->bones[BONE_LEFT_UPPER_ARM];
    rightUpperArm = &slot->bones[BONE_RIGHT_UPPER_ARM];
    dx = (rightUpperArm->pos.z - chest->pos.z) * (leftUpperArm->pos.y - chest->pos.y) - (rightUpperArm->pos.y - chest->pos.y) * (leftUpperArm->pos.z - chest->pos.z);
    dy = (rightUpperArm->pos.x - chest->pos.x) * (leftUpperArm->pos.z - chest->pos.z) - (rightUpperArm->pos.z - chest->pos.z) * (leftUpperArm->pos.x - chest->pos.x);
    dz = (rightUpperArm->pos.y - chest->pos.y) * (leftUpperArm->pos.x - chest->pos.x) - (rightUpperArm->pos.x - chest->pos.x) * (leftUpperArm->pos.y - chest->pos.y);
    t = 1.0f / sqrtf(dx * dx + dy * dy + dz * dz);
    chest->up.x = t * dx;
    chest->up.y = t * dy;
    chest->up.z = t * dz;
    dx = 0.5 * (leftUpperArm->pos.x + rightUpperArm->pos.x) - chest->pos.x;
    dy = 0.5 * (leftUpperArm->pos.y + rightUpperArm->pos.y) - chest->pos.y;
    dz = 0.5 * (leftUpperArm->pos.z + rightUpperArm->pos.z) - chest->pos.z;
    t = 1.0f / sqrtf(dx * dx + dy * dy + dz * dz);
    chest->dir.x = t * dx;
    chest->dir.y = t * dy;
    chest->dir.z = t * dz;
    VEC3_ADD_SCALED(slot->bones[BONE_NECK].pos, slot->bones[BONE_CHEST].pos, slot->bones[BONE_CHEST].dir, DIMS.chestToShoulderLine + DIMS.shoulderLineToNeck);
    VEC3_ADD_SCALED(slot->bones[BONE_HEAD].pos, slot->bones[BONE_NECK].pos, slot->bones[BONE_NECK].dir, DIMS.neckLength);

    // The legs
    lenSqA = DIMS.thighLength * DIMS.thighLength;
    lenSqB = DIMS.shinLength * DIMS.shinLength;
    boneB = &slot->bones[BONE_RIGHT_THIGH];
    boneA = &slot->bones[BONE_RIGHT_SHIN];
    boneC = &slot->bones[BONE_RIGHT_FOOT];
    hintx = boneA->pos.x - 0.5 * (boneB->pos.x + boneC->pos.x);
    hinty = boneA->pos.y - 0.5 * (boneB->pos.y + boneC->pos.y);
    hintz = boneA->pos.z - 0.5 * (boneB->pos.z + boneC->pos.z);
    SolveTwoBoneIkMaybe(&boneA->pos.x, &boneA->pos.y, &boneA->pos.z, boneB->pos.x, boneB->pos.y, boneB->pos.z,
                        boneC->pos.x, boneC->pos.y, boneC->pos.z, lenSqA, lenSqB, hintx, hinty, hintz);
    VEC3_SUB(boneB->dir, boneA->pos, boneB->pos);
    OrthonormalizeBoneFrame(boneB);
    VEC3_SUB(boneA->dir, boneC->pos, boneA->pos);
    OrthonormalizeBoneFrame(boneA);
    boneA = &slot->bones[BONE_LEFT_SHIN];
    boneB = &slot->bones[BONE_LEFT_THIGH];
    boneC = &slot->bones[BONE_LEFT_FOOT];
    hintx = boneA->pos.x - 0.5 * (boneB->pos.x + boneC->pos.x);
    hinty = boneA->pos.y - 0.5 * (boneB->pos.y + boneC->pos.y);
    hintz = boneA->pos.z - 0.5 * (boneB->pos.z + boneC->pos.z);
    SolveTwoBoneIkMaybe(&boneA->pos.x, &boneA->pos.y, &boneA->pos.z, boneB->pos.x, boneB->pos.y, boneB->pos.z,
                        boneC->pos.x, boneC->pos.y, boneC->pos.z, lenSqA, lenSqB, hintx, hinty, hintz);
    VEC3_SUB(boneB->dir, boneA->pos, boneB->pos);
    OrthonormalizeBoneFrame(boneB);
    VEC3_SUB(boneA->dir, boneC->pos, boneA->pos);
    OrthonormalizeBoneFrame(boneA);

    if (++frame >= track->numFrames) {
        frame = -1;
    }
    return frame;
}

s32 BuildIdlePose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame, s32 blendA, s32 blendB) {
    return BuildPoseFromAnimWithArmIK(playerId, slot, anim, frame, blendA, blendB, 1);
}

// The animation file starts with the number of animations and their offsets; part 0 to 7 is the character.
void CopyJsranimToARAM(FileContents* file, s32 part) {
    u32 i;
    u32 count;
    u32 start;
    u32 size;
    PAD_STACK(8);

    if (part < 0 || part >= 8) {
        return;
    }
    if (part == 0) {
        memset(JsranimAramTable, 0, sizeof(JsranimAramTable));
        DCStoreRange(file->addr, file->length);
    }
    count = *(u32*)file->addr;
    for (i = part * count / 8; i < (part + 1) * count / 8; i++) {
        start = *(u32*)((u8*)file->addr + i * 4 + 4);
        size = OSRoundUp32B((i == count - 1 ? file->length : *(u32*)((u8*)file->addr + (i + 1) * 4 + 4)) - start);
        ARStartDMAWrite((u32)file->addr + start, AramAllocCursor, size);
        while (ARGetDMAStatus()) {
        }
        JsranimAramTable[i / 26][i - i / 26 * 26].aramAddr = AramAllocCursor;
        JsranimAramTable[i / 26][i - i / 26 * 26].length = size;
        AramAllocCursor += size;
    }
}

void CopyMenuanimToARAM(FileContents* file) {
    u32 i;
    u32 count;
    u32 start;
    u32 size;

    memset(MenuanimAramTable, 0, sizeof(MenuanimAramTable));
    DCStoreRange(file->addr, file->length);
    count = *(u32*)file->addr;
    for (i = 0; i < count; i++) {
        start = *(u32*)((u8*)file->addr + i * 4 + 4);
        size = OSRoundUp32B((i == count - 1 ? file->length : *(u32*)((u8*)file->addr + (i + 1) * 4 + 4)) - start);
        ARStartDMAWrite((u32)file->addr + start, AramAllocCursor, size);
        while (ARGetDMAStatus()) {
        }
        MenuanimAramTable[i / 2][i - i / 2 * 2].aramAddr = AramAllocCursor;
        MenuanimAramTable[i / 2][i - i / 2 * 2].length = size;
        AramAllocCursor += size;
    }
}

void LoadRiderAnimsFromARAM(void) {
    JetSki* jetSki;
    u16 numAnims;
    u16 j;
    u16 i;
    u16 numRiders;

    numRiders = NextGameState == 4 ? GameKind.numPlayers : NumCharactersInRace;
    for (i = 0; i < numRiders; i++) {
        jetSki = &JetSkis[i];
        jetSki->e00_riderOrSkeletonIndexMaybe = i;
        if (NextGameState == 4) {
            numAnims = 2;
        } else {
            numAnims = jetSki->isCpuControlled == 0 ? 26 : 8;
        }
        for (j = 0; j < numAnims; j++) {
            CopyAnimFromARAMToSRAM(i, j, NextGameState == 4 ? &MenuanimAramTable[jetSki->character][j] : &JsranimAramTable[jetSki->character][j]);
        }
    }
}

// The copy in main memory starts with an 8-byte header (the number of tracks at 0x4, of frames per track at 0x6),
// then the AnimData, the track pointers, the tracks and the frames.
void CopyAnimFromARAMToSRAM(s32 skeleton, s32 anim, AramFile* file) {
    u16 numTracks;
    u16 numFrames;
    s32 i;
    u32 framesOffset;
    u32 tracksOffset;
    AnimTrack* track;
    PAD_STACK(4);

    if ((CopiedAnim = OSAlloc(file->length)) == NULL) {
        OSPanic(__FILE__, 785, "CopyAnimFromARAMToSRAM: Can't allocate memory for animation");
    }
    DCInvalidateRange(CopiedAnim, file->length);
    ARStartDMARead((u32)CopiedAnim, file->aramAddr, file->length);
    while (ARGetDMAStatus()) {
    }
    numTracks = ((u16*)CopiedAnim)[2];
    numFrames = ((u16*)CopiedAnim)[3];
    CopiedAnim += 8;
    tracksOffset = sizeof(AnimData) + numTracks * sizeof(AnimTrack*);
    framesOffset = tracksOffset + numTracks * sizeof(AnimTrack);
    for (i = 0; i < numTracks; i++) {
        track = (AnimTrack*)(CopiedAnim + tracksOffset + i * sizeof(AnimTrack));
        *(AnimTrack**)(CopiedAnim + sizeof(AnimData) + i * sizeof(AnimTrack*)) = track;
        track->numFrames = numFrames;
        track->frames = (AnimFrame*)(CopiedAnim + framesOffset);
        framesOffset += numFrames * sizeof(AnimFrame);
    }
    RiderAnimSets[skeleton][anim] = (AnimData*)CopiedAnim;
    RiderAnimSets[skeleton][anim]->numTracks = numTracks;
    RiderAnimSets[skeleton][anim]->tracks = (AnimTrack**)(CopiedAnim + sizeof(AnimData));
}

// Sets the modes of the rider's finger and toe joints and the two arm IK flags of BuildPoseFromAnimWithArmIK,
// per character, animation and frame range.
// Each animation is a ladder of frame ranges, and each range sets all six values with MODES.
// TODO: name the characters (the outer case labels).
void SetRiderJointModesForAnimFrame(s32 playerId, RiderAnim anim, s32 frame, s32* outBlendA, s32* outBlendB) {
    JetSki* jetSki = &JetSkis[playerId];
    RiderJoint* joints = jetSki->riderJoints;

    joints[JOINT_LEFT_TOE].mode = 4;
    joints[JOINT_RIGHT_TOE].mode = 4;
    joints[JOINT_LEFT_FINGERS].mode = 2;
    joints[JOINT_RIGHT_FINGERS].mode = 3;
    *outBlendA = 1;
    *outBlendB = 1;
    switch (jetSki->character) {
    case 0:
        switch (anim) {
        case ANIM_BACKWARDS:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 10) {
                MODES(0, 0, 1, 3, 0, 1);
                return;
            }
            if (frame < 15) {
                MODES(1, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 31) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 41) {
                MODES(1, 1, 0, 2, 0, 1);
                return;
            }
            if (frame < 83) {
                MODES(0, 0, 3, 2, 1, 1);
                return;
            }
            if (frame < 93) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 114) {
                MODES(1, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 124) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_JANKY:
            if (frame < 14) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_WAVE_CROWD:
            if (frame < 27) {
                MODES(1, 1, 0, 0, 1, 1);
                return;
            }
            if (frame < 96) {
                MODES(1, 1, 1, 0, 0, 1);
                return;
            }
            if (frame < 116) {
                MODES(1, 1, 0, 0, 0, 1);
                return;
            }
            if (frame < 132) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            MODES(1, 1, 0, 3, 0, 1);
            return;
        case ANIM_GET_UP_FAST:
            if (frame < 22) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 29) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 47) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 52) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 59) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 65) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_GET_UP_STRUGGLE:
            if (frame < 17) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 44) {
                MODES(1, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 53) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 70) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 77) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 86) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_IDLE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 13) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 70) {
                MODES(4, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 82) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_BIG:
            if (frame < 7) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 14) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 20) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 27) {
                MODES(1, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 35) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 56) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 120) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 138) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 13) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 100) {
                MODES(4, 0, 2, 1, 1, 0);
                return;
            }
            if (frame < 119) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_SAD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 16) {
                MODES(4, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 34) {
                MODES(4, 1, 1, 0, 0, 1);
                return;
            }
            if (frame < 37) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 128) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RETIRE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 16) {
                MODES(4, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 34) {
                MODES(4, 1, 1, 0, 0, 1);
                return;
            }
            if (frame < 37) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 103) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            MODES(1, 1, 1, 1, 0, 0);
            return;
        case ANIM_HANDSTAND:
            if (frame < 8) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 13) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 55) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 72) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_STANDING:
            if (frame < 7) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 11) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 29) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 39) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 51) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 58) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 59) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 60) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 81) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 90) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 93) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 99) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_HEEL_CLICKER:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 2) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 28) {
                MODES(1, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 31) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_SMALL:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 31) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_BULLET:
            if (frame < 7) {
                MODES(4, 4, 0, 0, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 18) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 24) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 33) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 43) {
                MODES(0, 0, 0, 1, 0, 0);
                return;
            }
            if (frame < 53) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 59) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 64) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 73) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_LEFT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RIGHT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_NACNAC:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 5) {
                MODES(4, 0, 2, 1, 1, 0);
                return;
            }
            if (frame < 20) {
                MODES(4, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 21) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 22) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 25) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_COWBOY:
            if (frame < 6) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 11) {
                MODES(4, 4, 0, 0, 1, 1);
                return;
            }
            if (frame < 18) {
                MODES(1, 1, 0, 0, 1, 1);
                return;
            }
            if (frame < 47) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 48) {
                MODES(0, 0, 1, 0, 0, 0);
                return;
            }
            if (frame < 60) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 79) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 91) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            if (frame < 102) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 108) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_SUPERMAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 32) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_FLIP_SUB:
            if (frame < 3) {
                MODES(4, 0, 0, 0, 1, 1);
                return;
            }
            if (frame < 10) {
                MODES(4, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 18) {
                MODES(1, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 55) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 64) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 81) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 91) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 96) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 108) {
                MODES(4, 0, 1, 1, 0, 0);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_DODGE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 22) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_DODGE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 22) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_WAVE_CROWD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 16) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 57) {
                MODES(4, 0, 2, 1, 1, 0);
                return;
            }
            MODES(4, 0, 2, 1, 1, 0);
            return;
        }
        return;
    case 1:
        switch (anim) {
        case ANIM_BACKWARDS:
            if (frame < 6) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 14) {
                MODES(4, 4, 1, 0, 0, 1);
                return;
            }
            if (frame < 18) {
                MODES(1, 4, 1, 0, 0, 1);
                return;
            }
            if (frame < 42) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 50) {
                MODES(1, 1, 3, 2, 1, 1);
                return;
            }
            if (frame < 94) {
                MODES(0, 0, 3, 2, 1, 1);
                return;
            }
            if (frame < 104) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 133) {
                MODES(1, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 143) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_JANKY:
            if (frame < 14) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_WAVE_CROWD:
            if (frame < 95) {
                MODES(1, 1, 0, 1, 1, 0);
                return;
            }
            if (frame < 119) {
                MODES(1, 1, 0, 1, 1, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 0, 3, 1, 1);
                return;
            }
            MODES(1, 1, 0, 3, 1, 1);
            return;
        case ANIM_GET_UP_FAST:
            if (frame < 29) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 38) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 56) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 62) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 75) {
                MODES(1, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 93) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 101) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_GET_UP_STRUGGLE:
            if (frame < 20) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 86) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 92) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 99) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 116) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 124) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_IDLE:
            if (frame < 47) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 110) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_CELEBRATE_BIG:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 45) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 142) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE:
            if (frame < 5) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 119) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_SAD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 0, 1, 1, 0);
                return;
            }
            return;
        case ANIM_RETIRE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 45) {
                MODES(4, 4, 0, 1, 1, 0);
                return;
            }
            if (frame < 64) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 87) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 99) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            MODES(1, 1, 1, 1, 0, 0);
            return;
        case ANIM_HANDSTAND:
            if (frame < 10) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 59) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 76) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_STANDING:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 33) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 36) {
                MODES(0, 0, 1, 3, 0, 1);
                return;
            }
            if (frame < 49) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 56) {
                MODES(1, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 66) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 67) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 74) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 86) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 100) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_HEEL_CLICKER:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 31) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_SMALL:
            if (frame < 3) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 35) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_BULLET:
            if (frame < 3) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 14) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 53) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 57) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 63) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 69) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 75) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_LEFT_CANCAN:
            if (frame < 4) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 26) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RIGHT_CANCAN:
            if (frame < 4) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 26) {
                MODES(1, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_NACNAC:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 3) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 20) {
                MODES(4, 1, 0, 1, 1, 0);
                return;
            }
            if (frame < 23) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_COWBOY:
            if (frame < 9) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 18) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 28) {
                MODES(1, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 32) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 46) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 51) {
                MODES(1, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 76) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 92) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 100) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 111) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_SUPERMAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 32) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_FLIP_SUB:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 10) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 22) {
                MODES(1, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 33) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 63) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 79) {
                MODES(1, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 87) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 98) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 113) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 32) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 32) {
                MODES(1, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_DODGE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 24) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_DODGE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 24) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_WAVE_CROWD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 54) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            MODES(4, 4, 2, 1, 1, 0);
            return;
        }
        return;
    case 2:
        switch (anim) {
        case ANIM_BACKWARDS:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 14) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 37) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 56) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 64) {
                MODES(0, 0, 3, 2, 1, 1);
                return;
            }
            if (frame < 76) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 85) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 100) {
                MODES(1, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 104) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 114) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_JANKY:
            if (frame < 14) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_WAVE_CROWD:
            if (frame < 1) {
                MODES(1, 1, 0, 1, 1, 0);
                return;
            }
            if (frame < 89) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 119) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 134) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            MODES(1, 1, 0, 3, 0, 1);
            return;
        case ANIM_GET_UP_FAST:
            if (frame < 16) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 48) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 53) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 55) {
                MODES(1, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 62) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 70) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_GET_UP_STRUGGLE:
            if (frame < 13) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 42) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 64) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 72) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 85) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 92) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 97) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_IDLE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 5) {
                MODES(4, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 19) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 131) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 145) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 150) {
                MODES(4, 0, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_BIG:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 7) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 12) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 18) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 20) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 24) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 26) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 36) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 136) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 12) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 26) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 101) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 119) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            return;
        case ANIM_SAD:
            if (frame < 22) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 131) {
                MODES(4, 4, 0, 0, 1, 1);
                return;
            }
            if (frame < 149) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RETIRE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 19) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 86) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            MODES(1, 1, 1, 1, 0, 0);
            return;
        case ANIM_HANDSTAND:
            if (frame < 7) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 13) {
                MODES(1, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 54) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 69) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_STANDING:
            if (frame < 5) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 20) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 29) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 39) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 56) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 57) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 58) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 79) {
                MODES(1, 1, 0, 0, 1, 1);
                return;
            }
            if (frame < 93) {
                MODES(4, 0, 0, 0, 1, 1);
                return;
            }
            if (frame < 98) {
                MODES(4, 0, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_HEEL_CLICKER:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 31) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_SMALL:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 25) {
                MODES(4, 0, 2, 1, 1, 0);
                return;
            }
            if (frame < 30) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_BULLET:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 6) {
                MODES(4, 4, 0, 0, 1, 1);
                return;
            }
            if (frame < 12) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 17) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 21) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 41) {
                MODES(0, 0, 0, 1, 0, 0);
                return;
            }
            if (frame < 47) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 50) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 57) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 67) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            return;
        case ANIM_LEFT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 29) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RIGHT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 29) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_NACNAC:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 4) {
                MODES(4, 0, 2, 1, 1, 0);
                return;
            }
            if (frame < 20) {
                MODES(4, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 21) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 24) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_COWBOY:
            if (frame < 5) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 28) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 34) {
                MODES(0, 0, 1, 0, 0, 0);
                return;
            }
            if (frame < 57) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 60) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 69) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 76) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 82) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 88) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 95) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_SUPERMAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 32) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_FLIP_SUB:
            if (frame < 3) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 16) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 22) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            if (frame < 39) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 50) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 58) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 74) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 83) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 99) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 38) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 38) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_DODGE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 24) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_DODGE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 24) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_CELEBRATE_WAVE_CROWD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 54) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            MODES(4, 4, 1, 1, 0, 0);
            return;
        }
        return;
    case 3:
        switch (anim) {
        case ANIM_BACKWARDS:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 1, 0, 0, 1);
                return;
            }
            if (frame < 15) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 27) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 31) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 41) {
                MODES(1, 1, 1, 2, 0, 1);
                return;
            }
            if (frame < 84) {
                MODES(0, 0, 3, 2, 1, 1);
                return;
            }
            if (frame < 92) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 113) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 124) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            return;
        case ANIM_JANKY:
            if (frame < 14) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            return;
        case ANIM_WAVE_CROWD:
            if (frame < 111) {
                MODES(1, 1, 1, 0, 0, 1);
                return;
            }
            if (frame < 123) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            MODES(1, 1, 0, 3, 0, 1);
            return;
        case ANIM_GET_UP_FAST:
            if (frame < 9) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 24) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 46) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 54) {
                MODES(1, 4, 0, 3, 0, 1);
                return;
            }
            if (frame < 59) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 65) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_GET_UP_STRUGGLE:
            if (frame < 4) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 9) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 28) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 47) {
                MODES(1, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 57) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 74) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 86) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 94) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 97) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_IDLE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 75) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 84) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_BIG:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 30) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 41) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 47) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 61) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 73) {
                MODES(1, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 104) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 107) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            if (frame < 132) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 144) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 119) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_SAD:
            if (frame < 11) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_RETIRE:
            if (frame < 14) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 32) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 64) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            MODES(1, 1, 1, 1, 0, 0);
            return;
        case ANIM_HANDSTAND:
            if (frame < 7) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 12) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 50) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 68) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_STANDING:
            if (frame < 7) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 11) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 29) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 38) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 51) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 58) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 59) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 60) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 63) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 82) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 91) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 93) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 99) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_HEEL_CLICKER:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 31) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_SMALL:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 30) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_BULLET:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 7) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 15) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 28) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 29) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 48) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 56) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 64) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 73) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            return;
        case ANIM_LEFT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 27) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RIGHT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 27) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_NACNAC:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 4) {
                MODES(4, 0, 2, 1, 1, 0);
                return;
            }
            if (frame < 20) {
                MODES(4, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 21) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 25) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_COWBOY:
            if (frame < 5) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 0, 0, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(1, 1, 0, 0, 1, 1);
                return;
            }
            if (frame < 32) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 45) {
                MODES(1, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 57) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 68) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 70) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 87) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 93) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 99) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 106) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_SUPERMAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 32) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_FLIP_SUB:
            if (frame < 9) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 19) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 25) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 41) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 54) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 63) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 80) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 90) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 92) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            if (frame < 102) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 108) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 30) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 30) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_DODGE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 21) {
                MODES(1, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 24) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_DODGE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 21) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 24) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_WAVE_CROWD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 54) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            MODES(4, 4, 1, 3, 0, 1);
            return;
        }
        return;
    case 4:
        switch (anim) {
        case ANIM_BACKWARDS:
            if (frame < 4) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 6) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 13) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 18) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 20) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 37) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 40) {
                MODES(0, 0, 0, 1, 0, 0);
                return;
            }
            if (frame < 48) {
                MODES(0, 0, 1, 2, 0, 1);
                return;
            }
            if (frame < 85) {
                MODES(0, 0, 3, 2, 1, 1);
                return;
            }
            if (frame < 94) {
                MODES(1, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 110) {
                MODES(1, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 113) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 125) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_JANKY:
            if (frame < 14) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_WAVE_CROWD:
            if (frame < 99) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 121) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 139) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            MODES(1, 1, 0, 3, 0, 1);
            return;
        case ANIM_GET_UP_FAST:
            if (frame < 13) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 26) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 43) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 49) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 52) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 59) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 66) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_GET_UP_STRUGGLE:
            if (frame < 27) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 40) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 58) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 66) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 70) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 75) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 82) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_IDLE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 46) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 89) {
                MODES(1, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 91) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 101) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_BIG:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 23) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 35) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 50) {
                MODES(4, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 125) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 139) {
                MODES(4, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 119) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_SAD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 89) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RETIRE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 12) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 64) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 83) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 99) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 111) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 124) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            MODES(1, 1, 1, 1, 0, 0);
            return;
        case ANIM_HANDSTAND:
            if (frame < 6) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 11) {
                MODES(1, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 55) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 71) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_STANDING:
            if (frame < 7) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 27) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 36) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 47) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 58) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 59) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 60) {
                MODES(0, 0, 0, 0, 1, 1);
                return;
            }
            if (frame < 80) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 91) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 95) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 99) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_HEEL_CLICKER:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 31) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_SMALL:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 26) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 31) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_BULLET:
            if (frame < 8) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 14) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 20) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 32) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 38) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 51) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 54) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 60) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 70) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            return;
        case ANIM_LEFT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RIGHT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_NACNAC:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 4) {
                MODES(4, 0, 2, 1, 1, 0);
                return;
            }
            if (frame < 20) {
                MODES(4, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 21) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 24) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_COWBOY:
            if (frame < 5) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 7) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 15) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 37) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 45) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 58) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 72) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 95) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 100) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 110) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_SUPERMAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 33) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_FLIP_SUB:
            if (frame < 3) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 17) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 23) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            if (frame < 41) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 53) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 61) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 78) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 85) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 87) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            if (frame < 104) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 27) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 27) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_DODGE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 39) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_DODGE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 39) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_CELEBRATE_WAVE_CROWD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 54) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            MODES(4, 4, 2, 1, 1, 0);
            return;
        }
        return;
    case 5:
        switch (anim) {
        case ANIM_BACKWARDS:
            if (frame < 9) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 16) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 22) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 42) {
                MODES(1, 1, 0, 0, 0, 1);
                return;
            }
            if (frame < 47) {
                MODES(1, 1, 3, 0, 1, 1);
                return;
            }
            if (frame < 68) {
                MODES(1, 1, 3, 2, 1, 1);
                return;
            }
            if (frame < 69) {
                MODES(0, 0, 3, 2, 1, 1);
                return;
            }
            if (frame < 84) {
                MODES(1, 1, 3, 2, 1, 1);
                return;
            }
            if (frame < 91) {
                MODES(1, 1, 1, 2, 0, 1);
                return;
            }
            if (frame < 106) {
                MODES(1, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 114) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 134) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_JANKY:
            if (frame < 14) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_WAVE_CROWD:
            if (frame < 115) {
                MODES(1, 1, 0, 0, 1, 1);
                return;
            }
            if (frame < 129) {
                MODES(1, 1, 0, 1, 1, 0);
                return;
            }
            if (frame < 139) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            MODES(1, 1, 2, 3, 1, 1);
            return;
        case ANIM_GET_UP_FAST:
            if (frame < 27) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 35) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 45) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 70) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 78) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 82) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 90) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_GET_UP_STRUGGLE:
            if (frame < 26) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 42) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 52) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 71) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 79) {
                MODES(1, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 99) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_IDLE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 46) {
                MODES(1, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 101) {
                MODES(0, 1, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_BIG:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 44) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 131) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 1, 0, 0, 0);
                return;
            }
            return;
        case ANIM_CELEBRATE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 119) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_SAD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 27) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 60) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 143) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RETIRE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 27) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 60) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 86) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            if (frame < 128) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            MODES(1, 1, 1, 1, 0, 0);
            return;
        case ANIM_HANDSTAND:
            if (frame < 15) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 19) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 61) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 79) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_STANDING:
            if (frame < 7) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 11) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 29) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 38) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 51) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 58) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 59) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 60) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 63) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 82) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 91) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 93) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 99) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_HEEL_CLICKER:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 31) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_SMALL:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 27) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_BULLET:
            if (frame < 1) {
                MODES(4, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(1, 0, 0, 0, 1, 1);
                return;
            }
            if (frame < 33) {
                MODES(1, 1, 0, 0, 1, 1);
                return;
            }
            if (frame < 40) {
                MODES(0, 0, 0, 0, 1, 1);
                return;
            }
            if (frame < 53) {
                MODES(1, 1, 0, 0, 1, 1);
                return;
            }
            if (frame < 59) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 64) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 79) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_LEFT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RIGHT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_NACNAC:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 4) {
                MODES(0, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 20) {
                MODES(1, 4, 0, 1, 0, 0);
                return;
            }
            if (frame < 21) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 25) {
                MODES(1, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_COWBOY:
            if (frame < 5) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 0, 0, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(1, 1, 0, 0, 1, 1);
                return;
            }
            if (frame < 32) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 45) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 57) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 68) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 70) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 87) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 93) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 99) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 106) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_SUPERMAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 32) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_FLIP_SUB:
            if (frame < 9) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 19) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 25) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 41) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 54) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 63) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 80) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 90) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 92) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            if (frame < 102) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 108) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 23) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 25) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 23) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 25) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_DODGE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 25) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_DODGE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 25) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_CELEBRATE_WAVE_CROWD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 54) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            MODES(4, 4, 1, 3, 0, 1);
            return;
        }
        return;
    case 6:
        switch (anim) {
        case ANIM_BACKWARDS:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 11) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 16) {
                MODES(4, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 23) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 37) {
                MODES(1, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 52) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 56) {
                MODES(0, 0, 3, 2, 1, 1);
                return;
            }
            if (frame < 67) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 74) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 77) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 90) {
                MODES(1, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 95) {
                MODES(1, 1, 2, 0, 1, 0);
                return;
            }
            if (frame < 103) {
                MODES(4, 4, 2, 0, 1, 0);
                return;
            }
            if (frame < 107) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_JANKY:
            if (frame < 14) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_WAVE_CROWD:
            if (frame < 30) {
                MODES(1, 1, 0, 0, 1, 1);
                return;
            }
            if (frame < 65) {
                MODES(1, 1, 1, 0, 0, 1);
                return;
            }
            if (frame < 103) {
                MODES(1, 1, 0, 0, 0, 1);
                return;
            }
            if (frame < 113) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 118) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            MODES(1, 1, 0, 3, 0, 1);
            return;
        case ANIM_GET_UP_FAST:
            if (frame < 16) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 29) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 47) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 52) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 60) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 70) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 79) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_GET_UP_STRUGGLE:
            if (frame < 3) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 22) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 47) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 56) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 71) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 79) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 82) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 97) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_IDLE:
            if (frame < 60) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_BIG:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 19) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 26) {
                MODES(4, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 36) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 46) {
                MODES(1, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 50) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 76) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 92) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 138) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            return;
        case ANIM_CELEBRATE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 18) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 104) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 119) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            return;
        case ANIM_SAD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 82) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 2, 0, 1, 0);
                return;
            }
            return;
        case ANIM_RETIRE:
            if (frame < 14) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 25) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 43) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 76) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            MODES(1, 1, 1, 1, 0, 0);
            return;
        case ANIM_HANDSTAND:
            if (frame < 5) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 10) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 47) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 61) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_STANDING:
            if (frame < 5) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 20) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 29) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 39) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 56) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 57) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 58) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 77) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 94) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            return;
        case ANIM_HEEL_CLICKER:
            if (frame < 4) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 26) {
                MODES(1, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 31) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_SMALL:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 31) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_BULLET:
            if (frame < 4) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 14) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 21) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 38) {
                MODES(0, 0, 0, 1, 0, 0);
                return;
            }
            if (frame < 45) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 50) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 56) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 61) {
                MODES(1, 4, 1, 0, 0, 0);
                return;
            }
            if (frame < 65) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_LEFT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 27) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RIGHT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 27) {
                MODES(1, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_NACNAC:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 3) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 4) {
                MODES(4, 4, 1, 0, 0, 0);
                return;
            }
            if (frame < 19) {
                MODES(4, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 20) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 21) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 23) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 27) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_COWBOY:
            if (frame < 5) {
                MODES(4, 4, 0, 0, 1, 1);
                return;
            }
            if (frame < 12) {
                MODES(4, 4, 0, 0, 1, 1);
                return;
            }
            if (frame < 18) {
                MODES(1, 1, 0, 0, 1, 1);
                return;
            }
            if (frame < 36) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 46) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 58) {
                MODES(1, 0, 0, 1, 0, 0);
                return;
            }
            if (frame < 66) {
                MODES(1, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 75) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 81) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 99) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            return;
        case ANIM_SUPERMAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 3) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 26) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 33) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_FLIP_SUB:
            if (frame < 9) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 18) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 20) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            if (frame < 39) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 49) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 57) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 82) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 93) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 21) {
                MODES(1, 1, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 22) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_DODGE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 24) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_DODGE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 24) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_CELEBRATE_WAVE_CROWD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 54) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            MODES(4, 4, 1, 1, 0, 0);
            return;
        }
        return;
    case 7:
        switch (anim) {
        case ANIM_BACKWARDS:
            if (frame < 4) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 15) {
                MODES(4, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 21) {
                MODES(1, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 38) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 82) {
                MODES(0, 0, 3, 2, 1, 1);
                return;
            }
            if (frame < 95) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 101) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 107) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 115) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 129) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_JANKY:
            if (frame < 14) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_WAVE_CROWD:
            if (frame < 102) {
                MODES(1, 1, 1, 0, 0, 1);
                return;
            }
            if (frame < 119) {
                MODES(1, 1, 0, 0, 0, 1);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            MODES(1, 1, 0, 3, 0, 1);
            return;
        case ANIM_GET_UP_FAST:
            if (frame < 19) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 36) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 63) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 78) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 81) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 86) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_GET_UP_STRUGGLE:
            if (frame < 27) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 40) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 47) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 79) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 86) {
                MODES(0, 0, 0, 3, 0, 1);
                return;
            }
            if (frame < 94) {
                MODES(0, 1, 1, 0, 0, 1);
                return;
            }
            if (frame < 101) {
                MODES(1, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 109) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_IDLE:
            if (frame < 79) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_BIG:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 64) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 67) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 139) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 44) {
                MODES(4, 4, 0, 1, 1, 0);
                return;
            }
            if (frame < 107) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 119) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            return;
        case ANIM_SAD:
            if (frame < 149) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RETIRE:
            if (frame < 7) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 56) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 68) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 97) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 111) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            MODES(1, 1, 1, 1, 0, 0);
            return;
        case ANIM_HANDSTAND:
            if (frame < 8) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 14) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 57) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 74) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_STANDING:
            if (frame < 7) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 27) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 36) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 47) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 58) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 59) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 60) {
                MODES(0, 0, 0, 0, 1, 1);
                return;
            }
            if (frame < 80) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 91) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 95) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 99) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_HEEL_CLICKER:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 31) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_SMALL:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 21) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_BULLET:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 10) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 21) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 39) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 40) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 53) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 63) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 69) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 80) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_LEFT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RIGHT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_NACNAC:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 4) {
                MODES(4, 0, 2, 1, 1, 0);
                return;
            }
            if (frame < 20) {
                MODES(4, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 21) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 24) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_COWBOY:
            if (frame < 5) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 0, 0, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(1, 1, 0, 0, 1, 1);
                return;
            }
            if (frame < 32) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 45) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 57) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 68) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 70) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 87) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 93) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 99) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 106) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_SUPERMAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 33) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_FLIP_SUB:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 19) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 29) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 43) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 56) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 65) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 83) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 93) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 102) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 112) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 28) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 28) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_DODGE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_DODGE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_CELEBRATE_WAVE_CROWD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 54) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            MODES(4, 4, 2, 1, 1, 0);
            return;
        }
        return;
    }
}
