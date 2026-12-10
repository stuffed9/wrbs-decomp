#ifndef WR_WRCOURSECULL_H
#define WR_WRCOURSECULL_H

// Functions of wrCourseCull.c.

#include <dolphin.h>
#include <wr/course.h>

typedef struct Camera Camera;
typedef struct GeomStruct GeomStruct;

s16 CheckCullGridCellMaybe(s32 x, s32 z, u8 level);
s32 IsCullCellInFrustum(s32 player, s32 x, s32 z, s32 useObjectBounds);
s16 IsLineOccludedByCullWalls(Camera* cam, f32 x, f32 z);
s16 IsPointCulledForPlayer_XZ(s16 player, f32 x, f32 z);
s16 IsPointCulledForPlayer_XYZ(s16 player, f32 x, f32 y, f32 z);
s16 IsPointBehindCamera(s16 player, f32 x, f32 z);
s16 IsPointCulledForPlayer_XZNoFacing(s16 player, f32 x, f32 z);
s16 IsPointCulledForPlayer_XYZNoFacing(s16 player, f32 x, f32 y, f32 z);
s16 AreBothPointsCulledForPlayer(s16 player, f32 x0, f32 z0, f32 x1, f32 z1);
s16 AreAllBoxCornersCulledForPlayer(s16 player, GeomStruct* obj, Mtx mtx);
s16 AreFourPointsInHiddenCells(s16 player, Vec* a, Vec* b, Vec* c, Vec* d);

extern f32 CullWallMaxCamYPerCourse[10];
extern VisibleCells VisibleCellGrid_Reflection[5];

#endif // WR_WRCOURSECULL_H
