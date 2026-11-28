#include <dolphin.h>
#include <placeholder.h>
#include <libc/math.h>
#include <libc/string.h>
#include <wr/jetski.h>
#include <wr/racecontext.h>
#include <wr/rideranim.h>
#include <wr/wrAnim.h>
#include <wr/wrRider.h>
#include <wr/wrRiderAnim.h>

// The rider's animation state: the reset when a race starts, the per-frame sampling and blending of the
// current and next animations, the crash checks and the animation picked when the race ends.

extern JetSki JetSkis[];
extern RaceContext RaceContexts[];
extern s32 NextGameState;
extern s16 GameKind_80690fe6;
extern s16 NumHumanPlayers;
extern s32 RacePhaseMaybe;
extern s32 lbl_806915EC; // TODO: name. Read like a rank (1 is the best) in time attack
extern s32 lbl_8061B2F8[]; // TODO: name. Read like a rank (1 is the best) in stunt mode, for [player]
extern s16* lbl_802BCD10[4]; // the frame lists of ANIM_UNUSED_26 to ANIM_UNUSED_29
extern u16 lbl_802BCD20[8][21]; // the animation event frames, for [character]
extern const u32 NoCrashFramesAfterImpactMaybe;
extern const s32 lbl_80692FB8; // TODO: name. 30: a trick crashes when it is interrupted before this frame
extern const f32 lbl_8069365C; // TODO: name. 40.0f: the speed in km/h above which a hit by another jetski crashes

// The tables below are indexed by playerId, though they hold 8 values like the [character] tables.
// TODO: names. The upDir.y below which the rider falls off
extern const f32 TipOverMinUpY[8]; // without the triggers held
extern const f32 lbl_8016F770[8]; // with a trigger held
extern const f32 StandingFallMinUpY[8]; // in a handstand or standing
extern const f32 BackwardsFallMinUpY[8]; // riding backwards or in a flip sub

// TODO: names. The frames that the last frame of a trick was held, for each trick (not each player)
extern s32 lbl_80691448;
extern s32 lbl_8069144C;
extern s32 lbl_80691450;
extern s32 lbl_80691454;
extern s32 lbl_80691458;

// Not decompiled yet: these signatures come from the calls in this file.
void InitRiderStateCpu(JetSki* jetSki, s32 playerId);
void InitRiderStateReward(JetSki* jetSki, s32 playerId);
void InitRiderStatePlayer(JetSki* jetSki, s32 playerId);
void InitRiderBobMaybe(s32 playerId);

// The jetski touches neither the water, the ground nor a ramp
#define IS_AIRBORNE(jetSki)                                                                                            \
    ((jetSki)->numSubmergedHullPoints <= 0 && (jetSki)->impactMagWithCourseGround == 0.0f &&                          \
     (jetSki)->impactMagWithRamps == 0.0f)

