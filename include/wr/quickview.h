#ifndef WR_QUICKVIEW_H
#define WR_QUICKVIEW_H

// QuickView: loads and draws scenes (models) made of GeomStruct objects, with their texture palette.
// The functions are in quickView.c.

#include <dolphin.h>
#include <charPipeline/texPalette.h>
#include <wr/qvstruct.h>
#include <wr/scene.h>

extern GXTexCoordID TexCoordIds[8];
extern GXTexMtx TexMtxIds[8];
extern GXTexGenSrc TexGenSrcTable[8];
extern GXTexMapID TexMapIds[8];
// Declared without a size: these 8-byte tables are in .data, not .sdata
extern GXAttrType VtxIndexTypes[];
extern GXAttr VtxClrAttrs[];
extern GXAttr TexAttrIds[8];

// Values of QvLoadMode. The names are deductions from what binView.c and editMesh.c do with them.
#define QV_MODE_FIXED_TEXGENS 1
#define QV_MODE_WATER_CLIP 2
#define QV_MODE_TWO_SETUP_DLS 3
#define QV_MODE_WATER_CLIP_NO_BAKE 4
#define QV_MODE_JETSKI 5
#define QV_MODE_KEEP_STATE 7

extern s32 QvLoadMode;

// editMesh.c
s32 EditMeshInit(GeomStruct* obj, void* base);
s32 EditMeshMakeObjSetupDL(Scene* scene, BinObj* binObj, DisplayList** recordP, DisplayList* recordsEnd, u8** dlP, u8* limit);
s32 GetSetupDLSizeForObject(Scene* scene, BinObj* binObj);

// binView.c
void SetMaterialRenderState(s32 idx);
void SetMaterialTevStages(s32 idx, s32 time);
void SetMaterialTextures(s32 idx, s32 time);

s32 QvInitDynamicNODVDLOAD(QvStruct* qv);
void UnpackTexPalette(TEXPalettePtr pal);
void QvLoadTexture(s32 id, s32 texMap, u32 arg2, u32 wrapFlags, s32 lodBias);
void DrawQvObject(QvStruct* qv, s32 idx);
void DrawQvMeshObject(QvStruct* qv, s32 idx);
void DrawQvMeshObjectReflectionVariant(QvStruct* qv, s32 idx);
void DrawQvObjectRange(QvStruct* qv, s32 first, s32 last);

typedef struct QvStruct QvStruct;
void FreeQvStruct(QvStruct* qv);

extern TEXPalettePtr CurTexPalette;

#endif // WR_QUICKVIEW_H
