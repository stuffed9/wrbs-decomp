#include <dolphin.h>
#include <placeholder.h>
#include <wr/gamekind.h>
#include <wr/jetski.h>
#include <wr/racecontext.h>
#include <wr/rideranim.h>
#include <wr/wrAnim.h>
#include <wr/wrRaceLogic.h>
#include <wr/wrRider.h>

// The rider state machine of the reward scene (the podium after a championship): the sibling of
// wrRiderPlayer.c and wrRiderCpu.c.

extern void srand(u32 seed);
extern s32 rand(void);

extern s16 RaceControlModeMaybe;
extern s16 ChampionshipLost;
extern s16 CourseDifficulty;
extern u32 GameStateFrameCounter;
extern s32 SomeRandomVal;
extern u16 lbl_802BCD20[8][21]; // the animation event frames, for [character]
extern const s16 lbl_8016F8D0[8];
extern s32 lbl_805B0F00[8];

// The sideways push on hull points 0 and 2 during the winner's stunt at the end of the scene, and the damping of
// their velocity, for [CourseDifficulty]
static const f32 lbl_8016FB00[3] = { -0.9f, -0.15f, 0.55f };
static const f32 lbl_8016FB0C[3] = { 0.95f, 0.95f, 0.99f };

// The stunts that the winner can play at the end of the scene.
// The declaration without a size puts this 4-byte table in .rodata (addressed with lis/addi), as in the original;
// defined with its size first, it goes to .sdata2. So it was probably declared in a header.
extern const s8 lbl_8016FB18[];
const s8 lbl_8016FB18[4] = { ANIM_HANDSTAND, ANIM_STANDING, ANIM_BULLET, ANIM_FLIP_SUB };

void InitRiderStateReward(JetSki* jetSki, s32 playerId);
void SetRiderStateReward(JetSki* jetSki, s32 state);
void RiderUpdateRewardCeremony(JetSki* jetSki, s32 playerId);
void RiderLoopingAnimFrameReward(JetSki* jetSki, s32 playerId, s32 frame);
void RiderStartPoseAnimFrameReward(JetSki* jetSki, s32 playerId, s32 frame);
void RiderIdleAnimFrameReward(JetSki* jetSki, s32 playerId, s32 frame);
void RiderStuntAnimFrameReward(JetSki* jetSki, s32 playerId, s32 frame);
void RiderGetUpAnimFrameReward(JetSki* jetSki, s32 playerId, s32 frame);
void RiderIntroWaveAnimFrameReward(JetSki* jetSki, s32 playerId, s32 frame);

void InitRiderStateReward(JetSki* jetSki, s32 playerId) {
    s32 skeleton;

    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    lbl_805B0F00[playerId] = 7;
    jetSki->setRiderStateFunc = SetRiderStateReward;
    if (ChampionshipLost) {
        SetRiderAnim(playerId, ANIM_REGULAR, 0, 0, 1.0f);
        jetSki->setRiderStateFunc(jetSki, 0);
    } else {
        SetRiderAnim(playerId, ANIM_WAVE_CROWD, lbl_802BCD20[jetSki->character][18], 0, 1.0f);
        jetSki->setRiderStateFunc(jetSki, 10);
    }
    SomeRandomVal += skeleton * (jetSki->character + 1);
    srand(SomeRandomVal);
}

void SetRiderStateReward(JetSki* jetSki, s32 state) {
    switch (state) {
    case 0:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = RiderUpdateRewardCeremony;
        jetSki->riderStateAnimFrameFunc = NULL;
        break;
    case 1:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = NULL;
        jetSki->riderStateAnimFrameFunc = RiderGetUpAnimFrameReward;
        break;
    case 5:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = NULL;
        jetSki->riderStateAnimFrameFunc = RiderStartPoseAnimFrameReward;
        break;
    case 6:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = NULL;
        jetSki->riderStateAnimFrameFunc = RiderIdleAnimFrameReward;
        break;
    case 7:
        jetSki->stuntHoldBonusTimer = jetSki->stuntHoldBonusCount = 0;
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = NULL;
        jetSki->riderStateAnimFrameFunc = RiderStuntAnimFrameReward;
        break;
    case 8:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = NULL;
        jetSki->riderStateAnimFrameFunc = NULL;
        break;
    case 9:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = NULL;
        jetSki->riderStateAnimFrameFunc = RiderLoopingAnimFrameReward;
        break;
    case 10:
        jetSki->riderState = state;
        jetSki->riderStateUpdateFunc = NULL;
        jetSki->riderStateAnimFrameFunc = RiderIntroWaveAnimFrameReward;
        break;
    case 4:
    default:
        jetSki->riderState = 4;
        jetSki->riderStateUpdateFunc = NULL;
        jetSki->riderStateAnimFrameFunc = NULL;
        break;
    }
}

