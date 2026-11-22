#include <dolphin.h>
#include <placeholder.h>
#include <libc/math.h>
#include <libc/string.h>
#include <wr/filecontents.h>
#include <wr/gamekind.h>
#include <wr/jetski.h>
#include <wr/mathUnk_80099F88.h>
#include <wr/rideranim.h>
#include <wr/wrAnim.h>
#include <wr/wrRider.h>

// The rider's poses built from the animations, and the copies of the animations between ARAM and main memory.

extern JetSki JetSkis[];
extern s32 NextGameState;
extern s32 NumCharactersInRace;
extern u32 AramAllocCursor;

AramFile JsranimAramTable[8][26]; // [character][anim]
AramFile MenuanimAramTable[8][2]; // [character][anim]
static u8* lbl_80691440; // TODO: name. The animation being copied to main memory

extern f32 SinTable[4096];
extern AnimFrame lbl_805B0140; // the dolphin's frame that the body follows, set by the dolphin's drawing
extern AnimFrame lbl_805B014C; // the dolphin's frame that the hands hold
extern PoseSlot lbl_80690878; // TODO: name. A second pose to blend with
extern const Vec lbl_8016F920[8]; // [character], where the body sits in lbl_805B0140's frame
extern const Vec lbl_8016F980[8]; // [character], bone 14 in lbl_805B014C's frame
extern const Vec lbl_8016F9E0[8]; // [character], bone 11 in lbl_805B014C's frame
extern const f32 lbl_8016FA40[8]; // [character], how far the elbows point out

#define DIMS lbl_805A4640.dims[skeleton]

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
    JetSkiLocalToWorldForAnimation(jetSki, &frames[1], &slot->bones[19]);
    JetSkiLocalToWorldForAnimation(jetSki, &frames[0], &slot->bones[18]);
    JetSkiLocalToWorldForAnimation(jetSki, &frame17, &slot->bones[17]);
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
// TODO: every instruction matches but the first load (position.x before riderJoints[4].pos.x), and the
// callee-saved registers rotate: the original has jetSki in r31, slot in r30, anim in r24 and skeleton in r23,
// ours has skeleton in r31. Declaration order, initializers and the type of skeleton (all but s16, which adds an
// extsh) don't change it.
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
    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    anim = RiderAnimSets[skeleton][1];
    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[19]->frames, &slot->bones[19]);
    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[18]->frames, &slot->bones[18]);
    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[17]->frames, &slot->bones[17]);
    dx = jetSki->riderJoints[4].pos.x - jetSki->position.x;
    dy = jetSki->riderJoints[4].pos.y - jetSki->position.y;
    dz = jetSki->riderJoints[4].pos.z - jetSki->position.z;
    t = sqrt(dx * dx + dy * dy + dz * dz);
    if (t > 999999.0f) {
        return;
    }

    // The joints fall; those very high up bounce down
    for (joint = &jetSki->riderJoints[20]; joint >= jetSki->riderJoints; joint--) {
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
    dx = jetSki->riderJoints[1].targetPos.x - jetSki->riderJoints[3].targetPos.x;
    dy = jetSki->riderJoints[1].targetPos.y - jetSki->riderJoints[3].targetPos.y;
    dz = jetSki->riderJoints[1].targetPos.z - jetSki->riderJoints[3].targetPos.z;
    t = (DIMS.unkC + DIMS.unk8) / sqrtf(dx * dx + dy * dy + dz * dz);
    dx *= t;
    dy *= t;
    dz *= t;
    jetSki->riderJoints[1].targetPos.x = jetSki->riderJoints[3].targetPos.x + dx;
    jetSki->riderJoints[1].targetPos.y = jetSki->riderJoints[3].targetPos.y + dy;
    jetSki->riderJoints[1].targetPos.z = jetSki->riderJoints[3].targetPos.z + dz;
    jetSki->riderJoints[4].targetPos.x = jetSki->riderJoints[3].targetPos.x - slot->bones[7].dir.x * DIMS.unk10;
    jetSki->riderJoints[4].targetPos.y = jetSki->riderJoints[3].targetPos.y - slot->bones[7].dir.y * DIMS.unk10;
    jetSki->riderJoints[4].targetPos.z = jetSki->riderJoints[3].targetPos.z - slot->bones[7].dir.z * DIMS.unk10;
    t = DIMS.unkC / (DIMS.unkC + DIMS.unk8);
    mx = jetSki->riderJoints[3].targetPos.x + t * dx;
    my = jetSki->riderJoints[3].targetPos.y + t * dy;
    mz = jetSki->riderJoints[3].targetPos.z + t * dz;
    sx = jetSki->riderJoints[5].targetPos.x - jetSki->riderJoints[13].targetPos.x;
    sy = jetSki->riderJoints[5].targetPos.y - jetSki->riderJoints[13].targetPos.y;
    sz = jetSki->riderJoints[5].targetPos.z - jetSki->riderJoints[13].targetPos.z;
    t = DIMS.unk1C / sqrtf(sx * sx + sy * sy + sz * sz);
    sx *= t;
    sy *= t;
    sz *= t;
    jetSki->riderJoints[5].targetPos.x = mx + sx;
    jetSki->riderJoints[5].targetPos.y = my + sy;
    jetSki->riderJoints[5].targetPos.z = mz + sz;
    jetSki->riderJoints[13].targetPos.x = mx - sx;
    jetSki->riderJoints[13].targetPos.y = my - sy;
    jetSki->riderJoints[13].targetPos.z = mz - sz;

    // The hips
    dx = 0.5 * (jetSki->riderJoints[9].targetPos.x + jetSki->riderJoints[17].targetPos.x) - jetSki->riderJoints[1].targetPos.x;
    dy = 0.5 * (jetSki->riderJoints[9].targetPos.y + jetSki->riderJoints[17].targetPos.y) - jetSki->riderJoints[1].targetPos.y;
    dz = 0.5 * (jetSki->riderJoints[9].targetPos.z + jetSki->riderJoints[17].targetPos.z) - jetSki->riderJoints[1].targetPos.z;
    t = DIMS.unk14 / sqrtf(dx * dx + dy * dy + dz * dz);
    mx = jetSki->riderJoints[4].targetPos.x + t * dx;
    my = jetSki->riderJoints[4].targetPos.y + t * dy;
    mz = jetSki->riderJoints[4].targetPos.z + t * dz;
    sx = jetSki->riderJoints[9].targetPos.x - jetSki->riderJoints[17].targetPos.x;
    sy = jetSki->riderJoints[9].targetPos.y - jetSki->riderJoints[17].targetPos.y;
    sz = jetSki->riderJoints[9].targetPos.z - jetSki->riderJoints[17].targetPos.z;
    t = DIMS.unk18 / sqrtf(sx * sx + sy * sy + sz * sz);
    sx *= t;
    sy *= t;
    sz *= t;
    jetSki->riderJoints[9].targetPos.x = mx + sx;
    jetSki->riderJoints[9].targetPos.y = my + sy;
    jetSki->riderJoints[9].targetPos.z = mz + sz;
    jetSki->riderJoints[17].targetPos.x = mx - sx;
    jetSki->riderJoints[17].targetPos.y = my - sy;
    jetSki->riderJoints[17].targetPos.z = mz - sz;

    // The limbs are pushed away from the body: the arms from the other hip and the neck, the legs from the neck
    dx = jetSki->riderJoints[6].targetPos.x - jetSki->riderJoints[17].targetPos.x;
    dy = jetSki->riderJoints[6].targetPos.y - jetSki->riderJoints[17].targetPos.y;
    dz = jetSki->riderJoints[6].targetPos.z - jetSki->riderJoints[17].targetPos.z;
    t = 2.0f / sqrtf(dx * dx + dy * dy + dz * dz);
    jetSki->riderJoints[6].targetPos.x += t * dx;
    jetSki->riderJoints[6].targetPos.y += t * dy;
    jetSki->riderJoints[6].targetPos.z += t * dz;
    dx = jetSki->riderJoints[7].targetPos.x - jetSki->riderJoints[17].targetPos.x;
    dy = jetSki->riderJoints[7].targetPos.y - jetSki->riderJoints[17].targetPos.y;
    dz = jetSki->riderJoints[7].targetPos.z - jetSki->riderJoints[17].targetPos.z;
    t = 4.0f / sqrtf(dx * dx + dy * dy + dz * dz);
    jetSki->riderJoints[7].targetPos.x += t * dx;
    jetSki->riderJoints[7].targetPos.y += t * dy;
    jetSki->riderJoints[7].targetPos.z += t * dz;
    dx = jetSki->riderJoints[8].targetPos.x - jetSki->riderJoints[17].targetPos.x;
    dy = jetSki->riderJoints[8].targetPos.y - jetSki->riderJoints[17].targetPos.y;
    dz = jetSki->riderJoints[8].targetPos.z - jetSki->riderJoints[17].targetPos.z;
    t = 6.0f / sqrtf(dx * dx + dy * dy + dz * dz);
    jetSki->riderJoints[8].targetPos.x += t * dx;
    jetSki->riderJoints[8].targetPos.y += t * dy;
    jetSki->riderJoints[8].targetPos.z += t * dz;
    dx = jetSki->riderJoints[14].targetPos.x - jetSki->riderJoints[9].targetPos.x;
    dy = jetSki->riderJoints[14].targetPos.y - jetSki->riderJoints[9].targetPos.y;
    dz = jetSki->riderJoints[14].targetPos.z - jetSki->riderJoints[9].targetPos.z;
    t = 2.0f / sqrtf(dx * dx + dy * dy + dz * dz);
    jetSki->riderJoints[14].targetPos.x += t * dx;
    jetSki->riderJoints[14].targetPos.y += t * dy;
    jetSki->riderJoints[14].targetPos.z += t * dz;
    dx = jetSki->riderJoints[15].targetPos.x - jetSki->riderJoints[9].targetPos.x;
    dy = jetSki->riderJoints[15].targetPos.y - jetSki->riderJoints[9].targetPos.y;
    dz = jetSki->riderJoints[15].targetPos.z - jetSki->riderJoints[9].targetPos.z;
    t = 4.0f / sqrtf(dx * dx + dy * dy + dz * dz);
    jetSki->riderJoints[15].targetPos.x += t * dx;
    jetSki->riderJoints[15].targetPos.y += t * dy;
    jetSki->riderJoints[15].targetPos.z += t * dz;
    dx = jetSki->riderJoints[16].targetPos.x - jetSki->riderJoints[9].targetPos.x;
    dy = jetSki->riderJoints[16].targetPos.y - jetSki->riderJoints[9].targetPos.y;
    dz = jetSki->riderJoints[16].targetPos.z - jetSki->riderJoints[9].targetPos.z;
    t = 6.0f / sqrtf(dx * dx + dy * dy + dz * dz);
    jetSki->riderJoints[16].targetPos.x += t * dx;
    jetSki->riderJoints[16].targetPos.y += t * dy;
    jetSki->riderJoints[16].targetPos.z += t * dz;
    dx = jetSki->riderJoints[10].targetPos.x - jetSki->riderJoints[1].targetPos.x;
    dy = jetSki->riderJoints[10].targetPos.y - jetSki->riderJoints[1].targetPos.y;
    dz = jetSki->riderJoints[10].targetPos.z - jetSki->riderJoints[1].targetPos.z;
    t = 2.0f / sqrtf(dx * dx + dy * dy + dz * dz);
    jetSki->riderJoints[10].targetPos.x += t * dx;
    jetSki->riderJoints[10].targetPos.y += t * dy;
    jetSki->riderJoints[10].targetPos.z += t * dz;
    dx = jetSki->riderJoints[11].targetPos.x - jetSki->riderJoints[1].targetPos.x;
    dy = jetSki->riderJoints[11].targetPos.y - jetSki->riderJoints[1].targetPos.y;
    dz = jetSki->riderJoints[11].targetPos.z - jetSki->riderJoints[1].targetPos.z;
    t = 4.0f / sqrtf(dx * dx + dy * dy + dz * dz);
    jetSki->riderJoints[11].targetPos.x += t * dx;
    jetSki->riderJoints[11].targetPos.y += t * dy;
    jetSki->riderJoints[11].targetPos.z += t * dz;
    dx = jetSki->riderJoints[12].targetPos.x - jetSki->riderJoints[1].targetPos.x;
    dy = jetSki->riderJoints[12].targetPos.y - jetSki->riderJoints[1].targetPos.y;
    dz = jetSki->riderJoints[12].targetPos.z - jetSki->riderJoints[1].targetPos.z;
    t = 6.0f / sqrtf(dx * dx + dy * dy + dz * dz);
    jetSki->riderJoints[12].targetPos.x += t * dx;
    jetSki->riderJoints[12].targetPos.y += t * dy;
    jetSki->riderJoints[12].targetPos.z += t * dz;
    dx = jetSki->riderJoints[18].targetPos.x - jetSki->riderJoints[1].targetPos.x;
    dy = jetSki->riderJoints[18].targetPos.y - jetSki->riderJoints[1].targetPos.y;
    dz = jetSki->riderJoints[18].targetPos.z - jetSki->riderJoints[1].targetPos.z;
    t = 2.0f / sqrtf(dx * dx + dy * dy + dz * dz);
    jetSki->riderJoints[18].targetPos.x += t * dx;
    jetSki->riderJoints[18].targetPos.y += t * dy;
    jetSki->riderJoints[18].targetPos.z += t * dz;
    dx = jetSki->riderJoints[19].targetPos.x - jetSki->riderJoints[1].targetPos.x;
    dy = jetSki->riderJoints[19].targetPos.y - jetSki->riderJoints[1].targetPos.y;
    dz = jetSki->riderJoints[19].targetPos.z - jetSki->riderJoints[1].targetPos.z;
    t = 4.0f / sqrtf(dx * dx + dy * dy + dz * dz);
    jetSki->riderJoints[19].targetPos.x += t * dx;
    jetSki->riderJoints[19].targetPos.y += t * dy;
    jetSki->riderJoints[19].targetPos.z += t * dz;
    dx = jetSki->riderJoints[20].targetPos.x - jetSki->riderJoints[1].targetPos.x;
    dy = jetSki->riderJoints[20].targetPos.y - jetSki->riderJoints[1].targetPos.y;
    dz = jetSki->riderJoints[20].targetPos.z - jetSki->riderJoints[1].targetPos.z;
    t = 6.0f / sqrtf(dx * dx + dy * dy + dz * dz);
    jetSki->riderJoints[20].targetPos.x += t * dx;
    jetSki->riderJoints[20].targetPos.y += t * dy;
    jetSki->riderJoints[20].targetPos.z += t * dz;

    // Then each joint is put at its bone's length from its parent
    SetJointLength(&jetSki->riderJoints[0], &jetSki->riderJoints[1], DIMS.unk0);
    SetJointLength(&jetSki->riderJoints[6], &jetSki->riderJoints[5], DIMS.unk20);
    SetJointLength(&jetSki->riderJoints[14], &jetSki->riderJoints[13], DIMS.unk20);
    SetJointLength(&jetSki->riderJoints[7], &jetSki->riderJoints[6], DIMS.unk24);
    SetJointLength(&jetSki->riderJoints[15], &jetSki->riderJoints[14], DIMS.unk24);
    SetJointLength(&jetSki->riderJoints[8], &jetSki->riderJoints[7], DIMS.unk28);
    SetJointLength(&jetSki->riderJoints[16], &jetSki->riderJoints[15], DIMS.unk28);
    SetJointLength(&jetSki->riderJoints[10], &jetSki->riderJoints[9], DIMS.unk2C);
    SetJointLength(&jetSki->riderJoints[18], &jetSki->riderJoints[17], DIMS.unk2C);
    SetJointLength(&jetSki->riderJoints[11], &jetSki->riderJoints[10], DIMS.unk30);
    SetJointLength(&jetSki->riderJoints[19], &jetSki->riderJoints[18], DIMS.unk30);
    SetJointLength(&jetSki->riderJoints[12], &jetSki->riderJoints[11], DIMS.unk34);
    SetJointLength(&jetSki->riderJoints[20], &jetSki->riderJoints[19], DIMS.unk34);

    // The bones start at the joints and point at the next ones
    slot->bones[10].pos.x = jetSki->riderJoints[1].targetPos.x;
    slot->bones[10].pos.y = jetSki->riderJoints[1].targetPos.y;
    slot->bones[10].pos.z = jetSki->riderJoints[1].targetPos.z;
    slot->bones[6].pos.x = slot->bones[7].pos.x = jetSki->riderJoints[4].targetPos.x;
    slot->bones[6].pos.y = slot->bones[7].pos.y = jetSki->riderJoints[4].targetPos.y;
    slot->bones[6].pos.z = slot->bones[7].pos.z = jetSki->riderJoints[4].targetPos.z;
    slot->bones[8].pos.x = jetSki->riderJoints[3].targetPos.x;
    slot->bones[8].pos.y = jetSki->riderJoints[3].targetPos.y;
    slot->bones[8].pos.z = jetSki->riderJoints[3].targetPos.z;
    slot->bones[9].pos.x = jetSki->riderJoints[2].targetPos.x;
    slot->bones[9].pos.y = jetSki->riderJoints[2].targetPos.y;
    slot->bones[9].pos.z = jetSki->riderJoints[2].targetPos.z;
    slot->bones[13].pos.x = jetSki->riderJoints[5].targetPos.x;
    slot->bones[13].pos.y = jetSki->riderJoints[5].targetPos.y;
    slot->bones[13].pos.z = jetSki->riderJoints[5].targetPos.z;
    slot->bones[12].pos.x = jetSki->riderJoints[6].targetPos.x;
    slot->bones[12].pos.y = jetSki->riderJoints[6].targetPos.y;
    slot->bones[12].pos.z = jetSki->riderJoints[6].targetPos.z;
    slot->bones[11].pos.x = jetSki->riderJoints[7].targetPos.x;
    slot->bones[11].pos.y = jetSki->riderJoints[7].targetPos.y;
    slot->bones[11].pos.z = jetSki->riderJoints[7].targetPos.z;
    slot->bones[2].pos.x = jetSki->riderJoints[9].targetPos.x;
    slot->bones[2].pos.y = jetSki->riderJoints[9].targetPos.y;
    slot->bones[2].pos.z = jetSki->riderJoints[9].targetPos.z;
    slot->bones[1].pos.x = jetSki->riderJoints[10].targetPos.x;
    slot->bones[1].pos.y = jetSki->riderJoints[10].targetPos.y;
    slot->bones[1].pos.z = jetSki->riderJoints[10].targetPos.z;
    slot->bones[0].pos.x = jetSki->riderJoints[11].targetPos.x;
    slot->bones[0].pos.y = jetSki->riderJoints[11].targetPos.y;
    slot->bones[0].pos.z = jetSki->riderJoints[11].targetPos.z;
    slot->bones[16].pos.x = jetSki->riderJoints[13].targetPos.x;
    slot->bones[16].pos.y = jetSki->riderJoints[13].targetPos.y;
    slot->bones[16].pos.z = jetSki->riderJoints[13].targetPos.z;
    slot->bones[15].pos.x = jetSki->riderJoints[14].targetPos.x;
    slot->bones[15].pos.y = jetSki->riderJoints[14].targetPos.y;
    slot->bones[15].pos.z = jetSki->riderJoints[14].targetPos.z;
    slot->bones[14].pos.x = jetSki->riderJoints[15].targetPos.x;
    slot->bones[14].pos.y = jetSki->riderJoints[15].targetPos.y;
    slot->bones[14].pos.z = jetSki->riderJoints[15].targetPos.z;
    slot->bones[5].pos.x = jetSki->riderJoints[17].targetPos.x;
    slot->bones[5].pos.y = jetSki->riderJoints[17].targetPos.y;
    slot->bones[5].pos.z = jetSki->riderJoints[17].targetPos.z;
    slot->bones[4].pos.x = jetSki->riderJoints[18].targetPos.x;
    slot->bones[4].pos.y = jetSki->riderJoints[18].targetPos.y;
    slot->bones[4].pos.z = jetSki->riderJoints[18].targetPos.z;
    slot->bones[3].pos.x = jetSki->riderJoints[19].targetPos.x;
    slot->bones[3].pos.y = jetSki->riderJoints[19].targetPos.y;
    slot->bones[3].pos.z = jetSki->riderJoints[19].targetPos.z;
    slot->bones[10].dir.x = jetSki->riderJoints[0].targetPos.x - jetSki->riderJoints[1].targetPos.x;
    slot->bones[10].dir.y = jetSki->riderJoints[0].targetPos.y - jetSki->riderJoints[1].targetPos.y;
    slot->bones[10].dir.z = jetSki->riderJoints[0].targetPos.z - jetSki->riderJoints[1].targetPos.z;
    slot->bones[9].dir.x = jetSki->riderJoints[1].targetPos.x - jetSki->riderJoints[2].targetPos.x;
    slot->bones[9].dir.y = jetSki->riderJoints[1].targetPos.y - jetSki->riderJoints[2].targetPos.y;
    slot->bones[9].dir.z = jetSki->riderJoints[1].targetPos.z - jetSki->riderJoints[2].targetPos.z;
    slot->bones[8].dir.x = jetSki->riderJoints[2].targetPos.x - jetSki->riderJoints[3].targetPos.x;
    slot->bones[8].dir.y = jetSki->riderJoints[2].targetPos.y - jetSki->riderJoints[3].targetPos.y;
    slot->bones[8].dir.z = jetSki->riderJoints[2].targetPos.z - jetSki->riderJoints[3].targetPos.z;
    slot->bones[7].dir.x = jetSki->riderJoints[3].targetPos.x - jetSki->riderJoints[4].targetPos.x;
    slot->bones[7].dir.y = jetSki->riderJoints[3].targetPos.y - jetSki->riderJoints[4].targetPos.y;
    slot->bones[7].dir.z = jetSki->riderJoints[3].targetPos.z - jetSki->riderJoints[4].targetPos.z;
    slot->bones[6].dir.x = 0.5 * (jetSki->riderJoints[9].targetPos.x + jetSki->riderJoints[17].targetPos.x) - jetSki->riderJoints[4].targetPos.x;
    slot->bones[6].dir.y = 0.5 * (jetSki->riderJoints[9].targetPos.y + jetSki->riderJoints[17].targetPos.y) - jetSki->riderJoints[4].targetPos.y;
    slot->bones[6].dir.z = 0.5 * (jetSki->riderJoints[9].targetPos.z + jetSki->riderJoints[17].targetPos.z) - jetSki->riderJoints[4].targetPos.z;
    slot->bones[13].dir.x = jetSki->riderJoints[6].targetPos.x - jetSki->riderJoints[5].targetPos.x;
    slot->bones[13].dir.y = jetSki->riderJoints[6].targetPos.y - jetSki->riderJoints[5].targetPos.y;
    slot->bones[13].dir.z = jetSki->riderJoints[6].targetPos.z - jetSki->riderJoints[5].targetPos.z;
    slot->bones[12].dir.x = jetSki->riderJoints[7].targetPos.x - jetSki->riderJoints[6].targetPos.x;
    slot->bones[12].dir.y = jetSki->riderJoints[7].targetPos.y - jetSki->riderJoints[6].targetPos.y;
    slot->bones[12].dir.z = jetSki->riderJoints[7].targetPos.z - jetSki->riderJoints[6].targetPos.z;
    slot->bones[11].dir.x = jetSki->riderJoints[8].targetPos.x - jetSki->riderJoints[7].targetPos.x;
    slot->bones[11].dir.y = jetSki->riderJoints[8].targetPos.y - jetSki->riderJoints[7].targetPos.y;
    slot->bones[11].dir.z = jetSki->riderJoints[8].targetPos.z - jetSki->riderJoints[7].targetPos.z;
    slot->bones[2].dir.x = jetSki->riderJoints[10].targetPos.x - jetSki->riderJoints[9].targetPos.x;
    slot->bones[2].dir.y = jetSki->riderJoints[10].targetPos.y - jetSki->riderJoints[9].targetPos.y;
    slot->bones[2].dir.z = jetSki->riderJoints[10].targetPos.z - jetSki->riderJoints[9].targetPos.z;
    slot->bones[1].dir.x = jetSki->riderJoints[11].targetPos.x - jetSki->riderJoints[10].targetPos.x;
    slot->bones[1].dir.y = jetSki->riderJoints[11].targetPos.y - jetSki->riderJoints[10].targetPos.y;
    slot->bones[1].dir.z = jetSki->riderJoints[11].targetPos.z - jetSki->riderJoints[10].targetPos.z;
    slot->bones[0].dir.x = jetSki->riderJoints[12].targetPos.x - jetSki->riderJoints[11].targetPos.x;
    slot->bones[0].dir.y = jetSki->riderJoints[12].targetPos.y - jetSki->riderJoints[11].targetPos.y;
    slot->bones[0].dir.z = jetSki->riderJoints[12].targetPos.z - jetSki->riderJoints[11].targetPos.z;
    slot->bones[16].dir.x = jetSki->riderJoints[14].targetPos.x - jetSki->riderJoints[13].targetPos.x;
    slot->bones[16].dir.y = jetSki->riderJoints[14].targetPos.y - jetSki->riderJoints[13].targetPos.y;
    slot->bones[16].dir.z = jetSki->riderJoints[14].targetPos.z - jetSki->riderJoints[13].targetPos.z;
    slot->bones[15].dir.x = jetSki->riderJoints[15].targetPos.x - jetSki->riderJoints[14].targetPos.x;
    slot->bones[15].dir.y = jetSki->riderJoints[15].targetPos.y - jetSki->riderJoints[14].targetPos.y;
    slot->bones[15].dir.z = jetSki->riderJoints[15].targetPos.z - jetSki->riderJoints[14].targetPos.z;
    slot->bones[14].dir.x = jetSki->riderJoints[16].targetPos.x - jetSki->riderJoints[15].targetPos.x;
    slot->bones[14].dir.y = jetSki->riderJoints[16].targetPos.y - jetSki->riderJoints[15].targetPos.y;
    slot->bones[14].dir.z = jetSki->riderJoints[16].targetPos.z - jetSki->riderJoints[15].targetPos.z;
    slot->bones[5].dir.x = jetSki->riderJoints[18].targetPos.x - jetSki->riderJoints[17].targetPos.x;
    slot->bones[5].dir.y = jetSki->riderJoints[18].targetPos.y - jetSki->riderJoints[17].targetPos.y;
    slot->bones[5].dir.z = jetSki->riderJoints[18].targetPos.z - jetSki->riderJoints[17].targetPos.z;
    slot->bones[4].dir.x = jetSki->riderJoints[19].targetPos.x - jetSki->riderJoints[18].targetPos.x;
    slot->bones[4].dir.y = jetSki->riderJoints[19].targetPos.y - jetSki->riderJoints[18].targetPos.y;
    slot->bones[4].dir.z = jetSki->riderJoints[19].targetPos.z - jetSki->riderJoints[18].targetPos.z;
    slot->bones[3].dir.x = jetSki->riderJoints[20].targetPos.x - jetSki->riderJoints[19].targetPos.x;
    slot->bones[3].dir.y = jetSki->riderJoints[20].targetPos.y - jetSki->riderJoints[19].targetPos.y;
    slot->bones[3].dir.z = jetSki->riderJoints[20].targetPos.z - jetSki->riderJoints[19].targetPos.z;
    for (i = 0; i < 17; i++) {
        slot->bones[i].up.x = jetSki->poseSlots[0].bones[i].up.x;
        slot->bones[i].up.y = jetSki->poseSlots[0].bones[i].up.y;
        slot->bones[i].up.z = jetSki->poseSlots[0].bones[i].up.z;
    }
    OrthonormalizePoseSlot(slot);
}

