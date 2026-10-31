#include <dolphin.h>
#include <charPipeline/texPalette.h>

// Screen transitions (fades and wipes) between game states and menus.
// main calls InvokeScreenTransitionFunction every frame while TransitionStateMaybe != -1.

extern GXRenderModeObj* pRenderMode;
extern s16 TransitionStateMaybe;
extern s32 NextGameState;
extern s32 lbl_80690FF0;
extern s32 lbl_80690650;

void UnpackTexPalette(TEXPalettePtr pal);
void SetNextMenu(s32 menu, s32 unused);

void ScreenTransition0_Fade(void);
void ScreenTransition1_GradientWipe(void);
void ScreenTransition2_ConvergingImages(void);
void ScreenTransition3_WaveWipe(void);
void ScreenTransition4_Instant(void);

// TPL file with the 64x64 IA8 wave edge texture
static u8 WaveMaskTexPalette[0x2040] ATTRIBUTE_ALIGN(32) = {
#include "assets/WaveMaskTexPalette.inc"
};

static void (*ScreenTransitionFuncArray[])(void) = {
    ScreenTransition0_Fade,
    ScreenTransition1_GradientWipe,
    ScreenTransition2_ConvergingImages,
    ScreenTransition3_WaveWipe,
    ScreenTransition4_Instant,
};

static s16 WaveWipeVerts[] ATTRIBUTE_ALIGN(32) = {
    -448, 384, -100,
    -448, -384, -100,
    448, -384, -100,
    448, 384, -100,
};

static u32 ScreenTransitionNeedsInit = TRUE;

static u8 WaveWipeTexCoords[] ATTRIBUTE_ALIGN(32) = {
    0, 0,
    0, 12,
    5, 12,
    5, 0,
};

// TODO: the palette has one texture, but ScreenTransition2_ConvergingImages also loads [1] to [3],
// which are past the end of this array (in wrjetskidraw's .bss). InitScreenTransitions only
// matches with a one-iteration loop, so the count was maybe a constant that used to be 4.
GXTexObj WaveMaskTexObj[1];

// Global .sbss comes out in reverse declaration order
u32 ScreenTransitionFlags;
u32 PrevScreenTransitionFlags;
s32 ScreenTransitionFadeSpeed;
s32 FadeTransitionStartAlpha; // set by the pause menu with flag 0x10000000
s32 ScreenTransitionNextMenu;
s32 ScreenTransitionNextMenuUnusedArg;
f32 WaveWipeY;
f32 WaveWipeX;
u8 ConvergingImagesAlpha;
u8 ConvergingImagesOffset;
u8 GradientWipeAlpha;
u8 FadeTransitionHoldFrames;
u8 FadeTransitionAlpha;
TEXPalettePtr WaveMaskTexPalettePtr;
s32 ScreenTransition;

void InitScreenTransitions(void) {
    s32 i;

    WaveMaskTexPalettePtr = (TEXPalettePtr)WaveMaskTexPalette;
    UnpackTexPalette(WaveMaskTexPalettePtr);
    for (i = 0; i < 1; i++) {
        TEXGetGXTexObjFromPalette(WaveMaskTexPalettePtr, &WaveMaskTexObj[i], i);
    }
    GXInitTexObjWrapMode(&WaveMaskTexObj[0], GX_CLAMP, GX_REPEAT);
    ScreenTransitionFadeSpeed = 16;
}

void InvokeScreenTransitionFunction(void) {
    ScreenTransitionFuncArray[ScreenTransition]();
}

// fabricated name: the same code is inlined at the end of every transition
static void FinishScreenTransition(void) {
    u32 flags = ScreenTransitionFlags;

    TransitionStateMaybe = -1;
    ScreenTransitionNeedsInit = TRUE;
    PrevScreenTransitionFlags = ScreenTransitionFlags;
    ScreenTransitionFlags = 0;
    if (flags & 0x40000000) {
        NextGameState = lbl_80690FF0;
    } else if (flags & 0x20000000) {
        PrevScreenTransitionFlags = 0;
        SetNextMenu(ScreenTransitionNextMenu, ScreenTransitionNextMenuUnusedArg);
    }
}

