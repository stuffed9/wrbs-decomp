#include <dolphin.h>
#include <dolphin/os/OSFastCast.h>
#include <stdlib.h>
#include <math.h>
#include <charPipeline/texPalette.h>
#include <wr/camera.h>
#include <wr/jetski.h>
#include <wr/particle.h>
#include <wr/quickview.h>
#include <wr/weatherparams.h>
#include <wr/waveDraw.h>
#include <wr/wave.h>
#include <wr/wavepatch.h>
#include <wr/wrMain.h>
#include <wr/wrViewport.h>
#include <wr/course.h>
#include <wr/wrCourse.h>
#include <wr/wrBuoy.h>
#include <wr/wrEffects.h>
#include <wr/wrGhost.h>
#include <wr/wrWeather.h>
#include <wr/filecontents.h>
#include <placeholder.h>

// The jetski shadow on the water: projected from the camera onto a 16x16 piece of the wave patch, with an
// indirect texture that wobbles it.
// fabricated: the file name. Its own .sdata2 constants and the .data pool of waveDraw.c, which starts after
// JetSkiShadowIndTexMtxPerCourse, show that these two functions are a TU of their own.

#define MAX_ZERO(x) ((x) & ~((x) >> 31))

extern s16 CourseId;
extern Camera Cameras[];
extern JetSki JetSkis[];
extern WavePatch WavePatchArray[];
extern s16 PlayerWindowToRender;
extern s16 CurrentWaterLevel;
extern GXTexObj JetSkiShadowTplTexObjs[2];
extern f32 lbl_80691DD0; // scroll of the indirect texture in SetupJetSkiShadowDraw
extern f32 WavePatchScaleNear;
extern f32 WavePatchScaleSlope;
extern f32 lbl_80690680; // the far distance of the wave patch scale, set in wave.c

// The indirect texture matrix of the jet ski shadow, per course
static f32 JetSkiShadowIndTexMtxPerCourse[10][2][3] = {
    { { 1.0f / 128, 0.0f, 0.0f }, { 0.0f, 1.0f / 128, 0.0f } },
    { { 1.0f / 128, 0.0f, 0.0f }, { 0.0f, 1.0f / 128, 0.0f } },
    { { 1.0f / 128, 0.0f, 0.0f }, { 0.0f, 1.0f / 128, 0.0f } },
    { { 1.0f / 128, 0.0f, 0.0f }, { 0.0f, 1.0f / 128, 0.0f } },
    { { 0.0f, 0.0f, 0.0f }, { 0.0f, 0.0f, 0.0f } },
    { { 1.0f / 128, 0.0f, 0.0f }, { 0.0f, 1.0f / 128, 0.0f } },
    { { 1.0f / 128, 0.0f, 0.0f }, { 0.0f, 1.0f / 128, 0.0f } },
    { { 1.0f / 128, 0.0f, 0.0f }, { 0.0f, 1.0f / 128, 0.0f } },
    { { 1.0f / 128, 0.0f, 0.0f }, { 0.0f, 1.0f / 128, 0.0f } },
    { { 1.0f / 128, 0.0f, 0.0f }, { 0.0f, 1.0f / 128, 0.0f } },
};

