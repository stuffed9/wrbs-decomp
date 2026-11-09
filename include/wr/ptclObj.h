#ifndef WR_PTCLOBJ_H
#define WR_PTCLOBJ_H

// Functions of ptclObj.c.

#include <dolphin.h>

typedef struct PtclObj PtclObj;

s32 PtclObjInit(PtclObj* obj, void* scene);
void DrawPtclObj(PtclObj* obj, Mtx viewMtx);

#endif // WR_PTCLOBJ_H
