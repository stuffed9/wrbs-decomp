#ifndef WR_WRBUOY_H
#define WR_WRBUOY_H

// Functions of wrBuoy.c.

#include <dolphin.h>

typedef struct Buoy Buoy;
typedef struct GeomStruct GeomStruct;
typedef struct WavePatch WavePatch;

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

#endif // WR_WRBUOY_H
