#ifndef WR_SCENE_H
#define WR_SCENE_H

#include <dolphin.h>
#include <wr/qvstruct.h>

// The model data of a QvStruct. Written by hand from Ghidra's Scene and GeomStruct: only the fields that
// decompiled code uses have their real type.

typedef struct DisplayList {
    u8 unk0[0x8];
    void* data; // 0x8
    u32 size; // 0xC
} DisplayList;

typedef struct SubMesh {
    DisplayList* dl; // 0x0: indexed-primitive display list, or this when dlSize32 == -1
    s16 dlSize32; // 0x4: display list size in 32-byte units
    s16 materialIdx; // 0x6: <0 = none
    u32 vtxFormat; // 0x8
} SubMesh;

typedef struct GeomStruct {
    s32 type; // 0x0: bits 0-3: kind (0 = mesh, 4 = particle object); bits 4-7 must be 0
    u8 unk4[0x46 - 0x4];
    u16 numSubMeshes; // 0x46
    u32 numVerts; // 0x48
    void* verts; // 0x4C: Vec, or s16 triples if type bit 8 is set
    u32 numNormals; // 0x50
    Vec* nrm; // 0x54
    u8 unk58[0xB0 - 0x58];
    SubMesh subMeshes[1]; // 0xB0: numSubMeshes entries
} GeomStruct;

struct Scene {
    u16 numColors; // 0x0
    u16 numTextureRefs; // 0x2
    u16 numUVTransforms; // 0x4
    u16 numMaterials; // 0x6
    u16 numObjects; // 0x8
    u8 unkA[0xC - 0xA];
    GXColor* colorArray; // 0xC
    u32* textureRefArray; // 0x10
    void* uvTransformArray; // 0x14
    void** materialArray; // 0x18
    GeomStruct** objectPtrArray; // 0x1C
};

#endif // WR_SCENE_H
