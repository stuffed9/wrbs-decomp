#include <dolphin.h>
#include <libc/math.h>
#include <string.h>
#include <musyx.h>
#include <placeholder.h>
#include <wr/breakable.h>
#include <wr/buoy.h>
#include <wr/camera.h>
#include <wr/coursecollision.h>
#include <wr/gamekind.h>
#include <wr/jetski.h>
#include <wr/macros.h>
#include <wr/racecontext.h>
#include <wr/rideranim.h>
#include <wr/stuntscore.h>
#include <wr/timerecord.h>
#include <wr/wrRaceLogic.h>
#include <wr/wrSetCourse.h>
#include <wr/wrSound.h>
#include <wr/wrSoundQueue.h>
#include <wr/wrStatus.h>
#include <wr/debugprint.h>
#include <wr/wrBuoy.h>
#include <wr/wrCamera.h>
#include <wr/wrjetski.h>
#include <wr/wrMain.h>
#include <wr/wrRace.h>
#include <wr/wrRaceSfx.h>
#include <wr/wrReplay.h>
#include <wr/wrRider.h>
#include <wr/wrTutorial.h>
#include <wr/wrWater.h>

// The race rules: the turbo meter, buoys passed and missed, laps and lap times, ranks, retiring, the
// stunt mode score, and the records that a finished race sets.

#define TURBO_METER_MAX 75
// Added to an AddTurboMeter amount: no "bar filled" sound
#define TURBO_NO_SFX 0x4000
#define MAX_RACE_TIME_MS 599999
#define MAX_STUNT_TIME_MS 299999
#define MS_PER_FRAME 33

// The points of each stunt in stunt mode: when it starts, and per frame while it is held.
typedef struct StuntPointTable {
    s16 handstandStart; // 0x0
    s16 handstandHold; // 0x2
    s16 backwardsStart; // 0x4
    s16 backwardsHold; // 0x6
    s16 unk8; // 0x8
    s16 unkA; // 0xA
    s16 standingStart; // 0xC
    s16 standingHold; // 0xE
    s16 standingComplete; // 0x10
    s16 longDiveStart; // 0x12
    s16 longDiveHold; // 0x14
    s16 heelClickerStart; // 0x16
    s16 heelClickerHold; // 0x18
    s16 cancanStart; // 0x1A
    s16 cancanHold; // 0x1C
    s16 nacnacStart; // 0x1E
    s16 nacnacHold; // 0x20
    s16 supermanStart; // 0x22
    s16 supermanHold; // 0x24
    s16 cowboyStart; // 0x26
    s16 cowboyHold; // 0x28
    s16 bulletStart; // 0x2A
    s16 bulletHold; // 0x2C
    s16 flipSubStart; // 0x2E
    s16 flipSubHold; // 0x30
    s16 shortDiveStart; // 0x32
    s16 shortDiveHold; // 0x34
} StuntPointTable;

extern s16 StuntTimeBonusPerTenthSec; // points per 0.1 s left at a checkpoint

// .sdata

// .sbss
// TODO: define these here, in this order, when .sbss is split
extern s16 StuntModePrevTrickState[MAX_HUMAN_PLAYERS];
extern s16 StuntModeFinishTrickPoints[MAX_HUMAN_PLAYERS];
extern s16 StuntModeFinishTrickNotifDelay[MAX_HUMAN_PLAYERS];
extern s16 StuntModeFinishTimeBonus[MAX_HUMAN_PLAYERS];
extern s16 StuntModeDidHandstandSinceCheckpoint[MAX_HUMAN_PLAYERS];
extern s16 StuntModeDidBackwardsSinceCheckpoint[MAX_HUMAN_PLAYERS];
extern s16 StuntModeDidStandingSinceCheckpoint[MAX_HUMAN_PLAYERS];
extern s16 StuntModeDidStandingCompleted[MAX_HUMAN_PLAYERS];
extern s16 StuntModeDidLongDiveSinceCheckpoint[MAX_HUMAN_PLAYERS];
extern s8 StuntModeDidHeelClickerSinceCheckpoint[MAX_HUMAN_PLAYERS];
extern s8 StuntModeDidLeftCancanSinceCheckpoint[MAX_HUMAN_PLAYERS];
extern s8 StuntModeDidRightCancanSinceCheckpoint[MAX_HUMAN_PLAYERS];
extern s8 StuntModeDidNacnacSinceCheckpoint[MAX_HUMAN_PLAYERS];
extern s8 StuntModeDidSupermanSinceCheckpoint[MAX_HUMAN_PLAYERS];
extern s8 StuntModeDidCowboySinceCheckpoint[MAX_HUMAN_PLAYERS];
extern s8 StuntModeDidBulletSinceCheckpoint[MAX_HUMAN_PLAYERS];
extern s8 StuntModeDidShortDiveSinceCheckpoint[MAX_HUMAN_PLAYERS];
extern s8 StuntModeDidFlipSubSinceCheckpoint[MAX_HUMAN_PLAYERS];
extern s16 StuntModeDidHandstand[MAX_HUMAN_PLAYERS];
extern s16 StuntModeDidBackwards[MAX_HUMAN_PLAYERS];
extern s16 StuntModeDidStanding[MAX_HUMAN_PLAYERS];
extern s16 lbl_80691580[MAX_HUMAN_PLAYERS];
extern s16 StuntModeDidLongDive[MAX_HUMAN_PLAYERS];
extern s16 StuntModeDidLeftBarrelRoll[MAX_HUMAN_PLAYERS];
extern s16 StuntModeDidRightBarrelRoll[MAX_HUMAN_PLAYERS];
extern s16 StuntModeDidBackFlip[MAX_HUMAN_PLAYERS];
extern f32 PlayerX;
extern f32 PlayerY;
extern f32 PlayerZ;
extern f32 NextFinisherScoreMaybe;
extern f32 NextRetireeScoreMaybe;
extern s16 StrongwaterKeepGateIdx; // in BreakableArray: the first object of kind 2
extern f32 LineCrossingMargin;
extern s16 StuntModePendingTrickPoints[MAX_HUMAN_PLAYERS];
extern s16 StuntModeAirTrickKind[MAX_HUMAN_PLAYERS];
extern s32 NewLapRecordSet;
extern s32 RaceStartLapRecordMs;
extern s32 RaceStartTimeRecordMs;
extern s32 FramesSinceChampionshipFinish;
extern s8 RaceResultsFinalized;
extern s8 RaceProgressHalted; // stops the race timers, the finish and the ranks; never set
extern s8 RacingLineSwitchPending[MAX_RACERS]; // never set
// The bounding box of the course's buoys, and a radius around the origin that covers it
extern f32 CourseBoundsRadius;
extern f32 CourseBoundsSizeZ;
extern f32 CourseBoundsSizeX;
extern f32 CourseBoundsMaxZ;
extern f32 CourseBoundsMinZ;
extern f32 CourseBoundsMaxX;
extern f32 CourseBoundsMinX;
extern f32 CourseBoundsHalfSize;

// .data

StuntPointTable StuntPoints = {
    250, 1, 300, 1, 50, 50, 200, 1, 150, 300, 20, 500, 1, 300,
    1, 300, 1, 500, 10, 250, 1, 300, 1, 250, 1, 150, 10,
};

f32 LineCrossingMarginPerCourse[10] = {
    1500.0f, 512.0f, 1500.0f, 512.0f, 512.0f, 256.0f, 1200.0f, 800.0f, 1700.0f, 256.0f,
};

// .bss

s32 PendingTurboMeterGain[MAX_RACERS];
RaceContext RaceContexts[MAX_RACERS];
s32 StuntModeScorePlayer1[MAX_HUMAN_PLAYERS];
s32 StuntModeStuntScorePlayer1[MAX_HUMAN_PLAYERS];
s32 StuntModeRingScorePlayer1[MAX_HUMAN_PLAYERS];
s32 StuntModeTimeScorePlayer1[MAX_HUMAN_PLAYERS];
s32 NewStuntRecordPlace[MAX_HUMAN_PLAYERS]; // 1 to 3, 0 for none
TimeRecord BestTimeRecordsNormal[10][3];
TimeRecord BestLapRecordsNormal[10];
TimeRecord BestLapRecordsHard[10];
TimeRecord BestLapRecordsExpert[10];
int StartingGrid[MAX_RACERS];
s32 CourseNewLapRecord[10];
s32 CourseNewTimeRecordRank[10];
TimeRecord StuntRecordsNormal[10][3];
TimeRecord StuntRecordsHard[10][3];
TimeRecord StuntRecordsExpert[10][3];
s32 BestTimeLapSplitsMs[10][9];
TimeRecord BestTimeRecordsHard[10][3];
TimeRecord BestTimeRecordsExpert[10][3];
s16 RankOrder[MAX_RACERS];

// fabricated: the original .bss starts with PendingTurboMeterGain, so the source used it before
// CheckTurboMeterBecameFull uses RaceContexts: probably in a function that the linker stripped.
static void StrippedClearPendingTurboMeterGain(s32 racer) {
    PendingTurboMeterGain[racer] = 0;
}

// Returns 1 when the meter just became full (or just reached the passive turbo threshold).
s32 CheckTurboMeterBecameFull(s32 racer) {
    JetSki* jetSki = &JetSkis[racer];
    RaceContext* ctx = &RaceContexts[racer];
    s32 result = 0;

    if (jetSki->turboMeter >= TURBO_METER_MAX) {
        if ((ctx->turboPassiveSpeedBoost & 3) == 0) {
            ctx->turboPassiveSpeedBoost |= 2;
            result |= 1;
        }
    } else if (jetSki->turboMeter < TURBO_METER_MAX) {
        ctx->turboPassiveSpeedBoost = 0;
    }
    if (jetSki->turboMeter == TURBO_METER_MAX) {
        if ((ctx->turboPassiveSpeedBoost & 0xC) == 0) {
            ctx->turboPassiveSpeedBoost |= 8;
            result |= 1;
        }
    } else {
        ctx->turboPassiveSpeedBoost &= ~0xC;
    }
    return result;
}

void SetTurboMeter(int player, s32 value) {
    RaceContext* ctx = &RaceContexts[player];

    JetSkis[player].turboMeter = value;
    ctx->turboBarTo7 = 0.1f * JetSkis[player].turboMeter;
    ctx->smthBuoyMissed = 0;
    if (value < TURBO_METER_MAX) {
        ctx->turboPassiveSpeedBoost = 0;
    }
}

void FlushPendingTurboMeterGain(s32 racer) {
    s32* pending = &PendingTurboMeterGain[racer];

    if (*pending > 0) {
        *pending |= TURBO_NO_SFX;
    }
    AddTurboMeter(racer, *pending);
    *pending = 0;
}

// While a turbo is running, the gain is kept in PendingTurboMeterGain. Returns nonzero when a sound
// was played.
s32 AddTurboMeter(int racer, s32 amount) {
    RaceContext* ctx = &RaceContexts[racer];
    JetSki* jetSki = &JetSkis[racer];
    s32 result = 0;
    s32 before;
    s32 after;
    s32 oldBars;
    s32 bars;
    s32 noSfx = 0;

    if (amount > 0) {
        noSfx = amount & TURBO_NO_SFX;
        amount &= ~TURBO_NO_SFX;
    }
    if (amount < 0) {
        ctx->smthBuoyMissed = 2;
    } else if (amount > 0) {
        ctx->smthBuoyMissed = 1;
    } else {
        ctx->smthBuoyMissed = 0;
        return 0;
    }
    if (jetSki->turboFramesLeft > 0 && IsMeterTurboActive[racer] != 0) {
        before = PendingTurboMeterGain[racer];
        PendingTurboMeterGain[racer] += amount;
        after = PendingTurboMeterGain[racer];
    } else {
        before = jetSki->turboMeter;
        jetSki->turboMeter += amount;
        after = jetSki->turboMeter;
    }
    if (jetSki->turboMeter > TURBO_METER_MAX) {
        jetSki->turboMeter = TURBO_METER_MAX;
    } else if (jetSki->turboMeter < 0) {
        jetSki->turboMeter = 0;
    }
    if (after < TURBO_METER_MAX && racer < NumHumanPlayers && noSfx == 0) {
        oldBars = before / 15.0f;
        bars = after / 15.0f;
        if (amount > 0 && oldBars != bars && NextGameState != 9) {
            sndWriteFlag(5, bars + 1);
            PlaySfx(0xA8, 0x7F, 0x40);
            result = 1;
        }
    }
    result |= CheckTurboMeterBecameFull(racer);
    ctx->turboBarTo7 = 0.1f * jetSki->turboMeter;
    return result;
}

