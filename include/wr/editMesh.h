#ifndef WR_EDITMESH_H
#define WR_EDITMESH_H

// Functions of editMesh.c.

#include <dolphin.h>

typedef struct BinObj BinObj;
typedef struct GeomStruct GeomStruct;

void DrawQvGeomSubMeshes(BinObj* binObj, s32 first, s32 count, s32 setupDLCount);
void DrawQvGeomSubMeshRangeSorted(BinObj* binObj, s32 first, s32 count);
void SetEditMeshVtxAttrFmts(GeomStruct* obj);
void SetEditMeshVtxArrays(GeomStruct* obj);
void SetupSubMeshVtxDesc(GeomStruct* obj, s32 idx);
void SetSubMeshVtxDescFmtAndArrays(GeomStruct* obj, s32 idx);

#endif // WR_EDITMESH_H
