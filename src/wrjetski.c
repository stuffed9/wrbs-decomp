#include <dolphin.h>
#include <math.h>
#include <string.h>
#include "placeholder.h"
#include <wr/buoy.h>
#include <wr/camera.h>
#include <wr/coursecollision.h>
#include <wr/cpuracerstate.h>
#include <wr/jetski.h>
#include <wr/mathUnk_80099F88.h>
#include <wr/racecontext.h>
#include <wr/rideranim.h>
#include <wr/wrAnimal.h>
#include <wr/wrCollision.h>
#include <wr/wrJetSkiCpu.h>
#include <wr/wrRaceSfx.h>
#include <wr/wrRumble.h>
#include <wr/wrSoundQueue.h>
#include <wr/wrjetski.h>

// The jet skis: input, the hull's point-and-constraint physics, tricks, and the setup of a race.

#define NUM_HULL_POINTS 12
#define MAX_RACERS 8

// Speeds are in units per physics substep; there are 4 substeps per frame
#define SUBSTEPS 4
#define KMH(x) ((x) / 2.7f / SUBSTEPS)

extern RaceContext RaceContexts[];
extern CpuRacerState CpuRacerStates[];
extern WorldOBB WorldOBBs[];
extern Buoy RacingLineLap1BuoyArray[];
extern Buoy RacingLineLap2BuoyArray[];
extern Buoy RacingLineLap3BuoyArray[];
extern Camera Cameras[];
extern PADStatus PadStatus[PAD_MAX_CONTROLLERS];
extern PlayerInput PadPlayerInputs[PAD_MAX_CONTROLLERS];
extern s32 PlayerPadIdxMaybe[];
extern s32 WaveBounceFramesLeft[8];
extern s32 StartingGrid[28];
extern f32 SinTable[4096];
extern u8 WallHitPredictedAhead[];
extern u16 lbl_802BCD20[][21];

extern s32 (*GetWaveHeightAt)(s32 x, s32 z);

extern s16 GameKind_80690fe6;
extern s16 CourseId;
extern s16 ChampionshipLost;
extern s16 CurrentWaterLevel;
extern s16 EndOfRaceFrameCount;
extern u32 GameStateFrameCounter;
extern s16 KeepCourseDataLoadedMaybe;
extern s32 NextGameState;
extern s32 NumCharactersInRace;
extern s16 NumHumanPlayers;
extern s32 NumPads;
extern s16 NumWorldOBBs;
extern s16 PlayerWindowToRender;
extern s32 RacePhaseMaybe;
extern s16 StartFinishBuoyIndex;
extern s16 StartGridSideFlippedMaybe;
extern s16 TransitionStateMaybe;
extern f32 lbl_806908B8;
extern const s32 lbl_80692FC8;

// Not decompiled yet: these signatures come from the calls in this file.
u8 SampleOverlayTexAlphaAt(s32 x, s32 z);
void UpdateRaceSfxMaybe_8003b48c(void);
void InitJetSkiMemory(void);
void LoadRiderAnimsFromARAM(void);
void InitJetSkiModels(void);
void BuildHullPairConstraints(JetSki* jetSki, s32 first, s32 last);
void InitHullConstraintRestLengths(JetSki* jetSki);
void ResetRiderPoseStateMaybe(s32 racer);
void UpdateRiderPoseAndJoints(s32 racer);
void AddTurboMeter(s32 racer, s32 amount);

#include "wrjetskiData.h"

// TODO: the functions that are not written yet are listed in todo.md.

// TODO: name these two. Frames of grace left after surfacing from a dive, and the frames spent diving
static s16 lbl_80620278[MAX_RACERS];
static s16 lbl_80620288[MAX_RACERS];
static Vec HullPrevPosScratch[NUM_HULL_POINTS];
JetSki JetSkis[MAX_RACERS];
s16 IsMeterTurboActive[MAX_RACERS];
s16 lbl_80629018[MAX_RACERS]; // TODO: name. The last air trick (dive state 3, 4 or 5), for the landing bonus

// Crash thresholds for [racer], copied from DefaultImpactThresholds
f32 ImpactThresholdsYellowRedBuoysAndBreakables[MAX_RACERS] = {5.0f, 6.0f, 5.9f, 5.5f, 5.0f, 6.0f, 5.9f, 5.5f};
f32 ImpactThresholdsCourseOutBuoys[MAX_RACERS] = {4.0f, 4.0f, 3.0f, 3.3f, 4.0f, 4.0f, 3.0f, 3.3f};
f32 ImpactThresholdsOtherJetSkis[MAX_RACERS] = {5.0f, 6.0f, 5.0f, 5.5f, 5.0f, 6.0f, 5.0f, 5.5f};
f32 ImpactThresholdsWalls[MAX_RACERS] = {4.0f, 4.0f, 3.0f, 3.3f, 4.0f, 4.0f, 3.0f, 3.3f};
f32 ImpactThresholdsRampsMaybe[MAX_RACERS] = {4.0f, 4.0f, 3.0f, 4.0f, 4.0f, 4.0f, 3.0f, 4.0f};
f32 ImpactThresholdsCourseGroundMaybe[MAX_RACERS] = {5.0f, 7.0f, 4.0f, 6.0f, 5.0f, 7.0f, 4.0f, 6.0f};

// The hull points, relative to the jet ski
Vec HullLocalOffsets[NUM_HULL_POINTS] = {
    {-12.0f, -7.0f, -36.0f},
    {0.0f, 14.0f, -36.0f},
    {12.0f, -7.0f, -36.0f},
    {-12.0f, -7.0f, 36.0f},
    {0.0f, 14.0f, 36.0f},
    {12.0f, -7.0f, 36.0f},
    {-12.0f, -7.0f, 12.0f},
    {12.0f, -7.0f, 12.0f},
    {0.0f, 14.0f, 12.0f},
    {-12.0f, -7.0f, -12.0f},
    {12.0f, -7.0f, -12.0f},
    {0.0f, 14.0f, -12.0f},
};

void ApplyForcesAndStepJetSkiPhysics(s32 racer);
void IntegrateHullPointsAndConstraints(JetSki* jetSki);
void RecomputeJetSkiBasisFromHullPoints(JetSki* jetSki);
void UpdateCpuAndInputForRacer(s32 racer);
void CpuControlJetSki(s32 racer);
void PlayerControlJetSki(s32 racer, s32 pad);
void ProcessJetSkiInput_800948e0(s16 racer);
void CollideRacersWithEachOther(void);
void UpdateJetSkiPhysicsParamsAndTricks(s32 racer);
void ReseedHullIfMisoriented(s32 racer);
void UpdateJetSkiAfterMove(s32 racer);
void InitJetSkiForRace(s32 racer, Mtx m);
void GetJetSkiStartMatrix(s32 racer, Mtx m);
void InitJetSkiTuningFromCharacter(JetSki* jetSki);
void ResetJetSki(s32 racer, Mtx m);
void ResetHullPointVelsAndCenterPosition(JetSki* jetSki);
void SetHullStationFactorsByDistance(JetSki* jetSki, f32 x, f32 y, f32 z);

