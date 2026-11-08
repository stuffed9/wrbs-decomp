#include <dolphin.h>
#include <wr/jetski.h>
#include <wr/rideranim.h>

// Computes the rider's bone lengths and rest offsets from the first animation of its set.
// TODO: ComputeRiderSegmentLengths is not written yet.
// TODO: the name of this file is unknown; it holds the code from 0x80048B34 to OrthonormalizeBoneFrame.

extern JetSki JetSkis[];

// TODO: nonmatching, the frame is 0x18 too small and the loads are in another order.
void ComputeRiderRestOffsetsMaybe(s32 playerId) {
    JetSki* jetSki;
    AnimTrack** tracks;
    AnimFrame* hips;
    AnimFrame* bone;
    Vec* offsets;
    RiderDims* dims;
    s32 skeleton;

    jetSki = &JetSkis[playerId];
    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    tracks = RiderAnimSets[skeleton][0]->tracks;
    offsets = lbl_805A4640.restOffsets[jetSki->character];
    dims = &lbl_805A4640.dims[skeleton];
    bone = tracks[0]->frames;
    hips = tracks[19]->frames;
    offsets[0].x = (1.0f / 16) * (bone->pos[2] - hips->pos[2]);
    offsets[0].y = (1.0f / 16) * (bone->pos[0] - hips->pos[0]);
    offsets[0].z = (1.0f / 16) * (bone->pos[1] - hips->pos[1]) + (1.0f / 127) * dims->unk34;
    bone = tracks[3]->frames;
    hips = tracks[19]->frames;
    offsets[1].x = (1.0f / 16) * (bone->pos[2] - hips->pos[2]);
    offsets[1].y = (1.0f / 16) * (bone->pos[0] - hips->pos[0]);
    offsets[1].z = (1.0f / 16) * (bone->pos[1] - hips->pos[1]) + (1.0f / 127) * dims->unk34;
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
