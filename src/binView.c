#include <dolphin.h>
#include <math.h>
#include "placeholder.h"
#include <wr/course.h>
#include <wr/scene.h>
#include <wr/quickview.h>
#include <wr/binView.h>
#include <wr/ptclObj.h>
#include <wr/waveDraw.h>
#include <wr/wrjetskidraw.h>
#include <wr/wrWeather.h>

// BinView: loads a scene from a .bin blob, sets up the GX state of its materials, and has the setup display lists of
// its meshes baked by editMesh.c.

#define M_PI 3.14159265358979323846

s32 JetSkiDrawNoExtraStageMaybe = 1;

// .sbss globals come out in reverse declaration order
Scene* CurScenePtr;
s32 lbl_80691338; // only written
s16 lbl_80691334; // set by wrCourse
u32 CurJetSkiObjIdxMaybe;
s32 CurTevKey;
s32 CurRenderStateKey;
s32 JetSkiNoCourseLightMap; // set by wrjetskidraw for lod 3 and the night races
s32 QvLoadMode;

// SetMaterialRenderState inlines this, so it is in this file and not at the end of quickView.c.
void SetFogTypeOnly(GXFogType type) {
    GXWGFifo.u8 = 0x61;
    GXWGFifo.u32 = 0xFEE00000;
    GXWGFifo.u8 = 0x61;
    GXWGFifo.u32 = 0xF1000000 | (type << 21);
}

// Reads the scene from the file into the buffer, or takes it as already there when filename is NULL, and turns
// the offsets in it into pointers. Returns the size of the scene data.
// The EditMeshInit cases read scene->objectPtrArray[i] again where PtclObjInit takes obj: either one in all three
// cases doesn't match.
s32 loadBinScene(char* filename, Scene* scene, s32 bufSize) {
    DVDFileInfo fileInfo;
    s32 length;
    s32 size;
    s32 i;
    s32 ret;
    BinObj* obj;
    PAD_STACK(4);

    if (scene == NULL || bufSize <= 0) {
        OSReport("BinViewLoad: error, invalid arguments\n");
        return -1;
    }
    if ((u32)scene & 0x1F) {
        OSReport("BinViewLoad: error, data pointer is not 32-BYTES align\n");
        return -1;
    }
    if (filename != NULL) {
        if (!DVDOpen(filename, &fileInfo)) {
            OSReport("loadBinScene: error, cannot open %s\n", filename);
            return -1;
        }
        length = fileInfo.length - 4;
        size = OSRoundUp32B(length);
        if (length > bufSize) {
            OSReport("loadBinScene: error, not sufficient memory buffer\n");
            DVDClose(&fileInfo);
            return -1;
        }
        size = DVDReadPrio(&fileInfo, scene, size, 4, 2);
        if (length != size) {
            OSReport("loadBinScene: error, fail to read in data file (%d, %d)\n", size, length);
            DVDClose(&fileInfo);
            return -1;
        }
        DVDClose(&fileInfo);
    } else {
        size = bufSize;
    }

    scene->colorArray = (GXColor*)((u32)scene->colorArray + (u32)scene);
    scene->textureRefArray = (u32*)((u32)scene->textureRefArray + (u32)scene);
    scene->uvTransformArray = (UVTransform*)((u32)scene->uvTransformArray + (u32)scene);
    scene->materialArray = (Material**)((u32)scene->materialArray + (u32)scene);
    scene->objectPtrArray = (BinObj**)((u32)scene->objectPtrArray + (u32)scene);

    for (i = 0; i < scene->numMaterials; i++) {
        if (scene->materialArray[i] != NULL) {
            scene->materialArray[i] = (Material*)((u32)scene + (u32)scene->materialArray[i]);
        }
    }

    for (i = 0; i < scene->numObjects; i++) {
        if (scene->objectPtrArray[i] != NULL) {
            scene->objectPtrArray[i] = (BinObj*)((u32)scene + (u32)scene->objectPtrArray[i]);
            obj = scene->objectPtrArray[i];
            switch (obj->type & 0xF0) {
            case 0:
                switch (obj->type & 0xF) {
                case 0:
                    ret = EditMeshInit((GeomStruct*)scene->objectPtrArray[i], scene);
                    break;
                case 5:
                case 6:
                    ret = EditMeshInit((GeomStruct*)scene->objectPtrArray[i], scene);
                    break;
                case 4:
                    ret = PtclObjInit((PtclObj*)obj, scene);
                    break;
                case 3:
                default:
                    ret = -1;
                    break;
                }
                break;
            case 0x10:
            case 0x60:
            default:
                ret = -1;
                break;
            }
            if (ret < 0) {
                scene->objectPtrArray[i] = NULL;
            }
        }
    }
    return size;
}

