#include <dolphin.h>
#include <libc/math.h>
#include <wr/jetski.h>
#include <wr/rideranim.h>
#include <wr/wrAnimUnk_80048B34.h>

// Computes the rider's bone lengths and rest offsets from the first animation of its set.
// TODO: the name of this file is unknown; it holds the code from 0x80048B34 to OrthonormalizeBoneFrame.

extern JetSki JetSkis[];

typedef struct RiderBodyParams {
    f32 headFrontLength; // 0x0
    f32 handLength; // 0x4
    f32 footLength; // 0x8
    f32 gripOffset; // 0xC
    f32 gripHalfWidth; // 0x10
} RiderBodyParams;

// read by player slot, but the rows look per character (see ../docs/maybe bugs.md)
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

RiderTables RiderSkeletonDims;
Vec lbl_805A4880[8][4];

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
    f32 shoulderWidth;
    f32 hipWidth;
    f32 len;
    f32 halfWidth;
    s32 skeleton;

    jetSki = &JetSkis[playerId];
    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    anim = RiderAnimSets[skeleton][0];
    RiderSkeletonDims.dims[skeleton].headFrontLength = lbl_8016DE48[playerId].headFrontLength;
    RiderSkeletonDims.dims[skeleton].handLength = lbl_8016DE48[playerId].handLength;
    RiderSkeletonDims.dims[skeleton].footLength = lbl_8016DE48[playerId].footLength;
    RiderSkeletonDims.dims[skeleton].gripOffset = lbl_8016DE48[playerId].gripOffset;
    RiderSkeletonDims.dims[skeleton].gripHalfWidth = lbl_8016DE48[playerId].gripHalfWidth;

    a = anim->tracks[BONE_HEAD]->frames;
    b = anim->tracks[BONE_NECK]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    RiderSkeletonDims.dims[skeleton].neckLength = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[BONE_LEFT_UPPER_ARM]->frames;
    b = anim->tracks[BONE_RIGHT_UPPER_ARM]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    shoulderWidth = sqrtf(x * x + y * y + z * z);
    RiderSkeletonDims.dims[skeleton].shoulderHalfWidth = 0.5 * shoulderWidth;

    midX = (1.0f / 16) * (0.5f * (a->pos[0] + b->pos[0]));
    midY = (1.0f / 16) * (0.5f * (a->pos[1] + b->pos[1]));
    midZ = (1.0f / 16) * (0.5f * (a->pos[2] + b->pos[2]));
    a = anim->tracks[BONE_NECK]->frames;
    x = (1.0f / 16) * a->pos[0] - midX;
    y = (1.0f / 16) * a->pos[1] - midY;
    z = (1.0f / 16) * a->pos[2] - midZ;
    RiderSkeletonDims.dims[skeleton].shoulderLineToNeck = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[BONE_CHEST]->frames;
    x = (1.0f / 16) * a->pos[0] - midX;
    y = (1.0f / 16) * a->pos[1] - midY;
    z = (1.0f / 16) * a->pos[2] - midZ;
    RiderSkeletonDims.dims[skeleton].chestToShoulderLine = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[BONE_CHEST]->frames;
    b = anim->tracks[BONE_ABDOMEN]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    RiderSkeletonDims.dims[skeleton].abdomenLength = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[BONE_LEFT_THIGH]->frames;
    b = anim->tracks[BONE_RIGHT_THIGH]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    hipWidth = sqrtf(x * x + y * y + z * z);
    RiderSkeletonDims.dims[skeleton].hipHalfWidth = 0.5 * hipWidth;

    midX = (1.0f / 16) * (0.5f * (a->pos[0] + b->pos[0]));
    midY = (1.0f / 16) * (0.5f * (a->pos[1] + b->pos[1]));
    midZ = (1.0f / 16) * (0.5f * (a->pos[2] + b->pos[2]));
    a = anim->tracks[BONE_PELVIS]->frames;
    x = (1.0f / 16) * a->pos[0] - midX;
    y = (1.0f / 16) * a->pos[1] - midY;
    z = (1.0f / 16) * a->pos[2] - midZ;
    RiderSkeletonDims.dims[skeleton].pelvisToHipLine = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[BONE_LEFT_UPPER_ARM]->frames;
    b = anim->tracks[BONE_LEFT_FOREARM]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    RiderSkeletonDims.dims[skeleton].upperArmLength = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[BONE_LEFT_FOREARM]->frames;
    b = anim->tracks[BONE_LEFT_HAND]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    RiderSkeletonDims.dims[skeleton].forearmLength = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[BONE_LEFT_THIGH]->frames;
    b = anim->tracks[BONE_LEFT_SHIN]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    RiderSkeletonDims.dims[skeleton].thighLength = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[BONE_LEFT_SHIN]->frames;
    b = anim->tracks[BONE_LEFT_FOOT]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    RiderSkeletonDims.dims[skeleton].shinLength = sqrtf(x * x + y * y + z * z);

    a = anim->tracks[BONE_HANDLEBAR]->frames;
    b = anim->tracks[BONE_STEERING_COLUMN]->frames;
    x = (1.0f / 16) * (a->pos[0] - b->pos[0]);
    y = (1.0f / 16) * (a->pos[1] - b->pos[1]);
    z = (1.0f / 16) * (a->pos[2] - b->pos[2]);
    RiderSkeletonDims.dims[skeleton].steeringColumnLength = sqrtf(x * x + y * y + z * z);

    halfWidth = RiderSkeletonDims.dims[skeleton].shoulderHalfWidth;
    len = RiderSkeletonDims.dims[skeleton].chestToShoulderLine;
    RiderSkeletonDims.dims[skeleton].chestToShoulder = sqrtf(halfWidth * halfWidth + len * len);

    scale = 0.5f / (1.0f + 19.0f * lbl_802BCA60[jetSki->character]);
    jetSki->riderLinks[0].restLength = scale * RiderSkeletonDims.dims[skeleton].headFrontLength;
    jetSki->riderLinks[1].restLength = scale * RiderSkeletonDims.dims[skeleton].neckLength;
    jetSki->riderLinks[2].restLength = jetSki->riderLinks[3].restLength = scale * sqrtf(RiderSkeletonDims.dims[skeleton].shoulderLineToNeck * RiderSkeletonDims.dims[skeleton].shoulderLineToNeck + RiderSkeletonDims.dims[skeleton].shoulderHalfWidth * RiderSkeletonDims.dims[skeleton].shoulderHalfWidth);
    len = RiderSkeletonDims.dims[skeleton].chestToShoulderLine;
    jetSki->riderLinks[4].restLength = scale * (RiderSkeletonDims.dims[skeleton].shoulderLineToNeck + RiderSkeletonDims.dims[skeleton].chestToShoulderLine);
    twoScale = 2.0f * scale;
    halfWidth = RiderSkeletonDims.dims[skeleton].shoulderHalfWidth;
    jetSki->riderLinks[5].restLength = twoScale * halfWidth;
    jetSki->riderLinks[6].restLength = jetSki->riderLinks[10].restLength = scale * sqrtf(halfWidth * halfWidth + len * len);
    jetSki->riderLinks[7].restLength = jetSki->riderLinks[11].restLength = scale * RiderSkeletonDims.dims[skeleton].upperArmLength;
    jetSki->riderLinks[8].restLength = jetSki->riderLinks[12].restLength = scale * RiderSkeletonDims.dims[skeleton].forearmLength;
    jetSki->riderLinks[9].restLength = jetSki->riderLinks[13].restLength = scale * RiderSkeletonDims.dims[skeleton].handLength;
    jetSki->riderLinks[14].restLength = scale * RiderSkeletonDims.dims[skeleton].abdomenLength;
    len = RiderSkeletonDims.dims[skeleton].pelvisToHipLine;
    halfWidth = RiderSkeletonDims.dims[skeleton].hipHalfWidth;
    jetSki->riderLinks[15].restLength = jetSki->riderLinks[16].restLength = scale * sqrtf(len * len + halfWidth * halfWidth);
    jetSki->riderLinks[17].restLength = twoScale * halfWidth;
    jetSki->riderLinks[18].restLength = jetSki->riderLinks[21].restLength = scale * RiderSkeletonDims.dims[skeleton].thighLength;
    jetSki->riderLinks[19].restLength = jetSki->riderLinks[22].restLength = scale * RiderSkeletonDims.dims[skeleton].shinLength;
    jetSki->riderLinks[20].restLength = jetSki->riderLinks[23].restLength = scale * RiderSkeletonDims.dims[skeleton].footLength;
}

