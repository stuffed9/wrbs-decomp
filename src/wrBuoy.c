#include <dolphin.h>
#include <charPipeline/texPalette.h>
#include <libc/math.h>
#include <musyx.h>
#include <string.h>
#include <placeholder.h>
#include <wr/breakable.h>
#include <wr/buoy.h>
#include <wr/camera.h>
#include <wr/course.h>
#include <wr/coursecollision.h>
#include <wr/jetski.h>
#include <wr/mathUnk_80099F88.h>
#include <wr/quickview.h>
#include <wr/racecontext.h>
#include <wr/scene.h>
#include <wr/wavepatch.h>
#include <wr/wavezone.h>
#include <wr/weatherparams.h>
#include <wr/waveDraw.h>
#include <wr/wrBreakable.h>
#include <wr/wrBuoy.h>
#include <wr/wrCollision.h>
#include <wr/wrCourseCull.h>
#include <wr/wrRumble.h>
#include <wr/wrSetCourse.h>
#include <wr/wrSound.h>
#include <wr/wrSoundQueue.h>
#include <wr/wrStatus.h>

// The objects of a course: buoys, breakables (jumps, rings, floating objects), the buoys that delimit
// the course, deformable objects that follow the waves, and the arrows and rank indicators drawn over
// the buoys and the racers.

#define MAX_TRACK_BUOYS 64
#define MAX_RACING_LINE_BUOYS 256
#define MAX_BREAKABLES 64
#define MAX_COURSE_OUT_BUOYS 256
#define MAX_WORLD_OBBS 128
#define MAX_BUOY_OBBS 64
#define MAX_VISIBLE_BUOYS 24
#define MAX_VISIBLE_COURSE_OUT_BUOYS 75
#define MAX_RACERS 8

// A line across the course that a racer has to cross: one per track buoy, plus extra ones per course
// and weather.
typedef struct ProgressGate {
    f32 x;
    f32 z;
    f32 dirX;
    f32 dirZ;
} ProgressGate;

// An extra progress gate after buoy `buoyIdx`, at (x, z). -1 ends the list.
typedef struct ExtraProgressGate {
    s16 buoyIdx;
    s16 x;
    s16 z;
} ExtraProgressGate;

// A buoy of the racing line in the built-in tables.
typedef struct BuiltinRaceBuoy {
    f32 x;
    f32 z;
    f32 yawDeg;
    f32 halfWidth;
    f32 angle;
    s16 subtype; // < 0 ends the list
} BuiltinRaceBuoy;

extern s16 CourseId;
extern s16 WeatherIndex;
extern s16 GameKind_80690fe6;
extern s32 NextGameState;
extern s16 KeepCourseDataLoadedMaybe;
extern s16 NumHumanPlayers;
extern s32 NumCharactersInRace;
extern s16 NumLaps;
extern s16 PlayerWindowToRender;
extern s16 RaceControlModeMaybe;
extern s16 TransitionStateMaybe;
extern s32 GameStateNonPausedFrameCounter;
extern s16 NumActiveBreakableFragments;
extern s16 CurrentWaterLevel;
extern s32 (*GetWaveHeightAt)(s32 x, s32 z);
extern s32 NumWaveZones;
extern WaveZone WaveZones[];
extern WavePatch WavePatchArray[];
extern Camera Cameras[];
extern RaceContext RaceContexts[];
extern JetSki JetSkis[];
extern f32 SinTable[];
extern Mtx CurViewMtx;
extern Mtx lbl_8039E134; // the view matrix of the reflection
extern GXColor WhiteColor;
extern GXColor lbl_80690BA0;
extern s8 lbl_80691619;
extern f32 lbl_80691BC8;
extern f32 lbl_80691BCC;
extern WeatherParams* CurWeatherParams;
extern QvStruct BuoyGeometryQvStruct;
extern QvStruct StuntGeometryQvStruct;
extern QvStruct BreakableGeometryQvStruct;
extern QvStruct JumpGeometryQvStruct;
extern StartLineCollisionInfo StartLineCollisionInfoPerCourse[][2];

// .data
f32 BuoySmthSizePerCourse2[3][10] = {
    {160.0f, 160.0f, 135.0f, 125.0f, 125.0f, 150.0f, 160.0f, 160.0f, 130.0f, 150.0f},
    {50.0f, 50.0f, 50.0f, 50.0f, 50.0f, 50.0f, 40.0f, 50.0f, 50.0f, 50.0f},
    {18.0f, 18.0f, 25.0f, 25.0f, 25.0f, 25.0f, 25.0f, 18.0f, 25.0f, 25.0f},
};

f32 StuntRingRadiusPerType[10] = {84.0f, 168.0f, 210.0f, 252.0f};

// TPL file with the buoy arrow textures: yellow, yellow blinking, red, red blinking
u8 BuoyArrowTexPalette[0x80C0] ATTRIBUTE_ALIGN(32) = {
#include "assets/BuoyArrowTexPalette.inc"
};

// TPL file with the rank textures
u8 RankIndicatorTexPalette[0x2180] ATTRIBUTE_ALIGN(32) = {
#include "assets/RankIndicatorTexPalette.inc"
};

#include "wrBuoyData.h"

s8* DeformableObjVisibleForPlayer[4] = {NULL, NULL, NULL, NULL};

f32 BuoyArrowVerts[4][3] ATTRIBUTE_ALIGN(32) = {
    {-64.0f, 64.0f, 0.0f},
    {-64.0f, -64.0f, 0.0f},
    {64.0f, 64.0f, 0.0f},
    {64.0f, -64.0f, 0.0f},
};

f32 BuoyArrowTexCoords[4][2] ATTRIBUTE_ALIGN(32) = {
    {0.0f, 0.0f},
    {0.0f, 1.0f},
    {1.0f, 0.0f},
    {1.0f, 1.0f},
};

// The rank indicator fades from one color to the next
GXColor RankIndicatorColors[5] = {
    {0x00, 0x00, 0x00, 0xFF},
    {0xFF, 0x00, 0x00, 0xFF},
    {0xFF, 0xFF, 0x00, 0xFF},
    {0xFF, 0x00, 0x00, 0xFF},
    {0x00, 0x00, 0x00, 0xFF},
};

f32 RankIndicatorVerts[4][3] ATTRIBUTE_ALIGN(32) = {
    {0.0f, 6.0f, 0.0f},
    {0.0f, -6.0f, 0.0f},
    {16.0f, -6.0f, 0.0f},
    {16.0f, 6.0f, 0.0f},
};

f32 RankIndicatorTexCoords[4][2] ATTRIBUTE_ALIGN(32) = {
    {0.0f, 0.0f},
    {0.0f, 1.0f},
    {1.0f, 1.0f},
    {1.0f, 0.0f},
};

// .sdata
s16 StuntRingBasePoints1PMaybe[4] = {150, 100, 50, 25};
s16 StuntRingBasePointsMPMaybe[4] = {50, 100, 150, 25};
s16 StuntRingChainBonusPointsMaybe[4] = {50, 50, 50, 50};

// .bss
static s16 VisibleBuoyIndices[4][MAX_TRACK_BUOYS];
static s16 UnusedBuoyIndices[4][MAX_TRACK_BUOYS];
static s16 VisibleCourseOutBuoyIndices[4][MAX_COURSE_OUT_BUOYS];
static s16 VisibleBreakableIndices[4][MAX_BREAKABLES];
static s16 BuoyMtxSlot[4][MAX_TRACK_BUOYS];
static s16 CourseOutBuoyMtxSlot[4][MAX_COURSE_OUT_BUOYS];
static s16 BuoyArrowVisible[4][3];
static s16 BuoyArrowBuoyIdx[4][3];
static Mtx BuoyArrowMtx[4][3];
static Mtx RankIndicatorMtx[4][MAX_RACERS];
static u16 RacerAheadFrames[4][MAX_RACERS];
static u8 RankIndicatorVisible[4][MAX_RACERS];
WorldOBB WorldOBBs[MAX_WORLD_OBBS];
s8 BreakableToWaveZoneIdx[MAX_BREAKABLES];
Breakable BreakableArray[MAX_BREAKABLES];
Buoy RacingLineLap1BuoyArray[MAX_RACING_LINE_BUOYS];
Buoy RacingLineLap2BuoyArray[MAX_RACING_LINE_BUOYS];
Buoy RacingLineLap3BuoyArray[MAX_RACING_LINE_BUOYS];
Buoy TrackBuoyArray[MAX_TRACK_BUOYS];
WorldOBB BuoyOBBs[MAX_BUOY_OBBS];
ProgressGate ProgressGates[68];
QvStruct DeformableGeometryQvStruct;
s8 BuoyVisible[4][MAX_TRACK_BUOYS];
Mtx BuoyViewMtx[4][MAX_VISIBLE_BUOYS];
Mtx BuoyReflViewMtx[4][MAX_VISIBLE_BUOYS];
s8 BreakableVisible[4][MAX_BREAKABLES];
Mtx BreakableViewMtx[4][MAX_BREAKABLES];
Mtx BreakableReflViewMtx[4][MAX_BREAKABLES];
CourseOutBuoy CourseOutBuoys[MAX_COURSE_OUT_BUOYS];
s8 CourseOutBuoyVisible[4][MAX_COURSE_OUT_BUOYS];
Mtx CourseOutBuoyViewMtx[4][MAX_VISIBLE_COURSE_OUT_BUOYS];
Mtx CourseOutBuoyReflViewMtx[4][MAX_VISIBLE_COURSE_OUT_BUOYS];

// .sbss
s16 RacingLineLap1NumBuoys;
s16 RacingLineLap2NumBuoys;
s16 RacingLineLap3NumBuoys;
s16 NumBuoys;
s16 NumProgressGates;
s16 StartFinishBuoyIndex;
s16 Type5BuoyIndex;
s16 NumStuntRings;
s16 NumBreakables;
s16 NumCourseOutBuoys;
s16 NumWorldOBBs;
s16 NumBuoyOBBs;
f32 lbl_806914DC;
f32 lbl_806914D8;
f32 CourseOutBuoyRadius;
s8* DeformableObjHasVtxAlpha;
GXColor lbl_806914CC; // rank indicator color
GXTexObj* lbl_806914C8;
TEXPalettePtr lbl_806914C4;
s16 lbl_806914C2;
s16 lbl_806914C0;
f32 lbl_806914BC;
f32 BuoyArrowHeight;
s16 HideBuoyArrowsPerPlayer[4];
s16 lbl_806914AC; // blinks the buoy arrows
GXTexObj* lbl_806914A8;
TEXPalettePtr lbl_806914A4;
s16 lbl_806914A0; // course-out buoy LOD, from the camera direction
s16* StuntRingBasePointsMaybe;
s16 StuntRingChainLength[4];
s16 StuntRingNextChainIdx[4];
s16 VisibleBreakableCount[4];
s16 VisibleCourseOutBuoyCount[4];
s16 UnusedBuoyListCount[4];
s16 VisibleBuoyCount[4];
s16 lbl_8069146A; // deformable objects are allocated
s16 lbl_80691468; // visible breakables so far
s16 IsDrawingReflection;
s16 IsPractice;
s16 IsStuntMode;
s16 lbl_80691460;

