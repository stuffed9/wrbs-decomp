#ifndef WR_SCENE_H
#define WR_SCENE_H

#include <dolphin.h>
#include <wr/qvstruct.h>

// The model data of a QvStruct. Written by hand from Ghidra's Scene and GeomStruct, because the generator
// doesn't handle unions.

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

typedef struct AABB3 {
    f32 minX;
    f32 minY;
    f32 minZ;
    f32 maxX;
    f32 maxY;
    f32 maxZ;
} AABB3;

typedef union VtxPosArray {
    Vec* f32;
    S16Vec* s16;
} VtxPosArray;

// One vertex attribute array of a mesh
typedef struct VtxArray {
    u32 count;
    void* data;
} VtxArray;

typedef struct GeomStruct {
    s32 type; // 0x0: bits 0-3: kind (0 = mesh, 4 = particle object); bits 4-7 must be 0
    Vec position; // 0x4
    void* setupDL; // 0x10
    u32 setupDLSize; // 0x14: used & 0xFFFF
    u32 unk18; // 0x18
    u32 unk1C; // 0x1C
    Vec scaleMaybe; // 0x20
    AABB3 aabb; // 0x2C
    u16 texAnimTimer; // 0x44
    u16 numSubMeshes; // 0x46
    u32 numVerts; // 0x48
    VtxPosArray verts; // 0x4C: .f32 if type bit 8 is clear, .s16 if it is set
    VtxArray nrm; // 0x50
    VtxArray nbt; // 0x58
    u32 clr0Count; // 0x60
    GXColor* clr0; // 0x64
    u32 clr1Count; // 0x68
    GXColor* clr1; // 0x6C
    VtxArray tex[8]; // 0x70
    SubMesh subMeshes[1]; // 0xB0: numSubMeshes entries
} GeomStruct;

// Fails to compile (negative array size) when the offset is wrong
typedef char GeomStructSubMeshesCheck[(u32)&((GeomStruct*)0)->subMeshes == 0xB0 ? 1 : -1];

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
