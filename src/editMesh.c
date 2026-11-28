#include <dolphin.h>
#include "placeholder.h"
#include <wr/scene.h>
#include <wr/quickview.h>
#include <wr/editMesh.h>

// EditMesh: the mesh objects of a scene. Relocates them, sets up their vertex formats and arrays, bakes their setup
// display lists and draws their sub-meshes. The file name is a guess, from the function names and from the alignment
// gap in .data before the EditMeshInit string.

extern s16 lbl_80691334; // set by wrCourse
extern s32 lbl_80691338; // only written

// Turns the offsets in the object into pointers
s32 EditMeshInit(GeomStruct* obj, void* base) {
    s32 i;

    if (obj == NULL) {
        OSReport("EditMeshInit: error, invalid arguments\n");
        return -1;
    }
    for (i = 0; i < 13; i++) {
        if (obj->arrays[i].data != NULL) {
            obj->arrays[i].data = (void*)((u32)obj->arrays[i].data + (u32)base);
        }
    }
    for (i = 0; i < obj->numSubMeshes; i++) {
        if (obj->subMeshes[i].dl != NULL) {
            obj->subMeshes[i].dl = (DisplayList*)((u32)obj->subMeshes[i].dl + (u32)base);
        }
    }
    return 0;
}

// TODO: registers. `obj` and the web of `setupDLCount`/`record`/`mat` are swapped (r29 and r26 in the original).
// The `i` copy of `first` and `count = first + count` fixed `first` and `count` (24 to 17).
// Declaration orders, inner-block `record`/`mat`, a `SubMesh*` walked in the loop and removing `record` or `mat` don't help.
void DrawQvGeomSubMeshes(GeomStruct* obj, s32 first, s32 count, s32 setupDLCount) {
    DisplayList* record;
    s32 mat;
    s32 i;

    GXCallDisplayList(obj->setup.setupDL, obj->setup.setupDLSize & 0xFFFF);
    count = first + count;
    for (i = first; i < count; i++) {
        if (obj->subMeshes[i].dlSize32 == -1) {
            record = obj->subMeshes[i].dl + setupDLCount;
            GXCallDisplayList(record->setupDL, record->setupDLSize & 0xFFFF);
            GXCallDisplayList(record->data, record->size);
        } else {
            mat = obj->subMeshes[i].materialIdx;
            SetMaterialTevStages(-2, 0);
            SetMaterialRenderState(-2);
            SetMaterialTextures(-2, 0);
            SetMaterialTextures(mat, obj->texAnimTimer);
            SetMaterialTevStages(mat, obj->texAnimTimer);
            SetMaterialRenderState(mat);
            SetupSubMeshVtxDesc(obj, i);
            GXCallDisplayList(obj->subMeshes[i].dl, obj->subMeshes[i].dlSize32 << 5);
        }
    }
}

// The sub-meshes with no setup display list (animated materials) sort before the others
// TODO: registers. The original keeps first + count in the register of `first`, after copying it to `i`:
// `i = first; first += count;` gives that order (26 against 29 by try_variants) but swaps `obj` and `mat`;
// an `end` local, `count = first + count` and both declaration orders don't help.
void DrawQvGeomSubMeshRangeSorted(GeomStruct* obj, s32 first, s32 count) {
    s32 mat;
    s32 i;

    GXCallDisplayList(obj->setup.setupDL, obj->setup.setupDLSize & 0xFFFF);
    count += first;
    for (i = first; i < count; i++) {
        mat = obj->subMeshes[i].materialIdx;
        if (obj->subMeshes[i].dlSize32 == -1) {
            break;
        }
        SetMaterialTevStages(-2, 0);
        SetMaterialRenderState(-2);
        SetMaterialTextures(-2, 0);
        SetMaterialTextures(mat, obj->texAnimTimer);
        SetMaterialTevStages(mat, obj->texAnimTimer);
        SetMaterialRenderState(mat);
        SetupSubMeshVtxDesc(obj, i);
        GXCallDisplayList(obj->subMeshes[i].dl, obj->subMeshes[i].dlSize32 << 5);
    }
    for (; i < count; i++) {
        GXCallDisplayList(obj->subMeshes[i].dl->setupDL, obj->subMeshes[i].dl->setupDLSize & 0xFFFF);
        GXCallDisplayList(obj->subMeshes[i].dl->data, obj->subMeshes[i].dl->size);
    }
}