void UpdateRaceJetSkis(void) {
    s16 i;
    s16 step;

    for (i = NumCharactersInRace - 1; i >= 0; i--) {
        if (NextGameState == 10) {
            UpdateCpuAndInputForRacer(i);
        } else if (RacePhaseMaybe == 2 || JetSkis[i].isCpuControlled) {
            CpuControlJetSki(i);
        } else {
            PlayerControlJetSki(i, i);
        }
    }
    for (i = NumCharactersInRace - 1; i >= 0; i--) {
        UpdateJetSkiPhysicsParamsAndTricks(i);
    }
    if (RacePhaseMaybe != 0) {
        for (i = 0; i < NumHumanPlayers; i++) {
            PredictWallHitAhead(i, lbl_80692FC8);
        }
        for (i = 0; i < NumCharactersInRace; i++) {
            JetSkis[i].prevPos.x = JetSkis[i].position.x;
            JetSkis[i].prevPos.y = JetSkis[i].position.y;
            JetSkis[i].prevPos.z = JetSkis[i].position.z;
            JetSkis[i].prevForwardDir.x = JetSkis[i].forwardDir.x;
            JetSkis[i].prevForwardDir.y = JetSkis[i].forwardDir.y;
            JetSkis[i].prevForwardDir.z = JetSkis[i].forwardDir.z;
        }
        if (NextGameState == 10) {
            for (step = 4; step != 0; step--) {
                CollideRacersWithEachOther();
                for (i = 0; i < NumCharactersInRace; i++) {
                    ApplyForcesAndStepJetSkiPhysics(i);
                }
            }
        } else {
            if (GameKind_80690fe6 == 0) {
                CollideRacersWithEachOther();
                for (i = NumCharactersInRace - 1; i >= NumHumanPlayers; i--) {
                    ApplyForcesAndStepJetSkiPhysics(i);
                }
            }
            for (step = 4; step != 0; step--) {
                CollideRacersWithEachOther();
                for (i = 0; i < NumHumanPlayers; i++) {
                    ApplyForcesAndStepJetSkiPhysics(i);
                }
            }
        }
    }
    for (i = NumCharactersInRace - 1; i >= 0; i--) {
        UpdateJetSkiAfterMove(i);
    }
    for (i = NumCharactersInRace - 1; i >= 0; i--) {
        JetSkis[i].overlayTexAlphaAtPos = SampleOverlayTexAlphaAt(JetSkis[i].position.x, JetSkis[i].position.z);
    }
    for (i = 0; i < NumHumanPlayers; i++) {
        if ((NextGameState == 5 || NextGameState == 14) && RacePhaseMaybe != 0) {
            UpdateRumbleFromImpacts(i, &JetSkis[i]);
        }
    }
    UpdateRaceSfxMaybe_8003b48c();
    for (i = 0; i < NumHumanPlayers; i++) {
        Cameras[i].jetSkiPos.x = JetSkis[i].position.x;
        Cameras[i].jetSkiPos.y = JetSkis[i].position.y;
        Cameras[i].jetSkiPos.z = JetSkis[i].position.z;
        Cameras[i].jetSkiVelXZ.x = JetSkis[i].velocity.x;
        Cameras[i].jetSkiVelXZ.y = JetSkis[i].velocity.z;
        Cameras[i].jetSkiForward.x = JetSkis[i].forwardDir.x;
        Cameras[i].jetSkiForward.y = JetSkis[i].forwardDir.y;
        Cameras[i].jetSkiForward.z = JetSkis[i].forwardDir.z;
    }
}

void UpdateCpuAndInputForRacer(s32 racer) {
    JetSki* jetSki = &JetSkis[racer];

    if (!jetSki->skipCpuUpdate) {
        CpuUpdateRacer(racer);
        ProcessJetSkiInput_800948e0(racer);
        jetSki->throttleForceScale = 0.55f;
    }
}

void CpuControlJetSki(s32 racer) {
    if (GameKind_80690fe6 != 3) {
        CpuUpdateRacer(racer);
    }
    ProcessJetSkiInput_800948e0(racer);
}

s32 QuadraticScalingTo70AndRounding(f32 x) {
    f32 t = x / 70.0f;
    s32 result = 0.5 + 70.0f * (t * t);

    if (result > 70) {
        result = 70;
    }
    if (t < 0.0f) {
        result = -result;
    }
    return result;
}

void TranslateHullPoints(f32 x, f32 y, f32 z, JetSki* jetSki) {
    HullPoint* p;

    for (p = jetSki->hullPoints; p < &jetSki->hullPoints[NUM_HULL_POINTS]; p++) {
        p->pos.x += x;
        p->pos.y += y;
        p->pos.z += z;
    }
}

// The offset of hull point i from the center, along a basis vector
#define HULL_DOT(dir, i)                                                                                                                 \
    (jetSki->dir.x * (p[i].pos.x - x) + jetSki->dir.y * (p[i].pos.y - y) +                            \
     jetSki->dir.z * (p[i].pos.z - z))

// TODO: 20 lines differ (registers and two load orders).
// Puts the hull points back in their rest shape when one is on the wrong side of the center (the hull was turned
// inside out), or at the start of a fall.
void ReseedHullIfMisoriented(s32 racer) {
    JetSki* jetSki = &JetSkis[racer];
    HullPoint* p = jetSki->hullPoints;
    f32 x = jetSki->position.x;
    f32 y = jetSki->position.y;
    f32 z = jetSki->position.z;
    s32 i;

    if ((jetSki->anim == ANIM_FALLEN && jetSki->animFrame < 2) || 0.0f > HULL_DOT(leftDir, 2) || 0.0f > HULL_DOT(leftDir, 5) ||
        0.0f < HULL_DOT(leftDir, 0) || 0.0f < HULL_DOT(leftDir, 3) || 0.0f > HULL_DOT(upDir, 1) || 0.0f > HULL_DOT(upDir, 4) ||
        0.0f < HULL_DOT(upDir, 0) || 0.0f < HULL_DOT(upDir, 2) || 0.0f < HULL_DOT(upDir, 3) || 0.0f < HULL_DOT(upDir, 5) ||
        0.0f > HULL_DOT(forwardDir, 3) || 0.0f > HULL_DOT(forwardDir, 4) || 0.0f > HULL_DOT(forwardDir, 5) ||
        0.0f < HULL_DOT(forwardDir, 0) || 0.0f < HULL_DOT(forwardDir, 1) || 0.0f < HULL_DOT(forwardDir, 2)) {
        for (i = 0; i < NUM_HULL_POINTS; i++) {
            f32 ox = HullLocalOffsets[i].x;
            f32 oy = HullLocalOffsets[i].y;
            f32 oz = HullLocalOffsets[i].z;

            p[i].pos.x = x + (jetSki->leftDir.x * ox + jetSki->upDir.x * oy + jetSki->forwardDir.x * oz);
            p[i].pos.y = y + (jetSki->leftDir.y * ox + jetSki->upDir.y * oy + jetSki->forwardDir.y * oz);
            p[i].pos.z = z + (jetSki->leftDir.z * ox + jetSki->upDir.z * oy + jetSki->forwardDir.z * oz);
        }
    }
}