void RiderUpdateRewardCeremony(JetSki* jetSki, s32 playerId) {
    PAD_STACK(16);

    if (jetSki->anim != ANIM_REGULAR || jetSki->animBlendFactor != 0.0f) {
        return;
    }
    if (ChampionshipLost) {
        if (GameStateFrameCounter >= 180 && GameStateFrameCounter <= 190) {
            SetRiderAnim(playerId, ANIM_SAD, 1, 1, 0.1f);
            jetSki->setRiderStateFunc(jetSki, 8);
        }
    } else {
        volatile s8 go;
        volatile s8 go2;
        s32 i;

        // TODO: the third test is == 780 where the others are >=: a bug in the original?
        if ((go = (GameStateFrameCounter >= 690 && GameStateFrameCounter <= 705) && playerId == 1) ||
            (go2 = (GameStateFrameCounter >= 490 && GameStateFrameCounter <= 505) && playerId == 2)) {
            SetRiderAnim(playerId, ANIM_CELEBRATE, 1, 1, 0.1f);
            jetSki->setRiderStateFunc(jetSki, 8);
        } else if (go = (GameStateFrameCounter == 780 && GameStateFrameCounter <= 795) && playerId == 0) {
            SetRiderAnim(playerId, ANIM_CELEBRATE_BIG, 1, 1, 0.1f);
            jetSki->setRiderStateFunc(jetSki, 8);
        } else if ((GameStateFrameCounter >= 940 && playerId == 0) || (GameStateFrameCounter >= 925 && playerId == 1) ||
                   (GameStateFrameCounter >= 945 && playerId == 2)) {
            SetRiderAnim(playerId, ANIM_CELEBRATE_WAVE_CROWD, 1, 1, 0.1f);
            jetSki->setRiderStateFunc(jetSki, 9);
        } else if (GameStateFrameCounter == 2000 && playerId == 0) {
            i = rand() & 3;
            SetRiderAnim(playerId, lbl_8016FB18[i], 1, 1, 0.1f);
            jetSki->setRiderStateFunc(jetSki, 7);
        }
    }
}

// TODO: nonmatching (4 lines), the same RIDER_ANIM_LAST_FRAME register difference as in wrRiderPlayer.c: the
// original writes the ternary back into anim's register, where ours copies anim first (mr).
// An inline helper called with jetSki->anim matches, but breaks the macro's other users (register-allocation.md).
void RiderLoopingAnimFrameReward(JetSki* jetSki, s32 playerId, s32 frame) {
    s32 skeleton;
    RiderAnim anim;

    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    jetSki->animFrame = frame;
    anim = jetSki->anim;
    if (jetSki->animFrame >= RIDER_ANIM_LAST_FRAME(skeleton, anim)) {
        jetSki->animFrame = lbl_802BCD20[jetSki->character][20];
    }
}

void RiderStartPoseAnimFrameReward(JetSki* jetSki, s32 playerId, s32 frame) {
    if (RaceControlModeMaybe == 2 || RaceControlModeMaybe == 3) {
        jetSki->animFrame = frame;
    }
}

void RiderIdleAnimFrameReward(JetSki* jetSki, s32 playerId, s32 frame) {
    if (jetSki->input.held || jetSki->input.stickX > 12 || jetSki->input.stickX < -12 || jetSki->input.stickY > 12 ||
        jetSki->input.stickY < -12) {
        SetRiderAnim(playerId, ANIM_REGULAR, 0, 0, 0.1f);
        jetSki->setRiderStateFunc(jetSki, 0);
    }
    jetSki->animFrame = frame;
}

