#include <dolphin.h>
#include <charPipeline/texPalette.h>
#include <wr/filecontents.h>
#include <wr/jetski.h>
#include <wr/scene.h>
#include <wr/weatherparams.h>
#include <wr/quickview.h>
#include <wr/editMesh.h>
#include <wr/waveDraw.h>
#include <wr/wrMain.h>
#include <wr/wrjetskishadow.h>

// Despite the file name, this is not a shadow: it renders player 1's jetski and rider, mirrored,
// into a texture (JetSkiShadowTexData) that the water draws as the jetski's reflection
// (SetupJetSkiShadowDraw, DrawJetSkiShadow). Its error message says "REFLECTION TEXTURE".

#define FALLEN 31 // RiderAnim

extern s16 KeepCourseDataLoadedMaybe;
extern s16 CourseId;
extern s16 TransitionStateMaybe;
extern WeatherParams* CurWeatherParams;
extern AramFile TextureBinAramFiles[];
extern JetSki JetSkis[];
extern Scene* CurScenePtr;
extern TEXPalettePtr CurTexPalette;
extern u32 GXPosMtxIds[];
extern Mtx sJetSkiViewPosMtx[];
extern s8 JetSkiLodPerWindow[4][8];

GXTexObj JetSkiShadowTplTexObjs[2]; // from shadow.tpl, used by SetupJetSkiShadowDraw
GXTexObj JetSkiShadowTexObj;
Mtx44 FullscreenProjMtxMaybe;           // set by wrjetskidraw
Mtx Player1JetSkiReflectionPartMtxs[20]; // set by wrjetskidraw

// Declared in reverse of their .sbss order
void* JetSkiShadowTexData;
GXColor WeatherClearColor; // copy clear color, set by wrWeather
f32 lbl_80691DD4;
f32 lbl_80691DD0; // scroll of the indirect texture in SetupJetSkiShadowDraw
TEXPalettePtr JetSkiShadowTpl;
u16 JetSkiShadowTexSize;

void InitJetSkiShadow(void) {
    if (KeepCourseDataLoadedMaybe != 1) {
        JetSkiShadowTpl = CopyARAMToSRAM(TextureBinAramFiles[3].aramAddr, TextureBinAramFiles[3].length);
        UnpackTexPalette(JetSkiShadowTpl);
        if (JetSkiShadowTpl->numDescriptors < 2) {
            OSPanic(__FILE__, 132, "shadow.tpl doesn't contain enough textures!\n");
        }
        TEXGetGXTexObjFromPalette(JetSkiShadowTpl, &JetSkiShadowTplTexObjs[0], 0);
        TEXGetGXTexObjFromPalette(JetSkiShadowTpl, &JetSkiShadowTplTexObjs[1], 1);
        GXInitTexObjWrapMode(&JetSkiShadowTplTexObjs[0], GX_CLAMP, GX_CLAMP);
        lbl_80691DD0 = 0.0f;
        lbl_80691DD4 = 0.0f;
        if (CourseId == 4) { // Aspen Lake
            JetSkiShadowTexSize = 256;
        } else {
            JetSkiShadowTexSize = 128;
        }
        JetSkiShadowTexData = OSAlloc(2 * JetSkiShadowTexSize * JetSkiShadowTexSize);
        if (JetSkiShadowTexData == NULL) {
            OSPanic(__FILE__, 150, "ERROR: UNABLE TO ALLOCATE MEMORY FOR REFLECTION TEXTURE!\n");
        }
        GXInitTexObj(&JetSkiShadowTexObj, JetSkiShadowTexData, JetSkiShadowTexSize, JetSkiShadowTexSize,
                     GX_TF_RGB5A3, GX_CLAMP, GX_CLAMP, GX_FALSE);
    }
}

void FreeJetSkiShadow(void) {
    if (JetSkiShadowTpl != NULL) {
        TEXReleasePalette(&JetSkiShadowTpl);
    }
    JetSkiShadowTpl = NULL;
    OSFree(JetSkiShadowTexData);
    JetSkiShadowTexData = NULL;
}