// TODO: the zeroing of `x` and `z` with PlayerX/PlayerZ is never read; without it the first bounds loop copies
// its loads with `fmr` (8 wrong lines). `x = 0.0f; ... PlayerX = x;` is propagated away and doesn't match.
// With ABS (written out as if/else before) and no zeroing, the loads go straight into `x` and `z`, but the stunt
// flags loop at the top spills one more register: frame 8 bigger, 85 lines of `r1` offsets and `li` order.
void InitRaceProgressAndScores(void) {
    s16 i;
    s16 j;
    RaceContext* ctx;
    f32 x;
    f32 z;

    for (i = 0; i < MAX_HUMAN_PLAYERS; i++) {
        StuntModeScorePlayer1[i] = 0;
        StuntModeStuntScorePlayer1[i] = 0;
        StuntModeRingScorePlayer1[i] = 0;
        StuntModeTimeScorePlayer1[i] = 0;
        StuntModePrevTrickState[i] = 0;
        StuntModeFinishTrickPoints[i] = 0;
        StuntModeFinishTrickNotifDelay[i] = 0;
        StuntModeFinishTimeBonus[i] = 0;
        StuntModeDidHandstandSinceCheckpoint[i] = 0;
        StuntModeDidBackwardsSinceCheckpoint[i] = 0;
        StuntModeDidStandingSinceCheckpoint[i] = 0;
        StuntModeDidStandingCompleted[i] = 0;
        StuntModeDidLongDiveSinceCheckpoint[i] = 0;
        StuntModeDidShortDiveSinceCheckpoint[i] = 0;
        StuntModeDidFlipSubSinceCheckpoint[i] = 0;
        StuntModeDidBulletSinceCheckpoint[i] = 0;
        StuntModeDidCowboySinceCheckpoint[i] = 0;
        StuntModeDidSupermanSinceCheckpoint[i] = 0;
        StuntModeDidNacnacSinceCheckpoint[i] = 0;
        StuntModeDidRightCancanSinceCheckpoint[i] = 0;
        StuntModeDidLeftCancanSinceCheckpoint[i] = 0;
        StuntModeDidHeelClickerSinceCheckpoint[i] = 0;
        StuntModeDidBackFlip[i] = 0;
        StuntModeDidRightBarrelRoll[i] = 0;
        StuntModeDidLeftBarrelRoll[i] = 0;
        StuntModeDidLongDive[i] = 0;
        lbl_80691580[i] = 0;
        StuntModeDidStanding[i] = 0;
        StuntModeDidBackwards[i] = 0;
        StuntModeDidHandstand[i] = 0;
        StuntModeNumStuntsPlayer[i] = 0;
        PassedRingsPlayer1[i] = 0;
        StuntModePendingTrickPoints[i] = 0;
        StuntModeAirTrickKind[i] = 0;
    }

    PlayerX = x = 0.0f;
    PlayerY = 0.0f;
    PlayerZ = z = 0.0f;
    for (i = 0; i < NumCharactersInRace; i++) {
        ctx = &RaceContexts[i];
        MTXScale(ctx->someMatrix, -1.0f, 1.0f, -1.0f);
        ctx->numFramesWrongWay = 0;
        ctx->arrowOpacity = 0;
        ctx->arrowNumFrames = 0;
        PendingTurboMeterGain[i] = 0;
    }

    if (EndOfRacePhase == 1) {
        NewStuntRecordFlag = 0;
        NewBestTimeFlag = 0;
        NewBestLapFlag = 0;
        NewStuntRecordRank = -1;
        NewBestTimeRank = -1;
    }

    // The bounds of the course
    CourseBoundsMinZ = 32767.0f;
    CourseBoundsMinX = 32767.0f;
    CourseBoundsMaxZ = -32768.0f;
    CourseBoundsMaxX = -32768.0f;
    CourseBoundsHalfSize = 0.0f;
    for (i = 0; i < RacingLineLap1NumBuoys; i++) {
        if (RacingLineLap1BuoyArray[i].initPosition.x < CourseBoundsMinX) {
            CourseBoundsMinX = RacingLineLap1BuoyArray[i].initPosition.x;
        }
        if (RacingLineLap1BuoyArray[i].initPosition.x > CourseBoundsMaxX) {
            CourseBoundsMaxX = RacingLineLap1BuoyArray[i].initPosition.x;
        }
        if (RacingLineLap1BuoyArray[i].initPosition.y < CourseBoundsMinZ) {
            CourseBoundsMinZ = RacingLineLap1BuoyArray[i].initPosition.y;
        }
        if (RacingLineLap1BuoyArray[i].initPosition.y > CourseBoundsMaxZ) {
            CourseBoundsMaxZ = RacingLineLap1BuoyArray[i].initPosition.y;
        }
        x = ABS(RacingLineLap1BuoyArray[i].initPosition.x);
        if (x > CourseBoundsHalfSize) {
            CourseBoundsHalfSize = x;
        }
        z = ABS(RacingLineLap1BuoyArray[i].initPosition.y);
        if (z > CourseBoundsHalfSize) {
            CourseBoundsHalfSize = z;
        }
    }
    for (i = 0; i < NumCourseOutBuoys; i++) {
        if (CourseOutBuoys[i].position.x < CourseBoundsMinX) {
            CourseBoundsMinX = CourseOutBuoys[i].position.x;
        }
        if (CourseOutBuoys[i].position.x > CourseBoundsMaxX) {
            CourseBoundsMaxX = CourseOutBuoys[i].position.x;
        }
        if (CourseOutBuoys[i].position.z < CourseBoundsMinZ) {
            CourseBoundsMinZ = CourseOutBuoys[i].position.z;
        }
        if (CourseOutBuoys[i].position.z > CourseBoundsMaxZ) {
            CourseBoundsMaxZ = CourseOutBuoys[i].position.z;
        }
        x = ABS(CourseOutBuoys[i].position.x);
        if (x > CourseBoundsHalfSize) {
            CourseBoundsHalfSize = x;
        }
        z = ABS(CourseOutBuoys[i].position.z);
        if (z > CourseBoundsHalfSize) {
            CourseBoundsHalfSize = z;
        }
    }
    if (CourseBoundsHalfSize < 4096.0f) {
        CourseBoundsHalfSize = 4096.0f;
        CourseBoundsMinX = -4096.0f;
        CourseBoundsMinZ = -4096.0f;
        CourseBoundsMaxX = -CourseBoundsMinX;
        CourseBoundsMaxZ = -CourseBoundsMinZ;
    }
    CourseBoundsSizeX = CourseBoundsMaxX - CourseBoundsMinX;
    CourseBoundsSizeZ = CourseBoundsMaxZ - CourseBoundsMinZ;
    CourseBoundsRadius = 2048.0f + 1.4142f * CourseBoundsHalfSize;

    for (i = 0; i < NumCharactersInRace; i++) {
        ctx = &RaceContexts[i];
        ctx->bestLapNumber = 0;
        ctx->currentLap = 0;
        if (FirstChampionshipRace != 0 || (GameKind_80690fe6 != 0 && GameKind_80690fe6 != 7)) {
            ctx->rank = 0;
        }
        ctx->wasPastStartLine = 0;
        ctx->lapProgress = 0;
        ctx->currentLapForBuoys = 0;
        ctx->rankScoreMaybe = 0.0f;
        ctx->nextLapProgress = ctx->cpuLaneNodeIdx = ctx->nearestRacingLineIdx = StartFinishBuoyIndex;
        ctx->nextBuoy = StartFinishBuoyIndex + 1;
        ctx->buoyCrossSide = -1;
        ctx->buoyCrossArmed = 0;
        ctx->buoyPassResult = 0;
        ctx->time = 0.0f;
        // TODO: both branches are the same in the asm
        if (GameKind_80690fe6 == 5 || IsStuntMode != 0) {
            SetTurboMeter(i, 0);
        } else {
            SetTurboMeter(i, 0);
        }
        ctx->missesCurrentLap = 0;
        ctx->totalMisses = 0;
        ctx->retiredByMisses = 0;
        ctx->nextStuntModeCheckpoint = IsStuntMode != 0 ? 1 : 0;
        ctx->splitRivalIdx = 0;
        ctx->splitDeltaMs = 0;
        ctx->splitDisplayFramesLeft = 0;
        ctx->splitState = 0;
        ctx->field55_0x318 = 0;
        ctx->courseOutCountdownFrames = 0;
        ctx->int_0x324 = 0;
        ctx->isOutOfCourse = 0;
        ctx->retireStatus = 0;
        ctx->unk2FE = 0;
        ctx->raceFinished = 0;
        ctx->unk30C[0] = 0;
        for (j = 0; j < RacingLineLap1NumBuoys; j++) {
            ctx->lapProgressBools[j] = 0;
        }
        ctx->currentLapTimeMs = 0;
        ctx->raceNumFrames = 0;
        ctx->curTotalTimeMs = 0;
        ctx->bestLapTimeMs = MAX_RACE_TIME_MS;
        if (IsStuntMode != 0) {
            ctx->stuntModeRemainingTimeMs = RacingLineLap1BuoyArray[StartFinishBuoyIndex].field40_0xf8 * 990;
        } else {
            ctx->stuntModeRemainingTimeMs = 20 * 990;
        }
        for (j = 0; j < 9; j++) {
            s16 k;

            ctx->lapMisses[j] = 0;
            ctx->lapTimes[j] = 0;
            for (k = 0; k < 8; k++) {
                ctx->lapCheckpointTimes[j].timesMs[k] = 0;
            }
        }
        ctx->unused = 0.0f;
        ctx->unk30C[1] = 0;
        ctx->onLilypadStatus = 0;
        if (NextGameState == 10) {
            if (ChampionshipLost != 0) {
                ctx->startFinishBuoy = RacingLineLap2BuoyArray;
                ctx->lapProgressBoolsLength = RacingLineLap2NumBuoys;
            } else {
                switch (i) {
                case 0:
                    ctx->startFinishBuoy = RacingLineLap1BuoyArray;
                    ctx->lapProgressBoolsLength = RacingLineLap1NumBuoys;
                    break;
                case 1:
                    ctx->startFinishBuoy = RacingLineLap2BuoyArray;
                    ctx->lapProgressBoolsLength = RacingLineLap2NumBuoys;
                    break;
                case 2:
                    ctx->startFinishBuoy = RacingLineLap3BuoyArray;
                    ctx->lapProgressBoolsLength = RacingLineLap3NumBuoys;
                    break;
                }
            }
        } else {
            ctx->startFinishBuoy = RacingLineLap1BuoyArray;
            ctx->lapProgressBoolsLength = RacingLineLap1NumBuoys;
        }
    }

    RaceProgressHalted = 0;
    RaceTimerHeld = 1;
    RaceResultsFinalized = 0;
    FramesSinceChampionshipFinish = 0;
    LineCrossingMargin = LineCrossingMarginPerCourse[CourseId];
    StrongwaterKeepGateOpening = 0;
    CurrentLapIdxMaybe = 0;
    memset(RacingLineSwitchPending, 0, sizeof(RacingLineSwitchPending));
    if (CourseId == 3) {
        for (i = 0; i < NumBreakables; i++) {
            if (BreakableArray[i].kind == 2) {
                break;
            }
        }
        StrongwaterKeepGateIdx = i < NumBreakables ? i : 0;
    }
    NextFinisherScoreMaybe = 300000.0f;
    NextRetireeScoreMaybe = -300000.0f;
    NewLapRecordThisFrame = 0;
    NewLapRecordSet = 0;
    NewTimeRecordPlace = 0;
    for (i = 0; i < MAX_HUMAN_PLAYERS; i++) {
        NewStuntRecordPlace[i] = 0;
    }
    RaceStartTimeRecordMs = BestTimeRecordsNormal[CourseId][0].timeMs;
    switch (GameKind.difficulty) {
    case 0:
        CurrentLapRecordMs = RaceStartLapRecordMs = BestLapRecordsNormal[CourseId].timeMs;
        break;
    case 1:
        CurrentLapRecordMs = RaceStartLapRecordMs = BestLapRecordsHard[CourseId].timeMs;
        break;
    case 2:
        CurrentLapRecordMs = RaceStartLapRecordMs = BestLapRecordsExpert[CourseId].timeMs;
        break;
    }

    if (KeepCourseDataLoadedMaybe == 0 || EndOfRacePhase == 3 || FirstChampionshipRace != 0) {
        if (FirstChampionshipRace != 0) {
            for (i = 0; i < NumCharactersInRace; i++) {
                RaceContexts[i].rank = StartingGrid[i] = NumCharactersInRace - 1 - i;
            }
            for (i = 0; i < 10; i++) {
                CourseNewLapRecord[i] = 0;
                CourseNewTimeRecordRank[i] = 0;
            }
        } else if (GameKind_80690fe6 == 7) {
            for (i = 0; i < MAX_RACERS; i++) {
                StartingGrid[i] = RaceContexts[i].rank;
            }
        } else if (GameKind_80690fe6 != 0) {
            for (i = 0; i < NumCharactersInRace; i++) {
                StartingGrid[i] = i;
            }
        } else if (GameKind_80690fe6 != 5) {
            for (i = 0; i < NumCharactersInRace; i++) {
                StartingGrid[i] = RaceContexts[i].rank;
            }
        }
    }
    for (i = 0; i < MAX_RACERS; i++) {
        RaceContexts[i].progressGateIdx = 0;
        RaceContexts[i].nextProgressGateIdx = 1;
    }
}

void UpdatePassiveTurboRecharge(void) {
    JetSki* jetSki;
    RaceContext* ctx;
    s16 i;

    for (i = 0; i < NumCharactersInRace; i++) {
        jetSki = &JetSkis[i];
        ctx = &RaceContexts[i];
        ctx->time += 1.0f / 30;
        if (jetSki->turboFramesLeft == 0 && jetSki->turboMeter < TURBO_METER_MAX && ctx->time >= 1.0f &&
            PassiveTurboRechargeEnabled != 0) {
            ctx->time = 0.0f;
            if (ctx->retireStatus == 0 && ctx->raceFinished == 0) {
                AddTurboMeter(i, 15);
            }
        }
        if (jetSki->position.y < 40.0f + CurrentWaterLevel &&
            CheckPosIsInsideSlowdownDeformableObject(jetSki->position.x, jetSki->position.z) != 0) {
            ctx->onLilypadStatus = ctx->onLilypadStatus != 0 ? 1 : 0x81;
        } else {
            ctx->onLilypadStatus = 0;
        }
    }
    UpdateCourseOutCountdown();
}

// Inserts a stunt score into the top 3 of a course.
#define INSERT_STUNT_RECORD(records)                                                                   \
    for (j = 0; j < 3; j++) {                                                                          \
        if (StuntModeScorePlayer1[player] > records[CourseId][j].timeMs) {                             \
            NewStuntRecordPlace[player] = j + 1;                                                       \
            NewStuntRecordRank = j;                                                                    \
            NewStuntRecordFlag = 1;                                                                    \
            for (k = 2; k > j; k--) {                                                                  \
                records[CourseId][k] = records[CourseId][k - 1];                                       \
            }                                                                                          \
            records[CourseId][j].timeMs = StuntModeScorePlayer1[player];                               \
            records[CourseId][j].character = JetSkis[0].character;                                     \
            records[CourseId][j].weather = WeatherIndex;                                               \
            break;                                                                                     \
        }                                                                                              \
    }

