#include <dolphin.h>
#include <math.h>
#include "placeholder.h"
#include <wr/buoy.h>
#include <wr/coursecollision.h>
#include <wr/cpuracerstate.h>
#include <wr/jetski.h>
#include <wr/racecontext.h>
#include <wr/mathUnk_80099F88.h>
#include <wr/wrJetSkiCpu.h>
#include <wr/wrSetCourse.h>

// The CPU racers: which racing line node each one heads for, where it aims, and the stick, buttons and
// speed factor that follow from that.

#define M_PI 3.14159265358979323846
#define ABS(x) ((x) >= 0 ? (x) : -(x))

// A line from (x0, z0) to (x1, z1) with its direction and length
typedef struct CpuSegment2D {
    f32 x0;     // 0x0
    f32 z0;     // 0x4
    f32 x1;     // 0x8
    f32 z1;     // 0xC
    f32 dirX;   // 0x10
    f32 dirZ;   // 0x14
    f32 length; // 0x18
} CpuSegment2D;

extern RaceContext RaceContexts[];
extern JetSki JetSkis[];
extern WorldOBB AnimalOBBs[];
extern WorldOBB WorldOBBs[];
extern s32 CurChampionshipPlaceByRacer[];

extern s16 CourseId;
extern s16 CourseDifficulty;
extern s8 lbl_80690FE4;
extern s16 GameKind_80690fe6;
extern s32 NextGameState;
extern s32 (*GetWaveHeightAt)(s32 x, s32 z);
extern u8 AnyAnimalOBBIsRamp;
extern s16 NumAnimalOBBs;
extern s16 NumWorldOBBs;
extern s16 StartFinishBuoyIndex;
extern s32 RacePhaseMaybe;
extern s32 NumCharactersInRace;
extern s16 RaceControlModeMaybe;
extern s16 CurrentWaterLevel;
extern u32 StartCountdownFramesLeftMaybe;
extern u32 StartCountdownFramesPerStep;

extern u16 lbl_802BCD20[][21];
extern const f32 lbl_80171E08[];
extern const f32 lbl_80171E48[];

#include "wrJetSkiCpuData.h"

static CpuSegment2D CpuAimSegment;
// To the target node, to the next node, to the next node's line points
static CpuSegment2D CpuNodeSegments[4];
CpuRacerState CpuRacerStates[8];

// .sbss globals come out in reverse declaration order
f32 CpuStartDelay;
s32 lbl_8069135C; // the character of the racer with profile 0, read by wrResult
s16 lbl_80691358; // counts 0 to 3, for mashing A while fallen
CpuRacerState* CpuRaceStruct;
Buoy* CpuBuoyArray;
JetSki* CpuJetSki;
s32 CpuLateBoostCountdown;

void InitCpuRacerStates(void) {
    s16 i;
    s16 character;

    lbl_80691358 = 0;
    for (i = 0; i < 8; i++) {
        CpuJetSki = &JetSkis[i];
        CpuRaceStruct = &CpuRacerStates[i];
        character = NextGameState == 10 ? 0 : JetSkis[i].character;
        CpuRacerStates[i].playerIdMaybe = i;
        CpuRaceStruct->character = CpuJetSki->character;
        CpuRaceStruct->recoveryPhase = 0;
        CpuRaceStruct->strandedFrameCount = 0;
        CpuRaceStruct->smthSeenType0x11Maybe = 0;
        CpuRaceStruct->field36_0x5d = 0;
        CpuRaceStruct->field37_0x5e = 0;
        CpuRaceStruct->field38_0x5f = 0;
        CpuRaceStruct->bumpSlowdownTimer = 0;
        CpuRaceStruct->wantDiveMaybe = 0;
        CpuRaceStruct->field17_0x44 = CpuSteerGainByCharacter[character];
    }
    if (lbl_80690FE4 != 0 || NextGameState == 2) {
        AssignRandomCpuProfiles();
    }
    CpuLateBoostCountdown = -1;
    CpuStartDelay = 0.0f;
}

void AssignRandomCpuProfiles(void) {
    int i;
    int profile;
    int slot;

    for (i = 0; i < NumCharactersInRace; i++) {
        CpuRacerStates[i].cpuProfileIdx = -1;
    }
    for (profile = 0; profile < NumCharactersInRace - 1; profile++) {
        slot = (anotherRand() >> 8) & 7;
        while (CpuRacerStates[slot].cpuProfileIdx != -1 || slot == 0) {
            slot++;
            slot %= NumCharactersInRace;
        }
        CpuRacerStates[slot].cpuProfileIdx = profile;
    }
    for (i = 1; i < NumCharactersInRace; i++) {
        if (CpuRacerStates[i].cpuProfileIdx == 0) {
            break;
        }
    }
    if (i == NumCharactersInRace) {
        lbl_8069135C = 1;
    } else {
        lbl_8069135C = CpuRacerStates[i].character;
    }
}

void UpdateCpuRacingLineNodes(void) {
    s32 i;
    Buoy* node;
    s16 prevIdx;
    s16 prevPrevIdx;
    s16 kind;

    if (GameKind_80690fe6 == 0 || RaceContexts[0].raceFinished != 0) {
        lbl_80691358 = (lbl_80691358 + 1) & 3;
        for (i = 0; i < NumCharactersInRace; i++) {
            CpuJetSki = &JetSkis[i];
            CpuRaceStruct = &CpuRacerStates[i];
            CpuBuoyArray = RaceContexts[i].startFinishBuoy;
            CpuRacerStates[i].progressNodeIdx = RaceContexts[i].cpuLaneNodeIdx;
            CpuRaceStruct->targetNodeIdx = RaceContexts[i].cpuLaneNodeIdx;
            CpuRaceStruct->targetNodeKind = (s16)CpuBuoyArray[CpuRaceStruct->targetNodeIdx].type;
            CpuRaceStruct->targetNextNodeIdx = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].laneNextIdx[CpuRaceStruct->character];
            CpuRaceStruct->nextTargetNodeKind = (s16)CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].type;
            CpuRaceStruct->targetPrevNodeIdx = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].lanePrevIdx[CpuRaceStruct->character];
            CpuRaceStruct->prevTargetNodeKind = (s16)CpuBuoyArray[CpuRaceStruct->targetPrevNodeIdx].type;
            if (CpuRaceStruct->stuckFrameCount < 60) {
                if (CpuBuoyArray[CpuRaceStruct->progressNodeIdx].forwardDirXZ.x
                            * (CpuJetSki->position.x - CpuBuoyArray[CpuRaceStruct->progressNodeIdx].position.x)
                        + CpuBuoyArray[CpuRaceStruct->progressNodeIdx].forwardDirXZ.y
                            * (CpuJetSki->position.z - CpuBuoyArray[CpuRaceStruct->progressNodeIdx].position.z) > 0.0f) {
                    RaceContexts[CpuRaceStruct->playerIdMaybe].cpuLaneNodeIdx
                        = CpuBuoyArray[CpuRaceStruct->progressNodeIdx].laneNextIdx[CpuRaceStruct->character];
                }
                prevIdx = CpuBuoyArray[CpuRaceStruct->progressNodeIdx].lanePrevIdx[CpuRaceStruct->character];
                if (NextGameState != 10 || prevIdx != RaceContexts[CpuRaceStruct->playerIdMaybe].lapProgressBoolsLength - 1) {
                    node = &CpuBuoyArray[prevIdx];
                    if (node->forwardDirXZ.x * (CpuJetSki->position.x - node->position.x)
                            + node->forwardDirXZ.y * (CpuJetSki->position.z - node->position.z) < 0.0f) {
                        prevPrevIdx = node->lanePrevIdx[CpuRaceStruct->character];
                        kind = CpuBuoyArray[prevPrevIdx].type;
                        if (kind != 8 && kind != 9) {
                            RaceContexts[CpuRaceStruct->playerIdMaybe].cpuLaneNodeIdx = prevPrevIdx;
                        }
                    }
                }
            }
        }
    }
}

