#include <dolphin.h>
#include <math.h>
#include <string.h>
#include "placeholder.h"
#include <wr/buoy.h>
#include <wr/camera.h>
#include <wr/coursecollision.h>
#include <wr/cpuracerstate.h>
#include <wr/jetski.h>
#include <wr/wrMath.h>
#include <wr/racecontext.h>
#include <wr/rideranim.h>
#include <wr/wrAnimal.h>
#include <wr/wrCollision.h>
#include <wr/wrJetSkiCpu.h>
#include <wr/wrRaceLogic.h>
#include <wr/wrRaceSfx.h>
#include <wr/wrRiderAnim.h>
#include <wr/wrRumble.h>
#include <wr/wrSoundQueue.h>
#include <wr/wrWater.h>
#include <wr/wrjetski.h>

// The jet skis: input, the hull's point-and-constraint physics, tricks, and the setup of a race.

#define NUM_HULL_POINTS 12
#define MAX_RACERS 8

// Speeds are in units per physics substep; there are 4 substeps per frame
#define SUBSTEPS 4
#define KMH(x) (KMH_TO_UNITS(x) / SUBSTEPS)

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
extern int StartingGrid[MAX_RACERS];
extern f32 SinTable[4096];
extern u8 WallHitPredictedAhead[];
extern u16 RiderAnimEventFrames[][21];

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
extern const s32 WallHitLookAheadFrames;

extern const s16 GetUpHoldActionFrames[];
extern const s16 GetUpStruggleHoldActionFrames[];
extern s16 GetUpMinFrames;
extern s16 TrickStickWindowFrames;
extern f32 ImpactThresholdAnimScaleMaybe[];

// Not decompiled yet: these signatures come from the calls in this file.
u8 SampleOverlayTexAlphaAt(s32 x, s32 z);
void UpdateRaceSfx(void);
void InitJetSkiMemory(void);
void LoadRiderAnimsFromARAM(void);
void InitJetSkiModels(void);
void BuildHullPairConstraints(JetSki* jetSki, s32 first, s32 last);
void InitHullConstraintRestLengths(JetSki* jetSki);
void UpdateRiderPoseAndJoints(s32 racer);

#include "wrjetskiData.h"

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
s32 QuadraticScalingTo70AndRounding(f32 x);
void UpdateCpuAndInputForRacer(s32 racer);
void CpuControlJetSki(s32 racer);
void PlayerControlJetSki(s32 racer, s32 pad);
void ProcessJetSkiInput_800948e0(s16 racer);
void CollideRacersWithEachOther(void);
void TranslateHullPoints(f32 x, f32 y, f32 z, JetSki* jetSki);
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
            PredictWallHitAhead(i, WallHitLookAheadFrames);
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
    UpdateRaceSfx();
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

#define COS_TABLE(a) SinTable[((a) + 0x400) & 0xFFF]
#define SIN_TABLE(a) SinTable[(a) & 0xFFF]

#define ADD_HULL_VEL(i, dx, dy, dz)                                                                                     \
    do {                                                                                                                \
        jetSki->hullPoints[i].vel.x += (dx);                                                                            \
        jetSki->hullPoints[i].vel.y += (dy);                                                                            \
        jetSki->hullPoints[i].vel.z += (dz);                                                                            \
    } while (0)

#define SUB_HULL_VEL(i, dx, dy, dz)                                                                                     \
    do {                                                                                                                \
        jetSki->hullPoints[i].vel.x -= (dx);                                                                            \
        jetSki->hullPoints[i].vel.y -= (dy);                                                                            \
        jetSki->hullPoints[i].vel.z -= (dz);                                                                            \
    } while (0)

#define SAVE_PROBE_PREV_POS(i)                                                                                          \
    do {                                                                                                                \
        jetSki->collisionProbesMaybe[i].prevPos.x = jetSki->collisionProbesMaybe[i].pos.x;                              \
        jetSki->collisionProbesMaybe[i].prevPos.y = jetSki->collisionProbesMaybe[i].pos.y;                              \
        jetSki->collisionProbesMaybe[i].prevPos.z = jetSki->collisionProbesMaybe[i].pos.z;                              \
    } while (0)

// The change of velocity that turns point `from` around the barrel roll's axis by `angle`
#define BARREL_ROLL_IMPULSE(from)                                                                                       \
    do {                                                                                                                \
        PSVECSubtract(&(from), &center, &radial);                                                                       \
        PSVECCrossProduct(&axis, &radial, &tangent);                                                                    \
        PSVECScale(&radial, &cosPart, COS_TABLE(angle));                                                                \
        PSVECScale(&tangent, &sinPart, SIN_TABLE(angle));                                                               \
        PSVECAdd(&cosPart, &sinPart, &rotated);                                                                         \
        PSVECSubtract(&rotated, &radial, &impulse);                                                                     \
        PSVECScale(&impulse, &impulse, rollScale);                                                                      \
    } while (0)

// fabricated: the frame has a `Vec` slot under the last sqrtf's, from an inline expanded after it
static inline void ApplyLowSpeedYaw(JetSki* jetSki) {
    Vec f;

    f.x = jetSki->lowSpeedYawForce * jetSki->leftDir.x;
    f.y = jetSki->lowSpeedYawForce * jetSki->leftDir.y;
    f.z = jetSki->lowSpeedYawForce * jetSki->leftDir.z;
    if (jetSki->isCpuControlled) {
        f.x *= 4.0f;
        f.y *= 4.0f;
        f.z *= 4.0f;
    }
    SUB_HULL_VEL(3, f.x, f.y, f.z);
    SUB_HULL_VEL(4, f.x, f.y, f.z);
    SUB_HULL_VEL(5, f.x, f.y, f.z);
    ADD_HULL_VEL(0, f.x, f.y, f.z);
    ADD_HULL_VEL(1, f.x, f.y, f.z);
    ADD_HULL_VEL(2, f.x, f.y, f.z);
}

