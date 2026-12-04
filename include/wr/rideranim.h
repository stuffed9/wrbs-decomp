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

// The lengths of a rider's skeleton, measured from frame 0 of its first animation by
// ComputeRiderSegmentLengths, except for the ones it copies from a table.
typedef struct RiderDims {
    f32 headFrontLength; // 0x0, BONE_HEAD to JOINT_HEAD_FRONT
    f32 neckLength; // 0x4
    f32 shoulderLineToNeck; // 0x8, the middle of the shoulders to the neck, along BONE_CHEST
    f32 chestToShoulderLine; // 0xC, the start of BONE_CHEST to the middle of the shoulders
    f32 abdomenLength; // 0x10
    f32 pelvisToHipLine; // 0x14, the pelvis to the middle of the hips, along BONE_PELVIS
    f32 hipHalfWidth; // 0x18
    f32 shoulderHalfWidth; // 0x1C
    f32 upperArmLength; // 0x20
    f32 forearmLength; // 0x24
    f32 handLength; // 0x28
    f32 thighLength; // 0x2C
    f32 shinLength; // 0x30
    f32 footLength; // 0x34
    f32 steeringColumnLength; // 0x38, the steering column to the handlebar
    f32 gripOffset; // 0x3C, the grips from the handlebar, along the steering column
    f32 gripHalfWidth; // 0x40, the grips from the middle of the handlebar
    f32 chestToShoulder; // 0x44, the start of BONE_CHEST to each shoulder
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
extern RiderTables RiderSkeletonDims;
// Rest offsets from the jetski root of the left foot, right foot, pelvis and steering column, for [character],
// with x forward, y sideways and z up. A separate object: wrjetski addresses it by its own symbol (its own TU,
// wrRiderSkeleton, reaches it from the pool base RiderSkeletonDims)
extern Vec RiderRestOffsets[8][4];

#endif