// Removes the empty objects and sub-meshes, and sorts the sub-meshes of each mesh by draw pass, the static
// materials after the animated ones.
void PrepareSceneObjectsMaybe(Scene* scene) {
    GeomStruct* obj;
    s32 i;
    s32 j;
    s32 k;
    s32 n;
    s32 passA;
    s32 passB;
    s32 matA;
    s32 matB;
    s32 staticA;
    s32 staticB;
    Material* mat;
    s32 kind;

    for (i = 0; i < scene->numObjects; i++) {
        if (scene->objectPtrArray[i] == NULL) {
            for (j = i + 1; j < scene->numObjects; j++) {
                scene->objectPtrArray[j - 1] = scene->objectPtrArray[j];
            }
            scene->numObjects--;
            i--;
        }
    }

    for (i = 0; i < scene->numObjects; i++) {
        obj = (GeomStruct*)scene->objectPtrArray[i];
        if (obj == NULL || (obj->type & 0xF0) != 0) {
            continue;
        }
        kind = obj->type & 0xF;
        if (kind != 0 && kind != 5 && kind != 6) {
            continue;
        }

        for (n = 0; n < obj->numSubMeshes; n++) {
            if (obj->subMeshes[n].dlSize32 != 0 && obj->subMeshes[n].materialIdx >= scene->numMaterials) {
                obj->subMeshes[n].dlSize32 = 0;
            }
        }

        for (n = 0; n < obj->numSubMeshes; n++) {
            if (obj->subMeshes[n].dlSize32 == 0) {
                obj->subMeshes[n] = obj->subMeshes[obj->numSubMeshes - 1];
                n--;
                obj->numSubMeshes--;
            }
        }

        for (j = 0; j < obj->numSubMeshes - 1; j++) {
            for (k = j + 1; k < obj->numSubMeshes; k++) {
                matA = obj->subMeshes[j].materialIdx;
                staticA = 1;
                matB = obj->subMeshes[k].materialIdx;
                staticB = 1;
                if (matA < 0) {
                    passA = 0;
                } else {
                    mat = scene->materialArray[matA];
                    kind = MATERIAL_KIND(mat->header);
                    if (kind == 0) {
                        passA = mat->flags & 0x3000000;
                    } else if (kind == 1) {
                        passA = ((AnimatedMaterial*)mat)->flags & 0x3000000;
                        staticA = 0;
                    }
                }
                if (matB < 0) {
                    passB = 0;
                } else {
                    mat = scene->materialArray[matB];
                    kind = MATERIAL_KIND(mat->header);
                    if (kind == 0) {
                        passB = mat->flags & 0x3000000;
                    } else if (kind == 1) {
                        passB = ((AnimatedMaterial*)mat)->flags & 0x3000000;
                        staticB = 0;
                    }
                }
                if (passA > passB) {
                    SubMesh tmp = obj->subMeshes[j];
                    obj->subMeshes[j] = obj->subMeshes[k];
                    obj->subMeshes[k] = tmp;
                } else if (passA == passB && staticA > staticB) {
                    SubMesh tmp = obj->subMeshes[j];
                    obj->subMeshes[j] = obj->subMeshes[k];
                    obj->subMeshes[k] = tmp;
                }
            }
        }
    }
}

s32 BinViewInitDynamic(void* unused, char* filename, QvStruct* qv) {
    s32 size = loadBinScene(filename, qv->scenePtr, qv->sceneSizeBytes);

    if (size < 0) {
        return -1;
    }
    CurScenePtr = qv->scenePtr;
    PrepareSceneObjectsMaybe(CurScenePtr);
    qv->totalSizeAligned32 = OSRoundUp32B(size);
    if (QvLoadMode == QV_MODE_WATER_CLIP) {
        return 0;
    }
    if ((qv->sizeOfSetupDLListP = GetSizeOfSetupDLListP(qv)) > 0) {
        qv->sizeOfSetupDLListP += 0x100;
        if ((qv->setupDLListP = OSAlloc(qv->sizeOfSetupDLListP)) == NULL) {
            OSPanic(__FILE__, 767, "BinViewInitDynamic: error, cannot allocate memory for setupDLListP\n");
        }
        qv->setupDLCount = BinViewMakeObjSetupDL(qv, qv->sizeOfSetupDLListP);
    }
    return 0;
}

void SetMaterialTextures(s32 idx, s32 time) {
    Material* mat;

    if (idx < 0 || idx >= CurScenePtr->numMaterials || (mat = CurScenePtr->materialArray[idx]) == NULL) {
        return;
    }
    if (MATERIAL_KIND(mat->header) == 0) {
        SetStaticMaterialTextures(mat);
    } else if (MATERIAL_KIND(mat->header) == 1) {
        SetAnimatedMaterialTextures((AnimatedMaterial*)mat, time);
    }
}

// TODO: a function stripped by the linker. The original .sdata2 starts with 0.0f and then 0.5f, which
// SetStaticMaterialTextures pools the other way round, and nothing in .text uses 0.0f first. This dummy puts it
// there; what the function did is unknown.
static f32 StrippedZeroF32(void) { // fabricated
    return 0.0f;
}

void SetStaticMaterialTextures(Material* mat) {
    Mtx tmp;
    Mtx texMtx;
    s32 i;
    s32 numLayers;
    f32 scaleS;
    f32 scaleT;
    u32* texRef;
    s32 wrap;
    UVTransform* uv;
    s32 j;

    numLayers = MATERIAL_NUM_LAYERS(mat->header);
    // Only the first of the material's three colours is set.
    for (j = 0; j < 1; j++) {
        GXSetTevColor(GX_TEVREG0 + j, CurScenePtr->colorArray[mat->colorIdx[j]]);
    }
    for (i = 0; i < numLayers; i++) {
        texRef = &CurScenePtr->textureRefArray[mat->layers[i].texRefIdx];
        uv = &CurScenePtr->uvTransformArray[mat->layers[i].uvTransformIdx];
        wrap = (mat->wrapModes >> (i * 4)) & 0xF;

        PSMTXIdentity(texMtx);
        texMtx[0][3] -= 0.5f + uv->transU;
        texMtx[1][3] -= 0.5f + uv->transV;
        if (uv->rotDeg != 0.0f) {
            MTXRotRad(tmp, 'z', (f32)(M_PI / 180.0) * uv->rotDeg);
            PSMTXConcat(tmp, texMtx, texMtx);
        }
        scaleT = (wrap & 8) ? 2.0f : 1.0f;
        scaleS = (wrap & 4) ? 2.0f : 1.0f;
        MTXScale(tmp, uv->scaleU * scaleS, uv->scaleV * scaleT, 1.0f);
        PSMTXConcat(tmp, texMtx, texMtx);
        texMtx[0][3] += (wrap & 4) ? 1.0f : 0.5f;
        texMtx[1][3] += (wrap & 8) ? 1.0f : 0.5f;
        texMtx[1][0] = -texMtx[1][0];
        texMtx[1][1] = -texMtx[1][1];
        texMtx[1][2] = -texMtx[1][2];
        texMtx[1][3] = 1.0f - texMtx[1][3];
        GXLoadTexMtxImm(texMtx, TexMtxIds[i], GX_MTX2x4);

        if (QvLoadMode != QV_MODE_FIXED_TEXGENS) {
            GXSetTexCoordGen(TexCoordIds[i], GX_TG_MTX2x4, TexGenSrcTable[(mat->texGenSrcs >> (i * 4)) & 0xF],
                             TexMtxIds[i]);
        }
        QvLoadTexture(*texRef, i, numLayers, wrap, (mat->header >> (numLayers * 2 + 8)) & 3);
    }
}