void CpuStartCountdownThrottle(void) {
    s32 delay;
    s8 profile;

    CpuJetSki->input.stickX = 0;
    CpuJetSki->input.stickY = 0;
    profile = CpuRaceStruct->cpuProfileIdx;
    switch (profile) {
    case -1:
        if (StartCountdownFramesLeftMaybe <= StartCountdownFramesPerStep - 1) {
            CpuJetSki->input.held |= PAD_BUTTON_A;
        } else {
            CpuJetSki->input.held &= ~PAD_BUTTON_A;
        }
        break;
    default:
        switch (CourseDifficulty) {
        case 0:
            delay = CpuStartDelayFrames[0][profile];
            break;
        case 1:
            delay = CpuStartDelayFrames[1][profile];
            break;
        case 2:
            delay = CpuStartDelayFrames[2][profile];
            break;
        }
        if (StartCountdownFramesLeftMaybe <= StartCountdownFramesPerStep - delay) {
            CpuJetSki->input.pressed |= PAD_BUTTON_A;
        } else {
            CpuJetSki->input.pressed &= ~PAD_BUTTON_A;
        }
        break;
    }
}

void CpuUpdateRacer(s32 racer) {
    CpuJetSki = &JetSkis[racer];
    CpuRaceStruct = &CpuRacerStates[racer];
    CpuBuoyArray = RaceContexts[racer].startFinishBuoy;
    CpuRaceStruct->progressNodeIdx = RaceContexts[racer].cpuLaneNodeIdx;
    CpuRaceStruct->targetNodeIdx = RaceContexts[racer].cpuLaneNodeIdx;
    CpuRaceStruct->targetNodeKind = (s16)CpuBuoyArray[CpuRaceStruct->targetNodeIdx].type;
    CpuRaceStruct->targetNextNodeIdx = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].laneNextIdx[CpuRaceStruct->character];
    CpuRaceStruct->nextTargetNodeKind = (s16)CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].type;
    CpuRaceStruct->targetPrevNodeIdx = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].lanePrevIdx[CpuRaceStruct->character];
    CpuRaceStruct->prevTargetNodeKind = (s16)CpuBuoyArray[CpuRaceStruct->targetPrevNodeIdx].type;
    if ((u16)(RaceControlModeMaybe - 2) <= 1) {
        CpuFullDrive();
    } else {
        if (NextGameState == 10 && RaceControlModeMaybe == 1) {
            RacePhaseMaybe = 3;
            RaceControlModeMaybe = 3;
        }
        CpuStartCountdownThrottle();
    }
}

void CpuFullDrive(void) {
    s16 id;

    if (CpuStartDelay <= 0.0f) {
        CpuUpdateRecoveryAndRacerProximity();
        CpuUpdateNodeLineDistancesAndDirections();
        CpuUpdateTargetNode();
        CpuUpdateNodeLineDistancesAndDirections();
        CpuUpdateTargetNode();
        CpuUpdateNodeLineDistancesAndDirections();
        CpuUpdateAimPoint();
        CpuComputeSteeringInput();
        CpuAdjustPitchForWaveAndWater();
        CpuUpdateRecoveryButtons();
        CpuUpdatePostFinishThrottle();
        if (NextGameState == 10) {
            id = CpuRaceStruct->playerIdMaybe;
            if (CpuRaceStruct->progressNodeIdx == RaceContexts[id].lapProgressBoolsLength - 1) {
                JetSkis[id].skipCpuUpdate = 1;
                if (id - 1 >= 0) {
                    JetSkis[id - 1].skipCpuUpdate = 0;
                    CpuStartDelay = id - 1 == 0 ? 30.0f * lbl_8016E848[CourseId] : 0.0f;
                }
            }
        }
    } else {
        CpuStartDelay -= 1.0f;
    }

    if (CpuRaceStruct->wantDiveMaybe != 0 && CpuJetSki->numSubmergedHullPoints == 0 && CpuJetSki->curSpeed > KMH_TO_UNITS(70.0f)
            && CpuJetSki->onRampMaybe != 0 && CpuJetSki->diveState == 0 && CpuJetSki->trickState == 0) {
        switch (CpuRaceStruct->wantDiveMaybe) {
        case 3:
            break;
        case 2:
            CpuJetSki->someCommandMaybe_0xedc = 3;
            break;
        case 1:
            CpuJetSki->someCommandMaybe_0xedc = 4;
            break;
        case 4:
            CpuJetSki->someCommandMaybe_0xedc = 5;
            break;
        }
        CpuRaceStruct->wantDiveMaybe = 0;
    }

    switch (CpuJetSki->someCommandMaybe_0xedc) {
    case 3:
        if (CpuJetSki->rightRollWindupFrames <= 3) {
            CpuJetSki->someCommandMaybe_0xedc = 0;
            CpuJetSki->diveState = 2;
            CpuJetSki->trickTorque = -lbl_80171E08[CpuRaceStruct->character];
            if (CpuJetSki->airTrickStarted == 0) {
                CpuJetSki->upsideDownFlipCount = 0;
                CpuJetSki->numFramesInAir = 0;
                CpuJetSki->airTrickStarted = 1;
                CpuJetSki->airSpinAmountMaybe = 0.0f;
            }
        } else {
            CpuJetSki->input.stickX = 70;
            CpuJetSki->input.stickY = 0;
        }
        break;
    case 4:
        if (CpuJetSki->leftRollWindupFrames <= 3) {
            CpuJetSki->someCommandMaybe_0xedc = 0;
            CpuJetSki->diveState = 1;
            CpuJetSki->trickTorque = lbl_80171E08[CpuRaceStruct->character];
            if (CpuJetSki->airTrickStarted == 0) {
                CpuJetSki->upsideDownFlipCount = 0;
                CpuJetSki->numFramesInAir = 0;
                CpuJetSki->airTrickStarted = 1;
                CpuJetSki->airSpinAmountMaybe = 0.0f;
            }
        } else {
            CpuJetSki->input.stickX = -70;
            CpuJetSki->input.stickY = 0;
        }
        break;
    case 5:
        CpuJetSki->someCommandMaybe_0xedc = 0;
        CpuJetSki->diveState = 4;
        CpuJetSki->trickTorque = lbl_80171E48[CpuRaceStruct->character];
        if (CpuJetSki->airTrickStarted == 0) {
            CpuJetSki->upsideDownFlipCount = 0;
            CpuJetSki->numFramesInAir = 0;
            CpuJetSki->airTrickStarted = 1;
            CpuJetSki->airSpinAmountMaybe = 0.0f;
        }
        break;
    }

    switch (CpuJetSki->diveState) {
    case 2:
        if (CpuJetSki->numFramesInAir > 10 && CpuJetSki->isUpsideDown == 0) {
            CpuJetSki->input.stickX = 0;
            CpuJetSki->input.stickY = 0;
        } else {
            CpuJetSki->input.stickX = -70;
            CpuJetSki->input.stickY = 0;
        }
        break;
    case 1:
        if (CpuJetSki->numFramesInAir > 10 && CpuJetSki->isUpsideDown == 0) {
            CpuJetSki->input.stickX = 0;
            CpuJetSki->input.stickY = 0;
        } else {
            CpuJetSki->input.stickX = 70;
            CpuJetSki->input.stickY = 0;
        }
        break;
    case 4:
        if (CpuJetSki->numFramesInAir > 15 && CpuJetSki->isUpsideDown == 0) {
            CpuJetSki->input.stickX = 0;
            CpuJetSki->input.stickY = 0;
        } else {
            CpuJetSki->input.stickX = 0;
            CpuJetSki->input.stickY = -70;
        }
        break;
    case 3:
        break;
    }
}

