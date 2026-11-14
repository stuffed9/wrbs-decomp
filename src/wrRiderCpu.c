#include <dolphin.h>
#include <placeholder.h>
#include <wr/gamekind.h>
#include <wr/jetski.h>
#include <wr/racecontext.h>
#include <wr/rideranim.h>
#include <wr/wrAnim.h>
#include <wr/wrRaceLogic.h>
#include <wr/wrRider.h>

// The rider state machine of the computer-controlled riders: the sibling of wrRiderPlayer.c.

extern RaceContext RaceContexts[];

extern s16 RaceControlModeMaybe;
extern s16 CurrentWaterLevel;
extern f32 ImpactThresholdsYellowRedBuoysAndBreakables[];
extern f32 ImpactThresholdsCourseOutBuoys[];
extern f32 ImpactThresholdsOtherJetSkis[];
extern f32 ImpactThresholdsWalls[];
extern f32 ImpactThresholdsRampsMaybe[];
extern f32 ImpactThresholdsCourseGroundMaybe[];
extern const u32 NoCrashFramesAfterImpactMaybe;
extern u16 lbl_802BCD20[8][21]; // the animation event frames, for [character]
extern f32 lbl_802BCA00[2][8];
extern const f32 lbl_80171C68[16][8];
extern s32 lbl_805B0F00[8];
extern s16 lbl_8069086E;
extern s16 lbl_80690870[4];
extern const f32 lbl_80692FBC;
extern const f32 lbl_80692FD0;
extern const f32 lbl_80692FD4;

void InitRiderStateCpu(JetSki* jetSki, s32 playerId);
void SetRiderStateCpu(JetSki* jetSki, s32 state);
void RiderUpdateNormalCpu(JetSki* jetSki, s32 playerId);
void RiderUpdateStartPoseCpu(JetSki* jetSki, s32 playerId);
void RiderUpdateCapsizedCpu(JetSki* jetSki, s32 playerId);
void RiderUpdateFallenCpu(JetSki* jetSki, s32 playerId);
void RiderUpdateCrashCpu(JetSki* jetSki, s32 playerId);
void RiderUpdateHoldOnCpu(JetSki* jetSki, s32 playerId);
void RiderUpdateNopCpu(JetSki* jetSki, s32 playerId);
void RiderStartPoseAnimFrameCpu(JetSki* jetSki, s32 playerId, s32 frame);
void RiderGetUpAnimFrameCpu(JetSki* jetSki, s32 playerId, s32 frame);
void RiderChampIntroAnimFrameCpu(JetSki* jetSki, s32 playerId, s32 frame);
void RiderOvertakeWaveAnimFrameCpu(JetSki* jetSki, s32 playerId, s32 frame);
void RiderDodgeAnimFrameCpu(JetSki* jetSki, s32 playerId, s32 frame);

// The hull touches the ground (hull point flag 4) at one of the points that can scrape
#define HULL_ON_GROUND(jetSki)                                                                                         \
    (((jetSki)->hullPoints[0].flags | (jetSki)->hullPoints[2].flags | (jetSki)->hullPoints[3].flags |                  \
      (jetSki)->hullPoints[5].flags | (jetSki)->hullPoints[6].flags | (jetSki)->hullPoints[7].flags |                  \
      (jetSki)->hullPoints[9].flags | (jetSki)->hullPoints[10].flags) &                                                \
     4)

void InitRiderStateCpu(JetSki* jetSki, s32 playerId) {
    PAD_STACK(4);
    lbl_805B0F00[playerId] = -1;
    jetSki->setRiderStateFunc = SetRiderStateCpu;
    if (GameKind.kind == 0) {
        SetRiderAnim(playerId, ANIM_WAVE_CROWD, lbl_802BCD20[jetSki->character][18], 0, 1.0f);
        jetSki->setRiderStateFunc(jetSki, 12);
    } else {
        SetRiderAnim(playerId, ANIM_GET_UP_FAST, lbl_802BCD20[jetSki->character][6], 0, 1.0f);
        jetSki->setRiderStateFunc(jetSki, 5);
    }
}