// Inserts the race time and the best lap of player 1 into the records of a course.
#define INSERT_TIME_RECORDS(lapRecords, timeRecords)                                                   \
    records = &lapRecords[CourseId];                                                                   \
    if (ctx->bestLapTimeMs < records->timeMs) {                                                        \
        records->timeMs = ctx->bestLapTimeMs;                                                          \
        records->character = JetSkis[0].character;                                                     \
        records->weather = WeatherIndex;                                                               \
        NewLapRecordSet = 1;                                                                              \
        NewBestLapFlag = 1;                                                                            \
    }                                                                                                  \
    records = timeRecords[CourseId];                                                                   \
    for (j = 0; j < 3; j++) {                                                                          \
        if (ctx->curTotalTimeMs < records[j].timeMs) {                                                 \
            rec = &records[j];                                                                         \
            NewTimeRecordPlace = j + 1;                                                                      \
            for (k = 2; k > j; k--) {                                                                  \
                records[k] = records[k - 1];                                                           \
            }                                                                                          \
            rec->timeMs = ctx->curTotalTimeMs;                                                         \
            rec->character = JetSkis[0].character;                                                     \
            rec->weather = WeatherIndex;                                                               \
            NewBestTimeFlag = 1;                                                                       \
            NewBestTimeRank = j;                                                                       \
            if (j == 0) {                                                                              \
                for (k = 0; k < 9; k++) {                                                              \
                    BestTimeLapSplitsMs[CourseId][k] = ctx->lapCheckpointTimes[k].timesMs[0];          \
                }                                                                                      \
            }                                                                                          \
            break;                                                                                     \
        }                                                                                              \
    }

// TODO: the instructions and the frame match; the registers differ (8 lines, asm_equiv EQUIVALENT). The notification
// scan, the stunt records and the VS splits loop on their own counters (`p`, `player`, `racer`, names invented): with
// `i`, each loop is a later web of i (on the 232 source: 145, 181 and 169 when undone alone); `p` must be declared
// after notificationsDone, allFinished before allDone (mwcc_explain's order search). TimeRecord's fields are `int`:
// with `s32` the IR shared the lap record's two reads of ctx->bestLapTimeMs (135 to 91). The print in the empty loop
// after the stunt ranks fixed the registers of the stunt ranks' first loop (91 to 86). Both accepted by the user
// (2026-12-11): the original has that loop with only its counter, and only TimeRecord.timeMs has binary evidence for
// `int`.
// 2026-12-16, three more dead prints, each possibly a fakematch (86 to 8): the pool base was r28 where the original
// has r31, because it needed two more neighbours in the second simplify scan (mwcc_explain --replay "degree <pool base>
// +2" gives every register). The rival print after the search for the racer ahead gives one; the score print in the
// RankOrder loop gives the other (any read of RaceContexts[i] there, in the sorts' outer loop or in the rank loop does
// the same; `(int)` is needed on j, a plain local in a print is dropped). The stunt record print in case 0 is why the
// original adds j to the row into a new register (`add r11, r24, r11`) where ours did `rec += j` in place: a read of
// the row at any index but j keeps the row a value of its own; cases 1 and 2, which fold the row offset into the
// stores, have no such print.
// Left: the race branch's first rank loop has NumCharactersInRace and &RaceContexts[0] in r4 and r5 swapped (the
// score print moves those IR common subexpressions' numbers; `--bands` wants three IR temps renumbered, no single
// source change). Other leads for the second neighbour, none kept: `DEBUG_PRINT("time %d\n", (int)time)` after the VS
// split's time read leaves only 2 lines, every register right, but its copy of time is coalesced after the first
// scheduling, so that block is scheduled again and `extsh.` of racer moves ahead of the currentLap load: the original
// has no copy there. A dead carry of the &RaceContexts address (`(s32)RaceContexts / 2`) at the start of the race
// branch, the VS branch or the time-ranking loop gives 0 with the rival and stunt record prints (print_probe --arith),
// a fakematch: it says only that a long-lived value derived from the pool base is missing somewhere.
// Tried 2026-12-05 (ledger): RaceResultsFinalized after ctx or last, the lap flags or weather/character swapped,
// the flags first, the condition or store as RaceContexts[0] or lapRecords[CourseId], `rec` for the lap record,
// the stunt case 0 pointer as `records`/`rec = &...[j]` (240, code changes).
// Also no better (2026-12-07): locals for call arguments (the rank, the split gap, the voice), to add neighbours
// to the pool base: 232 to 244.
// Also no better (2026-12-07, ledger): the permuter's `time = time + 1.0f / 30` (233) and its pointer to
// &BestLapRecordsHard[CourseId] set at the top (245, code changes; a fakematch); a timing print
// `OSGetTime() - startTime` at the second OSGetTime (startTime then lives in r30/r31, 604); INSERT_TIME_RECORDS as
// a static inline with pointer or array parameters (315-327, code changes); the rival's splitDeltaMs or
// splitDisplayFramesLeft copied from ctx (200-204 with registers, but the load stays: 9 left).
// Also no better (2026-12-10, ledger): the notification scan as a static helper (179, code changes), the lap record
// or the three record stores as static inlines (232 to 241 and worse), ctx++ pointer loops, `[k]` for `[j]` in the
// stunt records, per-function optimization pragmas; own variables for ctx, time, rivalTime, records, rec, tmp, j
// or k in one block, or for the other loops on `i`, change nothing once the three counters above are separate.
// Also no better (2026-12-11, ledger): a SetRecord(record, time) inline for the record stores (only the frame changes:
// its `time` parameters take slots below `scores`), the stunt ranks' first loop with a ctx pointer or other orders;
// mwcc_whatif --greedy and bcopy reversals alone or in pairs find nothing for the pool base.
// Also no better (2026-12-16, on the 8 source): the first rank loop with a ctx pointer, its tests swapped, nested or
// with `!`; prints of other reads anywhere (print_probe, plain and --early).
// 2026-12-16, second session: the score print is likely not the original's. It makes the first rank loop's start
// address (&RaceContexts[0]) an IR common subexpression shared with the print's loop, numbered below the codegen
// temps, so it is coloured after NumCharactersInRace (the r4/r5 swap); without the print that address is a codegen
// temp numbered after the bound, as in the original, and only the pool base is wrong (82, 5 with registers masked).
// On that source mwcc_whatif finds 15 kept copies that each give 0 (the lap record's reuse of ctx->bestLapTimeMs,
// `records` in cases 1 and 2, CourseNewLapRecord's address, the sorts' `j = i + 1` and loop pointers), and so does a
// dead use of the bare address RaceContexts at the head of the race branch, the rank blocks, the VS split or the time
// ranking (`(u8)RaceContexts`, `(s32)RaceContexts / 2`: value numbering makes the next loop's start pointer a copy of
// it), each only with the rival print: the original has one more copy or value of that kind, not found. No better
// (ledger, s2_*): the race or first rank loop on `ctx[i]` or ctx++ (either step order), ctx set before the race
// records' condition, `time` locals in INSERT_TIME_RECORDS, a `rival` pointer, the rival search in the loop
// condition, RaceContexts->rank, other types for the locals; prints of `ctx - RaceContexts`, of a time in the
// announce loop (`RaceContexts[0].curTotalTimeMs / 1000` gives 3: its divisor's constant is hoisted) or of the VS
// split's values (only `(int)time` after its read, 2).
void UpdateRaceLogic(void) {
    OSTime startTime; // unused, needed for the stack frame size
    s16 i;
    s16 j;
    s16 k;
    s16 rank0;
    s16 tmp;
    s32 time;
    s32 rivalTime;
    s16 allFinished;
    s16 allDone;
    s32 notificationsDone;
    s16 p;
    s32 scores[MAX_RACERS];
    RaceContext* ctx;
    TimeRecord* records;
    TimeRecord* rec;
    s16 player;
    s16 racer;

    startTime = OSGetTime();
    if (NextGameState == 9 || NextGameState == 10) {
        return;
    }
    if (GameKind_80690fe6 == 4 || GameKind_80690fe6 == 5 || GameKind_80690fe6 == 7) {
        UpdatePassiveTurboRecharge();
        return;
    }

    if (IsStuntMode != 0) {
        for (i = 0; i < NumCharactersInRace; i++) {
            UpdatePlayerCoursePosition(i);
            UpdatePlayerStuntModeProgress(i);
        }
        notificationsDone = 1;
        for (p = 0; p < NumHumanPlayers; p++) {
            for (j = 0; j < 4; j++) {
                if (StuntScoreNotifications[p][j].kind != 0) {
                    notificationsDone = 0;
                    break;
                }
            }
            if (j < 4) {
                break;
            }
        }
        if (RaceResultsFinalized == 0 && RaceContexts[0].raceFinished != 0 && RecordsEnabled != 0 &&
            StuntModeFinishTrickPoints[0] == 0 && notificationsDone) {
            RaceResultsFinalized = 1;
            for (player = 0; player < NumHumanPlayers; player++) {
                NewStuntRecordPlace[player] = 0;
                switch (GameKind.difficulty) {
                case 0:
                    for (j = 0; j < 3; j++) {
                        if (StuntModeScorePlayer1[player] > StuntRecordsNormal[CourseId][j].timeMs) {
                            NewStuntRecordPlace[player] = j + 1;
                            NewStuntRecordRank = j;
                            NewStuntRecordFlag = 1;
                            for (k = 2; k > j; k--) {
                                StuntRecordsNormal[CourseId][k] = StuntRecordsNormal[CourseId][k - 1];
                            }
                            DEBUG_PRINT("stunt record %d: %d\n", k, StuntRecordsNormal[CourseId][k].timeMs);
                            rec = StuntRecordsNormal[CourseId];
                            rec += j;
                            rec->timeMs = StuntModeScorePlayer1[player];
                            rec->character = JetSkis[0].character;
                            rec->weather = WeatherIndex;
                            break;
                        }
                    }
                    break;
                case 1:
                    INSERT_STUNT_RECORD(StuntRecordsHard);
                    break;
                case 2:
                    INSERT_STUNT_RECORD(StuntRecordsExpert);
                    break;
                }
            }
        }
    } else {
        for (i = 0; i < NumCharactersInRace; i++) {
            RaceContexts[i].time += 1.0f / 30;
            UpdatePlayerCoursePosition(i);
            UpdatePlayerRaceProgress(i);
        }
        if (RaceResultsFinalized == 0 && RaceContexts[0].raceFinished != 0 && NumHumanPlayers == 1 &&
            RecordsEnabled != 0) {
            RaceResultsFinalized = 1;
            ctx = &RaceContexts[0];
            if (UnusedReverseDirectionFlagMaybe == 0) {
                switch (GameKind.difficulty) {
                case 0:
                    INSERT_TIME_RECORDS(BestLapRecordsNormal, BestTimeRecordsNormal);
                    break;
                case 1:
                    INSERT_TIME_RECORDS(BestLapRecordsHard, BestTimeRecordsHard);
                    break;
                case 2:
                    INSERT_TIME_RECORDS(BestLapRecordsExpert, BestTimeRecordsExpert);
                    break;
                }
            }
            CourseNewTimeRecordRank[CourseId] = NewTimeRecordPlace;
            CourseNewLapRecord[CourseId] = NewLapRecordSet;
        }
    }

    // Ranks
    rank0 = RaceContexts[0].rank;
    if (RaceProgressHalted == 0 && RaceControlModeMaybe == 3 && (GameKind_80690fe6 == 0 || GameKind_80690fe6 == 3)) {
        if (IsStuntMode == 0) {
            for (i = 0; i < NumCharactersInRace; i++) {
                if (RaceContexts[i].raceFinished == 0 && RaceContexts[i].retireStatus == 0) {
                    RaceContexts[i].rankScoreMaybe = RaceContexts[i].buoyLapProgress;
                }
            }
            for (i = 0; i < NumCharactersInRace; i++) {
                RankOrder[i] = i;
                DEBUG_PRINT("racer %d score %f\n", i, RaceContexts[i].rankScoreMaybe);
            }
            for (i = 0; i < NumCharactersInRace - 1; i++) {
                for (j = i + 1; j < NumCharactersInRace; j++) {
                    if (RaceContexts[RankOrder[i]].rankScoreMaybe < RaceContexts[RankOrder[j]].rankScoreMaybe) {
                        tmp = RankOrder[i];
                        RankOrder[i] = RankOrder[j];
                        RankOrder[j] = tmp;
                    }
                }
            }
            for (i = 0; i < NumCharactersInRace; i++) {
                RaceContexts[RankOrder[i]].rank = i;
            }
            if (rank0 > RaceContexts[0].rank) {
                RaceContexts[0].rankDelta = 1;
            } else if (rank0 < RaceContexts[0].rank) {
                RaceContexts[0].rankDelta = 2;
            } else {
                RaceContexts[0].rankDelta = 0;
            }
        } else {
            for (i = 0; i < NumCharactersInRace; i++) {
                RankOrder[i] = i;
                scores[i] = StuntModeScorePlayer1[i];
                if (RaceContexts[i].retireStatus != 0) {
                    scores[i] = -1;
                }
            }
            for (i = 0; i < NumCharactersInRace - 1; i++) {
                for (j = i + 1; j < NumCharactersInRace; j++) {
                    if (scores[RankOrder[i]] < scores[RankOrder[j]]) {
                        tmp = RankOrder[i];
                        RankOrder[i] = RankOrder[j];
                        RankOrder[j] = tmp;
                    }
                }
            }
            for (i = 0; i < NumCharactersInRace; i++) {
                RaceContexts[RankOrder[i]].rank = i;
            }
            for (i = 0; i < NumCharactersInRace; i++) {
                DEBUG_PRINT("racer %d rank %d\n", i, RaceContexts[i].rank);
            }
        }
    }

    // Split times against the racer ahead
    if (GameKind_80690fe6 == 0) {
        for (i = 0; i < NumCharactersInRace; i++) {
            ctx = &RaceContexts[i];
            if (ctx->splitState != 10) {
                continue;
            }
            // TODO: check the lap index
            time = ctx->lapCheckpointTimes[ctx->currentLap - 2].timesMs[ctx->nextStuntModeCheckpoint];
            if (i == 0 && ctx->rank > 0) {
                for (j = 0; j < NumCharactersInRace; j++) {
                    if (ctx->rank - 1 == RaceContexts[j].rank) {
                        break;
                    }
                }
                DEBUG_PRINT("rival %d\n", (int)j);
                rivalTime = RaceContexts[j].lapCheckpointTimes[ctx->currentLap - 2].timesMs[ctx->nextStuntModeCheckpoint];
                if (rivalTime > 0) {
                    ctx->splitState = 1;
                    ctx->splitDeltaMs = time - rivalTime;
                    ctx->splitDisplayFramesLeft = 40;
                    ctx->splitRivalIdx = j;
                    if (ctx->rank == 1) {
                        AnnounceSplitGapSeconds(-((ctx->splitDeltaMs + 500) / 990));
                        ChampionshipSplitPopupPending = 2;
                        SplitDeltaMs = ctx->splitDeltaMs;
                        SplitPopupRivalCharacter = JetSkis[j].character;
                    }
                } else {
                    ctx->splitState = 0;
                }
            } else if (i != 0 && ctx->rank > RaceContexts[0].rank) {
                rivalTime = RaceContexts[0].lapCheckpointTimes[ctx->currentLap - 2].timesMs[ctx->nextStuntModeCheckpoint];
                if (rivalTime > 0) {
                    ctx->splitState = 1;
                    ctx->splitDeltaMs = time - rivalTime;
                    ctx->splitDisplayFramesLeft = 40;
                    if (RaceContexts[0].rank == 0 && ctx->rank == 1) {
                        AnnounceSplitGapSeconds((ctx->splitDeltaMs + 500) / 990);
                        ChampionshipSplitPopupPending = 1;
                        SplitDeltaMs = ctx->splitDeltaMs;
                        SplitPopupRivalCharacter = JetSkis[i].character;
                    }
                } else {
                    ctx->splitState = 0;
                }
            } else {
                ctx->splitState = 0;
            }
        }
    } else if (GameKind_80690fe6 == 3) {
        for (racer = 0; racer < NumCharactersInRace; racer++) {
            ctx = &RaceContexts[racer];
            if (ctx->splitState != 10) {
                continue;
            }
            if (ctx->rank == 1) {
                time = ctx->lapCheckpointTimes[ctx->currentLap - 2].timesMs[ctx->nextStuntModeCheckpoint];
                if (racer == 0) {
                    rivalTime = RaceContexts[1]
                                    .lapCheckpointTimes[ctx->currentLap - 2]
                                    .timesMs[ctx->nextStuntModeCheckpoint];
                    if (rivalTime == 0) {
                        rivalTime = time;
                    }
                    ctx->splitState = 1;
                    ctx->splitDeltaMs = time - rivalTime;
                    ctx->splitDisplayFramesLeft = 40;
                    RaceContexts[1].splitState = 2;
                    RaceContexts[1].splitDeltaMs = time - rivalTime;
                    RaceContexts[1].splitDisplayFramesLeft = 40;
                } else {
                    rivalTime = RaceContexts[0]
                                    .lapCheckpointTimes[ctx->currentLap - 2]
                                    .timesMs[ctx->nextStuntModeCheckpoint];
                    if (rivalTime == 0) {
                        rivalTime = time;
                    }
                    ctx->splitState = 1;
                    ctx->splitDeltaMs = time - rivalTime;
                    ctx->splitDisplayFramesLeft = 40;
                    RaceContexts[0].splitState = 2;
                    RaceContexts[0].splitDeltaMs = time - rivalTime;
                    RaceContexts[0].splitDisplayFramesLeft = 40;
                }
            } else {
                ctx->splitState = 0;
            }
        }
    }

    if (GameKind_80690fe6 == 3) {
        allFinished = RaceContexts[0].raceFinished;
        allDone = RaceContexts[0].raceFinished != 0 || RaceContexts[0].retireStatus != 0;
        for (i = 1; i < NumHumanPlayers; i++) {
            allFinished = allFinished != 0 && RaceContexts[i].raceFinished != 0;
            allDone = allDone != 0 && (RaceContexts[i].raceFinished != 0 || RaceContexts[i].retireStatus != 0);
        }
        RaceResultsFinalized = (RaceResultsFinalized == 0 && allDone != 0) ? 1 : RaceResultsFinalized;
    }

    // Finished racers are ranked by their time
    if ((GameKind_80690fe6 == 3 || GameKind_80690fe6 == 0) && IsStuntMode == 0) {
        for (i = 0; i < NumCharactersInRace; i++) {
            if (RaceContexts[i].raceFinished == 0) {
                continue;
            }
            for (j = 0; j < NumCharactersInRace; j++) {
                if (RaceContexts[j].raceFinished != 0 && i != j &&
                    RaceContexts[i].curTotalTimeMs < RaceContexts[j].curTotalTimeMs &&
                    RaceContexts[i].rank > RaceContexts[j].rank) {
                    tmp = RaceContexts[i].rank;
                    RaceContexts[i].rank = RaceContexts[j].rank;
                    RaceContexts[j].rank = tmp;
                }
            }
        }
    }

    OSGetTime();
    if (GameKind_80690fe6 == 0 && RaceContexts[0].raceFinished != 0 && FramesSinceChampionshipFinish < 0x7FFFFFFF) {
        FramesSinceChampionshipFinish++;
    }
    if (RaceControlModeMaybe != 3 || StartCountdownPhase == 2) {
        UpdateStartCountdown();
    }
    if (NextGameState == 5 && TransitionStateMaybe == -1 && GameKind_80690fe6 != 2 && RaceControlModeMaybe == 3 &&
        (NumHumanPlayers < 2 || PlayerRetired == 0) && GameKind_80690fe6 != 5) {
        UpdateWrongWayArrow();
    }
    UpdateCourseOutCountdown();

    // Announce the rank of a human player who just finished
    for (i = 0; i < NumHumanPlayers; i++) {
        ctx = &RaceContexts[i];
        if (!(ctx->raceFinished & 0x80)) {
            continue;
        }
        ctx->raceFinished &= ~0x80;
        if (GameKind_80690fe6 == 0) {
            if (NumHumanPlayers == 1) {
                FlushSoundQueue();
                if (NextGameState != 8) {
                    sndFXAssignVolGroup2FXId(0xDA, 0xFE);
                    PlaySfx(0xDA, -VoiceVolSetting, 0x40);
                    sndFXAssignVolGroup2FXId(0xDA, 4);
                    QueueVoiceSfx(12, ctx->rank, 0xFFFF, 75, 0, 0x10);
                } else {
                    QueueVoiceSfx(12, ctx->rank, 0xFFFF, 0, 0, 0);
                }
            }
        } else if (NumHumanPlayers > 1 && ctx->rank < 4) {
            QueueVoiceSfx(ctx->rank + 0x28, 0, 0xFFFF - ctx->rank * 2, 0, 0, 0);
            QueueVoiceSfx(CharacterNameVoices[JetSkis[i].character], 0, 0xFFFE - ctx->rank * 2, 0, 0, 0);
        }
    }
}