// The rider holds on: the hands go to the targets of joints 8 and 16, the feet to those of joints 11 and 19, and
// the body follows the joint springs, whose velocities are damped first.
// TODO: about 400 wrong lines with symbols masked, 65 with registers masked too: the original computes jetSki in r5
// and copies it to r29, folds 6 * 4 in the bone 6 to 16 loop, and has no fmr for the lengths in the first clamp,
// in the bone 16 reach test and in the first leg reach test. The f29/f31 pair of dx/dz is swapped throughout.
void BuildHoldOnPose(s32 playerId, PoseSlot* slot) {
    Vec toHip;
    AnimData** anims;
    AnimData* anim;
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
    f32 vy;
    f32 vz;
    f32 lenSq;
    f32 lenSq16;
    f32 reach;
    f32 t;
    f32 cx;
    f32 cy;
    f32 cz;
    f32 sx;
    f32 sy;
    f32 sz;
    PAD_STACK(4);

    jetSki = &JetSkis[playerId];
    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    if (jetSki->fallOntoGroundMaybe) {
        SampleAnimFrameToPoseSlot(playerId, slot, ANIM_JANKY, 12);
        return;
    }
    for (joint = &jetSki->riderJoints[26]; joint >= jetSki->riderJoints; joint--) {
        joint->delta.x *= 0.7f;
        joint->delta.y *= 0.7f;
        joint->delta.z *= 0.7f;
    }
    anims = RiderAnimSets[skeleton];
    anim = anims[1];
    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[19]->frames, &slot->bones[19]);
    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[18]->frames, &slot->bones[18]);
    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[17]->frames, &slot->bones[17]);
    anim = anims[0];

    // Bone 18 sits at the rider's rest offset and points at joint 23, but always back and never down
    cx = jetSki->position.x + jetSki->upDir.x * lbl_805A4880[jetSki->character][3].z + jetSki->forwardDir.x * lbl_805A4880[jetSki->character][3].x;
    dx = -4.0f * jetSki->upDir.x + (jetSki->riderJoints[23].pos.x + 0.94f * jetSki->riderJoints[23].delta.x) - cx;
    slot->bones[18].pos.x = cx;
    cy = jetSki->position.y + jetSki->upDir.y * lbl_805A4880[jetSki->character][3].z + jetSki->forwardDir.y * lbl_805A4880[jetSki->character][3].x;
    dy = -4.0f * jetSki->upDir.y + (jetSki->riderJoints[23].pos.y + 0.94f * jetSki->riderJoints[23].delta.y) - cy;
    slot->bones[18].pos.y = cy;
    cz = jetSki->position.z + jetSki->upDir.z * lbl_805A4880[jetSki->character][3].z + jetSki->forwardDir.z * lbl_805A4880[jetSki->character][3].x;
    dz = -4.0f * jetSki->upDir.z + (jetSki->riderJoints[23].pos.z + 0.94f * jetSki->riderJoints[23].delta.z) - cz;
    slot->bones[18].pos.z = cz;
    fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;
    if (fwd > -0.1f) {
        fwd = -0.1f;
    }
    vx = fwd * jetSki->forwardDir.x;
    vy = fwd * jetSki->forwardDir.y;
    vz = fwd * jetSki->forwardDir.z;
    up = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;
    if (up < 0.0f) {
        up = 0.0f;
    }
    vx += up * jetSki->upDir.x;
    vy += up * jetSki->upDir.y;
    vz += up * jetSki->upDir.z;
    t = 1.0f / sqrtf(vx * vx + vy * vy + vz * vz);
    // TODO assignment inside expression, feels wrong
    slot->bones[17].pos.x = slot->bones[18].pos.x + DIMS.unk38 * (slot->bones[18].dir.x = t * vx);
    slot->bones[17].pos.y = slot->bones[18].pos.y + DIMS.unk38 * (slot->bones[18].dir.y = t * vy);
    slot->bones[17].pos.z = slot->bones[18].pos.z + DIMS.unk38 * (slot->bones[18].dir.z = t * vz);
    OrthonormalizeBoneFrame(&slot->bones[18]);

    // The hand targets
    if (jetSki->dolphinMode == 0) {
        mx = slot->bones[17].pos.x - slot->bones[19].dir.x * DIMS.unk3C;
        sx = slot->bones[17].dir.x * DIMS.unk40;
        my = slot->bones[17].pos.y - slot->bones[19].dir.y * DIMS.unk3C;
        sy = slot->bones[17].dir.y * DIMS.unk40;
        mz = slot->bones[17].pos.z - slot->bones[19].dir.z * DIMS.unk3C;
        sz = slot->bones[17].dir.z * DIMS.unk40;
        jetSki->riderJoints[8].targetPos.x = mx + sx;
        jetSki->riderJoints[8].targetPos.y = my + sy;
        jetSki->riderJoints[8].targetPos.z = mz + sz;
        jetSki->riderJoints[16].targetPos.x = mx - sx;
        jetSki->riderJoints[16].targetPos.y = my - sy;
        jetSki->riderJoints[16].targetPos.z = mz - sz;
    } else {
        JetSkiLocalToWorldForAnimation(jetSki, &anim->tracks[11]->frames[5], &slot->bones[11]);
        JetSkiLocalToWorldForAnimation(jetSki, &anim->tracks[14]->frames[5], &slot->bones[14]);
        jetSki->riderJoints[8].targetPos.x = slot->bones[11].pos.x;
        jetSki->riderJoints[8].targetPos.y = slot->bones[11].pos.y;
        jetSki->riderJoints[8].targetPos.z = slot->bones[11].pos.z;
        jetSki->riderJoints[16].targetPos.x = slot->bones[14].pos.x;
        jetSki->riderJoints[16].targetPos.y = slot->bones[14].pos.y;
        jetSki->riderJoints[16].targetPos.z = slot->bones[14].pos.z;
    }

    // The shoulders follow joints 5 and 13, kept within reach of the hands
    jetSki->riderJoints[5].targetPos.x = jetSki->riderJoints[5].pos.x + 0.82f * jetSki->riderJoints[5].delta.x;
    jetSki->riderJoints[5].targetPos.y = -4.0f + (jetSki->riderJoints[5].pos.y + 0.82f * jetSki->riderJoints[5].delta.y);
    jetSki->riderJoints[5].targetPos.z = jetSki->riderJoints[5].pos.z + 0.82f * jetSki->riderJoints[5].delta.z;
    jetSki->riderJoints[13].targetPos.x = jetSki->riderJoints[13].pos.x + 0.82f * jetSki->riderJoints[13].delta.x;
    jetSki->riderJoints[13].targetPos.y = -4.0f + (jetSki->riderJoints[13].pos.y + 0.82f * jetSki->riderJoints[13].delta.y);
    jetSki->riderJoints[13].targetPos.z = jetSki->riderJoints[13].pos.z + 0.82f * jetSki->riderJoints[13].delta.z;
    cx = jetSki->riderJoints[5].targetPos.x;
    cy = jetSki->riderJoints[5].targetPos.y;
    cz = jetSki->riderJoints[5].targetPos.z;
    if ((cx - jetSki->riderJoints[13].targetPos.x) * jetSki->leftDir.x + (cy - jetSki->riderJoints[13].targetPos.y) * jetSki->leftDir.y +
            (cz - jetSki->riderJoints[13].targetPos.z) * jetSki->leftDir.z < 0.0f) {
        jetSki->riderJoints[5].targetPos.x = jetSki->riderJoints[13].targetPos.x;
        jetSki->riderJoints[5].targetPos.y = jetSki->riderJoints[13].targetPos.y;
        jetSki->riderJoints[5].targetPos.z = jetSki->riderJoints[13].targetPos.z;
        jetSki->riderJoints[13].targetPos.x = cx;
        jetSki->riderJoints[13].targetPos.y = cy;
        jetSki->riderJoints[13].targetPos.z = cz;
    }
    sx = 5.0f * slot->bones[17].dir.x;
    slot->bones[13].pos.x = jetSki->riderJoints[5].targetPos.x + sx;
    sy = 5.0f * slot->bones[17].dir.y;
    slot->bones[13].pos.y = jetSki->riderJoints[5].targetPos.y + sy;
    sz = 5.0f * slot->bones[17].dir.z;
    slot->bones[13].pos.z = jetSki->riderJoints[5].targetPos.z + sz;
    slot->bones[16].pos.x = jetSki->riderJoints[13].targetPos.x - sx;
    slot->bones[16].pos.y = jetSki->riderJoints[13].targetPos.y - sy;
    slot->bones[16].pos.z = jetSki->riderJoints[13].targetPos.z - sz;
    for (i = 0; i < 3; i++) {
        dx = slot->bones[13].pos.x - jetSki->riderJoints[8].targetPos.x;
        dy = slot->bones[13].pos.y - jetSki->riderJoints[8].targetPos.y;
        dz = slot->bones[13].pos.z - jetSki->riderJoints[8].targetPos.z;
        t = dx * dx + dy * dy + dz * dz;
        reach = DIMS.unk20 + (DIMS.unk28 + DIMS.unk24) - 2.0f;
        if (t > reach * reach) {
            t = (DIMS.unk20 + (DIMS.unk28 + DIMS.unk24) - 2.0f) / sqrtf(t);
            slot->bones[13].pos.x = jetSki->riderJoints[8].targetPos.x + t * dx;
            slot->bones[13].pos.y = jetSki->riderJoints[8].targetPos.y + t * dy;
            slot->bones[13].pos.z = jetSki->riderJoints[8].targetPos.z + t * dz;
        } else if (t < DIMS.unk24 * DIMS.unk24) {
            t = DIMS.unk24 / sqrtf(t);
            slot->bones[13].pos.x = jetSki->riderJoints[8].targetPos.x + t * dx;
            slot->bones[13].pos.y = jetSki->riderJoints[8].targetPos.y + t * dy;
            slot->bones[13].pos.z = jetSki->riderJoints[8].targetPos.z + t * dz;
        }
        dx = slot->bones[16].pos.x - jetSki->riderJoints[16].targetPos.x;
        dy = slot->bones[16].pos.y - jetSki->riderJoints[16].targetPos.y;
        dz = slot->bones[16].pos.z - jetSki->riderJoints[16].targetPos.z;
        lenSq16 = dx * dx + dy * dy + dz * dz;
        reach = DIMS.unk20 + (DIMS.unk28 + DIMS.unk24) - 2.0f;
        if (lenSq16 > reach * reach) {
            t = (DIMS.unk20 + (DIMS.unk28 + DIMS.unk24) - 2.0f) / sqrtf(lenSq16);
            slot->bones[16].pos.x = jetSki->riderJoints[16].targetPos.x + t * dx;
            slot->bones[16].pos.y = jetSki->riderJoints[16].targetPos.y + t * dy;
            slot->bones[16].pos.z = jetSki->riderJoints[16].targetPos.z + t * dz;
        } else if (lenSq16 < DIMS.unk24 * DIMS.unk24) {
            t = DIMS.unk24 / sqrtf(lenSq16);
            slot->bones[16].pos.x = jetSki->riderJoints[16].targetPos.x + t * dx;
            slot->bones[16].pos.y = jetSki->riderJoints[16].targetPos.y + t * dy;
            slot->bones[16].pos.z = jetSki->riderJoints[16].targetPos.z + t * dz;
        }
        // The shoulders are kept apart, but with the length of bone 16 to its target (see ../docs/maybe bugs.md)
        dx = slot->bones[16].pos.x - slot->bones[13].pos.x;
        dy = slot->bones[16].pos.y - slot->bones[13].pos.y;
        dz = slot->bones[16].pos.z - slot->bones[13].pos.z;
        t = DIMS.unk1C / sqrtf(lenSq16);
        dx *= t;
        dy *= t;
        dz *= t;
        mx = 0.5f * (slot->bones[13].pos.x + slot->bones[16].pos.x);
        slot->bones[16].pos.x = mx + dx;
        my = 0.5f * (slot->bones[13].pos.y + slot->bones[16].pos.y);
        slot->bones[16].pos.y = my + dy;
        mz = 0.5f * (slot->bones[13].pos.z + slot->bones[16].pos.z);
        slot->bones[16].pos.z = mz + dz;
        slot->bones[13].pos.x = mx - dx;
        slot->bones[13].pos.y = my - dy;
        slot->bones[13].pos.z = mz - dz;
    }

    // The hips follow joint 4; when it is too low or too far forward, bones 6 to 16 take a frame of the animation
    jetSki->riderJoints[4].targetPos.x = jetSki->riderJoints[4].pos.x + 0.82f * jetSki->riderJoints[4].delta.x;
    jetSki->riderJoints[4].targetPos.y = -4.0f + (jetSki->riderJoints[4].pos.y + 0.82f * jetSki->riderJoints[4].delta.y);
    jetSki->riderJoints[4].targetPos.z = jetSki->riderJoints[4].pos.z + 0.82f * jetSki->riderJoints[4].delta.z;
    toHip.x = jetSki->riderJoints[4].targetPos.x - jetSki->position.x;
    toHip.y = jetSki->riderJoints[4].targetPos.y - jetSki->position.y;
    toHip.z = jetSki->riderJoints[4].targetPos.z - jetSki->position.z;
    PSVECNormalize(&toHip, &toHip);
    up = toHip.x * jetSki->upDir.x + toHip.y * jetSki->upDir.y + toHip.z * jetSki->upDir.z;
    fwd = toHip.x * jetSki->forwardDir.x + toHip.y * jetSki->forwardDir.y + toHip.z * jetSki->forwardDir.z;
    if (up <= 0.1f || fwd >= -0.1f) {
        for (i = 6; i <= 16; i++) {
            JetSkiLocalToWorldForAnimation(jetSki, &anim->tracks[i]->frames[12], &slot->bones[i]);
        }
        jetSki->riderJoints[4].targetPos.x = slot->bones[6].pos.x;
        jetSki->riderJoints[4].targetPos.y = slot->bones[6].pos.y;
        jetSki->riderJoints[4].targetPos.z = slot->bones[6].pos.z;
    }

    // The spine, the neck and the head
    vx = mx - jetSki->riderJoints[4].targetPos.x;
    vy = my - jetSki->riderJoints[4].targetPos.y;
    vz = mz - jetSki->riderJoints[4].targetPos.z;
    slot->bones[8].up.x = vy * dz - vz * dy;
    slot->bones[8].up.y = vz * dx - vx * dz;
    slot->bones[8].up.z = vx * dy - vy * dx;
    slot->bones[8].dir.x = dy * slot->bones[8].up.z - dz * slot->bones[8].up.y;
    slot->bones[8].dir.y = dz * slot->bones[8].up.x - dx * slot->bones[8].up.z;
    slot->bones[8].dir.z = dx * slot->bones[8].up.y - dy * slot->bones[8].up.x;
    OrthonormalizeBoneFrame(&slot->bones[8]);
    slot->bones[8].pos.x = mx - slot->bones[8].dir.x * DIMS.unkC;
    slot->bones[8].pos.y = my - slot->bones[8].dir.y * DIMS.unkC;
    slot->bones[8].pos.z = mz - slot->bones[8].dir.z * DIMS.unkC;
    slot->bones[6].pos.x = slot->bones[7].pos.x = slot->bones[8].pos.x - slot->bones[8].dir.x * DIMS.unk10;
    slot->bones[6].pos.y = slot->bones[7].pos.y = slot->bones[8].pos.y - slot->bones[8].dir.y * DIMS.unk10;
    slot->bones[6].pos.z = slot->bones[7].pos.z = slot->bones[8].pos.z - slot->bones[8].dir.z * DIMS.unk10;
    slot->bones[9].pos.x = mx + slot->bones[8].dir.x * DIMS.unk8;
    slot->bones[9].pos.y = my + slot->bones[8].dir.y * DIMS.unk8;
    slot->bones[9].pos.z = mz + slot->bones[8].dir.z * DIMS.unk8;
    slot->bones[10].pos.x = slot->bones[9].pos.x + slot->bones[9].dir.x * DIMS.unk4;
    slot->bones[10].pos.y = slot->bones[9].pos.y + slot->bones[9].dir.y * DIMS.unk4;
    slot->bones[10].pos.z = slot->bones[9].pos.z + slot->bones[9].dir.z * DIMS.unk4;
    slot->bones[10].dir.x = jetSki->headingMtx2d[0][0];
    slot->bones[10].dir.y = 0.0f;
    slot->bones[10].dir.z = jetSki->headingMtx2d[0][1];
    slot->bones[10].up.x = 0.0f;
    slot->bones[10].up.y = 1.0f;
    slot->bones[10].up.z = 0.0f;

    // The arms
    vx = jetSki->riderJoints[8].targetPos.x - slot->bones[13].pos.x;
    vy = jetSki->riderJoints[8].targetPos.y - slot->bones[13].pos.y;
    vz = jetSki->riderJoints[8].targetPos.z - slot->bones[13].pos.z;
    t = DIMS.unk28 / sqrtf(vx * vx + vy * vy + vz * vz);
    // TODO assignment inside expression, feels wrong
    slot->bones[11].pos.x = jetSki->riderJoints[8].targetPos.x - (slot->bones[11].dir.x = t * vx);
    slot->bones[11].pos.y = jetSki->riderJoints[8].targetPos.y - (slot->bones[11].dir.y = t * vy);
    slot->bones[11].pos.z = jetSki->riderJoints[8].targetPos.z - (slot->bones[11].dir.z = t * vz);
    vx = jetSki->riderJoints[16].targetPos.x - slot->bones[16].pos.x;
    vy = jetSki->riderJoints[16].targetPos.y - slot->bones[16].pos.y;
    vz = jetSki->riderJoints[16].targetPos.z - slot->bones[16].pos.z;
    t = DIMS.unk28 / sqrtf(vx * vx + vy * vy + vz * vz);
    // TODO assignment inside expression, feels wrong
    slot->bones[14].pos.x = jetSki->riderJoints[16].targetPos.x - (slot->bones[14].dir.x = t * vx);
    slot->bones[14].pos.y = jetSki->riderJoints[16].targetPos.y - (slot->bones[14].dir.y = t * vy);
    slot->bones[14].pos.z = jetSki->riderJoints[16].targetPos.z - (slot->bones[14].dir.z = t * vz);
    slot->bones[11].up.x = slot->bones[14].up.x = slot->bones[19].up.x;
    slot->bones[11].up.y = slot->bones[14].up.y = slot->bones[19].up.y;
    slot->bones[11].up.z = slot->bones[14].up.z = slot->bones[19].up.z;
    OrthonormalizeBoneFrame(&slot->bones[11]);
    OrthonormalizeBoneFrame(&slot->bones[14]);
    t = 1.0f / sqrtf(dx * dx + dy * dy + dz * dz);
    dx *= t;
    dy *= t;
    dz *= t;
    SolveTwoBoneIkMaybe(&slot->bones[12].pos.x, &slot->bones[12].pos.y, &slot->bones[12].pos.z,
                        slot->bones[13].pos.x, slot->bones[13].pos.y, slot->bones[13].pos.z,
                        slot->bones[11].pos.x, slot->bones[11].pos.y, slot->bones[11].pos.z,
                        DIMS.unk20 * DIMS.unk20, DIMS.unk24 * DIMS.unk24,
                        slot->bones[8].up.x - dx, slot->bones[8].up.y - dy, slot->bones[8].up.z - dz);
    SolveTwoBoneIkMaybe(&slot->bones[15].pos.x, &slot->bones[15].pos.y, &slot->bones[15].pos.z,
                        slot->bones[16].pos.x, slot->bones[16].pos.y, slot->bones[16].pos.z,
                        slot->bones[14].pos.x, slot->bones[14].pos.y, slot->bones[14].pos.z,
                        DIMS.unk20 * DIMS.unk20, DIMS.unk24 * DIMS.unk24,
                        slot->bones[8].up.x + dx, slot->bones[8].up.y + dy, slot->bones[8].up.z + dz);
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
    slot->bones[13].up.x = slot->bones[12].up.x = slot->bones[11].up.x;
    slot->bones[13].up.y = slot->bones[12].up.y = slot->bones[11].up.y;
    slot->bones[13].up.z = slot->bones[12].up.z = slot->bones[11].up.z;
    slot->bones[16].up.x = slot->bones[15].up.x = slot->bones[14].up.x;
    slot->bones[16].up.y = slot->bones[15].up.y = slot->bones[14].up.y;
    slot->bones[16].up.z = slot->bones[15].up.z = slot->bones[14].up.z;
    OrthonormalizeBoneFrame(&slot->bones[13]);
    OrthonormalizeBoneFrame(&slot->bones[16]);
    OrthonormalizeBoneFrame(&slot->bones[12]);
    OrthonormalizeBoneFrame(&slot->bones[15]);

    // The pelvis points between joints 9 and 17
    jetSki->riderJoints[9].targetPos.x = jetSki->riderJoints[9].pos.x + 0.82f * jetSki->riderJoints[9].delta.x;
    jetSki->riderJoints[9].targetPos.y = -4.0f + (jetSki->riderJoints[9].pos.y + 0.82f * jetSki->riderJoints[9].delta.y);
    jetSki->riderJoints[9].targetPos.z = jetSki->riderJoints[9].pos.z + 0.82f * jetSki->riderJoints[9].delta.z;
    jetSki->riderJoints[17].targetPos.x = jetSki->riderJoints[17].pos.x + 0.82f * jetSki->riderJoints[17].delta.x;
    jetSki->riderJoints[17].targetPos.y = -4.0f + (jetSki->riderJoints[17].pos.y + 0.82f * jetSki->riderJoints[17].delta.y);
    jetSki->riderJoints[17].targetPos.z = jetSki->riderJoints[17].pos.z + 0.82f * jetSki->riderJoints[17].delta.z;
    vx = 0.5f * (jetSki->riderJoints[9].targetPos.x + jetSki->riderJoints[17].targetPos.x) - slot->bones[6].pos.x;
    vy = 0.5f * (jetSki->riderJoints[9].targetPos.y + jetSki->riderJoints[17].targetPos.y) - slot->bones[6].pos.y;
    vz = 0.5f * (jetSki->riderJoints[9].targetPos.z + jetSki->riderJoints[17].targetPos.z) - slot->bones[6].pos.z;
    t = DIMS.unk14 / sqrtf(vx * vx + vy * vy + vz * vz);
    slot->bones[6].dir.x = t * vx;
    slot->bones[6].dir.y = t * vy;
    slot->bones[6].dir.z = t * vz;
    slot->bones[6].up.x = slot->bones[6].dir.y * slot->bones[17].dir.z - slot->bones[6].dir.z * slot->bones[17].dir.y;
    slot->bones[6].up.y = slot->bones[6].dir.z * slot->bones[17].dir.x - slot->bones[6].dir.x * slot->bones[17].dir.z;
    slot->bones[6].up.z = slot->bones[6].dir.x * slot->bones[17].dir.y - slot->bones[6].dir.y * slot->bones[17].dir.x;
    sx = slot->bones[6].up.y * slot->bones[6].dir.z - slot->bones[6].up.z * slot->bones[6].dir.y;
    sy = slot->bones[6].up.z * slot->bones[6].dir.x - slot->bones[6].up.x * slot->bones[6].dir.z;
    sz = slot->bones[6].up.x * slot->bones[6].dir.y - slot->bones[6].up.y * slot->bones[6].dir.x;
    t = DIMS.unk18 / sqrtf(sx * sx + sy * sy + sz * sz);
    sx *= t;
    sy *= t;
    sz *= t;
    mx = slot->bones[6].pos.x + slot->bones[6].dir.x;
    slot->bones[2].pos.x = mx + sx;
    my = slot->bones[6].pos.y + slot->bones[6].dir.y;
    slot->bones[2].pos.y = my + sy;
    mz = slot->bones[6].pos.z + slot->bones[6].dir.z;
    slot->bones[2].pos.z = mz + sz;
    slot->bones[5].pos.x = mx - sx;
    slot->bones[5].pos.y = my - sy;
    slot->bones[5].pos.z = mz - sz;
    OrthonormalizeBoneFrame(&slot->bones[6]);

    // The legs: the feet go to joints 11 and 19, spread a little
    jetSki->riderJoints[11].targetPos.x = jetSki->riderJoints[11].pos.x + 0.82f * jetSki->riderJoints[11].delta.x;
    jetSki->riderJoints[11].targetPos.y = -2.0f + (jetSki->riderJoints[11].pos.y + 0.82f * jetSki->riderJoints[11].delta.y);
    jetSki->riderJoints[11].targetPos.z = jetSki->riderJoints[11].pos.z + 0.82f * jetSki->riderJoints[11].delta.z;
    jetSki->riderJoints[19].targetPos.x = jetSki->riderJoints[19].pos.x + 0.82f * jetSki->riderJoints[19].delta.x;
    jetSki->riderJoints[19].targetPos.y = -2.0f + (jetSki->riderJoints[19].pos.y + 0.82f * jetSki->riderJoints[19].delta.y);
    jetSki->riderJoints[19].targetPos.z = jetSki->riderJoints[19].pos.z + 0.82f * jetSki->riderJoints[19].delta.z;
    vx = slot->bones[2].pos.x - slot->bones[5].pos.x;
    vy = slot->bones[2].pos.y - slot->bones[5].pos.y;
    vz = slot->bones[2].pos.z - slot->bones[5].pos.z;
    t = 0.5f / sqrtf(vx * vx + vy * vy + vz * vz);
    vx *= t;
    vy *= t;
    vz *= t;
    jetSki->riderJoints[11].targetPos.x += vx;
    jetSki->riderJoints[11].targetPos.y += vy;
    jetSki->riderJoints[11].targetPos.z += vz;
    jetSki->riderJoints[19].targetPos.x -= vx;
    jetSki->riderJoints[19].targetPos.y -= vy;
    jetSki->riderJoints[19].targetPos.z -= vz;
    vx = jetSki->riderJoints[11].targetPos.x - slot->bones[2].pos.x;
    vy = jetSki->riderJoints[11].targetPos.y - slot->bones[2].pos.y;
    vz = jetSki->riderJoints[11].targetPos.z - slot->bones[2].pos.z;
    lenSq = vx * vx + vy * vy + vz * vz;
    reach = DIMS.unk2C + DIMS.unk30 - 2.0f;
    if (lenSq > reach * reach) {
        t = (DIMS.unk2C + DIMS.unk30 - 2.0f) / sqrtf(lenSq);
        vx *= t;
        vy *= t;
        vz *= t;
    }
    slot->bones[0].pos.x = slot->bones[2].pos.x + vx;
    slot->bones[0].pos.y = slot->bones[2].pos.y + vy;
    slot->bones[0].pos.z = slot->bones[2].pos.z + vz;
    vx = jetSki->riderJoints[19].targetPos.x - slot->bones[5].pos.x;
    vy = jetSki->riderJoints[19].targetPos.y - slot->bones[5].pos.y;
    vz = jetSki->riderJoints[19].targetPos.z - slot->bones[5].pos.z;
    lenSq = vx * vx + vy * vy + vz * vz;
    reach = DIMS.unk2C + DIMS.unk30 - 2.0f;
    if (lenSq > reach * reach) {
        t = (DIMS.unk2C + DIMS.unk30 - 2.0f) / sqrtf(lenSq);
        vx *= t;
        vy *= t;
        vz *= t;
    }
    slot->bones[3].pos.x = slot->bones[5].pos.x + vx;
    slot->bones[3].pos.y = slot->bones[5].pos.y + vy;
    slot->bones[3].pos.z = slot->bones[5].pos.z + vz;
    t = 0.1f / sqrtf(sx * sx + sy * sy + sz * sz);
    sx *= t;
    sy *= t;
    sz *= t;
    SolveTwoBoneIkMaybe(&slot->bones[1].pos.x, &slot->bones[1].pos.y, &slot->bones[1].pos.z,
                        slot->bones[2].pos.x, slot->bones[2].pos.y, slot->bones[2].pos.z,
                        slot->bones[0].pos.x, slot->bones[0].pos.y, slot->bones[0].pos.z,
                        DIMS.unk2C * DIMS.unk2C, DIMS.unk30 * DIMS.unk30,
                        slot->bones[6].up.x + sx, slot->bones[6].up.y + sy, slot->bones[6].up.z + sz);
    SolveTwoBoneIkMaybe(&slot->bones[4].pos.x, &slot->bones[4].pos.y, &slot->bones[4].pos.z,
                        slot->bones[5].pos.x, slot->bones[5].pos.y, slot->bones[5].pos.z,
                        slot->bones[3].pos.x, slot->bones[3].pos.y, slot->bones[3].pos.z,
                        DIMS.unk2C * DIMS.unk2C, DIMS.unk30 * DIMS.unk30,
                        slot->bones[6].up.x - sx, slot->bones[6].up.y - sy, slot->bones[6].up.z - sz);
    slot->bones[0].dir.x = slot->bones[2].dir.x = slot->bones[1].pos.x - slot->bones[2].pos.x;
    slot->bones[0].dir.y = slot->bones[2].dir.y = slot->bones[1].pos.y - slot->bones[2].pos.y;
    slot->bones[0].dir.z = slot->bones[2].dir.z = slot->bones[1].pos.z - slot->bones[2].pos.z;
    slot->bones[3].dir.x = slot->bones[5].dir.x = slot->bones[4].pos.x - slot->bones[5].pos.x;
    slot->bones[3].dir.y = slot->bones[5].dir.y = slot->bones[4].pos.y - slot->bones[5].pos.y;
    slot->bones[3].dir.z = slot->bones[5].dir.z = slot->bones[4].pos.z - slot->bones[5].pos.z;
    slot->bones[1].dir.x = slot->bones[0].pos.x - slot->bones[1].pos.x;
    slot->bones[1].dir.y = slot->bones[0].pos.y - slot->bones[1].pos.y;
    slot->bones[1].dir.z = slot->bones[0].pos.z - slot->bones[1].pos.z;
    slot->bones[4].dir.x = slot->bones[3].pos.x - slot->bones[4].pos.x;
    slot->bones[4].dir.y = slot->bones[3].pos.y - slot->bones[4].pos.y;
    slot->bones[4].dir.z = slot->bones[3].pos.z - slot->bones[4].pos.z;
    slot->bones[0].up.x = slot->bones[2].up.x = slot->bones[1].up.x = slot->bones[1].pos.x - 0.5 * (slot->bones[2].pos.x + slot->bones[0].pos.x);
    slot->bones[0].up.y = slot->bones[2].up.y = slot->bones[1].up.y = slot->bones[1].pos.y - 0.5 * (slot->bones[2].pos.y + slot->bones[0].pos.y);
    slot->bones[0].up.z = slot->bones[2].up.z = slot->bones[1].up.z = slot->bones[1].pos.z - 0.5 * (slot->bones[2].pos.z + slot->bones[0].pos.z);
    slot->bones[3].up.x = slot->bones[5].up.x = slot->bones[4].up.x = slot->bones[4].pos.x - 0.5 * (slot->bones[5].pos.x + slot->bones[3].pos.x);
    slot->bones[3].up.y = slot->bones[5].up.y = slot->bones[4].up.y = slot->bones[4].pos.y - 0.5 * (slot->bones[5].pos.y + slot->bones[3].pos.y);
    slot->bones[3].up.z = slot->bones[5].up.z = slot->bones[4].up.z = slot->bones[4].pos.z - 0.5 * (slot->bones[5].pos.z + slot->bones[3].pos.z);
    OrthonormalizeBoneFrame(&slot->bones[2]);
    OrthonormalizeBoneFrame(&slot->bones[5]);
    OrthonormalizeBoneFrame(&slot->bones[1]);
    OrthonormalizeBoneFrame(&slot->bones[4]);
    OrthonormalizeBoneFrame(&slot->bones[0]);
    OrthonormalizeBoneFrame(&slot->bones[3]);
}