// TODO: nonmatching. The frame is 8 bytes too big, `fell` is stored to the stack in the original, and the y and z
// rider anchor updates use other registers.
// Once per frame, after the substeps: velocity and speed, contact and water state, air spin, the rider's pose, and
// the trick state that the stunt scoring reads.
void UpdateJetSkiAfterMove(s32 racer) {
    JetSki* jetSki = &JetSkis[racer];
    HullPoint* p;
    f32 x;
    f32 y;
    f32 z;
    f32 oldPos;
    f32 oldVel;
    f32 spinA;
    f32 spinB;
    f32 tilt;
    f32 spin;
    s32 n;
    s32 bonus;
    s32 changed;
    s8 fell;

    if (RacePhaseMaybe != 0) {
        x = jetSki->position.x - jetSki->prevFramePosition.x;
        jetSki->acceleration.x = x - jetSki->velocity.x;
        y = jetSki->position.y - jetSki->prevFramePosition.y;
        jetSki->acceleration.y = y - jetSki->velocity.y;
        z = jetSki->position.z - jetSki->prevFramePosition.z;
        jetSki->acceleration.z = z - jetSki->velocity.z;
        jetSki->velocity.x = x;
        jetSki->velocity.y = y;
        jetSki->velocity.z = z;
        jetSki->curSpeed = sqrtf(x * x + y * y + z * z);
        jetSki->maxAchievedSpeed = jetSki->curSpeed > jetSki->maxAchievedSpeed ? jetSki->curSpeed : jetSki->maxAchievedSpeed;
    }
    if ((jetSki->impactMagWithCourseGround != 0.0f || jetSki->impactMagWithRamps != 0.0f) && jetSki->throtte != 0) {
        if (jetSki->numFramesAccelOnGround < 40 && jetSki->curSpeed < KMH(20.0f)) {
            jetSki->numFramesAccelOnGround++;
        }
    } else {
        jetSki->numFramesAccelOnGround = 0;
    }
    if (RacePhaseMaybe != 0) {
        oldPos = jetSki->riderAnchorPosMaybe.x;
        oldVel = jetSki->riderAnchorVelMaybe.x;
        x = jetSki->position.x +
            jetSki->upDir.x * (0.5f * (lbl_805A4880[jetSki->character][0].z + lbl_805A4880[jetSki->character][1].z)) +
            jetSki->forwardDir.x * (0.5f * (lbl_805A4880[jetSki->character][0].x + lbl_805A4880[jetSki->character][1].x));
        y = x - oldPos;
        jetSki->riderAnchorPosMaybe.x = x;
        z = y - oldVel;
        jetSki->riderAnchorVelMaybe.x = y;
        jetSki->riderAnchorAccelMaybe.x = z;
        oldPos = jetSki->riderAnchorPosMaybe.y;
        oldVel = jetSki->riderAnchorVelMaybe.y;
        x = jetSki->position.y +
            jetSki->upDir.y * (0.5f * (lbl_805A4880[jetSki->character][0].z + lbl_805A4880[jetSki->character][1].z)) +
            jetSki->forwardDir.y * (0.5f * (lbl_805A4880[jetSki->character][0].x + lbl_805A4880[jetSki->character][1].x));
        y = x - oldPos;
        jetSki->riderAnchorPosMaybe.y = x;
        z = y - oldVel;
        jetSki->riderAnchorVelMaybe.y = y;
        jetSki->riderAnchorAccelMaybe.y = z;
        oldPos = jetSki->riderAnchorPosMaybe.z;
        oldVel = jetSki->riderAnchorVelMaybe.z;
        x = jetSki->position.z +
            jetSki->upDir.z * (0.5f * (lbl_805A4880[jetSki->character][0].z + lbl_805A4880[jetSki->character][1].z)) +
            jetSki->forwardDir.z * (0.5f * (lbl_805A4880[jetSki->character][0].x + lbl_805A4880[jetSki->character][1].x));
        y = x - oldPos;
        jetSki->riderAnchorPosMaybe.z = x;
        z = y - oldVel;
        jetSki->riderAnchorVelMaybe.z = y;
        jetSki->riderAnchorAccelMaybe.z = z;
    }
    n = 0;
    for (p = &jetSki->hullPoints[NUM_HULL_POINTS - 1]; p >= jetSki->hullPoints; p--) {
        n = (p->flags & 1) ? n + 1 : n;
    }
    jetSki->wasWet = jetSki->isWet;
    jetSki->isWet = n != 0 ? TRUE : FALSE;
    jetSki->numSubmergedHullPoints = n;
    changed = jetSki->wasWet ^ jetSki->isWet;
    jetSki->justEnteredWater = changed & jetSki->isWet;
    jetSki->justLeftWater = changed & jetSki->wasWet;
    if (!jetSki->isWet) {
        jetSki->framesBeached = ((jetSki->impactMagWithCourseGround != 0.0f || jetSki->impactMagWithWallsMaybe != 0.0f) ||
                                 (jetSki->impactMagWithRamps != 0.0f && !jetSki->onRampMaybe))
                                    ? jetSki->framesBeached + 1
                                    : 0;
    } else {
        jetSki->framesBeached = 0;
    }
    if (jetSki->isWet || jetSki->impactMagWithWallsMaybe + (jetSki->impactMagWithCourseGround + jetSki->impactMagWithRamps) != 0.0f) {
        if (jetSki->diveState == 0) {
            jetSki->airTrickStarted = 0;
            jetSki->upsideDownFlipCount = 0;
        }
    } else {
        jetSki->numFramesInAir++;
    }
    if (jetSki->airTrickStarted && RacePhaseMaybe != 0) {
        x = jetSki->hullPoints[4].vel.x - jetSki->hullCenterVel.x;
        y = jetSki->hullPoints[4].vel.y - jetSki->hullCenterVel.y;
        z = jetSki->hullPoints[4].vel.z - jetSki->hullCenterVel.z;
        spinA = sqrtf(x * x + y * y + z * z);
        x = jetSki->hullPoints[1].vel.x - jetSki->hullCenterVel.x;
        y = jetSki->hullPoints[1].vel.y - jetSki->hullCenterVel.y;
        z = jetSki->hullPoints[1].vel.z - jetSki->hullCenterVel.z;
        spinB = sqrtf(x * x + y * y + z * z);
        spin = spinA + spinB;
        if (jetSki->leftDir.y < 0.0f) {
            tilt = 1.0 - 0.5f * jetSki->leftDir.y;
        } else {
            tilt = 1.0 + 0.5f * jetSki->leftDir.y;
        }
        spin *= tilt;
        if (jetSki->diveState == 2 || jetSki->diveState == 1) {
            jetSki->airSpinAmountMaybe += 2.8f * spin;
        } else {
            jetSki->airSpinAmountMaybe += spin;
        }
    }
    if (jetSki->isCpuControlled) {
        jetSki->hitOtherJetSkiMaybe = jetSki->impactMagWithOtherJetSki != 0.0f ? TRUE : FALSE;
    }
    UpdateRiderPoseAndJoints(racer);
    jetSki->riderHeadUnderwaterPrev = jetSki->riderHeadUnderwater;
    jetSki->riderHeadUnderwater = FALSE;
    if (jetSki->anim == ANIM_FALLEN || jetSki->anim == ANIM_SAD || jetSki->anim == ANIM_RETIRE) {
        jetSki->riderHeadUnderwater =
            jetSki->riderJoints[4].pos.y - (CurrentWaterLevel + GetWaveHeightAt(jetSki->riderJoints[4].pos.x, jetSki->riderJoints[4].pos.z)) <
            0.0f;
    }
    if (TransitionStateMaybe == -1) {
        if (jetSki->landingCountdownMaybe > 0 && --jetSki->landingCountdownMaybe == 0) {
            fell = ((jetSki->anim == ANIM_GET_UP_FAST || jetSki->anim == ANIM_GET_UP_STRUGGLE) && jetSki->getUpStruggleFlagMaybe == 0) ||
                   jetSki->anim == ANIM_FALLEN || jetSki->capsizeTimerMaybe != 0 || jetSki->trickLandCelebrateStateMaybe != 2;
            if (fell) {
                jetSki->trickState = 8;
                lbl_80629018[racer] = 0;
            } else {
                fell = ((jetSki->anim == ANIM_GET_UP_FAST || jetSki->anim == ANIM_GET_UP_STRUGGLE) && jetSki->getUpStruggleFlagMaybe == 1) ||
                       jetSki->anim == ANIM_HOLD_ON || jetSki->crashPendingMaybe != 0;
                if (fell) {
                    jetSki->trickState = 7;
                    lbl_80629018[racer] = 0;
                } else {
                    jetSki->trickState = 6;
                    jetSki->airSpinAmountMaybe *= jetSki->upDir.y;
                    switch (lbl_80629018[racer]) {
                        case 3:
                            bonus = jetSki->airSpinAmountMaybe > 150.0f ? 105 : 30;
                            break;
                        case 4:
                            bonus = jetSki->airSpinAmountMaybe > 150.0f ? 105 : 30;
                            break;
                        case 5:
                            bonus = jetSki->airSpinAmountMaybe > 150.0f ? 105 : 30;
                            break;
                    }
                    AddTurboMeter(racer, bonus);
                    lbl_80629018[racer] = 0;
                    if (racer == 0 && GameKind_80690fe6 == 2 && bonus != 0) {
                        QueueVoiceSfx(0x12, 0, 7, 0, 0, 0);
                    }
                }
            }
            ReseedHullIfMisoriented(racer);
        } else {
            if (jetSki->landingCountdownMaybe < 0 &&
                (jetSki->isWet ||
                 ((jetSki->impactMagWithCourseGround != 0.0f || jetSki->impactMagWithRamps != 0.0f) && jetSki->numFramesInAir > 8))) {
                jetSki->landingCountdownMaybe = 5;
            }
            switch (jetSki->anim) {
                case ANIM_HANDSTAND:
                    jetSki->trickState = 1;
                    break;
                case ANIM_BACKWARDS:
                    jetSki->trickState = 2;
                    break;
                case ANIM_STANDING:
                    if (jetSki->animFrame == lbl_802BCD20[jetSki->character][13] - 1) {
                        jetSki->trickState = 10;
                    } else if (jetSki->animFrame == lbl_802BCD20[jetSki->character][11]) {
                        jetSki->trickState = 0;
                    } else {
                        jetSki->trickState = 9;
                    }
                    break;
                default:
                    if (jetSki->diveState == 2) {
                        jetSki->trickState = 3;
                        lbl_80629018[racer] = 3;
                    } else if (jetSki->diveState == 1) {
                        jetSki->trickState = 4;
                        lbl_80629018[racer] = 4;
                    } else if (jetSki->diveState == 4) {
                        jetSki->trickState = 5;
                        lbl_80629018[racer] = 5;
                    } else if (jetSki->diveState == 3 && jetSki->numSubmergedHullPoints == NUM_HULL_POINTS) {
                        jetSki->trickState = 11;
                        lbl_80620278[racer] = 6;
                        if (lbl_80620288[racer] % 15 == 0) {
                            AddTurboMeter(racer, 15);
                        }
                        lbl_80620288[racer]++;
                    } else if (jetSki->diveState == 3 && lbl_80620278[racer] != 0) {
                        jetSki->trickState = 11;
                        lbl_80620278[racer]--;
                        if (lbl_80620288[racer] % 15 == 0) {
                            AddTurboMeter(racer, 15);
                        }
                        lbl_80620288[racer]++;
                    } else if (jetSki->numSubmergedHullPoints == NUM_HULL_POINTS && jetSki->diveFrameCounter > 5 &&
                               (jetSki->input.held & PAD_TRIGGER_L) && (jetSki->input.held & PAD_TRIGGER_R)) {
                        jetSki->trickState = 26;
                    } else if (jetSki->anim != ANIM_HEEL_CLICKER && !(jetSki->anim >= ANIM_LEFT_CANCAN && jetSki->anim <= ANIM_FLIP_SUB)) {
                        jetSki->trickState = 0;
                        lbl_80620278[racer] = 0;
                        lbl_80620288[racer] = 0;
                    }
                    break;
            }
        }
    }
    jetSki->contactHistoryBits <<= 4;
    jetSki->contactHistoryBits |= jetSki->impactMagWithCourseGround != 0.0f;
    jetSki->contactHistoryBits |= (jetSki->impactMagWithRamps != 0.0f) << 1;
    jetSki->contactHistoryBits |= (jetSki->impactMagWithWallsMaybe != 0.0f) << 2;
}

