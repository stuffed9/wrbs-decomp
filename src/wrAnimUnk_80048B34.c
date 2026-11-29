#include <dolphin.h>
#include <libc/math.h>
#include <wr/jetski.h>
#include <wr/rideranim.h>
#include <wr/wrAnimUnk_80048B34.h>

// Computes the rider's bone lengths and rest offsets from the first animation of its set.
// TODO: the name of this file is unknown; it holds the code from 0x80048B34 to OrthonormalizeBoneFrame.

extern JetSki JetSkis[];

typedef struct RiderBodyParams {
    f32 unk0; // 0x0
    f32 unk4; // 0x4
    f32 unk8; // 0x8
    f32 unkC; // 0xC
    f32 unk10; // 0x10
} RiderBodyParams;

const RiderBodyParams lbl_8016DE48[8] = {
    { 25.0f, 3.07f, 8.0f, 0.14f, 9.9f },
    { 25.0f, 3.12f, 8.0f, 0.46f, 9.9f },
    { 25.0f, 2.8f, 6.0f, 0.37f, 10.2f },
    { 25.0f, 3.87f, 7.3f, 0.23f, 9.0f },
    { 25.0f, 3.14f, 6.3f, 0.3f, 9.9f },
    { 25.0f, 4.06f, 8.3f, 0.97f, 9.0f },
    { 25.0f, 2.35f, 6.0f, 0.06f, 10.6f },
    { 25.0f, 3.09f, 6.3f, 0.75f, 10.3f },
};
extern f32 lbl_802BCA60[];

RiderTables lbl_805A4640;
Vec lbl_805A4880[8][4];