void SetEditMeshVtxAttrFmts(GeomStruct* obj) {
    s32 posFrac = -1;
    s32 posFmt = obj->type & 0xF00;
    s32 i;

    if ((posFmt >> 8) & 1) {
        posFrac = posFmt >> 9;
    }
    if (posFrac >= 0) {
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, posFrac);
        if (obj->nrm.count != 0) {
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_NRM, GX_NRM_XYZ, GX_S16, 14);
        }
        if (obj->nbt.count != 0) {
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_NBT, GX_NRM_NBT, GX_S16, 14);
        }
    } else {
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
        if (obj->nrm.count != 0) {
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_NRM, GX_NRM_XYZ, GX_F32, 0);
        }
        if (obj->nbt.count != 0) {
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_NBT, GX_NRM_NBT, GX_F32, 0);
        }
    }
    for (i = 0; i < 2; i++) {
        if (obj->clr[i].count != 0) {
            GXSetVtxAttrFmt(GX_VTXFMT0, VtxClrAttrs[i], GX_CLR_RGBA, GX_RGBA8, 0);
        }
    }
    if (obj->type & 0x1000) {
        for (i = 0; i < 8; i++) {
            if (obj->tex[i].count != 0) {
                GXSetVtxAttrFmt(GX_VTXFMT0, TexAttrIds[i], GX_TEX_ST, GX_S16, 10);
            }
        }
    } else {
        for (i = 0; i < 8; i++) {
            if (obj->tex[i].count != 0) {
                GXSetVtxAttrFmt(GX_VTXFMT0, TexAttrIds[i], GX_TEX_ST, GX_F32, 0);
            }
        }
    }
}

void SetEditMeshVtxArrays(GeomStruct* obj) {
    s32 size = 4;
    s32 stride;
    s32 i;

    if ((obj->type >> 8) & 1) {
        size = 2;
    }
    stride = size * 3;
    GXSetArray(GX_VA_POS, obj->verts.f32, stride);
    if (obj->nrm.count != 0) {
        GXSetArray(GX_VA_NRM, obj->nrm.data, stride);
    }
    if (obj->nbt.count != 0) {
        OSReport("NBT: %x\n", obj->nbt.count);
        GXSetArray(GX_VA_NBT, obj->nbt.data, size * 9);
    }
    for (i = 0; i < 2; i++) {
        if (obj->clr[i].data != NULL) {
            GXSetArray(VtxClrAttrs[i], obj->clr[i].data, 4);
        }
    }
    size = (obj->type & 0x1000) ? 2 : 4;
    stride = size * 2;
    for (i = 0; i < 8; i++) {
        if (obj->tex[i].data != NULL) {
            GXSetArray(TexAttrIds[i], obj->tex[i].data, stride);
        }
    }
}

void SetupSubMeshVtxDesc(GeomStruct* obj, s32 idx) {
    s32 fmt = obj->subMeshes[idx].vtxFormat;
    s32 i;

    GXClearVtxDesc();
    if (fmt & 0x100) {
        GXSetVtxDesc(GX_VA_PNMTXIDX, GX_DIRECT);
    }
    GXSetVtxDesc(GX_VA_POS, VtxIndexTypes[(fmt >> 16) & 1]);
    if (fmt & 1) {
        GXSetVtxDesc(GX_VA_NRM, VtxIndexTypes[(fmt >> 17) & 1]);
    }
    if (fmt & 2) {
        GXSetVtxDesc(GX_VA_NBT, VtxIndexTypes[(fmt >> 18) & 1]);
    }
    for (i = 0; i < 2; i++) {
        if ((i != 0 || (fmt & 4)) && (i != 1 || (fmt & 8))) {
            GXSetVtxDesc(VtxClrAttrs[i], VtxIndexTypes[(fmt >> (i + 19)) & 1]);
        }
    }
    for (i = 0; i < ((fmt >> 4) & 0xF); i++) {
        GXSetVtxDesc(TexAttrIds[i], VtxIndexTypes[(fmt >> (i + 21)) & 1]);
    }
}

