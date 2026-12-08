#include <dolphin.h>
#include <math.h>
#include "placeholder.h"
#include <wr/debugprint.h>
#include <wr/course.h>
#include <wr/scene.h>
#include <wr/quickview.h>
#include <wr/binView.h>
#include <wr/ptclObj.h>
#include <wr/waveDraw.h>
#include <wr/wrjetskidraw.h>

// BinView: loads a scene from a .bin blob, sets up the GX state of its materials, and has the setup display lists of
// its meshes baked by editMesh.c.

#define M_PI 3.14159265358979323846

extern s32 CurFogType;

s32 JetSkiDrawNoExtraStageMaybe = 1;

// .sbss globals come out in reverse declaration order
Scene* CurScenePtr;
s32 lbl_80691338; // only written
s16 lbl_80691334; // set by wrCourse
u32 CurJetSkiObjIdxMaybe;
s32 CurTevKey;
s32 CurRenderStateKey;
s32 lbl_80691324; // set by wrjetskidraw
s32 QvLoadMode;

// SetMaterialRenderState inlines this, so it is in this file and not at the end of quickView.c.
void SetFogTypeOnly(GXFogType type) {
    GXWGFifo.u8 = 0x61;
    GXWGFifo.u32 = 0xFEE00000;
    GXWGFifo.u8 = 0x61;
    GXWGFifo.u32 = 0xF1000000 | (type << 21);
}