void InitJetSkis(void) {
    Mtx m;
    s32 i;

    if (NextGameState != 10) {
        for (i = NumCharactersInRace - 1; i >= 0; i--) {
            JetSkis[i].isCpuControlled = i < NumHumanPlayers ? RacePhaseMaybe == 2 : TRUE;
            JetSkis[i].skipCpuUpdate = NextGameState == 10;
        }
    }
    if (!KeepCourseDataLoadedMaybe) {
        InitJetSkiMemory();
        LoadRiderAnimsFromARAM();
        InitJetSkiModels();
    }
    for (i = 0; i < MAX_RACERS; i++) {
        IsMeterTurboActive[i] = 0;
        lbl_80629018[i] = 0;
    }
    for (i = NumCharactersInRace - 1; i >= 0; i--) {
        GetJetSkiStartMatrix(i, m);
        InitJetSkiForRace(i, m);
        WallHitPredictedAhead[i] = 0;
    }
    for (i = 0; i < NumHumanPlayers; i++) {
        Cameras[i].jetSkiPos.x = JetSkis[i].position.x;
        Cameras[i].jetSkiPos.y = JetSkis[i].position.y;
        Cameras[i].jetSkiPos.z = JetSkis[i].position.z;
        Cameras[i].jetSkiVelXZ.x = JetSkis[i].hullCenterVel.x;
        Cameras[i].jetSkiVelXZ.y = JetSkis[i].hullCenterVel.z;
        Cameras[i].jetSkiForward.x = JetSkis[i].forwardDir.x;
        Cameras[i].jetSkiForward.y = JetSkis[i].forwardDir.y;
        Cameras[i].jetSkiForward.z = JetSkis[i].forwardDir.z;
    }
    for (i = 0; i < MAX_RACERS; i++) {
        lbl_80620278[i] = 0;
        lbl_80620288[i] = 0;
    }
}

