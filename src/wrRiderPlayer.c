#include <dolphin.h>
#include <placeholder.h>
#include <wr/gamekind.h>
#include <wr/jetski.h>
#include <wr/racecontext.h>
#include <wr/rideranim.h>
#include <wr/wrAnim.h>
#include <wr/wrRaceLogic.h>
#include <wr/wrRainDroplets.h>
#include <wr/wrRider.h>

// The rider state machine of the human players: riding, the start pose, falling off, crashing, getting
// back on, and the animations played in each state.

extern RaceContext RaceContexts[];
extern s32 NextGameState;

extern s16 GameKind_80690fe6;
extern s16 RaceControlModeMaybe;
extern s16 CurrentWaterLevel;
extern u32 GameStateFrameCounter;
extern s32 NewLapRecordThisFrame;
extern s16 IsStuntMode;
extern s32 (*GetWaveHeightAt)(s32 x, s32 z);
extern f32 ImpactThresholdsYellowRedBuoysAndBreakables[];
extern f32 ImpactThresholdsCourseOutBuoys[];
extern f32 ImpactThresholdsOtherJetSkis[];
extern f32 ImpactThresholdsWalls[];
extern f32 ImpactThresholdsRampsMaybe[];
extern f32 ImpactThresholdsCourseGroundMaybe[];
extern const u32 NoCrashFramesAfterImpactMaybe;
extern s16* lbl_802BCD10[4]; // the frame lists of ANIM_UNUSED_26 to ANIM_UNUSED_29
extern u16 lbl_802BCD20[8][21]; // the animation event frames, for [character]
extern f32 lbl_802BCA00[2][8];
extern f32 lbl_802BCA40[8];
extern const f32 lbl_8016F790[8];
extern const s16 lbl_8016F8D0[8];
extern const f32 lbl_80171C68[16][8];
extern const f32 lbl_80171CE8[2][8];
extern const f32 lbl_80171D28[7][8];
extern s32 lbl_805B0F00[8];
extern s16 lbl_80690868;
extern s16 lbl_8069086A;
extern s16 lbl_8069086C;
extern s16 lbl_8069086E;
extern s16 lbl_80690870[4];
extern const f32 lbl_80692FA8;
extern const s32 lbl_80692FAC;
extern const s32 lbl_80692FB0;
extern const s32 lbl_80692FB4;
extern const f32 lbl_80692FBC;
extern const f32 lbl_80692FCC;
extern const f32 lbl_80692FD0;
extern const f32 lbl_80692FD4;
extern const f32 lbl_8069365C;

void InitRiderStatePlayer(JetSki* jetSki, s32 playerId);
void SetRiderStatePlayer(JetSki* jetSki, s32 state);
void RiderUpdateNormal(JetSki* jetSki, s32 playerId);
void RiderUpdateStartPoseMaybe(JetSki* jetSki, s32 playerId);
void RiderUpdateDive(JetSki* jetSki, s32 playerId);
void RiderUpdateCapsized(JetSki* jetSki, s32 playerId);
void RiderUpdateFallen(JetSki* jetSki, s32 playerId);
void RiderUpdateCrash(JetSki* jetSki, s32 playerId);
void RiderUpdateHangingMaybe(JetSki* jetSki, s32 playerId);
void RiderUpdateRetireMaybe(JetSki* jetSki, s32 playerId);
void RiderStartPoseAnimFrame(JetSki* jetSki, s32 playerId, s32 frame);
void RiderIdleAnimFrame(JetSki* jetSki, s32 playerId, s32 frame);
void RiderStuntAnimFrame(JetSki* jetSki, s32 playerId, s32 frame);
void RiderGetUpAnimFrame(JetSki* jetSki, s32 playerId, s32 frame);
void RiderLoopingAnimFrame(JetSki* jetSki, s32 playerId, s32 frame);
void RiderHeelClickerAnimFrame(JetSki* jetSki, s32 playerId, s32 frame);
void RiderOvertakeWaveAnimFrame(JetSki* jetSki, s32 playerId, s32 frame);
void RiderDodgeAnimFrame(JetSki* jetSki, s32 playerId, s32 frame);
void RiderChampIntroAnimFrameMaybe_80076220(JetSki* jetSki, s32 playerId, s32 frame);

// The jetski touches neither the water, the ground nor a ramp
#define IS_AIRBORNE(jetSki)                                                                                                ((jetSki)->numSubmergedHullPoints <= 0 && (jetSki)->impactMagWithCourseGround == 0.0f &&                               (jetSki)->impactMagWithRamps == 0.0f)