// Draws the jetski reflection texture on a 16x16 piece of the wave patch, around the point halfway
// between pos and where the segment from top to pos crosses the water.
// TODO: the parameter names are guesses, and height is never read.
// TODO: registers differ in the sqrtf result, the binary search and the grid clamp, and the stack slots
// of a few int-to-float temps; `_` is 0x18 bytes of unknown locals between view and up.
// The original's conversion slots of originX/originZ/x0/z0 (bottom up: z0 f2i, z0 i2f, x0 f2i, X half,
// originX f2i, Z half, originZ f2i, x0 i2f) don't follow statement order: reordering those four
// statements, hoisting them above the search, and naming projCenter + scale * d didn't line them up.
// 50 wrong lines, 12 with registers masked (the stack slots above): the sqrtf slot is at 0x34 in the original, 0x38 in
// ours, with 4 more bytes between it and target. Moving dist's declaration anywhere else, an unused f32 next to
// target or dist, an int distSq, and sqrtf((s32)(...)) without distSq made it worse.
void DrawJetSkiShadow(s32 window, GXTexObj* tex, Vec* top, Vec* pos, BOOL full, f32 height) {
    WavePatch* patch;
    f32 t;
    f32 hitX;
    f32 hitZ;
    f32 dx;
    f32 dz;
    s32 distSq;
    f32 mid;
    f32 lo;
    f32 hi;
    f32 scale;
    s32 originX;
    s32 originZ;
    s32 x0;
    s32 z0;
    s32 i;
    s32 j;
    s32 row;
    s32 nextRow;
    f32 x;
    f32 z;
    Mtx m;
    Mtx proj;
    Mtx tmp;
    Mtx view;
    u8 _[0x18];
    Vec up;
    Vec a;
    Vec b;
    Vec eye;
    Vec target;
    f32 dist;

    if (pos->y > top->y || top->y < CurrentWaterLevel) {
        return;
    }
    patch = &WavePatchArray[window];
    t = (top->y - CurrentWaterLevel) / (top->y - pos->y);
    hitX = top->x - t * (top->x - pos->x);
    hitZ = top->z - t * (top->z - pos->z);
    hitX = 0.5f * (hitX + pos->x);
    hitZ = 0.5f * (hitZ + pos->z);
    dx = hitX - patch->projCenterX;
    dz = hitZ - patch->projCenterZ;
    distSq = dx * dx + dz * dz;
    dist = sqrtf(distSq);

    // Find the distance in the patch whose projection is dist (see the patch scale in wave.c)
    lo = 0.0f;
    hi = 8.0f * lbl_80690680;
    for (;;) {
        mid = 0.5f * (hi + lo);
        if (mid * (WavePatchScaleNear + mid * (WavePatchScaleSlope * mid)) < dist) {
            lo = mid;
        } else {
            hi = mid;
        }
        if (hi - lo < 1.0f) {
            break;
        }
    }
    scale = 0.5f * (hi + lo) / dist;

    originX = patch->gridCenterX - (patch->gridDim / 2) * 64;
    originZ = patch->gridCenterZ - (patch->gridDim / 2) * 64;
    x0 = ((s32)(patch->projCenterX + scale * dx - originX) >> 6) - 8;
    z0 = ((s32)(patch->projCenterZ + scale * dz - originZ) >> 6) - 8;
    x0 = MAX_ZERO(x0);
    z0 = MAX_ZERO(z0);
    x0 = patch->gridDim - 16 - MAX_ZERO(patch->gridDim - 16 - x0);
    z0 = patch->gridDim - 16 - MAX_ZERO(patch->gridDim - 16 - z0);

    if (full) {
        up.x = 0.0f;
        up.y = 0.0f;
        up.z = -1.0f;
        target.x = JetSkis[window].position.x;
        target.y = 20.0f + JetSkis[window].position.y;
        target.z = JetSkis[window].position.z;
        eye.x = target.x;
        eye.y = 50.0f + target.y;
        eye.z = target.z;
        a.x = JetSkis[window].forwardDir.z;
        a.y = -JetSkis[window].forwardDir.x;
        a.z = 0.0f;
        PSVECNormalize(&a, &a);
        b.x = -JetSkis[window].forwardDir.x;
        b.y = -JetSkis[window].forwardDir.z;
        b.z = 0.0f;
        PSVECNormalize(&b, &b);

        // Rotate around the jetski so that the texture follows its heading
        x = JetSkis[window].position.x;
        z = JetSkis[window].position.z;
        MTXScale(m, 0.0f, 0.0f, 0.0f);
        m[0][0] = a.x;
        m[0][2] = a.y;
        m[1][1] = 1.0f;
        m[2][0] = b.x;
        m[2][2] = b.y;
        m[0][3] = a.x * -x + a.y * -z;
        m[2][3] = b.x * -x + b.y * -z;
        m[0][3] += x;
        m[2][3] += z;

        C_MTXLookAt(view, &eye, &up, &target);
        MTXLightPerspective(proj, 45.0f, 1.0f, 0.5f, -0.5f, 0.5f, 0.5f);
        PSMTXConcat(proj, view, tmp);
        PSMTXConcat(tmp, m, proj);
        GXLoadTexMtxImm(proj, GX_TEXMTX2, GX_MTX3x4);
    }

    GXLoadTexObj(tex, GX_TEXMAP0);
    GXSetNumTexGens(full ? 3 : 1);
    GXSetNumTevStages(full ? 4 : 1);
    if (full) {
        GXSetNumIndStages(1);
        GXSetTevIndirect(GX_TEVSTAGE1, GX_INDTEXSTAGE0, GX_ITF_8, GX_ITB_ST, GX_ITM_0, GX_ITW_0, GX_ITW_0, GX_TRUE,
                         GX_FALSE, GX_ITBA_OFF);
    }

    GXSetArray(GX_VA_POS, &patch->vertsCur[x0 + z0 * patch->gridDim], sizeof(Vec));
    for (j = 0; j < 16; j++) {
        row = patch->gridDim * j;
        nextRow = patch->gridDim + row;
        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 32);
        for (i = 0; i < 16; i++) {
            GXPosition1x16(row + i);
            GXTexCoord2f32(i / 15.0f, j / 16.0f);
            GXPosition1x16(nextRow + i);
            GXTexCoord2f32(i / 15.0f, (j + 1) / 16.0f);
        }
    }
    if (full) {
        GXSetNumIndStages(0);
        GXSetTevDirect(GX_TEVSTAGE1);
    }
}