s32 SampleYawOnlyAnimToPoseSlot(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    return SampleAnimFrameToPoseSlotYawOnly(playerId, slot, anim, frame);
}

// The rider on a dolphin: the body follows one frame of the dolphin's animation and the hands another.
// TODO: about 87 wrong lines with symbols masked: in both arm IK calls the original computes the three hints
// before it stores them and builds the argument addresses, it keeps &lbl_80690878 in r27, and its frame is
// 8 bytes bigger (between `left` and the int-to-float temporary).
void BuildRegularPoseDolphinMode(s32 playerId, PoseSlot* slot) {
    Vec left;
    Vec offset;
    volatile s8 isArm;
    BoneFrame body;
    Vec gripLeft;
    BoneFrame grip;
    JetSki* jetSki;
    s32 key;
    BoneFrame* boneB;
    BoneFrame* boneA;
    BoneFrame* boneC;
    BoneFrame* bone10;
    BoneFrame* bone8;
    BoneFrame* bone9;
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

    jetSki = &JetSkis[playerId];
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
    SampleAnimFrameToPoseSlot(playerId, &lbl_80690878, ANIM_JANKY, key);
    BlendPoseSlotsMaybe(slot, slot, &lbl_80690878, blend);

    // The body moves with the dolphin, but not the arms
    JetSkiLocalToWorldForAnimation(jetSki, &lbl_805B0140, &body);
    left.x = body.up.y * body.dir.z - body.up.z * body.dir.y;
    left.y = body.up.z * body.dir.x - body.up.x * body.dir.z;
    left.z = body.up.x * body.dir.y - body.up.y * body.dir.x;
    PSVECNormalize(&left, &left);
    offset.x = body.pos.x + (left.x * lbl_8016F920[jetSki->character].x + body.up.x * lbl_8016F920[jetSki->character].y + body.dir.x * lbl_8016F920[jetSki->character].z) - slot->bones[6].pos.x;
    offset.y = body.pos.y + (left.y * lbl_8016F920[jetSki->character].x + body.up.y * lbl_8016F920[jetSki->character].y + body.dir.y * lbl_8016F920[jetSki->character].z) - slot->bones[6].pos.y;
    offset.z = body.pos.z + (left.z * lbl_8016F920[jetSki->character].x + body.up.z * lbl_8016F920[jetSki->character].y + body.dir.z * lbl_8016F920[jetSki->character].z) - slot->bones[6].pos.z;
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
    JetSkiLocalToWorldForAnimation(jetSki, &lbl_805B014C, &grip);
    gripLeft.x = grip.up.y * grip.dir.z - grip.up.z * grip.dir.y;
    gripLeft.y = grip.up.z * grip.dir.x - grip.up.x * grip.dir.z;
    gripLeft.z = grip.up.x * grip.dir.y - grip.up.y * grip.dir.x;
    PSVECNormalize(&gripLeft, &gripLeft);
    slot->bones[14].pos.x = grip.pos.x + (gripLeft.x * lbl_8016F980[jetSki->character].x + grip.up.x * lbl_8016F980[jetSki->character].y + grip.dir.x * lbl_8016F980[jetSki->character].z);
    slot->bones[14].pos.y = grip.pos.y + (gripLeft.y * lbl_8016F980[jetSki->character].x + grip.up.y * lbl_8016F980[jetSki->character].y + grip.dir.y * lbl_8016F980[jetSki->character].z);
    slot->bones[14].pos.z = grip.pos.z + (gripLeft.z * lbl_8016F980[jetSki->character].x + grip.up.z * lbl_8016F980[jetSki->character].y + grip.dir.z * lbl_8016F980[jetSki->character].z);
    jetSki->riderJoints[25].targetPos.x = slot->bones[14].pos.x + slot->bones[14].dir.x * DIMS.unk28;
    jetSki->riderJoints[25].targetPos.y = slot->bones[14].pos.y + slot->bones[14].dir.y * DIMS.unk28;
    jetSki->riderJoints[25].targetPos.z = slot->bones[14].pos.z + slot->bones[14].dir.z * DIMS.unk28;
    jetSki->riderJoints[15].mode = 0;
    boneB = &slot->bones[16];
    boneA = &slot->bones[15];
    boneC = &slot->bones[14];
    SolveTwoBoneIkMaybe(&boneA->pos.x, &boneA->pos.y, &boneA->pos.z, boneB->pos.x, boneB->pos.y, boneB->pos.z,
                        boneC->pos.x, boneC->pos.y, boneC->pos.z, DIMS.unk20 * DIMS.unk20, DIMS.unk24 * DIMS.unk24,
                        (-jetSki->forwardDir.x - jetSki->upDir.x) - jetSki->leftDir.x * lbl_8016FA40[jetSki->character],
                        (-jetSki->forwardDir.y - jetSki->upDir.y) - jetSki->leftDir.y * lbl_8016FA40[jetSki->character],
                        (-jetSki->forwardDir.z - jetSki->upDir.z) - jetSki->leftDir.z * lbl_8016FA40[jetSki->character]);
    boneB->dir.x = boneA->pos.x - boneB->pos.x;
    boneB->dir.y = boneA->pos.y - boneB->pos.y;
    boneB->dir.z = boneA->pos.z - boneB->pos.z;
    boneB->up.x = jetSki->forwardDir.x;
    boneB->up.y = jetSki->forwardDir.y;
    boneB->up.z = jetSki->forwardDir.z;
    OrthonormalizeBoneFrame(boneB);
    boneA->dir.x = boneC->pos.x - boneA->pos.x;
    boneA->dir.y = boneC->pos.y - boneA->pos.y;
    boneA->dir.z = boneC->pos.z - boneA->pos.z;
    boneA->up.x = jetSki->upDir.x;
    boneA->up.y = jetSki->upDir.y;
    boneA->up.z = jetSki->upDir.z;
    OrthonormalizeBoneFrame(boneA);
    slot->bones[11].pos.x = grip.pos.x + (gripLeft.x * lbl_8016F9E0[jetSki->character].x + grip.up.x * lbl_8016F9E0[jetSki->character].y + grip.dir.x * lbl_8016F9E0[jetSki->character].z);
    slot->bones[11].pos.y = grip.pos.y + (gripLeft.y * lbl_8016F9E0[jetSki->character].x + grip.up.y * lbl_8016F9E0[jetSki->character].y + grip.dir.y * lbl_8016F9E0[jetSki->character].z);
    slot->bones[11].pos.z = grip.pos.z + (gripLeft.z * lbl_8016F9E0[jetSki->character].x + grip.up.z * lbl_8016F9E0[jetSki->character].y + grip.dir.z * lbl_8016F9E0[jetSki->character].z);
    jetSki->riderJoints[24].targetPos.x = slot->bones[11].pos.x + slot->bones[11].dir.x * DIMS.unk28;
    jetSki->riderJoints[24].targetPos.y = slot->bones[11].pos.y + slot->bones[11].dir.y * DIMS.unk28;
    jetSki->riderJoints[24].targetPos.z = slot->bones[11].pos.z + slot->bones[11].dir.z * DIMS.unk28;
    jetSki->riderJoints[7].mode = 0;
    boneA = &slot->bones[12];
    boneC = &slot->bones[11];
    boneB = &slot->bones[13];
    SolveTwoBoneIkMaybe(&boneA->pos.x, &boneA->pos.y, &boneA->pos.z, boneB->pos.x, boneB->pos.y, boneB->pos.z,
                        boneC->pos.x, boneC->pos.y, boneC->pos.z, DIMS.unk20 * DIMS.unk20, DIMS.unk24 * DIMS.unk24,
                        (-jetSki->forwardDir.x - jetSki->upDir.x) + jetSki->leftDir.x * lbl_8016FA40[jetSki->character],
                        (-jetSki->forwardDir.y - jetSki->upDir.y) + jetSki->leftDir.y * lbl_8016FA40[jetSki->character],
                        (-jetSki->forwardDir.z - jetSki->upDir.z) + jetSki->leftDir.z * lbl_8016FA40[jetSki->character]);
    boneB->dir.x = boneA->pos.x - boneB->pos.x;
    boneB->dir.y = boneA->pos.y - boneB->pos.y;
    boneB->dir.z = boneA->pos.z - boneB->pos.z;
    boneB->up.x = jetSki->forwardDir.x;
    boneB->up.y = jetSki->forwardDir.y;
    boneB->up.z = jetSki->forwardDir.z;
    OrthonormalizeBoneFrame(boneB);
    boneA->dir.x = boneC->pos.x - boneA->pos.x;
    boneA->dir.y = boneC->pos.y - boneA->pos.y;
    boneA->dir.z = boneC->pos.z - boneA->pos.z;
    boneA->up.x = jetSki->upDir.x;
    boneA->up.y = jetSki->upDir.y;
    boneA->up.z = jetSki->upDir.z;
    OrthonormalizeBoneFrame(boneA);
    jetSki->riderJoints[20].mode = 1;
    jetSki->riderJoints[12].mode = 1;
    jetSki->riderJoints[11].mode = 1;
    jetSki->riderJoints[19].mode = 1;

    // The neck and the head, which turns with the stick
    bone8 = &slot->bones[8];
    bone9 = &slot->bones[9];
    bone10 = &slot->bones[10];
    t = DIMS.unkC + DIMS.unk8;
    bone9->pos.x = bone8->pos.x + t * bone8->dir.x;
    bone9->pos.y = bone8->pos.y + t * bone8->dir.y;
    bone9->pos.z = bone8->pos.z + t * bone8->dir.z;
    bone10->pos.x = bone9->pos.x + bone9->dir.x * DIMS.unk4;
    bone10->pos.y = bone9->pos.y + bone9->dir.y * DIMS.unk4;
    bone10->pos.z = bone9->pos.z + bone9->dir.z * DIMS.unk4;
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
            bone10->dir.x = sinA * jetSki->forwardDir.x + cosA * jetSki->leftDir.x;
            bone10->dir.y = upScale * (sinA * jetSki->forwardDir.y + cosA * jetSki->leftDir.y);
            bone10->dir.z = sinA * jetSki->forwardDir.z + cosA * jetSki->leftDir.z;
            bone10->up.x = upScale * jetSki->upDir.x;
            bone10->up.y = 1.0f + upScale * jetSki->upDir.y - upScale;
            bone10->up.z = upScale * jetSki->upDir.z;
            OrthonormalizeBoneFrame(bone10);
        }
    }
}