void SetRiderStateCpu(JetSki* jetSki, s32 state) {
    switch (state) {
    case 0:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = RiderUpdateNormalCpu;
        jetSki->riderStateAnimFrameFunc = NULL;
        break;
    case 5:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = RiderUpdateStartPoseCpu;
        jetSki->riderStateAnimFrameFunc = RiderStartPoseAnimFrameCpu;
        break;
    case 1:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = NULL;
        jetSki->riderStateAnimFrameFunc = RiderGetUpAnimFrameCpu;
        break;
    case 3:
    case 7:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = RiderUpdateCrashCpu;
        break;
    case 8:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = RiderUpdateHoldOnCpu;
        jetSki->riderStateAnimFrameFunc = NULL;
        break;
    case 2:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = RiderUpdateCapsizedCpu;
        jetSki->riderStateAnimFrameFunc = NULL;
        break;
    case 6:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = RiderUpdateFallenCpu;
        jetSki->riderStateAnimFrameFunc = NULL;
        break;
    case 9:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = RiderUpdateNopCpu;
        jetSki->riderStateAnimFrameFunc = NULL;
        break;
    case 12:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = NULL;
        jetSki->riderStateAnimFrameFunc = RiderChampIntroAnimFrameCpu;
        break;
    case 10:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = NULL;
        jetSki->riderStateAnimFrameFunc = RiderOvertakeWaveAnimFrameCpu;
        break;
    case 11:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = NULL;
        jetSki->riderStateAnimFrameFunc = RiderDodgeAnimFrameCpu;
        break;
    case 4:
    default:
        jetSki->riderState = 4;
        jetSki->riderStateUpdateFunc = NULL;
        jetSki->riderStateAnimFrameFunc = NULL;
        break;
    }
}