// Moves the target to the next node of this racer's lane once it has passed the current one.
// The two offsets around a buoy keep the racer on the right side of it: a yellow buoy (kind 0) is passed
// on one side and a red one (kind 1) on the other.
void CpuUpdateTargetNode(void) {
    f32 dx;
    f32 dz;
    u32 i;

    if (CpuRaceStruct->stuckFrameCount == 60) {
        if (CpuJetSki->smthCanCollide == 0) {
            // Nobody can see this racer: put it back on the target node
            CpuRaceStruct->stuckFrameCount = 0;
            dx = CpuJetSki->position.x - CpuJetSki->prevFramePosition.x;
            dz = CpuJetSki->position.z - CpuJetSki->prevFramePosition.z;
            CpuJetSki->prevFramePosition.x = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.x - dx;
            CpuJetSki->prevFramePosition.z = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.z - dz;
            dx = CpuJetSki->position.x - CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.x;
            dz = CpuJetSki->position.z - CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.z;
            CpuJetSki->position.x = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.x;
            CpuJetSki->position.z = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.z;
            // TODO: this loop never runs, and it moves the same point: probably a bug in the original
            for (i = 0; i > CpuJetSki->lastHullPointIdx; i++) {
                CpuJetSki->hullPointsPtr[CpuJetSki->lastHullPointIdx].pos.x -= dx;
                CpuJetSki->hullPointsPtr[CpuJetSki->lastHullPointIdx].pos.z -= dz;
            }
        } else {
            CpuRaceStruct->targetNodeIdx = CpuRaceStruct->targetPrevNodeIdx;
            CpuRaceStruct->progressNodeIdx = RaceContexts[CpuRaceStruct->playerIdMaybe].cpuLaneNodeIdx = CpuRaceStruct->targetNodeIdx;
            CpuRefreshTargetNodeInfo();
            CpuRaceStruct->stuckFrameCount++;
            return;
        }
    }

    switch (CpuRaceStruct->targetNodeKind) {
    case 1:
        if (CpuRaceStruct->targetNodeIdx == CpuRaceStruct->progressNodeIdx && CpuRaceStruct->distToProgressGateLine < 300.0f
                && CpuBuoyArray[CpuRaceStruct->progressNodeIdx].noCollisionMaybe == 0) {
            CpuRaceStruct->targetNodeIdx = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].laneNextIdx[CpuRaceStruct->character];
            CpuRefreshTargetNodeInfo();
            return;
        }
        switch (CpuRaceStruct->nextTargetNodeKind) {
        case 1:
        case 4:
        case 15:
        case 16:
        case 17:
        case 18:
        case 19:
        case 20:
            if (CheckPointOrientation(CpuJetSki->position.x, CpuJetSki->position.z,
                                      80.0f * CpuNodeSegments[1].dirZ + CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.x,
                                      CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.z - 80.0f * CpuNodeSegments[1].dirX,
                                      CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].position.x,
                                      CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].position.z) == 1) {
                CpuRaceStruct->targetNodeIdx = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].laneNextIdx[CpuRaceStruct->character];
                CpuRefreshTargetNodeInfo();
            }
            break;
        case 0:
            if (CheckPointOrientation(CpuJetSki->position.x, CpuJetSki->position.z,
                                      80.0f * CpuNodeSegments[1].dirZ + CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.x,
                                      CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.z - 80.0f * CpuNodeSegments[1].dirX,
                                      CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].position.x - 300.0f * CpuNodeSegments[1].dirZ,
                                      300.0f * CpuNodeSegments[1].dirX + CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].position.z) == 1) {
                CpuRaceStruct->targetNodeIdx = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].laneNextIdx[CpuRaceStruct->character];
                CpuRefreshTargetNodeInfo();
            }
            break;
        case 2:
        case 3:
            if (CheckPointOrientation(CpuJetSki->position.x, CpuJetSki->position.z,
                                      80.0f * CpuNodeSegments[2].dirZ + CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.x,
                                      CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.z - 80.0f * CpuNodeSegments[2].dirX,
                                      CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].linePoint1.x - 50.0f * CpuNodeSegments[2].dirZ,
                                      50.0f * CpuNodeSegments[2].dirX + CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].linePoint1.z) == 1) {
                CpuRaceStruct->targetNodeIdx = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].laneNextIdx[CpuRaceStruct->character];
                CpuRefreshTargetNodeInfo();
            }
            break;
        }
        break;
    case 0:
        if (CpuRaceStruct->targetNodeIdx == CpuRaceStruct->progressNodeIdx && CpuRaceStruct->distToProgressGateLine < 300.0f
                && CpuBuoyArray[CpuRaceStruct->progressNodeIdx].noCollisionMaybe == 0) {
            CpuRaceStruct->targetNodeIdx = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].laneNextIdx[CpuRaceStruct->character];
            CpuRefreshTargetNodeInfo();
            return;
        }
        switch (CpuRaceStruct->nextTargetNodeKind) {
        case 0:
        case 4:
        case 15:
        case 16:
        case 17:
        case 18:
        case 19:
        case 20:
            if (CheckPointOrientation(CpuJetSki->position.x, CpuJetSki->position.z,
                                      CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.x - 80.0f * CpuNodeSegments[1].dirZ,
                                      80.0f * CpuNodeSegments[1].dirX + CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.z,
                                      CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].position.x,
                                      CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].position.z) == -1) {
                CpuRaceStruct->targetNodeIdx = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].laneNextIdx[CpuRaceStruct->character];
                CpuRefreshTargetNodeInfo();
            }
            break;
        case 1:
            if (CheckPointOrientation(CpuJetSki->position.x, CpuJetSki->position.z,
                                      CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.x - 80.0f * CpuNodeSegments[1].dirZ,
                                      80.0f * CpuNodeSegments[1].dirX + CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.z,
                                      300.0f * CpuNodeSegments[1].dirZ + CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].position.x,
                                      CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].position.z - 300.0f * CpuNodeSegments[1].dirX) == -1) {
                CpuRaceStruct->targetNodeIdx = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].laneNextIdx[CpuRaceStruct->character];
                CpuRefreshTargetNodeInfo();
            }
            break;
        case 2:
        case 3:
            if (CheckPointOrientation(CpuJetSki->position.x, CpuJetSki->position.z,
                                      CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.x - 80.0f * CpuNodeSegments[3].dirZ,
                                      80.0f * CpuNodeSegments[3].dirX + CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.z,
                                      50.0f * CpuNodeSegments[3].dirZ + CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].linePoint2.x,
                                      CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].linePoint2.z - 50.0f * CpuNodeSegments[3].dirX) == -1) {
                CpuRaceStruct->targetNodeIdx = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].laneNextIdx[CpuRaceStruct->character];
                CpuRefreshTargetNodeInfo();
            }
            break;
        }
        break;
    case 2:
    case 3:
        if (CheckPointOrientation(CpuJetSki->position.x, CpuJetSki->position.z,
                                  CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].position.x,
                                  CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].position.z,
                                  CpuBuoyArray[CpuRaceStruct->targetNodeIdx].linePoint1.x - 120.0f * CpuBuoyArray[CpuRaceStruct->targetNodeIdx].sideDirXZ.x,
                                  CpuBuoyArray[CpuRaceStruct->targetNodeIdx].linePoint1.z - 120.0f * CpuBuoyArray[CpuRaceStruct->targetNodeIdx].sideDirXZ.y) == 1
            && CheckPointOrientation(CpuJetSki->position.x, CpuJetSki->position.z,
                                     CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].position.x,
                                     CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].position.z,
                                     CpuBuoyArray[CpuRaceStruct->targetNodeIdx].linePoint2.x + 120.0f * CpuBuoyArray[CpuRaceStruct->targetNodeIdx].sideDirXZ.x,
                                     CpuBuoyArray[CpuRaceStruct->targetNodeIdx].linePoint2.z + 120.0f * CpuBuoyArray[CpuRaceStruct->targetNodeIdx].sideDirXZ.y) == -1) {
            CpuRaceStruct->targetNodeIdx = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].laneNextIdx[CpuRaceStruct->character];
            CpuRefreshTargetNodeInfo();
        }
        break;
    case 4:
    case 8:
    case 9:
    case 15:
    case 16:
    case 17:
    case 18:
    case 19:
    case 20:
        if (CpuNodeSegments[0].length < 500.0f
            || (CpuRaceStruct->distToTargetNodeLine < 500.0f && CpuNodeSegments[0].length < 1000.0f)) {
            CpuRaceStruct->targetNodeIdx = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].laneNextIdx[CpuRaceStruct->character];
            CpuRefreshTargetNodeInfo();
        }
        break;
    }
}