void SetSubMeshVtxDescFmtAndArrays(GeomStruct* obj, s32 idx) {
    s32 posFrac = -1;
    s32 posFmt = obj->type & 0xF00;
    s32 fmt;
    s32 i;

    if ((posFmt >> 8) & 1) {
        posFrac = posFmt >> 9;
    }
    fmt = obj->subMeshes[idx].vtxFormat;
    GXClearVtxDesc();
    if (fmt & 0x100) {
        GXSetVtxDesc(GX_VA_PNMTXIDX, GX_DIRECT);
    }
    GXSetVtxDesc(GX_VA_POS, VtxIndexTypes[(fmt >> 16) & 1]);
    if (posFrac >= 0) {
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, posFrac);
        GXSetArray(GX_VA_POS, obj->verts.f32, 6);
    } else {
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
        GXSetArray(GX_VA_POS, obj->verts.f32, 12);
    }
    if (fmt & 1) {
        GXSetVtxDesc(GX_VA_NRM, VtxIndexTypes[(fmt >> 17) & 1]);
        if (posFrac >= 0) {
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_NRM, GX_NRM_XYZ, GX_S16, 14);
            GXSetArray(GX_VA_NRM, obj->nrm.data, 6);
        } else {
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_NRM, GX_NRM_XYZ, GX_F32, 0);
            GXSetArray(GX_VA_NRM, obj->nrm.data, 12);
        }
    }
    if (fmt & 2) {
        GXSetVtxDesc(GX_VA_NBT, VtxIndexTypes[(fmt >> 18) & 1]);
        if (posFrac >= 0) {
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_NBT, GX_NRM_NBT, GX_S16, 14);
            GXSetArray(GX_VA_NBT, obj->nbt.data, 18);
        } else {
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_NBT, GX_NRM_NBT, GX_F32, 0);
            GXSetArray(GX_VA_NBT, obj->nbt.data, 36);
        }
    }
    for (i = 0; i < 2; i++) {
        if ((i != 0 || (fmt & 4)) && (i != 1 || (fmt & 8))) {
            GXSetVtxDesc(VtxClrAttrs[i], VtxIndexTypes[(fmt >> (i + 19)) & 1]);
            GXSetVtxAttrFmt(GX_VTXFMT0, VtxClrAttrs[i], GX_CLR_RGBA, GX_RGBA8, 0);
            GXSetArray(VtxClrAttrs[i], obj->clr[i].data, 4);
        }
    }
    for (i = 0; i < ((fmt >> 4) & 0xF); i++) {
        GXSetVtxDesc(TexAttrIds[i], VtxIndexTypes[(fmt >> (i + 21)) & 1]);
        if (obj->type & 0x1000) {
            GXSetVtxAttrFmt(GX_VTXFMT0, TexAttrIds[i], GX_TEX_ST, GX_S16, 10);
            GXSetArray(TexAttrIds[i], obj->tex[i].data, 4);
        } else {
            GXSetVtxAttrFmt(GX_VTXFMT0, TexAttrIds[i], GX_TEX_ST, GX_F32, 0);
            GXSetArray(TexAttrIds[i], obj->tex[i].data, 8);
        }
    }
}

// TODO: registers. obj is in r28 in the original, out of parameter order (r20 to r24 for the others).
// A local copy (param `geom`, locals dl, obj = geom, record, size, i, mat) leaves only `mr r28, r4` early where the
// original has `addi r28, r4, 0` last among the parameter copies, which looks like a real parameter; the same copy
// makes GetSetupDLSizeForObject worse (24 to 48). A static inline for the vertex setup calls made it worse too.
s32 EditMeshMakeObjSetupDL(Scene* scene, GeomStruct* obj, DisplayList** recordP, DisplayList* recordsEnd, u8** dlP, u8* limit) {
    u8* dl = *dlP;
    s32 mat;
    DisplayList* record = *recordP;
    s32 size;
    s32 i;

    GXSetNumChans(1);
    size = OSRoundDown32B(limit - dl);
    DCInvalidateRange(dl, size);
    GXBeginDisplayList(dl, size);
    SetEditMeshVtxArrays(obj);
    SetEditMeshVtxAttrFmts(obj);
    if (lbl_80691334 == 0) {
        SetupSubMeshVtxDesc(obj, 0);
    }
    if (QvLoadMode == QV_MODE_FIXED_TEXGENS) {
        GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_TEXMTX0, GX_FALSE, GX_PTIDENTITY);
        GXSetTexCoordGen2(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_TEX0, GX_TEXMTX1, GX_FALSE, GX_PTIDENTITY);
        GXSetTexCoordGen2(GX_TEXCOORD2, GX_TG_MTX2x4, GX_TG_TEX0, GX_TEXMTX2, GX_FALSE, GX_PTIDENTITY);
        GXSetTexCoordGen2(GX_TEXCOORD3, GX_TG_MTX2x4, GX_TG_TEX0, GX_TEXMTX3, GX_FALSE, GX_PTIDENTITY);
    }
    size = GXEndDisplayList();
    obj->setup.setupDL = dl;
    obj->setup.setupDLSize = size;
    dl = (u8*)OSRoundUp32B(dl + size);
    obj->setup.data = NULL;
    obj->setup.size = 0;

    SetMaterialTevStages(-2, 0);
    SetMaterialRenderState(-2);
    SetMaterialTextures(-2, 0);
    lbl_80691338 = 0;

    for (i = 0; i < obj->numSubMeshes; i++) {
        if (obj->subMeshes[i].dlSize32 == 0) {
            continue;
        }
        mat = obj->subMeshes[i].materialIdx;
        if (mat >= 0 && MATERIAL_KIND(scene->materialArray[mat]->header) == 1) {
            continue;
        }
        size = OSRoundDown32B(limit - dl);
        if (record == recordsEnd) {
            OSReport("EditMeshMakeObjSetupDL: Material counter mismatch!!!\n");
            return -1;
        }
        if (QvLoadMode != QV_MODE_KEEP_STATE) {
            SetMaterialTevStages(-2, 0);
            SetMaterialRenderState(-2);
            SetMaterialTextures(-2, 0);
            lbl_80691338 = 0;
        }
        DCInvalidateRange(dl, size);
        GXBeginDisplayList(dl, size);
        SetMaterialTextures(mat, 0);
        SetMaterialTevStages(mat, 0);
        SetMaterialRenderState(mat);
        if (lbl_80691334 != 0) {
            GXFlush();
            GXClearVtxDesc();
            GXSetVtxDesc(GX_VA_POS, GX_INDEX8);
            GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 8);
            GXPosition1x8(0);
            GXPosition1x8(0);
            GXPosition1x8(0);
            GXPosition1x8(0);
            GXPosition1x8(0);
            GXPosition1x8(0);
            GXPosition1x8(0);
            GXPosition1x8(0);
            SetupSubMeshVtxDesc(obj, i);
        }
        size = GXEndDisplayList();
        record->setupDL = dl;
        record->setupDLSize = size;
        record->data = obj->subMeshes[i].dl;
        record->size = obj->subMeshes[i].dlSize32 << 5;
        if (QvLoadMode != QV_MODE_WATER_CLIP_NO_BAKE) {
            obj->subMeshes[i].dl = record;
            obj->subMeshes[i].dlSize32 = -1;
        }
        dl = (u8*)OSRoundUp32B(dl + size);
        record++;
    }
    *recordP = record;
    *dlP = dl;
    return 0;
}