void SetAnimatedMaterialTextures(AnimatedMaterial* mat, u16 time) {
    UVTransform lerped;
    GXColor color;
    Mtx tmp;
    Mtx texMtx;
    s32 i;
    s32 numLayers;
    s32 k;
    s32 t;
    s32 k0;
    s32 k1;
    f32 frac;
    f32 scaleS;
    f32 scaleT;
    u32* texRef;
    s32 wrap;
    UVTransform* uv;
    UVTransform* uv0;
    UVTransform* uv1;
    GXColor* c0;
    GXColor* c1;
    s32 j;

    numLayers = MATERIAL_NUM_LAYERS(mat->header);
    for (i = 0; i < numLayers; i++) {
        if (mat->keys[mat->numKeys - 1].time[i] != 0) {
            t = time % (mat->keys[mat->numKeys - 1].time[i] * 16);
        } else {
            t = 0;
        }
        if (mat->numKeys == 1) {
            frac = 0.0f;
            k1 = 0;
            k0 = 0;
        } else {
            for (k = 1; k < mat->numKeys; k++) {
                if (mat->keys[k].time[i] * 16 > t) {
                    break;
                }
            }
            k0 = k - 1;
            k1 = k;
            t -= mat->keys[k0].time[i] * 16;
            frac = (f32)t / (f32)((mat->keys[k1].time[i] - mat->keys[k0].time[i]) * 16);
        }

        if (i == 0) {
            // Only the first of the key's three colours is set, like in SetStaticMaterialTextures.
            for (j = 0; j < 1; j++) {
                c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx[j]];
                c1 = &CurScenePtr->colorArray[mat->keys[k1].colorIdx[j]];
                color.r = (1.0 - frac) * c0->r + frac * c1->r;
                color.g = (1.0 - frac) * c0->g + frac * c1->g;
                color.b = (1.0 - frac) * c0->b + frac * c1->b;
                color.a = (1.0 - frac) * c0->a + frac * c1->a;
                GXSetTevColor(GX_TEVREG0 + j, color);
            }
        }

        uv0 = &CurScenePtr->uvTransformArray[mat->keys[k0].uvTransformIdx[i]];
        uv1 = &CurScenePtr->uvTransformArray[mat->keys[k1].uvTransformIdx[i]];
        texRef = &CurScenePtr->textureRefArray[mat->texRefIdx[i]];
        wrap = (mat->wrapModes >> (i * 4)) & 0xF;
        uv = &lerped;
        lerped.scaleU = (1.0 - frac) * uv0->scaleU + frac * uv1->scaleU;
        lerped.scaleV = (1.0 - frac) * uv0->scaleV + frac * uv1->scaleV;
        lerped.transU = (1.0 - frac) * uv0->transU + frac * uv1->transU;
        lerped.transV = (1.0 - frac) * uv0->transV + frac * uv1->transV;
        lerped.rotDeg = (1.0 - frac) * uv0->rotDeg + frac * uv1->rotDeg;

        PSMTXIdentity(texMtx);
        texMtx[0][3] -= 0.5f + uv->transU;
        texMtx[1][3] -= 0.5f + uv->transV;
        if (uv->rotDeg != 0.0f) {
            MTXRotRad(tmp, 'z', (f32)(M_PI / 180.0) * uv->rotDeg);
            PSMTXConcat(tmp, texMtx, texMtx);
        }
        scaleT = (wrap & 8) ? 2.0f : 1.0f;
        scaleS = (wrap & 4) ? 2.0f : 1.0f;
        MTXScale(tmp, uv->scaleU * scaleS, uv->scaleV * scaleT, 1.0f);
        PSMTXConcat(tmp, texMtx, texMtx);
        texMtx[0][3] += (wrap & 4) ? 1.0f : 0.5f;
        texMtx[1][3] += (wrap & 8) ? 1.0f : 0.5f;
        texMtx[1][0] = -texMtx[1][0];
        texMtx[1][1] = -texMtx[1][1];
        texMtx[1][2] = -texMtx[1][2];
        texMtx[1][3] = 1.0f - texMtx[1][3];
        GXLoadTexMtxImm(texMtx, TexMtxIds[i], GX_MTX2x4);

        if (QvLoadMode != QV_MODE_FIXED_TEXGENS) {
            GXSetTexCoordGen(TexCoordIds[i], GX_TG_MTX2x4, TexGenSrcTable[(mat->texGenSrcs >> (i * 4)) & 0xF],
                             TexMtxIds[i]);
        }
        QvLoadTexture(*texRef, i, numLayers, wrap, (mat->header >> (numLayers * 2 + 8)) & 3);
    }
}

void SetMaterialRenderState(s32 idx) {
    Material* mat;
    s32 key;
    s32 fog;
    PAD_STACK(8);

    if (idx < -1) {
        CurRenderStateKey = -1;
        return;
    }
    if (idx < 0 || idx >= CurScenePtr->numMaterials || (mat = CurScenePtr->materialArray[idx]) == NULL) {
        GXSetBlendMode(GX_BM_NONE, GX_BL_ZERO, GX_BL_ZERO, GX_LO_CLEAR);
        GXSetColorUpdate(GX_TRUE);
        GXSetAlphaUpdate(GX_TRUE);
        GXSetDither(GX_TRUE);
        GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
        GXSetZCompLoc(GX_TRUE);
        GXSetCullMode(GX_CULL_FRONT);
        CurRenderStateKey = -1;
        return;
    }

    if (MATERIAL_KIND(mat->header) == 0) {
        key = mat->flags;
    } else if (MATERIAL_KIND(mat->header) == 1) {
        key = ((AnimatedMaterial*)mat)->flags;
    }
    key &= 0xFFF00;
    if (CurRenderStateKey == key) {
        return;
    }
    CurRenderStateKey = key;

    switch (key & 0x3F00) {
    case 0x100:
        GXSetZCompLoc(GX_FALSE);
        GXSetAlphaCompare(GX_GREATER, 0, GX_AOP_AND, GX_ALWAYS, 0);
        GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
        GXSetColorUpdate(GX_TRUE);
        GXSetAlphaUpdate(GX_TRUE);
        GXSetDither(GX_TRUE);
        break;
    case 0x200:
        GXSetZCompLoc(GX_FALSE);
        GXSetAlphaCompare(GX_GREATER, 250, GX_AOP_AND, GX_ALWAYS, 0);
        GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
        GXSetColorUpdate(GX_TRUE);
        GXSetAlphaUpdate(GX_TRUE);
        GXSetDither(GX_TRUE);
        break;
    case 0:
    default:
        if (QvLoadMode == QV_MODE_WATER_CLIP || QvLoadMode == QV_MODE_WATER_CLIP_NO_BAKE) {
            GXSetZCompLoc(GX_FALSE);
            GXSetAlphaCompare(GX_GREATER, 0, GX_AOP_AND, GX_ALWAYS, 0);
        } else {
            GXSetZCompLoc(GX_TRUE);
            GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
        }
        GXSetBlendMode(GX_BM_NONE, GX_BL_ZERO, GX_BL_ZERO, GX_LO_CLEAR);
        GXSetColorUpdate(GX_TRUE);
        GXSetAlphaUpdate(GX_TRUE);
        GXSetDither(GX_TRUE);
        break;
    }

    fog = CurFogType;
    if (fog != 0) {
        if (key & 0x20000) {
            fog = 0;
        }
        SetFogTypeOnly(fog);
    }
    if (key & 0x10000) {
        GXSetCullMode(GX_CULL_NONE);
    } else {
        GXSetCullMode(GX_CULL_FRONT);
    }
}