void UpdatePlayerCoursePosition(s16 player) {
    JetSki* jetSki = &JetSkis[player]; // unused, needed for the stack frame size
    RaceContext* ctx = &RaceContexts[player];
    Buoy* line;
    s16 curIdx;
    ProgressGate* gate;
    ProgressGate* nextGate;
    s16 nearest;
    s16 prev;
    s16 next;
    s16 playerA;
    s16 playerB;
    s16 otherA;
    s16 otherB;
    f32 dx;
    f32 dz;
    f32 dxPrev;
    f32 dzPrev;
    f32 best;
    f32 distSq;
    f32 dxNext;
    f32 dzNext;
    f32 relX;
    f32 relZ;
    f32 t;
    f32 frac;

    PlayerX = JetSkis[player].position.x;
    PlayerY = JetSkis[player].position.y;
    PlayerZ = JetSkis[player].position.z;

    // The nearest racing line buoy: the current one or one of its neighbours
    curIdx = ctx->nearestRacingLineIdx;
    line = NextGameState == 10 ? ctx->startFinishBuoy : RacingLineLap1BuoyArray;
    prev = line[curIdx].prevCourseIdx;
    next = line[curIdx].nextCourseIdx;
    nearest = curIdx;
    dxPrev = line[prev].position.x - PlayerX;
    dzPrev = line[prev].position.z - PlayerZ;
    dx = line[curIdx].position.x - PlayerX;
    dz = line[curIdx].position.z - PlayerZ;
    dxNext = line[next].position.x - PlayerX;
    dzNext = line[next].position.z - PlayerZ;
    best = dx * dx + dz * dz;
    distSq = dxPrev * dxPrev + dzPrev * dzPrev;
    if (best > distSq) {
        best = distSq;
        nearest = prev;
    }
    if (best > dxNext * dxNext + dzNext * dzNext) {
        nearest = next;
    }
    FindAABBsContainingXZ(&playerA, &playerB, PlayerX, PlayerZ);
    if (curIdx != nearest) {
        FindAABBsContainingXZ(&otherA, &otherB, line[nearest].position.x, line[nearest].position.z);
        if (playerA != -1 && (playerA == otherA || playerA == otherB)) {
            ctx->nearestRacingLineIdx = nearest;
        } else if (playerB != -1 && (playerB == otherA || playerB == otherB)) {
            ctx->nearestRacingLineIdx = nearest;
        }
    }

    if (PlayerY < 40.0f + CurrentWaterLevel && CheckPosIsInsideSlowdownDeformableObject(PlayerX, PlayerZ) != 0) {
        ctx->onLilypadStatus = ctx->onLilypadStatus != 0 ? 1 : 0x81;
    } else {
        ctx->onLilypadStatus = 0;
    }

    // Progress gates
    gate = &ProgressGates[(ctx->progressGateIdx + NumProgressGates * 100) % NumProgressGates];
    nextGate = &ProgressGates[(ctx->nextProgressGateIdx + NumProgressGates * 100) % NumProgressGates];
    FindAABBsContainingXZ(&playerA, &playerB, PlayerX, PlayerZ);
    if (nextGate->dirX * (PlayerX - nextGate->x) + nextGate->dirZ * (PlayerZ - nextGate->z) > 0.0f) {
        FindAABBsContainingXZ(&otherA, &otherB, nextGate->x, nextGate->z);
        if ((playerA != -1 && (playerA == otherA || playerA == otherB)) ||
            (playerB != -1 && (playerB == otherA || playerB == otherB))) {
            ctx->progressGateIdx = ctx->nextProgressGateIdx;
            ctx->nextProgressGateIdx++;
        }
    } else {
        if (gate->dirX * (PlayerX - gate->x) + gate->dirZ * (PlayerZ - gate->z) <= 0.0f) {
            FindAABBsContainingXZ(&otherA, &otherB, gate->x, gate->z);
            if ((playerA != -1 && (playerA == otherA || playerA == otherB)) ||
                (playerB != -1 && (playerB == otherA || playerB == otherB))) {
                ctx->nextProgressGateIdx = ctx->progressGateIdx;
                ctx->progressGateIdx--;
            }
        }
    }

    gate = &ProgressGates[(ctx->progressGateIdx + NumProgressGates * 100) % NumProgressGates];
    nextGate = &ProgressGates[(ctx->nextProgressGateIdx + NumProgressGates * 100) % NumProgressGates];
    relX = PlayerX - gate->x;
    relZ = PlayerZ - gate->z;
    dx = nextGate->x - gate->x;
    dz = nextGate->z - gate->z;
    t = (relX * dx + relZ * dz) / (dx * dx + dz * dz);
    frac = t < 0.0f ? 0.0f : (t > 0.9999f ? 0.9999f : t);
    ctx->buoyLapProgress = ctx->progressGateIdx + frac;
}

// Used for the CPU lane when the racing line changes: the nearest buoy of `buoys` that is in front of
// the player. `fromBuoys` and `fromNumBuoys` are not used.
s16 FindRacingLineBuoyIndexAheadOfPlayer(s16 player, Buoy* fromBuoys, s16 fromNumBuoys, Buoy* buoys, s16 numBuoys) {
    JetSki* jetSki = &JetSkis[player];
    s16 found = 0;
    s16 i;
    s16 x = jetSki->position.x;
    s16 z = jetSki->position.z;
    s16 dist;
    f32 bestDistSq;
    f32 distSq;
    f32 dx;
    f32 dz;
    PAD_STACK(16);

    for (i = 0; i < numBuoys; buoys++, i++) {
        if (buoys->chainGroup == jetSki->character + 3 || buoys->chainGroup == 0 || buoys->chainGroup == 2) {
            dx = buoys->position.x - x;
            dz = buoys->position.z - z;
            distSq = dx * dx + dz * dz;
            if (i == 0) {
                bestDistSq = distSq;
            } else if (distSq < bestDistSq) {
                dist = sqrt(distSq);
                if (dist != 0) {
                    dx /= dist;
                    dz /= dist;
                }
                if (dx * jetSki->forwardDir.x + dz * jetSki->forwardDir.z > 0.0f) {
                    bestDistSq = distSq;
                    found = i;
                }
            }
        }
    }
    return found;
}

// fabricated: the start line test. As an inline it explains the buoy pointer that the original computes again
// for it, and its expansion's objects put the last sqrtf slot at the original's 0x1C.
// TODO: PAD_STACK_INLINED(8) is 2 words of the expansion that x, z, dx and dz don't explain.
static inline s16 IsWithinLine(Buoy* buoy, f32 x, f32 z) {
    f32 dx;
    f32 dz;
    f32 side;
    s16 within;
    PAD_STACK_INLINED(8);

    if (buoy->isLine != 1) {
        within = 0;
    } else {
        dx = x - buoy->linePoint2.x;
        dz = z - buoy->linePoint2.z;
        side = dx * buoy->sideDirXZ.x + dz * buoy->sideDirXZ.y;
        if (StartGridSideFlippedMaybe == 0) {
            within = side <= 2.0f * buoy->halfWidth + LineCrossingMargin;
        } else {
            within = side >= -LineCrossingMargin;
        }
    }
    return within;
}