// TODO: nonmatching (6 lines), the original loads the 0.2f blend step once before each two-way SetRiderAnim
// (overtake wave, dodge), where ours loads it in each branch. A local, a ternary and an inline didn't fix it.
void RiderUpdateNormalCpu(JetSki* jetSki, s32 playerId) {
    RiderAnim anim;
    s32 c;
    PAD_STACK(4);

    anim = jetSki->anim;
    c = jetSki->committedCharacter;
    if (anim != ANIM_REGULAR || jetSki->animBlendFactor != 0.0f) {
        return;
    }
    if (jetSki->requestedAnimMaybe >= 0 && jetSki->getUpHoldTimerMaybe >= 0) {
        if (jetSki->getUpHoldTimerMaybe == 0) {
            SetRiderAnim(playerId, ANIM_CELEBRATE_BIG, 1, 1, 0.1f);
            jetSki->setRiderStateFunc(jetSki, 9);
        } else {
            jetSki->getUpHoldTimerMaybe--;
        }
        return;
    }
    if ((((jetSki->avgSpeed > KMH_TO_UNITS(30.0f) && !RaceContexts[playerId].raceFinished) &&
          (jetSki->impactMagWithBreakables > ImpactThresholdsYellowRedBuoysAndBreakables[c] ||
           jetSki->impactMagWithCourseOutBuoys > ImpactThresholdsCourseOutBuoys[c] ||
           jetSki->impactMagWithWallsMaybe > ImpactThresholdsWalls[c] ||
           jetSki->impactMagWithCourseGround > ImpactThresholdsCourseGroundMaybe[c] ||
           jetSki->impactMagWithRamps > ImpactThresholdsRampsMaybe[c])) ||
         jetSki->impactMagWithOtherJetSki > ImpactThresholdsOtherJetSkis[c]) &&
        anim != ANIM_GET_UP_FAST && anim != ANIM_HOLD_ON) {
        if (HULL_ON_GROUND(jetSki)) {
            jetSki->fallOntoGroundMaybe = 1;
        } else {
            jetSki->fallOntoGroundMaybe = 0;
        }
        jetSki->crashPendingMaybe = 1;
        jetSki->setRiderStateFunc(jetSki, 7);
        return;
    }
    if ((((jetSki->curSpeed > KMH_TO_UNITS(40.0f) && !RaceContexts[playerId].raceFinished) &&
          jetSki->impactMagWithBuoys > ImpactThresholdsYellowRedBuoysAndBreakables[c]) ||
         (jetSki->isWet && jetSki->upDir.y < lbl_80171C68[0][c])) &&
        anim != ANIM_GET_UP_FAST && anim != ANIM_HOLD_ON) {
        jetSki->crashPendingMaybe = 26;
        jetSki->setRiderStateFunc(jetSki, 7);
        if (!jetSki->hitOtherJetSkiMaybe) {
            jetSki->hitOtherJetSkiMaybe = 2;
        }
        return;
    }
    if (jetSki->overtakeWaveState != 0 && jetSki->overtakeWaveState != 3) {
        if (jetSki->overtakeWaveState < 4.0f * lbl_80692FBC) {
            if (RaceContexts[playerId].rank == 0 && jetSki->sideSlipMaybe < lbl_80692FD0 &&
                jetSki->sideSlipMaybe > -lbl_80692FD0 && jetSki->numSubmergedHullPoints > 0 &&
                !(jetSki->input.held & PAD_BUTTON_B)) {
                jetSki->someCommandMaybe_0xedc = 0;
                if (jetSki->overtakeWaveState % 4 == 1) {
                    SetRiderAnim(playerId, ANIM_OVERTAKE_WAVE_RIGHT, 1, 1, 0.2f);
                } else {
                    SetRiderAnim(playerId, ANIM_OVERTAKE_WAVE_LEFT, 1, 1, 0.2f);
                }
                jetSki->setRiderStateFunc(jetSki, 10);
                jetSki->overtakeWaveState = 3;
            } else {
                jetSki->overtakeWaveState += 4;
            }
        } else {
            jetSki->overtakeWaveState = 0;
        }
    } else if (jetSki->dodgeAnimState == 1 || jetSki->dodgeAnimState == 2) {
        if (jetSki->sideSlipMaybe < lbl_80692FD4 && jetSki->sideSlipMaybe > -lbl_80692FD4 &&
            jetSki->numSubmergedHullPoints > 0 && !(jetSki->input.held & PAD_BUTTON_B)) {
            if (jetSki->dodgeAnimState == 1) {
                SetRiderAnim(playerId, ANIM_DODGE_LEFT, 1, 1, 0.2f);
            } else {
                SetRiderAnim(playerId, ANIM_DODGE_RIGHT, 1, 1, 0.2f);
            }
            jetSki->setRiderStateFunc(jetSki, 11);
            jetSki->dodgeAnimState = 3;
            jetSki->someCommandMaybe_0xedc = 0;
        } else {
            jetSki->dodgeAnimState = 0;
        }
    }
}