void InitBuoysAndCourseObjects(void) {
    s16 i;

    memset(VisibleBuoyCount, 0, sizeof(VisibleBuoyCount));
    memset(VisibleBuoyIndices, 0, sizeof(VisibleBuoyIndices));
    memset(UnusedBuoyListCount, 0, sizeof(UnusedBuoyListCount));
    memset(UnusedBuoyIndices, 0, sizeof(UnusedBuoyIndices));
    memset(VisibleCourseOutBuoyCount, 0, sizeof(VisibleCourseOutBuoyCount));
    memset(VisibleCourseOutBuoyIndices, 0, sizeof(VisibleCourseOutBuoyIndices));
    memset(VisibleBreakableCount, 0, sizeof(VisibleBreakableCount));
    memset(VisibleBreakableIndices, 0, sizeof(VisibleBreakableIndices));
    IsPractice = (GameKind_80690fe6 == 4 || GameKind_80690fe6 == 5) ? 1 : 0;

    if (KeepCourseDataLoadedMaybe == 1) {
        if (IsStuntMode) {
            InitStuntLayoutFromEnvFile();
            for (i = 0; i < 4; i++) {
                StuntRingChainLength[i] = 0;
                StuntRingNextChainIdx[i] = 0;
            }
            if (GameKind_80690fe6 == 3) {
                StuntRingBasePointsMaybe = StuntRingBasePointsMPMaybe;
            } else {
                StuntRingBasePointsMaybe = StuntRingBasePoints1PMaybe;
            }
        } else {
            InitRaceLayoutFromEnvFile();
            InitCourseOutBuoyArray();
        }
        BuildTrackBuoyArray();
        InitBreakableFragments();
        return;
    }

    NumWorldOBBs = 0;
    memset(WorldOBBs, 0, sizeof(WorldOBBs));
    lbl_806914DC = BuoySmthSizePerCourse2[1][CourseId];
    lbl_806914D8 = BuoySmthSizePerCourse2[0][CourseId];
    CourseOutBuoyRadius = BuoySmthSizePerCourse2[2][CourseId];
    InitStaticCollisionFromEnvFile();
    InitJumpQv();
    if (IsStuntMode) {
        InitStuntLayoutFromEnvFile();
        for (i = 0; i < 4; i++) {
            StuntRingChainLength[i] = 0;
            StuntRingNextChainIdx[i] = 0;
        }
        if (GameKind_80690fe6 == 3) {
            StuntRingBasePointsMaybe = StuntRingBasePointsMPMaybe;
        } else {
            StuntRingBasePointsMaybe = StuntRingBasePoints1PMaybe;
        }
    } else {
        InitRaceLayoutFromEnvFile();
        InitCourseOutBuoyArray();
    }
    BuildTrackBuoyArray();
    InitBreakableFragments();
    InitCourseAABBListsAndStartGridSide();
    InitBuoyArrows();
    InitRacerAheadIndicator();
    InitCourseCulling();
    LinkBreakablesToWaveZones();
}

// Each wave zone that has flags 0x100, 0x200 and 0x400 gets the breakable (kind 12) nearest to its center.
void LinkBreakablesToWaveZones(void) {
    s32 i;
    WaveZone* zone;

    memset(BreakableToWaveZoneIdx, -1, sizeof(BreakableToWaveZoneIdx));
    for (i = 0; i < NumWaveZones; i++) {
        zone = &WaveZones[i];
        if ((zone->flags & 0x100) && (zone->flags & 0x200) && (zone->flags & 0x400)) {
            f32 centerX = 0.5f * (zone->minX + zone->maxX);
            f32 centerZ = 0.5f * (zone->minZ + zone->maxZ);
            f32 minDistSq = 1e10f;
            Breakable* breakable = BreakableArray;
            s32 j = 0;
            s32 nearest = -1;

            for (; j < NumBreakables; breakable++, j++) {
                if (breakable->kind == 12) {
                    f32 dx = breakable->position.x - centerX;
                    f32 dz = breakable->position.z - centerZ;
                    f32 distSq = dx * dx + dz * dz;
                    if (distSq < minDistSq) {
                        minDistSq = distSq;
                        nearest = j;
                    }
                }
            }
            if (nearest >= 0) {
                BreakableToWaveZoneIdx[nearest] = i;
            }
        }
    }
}

void LoadRaceBuoysFromBuiltinTables(void) {
    Buoy* buoy;
    Buoy* last;
    const BuiltinRaceBuoy* def;
    const BuiltinRaceBuoy* defs;
    s16 n;

    memset(RacingLineLap1BuoyArray, 0, sizeof(RacingLineLap1BuoyArray));
    memset(RacingLineLap2BuoyArray, 0, sizeof(RacingLineLap2BuoyArray));
    memset(RacingLineLap3BuoyArray, 0, sizeof(RacingLineLap3BuoyArray));

    defs = BuiltinRaceBuoysLap1[CourseId];
    buoy = RacingLineLap1BuoyArray;
    n = 0;
    def = defs;
    while (def->subtype >= 0) {
        last = buoy;
        buoy->initPosition.x = def->x;
        buoy->initPosition.y = def->z;
        buoy->yawDeg = def->yawDeg;
        buoy->subtypeMaybe = def->subtype;
        buoy->halfWidthMaybe = def->halfWidth;
        buoy->angle_0x110 = def->angle;
        buoy->gateDirX = SinTable[(s32)((4096 / 360.0f) * buoy->angle_0x110) & 0xFFF];
        buoy->gateDirZ = SinTable[((s32)((4096 / 360.0f) * buoy->angle_0x110) + 0x400) & 0xFFF];
        buoy->rawNextIdx = n + 1;
        buoy->field27_0xd2 = -1;
        buoy->forwardDirXZ.x = SinTable[(s32)((4096 / 360.0f) * buoy->yawDeg) & 0xFFF];
        buoy->forwardDirXZ.y = SinTable[((s32)((4096 / 360.0f) * buoy->yawDeg) + 0x400) & 0xFFF];
        buoy++;
        def = &defs[++n];
    }
    RacingLineLap1NumBuoys = n;
    last->rawNextIdx = 0;
    InitBuoys_800c0688(RacingLineLap1BuoyArray, RacingLineLap1NumBuoys);

    defs = BuiltinRaceBuoysLap2[CourseId];
    buoy = RacingLineLap2BuoyArray;
    n = 0;
    def = defs;
    while (def->subtype >= 0) {
        last = buoy;
        buoy->initPosition.x = def->x;
        buoy->initPosition.y = def->z;
        buoy->yawDeg = def->yawDeg;
        buoy->halfWidthMaybe = def->halfWidth;
        buoy->angle_0x110 = def->angle;
        buoy->subtypeMaybe = def->subtype;
        buoy->gateDirX = SinTable[(s32)((4096 / 360.0f) * buoy->angle_0x110) & 0xFFF];
        buoy->gateDirZ = SinTable[((s32)((4096 / 360.0f) * buoy->angle_0x110) + 0x400) & 0xFFF];
        buoy->rawNextIdx = n + 1;
        buoy->field27_0xd2 = -1;
        buoy->forwardDirXZ.x = SinTable[(s32)((4096 / 360.0f) * buoy->yawDeg) & 0xFFF];
        buoy->forwardDirXZ.y = SinTable[((s32)((4096 / 360.0f) * buoy->yawDeg) + 0x400) & 0xFFF];
        buoy++;
        def = &defs[++n];
    }
    RacingLineLap2NumBuoys = n;
    last->rawNextIdx = 0;
    InitBuoys_800c0688(RacingLineLap2BuoyArray, RacingLineLap2NumBuoys);

    defs = BuiltinRaceBuoysLap3[CourseId];
    buoy = RacingLineLap3BuoyArray;
    n = 0;
    def = defs;
    while (def->subtype >= 0) {
        last = buoy;
        buoy->initPosition.x = def->x;
        buoy->initPosition.y = def->z;
        buoy->yawDeg = def->yawDeg;
        buoy->halfWidthMaybe = def->halfWidth;
        buoy->angle_0x110 = def->angle;
        buoy->subtypeMaybe = def->subtype;
        buoy->gateDirX = SinTable[(s32)((4096 / 360.0f) * buoy->angle_0x110) & 0xFFF];
        buoy->gateDirZ = SinTable[((s32)((4096 / 360.0f) * buoy->angle_0x110) + 0x400) & 0xFFF];
        buoy->rawNextIdx = n + 1;
        buoy->field27_0xd2 = -1;
        buoy->forwardDirXZ.x = SinTable[(s32)((4096 / 360.0f) * buoy->yawDeg) & 0xFFF];
        buoy->forwardDirXZ.y = SinTable[((s32)((4096 / 360.0f) * buoy->yawDeg) + 0x400) & 0xFFF];
        buoy++;
        def = &defs[++n];
    }
    RacingLineLap3NumBuoys = n;
    last->rawNextIdx = 0;
    InitBuoys_800c0688(RacingLineLap3BuoyArray, RacingLineLap3NumBuoys);
}