void CpuRefreshTargetNodeInfo(void) {
    int kind;

    CpuRaceStruct->targetNodeKind = (s16)CpuBuoyArray[CpuRaceStruct->targetNodeIdx].type;
    CpuRaceStruct->targetNextNodeIdx = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].laneNextIdx[CpuRaceStruct->character];
    CpuRaceStruct->nextTargetNodeKind = (s16)CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].type;
    CpuRaceStruct->targetPrevNodeIdx = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].lanePrevIdx[CpuRaceStruct->character];
    CpuRaceStruct->prevTargetNodeKind = (s16)CpuBuoyArray[CpuRaceStruct->targetPrevNodeIdx].type;
    if (CpuRaceStruct->stuckFrameCount > 60) {
        CpuRaceStruct->stuckFrameCount = 0;
    }
    if (CpuRaceStruct->smthSeenType0x11Maybe == 0 && CpuRaceStruct->targetNodeKind == 17) {
        CpuRaceStruct->smthSeenType0x11Maybe = 1;
    }
    kind = CpuRaceStruct->targetNodeKind;
    if ((kind == 18 || (u32)(kind - 19) <= 1) && CpuRaceStruct->wantDiveMaybe == 0) {
        switch (kind) {
        case 18:
            CpuRaceStruct->wantDiveMaybe = 2;
            break;
        case 19:
            CpuRaceStruct->wantDiveMaybe = 1;
            break;
        case 20:
            CpuRaceStruct->wantDiveMaybe = 4;
            break;
        }
    }
}

// TODO: the frame's 8 unknown bytes are 4 below the Vecs and 4 above the s16s (an unused f32 declared first plus
// PAD_STACK(4) scores 10 with symbol names masked, PAD_STACK(8) 31). Also left: the original reads `character` through
// the CpuJetSki loaded at the top and reloads it only for animFrame, and copies `flag` into `hit` (`mr r5, r0`).
void CpuUpdateRecoveryAndRacerProximity(void) {
    s16 first;
    s16 second;
    s16 firstP1;
    s16 secondP1;
    Vec p1Heading;
    Vec toP1;
    RaceContext* context;
    s8 inBoxWithP1;
    s32 flag;
    s32 hit;
    f32 distSq;
    f32 angle;
    PAD_STACK(8);

    switch (CpuJetSki->anim) {
    case ANIM_FALLEN:
        CpuRaceStruct->recoveryPhase = 1;
        break;
    case ANIM_GET_UP_FAST:
        if (CpuRaceStruct->recoveryPhase == 1) {
            CpuRaceStruct->recoveryPhase = 2;
        }
        if (CpuRaceStruct->recoveryPhase == 2 && CpuJetSki->animFrame >= lbl_802BCD20[CpuJetSki->character][6]) {
            CpuRaceStruct->recoveryPhase = 3;
        }
        break;
    }

    CpuRaceStruct->field13_0x34 = CpuJetSki->hullMoveDir.x + (CpuJetSki->hullMoveDir.x - CpuRaceStruct->field11_0x2c);
    CpuRaceStruct->field14_0x38 = CpuJetSki->hullMoveDir.z + (CpuJetSki->hullMoveDir.z - CpuRaceStruct->field12_0x30);
    Normalize2D(&CpuRaceStruct->field13_0x34, &CpuRaceStruct->field14_0x38);
    CpuRaceStruct->field11_0x2c = CpuJetSki->hullMoveDir.x;
    CpuRaceStruct->field12_0x30 = CpuJetSki->hullMoveDir.z;

    hit = flag = 1;
    if (CpuJetSki->collNormal.x == 0.0f && CpuJetSki->collNormal.y == 0.0f) {
        hit = 0;
    }
    if (hit == 0 && CpuJetSki->collNormal.z == 0.0f) {
        flag = 0;
    }
    CpuRaceStruct->unk50 = flag != 0 ? 1 : 0;

    if (CpuJetSki->inputEnabledMaybe != 0 && RaceContexts[CpuRaceStruct->playerIdMaybe].raceFinished == 0) {
        context = &RaceContexts[CpuRaceStruct->playerIdMaybe];
        if (UNITS_TO_KMH(CpuJetSki->curSpeed) < 30.0f && context->currentLap > 0 && CpuJetSki->throtte != 0) {
            hit = CpuRaceStruct->stuckFrameCount;
            if (hit < 60) {
                hit++;
                CpuRaceStruct->stuckFrameCount = hit;
            }
            CpuRaceStruct->stuckFrameCount = hit;
        } else if (CpuRaceStruct->stuckFrameCount < 60) {
            CpuRaceStruct->stuckFrameCount = 0;
        }
    } else if (UNITS_TO_KMH(CpuJetSki->curSpeed) < 20.0f && RaceContexts[CpuRaceStruct->playerIdMaybe].raceFinished == 1
               && CpuJetSki->throtte != 0) {
        hit = CpuRaceStruct->stuckFrameCount;
        if (hit < 60) {
            hit++;
            CpuRaceStruct->stuckFrameCount = hit;
        }
        CpuRaceStruct->stuckFrameCount = hit;
    } else if (CpuRaceStruct->stuckFrameCount < 60) {
        CpuRaceStruct->stuckFrameCount = 0;
    }

    CpuCheckNearRampOBB();

    FindAABBsContainingXZ(&first, &second, CpuJetSki->position.x, CpuJetSki->position.z);
    FindAABBsContainingXZ(&firstP1, &secondP1, JetSkis[0].position.x, JetSkis[0].position.z);
    if (first != -1 && (first == firstP1 || first == secondP1)) {
        inBoxWithP1 = 1;
    } else if (second != -1 && (second == firstP1 || second == secondP1)) {
        inBoxWithP1 = 1;
    } else {
        inBoxWithP1 = 0;
    }

    if (CpuRaceStruct->playerIdMaybe != 0) {
        p1Heading.x = JetSkis[0].headingMtx2d[0][0];
        p1Heading.y = 0.0f;
        p1Heading.z = JetSkis[0].headingMtx2d[0][1];
        toP1.x = JetSkis[0].position.x - CpuJetSki->position.x;
        toP1.y = 0.0f;
        toP1.z = JetSkis[0].position.z - CpuJetSki->position.z;
        distSq = toP1.x * toP1.x + toP1.z * toP1.z;
        PSVECNormalize(&toP1, &toP1);
        angle = (f32)(180.0 / M_PI) * acosf(PSVECDotProduct(&toP1, &p1Heading));

        flag = 1;
        if (!(3000.0f * 3000.0f > distSq) && inBoxWithP1 == 0) {
            flag = 0;
        }
        CpuJetSki->smthCanCollide = flag;

        CpuRaceStruct->prevFarBehindP1 = CpuRaceStruct->farBehindP1;
        flag = 0;
        hit = 0;
        if (35000.0f > distSq && RaceContexts[0].rank < RaceContexts[CpuRaceStruct->playerIdMaybe].rank) {
            hit = 1;
        }
        if (hit != 0 && angle < 70.0f) {
            flag = 1;
        }
        CpuRaceStruct->closeBehindP1 = flag;

        flag = 0;
        hit = 0;
        if (35000.0f < distSq && RaceContexts[0].rank < RaceContexts[CpuRaceStruct->playerIdMaybe].rank) {
            hit = 1;
        }
        if (hit != 0 && angle < 70.0f) {
            flag = 1;
        }
        CpuRaceStruct->farBehindP1 = flag;

        CpuRaceStruct->prevFarBehindP1_b = CpuRaceStruct->farBehindP1_b;
        flag = 0;
        hit = 0;
        if (35000.0f > distSq && RaceContexts[0].rank < RaceContexts[CpuRaceStruct->playerIdMaybe].rank) {
            hit = 1;
        }
        if (hit != 0 && angle < 70.0f) {
            flag = 1;
        }
        CpuRaceStruct->closeBehindP1_b = flag;

        flag = 0;
        hit = 0;
        if (35000.0f < distSq && RaceContexts[0].rank < RaceContexts[CpuRaceStruct->playerIdMaybe].rank) {
            hit = 1;
        }
        if (hit != 0 && angle < 70.0f) {
            flag = 1;
        }
        CpuRaceStruct->farBehindP1_b = flag;

        CpuRaceStruct->field36_0x5d = 600.0f * 600.0f > distSq;
        CpuRaceStruct->field37_0x5e = 1000.0f * 1000.0f > distSq;
        CpuRaceStruct->field38_0x5f = 800.0f * 800.0f > distSq;
    }
}