// TODO: nonmatching, registers only: r6 and r7 swapped between `a` (the left upper arm's track) and the address of unk1C.
void ComputeRiderSegmentLengths(s32 playerId) {
    JetSki* jetSki;
    AnimData* anim;
    AnimFrame* a;
    AnimFrame* b;
    f32 x;
    f32 y;
    f32 z;
    f32 midX;
    f32 midY;
    f32 midZ;
    f32 scale;
    f32 twoScale;
    f32 hipWidth;
    f32 shoulderWidth;
    f32 len;
    f32 halfWidth;
    s32 skeleton;

    jetSki = &JetSkis[playerId];
    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    anim = RiderAnimSets[skeleton][0];
    lbl_805A4640.dims[skeleton].unk0 = lbl_8016DE48[playerId].unk0;
    lbl_805A4640.dims[skeleton].unk28 = lbl_8016DE48[playerId].unk4;
    lbl_805A4640.dims[skeleton].unk34 = lbl_8016DE48[playerId].unk8;
    lbl_805A4640.dims[skeleton].unk3C = lbl_8016DE48[playerId].unkC;
    lbl_805A4640.dims[skeleton].unk40 = lbl_8016DE48[playerId].unk10;

    a = anim->tracks[BONE_HEAD]->frames;
    b = anim->tracks[BONE_NECK]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    lbl_805A4640.dims[skeleton].unk4 = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[BONE_LEFT_UPPER_ARM]->frames;
    b = anim->tracks[BONE_RIGHT_UPPER_ARM]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    hipWidth = sqrtf(x * x + y * y + z * z);
    lbl_805A4640.dims[skeleton].unk1C = 0.5 * hipWidth;

    midX = (1.0f / 16) * (0.5f * (a->pos[0] + b->pos[0]));
    midY = (1.0f / 16) * (0.5f * (a->pos[1] + b->pos[1]));
    midZ = (1.0f / 16) * (0.5f * (a->pos[2] + b->pos[2]));
    a = anim->tracks[BONE_NECK]->frames;
    x = (1.0f / 16) * a->pos[0] - midX;
    y = (1.0f / 16) * a->pos[1] - midY;
    z = (1.0f / 16) * a->pos[2] - midZ;
    lbl_805A4640.dims[skeleton].unk8 = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[BONE_CHEST]->frames;
    x = (1.0f / 16) * a->pos[0] - midX;
    y = (1.0f / 16) * a->pos[1] - midY;
    z = (1.0f / 16) * a->pos[2] - midZ;
    lbl_805A4640.dims[skeleton].unkC = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[BONE_CHEST]->frames;
    b = anim->tracks[BONE_ABDOMEN]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    lbl_805A4640.dims[skeleton].unk10 = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[BONE_LEFT_THIGH]->frames;
    b = anim->tracks[BONE_RIGHT_THIGH]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    shoulderWidth = sqrtf(x * x + y * y + z * z);
    lbl_805A4640.dims[skeleton].unk18 = 0.5 * shoulderWidth;

    midX = (1.0f / 16) * (0.5f * (a->pos[0] + b->pos[0]));
    midY = (1.0f / 16) * (0.5f * (a->pos[1] + b->pos[1]));
    midZ = (1.0f / 16) * (0.5f * (a->pos[2] + b->pos[2]));
    a = anim->tracks[BONE_PELVIS]->frames;
    x = (1.0f / 16) * a->pos[0] - midX;
    y = (1.0f / 16) * a->pos[1] - midY;
    z = (1.0f / 16) * a->pos[2] - midZ;
    lbl_805A4640.dims[skeleton].unk14 = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[BONE_LEFT_UPPER_ARM]->frames;
    b = anim->tracks[BONE_LEFT_FOREARM]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    lbl_805A4640.dims[skeleton].unk20 = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[BONE_LEFT_FOREARM]->frames;
    b = anim->tracks[BONE_LEFT_HAND]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    lbl_805A4640.dims[skeleton].unk24 = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[BONE_LEFT_THIGH]->frames;
    b = anim->tracks[BONE_LEFT_SHIN]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    lbl_805A4640.dims[skeleton].unk2C = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[BONE_LEFT_SHIN]->frames;
    b = anim->tracks[BONE_LEFT_FOOT]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    lbl_805A4640.dims[skeleton].unk30 = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[BONE_HANDLEBAR]->frames;
    b = anim->tracks[BONE_STEERING_COLUMN]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    lbl_805A4640.dims[skeleton].unk38 = sqrtf(x * x + y * y + z * z);

    lbl_805A4640.dims[skeleton].unk44 = sqrtf(lbl_805A4640.dims[skeleton].unk1C * lbl_805A4640.dims[skeleton].unk1C + lbl_805A4640.dims[skeleton].unkC * lbl_805A4640.dims[skeleton].unkC);

    scale = 0.5f / (1.0f + 19.0f * lbl_802BCA60[jetSki->character]);
    jetSki->riderLinks[0].restLength = scale * lbl_805A4640.dims[skeleton].unk0;
    jetSki->riderLinks[1].restLength = scale * lbl_805A4640.dims[skeleton].unk4;
    jetSki->riderLinks[2].restLength = jetSki->riderLinks[3].restLength = scale * sqrtf(lbl_805A4640.dims[skeleton].unk8 * lbl_805A4640.dims[skeleton].unk8 + lbl_805A4640.dims[skeleton].unk1C * lbl_805A4640.dims[skeleton].unk1C);
    len = lbl_805A4640.dims[skeleton].unkC;
    jetSki->riderLinks[4].restLength = scale * (lbl_805A4640.dims[skeleton].unk8 + len);
    twoScale = 2.0f * scale;
    halfWidth = lbl_805A4640.dims[skeleton].unk1C;
    jetSki->riderLinks[5].restLength = twoScale * halfWidth;
    jetSki->riderLinks[6].restLength = jetSki->riderLinks[10].restLength = scale * sqrtf(halfWidth * halfWidth + len * len);
    jetSki->riderLinks[7].restLength = jetSki->riderLinks[11].restLength = scale * lbl_805A4640.dims[skeleton].unk20;
    jetSki->riderLinks[8].restLength = jetSki->riderLinks[12].restLength = scale * lbl_805A4640.dims[skeleton].unk24;
    jetSki->riderLinks[9].restLength = jetSki->riderLinks[13].restLength = scale * lbl_805A4640.dims[skeleton].unk28;
    jetSki->riderLinks[14].restLength = scale * lbl_805A4640.dims[skeleton].unk10;
    len = lbl_805A4640.dims[skeleton].unk14;
    halfWidth = lbl_805A4640.dims[skeleton].unk18;
    jetSki->riderLinks[15].restLength = jetSki->riderLinks[16].restLength = scale * sqrtf(len * len + halfWidth * halfWidth);
    jetSki->riderLinks[17].restLength = twoScale * halfWidth;
    jetSki->riderLinks[18].restLength = jetSki->riderLinks[21].restLength = scale * lbl_805A4640.dims[skeleton].unk2C;
    jetSki->riderLinks[19].restLength = jetSki->riderLinks[22].restLength = scale * lbl_805A4640.dims[skeleton].unk30;
    jetSki->riderLinks[20].restLength = jetSki->riderLinks[23].restLength = scale * lbl_805A4640.dims[skeleton].unk34;
}