void ResetRiderPoseStateMaybe(s32 playerId) {
    JetSki* jetSki;
    RiderJoint* joint;
    int i;

    jetSki = &JetSkis[playerId];
    InitRiderJointLinks(playerId);
    for (joint = &jetSki->riderJoints[26]; joint >= jetSki->riderJoints; joint--) {
        joint->delta.x = joint->delta.y = joint->delta.z = 0.0f;
    }
    jetSki->poseSlotPrev = 0;
    jetSki->poseSlotCur = 1;
    jetSki->poseSlotSpare = 2;
    jetSki->anim = jetSki->nextAnim = ANIM_NONE;
    if (jetSki->isCpuControlled) {
        InitRiderStateCpu(jetSki, playerId);
    } else if (NextGameState == 10) {
        InitRiderStateReward(jetSki, playerId);
    } else {
        InitRiderStatePlayer(jetSki, playerId);
    }
    jetSki->animFrame =
        SampleAnimToPoseSlot(playerId, &jetSki->poseSlots[jetSki->poseSlotCur], jetSki->anim, jetSki->animFrame) - 1;
    InitRiderJointsFromPoseMaybe(playerId, &jetSki->poseSlots[jetSki->poseSlotCur], jetSki->riderJoints);
    jetSki->riderAnchorPosMaybe.x =
        jetSki->position.x +
        jetSki->forwardDir.x * (0.5f * (lbl_805A4880[jetSki->character][0].x + lbl_805A4880[jetSki->character][1].x)) +
        jetSki->upDir.x * (0.5f * (lbl_805A4880[jetSki->character][0].z + lbl_805A4880[jetSki->character][1].z));
    jetSki->riderAnchorPosMaybe.y =
        jetSki->position.y +
        jetSki->forwardDir.y * (0.5f * (lbl_805A4880[jetSki->character][0].x + lbl_805A4880[jetSki->character][1].x)) +
        jetSki->upDir.y * (0.5f * (lbl_805A4880[jetSki->character][0].z + lbl_805A4880[jetSki->character][1].z));
    jetSki->riderAnchorPosMaybe.z =
        jetSki->position.z +
        jetSki->forwardDir.z * (0.5f * (lbl_805A4880[jetSki->character][0].x + lbl_805A4880[jetSki->character][1].x)) +
        jetSki->upDir.z * (0.5f * (lbl_805A4880[jetSki->character][0].z + lbl_805A4880[jetSki->character][1].z));
    jetSki->riderAnchorVelMaybe.x = jetSki->riderAnchorVelMaybe.y = jetSki->riderAnchorVelMaybe.z =
        jetSki->riderAnchorAccelMaybe.x = jetSki->riderAnchorAccelMaybe.y = jetSki->riderAnchorAccelMaybe.z = 0.0f;
    jetSki->field76_0xd7c = lbl_805A4880[jetSki->character][2].y;
    jetSki->riderVertSway = lbl_805A4880[jetSki->character][2].z;
    jetSki->riderForeAftSway = lbl_805A4880[jetSki->character][2].x;
    jetSki->field75_0xd78 = lbl_805A4880[jetSki->character][2].z;
    jetSki->crouchFrames = 0;
    jetSki->crouchBlend = 0.0f;
    jetSki->overtakeWaveState = 0;
    jetSki->dodgeAnimState = 0;
    jetSki->shoulderLeanCounter = 0;
    jetSki->shoulderLeanAmount = 0.0f;
    jetSki->avgSpeed = 0.0f;
    ResetSomething_8004d27c();
    jetSki->speedLurchPhaseMaybe = 0;
    jetSki->lookAtRacerState = 0;
    jetSki->lookAtRacerTimer = 0;
    jetSki->trickLandCelebrateStateMaybe = 0;
    jetSki->sideSlipAvg.writeIdx = 0;
    jetSki->sideSlipAvg.avg = 0.0f;
    for (i = 0; i < 30; i++) {
        jetSki->sideSlipAvg.samples[i] = 0.0f;
    }
    InitRiderBobMaybe(playerId);
}