// TODO: registers only at the top of the first loop (NumWorldOBBs in r4, not r0; WorldOBBs built in r0 then `mr r3`).
// Tried: a JetSki* local, `obb` set in the `for`, `obb++` in the `for`, `&WorldOBBs[i]`, the permuter (3 min, logic-changing output only).
// Locals for extents[0] and extents[1] change the load order; a dead `extent1 = obb->extents[1];` scores the same as none.
void CpuCheckNearRampOBB(void) {
    WorldOBB* obb;
    s32 i;
    f32 radius;
    f32 dx;
    f32 dz;

    obb = WorldOBBs;
    for (i = 0; i < NumWorldOBBs; i++) {
        if (obb->isRamp != 0) {
            radius = obb->extents[2];
            dx = obb->corner.x + 0.5f * (-obb->axes[0].x * obb->extents[0] - obb->axes[1].x * obb->extents[1] - obb->axes[2].x * radius) - CpuJetSki->position.x;
            dz = obb->corner.z + 0.5f * (-obb->axes[0].z * obb->extents[0] - obb->axes[1].z * obb->extents[1] - obb->axes[2].z * radius) - CpuJetSki->position.z;
            if (dx * dx + dz * dz < radius * radius) {
                CpuRaceStruct->nearRampOBB = 1;
                return;
            }
        }
        obb++;
    }
    if (AnyAnimalOBBIsRamp == 0) {
        CpuRaceStruct->nearRampOBB = 0;
        return;
    }
    obb = AnimalOBBs;
    for (i = 0; i < NumAnimalOBBs; i++) {
        if (obb->isRamp != 0) {
            radius = obb->extents[2];
            dx = obb->corner.x + 0.5f * (-obb->axes[0].x * obb->extents[0] - obb->axes[1].x * obb->extents[1] - obb->axes[2].x * radius) - CpuJetSki->position.x;
            dz = obb->corner.z + 0.5f * (-obb->axes[0].z * obb->extents[0] - obb->axes[1].z * obb->extents[1] - obb->axes[2].z * radius) - CpuJetSki->position.z;
            if (dx * dx + dz * dz < radius * radius) {
                CpuRaceStruct->nearRampOBB = 1;
                return;
            }
        }
        obb++;
    }
    CpuRaceStruct->nearRampOBB = 0;
}

void CpuUpdateRecoveryButtons(void) {
    if (CpuJetSki->isWet == 0 && CpuRaceStruct->nearRampOBB == 0) {
        CpuJetSki->input.held ^= PAD_BUTTON_B;
    }
    if (CpuJetSki->anim == ANIM_FALLEN || CpuJetSki->anim == ANIM_GET_UP_FAST) {
        if (RaceContexts[CpuRaceStruct->playerIdMaybe].retireStatus == 0) {
            if (lbl_80691358 == 0) {
                CpuJetSki->input.held |= PAD_BUTTON_A;
            } else {
                CpuJetSki->input.held &= ~PAD_BUTTON_A;
            }
        }
    } else if (CpuJetSki->anim == ANIM_HOLD_ON && CpuRaceStruct->unk50 == 0) {
        if (CpuJetSki->nextAnim != ANIM_GET_UP_FAST && CpuJetSki->isWet == 1) {
            CpuJetSki->input.held &= ~PAD_BUTTON_A;
        } else {
            CpuJetSki->input.held |= PAD_BUTTON_A;
        }
    } else if (CpuRaceStruct->recoveryPhase == 3) {
        CpuJetSki->input.held ^= PAD_BUTTON_A;
    } else {
        CpuJetSki->input.held |= PAD_BUTTON_A;
    }
}

// fabricated: onRamp = 1 is a copy of full's register (mr), which value numbering only makes for an inline's locals,
// and a returned value costs 8 bytes of frame that the original doesn't have. It reads the globals: a JetSki* parameter
// caches CpuJetSki, which the original reloads, so it can't be CpuRacerWantsFullThrottle.
static inline void CpuWantsFullThrottle(s32* out) {
    s32 stick;
    s32 onRamp;
    s32 full;

    full = 1;
    onRamp = 0;
    if (CpuRaceStruct->nearRampOBB != 0 && RaceContexts[CpuJetSki->character].raceFinished != 0) {
        onRamp = 1;
    }
    if (onRamp == 0) {
        stick = CpuJetSki->input.stickX >= 0 ? CpuJetSki->input.stickX : -CpuJetSki->input.stickX;
        if (!(stick > 56.0)) {
            full = 0;
        }
    }
    *out = full;
}

// TODO: `ctx` is a guess: it keeps the +0x2FF of raceFinished out of the RaceContexts base (no lbzx) in both reads.
void CpuUpdatePostFinishThrottle(void) {
    s32 full;
    RaceContext* ctx;

    ctx = &RaceContexts[CpuRaceStruct->playerIdMaybe];
    if (ctx->raceFinished == 0) {
        CpuRaceStruct->bumpSlowdownTimer = CpuRaceStruct->bumpSlowdownTimer != 0 ? CpuRaceStruct->bumpSlowdownTimer - 1 : 0;
        return;
    }

    CpuJetSki->throttleForceScale = CpuFinishThrottleByDifficultyAndCharacterMaybe[CourseDifficulty][CpuRaceStruct->character];
    CpuWantsFullThrottle(&full);
    CpuJetSki->throttleForceScale = full != 0 ? 1.0f : CpuJetSki->throttleForceScale;
    CpuJetSki->throttleForceScale = CpuJetSki->onRampMaybe != 0 ? 1.05f : CpuJetSki->throttleForceScale;
    CpuJetSki->throttleForceScale = CpuJetSki->isWet == 0 ? 1.2f : CpuJetSki->throttleForceScale;
    full = 1;
    if (CpuRaceStruct->stuckFrameCount <= 15 && CpuJetSki->numFramesAccelOnGround <= 15) {
        full = 0;
    }
    CpuJetSki->throttleForceScale = full != 0 ? 1.0f : CpuJetSki->throttleForceScale;
    if (RaceContexts[0].currentLap > 1) {
        if (CpuLateBoostCountdown < 0) {
            CpuLateBoostCountdown = CpuLateBoostDelay[CourseDifficulty] * 7;
        } else if (CpuLateBoostCountdown > 0) {
            CpuLateBoostCountdown--;
        } else {
            CpuJetSki->throttleForceScale += lbl_8016E83C[CourseDifficulty];
        }
    }
    CpuJetSki->throttleForceScale = CpuJetSki->throttleForceScale < 0.2f ? 0.2f : CpuJetSki->throttleForceScale;
}

void CpuAdjustPitchForWaveAndWater(void) {
    CpuRaceStruct->waveHeightHere = GetWaveHeightAt(CpuJetSki->position.x, CpuJetSki->position.z);
    CpuRaceStruct->waveHeightAhead = GetWaveHeightAt(CpuJetSki->position.x + 512.0f * CpuJetSki->forwardDir.x,
                                                     CpuJetSki->position.z + 512.0f * CpuJetSki->forwardDir.z);
    if ((CpuRaceStruct->waveHeightHere > 20.0f || CpuRaceStruct->waveHeightAhead > 20.0f) && CpuJetSki->isWet == 1) {
        CpuJetSki->input.stickY = 70;
    } else if (CpuJetSki->forwardDir.y > 0.0f && 0.0f == CpuJetSki->isWet && CpuJetSki->position.y > CurrentWaterLevel
               && CpuRaceStruct->unk50 == 0) {
        CpuJetSki->input.stickY = 52;
    }
}

// TODO: dz is computed from x as well; it looks like a bug in the original, and the asm agrees.
void CpuAdjustAimToAvoidPlayer(void) {
    JetSki* player;
    f32 dx;
    f32 dz;
    f32 lenSq;
    f32 offset;

    player = &JetSkis[0];
    dx = player->hullPointsPtr[3].pos.x - player->hullPointsPtr[0].pos.x;
    dz = player->hullPointsPtr[3].pos.x - player->hullPointsPtr[0].pos.x;
    lenSq = dx * dx + dz * dz;
    offset = 2.0f * sqrtf(lenSq);
    dx = player->position.x - CpuJetSki->position.x;
    dz = player->position.z - CpuJetSki->position.z;
    Normalize2D(&dx, &dz);
    if (CpuAimSegment.dirX * dx + CpuAimSegment.dirZ * dz > 0.995) {
        if (CpuJetSki->leftDir.x * dx + CpuJetSki->leftDir.z * dz > 0.0f) {
            CpuAimSegment.x1 = player->position.x - offset * CpuJetSki->leftDir.x;
            CpuAimSegment.z1 = player->position.z - offset * CpuJetSki->leftDir.z;
        } else {
            CpuAimSegment.x1 = player->position.x + offset * CpuJetSki->leftDir.x;
            CpuAimSegment.z1 = player->position.z + offset * CpuJetSki->leftDir.z;
        }
        ComputeSegment2DDirAndLength(&CpuAimSegment);
    }
}