// Samples the animation; with blendA/blendB, bones 11 to 13 and 14 to 16 are pulled within reach of bone 8 and
// solved with IK. The legs are solved with IK too. With levelArms, bones 2 and 5 to 16 keep only the jet ski yaw.
// TODO: about 300 wrong lines (95 with registers masked), all scheduling and registers: in the IK calls the
// original loads the bone positions from slot->bones with offsets (0x1B4(r7)) where ours reuses the argument
// addresses, and it keeps the last track in r27. The countdown do-while is what gives the original's subic. loop.
s32 BuildPoseFromAnimWithArmIK(s32 playerId, PoseSlot* slot, RiderAnim animIdx, s32 frame, s32 blendA, s32 blendB, s32 levelArms) {
    AnimData* anim;
    AnimTrack* track;
    AnimFrame* animFrame;
    BoneFrame* boneB;
    BoneFrame* boneA;
    BoneFrame* boneC;
    BoneFrame* bone8;
    BoneFrame* bone13;
    BoneFrame* bone16;
    s32 skeleton;
    JetSki* jetSki;
    s32 numTracks;
    s32 i;
    s32 iter;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 len;
    f32 t;
    f32 ox;
    f32 oy;
    f32 oz;
    f32 rx;
    f32 ry;
    f32 rz;
    f32 lenSqA;
    f32 lenSqB;

    jetSki = &JetSkis[playerId];
    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    if (animIdx >= 26) {
        return -1;
    }
    anim = RiderAnimSets[skeleton][animIdx];
    numTracks = anim->numTracks;
    i = 0;
    do {
        track = anim->tracks[i];
        if (track != NULL) {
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
        case 0:
        case 1:
        case 3:
        case 4:
        case 17:
        case 18:
        case 19:
            JetSkiLocalToWorldForAnimation(jetSki, animFrame, &slot->bones[i]);
            break;
        case 2:
        case 5:
        case 6:
        case 7:
        case 8:
        case 9:
        case 10:
        case 11:
        case 12:
        case 13:
        case 14:
        case 15:
        case 16:
            if (levelArms) {
                AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &slot->bones[i]);
            } else {
                JetSkiLocalToWorldForAnimation(jetSki, animFrame, &slot->bones[i]);
            }
            break;
        }
    }

    iter = 3;
    do {
        if (blendA) {
            track = anim->tracks[11];
            JetSkiLocalToWorldForAnimation(jetSki, &track->frames[frame], &slot->bones[11]);
            track = anim->tracks[12];
            JetSkiLocalToWorldForAnimation(jetSki, &track->frames[frame], &slot->bones[12]);
            dx = slot->bones[13].pos.x - slot->bones[11].pos.x;
            dy = slot->bones[13].pos.y - slot->bones[11].pos.y;
            dz = slot->bones[13].pos.z - slot->bones[11].pos.z;
            len = dx * dx + dy * dy + dz * dz;
            if (len > (DIMS.unk24 + DIMS.unk20) * (DIMS.unk24 + DIMS.unk20)) {
                t = (DIMS.unk24 + DIMS.unk20) / sqrtf(len);
                slot->bones[13].pos.x = slot->bones[11].pos.x + t * dx;
                slot->bones[13].pos.y = slot->bones[11].pos.y + t * dy;
                slot->bones[13].pos.z = slot->bones[11].pos.z + t * dz;
            }
            dx = slot->bones[13].pos.x - slot->bones[8].pos.x;
            dy = slot->bones[13].pos.y - slot->bones[8].pos.y;
            dz = slot->bones[13].pos.z - slot->bones[8].pos.z;
            t = DIMS.unk44 / sqrtf(dx * dx + dy * dy + dz * dz);
            slot->bones[13].pos.x = slot->bones[8].pos.x + t * dx;
            slot->bones[13].pos.y = slot->bones[8].pos.y + t * dy;
            slot->bones[13].pos.z = slot->bones[8].pos.z + t * dz;
        }
        if (blendB) {
            track = anim->tracks[14];
            JetSkiLocalToWorldForAnimation(jetSki, &track->frames[frame], &slot->bones[14]);
            track = anim->tracks[15];
            JetSkiLocalToWorldForAnimation(jetSki, &track->frames[frame], &slot->bones[15]);
            dx = slot->bones[16].pos.x - slot->bones[14].pos.x;
            dy = slot->bones[16].pos.y - slot->bones[14].pos.y;
            dz = slot->bones[16].pos.z - slot->bones[14].pos.z;
            len = dx * dx + dy * dy + dz * dz;
            if (len > (DIMS.unk24 + DIMS.unk20) * (DIMS.unk24 + DIMS.unk20)) {
                t = (DIMS.unk24 + DIMS.unk20) / sqrtf(len);
                slot->bones[16].pos.x = slot->bones[14].pos.x + t * dx;
                slot->bones[16].pos.y = slot->bones[14].pos.y + t * dy;
                slot->bones[16].pos.z = slot->bones[14].pos.z + t * dz;
            }
            dx = slot->bones[16].pos.x - slot->bones[8].pos.x;
            dy = slot->bones[16].pos.y - slot->bones[8].pos.y;
            dz = slot->bones[16].pos.z - slot->bones[8].pos.z;
            t = DIMS.unk44 / sqrtf(dx * dx + dy * dy + dz * dz);
            slot->bones[16].pos.x = slot->bones[8].pos.x + t * dx;
            slot->bones[16].pos.y = slot->bones[8].pos.y + t * dy;
            slot->bones[16].pos.z = slot->bones[8].pos.z + t * dz;
        }
        dx = slot->bones[13].pos.x - slot->bones[16].pos.x;
        dy = slot->bones[13].pos.y - slot->bones[16].pos.y;
        dz = slot->bones[13].pos.z - slot->bones[16].pos.z;
        t = DIMS.unk1C / sqrtf(dx * dx + dy * dy + dz * dz);
        dx *= t;
        dy *= t;
        dz *= t;
        ox = 0.5 * (slot->bones[13].pos.x + slot->bones[16].pos.x);
        slot->bones[13].pos.x = ox + dx;
        oy = 0.5 * (slot->bones[13].pos.y + slot->bones[16].pos.y);
        slot->bones[13].pos.y = oy + dy;
        oz = 0.5 * (slot->bones[13].pos.z + slot->bones[16].pos.z);
        slot->bones[13].pos.z = oz + dz;
        slot->bones[16].pos.x = ox - dx;
        slot->bones[16].pos.y = oy - dy;
        slot->bones[16].pos.z = oz - dz;
    } while (--iter != 0);
    if (blendA) {
        SolveTwoBoneIkMaybe(&slot->bones[12].pos.x, &slot->bones[12].pos.y, &slot->bones[12].pos.z,
                            slot->bones[13].pos.x, slot->bones[13].pos.y, slot->bones[13].pos.z,
                            slot->bones[11].pos.x, slot->bones[11].pos.y, slot->bones[11].pos.z,
                            DIMS.unk20 * DIMS.unk20, DIMS.unk24 * DIMS.unk24,
                            slot->bones[12].pos.x - 0.5 * (slot->bones[11].pos.x + slot->bones[13].pos.x),
                            slot->bones[12].pos.y - 0.5 * (slot->bones[11].pos.y + slot->bones[13].pos.y),
                            slot->bones[12].pos.z - 0.5 * (slot->bones[11].pos.z + slot->bones[13].pos.z));
        slot->bones[13].dir.x = slot->bones[12].pos.x - slot->bones[13].pos.x;
        slot->bones[13].dir.y = slot->bones[12].pos.y - slot->bones[13].pos.y;
        slot->bones[13].dir.z = slot->bones[12].pos.z - slot->bones[13].pos.z;
        OrthonormalizeBoneFrame(&slot->bones[13]);
        slot->bones[12].dir.x = slot->bones[11].pos.x - slot->bones[12].pos.x;
        slot->bones[12].dir.y = slot->bones[11].pos.y - slot->bones[12].pos.y;
        slot->bones[12].dir.z = slot->bones[11].pos.z - slot->bones[12].pos.z;
        OrthonormalizeBoneFrame(&slot->bones[12]);
    }
    if (blendB) {
        SolveTwoBoneIkMaybe(&slot->bones[15].pos.x, &slot->bones[15].pos.y, &slot->bones[15].pos.z,
                            slot->bones[16].pos.x, slot->bones[16].pos.y, slot->bones[16].pos.z,
                            slot->bones[14].pos.x, slot->bones[14].pos.y, slot->bones[14].pos.z,
                            DIMS.unk20 * DIMS.unk20, DIMS.unk24 * DIMS.unk24,
                            slot->bones[15].pos.x - 0.5 * (slot->bones[14].pos.x + slot->bones[16].pos.x),
                            slot->bones[15].pos.y - 0.5 * (slot->bones[14].pos.y + slot->bones[16].pos.y),
                            slot->bones[15].pos.z - 0.5 * (slot->bones[14].pos.z + slot->bones[16].pos.z));
        slot->bones[16].dir.x = slot->bones[15].pos.x - slot->bones[16].pos.x;
        slot->bones[16].dir.y = slot->bones[15].pos.y - slot->bones[16].pos.y;
        slot->bones[16].dir.z = slot->bones[15].pos.z - slot->bones[16].pos.z;
        OrthonormalizeBoneFrame(&slot->bones[16]);
        slot->bones[15].dir.x = slot->bones[14].pos.x - slot->bones[15].pos.x;
        slot->bones[15].dir.y = slot->bones[14].pos.y - slot->bones[15].pos.y;
        slot->bones[15].dir.z = slot->bones[14].pos.z - slot->bones[15].pos.z;
        OrthonormalizeBoneFrame(&slot->bones[15]);
    }

    // The chest faces between the hands
    bone8 = &slot->bones[8];
    bone13 = &slot->bones[13];
    bone16 = &slot->bones[16];
    dx = bone13->pos.x - bone8->pos.x;
    dy = bone13->pos.y - bone8->pos.y;
    dz = bone13->pos.z - bone8->pos.z;
    ox = bone16->pos.x - bone8->pos.x;
    oy = bone16->pos.y - bone8->pos.y;
    oz = bone16->pos.z - bone8->pos.z;
    rx = oz * dy - oy * dz;
    ry = ox * dz - oz * dx;
    rz = oy * dx - ox * dy;
    t = 1.0f / sqrtf(rx * rx + ry * ry + rz * rz);
    bone8->up.x = t * rx;
    bone8->up.y = t * ry;
    bone8->up.z = t * rz;
    dx = 0.5 * (bone13->pos.x + bone16->pos.x) - bone8->pos.x;
    dy = 0.5 * (bone13->pos.y + bone16->pos.y) - bone8->pos.y;
    dz = 0.5 * (bone13->pos.z + bone16->pos.z) - bone8->pos.z;
    t = 1.0f / sqrtf(dx * dx + dy * dy + dz * dz);
    bone8->dir.x = t * dx;
    bone8->dir.y = t * dy;
    bone8->dir.z = t * dz;
    slot->bones[9].pos.x = slot->bones[8].pos.x + slot->bones[8].dir.x * (DIMS.unkC + DIMS.unk8);
    slot->bones[9].pos.y = slot->bones[8].pos.y + slot->bones[8].dir.y * (DIMS.unkC + DIMS.unk8);
    slot->bones[9].pos.z = slot->bones[8].pos.z + slot->bones[8].dir.z * (DIMS.unkC + DIMS.unk8);
    slot->bones[10].pos.x = slot->bones[9].pos.x + slot->bones[9].dir.x * DIMS.unk4;
    slot->bones[10].pos.y = slot->bones[9].pos.y + slot->bones[9].dir.y * DIMS.unk4;
    slot->bones[10].pos.z = slot->bones[9].pos.z + slot->bones[9].dir.z * DIMS.unk4;

    // The legs
    lenSqA = DIMS.unk2C * DIMS.unk2C;
    lenSqB = DIMS.unk30 * DIMS.unk30;
    boneB = &slot->bones[5];
    boneA = &slot->bones[4];
    boneC = &slot->bones[3];
    SolveTwoBoneIkMaybe(&boneA->pos.x, &boneA->pos.y, &boneA->pos.z, boneB->pos.x, boneB->pos.y, boneB->pos.z,
                        boneC->pos.x, boneC->pos.y, boneC->pos.z, lenSqA, lenSqB,
                        boneA->pos.x - 0.5 * (boneB->pos.x + boneC->pos.x),
                        boneA->pos.y - 0.5 * (boneB->pos.y + boneC->pos.y),
                        boneA->pos.z - 0.5 * (boneB->pos.z + boneC->pos.z));
    boneB->dir.x = boneA->pos.x - boneB->pos.x;
    boneB->dir.y = boneA->pos.y - boneB->pos.y;
    boneB->dir.z = boneA->pos.z - boneB->pos.z;
    OrthonormalizeBoneFrame(boneB);
    boneA->dir.x = boneC->pos.x - boneA->pos.x;
    boneA->dir.y = boneC->pos.y - boneA->pos.y;
    boneA->dir.z = boneC->pos.z - boneA->pos.z;
    OrthonormalizeBoneFrame(boneA);
    boneA = &slot->bones[1];
    boneB = &slot->bones[2];
    boneC = &slot->bones[0];
    SolveTwoBoneIkMaybe(&boneA->pos.x, &boneA->pos.y, &boneA->pos.z, boneB->pos.x, boneB->pos.y, boneB->pos.z,
                        boneC->pos.x, boneC->pos.y, boneC->pos.z, lenSqA, lenSqB,
                        boneA->pos.x - 0.5 * (boneB->pos.x + boneC->pos.x),
                        boneA->pos.y - 0.5 * (boneB->pos.y + boneC->pos.y),
                        boneA->pos.z - 0.5 * (boneB->pos.z + boneC->pos.z));
    boneB->dir.x = boneA->pos.x - boneB->pos.x;
    boneB->dir.y = boneA->pos.y - boneB->pos.y;
    boneB->dir.z = boneA->pos.z - boneB->pos.z;
    OrthonormalizeBoneFrame(boneB);
    boneA->dir.x = boneC->pos.x - boneA->pos.x;
    boneA->dir.y = boneC->pos.y - boneA->pos.y;
    boneA->dir.z = boneC->pos.z - boneA->pos.z;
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

