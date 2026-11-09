#ifndef WR_WRBUOY_H
#define WR_WRBUOY_H

// Functions of wrBuoy.c.

#include <dolphin.h>

// Not decompiled yet: these signatures come from their callers.
void InitBuoysAndCourseObjects(void);
void LoadRaceBuoysFromBuiltinTables(void);
void UpdateCourseObjects(void);
void PrepareManyObjects(void);
void DrawCourseObjects(void);
void InitDeformableObjects(void);
void FreeDeformableObjects(void);
void UpdateDeformableObjVertHeights(void);
void CommitDeformableObjVerts(void);
void DrawDeformableObjsWithoutVtxAlpha(void);
void DrawDeformableObjsWithVtxAlpha(void);

#endif // WR_WRBUOY_H
