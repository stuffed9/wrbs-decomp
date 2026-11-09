#ifndef WR_WRCOURSECULL_H
#define WR_WRCOURSECULL_H

// Functions of wrCourseCull.c.

#include <dolphin.h>

typedef struct Camera Camera;
typedef struct GeomStruct GeomStruct;

s16 CheckCullGridCellMaybe(s32 x, s32 z, u8 level);
s32 IsCullCellInFrustum(s32 player, s32 x, s32 z, s32 useObjectBounds);
s32 IsLineOccludedByCullWalls(Camera* cam, f32 x, f32 z);
s32 IsPointCulledForPlayer_XZ(s16 player, f32 x, f32 z);
s32 IsPointCulledForPlayer_XYZ(s16 player, f32 x, f32 y, f32 z);
s32 IsPointBehindCamera(s16 player, f32 x, f32 z);
s32 IsPointCulledForPlayer_XZNoFacing(s16 player, f32 x, f32 z);
s32 IsPointCulledForPlayer_XYZNoFacing(s16 player, f32 x, f32 y, f32 z);
s32 AreBothPointsCulledForPlayer(s16 player, f32 x0, f32 z0, f32 x1, f32 z1);
s32 AreAllBoxCornersCulledForPlayer(s16 player, GeomStruct* obj, Mtx mtx);
s32 AreFourPointsInHiddenCells(s16 player, Vec* a, Vec* b, Vec* c, Vec* d);

#endif // WR_WRCOURSECULL_H
