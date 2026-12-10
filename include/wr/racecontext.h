#ifndef WR_RACECONTEXT_H
#define WR_RACECONTEXT_H

// Field names come from Ghidra; a Maybe in a name means that it is not certain.

#include <dolphin.h>

typedef struct Buoy Buoy;

typedef struct LapCheckpointTimes {
    s32 timesMs[8]; // 0x0
} LapCheckpointTimes;

typedef struct RaceContext {
    s16 currentLap; // 0x0
    s16 rank; // 0x2
    s16 lapProgress; // 0x4
    s16 currentLapForBuoys; // 0x6
    s16 nextLapProgress; // 0x8
    s16 cpuLaneNodeIdx; // 0xA
    s8 buoyCrossSide; // 0xC
    s8 buoyCrossArmed; // 0xD
    s8 buoyPassResult; // 0xE
    u8 lapProgressBools[256]; // 0xF
    u8 unk_0x10f; // 0x10F
    s16 turboBarTo7; // 0x110
    s16 turboPassiveSpeedBoost; // 0x112
    s16 smthBuoyMissed; // 0x114
    s16 rankDelta; // 0x116
    f32 time; // 0x118
    s16 missesCurrentLap; // 0x11C
    s16 totalMisses; // 0x11E
    s16 retiredByMisses; // 0x120
    s16 lapMisses[9]; // 0x122
    s16 nextStuntModeCheckpoint; // 0x134
    u8 unk136[2]; // 0x136
    s32 currentLapTimeMs; // 0x138
    s32 raceNumFrames; // 0x13C
    s32 bestLapTimeMs; // 0x140
    s32 bestLapNumber; // 0x144
    s32 lapTimes[9]; // 0x148
    s32 lapEndFrameNums[9]; // 0x16C
    s32 curTotalTimeMs; // 0x190
    LapCheckpointTimes lapCheckpointTimes[9]; // 0x194
    s32 stuntModeRemainingTimeMs; // 0x2B4
    s32 numFramesWrongWay; // 0x2B8
    s32 arrowOpacity; // 0x2BC
    s32 arrowNumFrames; // 0x2C0
    Mtx someMatrix; // 0x2C4
    u8 arrowColorR; // 0x2F4
    u8 arrowColorG; // 0x2F5
    u8 arrowColorB; // 0x2F6
    u8 unk2F7; // 0x2F7
    s32 courseOutCountdownFrames; // 0x2F8
    s8 isOutOfCourse; // 0x2FC
    s8 retireStatus; // 0x2FD
    u8 unk2FE; // 0x2FE
    s8 raceFinished; // 0x2FF
    s32 splitDeltaMs; // 0x300
    s32 splitState; // 0x304
    s32 splitDisplayFramesLeft; // 0x308
    u8 unk30C[2]; // 0x30C
    s16 onLilypadStatus; // 0x30E
    s16 nearestRacingLineIdx; // 0x310
    u8 unk312[2]; // 0x312
    s32 wasPastStartLine; // 0x314
    u32 field55_0x318; // 0x318
    f32 rankScoreMaybe; // 0x31C
    f32 unused; // 0x320
    s32 int_0x324; // 0x324
    u8 unk328[2]; // 0x328
    s16 splitRivalIdx; // 0x32A
    Buoy* startFinishBuoy; // 0x32C
    s16 lapProgressBoolsLength; // 0x330
    s16 nextBuoy; // 0x332
    s16 progressGateIdx; // 0x334
    s16 nextProgressGateIdx; // 0x336
    f32 buoyLapProgress; // 0x338
} RaceContext;

// Fails to compile (negative array size) when the size is wrong
typedef char RaceContextSizeCheck[sizeof(RaceContext) == 0x33C ? 1 : -1];

#endif // WR_RACECONTEXT_H