// Advances the trick state while the last frames of a trick play
// TODO: nonmatching, one load in each of the five trick cases: the original keeps anim in its register for
// RIDER_ANIM_LAST_FRAME, where ours loads jetSki->anim again. With anim in the macro, ours copies anim to another
// register for the ternary and the registers of every case differ.
// Also tried: switch on jetSki->anim with no local, an s32 anim, an inline taking the ternary as its argument or
// doing it inside, and anim as a parameter (the caller passes only r3).
void SmthAnim_8007153c(JetSki* jetSki) {
    RiderAnim anim;
    s32 skeleton;

    anim = jetSki->anim;
    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    switch (anim) {
    case ANIM_HEEL_CLICKER:
        if (jetSki->animFrame >= RIDER_ANIM_LAST_FRAME(skeleton, jetSki->anim) - 1) {
            if (jetSki->trickState == 12) {
                if (++lbl_80691448 == 6) {
                    jetSki->trickState = 13;
                    lbl_80691448 = 0;
                }
            } else {
                jetSki->trickState = 0;
                lbl_80691448 = 0;
            }
        } else {
            jetSki->trickState = 12;
        }
        break;
    case ANIM_LEFT_CANCAN:
        if (jetSki->animFrame >= RIDER_ANIM_LAST_FRAME(skeleton, jetSki->anim) - 1) {
            if (jetSki->trickState == 14) {
                if (++lbl_8069144C == 6) {
                    jetSki->trickState = 15;
                    lbl_8069144C = 0;
                }
            } else {
                jetSki->trickState = 0;
                lbl_8069144C = 0;
            }
        } else {
            jetSki->trickState = 14;
        }
        break;
    case ANIM_RIGHT_CANCAN:
        if (jetSki->animFrame >= RIDER_ANIM_LAST_FRAME(skeleton, jetSki->anim) - 1) {
            if (jetSki->trickState == 16) {
                if (++lbl_80691450 == 6) {
                    jetSki->trickState = 17;
                    lbl_80691450 = 0;
                }
            } else {
                jetSki->trickState = 0;
                lbl_80691450 = 0;
            }
        } else {
            jetSki->trickState = 16;
        }
        break;
    case ANIM_NACNAC:
        if (jetSki->animFrame >= RIDER_ANIM_LAST_FRAME(skeleton, jetSki->anim) - 1) {
            if (jetSki->trickState == 18) {
                if (++lbl_80691454 == 6) {
                    jetSki->trickState = 19;
                    lbl_80691454 = 0;
                }
            } else {
                jetSki->trickState = 0;
                lbl_80691454 = 0;
            }
        } else {
            jetSki->trickState = 18;
        }
        break;
    case ANIM_SUPERMAN:
        if (jetSki->animFrame >= RIDER_ANIM_LAST_FRAME(skeleton, jetSki->anim) - 1) {
            if (jetSki->trickState == 20) {
                if (++lbl_80691458 == 6) {
                    jetSki->trickState = 21;
                    lbl_80691458 = 0;
                }
            } else {
                jetSki->trickState = 0;
                lbl_80691458 = 0;
            }
        } else {
            jetSki->trickState = 20;
        }
        break;
    case ANIM_COWBOY:
        if (jetSki->animFrame == lbl_802BCD20[jetSki->character][14]) {
            jetSki->trickState = 22;
        } else {
            jetSki->trickState = 0;
        }
        break;
    case ANIM_BULLET:
        if (jetSki->animFrame == lbl_802BCD20[jetSki->character][15]) {
            jetSki->trickState = 24;
        } else {
            jetSki->trickState = 0;
        }
        break;
    case ANIM_FLIP_SUB:
        if (jetSki->animFrame == lbl_802BCD20[jetSki->character][16]) {
            jetSki->trickState = 25;
        } else {
            jetSki->trickState = 0;
        }
        break;
    }
}

void PickFinishOrRetireAnimMaybe(JetSki* jetSki, s32 playerId);
void CheckJetSkiCrash(JetSki* jetSki, s32 playerId);
void OnAnimFinishedMaybe(JetSki* jetSki, s32 playerId);

void UpdateRiderAnimation(s32 playerId) {
    JetSki* jetSki;
    s32 fallen;
    s32 frame;
    s32 nextFrame;
    PAD_STACK(8);

    jetSki = &JetSkis[playerId];
    fallen = !jetSki->isCpuControlled && (jetSki->anim == ANIM_FALLEN || jetSki->anim == ANIM_HOLD_ON);
    jetSki->frameNumOnJetSki = fallen ? 0 : jetSki->frameNumOnJetSki + 1;
    PickFinishOrRetireAnimMaybe(jetSki, playerId);
    CheckJetSkiCrash(jetSki, playerId);
    if (jetSki->riderStateUpdateFunc != NULL) {
        jetSki->riderStateUpdateFunc(jetSki, playerId);
    }
    SmthAnim_8007153c(jetSki);
    frame = SampleAnimToPoseSlot(playerId, &jetSki->poseSlots[jetSki->poseSlotCur], jetSki->anim, jetSki->animFrame);
    if (jetSki->animBlendFactor != 0.0f) {
        jetSki->animFrame = frame >= 0 ? frame : jetSki->animFrame;
        nextFrame = SampleAnimToPoseSlot(playerId, &jetSki->poseSlots[jetSki->poseSlotSpare], jetSki->nextAnim,
                                         jetSki->nextAnimFrame);
        if (!jetSki->freezeNextAnimFrameInBlend) {
            jetSki->nextAnimFrame = nextFrame >= 0 ? nextFrame : jetSki->nextAnimFrame;
        }
        BlendPoseSlotsMaybe(&jetSki->poseSlots[jetSki->poseSlotCur], &jetSki->poseSlots[jetSki->poseSlotCur],
                            &jetSki->poseSlots[jetSki->poseSlotSpare], jetSki->animBlendFactor);
        if ((jetSki->animBlendFactor += jetSki->animBlendStep) >= 1.0f) {
            jetSki->animBlendFactor = 0.0f;
            jetSki->anim = jetSki->nextAnim;
            jetSki->nextAnim = ANIM_NONE;
            jetSki->animFrame = jetSki->nextAnimFrame;
            SetRiderJointModesForAnim(playerId, jetSki->anim);
        }
    } else if (frame < 0) {
        OnAnimFinishedMaybe(jetSki, playerId);
    } else if (jetSki->riderStateAnimFrameFunc != NULL) {
        jetSki->riderStateAnimFrameFunc(jetSki, playerId, frame);
    } else {
        jetSki->animFrame = frame;
    }
}