// TODO: registers (obj and buf are swapped). The size of raw is a guess: only its start and the frame are known.
// Same symptom as EditMeshMakeObjSetupDL: obj ranks above the locals. Tried: buf as an initializer, declared
// before raw, set before GXSetNumChans, a size local for 0x1000, rewrite_search.
s32 GetSetupDLSizeForObject(Scene* scene, GeomStruct* obj) {
    u8 raw[0x1040];
    u8* buf;
    s32 total;
    s32 i;
    s32 mat;

    GXSetNumChans(1);
    buf = (u8*)OSRoundUp32B(raw);
    DCInvalidateRange(buf, 0x1000);
    GXBeginDisplayList(buf, 0x1000);
    SetEditMeshVtxArrays(obj);
    SetEditMeshVtxAttrFmts(obj);
    if (lbl_80691334 == 0) {
        SetupSubMeshVtxDesc(obj, 0);
    }
    if (QvLoadMode == QV_MODE_FIXED_TEXGENS) {
        GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_TEXMTX0, GX_FALSE, GX_PTIDENTITY);
        GXSetTexCoordGen2(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_TEX0, GX_TEXMTX1, GX_FALSE, GX_PTIDENTITY);
        GXSetTexCoordGen2(GX_TEXCOORD2, GX_TG_MTX2x4, GX_TG_TEX0, GX_TEXMTX2, GX_FALSE, GX_PTIDENTITY);
        GXSetTexCoordGen2(GX_TEXCOORD3, GX_TG_MTX2x4, GX_TG_TEX0, GX_TEXMTX3, GX_FALSE, GX_PTIDENTITY);
    }
    total = OSRoundUp32B(GXEndDisplayList() + 0x20);

    SetMaterialTevStages(-2, 0);
    SetMaterialRenderState(-2);
    SetMaterialTextures(-2, 0);

    for (i = 0; i < obj->numSubMeshes; i++) {
        if (obj->subMeshes[i].dlSize32 == 0) {
            continue;
        }
        mat = obj->subMeshes[i].materialIdx;
        if (mat >= 0 && MATERIAL_KIND(scene->materialArray[mat]->header) == 1) {
            continue;
        }
        if (QvLoadMode != QV_MODE_KEEP_STATE) {
            SetMaterialTevStages(-2, 0);
            SetMaterialRenderState(-2);
            SetMaterialTextures(-2, 0);
        }
        DCInvalidateRange(buf, 0x1000);
        GXBeginDisplayList(buf, 0x1000);
        SetMaterialTextures(mat, 0);
        SetMaterialTevStages(mat, 0);
        SetMaterialRenderState(mat);
        if (lbl_80691334 != 0) {
            GXFlush();
            GXClearVtxDesc();
            GXSetVtxDesc(GX_VA_POS, GX_INDEX8);
            GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 8);
            GXPosition1x8(0);
            GXPosition1x8(0);
            GXPosition1x8(0);
            GXPosition1x8(0);
            GXPosition1x8(0);
            GXPosition1x8(0);
            GXPosition1x8(0);
            GXPosition1x8(0);
            SetupSubMeshVtxDesc(obj, i);
        }
        total += GXEndDisplayList();
        total = OSRoundUp32B(total + 0x20);
    }
    return total;
}