// Copies the collidable buoys of lap 1 to TrackBuoyArray, with their geometry and their OBBs.
void BuildTrackBuoyArray(void) {
    WorldOBB* dst;
    WorldOBB* src;
    Buoy* buoy;
    s16 i;
    s16 j;

    NumBuoys = 0;
    NumBuoyOBBs = 0;
    memset(TrackBuoyArray, 0, sizeof(TrackBuoyArray));
    memset(BuoyOBBs, 0, sizeof(BuoyOBBs));

    for (i = 0; i < RacingLineLap1NumBuoys; i++) {
        buoy = &RacingLineLap1BuoyArray[i];
        if ((GameKind_80690fe6 == 7 || GameKind_80690fe6 == 4 || GameKind_80690fe6 == 5) && i > 0) {
            break;
        }
        buoy->obbTemplates = NULL;
        buoy->numOBBs = 0;
        buoy->firstOBBIdx = 0;
        if (buoy->chainGroup < 2 && buoy->isTrackBuoy) {
            if (buoy->isLine == 1) {
                if (buoy->type == STUNT_CHECKPOINT) {
                    buoy->qvStruct = &StuntGeometryQvStruct;
                    if (buoy->subtypeMaybe == 99) {
                        buoy->qvObjId = 1;
                    } else {
                        buoy->qvObjId = 0;
                    }
                } else {
                    StartLineCollisionInfo* info;

                    buoy->qvStruct = &BuoyGeometryQvStruct;
                    buoy->qvObjId = 2;
                    info = &StartLineCollisionInfoPerCourse[CourseId][IsPractice];
                    if (info->numOBBs != 0) {
                        buoy->obbTemplates = info->obbs;
                        buoy->numOBBs = StartLineCollisionInfoPerCourse[CourseId][IsPractice].numOBBs;
                        buoy->firstOBBIdx = NumBuoyOBBs;
                    }
                }
                if (buoy->numOBBs != 0) {
                    for (j = 0; j < buoy->numOBBs; j++) {
                        if (NumBuoyOBBs >= MAX_BUOY_OBBS) {
                            break;
                        }
                        dst = &BuoyOBBs[NumBuoyOBBs];
                        src = &buoy->obbTemplates[j];

                        PSMTXMultVec(buoy->matrix, &src->corner, &dst->corner);
                        MTXMultVecSR(buoy->matrix, &src->axes[0], &dst->axes[0]);
                        MTXMultVecSR(buoy->matrix, &src->axes[1], &dst->axes[1]);
                        MTXMultVecSR(buoy->matrix, &src->axes[2], &dst->axes[2]);
                        dst->extents[0] = src->extents[0];
                        dst->extents[1] = src->extents[1];
                        dst->extents[2] = src->extents[2];
                        dst->isRamp = src->isRamp;
                        dst->surfaceType = src->surfaceType;
                        NumBuoyOBBs++;
                    }
                }
            } else {
                buoy->qvStruct = &BuoyGeometryQvStruct;
                if (buoy->type == YELLOW_BUOY) {
                    buoy->qvObjId = 1;
                } else if (buoy->type == RED_BUOY) {
                    buoy->qvObjId = 0;
                } else {
                    buoy->qvObjId = 0;
                }
            }
            memcpy(&TrackBuoyArray[NumBuoys], buoy, sizeof(Buoy));
            NumBuoys++;
            if (NumBuoys >= MAX_TRACK_BUOYS) {
                break;
            }
        }
    }

    for (i = 0; i < NumBuoys; i++) {
        Buoy* next;

        buoy = &TrackBuoyArray[i];
        next = &TrackBuoyArray[(s16)((i + 1) % NumBuoys)];
        buoy->forwardPlaneD = -buoy->forwardDirXZ.x * buoy->position.x - buoy->forwardDirXZ.y * buoy->position.z;
        buoy->dirToNextTrackBuoy.x = next->position.x - buoy->position.x;
        buoy->dirToNextTrackBuoy.y = 0.0f;
        buoy->dirToNextTrackBuoy.z = next->position.z - buoy->position.z;
        if (buoy->dirToNextTrackBuoy.x == 0.0f && buoy->dirToNextTrackBuoy.y == 0.0f && buoy->dirToNextTrackBuoy.z == 0.0f) {
            buoy->dirToNextTrackBuoy.x = 0.0f;
            buoy->dirToNextTrackBuoy.y = 1.0f;
            buoy->dirToNextTrackBuoy.z = 0.0f;
        } else {
            PSVECNormalize(&buoy->dirToNextTrackBuoy, &buoy->dirToNextTrackBuoy);
        }
    }
    BuildProgressGates();
}

// TODO: 3 lines left: the original stores `.x` and `.z` at 0xb10/0xb14 and only then makes `&ProgressGates[n]`
// (`addi r7, r7, 0xb10`) for `.dirX`/`.dirZ`, where ours folds that `addi` into a `stfsu` on `.x`.
// Tried: assigning `buoy` after the stores, `TrackBuoyArray[i]` for some of them, `j = 0` before the loop.
void BuildProgressGates(void) {
    ExtraProgressGate* extras;
    Buoy* buoy;
    s16 i;

    extras = ExtraProgressGatesPerCourseWeather[CourseId][WeatherIndex];
    for (i = NumProgressGates = 0; i < NumBuoys; i++, NumProgressGates++) {
        s16 j;

        buoy = &TrackBuoyArray[i];
        ProgressGates[NumProgressGates].x = buoy->position.x;
        ProgressGates[NumProgressGates].z = buoy->position.z;
        ProgressGates[NumProgressGates].dirX = buoy->forwardDirXZ.x;
        ProgressGates[NumProgressGates].dirZ = buoy->forwardDirXZ.y;
        for (j = 0; j < 4 && extras[j].buoyIdx >= 0; j++) {
            if (i == extras[j].buoyIdx) {
                f32 len;
                f32 lenSq;

                NumProgressGates++;
                ProgressGates[NumProgressGates].x = extras[j].x;
                ProgressGates[NumProgressGates].z = extras[j].z;
                ProgressGates[NumProgressGates].dirX = TrackBuoyArray[(i + 1) % NumBuoys].position.x - buoy->position.x;
                ProgressGates[NumProgressGates].dirZ = TrackBuoyArray[(i + 1) % NumBuoys].position.z - buoy->position.z;
                lenSq = ProgressGates[NumProgressGates].dirX * ProgressGates[NumProgressGates].dirX
                            + ProgressGates[NumProgressGates].dirZ * ProgressGates[NumProgressGates].dirZ;
                if ((len = sqrtf(lenSq)) > 0.001f) {
                    ProgressGates[NumProgressGates].dirX /= len;
                    ProgressGates[NumProgressGates].dirZ /= len;
                }
                break;
            }
        }
    }
}

void UpdateCourseObjects(void) {
    s16 i;

    if (IsStuntMode) {
        for (i = 0; i < NumHumanPlayers; i++) {
            CheckPlayerStuntRings(i);
        }
    } else {
        for (i = 0; i < NumHumanPlayers; i++) {
            CheckPlayerTurboRings(i);
        }
    }
    AdvanceQvTexAnim(&BuoyGeometryQvStruct, 32);
    AdvanceQvTexAnim(&BreakableGeometryQvStruct, 16);
    AdvanceQvTexAnim(&DeformableGeometryQvStruct, 16);
    if (JumpGeometryQvStruct.scenePtr != NULL) {
        AdvanceQvTexAnim(&JumpGeometryQvStruct, 16);
    }
    UpdateBuoys();
    UpdateBreakables();
    UpdateCourseOutBuoys();
    UpdateBreakableFragments();
}

void PrepareManyObjects(void) {
    PrepareBuoys();
    PrepareBreakables();
    PrepareCourseOutBuoys();
    if (NumActiveBreakableFragments != 0) {
        BuildFallingChunkMatricesMaybe_80091948();
    }
    if (RaceControlModeMaybe == 3 && (GameKind_80690fe6 == 0 || GameKind_80690fe6 == 3) && NextGameState == 5
        && !IsDrawingReflection) {
        PrepareRacerAheadIndicator();
    }
    if (!IsDrawingReflection && (NextGameState == 5 || NextGameState == 8 || NextGameState == 2)) {
        PrepareRedYellowBuoyArrows();
    }
}

// Buoys float on the waves, held back towards their initial position by springs.
// TODO: only the r1 offsets of a, b and up differ: they are 4 bytes higher in the original, which has no gap
// between a and the int-to-float slot at 0x38 (ours has one at 0x34).
// Tried: every order of the inner declarations, the locals at the top, `s32 n`, the clamp as a ternary.
void UpdateBuoys(void) {
    Buoy* buoy;
    s16 i;
    s16 n = NumBuoys;

    for (i = 0; i < n; i++) {
        buoy = &TrackBuoyArray[i];
        if (buoy->isLine == 0) {
            Vec a;
            Vec b;
            Vec up;
            f32 depth;
            f32 dx;
            f32 dy;
            f32 dz;

            buoy->velocity.x = 0.45f * buoy->velocity.x + 0.1f * (buoy->initPosition.x - buoy->position.x);
            buoy->velocity.z = 0.45f * buoy->velocity.z + 0.1f * (buoy->initPosition.y - buoy->position.z);
            buoy->velocity.y = 0.45f * buoy->velocity.y - 3.0f;
            depth = 10.0f + (f32)(CurrentWaterLevel + GetWaveHeightAt(buoy->position.x, buoy->position.z)) - buoy->position.y;
            if (depth > 0.0f) {
                if (depth > 30.0f) {
                    depth = 30.0f;
                }
                buoy->velocity.y += 0.3f * depth;
            }
            buoy->position.x += buoy->velocity.x;
            buoy->position.y += buoy->velocity.y;
            buoy->position.z += buoy->velocity.z;
            UpdateBuoyLinePointsPhysics(buoy);
            a.x = buoy->linePoint3.x - buoy->linePoint1.x;
            a.y = buoy->linePoint3.y - buoy->linePoint1.y;
            a.z = buoy->linePoint3.z - buoy->linePoint1.z;
            b.x = buoy->linePoint2.x - buoy->linePoint1.x;
            b.y = buoy->linePoint2.y - buoy->linePoint1.y;
            b.z = buoy->linePoint2.z - buoy->linePoint1.z;
            PSVECCrossProduct(&a, &b, &up);
            dx = buoy->position.x - buoy->linePoint1.x;
            dy = buoy->position.y - buoy->linePoint1.y;
            dz = buoy->position.z - buoy->linePoint1.z;
            MTXLookAt2(buoy->matrix, dx, dy, dz, up.x, up.y, up.z, buoy->position.x, buoy->position.y,
                       buoy->position.z);
        }
    }
}

// TODO: registers, and the original frame is 8 bytes bigger.
// An inline helper for the two copies of the visible-buoy block changed nothing; `u8 n` gives the frame
// but adds a `clrlwi` (NumBuoys is an s16).
void PrepareBuoys(void) {
    Buoy* buoy;
    s16 i;
    s16 slot;
    s16 n;

    slot = 0;
    buoy = TrackBuoyArray;
    n = NumBuoys;
    VisibleBuoyCount[PlayerWindowToRender] = 0;
    UnusedBuoyListCount[PlayerWindowToRender] = 0;
    for (i = 0; i < n; buoy++, i++) {
        BuoyVisible[PlayerWindowToRender][i] = 0;
        if (buoy->isLine == 1) {
            if (!AreBothPointsCulledForPlayer(PlayerWindowToRender, buoy->linePoint1.x, buoy->linePoint1.z,
                                              buoy->linePoint2.x, buoy->linePoint2.z)) {
                BuoyVisible[PlayerWindowToRender][i] = 1;
                VisibleBuoyIndices[PlayerWindowToRender][VisibleBuoyCount[PlayerWindowToRender]] = i;
                VisibleBuoyCount[PlayerWindowToRender]++;
                PSMTXConcat(CurViewMtx, buoy->matrix, BuoyViewMtx[PlayerWindowToRender][slot]);
                PSMTXConcat(lbl_8039E134, buoy->matrix, BuoyReflViewMtx[PlayerWindowToRender][slot]);
            }
        } else if (!IsPointCulledForPlayer_XZ(PlayerWindowToRender, buoy->position.x, buoy->position.z)) {
            BuoyVisible[PlayerWindowToRender][i] = 1;
            VisibleBuoyIndices[PlayerWindowToRender][VisibleBuoyCount[PlayerWindowToRender]] = i;
            VisibleBuoyCount[PlayerWindowToRender]++;
            PSMTXConcat(CurViewMtx, buoy->matrix, BuoyViewMtx[PlayerWindowToRender][slot]);
            PSMTXConcat(lbl_8039E134, buoy->matrix, BuoyReflViewMtx[PlayerWindowToRender][slot]);
        }
        if (BuoyVisible[PlayerWindowToRender][i]) {
            BuoyMtxSlot[PlayerWindowToRender][i] = slot;
            slot++;
            if (slot >= MAX_TRACK_BUOYS) {
                break;
            }
        }
    }
}