// TODO: registers: the `env` bit gets r4 where the original has r0; the final order is the original's.
// Cause, from mwcc_whatif (reversing this one pick matches): in the scheduling before colouring, at the cycle where
// both are ready, ours issues the `rlwinm` of the `key & 0x80` test (height 4: it feeds the `cmpwi` with latency
// 3) before the `neg` of `env` (height 3: `neg`, `subic`, `subfe`), so the test's value is live beside the bit and
// can't share r0. The original's graph needs the `env` chain one longer or the test one shorter.
// An inline `BOOL` helper for `env` fills PAD_STACK(8)'s frame exactly but leaves the register (copy propagated).
// Tried: the three statements before the test in other orders, `env` and `key` of other types, `env` from
// CurTevKey, `numLayers` from `mat`, rewrite_search (nothing), `env` as a ternary or `!!` (much worse), `0x100000U`,
// `key = key & 0xFF`, and the test on `(u8)key`.
// The scheduler prefers the test because its path to the block's end is longer than the `env` chain
// (`neg`, `subic`, `subfe`); the original's graph has the `env` chain at least as high.
// Also tried: `env` as s16/u16/s8/char, casts and no-op probes on `env` and the test, `(u32)(...) > 0`, a separate
// `mode = key & 0xFF`, the test on CurTevKey, an inline helper for the test; `static inline BOOL HasEnvMap(s32 key)`
// without PAD_STACK gives the same code and frame as now (a candidate for the frame's 8 bytes, not kept).
// Not a form the peephole folds later either (as InitReplayCameraShotsMaybe_800253d4's rounding was): `(key >> 20
// & 1) != 0` (extrwi), `(key & (1 << 20)) != 0` (same code), `key = (u8)key`, shift spellings of the bit or of
// `key &= 0xFF` (13 to 18 lines).
// Also `0 != (...)` (same), `((key >> 20) & 1) != 0` (2, 1 masked), `(u32)(key & 0x100000) >> 20` (10),
// `== 0x100000` (18), `env = FALSE; if (...) env = TRUE;` (92). The scheduler (select_ready_coloring_node in
// refs/mwcc Scheduler.c) compares the latest start cycle first, then how many conflicting nodes are already
// scheduled, and the height only after that, so a spelling that changes either of the first two also helps.
// 2026-12-16: asm_equiv proves it equivalent; mwcc_explain --bands finds no renumbering (best 1 of 1 wrong, no link
// set of up to 3 values), so the graph differs, as above. The pick rule leaves one shape: one cycle more on the
// `env` chain, so that the `neg` ties with the test at cycle 2 and wins by source order, while the `subfe` gets no
// dependent that is ready before the test's `cmpwi`. A dead `DEBUG_PRINT("env %d\n", (u8)env);` after numLayers
// (a `clrlwi` that the first scheduling sees and the colouring deletes) gives the bit r0, but the `subfe` then wins
// cycle 5 over the `cmpwi` by its count of dependents and the `lhz` of numLayers loses r0 (still 2 lines; matches with
// that one pick reversed). A copy into `env` that coalesces would make the same graph. Not kept: a fakematch.
// Also tried: print_probe and --arith, alone and on top of that print (nothing); dead casts and compares of `env`, of
// the bit, and of `env` with numLayers (the second input late enough) at each place; one `bit` local for both
// masks; `env = key & 0x100000; env = env != 0;` (91, registers).
// 2026-12-16: the ledger's prints were scored with wr/debugprint.h (each entry adds it), so their counts stand.
// 2026-12-17: the ledger replayed in pairs on today's source: no entry or pair goes below 2.
// 2026-12-17: with this block's instructions no source order or type can make the pick: at cycle 2 neither node is
// urgent, each makes one dependent ready (`subic`, `cmpwi`), and the test is higher (4 against 3). Moving the
// CurTevKey store too (5 orders, all 2 or worse), a mask into a new local (the mask then issues at cycle 0, same
// loss) and helpers for the key, the material or numLayers (by `idx`, by pointer) don't change it. The original had
// a node that the final code lost: after the `subfe` and also waiting on something issued after cycle 5 (the `lhz`,
// the `extrwi` or the `cmpwi`), or a cr0 writer before the test's `cmpwi`. Stripped-assert style dead compares of
// numLayers or env (`(void)(numLayers <= 8)`) were 13 to 105. `static inline BOOL TevKeyHasEnvMap(void)` on
// CurTevKey without PAD_STACK also keeps code and frame, like `HasEnvMap(key)`.
// 2026-12-17 (sweep): `env` as a ternary (`? TRUE : FALSE`, `? 1 : 0`) with PAD_STACK(8), (4) or none is 186;
// `key` as a ternary of the two kinds is 18 (23 without PAD_STACK; PAD_STACK(4) gives the same frame as 8);
// numLayers set inside the `key & 0x80` branch is 18. Ledger pairs: still 2.
// 2026-12-17 (fresh rewrite from the asm): came out as this source but for `key = flags; key &= 0xF000FF;` (18).
// A numLayers helper (`GetMaterialNumLayers(idx)` with a `mat` local, or `(Material*)` with an expression argument)
// fills PAD_STACK(8)'s 8 bytes, but its return copy stays as `mr r29` (numLayers has later values) and the bit keeps
// r4 (4 to 5); `mat = CurScenePtr->materialArray[idx];` again before numLayers: 2; a material-flags helper (here or
// in SetMaterialRenderState) 16 to 29; the code from the `key & 0x80` test on as an inline taking key, numLayers
// and env: 117 or worse. A copy into `env` can only vanish at colouring inside the coalesce window, so the lost
// node is not a copy into this `env` local.
// 2026-12-17 (inline temps): no `env` helper leaves a copy in the first schedule. The IR moves a single-read result
// or local into `env` (`return`, a `BOOL` local, the parameter assigned in the body, `*out =` through a pointer all
// give `subfe` straight into `env`, 2), and `key &= 0xFF` folded into such a helper is 8 to 13. Making `env` a
// parameter of an inline holding the code from the test on copies only parameters that the body assigns
// (numLayers), keeps the bit in r4, and its switch cases then copy `numTexGens = numStages` (117; 8 with registers masked).
// `!!` turns `env` into a temp (91, registers only), still with the test's `rlwinm` first. Without PAD_STACK both
// `HasEnvMap(key)` and the parameter-assigning one give the original frame (one or two unused 4-byte slots), so
// PAD_STACK(8) may stand for such a helper; it isn't swapped in, as it changes nothing else.
// TODO (2026-12-17): print_probe --casts --more-globals (cast reads of globals, 14100 variants): nothing.
void SetMaterialTevStages(s32 idx, s32 time) {
    Material* mat;
    s32 key;
    s32 i;
    s32 curStage;
    s32 tex;
    s32 numLayers;
    s32 env;
    s32 numStages;
    s32 numTexGens;
    s32 numBase;
    s32 numExtra;
    s32 stage;
    PAD_STACK(8);

    if (idx < -1) {
        CurTevKey = -1;
        return;
    }
    if (idx < 0 || idx >= CurScenePtr->numMaterials || (mat = CurScenePtr->materialArray[idx]) == NULL) {
        GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
        GXSetNumTexGens(0);
        GXSetNumTevStages(1);
        GXSetTevOp(GX_TEVSTAGE0, GX_PASSCLR);
        GXSetTevSwapMode(GX_TEVSTAGE0, GX_TEV_SWAP0, GX_TEV_SWAP0);
        CurTevKey = -1;
        return;
    }

    if (MATERIAL_KIND(mat->header) == 0) {
        key = mat->flags & 0xF000FF;
    } else if (MATERIAL_KIND(mat->header) == 1) {
        key = ((AnimatedMaterial*)mat)->flags & 0xF000FF;
    }
    if (key == CurTevKey) {
        return;
    }
    CurTevKey = key;
    env = (key & 0x100000) != 0;
    key &= 0xFF;
    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);

    if (key & 0x80) {
        numBase = key & 7;
        numExtra = numLayers - numBase;
        if (numBase == 0) {
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
            GXSetNumTexGens(0);
            GXSetNumTevStages(1);
            GXSetTevOp(GX_TEVSTAGE0, GX_PASSCLR);
            GXSetTevSwapMode(GX_TEVSTAGE0, GX_TEV_SWAP0, GX_TEV_SWAP0);
            return;
        }
        if (numBase == 1) {
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
            GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
            GXSetTevSwapMode(GX_TEVSTAGE0, GX_TEV_SWAP0, GX_TEV_SWAP0);
            stage = 1;
        } else {
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
            GXSetTevOp(GX_TEVSTAGE0, GX_REPLACE);
            GXSetTevSwapMode(GX_TEVSTAGE0, GX_TEV_SWAP0, GX_TEV_SWAP0);
            stage = 1;
            for (tex = 1; tex < numBase; tex++) {
                GXSetTevOrder(stage, tex, tex, GX_COLOR0A0);
                GXSetTevOp(stage, GX_DECAL);
                GXSetTevSwapMode(stage, GX_TEV_SWAP0, GX_TEV_SWAP0);
                stage++;
            }
            GXSetTevOrder(stage, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR0A0);
            GXSetTevColorIn(stage, GX_CC_ZERO, GX_CC_RASC, GX_CC_CPREV, GX_CC_ZERO);
            GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_RASA, GX_CA_APREV, GX_CA_ZERO);
            GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevSwapMode(stage, GX_TEV_SWAP0, GX_TEV_SWAP0);
            stage++;
        }
        for (i = 0; i < numExtra; i++) {
            curStage = stage + i;
            GXSetTevOrder(curStage, numBase + i, numBase + i, GX_COLOR0A0);
            GXSetTevColorIn(curStage, GX_CC_C0, GX_CC_CPREV, GX_CC_TEXC, GX_CC_ZERO);
            GXSetTevAlphaIn(curStage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_APREV);
            GXSetTevColorOp(curStage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(curStage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevSwapMode(curStage, GX_TEV_SWAP0, GX_TEV_SWAP0);
        }
        stage += numExtra;
        if (env) {
            AddEnvMapTevStage(stage, 4, 4);
            numLayers = 5;
            stage++;
        }
        if (QvLoadMode == QV_MODE_JETSKI && JetSkiDrawNoExtraStageMaybe == 0) {
            if (CurJetSkiObjIdxMaybe <= 1) {
                AddJetSkiSpecularStageBody(stage, numLayers, numLayers);
            } else {
                AddJetSkiSpecularStageBodyOther(stage, numLayers, numLayers);
            }
            stage++;
            numLayers++;
        }
        if (QvLoadMode == QV_MODE_JETSKI && JetSkiNoCourseLightMap == 0) {
            if (AddCourseLightMapTevStage(stage, numLayers, numLayers) != 0) {
                stage++;
                numLayers++;
            }
        }
        if ((QvLoadMode == QV_MODE_WATER_CLIP || QvLoadMode == QV_MODE_WATER_CLIP_NO_BAKE) && !(CurTevKey & 0x200000)) {
            AddWaterClipTevStages(stage, numLayers, numLayers);
            stage += 2;
            numLayers += 2;
        }
        GXSetNumTevStages(stage);
        GXSetNumTexGens(numLayers);
        return;
    }

    switch (key) {
        case 1:
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR0A0);
            GXSetTevOp(GX_TEVSTAGE0, GX_PASSCLR);
            GXSetTevSwapMode(GX_TEVSTAGE0, GX_TEV_SWAP0, GX_TEV_SWAP0);
            numStages = 1;
            numTexGens = 0;
            break;
        case 2:
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR_NULL);
            GXSetTevOp(GX_TEVSTAGE0, GX_REPLACE);
            GXSetTevSwapMode(GX_TEVSTAGE0, GX_TEV_SWAP0, GX_TEV_SWAP0);
            numStages = 1;
            numTexGens = 1;
            break;
        case 3:
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
            GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
            GXSetTevSwapMode(GX_TEVSTAGE0, GX_TEV_SWAP0, GX_TEV_SWAP0);
            numStages = 1;
            numTexGens = 1;
            break;
        case 12:
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR_NULL);
            GXSetTevOp(GX_TEVSTAGE0, GX_REPLACE);
            GXSetTevSwapMode(GX_TEVSTAGE0, GX_TEV_SWAP0, GX_TEV_SWAP0);
            GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR_NULL);
            GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_CPREV);
            GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_TEXA, GX_CA_APREV, GX_CA_ZERO);
            GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevSwapMode(GX_TEVSTAGE1, GX_TEV_SWAP0, GX_TEV_SWAP0);
            numStages = 2;
            numTexGens = 2;
            break;
        case 4:
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
            GXSetTevOp(GX_TEVSTAGE0, GX_DECAL);
            GXSetTevSwapMode(GX_TEVSTAGE0, GX_TEV_SWAP0, GX_TEV_SWAP0);
            numStages = 1;
            numTexGens = 1;
            break;
        case 5:
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR_NULL);
            GXSetTevOp(GX_TEVSTAGE0, GX_REPLACE);
            GXSetTevSwapMode(GX_TEVSTAGE0, GX_TEV_SWAP0, GX_TEV_SWAP0);
            GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR_NULL);
            GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_CPREV);
            GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_TEXA);
            GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevSwapMode(GX_TEVSTAGE1, GX_TEV_SWAP0, GX_TEV_SWAP0);
            GXSetTevOrder(GX_TEVSTAGE2, GX_TEXCOORD2, GX_TEXMAP2, GX_COLOR_NULL);
            GXSetTevColorIn(GX_TEVSTAGE2, GX_CC_CPREV, GX_CC_TEXC, GX_CC_APREV, GX_CC_ZERO);
            GXSetTevAlphaIn(GX_TEVSTAGE2, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
            GXSetTevColorOp(GX_TEVSTAGE2, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(GX_TEVSTAGE2, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevSwapMode(GX_TEVSTAGE2, GX_TEV_SWAP0, GX_TEV_SWAP0);
            GXSetTevOrder(GX_TEVSTAGE3, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
            GXSetTevColorIn(GX_TEVSTAGE3, GX_CC_ZERO, GX_CC_RASC, GX_CC_CPREV, GX_CC_ZERO);
            GXSetTevAlphaIn(GX_TEVSTAGE3, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_TEXA);
            GXSetTevColorOp(GX_TEVSTAGE3, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(GX_TEVSTAGE3, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevSwapMode(GX_TEVSTAGE3, GX_TEV_SWAP0, GX_TEV_SWAP0);
            numStages = 4;
            numTexGens = 3;
            break;
        case 6:
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR_NULL);
            GXSetTevOp(GX_TEVSTAGE0, GX_REPLACE);
            GXSetTevSwapMode(GX_TEVSTAGE0, GX_TEV_SWAP0, GX_TEV_SWAP0);
            GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR0A0);
            GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_CPREV, GX_CC_TEXC, GX_CC_RASA, GX_CC_ZERO);
            GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_APREV);
            GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevSwapMode(GX_TEVSTAGE1, GX_TEV_SWAP0, GX_TEV_SWAP0);
            GXSetTevOrder(GX_TEVSTAGE2, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR0A0);
            GXSetTevColorIn(GX_TEVSTAGE2, GX_CC_ZERO, GX_CC_CPREV, GX_CC_RASC, GX_CC_ZERO);
            GXSetTevAlphaIn(GX_TEVSTAGE2, GX_CA_ZERO, GX_CA_APREV, GX_CA_RASA, GX_CA_ZERO);
            GXSetTevColorOp(GX_TEVSTAGE2, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(GX_TEVSTAGE2, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevSwapMode(GX_TEVSTAGE2, GX_TEV_SWAP0, GX_TEV_SWAP0);
            numStages = 3;
            numTexGens = 2;
            break;
        case 7:
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR_NULL);
            GXSetTevOp(GX_TEVSTAGE0, GX_REPLACE);
            GXSetTevSwapMode(GX_TEVSTAGE0, GX_TEV_SWAP0, GX_TEV_SWAP0);
            GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR_NULL);
            GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_CPREV, GX_CC_C2, GX_CC_A2, GX_CC_ZERO);
            GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_TEXA);
            GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevSwapMode(GX_TEVSTAGE1, GX_TEV_SWAP0, GX_TEV_SWAP0);
            numStages = 2;
            numTexGens = 2;
            break;
        case 8:
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR_NULL);
            GXSetTevOp(GX_TEVSTAGE0, GX_REPLACE);
            GXSetTevSwapMode(GX_TEVSTAGE0, GX_TEV_SWAP0, GX_TEV_SWAP0);
            GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR_NULL);
            GXSetTevOp(GX_TEVSTAGE1, GX_MODULATE);
            GXSetTevSwapMode(GX_TEVSTAGE1, GX_TEV_SWAP0, GX_TEV_SWAP0);
            GXSetTevColorIn(GX_TEVSTAGE2, GX_CC_CPREV, GX_CC_C2, GX_CC_A2, GX_CC_ZERO);
            GXSetTevAlphaIn(GX_TEVSTAGE2, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_APREV);
            GXSetTevColorOp(GX_TEVSTAGE2, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(GX_TEVSTAGE2, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevSwapMode(GX_TEVSTAGE2, GX_TEV_SWAP0, GX_TEV_SWAP0);
            numStages = 3;
            numTexGens = 2;
            break;
        case 9:
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR0A0);
            GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_RASC, GX_CC_C2, GX_CC_A2, GX_CC_ZERO);
            GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_RASA);
            GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevSwapMode(GX_TEVSTAGE0, GX_TEV_SWAP0, GX_TEV_SWAP0);
            numStages = 1;
            numTexGens = 0;
            break;
        case 11:
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
            GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_TEXC, GX_CC_C2, GX_CC_A2, GX_CC_ZERO);
            GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_TEXA);
            GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevSwapMode(GX_TEVSTAGE0, GX_TEV_SWAP0, GX_TEV_SWAP0);
            numStages = 1;
            numTexGens = 1;
            break;
        case 10:
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR_NULL);
            GXSetTevOp(GX_TEVSTAGE0, GX_REPLACE);
            GXSetTevSwapMode(GX_TEVSTAGE0, GX_TEV_SWAP0, GX_TEV_SWAP0);
            GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR_NULL);
            GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_CPREV, GX_CC_TEXC, GX_CC_A2, GX_CC_ZERO);
            GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_APREV, GX_CA_TEXA, GX_CA_A2, GX_CA_ZERO);
            GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevSwapMode(GX_TEVSTAGE1, GX_TEV_SWAP0, GX_TEV_SWAP0);
            numStages = 2;
            numTexGens = 2;
            break;
    case 0:
    default:
        GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR0A0);
        GXSetTevOp(GX_TEVSTAGE0, GX_PASSCLR);
        GXSetTevSwapMode(GX_TEVSTAGE0, GX_TEV_SWAP0, GX_TEV_SWAP0);
        numStages = 1;
        numTexGens = 0;
        break;
    }

    if (env) {
        AddEnvMapTevStage(numStages, numTexGens, numTexGens);
        numStages++;
        numTexGens++;
    }
    if (QvLoadMode == QV_MODE_JETSKI && JetSkiDrawNoExtraStageMaybe == 0) {
        if (CurJetSkiObjIdxMaybe <= 1) {
            AddJetSkiSpecularStageBody(numStages, numTexGens, numTexGens);
        } else {
            AddJetSkiSpecularStageBodyOther(numStages, numTexGens, numTexGens);
        }
        numStages++;
        numTexGens++;
    }
    if (QvLoadMode == QV_MODE_JETSKI) {
        if (AddCourseLightMapTevStage(numStages, numTexGens, numTexGens) != 0) {
            numStages++;
            numTexGens++;
        }
    }
    if ((QvLoadMode == QV_MODE_WATER_CLIP || QvLoadMode == QV_MODE_WATER_CLIP_NO_BAKE) && !(CurTevKey & 0x200000)) {
        AddWaterClipTevStages(numStages, numTexGens, numTexGens);
        numStages += 2;
        numTexGens += 2;
    }
    GXSetNumTevStages(numStages);
    GXSetNumTexGens(numTexGens);
}