s16 CheckCpuLookaheadOutsideCorridorMaybe(f32* outDot) {
    s16 character;
    s16 nodeIdx;
    f32 lookAhead;
    f32 edgeX;
    f32 edgeZ;
    f32 aheadX;
    f32 aheadZ;
    f32 halfWidth;
    Buoy* node;
    Buoy* progress;

    character = NextGameState == 10 ? 0 : CpuJetSki->committedCharacter;
    lookAhead = CpuLookAheadsByCharacter[character];
    if (CpuRaceStruct->stuckFrameCount > 60) {
        nodeIdx = CpuBuoyArray[CpuRaceStruct->progressNodeIdx].laneNextIdx[character];
    } else {
        nodeIdx = CpuBuoyArray[CpuRaceStruct->progressNodeIdx].lanePrevIdx[character];
    }
    node = &CpuBuoyArray[nodeIdx];
    aheadX = CpuJetSki->position.x + lookAhead * CpuJetSki->hullMoveDir.x;
    aheadZ = CpuJetSki->position.z + lookAhead * CpuJetSki->hullMoveDir.z;
    halfWidth = node->halfWidthMaybe;
    edgeX = node->position.x - halfWidth * node->gateDirX;
    edgeZ = node->position.z - halfWidth * node->gateDirZ;
    progress = &CpuBuoyArray[CpuRaceStruct->progressNodeIdx];
    if (CheckPointOrientation(edgeX, edgeZ, progress->position.x - progress->halfWidthMaybe * progress->gateDirX,
                              progress->position.z - progress->halfWidthMaybe * progress->gateDirZ, aheadX, aheadZ) == 1) {
        aheadX -= node->position.x;
        aheadZ -= node->position.z;
        Normalize2D(&aheadX, &aheadZ);
        Normalize2D(&edgeX, &edgeZ);
        *outDot = edgeX * aheadX + edgeZ * aheadZ;
        return 1;
    }
    node = &CpuBuoyArray[nodeIdx];
    halfWidth = node->halfWidthMaybe;
    edgeX = node->position.x + halfWidth * node->gateDirX;
    edgeZ = node->position.z + halfWidth * node->gateDirZ;
    progress = &CpuBuoyArray[CpuRaceStruct->progressNodeIdx];
    if (CheckPointOrientation(edgeX, edgeZ, progress->position.x + progress->halfWidthMaybe * progress->gateDirX,
                              progress->position.z + progress->halfWidthMaybe * progress->gateDirZ, aheadX, aheadZ) == -1) {
        aheadX -= node->position.x;
        aheadZ -= node->position.z;
        Normalize2D(&aheadX, &aheadZ);
        Normalize2D(&edgeX, &edgeZ);
        *outDot = -(edgeX * aheadX + edgeZ * aheadZ);
        return 2;
    }
    return 0;
}

// TODO: the two `stickY = 70.0f * steer` stores have an `extsb` before the `stb` in the original (casts to s8, s16,
// s32 and u8 don't add it), and the `lbz` of stickX is scheduled later.
void CpuComputeSteeringInput(void) {
    s16 character;
    s16 outside;
    f32 leftX;
    f32 leftZ;
    f32 steer;
    f32 aimX;
    f32 aimZ;
    f32 gain;
    f32 stick;
    f32 delta;
    Buoy* node;
    PAD_STACK(4);

    character = NextGameState == 10 ? 0 : CpuJetSki->committedCharacter;
    CpuUpdateGroundReferenceDirection();
    outside = CheckCpuLookaheadOutsideCorridorMaybe(&steer);
    if (CourseDifficulty != 2 || JetSkis[0].anim == ANIM_WAVE_CROWD || (u32)(JetSkis[0].anim - ANIM_FALLEN) <= 1) {
        CpuAdjustAimToAvoidPlayer();
    }
    aimX = CpuAimSegment.dirX;
    aimZ = CpuAimSegment.dirZ;
    CpuRaceStruct->field22_0x4f = aimX * CpuJetSki->forwardDir.x + aimZ * CpuJetSki->forwardDir.z < 0.0f ? 1 : 0;
    leftX = CpuJetSki->leftDir.x;
    leftZ = CpuJetSki->leftDir.z;
    Normalize2D(&leftX, &leftZ);
    steer = aimX * leftX + aimZ * leftZ;
    if (steer < 0.15) {
        CpuRaceStruct->recoveryPhase = 0;
    }
    gain = 70.0f * CpuRaceStruct->field17_0x44 / CpuJetSki->turnTightness;
    CpuRaceStruct->field18_0x48 = steer;
    if (steer * (aimX * CpuRaceStruct->field14_0x38 - aimZ * CpuRaceStruct->field13_0x34) < 0.0f) {
        stick = 0.0f;
        CpuJetSki->input.stickY = 0;
    } else if ((steer >= 0.0f ? steer : -steer) > 0.5f) {
        if (steer < 0.0f) {
            stick = (s32)gain;
            CpuJetSki->input.stickY = -42;
        } else {
            stick = (s32)-gain;
            CpuJetSki->input.stickY = -42;
        }
    } else if ((steer >= 0.0f ? steer : -steer) > 0.05f) {
        if (steer < 0.0f) {
            stick = (s32)(gain * (2.0f * -steer));
            CpuJetSki->input.stickY = 70.0f * steer;
        } else {
            stick = (s32)(-gain * (2.0f * steer));
            CpuJetSki->input.stickY = -70.0f * steer;
        }
    } else {
        stick = 0.0f;
        CpuJetSki->input.stickY = 0;
    }
    if (CpuRaceStruct->field22_0x4f != 0) {
        stick = steer < 0.0f ? 70 : -70;
    }
    stick = stick > 70.0f ? 70.0f : stick;
    stick = stick < -70.0f ? -70.0f : stick;
    delta = stick - CpuJetSki->input.stickX;
    if (delta > 35.0f) {
        CpuJetSki->input.stickX += 35;
    } else if (delta < -35.0f) {
        CpuJetSki->input.stickX -= 35;
    } else if ((delta >= 0.0f ? delta : -delta) <= 35.0f) {
        CpuJetSki->input.stickX = stick;
    }
    CpuApplyStuckRecoverySteering(steer);
    if (outside == 0) {
        node = &CpuBuoyArray[CpuRaceStruct->targetNodeIdx];
        switch ((s16)node->type) {
        case 16:
            if (CpuJetSki->forwardDir.x * node->forwardDirXZ.x + CpuJetSki->forwardDir.z * node->forwardDirXZ.y > 0.94) {
                CpuJetSki->input.stickX = -1.0f == CheckPointOrientation(0.0f, 0.0f, CpuJetSki->forwardDir.x, CpuJetSki->forwardDir.z, node->forwardDirXZ.x, node->forwardDirXZ.y) ? 70 : -70;
                CpuJetSki->input.stickY = CpuDivePitchStick[0][character];
            }
            break;
        case 15:
            if (CpuJetSki->forwardDir.x * node->forwardDirXZ.x + CpuJetSki->forwardDir.z * node->forwardDirXZ.y > 0.94) {
                if (1.0f == CheckPointOrientation(0.0f, 0.0f, CpuJetSki->forwardDir.x, CpuJetSki->forwardDir.z, node->forwardDirXZ.x, node->forwardDirXZ.y)) {
                    CpuJetSki->input.stickX = -70;
                    CpuJetSki->input.held |= PAD_TRIGGER_L;
                } else {
                    CpuJetSki->input.stickX = 70;
                    CpuJetSki->input.held |= PAD_TRIGGER_R;
                }
            }
            break;
        }
    }
}

void CpuApplyStuckRecoverySteering(f32 steer) {
    if (CpuRaceStruct->stuckFrameCount > 40 && CpuRaceStruct->stuckFrameCount < 60) {
        CpuJetSki->input.stickY = -70;
        CpuJetSki->input.stickX = steer < 0.0f ? 70 : -70;
    }
}