// TODO: 138 lines left with symbols masked, all in the loop, which MWCC unrolls 8 times: the original keeps the
// slot offsets of the track pointers (i * 4 + 8 ...) in registers of their own and saves r20-r31 (ours r24-r31).
// The copy in main memory starts with an 8-byte header (the number of tracks at 0x4, of frames per track at 0x6),
// then the AnimData, the track pointers, the tracks and the frames.
void CopyAnimFromARAMToSRAM(s32 skeleton, s32 anim, AramFile* file) {
    u16 numTracks;
    u16 numFrames;
    s32 i;
    u32 framesOffset;
    AnimTrack* track;

    if ((lbl_80691440 = OSAlloc(file->length)) == NULL) {
        OSPanic(__FILE__, 785, "CopyAnimFromARAMToSRAM: Can't allocate memory for animation");
    }
    DCInvalidateRange(lbl_80691440, file->length);
    ARStartDMARead((u32)lbl_80691440, file->aramAddr, file->length);
    while (ARGetDMAStatus()) {
    }
    numTracks = ((u16*)lbl_80691440)[2];
    numFrames = ((u16*)lbl_80691440)[3];
    lbl_80691440 += 8;
    framesOffset = sizeof(AnimData) + numTracks * sizeof(AnimTrack*) + numTracks * sizeof(AnimTrack);
    for (i = 0; i < numTracks; i++) {
        track = (AnimTrack*)(lbl_80691440 + sizeof(AnimData) + numTracks * sizeof(AnimTrack*) + i * sizeof(AnimTrack));
        ((AnimTrack**)(lbl_80691440 + sizeof(AnimData)))[i] = track;
        track->numFrames = numFrames;
        track->frames = (AnimFrame*)(lbl_80691440 + framesOffset);
        framesOffset += numFrames * sizeof(AnimFrame);
    }
    RiderAnimSets[skeleton][anim] = (AnimData*)lbl_80691440;
    RiderAnimSets[skeleton][anim]->numTracks = numTracks;
    RiderAnimSets[skeleton][anim]->tracks = (AnimTrack**)(lbl_80691440 + sizeof(AnimData));
}