void ScreenTransition0_Fade(void) {
    Mtx44 proj;
    Mtx mv;

    if (ScreenTransitionNeedsInit == TRUE) {
        FadeTransitionHoldFrames = 0;
        FadeTransitionAlpha = 0;
        if (ScreenTransitionFlags & 0x10000000) {
            FadeTransitionAlpha = FadeTransitionStartAlpha;
        }
        ScreenTransitionNeedsInit = FALSE;
    }
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    GXSetZCompLoc(GX_TRUE);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
    if (ScreenTransitionFlags & 1) {
        GXSetBlendMode(GX_BM_BLEND, GX_BL_INVSRCALPHA, GX_BL_SRCALPHA, GX_LO_NOOP);
    } else if (FadeTransitionAlpha != 255) {
        GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    } else {
        GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    }
    PSMTXIdentity(mv);
    GXSetCurrentMtx(GX_PNMTX0);
    GXLoadPosMtxImm(mv, GX_PNMTX0);
    MTXOrtho(proj, 240.0f, -240.0f, -320.0f, 320.0f, 1.0f, 1000.0f);
    GXSetProjection(proj, GX_ORTHOGRAPHIC);
    GXSetViewport(0.0f, 0.0f, pRenderMode->fbWidth, pRenderMode->efbHeight, 0.0f, 1.0f);
    GXSetScissor(0, 0, pRenderMode->fbWidth, pRenderMode->efbHeight);
    GXSetCullMode(GX_CULL_NONE);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_DISABLE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetNumTexGens(0);
    GXSetNumTevStages(1);
    GXSetTevOp(GX_TEVSTAGE0, GX_PASSCLR);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
    GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition3s16(-320, 240, -100);
    GXColor4u8(0, 0, 0, FadeTransitionAlpha);
    GXPosition3s16(-320, -240, -100);
    GXColor4u8(0, 0, 0, FadeTransitionAlpha);
    GXPosition3s16(320, -240, -100);
    GXColor4u8(0, 0, 0, FadeTransitionAlpha);
    GXPosition3s16(320, 240, -100);
    GXColor4u8(0, 0, 0, FadeTransitionAlpha);
    GXEnd();
    if (FadeTransitionAlpha + ScreenTransitionFadeSpeed < 256) {
        FadeTransitionAlpha += ScreenTransitionFadeSpeed;
    } else if (FadeTransitionAlpha == 255 && FadeTransitionHoldFrames >= 3) {
        FinishScreenTransition();
    } else {
        FadeTransitionAlpha = 255;
        FadeTransitionHoldFrames++;
    }
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
}

// TODO: frame-only: the original frame is 8 bytes bigger (a 4-byte slot below mv)
void ScreenTransition1_GradientWipe(void) {
    Mtx44 proj;
    Mtx mv;

    if (ScreenTransitionNeedsInit == TRUE) {
        GradientWipeAlpha = 0;
        ScreenTransitionNeedsInit = FALSE;
    }
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    PSMTXIdentity(mv);
    GXLoadPosMtxImm(mv, GX_PNMTX0);
    MTXOrtho(proj, 240.0f, -240.0f, -320.0f, 320.0f, 1.0f, 1000.0f);
    GXSetProjection(proj, GX_ORTHOGRAPHIC);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_DISABLE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetNumTexGens(0);
    GXSetNumTevStages(1);
    GXSetTevOp(GX_TEVSTAGE0, GX_PASSCLR);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
    GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition3s16(-320, 240, -100);
    GXColor4u8(0, 0, 0, 255);
    GXPosition3s16(-320, -240, -100);
    GXColor4u8(0, 0, 0, GradientWipeAlpha);
    GXPosition3s16(0, -240, -100);
    GXColor4u8(0, 0, 0, GradientWipeAlpha);
    GXPosition3s16(0, 240, -100);
    GXColor4u8(0, 0, 0, 255);
    GXEnd();
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition3s16(0, 240, -100);
    GXColor4u8(0, 0, 0, GradientWipeAlpha);
    GXPosition3s16(0, -240, -100);
    GXColor4u8(0, 0, 0, 255);
    GXPosition3s16(320, -240, -100);
    GXColor4u8(0, 0, 0, 255);
    GXPosition3s16(320, 240, -100);
    GXColor4u8(0, 0, 0, GradientWipeAlpha);
    GXEnd();
    if (GradientWipeAlpha + ScreenTransitionFadeSpeed < 256) {
        GradientWipeAlpha += ScreenTransitionFadeSpeed;
    } else {
        FinishScreenTransition();
    }
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
}