void RiderUpdateStartPoseCpu(JetSki* jetSki, s32 playerId) {
    s32 c;
    PAD_STACK(4);

    c = jetSki->committedCharacter;
    if (jetSki->requestedAnimMaybe >= 0 && jetSki->getUpHoldTimerMaybe >= 0) {
        if (jetSki->getUpHoldTimerMaybe == 0) {
            SetRiderAnim(playerId, ANIM_CELEBRATE_BIG, 1, 1, 0.1f);
            jetSki->setRiderStateFunc(jetSki, 9);
        } else {
            jetSki->getUpHoldTimerMaybe--;
        }
        return;
    }
    if (((jetSki->avgSpeed > KMH_TO_UNITS(30.0f) && !RaceContexts[playerId].raceFinished) &&
         (jetSki->impactMagWithBreakables > ImpactThresholdsYellowRedBuoysAndBreakables[c] ||
          jetSki->impactMagWithCourseOutBuoys > ImpactThresholdsCourseOutBuoys[c] ||
          jetSki->impactMagWithWallsMaybe > ImpactThresholdsWalls[c] ||
          jetSki->impactMagWithCourseGround > ImpactThresholdsCourseGroundMaybe[c] ||
          jetSki->impactMagWithRamps > ImpactThresholdsRampsMaybe[c])) ||
        jetSki->impactMagWithOtherJetSki > ImpactThresholdsOtherJetSkis[c]) {
        if (jetSki->anim != ANIM_GET_UP_FAST && jetSki->anim != ANIM_HOLD_ON) {
            if (HULL_ON_GROUND(jetSki)) {
                jetSki->fallOntoGroundMaybe = 1;
            } else {
                jetSki->fallOntoGroundMaybe = 0;
            }
            jetSki->crashPendingMaybe = 1;
            jetSki->setRiderStateFunc(jetSki, 7);
            return;
        }
    }
    if (((jetSki->curSpeed > KMH_TO_UNITS(40.0f) && !RaceContexts[playerId].raceFinished) &&
         jetSki->impactMagWithBuoys > ImpactThresholdsYellowRedBuoysAndBreakables[c]) ||
        (jetSki->isWet && jetSki->upDir.y < lbl_80171C68[0][c])) {
        if (jetSki->anim != ANIM_GET_UP_FAST && jetSki->anim != ANIM_HOLD_ON) {
            jetSki->crashPendingMaybe = 26;
            jetSki->setRiderStateFunc(jetSki, 7);
            if (!jetSki->hitOtherJetSkiMaybe) {
                jetSki->hitOtherJetSkiMaybe = 2;
            }
        }
    }
}

void RiderUpdateCapsizedCpu(JetSki* jetSki, s32 playerId) {
    RiderJoint* joint;
    PAD_STACK(4);

    if (jetSki->capsizeTimerMaybe != 0 && --jetSki->capsizeTimerMaybe == 0) {
        SetRiderAnim(playerId, ANIM_FALLEN, 0, 0, 1.0f);
        jetSki->setRiderStateFunc(jetSki, 6);
        for (joint = &jetSki->riderJoints[20]; joint >= jetSki->riderJoints; joint--) {
            joint->delta.x *= 0.8f;
            joint->delta.z *= 0.8f;
            if (joint->delta.y < 0.0f && jetSki->upDir.y > 0.6f) {
                joint->delta.y = 0.0f;
            }
        }
        jetSki->int_0xde8 = -1;
        jetSki->fallenRecoveryCounter = -1;
    }
}

void RiderUpdateFallenCpu(JetSki* jetSki, s32 playerId) {
    volatile s8 canGetUp;
    RiderJoint* joint;
    PAD_STACK(4);

    if (jetSki->fallenRecoveryCounter < 0) {
        if (jetSki->riderJoints[4].pos.y < CurrentWaterLevel) {
            jetSki->fallenRecoveryCounter = 0;
        }
    } else {
        jetSki->fallenRecoveryCounter++;
        if (canGetUp = (jetSki->upDir.y > 0.8f &&
                        (((jetSki->fallenRecoveryCounter >= lbl_8069086E && jetSki->numSubmergedHullPoints >= 8) &&
                          jetSki->curSpeed < KMH_TO_UNITS(15.0f)) ||
                         jetSki->fallenRecoveryCounter >= lbl_80690870[0])) ||
                       jetSki->fallenRecoveryCounter >= lbl_80690870[0] * 2) {
            for (joint = &jetSki->riderJoints[20]; joint >= jetSki->riderJoints; joint--) {
                joint->delta.x = joint->delta.y = joint->delta.z = 0.0f;
            }
            jetSki->getUpStruggleFlagMaybe = 0;
            jetSki->setRiderStateFunc(jetSki, 1);
            if (!SetRiderAnim(playerId, ANIM_GET_UP_FAST, 0, 0, 1.0f)) {
                jetSki->fallenRecoveryCounter = -1;
            }
            if (jetSki->hitOtherJetSkiMaybe) {
                jetSki->hitOtherJetSkiMaybe = 0;
            }
        }
    }
}