// Projects the jetski shadow textures from the camera, with an indirect texture that wobbles them
void SetupJetSkiShadowDraw(void) {
    Vec pos;
    Vec up;
    Vec target;
    Mtx view;
    Mtx m;
    GXColor color = {0, 0, 0, 128};
    Camera* cam;

    if (JetSkis[0].numSubmergedHullPoints != 0) {
        color.a = 0;
    }
    up.x = 0.0f;
    up.y = 1.0f;
    up.z = 0.0f;
    cam = &Cameras[PlayerWindowToRender];
    pos.x = cam->camPos.x;
    pos.y = cam->camPos.y;
    pos.z = cam->camPos.z;
    target.x = pos.x + cam->camForward.x;
    target.y = pos.y + cam->camForward.y;
    target.z = pos.z + cam->camForward.z;
    C_MTXLookAt(view, &pos, &up, &target);
    MTXLightPerspective(m, Cameras[PlayerWindowToRender].currentFov, 4.0f / 3, -0.5f, -0.5f, 0.5f, 0.5f);
    PSMTXConcat(m, view, m);
    GXLoadTexMtxImm(m, GX_TEXMTX0, GX_MTX3x4);
    MTXTrans(m, 0.0f, lbl_80691DD0, 0.0f);
    GXLoadTexMtxImm(m, GX_TEXMTX1, GX_MTX2x4);
    GXLoadTexObj(&JetSkiShadowTplTexObjs[1], GX_TEXMAP1);
    GXLoadTexObj(&JetSkiShadowTplTexObjs[0], GX_TEXMAP2);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX3x4, GX_TG_POS, GX_TEXMTX0, GX_FALSE, GX_PTIDENTITY);
    GXSetTexCoordGen2(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_TEX0, GX_TEXMTX1, GX_FALSE, GX_PTIDENTITY);
    GXSetTexCoordGen2(GX_TEXCOORD2, GX_TG_MTX3x4, GX_TG_POS, GX_TEXMTX2, GX_FALSE, GX_PTIDENTITY);
    GXSetIndTexOrder(GX_INDTEXSTAGE0, GX_TEXCOORD1, GX_TEXMAP1);
    GXSetIndTexCoordScale(GX_INDTEXSTAGE0, GX_ITS_16, GX_ITS_1);
    GXSetIndTexMtx(GX_ITM_0, JetSkiShadowIndTexMtxPerCourse[CourseId], 1);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP0, GX_COLOR_NULL);
    GXSetTevOrder(GX_TEVSTAGE2, GX_TEXCOORD2, GX_TEXMAP2, GX_COLOR_NULL);
    GXSetTevOp(GX_TEVSTAGE0, GX_REPLACE);
    GXSetTevOp(GX_TEVSTAGE1, GX_REPLACE);
    GXSetTevColor(GX_TEVREG2, color);
    GXSetTevColorIn(GX_TEVSTAGE2, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE2, GX_CA_ZERO, GX_CA_A2, GX_CA_TEXA, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE2, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG0);
    GXSetTevAlphaOp(GX_TEVSTAGE2, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG0);
    GXSetTevColorIn(GX_TEVSTAGE3, GX_CC_CPREV, GX_CC_C0, GX_CC_A0, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE3, GX_CA_APREV, GX_CA_A0, GX_CA_A0, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE3, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE3, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetAlphaCompare(GX_GREATER, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetZCompLoc(GX_FALSE);
    GXSetZMode(GX_TRUE, GX_LEQUAL, GX_FALSE);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_INDEX16);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
}