void CpuUpdateGroundReferenceDirection(void) {
    f32 x;
    f32 z;

    if (CpuJetSki->impactMagWithCourseGround && CpuJetSki->isWet == 0) {
        CpuRaceStruct->strandedFrameCount++;
    } else {
        CpuRaceStruct->strandedFrameCount = 0;
    }
    if (CpuRaceStruct->unk50 == 1 && (CpuRaceStruct->strandedFrameCount > 30 || CpuJetSki->numFramesAccelOnGround > 30)) {
        x = CpuJetSki->collNormal.x;
        z = CpuJetSki->collNormal.z;
        Normalize2D(&x, &z);
        CpuAimSegment.dirX = x;
        CpuAimSegment.dirZ = z;
    }
}

void Normalize2D(f32* x, f32* z) {
    f32 lenSq;
    f32 scale;

    if ((lenSq = *x * *x + *z * *z) != 0.0f) {
        scale = 1.0f / sqrtf(lenSq);
        *x *= scale;
        *z *= scale;
    }
}

// TODO: `margin` is a guess for 8 bytes of frame (a constant local keeps its slot, like `length`). The two
// `addi r6, r4, 0x8` of segments 2 and 3 come before their `lwz r0, 0x8(r4)` in the original and after it here.
// Tried: margin set at the top, in its declaration, or right before its use, a literal 50.0f, rewrite_search.
void CpuUpdateNodeLineDistancesAndDirections(void) {
    f32 length;
    f32 margin;

    CpuNodeSegments[0].x0 = CpuJetSki->position.x;
    CpuNodeSegments[0].z0 = CpuJetSki->position.z;
    CpuNodeSegments[0].x1 = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.x;
    CpuNodeSegments[0].z1 = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.z;
    ComputeSegment2DDirAndLength(&CpuNodeSegments[0]);

    CpuNodeSegments[1].x0 = CpuJetSki->position.x;
    CpuNodeSegments[1].z0 = CpuJetSki->position.z;
    CpuNodeSegments[1].x1 = CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].position.x;
    CpuNodeSegments[1].z1 = CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].position.z;
    ComputeSegment2DDirAndLength(&CpuNodeSegments[1]);

    margin = 50.0f;
    CpuNodeSegments[2].x0 = CpuJetSki->position.x;
    CpuNodeSegments[2].z0 = CpuJetSki->position.z;
    CpuNodeSegments[2].x1 = CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].linePoint1.x - margin * CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].sideDirXZ.x;
    CpuNodeSegments[2].z1 = CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].linePoint1.z - margin * CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].sideDirXZ.y;
    ComputeSegment2DDirAndLength(&CpuNodeSegments[2]);

    CpuNodeSegments[3].x0 = CpuJetSki->position.x;
    CpuNodeSegments[3].z0 = CpuJetSki->position.z;
    CpuNodeSegments[3].x1 = CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].linePoint2.x + margin * CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].sideDirXZ.x;
    CpuNodeSegments[3].z1 = CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].linePoint2.z + margin * CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].sideDirXZ.y;
    ComputeSegment2DDirAndLength(&CpuNodeSegments[3]);

    length = 256.0f;
    CpuRaceStruct->distToProgressGateLine = DistPointToLine2D(
        CpuJetSki->position.x, CpuJetSki->position.z, CpuBuoyArray[CpuRaceStruct->progressNodeIdx].position.x,
        CpuBuoyArray[CpuRaceStruct->progressNodeIdx].position.z,
        CpuBuoyArray[CpuRaceStruct->progressNodeIdx].position.x + length * CpuBuoyArray[CpuRaceStruct->progressNodeIdx].sideDirXZ.x,
        CpuBuoyArray[CpuRaceStruct->progressNodeIdx].position.z + length * CpuBuoyArray[CpuRaceStruct->progressNodeIdx].sideDirXZ.y);
    CpuRaceStruct->distToTargetNodeLine = DistPointToLine2D(
        CpuJetSki->position.x, CpuJetSki->position.z, CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.x,
        CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.z,
        CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.x + length * CpuBuoyArray[CpuRaceStruct->targetNodeIdx].sideDirXZ.x,
        CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.z + length * CpuBuoyArray[CpuRaceStruct->targetNodeIdx].sideDirXZ.y);
}

f32 DistPointToLine2D(f32 px, f32 pz, f32 ax, f32 az, f32 bx, f32 bz) {
    f32 a;
    f32 b;
    f32 c;
    f32 len;
    f32 dist;

    if (ax == bx) {
        return ABS(px - ax);
    }
    a = (bz - az) / (bx - ax);
    b = -1.0f;
    c = az - a * ax;
    len = sqrtf(a * a + b * b);
    dist = ABS(a * px + b * pz + c);
    return dist / len;
}

s32 CheckPointOrientation(f32 px, f32 pz, f32 ax, f32 az, f32 bx, f32 bz) {
    return (ax - px) * (bz - pz) - (bx - px) * (az - pz) < 0.0f ? 1 : -1;
}

void ComputeSegment2DDirAndLength(CpuSegment2D* seg) {
    seg->dirX = seg->x1 - seg->x0;
    seg->dirZ = seg->z1 - seg->z0;
    if ((seg->length = seg->dirX * seg->dirX + seg->dirZ * seg->dirZ) != 0.0f) {
        seg->length = sqrtf(seg->length);
        seg->dirX /= seg->length;
        seg->dirZ /= seg->length;
    }
}

void CpuUpdateAimPoint(void) {
    CpuRaceStruct->nearTargetNode = (CpuRaceStruct->distToTargetNodeLine < 600.0f || CpuNodeSegments[0].length < 600.0f) ? 1 : 0;
    CpuComputeAimPoint(CpuRaceStruct->nearTargetNode);
}

