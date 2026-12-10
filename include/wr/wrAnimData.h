#ifndef WR_WRANIMDATA_H
#define WR_WRANIMDATA_H

// Functions of wrAnimData.c.

#include <dolphin.h>
#include <wr/jetski.h>

typedef struct FileContents FileContents;

s32 BuildUnusedAnimPoseStub(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame);
void BuildFallenPose(s32 playerId, PoseSlot* slot);
void BuildHoldOnPose(s32 playerId, PoseSlot* slot);
s32 SampleYawOnlyAnimToPoseSlot(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame);
void BuildRegularPoseDolphinMode(s32 playerId, PoseSlot* slot);
s32 BuildPoseFromAnimWithArmIK(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame, s32 blendA, s32 blendB, s32 levelArms);
s32 BuildIdlePose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame, s32 blendA, s32 blendB);
void CopyJsranimToARAM(FileContents* file, s32 part);
void CopyMenuanimToARAM(FileContents* file);
void LoadRiderAnimsFromARAM(void);
void SetRiderJointModesForAnimFrame(s32 playerId, RiderAnim anim, s32 frame, s32* outBlendA, s32* outBlendB);

#endif // WR_WRANIMDATA_H