void InitJetSkiForRace(s32 racer, Mtx m) {
    JetSki* jetSki = &JetSkis[racer];
    s16 idx = NextGameState == 10 ? 0 : racer;

    jetSki->overlayTexAlphaAtPos = SampleOverlayTexAlphaAt(jetSki->position.x, jetSki->position.z);
    jetSki->riderStateUpdateFunc = NULL;
    jetSki->riderStateAnimFrameFunc = NULL;
    jetSki->setRiderStateFunc = NULL;
    ImpactThresholdsYellowRedBuoysAndBreakables[racer] = DefaultImpactThresholds[0][0][idx];
    ImpactThresholdsCourseOutBuoys[racer] = DefaultImpactThresholds[0][1][idx];
    ImpactThresholdsOtherJetSkis[racer] = DefaultImpactThresholds[0][2][idx];
    ImpactThresholdsWalls[racer] = DefaultImpactThresholds[0][3][idx];
    ImpactThresholdsRampsMaybe[racer] = DefaultImpactThresholds[0][4][idx];
    ImpactThresholdsCourseGroundMaybe[racer] = DefaultImpactThresholds[0][5][idx];
    jetSki->lastStuntAnim = ANIM_NONE;
    jetSki->stuntRepeatCount = 0;
    jetSki->committedCharacter = jetSki->character;
    jetSki->smthCanCollide = 1;
    jetSki->field146_0xea4 = 0.0f;
    jetSki->gravityY = racer < NumHumanPlayers ? -0.19f : -0.2f;
    jetSki->gravityY = NextGameState == 10 ? -0.19f : jetSki->gravityY;
    jetSki->hullVelDamping = 0.992f;
    jetSki->verticalVelocityRetention = 0.835f;
    jetSki->buoyancyForceScale = 0.045f;
    jetSki->buoyancyForceCapScaleMaybe = 0.9f;
    jetSki->hullConstraintSoftness = 0.4f;
    jetSki->field9_0x24 = 1;
    jetSki->lastHullPointIdx = NUM_HULL_POINTS - 1;
    jetSki->lastConstraintIdx = 65;
    jetSki->hullPointsPtr = jetSki->hullPoints;
    jetSki->hullConstraintsPtr = jetSki->hullConstraints;
    jetSki->hullConstraintRestLenPtr = jetSki->hullConstraintRestLen;
    jetSki->turboFramesLeft = 0;
    ResetJetSki(racer, m);
    BuildHullPairConstraints(jetSki, 0, NUM_HULL_POINTS - 1);
    InitHullConstraintRestLengths(jetSki);
    jetSki->collisionProbesMaybe[0].hullApexPoint = &jetSki->hullPoints[4];
    jetSki->collisionProbesMaybe[0].leftBottomPoint = &jetSki->hullPoints[5];
    jetSki->collisionProbesMaybe[0].rightBottomPoint = &jetSki->hullPoints[3];
    jetSki->collisionProbesMaybe[1].hullApexPoint = &jetSki->hullPoints[8];
    jetSki->collisionProbesMaybe[1].leftBottomPoint = &jetSki->hullPoints[7];
    jetSki->collisionProbesMaybe[1].rightBottomPoint = &jetSki->hullPoints[6];
    jetSki->collisionProbesMaybe[2].hullApexPoint = &jetSki->hullPoints[11];
    jetSki->collisionProbesMaybe[2].leftBottomPoint = &jetSki->hullPoints[10];
    jetSki->collisionProbesMaybe[2].rightBottomPoint = &jetSki->hullPoints[9];
    jetSki->collisionProbesMaybe[3].hullApexPoint = &jetSki->hullPoints[1];
    jetSki->collisionProbesMaybe[3].leftBottomPoint = &jetSki->hullPoints[2];
    jetSki->collisionProbesMaybe[3].rightBottomPoint = &jetSki->hullPoints[0];
    jetSki->frameNumOnJetSki = 0;
    jetSki->getUpStruggleFlagMaybe = -1;
    jetSki->landingSlideFramesLeft = 0;
    jetSki->landingSlideEndedMaybe = jetSki->isCpuControlled;
    jetSki->landingSlideDuration = 0;
    jetSki->collisionProbesMaybe[0].prevPos.x = jetSki->collisionProbesMaybe[0].pos.x;
    jetSki->collisionProbesMaybe[0].prevPos.y = jetSki->collisionProbesMaybe[0].pos.y;
    jetSki->collisionProbesMaybe[0].prevPos.z = jetSki->collisionProbesMaybe[0].pos.z;
    jetSki->collisionProbesMaybe[1].prevPos.x = jetSki->collisionProbesMaybe[1].pos.x;
    jetSki->collisionProbesMaybe[1].prevPos.y = jetSki->collisionProbesMaybe[1].pos.y;
    jetSki->collisionProbesMaybe[1].prevPos.z = jetSki->collisionProbesMaybe[1].pos.z;
    jetSki->collisionProbesMaybe[2].prevPos.x = jetSki->collisionProbesMaybe[2].pos.x;
    jetSki->collisionProbesMaybe[2].prevPos.y = jetSki->collisionProbesMaybe[2].pos.y;
    jetSki->collisionProbesMaybe[2].prevPos.z = jetSki->collisionProbesMaybe[2].pos.z;
    jetSki->collisionProbesMaybe[3].prevPos.x = jetSki->collisionProbesMaybe[3].pos.x;
    jetSki->collisionProbesMaybe[3].prevPos.y = jetSki->collisionProbesMaybe[3].pos.y;
    jetSki->collisionProbesMaybe[3].prevPos.z = jetSki->collisionProbesMaybe[3].pos.z;
    InitJetSkiTuningFromCharacter(jetSki);
    jetSki->sideSlipMaybe = jetSki->sideSlipGain * (jetSki->leftDir.x * jetSki->riderAnchorVelMaybe.x + jetSki->leftDir.y * jetSki->riderAnchorVelMaybe.y +
                                                   jetSki->leftDir.z * jetSki->riderAnchorVelMaybe.z);
    jetSki->riderForeAftSwayRatio = jetSki->riderForeAftSway / lbl_805A4880[jetSki->character][2].x;
    jetSki->field197_0x1084 = anotherRand() & 3;
    jetSki->prevPos.x = jetSki->position.x;
    jetSki->prevPos.y = jetSki->position.y;
    jetSki->prevPos.z = jetSki->position.z;
    jetSki->prevForwardDir.x = jetSki->forwardDir.x;
    jetSki->prevForwardDir.y = jetSki->forwardDir.y;
    jetSki->prevForwardDir.z = jetSki->forwardDir.z;
    jetSki->impactStunFramesMaybe = 0;
    jetSki->rollWindupDir = 0;
    jetSki->leftRollWindupFrames = 0;
    jetSki->rightRollWindupFrames = 0;
    jetSki->barrelRollImpulsePrev.x = jetSki->barrelRollImpulsePrev.y = jetSki->barrelRollImpulsePrev.z = 0.0f;
}