// TODO: nonmatching, the first block's z gets y, unk34 and 1 / 127 in f3 to f5 in another order, which also moves
// the scheduling of the second and last blocks. Reading anim->tracks[BONE_LEFT_FOOT]->frames->dir[1] again instead of bone->dir[1]
// fixes the colours (12 wrong lines left) but reloads the pointer, which the original doesn't; the order of the f32
// declarations changes nothing.
void ComputeRiderRestOffsetsMaybe(s32 playerId) {
    JetSki* jetSki;
    AnimTrack* rootTrack;
    AnimData* anim;
    AnimFrame* bone;
    AnimFrame* root;
    s32 skeleton;
    f32 x;
    f32 y;
    f32 z;

    jetSki = &JetSkis[playerId];
    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    anim = RiderAnimSets[skeleton][0];
    bone = anim->tracks[BONE_LEFT_FOOT]->frames;
    rootTrack = anim->tracks[BONE_JETSKI];
    root = rootTrack->frames;
    x = (1.0f / 16) * (bone->pos[0] - root->pos[0]);
    y = (1.0f / 16) * (bone->pos[1] - root->pos[1]);
    z = (1.0f / 16) * (bone->pos[2] - root->pos[2]);
    lbl_805A4880[jetSki->character][0].x = z;
    lbl_805A4880[jetSki->character][0].y = x;
    lbl_805A4880[jetSki->character][0].z = y + (1.0f / 127) * (bone->dir[1] * lbl_805A4640.dims[skeleton].unk34);
    bone = anim->tracks[BONE_RIGHT_FOOT]->frames;
    root = rootTrack->frames;
    x = (1.0f / 16) * (bone->pos[0] - root->pos[0]);
    y = (1.0f / 16) * (bone->pos[1] - root->pos[1]);
    z = (1.0f / 16) * (bone->pos[2] - root->pos[2]);
    lbl_805A4880[jetSki->character][1].x = z;
    lbl_805A4880[jetSki->character][1].y = x;
    lbl_805A4880[jetSki->character][1].z = y + (1.0f / 127) * (bone->dir[1] * lbl_805A4640.dims[skeleton].unk34);
    bone = anim->tracks[BONE_PELVIS]->frames;
    root = rootTrack->frames;
    x = (1.0f / 16) * (bone->pos[0] - root->pos[0]);
    y = (1.0f / 16) * (bone->pos[1] - root->pos[1]);
    z = (1.0f / 16) * (bone->pos[2] - root->pos[2]);
    lbl_805A4880[jetSki->character][2].x = z;
    lbl_805A4880[jetSki->character][2].y = x;
    lbl_805A4880[jetSki->character][2].z = y;
    bone = anim->tracks[BONE_STEERING_COLUMN]->frames;
    root = rootTrack->frames;
    x = (1.0f / 16) * (bone->pos[0] - root->pos[0]);
    y = (1.0f / 16) * (bone->pos[1] - root->pos[1]);
    z = (1.0f / 16) * (bone->pos[2] - root->pos[2]);
    lbl_805A4880[jetSki->character][3].x = z;
    lbl_805A4880[jetSki->character][3].y = x;
    lbl_805A4880[jetSki->character][3].z = y;
}