// One physics substep of one racer: thrust, torques from the rider and the tricks, buoyancy, collisions, integration.
// `t` holds the thrust and, much later, the trick's half gravity: a fresh local there rotates the volatile registers.
// TODO: the stickY / 70 test assigns `s` in the condition, which is not this file's habit; the user accepted it
// because no plain spelling was found. Plain `s = ...; if (s < 0.0f)` gives 4 wrong lines, registers only: ours
// divides into f4 and gives the later values of `s` f2; the original keeps them all in f4. Tried: x, y, z, t,
// grav or a fresh `stick` local for the stick value (and `s` for the product), `s = s * s`, `0.0f > s`, an int
// local for stickY, other -proc models. `s = jetSki->input.stickY; s /= 70.0f;` gets the f4 chain but converts
// into f4 too (2 lines).
void ApplyForcesAndStepJetSkiPhysics(s32 racer) {
    JetSki* jetSki = &JetSkis[racer];
    u8 _2[8]; // unused, needed for the stack frame size
    Vec p0;
    Vec p1;
    Vec p2;
    Vec apexOffset;
    Vec mid;
    Vec center;
    Vec axis;
    Vec radial;
    Vec rotated;
    Vec tangent;
    Vec cosPart;
    Vec sinPart;
    Vec impulse;
    Vec delta;
    HullPoint* p;
    s32 angle;
    s32 i;
    f32 one;
    f32 x;
    f32 y;
    f32 z;
    f32 s;
    f32 t;
    f32 grav;
    f32 rollScale;
    f32 heightOffset;

    if (jetSki->numFramesAccelOnGround >= 40) {
        t = jetSki->baseSpeedFactor;
    } else if (0.0f != jetSki->impactMagWithCourseGround) {
        t = lbl_806908B8 * jetSki->baseSpeedFactor;
    } else {
        if (jetSki->hullSubstepSpeed >= KMH(100.0f)) {
            t = jetSki->turboEffectModifier * jetSki->maxSpeedModifier;
        } else if (jetSki->hullSubstepSpeed >= jetSki->peakThrustSpeed) {
            t = jetSki->maxSpeedModifier *
                (1.0f - jetSki->abovePeakThrustDrop *
                            (1.0f - COS_TABLE((s32)(jetSki->abovePeakCurvePhaseScale * (jetSki->hullSubstepSpeed - jetSki->peakThrustSpeed)))));
        } else {
            t = jetSki->maxSpeedModifier *
                (1.0f - jetSki->belowPeakThrustDip *
                            (1.0f - COS_TABLE((s32)(jetSki->belowPeakCurvePhaseScale * (jetSki->peakThrustSpeed - jetSki->hullSubstepSpeed)))));
        }
        t += jetSki->turboBarNormalized;
        t *= sqrtf(1.0f - jetSki->forwardDir.y * jetSki->forwardDir.y);
        if (!((jetSki->hullPoints[2].flags | jetSki->hullPoints[0].flags) & 1)) {
            t *= 0.75f;
            if (jetSki->isCpuControlled) {
                t *= 1.25f;
            }
        }
        t *= jetSki->throttleForceScale;
        if (jetSki->isCpuControlled && !RaceContexts[racer].raceFinished) {
            t = GetCpuRubberBandSpeedFactor(jetSki, racer);
        }
        if (jetSki->turboFramesLeft > 0) {
            t = t + 0.25f;
        } else if (jetSki->turboMeter >= 75 && jetSki->throtte != 0 && (jetSki->input.pressed & PAD_TRIGGER_Z)) {
            PlayTurboStartSfx(jetSki->character);
            IsMeterTurboActive[racer] = 1;
            jetSki->turboFramesLeft = 220;
            t = t + 0.25f;
            StartTurboRumble(racer);
        }
    }
    if (jetSki->turboFramesLeft > 0) {
        jetSki->turboFramesLeft--;
        if (jetSki->turboFramesLeft == 0 && IsMeterTurboActive[racer] != 0) {
            AddTurboMeter(racer, -75);
            FlushPendingTurboMeterGain(racer);
            IsMeterTurboActive[racer] = 0;
        }
    }
    if (jetSki->throtte != 0) {
        jetSki->throttleHeld = t;
    } else if (RaceContexts[racer].raceFinished && racer < NumHumanPlayers) {
        if (jetSki->throttleHeld > 0.002f) {
            jetSki->throttleHeld -= 0.002f;
        } else {
            jetSki->throttleHeld = 0.0f;
        }
    } else if (NextGameState == 10) {
        if (jetSki->throttleHeld > 0.002f && jetSki->anim != ANIM_FALLEN) {
            jetSki->throttleHeld -= 0.002f;
        } else {
            jetSki->throttleHeld = 0.0f;
        }
    } else if (jetSki->throttleHeld >= 0.55f && jetSki->anim != ANIM_FALLEN) {
        jetSki->throttleHeld -= 0.015f;
    } else if (jetSki->throttleHeld > 0.0035f && jetSki->anim != ANIM_FALLEN) {
        jetSki->throttleHeld -= 0.0035f;
    } else {
        jetSki->throttleHeld = 0.0f;
    }
    jetSki->throttleForwardComponent.x = jetSki->steerCos * jetSki->forwardDir.x;
    jetSki->throttleForwardComponent.y = jetSki->steerCos * jetSki->forwardDir.y;
    jetSki->throttleForwardComponent.z = jetSki->steerCos * jetSki->forwardDir.z;
    jetSki->smthLeftRightTurnVector.x = jetSki->steerSin * jetSki->leftDir.x;
    jetSki->smthLeftRightTurnVector.y = jetSki->steerSin * jetSki->leftDir.y;
    jetSki->smthLeftRightTurnVector.z = jetSki->steerSin * jetSki->leftDir.z;
    x = jetSki->throttleForwardComponent.x + jetSki->smthLeftRightTurnVector.x;
    y = jetSki->throttleForwardComponent.y + jetSki->smthLeftRightTurnVector.y;
    z = jetSki->throttleForwardComponent.z + jetSki->smthLeftRightTurnVector.z;
    s = 0.0f;
    if (x * x + z * z) {
        s = jetSki->throttleHeld / sqrtf(x * x + z * z);
    }
    x *= 0.8f * s;
    y *= 0.8f * jetSki->throttleHeld;
    z *= 0.8f * s;
    if (jetSki->isCpuControlled) {
        x *= 4.0f;
        y *= 4.0f;
        z *= 4.0f;
    }
    ADD_HULL_VEL(2, x, y, z);
    ADD_HULL_VEL(0, x, y, z);
    if (0.0f != jetSki->stickPitchTorque) {
        x = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;
        y = jetSki->riderJoints[JOINT_PELVIS].pos.y - jetSki->position.y;
        z = jetSki->riderJoints[JOINT_PELVIS].pos.z - jetSki->position.z;
        s = x * jetSki->forwardDir.x + y * jetSki->forwardDir.y + z * jetSki->forwardDir.z;
        x -= s * jetSki->forwardDir.x;
        y -= s * jetSki->forwardDir.y;
        z -= s * jetSki->forwardDir.z;
        one = 1.0f;
        s = one / sqrtf(x * x + y * y + z * z);
        x *= s;
        y *= s;
        z *= s;
        s = x * jetSki->upDir.x + y * jetSki->upDir.y + z * jetSki->upDir.z;
        s *= s;
        one = s > one ? one : s;
        s = jetSki->stickPitchTorque * (1.0f - jetSki->pitchTorqueOffAxisFalloff * sqrtf(1.0f - one * one));
        x *= s;
        y *= s;
        z *= s;
        if (jetSki->isCpuControlled) {
            x *= 4.0f;
            y *= 4.0f;
            z *= 4.0f;
        }
        SUB_HULL_VEL(7, x, y, z);
        SUB_HULL_VEL(6, x, y, z);
        ADD_HULL_VEL(10, x, y, z);
        ADD_HULL_VEL(9, x, y, z);
        x *= 3.0f;
        y *= 3.0f;
        z *= 3.0f;
        SUB_HULL_VEL(5, x, y, z);
        SUB_HULL_VEL(3, x, y, z);
        ADD_HULL_VEL(2, x, y, z);
        ADD_HULL_VEL(0, x, y, z);
    }
    if (jetSki->anim == ANIM_FALLEN) {
        if (jetSki->upDir.y < 0.6f && jetSki->upDir.y > -0.6f &&
            ((jetSki->curSpeed < KMH_TO_UNITS(15.0f) && jetSki->numSubmergedHullPoints >= 4) || jetSki->fallenRecoveryCounter >= GetUpMinFrames)) {
            if (jetSki->isCpuControlled) {
                jetSki->hullPoints[1].vel.y += 0.6f;
                jetSki->hullPoints[4].vel.y += 0.6f;
                jetSki->hullPoints[8].vel.y += 0.6f;
                jetSki->hullPoints[11].vel.y += 0.6f;
                grav = 4.0f * jetSki->gravityY;
            } else {
                jetSki->hullPoints[1].vel.y += 0.15f;
                jetSki->hullPoints[4].vel.y += 0.15f;
                jetSki->hullPoints[8].vel.y += 0.15f;
                jetSki->hullPoints[11].vel.y += 0.15f;
                grav = jetSki->gravityY;
            }
        } else {
            if (jetSki->isCpuControlled) {
                grav = 4.0f * jetSki->gravityY;
            } else {
                grav = jetSki->gravityY;
            }
            jetSki->hullPoints[1].vel.y += grav;
            jetSki->hullPoints[4].vel.y += grav;
            jetSki->hullPoints[8].vel.y += grav;
            jetSki->hullPoints[11].vel.y += grav;
        }
        jetSki->hullPoints[5].vel.y += grav;
        jetSki->hullPoints[7].vel.y += grav;
        jetSki->hullPoints[10].vel.y += grav;
        jetSki->hullPoints[2].vel.y += grav;
        jetSki->hullPoints[3].vel.y += grav;
        jetSki->hullPoints[6].vel.y += grav;
        jetSki->hullPoints[9].vel.y += grav;
        jetSki->hullPoints[0].vel.y += grav;
    } else {
        s = jetSki->slipRollGain * (jetSki->leftDir.x * jetSki->riderAnchorVelMaybe.x + jetSki->leftDir.y * jetSki->riderAnchorVelMaybe.y +
                                    jetSki->leftDir.z * jetSki->riderAnchorVelMaybe.z);
        if (jetSki->diveState == 2 || jetSki->diveState == 1) {
            s = 0.0f;
        }
        grav = jetSki->gravityY + s;
        if (jetSki->isCpuControlled) {
            grav *= 4.0f;
        }
        jetSki->hullPoints[5].vel.y += grav;
        jetSki->hullPoints[7].vel.y += grav;
        jetSki->hullPoints[10].vel.y += grav;
        jetSki->hullPoints[2].vel.y += grav;
        grav = jetSki->gravityY - s;
        if (jetSki->isCpuControlled) {
            grav *= 4.0f;
        }
        jetSki->hullPoints[3].vel.y += grav;
        jetSki->hullPoints[6].vel.y += grav;
        jetSki->hullPoints[9].vel.y += grav;
        jetSki->hullPoints[0].vel.y += grav;
    }
    if (0.0f != jetSki->lowSpeedYawForce) {
        ApplyLowSpeedYaw(jetSki);
    }
    if (jetSki->diveState == 2 || jetSki->diveState == 1) {
        angle = 4096.0f / (lbl_80172308[jetSki->character] * 9);
        grav = 0.5f * jetSki->gravityY;
        if (jetSki->diveState == 1) {
            rollScale = -1.0f;
        } else {
            rollScale = 1.0f;
        }
        if (jetSki->isCpuControlled) {
            rollScale *= 4.0f;
            grav *= 4.0f;
        }
        memcpy(&p0, &jetSki->hullPoints[0].pos, sizeof(Vec));
        memcpy(&p1, &jetSki->hullPoints[1].pos, sizeof(Vec));
        memcpy(&p2, &jetSki->hullPoints[2].pos, sizeof(Vec));
        PSVECAdd(&p0, &p2, &mid);
        PSVECScale(&mid, &mid, 0.5f);
        PSVECSubtract(&p1, &mid, &apexOffset);
        PSVECScale(&apexOffset, &apexOffset, 0.8f);
        PSVECAdd(&mid, &apexOffset, &center);
        PSVECSubtract(&p1, &p0, &radial);
        PSVECSubtract(&p2, &p0, &rotated);
        PSVECCrossProduct(&radial, &rotated, &axis);
        PSVECNormalize(&axis, &axis);
        BARREL_ROLL_IMPULSE(p0);
        PSVECSubtract(&impulse, &jetSki->barrelRollImpulsePrev, &delta);
        s = VECMag(&delta);
        if (s < 0.01f) {
            if (s < 0.001f) {
                s = 0.001f;
            }
            angle *= 2;
            rollScale *= 0.015f / s;
            BARREL_ROLL_IMPULSE(p0);
        } else {
            jetSki->barrelRollImpulsePrev = impulse;
        }
        ADD_HULL_VEL(0, impulse.x, impulse.y - grav, impulse.z);
        ADD_HULL_VEL(9, impulse.x, impulse.y - 0.5f * grav, impulse.z);
        ADD_HULL_VEL(6, impulse.x, impulse.y + 0.2f * grav, impulse.z);
        ADD_HULL_VEL(3, impulse.x, impulse.y + 0.4f * grav, impulse.z);
        BARREL_ROLL_IMPULSE(p1);
        ADD_HULL_VEL(1, impulse.x, impulse.y - 0.5f * grav, impulse.z);
        ADD_HULL_VEL(11, impulse.x, impulse.y - 0.5f * grav, impulse.z);
        ADD_HULL_VEL(8, impulse.x, impulse.y + 0.2f * grav, impulse.z);
        ADD_HULL_VEL(4, impulse.x, impulse.y + 0.4f * grav, impulse.z);
        BARREL_ROLL_IMPULSE(p2);
        ADD_HULL_VEL(2, impulse.x, impulse.y - grav, impulse.z);
        ADD_HULL_VEL(10, impulse.x, impulse.y - 0.5f * grav, impulse.z);
        ADD_HULL_VEL(7, impulse.x, impulse.y + 0.2f * grav, impulse.z);
        ADD_HULL_VEL(5, impulse.x, impulse.y + 0.4f * grav, impulse.z);
    } else if (jetSki->diveState == 4) {
        x = jetSki->trickTorque * jetSki->upDir.x;
        y = jetSki->trickTorque * jetSki->upDir.y;
        z = jetSki->trickTorque * jetSki->upDir.z;
        t = 0.5f * jetSki->gravityY;
        if (jetSki->isCpuControlled) {
            x *= 4.0f;
            y *= 4.0f;
            z *= 4.0f;
            t *= 4.0f;
        }
        ADD_HULL_VEL(3, x, y - t, z);
        ADD_HULL_VEL(4, x, y + t, z);
        ADD_HULL_VEL(5, x, y - t, z);
        SUB_HULL_VEL(0, x, y + t, z);
        SUB_HULL_VEL(1, x, y - t, z);
        SUB_HULL_VEL(2, x, y + t, z);
        jetSki->hullPoints[8].vel.y += t;
        jetSki->hullPoints[11].vel.y += t;
        jetSki->hullPoints[6].vel.y -= t;
        jetSki->hullPoints[7].vel.y -= t;
        jetSki->hullPoints[9].vel.y -= t;
        jetSki->hullPoints[10].vel.y -= t;
    }
    if (jetSki->numSubmergedHullPoints == 0 && jetSki->diveState == 0) {
        s = -0.0045f * (jetSki->hullCenterVel.x * jetSki->upDir.x + jetSki->hullCenterVel.z * jetSki->upDir.z);
        x = 0.3f * (s * jetSki->upDir.x);
        y = 3.0f * (s * jetSki->upDir.y);
        z = 0.3f * (s * jetSki->upDir.z);
        if (jetSki->isCpuControlled) {
            x *= 4.0f;
            y *= 4.0f;
            z *= 4.0f;
        }
        for (p = &jetSki->hullPoints[jetSki->lastHullPointIdx]; p >= jetSki->hullPoints; p--) {
            p->vel.x += x;
            p->vel.y += y;
            p->vel.z += z;
        }
    }
    if (jetSki->diveState == 3 || jetSki->diveState == 5) {
        jetSki->buoyancyForceScale = 0.004f;
    } else {
        s = -0.3f * jetSki->forwardDir.y *
            (jetSki->hullCenterVel.x * jetSki->forwardDir.x + jetSki->hullCenterVel.y * jetSki->forwardDir.y + jetSki->hullCenterVel.z * jetSki->forwardDir.z);
        if (s < 0.0f) {
            s = 0.045f;
        } else if (s > 1.0f) {
            s = 0.01f;
        } else {
            s = 0.045f + (0.01f - 0.045f) * s;
        }
        if (jetSki->buoyancyForceScale < 0.01f) {
            jetSki->buoyancyForceScale += 0.001f;
        } else {
            jetSki->buoyancyForceScale = s;
        }
    }
    heightOffset = jetSki->hullBuoyancyHeightOffsetMaybe;
    ApplyHullBuoyancy(jetSki, jetSki->isCpuControlled, racer, heightOffset);
    if ((s = jetSki->input.stickY / 70.0f) < 0.0f) {
        s *= s;
        jetSki->verticalVelocityRetention = 0.835f + (0.882f - 0.835f) * s;
    } else {
        s *= (jetSki->buoyancyForceScale - 0.01f) / (0.045f - 0.01f);
        jetSki->verticalVelocityRetention = 0.835f + (0.53f - 0.835f) * s;
    }
    CollideHullWithStaticWalls(jetSki, jetSki);
    CollideHullWithStaticTerrain(jetSki, jetSki);
    if (NextGameState != 10) {
        CollideJetSkiWithBuoys(jetSki);
    }
    CollideJetSkiWithCourseOutBuoys(jetSki);
    CollideProbesWithBreakables(racer);
    CollideJetSkiWithAnimals(jetSki);
    if (jetSki->isCpuControlled) {
        for (i = 0; i < 4.0f; i++) {
            CollideHullWithWorldOBBs(jetSki, WorldOBBs, NumWorldOBBs);
            SAVE_PROBE_PREV_POS(0);
            SAVE_PROBE_PREV_POS(1);
            SAVE_PROBE_PREV_POS(2);
            SAVE_PROBE_PREV_POS(3);
            IntegrateHullPointsAndConstraints(jetSki);
        }
    } else {
        CollideHullWithWorldOBBs(jetSki, WorldOBBs, NumWorldOBBs);
        SAVE_PROBE_PREV_POS(0);
        SAVE_PROBE_PREV_POS(1);
        SAVE_PROBE_PREV_POS(2);
        SAVE_PROBE_PREV_POS(3);
        IntegrateHullPointsAndConstraints(jetSki);
    }
    RecomputeJetSkiBasisFromHullPoints(jetSki);
}