// Where a racer starts: on the podium line in state 10, else on the grid behind the start buoy.
// TODO: the grid position at the end is not matched: the original reloads forwardDirXZ after storing z
void GetJetSkiStartMatrix(s32 racer, Mtx m) {
    Buoy* buoy;
    f32 side;
    f32 back;
    f32 x;
    f32 y;
    f32 z;
    s32 grid;

    if (NextGameState == 10) {
        if (ChampionshipLost) {
            x = 0.5f * (RacingLineLap2BuoyArray[0].initPosition.x + RacingLineLap3BuoyArray[0].initPosition.x);
            y = CurrentWaterLevel;
            z = 0.5f * (RacingLineLap2BuoyArray[0].initPosition.y + RacingLineLap3BuoyArray[0].initPosition.y);
            MTXLookAt2(m, RacingLineLap2BuoyArray[0].forwardDirXZ.x, 0.0f, RacingLineLap2BuoyArray[0].forwardDirXZ.y, 0.0f, 1.0f, 0.0f, x,
                       y, z);
            return;
        }
        switch (racer) {
            case 0:
                buoy = RacingLineLap1BuoyArray;
                break;
            case 1:
                buoy = RacingLineLap2BuoyArray;
                break;
            case 2:
                buoy = RacingLineLap3BuoyArray;
                break;
        }
        MTXLookAt2(m, buoy->forwardDirXZ.x, 0.0f, buoy->forwardDirXZ.y, 0.0f, 1.0f, 0.0f, buoy->initPosition.x, CurrentWaterLevel,
                   buoy->initPosition.y);
        return;
    }
    if (NumCharactersInRace == 1) {
        side = 0.0f;
        back = -512.0f;
        if (GameKind_80690fe6 != 2 && CourseId == 0) {
            back -= 512.0f;
        }
    } else if (NumCharactersInRace == 2 && NumHumanPlayers > 1) {
        if (racer == 0) {
            side = 48.0f;
            back = -512.0f;
        } else {
            side = -48.0f;
            back = -512.0f;
        }
        side += 52.0f;
        if (CourseId == 0) {
            back -= 512.0f + 96.0f * racer;
        }
    } else if (NumCharactersInRace == 3 && NumHumanPlayers > 1) {
        switch (racer) {
            case 0:
                side = 48.0f;
                back = -512.0f;
                break;
            case 1:
                side = -48.0f;
                back = -512.0f;
                break;
            case 2:
                side = 0.0f;
                back = -700.0f;
                break;
        }
        side += 52.0f;
    } else if (NumCharactersInRace == 4 && NumHumanPlayers > 1) {
        switch (racer) {
            case 0:
                side = 48.0f;
                back = -512.0f;
                break;
            case 1:
                side = -48.0f;
                back = -512.0f;
                break;
            case 2:
                side = 48.0f;
                back = -700.0f;
                break;
            case 3:
                side = -48.0f;
                back = -700.0f;
                break;
        }
        side += 52.0f;
    } else if (NumCharactersInRace > 4) {
        grid = StartingGrid[racer];
        if (!StartGridSideFlippedMaybe) {
            side = 52.0f + (64.0f - 128.0f * (grid & 1));
            side -= 32.0f * (grid >> 1);
        } else {
            side = (-64.0f + 128.0f * (grid & 1)) - 52.0f;
            side += 32.0f * (grid >> 1);
        }
        back = -512.0f - (NumCharactersInRace - 4) * 80 + 80.0f * (NumCharactersInRace - 1 - grid);
    } else if (GameKind_80690fe6 == 0) {
        grid = StartingGrid[racer];
        if (!StartGridSideFlippedMaybe) {
            side = 52.0f + (64.0f - 128.0f * (grid & 1));
            if (grid >= 2) {
                side -= 32.0f;
            }
        } else {
            side = (-64.0f + 128.0f * (grid & 1)) - 52.0f;
            if (grid >= 2) {
                side += 32.0f;
            }
        }
        back = -512.0f + 80.0f * (NumCharactersInRace - 1 - grid);
    } else {
        side = 52.0f + (64.0f - 128.0f * (racer & 1));
        back = -512.0f + 80.0f * racer;
    }
    buoy = &RacingLineLap1BuoyArray[StartFinishBuoyIndex];
    x = back * buoy->forwardDirXZ.x + (buoy->initPosition.x + side * buoy->sideDirXZ.x);
    y = CurrentWaterLevel;
    z = back * buoy->forwardDirXZ.y + (buoy->initPosition.y + side * buoy->sideDirXZ.y);
    MTXLookAt2(m, buoy->forwardDirXZ.x, 0.0f, buoy->forwardDirXZ.y, 0.0f, 1.0f, 0.0f, x, y, z);
}