// TODO: the switch's compare tree: the original tests 4 first, sends 2 and 3 to the gate code and 5 to 20 to a block
// that only branches to the end (`cmpwi 0x15`), so the source may have cases up to 20. `case 2: case 3:` for the gate,
// with or without `case 5:` to `case 20:` and with `case 4` moved last, scored worse. The frame is 0x50 short.
void CpuComputeAimPoint(s32 nearTarget) {
    f32 before;
    f32 sideways;

    before = nearTarget != 0 ? 120.0f : -50.0f;
    sideways = nearTarget != 0 ? 120.0f : 250.0f;
    CpuAimSegment.x0 = CpuJetSki->position.x;
    CpuAimSegment.z0 = CpuJetSki->position.z;
    CpuAimSegment.x1 = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.x;
    CpuAimSegment.z1 = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.z;
    switch (CpuRaceStruct->targetNodeKind) {
    case 4:
        break;
    case 0:
        if (CpuBuoyArray[CpuRaceStruct->targetNodeIdx].noCollisionMaybe != 0) {
            CpuAimSegment.x1 += 120.0f * CpuNodeSegments[0].dirX - 200.0f * CpuNodeSegments[0].dirZ;
            CpuAimSegment.z1 += 120.0f * CpuNodeSegments[0].dirZ + 200.0f * CpuNodeSegments[0].dirX;
        } else {
            CpuAimSegment.x1 += before * CpuNodeSegments[0].dirX - sideways * CpuNodeSegments[0].dirZ;
            CpuAimSegment.z1 += before * CpuNodeSegments[0].dirZ + sideways * CpuNodeSegments[0].dirX;
        }
        break;
    case 1:
        if (CpuBuoyArray[CpuRaceStruct->targetNodeIdx].noCollisionMaybe != 0) {
            CpuAimSegment.x1 += 120.0f * CpuNodeSegments[0].dirX + 200.0f * CpuNodeSegments[0].dirZ;
            CpuAimSegment.z1 += 120.0f * CpuNodeSegments[0].dirZ - 200.0f * CpuNodeSegments[0].dirX;
        } else {
            CpuAimSegment.x1 += before * CpuNodeSegments[0].dirX + sideways * CpuNodeSegments[0].dirZ;
            CpuAimSegment.z1 += before * CpuNodeSegments[0].dirZ - sideways * CpuNodeSegments[0].dirX;
        }
        break;
    default:
        // A gate: aim at the end of its line that is in the way of the line to the next node
        if (CheckPointOrientation(CpuJetSki->position.x, CpuJetSki->position.z,
                                  CpuBuoyArray[CpuRaceStruct->targetNodeIdx].linePoint2.x + 120.0f * CpuBuoyArray[CpuRaceStruct->targetNodeIdx].sideDirXZ.x,
                                  CpuBuoyArray[CpuRaceStruct->targetNodeIdx].linePoint2.z + 120.0f * CpuBuoyArray[CpuRaceStruct->targetNodeIdx].sideDirXZ.y,
                                  CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].position.x,
                                  CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].position.z) == -1) {
            CpuAimSegment.x1 = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].linePoint2.x + 120.0f * CpuBuoyArray[CpuRaceStruct->targetNodeIdx].sideDirXZ.x;
            CpuAimSegment.z1 = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].linePoint2.z + 120.0f * CpuBuoyArray[CpuRaceStruct->targetNodeIdx].sideDirXZ.y;
        } else if (CheckPointOrientation(CpuJetSki->position.x, CpuJetSki->position.z,
                                         CpuBuoyArray[CpuRaceStruct->targetNodeIdx].linePoint1.x - 120.0f * CpuBuoyArray[CpuRaceStruct->targetNodeIdx].sideDirXZ.x,
                                         CpuBuoyArray[CpuRaceStruct->targetNodeIdx].linePoint1.z - 120.0f * CpuBuoyArray[CpuRaceStruct->targetNodeIdx].sideDirXZ.y,
                                         CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].position.x,
                                         CpuBuoyArray[CpuRaceStruct->targetNextNodeIdx].position.z) == 1) {
            CpuAimSegment.x1 = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].linePoint1.x - 120.0f * CpuBuoyArray[CpuRaceStruct->targetNodeIdx].sideDirXZ.x;
            CpuAimSegment.z1 = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].linePoint1.z - 120.0f * CpuBuoyArray[CpuRaceStruct->targetNodeIdx].sideDirXZ.y;
        } else if (CpuRaceStruct->progressNodeIdx != CpuRaceStruct->targetNodeIdx) {
            if (CpuRaceStruct->prevTargetNodeKind == 0
                && CheckPointOrientation(CpuJetSki->position.x, CpuJetSki->position.z,
                                         CpuBuoyArray[CpuRaceStruct->targetPrevNodeIdx].position.x - 50.0f * CpuNodeSegments[0].dirZ,
                                         50.0f * CpuNodeSegments[0].dirX + CpuBuoyArray[CpuRaceStruct->targetPrevNodeIdx].position.z,
                                         CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.x,
                                         CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.z) == 1) {
                CpuAimSegment.x1 = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].linePoint2.x + 120.0f * CpuBuoyArray[CpuRaceStruct->targetNodeIdx].sideDirXZ.x;
                // TODO: the original reads sideDirXZ.x here, not .y: probably a bug
                CpuAimSegment.z1 = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].linePoint2.z + 120.0f * CpuBuoyArray[CpuRaceStruct->targetNodeIdx].sideDirXZ.x;
            } else if (CpuRaceStruct->prevTargetNodeKind == 1
                       && CheckPointOrientation(CpuJetSki->position.x, CpuJetSki->position.z,
                                                50.0f * CpuNodeSegments[0].dirZ + CpuBuoyArray[CpuRaceStruct->targetPrevNodeIdx].position.x,
                                                CpuBuoyArray[CpuRaceStruct->targetPrevNodeIdx].position.z - 50.0f * CpuNodeSegments[0].dirX,
                                                CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.x,
                                                CpuBuoyArray[CpuRaceStruct->targetNodeIdx].position.z) == -1) {
                CpuAimSegment.x1 = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].linePoint1.x - 120.0f * CpuBuoyArray[CpuRaceStruct->targetNodeIdx].sideDirXZ.x;
                // TODO: the original reads sideDirXZ.x here, not .y: probably a bug
                CpuAimSegment.z1 = CpuBuoyArray[CpuRaceStruct->targetNodeIdx].linePoint1.z - 120.0f * CpuBuoyArray[CpuRaceStruct->targetNodeIdx].sideDirXZ.x;
            }
        }
        break;
    }
    ComputeSegment2DDirAndLength(&CpuAimSegment);
}

// fabricated: the same as CpuWantsFullThrottle for any racer; it gives GetCpuRubberBandSpeedFactor the original's mr
static inline void CpuRacerWantsFullThrottle(JetSki* jetSki, CpuRacerState* cpu, s32* out) {
    s32 stick;
    s32 onRamp;
    s32 full;

    full = 1;
    onRamp = 0;
    if (cpu->nearRampOBB != 0 && RaceContexts[jetSki->character].raceFinished != 0) {
        onRamp = 1;
    }
    if (onRamp == 0) {
        stick = jetSki->input.stickX >= 0 ? jetSki->input.stickX : -jetSki->input.stickX;
        if (!(stick > 56.0)) {
            full = 0;
        }
    }
    *out = full;
}

// TODO: the rows are difficulty + 3 * (place of P1 / 2), and the columns are the profile + 1, so a human
// (profile -1) would read column 0.
f32 GetCpuRubberBandSpeedFactor(JetSki* jetSki, s32 racer) {
    f32 factor;
    s16 row;
    s32 id;
    s32 full;

    factor = 0.0f;
    id = CpuRacerStates[racer].playerIdMaybe;
    row = CourseDifficulty + (CurChampionshipPlaceByRacer[0] >> 1) * 3;
    if ((RaceContexts[id].currentLap == 0 && StartFinishBuoyIndex == RaceContexts[id].cpuLaneNodeIdx)
        || (RaceContexts[id].currentLap == 1
            && StartFinishBuoyIndex == RaceContexts[id].startFinishBuoy[RaceContexts[id].cpuLaneNodeIdx].lanePrevIdx[jetSki->committedCharacter])) {
        factor = CpuStartLineSpeedFactor[row][CpuRaceStruct->cpuProfileIdx + 1];
    } else if (RaceContexts[id].raceFinished == 0) {
        if (RaceContexts[racer].rank > RaceContexts[0].rank) {
            if (CpuRacerStates[racer].field37_0x5e == 0) {
                factor = jetSki->baseSpeedFactor * CpuSpeedFactorFarBehind[row][(s8)CpuRacerStates[racer].cpuProfileIdx + 1];
            } else if (CpuRacerStates[racer].field37_0x5e == 1 && CpuRacerStates[racer].field36_0x5d == 0) {
                factor = jetSki->baseSpeedFactor * CpuSpeedFactorBehind[row][(s8)CpuRacerStates[racer].cpuProfileIdx + 1];
            } else if (CpuRacerStates[racer].field36_0x5d == 1) {
                factor = jetSki->turboEffectModifier * jetSki->maxSpeedModifier * CpuSpeedFactorCloseBehind[row][(s8)CpuRacerStates[racer].cpuProfileIdx + 1];
            } else if (CpuRacerStates[racer].bumpSlowdownTimer != 0) {
                factor -= 0.9f;
            }
        } else {
            if (CpuRacerStates[racer].field38_0x5f == 1) {
                factor = jetSki->baseSpeedFactor * CpuSpeedFactorCloseAhead[row][(s8)CpuRacerStates[racer].cpuProfileIdx + 1];
            } else {
                factor = jetSki->baseSpeedFactor * CpuSpeedFactorAhead[row][(s8)CpuRacerStates[racer].cpuProfileIdx + 1];
            }
        }
    }

    CpuRacerWantsFullThrottle(jetSki, &CpuRacerStates[racer], &full);
    factor = full != 0 ? jetSki->baseSpeedFactor : factor;
    if (jetSki->onRampMaybe != 0) {
        factor = 1.05f * jetSki->baseSpeedFactor;
    }
    if (jetSki->isWet == 0) {
        factor = 1.2f * jetSki->baseSpeedFactor;
    }
    full = 1;
    if (CpuRaceStruct->stuckFrameCount <= 15 && CpuJetSki->numFramesAccelOnGround <= 15) {
        full = 0;
    }
    if (full != 0) {
        factor = jetSki->baseSpeedFactor;
    }
    if (RaceContexts[0].currentLap > 1) {
        if (CpuLateBoostCountdown < 0) {
            CpuLateBoostCountdown = CpuLateBoostDelay[CourseDifficulty] * 7;
        } else if (CpuLateBoostCountdown > 0) {
            CpuLateBoostCountdown--;
        } else {
            factor += lbl_8016E83C[CourseDifficulty];
        }
    }
    if (factor == 0.0f) {
        factor = jetSki->baseSpeedFactor;
    }
    return factor;
}