// fabricated: a value inline, not the ABS macro, for the three IR lowering temps under the last sqrtf slot
// (UpdatePlayerStuntModeProgress matches with the macro on the same lines).
static inline f32 AbsF(f32 x) {
    return x >= 0 ? x : -x;
}

// PAD_STACK(44) is dead named locals under otherB. The DEBUG_PRINT of `player + 1` on a passed buoy is the one more
// value beside the two common subexpressions of `player` (its `extsh` and the RaceContexts offset) that the
// original's registers need. The segLen root is assigned in its test: assigned first, the test reads another value
// after the `fmr`. `meter` gives the voice branches' volatile registers.
void UpdatePlayerRaceProgress(s16 player) {
    Breakable* breakable;
    JetSki* jetSki;
    s16 isHuman;
    s16 buoyIdx;
    s16 type;
    s32 passed;
    s16 playerA;
    s16 playerB;
    s16 otherA;
    s16 otherB;
    s16 i;
    s16 idx;
    s16 tmp;
    s32 played;
    s32 j;
    s16 sameArea;
    s32 inside;
    s32 meter;
    s32 sfxPlayed;
    s32 fracMs;
    s32 time;
    s32 best;
    s32 pastStart;
    RaceContext* ctx = &RaceContexts[player];
    Buoy* buoy;
    Buoy* buoys;
    f32 fx;
    f32 fz;
    f32 dx;
    f32 dz;
    f32 dist;
    f32 dot;
    f32 cross;
    f32 side;
    f32 d1;
    f32 d2;
    f32 proj;
    f32 segLen;
    f32 frac;
    PAD_STACK(44);

    if (player == 0) {
        NewLapRecordThisFrame = 0;
    }
    isHuman = player < NumHumanPlayers;
    if (ctx->splitDisplayFramesLeft != 0) {
        ctx->splitDisplayFramesLeft--;
    }

    if (CourseId == 7) {
        if (RacingLineSwitchPending[player] != 0 && CurrentLapIdxMaybe >= 2) {
            DEBUG_PRINT("P%d: lap 3 racing line\n", player + 1);
            ctx->startFinishBuoy = RacingLineLap3BuoyArray;
            ctx->lapProgressBoolsLength = RacingLineLap3NumBuoys;
            buoys = RacingLineLap2BuoyArray;
            if (JetSkis[player].isCpuControlled == 1) {
                ctx->cpuLaneNodeIdx = FindRacingLineBuoyIndexAheadOfPlayer(
                    player, buoys, RacingLineLap2NumBuoys, RacingLineLap3BuoyArray, RacingLineLap3NumBuoys);
            }
            RacingLineSwitchPending[player] = 0;
        } else if (RacingLineSwitchPending[player] != 0 && CurrentLapIdxMaybe >= 1) {
            DEBUG_PRINT("P%d: lap 2 racing line\n", player + 1);
            ctx->startFinishBuoy = RacingLineLap2BuoyArray;
            ctx->lapProgressBoolsLength = RacingLineLap2NumBuoys;
            buoys = RacingLineLap1BuoyArray;
            if (JetSkis[player].isCpuControlled == 1) {
                ctx->cpuLaneNodeIdx = FindRacingLineBuoyIndexAheadOfPlayer(
                    player, buoys, RacingLineLap1NumBuoys, RacingLineLap2BuoyArray, RacingLineLap2NumBuoys);
            }
            RacingLineSwitchPending[player] = 0;
        }
    }

    if (ctx->raceFinished == 0 && ctx->retireStatus == 0 && RaceTimerHeld == 0 && RaceProgressHalted == 0) {
        if ((ctx->currentLapTimeMs += MS_PER_FRAME) >= MAX_RACE_TIME_MS) {
            ctx->currentLapTimeMs = MAX_RACE_TIME_MS;
        }
        if ((ctx->curTotalTimeMs += MS_PER_FRAME) >= MAX_RACE_TIME_MS) {
            ctx->curTotalTimeMs = MAX_RACE_TIME_MS;
            if (player < NumHumanPlayers && GameKind_80690fe6 != 5) {
                RetirePlayer(ctx);
                return;
            }
        }
        ctx->raceNumFrames = (u16)GameStateNonPausedFrameCounter;
    }

    // Which side of the next buoy the player passes
    buoyIdx = ctx->nextLapProgress;
    buoy = &RacingLineLap1BuoyArray[buoyIdx];
    fx = buoy->forwardDirXZ.x;
    fz = buoy->forwardDirXZ.y;
    dx = PlayerX - (buoy->position.x - 0.5f * (buoy->offsetDirXZ.x * BuoyRadius));
    dz = PlayerZ - (buoy->position.z - 0.5f * (buoy->offsetDirXZ.y * BuoyRadius));
    dist = sqrtf(dx * dx + dz * dz);
    if (dist > 0.0f) {
        dx /= dist;
        dz /= dist;
    }
    dot = fx * dx + fz * dz;
    cross = fz * dx - fx * dz;
    if (ctx->buoyCrossSide == -1 && dot > 0.0f) {
        ctx->buoyCrossSide = cross >= 0.0f ? 1 : 0;
    } else if (dot <= 0.0f) {
        ctx->buoyCrossSide = -1;
    }
    if (ctx->buoyCrossArmed == 0 && ctx->buoyCrossSide == -1) {
        ctx->buoyCrossArmed = 1;
    }

    FindAABBsContainingXZ(&playerA, &playerB, PlayerX, PlayerZ);
    FindAABBsContainingXZ(&otherA, &otherB, buoy->position.x, buoy->position.z);
    if (playerA != -1 && (playerA == otherA || playerA == otherB)) {
        sameArea = 1;
    } else if (playerB != -1 && (playerB == otherA || playerB == otherB)) {
        sameArea = 1;
    } else {
        sameArea = 0;
    }

    ctx->buoyPassResult = 0;
    passed = 0;
    if (ctx->buoyCrossArmed != 0 && ctx->buoyCrossSide >= 0) {
        type = buoy->type;
        if (buoy->isLine == 1) {
            dx = buoy->linePoint1.x - buoy->linePoint2.x;
            dz = buoy->linePoint1.z - buoy->linePoint2.z;
            dist = sqrtf(dx * dx + dz * dz);
            if (dist > 0.0f) {
                dx /= dist;
                dz /= dist;
            }
            d1 = PlayerX - buoy->linePoint2.x;
            d2 = PlayerZ - buoy->linePoint2.z;
            side = d1 * dx + d2 * dz;
            if (StartGridSideFlippedMaybe == 0) {
                inside = side <= 2.0f * buoy->halfWidth + LineCrossingMargin;
            } else {
                inside = side >= -LineCrossingMargin;
            }
        }
        if (ctx->currentLap != ctx->currentLapForBuoys) {
            ctx->buoyCrossArmed = 0;
        } else if (buoy->isLine == 1 && !inside) {
            ctx->buoyCrossArmed = 0;
        } else if (buoy->isTrackBuoy != 0 && sameArea == 0) {
            ctx->buoyCrossArmed = 0;
        } else {
            ctx->unk2FE = 0;
            passed = 1;
            if (buoy->isLine == 0 && ctx->raceFinished == 0 && ctx->retireStatus == 0) {
                if ((type == 0 && ctx->buoyCrossSide == 0) || (type == 1 && ctx->buoyCrossSide == 1)) {
                    // Passed on the right side
                    if (buoy->isTrackBuoy != 0) {
                        DEBUG_PRINT("P%d: buoy passed\n", player + 1);
                        sfxPlayed = AddTurboMeter(player, 15);
                        ctx->buoyPassResult = 1;
                        if (isHuman) {
                            // TODO: both branches are the same in the asm
                            if (type == 0) {
                                if (sfxPlayed == 0) {
                                    PlaySfx(0x10, 0x7F, 0x40);
                                }
                                if (PitCrewVoiceEnabledMaybe != 0 && ctx->smthBuoyMissed != 0) {
                                    jetSki = &JetSkis[player];
                                    meter = jetSki->turboMeter;
                                    if (meter < TURBO_METER_MAX && GameKind.difficulty == 0 &&
                                        (RaceContexts[player].turboPassiveSpeedBoost & 3) != 2 &&
                                        jetSki->anim != ANIM_FALLEN && jetSki->anim != ANIM_HOLD_ON) {
                                        QueueVoiceSfx(1, meter * 4 / 76, 8, 0, 2, 0);
                                    }
                                }
                            } else {
                                if (sfxPlayed == 0) {
                                    PlaySfx(0x10, 0x7F, 0x40);
                                }
                                if (PitCrewVoiceEnabledMaybe != 0 && ctx->smthBuoyMissed != 0) {
                                    jetSki = &JetSkis[player];
                                    meter = jetSki->turboMeter;
                                    if (meter < TURBO_METER_MAX && GameKind.difficulty == 0 &&
                                        (RaceContexts[player].turboPassiveSpeedBoost & 3) != 2 &&
                                        jetSki->anim != ANIM_FALLEN && jetSki->anim != ANIM_HOLD_ON) {
                                        QueueVoiceSfx(1, meter * 4 / 76, 8, 0, 2, 0);
                                    }
                                }
                            }
                        }
                    }
                } else if ((u16)type <= 1 && buoy->isTrackBuoy != 0) {
                    // Missed
                    sfxPlayed = AddTurboMeter(player, -TURBO_METER_MAX);
                    if (isHuman) {
                        ctx->missesCurrentLap++;
                        ctx->totalMisses++;
                    }
                    if (ctx->totalMisses >= MaxBuoyMisses) {
                        ctx->retiredByMisses = 1;
                        if (isHuman) {
                            if (MultiPitCrewLoaded == 0) {
                                FlushSoundQueue();
                                QueueVoiceSfx(2, 5, 8, 0, 0, 0);
                            }
                            RetirePlayer(ctx);
                            return;
                        }
                    }
                    ctx->buoyPassResult = 2;
                    if (isHuman) {
                        if (ctx->totalMisses >= 5 && NumHumanPlayers == 1) {
                            FlushSoundQueue();
                        }
                        if (type == 0) {
                            if (sfxPlayed == 0) {
                                PlaySfx(0xF, 0x7F, 0x40);
                            }
                            if (PitCrewVoiceEnabledMaybe != 0 && (GameKind.difficulty == 0 || ctx->totalMisses >= 4)) {
                                if (ctx->totalMisses <= 2) {
                                    QueueVoiceSfx(2, 0, 8, 0x10, 0, 0);
                                } else {
                                    QueueVoiceSfx(2, ctx->totalMisses - 1, 8, 0x10, 0, 0);
                                }
                            }
                        } else {
                            if (sfxPlayed == 0) {
                                PlaySfx(0xF, 0x7F, 0x40);
                            }
                            if (PitCrewVoiceEnabledMaybe != 0 && (GameKind.difficulty == 0 || ctx->totalMisses >= 4)) {
                                if (ctx->totalMisses <= 2) {
                                    QueueVoiceSfx(2, 1, 8, 0x10, 0, 0);
                                } else {
                                    QueueVoiceSfx(2, ctx->totalMisses - 1, 8, 0x10, 0, 0);
                                }
                            }
                        }
                    }
                }
            }
            ctx->nextLapProgress = buoy->nextCourseIdx;
            if (buoy->isTrackBuoy != 0 && buoy->isLine == 0) {
                ctx->nextBuoy++;
            }
            if (ctx->nextBuoy >= NumBuoys) {
                ctx->nextBuoy = StartFinishBuoyIndex;
            }
            if (sameArea != 0) {
                ctx->nearestRacingLineIdx = buoyIdx;
            }
            ctx->buoyCrossSide = -1;
            ctx->buoyCrossArmed = 1;
            if (CourseId == 3 && StrongwaterKeepGateOpening == 0 && ctx->currentLap >= 2 && buoy->type == 6) {
                StrongwaterKeepGateOpening = 1;
                played = 0;
                for (j = 0; j < NumHumanPlayers; j++) {
                    breakable = &BreakableArray[StrongwaterKeepGateIdx];
                    dx = breakable->position.x - Cameras[j].camPos.x;
                    dz = breakable->position.z - Cameras[j].camPos.z;
                    if (dx * dx + dz * dz < 16000000.0f && played == 0) {
                        PlaySfx(0x49, 0x7F, 0x40);
                        played = 1;
                    }
                }
            }
        }
    }

    if (passed && ctx->retiredByMisses == 0 && ctx->raceFinished == 0 && ctx->retireStatus == 0 &&
        GameKind_80690fe6 != 5) {
        if (buoy->isLine == 1 && ctx->currentLap > 0) {
            // The time is corrected by where the player crossed the line between this frame and the last
            dx = PlayerX - buoy->position.x;
            dz = PlayerZ - buoy->position.z;
            dot = dx * fx + dz * fz;
            dot = AbsF(dot);
            dx = JetSkis[player].prevFramePosition.x - buoy->position.x;
            dz = JetSkis[player].prevFramePosition.z - buoy->position.z;
            dist = dx * fx + dz * fz;
            dist = AbsF(dist);
            dot /= dot + dist;
            fracMs = 33.0f * dot;
            if (buoy->type == 3) {
                ctx->nextStuntModeCheckpoint = 0;
            }
            time = ctx->curTotalTimeMs - fracMs;
            ctx->lapCheckpointTimes[ctx->currentLap - 1].timesMs[ctx->nextStuntModeCheckpoint] = time;
            if (RaceResultsFinalized == 0 && (buoyIdx != StartFinishBuoyIndex || ctx->currentLap < NumLaps)) {
                if (GameKind_80690fe6 == 1 && UnusedReverseDirectionFlagMaybe == 0 && buoyIdx == StartFinishBuoyIndex &&
                    ctx->currentLap <= 2) {
                    best = BestTimeLapSplitsMs[CourseId][ctx->currentLap - 1];
                    if (best > 0) {
                        if (time > best) {
                            ctx->splitState = 1;
                            ctx->splitDeltaMs = time - best;
                        } else {
                            ctx->splitState = 2;
                            ctx->splitDeltaMs = best - time;
                        }
                        ctx->splitDisplayFramesLeft = 40;
                    }
                } else if (GameKind_80690fe6 == 0 || GameKind_80690fe6 == 3) {
                    ctx->splitState = 10;
                } else {
                    ctx->splitState = 0;
                }
            }
        }
        if (buoyIdx == StartFinishBuoyIndex) {
            if (ctx->currentLap > 0) {
                ctx->currentLapTimeMs -= fracMs;
                if (ctx->currentLap <= 9) {
                    ctx->lapTimes[ctx->currentLap - 1] = ctx->currentLapTimeMs;
                    ctx->lapEndFrameNums[ctx->currentLap - 1] = ctx->raceNumFrames;
                    ctx->lapMisses[ctx->currentLap - 1] = ctx->missesCurrentLap;
                } else {
                    for (i = 0; i < 8; i++) {
                        ctx->lapTimes[i] = ctx->lapTimes[i + 1];
                        ctx->lapEndFrameNums[i] = ctx->lapEndFrameNums[i + 1];
                        ctx->lapMisses[i] = ctx->lapMisses[i + 1];
                    }
                    ctx->lapTimes[8] = ctx->currentLapTimeMs;
                    ctx->lapEndFrameNums[8] = ctx->raceNumFrames;
                    ctx->lapMisses[8] = ctx->missesCurrentLap;
                }
                if (ctx->currentLapTimeMs < ctx->bestLapTimeMs) {
                    ctx->bestLapTimeMs = ctx->currentLapTimeMs;
                    ctx->bestLapNumber = ctx->currentLap;
                }
                if (NumHumanPlayers == 1 && player == 0) {
                    if (ctx->bestLapTimeMs < CurrentLapRecordMs) {
                        CurrentLapRecordMs = ctx->bestLapTimeMs;
                        NewLapRecordThisFrame = 1;
                        if (GameKind_80690fe6 == 1 && ctx->currentLap < NumLaps) {
                            TimeTrialLapRecordSet = 1;
                        }
                        if (ctx->currentLap < NumLaps) {
                            if (GameKind_80690fe6 == 1) {
                                QueueVoiceSfx(10, 1, 6, 0, 0, 0);
                                PlaySfx(6, 0x7F, 0x40);
                            } else {
                                tmp = ctx->currentLap == NumLaps - 1 ? 0x81 : 1;
                                PlaySfx(1, 0x7F, 0x40);
                                if (tmp == 0x81) {
                                    QueueVoiceSfx(9, ctx->rank == 1 ? 0 : 1, 5, 0, 0, 0);
                                } else if (ctx->rank >= 2) {
                                    QueueVoiceSfx(8, ctx->rank, 5, 0, 0, 0);
                                }
                            }
                        }
                    } else if (ctx->currentLap < NumLaps) {
                        tmp = ctx->currentLap == NumLaps - 1 ? 0x80 : 0;
                        if (GameKind_80690fe6 == 1 && ctx->splitState == 2) {
                            tmp += 2;
                        }
                        if (GameKind_80690fe6 != 1) {
                            if (tmp == 0x80) {
                                QueueVoiceSfx(9, ctx->rank == 1 ? 0 : 1, 5, 0, 0, 0);
                            } else if (ctx->rank >= 2) {
                                QueueVoiceSfx(8, ctx->rank, 5, 0, 0, 0);
                            }
                        }
                        PlaySfx(1, 0x7F, 0x40);
                    }
                } else if (NumHumanPlayers >= 2 && isHuman && ctx->currentLap < NumLaps) {
                    PlaySfx(1, 0x7F, 0x40);
                }
                ctx->currentLapTimeMs = fracMs;
                if (CourseId == 3 && ctx->currentLap >= 1) {
                    ctx->startFinishBuoy = RacingLineLap2BuoyArray;
                    ctx->lapProgressBoolsLength = RacingLineLap2NumBuoys;
                }
                if (isHuman && CurrentLapIdxMaybe < ctx->currentLap) {
                    CurrentLapIdxMaybe++;
                    if (CourseId == 7) {
                        memset(RacingLineSwitchPending, 1, sizeof(RacingLineSwitchPending));
                    }
                }
                if (isHuman && ctx->currentLap < NumLaps && GameKind_80690fe6 == 0) {
                    sndFXAssignVolGroup2FXId(0xD4, 4);
                    PlaySfx(0xD4, 0x7F, 0x40);
                    sndFXAssignVolGroup2FXId(0xD4, 0xFE);
                }
                if (ctx->currentLap >= NumLaps && RaceProgressHalted == 0) {
                    if (isHuman && ctx->raceFinished == 0) {
                        ctx->raceFinished = 1;
                        if (GameKind_80690fe6 == 0) {
                            if (NumHumanPlayers == 1) {
                                ctx->raceFinished |= 0x80;
                            }
                        } else if (NumHumanPlayers > 1 && ctx->rank < 4) {
                            ctx->raceFinished |= 0x80;
                        }
                    } else {
                        ctx->raceFinished = 1;
                    }
                    ctx->rankScoreMaybe = NextFinisherScoreMaybe;
                    NextFinisherScoreMaybe -= 10000.0f;
                    tmp = NumLaps;
                    if (tmp > 9) {
                        tmp = 9;
                    }
                    ctx->curTotalTimeMs = 0;
                    for (i = 0; i < tmp; i++) {
                        ctx->curTotalTimeMs += ctx->lapTimes[i];
                    }
                    if (!isHuman) {
                        SetTurboMeter(player, 0);
                    }
                }
            }
            if (ctx->currentLap < NumLaps) {
                ctx->currentLap++;
                ctx->currentLapForBuoys = ctx->currentLap;
            }
            ctx->missesCurrentLap = 0;
            for (i = 1; i < ctx->lapProgressBoolsLength; i++) {
                ctx->lapProgressBools[i] = 0;
            }
            if (ctx->currentLap > 1 && ctx->raceFinished == 0) {
                ctx->unk30C[1] = 1;
            }
        }
        ctx->lapProgressBools[buoyIdx] = 1;
    }

    if (GameKind_80690fe6 == 5) {
        ctx->lapProgress = 0;
        ctx->rankScoreMaybe = 0.0f;
        return;
    }

    // Crossing the start line backwards and forwards
    buoys = RacingLineLap1BuoyArray;
    dx = PlayerX - buoys[StartFinishBuoyIndex].position.x;
    dz = PlayerZ - buoys[StartFinishBuoyIndex].position.z;
    d1 = dx * buoys[StartFinishBuoyIndex].forwardDirXZ.x + dz * buoys[StartFinishBuoyIndex].forwardDirXZ.y;
    pastStart = d1 > 0.0f;
    if (AbsF(d1) < 150.0f) {
        if (IsWithinLine(&buoys[StartFinishBuoyIndex], PlayerX, PlayerZ) && PointsShareAABB(PlayerX, PlayerZ, buoys[StartFinishBuoyIndex].position.x, buoys[StartFinishBuoyIndex].position.z)) {
            if (pastStart && ctx->wasPastStartLine == 0 && ctx->currentLapForBuoys < ctx->currentLap) {
                ctx->currentLapForBuoys++;
            } else if (!pastStart && ctx->wasPastStartLine != 0 && ctx->currentLapForBuoys > -50) {
                ctx->currentLapForBuoys--;
            }
        }
    }
    ctx->wasPastStartLine = pastStart;

    // Progress along the racing line, for the ranks
    segLen = 0.0f;
    proj = 0.0f;
    idx = ctx->nearestRacingLineIdx;
    for (i = 0; i < ctx->lapProgressBoolsLength; i++, idx = buoys[idx].prevCourseIdx) {
        d1 = PlayerX - buoys[idx].position.x;
        d2 = PlayerZ - buoys[idx].position.z;
        if (d1 * buoys[idx].forwardDirXZ.x + d2 * buoys[idx].forwardDirXZ.y <= segLen) {
            continue;
        }
        dx = buoys[buoys[idx].nextCourseIdx].position.x - buoys[idx].position.x;
        dz = buoys[buoys[idx].nextCourseIdx].position.z - buoys[idx].position.z;
        if ((segLen = sqrtf(dx * dx + dz * dz)) > 0.0f) {
            dx /= segLen;
            dz /= segLen;
        }
        proj = d1 * dx + d2 * dz;
        break;
    }
    ctx->lapProgress = idx;
    frac = 0.0f;
    if (segLen > frac) {
        frac = proj / segLen;
    }
    frac = frac >= 1.0f ? 1.0f : frac;
    if (ctx->raceFinished == 0 && ctx->retireStatus == 0) {
        ctx->rankScoreMaybe = frac + (ctx->currentLapForBuoys * 3000 + idx * 10);
    }
}