void RiderUpdateCrashCpu(JetSki* jetSki, s32 playerId) {
    RiderJoint* joint;
    PAD_STACK(4);

    if (jetSki->crashPendingMaybe) {
        jetSki->speedLurchPhaseMaybe = 0;
        jetSki->lookAtRacerTimer = 0;
        jetSki->lookAtRacerState = 0;
        jetSki->dodgeAnimState = 0;
        jetSki->overtakeWaveState = 0;
        if (--jetSki->crashPendingMaybe == 0 || jetSki->diveState) {
            SetRiderAnim(playerId, ANIM_HOLD_ON, 0, 1, 1.0f);
            jetSki->setRiderStateFunc(jetSki, 8);
            for (joint = &jetSki->riderJoints[20]; joint >= jetSki->riderJoints; joint--) {
                joint->delta.x *= 0.8f;
                joint->delta.z *= 0.8f;
                if (joint->delta.y < 0.0f && jetSki->upDir.y > 0.6f) {
                    joint->delta.y = 0.0f;
                }
                joint->delta.x -= jetSki->forwardDir.x;
                joint->delta.y -= jetSki->forwardDir.y;
                joint->delta.z -= jetSki->forwardDir.z;
            }
            jetSki->int_0xde8 = -1;
            jetSki->fallenRecoveryCounter = -1;
            jetSki->hitOtherJetSkiMaybe = 0;
            jetSki->crashPendingMaybe = 0;
        } else if (jetSki->upDir.y > lbl_802BCA00[0][jetSki->character] + (1.0f - lbl_802BCA00[0][jetSki->character]) *
                                                                              lbl_80171C68[0][jetSki->committedCharacter]) {
            jetSki->fallOntoGroundMaybe = 0;
            jetSki->crashPendingMaybe = 0;
            jetSki->hitOtherJetSkiMaybe = 0;
            SetRiderAnim(playerId, ANIM_REGULAR, 0, 0, 0.1f);
            jetSki->setRiderStateFunc(jetSki, 0);
        }
    }
}

void RiderUpdateHoldOnCpu(JetSki* jetSki, s32 playerId) {
    PAD_STACK(4);
    if (jetSki->isWet || jetSki->impactMagWithCourseGround != 0.0f || jetSki->impactMagWithRamps != 0.0f) {
        jetSki->holdOnFrames++;
        if (jetSki->holdOnFrames > 40 ||
            (jetSki->holdOnFrames > 10 && (!jetSki->throtte || jetSki->curSpeed < KMH_TO_UNITS(20.0f)))) {
            if (!jetSki->dolphinMode) {
                jetSki->getUpStruggleFlagMaybe = 1;
                SetRiderAnim(playerId, ANIM_GET_UP_FAST, lbl_802BCD20[jetSki->character][6] + 1, 0, 0.1f);
                jetSki->setRiderStateFunc(jetSki, 1);
            } else {
                SetRiderAnim(playerId, ANIM_REGULAR, 0, 0, 0.05f);
                jetSki->setRiderStateFunc(jetSki, 0);
            }
        }
    }
}

void RiderUpdateNopCpu(JetSki* jetSki, s32 playerId) {
}

void RiderStartPoseAnimFrameCpu(JetSki* jetSki, s32 playerId, s32 frame) {
    if (RaceControlModeMaybe == 2 || RaceControlModeMaybe == 3) {
        jetSki->animFrame = frame;
    }
}