// TODO: nonmatching (4 lines), the same RIDER_ANIM_LAST_FRAME register difference as in wrRiderPlayer.c: the
// original writes the ternary back into anim's register, where ours copies anim first (mr).
void RiderStuntAnimFrameReward(JetSki* jetSki, s32 playerId, s32 frame) {
    s32 skeleton;
    RiderAnim anim;
    f32 push;
    f32 damping;

    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    if (GameStateFrameCounter >= 2035) {
        push = jetSki->avgSpeed * (0.02f * lbl_8016FB00[CourseDifficulty]);
        jetSki->hullPoints[0].vel.x -= push * jetSki->leftDir.x;
        jetSki->hullPoints[0].vel.z -= push * jetSki->leftDir.z;
        jetSki->hullPoints[2].vel.x -= push * jetSki->leftDir.x;
        jetSki->hullPoints[2].vel.z -= push * jetSki->leftDir.z;
        damping = lbl_8016FB0C[CourseDifficulty];
        jetSki->hullPoints[0].vel.x *= damping;
        jetSki->hullPoints[0].vel.z *= damping;
        jetSki->hullPoints[2].vel.x *= damping;
        jetSki->hullPoints[2].vel.z *= damping;
    }
    anim = jetSki->anim;
    if (frame >= RIDER_ANIM_LAST_FRAME(skeleton, anim) - 1) {
        jetSki->crouchFrames = 0;
        jetSki->crouchBlend = 0.0f;
    }
    anim = jetSki->anim;
    if (anim == ANIM_STANDING) {
        jetSki->animFrame = frame;
        if (jetSki->animFrame == lbl_802BCD20[jetSki->character][10] + 1 && GameStateFrameCounter < 2100 &&
            playerId == 0) {
            jetSki->animFrame = lbl_802BCD20[jetSki->character][10];
        }
    } else if (anim == ANIM_HANDSTAND) {
        jetSki->animFrame = frame;
        if (jetSki->animFrame == lbl_802BCD20[jetSki->character][1] + 1 && GameStateFrameCounter < 2100 &&
            playerId == 0) {
            jetSki->animFrame = lbl_802BCD20[jetSki->character][1];
        }
    } else if (anim == ANIM_COWBOY) {
        jetSki->animFrame = frame;
        if (jetSki->animFrame == lbl_802BCD20[jetSki->character][14] + 1 && GameStateFrameCounter < 2100 &&
            playerId == 0) {
            jetSki->animFrame = lbl_802BCD20[jetSki->character][14];
        }
    } else if (anim == ANIM_FLIP_SUB) {
        jetSki->animFrame = frame;
        if (jetSki->animFrame == lbl_802BCD20[jetSki->character][16] + 1 && GameStateFrameCounter < 2100 &&
            playerId == 0) {
            jetSki->animFrame = lbl_802BCD20[jetSki->character][16];
        }
    } else if (anim == ANIM_BULLET) {
        jetSki->animFrame = frame;
        if (jetSki->animFrame == lbl_802BCD20[jetSki->character][15] + 1 && GameStateFrameCounter < 2100 &&
            playerId == 0) {
            jetSki->animFrame = lbl_802BCD20[jetSki->character][15];
        }
    }
}

void RiderGetUpAnimFrameReward(JetSki* jetSki, s32 playerId, s32 frame) {
    int i; // unused, needed for the stack frame size
    volatile s8 done;
    s32 state;
    HullPoint* point;
    f32* factor;

    state = jetSki->riderState;
    if (done = state == 1 && frame >= lbl_802BCD20[jetSki->character][7]) {
        SetRiderAnim(playerId, ANIM_REGULAR, 0, 0, 0.1f);
        jetSki->setRiderStateFunc(jetSki, 0);
        jetSki->fallenRecoveryCounter = -1;
        return;
    }
    if (state == 1 && frame >= lbl_802BCD20[jetSki->character][6] && jetSki->hullStationFactorsModifiedMaybe) {
        for (point = &jetSki->hullPoints[11], factor = &jetSki->baseStationFactorsMaybe[11];
             point >= jetSki->hullPoints; point--, factor--) {
            point->stationFactorMaybe = *factor;
        }
        jetSki->hullStationFactorsModifiedMaybe = 0;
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

// TODO: nonmatching (4 lines), the same RIDER_ANIM_LAST_FRAME register difference as in wrRiderPlayer.c: the
// original writes the ternary back into anim's register, where ours copies anim first (mr).
void RiderIntroWaveAnimFrameReward(JetSki* jetSki, s32 playerId, s32 frame) {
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