// The time bonus of a checkpoint, in tenths of a second left, rounded at the crossing.
// fabricated: a `return expr;` inline leaves an IR lowering temp under the inline sqrtf slot, where the original
// has a word (see docs/matching/stack-frame-inlines.md, "Return values").
static inline s32 TimeBonusTenths(RaceContext* ctx, s32 fracMs) {
    return (ctx->stuntModeRemainingTimeMs + fracMs / 2) / 100;
}

// fabricated: the original extends the flag with `extsh` before the call, as an `s16` parameter does.
static inline void AddTimeBonusNotification(s16 player, s32 bonus, s16 finish) {
    AddStuntScoreNotification(player, 1, bonus, finish);
}

// The DEBUG_PRINT of the speed before RetirePlayer is what swaps the registers of the buoy pointer and buoyIdx
// (CSE temps) to the original's: without it they were the only difference (28 masked wrong lines), and no
// declaration order or spelling of the buoy lookup fixed them.
// PAD_STACK(8) is the 8 bytes over the sqrtf slot; the two helpers are what put the slot at the original's 0x10
// and give the `extsh` (an `s16` local or cast for the flag gave the same code, read as fakematches; an `s16`
// IsFinishBuoy predicate also gives the `extsh`, but used in the other finish tests too it is far worse).
// Written in place, the offsets in dx/dz give the original's operand order, and the two distances must be later
// webs of floats used earlier (dot, cross or side for the first, dist for the second) for the `fmr`; new locals
// copy both abs values. `bonus *= StuntTimeBonusPerTenthSec` as its own statement gives the original's operand
// order of the mullw, and `dot /= dot + dist;` the original's registers for the 33.0f constant and the quotient
// (here and in UpdatePlayerRaceProgress).
// `tmp` is one s16 scratch for the previous trick state, the held points and the lap count: the lap count clamp
// merges its NumLaps copy and the held points are tested with `extsh.` only as later webs of a variable used
// earlier (113 masked to 77), and the record loop's `j` shares the 0 of NewStuntRecordPlace only when `j` also
// counted the lap sum.
void UpdatePlayerStuntModeProgress(s16 player) {
    s16* notifDelay = &StuntModeFinishTrickNotifDelay[player];
    s32 fracMs;
    JetSki* jetSki = &JetSkis[player];
    Buoy* buoy;
    s16* airTrick;
    s16* since;
    s8* sinceB;
    s32 points;
    int state;
    RaceContext* ctx = &RaceContexts[player];
    s16 tmp;
    s16 buoyIdx;
    s32 passed;
    s16 i;
    s32 within;
    s32 bonus;
    s32 total;
    s16 j;
    f32 dx;
    f32 dz;
    f32 dist;
    f32 dot;
    f32 cross;
    f32 side;
    PAD_STACK(8);

    if (*notifDelay > 0) {
        if (--*notifDelay <= 0) {
            AddStuntScoreNotification(player, 2, StuntModeFinishTrickPoints[player], 1);
            StuntModeFinishTrickPoints[player] = 0;
        }
    }

    if (ctx->raceFinished == 0 && ctx->retireStatus == 0 && RaceTimerHeld == 0 && RaceProgressHalted == 0) {
        if ((ctx->currentLapTimeMs += MS_PER_FRAME) >= MAX_STUNT_TIME_MS) {
            ctx->currentLapTimeMs = MAX_STUNT_TIME_MS;
        }
        if ((ctx->curTotalTimeMs += MS_PER_FRAME) >= MAX_STUNT_TIME_MS) {
            ctx->curTotalTimeMs = MAX_STUNT_TIME_MS;
        }
        ctx->raceNumFrames = (u16)GameStateNonPausedFrameCounter;
        if ((ctx->stuntModeRemainingTimeMs -= MS_PER_FRAME) <= 0) {
            ctx->stuntModeRemainingTimeMs = 0;
        } else if (ctx->stuntModeRemainingTimeMs <= 5 * 990 && ctx->stuntModeRemainingTimeMs % 990 == 0) {
            sndWriteFlag(5, ctx->stuntModeRemainingTimeMs / 990 - 1);
            PlaySfx(0xD0, 0x7F, 0x40);
        }
        if (ctx->stuntModeRemainingTimeMs <= 0) {
            ctx->int_0x324++;
            if (2.7f * JetSkis[player].curSpeed < 10.0f || ctx->int_0x324 > 300) {
                DEBUG_PRINT("retired, speed %f\n", JetSkis[player].curSpeed);
                RetirePlayer(ctx);
                return;
            }
        } else {
            ctx->int_0x324 = 0;
        }
    }

    // Tricks
    if (ctx->raceFinished == 0 && ctx->retireStatus == 0) {
        state = JetSkis[player].trickState;
        points = 0;
        if (state == 3) {
            StuntModeAirTrickKind[player] = 1;
        } else if (state == 4) {
            StuntModeAirTrickKind[player] = 2;
        } else if (state == 5) {
            StuntModeAirTrickKind[player] = 3;
        } else if (state == 6) {
            points = 14.3f * JetSkis[player].airSpinAmountMaybe;
            if ((s32)(14.3f * JetSkis[player].airSpinAmountMaybe) > 0) {
                switch (StuntModeAirTrickKind[player]) {
                case 1:
                    StuntModeDidLeftBarrelRoll[player] = 1;
                    break;
                case 2:
                    StuntModeDidRightBarrelRoll[player] = 1;
                    break;
                case 3:
                    StuntModeDidBackFlip[player] = 1;
                    break;
                }
            }
            StuntModeAirTrickKind[player] = 0;
        } else if (state == 7) {
            points = 7.15f * JetSkis[player].airSpinAmountMaybe;
            StuntModeAirTrickKind[player] = 0;
        } else if (state == 8) {
            StuntModeAirTrickKind[player] = 0;
        } else {
            // A ground trick ends: it is worth less when it was already done since the last checkpoint
            airTrick = &StuntModeAirTrickKind[player];
            if (*airTrick == 0 && (tmp = StuntModePrevTrickState[player]) != 0 && state == 0) {
                switch (tmp) {
                case 22:
                    sinceB = &StuntModeDidCowboySinceCheckpoint[player];
                    points = *sinceB != 0 ? 10 : StuntModePendingTrickPoints[player];
                    *sinceB = 1;
                    *airTrick = 0;
                    break;
                case 24:
                    sinceB = &StuntModeDidBulletSinceCheckpoint[player];
                    points = *sinceB != 0 ? 10 : StuntModePendingTrickPoints[player];
                    *sinceB = 1;
                    *airTrick = 0;
                    break;
                case 25:
                    sinceB = &StuntModeDidFlipSubSinceCheckpoint[player];
                    points = *sinceB != 0 ? 10 : StuntModePendingTrickPoints[player];
                    *sinceB = 1;
                    *airTrick = 0;
                    break;
                case 1:
                    since = &StuntModeDidHandstandSinceCheckpoint[player];
                    points = *since != 0 ? 10 : StuntModePendingTrickPoints[player];
                    *since = 1;
                    *airTrick = 0;
                    StuntModeDidHandstand[player] = 1;
                    break;
                case 2:
                    since = &StuntModeDidBackwardsSinceCheckpoint[player];
                    points = *since != 0 ? 10 : StuntModePendingTrickPoints[player];
                    *since = 1;
                    *airTrick = 0;
                    StuntModeDidBackwards[player] = 1;
                    break;
                case 9:
                    since = &StuntModeDidStandingSinceCheckpoint[player];
                    points = *since != 0 ? 10 : StuntModePendingTrickPoints[player];
                    *since = 1;
                    *airTrick = 0;
                    StuntModeDidStanding[player] = 1;
                    break;
                case 11:
                    since = &StuntModeDidLongDiveSinceCheckpoint[player];
                    points = *since != 0 ? 10 : StuntModePendingTrickPoints[player];
                    *since = 1;
                    *airTrick = 0;
                    StuntModeDidLongDive[player] = 1;
                    break;
                case 26:
                    sinceB = &StuntModeDidShortDiveSinceCheckpoint[player];
                    points = *sinceB != 0 ? 10 : StuntModePendingTrickPoints[player];
                    *sinceB = 1;
                    *airTrick = 0;
                    break;
                }
            } else {
                tmp = StuntModePrevTrickState[player];
                if (tmp == 9 && state == 10) {
                    since = &StuntModeDidStandingSinceCheckpoint[player];
                    points = *since != 0 ? 10 : StuntPoints.standingComplete + StuntModePendingTrickPoints[player];
                    *since = 1;
                    *airTrick = 0;
                    StuntModeDidStanding[player] = 1;
                    StuntModeDidStandingCompleted[player] = 1;
                } else if (tmp == 12 && state == 13) {
                    sinceB = &StuntModeDidHeelClickerSinceCheckpoint[player];
                    points = *sinceB != 0 ? 10 : StuntModePendingTrickPoints[player];
                    *sinceB = 1;
                    *airTrick = 0;
                } else if (tmp == 14 && state == 15) {
                    sinceB = &StuntModeDidLeftCancanSinceCheckpoint[player];
                    points = *sinceB != 0 ? 10 : StuntModePendingTrickPoints[player];
                    *sinceB = 1;
                    *airTrick = 0;
                } else if (tmp == 16 && state == 17) {
                    sinceB = &StuntModeDidRightCancanSinceCheckpoint[player];
                    points = *sinceB != 0 ? 10 : StuntModePendingTrickPoints[player];
                    *sinceB = 1;
                    *airTrick = 0;
                } else if (tmp == 18 && state == 19) {
                    sinceB = &StuntModeDidNacnacSinceCheckpoint[player];
                    points = *sinceB != 0 ? 10 : StuntModePendingTrickPoints[player];
                    *sinceB = 1;
                    *airTrick = 0;
                } else if (tmp == 20 && state == 21) {
                    sinceB = &StuntModeDidSupermanSinceCheckpoint[player];
                    points = *sinceB != 0 ? 10 : StuntModePendingTrickPoints[player];
                    *sinceB = 1;
                    *airTrick = 0;
                }
            }
        }
        if (points > 0) {
            if (PitCrewVoiceEnabledMaybe != 0) {
                QueueVoiceSfx(0x12, 0, 7, 0, 0, 0);
            }
            if (points < 2000) {
                PlaySfx(0x7B, 0x7F, 0x40);
            } else {
                PlaySfx(0x7C, 0x7F, 0x40);
            }
            AddStuntScoreNotification(player, 2, points, 0);
            StuntModePendingTrickPoints[player] = 0;
        }

        // Points while a ground trick is held
        if (StuntModeAirTrickKind[player] == 0) {
            switch (state) {
            case 12:
                // The heel clicker scores with the superman points: heelClickerStart and heelClickerHold are not used
                if (StuntModePrevTrickState[player] == 0) {
                    PlaySfx(0x90, 0x7F, 0x40);
                    StuntModePendingTrickPoints[player] += StuntPoints.supermanStart;
                } else {
                    StuntModePendingTrickPoints[player] += StuntPoints.supermanHold;
                }
                break;
            case 14:
            case 16:
                if (StuntModePrevTrickState[player] == 0) {
                    PlaySfx(0x90, 0x7F, 0x40);
                    StuntModePendingTrickPoints[player] += StuntPoints.cancanStart;
                } else {
                    StuntModePendingTrickPoints[player] += StuntPoints.cancanHold;
                }
                break;
            case 18:
                if (StuntModePrevTrickState[player] == 0) {
                    PlaySfx(0x90, 0x7F, 0x40);
                    StuntModePendingTrickPoints[player] += StuntPoints.nacnacStart;
                } else {
                    StuntModePendingTrickPoints[player] += StuntPoints.nacnacHold;
                }
                break;
            case 20:
                if (StuntModePrevTrickState[player] == 0) {
                    PlaySfx(0x90, 0x7F, 0x40);
                    StuntModePendingTrickPoints[player] += StuntPoints.supermanStart;
                } else {
                    StuntModePendingTrickPoints[player] += StuntPoints.supermanHold;
                }
                break;
            case 22:
                if (StuntModePrevTrickState[player] == 0) {
                    PlaySfx(0x90, 0x7F, 0x40);
                    StuntModePendingTrickPoints[player] += StuntPoints.cowboyStart;
                } else {
                    StuntModePendingTrickPoints[player] += StuntPoints.cowboyHold;
                }
                break;
            case 24:
                if (StuntModePrevTrickState[player] == 0) {
                    PlaySfx(0x90, 0x7F, 0x40);
                    StuntModePendingTrickPoints[player] += StuntPoints.bulletStart;
                } else {
                    StuntModePendingTrickPoints[player] += StuntPoints.bulletHold;
                }
                break;
            case 25:
                if (StuntModePrevTrickState[player] == 0) {
                    PlaySfx(0x90, 0x7F, 0x40);
                    StuntModePendingTrickPoints[player] += StuntPoints.flipSubStart;
                } else {
                    StuntModePendingTrickPoints[player] += StuntPoints.flipSubHold;
                }
                break;
            case 1:
                if (StuntModePrevTrickState[player] == 0) {
                    PlaySfx(0x90, 0x7F, 0x40);
                    StuntModePendingTrickPoints[player] += StuntPoints.handstandStart;
                } else {
                    if (jetSki->animFrame == RiderAnimEventFrames[jetSki->character][2]) {
                        PlaySfx(0x8F, 0x7F, 0x40);
                    }
                    StuntModePendingTrickPoints[player] += StuntPoints.handstandHold;
                }
                break;
            case 2:
                if (StuntModePrevTrickState[player] == 0) {
                    PlaySfx(0x90, 0x7F, 0x40);
                    StuntModePendingTrickPoints[player] += StuntPoints.backwardsStart;
                } else {
                    if (jetSki->animFrame == RiderAnimEventFrames[jetSki->character][5]) {
                        PlaySfx(0x8F, 0x7F, 0x40);
                    }
                    StuntModePendingTrickPoints[player] += StuntPoints.backwardsHold;
                }
                break;
            case 9:
                if (StuntModePrevTrickState[player] == 0) {
                    PlaySfx(0x90, 0x7F, 0x40);
                    StuntModePendingTrickPoints[player] += StuntPoints.standingStart;
                } else {
                    if (jetSki->animFrame == RiderAnimEventFrames[jetSki->character][12] ||
                        jetSki->animFrame == RiderAnimEventFrames[jetSki->character][16] - 10) {
                        PlaySfx(0x8F, 0x7F, 0x40);
                    }
                    StuntModePendingTrickPoints[player] += StuntPoints.standingHold;
                }
                break;
            case 11:
                if (StuntModePrevTrickState[player] == 0) {
                    PlaySfx(0x90, 0x7F, 0x40);
                    StuntModePendingTrickPoints[player] += StuntPoints.longDiveStart;
                } else {
                    StuntModePendingTrickPoints[player] += StuntPoints.longDiveHold;
                }
                break;
            case 26:
                if (StuntModePrevTrickState[player] == 0) {
                    PlaySfx(0x90, 0x7F, 0x40);
                    StuntModePendingTrickPoints[player] += StuntPoints.shortDiveStart;
                } else {
                    StuntModePendingTrickPoints[player] += StuntPoints.shortDiveHold;
                }
                break;
            default:
                StuntModePendingTrickPoints[player] = 0;
                break;
            }
        }
        StuntModePrevTrickState[player] = state;
    }

    // Checkpoints
    buoyIdx = ctx->nextLapProgress;
    buoy = &RacingLineLap1BuoyArray[buoyIdx];
    if (buoy->isLine == 1) {
        dx = PlayerX - buoy->linePoint2.x;
        dz = PlayerZ - buoy->linePoint2.z;
        side = dx * buoy->sideDirXZ.x + dz * buoy->sideDirXZ.y;
        within = side >= 0.0f && side <= 2.0f * buoy->halfWidth;
    }
    dx = PlayerX - buoy->position.x;
    dz = PlayerZ - buoy->position.z;
    dist = sqrtf(dx * dx + dz * dz);
    if (dist > 0.0f) {
        dx /= dist;
        dz /= dist;
    }
    dot = buoy->forwardDirXZ.x * dx + buoy->forwardDirXZ.y * dz;
    cross = buoy->forwardDirXZ.y * dx - buoy->forwardDirXZ.x * dz;
    if (ctx->buoyCrossSide == -1 && dot > 0.0f) {
        ctx->buoyCrossSide = cross >= 0.0f ? 1 : 0;
    } else if (dot <= 0.0f) {
        ctx->buoyCrossSide = -1;
    }
    if (ctx->buoyCrossArmed == 0 && ctx->buoyCrossSide == -1) {
        ctx->buoyCrossArmed = 1;
    }
    ctx->buoyPassResult = 0;
    passed = 0;
    if (ctx->buoyCrossArmed != 0 && ctx->buoyCrossSide >= 0) {
        if (buoy->isLine == 1 && !within) {
            ctx->buoyCrossArmed = 0;
            ctx->unk2FE = 1;
        } else {
            ctx->unk2FE = 0;
            passed = 1;
        }
    }
    if (passed) {
        ctx->nextLapProgress = buoy->nextCourseIdx;
        ctx->buoyCrossSide = -1;
        ctx->buoyCrossArmed = 1;
    }
    if (passed && ctx->raceFinished == 0 && ctx->retireStatus == 0) {
        if (buoy->isLine == 1 && ctx->currentLap > 0) {
            if (buoyIdx != StartFinishBuoyIndex) {
                StuntModeDidLongDiveSinceCheckpoint[player] = 0;
                StuntModeDidStandingSinceCheckpoint[player] = 0;
                StuntModeDidBackwardsSinceCheckpoint[player] = 0;
                StuntModeDidHandstandSinceCheckpoint[player] = 0;
                StuntModeDidShortDiveSinceCheckpoint[player] = 0;
                StuntModeDidFlipSubSinceCheckpoint[player] = 0;
                StuntModeDidBulletSinceCheckpoint[player] = 0;
                StuntModeDidCowboySinceCheckpoint[player] = 0;
                StuntModeDidSupermanSinceCheckpoint[player] = 0;
                StuntModeDidNacnacSinceCheckpoint[player] = 0;
                StuntModeDidRightCancanSinceCheckpoint[player] = 0;
                StuntModeDidLeftCancanSinceCheckpoint[player] = 0;
                StuntModeDidHeelClickerSinceCheckpoint[player] = 0;
            }
            dx = PlayerX - buoy->position.x;
            dz = PlayerZ - buoy->position.z;
            dot = dx * buoy->forwardDirXZ.x + dz * buoy->forwardDirXZ.y;
            dot = ABS(dot);
            dx = JetSkis[player].prevFramePosition.x - buoy->position.x;
            dz = JetSkis[player].prevFramePosition.z - buoy->position.z;
            dist = dx * buoy->forwardDirXZ.x + dz * buoy->forwardDirXZ.y;
            dist = ABS(dist);
            dot /= dot + dist;
            fracMs = 33.0f * dot;
            ctx->lapCheckpointTimes[ctx->currentLap - 1].timesMs[ctx->nextStuntModeCheckpoint] = ctx->curTotalTimeMs - fracMs;
            bonus = TimeBonusTenths(ctx, fracMs);
            bonus *= StuntTimeBonusPerTenthSec;
            ctx->int_0x324 = 0;
            if (bonus > 0) {
                AddTimeBonusNotification(player, bonus, buoyIdx == StartFinishBuoyIndex ? 1 : 0);
            }
            if (buoyIdx == StartFinishBuoyIndex) {
                StuntModeFinishTimeBonus[player] = bonus;
            }
            if (buoyIdx != StartFinishBuoyIndex) {
                ctx->stuntModeRemainingTimeMs = buoy->field40_0xf8 * 990;
                TimeExtendBannerFrames = 20;
                PlaySfx(0x7A, 0x7F, 0x40);
                if (PitCrewVoiceEnabledMaybe != 0) {
                    QueueVoiceSfx(0x10, 0, 5, 0, 0, 0);
                }
            }
            ctx->nextStuntModeCheckpoint++;
            if (buoy->type == 3) {
                ctx->nextStuntModeCheckpoint = 0;
            }
        }
        if (buoyIdx == StartFinishBuoyIndex) {
            if (ctx->currentLap > 0) {
                ctx->currentLapTimeMs -= fracMs;
                ctx->currentLapTimeMs = fracMs;
                if (ctx->currentLap >= NumLaps) {
                    ctx->raceFinished = 1;
                    tmp = StuntModePendingTrickPoints[player];
                    if (tmp > 0) {
                        // A trick that is still held at the finish counts
                        switch (state) {
                        case 1:
                            StuntModeDidHandstand[player] = 1;
                            break;
                        case 2:
                            StuntModeDidBackwards[player] = 1;
                            break;
                        case 9:
                            StuntModeDidStanding[player] = 1;
                            break;
                        case 10:
                            StuntModeDidStanding[player] = 1;
                            StuntModeDidStandingCompleted[player] = 1;
                            break;
                        case 11:
                            StuntModeDidLongDive[player] = 1;
                            StuntModeDidLongDiveSinceCheckpoint[player] = 1;
                            break;
                        case 26:
                            StuntModeDidShortDiveSinceCheckpoint[player] = 1;
                            break;
                        }
                        if ((state == 1 && StuntModeDidHandstandSinceCheckpoint[player] != 0) ||
                            (state == 2 && StuntModeDidBackwardsSinceCheckpoint[player] != 0) ||
                            (state == 9 && StuntModeDidStandingSinceCheckpoint[player] != 0) ||
                            (state == 10 && StuntModeDidStandingSinceCheckpoint[player] != 0) ||
                            (state == 26 && StuntModeDidShortDiveSinceCheckpoint[player] != 0) ||
                            (state == 11 && StuntModeDidLongDiveSinceCheckpoint[player] != 0)) {
                            StuntModeFinishTrickPoints[player] = 10;
                        } else {
                            StuntModeFinishTrickPoints[player] = tmp;
                        }
                        *notifDelay = 20;
                        StuntModePendingTrickPoints[player] = 0;
                    } else {
                        StuntModeFinishTrickPoints[player] = 0;
                    }
                    tmp = NumLaps;
                    if (tmp > 9) {
                        tmp = 9;
                    }
                    ctx->curTotalTimeMs = 0;
                    for (j = 0; j < tmp; j++) {
                        ctx->curTotalTimeMs += ctx->lapTimes[j];
                    }
                    NewStuntRecordPlace[player] = 0;
                    total = StuntModeScorePlayer1[player] + StuntModeFinishTrickPoints[player] + StuntModeFinishTimeBonus[player];
                    if (RecordsEnabled != 0) {
                        for (j = 0; j < 3; j++) {
                            switch (GameKind.difficulty) {
                            case 0:
                                if (total > StuntRecordsNormal[CourseId][j].timeMs) {
                                    NewStuntRecordPlace[player] = j + 1;
                                }
                                break;
                            case 1:
                                if (total > StuntRecordsHard[CourseId][j].timeMs) {
                                    NewStuntRecordPlace[player] = j + 1;
                                }
                                break;
                            case 2:
                                if (total > StuntRecordsExpert[CourseId][j].timeMs) {
                                    NewStuntRecordPlace[player] = j + 1;
                                }
                                break;
                            }
                        }
                    }
                }
            }
            if (ctx->currentLap < NumLaps) {
                ctx->currentLap++;
            }
            ctx->currentLapForBuoys = ctx->currentLap;
            for (i = 1; i < ctx->lapProgressBoolsLength; i++) {
                ctx->lapProgressBools[i] = 0;
            }
        }
        ctx->lapProgressBools[buoyIdx] = 1;
    }
}

