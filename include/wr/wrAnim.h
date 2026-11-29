#ifndef WR_WRANIM_H
#define WR_WRANIM_H

// Functions of wrAnim.c.

#include <dolphin.h>

typedef struct AnimFrame AnimFrame;
typedef struct BoneFrame BoneFrame;
typedef struct JetSki JetSki;
typedef struct PoseSlot PoseSlot;
typedef struct RiderJoint RiderJoint;

void OrthonormalizeBoneFrame(BoneFrame* bone);
void OrthonormalizePoseSlot(PoseSlot* slot);
void JetSkiLocalToWorldForAnimation(JetSki* jetSki, AnimFrame* frame, BoneFrame* out);
void AnimFrameLocalToWorldYawOnly(JetSki* jetSki, AnimFrame* frame, BoneFrame* out);
s32 SampleAnimFrameToPoseSlot(s32 playerId, PoseSlot* slot, s32 animIdx, s32 frameIdx);
s32 SampleAnimFrameToPoseSlotYawOnly(s32 playerId, PoseSlot* slot, s32 animIdx, s32 frameIdx);
void SolveTwoBoneIkMaybe(f32* outX, f32* outY, f32* outZ, f32 ax, f32 ay, f32 az, f32 bx, f32 by, f32 bz, f32 lenSqA, f32 lenSqB, f32 hintX, f32 hintY, f32 hintZ);
void LerpBoneFrame(BoneFrame* out, BoneFrame* a, BoneFrame* b, f32 t);
void BlendPoseSlotsMaybe(PoseSlot* out, PoseSlot* a, PoseSlot* b, f32 t);
void FillRiderJointsFromPoseMaybe(s32 playerId, PoseSlot* slot, RiderJoint* joints);
void InitRiderJointsFromPoseMaybe(s32 playerId, PoseSlot* slot, RiderJoint* joints);
void WriteRiderJointsToPoseSlot(s32 playerId);
void FinalizePoseSlotMaybe(s32 playerId, PoseSlot* slot);
void ConstrainPoseSegmentLengthMaybe(JetSki* jetSki);
void SolveKneesMaybe(JetSki* jetSki, Vec* root, Vec* hipTargetA, Vec* hipTargetB);
void LowerTorsoWhenLegsOverstretchedMaybe(JetSki* jetSki);
void PinLeftFootToPoseAtLowSpeedMaybe(JetSki* jetSki);
void UpdateAvgSpeedRingBuffer(s32 playerId);
void ResetAvgSpeedRingBuffer(void);
void BlendThreeKeyPosesToBoneMaybe(JetSki* jetSki, BoneFrame* out, AnimFrame* frame, AnimFrame* frameA, AnimFrame* frameB, f32 tA, f32 tB);
void BlendThreeKeyPosesToBoneYawOnly(JetSki* jetSki, BoneFrame* out, AnimFrame* frame, AnimFrame* frameA, AnimFrame* frameB, f32 tA, f32 tB);
void StartFallMaybe(JetSki* jetSki);

#endif // WR_WRANIM_H
