#include <dolphin.h>
#include <charPipeline/texPalette.h>
#include <string.h>

// QuickView: loads and draws scenes (models) made of GeomStruct objects, with their texture palette.

typedef struct GeomStruct {
    s32 type; // bits 0-3: kind (0 = mesh, 4 = particle object); bits 4-7 must be 0
    u8 unk4[0x46 - 0x4];
    u16 numSubMeshes; // 0x46
} GeomStruct;

typedef struct Scene {
    u8 unk0[0x1C];
    GeomStruct** objectPtrArray; // 0x1C
} Scene;

typedef struct QvStruct {
    u32 unk0;
    u32 flags; // bit 0: texPalette is ours to free
    Scene* scenePtr;
    u32 sceneSizeBytes;
    u32 totalSizeAligned32;
    TEXPalettePtr texPalette; // 0x14
    void* setupDLListP;
    s32 sizeOfSetupDLListP;
    s32 setupDLCount; // 0x20
} QvStruct;

extern TEXPalettePtr CurTexPalette;
extern Scene* CurScenePtr;
extern Mtx CurViewMtx;

s32 BinViewInitDynamic(void* unused, char* filename, QvStruct* qv);
void DrawQvGeomSubMeshes(GeomStruct* obj, s32 first, s32 count, s32 setupDLCount);
void DrawPtclObj(GeomStruct* obj, Mtx viewMtx);

GXTexCoordID TexCoordIds[8] = {
    GX_TEXCOORD0, GX_TEXCOORD1, GX_TEXCOORD2, GX_TEXCOORD3,
    GX_TEXCOORD4, GX_TEXCOORD5, GX_TEXCOORD6, GX_TEXCOORD7,
};
GXTexMtx TexMtxIds[8] = {
    GX_TEXMTX0, GX_TEXMTX1, GX_TEXMTX2, GX_TEXMTX3,
    GX_TEXMTX4, GX_TEXMTX5, GX_TEXMTX6, GX_TEXMTX7,
};
GXTexGenSrc TexGenSrcTable[8] = {
    GX_TG_TEX0, GX_TG_TEX1, GX_TG_TEX2, GX_TG_TEX3,
    GX_TG_TEX4, GX_TG_TEX5, GX_TG_TEX6, GX_TG_TEX7,
};
GXTexMapID TexMapIds[8] = {
    GX_TEXMAP0, GX_TEXMAP1, GX_TEXMAP2, GX_TEXMAP3,
    GX_TEXMAP4, GX_TEXMAP5, GX_TEXMAP6, GX_TEXMAP7,
};
// Used by binView. These two 8-byte tables are in .data, not .sdata, so they must be part of one
// bigger object; a struct is a guess.
struct {
    GXAttrType indexTypes[2]; // by "16-bit indices" flag
    GXAttr clrAttrs[2];
} VtxAttrTables = {
    { GX_INDEX8, GX_INDEX16 },
    { GX_VA_CLR0, GX_VA_CLR1 },
};
GXAttr TexAttrIds[8] = {
    GX_VA_TEX0, GX_VA_TEX1, GX_VA_TEX2, GX_VA_TEX3,
    GX_VA_TEX4, GX_VA_TEX5, GX_VA_TEX6, GX_VA_TEX7,
};

// 8x8 I4 checkerboard, used when a texture is missing
static u8 FallbackTexData[32] ATTRIBUTE_ALIGN(32) = {
    0xFF, 0xFF, 0x00, 0x00, 0xFF, 0xFF, 0x00, 0x00, 0xFF, 0xFF, 0x00, 0x00, 0xFF, 0xFF, 0x00, 0x00,
    0x00, 0x00, 0xFF, 0xFF, 0x00, 0x00, 0xFF, 0xFF, 0x00, 0x00, 0xFF, 0xFF, 0x00, 0x00, 0xFF, 0xFF,
};

char QvFileName[256] = "test.geo";

GXTexObj FallbackTexObjMaybe;
u8 lbl_805A4448[0xF8];

// QvInit and QvInitDynamic were stripped by the linker, but their strings were not. These dummies put
// them back in .data, in order; the linker strips the dummies too.
static void StrippedQvInit(void) {
    OSReport(__FILE__);
    OSReport("QvInit: error, invalid parameters");
    OSReport("QvInit: error, cannot load scene texture data\n");
    OSReport("QvInit: error, cannot load the scene data\n");
}

static void StrippedQvInitDynamic(void) {
    OSReport("QvInitDynamic: error, invalid parameters");
    OSReport("QvInitDynamic: error, cannot open data file\n");
    OSReport("QvInitDynamic: error, cannot allocate memory for data buffer\n");
    OSReport("QvInit: error, cannot find file: %s\n");
    OSReport("QvInit: error, cannot allocate memory for texture\n");
    OSReport("QvInitDynamic: error, cannot load the scene data\n");
}

// Copy of QvInitDynamic for data that's already in memory (it reuses one of its messages). The unused
// locals are probably left over from it.
s32 QvInitDynamicNODVDLOAD(QvStruct* qv) {
    DVDFileInfo fileInfo; // unused, needed for the stack frame size (type is a guess)
    u32 length;           // unused, needed for the stack frame size (type is a guess)
    u8* scene = lbl_805A4448;

    if (qv == NULL) {
        OSPanic(__FILE__, 591, "QvInitDynamicNODVDLOAD: error, invalid parameters");
    }
    CurTexPalette = qv->texPalette;
    GXInitTexObj(&FallbackTexObjMaybe, FallbackTexData, 8, 8, GX_TF_I4, GX_REPEAT, GX_REPEAT, GX_FALSE);
    if (BinViewInitDynamic(scene, NULL, qv) < 0) {
        OSPanic(__FILE__, 603, "QvInitDynamic: error, cannot load the scene data\n");
    }
    return 0;
}