// Returns 1 when the two points are in a common collision area.
s16 PointsShareAABB(f32 x1, f32 z1, f32 x2, f32 z2) {
    s16 a1;
    s16 b1;
    s16 a2;
    s16 b2;

    FindAABBsContainingXZ(&a1, &b1, x1, z1);
    FindAABBsContainingXZ(&a2, &b2, x2, z2);
    if (a1 != -1 && (a1 == a2 || a1 == b2)) {
        return 1;
    }
    if (b1 != -1 && (b1 == a2 || b1 == b2)) {
        return 1;
    }
    return 0;
}

void RetirePlayer(RaceContext* ctx) {
    PlayRetireMusic();
    if (GameKind_80690fe6 == 2 && ctx->stuntModeRemainingTimeMs <= 0) {
        ctx->retireStatus = 3;
    } else if (ctx->isOutOfCourse == 1 && ctx->courseOutCountdownFrames == 0) {
        ctx->retireStatus = 2;
    } else if (ctx->curTotalTimeMs >= MAX_RACE_TIME_MS) {
        ctx->retireStatus = 3;
    } else {
        ctx->retireStatus = 1;
    }
    if (GameKind_80690fe6 != 3 || ctx->retireStatus != 2) {
        ctx->rankScoreMaybe = NextRetireeScoreMaybe;
        NextRetireeScoreMaybe += 10000.0f;
    }
}

