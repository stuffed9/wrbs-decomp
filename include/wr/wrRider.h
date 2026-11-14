#ifndef WR_WRRIDER_H
#define WR_WRRIDER_H

// Functions of wrRider.c.

#include <dolphin.h>
#include <wr/jetski.h>

void InitHullConstraintRestLengths(JetSki* jetSki);
void BuildHullPairConstraints(JetSki* jetSki, s32 first, s32 last);
s32 SampleAnimToPoseSlot(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame);
s32 SetRiderAnim(s32 playerId, RiderAnim anim, s32 frame, s16 freezeNextFrame, f32 blendStep);
void SetRiderJointModesForAnim(s32 playerId, RiderAnim anim);
void UpdateRiderJointSpringsMaybe(s32 playerId);
void RelaxRiderJointLinks(s32 playerId);
void UpdateRiderSwayAndLeanMaybe(s32 playerId);
void SolveHandlebarPoleJointsMaybe(s32 playerId);
void InitRiderJointLinks(s32 playerId);
void TriggerOvertakeWaveMaybe(JetSki* jetSki, JetSki* other);
void TriggerRivalBumpDodgeMaybe(s32 playerId);
void UpdateRiderPoseAndJoints(s32 playerId);
void LevelBasisRollWhenSlow(s32 playerId);
void SaveJetSkiBasis(s32 playerId);
void RestoreJetSkiBasis(s32 playerId);
void LevelBasisPitchWhenSlow(s32 playerId);

#endif // WR_WRRIDER_H
