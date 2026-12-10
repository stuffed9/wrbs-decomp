#ifndef WR_WRRIDERSTUNTPOSE_H
#define WR_WRRIDERSTUNTPOSE_H

// Functions of wrRiderStuntPose.c.

#include <dolphin.h>
#include <wr/jetski.h>

s32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame);
s32 BuildBackwardsPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame);
s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame);
s32 BuildHeelClickerPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame);
s32 BuildCowboyPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame);
s32 BuildBulletPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame);
s32 BuildFlipSubPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame);

#endif // WR_WRRIDERSTUNTPOSE_H