// TODO: register allocation in the last draw loop: the original has the LOD table address, count
// and the submesh counter in r30, r29, r28; ours in r29, r28, r30. With j as that loop's counter
// instead of i, more registers differ.
// Also tried: a new counter `k` at every declaration position, `i`/`j` as the outer counter with
// `first` as the start, every position of `i` and of `j`, and rewrite_search (nothing).
// mwcc_explain: count is coloured early (high degree) and takes r28, which the second loop's counter
// claimed; in the original the last loop's counter must be coloured before the hoisted LOD address.
// No declaration order or single value created elsewhere fixes it, and no mwcc_whatif reversal helps.
// Also tried: a static inline for the two identical submesh loops (frame grows; try_variants 20 to 138), count as a
// ternary or in j, `int`/`u16` count, every inner/outer counter pair of the two loops with a new `k`,
// 5 minutes of permuter (nothing below the base score).
// Also tried (2026-12): a while loop, a SubMesh pointer, count before the matrix loop or as `-= 3`, i/j swapped
// in each of the four loops (16 combinations), a new counter and/or a second obj at every declaration position
// (none below 10 masked). mwcc_explain's annealing (100000 iterations, seeds 2 and 3) gives every register only with
// the counter numbered next to obj plus one more neighbour for it or for first, which no spelling found gives.
// Also tried: block-scope declarations (obj, the inner counter or count in the loop or if blocks), first as a
// ternary, either if/else inverted, JetSkiLodPerWindow as [4][8] like wave.c (no change).
// Also tried: static inlines for the water clip block or one submesh (same code), for one object's submesh loop
// (10 to 24 in the last loop alone, 95 in both), count kept in i with j as the last inner counter, the matrix loop
// counting in j or in count (19 to 28), and 15 more minutes of permuter. mwcc_explain's annealing with link edits
// (seed 7) needs the counter numbered just after obj and also live beside the second loop's outer counter.
// Also tried: j as the last inner counter with all 720 orders of the six locals, `scene` and CurScenePtr
// assigned in other orders or statements, color's r/g/b set late (all 10 or worse); rewrite_search again (nothing).
void RenderP1JetSkiShadowTexture(void) {
    Mtx mv;
    Mtx44 proj;
    GXColor color = { 255, 255, 255, 64 };
    f32 savedProj[7];
    f32 savedViewport[6];
    Scene* scene;
    s32 i;
    s32 j;
    GeomStruct* obj;
    s32 count;
    s32 first;

    GXSetAlphaUpdate(GX_TRUE);
    if (CurWeatherParams->jetSkiReflectionAlpha == 0 || TransitionStateMaybe != -1) {
        return;
    }
    color.a = CurWeatherParams->jetSkiReflectionAlpha;

    GXGetProjectionv(savedProj);
    GXGetViewportv(savedViewport);
    GXSetViewport(0.0f, 0.0f, JetSkiShadowTexSize, JetSkiShadowTexSize, 0.0f, 1.0f);
    GXSetScissor(0, 0, JetSkiShadowTexSize, JetSkiShadowTexSize);
    GXSetPixelFmt(GX_PF_RGBA6_Z24, GX_ZC_LINEAR);
    GXPixModeSync();
    GXSetTexCopyDst(JetSkiShadowTexSize, JetSkiShadowTexSize, GX_TF_RGB5A3, GX_FALSE);
    GXSetTexCopySrc(0, 0, JetSkiShadowTexSize, JetSkiShadowTexSize);

    // Clear the texture: a transparent quad, then an opaque white outline
    MTXOrtho(proj, 64.0f, -64.0f, -64.0f, 64.0f, 1.0f, 2000.0f);
    MTXIdentity(mv);
    GXSetProjection(proj, GX_ORTHOGRAPHIC);
    GXLoadPosMtxImm(mv, GX_PNMTX0);
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    GXSetDstAlpha(GX_FALSE, 0);
    GXSetNumTexGens(0);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_DISABLE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetNumTevStages(1);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevOp(GX_TEVSTAGE0, GX_PASSCLR);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
    GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition3s16(-64, 64, -10);
    GXColor4u8(0, 0, 0, 0);
    GXPosition3s16(-64, -64, -10);
    GXColor4u8(0, 0, 0, 0);
    GXPosition3s16(64, -64, -10);
    GXColor4u8(0, 0, 0, 0);
    GXPosition3s16(64, 64, -10);
    GXColor4u8(0, 0, 0, 0);
    GXEnd();
    GXSetZMode(GX_TRUE, GX_ALWAYS, GX_TRUE);
    GXBegin(GX_LINESTRIP, GX_VTXFMT0, 4);
    GXPosition3s16(-63, 64, -10);
    GXColor4u8(255, 255, 255, 0);
    GXPosition3s16(-63, -63, -10);
    GXColor4u8(255, 255, 255, 0);
    GXPosition3s16(64, -63, -10);
    GXColor4u8(255, 255, 255, 0);
    GXPosition3s16(64, 64, -10);
    GXColor4u8(255, 255, 255, 0);
    GXEnd();

    // Draw the jetski with its texture colors and the weather's alpha
    GXSetProjection(FullscreenProjMtxMaybe, GX_PERSPECTIVE);
    GXSetTevKColor(GX_KCOLOR0, color);
    GXSetTevKColorSel(GX_TEVSTAGE0, GX_TEV_KCSEL_K0);
    GXSetTevKAlphaSel(GX_TEVSTAGE0, GX_TEV_KASEL_K0_A);
    GXSetNumChans(0);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_KONST);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXSetNumTexGens(3);
    GXSetNumTevStages(3);

    scene = CurScenePtr = JetSkis[0].qvStructs[3].scenePtr;
    CurTexPalette = JetSkis[0].qvStructs[3].texPalette;
    if (JetSkis[0].anim != FALLEN) {
        for (i = 0; i < 10; i++) {
            GXLoadPosMtxImm(Player1JetSkiReflectionPartMtxs[i], GXPosMtxIds[i]);
        }
        for (i = 0; i < 10; i++) {
            obj = (GeomStruct*)scene->objectPtrArray[i];
            for (j = 0; j < obj->numSubMeshes; j++) {
                SetSubMeshVtxDescFmtAndArrays(obj, j);
                SetMaterialTextures(obj->subMeshes[j].materialIdx, 0);
                if (JetSkiLodPerWindow[0][0] % 4 != 2) {
                    LoadWaterClipTexMtxs(sJetSkiViewPosMtx[i]);
                    AddWaterClipTevStages(1, 1, 1);
                }
                GXCallDisplayList(obj->subMeshes[j].dl->data, obj->subMeshes[j].dl->size);
            }
        }
    }

    if (JetSkis[0].anim != FALLEN) {
        first = 10;
    } else {
        first = 17;
    }
    for (i = first; i < 20; i++) {
        GXLoadPosMtxImm(Player1JetSkiReflectionPartMtxs[i], GXPosMtxIds[i % 10]);
    }
    if (JetSkis[0].dolphinMode == 1) {
        count = scene->numObjects - 3;
    } else {
        count = scene->numObjects;
    }
    for (; first < count; first++) {
        obj = (GeomStruct*)scene->objectPtrArray[first];
        for (i = 0; i < obj->numSubMeshes; i++) {
            SetSubMeshVtxDescFmtAndArrays(obj, i);
            SetMaterialTextures(obj->subMeshes[i].materialIdx, 0);
            if (JetSkiLodPerWindow[0][0] % 4 != 2) {
                LoadWaterClipTexMtxs(sJetSkiViewPosMtx[first]);
                AddWaterClipTevStages(1, 1, 1);
            }
            GXCallDisplayList(obj->subMeshes[i].dl->data, obj->subMeshes[i].dl->size);
        }
    }

    GXSetZCompLoc(GX_TRUE);
    if (CourseId == 2) {
        GXColor clear = { 0, 0, 0, 0 };
        GXSetCopyClear(clear, 0xFFFFFF);
    }
    GXCopyTex(JetSkiShadowTexData, GX_TRUE);
    GXPixModeSync();
    GXSetPixelFmt(GX_PF_RGB8_Z24, GX_ZC_LINEAR);
    GXPixModeSync();
    GXSetCurrentMtx(GX_PNMTX0);
    GXSetZCompLoc(GX_TRUE);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetViewport(savedViewport[0], savedViewport[1], savedViewport[2], savedViewport[3], savedViewport[4],
                  savedViewport[5]);
    GXSetScissor(savedViewport[0], savedViewport[1], savedViewport[2], savedViewport[3]);
    GXSetProjectionv(savedProj);
    lbl_80691DD0 += 0.005f;
}