// TODO: frame-only, the original frame is 8 bytes bigger (an inline helper?).
void InitRiderStatePlayer(JetSki* jetSki, s32 playerId) {
    lbl_805B0F00[playerId] = 8;
    jetSki->setRiderStateFunc = SetRiderStatePlayer;
    if (GameKind.kind == 0) {
        SetRiderAnim(playerId, ANIM_WAVE_CROWD, lbl_802BCD20[jetSki->character][18], 0, 1.0f);
        jetSki->setRiderStateFunc(jetSki, 18);
    } else if (!jetSki->dolphinMode) {
        SetRiderAnim(playerId, ANIM_GET_UP_FAST, lbl_802BCD20[jetSki->character][6], 0, 1.0f);
        jetSki->setRiderStateFunc(jetSki, 5);
    } else {
        SetRiderAnim(playerId, ANIM_REGULAR, 0, 0, 1.0f);
        jetSki->setRiderStateFunc(jetSki, 0);
    }
}

void SetRiderStatePlayer(JetSki* jetSki, s32 state) {
    switch (state) {
    case 0:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = RiderUpdateNormal;
        jetSki->riderStateAnimFrameFunc = NULL;
        break;
    case 5:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = RiderUpdateStartPoseMaybe;
        jetSki->riderStateAnimFrameFunc = RiderStartPoseAnimFrame;
        break;
    case 6:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = NULL;
        jetSki->riderStateAnimFrameFunc = RiderIdleAnimFrame;
        break;
    case 1:
    case 17:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = NULL;
        jetSki->riderStateAnimFrameFunc = RiderGetUpAnimFrame;
        break;
    case 3:
    case 10:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = RiderUpdateCrash;
        break;
    case 11:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = RiderUpdateHangingMaybe;
        jetSki->riderStateAnimFrameFunc = NULL;
        break;
    case 2:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = RiderUpdateCapsized;
        jetSki->riderStateAnimFrameFunc = NULL;
        break;
    case 9:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = RiderUpdateFallen;
        jetSki->riderStateAnimFrameFunc = NULL;
        break;
    case 7:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = RiderUpdateDive;
        jetSki->riderStateAnimFrameFunc = NULL;
        break;
    case 8:
        jetSki->stuntHoldBonusTimer = jetSki->stuntHoldBonusCount = 0;
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = NULL;
        jetSki->riderStateAnimFrameFunc = RiderStuntAnimFrame;
        break;
    case 12:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = RiderUpdateRetireMaybe;
        jetSki->riderStateAnimFrameFunc = NULL;
        break;
    case 13:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = NULL;
        jetSki->riderStateAnimFrameFunc = RiderLoopingAnimFrame;
        break;
    case 14:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = NULL;
        jetSki->riderStateAnimFrameFunc = RiderHeelClickerAnimFrame;
        break;
    case 15:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = NULL;
        jetSki->riderStateAnimFrameFunc = RiderOvertakeWaveAnimFrame;
        break;
    case 16:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = NULL;
        jetSki->riderStateAnimFrameFunc = RiderDodgeAnimFrame;
        break;
    case 18:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = NULL;
        jetSki->riderStateAnimFrameFunc = RiderChampIntroAnimFrameMaybe_80076220;
        break;
    case 4:
    default:
        jetSki->riderState = 4;
        jetSki->riderStateUpdateFunc = NULL;
        jetSki->riderStateAnimFrameFunc = NULL;
        break;
    }
}

void RiderUpdateDive(JetSki* jetSki, s32 playerId) {
    volatile s8 done;

    if (done = (!jetSki->diveState || RaceContexts[playerId].raceFinished) || RaceContexts[playerId].retireStatus) {
        SetRiderAnim(playerId, ANIM_REGULAR, 0, 0, 0.1f);
        jetSki->setRiderStateFunc(jetSki, 0);
        jetSki->int_0xde8 = -1;
    }
}