// TODO: frame-only: the original frame is 8 bytes bigger (4 more bytes below mv)
void ScreenTransition2_ConvergingImages(void) {
    Mtx44 proj;
    Mtx mv;

    if (ScreenTransitionNeedsInit == TRUE) {
        ConvergingImagesAlpha = 0;
        ConvergingImagesOffset = 128;
        ScreenTransitionNeedsInit = FALSE;
    }
    PSMTXIdentity(mv);
    GXLoadPosMtxImm(mv, GX_PNMTX0);
    MTXOrtho(proj, 240.0f, -240.0f, -320.0f, 320.0f, 1.0f, 1000.0f);
    GXSetProjection(proj, GX_ORTHOGRAPHIC);
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_DISABLE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetNumTexGens(0);
    GXSetNumTevStages(1);
    GXSetTevOp(GX_TEVSTAGE0, GX_PASSCLR);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
    GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition3s16(-320, 240, -100);
    GXColor4u8(0, 0, 0, ConvergingImagesAlpha);
    GXPosition3s16(-320, -240, -100);
    GXColor4u8(0, 0, 0, ConvergingImagesAlpha);
    GXPosition3s16(320, -240, -100);
    GXColor4u8(0, 0, 0, ConvergingImagesAlpha);
    GXPosition3s16(320, 240, -100);
    GXColor4u8(0, 0, 0, ConvergingImagesAlpha);
    GXEnd();

    GXSetNumChans(1);
    GXSetNumTexGens(1);
    GXSetNumTevStages(1);
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
    GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_U8, 0);

    GXLoadTexObj(&WaveMaskTexObj[3], GX_TEXMAP0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition3s16(-128, ConvergingImagesOffset + 64, -100);
    GXColor4u8(255, 255, 255, ConvergingImagesAlpha);
    GXTexCoord2u8(0, 0);
    GXPosition3s16(-128, ConvergingImagesOffset - 64, -100);
    GXColor4u8(255, 255, 255, ConvergingImagesAlpha);
    GXTexCoord2u8(0, 1);
    GXPosition3s16(0, ConvergingImagesOffset - 64, -100);
    GXColor4u8(255, 255, 255, ConvergingImagesAlpha);
    GXTexCoord2u8(1, 1);
    GXPosition3s16(0, ConvergingImagesOffset + 64, -100);
    GXColor4u8(255, 255, 255, ConvergingImagesAlpha);
    GXTexCoord2u8(1, 0);
    GXEnd();

    GXLoadTexObj(&WaveMaskTexObj[1], GX_TEXMAP0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition3s16(0, 64 - ConvergingImagesOffset, -100);
    GXColor4u8(255, 255, 255, ConvergingImagesAlpha);
    GXTexCoord2u8(0, 0);
    GXPosition3s16(0, -64 - ConvergingImagesOffset, -100);
    GXColor4u8(255, 255, 255, ConvergingImagesAlpha);
    GXTexCoord2u8(0, 1);
    GXPosition3s16(128, -64 - ConvergingImagesOffset, -100);
    GXColor4u8(255, 255, 255, ConvergingImagesAlpha);
    GXTexCoord2u8(1, 1);
    GXPosition3s16(128, 64 - ConvergingImagesOffset, -100);
    GXColor4u8(255, 255, 255, ConvergingImagesAlpha);
    GXTexCoord2u8(1, 0);
    GXEnd();

    GXLoadTexObj(&WaveMaskTexObj[2], GX_TEXMAP0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition3s16(-128 - ConvergingImagesOffset, 16, -100);
    GXColor4u8(255, 255, 255, ConvergingImagesAlpha);
    GXTexCoord2u8(0, 0);
    GXPosition3s16(-128 - ConvergingImagesOffset, -16, -100);
    GXColor4u8(255, 255, 255, ConvergingImagesAlpha);
    GXTexCoord2u8(0, 1);
    GXPosition3s16(0 - ConvergingImagesOffset, -16, -100);
    GXColor4u8(255, 255, 255, ConvergingImagesAlpha);
    GXTexCoord2u8(1, 1);
    GXPosition3s16(0 - ConvergingImagesOffset, 16, -100);
    GXColor4u8(255, 255, 255, ConvergingImagesAlpha);
    GXTexCoord2u8(1, 0);
    GXEnd();

    GXLoadTexObj(&WaveMaskTexObj[0], GX_TEXMAP0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition3s16(0 + ConvergingImagesOffset, 16, -100);
    GXColor4u8(255, 255, 255, ConvergingImagesAlpha);
    GXTexCoord2u8(0, 0);
    GXPosition3s16(0 + ConvergingImagesOffset, -16, -100);
    GXColor4u8(255, 255, 255, ConvergingImagesAlpha);
    GXTexCoord2u8(0, 1);
    GXPosition3s16(128 + ConvergingImagesOffset, -16, -100);
    GXColor4u8(255, 255, 255, ConvergingImagesAlpha);
    GXTexCoord2u8(1, 1);
    GXPosition3s16(128 + ConvergingImagesOffset, 16, -100);
    GXColor4u8(255, 255, 255, ConvergingImagesAlpha);
    GXTexCoord2u8(1, 0);
    GXEnd();

    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    if (ConvergingImagesOffset - 4 > 0) {
        ConvergingImagesOffset -= 4;
        ConvergingImagesAlpha += 8;
    } else {
        FinishScreenTransition();
    }
}

void ScreenTransition3_WaveWipe(void) {
    Mtx44 proj;
    Mtx mv;
    s32 endX = 128;
    u8 texIdx[4] = { 3, 2, 1, 0 };

    if (ScreenTransitionNeedsInit) {
        if (ScreenTransitionFlags & 1) {
            WaveWipeX = 0.0f;
        } else {
            WaveWipeX = -640.0f;
        }
        ScreenTransitionNeedsInit = FALSE;
        WaveWipeY = 0.0f;
    }
    if (ScreenTransitionFlags & 1) {
        texIdx[0] = 0;
        texIdx[1] = 1;
        texIdx[2] = 2;
        texIdx[3] = 3;
        endX = 1000;
    }
    MTXOrtho(proj, 240.0f, -240.0f, -320.0f, 320.0f, 1.0f, 1000.0f);
    GXSetProjection(proj, GX_ORTHOGRAPHIC);
    GXSetViewport(0.0f, 0.0f, pRenderMode->fbWidth, pRenderMode->efbHeight, 0.0f, 1.0f);
    GXSetScissor(0, 0, pRenderMode->fbWidth, pRenderMode->efbHeight);
    MTXTrans(mv, WaveWipeX, WaveWipeY, 0.0f);
    GXLoadPosMtxImm(mv, GX_PNMTX0);
    GXLoadTexObj(&WaveMaskTexObj[0], GX_TEXMAP0);
    GXSetNumChans(0);
    GXSetNumTexGens(1);
    GXSetNumTevStages(1);
    GXSetTevOp(GX_TEVSTAGE0, GX_REPLACE);
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    GXSetAlphaCompare(GX_GREATER, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_INDEX8);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
    GXSetArray(GX_VA_POS, WaveWipeVerts, 6);
    GXSetVtxDesc(GX_VA_TEX0, GX_INDEX8);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_U8, 0);
    GXSetArray(GX_VA_TEX0, WaveWipeTexCoords, 2);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition1x8(0);
    GXTexCoord1x8(texIdx[0]);
    GXPosition1x8(1);
    GXTexCoord1x8(texIdx[1]);
    GXPosition1x8(2);
    GXTexCoord1x8(texIdx[2]);
    GXPosition1x8(3);
    GXTexCoord1x8(texIdx[3]);
    GXEnd();
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    if (WaveWipeX >= endX) {
        FinishScreenTransition();
    }
    WaveWipeX += 32.0f;
    if (ScreenTransitionFlags & 1) {
        WaveWipeY -= 4.0f;
    } else {
        WaveWipeY += 4.0f;
    }
}

void ScreenTransition4_Instant(void) {
    FinishScreenTransition();
    lbl_80690650 = 0;
    ScreenTransition = 0;
}