// The three points of a line buoy's rope float like the buoy itself.
void UpdateBuoyLinePointsPhysics(Buoy* buoy) {
    f32 depth;

    buoy->linePoint1Vel.x = 0.45f * buoy->linePoint1Vel.x + 0.1f * (buoy->linePoint1InitXZ.x - buoy->linePoint1.x);
    buoy->linePoint1Vel.z = 0.45f * buoy->linePoint1Vel.z + 0.1f * (buoy->linePoint1InitXZ.y - buoy->linePoint1.z);
    buoy->linePoint1Vel.y = 0.45f * buoy->linePoint1Vel.y - 3.0f;
    depth = 10.0f + (f32)(CurrentWaterLevel + GetWaveHeightAt(buoy->linePoint1.x, buoy->linePoint1.z)) - buoy->linePoint1.y;
    if (depth > 0.0f) {
        buoy->linePoint1Vel.y += 0.3f * (depth > 30.0f ? 30.0f : depth);
    }
    buoy->linePoint1.x += buoy->linePoint1Vel.x;
    buoy->linePoint1.y += buoy->linePoint1Vel.y;
    buoy->linePoint1.z += buoy->linePoint1Vel.z;

    buoy->linePoint2Vel.x = 0.45f * buoy->linePoint2Vel.x + 0.1f * (buoy->linePoint2InitXZ.x - buoy->linePoint2.x);
    buoy->linePoint2Vel.z = 0.45f * buoy->linePoint2Vel.z + 0.1f * (buoy->linePoint2InitXZ.y - buoy->linePoint2.z);
    buoy->linePoint2Vel.y = 0.45f * buoy->linePoint2Vel.y - 3.0f;
    depth = 10.0f + (f32)(CurrentWaterLevel + GetWaveHeightAt(buoy->linePoint2.x, buoy->linePoint2.z)) - buoy->linePoint2.y;
    if (depth > 0.0f) {
        buoy->linePoint2Vel.y += 0.3f * (depth > 30.0f ? 30.0f : depth);
    }
    buoy->linePoint2.x += buoy->linePoint2Vel.x;
    buoy->linePoint2.y += buoy->linePoint2Vel.y;
    buoy->linePoint2.z += buoy->linePoint2Vel.z;

    buoy->linePoint3Vel.x = 0.45f * buoy->linePoint3Vel.x + 0.1f * (buoy->linePoint3InitXZ.x - buoy->linePoint3.x);
    buoy->linePoint3Vel.z = 0.45f * buoy->linePoint3Vel.z + 0.1f * (buoy->linePoint3InitXZ.y - buoy->linePoint3.z);
    buoy->linePoint3Vel.y = 0.45f * buoy->linePoint3Vel.y - 3.0f;
    depth = 10.0f + (f32)(CurrentWaterLevel + GetWaveHeightAt(buoy->linePoint3.x, buoy->linePoint3.z)) - buoy->linePoint3.y;
    if (depth > 0.0f) {
        buoy->linePoint3Vel.y += 0.3f * (depth > 30.0f ? 30.0f : depth);
    }
    buoy->linePoint3.x += buoy->linePoint3Vel.x;
    buoy->linePoint3.y += buoy->linePoint3Vel.y;
    buoy->linePoint3.z += buoy->linePoint3Vel.z;
}

void UpdateBreakables(void) {
    Breakable* b;
    s16 i;

    for (i = 0; i < NumBreakables; i++) {
        b = &BreakableArray[i];
        if (b->kind == 10) {
            if (b->ringCollectedMask != 0) {
                b->field12_0x50 = 0;
                if (b->field17_0x5a < 0xFF) {
                    b->field17_0x5a++;
                }
                continue;
            }
        } else if (b->kind == 8) {
            if (b->field17_0x5a < 16) {
                if (b->ringIdx & 1) {
                    if ((b->angle3 += 4.0f) >= 360.0f) {
                        b->angle3 -= 360.0f;
                    }
                } else {
                    if ((b->angle3 -= 4.0f) < 0.0f) {
                        b->angle3 += 360.0f;
                    }
                }
                MakeTRMtx(b->matrix, b->angle1, b->angle2, b->angle3, b->position.x, b->position.y, b->position.z);
                if (b->ringCollectedMask == 0xFF) {
                    Mtx scale;
                    f32 s;

                    s = b->field17_0x5a >= 8 ? 1.0f - (b->field17_0x5a - 8) / 8.0f : 1.0f;
                    MTXScale(scale, s, s, s);
                    PSMTXConcat(b->matrix, scale, b->matrix);
                }
            }
            continue;
        }

        if (b->enum_0x52 != 0) {
            if (b->kind == 2 && lbl_80691619 != 0) {
                if (b->position.y < 128.0f) {
                    b->position.y += 6.0f;
                }
            }
            if (b->enum_0x52 == 1) {
                f32 depth;

                b->velocity.x = 0.9 * b->velocity.x + 0.001 * (b->targetPosition.x - b->position.x);
                b->velocity.z = 0.9 * b->velocity.z + 0.001 * (b->targetPosition.z - b->position.z);
                b->velocity.y = 0.8 * b->velocity.y - 4.0;
                depth = (f32)(CurrentWaterLevel + GetWaveHeightAt(b->position.x, b->position.z)) - b->position.y;
                if (depth > 0.0f) {
                    if (depth > 30.0f) {
                        depth = 30.0f;
                    }
                    b->velocity.y += 0.3f * depth;
                }
                b->position.x += b->velocity.x;
                b->position.y += b->velocity.y;
                b->position.z += b->velocity.z;
            }
            MakeTRMtx(b->matrix, b->angle1, b->angle2, b->angle3, b->position.x, b->position.y, b->position.z);
            if (b->sizeOf0x60 > 0) {
                s16 j;
                WorldOBB* dst = &WorldOBBs[b->counter_0x56];
                WorldOBB* src = b->arr_0x60;

                for (j = 0; j < b->sizeOf0x60; dst++, src++, j++) {
                    PSMTXMultVec(b->matrix, &src->corner, &dst->corner);
                }
            }
        }
    }
}

// TODO: the original frame is 8 bytes bigger, and in the billboard block it reloads position.x/y (and z in the
// first branch) for MTXLookAt2's last arguments, where ours reuses the loads of dx/dy/dz.
// Tried: rewrite_search, a static inline FaceCamera helper (four signatures; frame unchanged),
// a local `Vec d` or PSVECSubtract. Lead: `Vec* pos = &b->position;` for dx/dy/dz only gave 30 to 23, with no evidence.
void PrepareBreakables(void) {
    Breakable* b = BreakableArray;
    s16 i;
    Camera* cam;

    VisibleBreakableCount[PlayerWindowToRender] = 0;
    lbl_80691468 = 0;
    cam = &Cameras[PlayerWindowToRender];
    for (i = 0; i < NumBreakables; b++, i++) {
        if (b->kind == 1) {
            if (b->qv == NULL) {
                BreakableVisible[PlayerWindowToRender][i] = 0;
                continue;
            }
            if (AreAllBoxCornersCulledForPlayer(PlayerWindowToRender, (GeomStruct*)b->qv->scenePtr->objectPtrArray[b->objIdx],
                                                b->matrix)) {
                BreakableVisible[PlayerWindowToRender][i] = 0;
                continue;
            }
        } else if (IsPointCulledForPlayer_XYZNoFacing(PlayerWindowToRender, b->position.x, b->position.y, b->position.z)) {
            BreakableVisible[PlayerWindowToRender][i] = 0;
            continue;
        }
        BreakableVisible[PlayerWindowToRender][i] = 1;
        if (b->kind == 10) {
            if (b->ringCollectedMask != 0) {
                continue;
            }
        } else if (b->kind == 8 && b->field17_0x5a >= 16) {
            continue;
        }
        VisibleBreakableIndices[PlayerWindowToRender][VisibleBreakableCount[PlayerWindowToRender]] = i;
        VisibleBreakableCount[PlayerWindowToRender]++;
        lbl_80691468 = i;
        if (b->field12_0x50 == 2) {
            // Billboard: faces the camera
            f32 dx = cam->camPos.x - b->position.x;
            f32 dy = cam->camPos.y - b->position.y;
            f32 dz = cam->camPos.z - b->position.z;

            if (0.0f != dx || 0.0f != dz) {
                MTXLookAt2(b->matrix, dx, dy, dz, 0.0f, 1.0f, 0.0f, b->position.x, b->position.y, b->position.z);
            } else {
                MTXLookAt2(b->matrix, dx, dy, dz, 0.0f, 0.0f, 1.0f, b->position.x, b->position.y, b->position.z);
            }
            PSMTXConcat(CurViewMtx, b->matrix, BreakableViewMtx[PlayerWindowToRender][lbl_80691468]);
            PSMTXConcat(lbl_8039E134, b->matrix, BreakableReflViewMtx[PlayerWindowToRender][lbl_80691468]);
            lbl_80691468++;
        } else if (b->enum_0x52 == 0) {
            PSMTXConcat(CurViewMtx, b->matrix, BreakableViewMtx[PlayerWindowToRender][lbl_80691468]);
            PSMTXConcat(lbl_8039E134, b->matrix, BreakableReflViewMtx[PlayerWindowToRender][lbl_80691468]);
            lbl_80691468++;
        } else {
            PSMTXConcat(CurViewMtx, b->matrix, BreakableViewMtx[PlayerWindowToRender][lbl_80691468]);
            PSMTXConcat(lbl_8039E134, b->matrix, BreakableReflViewMtx[PlayerWindowToRender][lbl_80691468]);
            lbl_80691468++;
        }
    }
}

void UpdateCourseOutBuoys(void) {
    CourseOutBuoy* buoy;
    s16 i;
    Camera* cam;
    f32 refX;
    f32 refZ;
    f32 camX;
    f32 camZ;
    f32 len;
    f32 angle;

    for (i = 0; i < NumCourseOutBuoys; i++) {
        buoy = &CourseOutBuoys[i];
        if (buoy->type != 4 && buoy->type != 5) {
            buoy->position.y = CurrentWaterLevel;
        }
    }

    cam = &Cameras[PlayerWindowToRender];
    camX = cam->camForward.x;
    camZ = cam->camForward.z;
    len = sqrtf(camX * camX + camZ * camZ);
    if (len > 0.0f) {
        camX /= len;
        camZ /= len;
    }
    refX = 80.0f;
    refZ = 0.0f;
    len = sqrtf(refX * refX + refZ * refZ);
    if (len > refZ) {
        refX /= len;
        refZ /= len;
    }
    angle = acos(camX * refX + camZ * refZ);
    if (camX * refZ - camZ * refX > 0.0f) {
        angle = 360.0f - angle;
    }
    lbl_806914A0 = 18.0f * (angle / 360.0f);
    lbl_806914A0 = lbl_806914A0 < 0 ? 0 : (lbl_806914A0 > 17 ? 17 : lbl_806914A0);
    if (lbl_806914A0 > 9) {
        lbl_806914A0 = 18 - lbl_806914A0;
    }
}