// TODO: nonmatching, about 170 wrong lines, mostly registers. The original loads NumHumanPlayers once for the
// check loop and the loops that set every requestedAnimMaybe, where ours loads it again before them.
// The frame is 8 bytes short and the Vec locals sit 4 bytes lower than in the original.
void PickFinishOrRetireAnimMaybe(JetSki* jetSki, s32 playerId) {
    BoneFrame* bone;
    Vec curSide;
    Vec prevSide;
    Vec up;
    Vec dir;
    s32 still;
    s32 i;
    JetSki* js;
    s8 tied;
    s8 allRetired;
    RiderAnim anim;

    if (jetSki->requestedAnimMaybe != ANIM_NONE) {
        return;
    }
    // The side axis of the rider's bone 19, in the previous and the current pose
    bone = &jetSki->poseSlots[jetSki->poseSlotPrev].bones[19];
    memcpy(&up, &bone->up, sizeof(Vec));
    if (PSVECSquareMag(&up) < 0.01f) {
        up.y = 1.0f;
    }
    memcpy(&dir, &bone->dir, sizeof(Vec));
    if (PSVECSquareMag(&dir) < 0.01f) {
        dir.y = 1.0f;
    }
    PSVECNormalize(&up, &up);
    PSVECNormalize(&dir, &dir);
    PSVECCrossProduct(&up, &dir, &prevSide);
    bone = &jetSki->poseSlots[jetSki->poseSlotCur].bones[19];
    memcpy(&up, &bone->up, sizeof(Vec));
    if (PSVECSquareMag(&up) < 0.01f) {
        up.y = 1.0f;
    }
    memcpy(&dir, &bone->dir, sizeof(Vec));
    if (PSVECSquareMag(&dir) < 0.01f) {
        dir.y = 1.0f;
    }
    PSVECNormalize(&up, &up);
    PSVECNormalize(&dir, &dir);
    PSVECCrossProduct(&up, &dir, &curSide);
    if (180.0f / 3.14159f * acosf(fabsf(PSVECDotProduct(&prevSide, &curSide))) <= 1.8f && fabsf(curSide.y) <= 0.3f) {
        still = 1;
    } else {
        still = 0;
    }

    if (RaceContexts[playerId].raceFinished) {
        if (GameKind_80690fe6 == 1) {
            if (lbl_806915EC == 1) {
                jetSki->requestedAnimMaybe = still ? ANIM_CELEBRATE_BIG : ANIM_CELEBRATE_SMALL;
            } else if (lbl_806915EC <= 3) {
                jetSki->requestedAnimMaybe = still ? ANIM_CELEBRATE : ANIM_CELEBRATE_SMALL;
            } else {
                jetSki->requestedAnimMaybe = ANIM_SAD;
            }
        } else if (GameKind_80690fe6 == 2) {
            if (lbl_8061B2F8[playerId] == 1) {
                jetSki->requestedAnimMaybe = still ? ANIM_CELEBRATE_BIG : ANIM_CELEBRATE_SMALL;
            } else if (lbl_8061B2F8[playerId] <= 3) {
                jetSki->requestedAnimMaybe = still ? ANIM_CELEBRATE : ANIM_CELEBRATE_SMALL;
            } else {
                jetSki->requestedAnimMaybe = ANIM_SAD;
            }
        } else if (NumHumanPlayers == 1) {
            if (RaceContexts[playerId].rank == 0) {
                anim = still ? ANIM_CELEBRATE_BIG : ANIM_CELEBRATE_SMALL;
            } else if (RaceContexts[playerId].rank <= 3) {
                anim = still ? ANIM_CELEBRATE : ANIM_CELEBRATE_SMALL;
            } else {
                anim = ANIM_SAD;
            }
            jetSki->requestedAnimMaybe = anim;
        } else {
            tied = 1;
            for (i = 0; i < NumHumanPlayers; i++) {
                if (i != playerId && (!RaceContexts[i].raceFinished ||
                                      RaceContexts[playerId].curTotalTimeMs != RaceContexts[i].curTotalTimeMs)) {
                    tied = 0;
                    break;
                }
            }
            if (tied) {
                if (still) {
                    for (i = 0, js = JetSkis; i < NumHumanPlayers; i++, js++) {
                        js->requestedAnimMaybe = ANIM_CELEBRATE;
                    }
                } else {
                    for (i = 0, js = JetSkis; i < NumHumanPlayers; i++, js++) {
                        js->requestedAnimMaybe = ANIM_CELEBRATE_SMALL;
                    }
                }
            } else {
                if (RaceContexts[playerId].rank == 0) {
                    anim = still ? ANIM_CELEBRATE_BIG : ANIM_CELEBRATE_SMALL;
                } else if (NumHumanPlayers - 1 == RaceContexts[playerId].rank) {
                    anim = ANIM_SAD;
                } else {
                    anim = still ? ANIM_CELEBRATE : ANIM_CELEBRATE_SMALL;
                }
                JetSkis[playerId].requestedAnimMaybe = anim;
            }
        }
    } else if (RaceContexts[playerId].retireStatus && RacePhaseMaybe != 1) {
        if (NumHumanPlayers == 1) {
            jetSki->requestedAnimMaybe = jetSki->numSubmergedHullPoints >= 6 ? ANIM_RETIRE : ANIM_SAD;
        } else {
            allRetired = 1;
            for (i = 0; i < NumHumanPlayers; i++) {
                if (!RaceContexts[i].retireStatus) {
                    allRetired = 0;
                    break;
                }
            }
            if (allRetired) {
                if (still) {
                    for (i = 0, js = JetSkis; i < NumHumanPlayers; i++, js++) {
                        js->requestedAnimMaybe = ANIM_CELEBRATE;
                    }
                } else {
                    for (i = 0, js = JetSkis; i < NumHumanPlayers; i++, js++) {
                        js->requestedAnimMaybe = ANIM_CELEBRATE_SMALL;
                    }
                }
            } else {
                for (i = 0; i < NumHumanPlayers; i++) {
                    if (i != playerId && RaceContexts[i].rank > RaceContexts[playerId].rank) {
                        RaceContexts[i].rank--;
                    }
                }
                RaceContexts[playerId].rank = NumHumanPlayers - 1;
                JetSkis[playerId].requestedAnimMaybe = jetSki->numSubmergedHullPoints >= 6 ? ANIM_RETIRE : ANIM_SAD;
            }
        }
    }
}

