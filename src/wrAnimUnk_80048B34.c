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

extern const RiderBodyParams lbl_8016DE48[];
extern f32 lbl_802BCA60[];

// TODO: nonmatching, the frame is 0x10 too small and one more saved register is used; lbl_8016DE48 is indexed by player, not character.
void ComputeRiderSegmentLengths(s32 playerId) {
    JetSki* jetSki;
    AnimData* anim;
    AnimFrame* a;
    AnimFrame* b;
    AnimFrame* c;
    f32 x;
    f32 y;
    f32 z;
    f32 midX;
    f32 midY;
    f32 midZ;
    f32 scale;
    f32 twoScale;
    s32 skeleton;

    jetSki = &JetSkis[playerId];
    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    anim = RiderAnimSets[skeleton][0];
    lbl_805A4640.dims[skeleton].unk0 = lbl_8016DE48[playerId].unk0;
    lbl_805A4640.dims[skeleton].unk28 = lbl_8016DE48[playerId].unk4;
    lbl_805A4640.dims[skeleton].unk34 = lbl_8016DE48[playerId].unk8;
    lbl_805A4640.dims[skeleton].unk3C = lbl_8016DE48[playerId].unkC;
    lbl_805A4640.dims[skeleton].unk40 = lbl_8016DE48[playerId].unk10;

    a = anim->tracks[10]->frames;
    b = anim->tracks[9]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    lbl_805A4640.dims[skeleton].unk4 = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[13]->frames;
    b = anim->tracks[16]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    lbl_805A4640.dims[skeleton].unk1C = 0.5 * sqrtf(x * x + y * y + z * z);

    midX = (1.0f / 16) * (0.5f * (a->pos[0] + b->pos[0]));
    midY = (1.0f / 16) * (0.5f * (a->pos[1] + b->pos[1]));
    midZ = (1.0f / 16) * (0.5f * (a->pos[2] + b->pos[2]));
    c = anim->tracks[9]->frames;
    x = (1.0f / 16) * c->pos[0] - midX;
    y = (1.0f / 16) * c->pos[1] - midY;
    z = (1.0f / 16) * c->pos[2] - midZ;
    lbl_805A4640.dims[skeleton].unk8 = sqrtf(x * x + y * y + z * z);

    c = anim->tracks[8]->frames;
    x = (1.0f / 16) * c->pos[0] - midX;
    y = (1.0f / 16) * c->pos[1] - midY;
    z = (1.0f / 16) * c->pos[2] - midZ;
    lbl_805A4640.dims[skeleton].unkC = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[8]->frames;
    b = anim->tracks[7]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    lbl_805A4640.dims[skeleton].unk10 = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[2]->frames;
    b = anim->tracks[5]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    lbl_805A4640.dims[skeleton].unk18 = 0.5 * sqrtf(x * x + y * y + z * z);

    midX = (1.0f / 16) * (0.5f * (a->pos[0] + b->pos[0]));
    midY = (1.0f / 16) * (0.5f * (a->pos[1] + b->pos[1]));
    midZ = (1.0f / 16) * (0.5f * (a->pos[2] + b->pos[2]));
    c = anim->tracks[6]->frames;
    x = (1.0f / 16) * c->pos[0] - midX;
    y = (1.0f / 16) * c->pos[1] - midY;
    z = (1.0f / 16) * c->pos[2] - midZ;
    lbl_805A4640.dims[skeleton].unk14 = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[13]->frames;
    b = anim->tracks[12]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    lbl_805A4640.dims[skeleton].unk20 = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[12]->frames;
    b = anim->tracks[11]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    lbl_805A4640.dims[skeleton].unk24 = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[2]->frames;
    b = anim->tracks[1]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    lbl_805A4640.dims[skeleton].unk2C = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[1]->frames;
    b = anim->tracks[0]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    lbl_805A4640.dims[skeleton].unk30 = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[17]->frames;
    b = anim->tracks[18]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    lbl_805A4640.dims[skeleton].unk38 = sqrtf(x * x + y * y + z * z);

    lbl_805A4640.dims[skeleton].unk44 = sqrtf(lbl_805A4640.dims[skeleton].unk1C * lbl_805A4640.dims[skeleton].unk1C + lbl_805A4640.dims[skeleton].unkC * lbl_805A4640.dims[skeleton].unkC);

    scale = 0.5f / (1.0f + 19.0f * lbl_802BCA60[jetSki->character]);
    jetSki->riderLinks[0].restLength = scale * lbl_805A4640.dims[skeleton].unk0;
    jetSki->riderLinks[1].restLength = scale * lbl_805A4640.dims[skeleton].unk4;
    jetSki->riderLinks[2].restLength = jetSki->riderLinks[3].restLength = scale * sqrtf(lbl_805A4640.dims[skeleton].unk8 * lbl_805A4640.dims[skeleton].unk8 + lbl_805A4640.dims[skeleton].unk1C * lbl_805A4640.dims[skeleton].unk1C);
    jetSki->riderLinks[4].restLength = scale * (lbl_805A4640.dims[skeleton].unk8 + lbl_805A4640.dims[skeleton].unkC);
    twoScale = 2.0f * scale;
    jetSki->riderLinks[5].restLength = twoScale * lbl_805A4640.dims[skeleton].unk1C;
    jetSki->riderLinks[6].restLength = jetSki->riderLinks[10].restLength = scale * sqrtf(lbl_805A4640.dims[skeleton].unk1C * lbl_805A4640.dims[skeleton].unk1C + lbl_805A4640.dims[skeleton].unkC * lbl_805A4640.dims[skeleton].unkC);
    jetSki->riderLinks[7].restLength = jetSki->riderLinks[11].restLength = scale * lbl_805A4640.dims[skeleton].unk20;
    jetSki->riderLinks[8].restLength = jetSki->riderLinks[12].restLength = scale * lbl_805A4640.dims[skeleton].unk24;
    jetSki->riderLinks[9].restLength = jetSki->riderLinks[13].restLength = scale * lbl_805A4640.dims[skeleton].unk28;
    jetSki->riderLinks[14].restLength = scale * lbl_805A4640.dims[skeleton].unk10;
    jetSki->riderLinks[15].restLength = jetSki->riderLinks[16].restLength = scale * sqrtf(lbl_805A4640.dims[skeleton].unk14 * lbl_805A4640.dims[skeleton].unk14 + lbl_805A4640.dims[skeleton].unk18 * lbl_805A4640.dims[skeleton].unk18);
    jetSki->riderLinks[17].restLength = twoScale * lbl_805A4640.dims[skeleton].unk18;
    jetSki->riderLinks[18].restLength = jetSki->riderLinks[21].restLength = scale * lbl_805A4640.dims[skeleton].unk2C;
    jetSki->riderLinks[19].restLength = jetSki->riderLinks[22].restLength = scale * lbl_805A4640.dims[skeleton].unk30;
    jetSki->riderLinks[20].restLength = jetSki->riderLinks[23].restLength = scale * lbl_805A4640.dims[skeleton].unk34;
}

