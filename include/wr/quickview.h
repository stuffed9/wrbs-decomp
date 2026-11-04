#ifndef WR_QUICKVIEW_H
#define WR_QUICKVIEW_H

// QuickView: loads and draws scenes (models) made of GeomStruct objects, with their texture palette.
// The functions are in quickView.c.

#include <dolphin.h>
#include <charPipeline/texPalette.h>
#include <wr/qvstruct.h>

s32 QvInitDynamicNODVDLOAD(QvStruct* qv);
void UnpackTexPalette(TEXPalettePtr pal);
void QvLoadTexture(s32 id, s32 texMap, u32 arg2, u32 wrapFlags, s32 lodBias);
void DrawQvObject(QvStruct* qv, s32 idx);
void DrawQvMeshObject(QvStruct* qv, s32 idx);
void DrawQvMeshObjectReflectionVariant(QvStruct* qv, s32 idx);
void DrawQvObjectRange(QvStruct* qv, s32 first, s32 last);

#endif // WR_QUICKVIEW_H