void PrepareCourseOutBuoys(void) {
    CourseOutBuoy* buoy;
    s16 i;
    s16 slot;
    Camera* cam;
    f32 dx;
    f32 dy;
    f32 dz;

    slot = 0;
    VisibleCourseOutBuoyCount[PlayerWindowToRender] = 0;
    cam = &Cameras[PlayerWindowToRender];
    for (i = 0; i < NumCourseOutBuoys; i++) {
        buoy = &CourseOutBuoys[i];
        if (buoy->type == 5 || buoy->type == 4) {
            CourseOutBuoyVisible[PlayerWindowToRender][i] = 0;
            continue;
        }
        if (IsPointCulledForPlayer_XZ(PlayerWindowToRender, buoy->position.x, buoy->position.z)) {
            CourseOutBuoyVisible[PlayerWindowToRender][i] = 0;
            continue;
        }
        CourseOutBuoyVisible[PlayerWindowToRender][i] = 1;
        VisibleCourseOutBuoyIndices[PlayerWindowToRender][VisibleCourseOutBuoyCount[PlayerWindowToRender]] = i;
        VisibleCourseOutBuoyCount[PlayerWindowToRender]++;
        dx = cam->camPos.x - buoy->position.x;
        dy = cam->camPos.y - buoy->position.y;
        dz = cam->camPos.z - buoy->position.z;
        if (0.0f != dx || 0.0f != dz) {
            MTXLookAt2(buoy->mtx, dx, dy, dz, 0.0f, 1.0f, 0.0f, buoy->position.x, buoy->position.y, buoy->position.z);
        } else {
            MTXLookAt2(buoy->mtx, dx, dy, dz, 0.0f, 0.0f, 1.0f, buoy->position.x, buoy->position.y, buoy->position.z);
        }
        PSMTXConcat(CurViewMtx, buoy->mtx, CourseOutBuoyViewMtx[PlayerWindowToRender][slot]);
        PSMTXConcat(lbl_8039E134, buoy->mtx, CourseOutBuoyReflViewMtx[PlayerWindowToRender][slot]);
        CourseOutBuoyMtxSlot[PlayerWindowToRender][i] = slot;
        slot++;
        if (slot >= MAX_VISIBLE_COURSE_OUT_BUOYS) {
            break;
        }
    }
}