// `fov / 2.0f` is the spelling that gets the operands of the multiply right.
void GetFrustumPlanes(f32 fov, f32 aspect, f32 nearZ, f32 farZ, FrustumPlanes* out, Vec* camPos, Vec* camForward, Vec* camUp) {
    Vec pos;
    Vec forward;
    Vec up;
    Vec right;
    Vec corners[4];
    Vec normal;
    f64 angle;
    f32 tanY;
    f32 tanX;
    f32 cosine;
    Vec point;
    s32 i;

    angle = 3.14159 * (fov / 2.0f) / 180.0;
    pos = *camPos;
    forward = *camForward;
    up = *camUp;
    cosine = cosf(angle);
    tanY = sinf(angle) / cosine;
    tanX = tanY * aspect;
    PSVECNormalize(&forward, &forward);
    PSVECCrossProduct(&up, &forward, &right);
    PSVECNormalize(&right, &right);
    PSVECCrossProduct(&forward, &right, &up);
    PSVECNormalize(&up, &up);

    corners[0].x = forward.x + tanY * up.x + tanX * right.x;
    corners[0].y = forward.y + tanY * up.y + tanX * right.y;
    corners[0].z = forward.z + tanY * up.z + tanX * right.z;
    corners[1].x = forward.x - tanY * up.x + tanX * right.x;
    corners[1].y = forward.y - tanY * up.y + tanX * right.y;
    corners[1].z = forward.z - tanY * up.z + tanX * right.z;
    corners[2].x = forward.x - tanY * up.x - tanX * right.x;
    corners[2].y = forward.y - tanY * up.y - tanX * right.y;
    corners[2].z = forward.z - tanY * up.z - tanX * right.z;
    corners[3].x = forward.x + tanY * up.x - tanX * right.x;
    corners[3].y = forward.y + tanY * up.y - tanX * right.y;
    corners[3].z = forward.z + tanY * up.z - tanX * right.z;

    for (i = 0; i < 4; i++) {
        PSVECCrossProduct(&corners[i], &corners[(i + 1) & 3], &normal);
        PSVECNormalize(&normal, &normal);
        out->sides[i].normal.x = normal.x;
        out->sides[i].normal.y = normal.y;
        out->sides[i].normal.z = normal.z;
        out->sides[i].d = -PSVECDotProduct(&normal, &pos);
    }

    for (i = 0; i < 2; i++) {
        point.x = pos.x + forward.x * (i ? farZ : nearZ);
        point.y = pos.y + forward.y * (i ? farZ : nearZ);
        point.z = pos.z + forward.z * (i ? farZ : nearZ);
        out->nearFar[i].normal.x = forward.x * (i * 2 - 1);
        out->nearFar[i].normal.y = forward.y * (i * 2 - 1);
        out->nearFar[i].normal.z = forward.z * (i * 2 - 1);
        out->nearFar[i].d = -(point.x * out->nearFar[i].normal.x + point.y * out->nearFar[i].normal.y +
                              point.z * out->nearFar[i].normal.z);
    }
}