void RiderGetUpAnimFrameCpu(JetSki* jetSki, s32 playerId, s32 frame) {
    HullPoint* point;
    f32* factor;

    if (frame >= lbl_802BCD20[jetSki->character][7]) {
        SetRiderAnim(playerId, ANIM_REGULAR, 0, 0, 0.1f);
        jetSki->setRiderStateFunc(jetSki, 0);
    } else if (frame >= lbl_802BCD20[jetSki->character][6] && jetSki->hullStationFactorsModifiedMaybe) {
        for (point = &jetSki->hullPoints[11], factor = &jetSki->baseStationFactorsMaybe[11];
             point >= jetSki->hullPoints; point--, factor--) {
            point->stationFactorMaybe = *factor;
        }
        jetSki->hullStationFactorsModifiedMaybe = 0;
    }
    if (!jetSki->getUpStruggleFlagMaybe) {
        if ((jetSki->input.pressed | jetSki->input.released) & PAD_BUTTON_A) {
            jetSki->animFrame = frame + 1;
        } else {
            jetSki->animFrame = frame;
        }
    } else {
        jetSki->animFrame = frame;
    }
}

// TODO: nonmatching (4 lines), the same RIDER_ANIM_LAST_FRAME register difference as in wrRiderPlayer.c: the
// original writes the ternary back into anim's register, where ours copies anim first (mr).
void RiderChampIntroAnimFrameCpu(JetSki* jetSki, s32 playerId, s32 frame) {
    s32 skeleton;
    RiderAnim anim;

    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    jetSki->animFrame = frame;
    if (frame == lbl_802BCD20[jetSki->character][19] && jetSki->nextAnim < 0) {
        if (-jetSki->nextAnim < 1) {
            jetSki->nextAnim--;
        } else {
            jetSki->nextAnim = ANIM_GET_UP_FAST;
        }
        jetSki->animFrame = 0;
        return;
    }
    anim = jetSki->anim;
    if (jetSki->animFrame >= RIDER_ANIM_LAST_FRAME(skeleton, anim) || RaceControlModeMaybe == 3) {
        SetRiderAnim(playerId, ANIM_GET_UP_FAST, lbl_802BCD20[jetSki->character][6], 0, 1.0f);
        jetSki->setRiderStateFunc(jetSki, 5);
    }
}

// TODO: nonmatching (4 lines), the same RIDER_ANIM_LAST_FRAME register difference as in wrRiderPlayer.c: the
// original writes the ternary back into anim's register, where ours copies anim first (mr).
void RiderOvertakeWaveAnimFrameCpu(JetSki* jetSki, s32 playerId, s32 frame) {
    s32 skeleton;
    RiderAnim anim;

    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    jetSki->animFrame = frame;
    anim = jetSki->anim;
    if (jetSki->animFrame >= RIDER_ANIM_LAST_FRAME(skeleton, anim)) {
        jetSki->overtakeWaveState = 0;
    }
    if (jetSki->sideSlipMaybe > lbl_80692FD0 || jetSki->sideSlipMaybe < -lbl_80692FD0 ||
        jetSki->numSubmergedHullPoints <= 0) {
        SetRiderAnim(playerId, ANIM_REGULAR, 0, 0, 0.2f);
        jetSki->setRiderStateFunc(jetSki, 0);
    }
}

// TODO: nonmatching (4 lines), the same RIDER_ANIM_LAST_FRAME register difference as in wrRiderPlayer.c: the
// original writes the ternary back into anim's register, where ours copies anim first (mr).
void RiderDodgeAnimFrameCpu(JetSki* jetSki, s32 playerId, s32 frame) {
    s32 skeleton;
    RiderAnim anim;

    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    jetSki->animFrame = frame;
    anim = jetSki->anim;
    if (jetSki->animFrame >= RIDER_ANIM_LAST_FRAME(skeleton, anim)) {
        jetSki->dodgeAnimState = 0;
    }
    if (jetSki->sideSlipMaybe > lbl_80692FD4 || jetSki->sideSlipMaybe < -lbl_80692FD4 ||
        jetSki->numSubmergedHullPoints <= 0) {
        SetRiderAnim(playerId, ANIM_REGULAR, 0, 0, 0.2f);
        jetSki->setRiderStateFunc(jetSki, 0);
    }
}