void DrawCourseObjects(void) {
    GXSetNumChans(1);
    GXSetNumTevStages(1);
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
    GXSetChanMatColor(GX_COLOR0A0, WhiteColor);
    GXSetChanCtrl(GX_COLOR0A0, GX_DISABLE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    if (NextGameState != 10) {
        DrawBuoyObjects();
    }
    DrawStaticBreakableGeometry();
    DrawCourseOutBuoys();
    if (NumActiveBreakableFragments != 0) {
        DrawAnimatedBreakableGeometry();
    }
    if (NextGameState == 5 && !IsDrawingReflection) {
        if (RaceControlModeMaybe == 3 && (GameKind_80690fe6 == 0 || GameKind_80690fe6 == 3)) {
            DrawRaceRankIndicators();
        }
        DrawBuoyArrows();
    }
}

void DrawBuoyObjects(void) {
    s16 i;
    Mtx* mtxs;

    if (IsDrawingReflection) {
        mtxs = BuoyReflViewMtx[PlayerWindowToRender];
    } else {
        mtxs = BuoyViewMtx[PlayerWindowToRender];
    }
    for (i = 0; i < VisibleBuoyCount[PlayerWindowToRender]; i++) {
        s16 idx = VisibleBuoyIndices[PlayerWindowToRender][i];
        Buoy* buoy = &TrackBuoyArray[idx];

        GXLoadPosMtxImm(mtxs[BuoyMtxSlot[PlayerWindowToRender][idx]], GX_PNMTX0);
        if (IsDrawingReflection && (buoy->type == STUNT_CHECKPOINT || buoy->type == START_FINISH_LINE)) {
            LoadWaterClipTexMtxs(buoy->matrix);
            DrawQvMeshObjectReflectionVariant(buoy->qvStruct, buoy->qvObjId);
        } else {
            DrawQvMeshObject(buoy->qvStruct, buoy->qvObjId);
        }
    }
}

// TODO: registers in the second loop: the original has mtxs in r26, i in r28 and b in r27 (the first loop's i and b
// swapped), ours r28, r27, r26. Not fixed by declaration orders, block-scoped b/idx/mtxs locals, or the statements
// swapped; an unused Mtx does not change it either.
void DrawStaticBreakableGeometry(void) {
    Mtx* mtxs;
    s16 i;
    Breakable* b;
    s16 n = VisibleBreakableCount[PlayerWindowToRender];
    PAD_STACK(0x38);

    if (IsDrawingReflection) {
        mtxs = BreakableReflViewMtx[PlayerWindowToRender];
        for (i = 0; i < n; i++) {
            b = &BreakableArray[VisibleBreakableIndices[PlayerWindowToRender][i]];
            GXLoadPosMtxImm(mtxs[VisibleBreakableIndices[PlayerWindowToRender][i]], GX_PNMTX0);
            LoadWaterClipTexMtxs(b->matrix);
            DrawQvMeshObjectReflectionVariant(b->qv, b->objIdx);
        }
    } else {
        mtxs = BreakableViewMtx[PlayerWindowToRender];
        for (i = 0; i < n; i++) {
            b = &BreakableArray[VisibleBreakableIndices[PlayerWindowToRender][i]];
            GXLoadPosMtxImm(mtxs[VisibleBreakableIndices[PlayerWindowToRender][i]], GX_PNMTX0);
            DrawQvMeshObject(b->qv, b->objIdx);
        }
    }
}

// TODO: registers in the reflection branch.
void DrawCourseOutBuoys(void) {
    s16 i;
    Mtx* mtxs;

    if (IsDrawingReflection) {
        mtxs = CourseOutBuoyReflViewMtx[PlayerWindowToRender];
    } else {
        mtxs = CourseOutBuoyViewMtx[PlayerWindowToRender];
    }
    for (i = 0; i < VisibleCourseOutBuoyCount[PlayerWindowToRender]; i++) {
        s16 idx = VisibleCourseOutBuoyIndices[PlayerWindowToRender][i];

        GXLoadPosMtxImm(mtxs[CourseOutBuoyMtxSlot[PlayerWindowToRender][idx]], GX_PNMTX0);
        if (IsDrawingReflection) {
            CourseOutBuoy* buoy = &CourseOutBuoys[idx];
            Mtx m;
            // TODO: mirrors all three coordinates of the camera through the water level, not just y
            f32 dx = (CurrentWaterLevel * 2 - Cameras[PlayerWindowToRender].camPos.x) - buoy->position.x;
            f32 dy = (CurrentWaterLevel * 2 - Cameras[PlayerWindowToRender].camPos.y) - buoy->position.y;
            f32 dz = (CurrentWaterLevel * 2 - Cameras[PlayerWindowToRender].camPos.z) - buoy->position.z;

            if (0.0f != dx || 0.0f != dz) {
                MTXLookAt2(m, dx, dy, dz, 0.0f, 1.0f, 0.0f, buoy->position.x, buoy->position.y, buoy->position.z);
            } else {
                MTXLookAt2(m, dx, dy, dz, 0.0f, 0.0f, 1.0f, buoy->position.x, buoy->position.y, buoy->position.z);
            }
            LoadWaterClipTexMtxs(m);
            DrawQvMeshObjectReflectionVariant(buoy->qv, buoy->objIdx);
        } else {
            DrawQvMeshObject(CourseOutBuoys[idx].qv, CourseOutBuoys[idx].objIdx);
        }
    }
}

// TODO: registers: the extended player, `1 << player` and nextChainIdx rotate (orig r25/r28/r27, ours r28/r27/r25),
// and the `slw` is scheduled before the `lfs` of position.y. 19 wrong lines.
// Tried: rewrite_search, other declaration orders, the statement orders of bit and the chain pointers,
// `|= bit` (the original ORs the int `1 << player`), a named s32 mask.
void CheckPlayerStuntRings(s16 player) {
    s16* chainLength;
    s16* nextChainIdx;
    Breakable* ring;
    RaceContext* ctx = &RaceContexts[player];
    JetSki* jetSki = &JetSkis[player];
    s32 i;
    s16 bit;
    f32 x;
    f32 y;
    f32 z;

    if (ctx->raceFinished || ctx->retireStatus) {
        return;
    }
    y = 8.0f + jetSki->position.y;
    x = jetSki->position.x;
    z = jetSki->position.z;
    nextChainIdx = &StuntRingNextChainIdx[player];
    chainLength = &StuntRingChainLength[player];
    bit = 1 << player;
    for (i = 0; i < NumBreakables; i++) {
        ring = &BreakableArray[i];
        if (ring->kind == 8) {
            if (ring->ringCollectedMask == 0xFF) {
                ring->field17_0x5a += ring->field17_0x5a < 0xFF ? 1 : 0;
            } else if (ring->ringCollectedMask <= 0 || bit != (bit & ring->ringCollectedMask)) {
                f32 dx = x - ring->position.x;
                f32 dz = z - ring->position.z;
                f32 dy = y - ring->position.y;
                f32 along = dx * ring->quat.x + dz * ring->quat.y;
                f32 dist;

                along = along >= 0.0f ? along : -along;
                if (!(along > 32.0f)) {
                    f32 side = dx * ring->quat.z + dz * ring->quat.w;

                    dist = sqrtf(side * side + dy * dy);
                    if (dist < StuntRingRadiusPerType[ring->type]) {
                        s16 type;
                        s16 count;

                        if (ring->ringIdx == *nextChainIdx) {
                            (*nextChainIdx)++;
                            (*chainLength)++;
                        } else {
                            *nextChainIdx = ring->ringIdx + 1;
                            *chainLength = 1;
                        }
                        AddStuntScoreNotification(player, 3,
                                                  StuntRingBasePointsMaybe[ring->type]
                                                      + (*chainLength - 1) * StuntRingChainBonusPointsMaybe[ring->type],
                                                  0);
                        SndFXCtrl14(PlaySfx(0x7D, 0x7F, 0x40), 0x84, ((*chainLength - 1) << 7) + 0x2000);
                        ring->ringCollectedMask |= 1 << player;
                        count = CountPlayersInBitmask(ring->ringCollectedMask);
                        type = ring->type;
                        if (type == 3) {
                            if (jetSki->curSpeed > 5.0f) {
                                jetSki->turboFramesLeft = 220;
                                StartTurboRumble(player);
                                PlayTurboStartSfx(jetSki->character);
                            }
                        } else if (lbl_80691460 == 3 && type != 0) {
                            ring->type = type - 1;
                            if (GameKind_80690fe6 == 3) {
                                ring->objIdx = ring->type + 7;
                            } else {
                                ring->objIdx = ring->type + 3;
                            }
                        }
                        if (count == NumHumanPlayers) {
                            ring->ringCollectedMask = 0xFF;
                        }
                    }
                }
            }
        }
    }
}

// TODO: BreakableArray's address goes through r0 and an `mr`.
// Tried: `ring` set in the `for` init, after x/y/z, as `&BreakableArray[0]`, both step orders (no change or worse),
// `Breakable* ring = BreakableArray;` at the declaration (hoists the `addi` above the early return), an if-block instead of the return.
void CheckPlayerTurboRings(s16 player) {
    Breakable* ring;
    RaceContext* ctx = &RaceContexts[player];
    JetSki* jetSki = &JetSkis[player];
    f32 x;
    f32 y;
    f32 z;
    s16 i;
    PAD_STACK(8);

    if (ctx->raceFinished || ctx->retireStatus) {
        return;
    }
    ring = BreakableArray;
    x = jetSki->position.x;
    y = 8.0f + jetSki->position.y;
    z = jetSki->position.z;
    for (i = 0; i < NumBreakables; ring++, i++) {
        if (ring->kind == 8) {
            if (ring->turboRingCooldown > 0) {
                ring->turboRingCooldown--;
            } else {
                f32 dx = x - ring->position.x;
                f32 dz = z - ring->position.z;
                f32 dy = y - ring->position.y;
                f32 along = dx * ring->quat.x + dz * ring->quat.y;
                f32 dist;

                along = along >= 0.0f ? along : -along;
                if (!(along > 32.0f)) {
                    f32 side = dx * ring->quat.z + dz * ring->quat.w;

                    dist = sqrtf(side * side + dy * dy);
                    if (dist < 168.0f && jetSki->curSpeed > 5.0f) {
                        ring->turboRingCooldown = 55;
                        if (jetSki->turboFramesLeft < 204) {
                            PlayTurboStartSfx(jetSki->character);
                        }
                        jetSki->turboFramesLeft = 220;
                        StartTurboRumble(player);
                    }
                }
            }
        }
    }
}

s16 CountPlayersInBitmask(s16 mask) {
    s16 i;
    s16 count = 0;

    if (mask == 0) {
        return 0;
    }
    for (i = 0; i < NumHumanPlayers; i++) {
        s16 bit = 1 << i;
        if (bit == (bit & mask)) {
            count++;
        }
    }
    return count;
}

// TODO: the registers of `numVerts` and `size` are swapped. Tried: rewrite_search, `size` declared after
// numVerts, at function level or initialized, s32 size, u32 numVerts, `sizeof(Vec) * numVerts`, no `size` local.
void InitDeformableObjects(void) {
    Scene* scene;
    s32 i;

    if (KeepCourseDataLoadedMaybe != 0) {
        return;
    }
    scene = DeformableGeometryQvStruct.scenePtr;
    DeformableObjHasVtxAlpha = OSAllocFromHeap(__OSCurrHeap, scene->numObjects);
    memset(DeformableObjHasVtxAlpha, 0, scene->numObjects);
    for (i = 0; i < scene->numObjects; i++) {
        u32 size;
        GeomStruct* geom = (GeomStruct*)scene->objectPtrArray[i];
        s32 numVerts = geom->numVerts;
        Vec* update;
        Vec* orig;
        Vec* src = geom->verts.f32;
        f32 sumX;
        f32 sumZ;
        s32 j;
        GXColor* clr;

        size = numVerts * sizeof(Vec);
        orig = OSAllocFromHeap(__OSCurrHeap, size);
        if (orig == NULL) {
            OSPanic("wrBuoy.c", 2989, "Couldn't allocate memory for original vertex list of deformable objects");
        }
        geom->tex[7].data = orig;
        update = OSAllocFromHeap(__OSCurrHeap, size);
        if (update == NULL) {
            OSPanic("wrBuoy.c", 2998, "Couldn't allocate memory for update vertex list of deformable objects");
        }
        geom->tex[6].data = update;
        sumX = sumZ = 0.0f;
        for (j = 0; j < numVerts; j++) {
            orig[j].x = src[j].x;
            orig[j].y = src[j].y;
            orig[j].z = src[j].z;
            update[j].x = src[j].x;
            update[j].y = src[j].y;
            update[j].z = src[j].z;
            sumX += src[j].x;
            sumZ += src[j].z;
        }
        geom->position.x = sumX / numVerts;
        geom->position.z = sumZ / numVerts;
        clr = geom->clr[0].data;
        for (j = 0; j < geom->clr[0].count; j++) {
            if (clr[j].a != 0xFF) {
                DeformableObjHasVtxAlpha[i] = 1;
                break;
            }
        }
    }
    lbl_8069146A = 1;
    for (i = 0; i < NumHumanPlayers; i++) {
        DeformableObjVisibleForPlayer[i] = OSAllocFromHeap(__OSCurrHeap, scene->numObjects);
        memset(DeformableObjVisibleForPlayer[i], 0, scene->numObjects);
    }
}

void FreeDeformableObjects(void) {
    Scene* scene = DeformableGeometryQvStruct.scenePtr;
    s32 i;

    if (scene != NULL) {
        for (i = 0; i < scene->numObjects; i++) {
            GeomStruct* geom = (GeomStruct*)scene->objectPtrArray[i];

            if (geom->tex[7].data != NULL) {
                OSFreeToHeap(__OSCurrHeap, geom->tex[7].data);
                geom->tex[7].data = NULL;
            }
            if (geom->tex[6].data != NULL) {
                OSFreeToHeap(__OSCurrHeap, geom->tex[6].data);
                geom->tex[6].data = NULL;
            }
        }
    }
    if (DeformableObjHasVtxAlpha != NULL) {
        OSFreeToHeap(__OSCurrHeap, DeformableObjHasVtxAlpha);
        DeformableObjHasVtxAlpha = NULL;
    }
    for (i = 0; i < NumHumanPlayers; i++) {
        if (DeformableObjVisibleForPlayer[i] != NULL) {
            OSFreeToHeap(__OSCurrHeap, DeformableObjVisibleForPlayer[i]);
            DeformableObjVisibleForPlayer[i] = NULL;
        }
    }
}

// TODO: registers, and the last vertex loop: the original builds its update pointer with
// `mulli r0, j, 12; add` like the first loop (the reaching def of j is not a plain `li`), ours folds it to `mr`.
// The frame is 8 bytes short without the pad (167 wrong lines to 93); inlines that read update[j] or return
// the wave height also fill it but change nothing else. Tried: declaration orders and types, x/z swapped
// (fixes f21/f22, costs elsewhere), no x/z locals, named 70/15/40 constants, rewrite_search, permuter.
void UpdateDeformableObjVertHeights(void) {
    s16 i;
    Scene* scene = DeformableGeometryQvStruct.scenePtr;
    f32 playerX = JetSkis[0].collisionProbesMaybe[2].pos.x;
    f32 playerZ = JetSkis[0].collisionProbesMaybe[2].pos.z;
    PAD_STACK(8);

    for (i = 0; i < scene->numObjects; i++) {
        GeomStruct* geom = (GeomStruct*)scene->objectPtrArray[i];
        s8 pushedDown = 0;
        s8 onWavePatch = 0;
        s16 p;
        Vec* orig;
        Vec* update;
        s16 numVerts;
        s16 j;

        for (p = 0; p < NumHumanPlayers; p++) {
            if (IsPointCulledForPlayer_XZNoFacing(p, geom->position.x, geom->position.z)) {
                DeformableObjVisibleForPlayer[p][i] = 0;
            } else {
                DeformableObjVisibleForPlayer[p][i] = 1;
                if (!IsGeomOutsideWavePatch(geom, &WavePatchArray[p])) {
                    onWavePatch = 1;
                }
            }
        }
        orig = geom->tex[7].data;
        update = geom->tex[6].data;
        numVerts = geom->numVerts;
        if (GameKind_80690fe6 == 3 || DeformableObjHasVtxAlpha[i]) {
            if (DeformableObjHasVtxAlpha[i]) {
                if (onWavePatch) {
                    for (j = 0; j < numVerts; j++) {
                        update[j].y = 3.0f + (orig[j].y + (f32)(CurrentWaterLevel + GetWaveHeightAt(update[j].x, update[j].z)));
                    }
                } else {
                    for (j = 0; j < numVerts; j++) {
                        update[j].y = 3.0f + ((f32)CurrentWaterLevel + orig[j].y);
                    }
                }
            }
        } else {
            if (JetSkis[0].position.y < 40.0f + CurrentWaterLevel
                && IsPointInsideRect(playerX, playerZ, geom->aabb.minX - 70.0f, geom->aabb.minZ - 70.0f,
                                     70.0f + geom->aabb.maxX, 70.0f + geom->aabb.maxZ)) {
                pushedDown = 1;
            }
            for (j = 0; j < numVerts; j++) {
                f32 x = update[j].x;
                f32 z = update[j].z;
                f32 y = orig[j].y + (f32)(CurrentWaterLevel + GetWaveHeightAt(x, z));
                f32 offset = 3.0f;

                if (pushedDown) {
                    f32 dx = x - playerX;
                    f32 dz = z - playerZ;
                    f32 distSq = dx * dx + dz * dz;
                    if (distSq < 4900.0f) {
                        offset = -(15.0f * (1.0f - distSq / 4900.0f));
                    }
                }
                update[j].y = y + offset;
            }
        }
    }
}

// TODO: the registers of the counter and `size` are swapped.
// Tried: geom and size declared at the top in each order, scene first, no size local, other types, rewrite_search.
void CommitDeformableObjVerts(void) {
    s32 i;
    Scene* scene = DeformableGeometryQvStruct.scenePtr;

    for (i = 0; i < scene->numObjects; i++) {
        GeomStruct* geom = (GeomStruct*)scene->objectPtrArray[i];
        s32 size = geom->numVerts * sizeof(Vec);

        memcpy(geom->verts.f32, geom->tex[6].data, size);
        DCStoreRangeNoSync(geom->verts.f32, size);
    }
}

void DrawDeformableObjsWithoutVtxAlpha(void) {
    s32 i;
    Scene* scene = DeformableGeometryQvStruct.scenePtr;

    GXLoadPosMtxImm(CurViewMtx, GX_PNMTX0);
    for (i = 0; i < scene->numObjects; i++) {
        s8* visible = DeformableObjVisibleForPlayer[PlayerWindowToRender];

        if (visible[i] && !DeformableObjHasVtxAlpha[i]) {
            DrawQvMeshObject(&DeformableGeometryQvStruct, i);
        }
    }
}

void DrawDeformableObjsWithVtxAlpha(void) {
    s32 i;
    Scene* scene = DeformableGeometryQvStruct.scenePtr;

    GXLoadPosMtxImm(CurViewMtx, GX_PNMTX0);
    for (i = 0; i < scene->numObjects; i++) {
        s8* visible = DeformableObjVisibleForPlayer[PlayerWindowToRender];

        if (visible[i] && DeformableObjHasVtxAlpha[i]) {
            DrawQvMeshObject(&DeformableGeometryQvStruct, i);
        }
    }
}

s16 IsGeomOutsideWavePatch(GeomStruct* geom, WavePatch* patch) {
    if (geom->aabb.maxX < patch->minX || geom->aabb.maxZ < patch->minZ) {
        return 1;
    }
    if (geom->aabb.minX > patch->maxX || geom->aabb.minZ > patch->maxZ) {
        return 1;
    }
    return 0;
}

s16 IsPointInsideRect(f32 x, f32 z, f32 minX, f32 minZ, f32 maxX, f32 maxZ) {
    if (x < minX || x > maxX) {
        return 0;
    }
    if (z < minZ || z > maxZ) {
        return 0;
    }
    return 1;
}

// TODO: the original .sdata2 has the unsigned int-to-float constant (used only by DrawRaceRankIndicators)
// here, between the constants of UpdateDeformableObjVertHeights and InitBuoyArrows: maybe a function that the
// linker stripped.
void InitBuoyArrows(void) {
    s16 i;

    for (i = 0; i < 4; i++) {
        HideBuoyArrowsPerPlayer[i] = 0;
    }
    BuoyArrowHeight = 50.0f + BuoySmthSizePerCourse2[0][CourseId];
    lbl_806914BC = BuoyArrowHeight - 50.0f;
}

void InitBuoyArrowTextures(void) {
    u16 i;
    u16 num;

    lbl_806914A4 = (TEXPalettePtr)BuoyArrowTexPalette;
    UnpackTexPalette(lbl_806914A4);
    num = lbl_806914A4->numDescriptors;
    if (lbl_806914A8 != NULL) {
        OSFreeToHeap(__OSCurrHeap, lbl_806914A8);
        lbl_806914A8 = NULL;
    }
    lbl_806914A8 = OSAllocFromHeap(__OSCurrHeap, num * sizeof(GXTexObj));
    for (i = 0; i < num; i++) {
        TEXDescriptorPtr desc;

        TEXGetGXTexObjFromPalette(lbl_806914A4, &lbl_806914A8[i], i);
        desc = TEXGet(lbl_806914A4, i);
        desc->textureHeader->wrapS = GX_CLAMP;
        desc->textureHeader->wrapT = GX_CLAMP;
    }
}

// TODO: the original frame is 0x18 bytes bigger and keeps pointers into `visible` in registers.
void PrepareRedYellowBuoyArrows(void) {
    Buoy* buoys = TrackBuoyArray;
    Camera* cam = &Cameras[PlayerWindowToRender];
    RaceContext* ctx = &RaceContexts[PlayerWindowToRender];
    Mtx m;
    s16 i;
    s16 visible[3];
    s16 idx[3];

    if (PlayerWindowToRender == 0 && !(GameStateNonPausedFrameCounter & 7)) {
        lbl_806914AC ^= 1;
    }
    HideBuoyArrowsPerPlayer[PlayerWindowToRender] = 0;
    if (ctx->raceFinished || ctx->currentLapForBuoys != ctx->currentLap) {
        HideBuoyArrowsPerPlayer[PlayerWindowToRender] = 1;
        return;
    }
    if (ctx->nextLapProgress == StartFinishBuoyIndex && !ctx->buoyCrossArmed) {
        HideBuoyArrowsPerPlayer[PlayerWindowToRender] = 1;
        return;
    }

    visible[0] = 1;
    visible[1] = 1;
    visible[2] = 1;
    idx[0] = ctx->nextBuoy;
    if (idx[0] == StartFinishBuoyIndex) {
        if (ctx->currentLap >= NumLaps) {
            visible[0] = 0;
            visible[1] = 0;
            visible[2] = 0;
        } else {
            ctx->nextBuoy++;
            idx[0]++;
        }
    }
    for (i = 1; i < 3; i++) {
        idx[i] = idx[i - 1] + 1;
        if (visible[i - 1] == 0 || idx[i - 1] == 0) {
            idx[i] = 0;
            visible[i] = 0;
            continue;
        }
        if (idx[i] >= NumBuoys) {
            if (ctx->currentLap >= NumLaps) {
                idx[i] = 0;
                visible[i] = 0;
                continue;
            }
            idx[i] = 1;
        }
        if (!BuoyVisible[PlayerWindowToRender][idx[i]]) {
            visible[i] = 0;
        }
    }

    if (buoys[idx[0]].isLine == 0 && visible[0]) {
        Buoy* buoy = &buoys[idx[0]];
        f32 x = buoy->position.x;
        f32 y = BuoyArrowHeight + buoy->position.y;
        f32 z = buoy->position.z;
        f32 dx = cam->camPos.x - x;
        f32 dy = cam->camPos.y - y;
        f32 dz = cam->camPos.z - z;
        f32 dist = sqrtf(dx * dx + dy * dy + dz * dz);
        f32 scale;

        if (dist > 2500.0f) {
            scale = dist / 2500.0f;
        } else if (dist < 750.0f) {
            // Close up, the arrow shrinks and comes down towards the buoy
            scale = dist / 750.0f;
            y -= (1.0f - scale) * (BuoyArrowHeight - lbl_806914BC);
        } else {
            scale = 1.0f;
        }
        if (0.0f != dx || 0.0f != dz) {
            MTXLookAt2(BuoyArrowMtx[PlayerWindowToRender][0], dx, dy, dz, 0.0f, 1.0f, 0.0f, x, y, z);
        } else {
            MTXLookAt2(BuoyArrowMtx[PlayerWindowToRender][0], dx, dy, dz, 0.0f, 0.0f, 1.0f, x, y, z);
        }
        PSMTXConcat(CurViewMtx, BuoyArrowMtx[PlayerWindowToRender][0], m);
        BuoyArrowMtx[PlayerWindowToRender][0][0][0] = m[0][0] * scale;
        BuoyArrowMtx[PlayerWindowToRender][0][0][1] = m[0][1] * scale;
        BuoyArrowMtx[PlayerWindowToRender][0][0][2] = m[0][2] * scale;
        BuoyArrowMtx[PlayerWindowToRender][0][0][3] = m[0][3];
        BuoyArrowMtx[PlayerWindowToRender][0][1][0] = m[1][0] * scale;
        BuoyArrowMtx[PlayerWindowToRender][0][1][1] = m[1][1] * scale;
        BuoyArrowMtx[PlayerWindowToRender][0][1][2] = m[1][2] * scale;
        BuoyArrowMtx[PlayerWindowToRender][0][1][3] = m[1][3];
        BuoyArrowMtx[PlayerWindowToRender][0][2][0] = m[2][0] * scale;
        BuoyArrowMtx[PlayerWindowToRender][0][2][1] = m[2][1] * scale;
        BuoyArrowMtx[PlayerWindowToRender][0][2][2] = m[2][2] * scale;
        BuoyArrowMtx[PlayerWindowToRender][0][2][3] = m[2][3];
    }

    for (i = 1; i < 3; i++) {
        if (buoys[idx[i]].isLine == 0 && visible[i]) {
            Buoy* buoy = &buoys[idx[i]];
            f32 x = buoy->position.x;
            f32 y = BuoyArrowHeight + buoy->position.y;
            f32 z = buoy->position.z;
            f32 dx = cam->camPos.x - x;
            f32 dy = cam->camPos.y - y;
            f32 dz = cam->camPos.z - z;

            if (0.0f != dx || 0.0f != dz) {
                MTXLookAt2(m, dx, dy, dz, 0.0f, 1.0f, 0.0f, x, y, z);
            } else {
                MTXLookAt2(m, dx, dy, dz, 0.0f, 0.0f, 1.0f, x, y, z);
            }
            PSMTXConcat(CurViewMtx, m, BuoyArrowMtx[PlayerWindowToRender][i]);
        }
    }

    BuoyArrowVisible[PlayerWindowToRender][0] = visible[0];
    BuoyArrowBuoyIdx[PlayerWindowToRender][0] = idx[0];
    BuoyArrowVisible[PlayerWindowToRender][1] = visible[1];
    BuoyArrowBuoyIdx[PlayerWindowToRender][1] = idx[1];
    BuoyArrowVisible[PlayerWindowToRender][2] = visible[2];
    BuoyArrowBuoyIdx[PlayerWindowToRender][2] = idx[2];
}

static inline void DrawArrowQuad(void) {
    GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 4);
    GXPosition1x16(0);
    GXTexCoord1x16(0);
    GXPosition1x16(1);
    GXTexCoord1x16(1);
    GXPosition1x16(2);
    GXTexCoord1x16(2);
    GXPosition1x16(3);
    GXTexCoord1x16(3);
}

