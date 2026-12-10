#ifndef WR_WRRIDER_H
#define WR_WRRIDER_H

// Functions of wrRider.c.

#include <dolphin.h>
#include <wr/jetski.h>
#include <wr/rideranim.h>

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

extern const f32 LeftLeanPoseSlip[8]; // the lean at which the left lean pose is reached
extern const f32 RightLeanPoseSlip[8]; // the lean at which the right lean pose is reached
extern const u16 SideSlipAvgLength[8]; // the length of the side slip average
extern const f32 TriggerTipOverMinUpY[8]; // the upDir.y below which the rider falls off, with a trigger held
extern const f32 PlayerTriggerTipOverMinUpY[8];
extern const f32 PelvisSpringStiffness[8]; // sets the stiffness of the pelvis spring
extern const f32 PelvisStretchSoftness[8];
extern const f32 PelvisCompressSoftness[8];
extern const f32 PelvisMinLengthScale[8];
extern const f32 SpeedCrouchPoseScale[8];
extern const f32 HandlebarPelvisDamping[8];
extern const f32 RiderBobPeriod[8]; // the bob period, in frames
extern const f32 RiderBobAmplitude[8]; // the bob amplitude
extern const s16 GetUpHoldActionFrames[];
extern const s16 GetUpStruggleHoldActionFrames[];
extern const s16 GetUpButtonBoost[8];
extern const f32 LookAtRacerHeadTwist[8];
extern const u16 LookAtRacerTurnFrames[8]; // the frames to turn the head towards a racer
extern const u16 LookAtRacerHoldFrames[8]; // the frames to hold the head turned
extern const Vec DolphinRiderBodyOffsets[8]; // [character], where the body sits in DolphinSaddleFrame's frame
extern const Vec DolphinRiderRightHandOffsets[8]; // [character], the right hand in DolphinGripFrame's frame
extern const Vec DolphinRiderLeftHandOffsets[8]; // [character], the left hand in DolphinGripFrame's frame
extern const f32 DolphinRiderElbowOut[8]; // [character], how far the elbows point out
extern f32 lbl_802BCA00[2][8];
extern f32 IdleMaxAvgSpeed[8];
extern f32 RiderLinkSoftness[8];
extern f32 ImpactThresholdAnimScaleMaybe[26];
// How far each stunt leans with the side slip, for [character]
extern f32 HandstandSlipLean[8];
extern f32 BackwardsSlipLean[8];
extern f32 StandingSlipLean[8];
extern f32 CowboySlipLean[8];
extern f32 BulletSlipLean[8];
extern f32 FlipSubSlipLean[8];
extern s16* UnusedAnimLoops[4]; // the frame lists of ANIM_UNUSED_26 to ANIM_UNUSED_29
extern u16 RiderAnimEventFrames[8][21]; // the animation event frames, for [character]
extern DVDFileInfo AnimalsAllHeaderFileInfo;
extern AnimFrame DolphinSaddleFrame; // the dolphin's frame that the body follows, set by the dolphin's drawing
extern AnimFrame DolphinGripFrame; // the dolphin's frame that the hands hold
extern s16 TrickStickWindowFrames;
extern s16 GetUpMinFrames;
extern s16 GetUpForceFrames[4];
extern const f32 AirTrickMinRiseSpeed;
extern const s32 AirTrickMinFramesInAir;
extern const s32 AirTrickMinHeight;
extern const s32 AirTrickMinSpeed;
extern const s32 TrickSafeFrame; // 30: a trick crashes when it is interrupted before this frame
extern const f32 OvertakeWaveWaitFrames;
extern const f32 HeadOnWallHitCos;
extern const f32 SpeedLurchMinSpeed; // KMH_TO_UNITS(120.0f)
extern const s32 WallHitLookAheadFrames;
extern const f32 CelebrateMaxSideSlip;
extern const f32 OvertakeWaveMaxSideSlip;
extern const f32 DodgeMaxSideSlip;
extern const u16 DebugHeadTurnEnabled; // 0: the debug buttons that force the head turn are off

#endif // WR_WRRIDER_H