// Moves collision probe i to its new place along the hull; its velocity is how far it moved
#define UPDATE_PROBE(i, dist)                                                                                            \
    do {                                                                                                                 \
        f32 old;                                                                                                         \
        probe = &jetSki->collisionProbesMaybe[i];                                                                        \
        old = probe->pos.x;                                                                                              \
        probe->vel.x = (probe->pos.x = x + (dist) * jetSki->forwardDir.x) - old;                                         \
        old = probe->pos.y;                                                                                              \
        probe->vel.y = (probe->pos.y = y + (dist) * jetSki->forwardDir.y) - old;                                         \
        old = probe->pos.z;                                                                                              \
        probe->vel.z = (probe->pos.z = z + (dist) * jetSki->forwardDir.z) - old;                                         \
    } while (0)

// One substep: moves the hull points by their velocities, pulls each constraint's two points back to its rest
// length, then gets the velocities, the center and the direction of motion from where the points ended up.
// TODO: `n` holds the point count and then the squared speed and the speed. The speed has to be a split web of an
// earlier variable (`n`, `along` or `factor`): a fresh `speed` adds an `fmr` on sqrtf's early return.
void IntegrateHullPointsAndConstraints(JetSki* jetSki) {
    HullPoint* p;
    Vec* prev;
    HullPoint* a;
    HullPoint* b;
    HullConstraint* c;
    f32 stiffness;
    f32 x;
    f32 damping;
    f32 y;
    f32 z;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 dist;
    f32 factor;
    f32 sumX;
    f32 sumY;
    f32 sumZ;
    f32 along;
    f32 n;

    damping = jetSki->hullVelDamping;
    for (p = &jetSki->hullPointsPtr[jetSki->lastHullPointIdx], prev = &HullPrevPosScratch[jetSki->lastHullPointIdx]; p >= jetSki->hullPointsPtr; p--, prev--) {
        p->pos.x = (prev->x = p->pos.x) + damping * p->vel.x;
        p->pos.y = (prev->y = p->pos.y) + damping * p->vel.y;
        p->pos.z = (prev->z = p->pos.z) + damping * p->vel.z;
        p->vel.x = p->vel.y = p->vel.z = 0.0f;
    }
    stiffness = 0.5f / (1.0f + jetSki->hullConstraintSoftness * (jetSki->lastHullPointIdx - 1));
    for (c = &jetSki->hullConstraintsPtr[jetSki->lastConstraintIdx]; c >= jetSki->hullConstraintsPtr; c--) {
        a = c->a;
        b = c->b;
        dx = b->pos.x - a->pos.x;
        dy = b->pos.y - a->pos.y;
        dz = b->pos.z - a->pos.z;
        dist = sqrtf(dx * dx + dy * dy + dz * dz);
        factor = c->corrFactorMaybe / dist - stiffness;
        dx *= factor;
        dy *= factor;
        dz *= factor;
        b->vel.x += dx;
        b->vel.y += dy;
        b->vel.z += dz;
        a->vel.x -= dx;
        a->vel.y -= dy;
        a->vel.z -= dz;
    }
    sumX = sumY = sumZ = 0.0f;
    for (p = &jetSki->hullPointsPtr[jetSki->lastHullPointIdx], prev = &HullPrevPosScratch[jetSki->lastHullPointIdx]; p >= jetSki->hullPointsPtr; p--, prev--) {
        p->pos.x += p->vel.x;
        p->pos.y += p->vel.y;
        p->pos.z += p->vel.z;
        x = p->pos.x;
        sumX += x;
        dx = x - prev->x;
        y = p->pos.y;
        sumY += y;
        dy = y - prev->y;
        z = p->pos.z;
        sumZ += z;
        dz = z - prev->z;
        along = (1.0f - p->stationFactorMaybe) * (dx * jetSki->hullMoveDir.x + dy * jetSki->hullMoveDir.y + dz * jetSki->hullMoveDir.z);
        p->vel.x = along * jetSki->hullMoveDir.x + p->stationFactorMaybe * dx;
        p->vel.y = along * jetSki->hullMoveDir.y + p->stationFactorMaybe * dy;
        p->vel.z = along * jetSki->hullMoveDir.z + p->stationFactorMaybe * dz;
    }
    n = jetSki->lastHullPointIdx + 1;
    x = jetSki->position.x;
    dx = (jetSki->position.x = sumX / n) - x;
    jetSki->hullCenterVel.x = dx;
    y = jetSki->position.y;
    dy = (jetSki->position.y = sumY / n) - y;
    jetSki->hullCenterVel.y = dy;
    z = jetSki->position.z;
    dz = (jetSki->position.z = sumZ / n) - z;
    jetSki->hullCenterVel.z = dz;
    if ((n = dx * dx + dy * dy + dz * dz) != 0.0f) {
        n = sqrtf(n);
        jetSki->hullSubstepSpeed = n;
        jetSki->hullMoveDir.x = dx / n;
        jetSki->hullMoveDir.y = dy / n;
        jetSki->hullMoveDir.z = dz / n;
    } else {
        jetSki->hullSubstepSpeed = jetSki->hullMoveDir.x = jetSki->hullMoveDir.y = jetSki->hullMoveDir.z = 0.0f;
    }
}