// TODO: frame-only, the original frame is 8 bytes bigger (an inline helper?).
void RiderUpdateCapsized(JetSki* jetSki, s32 playerId) {
    RiderJoint* joint;

    if (jetSki->capsizeTimerMaybe != 0 && --jetSki->capsizeTimerMaybe == 0) {
        AddTurboMeter(playerId, 0);
        SetRiderAnim(playerId, ANIM_FALLEN, 0, 0, 1.0f);
        jetSki->setRiderStateFunc(jetSki, 9);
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

// TODO: frame-only, the original frame is 8 bytes bigger (an inline helper?).
void RiderUpdateHangingMaybe(JetSki* jetSki, s32 playerId) {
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

void RiderUpdateRetireMaybe(JetSki* jetSki, s32 playerId) {
    s32 skeleton;
    RiderAnim anim;

    anim = jetSki->anim;
    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    if (anim == ANIM_RETIRE && jetSki->animFrame == lbl_802BCD20[jetSki->character][17]) {
        PlayRetireSplashEffect(playerId, 1.0f);
    }
    anim = jetSki->anim;
    if (anim == ANIM_RETIRE && jetSki->animFrame >= RIDER_ANIM_LAST_FRAME(skeleton, anim) - 2) {
        jetSki->getUpHoldTimerMaybe = -1;
    }
}

void RiderStartPoseAnimFrame(JetSki* jetSki, s32 playerId, s32 frame) {
    if (RaceControlModeMaybe == 2 || RaceControlModeMaybe == 3) {
        jetSki->animFrame = frame;
    }
}

void RiderIdleAnimFrame(JetSki* jetSki, s32 playerId, s32 frame) {
    if (jetSki->input.held || jetSki->input.stickX > 12 || jetSki->input.stickX < -12 || jetSki->input.stickY > 12 ||
        jetSki->input.stickY < -12) {
        SetRiderAnim(playerId, ANIM_REGULAR, 0, 0, 0.2f);
        jetSki->setRiderStateFunc(jetSki, 0);
    }
    jetSki->animFrame = frame;
}

void RiderLoopingAnimFrame(JetSki* jetSki, s32 playerId, s32 frame) {
    s16* list;
    s32 i;

    jetSki->animFrame = frame;
    list = lbl_802BCD10[jetSki->anim - ANIM_UNUSED_26];
    for (i = 1; list[i] != 0; i += 3) {
        if (jetSki->animFrame == list[i + 1]) {
            if (++jetSki->animLoopRepeatCount == list[i + 2]) {
                jetSki->animLoopRepeatCount = 0;
            } else {
                jetSki->animFrame = list[i] - 1;
            }
            return;
        }
    }
}

void RiderHeelClickerAnimFrame(JetSki* jetSki, s32 playerId, s32 frame) {
    RiderAnim anim;
    s32 skeleton;

    anim = jetSki->anim;
    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    switch (anim) {
    case ANIM_HEEL_CLICKER:
        AwardStuntTurboMaybe(jetSki, playerId, anim, frame);
        jetSki->animFrame = frame;
        anim = jetSki->anim;
        if (jetSki->animFrame >= RIDER_ANIM_LAST_FRAME(skeleton, anim)) {
            jetSki->capsizeTimerMaybe = 0;
        }
        break;
    }
}

// TODO: nonmatching, the original writes the RIDER_ANIM_LAST_FRAME ternary back into anim's register, where ours
// copies anim first (mr). It matches when anim has an earlier definition (RiderHeelClickerAnimFrame, RiderUpdateRetireMaybe).
void RiderOvertakeWaveAnimFrame(JetSki* jetSki, s32 playerId, s32 frame) {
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

// TODO: nonmatching, the original writes the RIDER_ANIM_LAST_FRAME ternary back into anim's register, where ours
// copies anim first (mr). It matches when anim has an earlier definition (RiderHeelClickerAnimFrame, RiderUpdateRetireMaybe).
void RiderDodgeAnimFrame(JetSki* jetSki, s32 playerId, s32 frame) {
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

// TODO: nonmatching, the original writes the RIDER_ANIM_LAST_FRAME ternary back into anim's register, where ours
// copies anim first (mr). It matches when anim has an earlier definition (RiderHeelClickerAnimFrame, RiderUpdateRetireMaybe).
void RiderChampIntroAnimFrameMaybe_80076220(JetSki* jetSki, s32 playerId, s32 frame) {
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
        if (!jetSki->dolphinMode) {
            SetRiderAnim(playerId, ANIM_GET_UP_FAST, lbl_802BCD20[jetSki->character][6], 0, 1.0f);
            jetSki->setRiderStateFunc(jetSki, 5);
        } else {
            SetRiderAnim(playerId, ANIM_REGULAR, 0, 0, 1.0f);
            jetSki->setRiderStateFunc(jetSki, 0);
        }
    }
}

void RiderUpdateStartPoseMaybe(JetSki* jetSki, s32 playerId) {
    volatile s32 hitByJetSki;
    s32 c;

    c = jetSki->committedCharacter;
    hitByJetSki = (jetSki->impactMagWithOtherJetSki > ImpactThresholdsOtherJetSkis[c] &&
                   jetSki->frameNumOnJetSki > NoCrashFramesAfterImpactMaybe) &&
                  UNITS_TO_KMH(jetSki->curSpeed) > lbl_8069365C;
    if (jetSki->requestedAnimMaybe >= 0 && jetSki->getUpHoldTimerMaybe >= 0) {
        if (jetSki->getUpHoldTimerMaybe == 0) {
            SetRiderAnim(playerId, jetSki->requestedAnimMaybe, 1, 1, 0.1f);
            jetSki->setRiderStateFunc(jetSki, 12);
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
        hitByJetSki) {
        if (jetSki->anim != ANIM_GET_UP_FAST && jetSki->anim != ANIM_GET_UP_STRUGGLE && jetSki->anim != ANIM_HOLD_ON) {
            StartFallMaybe(jetSki);
            jetSki->crashPendingMaybe = 1;
            jetSki->setRiderStateFunc(jetSki, 10);
        }
    }
}

void RiderUpdateFallen(JetSki* jetSki, s32 playerId) {
    volatile s8 canGetUp;
    RiderAnim anim;
    RiderJoint* joint;
    HullPoint* point;
    f32* factor;

    if (jetSki->fallenRecoveryCounter >= 210) {
        if (!RaceContexts[playerId].retireStatus) {
            RaceContexts[playerId].retireStatus = 4;
            jetSki->getUpHoldTimerMaybe = 180;
        } else {
            jetSki->getUpHoldTimerMaybe--;
        }
    } else if (jetSki->fallenRecoveryCounter < 0) {
        if (jetSki->riderJoints[4].pos.y < CurrentWaterLevel) {
            jetSki->fallenRecoveryCounter = 0;
        }
    } else {
        if ((jetSki->input.pressed | jetSki->input.released) & PAD_BUTTON_A) {
            jetSki->fallenRecoveryCounter += lbl_8016F8D0[jetSki->character];
        } else {
            jetSki->fallenRecoveryCounter++;
        }
        if (canGetUp = jetSki->upDir.y > 0.8f &&
                       (((jetSki->fallenRecoveryCounter >= lbl_8069086E && jetSki->numSubmergedHullPoints >= 8) &&
                         jetSki->curSpeed < KMH_TO_UNITS(15.0f)) ||
                        jetSki->fallenRecoveryCounter >= lbl_80690870[0])) {
            for (joint = &jetSki->riderJoints[20]; joint >= jetSki->riderJoints; joint--) {
                joint->delta.x = joint->delta.y = joint->delta.z = 0.0f;
            }
            if (jetSki->getUpStruggleFlagMaybe == 2) {
                anim = ANIM_GET_UP_STRUGGLE;
                jetSki->setRiderStateFunc(jetSki, 17);
            } else {
                anim = ANIM_GET_UP_FAST;
                jetSki->setRiderStateFunc(jetSki, 1);
            }
            jetSki->getUpStruggleFlagMaybe = 0;
            if (!SetRiderAnim(playerId, anim, 0, 0, 1.0f)) {
                jetSki->fallenRecoveryCounter = -1;
            }
            if (jetSki->hitOtherJetSkiMaybe) {
                jetSki->hitOtherJetSkiMaybe = 0;
            }
            if (jetSki->hullStationFactorsModifiedMaybe) {
                for (point = &jetSki->hullPoints[11], factor = &jetSki->baseStationFactorsMaybe[11];
                     point >= jetSki->hullPoints; point--, factor--) {
                    point->stationFactorMaybe = *factor;
                }
                jetSki->hullStationFactorsModifiedMaybe = 0;
            }
        }
    }
}

// TODO: frame-only, the original frame is 8 bytes bigger (an inline helper?).
void RiderUpdateCrash(JetSki* jetSki, s32 playerId) {
    HullPoint* point;
    RiderJoint* joint;
    f32 dot;
    f32 upright;

    if (jetSki->crashPendingMaybe) {
        jetSki->speedLurchPhaseMaybe = 0;
        jetSki->lookAtRacerTimer = 0;
        jetSki->lookAtRacerState = 0;
        jetSki->dodgeAnimState = 0;
        jetSki->overtakeWaveState = 0;
        if (jetSki->upDir.y < 0.0f) {
            jetSki->crashPendingMaybe = 0;
            jetSki->capsizeTimerMaybe = 5;
            jetSki->setRiderStateFunc(jetSki, 2);
            if (!jetSki->hullStationFactorsModifiedMaybe) {
                for (point = &jetSki->hullPoints[11]; point >= jetSki->hullPoints; point--) {
                    point->stationFactorMaybe = 0.999f;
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
        } else if (--jetSki->crashPendingMaybe == 0 || jetSki->diveState) {
            SetRiderAnim(playerId, ANIM_HOLD_ON, 0, 1, 1.0f);
            jetSki->setRiderStateFunc(jetSki, 11);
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
            jetSki->crashPendingMaybe = 0;
            jetSki->hitOtherJetSkiMaybe = 0;
        } else {
            upright = lbl_802BCA00[0][jetSki->character];
            if (jetSki->upDir.y > upright + (1.0f - upright) * lbl_80171C68[0][jetSki->committedCharacter]) {
                jetSki->fallOntoGroundMaybe = 0;
                jetSki->crashPendingMaybe = 0;
                jetSki->hitOtherJetSkiMaybe = 0;
                SetRiderAnim(playerId, ANIM_REGULAR, 0, 0, 0.1f);
                jetSki->setRiderStateFunc(jetSki, 0);
            }
        }
    }
}

void RiderGetUpAnimFrame(JetSki* jetSki, s32 playerId, s32 frame) {
    volatile s8 done;
    s32 state;
    int i;
    HullPoint* point;
    f32* factor;

    state = jetSki->riderState;
    if (done = (state == 17 && frame >= lbl_802BCD20[jetSki->character][9]) ||
               (state == 1 && frame >= lbl_802BCD20[jetSki->character][7])) {
        SetRiderAnim(playerId, ANIM_REGULAR, 0, 0, 0.05f);
        jetSki->setRiderStateFunc(jetSki, 0);
        jetSki->fallenRecoveryCounter = -1;
        return;
    }
    if (done = (state == 17 && frame >= lbl_802BCD20[jetSki->character][8]) ||
               (state == 1 && frame >= lbl_802BCD20[jetSki->character][6]) ||
               (!(jetSki->input.stickX <= 12 && jetSki->input.stickX >= -12) && !(jetSki->input.held & PAD_BUTTON_A))) {
        jetSki->sideSlipAvg.writeIdx = 0;
        jetSki->sideSlipAvg.avg = 0.0f;
        for (i = 0; i < 30; i++) {
            jetSki->sideSlipAvg.samples[i] = 0.0f;
        }
        if (jetSki->hullStationFactorsModifiedMaybe) {
            for (point = &jetSki->hullPoints[11], factor = &jetSki->baseStationFactorsMaybe[11];
                 point >= jetSki->hullPoints; point--, factor--) {
                point->stationFactorMaybe = *factor;
            }
            jetSki->hullStationFactorsModifiedMaybe = 0;
        }
    }
    if ((jetSki->input.pressed | jetSki->input.released) & PAD_BUTTON_A) {
        jetSki->fallenRecoveryCounter = lbl_8016F8D0[jetSki->character];
    }
    jetSki->animFrame = frame;
    if ((jetSki->anim == ANIM_GET_UP_FAST && jetSki->animFrame < lbl_802BCD20[jetSki->character][6]) ||
        (jetSki->anim == ANIM_GET_UP_STRUGGLE && jetSki->animFrame < lbl_802BCD20[jetSki->character][8])) {
        if (jetSki->fallenRecoveryCounter > 0) {
            jetSki->animFrame++;
            jetSki->fallenRecoveryCounter--;
        } else {
            jetSki->fallenRecoveryCounter *= -1;
        }
    }
    jetSki->speedLurchPhaseMaybe = 0;
}

// TODO: nonmatching (21 lines), the original writes the RIDER_ANIM_LAST_FRAME ternary back into anim's register, where ours
// copies anim first (mr). It matches when anim has an earlier definition (RiderHeelClickerAnimFrame, RiderUpdateRetireMaybe).
void RiderStuntAnimFrame(JetSki* jetSki, s32 playerId, s32 frame) {
    volatile s32 hold;
    s32 skeleton;
    RiderAnim anim;
    RiderJoint* joint;

    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    AwardStuntTurboMaybe(jetSki, playerId, jetSki->anim, frame);
    anim = jetSki->anim;
    if (frame >= RIDER_ANIM_LAST_FRAME(skeleton, anim) - 1) {
        jetSki->crouchFrames = 0;
        jetSki->crouchBlend = 0.0f;
    }
    anim = jetSki->anim;
    if (anim == ANIM_STANDING) {
        if (frame == lbl_802BCD20[jetSki->character][10]) {
            jetSki->animFrame = frame;
            for (joint = &jetSki->riderJoints[20]; joint >= jetSki->riderJoints; joint--) {
                joint->mode = 1;
            }
            jetSki->simulateHandlebar = TRUE;
            jetSki->riderJoints[8].mode = 2;
            jetSki->riderJoints[16].mode = 3;
            jetSki->riderJoints[20].mode = 0;
            jetSki->riderJoints[19].mode = 0;
            jetSki->riderJoints[12].mode = 0;
            jetSki->riderJoints[11].mode = 0;
            jetSki->riderJoints[7].mode = 0;
            jetSki->riderJoints[15].mode = 0;
        } else if (frame == lbl_802BCD20[jetSki->character][10] + 1) {
            if (RaceContexts[playerId].raceFinished || RaceContexts[playerId].retireStatus) {
                jetSki->animFrame = frame;
            } else if (jetSki->input.stickY < 35) {
                jetSki->simulateHandlebar = FALSE;
                for (joint = &jetSki->riderJoints[20]; joint >= jetSki->riderJoints; joint--) {
                    joint->mode = 0;
                }
                if (jetSki->input.stickY < -35) {
                    jetSki->animFrame = lbl_802BCD20[jetSki->character][12];
                    AddTurboMeter(playerId, 3);
                } else {
                    jetSki->animFrame = frame;
                }
            }
        } else {
            jetSki->animFrame = frame;
        }
    } else if (anim == ANIM_BACKWARDS) {
        if (frame == lbl_802BCD20[jetSki->character][3]) {
            if (jetSki->stickDirPrevMask & 4) {
                jetSki->animFrame = frame;
            } else {
                jetSki->animFrame = lbl_802BCD20[jetSki->character][5] + 1;
            }
        } else if (frame == lbl_802BCD20[jetSki->character][4] + 1) {
            if (jetSki->input.stickY > -35 || RaceContexts[playerId].raceFinished ||
                RaceContexts[playerId].retireStatus) {
                jetSki->animFrame = frame;
            }
        } else {
            jetSki->animFrame = frame;
        }
    } else if (anim == ANIM_HANDSTAND) {
        if (frame == lbl_802BCD20[jetSki->character][1]) {
            jetSki->animFrame = frame;
        } else if (frame == lbl_802BCD20[jetSki->character][1] + 1) {
            if (jetSki->input.stickY < 35 || RaceContexts[playerId].raceFinished ||
                RaceContexts[playerId].retireStatus) {
                jetSki->animFrame = frame;
            }
        } else {
            jetSki->animFrame = frame;
        }
    } else if (anim == ANIM_COWBOY) {
        hold = ((frame == lbl_802BCD20[jetSki->character][14] + 1 && jetSki->input.stickY > 35) &&
                !RaceContexts[playerId].raceFinished) &&
               !RaceContexts[playerId].retireStatus;
        if (hold) {
            jetSki->animFrame = frame - 1;
        } else {
            jetSki->animFrame = frame;
        }
    } else if (anim == ANIM_FLIP_SUB) {
        hold = ((frame == lbl_802BCD20[jetSki->character][16] + 1 && jetSki->input.stickY < -35) &&
                !RaceContexts[playerId].raceFinished) &&
               !RaceContexts[playerId].retireStatus;
        if (hold) {
            jetSki->animFrame = frame - 1;
        } else {
            jetSki->animFrame = frame;
        }
    } else if (anim == ANIM_BULLET) {
        hold = ((frame == lbl_802BCD20[jetSki->character][15] + 1 && jetSki->input.stickY > 35) &&
                !RaceContexts[playerId].raceFinished) &&
               !RaceContexts[playerId].retireStatus;
        if (hold) {
            jetSki->animFrame = frame - 1;
        } else {
            jetSki->animFrame = frame;
        }
    } else if (hold = anim == ANIM_HEEL_CLICKER || anim == ANIM_SUPERMAN || anim == ANIM_LEFT_CANCAN ||
               anim == ANIM_RIGHT_CANCAN || anim == ANIM_NACNAC) {
        jetSki->animFrame = frame;
        anim = jetSki->anim;
        if (jetSki->animFrame >= RIDER_ANIM_LAST_FRAME(skeleton, anim)) {
            jetSki->capsizeTimerMaybe = 0;
        }
    } else if (anim == ANIM_CELEBRATE_SMALL) {
        jetSki->animFrame = frame;
        anim = jetSki->anim;
        if (jetSki->animFrame >= RIDER_ANIM_LAST_FRAME(skeleton, anim)) {
            jetSki->capsizeTimerMaybe = 0;
        }
        if (jetSki->sideSlipMaybe > lbl_80692FCC || (jetSki->sideSlipMaybe < -lbl_80692FCC && frame > 7)) {
            SetRiderAnim(playerId, ANIM_REGULAR, 0, 0, 0.2f);
            jetSki->setRiderStateFunc(jetSki, 0);
        }
    }
}

// The jetski is high enough above the water, fast enough and rising, for a trick in the air
#define CAN_START_AIR_TRICK(jetSki)                                                                                    \
    (((jetSki)->int_0xde8 < 0 && (jetSki)->field142_0xe8c < 0) &&                                                      \
     (((jetSki)->numSubmergedHullPoints <= 0 && (jetSki)->impactMagWithCourseGround == 0.0f) &&                        \
      ((jetSki)->position.y >                                                                                          \
           CurrentWaterLevel + (GetWaveHeightAt((jetSki)->position.x, (jetSki)->position.z) + lbl_80692FB0) ||         \
       (jetSki)->onRampMaybe) &&                                                                                       \
      ((jetSki)->curSpeed > lbl_80692FB4 && (jetSki)->velocity.y > lbl_80692FA8) &&                                    \
      (jetSki)->numFramesInAir >= lbl_80692FAC))

#define FRAMES_SINCE(frame) (GameStateFrameCounter - (frame))

static inline void StartTrick(JetSki* jetSki, s32 playerId, RiderAnim anim, f32 blendStep) {
    jetSki->someCommandMaybe_0xedc = 0;
    if (!jetSki->dolphinMode && RaceControlModeMaybe == 3) {
        SetRiderAnim(playerId, anim, 1, 1, blendStep);
        jetSki->setRiderStateFunc(jetSki, 8);
    }
}

// TODO: nonmatching, first pass (152 wrong lines). Not checked yet: the StartTrick inline, the branchless
// FRAMES_SINCE compares in the Superman condition, the frame.
void RiderUpdateNormal(JetSki* jetSki, s32 playerId) {
    volatile s8 flag;
    volatile s8 hitByJetSki;
    s16 trickState;
    s32 c;
    RiderAnim anim;
    u16 held;
    s16 command;

    trickState = jetSki->trickState;
    c = jetSki->committedCharacter;
    if (flag = ((trickState == 4 || trickState == 3) &&
                ((IsStuntMode && jetSki->upDir.y < -0.5f) || jetSki->upDir.y < -0.9f)) ||
               (trickState == 5 && jetSki->upDir.y < 0.1f) || trickState == 11) {
        jetSki->trickLandCelebrateStateMaybe = 1;
    } else if (trickState == 0 && jetSki->trickLandCelebrateStateMaybe == 1) {
        jetSki->trickLandCelebrateStateMaybe = 2;
    } else if (jetSki->trickLandCelebrateStateMaybe == 2) {
        if (IsStuntMode || NextGameState == 14) {
            if (jetSki->landingCountdownMaybe == 0) {
                jetSki->trickLandCelebrateStateMaybe = 0;
            }
        } else {
            jetSki->trickLandCelebrateStateMaybe = 0;
        }
    }
    if (!IsStuntMode &&
        (jetSki->trickLandCelebrateStateMaybe == 2 || (GameKind_80690fe6 == 1 && NewLapRecordThisFrame))) {
        if (!jetSki->dolphinMode && RaceControlModeMaybe == 3 && !RaceContexts[playerId].retireStatus &&
            !RaceContexts[playerId].raceFinished) {
            SetRiderAnim(playerId, ANIM_CELEBRATE_SMALL, 1, 1, 0.1f);
            jetSki->setRiderStateFunc(jetSki, 8);
        }
        return;
    }
    anim = jetSki->anim;
    if (anim != ANIM_REGULAR || jetSki->animBlendFactor != 0.0f) {
        return;
    }
    hitByJetSki = (jetSki->impactMagWithOtherJetSki > ImpactThresholdsOtherJetSkis[c] &&
                   jetSki->frameNumOnJetSki > NoCrashFramesAfterImpactMaybe) &&
                  UNITS_TO_KMH(jetSki->curSpeed) > lbl_8069365C;
    if (jetSki->requestedAnimMaybe >= 0 && jetSki->getUpHoldTimerMaybe >= 0) {
        if (jetSki->getUpHoldTimerMaybe == 0) {
            SetRiderAnim(playerId, jetSki->requestedAnimMaybe, 1, 1, 0.1f);
            jetSki->setRiderStateFunc(jetSki, 12);
        } else {
            jetSki->getUpHoldTimerMaybe--;
        }
        return;
    }
    if (((flag = (jetSki->avgSpeed > KMH_TO_UNITS(30.0f) && !RaceContexts[playerId].raceFinished) &&
                 (jetSki->impactMagWithBuoys > ImpactThresholdsYellowRedBuoysAndBreakables[c] ||
                  jetSki->impactMagWithBreakables > ImpactThresholdsYellowRedBuoysAndBreakables[c] ||
                  jetSki->impactMagWithCourseOutBuoys > ImpactThresholdsCourseOutBuoys[c] ||
                  jetSki->impactMagWithWallsMaybe > ImpactThresholdsWalls[c] ||
                  jetSki->impactMagWithCourseGround > ImpactThresholdsCourseGroundMaybe[c] ||
                  jetSki->impactMagWithRamps > ImpactThresholdsRampsMaybe[c])) ||
         hitByJetSki) &&
        anim != ANIM_GET_UP_FAST && anim != ANIM_GET_UP_STRUGGLE && anim != ANIM_HOLD_ON && !jetSki->dolphinMode) {
        StartFallMaybe(jetSki);
        jetSki->crashPendingMaybe = 1;
        jetSki->setRiderStateFunc(jetSki, 10);
        return;
    }
    if ((flag = ((jetSki->curSpeed > KMH_TO_UNITS(40.0f) && !RaceContexts[playerId].raceFinished) &&
                 jetSki->impactMagWithBuoys > ImpactThresholdsYellowRedBuoysAndBreakables[c]) ||
                (jetSki->isWet && jetSki->upDir.y < lbl_80171C68[0][c]) ||
                ((!IS_AIRBORNE(jetSki) &&
                  ((jetSki->input.held & PAD_TRIGGER_L) || (jetSki->input.held & PAD_TRIGGER_R))) &&
                 jetSki->upDir.y < lbl_8016F790[c])) &&
        anim != ANIM_GET_UP_FAST && anim != ANIM_GET_UP_STRUGGLE && anim != ANIM_HOLD_ON && !jetSki->dolphinMode) {
        jetSki->crashPendingMaybe = 26;
        jetSki->setRiderStateFunc(jetSki, 10);
        if (!jetSki->hitOtherJetSkiMaybe) {
            jetSki->hitOtherJetSkiMaybe = 2;
        }
        return;
    }
    if (jetSki->diveState == 3) {
        SetRiderAnim(playerId, ANIM_33, 0, 0, 0.1f);
        jetSki->setRiderStateFunc(jetSki, 7);
        return;
    }
    held = jetSki->input.held;
    if ((!(held & PAD_BUTTON_B) && !(held & PAD_BUTTON_A) && jetSki->input.stickY >= 70 && !(held & PAD_TRIGGER_L) &&
         !(held & PAD_TRIGGER_R) && FRAMES_SINCE(jetSki->lastFrameDownWithoutA) < lbl_8069086C &&
         !jetSki->hardStickInput) ||
        (command = jetSki->someCommandMaybe_0xedc) == 1) {
        StartTrick(jetSki, playerId, ANIM_HANDSTAND, 0.1f);
    } else if (jetSki->stickCircleCountCCW >= lbl_8069086A && (held & PAD_BUTTON_B) &&
               jetSki->numSubmergedHullPoints > 0 && jetSki->crouchFrames == 15) {
        StartTrick(jetSki, playerId, ANIM_COWBOY, 0.1f);
    } else if (jetSki->stickCircleCountCW >= lbl_80690868 && (held & PAD_BUTTON_B) &&
               jetSki->numSubmergedHullPoints > 0 && jetSki->crouchFrames == 15) {
        StartTrick(jetSki, playerId, ANIM_FLIP_SUB, 0.1f);
    } else if (jetSki->crouchFrames == 15 && (held & PAD_BUTTON_B) && jetSki->numSubmergedHullPoints > 0 &&
               jetSki->input.stickX <= 12 && jetSki->input.stickX >= -12 && jetSki->input.stickY >= 60 &&
               FRAMES_SINCE(jetSki->lastFrameDown) < lbl_8069086C) {
        StartTrick(jetSki, playerId, ANIM_BULLET, 0.1f);
    } else if ((jetSki->stickCircleCountCW >= lbl_80690868 && !(held & PAD_BUTTON_A) && !(held & PAD_BUTTON_B)) ||
               command == 2) {
        StartTrick(jetSki, playerId, ANIM_BACKWARDS, 0.1f);
    } else if ((jetSki->stickCircleCountCCW >= lbl_8069086A && !(held & PAD_BUTTON_B) && !(held & PAD_BUTTON_A)) ||
               command == 9) {
        StartTrick(jetSki, playerId, ANIM_STANDING, 0.1f);
    } else if (CAN_START_AIR_TRICK(jetSki) && (jetSki->input.held & PAD_BUTTON_B) &&
               jetSki->stickCircleCountCCW >= lbl_8069086A) {
        StartTrick(jetSki, playerId, ANIM_HEEL_CLICKER, 0.35f);
    } else if (CAN_START_AIR_TRICK(jetSki) && (jetSki->input.held & PAD_BUTTON_B) &&
               jetSki->stickCircleCountCW >= lbl_80690868) {
        StartTrick(jetSki, playerId, ANIM_NACNAC, 0.35f);
    } else if (flag = CAN_START_AIR_TRICK(jetSki) && FRAMES_SINCE(jetSki->lastFrameLeft) < lbl_8069086C &&
                      FRAMES_SINCE(jetSki->lastFrameRight) < lbl_8069086C && (jetSki->input.held & PAD_BUTTON_B) &&
                      jetSki->input.stickY <= -60 && FRAMES_SINCE(jetSki->lastFrameUp) < lbl_8069086C * 2) {
        StartTrick(jetSki, playerId, ANIM_SUPERMAN, 0.35f);
    } else if (CAN_START_AIR_TRICK(jetSki) && FRAMES_SINCE(jetSki->lastFrameUp) >= lbl_8069086C &&
               jetSki->input.stickY > -60 && (jetSki->input.held & PAD_BUTTON_B) && jetSki->input.stickY <= 12 &&
               jetSki->input.stickY >= -12 && FRAMES_SINCE(jetSki->lastFrameLeft) < lbl_8069086C &&
               jetSki->input.stickX >= (jetSki->crouchFrames ? lbl_80171CE8[0][jetSki->character]
                                                             : lbl_80171D28[0][jetSki->character])) {
        StartTrick(jetSki, playerId, ANIM_RIGHT_CANCAN, 0.35f);
    } else if (CAN_START_AIR_TRICK(jetSki) && FRAMES_SINCE(jetSki->lastFrameUp) >= lbl_8069086C &&
               jetSki->input.stickY > -60 && (jetSki->input.held & PAD_BUTTON_B) && jetSki->input.stickY <= 12 &&
               jetSki->input.stickY >= -12 && FRAMES_SINCE(jetSki->lastFrameRight) < lbl_8069086C &&
               jetSki->input.stickX <= -(jetSki->crouchFrames ? lbl_80171CE8[0][jetSki->character]
                                                              : lbl_80171D28[0][jetSki->character])) {
        StartTrick(jetSki, playerId, ANIM_LEFT_CANCAN, 0.35f);
    } else if (jetSki->overtakeWaveState != 0 && jetSki->overtakeWaveState != 3) {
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
                jetSki->setRiderStateFunc(jetSki, 15);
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
            jetSki->setRiderStateFunc(jetSki, 16);
            jetSki->dodgeAnimState = 3;
            jetSki->someCommandMaybe_0xedc = 0;
        } else {
            jetSki->dodgeAnimState = 0;
        }
    } else if (jetSki->anim == ANIM_REGULAR && jetSki->crouchFrames == 0 && jetSki->shoulderLeanCounter == 0 &&
               !jetSki->dolphinMode && jetSki->avgSpeed < lbl_802BCA40[jetSki->character] &&
               jetSki->upDir.y > 0.95) {
        if (jetSki->input.stickX < 12 && jetSki->input.stickX > -12 && jetSki->input.stickY < 12 &&
            jetSki->input.stickY > -12 && ++jetSki->stillFramesBeforeIdle > 100) {
            jetSki->setRiderStateFunc(jetSki, 6);
            SetRiderAnim(playerId, ANIM_IDLE, 0, 1, 0.1f);
        }
    }
}
