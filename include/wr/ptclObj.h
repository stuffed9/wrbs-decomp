#ifndef WR_PTCLOBJ_H
#define WR_PTCLOBJ_H

// Functions of ptclObj.c.

#include <dolphin.h>
#include <wr/scene.h>

typedef struct Ptcl {
    Vec position;
    GXColor cornerColors[4]; // 0x0C: CLR0 array, one per quad corner
    f32 scaleX;              // 0x1C
    f32 scaleY;              // 0x20
    s16 materialIdx;         // 0x24
    s16 flags;               // 0x26: bit 0 = hidden
} Ptcl;

typedef struct PtclObj {
    u32 type; // same as GeomStruct.type; kind 4
    Vec position; // 0x4: 0 in the files
    void* setupDL; // 0x10
    u32 unk14; // 0x14
    u32 unk18; // 0x18
    u32 unk1C; // 0x1C
    Vec scaleMaybe; // 0x20: (1,1,1) in the files
    AABB3 aabb; // 0x2C
    Ptcl* particles; // 0x44
    s32 numParticles;
} PtclObj;

s32 PtclObjInit(PtclObj* obj, void* scene);
void DrawPtclObj(PtclObj* obj, Mtx viewMtx);

#endif // WR_PTCLOBJ_H
