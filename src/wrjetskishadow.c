#include <dolphin.h>
#include <charPipeline/texPalette.h>

// Despite the file name, this is not a shadow: it renders player 1's jetski and rider, mirrored,
// into a texture (JetSkiShadowTexData) that the water draws as the jetski's reflection
// (SetupJetSkiShadowDraw, DrawJetSkiShadow). Its error message says "REFLECTION TEXTURE".

#define FALLEN 31 // RiderAnim

typedef struct AramFile {
    u32 aramAddr;
    u32 length;
} AramFile;

typedef struct DisplayList {
    u8 unk0[0x8];
    void* data; // 0x8
    u32 size;   // 0xC
} DisplayList;

typedef struct SubMesh {
    DisplayList* dl;
    s16 unk4;
    s16 materialIdx; // 0x6
    u32 unk8;
} SubMesh;

typedef struct GeomStruct {
    u8 unk0[0x46];
    u16 numSubMeshes; // 0x46
    u8 unk48[0xB0 - 0x48];
    SubMesh subMeshes[1]; // 0xB0
} GeomStruct;

typedef struct Scene {
    u8 unk0[0x8];
    u16 numObjects; // 0x8
    u8 unkA[0x1C - 0xA];
    GeomStruct** objectPtrArray; // 0x1C
} Scene;

typedef struct QvStruct {
    u32 unk0;
    u32 flags;
    Scene* scenePtr; // 0x8
    u32 sceneSizeBytes;
    u32 totalSizeAligned32;
    TEXPalettePtr texPalette; // 0x14
    void* setupDLListP;
    s32 sizeOfSetupDLListP;
    s32 setupDLCount;
} QvStruct;

typedef struct JetSki {
    u8 unk0[0xDCC];
    s32 anim; // 0xDCC
    u8 unkDD0[0x108C - 0xDD0];
    u16 dolphinMode; // 0x108C
    u8 unk108E[0x10D0 - 0x108E];
    QvStruct qvStructs[4]; // 0x10D0
} JetSki;

typedef struct WeatherParams {
    u8 unk0[0x17C];
    u8 jetSkiReflectionAlpha; // 0x17C
} WeatherParams;

extern s16 KeepCourseDataLoadedMaybe;
extern s16 CourseId;
extern s16 TransitionStateMaybe;
extern WeatherParams* CurWeatherParams;
extern AramFile lbl_803462B4[];
extern JetSki JetSkis[];
extern Scene* CurScenePtr;
extern TEXPalettePtr CurTexPalette;
extern u32 GXPosMtxIds[];
extern Mtx sJetSkiViewPosMtx[];
extern s8 JetSkiLodPerWindow[];

void* CopyARAMToSRAM(u32 aramAddr, u32 length);
void UnpackTexPalette(TEXPalettePtr pal);
void SetSubMeshVtxDescFmtAndArrays(GeomStruct* obj, s32 idx);
void SetMaterialTextures(s32 idx, s32 arg1);
void LoadWaterClipTexMtxs(Mtx m);
void AddWaterClipTevStages(s32 a, s32 b, s32 c);

GXTexObj JetSkiShadowTplTexObjs[2]; // from shadow.tpl, used by SetupJetSkiShadowDraw
GXTexObj JetSkiShadowTexObj;
Mtx44 FullscreenProjMtxMaybe;           // set by wrjetskidraw
Mtx Player1JetSkiReflectionPartMtxs[20]; // set by wrjetskidraw

// Declared in reverse of their .sbss order
void* JetSkiShadowTexData;
GXColor lbl_80691DD8; // copy clear color, set by wrWeather
f32 lbl_80691DD4;
f32 lbl_80691DD0; // scroll of the indirect texture in SetupJetSkiShadowDraw
TEXPalettePtr JetSkiShadowTpl;
u16 JetSkiShadowTexSize;

void InitJetSkiShadow(void) {
    if (KeepCourseDataLoadedMaybe != 1) {
        JetSkiShadowTpl = CopyARAMToSRAM(lbl_803462B4[3].aramAddr, lbl_803462B4[3].length);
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
            obj = scene->objectPtrArray[i];
            for (j = 0; j < obj->numSubMeshes; j++) {
                SetSubMeshVtxDescFmtAndArrays(obj, j);
                SetMaterialTextures(obj->subMeshes[j].materialIdx, 0);
                if (JetSkiLodPerWindow[0] % 4 != 2) {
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
        obj = scene->objectPtrArray[first];
        for (i = 0; i < obj->numSubMeshes; i++) {
            SetSubMeshVtxDescFmtAndArrays(obj, i);
            SetMaterialTextures(obj->subMeshes[i].materialIdx, 0);
            if (JetSkiLodPerWindow[0] % 4 != 2) {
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
