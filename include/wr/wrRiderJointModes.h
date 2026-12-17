#ifndef WR_WRRIDERJOINTMODES_H
#define WR_WRRIDERJOINTMODES_H

// Functions of wrRiderJointModes.c.

#include <dolphin.h>
#include <wr/jetski.h>

void SetRiderJointModesForAnimFrame(s32 playerId, RiderAnim anim, s32 frame, s32* outBlendA, s32* outBlendB);

#endif // WR_WRRIDERJOINTMODES_H