// TODO: the first arrow's isLine is read from TrackBuoyArray directly in the original, its type through
// the local.
// TODO: 4 lines left, in the loop: the original folds the field into the index (addi r0, off, 0xce;
// lhax r0, buoys, r0) where ours CSEs &buoys[idx]. TrackBuoyArray in the loop, s32 i, !isLine, the
// operands of && swapped and rewrite_search changed nothing or made it worse.
void DrawBuoyArrows(void) {
    GXColor black = {0, 0, 0, 0xFF};
    Buoy* buoys;
    s16 i;

    if (HideBuoyArrowsPerPlayer[PlayerWindowToRender] != 0) {
        return;
    }
    buoys = TrackBuoyArray;
    GXSetFog(GX_FOG_NONE, 0.0f, 0.0f, Cameras[PlayerWindowToRender].nearZ, Cameras[PlayerWindowToRender].farZ, black);
    GXClearVtxDesc();
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
    GXSetArray(GX_VA_POS, BuoyArrowVerts, sizeof(BuoyArrowVerts[0]));
    GXSetVtxDesc(GX_VA_POS, GX_INDEX16);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
    GXSetArray(GX_VA_TEX0, BuoyArrowTexCoords, sizeof(BuoyArrowTexCoords[0]));
    GXSetVtxDesc(GX_VA_TEX0, GX_INDEX16);
    GXSetNumTexGens(1);
    GXSetNumChans(1);
    GXSetNumTevStages(1);
    GXSetTevOp(GX_TEVSTAGE0, GX_REPLACE);
    GXSetChanCtrl(GX_COLOR0A0, GX_DISABLE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    GXSetZCompLoc(GX_FALSE);
    GXSetAlphaCompare(GX_GREATER, 0x80, GX_AOP_AND, GX_GREATER, 0x80);

    if (buoys[BuoyArrowBuoyIdx[PlayerWindowToRender][0]].isLine == 0 && BuoyArrowVisible[PlayerWindowToRender][0]) {
        if (buoys[BuoyArrowBuoyIdx[PlayerWindowToRender][0]].type == RED_BUOY) {
            GXLoadTexObj(&lbl_806914A8[lbl_806914AC + 2], GX_TEXMAP0);
        } else {
            GXLoadTexObj(&lbl_806914A8[lbl_806914AC], GX_TEXMAP0);
        }
        GXLoadPosMtxImm(BuoyArrowMtx[PlayerWindowToRender][0], GX_PNMTX0);
        DrawArrowQuad();
    }
    for (i = 1; i < 3; i++) {
        if (buoys[BuoyArrowBuoyIdx[PlayerWindowToRender][i]].isLine == 0 && BuoyArrowVisible[PlayerWindowToRender][i]) {
            if (buoys[BuoyArrowBuoyIdx[PlayerWindowToRender][i]].type == RED_BUOY) {
                GXLoadTexObj(&lbl_806914A8[3], GX_TEXMAP0);
            } else {
                GXLoadTexObj(&lbl_806914A8[1], GX_TEXMAP0);
            }
            GXLoadPosMtxImm(BuoyArrowMtx[PlayerWindowToRender][i], GX_PNMTX0);
            DrawArrowQuad();
        }
    }
    GXSetChanCtrl(GX_COLOR0, GX_ENABLE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetZCompLoc(GX_TRUE);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetFog(CurWeatherParams->fogType, lbl_80691BCC, lbl_80691BC8, Cameras[PlayerWindowToRender].nearZ,
             Cameras[PlayerWindowToRender].farZ, lbl_80690BA0);
}

void InitRankIndicatorTextures(void) {
    u16 i;
    u16 num;

    lbl_806914C4 = (TEXPalettePtr)RankIndicatorTexPalette;
    UnpackTexPalette(lbl_806914C4);
    num = lbl_806914C4->numDescriptors;
    if (lbl_806914C8 != NULL) {
        OSFreeToHeap(__OSCurrHeap, lbl_806914C8);
        lbl_806914C8 = NULL;
    }
    lbl_806914C8 = OSAllocFromHeap(__OSCurrHeap, num * sizeof(GXTexObj));
    for (i = 0; i < num; i++) {
        TEXDescriptorPtr desc;

        TEXGetGXTexObjFromPalette(lbl_806914C4, &lbl_806914C8[i], i);
        desc = TEXGet(lbl_806914C4, i);
        desc->textureHeader->wrapS = GX_CLAMP;
        desc->textureHeader->wrapT = GX_CLAMP;
    }
}

void InitRacerAheadIndicator(void) {
    memset(RankIndicatorVisible, 0, sizeof(RankIndicatorVisible));
    memset(RacerAheadFrames, 0, sizeof(RacerAheadFrames));
    lbl_806914CC.r = 0xFF;
    lbl_806914CC.g = 0;
    lbl_806914CC.b = 0;
    lbl_806914CC.a = 0;
}

// Picks the racer just ahead of the player, among those in view, and shows their rank above them.
// TODO: 20 lines left. The frame is 8 bytes too big (inView at 0x54, the original's at 0x4c):
// splitting the sqrtf initializers, the ternary as an if, and no `cam` pointer didn't change it.
// The 3D distances put ey and ez in swapped float registers, and `i = 0` is scheduled after `best = -1`.
void PrepareRacerAheadIndicator(void) {
    s32 inView[MAX_RACERS];
    s32 i;
    s32 best;
    s32 bestRank;

    for (i = 0; i < NumCharactersInRace; i++) {
        RankIndicatorVisible[PlayerWindowToRender][i] = 0;
        inView[i] = 0;
        if (PlayerWindowToRender != i && RaceContexts[i].rank <= RaceContexts[PlayerWindowToRender].rank
            && !RaceContexts[i].raceFinished && !RaceContexts[i].retireStatus) {
            f32 dx = JetSkis[i].position.x - Cameras[PlayerWindowToRender].camPos.x;
            f32 dz = JetSkis[i].position.z - Cameras[PlayerWindowToRender].camPos.z;
            f32 dist = sqrtf(dx * dx + dz * dz);
            f32 dot;

            if (dist > 0.0f) {
                dx /= dist;
                dz /= dist;
            }
            dot = dx * Cameras[PlayerWindowToRender].field13_0x70 + dz * Cameras[PlayerWindowToRender].field14_0x74;
            if (dist < 2048.0f && dot > 0.7f) {
                inView[i] = 1;
            }
            if (inView[i]) {
                if (RacerAheadFrames[PlayerWindowToRender][i] < 0x1FF) {
                    RacerAheadFrames[PlayerWindowToRender][i]++;
                } else {
                    f32 ex = Cameras[PlayerWindowToRender].camPos.x - JetSkis[i].position.x;
                    f32 ey = Cameras[PlayerWindowToRender].camPos.y - JetSkis[i].position.y;
                    f32 ez = Cameras[PlayerWindowToRender].camPos.z - JetSkis[i].position.z;
                    f32 d = sqrtf(ex * ex + ey * ey + ez * ez);

                    RacerAheadFrames[PlayerWindowToRender][i] = d >= 1024.0f ? 0 : RacerAheadFrames[PlayerWindowToRender][i];
                }
            } else {
                RacerAheadFrames[PlayerWindowToRender][i] = 0;
            }
        }
    }

    best = -1;
    bestRank = -1;
    for (i = 0; i < NumCharactersInRace; i++) {
        if (inView[i] && RaceContexts[i].rank > bestRank) {
            bestRank = RaceContexts[i].rank;
            best = i;
        }
    }
    if (best == -1) {
        return;
    }
    if (RacerAheadFrames[PlayerWindowToRender][best] >= 120) {
        s32 secondRank;
        s32 second;

        second = -1;
        secondRank = -1;
        for (i = 0; i < NumCharactersInRace; i++) {
            if (inView[i] && RaceContexts[i].rank < bestRank && RaceContexts[i].rank > secondRank) {
                secondRank = RaceContexts[i].rank;
                second = i;
            }
        }
        if (second == -1) {
            return;
        }
        best = second;
    }
    {
        f32 dx = Cameras[PlayerWindowToRender].camPos.x - JetSkis[best].position.x;
        f32 dy = Cameras[PlayerWindowToRender].camPos.y - JetSkis[best].position.y;
        f32 dz = Cameras[PlayerWindowToRender].camPos.z - JetSkis[best].position.z;
        f32 dist = sqrtf(dx * dx + dy * dy + dz * dz);
        Camera* cam;
        f32 scale;
        f32 fwdX;
        f32 fwdY;
        f32 fwdZ;
        f32 upX;
        f32 upY;
        f32 upZ;
        Mtx m;

        if (dist < 1024.0f) {
            RacerAheadFrames[PlayerWindowToRender][best] = 0xFF;
            return;
        }
        RankIndicatorVisible[PlayerWindowToRender][best] = 1;
        cam = &Cameras[PlayerWindowToRender];
        scale = dist / 128;
        fwdX = -cam->camForward.x;
        fwdY = -cam->camForward.y;
        fwdZ = -cam->camForward.z;
        if (0.0f != fwdX || 0.0f != fwdZ) {
            upX = 0.0f;
            upY = 1.0f;
            upZ = 0.0f;
        } else {
            upX = 0.0f;
            upY = 0.0f;
            upZ = 1.0f;
        }
        MTXLookAt2(RankIndicatorMtx[PlayerWindowToRender][best], fwdX, fwdY, fwdZ, upX, upY, upZ,
                   JetSkis[best].position.x, dist / 32 + (56.0f + JetSkis[best].position.y),
                   JetSkis[best].position.z);
        PSMTXConcat(CurViewMtx, RankIndicatorMtx[PlayerWindowToRender][best], m);
        RankIndicatorMtx[PlayerWindowToRender][best][0][0] = m[0][0] * scale;
        RankIndicatorMtx[PlayerWindowToRender][best][0][1] = m[0][1] * scale;
        RankIndicatorMtx[PlayerWindowToRender][best][0][2] = m[0][2] * scale;
        RankIndicatorMtx[PlayerWindowToRender][best][0][3] = m[0][3];
        RankIndicatorMtx[PlayerWindowToRender][best][1][0] = m[1][0] * scale;
        RankIndicatorMtx[PlayerWindowToRender][best][1][1] = m[1][1] * scale;
        RankIndicatorMtx[PlayerWindowToRender][best][1][2] = m[1][2] * scale;
        RankIndicatorMtx[PlayerWindowToRender][best][1][3] = m[1][3];
        RankIndicatorMtx[PlayerWindowToRender][best][2][0] = m[2][0] * scale;
        RankIndicatorMtx[PlayerWindowToRender][best][2][1] = m[2][1] * scale;
        RankIndicatorMtx[PlayerWindowToRender][best][2][2] = m[2][2] * scale;
        RankIndicatorMtx[PlayerWindowToRender][best][2][3] = m[2][3];
    }
}

void DrawRaceRankIndicators(void) {
    s16 i;

    if (PlayerWindowToRender == 0) {
        f32 t = (3 - lbl_806914C2) / 3.0f;
        f32 u = 1.0f - t;

        lbl_806914CC.r = t * RankIndicatorColors[lbl_806914C0].r + u * RankIndicatorColors[lbl_806914C0 + 1].r;
        lbl_806914CC.g = t * RankIndicatorColors[lbl_806914C0].g + u * RankIndicatorColors[lbl_806914C0 + 1].g;
        lbl_806914CC.b = t * RankIndicatorColors[lbl_806914C0].b + u * RankIndicatorColors[lbl_806914C0 + 1].b;
        lbl_806914CC.a = 0;
        if (TransitionStateMaybe == -1) {
            if (++lbl_806914C2 >= 3) {
                lbl_806914C2 = 0;
                lbl_806914C0 = ++lbl_806914C0 & 3;
            }
        }
    }
    if (RaceContexts[PlayerWindowToRender].retireStatus) {
        return;
    }
    GXClearVtxDesc();
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
    GXSetArray(GX_VA_POS, RankIndicatorVerts, sizeof(RankIndicatorVerts[0]));
    GXSetVtxDesc(GX_VA_POS, GX_INDEX16);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
    GXSetArray(GX_VA_TEX0, RankIndicatorTexCoords, sizeof(RankIndicatorTexCoords[0]));
    GXSetVtxDesc(GX_VA_TEX0, GX_INDEX16);
    GXSetNumTexGens(1);
    GXSetNumTevStages(1);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetChanCtrl(GX_COLOR0, GX_DISABLE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanMatColor(GX_COLOR0, lbl_806914CC);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
    GXSetZCompLoc(GX_FALSE);
    GXSetAlphaCompare(GX_GREATER, 0x80, GX_AOP_AND, GX_GREATER, 0x80);
    for (i = 0; i < NumCharactersInRace; i++) {
        if (RankIndicatorVisible[PlayerWindowToRender][i]) {
            GXLoadPosMtxImm(RankIndicatorMtx[PlayerWindowToRender][i], GX_PNMTX0);
            GXLoadTexObj(&lbl_806914C8[RaceContexts[i].rank], GX_TEXMAP0);
            GXBegin(GX_QUADS, GX_VTXFMT0, 4);
            GXPosition1x16(0);
            GXTexCoord1x16(0);
            GXPosition1x16(1);
            GXTexCoord1x16(1);
            GXPosition1x16(2);
            GXTexCoord1x16(2);
            GXPosition1x16(3);
            GXTexCoord1x16(3);
        }
    }
    GXSetZCompLoc(GX_TRUE);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
}