// TODO: the crash flags are volatile because the original keeps them on the stack: each one is stored there,
// and hitByJetSki is read back from it. Maybe the developers made them volatile to watch them in the debugger.
// TODO: nonmatching, 3 wrong lines: the original keeps anim in a register for RIDER_ANIM_LAST_FRAME, where ours
// loads jetSki->anim again (with anim in the macro, every register differs).
void CheckJetSkiCrash(JetSki* jetSki, s32 playerId) {
    volatile s8 hitObstacle;
    volatile s8 tippedOver;
    volatile s8 standingFell;
    volatile s8 backwardsFell;
    volatile s8 trickFailed;
    volatile s8 hitByJetSki;
    s32 skeleton;
    RiderAnim anim;
    HullPoint* point;
    f32 dot;

    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    if (!jetSki->isCpuControlled) {
        hitByJetSki = (jetSki->impactMagWithOtherJetSki > jetSki->crashThresholdOtherJetSki &&
                       jetSki->frameNumOnJetSki > NoCrashFramesAfterImpactMaybe) &&
                      UNITS_TO_KMH(jetSki->curSpeed) > lbl_8069365C;
    } else {
        hitByJetSki = jetSki->impactMagWithOtherJetSki > jetSki->crashThresholdOtherJetSki;
    }
    if ((hitObstacle = (jetSki->avgSpeed > KMH_TO_UNITS(30.0f) && !RaceContexts[playerId].raceFinished) &&
                       (jetSki->impactMagWithBuoys > jetSki->crashThresholdBuoys ||
                        jetSki->impactMagWithBreakables > jetSki->crashThresholdBuoys ||
                        jetSki->impactMagWithCourseOutBuoys > jetSki->crashThresholdCourseOutBuoys ||
                        jetSki->impactMagWithWallsMaybe > jetSki->crashThresholdWalls ||
                        jetSki->impactMagWithCourseGround > jetSki->crashThresholdGround ||
                        jetSki->impactMagWithRamps > jetSki->crashThresholdRamps)) ||
        (tippedOver = !IS_AIRBORNE(jetSki) &&
                      ((!((jetSki->input.held & PAD_TRIGGER_L) || (jetSki->input.held & PAD_TRIGGER_R)) &&
                        jetSki->upDir.y < TipOverMinUpY[playerId]) ||
                       ((!IS_AIRBORNE(jetSki) &&
                         ((jetSki->input.held & PAD_TRIGGER_L) || (jetSki->input.held & PAD_TRIGGER_R))) &&
                        jetSki->upDir.y < lbl_8016F770[playerId]))) ||
        hitByJetSki ||
        (standingFell =
             ((anim = jetSki->anim) == ANIM_HANDSTAND || anim == ANIM_STANDING) && jetSki->upDir.y < StandingFallMinUpY[playerId]) ||
        (backwardsFell =
             (anim == ANIM_BACKWARDS || anim == ANIM_FLIP_SUB) && jetSki->upDir.y < BackwardsFallMinUpY[playerId]) ||
        (trickFailed = ((anim == ANIM_NACNAC || anim == ANIM_SUPERMAN || anim == ANIM_LEFT_CANCAN ||
                         anim == ANIM_RIGHT_CANCAN || anim == ANIM_HEEL_CLICKER) &&
                        jetSki->numSubmergedHullPoints >= 6) &&
                       jetSki->animFrame < RIDER_ANIM_LAST_FRAME(skeleton, jetSki->anim))) {
        if (jetSki->anim != ANIM_GET_UP_FAST && jetSki->anim != ANIM_GET_UP_STRUGGLE && jetSki->anim != ANIM_FALLEN &&
            !jetSki->crashPendingMaybe && !jetSki->capsizeTimerMaybe) {
            StartFallMaybe(jetSki);
            jetSki->speedLurchPhaseMaybe = 0;
            jetSki->lookAtRacerTimer = 0;
            jetSki->lookAtRacerState = 0;
            jetSki->dodgeAnimState = 0;
            jetSki->overtakeWaveState = 0;
            if (((hitObstacle = (jetSki->impactMagWithBreakables > jetSki->crashThresholdBuoys ||
                                 jetSki->impactMagWithCourseOutBuoys > jetSki->crashThresholdCourseOutBuoys ||
                                 jetSki->impactMagWithWallsMaybe > jetSki->crashThresholdWalls ||
                                 jetSki->impactMagWithRamps > jetSki->crashThresholdRamps ||
                                 jetSki->impactMagWithCourseGround > jetSki->crashThresholdGround) &&
                                jetSki->fallOntoGroundMaybe) ||
                 (trickFailed = (jetSki->anim == ANIM_HEEL_CLICKER || jetSki->anim == ANIM_NACNAC ||
                                 jetSki->anim == ANIM_SUPERMAN || jetSki->anim == ANIM_LEFT_CANCAN ||
                                 jetSki->anim == ANIM_RIGHT_CANCAN) &&
                                jetSki->animFrame < lbl_80692FB8)) &&
                !jetSki->dolphinMode) {
                jetSki->crashPendingMaybe = 1;
                jetSki->setRiderStateFunc(jetSki, 3);
            } else {
                if ((hitObstacle = jetSki->impactMagWithBuoys - jetSki->crashThresholdBuoys > 1.0f ||
                                   jetSki->impactMagWithBreakables - jetSki->crashThresholdBuoys > 1.0f ||
                                   jetSki->impactMagWithCourseOutBuoys - jetSki->crashThresholdCourseOutBuoys > 1.0f ||
                                   jetSki->impactMagWithWallsMaybe - jetSki->crashThresholdWalls > 1.0f ||
                                   jetSki->impactMagWithCourseGround - jetSki->crashThresholdGround > 1.0f ||
                                   jetSki->impactMagWithRamps - jetSki->crashThresholdRamps > 1.0f)) {
                    jetSki->getUpStruggleFlagMaybe = 2;
                } else {
                    jetSki->getUpStruggleFlagMaybe = 0;
                }
                jetSki->capsizeTimerMaybe = 5;
                jetSki->setRiderStateFunc(jetSki, 2);
                if (!jetSki->hullStationFactorsModifiedMaybe) {
                    for (point = &jetSki->hullPoints[11]; point >= jetSki->hullPoints; point--) {
                        point->stationFactorMaybe = jetSki->dolphinMode ? 0.9f : 0.999f;
                        dot = -1.0f * (jetSki->collNormal.x * point->vel.x + jetSki->collNormal.y * point->vel.y +
                                       jetSki->collNormal.z * point->vel.z);
                        point->vel.x = 1.5f * point->vel.x + dot * jetSki->collNormal.x;
                        point->vel.y = 1.5f * point->vel.y + dot * jetSki->collNormal.y;
                        point->vel.z = 1.5f * point->vel.z + dot * jetSki->collNormal.z;
                    }
                    jetSki->hullStationFactorsModifiedMaybe = 1;
                }
                if (!jetSki->hitOtherJetSkiMaybe) {
                    jetSki->hitOtherJetSkiMaybe = 1;
                }
            }
            jetSki->trickLandCelebrateStateMaybe = 0;
        }
    }
}

