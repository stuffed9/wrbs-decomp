#ifndef WR_WRRIDERPOSE_H
#define WR_WRRIDERPOSE_H

// Functions of wrRiderPose.c.

#include <dolphin.h>
#include <wr/jetski.h>

void InitRiderBobMaybe(s32 playerId);
void BuildRegularPose(s32 playerId, PoseSlot* slot);

extern s32 lbl_805B0F00[8];

#endif // WR_WRRIDERPOSE_H
