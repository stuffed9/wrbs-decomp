#ifndef WR_SCENE_H
#define WR_SCENE_H

#include <dolphin.h>
#include <wr/qvstruct.h>

// The model data of a QvStruct. Written by hand from Ghidra's Scene and GeomStruct, because the generator
// doesn't handle unions.

// A baked sub-mesh, made by EditMeshMakeObjSetupDL
typedef struct DisplayList {
    void* setupDL; // 0x0
    u32 setupDLSize; // 0x4: used & 0xFFFF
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
    s32 count;
    void* data;
} VtxArray;

// The first 0x44 bytes of every object in a scene. `type` says which struct the object really is.
typedef struct BinObj {
    s32 type; // 0x0: bits 0-3: kind (0, 5, 6 = GeomStruct; 4 = PtclObj); bits 4-7 must be 0
    Vec position; // 0x4
    void* setupDL; // 0x10
    u32 setupDLSize; // 0x14: used & 0xFFFF
    u32 unk18; // 0x18
    u32 unk1C; // 0x1C
    Vec scaleMaybe; // 0x20
    AABB3 aabb; // 0x2C
} BinObj;

// A mesh. Starts with the fields of BinObj.
typedef struct GeomStruct {
    s32 type; // 0x0: see BinObj; bits 8-12 are the vertex formats
    Vec position; // 0x4
    void* setupDL; // 0x10
    u32 setupDLSize; // 0x14: used & 0xFFFF
    u32 unk18; // 0x18
    u32 unk1C; // 0x1C
    Vec scaleMaybe; // 0x20
    AABB3 aabb; // 0x2C
    u16 texAnimTimer; // 0x44
    u16 numSubMeshes; // 0x46
    union {
        struct {
            u32 numVerts; // 0x48
            VtxPosArray verts; // 0x4C: .f32 if type bit 8 is clear, .s16 if it is set
            VtxArray nrm; // 0x50
            VtxArray nbt; // 0x58
            VtxArray clr[2]; // 0x60
            VtxArray tex[8]; // 0x70
        };
        VtxArray arrays[13]; // 0x48: all of them, in GX order
    };
    SubMesh subMeshes[1]; // 0xB0: numSubMeshes entries
} GeomStruct;

// Fails to compile (negative array size) when the offset is wrong
typedef char GeomStructSubMeshesCheck[(u32)&((GeomStruct*)0)->subMeshes == 0xB0 ? 1 : -1];

typedef struct UVTransform {
    f32 scaleU;
    f32 scaleV;
    f32 transU; // 0x8
    f32 transV; // 0xC
    f32 rotDeg; // 0x10: rotation around Z
} UVTransform;

typedef struct MaterialLayer {
    u16 texRefIdx; // index into Scene.textureRefArray
    u16 uvTransformIdx; // index into Scene.uvTransformArray
} MaterialLayer;

#define MATERIAL_KIND(header) ((header) & 3)
#define MATERIAL_NUM_LAYERS(header) (((header) >> 4) & 0xF)

// Material kind 0
typedef struct Material {
    u16 header; // bits 0-1: kind; bits 4-7: numLayers; bits 8-15: 2-bit LOD bias values, read at bit 8 + 2 * numLayers
    u16 colorIdx[3]; // 0x2: indices into Scene.colorArray; only [0] is read
    u32 flags; // 0x8: bits 0-7: TEV mode; 8-13: blend; 16: double sided; 17: no fog; 20: env map; 21: no water clip; 24-25: draw pass
    u32 wrapModes; // 0xC: 4 bits per layer: bit 0 clamp S, 1 clamp T, 2 mirror S, 3 mirror T
    u32 texGenSrcs; // 0x10: 4 bits per layer
    MaterialLayer layers[1]; // 0x14: numLayers entries
} Material;

// Keyframe of an AnimatedMaterial
typedef struct AnimMaterialKey {
    u16 time[8]; // per layer, in units of 16 ticks of GeomStruct.texAnimTimer
    u16 colorIdx; // 0x10
    u16 unk12[2]; // 0x12: more color indices, not read
    u16 uvTransformIdx[8]; // 0x16: per layer
} AnimMaterialKey;

// Material kind 1: the color and the UV transforms are interpolated between keys
typedef struct AnimatedMaterial {
    u16 header; // same as Material.header
    u16 pad; // 0x2
    u32 flags; // 0x4
    u32 wrapModes; // 0x8
    u32 texGenSrcs; // 0xC
    u32 numKeys; // 0x10
    u16 texRefIdx[8]; // 0x14: per layer
    AnimMaterialKey keys[1]; // 0x24: numKeys entries
} AnimatedMaterial;

struct Scene {
    u16 numColors; // 0x0
    u16 numTextureRefs; // 0x2
    u16 numUVTransforms; // 0x4
    u16 numMaterials; // 0x6
    u16 numObjects; // 0x8
    u8 unkA[0xC - 0xA];
    GXColor* colorArray; // 0xC
    u32* textureRefArray; // 0x10
    UVTransform* uvTransformArray; // 0x14
    Material** materialArray; // 0x18
    BinObj** objectPtrArray; // 0x1C
};

#endif // WR_SCENE_H