// fabricated: the name. The rider plays one of the animations of the race end
static inline s32 IsRaceEndAnim(JetSki* jetSki) {
    return jetSki->anim == ANIM_CELEBRATE_BIG || jetSki->anim == ANIM_CELEBRATE || jetSki->anim == ANIM_SAD ||
                jetSki->anim == ANIM_RETIRE ||
                (jetSki->requestedAnimMaybe >= 0 && jetSki->anim == ANIM_CELEBRATE_SMALL);
}

void OnAnimFinishedMaybe(JetSki* jetSki, s32 playerId) {
    if (IsRaceEndAnim(jetSki)) {
        jetSki->getUpHoldTimerMaybe = -1;
        jetSki->field142_0xe8c = -1;
        jetSki->crouchFrames = 0;
        jetSki->crouchBlend = 0.0f;
        jetSki->crouchDipFactor = 0.0f;
    }
    if (jetSki->anim == ANIM_RETIRE) {
        jetSki->getUpStruggleFlagMaybe = 0;
        SetRiderAnim(playerId, ANIM_GET_UP_FAST, 0, 1, 0.05f);
        jetSki->setRiderStateFunc(jetSki, 1);
    } else if (jetSki->anim == ANIM_SAD) {
        SetRiderAnim(playerId, ANIM_REGULAR, 0, 0, 0.1f);
        jetSki->setRiderStateFunc(jetSki, 0);
    } else if (IS_UNUSED_ANIM(jetSki->anim)) {
        jetSki->animFrame = lbl_802BCD10[jetSki->anim - ANIM_UNUSED_26][0] - 1;
    } else if (!jetSki->capsizeTimerMaybe) {
        SetRiderAnim(playerId, ANIM_REGULAR, 0, 0, 0.1f);
        jetSki->setRiderStateFunc(jetSki, 0);
    }
}