void FreeQvStruct(QvStruct* qv) {
    if (qv) {
        if (qv->scenePtr) {
            OSFree(qv->scenePtr);
        }
        if ((qv->flags & 1) && qv->texPalette) {
            TEXReleasePalette(&qv->texPalette);
        }
        if (qv->setupDLListP) {
            OSFree(qv->setupDLListP);
        }
        memset(qv, 0, sizeof(QvStruct));
    }
}

// Copy of the static one in the SDK's texPalette.c
void UnpackTexPalette(TEXPalettePtr pal) {
    u16 i;

    if (pal->versionNumber != 0x20AF30) {
        OSPanic(__FILE__, 650, "invalid version number for texture palette");
    }

    pal->descriptorArray = (TEXDescriptorPtr)((Ptr)pal->descriptorArray + (u32)pal);
    for (i = 0; i < pal->numDescriptors; i++) {
        if (pal->descriptorArray[i].textureHeader) {
            pal->descriptorArray[i].textureHeader = (TEXHeaderPtr)((Ptr)pal + (u32)pal->descriptorArray[i].textureHeader);
            if (!pal->descriptorArray[i].textureHeader->unpacked) {
                pal->descriptorArray[i].textureHeader->data = (Ptr)pal + (u32)pal->descriptorArray[i].textureHeader->data;
                pal->descriptorArray[i].textureHeader->unpacked = TRUE;
            }
        }
        if (pal->descriptorArray[i].CLUTHeader) {
            pal->descriptorArray[i].CLUTHeader = (CLUTHeaderPtr)((u8*)pal + (u32)pal->descriptorArray[i].CLUTHeader);
            if (!pal->descriptorArray[i].CLUTHeader->unpacked) {
                pal->descriptorArray[i].CLUTHeader->data = (Ptr)pal + (u32)pal->descriptorArray[i].CLUTHeader->data;
                pal->descriptorArray[i].CLUTHeader->unpacked = TRUE;
            }
        }
    }
}

void QvLoadTexture(s32 id, s32 texMap, u32 arg2, u32 wrapFlags, s32 lodBias) {
    GXTexObj texObj;

    if (texMap < 0 || texMap > 7) {
        OSPanic(__FILE__, 951, "QvLoadTexture: Invalid ID\n");
    }
    if (CurTexPalette == NULL || id < 0 || id >= CurTexPalette->numDescriptors) {
        GXLoadTexObj(&FallbackTexObjMaybe, TexMapIds[texMap]);
        return;
    }
    if (TEXGet(CurTexPalette, id) == NULL) {
        GXLoadTexObj(&FallbackTexObjMaybe, TexMapIds[texMap]);
        return;
    }

    TEXGetGXTexObjFromPalette(CurTexPalette, &texObj, id);
    GXInitTexObjWrapMode(&texObj,
                         (wrapFlags & 4) ? GX_MIRROR : (wrapFlags & 1) ? GX_CLAMP : GX_REPEAT,
                         (wrapFlags & 8) ? GX_MIRROR : (wrapFlags & 2) ? GX_CLAMP : GX_REPEAT);
    if (GXGetTexObjMipMap(&texObj)) {
        GXInitTexObjLOD(&texObj, GX_LIN_MIP_LIN, GX_LINEAR, 0.0f, 10.0f, -0.5f * lodBias, GX_FALSE, GX_TRUE, GX_ANISO_1);
    }
    GXLoadTexObj(&texObj, TexMapIds[texMap]);
}

void DrawQvObject(QvStruct* qv, s32 idx) {
    GeomStruct* obj;

    CurTexPalette = qv->texPalette;
    CurScenePtr = qv->scenePtr;
    obj = CurScenePtr->objectPtrArray[idx];
    if ((obj->type & 0xF0) == 0) {
        if ((obj->type & 0xF) == 0) {
            DrawQvGeomSubMeshes(obj, 0, obj->numSubMeshes, 0);
        } else if ((obj->type & 0xF) == 4) {
            DrawPtclObj(obj, CurViewMtx);
        }
    }
}

void DrawQvMeshObject(QvStruct* qv, s32 idx) {
    CurTexPalette = qv->texPalette;
    CurScenePtr = qv->scenePtr;
    DrawQvGeomSubMeshes(CurScenePtr->objectPtrArray[idx], 0, CurScenePtr->objectPtrArray[idx]->numSubMeshes, 0);
}

void DrawQvMeshObjectReflectionVariant(QvStruct* qv, s32 idx) {
    CurTexPalette = qv->texPalette;
    CurScenePtr = qv->scenePtr;
    DrawQvGeomSubMeshes(CurScenePtr->objectPtrArray[idx], 0, CurScenePtr->objectPtrArray[idx]->numSubMeshes, qv->setupDLCount);
}

void DrawQvObjectRange(QvStruct* qv, s32 first, s32 last) {
    s32 i;
    GeomStruct* obj;

    CurTexPalette = qv->texPalette;
    CurScenePtr = qv->scenePtr;
    for (i = first; i <= last; i++) {
        obj = CurScenePtr->objectPtrArray[i];
        DrawQvGeomSubMeshes(obj, 0, obj->numSubMeshes, 0);
    }
}

void SetFogTypeOnly(GXFogType type) {
    GXWGFifo.u8 = 0x61;
    GXWGFifo.u32 = 0xFEE00000;
    GXWGFifo.u8 = 0x61;
    GXWGFifo.u32 = 0xF1000000 | (type << 21);
}
