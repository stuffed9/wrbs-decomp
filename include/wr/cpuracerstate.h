#ifndef WR_CPURACERSTATE_H
#define WR_CPURACERSTATE_H

// Field names come from Ghidra; a Maybe in a name means that it is not certain.

#include <dolphin.h>

typedef struct CpuRacerState {
    s32 progressNodeIdx; // 0x0
    s32 targetNodeIdx; // 0x4
    s32 targetNextNodeIdx; // 0x8
    s32 targetPrevNodeIdx; // 0xC
    s32 targetNodeKind; // 0x10
    s32 nextTargetNodeKind; // 0x14
    s32 prevTargetNodeKind; // 0x18
    s32 stuckFrameCount; // 0x1C
    s32 strandedFrameCount; // 0x20
    f32 distToProgressGateLine; // 0x24
    f32 distToTargetNodeLine; // 0x28
    f32 field11_0x2c; // 0x2C
    f32 field12_0x30; // 0x30
    f32 field13_0x34; // 0x34
    f32 field14_0x38; // 0x38
    f32 waveHeightHere; // 0x3C
    f32 waveHeightAhead; // 0x40
    f32 field17_0x44; // 0x44
    f32 field18_0x48; // 0x48
    s8 smthSeenType0x11Maybe; // 0x4C
    s8 plannedDiveState; // 0x4D: the diveState to start at the next ramp, set at trick nodes (kinds 18-20)
    s8 cpuProfileIdx; // 0x4E
    s8 field22_0x4f; // 0x4F
    s8 unk50; // 0x50
    s8 nearRampOBB; // 0x51
    s8 racerIdx; // 0x52: index into JetSkis and RaceContexts
    s8 character; // 0x53
    char nearTargetNode; // 0x54
    char recoveryPhase; // 0x55
    s8 bumpSlowdownTimer; // 0x56
    s8 closeBehindP1; // 0x57
    s8 farBehindP1; // 0x58
    s8 prevFarBehindP1; // 0x59
    s8 closeBehindP1_b; // 0x5A
    s8 farBehindP1_b; // 0x5B
    s8 prevFarBehindP1_b; // 0x5C
    s8 field36_0x5d; // 0x5D
    s8 field37_0x5e; // 0x5E
    s8 field38_0x5f; // 0x5F
} CpuRacerState;

// Fails to compile (negative array size) when the size is wrong
typedef char CpuRacerStateSizeCheck[sizeof(CpuRacerState) == 0x60 ? 1 : -1];

#endif // WR_CPURACERSTATE_H