void InitJetSkiTuningFromCharacter(JetSki* jetSki) {
    s16 c = NextGameState == 10 ? 0 : jetSki->committedCharacter;
    f32 accel;
    s32 i;

    if (jetSki->isCpuControlled) {
        jetSki->stationFactorNear = CpuStationFactorNear[c];
        jetSki->stationFactorFar = CpuStationFactorFar[c];
        jetSki->lateralVelocityRetentionBase = CpuLateralVelocityRetention[c];
    } else {
        jetSki->stationFactorNear = StationFactorNear[c];
        jetSki->stationFactorFar = StationFactorFar[c];
        jetSki->lateralVelocityRetentionBase =
            LateralVelocityRetentionMin[c] + jetSki->dragginess * (LateralVelocityRetentionMax[c] - LateralVelocityRetentionMin[c]) / 11.0f;
    }
    jetSki->lateralVelocityRetention = jetSki->lateralVelocityRetentionBase;
    jetSki->field147_0xea8 = lbl_80171F48[c];
    jetSki->pitchTorqueOffAxisFalloff = (1.0f / 1.2f) * PitchTorqueOffAxisFalloff[c];
    jetSki->pitchTorqueGainFwd = PitchTorqueGainFwd[c];
    jetSki->pitchTorqueGainBack = PitchTorqueGainBack[c];
    jetSki->turnBoostMaxSpeed = TurnBoostMaxSpeed[c];
    jetSki->turnBoostAmount = TurnBoostAmount[c];
    if (jetSki->isCpuControlled) {
        jetSki->turnTightness = CpuTurnTightness[c];
        jetSki->slipRollGain = jetSki->slipRollGainBase = CpuSlipRollGain[c];
        jetSki->sideSlipGain = CpuSideSlipGain[c];
    } else {
        jetSki->turnTightness = TurnTightnessLoose[c] + jetSki->looseTight * (TurnTightnessTight[c] - TurnTightnessLoose[c]) / 11.0f;
        jetSki->slipRollGain = jetSki->slipRollGainBase =
            1.5f * (SlipRollGainMin[c] + jetSki->dragginess * (SlipRollGainMax[c] - SlipRollGainMin[c]) / 11.0f);
        jetSki->sideSlipGain = 1.5f * (SideSlipGainMin[c] + jetSki->dragginess * (SideSlipGainMax[c] - SideSlipGainMin[c]) / 11.0f);
    }
    jetSki->noThrottleTurnTightness = NoThrottleTurnTightness[c];
    accel = jetSki->accelSpeed / 11.0f;
    if (jetSki->isCpuControlled) {
        jetSki->zeroSpeedThrustRatio = CpuZeroSpeedThrustRatio[c];
        jetSki->turboEffectModifier = CpuTurboEffectModifier[c];
        jetSki->peakThrustSpeed = accel * KMH(100.0f - CpuPeakThrustSpeed[c]) + KMH(CpuPeakThrustSpeed[c]);
        jetSki->maxSpeedModifier = CpuMaxSpeedModifier[c];
        jetSki->baseSpeedFactor = jetSki->maxSpeedModifier + CpuBaseSpeedFactorOffset[c];
    } else {
        jetSki->zeroSpeedThrustRatio = ZeroSpeedThrustRatioMin[c] + accel * (ZeroSpeedThrustRatioMax[c] - ZeroSpeedThrustRatioMin[c]);
        jetSki->turboEffectModifier = TurboEffectModifierMin[c] + accel * (TurboEffectModifierMax[c] - TurboEffectModifierMin[c]);
        jetSki->peakThrustSpeed = KMH(PeakThrustSpeedMin[c]) + accel * KMH(PeakThrustSpeedMax[c] - PeakThrustSpeedMin[c]);
        jetSki->maxSpeedModifier = MaxSpeedModifierMin[c] + jetSki->dragginess * (MaxSpeedModifierMax[c] - MaxSpeedModifierMin[c]) / 11.0f;
        jetSki->baseSpeedFactor = jetSki->maxSpeedModifier + BaseSpeedFactorOffset[c];
    }
    jetSki->zeroSpeedThrust = jetSki->maxSpeedModifier * jetSki->zeroSpeedThrustRatio;
    if (jetSki->peakThrustSpeed != 0.0f) {
        jetSki->belowPeakCurvePhaseScale = 2048.0f / jetSki->peakThrustSpeed;
        jetSki->belowPeakThrustDip = 0.5f * (1.0f - jetSki->zeroSpeedThrustRatio);
    }
    if (KMH(100.0f) - jetSki->peakThrustSpeed != 0.0f) {
        jetSki->abovePeakCurvePhaseScale = 1024.0f / (KMH(100.0f) - jetSki->peakThrustSpeed);
        jetSki->abovePeakThrustDrop = 1.0f - jetSki->turboEffectModifier;
    }
    SetHullStationFactorsByDistance(jetSki, jetSki->position.x, jetSki->position.y, jetSki->position.z);
    for (i = NUM_HULL_POINTS - 1; i >= 0; i--) {
        jetSki->baseStationFactorsMaybe[i] = jetSki->hullPoints[i].stationFactorMaybe;
    }
}