// TODO: registers: size and the string base have each other's registers (r30, r29).
// The EditMeshInit cases read scene->objectPtrArray[i] again (55 to 18 wrong lines) where PtclObjInit takes obj:
// reading it in all three, or no obj at all, is worse. Check this mix if a better spelling turns up.
// Tried after that: obj only in the PtclObjInit case, u32 length, rewrite_search, every declaration order, the read
// assigned in the if, OSRoundUp32B in the call, the relocation as a static inline helper (27), 3 min of permuter,
// a separate counter for the second loop in every declaration place (no change), one for the first loop instead
// (the second's i then a named local; same count, 1 more structural line), `ret` or `length` as the first loop's
// counter; mwcc_whatif finds no decision whose reversal brings it closer.
// The cause is the colouring order: the original colours size after the second loop's i and before scene, which
// in simplify pass 2 (ascending numbers) needs size numbered between that i and the loop's induction pointer, as
// a temp would be, or that i numbered between scene and size; a parameter and named locals can't be either.
// Confirmed: `s32 size = bufSize;` declared first with the parameter renamed, and a fresh counter for the second
// loop, give every register (18 to 1 wrong line; the copy alone or a later web as the counter: 18), but the
// pointer's `li` is then not shared with the counter's (only a later web's `li` is). So the original's size is an
// @ object made before i's later web: a later web of size would be (size is used first), but the parameter's
// value reaches the return when filename is NULL, so it is one web. The copy is a fakematch (variants ledger).
// Lead: the first two messages say "BinViewLoad" and the others "loadBinScene", so this may be BinViewLoad (the
// checks) returning a static inline loadBinScene (the rest), which writes its parameter size and so gives it an @
// object (the symbol renamed in symbols.txt and the header). It gives size, filename, scene and the string
// base the original's registers, but the inline's result temp coalesces with size, so the DVD error returns write
// size's register instead of r3 (95 wrong lines, with PAD_STACK(8) in BinViewLoad and a fresh counter j for the
// second loop; with that coalesce reversed by mwcc_whatif, 22, 7 with registers masked: the second loop's j and
// pointer swapped, the first loop's volatile registers, and fileInfo 4 bytes lower). No spelling found that keeps
// the result temp apart: assigning the call to size, a u32 or int inline, GC/1.0 and 1.1 all give the same 95.
// mwcc_explain's creation-order search agrees: the second loop's i numbered between scene and size alone gives
// every register.
s32 loadBinScene(char* filename, Scene* scene, s32 size) {
    DVDFileInfo fileInfo;
    s32 length;
    s32 rounded;
    s32 i;
    s32 ret;
    BinObj* obj;
    PAD_STACK(4);

    if (scene == NULL || size <= 0) {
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
        rounded = OSRoundUp32B(length);
        if (length > size) {
            OSReport("loadBinScene: error, not sufficient memory buffer\n");
            DVDClose(&fileInfo);
            return -1;
        }
        size = DVDReadPrio(&fileInfo, scene, rounded, 4, 2);
        if (length != size) {
            OSReport("loadBinScene: error, fail to read in data file (%d, %d)\n", size, length);
            DVDClose(&fileInfo);
            return -1;
        }
        DVDClose(&fileInfo);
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

    numLayers = MATERIAL_NUM_LAYERS(mat->header);
    GXSetTevColor(GX_TEVREG0, CurScenePtr->colorArray[mat->colorIdx[0]]);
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

// TODO: 7 wrong lines (2 with registers masked). The print of the key times after GXSetTevColor gives the
// original's `add r16, mat, k0 * 0x26; lhz 0x34(r16)` in saved registers (its reads keep `mat + k0 * 0x26` an IR
// common subexpression live across the call; 12 to 7, with `t` declared before k0). A print of the keys' colorIdx
// there gives 14, of the raw times 14; without a print, key pointer locals and a color lerp inline were copy
// propagated back to `lhzx`.
// Left: the original loads the u8-to-float magic first of the hoisted float constants (ours loads the
// degrees-to-radians factor first), and swaps r3/r4 on the `mulli` of k1 and the CurScenePtr load after the call;
// mwcc_whatif.py brings the constants closer by keeping the copies of the magic constant into each u8
// conversion, which ours removes: keeping any single one of those copies gives 4 wrong lines (0 masked).
// It is not the order code motion hoists them in (2026-12-08): the double 1.0, hoisted from the `i == 0` block
// before the magic, comes after the factor in the original as in ours, so no block order gives the original's.
// The magic's lfd needs more height in the preheader's first scheduling (mwcc_whatif: the magic first at the
// cycle-0 tie, or a kept copy of it, which code motion hoists after it and the colouring coalesces): the
// original had a dependent of the magic there that the final code doesn't show.
// rewrite_search (664 rewrites) found nothing.
// Why (2026-12-08, refs/mwcc): code motion hoists in the order of the loop's block list, which LoopDetection builds
// by prepending, so the rotation block's factor comes first; the 1.0 and the magic both come from the colour block,
// 1.0 first, and value numbering turns every later magic load there into a copy of the first, which copy propagation
// removes (can_propagate_copy_to_use: the use is an fsub in the same block). A copy stays only when its use is
// itself a copy or is in another block, which straight-line conversions can't give: the original's colour code
// had another shape (a join or a block of its own for one conversion) that the final code doesn't show.
// Tried then: the four channels as a loop (not unrolled, 110), as u8 array indices (same code), a degrees-to-radians
// local (45-46; the permuter's best in 5 minutes, at the loop top), all in the ledger.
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
            c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx];
            c1 = &CurScenePtr->colorArray[mat->keys[k1].colorIdx];
            color.r = (1.0 - frac) * c0->r + frac * c1->r;
            color.g = (1.0 - frac) * c0->g + frac * c1->g;
            color.b = (1.0 - frac) * c0->b + frac * c1->b;
            color.a = (1.0 - frac) * c0->a + frac * c1->a;
            GXSetTevColor(GX_TEVREG0, color);
            DEBUG_PRINT("time %d -> %d\n", mat->keys[k0].time[i] * 16, mat->keys[k1].time[i] * 16);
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
        if (QvLoadMode == QV_MODE_JETSKI && lbl_80691324 == 0) {
            if (AddProjectedOverlayStageMaybe_8001f69c(stage, numLayers, numLayers) != 0) {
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
        if (AddProjectedOverlayStageMaybe_8001f69c(numStages, numTexGens, numTexGens) != 0) {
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