// The turbo for one stunt animation: for holding a stunt, and for finishing one.
// fabricated: a helper whose `anim` parameter takes jetSki->anim. The original reloads jetSki->anim instead of
// reading its anim argument, and in the cancan test it writes the ternary into anim's register, which needs anim
// to be a temp (an inline's parameter or a later web of a variable), not a named local or parameter.
static inline void AwardStuntTurboForAnim(JetSki* jetSki, s32 racer, s32 skeleton, s32 anim, s32 frame) {
    if (anim == ANIM_HANDSTAND) {
        if (jetSki->animFrame == RiderAnimEventFrames[jetSki->character][1]) {
            if (jetSki->lastStuntAnim != ANIM_HANDSTAND) {
                jetSki->lastStuntAnim = ANIM_HANDSTAND;
                jetSki->stuntRepeatCount = 1;
                AddTurboMeter(racer, 15);
            } else if (jetSki->animFrame != jetSki->lastStuntAnimFrame) {
                jetSki->stuntRepeatCount++;
                AddTurboMeter(racer, 15);
            }
            if (jetSki->stuntHoldBonusCount < 12) {
                jetSki->stuntHoldBonusTimer += 1.0f / 30;
                if (jetSki->stuntHoldBonusTimer >= 0.25f) {
                    jetSki->stuntHoldBonusTimer = 0.0f;
                    jetSki->stuntHoldBonusCount++;
                    AddTurboMeter(racer, 3);
                }
            }
        }
        jetSki->lastStuntAnimFrame = jetSki->animFrame;
    } else if (anim == ANIM_STANDING) {
        if (jetSki->animFrame == RiderAnimEventFrames[jetSki->character][10]) {
            if (jetSki->lastStuntAnim != ANIM_STANDING) {
                jetSki->lastStuntAnim = ANIM_STANDING;
                jetSki->stuntRepeatCount = 1;
                AddTurboMeter(racer, 15);
            } else if (jetSki->animFrame != jetSki->lastStuntAnimFrame) {
                jetSki->stuntRepeatCount++;
                AddTurboMeter(racer, 15);
            }
            if (jetSki->stuntHoldBonusCount < 12) {
                jetSki->stuntHoldBonusTimer += 1.0f / 30;
                if (jetSki->stuntHoldBonusTimer >= 0.25f) {
                    jetSki->stuntHoldBonusTimer = 0.0f;
                    jetSki->stuntHoldBonusCount++;
                    AddTurboMeter(racer, 3);
                }
            }
        }
        jetSki->lastStuntAnimFrame = jetSki->animFrame;
    } else if (anim == ANIM_BACKWARDS) {
        if (frame == RiderAnimEventFrames[jetSki->character][3]) {
            if (jetSki->lastStuntAnim != ANIM_BACKWARDS) {
                jetSki->lastStuntAnim = ANIM_BACKWARDS;
                jetSki->stuntRepeatCount = 1;
                AddTurboMeter(racer, 15);
            } else if (jetSki->animFrame != jetSki->lastStuntAnimFrame) {
                jetSki->stuntRepeatCount++;
                AddTurboMeter(racer, 15);
            }
        } else if (frame == RiderAnimEventFrames[jetSki->character][4] + 1 && jetSki->stuntHoldBonusCount < 12) {
            jetSki->stuntHoldBonusTimer += 1.0f / 30;
            if (jetSki->stuntHoldBonusTimer >= 0.25f) {
                jetSki->stuntHoldBonusTimer = 0.0f;
                jetSki->stuntHoldBonusCount++;
                AddTurboMeter(racer, 3);
            }
        }
        jetSki->lastStuntAnimFrame = jetSki->animFrame;
    } else if (anim == ANIM_COWBOY) {
        if (jetSki->animFrame == RiderAnimEventFrames[jetSki->character][14]) {
            if (jetSki->lastStuntAnim != ANIM_COWBOY) {
                jetSki->lastStuntAnim = ANIM_COWBOY;
                jetSki->stuntRepeatCount = 1;
                AddTurboMeter(racer, 15);
            } else if (jetSki->animFrame != jetSki->lastStuntAnimFrame) {
                jetSki->stuntRepeatCount++;
                AddTurboMeter(racer, 15);
            }
            if (jetSki->input.stickY >= 70 && jetSki->stuntHoldBonusCount < 12) {
                jetSki->stuntHoldBonusTimer += 1.0f / 30;
                if (jetSki->stuntHoldBonusTimer >= 0.25f) {
                    jetSki->stuntHoldBonusTimer = 0.0f;
                    jetSki->stuntHoldBonusCount++;
                    AddTurboMeter(racer, 3);
                }
            }
        }
        jetSki->lastStuntAnimFrame = jetSki->animFrame;
    } else if (anim == ANIM_FLIP_SUB) {
        if (jetSki->animFrame == RiderAnimEventFrames[jetSki->character][16]) {
            if (jetSki->lastStuntAnim != ANIM_FLIP_SUB) {
                jetSki->lastStuntAnim = ANIM_FLIP_SUB;
                jetSki->stuntRepeatCount = 1;
                AddTurboMeter(racer, 15);
            } else if (jetSki->animFrame != jetSki->lastStuntAnimFrame) {
                jetSki->stuntRepeatCount++;
                AddTurboMeter(racer, 15);
            }
            if (jetSki->input.stickY <= -70 && jetSki->stuntHoldBonusCount < 12) {
                jetSki->stuntHoldBonusTimer += 1.0f / 30;
                if (jetSki->stuntHoldBonusTimer >= 0.25f) {
                    jetSki->stuntHoldBonusTimer = 0.0f;
                    jetSki->stuntHoldBonusCount++;
                    AddTurboMeter(racer, 3);
                }
            }
        }
        jetSki->lastStuntAnimFrame = jetSki->animFrame;
    } else if (anim == ANIM_BULLET) {
        if (frame == RiderAnimEventFrames[jetSki->character][15] + 1) {
            if (jetSki->lastStuntAnim != ANIM_BULLET) {
                jetSki->lastStuntAnim = ANIM_BULLET;
                jetSki->stuntRepeatCount = 1;
                AddTurboMeter(racer, 15);
            } else if (jetSki->animFrame != jetSki->lastStuntAnimFrame) {
                jetSki->stuntRepeatCount++;
                AddTurboMeter(racer, 15);
            }
            if (jetSki->input.stickY >= 70 && jetSki->stuntHoldBonusCount < 12) {
                jetSki->stuntHoldBonusTimer += 1.0f / 30;
                if (jetSki->stuntHoldBonusTimer >= 0.25f) {
                    jetSki->stuntHoldBonusTimer = 0.0f;
                    jetSki->stuntHoldBonusCount++;
                    AddTurboMeter(racer, 3);
                }
            }
        }
        jetSki->lastStuntAnimFrame = jetSki->animFrame;
    } else if (anim == ANIM_HEEL_CLICKER && frame == RIDER_ANIM_LAST_FRAME(skeleton, anim)) {
        if (jetSki->dolphinMode == 0 && RaceControlModeMaybe == 3) {
            AddTurboMeter(racer, 30);
        }
    } else if (anim == ANIM_SUPERMAN && frame == RIDER_ANIM_LAST_FRAME(skeleton, anim)) {
        if (jetSki->dolphinMode == 0 && RaceControlModeMaybe == 3) {
            AddTurboMeter(racer, 30);
        }
    } else if (anim == ANIM_NACNAC && frame == RIDER_ANIM_LAST_FRAME(skeleton, anim)) {
        if (jetSki->dolphinMode == 0 && RaceControlModeMaybe == 3) {
            AddTurboMeter(racer, 30);
        }
    } else if ((anim == ANIM_LEFT_CANCAN || anim == ANIM_RIGHT_CANCAN) &&
               frame == RIDER_ANIM_LAST_FRAME(skeleton, anim)) {
        if (jetSki->dolphinMode == 0 && RaceControlModeMaybe == 3) {
            AddTurboMeter(racer, 30);
        }
    }
}

// Turbo for stunts, unless a turbo is already running. The `anim` argument is not read.
void AwardStuntTurboMaybe(JetSki* jetSki, s32 racer, s32 anim, s32 frame) {
    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;

    if (jetSki->turboFramesLeft > 0) {
        return;
    }
    AwardStuntTurboForAnim(jetSki, racer, skeleton, jetSki->anim, frame);
}