// Sets the modes of rider joints 8, 12, 16 and 20 and the two arm IK flags of BuildPoseFromAnimWithArmIK,
// per character, animation and frame range.
// TODO: 2 lines left: the addi that computes joints (r10 + 0x750) is scheduled after li r0, 1 instead of right after the add.
// TODO: name the characters (the outer case labels).
// TODO: the empty ranges (`if (frame < N) { return; }`, and the `if (frame >= N) { return; }` that ends some ladders)
// are kept because the asm has their compares; the developers may have written them another way.
void SetRiderJointModesForAnimFrame(s32 playerId, RiderAnim anim, s32 frame, s32* outBlendA, s32* outBlendB) {
    JetSki* jetSki = &JetSkis[playerId];
    RiderJoint* joints = jetSki->riderJoints;

    jetSki->riderJoints[12].mode = 4;
    jetSki->riderJoints[20].mode = 4;
    jetSki->riderJoints[8].mode = 2;
    jetSki->riderJoints[16].mode = 3;
    *outBlendA = 1;
    *outBlendB = 1;
    switch (jetSki->character) {
    case 0:
        switch (anim) {
        case ANIM_BACKWARDS:
            if (frame < 1) {
                return;
            }
            if (frame < 10) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 15) {
                joints[12].mode = 1;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 31) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 41) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 2;
                *outBlendA = 0;
                return;
            }
            if (frame < 83) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 3;
                joints[16].mode = 2;
                return;
            }
            if (frame < 93) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 114) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame >= 124) {
                return;
            }
            break;
        case ANIM_JANKY:
            if ((frame >= 14) && (frame < 15)) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_WAVE_CROWD:
            if (frame < 27) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 96) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 116) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 132) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 149) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                *outBlendA = 0;
                return;
            }
            joints[12].mode = 1;
            joints[20].mode = 1;
            joints[8].mode = 0;
            *outBlendA = 0;
            return;
        case ANIM_GET_UP_FAST:
            if (frame < 22) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 29) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 47) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 52) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 59) {
                joints[12].mode = 1;
                return;
            }
            if (frame >= 65) {
                return;
            }
            break;
        case ANIM_GET_UP_STRUGGLE:
            if (frame < 17) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 44) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 53) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 70) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 77) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame < 86) {
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_IDLE:
            if (frame < 1) {
                return;
            }
            if (frame < 13) {
                joints[20].mode = 1;
                return;
            }
            if (frame < 70) {
                joints[20].mode = 0;
                return;
            }
            if (frame < 82) {
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_CELEBRATE_BIG:
            if (frame < 7) {
                return;
            }
            if (frame < 14) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 20) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 27) {
                joints[12].mode = 1;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 35) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 56) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 120) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 138) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame >= 149) {
                return;
            }
            break;
        case ANIM_CELEBRATE:
            if (frame < 1) {
                return;
            }
            if (frame < 13) {
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 100) {
                joints[20].mode = 0;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 119) {
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_SAD:
            if (frame < 1) {
                return;
            }
            if (frame < 9) {
                joints[20].mode = 1;
                return;
            }
            if (frame < 16) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 34) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 37) {
                return;
            }
            if (frame < 128) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame >= 149) {
                return;
            }
            break;
        case ANIM_RETIRE:
            if (frame < 1) {
                return;
            }
            if (frame < 9) {
                joints[20].mode = 1;
                return;
            }
            if (frame < 16) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 34) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 37) {
                return;
            }
            if (frame < 103) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 149) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            joints[12].mode = 1;
            joints[20].mode = 1;
            joints[8].mode = 1;
            joints[16].mode = 1;
            *outBlendA = 0;
            *outBlendB = 0;
            return;
        case ANIM_HANDSTAND:
            if (frame < 8) {
                return;
            }
            if (frame < 13) {
                joints[20].mode = 1;
                return;
            }
            if (frame < 55) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame >= 72) {
                return;
            }
            break;
        case ANIM_STANDING:
            if (frame < 7) {
                return;
            }
            if (frame < 11) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 29) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 39) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                return;
            }
            if (frame < 51) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame < 58) {
                return;
            }
            if (frame < 59) {
                return;
            }
            if (frame < 60) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                return;
            }
            if (frame < 81) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 90) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 93) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 99) {
                joints[12].mode = 1;
                return;
            }
            return;
        case ANIM_HEEL_CLICKER:
            if (frame < 1) {
                return;
            }
            if (frame < 2) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame < 28) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 31) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_CELEBRATE_SMALL:
            if ((frame >= 1) && (frame < 31)) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_BULLET:
            if (frame < 7) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 9) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 18) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 24) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 33) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 43) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 53) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 59) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 64) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame >= 73) {
                return;
            }
            break;
        case ANIM_LEFT_CANCAN:
            if ((frame >= 1) && (frame < 30)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_RIGHT_CANCAN:
            if ((frame >= 1) && (frame < 30)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_NACNAC:
            if (frame < 1) {
                return;
            }
            if (frame < 5) {
                joints[20].mode = 0;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 20) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 21) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 22) {
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 25) {
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame >= 29) {
                return;
            }
            break;
        case ANIM_COWBOY:
            if (frame < 6) {
                return;
            }
            if (frame < 11) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 18) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 47) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 48) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 60) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 79) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 91) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 102) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame >= 108) {
                return;
            }
            break;
        case ANIM_SUPERMAN:
            if ((frame >= 1) && (frame < 32)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_FLIP_SUB:
            if (frame < 3) {
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 10) {
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 18) {
                joints[12].mode = 1;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 55) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 64) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 81) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 91) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 96) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 108) {
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_RIGHT:
            if ((frame >= 1) && (frame < 29)) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_LEFT:
            if ((frame >= 1) && (frame < 29)) {
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            return;
        case ANIM_DODGE_LEFT:
            if ((frame >= 1) && (frame < 22)) {
                joints[12].mode = 1;
                return;
            }
            return;
        case ANIM_DODGE_RIGHT:
            if ((frame >= 1) && (frame < 22)) {
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_CELEBRATE_WAVE_CROWD:
            if (frame < 1) {
                return;
            }
            if (frame < 16) {
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 57) {
                joints[20].mode = 0;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            joints[20].mode = 0;
            joints[16].mode = 1;
            *outBlendB = 0;
            return;
        }
        return;
    case 1:
        switch (anim) {
        case ANIM_BACKWARDS:
            if (frame < 6) {
                return;
            }
            if (frame < 14) {
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 18) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 42) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 50) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 3;
                joints[16].mode = 2;
                return;
            }
            if (frame < 94) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 3;
                joints[16].mode = 2;
                return;
            }
            if (frame < 104) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 133) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame >= 143) {
                return;
            }
            break;
        case ANIM_JANKY:
            if ((frame >= 14) && (frame < 15)) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_WAVE_CROWD:
            if (frame < 95) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 119) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 149) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                return;
            }
            joints[12].mode = 1;
            joints[20].mode = 1;
            joints[8].mode = 0;
            return;
        case ANIM_GET_UP_FAST:
            if (frame < 29) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 38) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 56) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 62) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 75) {
                joints[12].mode = 1;
                joints[20].mode = 0;
                return;
            }
            if (frame < 93) {
                joints[20].mode = 1;
                return;
            }
            if (frame >= 101) {
                return;
            }
            break;
        case ANIM_GET_UP_STRUGGLE:
            if (frame < 20) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 86) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 92) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 99) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame < 116) {
                joints[20].mode = 1;
                return;
            }
            if (frame >= 124) {
                return;
            }
            break;
        case ANIM_IDLE:
            if ((frame >= 47) && (frame < 110)) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_CELEBRATE_BIG:
            if (frame < 1) {
                return;
            }
            if (frame < 45) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 142) {
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame >= 149) {
                return;
            }
            break;
        case ANIM_CELEBRATE:
            if ((frame >= 5) && (frame < 119)) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_SAD:
            if ((frame >= 1) && (frame < 149)) {
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_RETIRE:
            if (frame < 1) {
                return;
            }
            if (frame < 45) {
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 64) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 87) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 99) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 149) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            joints[12].mode = 1;
            joints[20].mode = 1;
            joints[8].mode = 1;
            joints[16].mode = 1;
            *outBlendA = 0;
            *outBlendB = 0;
            return;
        case ANIM_HANDSTAND:
            if (frame < 10) {
                return;
            }
            if (frame < 15) {
                joints[20].mode = 1;
                return;
            }
            if (frame < 59) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame >= 76) {
                return;
            }
            break;
        case ANIM_STANDING:
            if (frame < 1) {
                return;
            }
            if (frame < 15) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 33) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 36) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 49) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                return;
            }
            if (frame < 56) {
                joints[12].mode = 1;
                joints[20].mode = 0;
                return;
            }
            if (frame < 66) {
                joints[20].mode = 1;
                return;
            }
            if (frame < 67) {
                return;
            }
            if (frame < 74) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                return;
            }
            if (frame < 86) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame >= 100) {
                return;
            }
            break;
        case ANIM_HEEL_CLICKER:
            if ((frame >= 1) && (frame < 31)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_CELEBRATE_SMALL:
            if ((frame >= 3) && (frame < 35)) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_BULLET:
            if (frame < 3) {
                return;
            }
            if (frame < 9) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 14) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 53) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 57) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 63) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 69) {
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame >= 75) {
                return;
            }
            break;
        case ANIM_LEFT_CANCAN:
            if (frame < 4) {
                return;
            }
            if (frame < 26) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame >= 29) {
                return;
            }
            break;
        case ANIM_RIGHT_CANCAN:
            if (frame < 4) {
                return;
            }
            if (frame < 26) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame >= 29) {
                return;
            }
            break;
        case ANIM_NACNAC:
            if (frame < 1) {
                return;
            }
            if (frame < 3) {
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 20) {
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 23) {
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 29) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_COWBOY:
            if (frame < 9) {
                return;
            }
            if (frame < 18) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 28) {
                joints[12].mode = 1;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 32) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 46) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 51) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 76) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 92) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 100) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame >= 111) {
                return;
            }
            break;
        case ANIM_SUPERMAN:
            if ((frame >= 1) && (frame < 32)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_FLIP_SUB:
            if (frame < 1) {
                return;
            }
            if (frame < 10) {
                joints[20].mode = 1;
                return;
            }
            if (frame < 22) {
                joints[12].mode = 1;
                joints[20].mode = 0;
                return;
            }
            if (frame < 33) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                return;
            }
            if (frame < 63) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame < 79) {
                joints[12].mode = 1;
                joints[20].mode = 0;
                return;
            }
            if (frame < 87) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                return;
            }
            if (frame < 98) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame >= 113) {
                return;
            }
            break;
        case ANIM_OVERTAKE_WAVE_RIGHT:
            if ((frame >= 1) && (frame < 32)) {
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_LEFT:
            if ((frame >= 1) && (frame < 32)) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            return;
        case ANIM_DODGE_LEFT:
            if ((frame >= 1) && (frame < 24)) {
                joints[12].mode = 1;
                return;
            }
            return;
        case ANIM_DODGE_RIGHT:
            if ((frame >= 1) && (frame < 24)) {
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_CELEBRATE_WAVE_CROWD:
            if (frame < 1) {
                return;
            }
            if (frame < 54) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            joints[16].mode = 1;
            *outBlendB = 0;
            return;
        }
        return;
    case 2:
        switch (anim) {
        case ANIM_BACKWARDS:
            if (frame < 1) {
                return;
            }
            if (frame < 9) {
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 14) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 37) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 56) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 64) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 3;
                joints[16].mode = 2;
                return;
            }
            if (frame < 76) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 85) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 100) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 104) {
                joints[20].mode = 1;
                return;
            }
            if (frame >= 114) {
                return;
            }
            break;
        case ANIM_JANKY:
            if (frame < 14) {
                return;
            }
            if (frame < 15) {
                return;
            }
            return;
        case ANIM_WAVE_CROWD:
            if (frame < 1) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 89) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 119) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 134) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 149) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            joints[12].mode = 1;
            joints[20].mode = 1;
            joints[8].mode = 0;
            *outBlendA = 0;
            return;
        case ANIM_GET_UP_FAST:
            if (frame < 16) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 30) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 48) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 53) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 55) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 62) {
                joints[12].mode = 1;
                return;
            }
            if (frame >= 70) {
                return;
            }
            break;
        case ANIM_GET_UP_STRUGGLE:
            if (frame < 13) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 42) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 64) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 72) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 85) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 92) {
                joints[12].mode = 1;
                return;
            }
            if (frame >= 97) {
                return;
            }
            break;
        case ANIM_IDLE:
            if (frame < 1) {
                return;
            }
            if (frame < 5) {
                joints[20].mode = 0;
                return;
            }
            if (frame < 19) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame < 131) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                return;
            }
            if (frame < 145) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame < 150) {
                joints[20].mode = 0;
                return;
            }
            return;
        case ANIM_CELEBRATE_BIG:
            if (frame < 1) {
                return;
            }
            if (frame < 7) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 12) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 18) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 20) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 24) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 26) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 36) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 136) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame >= 149) {
                return;
            }
            break;
        case ANIM_CELEBRATE:
            if (frame < 1) {
                return;
            }
            if (frame < 12) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 26) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 101) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 119) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_SAD:
            if (frame < 22) {
                return;
            }
            if (frame < 131) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 149) {
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_RETIRE:
            if (frame < 1) {
                return;
            }
            if (frame < 19) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 86) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 149) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            joints[12].mode = 1;
            joints[20].mode = 1;
            joints[8].mode = 1;
            joints[16].mode = 1;
            *outBlendA = 0;
            *outBlendB = 0;
            return;
        case ANIM_HANDSTAND:
            if (frame < 7) {
                return;
            }
            if (frame < 13) {
                joints[12].mode = 1;
                joints[20].mode = 0;
                return;
            }
            if (frame < 54) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame >= 69) {
                return;
            }
            break;
        case ANIM_STANDING:
            if (frame < 5) {
                return;
            }
            if (frame < 20) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 29) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                return;
            }
            if (frame < 39) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame < 56) {
                return;
            }
            if (frame < 57) {
                return;
            }
            if (frame < 58) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                return;
            }
            if (frame < 79) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 93) {
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 98) {
                joints[20].mode = 0;
                return;
            }
            return;
        case ANIM_HEEL_CLICKER:
            if ((frame >= 1) && (frame < 31)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_CELEBRATE_SMALL:
            if (frame < 1) {
                return;
            }
            if (frame < 25) {
                joints[20].mode = 0;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame >= 30) {
                return;
            }
            break;
        case ANIM_BULLET:
            if (frame < 1) {
                return;
            }
            if (frame < 6) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 12) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 17) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 21) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 30) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 41) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 47) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 50) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 57) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 67) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_LEFT_CANCAN:
            if ((frame >= 1) && (frame < 29)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_RIGHT_CANCAN:
            if ((frame >= 1) && (frame < 29)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_NACNAC:
            if (frame < 1) {
                return;
            }
            if (frame < 4) {
                joints[20].mode = 0;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 20) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 21) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 24) {
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame >= 29) {
                return;
            }
            break;
        case ANIM_COWBOY:
            if (frame < 5) {
                return;
            }
            if (frame < 9) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 28) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 34) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 57) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 60) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 69) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 76) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 82) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 88) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame >= 95) {
                return;
            }
            break;
        case ANIM_SUPERMAN:
            if ((frame >= 1) && (frame < 32)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_FLIP_SUB:
            if (frame < 3) {
                return;
            }
            if (frame < 16) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 22) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 39) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 50) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 58) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 74) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 83) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 99) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_RIGHT:
            if ((frame >= 1) && (frame < 38)) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_LEFT:
            if ((frame >= 1) && (frame < 38)) {
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            return;
        case ANIM_DODGE_LEFT:
            if ((frame >= 1) && (frame < 24)) {
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            return;
        case ANIM_DODGE_RIGHT:
            if ((frame >= 1) && (frame < 24)) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_CELEBRATE_WAVE_CROWD:
            if (frame < 1) {
                return;
            }
            if (frame < 54) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            joints[8].mode = 1;
            joints[16].mode = 1;
            *outBlendA = 0;
            *outBlendB = 0;
            return;
        }
        return;
    case 3:
        switch (anim) {
        case ANIM_BACKWARDS:
            if (frame < 1) {
                return;
            }
            if (frame < 9) {
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 15) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 27) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 31) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 41) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 2;
                *outBlendA = 0;
                return;
            }
            if (frame < 84) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 3;
                joints[16].mode = 2;
                return;
            }
            if (frame < 92) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 113) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 124) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_JANKY:
            if ((frame >= 14) && (frame < 15)) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_WAVE_CROWD:
            if (frame < 111) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 123) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 149) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                *outBlendA = 0;
                return;
            }
            joints[12].mode = 1;
            joints[20].mode = 1;
            joints[8].mode = 0;
            *outBlendA = 0;
            return;
        case ANIM_GET_UP_FAST:
            if (frame < 9) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 24) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 46) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 54) {
                joints[12].mode = 1;
                joints[8].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 59) {
                joints[12].mode = 1;
                return;
            }
            if (frame >= 65) {
                return;
            }
            break;
        case ANIM_GET_UP_STRUGGLE:
            if (frame < 4) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 9) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 28) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 47) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 57) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 74) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 86) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 94) {
                joints[12].mode = 1;
                return;
            }
            if (frame >= 97) {
                return;
            }
            break;
        case ANIM_IDLE:
            if (frame < 1) {
                return;
            }
            if (frame < 75) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame >= 84) {
                return;
            }
            break;
        case ANIM_CELEBRATE_BIG:
            if (frame < 1) {
                return;
            }
            if (frame < 30) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 41) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 47) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 61) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 73) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 104) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 107) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 132) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 144) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 149) {
                joints[12].mode = 1;
                return;
            }
            return;
        case ANIM_CELEBRATE:
            if ((frame >= 1) && (frame < 119)) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_SAD:
            if ((frame >= 11) && (frame < 149)) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_RETIRE:
            if (frame < 14) {
                return;
            }
            if (frame < 32) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 64) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 149) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            joints[12].mode = 1;
            joints[20].mode = 1;
            joints[8].mode = 1;
            joints[16].mode = 1;
            *outBlendA = 0;
            *outBlendB = 0;
            return;
        case ANIM_HANDSTAND:
            if (frame < 7) {
                return;
            }
            if (frame < 12) {
                joints[20].mode = 1;
                return;
            }
            if (frame < 50) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame >= 68) {
                return;
            }
            break;
        case ANIM_STANDING:
            if (frame < 7) {
                return;
            }
            if (frame < 11) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 29) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 38) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                return;
            }
            if (frame < 51) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame < 58) {
                return;
            }
            if (frame < 59) {
                return;
            }
            if (frame < 60) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                return;
            }
            if (frame < 63) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 82) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 91) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 93) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 99) {
                joints[12].mode = 1;
                return;
            }
            return;
        case ANIM_HEEL_CLICKER:
            if ((frame >= 1) && (frame < 31)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_CELEBRATE_SMALL:
            if ((frame >= 1) && (frame < 30)) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_BULLET:
            if (frame < 1) {
                return;
            }
            if (frame < 7) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 15) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 28) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 29) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 48) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 56) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 64) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 73) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_LEFT_CANCAN:
            if ((frame >= 1) && (frame < 27)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_RIGHT_CANCAN:
            if ((frame >= 1) && (frame < 27)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_NACNAC:
            if (frame < 1) {
                return;
            }
            if (frame < 4) {
                joints[20].mode = 0;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 20) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 21) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 25) {
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame >= 29) {
                return;
            }
            break;
        case ANIM_COWBOY:
            if (frame < 5) {
                return;
            }
            if (frame < 9) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 15) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 32) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 45) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 57) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 68) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 70) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 87) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 93) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 99) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame >= 106) {
                return;
            }
            break;
        case ANIM_SUPERMAN:
            if ((frame >= 1) && (frame < 32)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_FLIP_SUB:
            if (frame < 9) {
                return;
            }
            if (frame < 19) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 25) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 41) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 54) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 63) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 80) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 90) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 92) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 102) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame >= 108) {
                return;
            }
            break;
        case ANIM_OVERTAKE_WAVE_RIGHT:
            if ((frame >= 1) && (frame < 30)) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_LEFT:
            if ((frame >= 1) && (frame < 30)) {
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            return;
        case ANIM_DODGE_LEFT:
            if (frame < 1) {
                return;
            }
            if (frame < 21) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 24) {
                joints[12].mode = 1;
                return;
            }
            return;
        case ANIM_DODGE_RIGHT:
            if (frame < 1) {
                return;
            }
            if (frame < 21) {
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 24) {
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_CELEBRATE_WAVE_CROWD:
            if (frame < 1) {
                return;
            }
            if (frame < 54) {
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            joints[8].mode = 1;
            *outBlendA = 0;
            return;
        }
        return;
    case 4:
        switch (anim) {
        case ANIM_BACKWARDS:
            if (frame < 4) {
                return;
            }
            if (frame < 6) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 13) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 18) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 20) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 37) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 40) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 48) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 2;
                *outBlendA = 0;
                return;
            }
            if (frame < 85) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 3;
                joints[16].mode = 2;
                return;
            }
            if (frame < 94) {
                joints[12].mode = 1;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 110) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 113) {
                joints[20].mode = 1;
                return;
            }
            if (frame >= 125) {
                return;
            }
            break;
        case ANIM_JANKY:
            if ((frame >= 14) && (frame < 15)) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_WAVE_CROWD:
            if (frame < 99) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 121) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 139) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                *outBlendA = 0;
                return;
            }
            joints[12].mode = 1;
            joints[20].mode = 1;
            joints[8].mode = 0;
            *outBlendA = 0;
            return;
        case ANIM_GET_UP_FAST:
            if (frame < 13) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 26) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 43) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 49) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 52) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame < 59) {
                joints[20].mode = 1;
                return;
            }
            if (frame >= 66) {
                return;
            }
            break;
        case ANIM_GET_UP_STRUGGLE:
            if (frame < 27) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 40) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 58) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 66) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 70) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame < 75) {
                joints[20].mode = 1;
                return;
            }
            if (frame >= 82) {
                return;
            }
            break;
        case ANIM_IDLE:
            if (frame < 1) {
                return;
            }
            if (frame < 46) {
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 89) {
                joints[12].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 91) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 101) {
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_CELEBRATE_BIG:
            if (frame < 1) {
                return;
            }
            if (frame < 23) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 35) {
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 50) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 125) {
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 139) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame >= 149) {
                return;
            }
            break;
        case ANIM_CELEBRATE:
            if ((frame >= 1) && (frame < 119)) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_SAD:
            if (frame < 1) {
                return;
            }
            if (frame < 89) {
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame >= 149) {
                return;
            }
            break;
        case ANIM_RETIRE:
            if (frame < 1) {
                return;
            }
            if (frame < 12) {
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 29) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 64) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 83) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 99) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 111) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 124) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 149) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            joints[12].mode = 1;
            joints[20].mode = 1;
            joints[8].mode = 1;
            joints[16].mode = 1;
            *outBlendA = 0;
            *outBlendB = 0;
            return;
        case ANIM_HANDSTAND:
            if (frame < 6) {
                return;
            }
            if (frame < 11) {
                joints[12].mode = 1;
                joints[20].mode = 0;
                return;
            }
            if (frame < 55) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame >= 71) {
                return;
            }
            break;
        case ANIM_STANDING:
            if (frame < 7) {
                return;
            }
            if (frame < 9) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 27) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 36) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                return;
            }
            if (frame < 47) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame < 58) {
                return;
            }
            if (frame < 59) {
                return;
            }
            if (frame < 60) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 80) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 91) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 95) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 99) {
                joints[12].mode = 1;
                return;
            }
            return;
        case ANIM_HEEL_CLICKER:
            if ((frame >= 1) && (frame < 31)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_CELEBRATE_SMALL:
            if (frame < 1) {
                return;
            }
            if (frame < 26) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame >= 31) {
                return;
            }
            break;
        case ANIM_BULLET:
            if (frame < 8) {
                return;
            }
            if (frame < 14) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 20) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 32) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 38) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 51) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 54) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 60) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 70) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_LEFT_CANCAN:
            if ((frame >= 1) && (frame < 30)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_RIGHT_CANCAN:
            if ((frame >= 1) && (frame < 30)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_NACNAC:
            if (frame < 1) {
                return;
            }
            if (frame < 4) {
                joints[20].mode = 0;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 20) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 21) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 24) {
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame >= 29) {
                return;
            }
            break;
        case ANIM_COWBOY:
            if (frame < 5) {
                return;
            }
            if (frame < 7) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 15) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 37) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 45) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 58) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 72) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 95) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 100) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame >= 110) {
                return;
            }
            break;
        case ANIM_SUPERMAN:
            if ((frame >= 1) && (frame < 33)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_FLIP_SUB:
            if (frame < 3) {
                return;
            }
            if (frame < 9) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 17) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 23) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 41) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 53) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 61) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 78) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 85) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 87) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 104) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_RIGHT:
            if ((frame >= 1) && (frame < 27)) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_LEFT:
            if ((frame >= 1) && (frame < 27)) {
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            return;
        case ANIM_DODGE_LEFT:
            if ((frame >= 1) && (frame < 39)) {
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            return;
        case ANIM_DODGE_RIGHT:
            if ((frame >= 1) && (frame < 39)) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_CELEBRATE_WAVE_CROWD:
            if (frame < 1) {
                return;
            }
            if (frame < 54) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            joints[16].mode = 1;
            *outBlendB = 0;
            return;
        }
        return;
    case 5:
        switch (anim) {
        case ANIM_BACKWARDS:
            if (frame < 9) {
                return;
            }
            if (frame < 16) {
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 22) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 42) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 47) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 3;
                joints[16].mode = 0;
                return;
            }
            if (frame < 68) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 3;
                joints[16].mode = 2;
                return;
            }
            if (frame < 69) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 3;
                joints[16].mode = 2;
                return;
            }
            if (frame < 84) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 3;
                joints[16].mode = 2;
                return;
            }
            if (frame < 91) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 2;
                *outBlendA = 0;
                return;
            }
            if (frame < 106) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 114) {
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame >= 134) {
                return;
            }
            break;
        case ANIM_JANKY:
            if ((frame >= 14) && (frame < 15)) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_WAVE_CROWD:
            if (frame < 115) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 129) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 139) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 149) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            joints[12].mode = 1;
            joints[20].mode = 1;
            return;
        case ANIM_GET_UP_FAST:
            if (frame < 27) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 35) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 45) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 70) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame < 78) {
                return;
            }
            if (frame < 82) {
                joints[20].mode = 1;
                return;
            }
            if (frame >= 90) {
                return;
            }
            break;
        case ANIM_GET_UP_STRUGGLE:
            if (frame < 26) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 42) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 52) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 71) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 79) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame >= 99) {
                return;
            }
            break;
        case ANIM_IDLE:
            if (frame < 1) {
                return;
            }
            if (frame < 46) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 101) {
                joints[12].mode = 0;
                joints[20].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            return;
        case ANIM_CELEBRATE_BIG:
            if (frame < 1) {
                return;
            }
            if (frame < 44) {
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 131) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 149) {
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_CELEBRATE:
            if ((frame >= 1) && (frame < 119)) {
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            return;
        case ANIM_SAD:
            if (frame < 1) {
                return;
            }
            if (frame < 27) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 60) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 143) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame >= 149) {
                return;
            }
            break;
        case ANIM_RETIRE:
            if (frame < 1) {
                return;
            }
            if (frame < 27) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 60) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 86) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 128) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 149) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            joints[12].mode = 1;
            joints[20].mode = 1;
            joints[8].mode = 1;
            joints[16].mode = 1;
            *outBlendA = 0;
            *outBlendB = 0;
            return;
        case ANIM_HANDSTAND:
            if (frame < 15) {
                return;
            }
            if (frame < 19) {
                joints[12].mode = 1;
                return;
            }
            if (frame < 61) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame >= 79) {
                return;
            }
            break;
        case ANIM_STANDING:
            if (frame < 7) {
                return;
            }
            if (frame < 11) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 29) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 38) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                return;
            }
            if (frame < 51) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame < 58) {
                return;
            }
            if (frame < 59) {
                return;
            }
            if (frame < 60) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                return;
            }
            if (frame < 63) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 82) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 91) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 93) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 99) {
                joints[12].mode = 1;
                return;
            }
            return;
        case ANIM_HEEL_CLICKER:
            if ((frame >= 1) && (frame < 31)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_CELEBRATE_SMALL:
            if ((frame >= 1) && (frame < 27)) {
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            return;
        case ANIM_BULLET:
            if (frame < 1) {
                joints[20].mode = 0;
                return;
            }
            if (frame < 15) {
                joints[12].mode = 1;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 33) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 40) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 53) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 59) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 64) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 79) {
                joints[12].mode = 1;
                return;
            }
            return;
        case ANIM_LEFT_CANCAN:
            if ((frame >= 1) && (frame < 30)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_RIGHT_CANCAN:
            if ((frame >= 1) && (frame < 30)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_NACNAC:
            if (frame < 1) {
                return;
            }
            if (frame < 4) {
                joints[12].mode = 0;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 20) {
                joints[12].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 21) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 25) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame >= 29) {
                return;
            }
            break;
        case ANIM_COWBOY:
            if (frame < 5) {
                return;
            }
            if (frame < 9) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 15) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 32) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 45) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 57) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 68) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 70) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 87) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 93) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 99) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame >= 106) {
                return;
            }
            break;
        case ANIM_SUPERMAN:
            if ((frame >= 1) && (frame < 32)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_FLIP_SUB:
            if (frame < 9) {
                return;
            }
            if (frame < 19) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 25) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 41) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 54) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 63) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 80) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 90) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 92) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 102) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame >= 108) {
                return;
            }
            break;
        case ANIM_OVERTAKE_WAVE_RIGHT:
            if (frame < 1) {
                return;
            }
            if (frame < 23) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame >= 25) {
                return;
            }
            break;
        case ANIM_OVERTAKE_WAVE_LEFT:
            if (frame < 1) {
                return;
            }
            if (frame < 23) {
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame >= 25) {
                return;
            }
            break;
        case ANIM_DODGE_LEFT:
            if ((frame >= 1) && (frame < 25)) {
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            return;
        case ANIM_DODGE_RIGHT:
            if ((frame >= 1) && (frame < 25)) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_CELEBRATE_WAVE_CROWD:
            if (frame < 1) {
                return;
            }
            if (frame < 54) {
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            joints[8].mode = 1;
            *outBlendA = 0;
            return;
        }
        return;
    case 6:
        switch (anim) {
        case ANIM_BACKWARDS:
            if (frame < 1) {
                return;
            }
            if (frame < 11) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 16) {
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 23) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 37) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 52) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 56) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 3;
                joints[16].mode = 2;
                return;
            }
            if (frame < 67) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 74) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 77) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 90) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 95) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[16].mode = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 103) {
                joints[16].mode = 0;
                *outBlendB = 0;
                return;
            }
            if (frame >= 107) {
                return;
            }
            break;
        case ANIM_JANKY:
            if (frame < 14) {
                return;
            }
            if (frame < 15) {
                return;
            }
            return;
        case ANIM_WAVE_CROWD:
            if (frame < 30) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 65) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 103) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 113) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 118) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 149) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            joints[12].mode = 1;
            joints[20].mode = 1;
            joints[8].mode = 0;
            *outBlendA = 0;
            return;
        case ANIM_GET_UP_FAST:
            if (frame < 16) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 29) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 47) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 52) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 60) {
                joints[12].mode = 1;
                return;
            }
            if ((frame >= 70) && (frame < 79)) {
                joints[12].mode = 1;
                return;
            }
            return;
        case ANIM_GET_UP_STRUGGLE:
            if (frame < 3) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 22) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 47) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 56) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 71) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 79) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 82) {
                joints[12].mode = 1;
                return;
            }
            if (frame >= 97) {
                return;
            }
            break;
        case ANIM_IDLE:
            if (frame >= 60) {
                return;
            }
            break;
        case ANIM_CELEBRATE_BIG:
            if (frame < 1) {
                return;
            }
            if (frame < 19) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 26) {
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 36) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 46) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 50) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 76) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 92) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 138) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 149) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_CELEBRATE:
            if (frame < 1) {
                return;
            }
            if (frame < 18) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 104) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 119) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_SAD:
            if (frame < 1) {
                return;
            }
            if (frame < 82) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 149) {
                joints[16].mode = 0;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_RETIRE:
            if (frame < 14) {
                return;
            }
            if (frame < 25) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 43) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 76) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 149) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            joints[12].mode = 1;
            joints[20].mode = 1;
            joints[8].mode = 1;
            joints[16].mode = 1;
            *outBlendA = 0;
            *outBlendB = 0;
            return;
        case ANIM_HANDSTAND:
            if (frame < 5) {
                return;
            }
            if (frame < 10) {
                joints[12].mode = 1;
                return;
            }
            if (frame < 47) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame >= 61) {
                return;
            }
            break;
        case ANIM_STANDING:
            if (frame < 5) {
                return;
            }
            if (frame < 20) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 29) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                return;
            }
            if (frame < 39) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame < 56) {
                return;
            }
            if (frame < 57) {
                return;
            }
            if (frame < 58) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                return;
            }
            if (frame < 77) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 94) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_HEEL_CLICKER:
            if (frame < 4) {
                return;
            }
            if (frame < 26) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame >= 31) {
                return;
            }
            break;
        case ANIM_CELEBRATE_SMALL:
            if ((frame >= 1) && (frame < 31)) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_BULLET:
            if (frame < 4) {
                return;
            }
            if (frame < 9) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 14) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 21) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 30) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 38) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 45) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 50) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 56) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 61) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 65) {
                joints[12].mode = 1;
                return;
            }
            return;
        case ANIM_LEFT_CANCAN:
            if (frame < 1) {
                return;
            }
            if (frame < 27) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 30) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_RIGHT_CANCAN:
            if (frame < 1) {
                return;
            }
            if (frame < 27) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 30) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_NACNAC:
            if (frame < 1) {
                return;
            }
            if (frame < 3) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 4) {
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 19) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 20) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 21) {
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 23) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame >= 27) {
                return;
            }
            break;
        case ANIM_COWBOY:
            if (frame < 5) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 12) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 18) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 36) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 46) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 58) {
                joints[12].mode = 1;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 66) {
                joints[12].mode = 1;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 75) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 81) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 99) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_SUPERMAN:
            if (frame < 1) {
                return;
            }
            if (frame < 3) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame < 26) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 33) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_FLIP_SUB:
            if (frame < 9) {
                return;
            }
            if (frame < 18) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 20) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 39) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 49) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 57) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 82) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 93) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_RIGHT:
            if ((frame >= 1) && (frame < 21)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_LEFT:
            if ((frame >= 1) && (frame < 22)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            return;
        case ANIM_DODGE_LEFT:
            if ((frame >= 1) && (frame < 24)) {
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            return;
        case ANIM_DODGE_RIGHT:
            if ((frame >= 1) && (frame < 24)) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_CELEBRATE_WAVE_CROWD:
            if (frame < 1) {
                return;
            }
            if (frame < 54) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            joints[8].mode = 1;
            joints[16].mode = 1;
            *outBlendA = 0;
            *outBlendB = 0;
            return;
        }
        return;
    case 7:
        switch (anim) {
        case ANIM_BACKWARDS:
            if (frame < 4) {
                return;
            }
            if (frame < 9) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 15) {
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 21) {
                joints[12].mode = 1;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 38) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 82) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 3;
                joints[16].mode = 2;
                return;
            }
            if (frame < 95) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 101) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 107) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 115) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame >= 129) {
                return;
            }
            break;
        case ANIM_JANKY:
            if ((frame >= 14) && (frame < 15)) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_WAVE_CROWD:
            if (frame < 102) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 119) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 149) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            joints[12].mode = 1;
            joints[20].mode = 1;
            joints[8].mode = 0;
            *outBlendA = 0;
            return;
        case ANIM_GET_UP_FAST:
            if (frame < 19) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 36) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 63) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 78) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 81) {
                joints[12].mode = 1;
                return;
            }
            if (frame >= 86) {
                return;
            }
            break;
        case ANIM_GET_UP_STRUGGLE:
            if (frame < 27) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 40) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 47) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 79) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 86) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 94) {
                joints[12].mode = 0;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                return;
            }
            if (frame < 101) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame < 109) {
                joints[12].mode = 1;
                return;
            }
            return;
        case ANIM_IDLE:
            if (frame >= 79) {
                return;
            }
            break;
        case ANIM_CELEBRATE_BIG:
            if (frame < 1) {
                return;
            }
            if (frame < 64) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 67) {
                return;
            }
            if (frame < 139) {
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            if (frame >= 149) {
                return;
            }
            break;
        case ANIM_CELEBRATE:
            if (frame < 1) {
                return;
            }
            if (frame < 44) {
                joints[8].mode = 0;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 107) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 119) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_SAD:
            if (frame >= 149) {
                return;
            }
            break;
        case ANIM_RETIRE:
            if (frame < 7) {
                return;
            }
            if (frame < 56) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 68) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 97) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 111) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 149) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            joints[12].mode = 1;
            joints[20].mode = 1;
            joints[8].mode = 1;
            joints[16].mode = 1;
            *outBlendA = 0;
            *outBlendB = 0;
            return;
        case ANIM_HANDSTAND:
            if (frame < 8) {
                return;
            }
            if (frame < 14) {
                joints[12].mode = 1;
                return;
            }
            if (frame < 57) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame >= 74) {
                return;
            }
            break;
        case ANIM_STANDING:
            if (frame < 7) {
                return;
            }
            if (frame < 9) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 27) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 36) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                return;
            }
            if (frame < 47) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            if (frame < 58) {
                return;
            }
            if (frame < 59) {
                return;
            }
            if (frame < 60) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 80) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 91) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 95) {
                joints[12].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 99) {
                joints[12].mode = 1;
                return;
            }
            return;
        case ANIM_HEEL_CLICKER:
            if ((frame >= 1) && (frame < 31)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_CELEBRATE_SMALL:
            if ((frame >= 1) && (frame < 21)) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_BULLET:
            if (frame < 1) {
                return;
            }
            if (frame < 10) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 21) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 39) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 40) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 53) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 63) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 69) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame >= 80) {
                return;
            }
            break;
        case ANIM_LEFT_CANCAN:
            if ((frame >= 1) && (frame < 30)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_RIGHT_CANCAN:
            if ((frame >= 1) && (frame < 30)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_NACNAC:
            if (frame < 1) {
                return;
            }
            if (frame < 4) {
                joints[20].mode = 0;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame < 20) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 21) {
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 24) {
                joints[20].mode = 1;
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame >= 29) {
                return;
            }
            break;
        case ANIM_COWBOY:
            if (frame < 5) {
                return;
            }
            if (frame < 9) {
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 15) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                return;
            }
            if (frame < 32) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 45) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 57) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 68) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 70) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 87) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 93) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 99) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            if (frame >= 106) {
                return;
            }
            break;
        case ANIM_SUPERMAN:
            if ((frame >= 1) && (frame < 33)) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                return;
            }
            return;
        case ANIM_FLIP_SUB:
            if (frame < 1) {
                return;
            }
            if (frame < 19) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 29) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 43) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 56) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 65) {
                joints[12].mode = 0;
                joints[20].mode = 0;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 83) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 93) {
                joints[12].mode = 1;
                joints[20].mode = 1;
                joints[8].mode = 0;
                joints[16].mode = 0;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame < 102) {
                joints[8].mode = 1;
                joints[16].mode = 1;
                *outBlendA = 0;
                *outBlendB = 0;
                return;
            }
            if (frame >= 112) {
                return;
            }
            break;
        case ANIM_OVERTAKE_WAVE_RIGHT:
            if ((frame >= 1) && (frame < 28)) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_LEFT:
            if ((frame >= 1) && (frame < 28)) {
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            return;
        case ANIM_DODGE_LEFT:
            if ((frame >= 1) && (frame < 29)) {
                joints[8].mode = 1;
                *outBlendA = 0;
                return;
            }
            return;
        case ANIM_DODGE_RIGHT:
            if ((frame >= 1) && (frame < 29)) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            return;
        case ANIM_CELEBRATE_WAVE_CROWD:
            if (frame < 1) {
                return;
            }
            if (frame < 54) {
                joints[16].mode = 1;
                *outBlendB = 0;
                return;
            }
            joints[16].mode = 1;
            *outBlendB = 0;
            return;
        }
        return;
    }
}
