#ifndef WR_RIDERANIM_H
#define WR_RIDERANIM_H

#include <dolphin.h>
#include <wr/animal.h>

typedef struct AnimFrame {
    s8 dir[3]; // 0x0, x1/127
    s8 up[3]; // 0x3, x1/127
    s16 pos[3]; // 0x6, x1/16
} AnimFrame;

typedef struct AnimTrack {
    u16 numFrames; // 0x0
    u16 pad; // 0x2
    AnimFrame* frames; // 0x4
} AnimTrack;

struct AnimData {
    u16 numTracks; // 0x0
    u16 pad; // 0x2
    AnimTrack** tracks; // 0x4
};

typedef struct RiderDims {
    u8 unk0[0x10]; // 0x0
    f32 unk10; // 0x10
    f32 unk14; // 0x14
    u8 unk18[0x14]; // 0x18
    f32 unk2C; // 0x2C
    f32 unk30; // 0x30
    f32 unk34; // 0x34
    u8 unk38[0x10]; // 0x38
} RiderDims;

typedef struct RiderTables {
    RiderDims dims[8]; // 0x0
    Vec restOffsets[8][4]; // 0x240
} RiderTables;

extern AnimData* RiderAnimSets[][26];
extern RiderTables lbl_805A4640;

#endif
