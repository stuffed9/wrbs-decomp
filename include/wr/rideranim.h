#ifndef WR_RIDERANIM_H
#define WR_RIDERANIM_H

#include <dolphin.h>
#include <wr/animal.h>
#include <wr/jetski.h>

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
    f32 unk0; // 0x0
    f32 unk4; // 0x4
    f32 unk8; // 0x8
    f32 unkC; // 0xC
    f32 unk10; // 0x10
    f32 unk14; // 0x14
    f32 unk18; // 0x18
    f32 unk1C; // 0x1C
    f32 unk20; // 0x20
    f32 unk24; // 0x24
    f32 unk28; // 0x28
    f32 unk2C; // 0x2C
    f32 unk30; // 0x30
    f32 unk34; // 0x34
    f32 unk38; // 0x38
    f32 unk3C; // 0x3C
    f32 unk40; // 0x40
    f32 unk44; // 0x44
} RiderDims;

typedef struct RiderTables {
    RiderDims dims[8]; // 0x0
} RiderTables;

extern AnimData* RiderAnimSets[][26];

// The animations 1 to 25 have tracks of their own; the others use the tracks of ANIM_JANKY
#define IS_TRACKED_RIDER_ANIM(anim) ((anim) > ANIM_JANKY && (anim) < 26)
#define RIDER_ANIM_LAST_FRAME(skeleton, anim) (RiderAnimSets[skeleton][IS_TRACKED_RIDER_ANIM(anim) ? (anim) : ANIM_JANKY]->tracks[0]->numFrames - 1)
// The same as an inline: some functions call it, others have the expression written out (the two compile differently)
// fabricated name
static inline s32 RiderAnimLastFrame(s32 skeleton, RiderAnim anim) {
    return RIDER_ANIM_LAST_FRAME(skeleton, anim);
}
// The same for an animation id already read from jetSki->anim: the index reads the field again. In the rider
// state functions and CheckJetSkiCrash only this matches, where RIDER_ANIM_LAST_FRAME copies id into a new
// register (mr).
// fabricated name
#define JETSKI_ANIM_LAST_FRAME(jetSki, skeleton, id)                                                                    \
    (RiderAnimSets[skeleton][IS_TRACKED_RIDER_ANIM(id) ? (jetSki)->anim : ANIM_JANKY]->tracks[0]->numFrames - 1)
// The animations 26 to 29 have no data: BuildUnusedAnimPoseStub builds them
#define IS_UNUSED_ANIM(anim) ((anim) >= ANIM_UNUSED_26 && (anim) <= ANIM_UNUSED_29)
extern RiderTables lbl_805A4640;
// Rest offsets of the rider for [character]. A separate object: wrjetski addresses it by its own symbol (its own TU,
// wrAnimUnk_80048B34, reaches it from the pool base lbl_805A4640)
extern Vec lbl_805A4880[8][4];

#endif
