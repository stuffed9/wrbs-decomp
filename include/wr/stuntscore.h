#ifndef WR_STUNTSCORE_H
#define WR_STUNTSCORE_H

#include <dolphin.h>

// A score popup in stunt mode ("STUNT n" / "RING n" / "TIME" + points), 4 slots per player.
// Points are added to the score when the popup expires (age > 22 frames).
typedef struct StuntScoreNotification {
    s32 kind; // 0x0: 0 free slot, 1 time bonus, 2 stunt, 3 ring
    s32 points; // 0x4
    s32 ageFrames; // 0x8
    s32 xOffset; // 0xC
    s32 yOffset; // 0x10
    s32 yVelocity; // 0x14
    s32 yBaseOffset; // 0x18
} StuntScoreNotification; // 0x1C

#endif // WR_STUNTSCORE_H