// TODO: two loads are swapped where the probe positions are computed.
void ResetJetSki(s32 racer, Mtx m) {
    JetSki* jetSki = &JetSkis[racer];
    s32 i;
    HullPoint* p;
    f32 x;
    f32 y;
    f32 z;

    p = jetSki->hullPointsPtr;
    for (i = 0; i < NUM_HULL_POINTS; i++) {
        p->pos.x = HullLocalOffsets[i].x;
        p->pos.y = HullLocalOffsets[i].y;
        p->pos.z = HullLocalOffsets[i].z;
        p++;
    }
    ResetHullPointVelsAndCenterPosition(jetSki);
    x = jetSki->position.x;
    y = jetSki->position.y;
    z = jetSki->position.z;
    jetSki->position.x = m[0][0] * x + m[0][1] * y + m[0][2] * z + m[0][3];
    jetSki->position.y = m[1][0] * x + m[1][1] * y + m[1][2] * z + m[1][3];
    jetSki->position.z = m[2][0] * x + m[2][1] * y + m[2][2] * z + m[2][3];
    jetSki->prevFramePosition.x = 0.001f + jetSki->position.x;
    jetSki->prevFramePosition.y = 0.001f + jetSki->position.y;
    jetSki->prevFramePosition.z = 0.001f + jetSki->position.z;
    for (i = NUM_HULL_POINTS - 1; i >= 0; i--) {
        x = jetSki->hullPoints[i].pos.x;
        y = jetSki->hullPoints[i].pos.y;
        z = jetSki->hullPoints[i].pos.z;
        jetSki->hullPoints[i].pos.x = m[0][0] * x + m[0][1] * y + m[0][2] * z + m[0][3];
        jetSki->hullPoints[i].pos.y = m[1][0] * x + m[1][1] * y + m[1][2] * z + m[1][3];
        jetSki->hullPoints[i].pos.z = m[2][0] * x + m[2][1] * y + m[2][2] * z + m[2][3];
    }
    jetSki->trickTorque = jetSki->diveFrameCounter = jetSki->upsideDownFlipCount = jetSki->numFramesInAir = jetSki->inputEnabledMaybe =
        jetSki->curSpeed = jetSki->onRampMaybe = jetSki->maxAchievedSpeed = jetSki->velocity.x = jetSki->velocity.y = jetSki->velocity.z =
            jetSki->acceleration.x = jetSki->acceleration.y = jetSki->acceleration.z = jetSki->input.stickX = jetSki->input.stickY =
                jetSki->input.held = jetSki->input.pressed = jetSki->riderHeadUnderwaterPrev = jetSki->riderHeadUnderwater =
                    jetSki->smoothedStickX = jetSki->field211_0x10ac = jetSki->field212_0x10b0 = jetSki->effectiveTurnRate =
                        jetSki->animFrame = jetSki->lastStuntAnimFrame = jetSki->stillFramesBeforeIdle = jetSki->holdOnFrames =
                            jetSki->numFramesAccelOnGround = jetSki->framesBeached = jetSki->animLoopRepeatCount =
                                jetSki->landingCountdownMaybe = jetSki->airTrickStarted = jetSki->capsizeTimerMaybe =
                                    jetSki->crashPendingMaybe = jetSki->fallOntoGroundMaybe = jetSki->hullStationFactorsModifiedMaybe =
                                        jetSki->hitOtherJetSkiMaybe = jetSki->stickCircleCountCCW = jetSki->stickCircleCountCW =
                                            jetSki->throtte = jetSki->throttleHeld = jetSki->turboBarNormalized = jetSki->field73_0xd70 =
                                                jetSki->animBlendFactor = jetSki->unk10B8 = jetSki->rumbleContactLatch = 0;
    jetSki->impactSfxMaybe = -1;
    jetSki->collNormal.x = jetSki->collNormal.y = jetSki->collNormal.z = 0.0f;
    jetSki->stickPitchTorque = 0.0f;
    jetSki->airSpinAmountMaybe = 0.0f;
    jetSki->isUpsideDown = jetSki->wasUpsideDown = 0;
    jetSki->getUpHoldTimerMaybe = 10;
    jetSki->requestedAnimMaybe = ANIM_NONE;
    jetSki->lastNewStickDirMask = 8;
    jetSki->trickState = 0;
    jetSki->someCommandMaybe_0xedc = 0;
    jetSki->crouchDipFactor = 1.0f;
    jetSki->diveState = 0;
    jetSki->lastFrameLeft = jetSki->lastFrameRight = jetSki->lastFrameUp = jetSki->lastFrameDown = jetSki->lastFrameDownWithoutA =
        GameStateFrameCounter;
    jetSki->throttleForceScale = 1.0f;
    jetSki->field142_0xe8c = -1;
    jetSki->int_0xde8 = -1;
    jetSki->fallenRecoveryCounter = -1;
    jetSki->justLeftWater = 0;
    jetSki->justEnteredWater = 0;
    jetSki->wasWet = 1;
    jetSki->isWet = 1;
    jetSki->numSubmergedHullPoints = 8;
    jetSki->lowSpeedYawForce = 0.0f;
    jetSki->hullBuoyancyHeightOffsetMaybe = CurrentWaterLevel;
    RecomputeJetSkiBasisFromHullPoints(jetSki);
    jetSki->throttleForwardComponent.x = jetSki->forwardDir.x;
    jetSki->throttleForwardComponent.y = jetSki->forwardDir.y;
    jetSki->throttleForwardComponent.z = jetSki->forwardDir.z;
    jetSki->smthLeftRightTurnVector.x = jetSki->smthLeftRightTurnVector.y = jetSki->smthLeftRightTurnVector.z = 0.0f;
    jetSki->simulateHandlebar = 1;
    x = jetSki->position.x + 2.0f * jetSki->upDir.x;
    y = jetSki->position.y + 2.0f * jetSki->upDir.y;
    z = jetSki->position.z + 2.0f * jetSki->upDir.z;
    jetSki->collisionProbesMaybe[0].pos.x = x + 27.0f * jetSki->forwardDir.x;
    jetSki->collisionProbesMaybe[0].pos.y = y + 27.0f * jetSki->forwardDir.y;
    jetSki->collisionProbesMaybe[0].pos.z = z + 27.0f * jetSki->forwardDir.z;
    jetSki->collisionProbesMaybe[1].pos.x = x + 9.0f * jetSki->forwardDir.x;
    jetSki->collisionProbesMaybe[1].pos.y = y + 9.0f * jetSki->forwardDir.y;
    jetSki->collisionProbesMaybe[1].pos.z = z + 9.0f * jetSki->forwardDir.z;
    jetSki->collisionProbesMaybe[2].pos.x = x + -9.0f * jetSki->forwardDir.x;
    jetSki->collisionProbesMaybe[2].pos.y = y + -9.0f * jetSki->forwardDir.y;
    jetSki->collisionProbesMaybe[2].pos.z = z + -9.0f * jetSki->forwardDir.z;
    jetSki->collisionProbesMaybe[3].pos.x = x + -27.0f * jetSki->forwardDir.x;
    jetSki->collisionProbesMaybe[3].pos.y = y + -27.0f * jetSki->forwardDir.y;
    jetSki->collisionProbesMaybe[3].pos.z = z + -27.0f * jetSki->forwardDir.z;
    for (i = 3; i >= 0; i--) {
        jetSki->collisionProbesMaybe[i].vel.x = jetSki->collisionProbesMaybe[i].vel.y = jetSki->collisionProbesMaybe[i].vel.z = 0.0f;
    }
    jetSki->anim = ANIM_REGULAR;
    ResetRiderPoseStateMaybe(racer);
    jetSki->stuntHoldBonusCount = 0;
    jetSki->stuntHoldBonusTimer = 0.0f;
    jetSki->riderVertSwayRest = lbl_805A4880[jetSki->character][2].z;
}

void ResetHullPointVelsAndCenterPosition(JetSki* jetSki) {
    HullPoint* p;
    f32 x;
    f32 y;
    f32 z;
    f32 n;

    jetSki->hullSubstepSpeed = jetSki->hullCenterVel.x = jetSki->hullCenterVel.y = jetSki->hullCenterVel.z = jetSki->hullMoveDir.x =
        jetSki->hullMoveDir.y = jetSki->hullMoveDir.z = x = y = z = 0.0f;
    for (p = &jetSki->hullPointsPtr[jetSki->lastHullPointIdx]; p >= jetSki->hullPointsPtr; p--) {
        x += p->pos.x;
        y += p->pos.y;
        z += p->pos.z;
        p->vel.x = p->vel.y = p->vel.z = 0.0f;
        p->flags = 0;
    }
    n = jetSki->lastHullPointIdx + 1;
    jetSki->position.x = x / n;
    jetSki->position.y = y / n;
    jetSki->position.z = z / n;
}

void SetHullStationFactorsByDistance(JetSki* jetSki, f32 x, f32 y, f32 z) {
    f32 dist[NUM_HULL_POINTS];
    f32 maxDist;
    f32 scale;
    s32 i;

    maxDist = 0.0f;
    for (i = jetSki->lastHullPointIdx; i >= 0; i--) {
        HullPoint* p = &jetSki->hullPointsPtr[i];
        f32 dx = p->pos.x - x;
        f32 dy = p->pos.y - y;
        f32 dz = p->pos.z - z;

        dist[i] = sqrtf(dx * dx + dy * dy + dz * dz);
        if (dist[i] > maxDist) {
            maxDist = dist[i];
        }
    }
    scale = (jetSki->stationFactorFar - jetSki->stationFactorNear) / maxDist;
    for (i = jetSki->lastHullPointIdx; i >= 0; i--) {
        jetSki->hullPointsPtr[i].stationFactorMaybe = jetSki->stationFactorNear + scale * dist[i];
    }
}
