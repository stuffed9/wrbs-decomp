#ifndef WR_WRBUOY_H
#define WR_WRBUOY_H

// Functions of wrBuoy.c.

#include <dolphin.h>
#include <wr/breakable.h>
#include <wr/buoy.h>
#include <wr/coursecollision.h>
#include <wr/qvstruct.h>

typedef struct Buoy Buoy;
typedef struct GeomStruct GeomStruct;
typedef struct WavePatch WavePatch;

// A line across the course that a racer has to cross: one per track buoy, plus extra ones per course
// and weather.
typedef struct ProgressGate {
    f32 x;
    f32 z;
    f32 dirX;
    f32 dirZ;
} ProgressGate;

void InitBuoysAndCourseObjects(void);
void LinkBreakablesToWaveZones(void);
void LoadRaceBuoysFromBuiltinTables(void);
void BuildTrackBuoyArray(void);
void BuildProgressGates(void);
void UpdateCourseObjects(void);
void PrepareManyObjects(void);
void UpdateBuoys(void);
void PrepareBuoys(void);
void UpdateBuoyLinePointsPhysics(Buoy* buoy);
void UpdateBreakables(void);
void PrepareBreakables(void);
void UpdateCourseOutBuoys(void);
void PrepareCourseOutBuoys(void);
void DrawCourseObjects(void);
void DrawBuoyObjects(void);
void DrawStaticBreakableGeometry(void);
void DrawCourseOutBuoys(void);
void CheckPlayerStuntRings(s16 player);
void CheckPlayerTurboRings(s16 player);
s16 CountPlayersInBitmask(s16 mask);
void InitDeformableObjects(void);
void FreeDeformableObjects(void);
void UpdateDeformableObjVertHeights(void);
void CommitDeformableObjVerts(void);
void DrawDeformableObjsWithoutVtxAlpha(void);
void DrawDeformableObjsWithVtxAlpha(void);
s16 IsGeomOutsideWavePatch(GeomStruct* geom, WavePatch* patch);
s16 IsPointInsideRect(f32 x, f32 z, f32 minX, f32 minZ, f32 maxX, f32 maxZ);
void InitBuoyArrows(void);
void InitBuoyArrowTextures(void);
void PrepareRedYellowBuoyArrows(void);
void DrawBuoyArrows(void);
void InitRankIndicatorTextures(void);
void InitRacerAheadIndicator(void);
void PrepareRacerAheadIndicator(void);
void DrawRaceRankIndicators(void);

extern WorldOBB WorldOBBs[];
extern s8 BreakableToWaveZoneIdx[];
extern Breakable BreakableArray[];
extern Buoy RacingLineLap1BuoyArray[];
extern Buoy RacingLineLap2BuoyArray[];
extern Buoy RacingLineLap3BuoyArray[];
extern Buoy TrackBuoyArray[];
extern WorldOBB BuoyOBBs[];
extern ProgressGate ProgressGates[68];
extern QvStruct DeformableGeometryQvStruct;
extern CourseOutBuoy CourseOutBuoys[];
extern s16 VersusStuntMode; // 3 in a versus stunt match, else 0
extern s16 IsStuntMode;
extern s16 IsPractice;
extern s16 IsDrawingReflection;
extern s16 DeformableObjsAllocated; // set by InitDeformableObjects and never cleared
extern f32 CourseOutBuoyRadius;
extern f32 BuoyHeight;
extern f32 BuoyRadius;
extern s16 NumBuoyOBBs;
extern s16 NumWorldOBBs;
extern s16 NumCourseOutBuoys;
extern s16 NumBreakables;
extern s16 NumStuntRings;
extern s16 Type5BuoyIndex;
extern s16 StartFinishBuoyIndex;
extern s16 NumProgressGates;
extern s16 NumBuoys;
extern s16 RacingLineLap3NumBuoys;
extern s16 RacingLineLap2NumBuoys;
extern s16 RacingLineLap1NumBuoys;

#endif // WR_WRBUOY_H