// TODO: nonmatching, the frame is 0x18 too small and the loads are in another order.
void ComputeRiderRestOffsetsMaybe(s32 playerId) {
    JetSki* jetSki;
    AnimTrack** tracks;
    AnimFrame* hips;
    AnimFrame* bone;
    Vec* offsets;
    s32 skeleton;

    jetSki = &JetSkis[playerId];
    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    tracks = RiderAnimSets[skeleton][0]->tracks;
    offsets = lbl_805A4640.restOffsets[jetSki->character];
    bone = tracks[0]->frames;
    hips = tracks[19]->frames;
    offsets[0].x = (1.0f / 16) * (bone->pos[2] - hips->pos[2]);
    offsets[0].y = (1.0f / 16) * (bone->pos[0] - hips->pos[0]);
    offsets[0].z = (1.0f / 16) * (bone->pos[1] - hips->pos[1]) + (1.0f / 127) * lbl_805A4640.dims[skeleton].unk34;
    bone = tracks[3]->frames;
    hips = tracks[19]->frames;
    offsets[1].x = (1.0f / 16) * (bone->pos[2] - hips->pos[2]);
    offsets[1].y = (1.0f / 16) * (bone->pos[0] - hips->pos[0]);
    offsets[1].z = (1.0f / 16) * (bone->pos[1] - hips->pos[1]) + (1.0f / 127) * lbl_805A4640.dims[skeleton].unk34;
    bone = tracks[6]->frames;
    hips = tracks[19]->frames;
    offsets[2].x = (1.0f / 16) * (bone->pos[2] - hips->pos[2]);
    offsets[2].y = (1.0f / 16) * (bone->pos[0] - hips->pos[0]);
    offsets[2].z = (1.0f / 16) * (bone->pos[1] - hips->pos[1]);
    bone = tracks[18]->frames;
    hips = tracks[19]->frames;
    offsets[3].x = (1.0f / 16) * (bone->pos[2] - hips->pos[2]);
    offsets[3].y = (1.0f / 16) * (bone->pos[0] - hips->pos[0]);
    offsets[3].z = (1.0f / 16) * (bone->pos[1] - hips->pos[1]);
}