s32 BinViewMakeObjSetupDL(QvStruct* qv, s32 size) {
    Scene* scene = qv->scenePtr;
    s32 i;
    u8* limit;
    s32 j;
    s32 kind;
    s32 mat;
    u8* dl;
    DisplayList* record;
    DisplayList* record2;
    DisplayList* recordsEnd;
    s32 count;
    BinObj* obj;
    DisplayList* records2End;
    s32 recordsSize;
    s32 ret;

    for (i = count = 0; i < scene->numObjects; i++) {
        GeomStruct* geom = (GeomStruct*)scene->objectPtrArray[i];

        if (geom == NULL) {
            continue;
        }
        kind = geom->type & 0xFF;
        if (kind == 0 || kind == 5 || kind == 6) {
            for (j = 0; j < geom->numSubMeshes; j++) {
                if (geom->subMeshes[j].dlSize32 != 0) {
                    mat = geom->subMeshes[j].materialIdx;
                    if (mat < 0 || MATERIAL_KIND(scene->materialArray[mat]->header) != 1) {
                        count++;
                    }
                }
            }
        }
    }
    if (count == 0) {
        return 0;
    }
    DCFlushRange(qv->scenePtr, qv->sceneSizeBytes);

    record = qv->setupDLListP;
    recordsSize = count * sizeof(DisplayList);
    recordsEnd = (DisplayList*)((u8*)record + recordsSize);
    dl = (u8*)OSRoundUp32B((u8*)recordsEnd + 0x40);
    if (QvLoadMode == QV_MODE_TWO_SETUP_DLS) {
        dl += ((count + 1) << 4) & ~0x1F;
    }
    if (size != 0) {
        limit = (u8*)qv->setupDLListP + size;
    } else {
        limit = (u8*)qv->scenePtr + qv->sceneSizeBytes;
    }

    for (i = 0; i < scene->numObjects; i++) {
        obj = scene->objectPtrArray[i];

        if (obj == NULL) {
            continue;
        }
        if ((obj->type & 0xF0) != 0) {
            continue;
        }
        switch (obj->type & 0xF) {
        case 0:
        case 5:
        case 6:
            if (QvLoadMode == QV_MODE_TWO_SETUP_DLS) {
                record2 = (DisplayList*)((u8*)record + recordsSize);
                records2End = (DisplayList*)((u8*)recordsEnd + recordsSize);
                QvLoadMode = QV_MODE_WATER_CLIP_NO_BAKE;
                ret = EditMeshMakeObjSetupDL(scene, obj, &record2, records2End, &dl, limit);
                QvLoadMode = QV_MODE_TWO_SETUP_DLS;
                if (ret < 0) {
                    break;
                }
            }
            if (QvLoadMode == QV_MODE_JETSKI) {
                if (scene->numObjects == 5) {
                    JetSkiDrawNoExtraStageMaybe = 0;
                }
                CurJetSkiObjIdxMaybe = i;
            }
            ret = EditMeshMakeObjSetupDL(scene, obj, &record, recordsEnd, &dl, limit);
            if (QvLoadMode == QV_MODE_JETSKI) {
                JetSkiDrawNoExtraStageMaybe = 1;
            }
            break;
        default:
            ret = 0;
            break;
        }
        if (ret < 0) {
            OSReport("BinViewMakeObjSetupDL: error, cannot make setup DL for obj %d\n", i);
            return -1;
        }
    }

    if (size == 0) {
        qv->totalSizeAligned32 = OSRoundUp32B((u32)dl - (u32)qv->scenePtr);
    } else if ((s32)((u32)dl - (u32)qv->setupDLListP) > size) {
        OSPanic(__FILE__, 2354, "BinViewMakeObjSetupDL: warning, final size > calculated size\n");
    }
    return count;
}