// TODO: nonmatching (87 masked wrong lines, 47 with registers masked). The cause is the scheduling before colouring:
// ours computes the second block's x and y together and then z, where the original does x, z, y (and z, x, y in the
// last block); then the first block's y, footLength and 1 / 127 get f3 to f5 in another order. Two changes that
// lengthen a dependence chain give the original's schedule: re-reading anim->tracks[BONE_LEFT_FOOT]->frames->dir[1] instead of bone->dir[1] (12 wrong
// lines, the extra loads) or an s16 `skeleton` (18, an extra extsh at the top). Tried without effect: the order of
// every declaration, the order of x/y/z in each block, a footLength local, `y +=`, the foot term's operand orders.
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
    lbl_805A4880[jetSki->character][0].z = y + (1.0f / 127) * (bone->dir[1] * RiderSkeletonDims.dims[skeleton].footLength);
    bone = anim->tracks[BONE_RIGHT_FOOT]->frames;
    root = rootTrack->frames;
    x = (1.0f / 16) * (bone->pos[0] - root->pos[0]);
    y = (1.0f / 16) * (bone->pos[1] - root->pos[1]);
    z = (1.0f / 16) * (bone->pos[2] - root->pos[2]);
    lbl_805A4880[jetSki->character][1].x = z;
    lbl_805A4880[jetSki->character][1].y = x;
    lbl_805A4880[jetSki->character][1].z = y + (1.0f / 127) * (bone->dir[1] * RiderSkeletonDims.dims[skeleton].footLength);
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