// The basis comes from the middle ring of hull points, then the collision probes follow it
void RecomputeJetSkiBasisFromHullPoints(JetSki* jetSki) {
    f32 c;
    f32 s;
    f32 scale;
    f32 x;
    f32 y;
    f32 z;
    f32 invLen;
    JetSkiCollisionProbes* probe;

    jetSki->forwardDir.x = jetSki->hullPoints[8].pos.x - jetSki->hullPoints[11].pos.x;
    jetSki->forwardDir.y = jetSki->hullPoints[8].pos.y - jetSki->hullPoints[11].pos.y;
    jetSki->forwardDir.z = jetSki->hullPoints[8].pos.z - jetSki->hullPoints[11].pos.z;
    scale = 1.0f / sqrtf(jetSki->forwardDir.x * jetSki->forwardDir.x + jetSki->forwardDir.y * jetSki->forwardDir.y +
                         jetSki->forwardDir.z * jetSki->forwardDir.z);
    jetSki->forwardDir.x *= scale;
    jetSki->forwardDir.y *= scale;
    jetSki->forwardDir.z *= scale;
    jetSki->upDir.x = jetSki->hullPoints[11].pos.x - 0.5 * (jetSki->hullPoints[9].pos.x + jetSki->hullPoints[10].pos.x);
    jetSki->upDir.y = jetSki->hullPoints[11].pos.y - 0.5 * (jetSki->hullPoints[9].pos.y + jetSki->hullPoints[10].pos.y);
    jetSki->upDir.z = jetSki->hullPoints[11].pos.z - 0.5 * (jetSki->hullPoints[9].pos.z + jetSki->hullPoints[10].pos.z);
    jetSki->leftDir.x = jetSki->upDir.y * jetSki->forwardDir.z - jetSki->upDir.z * jetSki->forwardDir.y;
    jetSki->leftDir.y = jetSki->upDir.z * jetSki->forwardDir.x - jetSki->upDir.x * jetSki->forwardDir.z;
    jetSki->leftDir.z = jetSki->upDir.x * jetSki->forwardDir.y - jetSki->upDir.y * jetSki->forwardDir.x;
    scale = 1.0f / sqrtf(jetSki->leftDir.x * jetSki->leftDir.x + jetSki->leftDir.y * jetSki->leftDir.y + jetSki->leftDir.z * jetSki->leftDir.z);
    jetSki->leftDir.x *= scale;
    jetSki->leftDir.y *= scale;
    jetSki->leftDir.z *= scale;
    jetSki->upDir.x = jetSki->forwardDir.y * jetSki->leftDir.z - jetSki->forwardDir.z * jetSki->leftDir.y;
    jetSki->upDir.y = jetSki->forwardDir.z * jetSki->leftDir.x - jetSki->forwardDir.x * jetSki->leftDir.z;
    jetSki->upDir.z = jetSki->forwardDir.x * jetSki->leftDir.y - jetSki->forwardDir.y * jetSki->leftDir.x;
    if (jetSki->forwardDir.x * jetSki->forwardDir.x + jetSki->forwardDir.z * jetSki->forwardDir.z) {
        invLen = 1.0f / sqrtf(jetSki->forwardDir.x * jetSki->forwardDir.x + jetSki->forwardDir.z * jetSki->forwardDir.z);
        c = invLen * jetSki->forwardDir.x;
        jetSki->headingMtx2d[0][0] = c;
        jetSki->headingMtx2d[1][1] = -c;
        s = invLen * jetSki->forwardDir.z;
        jetSki->headingMtx2d[0][1] = s;
        jetSki->headingMtx2d[1][0] = s;
    }
    x = jetSki->position.x + 2.0f * jetSki->upDir.x;
    y = jetSki->position.y + 2.0f * jetSki->upDir.y;
    z = jetSki->position.z + 2.0f * jetSki->upDir.z;
    UPDATE_PROBE(0, 27.0f);
    UPDATE_PROBE(1, 9.0f);
    UPDATE_PROBE(2, -9.0f);
    UPDATE_PROBE(3, -27.0f);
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

// TODO: the stick is scaled so that the square of a full push reaches 70 on either axis.
// When the stick is under 12 away from center, `scale` still holds the earlier value and is added to stickX.
void PlayerControlJetSki(s32 racer, s32 pad) {
    JetSki* jetSki = &JetSkis[racer];
    s16 c = jetSki->committedCharacter;
    f32 len;
    f32 ax;
    f32 ay;
    f32 scale;
    f32 limit;
    f32 extra;
    f32 trigger;

    if (RaceContexts[racer].raceFinished || RaceContexts[racer].retireStatus) {
        if (GameKind_80690fe6 != 3) {
            CpuUpdateRacer(racer);
        }
        ProcessJetSkiInput_800948e0(racer);
        return;
    }
    if (pad < NumPads) {
        jetSki->input = PadPlayerInputs[PlayerPadIdxMaybe[pad]];
    } else {
        jetSki->input.pressed = jetSki->input.released = jetSki->input.prev = jetSki->input.held = 0;
        jetSki->input.stickX = jetSki->input.stickY = 0;
    }
    jetSki->throttleForceScale = 1.0f;
    ProcessJetSkiInput_800948e0(racer);
    ax = jetSki->input.stickX < 0 ? -jetSki->input.stickX : jetSki->input.stickX;
    ay = jetSki->input.stickY < 0 ? -jetSki->input.stickY : jetSki->input.stickY;
    if (0.0f != (len = ax * ax + ay * ay)) {
        len = sqrtf(len);
        len = 70.0f / len;
        if (ax > ay) {
            scale = 70.0f / (len * ax);
        } else {
            scale = 70.0f / (len * ay);
        }
        jetSki->input.stickX = QuadraticScalingTo70AndRounding(scale * jetSki->input.stickX);
        jetSki->input.stickY = QuadraticScalingTo70AndRounding(scale * jetSki->input.stickY);
        if (jetSki->diveState == 0 && jetSki->rollWindupDir == 0 &&
            (jetSki->input.stickY >= 0 ? jetSki->input.stickY : -jetSki->input.stickY) != 70 && jetSki->throtte != 0) {
            jetSki->input.stickX = jetSki->input.stickX > ThrottleStickLimit[c] ? ThrottleStickLimit[c] : jetSki->input.stickX;
            jetSki->input.stickX = jetSki->input.stickX < -ThrottleStickLimit[c] ? -ThrottleStickLimit[c] : jetSki->input.stickX;
            extra = 70.0f - ThrottleStickLimit[c];
            if (jetSki->input.stickX >= 12) {
                if (PadStatus[PlayerPadIdxMaybe[PlayerWindowToRender]].triggerRight < 12) {
                    trigger = PadStatus[PlayerPadIdxMaybe[PlayerWindowToRender]].triggerLeft;
                } else {
                    trigger = PadStatus[PlayerPadIdxMaybe[PlayerWindowToRender]].triggerRight;
                }
                scale = 0.5 + extra * (trigger / TriggerTurnRange[c]);
                if (scale > extra) {
                    scale = extra;
                }
            } else if (jetSki->input.stickX <= -12) {
                if (PadStatus[PlayerPadIdxMaybe[PlayerWindowToRender]].triggerRight < 12) {
                    trigger = -PadStatus[PlayerPadIdxMaybe[PlayerWindowToRender]].triggerLeft;
                } else {
                    trigger = -PadStatus[PlayerPadIdxMaybe[PlayerWindowToRender]].triggerRight;
                }
                scale = 0.5 + extra * (trigger / TriggerTurnRange[c]);
                scale = scale < -extra ? -extra : scale;
            }
            jetSki->input.stickX += (s32)scale;
        }
    }
    if (jetSki->crouchFrames > 0 && jetSki->rollWindupDir == 0 && jetSki->diveState == 0) {
        limit = (1.0f + (1.0f - jetSki->crouchBlend)) * CrouchStickLimit[c];
        jetSki->input.stickX = jetSki->input.stickX > limit ? limit : jetSki->input.stickX;
        jetSki->input.stickX = jetSki->input.stickX < -limit ? -limit : jetSki->input.stickX;
    }
    if ((jetSki->input.held & PAD_TRIGGER_L) && (jetSki->input.held & PAD_TRIGGER_R)) {
        jetSki->input.stickY = 70;
    }
    jetSki->input.stickX = (jetSki->input.stickX >= 0 ? jetSki->input.stickX : -jetSki->input.stickX) < 2 ? 0 : jetSki->input.stickX;
    if (jetSki->impactStunFramesMaybe != 0) {
        jetSki->impactStunFramesMaybe = (jetSki->anim == ANIM_FALLEN || jetSki->anim == ANIM_HOLD_ON) ? 0 : --jetSki->impactStunFramesMaybe;
        jetSki->input.stickX = 0;
        jetSki->input.stickY = 0;
    }
}

static inline BOOL IsRaceOverAnim(JetSki* jetSki, RiderAnim anim) {
    return anim == ANIM_CELEBRATE_BIG || anim == ANIM_CELEBRATE || anim == ANIM_SAD || anim == ANIM_RETIRE ||
           (jetSki->requestedAnimMaybe >= 0 && anim == ANIM_CELEBRATE_SMALL);
}

// Turns the raw input into the jet ski's controls: the smoothed stick, the throttle, and the stick history for tricks
void ProcessJetSkiInput_800948e0(s16 racer) {
    JetSki* jetSki = &JetSkis[racer];
    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    PlayerInput* input;
    s16 c;
    RaceContext* ctx;
    RiderAnim anim;
    s32 delta;
    u16 mask;

    c = NextGameState == 10 ? 0 : jetSki->committedCharacter;
    input = &jetSki->input;
    input->prev = input->held;
    delta = input->stickX - jetSki->smoothedStickX;
    if (delta < -15) {
        delta = -15;
    } else if (delta > 15) {
        delta = 15;
    }
    jetSki->smoothedStickX += delta;
    jetSki->throtte = input->held & PAD_BUTTON_A;
    anim = jetSki->anim;
    if (anim == ANIM_FALLEN || jetSki->capsizeTimerMaybe != 0 ||
        (anim == ANIM_GET_UP_FAST && jetSki->animFrame < RIDER_ANIM_LAST_FRAME(skeleton, anim) - GetUpHoldActionFrames[jetSki->character]) ||
        (anim == ANIM_GET_UP_STRUGGLE && jetSki->animFrame < RIDER_ANIM_LAST_FRAME(skeleton, anim) - GetUpStruggleHoldActionFrames[jetSki->character]) ||
        IsRaceOverAnim(jetSki, anim) || (u32)RacePhaseMaybe <= 1 || (jetSki->skipCpuUpdate && NextGameState == 10)) {
        input->stickX = input->stickY = 0;
        jetSki->throtte = 0;
        jetSki->inputEnabledMaybe = 0;
        jetSki->input.held = 0;
        input->held &= ~0xF;
    } else {
        jetSki->inputEnabledMaybe = 1;
        if (jetSki->anim == ANIM_HOLD_ON) {
            jetSki->throttleForceScale *= HoldOnThrottleScale[c];
        } else if (jetSki->anim == ANIM_BACKWARDS || jetSki->anim == ANIM_STANDING) {
            jetSki->throttleForceScale *= StandingThrottleScale[c];
        } else if (jetSki->anim == ANIM_HANDSTAND) {
            input->stickX = roundToInt(0.8f * input->stickX);
            jetSki->throttleForceScale *= HandstandThrottleScale[c];
        }
    }
    ctx = &RaceContexts[racer];
    if ((ctx->retireStatus || ctx->raceFinished) && racer < NumHumanPlayers && EndOfRaceFrameCount == 0) {
        jetSki->throtte = 0;
    }
    if (input->stickX <= -15) {
        jetSki->lastFrameLeft = GameStateFrameCounter;
    } else if (input->stickX >= 15) {
        jetSki->lastFrameRight = GameStateFrameCounter;
    }
    if (input->stickY <= -15) {
        jetSki->lastFrameDown = GameStateFrameCounter;
        if (!(input->held & PAD_BUTTON_A)) {
            jetSki->lastFrameDownWithoutA = GameStateFrameCounter;
            jetSki->hardStickInput = 0;
        }
    } else if (input->stickY >= 15) {
        jetSki->lastFrameUp = GameStateFrameCounter;
    }
    mask = 0;
    if (input->stickX <= -52) {
        jetSki->hardStickInput = 1;
        mask |= 1;
    } else if (input->stickX >= 52) {
        jetSki->hardStickInput = 1;
        mask |= 2;
    }
    if (input->stickY >= 52) {
        mask |= 8;
    } else if (input->stickY <= -52) {
        mask |= 4;
    }
    jetSki->stickDirMask = mask & (jetSki->stickDirPrevMask ^ mask);
    jetSki->stickDirPrevMask = mask;
    if (jetSki->anim == ANIM_REGULAR) {
        if (jetSki->stickDirMask != 0) {
            if (jetSki->stickCircleCountCCW == 0) {
                jetSki->stickCircleCountCCW++;
            } else {
                switch (jetSki->lastNewStickDirMask) {
                    case 8:
                        if (jetSki->stickDirMask & 1) {
                            jetSki->stickCircleCountCCW++;
                        } else {
                            jetSki->stickCircleCountCCW = 0;
                        }
                        break;
                    case 2:
                        if (jetSki->stickDirMask & 8) {
                            jetSki->stickCircleCountCCW++;
                        } else {
                            jetSki->stickCircleCountCCW = 0;
                        }
                        break;
                    case 4:
                        if (jetSki->stickDirMask & 2) {
                            jetSki->stickCircleCountCCW++;
                        } else {
                            jetSki->stickCircleCountCCW = 0;
                        }
                        break;
                    case 1:
                        if (jetSki->stickDirMask & 4) {
                            jetSki->stickCircleCountCCW++;
                        } else {
                            jetSki->stickCircleCountCCW = 0;
                        }
                        break;
                }
            }
            if (jetSki->stickCircleCountCW == 0) {
                jetSki->stickCircleCountCW++;
            } else {
                switch (jetSki->lastNewStickDirMask) {
                    case 8:
                        if (jetSki->stickDirMask & 2) {
                            jetSki->stickCircleCountCW++;
                        } else {
                            jetSki->stickCircleCountCW = 0;
                        }
                        break;
                    case 2:
                        if (jetSki->stickDirMask & 4) {
                            jetSki->stickCircleCountCW++;
                        } else {
                            jetSki->stickCircleCountCW = 0;
                        }
                        break;
                    case 4:
                        if (jetSki->stickDirMask & 1) {
                            jetSki->stickCircleCountCW++;
                        } else {
                            jetSki->stickCircleCountCW = 0;
                        }
                        break;
                    case 1:
                        if (jetSki->stickDirMask & 8) {
                            jetSki->stickCircleCountCW++;
                        } else {
                            jetSki->stickCircleCountCW = 0;
                        }
                        break;
                }
            }
            jetSki->lastNewStickDirMask = jetSki->stickDirMask;
            jetSki->framesSinceNewStickDir = 0;
        } else if (++jetSki->framesSinceNewStickDir >= 5) {
            jetSki->stickCircleCountCCW = jetSki->stickCircleCountCW = 0;
        }
    } else {
        jetSki->stickCircleCountCCW = jetSki->stickCircleCountCW = 0;
    }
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

#define IS_HUMAN_HIT_BY_CPU(human, cpu) (!(human)->isCpuControlled && (cpu)->isCpuControlled)

#define IS_SLOWER_CPU_BUMPED_BY_PEAK_SPEED_RACER(cpu, other)                                                            \
    ((cpu)->isCpuControlled && (cpu)->hullSubstepSpeed < (other)->hullSubstepSpeed && (other)->hullSubstepSpeed >= (other)->peakThrustSpeed)

// Keeps the strongest impact of the frame and its normal on both racers
// fabricated
static inline void RecordRacerImpact(JetSki* a, JetSki* b, f32 closing, f32 x, f32 y, f32 z) {
    if (closing > a->impactMagWithOtherJetSki) {
        a->impactMagWithOtherJetSki = IS_HUMAN_HIT_BY_CPU(a, b) ? 0.6f * closing : closing;
        a->collNormal.x = x;
        a->collNormal.y = y;
        a->collNormal.z = z;
    }
    if (closing > b->impactMagWithOtherJetSki) {
        b->impactMagWithOtherJetSki = closing;
        b->collNormal.x = -x;
        b->collNormal.y = -y;
        b->collNormal.z = -z;
    }
}

// Pushes each pair of racers apart where their collision probes overlap
void CollideRacersWithEachOther(void) {
    s16 lastI = NumCharactersInRace - 2;
    s16 lastJ = NumCharactersInRace - 1;
    JetSki* b;
    CpuRacerState* stateB;
    JetSki* a = JetSkis;
    CpuRacerState* stateA = CpuRacerStates;
    s16 i;
    s16 j;
    JetSkiCollisionProbes* probeA;
    JetSkiCollisionProbes* probeB;
    f32 dx;
    f32 dz;
    f32 x;
    f32 z;
    f32 otherScale = 0.0f;
    f32 y;
    f32 distSq;
    f32 dist;
    f32 scale;
    f32 push;

    for (i = 0; i <= lastI; i++) {
        if (a->smthCanCollide) {
            j = i + 1;
            b = &JetSkis[j];
            stateB = &CpuRacerStates[j];
            for (; j <= lastJ; j++) {
                if (b->smthCanCollide) {
                    dx = a->position.x - b->position.x;
                    dz = a->position.z - b->position.z;
                    if (!(dx * dx + dz * dz > 6084.0f)) {
                        for (probeA = a->collisionProbesMaybe; probeA <= &a->collisionProbesMaybe[3]; probeA++) {
                            for (probeB = b->collisionProbesMaybe; probeB <= &b->collisionProbesMaybe[3]; probeB++) {
                                x = probeA->pos.x - probeB->pos.x;
                                z = probeA->pos.z - probeB->pos.z;
                                distSq = x * x + z * z;
                                if (distSq > 576.0f) {
                                    continue;
                                }
                                y = probeA->pos.y - probeB->pos.y;
                                distSq += y * y;
                                if (distSq > 576.0f) {
                                    continue;
                                }
                                dist = sqrtf(distSq);
                                scale = 1.0f / dist;
                                x *= scale;
                                y *= scale;
                                z *= scale;
                                if (a->isCpuControlled || b->isCpuControlled) {
                                    x *= 0.25f;
                                    y *= 0.25f;
                                    z *= 0.25f;
                                }
                                RecordRacerImpact(a, b, x * (probeB->vel.x - probeA->vel.x) + y * (probeB->vel.y - probeA->vel.y) + z * (probeB->vel.z - probeA->vel.z), x, y, z);
                                // TODO: b's anim is compared to ANIM_WAVE_CROWD where a's is compared to ANIM_GET_UP_STRUGGLE
                                if (a->anim == ANIM_GET_UP_FAST || a->anim == ANIM_GET_UP_STRUGGLE || b->anim == ANIM_WAVE_CROWD || a->anim == ANIM_HOLD_ON ||
                                    b->anim == ANIM_HOLD_ON || a->anim == ANIM_FALLEN || b->anim == ANIM_FALLEN) {
                                    push = 0.5f * (24.0f - dist);
                                } else if (a->isCpuControlled && b->isCpuControlled) {
                                    push = 1.5f * (24.0f - dist);
                                } else if ((!a->isCpuControlled && b->isCpuControlled) || (a->isCpuControlled && !b->isCpuControlled)) {
                                    otherScale = 2.0f;
                                    push = 4.0f * (24.0f - dist);
                                    stateB->bumpSlowdownTimer = IS_SLOWER_CPU_BUMPED_BY_PEAK_SPEED_RACER(b, a) ? 15 : 0;
                                    stateA->bumpSlowdownTimer = IS_SLOWER_CPU_BUMPED_BY_PEAK_SPEED_RACER(a, b) ? 15 : 0;
                                } else {
                                    push = 0.3f * (24.0f - dist);
                                }
                                if (a->impactStunFramesMaybe == 0) {
                                    a->impactStunFramesMaybe = a->impactMagWithOtherJetSki * (lbl_801722C8[a->committedCharacter] * lbl_801722E8[a->character]);
                                }
                                if (b->impactStunFramesMaybe == 0) {
                                    b->impactStunFramesMaybe = b->impactMagWithOtherJetSki * (lbl_801722C8[b->committedCharacter] * lbl_801722E8[b->character]);
                                }
                                if (a->isCpuControlled || b->isCpuControlled) {
                                    push *= 0.25f;
                                }
                                x *= push;
                                y *= push;
                                z *= push;
                                probeA->hullApexPoint->vel.x += x;
                                probeA->hullApexPoint->vel.y += y;
                                probeA->hullApexPoint->vel.z += z;
                                probeA->leftBottomPoint->vel.x += x;
                                probeA->leftBottomPoint->vel.y += y;
                                probeA->leftBottomPoint->vel.z += z;
                                probeA->rightBottomPoint->vel.x += x;
                                probeA->rightBottomPoint->vel.y += y;
                                probeA->rightBottomPoint->vel.z += z;
                                TranslateHullPoints(x, y, z, a);
                                if (otherScale) {
                                    x *= otherScale;
                                    y *= otherScale;
                                    z *= otherScale;
                                }
                                probeB->hullApexPoint->vel.x -= x;
                                probeB->hullApexPoint->vel.y -= y;
                                probeB->hullApexPoint->vel.z -= z;
                                probeB->leftBottomPoint->vel.x -= x;
                                probeB->leftBottomPoint->vel.y -= y;
                                probeB->leftBottomPoint->vel.z -= z;
                                probeB->rightBottomPoint->vel.x -= x;
                                probeB->rightBottomPoint->vel.y -= y;
                                probeB->rightBottomPoint->vel.z -= z;
                                TranslateHullPoints(-x, -y, -z, b);
                            }
                        }
                    }
                }
                b++;
                stateB++;
            }
        }
        a++;
        stateA++;
    }
}

void TranslateHullPoints(f32 x, f32 y, f32 z, JetSki* jetSki) {
    HullPoint* p;

    for (p = jetSki->hullPoints; p < &jetSki->hullPoints[NUM_HULL_POINTS]; p++) {
        p->pos.x += x;
        p->pos.y += y;
        p->pos.z += z;
    }
}

#define IS_STUNT_POSE(anim)                                                                                             \
    ((anim) == ANIM_HEEL_CLICKER || (anim) == ANIM_LEFT_CANCAN || (anim) == ANIM_RIGHT_CANCAN || (anim) == ANIM_NACNAC || (anim) == ANIM_BULLET || (anim) == ANIM_SUPERMAN)

// Blend of a [character] table's two rows by the turbo meter, full meter (75) giving `full`
#define TURBO_BLEND(full, empty) (jetSki->turboMeter * (full) + (75 - jetSki->turboMeter) * (empty))

#define START_AIR_TRICK()                                                                                               \
    do {                                                                                                                \
        if (!jetSki->airTrickStarted) {                                                                                 \
            jetSki->upsideDownFlipCount = 0;                                                                            \
            jetSki->numFramesInAir = 0;                                                                                 \
            jetSki->airTrickStarted = 1;                                                                                \
            jetSki->airSpinAmountMaybe = 0.0f;                                                                          \
        }                                                                                                               \
    } while (0)

#define IS_STICK_Y_CENTERED() (jetSki->input.stickY <= 12 && jetSki->input.stickY >= -12)

#define IS_HIGH_ABOVE_WAVE() (jetSki->position.y > 142.0f + (CurrentWaterLevel + GetWaveHeightAt(jetSki->position.x, jetSki->position.z)) || jetSki->onRampMaybe)

#define IS_STICK_FULL_LEFT() (jetSki->input.stickX <= -ThrottleStickLimit[c] || (jetSki->input.stickX <= -CrouchStickLimit[c] && jetSki->turboFramesLeft != 0))

#define IS_STICK_FULL_RIGHT() (jetSki->input.stickX >= ThrottleStickLimit[c] || (jetSki->input.stickX >= CrouchStickLimit[c] && jetSki->turboFramesLeft != 0))

// Once per frame, before the substeps: per-frame tuning (gravity, turn rate, crash thresholds), and the barrel roll and dive input
// TODO: `_` is 4 unexplained bytes above `roll`
void UpdateJetSkiPhysicsParamsAndTricks(s32 racer) {
    u8 _[4]; // TODO: unexplained frame space, like PAD_STACK
    JetSki* jetSki = &JetSkis[racer];
    HullPoint* p;
    f32 scale;
    f32 grav;
    f32 x;
    f32 speedXZ;
    f32 factor;
    s32 c;
    s32 committed;
    s32 steer;
    // TODO: the original keeps these two on the stack; a pointer to them is what makes MWCC do the same here
    s16 roll[2]; // 0: to the left, 1: to the right
    s16* rollPtr = roll;

    for (p = &jetSki->hullPointsPtr[jetSki->lastHullPointIdx]; p >= jetSki->hullPointsPtr; p--) {
        p->flags = 0;
    }
    if (RaceContexts[racer].onLilypadStatus == 0) {
        jetSki->hullVelDamping = 0.992f;
    } else {
        jetSki->hullVelDamping = 0.98f;
    }
    if ((jetSki->input.held & PAD_TRIGGER_R) || (jetSki->input.held & PAD_TRIGGER_L)) {
        jetSki->lateralVelocityRetention = 0.8f + 0.14f * jetSki->lateralVelocityRetentionBase;
        jetSki->landingSlideFramesLeft = 0;
        jetSki->landingSlideEndedMaybe = 0;
    } else if ((UNITS_TO_KMH(jetSki->curSpeed) >= 30.0f && !jetSki->landingSlideEndedMaybe && jetSki->isWet && !jetSki->wasWet) ||
               jetSki->landingSlideFramesLeft > 2) {
        jetSki->landingSlideDuration = jetSki->landingSlideFramesLeft == 0 ? 0.9 * jetSki->numFramesInAir : jetSki->landingSlideDuration;
        jetSki->landingSlideDuration = jetSki->landingSlideDuration == 0 ? 1 : jetSki->landingSlideDuration;
        jetSki->landingSlideDuration = jetSki->landingSlideDuration > 45 ? 45 : jetSki->landingSlideDuration;
        jetSki->landingSlideFramesLeft = jetSki->landingSlideFramesLeft == 0 ? jetSki->landingSlideDuration : --jetSki->landingSlideFramesLeft;
        jetSki->landingSlideEndedMaybe = jetSki->landingSlideFramesLeft == 0 ? 1 : 0;
        jetSki->lateralVelocityRetention =
            0.8f + jetSki->lateralVelocityRetentionBase * (0.01f + 0.17f * jetSki->landingSlideFramesLeft / jetSki->landingSlideDuration);
        jetSki->slipRollGain = jetSki->slipRollGainBase;
    } else if (jetSki->hitOtherJetSkiMaybe != 0) {
        if (jetSki->hitOtherJetSkiMaybe == 1) {
            jetSki->lateralVelocityRetention = 0.999f;
        } else {
            jetSki->lateralVelocityRetention = 0.6f * (1.0f - jetSki->lateralVelocityRetentionBase) + jetSki->lateralVelocityRetentionBase;
        }
        jetSki->slipRollGain = 0.01f * jetSki->slipRollGainBase;
    } else {
        x = 1.5f * (jetSki->lateralVelocityRetentionBase - jetSki->lateralVelocityRetention);
        if (x < -0.01f) {
            x = -0.01f;
        } else if (x > 0.01f) {
            x = 0.01f;
        }
        jetSki->lateralVelocityRetention += x;
        jetSki->slipRollGain = jetSki->slipRollGainBase;
    }
    if (jetSki->anim < ANIM_JANKY || jetSki->anim >= 26) {
        scale = 1.0f;
    } else {
        scale = ImpactThresholdAnimScaleMaybe[jetSki->anim];
    }
    committed = jetSki->committedCharacter;
    c = NextGameState == 10 ? 0 : jetSki->committedCharacter;
    if (!jetSki->isCpuControlled) {
        jetSki->crashThresholdBuoys = (1.0f / 75) * (scale * TURBO_BLEND(ImpactAnimThresholds[0][0][c], ImpactAnimThresholds[1][0][c]));
        jetSki->crashThresholdCourseOutBuoys = (1.0f / 75) * (scale * TURBO_BLEND(ImpactAnimThresholds[0][1][c], ImpactAnimThresholds[1][1][c]));
        jetSki->crashThresholdWalls = (1.0f / 75) * (scale * TURBO_BLEND(ImpactAnimThresholds[0][3][c], ImpactAnimThresholds[1][3][c]));
        jetSki->crashThresholdGround = (1.0f / 75) * (scale * TURBO_BLEND(ImpactAnimThresholds[0][5][c], ImpactAnimThresholds[1][5][c]));
        jetSki->crashThresholdRamps = (1.0f / 75) * (scale * TURBO_BLEND(ImpactAnimThresholds[0][4][c], ImpactAnimThresholds[1][4][c]));
        jetSki->crashThresholdOtherJetSki = (1.0f / 75) * (scale * TURBO_BLEND(ImpactAnimThresholds[0][2][c], ImpactAnimThresholds[1][2][c]));
        ImpactThresholdsYellowRedBuoysAndBreakables[committed] = (1.0f / 75) * TURBO_BLEND(DefaultImpactThresholds[0][0][c], DefaultImpactThresholds[1][0][c]);
        ImpactThresholdsCourseOutBuoys[committed] = (1.0f / 75) * TURBO_BLEND(DefaultImpactThresholds[0][1][c], DefaultImpactThresholds[1][1][c]);
        ImpactThresholdsOtherJetSkis[committed] = (1.0f / 75) * TURBO_BLEND(DefaultImpactThresholds[0][2][c], DefaultImpactThresholds[1][2][c]);
        ImpactThresholdsWalls[committed] = (1.0f / 75) * TURBO_BLEND(DefaultImpactThresholds[0][3][c], DefaultImpactThresholds[1][3][c]);
        ImpactThresholdsRampsMaybe[committed] = (1.0f / 75) * TURBO_BLEND(DefaultImpactThresholds[0][4][c], DefaultImpactThresholds[1][4][c]);
        ImpactThresholdsCourseGroundMaybe[committed] = (1.0f / 75) * TURBO_BLEND(DefaultImpactThresholds[0][5][c], DefaultImpactThresholds[1][5][c]);
    } else {
        jetSki->crashThresholdBuoys = 3.3333333f * (scale * ImpactAnimThresholds[2][0][c]);
        jetSki->crashThresholdCourseOutBuoys = 3.3333333f * (scale * ImpactAnimThresholds[2][1][c]);
        jetSki->crashThresholdWalls = 3.3333333f * (scale * ImpactAnimThresholds[2][3][c]);
        jetSki->crashThresholdGround = 3.3333333f * (scale * ImpactAnimThresholds[2][5][c]);
        jetSki->crashThresholdRamps = 3.3333333f * (scale * ImpactAnimThresholds[2][4][c]);
        jetSki->crashThresholdOtherJetSki = 3.3333333f * (scale * ImpactAnimThresholds[2][2][c]);
    }
    if ((jetSki->input.pressed & PAD_BUTTON_B) && jetSki->anim == ANIM_REGULAR && 1.0f == jetSki->crouchDipFactor) {
        jetSki->crouchDipFactor = 0.9f;
    }
    if (racer < NumHumanPlayers) {
        grav = -0.19f;
    } else {
        grav = -0.2f;
    }
    if (NextGameState == 10) {
        grav = -0.19f;
    }
    if (jetSki->isWet) {
        grav = grav; // TODO: an empty branch in the original; what was here?
    } else {
        if (jetSki->rollWindupDir == 2 || jetSki->rollWindupDir == 1 || jetSki->diveState == 1 || jetSki->diveState == 2 || jetSki->diveState == 4) {
            grav *= AirTrickGravityScale[jetSki->character];
        } else if (UNITS_TO_KMH(jetSki->curSpeed) <= 30.0f && jetSki->throtte == 0 && !jetSki->isCpuControlled && jetSki->numFramesInAir <= 5) {
            grav = 0.2f * grav;
        } else if (IS_STUNT_POSE(jetSki->anim) && jetSki->turboFramesLeft == 0 && jetSki->animFrame < 15) {
            grav = 0.05f + grav;
        } else if (IS_STUNT_POSE(jetSki->anim) && jetSki->turboFramesLeft > 0 && jetSki->animFrame < 15) {
            grav = 0.0085f + grav;
        } else if (WaveBounceFramesLeft[racer] > 0) {
            grav = grav * AirGravityScale[c] * (1.0f - 0.015f * WaveBounceFramesLeft[racer]);
        } else if (jetSki->turboFramesLeft > 0) {
            grav = grav * AirGravityScale[c] - jetSki->curSpeed * TurboAirGravityDrag[c];
        } else {
            grav *= AirGravityScale[c];
        }
    }
    if (jetSki->anim == ANIM_FALLEN) {
        grav *= 0.7f;
    }
    if (jetSki->crouchDipFactor < 1.0f) {
        grav *= 1.0f + 7.5f * (1.0f - jetSki->crouchDipFactor);
    } else if (jetSki->input.stickY > 12 && !jetSki->isCpuControlled) {
        grav *= 1.0f + (1.0f - 1.0f) * (jetSki->input.stickY / 70.0f);
    } else if (jetSki->input.stickY < -12 && !jetSki->isCpuControlled && jetSki->numFramesInAir <= 10 && jetSki->turboFramesLeft == 0) {
        // TODO: this integer division is only ever 0 or 1
        grav *= 1.0f + (0.9f - 1.0f) * (-jetSki->input.stickY / 70);
    }
    jetSki->gravityY = grav;
    if (jetSki->curSpeed >= jetSki->turnBoostMaxSpeed) {
        jetSki->effectiveTurnRate = jetSki->turnTightness;
    } else if (jetSki->throtte == 0) {
        jetSki->effectiveTurnRate = jetSki->noThrottleTurnTightness * (1.0f + jetSki->turnBoostAmount * (1.0f - jetSki->curSpeed / jetSki->turnBoostMaxSpeed));
    } else {
        jetSki->effectiveTurnRate = jetSki->turnTightness * (1.0f + jetSki->turnBoostAmount * (1.0f - jetSki->curSpeed / jetSki->turnBoostMaxSpeed));
    }
    if (RaceContexts[racer].stuntModeRemainingTimeMs != 0) {
        if (jetSki->isCpuControlled) {
            x = CpuBaseSpeedFactorOffset[c];
        } else {
            x = BaseSpeedFactorOffset[c];
        }
        jetSki->turboBarNormalized = jetSki->turboMeter / 75.0f * x;
        if (jetSki->numSubmergedHullPoints == NUM_HULL_POINTS) {
            jetSki->throttleForceScale *= 0.45f;
        }
    } else {
        jetSki->throttleForceScale = 0.0f;
    }
    jetSki->landingSlideEndedMaybe = jetSki->isCpuControlled ? 1 : jetSki->landingSlideEndedMaybe;
    jetSki->landingSlideEndedMaybe = (jetSki->landingSlideEndedMaybe && !jetSki->isCpuControlled) ? --jetSki->landingSlideEndedMaybe : jetSki->landingSlideEndedMaybe;
    if (jetSki->anim == ANIM_FALLEN && !jetSki->isCpuControlled) {
        jetSki->landingSlideFramesLeft = 0;
        jetSki->landingSlideEndedMaybe = 0;
    }
    steer = 4096.0f * (jetSki->input.stickX * jetSki->effectiveTurnRate / 70.0f) / 360.0f;
    jetSki->steerSin = SIN_TABLE(steer);
    jetSki->steerCos = COS_TABLE(steer);
    if (jetSki->diveState != 0) {
        jetSki->steerSin = 0.0f;
        jetSki->steerCos = 1.0f;
    }
    if ((jetSki->curSpeed < KMH_TO_UNITS(30.0f) && (jetSki->anim == ANIM_REGULAR || jetSki->anim == ANIM_GET_UP_FAST || jetSki->anim == ANIM_GET_UP_STRUGGLE)) ||
        jetSki->impactMagWithWallsMaybe) {
        jetSki->lowSpeedYawForce = jetSki->input.stickX * LowSpeedYawGain[c];
    } else {
        jetSki->lowSpeedYawForce = 0.0f;
    }
    speedXZ = sqrtf(jetSki->velocity.x * jetSki->velocity.x + jetSki->velocity.z * jetSki->velocity.z);
    if (0.0f != jetSki->impactMagWithCourseGround || 0.0f != jetSki->impactMagWithRamps) {
        if (jetSki->forwardDir.y > 0.8f) {
            jetSki->stickPitchTorque = 70.0f * jetSki->pitchTorqueGainFwd;
        } else {
            jetSki->stickPitchTorque = 0.0f;
        }
    } else if (jetSki->numSubmergedHullPoints == NUM_HULL_POINTS || (jetSki->anim != ANIM_REGULAR && jetSki->anim != 33)) {
        jetSki->stickPitchTorque = 0.0f;
    } else {
        jetSki->stickPitchTorque = jetSki->input.stickY * sqrtf(jetSki->forwardDir.x * jetSki->forwardDir.x + jetSki->forwardDir.z * jetSki->forwardDir.z);
        if (jetSki->stickPitchTorque < 0.0f) {
            jetSki->stickPitchTorque *= jetSki->pitchTorqueGainBack;
        } else {
            jetSki->stickPitchTorque *= jetSki->pitchTorqueGainFwd;
            if (jetSki->isWet) {
                jetSki->stickPitchTorque *= 0.5f;
            }
            jetSki->stickPitchTorque *= 1.0f - 0.25f * jetSki->input.stickX * jetSki->input.stickX / 4900.0f;
        }
        if (speedXZ < KMH_TO_UNITS(30.0f)) {
            factor = speedXZ / KMH_TO_UNITS(30.0f);
            jetSki->stickPitchTorque *= factor < 0.7f ? 0.7f : factor;
        }
    }
    if (jetSki->dolphinMode) {
        jetSki->hullBuoyancyHeightOffsetMaybe = CurrentWaterLevel - 10.0f;
    } else {
        if (speedXZ < KMH_TO_UNITS(60.0f)) {
            jetSki->hullBuoyancyHeightOffsetMaybe = CurrentWaterLevel + 3.0f * (speedXZ / KMH_TO_UNITS(60.0f));
        } else {
            jetSki->hullBuoyancyHeightOffsetMaybe = 3.0f + CurrentWaterLevel;
        }
        if (c == 1 || c == 5) {
            jetSki->hullBuoyancyHeightOffsetMaybe -= 5.0f;
        } else if (c == 2 || c == 6) {
            jetSki->hullBuoyancyHeightOffsetMaybe += 2.0f;
        }
    }
    jetSki->wasUpsideDown = jetSki->isUpsideDown;
    if (jetSki->upDir.y < 0.0f) {
        jetSki->isUpsideDown = 1;
    } else {
        jetSki->isUpsideDown = 0;
    }
    if (jetSki->wasUpsideDown != jetSki->isUpsideDown && jetSki->anim == ANIM_REGULAR) {
        jetSki->upsideDownFlipCount++;
    }
    if (jetSki->anim == ANIM_REGULAR || jetSki->anim == 33) {
        switch (jetSki->diveState) {
            case 0:
                if (!(jetSki->input.held & PAD_BUTTON_B) && jetSki->rollWindupDir == 0) {
                    if (jetSki->numSubmergedHullPoints <= 0 && jetSki->curSpeed > KMH_TO_UNITS(60.0f) && jetSki->throtte != 0) {
                        roll[1] = IS_STICK_Y_CENTERED() && IS_STICK_FULL_LEFT() && IS_HIGH_ABOVE_WAVE();
                        roll[0] = IS_STICK_Y_CENTERED() && IS_STICK_FULL_RIGHT() && IS_HIGH_ABOVE_WAVE();
                        if (rollPtr[1]) {
                            if ((u32)(GameStateFrameCounter - jetSki->lastFrameRight) < (u32)TrickStickWindowFrames || jetSki->someCommandMaybe_0xedc == 3) {
                                if (jetSki->rightRollWindupFrames < 4) {
                                    jetSki->rollWindupDir = 2;
                                    jetSki->someCommandMaybe_0xedc = 0;
                                    jetSki->input.stickX = 70;
                                    jetSki->input.stickY = 0;
                                } else {
                                    jetSki->someCommandMaybe_0xedc = 0;
                                    jetSki->diveState = 2;
                                    jetSki->trickTorque = jetSki->onRampMaybe ? -RampRollTrickTorque[c] : -RollTrickTorque[c];
                                    START_AIR_TRICK();
                                    jetSki->field211_0x10ac = 3;
                                    jetSki->field212_0x10b0 = 0;
                                }
                            }
                        } else if (rollPtr[0]) {
                            if ((u32)(GameStateFrameCounter - jetSki->lastFrameLeft) < (u32)TrickStickWindowFrames || jetSki->someCommandMaybe_0xedc == 4) {
                                if (jetSki->leftRollWindupFrames < 4) {
                                    jetSki->rollWindupDir = 1;
                                    jetSki->someCommandMaybe_0xedc = 0;
                                    jetSki->input.stickX = -70;
                                    jetSki->input.stickY = 0;
                                } else {
                                    jetSki->someCommandMaybe_0xedc = 0;
                                    jetSki->diveState = 1;
                                    jetSki->trickTorque = jetSki->onRampMaybe ? RampRollTrickTorque[c] : RollTrickTorque[c];
                                    START_AIR_TRICK();
                                    jetSki->field211_0x10ac = 3;
                                    jetSki->field212_0x10b0 = 0;
                                }
                            }
                        } else if (jetSki->input.stickY <= -70 && (jetSki->position.y > 75.0f + CurrentWaterLevel || jetSki->onRampMaybe)) {
                            if ((u32)(GameStateFrameCounter - jetSki->lastFrameUp) < (u32)TrickStickWindowFrames || jetSki->someCommandMaybe_0xedc == 5) {
                                jetSki->someCommandMaybe_0xedc = 0;
                                jetSki->diveState = 4;
                                jetSki->trickTorque = FlipTrickTorque[c];
                                START_AIR_TRICK();
                                jetSki->field211_0x10ac = 3;
                                jetSki->field212_0x10b0 = 0;
                            }
                        } else if (jetSki->input.stickY >= 70) {
                            if ((u32)(GameStateFrameCounter - jetSki->lastFrameDown) < (u32)TrickStickWindowFrames) {
                                jetSki->diveState = 3;
                                jetSki->diveFrameCounter = 0;
                                START_AIR_TRICK();
                            } else if (jetSki->position.y > 75.0f + CurrentWaterLevel || jetSki->onRampMaybe) {
                                jetSki->diveState = 5;
                                jetSki->diveFrameCounter = 0;
                                START_AIR_TRICK();
                            }
                        }
                    }
                } else if (jetSki->rollWindupDir != 0) {
                    switch (jetSki->rollWindupDir) {
                        case 2:
                            if (++jetSki->rightRollWindupFrames <= 4) {
                                jetSki->input.stickX = 70;
                                jetSki->input.stickY = 0;
                            } else {
                                jetSki->rollWindupDir = 0;
                                jetSki->diveState = 2;
                                jetSki->input.stickX = 0;
                                jetSki->input.stickY = 0;
                                jetSki->trickTorque = jetSki->onRampMaybe ? -RampRollTrickTorque[c] : -RollTrickTorque[c];
                                START_AIR_TRICK();
                            }
                            break;
                        case 1:
                            if (++jetSki->leftRollWindupFrames <= 4) {
                                jetSki->input.stickX = -70;
                                jetSki->input.stickY = 0;
                            } else {
                                jetSki->rollWindupDir = 0;
                                jetSki->input.stickX = 0;
                                jetSki->input.stickY = 0;
                                jetSki->diveState = 1;
                                jetSki->trickTorque = jetSki->onRampMaybe ? RampRollTrickTorque[c] : RollTrickTorque[c];
                                START_AIR_TRICK();
                            }
                            break;
                    }
                }
                break;
            case 2:
                if (jetSki->input.stickX > -70 || ((0.0f != jetSki->impactMagWithCourseGround || 0.0f != jetSki->impactMagWithRamps) && jetSki->numFramesInAir > 8) ||
                    jetSki->isWet) {
                    jetSki->diveState = 0;
                    jetSki->landingCountdownMaybe = -1;
                } else {
                    jetSki->input.stickX = 0;
                    jetSki->input.stickY = 0;
                }
                break;
            case 1:
                if (jetSki->input.stickX < 70 || ((0.0f != jetSki->impactMagWithCourseGround || 0.0f != jetSki->impactMagWithRamps) && jetSki->numFramesInAir > 8) ||
                    jetSki->isWet) {
                    jetSki->diveState = 0;
                    jetSki->landingCountdownMaybe = -1;
                } else {
                    jetSki->input.stickX = 0;
                    jetSki->input.stickY = 0;
                }
                break;
            case 3:
                if (jetSki->numSubmergedHullPoints >= 8 && ++jetSki->diveFrameCounter > 45) {
                    jetSki->diveState = 0;
                }
                if (jetSki->input.stickY < 70) {
                    jetSki->diveState = 0;
                }
                break;
            case 5:
                if (jetSki->numSubmergedHullPoints >= 8 && ++jetSki->diveFrameCounter > 25) {
                    jetSki->diveState = 0;
                }
                if (jetSki->input.stickY < 70) {
                    jetSki->diveState = 0;
                }
                break;
            case 4:
                if (jetSki->input.stickY > -70 || ((0.0f != jetSki->impactMagWithCourseGround || 0.0f != jetSki->impactMagWithRamps) && jetSki->numFramesInAir > 8)) {
                    jetSki->diveState = 0;
                    jetSki->landingCountdownMaybe = -1;
                } else {
                    jetSki->input.stickY = 0;
                }
                break;
        }
    } else if (jetSki->diveState != 0) {
        jetSki->diveState = 0;
        jetSki->landingCountdownMaybe = -1;
    }
    jetSki->prevFramePosition.x = jetSki->position.x;
    jetSki->prevFramePosition.y = jetSki->position.y;
    jetSki->prevFramePosition.z = jetSki->position.z;
    if (0.0f != jetSki->impactMagWithCourseGround + jetSki->impactMagWithRamps + jetSki->impactMagWithWallsMaybe + jetSki->impactMagWithOtherJetSki +
                    jetSki->impactMagWithCourseOutBuoys + jetSki->impactMagWithBreakables + jetSki->impactMagWithBuoys) {
        ReseedHullIfMisoriented(racer);
    }
    if (RacePhaseMaybe != 0) {
        jetSki->onRampMaybe = 0;
        jetSki->impactMagWithBuoys = 0.0f;
        jetSki->impactMagWithBreakables = 0.0f;
        jetSki->impactMagWithCourseOutBuoys = 0.0f;
        jetSki->impactMagWithOtherJetSki = 0.0f;
        jetSki->impactMagWithWallsMaybe = 0.0f;
        jetSki->impactMagWithRamps = 0.0f;
        jetSki->impactMagWithCourseGround = 0.0f;
        jetSki->collNormal.x = jetSki->collNormal.y = jetSki->collNormal.z = 0.0f;
    }
    jetSki->numFramesInAir = (jetSki->isWet && !jetSki->wasWet) ? 0 : jetSki->numFramesInAir;
}

// The offset of hull point i from the center, along a basis vector
#define HULL_DOT(dir, i)                                                                                                                 \
    (jetSki->dir.x * (p[i].pos.x - x) + jetSki->dir.y * (p[i].pos.y - y) +                            \
     jetSki->dir.z * (p[i].pos.z - z))

// Puts the hull points back in their rest shape when one is on the wrong side of the center (the hull was turned
// inside out), or at the start of a fall.
// TODO: in the first leftDir and upDir tests, the point's z is loaded before the direction's x, where the original
// loads it after (4 lines, scheduling only). Tried: rewrite_search, the multiplies swapped, the terms or the
// parentheses in another order, `Vec*` locals for the directions or the position, the position read in place,
// `jetSki->hullPoints` for `p`, `q = p`, the declarations reordered, a `HullPointDot` inline, other MWCC versions,
// other -proc models. After the first `fsubs`, the scheduler sees the two loads as equal (height, successors) and
// keeps the one generated first, so the original generated the direction's x before the point's z.
// The frontend turns `x + y + z` into `z + (x + y)`, so the z term (direction, then point) is generated first;
// all six term orders, both groupings and both factor orders give either that tree or 60 to 86 lines, and
// `HULL_DOT(...) < 0.0f` (68), negated subtractions (56 to 62) and a dot minus a dot (515) are worse.
// mwcc_sched and mwcc_whatif agree: a pure tie, no CSE or other decision differs. The final `fadds` takes the z term
// as its left operand, as ours, and emit_binary_fpr_instruction generates the left operand first, so the original's
// dir.x was generated before the z term by something outside this tree. Also tried: a `Vec pos` copy (216), `+ 0.0f`
// and a cast on the z term (no change), one term subtracted (26, 98).
void ReseedHullIfMisoriented(s32 racer) {
    JetSki* jetSki = &JetSkis[racer];
    HullPoint* p = jetSki->hullPoints;
    HullPoint* q;
    f32 x = jetSki->position.x;
    f32 y = jetSki->position.y;
    f32 z = jetSki->position.z;
    s32 i;

    if ((jetSki->anim == ANIM_FALLEN && jetSki->animFrame < 2) || 0.0f > HULL_DOT(leftDir, 2) || 0.0f > HULL_DOT(leftDir, 5) ||
        0.0f < HULL_DOT(leftDir, 0) || 0.0f < HULL_DOT(leftDir, 3) || 0.0f > HULL_DOT(upDir, 1) || 0.0f > HULL_DOT(upDir, 4) ||
        0.0f < HULL_DOT(upDir, 0) || 0.0f < HULL_DOT(upDir, 2) || 0.0f < HULL_DOT(upDir, 3) || 0.0f < HULL_DOT(upDir, 5) ||
        0.0f > HULL_DOT(forwardDir, 3) || 0.0f > HULL_DOT(forwardDir, 4) || 0.0f > HULL_DOT(forwardDir, 5) ||
        0.0f < HULL_DOT(forwardDir, 0) || 0.0f < HULL_DOT(forwardDir, 1) || 0.0f < HULL_DOT(forwardDir, 2)) {
        q = jetSki->hullPoints;
        for (i = 0; i < NUM_HULL_POINTS; i++) {
            f32 ox = HullLocalOffsets[i].x;
            f32 oy = HullLocalOffsets[i].y;
            f32 oz = HullLocalOffsets[i].z;

            q[i].pos.x = x + (jetSki->leftDir.x * ox + jetSki->upDir.x * oy + jetSki->forwardDir.x * oz);
            q[i].pos.y = y + (jetSki->leftDir.y * ox + jetSki->upDir.y * oy + jetSki->forwardDir.y * oz);
            q[i].pos.z = z + (jetSki->leftDir.z * ox + jetSki->upDir.z * oy + jetSki->forwardDir.z * oz);
        }
    }
}

// Where the rider sits on axis `a`, and how far that moved since the last frame
#define UPDATE_RIDER_ANCHOR(a)                                                                                          \
    do {                                                                                                                \
        f32 oldPos = jetSki->riderAnchorPosMaybe.a;                                                                     \
        f32 oldVel = jetSki->riderAnchorVelMaybe.a;                                                                     \
        f32 pos = jetSki->position.a +                                                                                  \
                  jetSki->upDir.a * (0.5f * (RiderRestOffsets[jetSki->character][0].z + RiderRestOffsets[jetSki->character][1].z)) + \
                  jetSki->forwardDir.a * (0.5f * (RiderRestOffsets[jetSki->character][0].x + RiderRestOffsets[jetSki->character][1].x)); \
                                                                                                                        \
        jetSki->riderAnchorPosMaybe.a = pos;                                                                            \
        jetSki->riderAnchorAccelMaybe.a = (jetSki->riderAnchorVelMaybe.a = pos - oldPos) - oldVel;                      \
    } while (0)

// Once per frame, after the substeps: velocity and speed, contact and water state, air spin, the rider's pose, and
// the trick state that the stunt scoring reads.
void UpdateJetSkiAfterMove(s32 racer) {
    JetSki* jetSki = &JetSkis[racer];
    HullPoint* p;
    f32 x;
    f32 y;
    f32 z;
    f32 tilt;
    f32 spin;
    s32 n;
    s32 bonus;
    s32 changed;
    volatile s8 fell;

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
        if (jetSki->numFramesAccelOnGround < 40 && jetSki->curSpeed < KMH_TO_UNITS(5.0f)) {
            jetSki->numFramesAccelOnGround++;
        }
    } else {
        jetSki->numFramesAccelOnGround = 0;
    }
    if (RacePhaseMaybe != 0) {
        UPDATE_RIDER_ANCHOR(x);
        UPDATE_RIDER_ANCHOR(y);
        UPDATE_RIDER_ANCHOR(z);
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
        spin = sqrtf(x * x + y * y + z * z);
        x = jetSki->hullPoints[1].vel.x - jetSki->hullCenterVel.x;
        y = jetSki->hullPoints[1].vel.y - jetSki->hullCenterVel.y;
        z = jetSki->hullPoints[1].vel.z - jetSki->hullCenterVel.z;
        spin += sqrtf(x * x + y * y + z * z);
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
            jetSki->riderJoints[JOINT_PELVIS].pos.y - (CurrentWaterLevel + GetWaveHeightAt(jetSki->riderJoints[JOINT_PELVIS].pos.x, jetSki->riderJoints[JOINT_PELVIS].pos.z)) <
            0.0f;
    }
    if (TransitionStateMaybe == -1) {
        if (jetSki->landingCountdownMaybe > 0 && --jetSki->landingCountdownMaybe == 0) {
            if ((fell = ((jetSki->anim == ANIM_GET_UP_FAST || jetSki->anim == ANIM_GET_UP_STRUGGLE) && jetSki->getUpStruggleFlagMaybe == 0) ||
                   jetSki->anim == ANIM_FALLEN || jetSki->capsizeTimerMaybe != 0 || jetSki->trickLandCelebrateStateMaybe != 2)) {
                jetSki->trickState = 8;
                lbl_80629018[racer] = 0;
            } else {
                if ((fell = ((jetSki->anim == ANIM_GET_UP_FAST || jetSki->anim == ANIM_GET_UP_STRUGGLE) && jetSki->getUpStruggleFlagMaybe == 1) ||
                       jetSki->anim == ANIM_HOLD_ON || jetSki->crashPendingMaybe != 0)) {
                    jetSki->trickState = 7;
                    lbl_80629018[racer] = 0;
                } else {
                    jetSki->trickState = 6;
                    jetSki->airSpinAmountMaybe *= jetSki->upDir.y;
                    if (lbl_80629018[racer] == 3) {
                        if (jetSki->airSpinAmountMaybe > 150.0f) {
                            bonus = 105;
                        } else {
                            bonus = 30;
                        }
                    } else if (lbl_80629018[racer] == 4) {
                        if (jetSki->airSpinAmountMaybe > 150.0f) {
                            bonus = 105;
                        } else {
                            bonus = 30;
                        }
                    } else if (lbl_80629018[racer] == 5) {
                        if (jetSki->airSpinAmountMaybe > 150.0f) {
                            bonus = 105;
                        } else {
                            bonus = 30;
                        }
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
            if (jetSki->anim == ANIM_HANDSTAND) {
                jetSki->trickState = 1;
            } else if (jetSki->anim == ANIM_BACKWARDS) {
                jetSki->trickState = 2;
            } else if (jetSki->anim == ANIM_STANDING) {
                if (jetSki->animFrame == RiderAnimEventFrames[jetSki->character][13] - 1) {
                    jetSki->trickState = 10;
                } else if (jetSki->animFrame == RiderAnimEventFrames[jetSki->character][11]) {
                    jetSki->trickState = 0;
                } else {
                    jetSki->trickState = 9;
                }
            } else {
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
                } else if (jetSki->anim != ANIM_HEEL_CLICKER && !(jetSki->anim == ANIM_LEFT_CANCAN || jetSki->anim == ANIM_RIGHT_CANCAN || jetSki->anim == ANIM_NACNAC || jetSki->anim == ANIM_COWBOY ||
                                              jetSki->anim == ANIM_BULLET || jetSki->anim == ANIM_SUPERMAN || jetSki->anim == ANIM_FLIP_SUB)) {
                    jetSki->trickState = 0;
                    lbl_80620278[racer] = 0;
                    lbl_80620288[racer] = 0;
                }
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
    jetSki->riderForeAftSwayRatio = jetSki->riderForeAftSway / RiderRestOffsets[jetSki->character][2].x;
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

static inline Buoy* GetStartFinishBuoy(void) {
    return &RacingLineLap1BuoyArray[StartFinishBuoyIndex];
}

// Where a racer starts: on the podium line in state 10, else on the grid behind the start buoy.
// TODO: two registers differ at the end: the original loads StartFinishBuoyIndex into r3 and the base into r5.
// Tried: no inline, `+` instead of `&[]`, the index or base in a local, an inline with the index as parameter.
// Also: a separate buoy pointer at each place in the declarations, `grid` reused for the index, the fields read
// through `RacingLineLap1BuoyArray[StartFinishBuoyIndex]`, `y` set elsewhere, the permuter (3 + 5 minutes).
// The registers match when the base is computed first, as in `buoy = RacingLineLap1BuoyArray; buoy +=
// StartFinishBuoyIndex;`, but then the fields aren't loaded again for MTXLookAt2 (44 lines); a separate base local,
// or an inline with parameters, costs frame slots.
// For `&Array[i]`, `emit_add` (refs/mwcc InstrSelection.c) builds the array's address only after the index's
// multiply, so the original had the base in a register first. A `[3][256]` array (the three laps are contiguous
// in .bss), a struct of the laps, casts and the index as `+` don't change it; a base or index local in the inline
// is far off (110 to 122). `buoy = RacingLineLap1BuoyArray; buoy += StartFinishBuoyIndex;` with MTXLookAt2's
// fields read through `GetStartFinishBuoy()` matches the end, but `buoy` then takes r6 in the podium branch
// (7 lines).
// emit_add selects a global's address lazily and puts it in a register only after the index, so the original's
// base was already a value (a variable or a CSE). The reload of 0x90 and 0x94 for MTXLookAt2 comes from the inline:
// the x and z lines read its temp and MTXLookAt2 reads `buoy`, which CSE doesn't see as the same base. An inline
// with the array as a parameter is propagated back (no change); with base and index in locals of their own, 53.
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
    buoy = GetStartFinishBuoy();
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
    jetSki->collisionProbesMaybe[3].vel.x = jetSki->collisionProbesMaybe[3].vel.y = jetSki->collisionProbesMaybe[3].vel.z = 0.0f;
    jetSki->collisionProbesMaybe[2].vel.x = jetSki->collisionProbesMaybe[2].vel.y = jetSki->collisionProbesMaybe[2].vel.z = 0.0f;
    jetSki->collisionProbesMaybe[1].vel.x = jetSki->collisionProbesMaybe[1].vel.y = jetSki->collisionProbesMaybe[1].vel.z = 0.0f;
    jetSki->collisionProbesMaybe[0].vel.x = jetSki->collisionProbesMaybe[0].vel.y = jetSki->collisionProbesMaybe[0].vel.z = 0.0f;
    jetSki->anim = ANIM_REGULAR;
    ResetRiderPoseStateMaybe(racer);
    jetSki->stuntHoldBonusCount = 0;
    jetSki->stuntHoldBonusTimer = 0.0f;
    jetSki->riderVertSwayRest = RiderRestOffsets[jetSki->character][2].z;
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