s32 GetSizeOfSetupDLListP(QvStruct* qv) {
    Scene* scene = qv->scenePtr;
    s32 i;
    s32 count;
    s32 j;
    s32 kind;
    s32 mat;
    s32 size;
    BinObj* obj;

    for (i = count = 0; i < scene->numObjects; i++) {
        GeomStruct* geom = (GeomStruct*)scene->objectPtrArray[i];

        if (geom == NULL) {
            continue;
        }
        kind = geom->type & 0xFF;
        if (kind == 0 || kind == 5 || kind == 6) {
            for (j = 0; j < geom->numSubMeshes; j++) {
                if (geom->subMeshes[j].dlSize32 != 0) {
                    mat = geom->subMeshes[j].materialIdx;
                    if (mat < 0 || MATERIAL_KIND(scene->materialArray[mat]->header) != 1) {
                        count++;
                    }
                }
            }
        }
    }
    if (count == 0) {
        return 0;
    }
    size = OSRoundUp32B(count * sizeof(DisplayList) + 0x40);
    if (QvLoadMode == QV_MODE_TWO_SETUP_DLS) {
        size += ((count + 1) << 4) & ~0x1F;
    }
    for (i = 0; i < scene->numObjects; i++) {
        obj = scene->objectPtrArray[i];
        if (obj == NULL) {
            continue;
        }
        if ((obj->type & 0xF0) != 0) {
            continue;
        }
        switch (obj->type & 0xF) {
        case 0:
        case 5:
        case 6:
            if (QvLoadMode == QV_MODE_JETSKI) {
                if (scene->numObjects == 5) {
                    JetSkiDrawNoExtraStageMaybe = 0;
                }
                CurJetSkiObjIdxMaybe = i;
            }
            size += GetSetupDLSizeForObject(scene, obj);
            if (QvLoadMode == QV_MODE_JETSKI) {
                JetSkiDrawNoExtraStageMaybe = 1;
            }
            if (QvLoadMode == QV_MODE_TWO_SETUP_DLS) {
                QvLoadMode = QV_MODE_WATER_CLIP_NO_BAKE;
                size += GetSetupDLSizeForObject(scene, obj);
                QvLoadMode = QV_MODE_TWO_SETUP_DLS;
            }
            break;
        }
    }
    return size;
}
