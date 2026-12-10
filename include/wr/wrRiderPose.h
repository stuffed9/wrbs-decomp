#ifndef WR_WRRIDERPOSE_H
#define WR_WRRIDERPOSE_H

// Functions of wrRiderPose.c.

#include <dolphin.h>
#include <wr/jetski.h>

void InitRiderBobMaybe(s32 playerId);
void BuildRegularPose(s32 playerId, PoseSlot* slot);

#endif // WR_WRRIDERPOSE_H
