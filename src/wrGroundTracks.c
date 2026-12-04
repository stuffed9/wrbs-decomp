#include <dolphin.h>
#include <charPipeline/texPalette.h>
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <wr/quickview.h>
#include "placeholder.h"
#include <wr/camera.h>
#include <wr/filecontents.h>
#include <wr/jetski.h>
#include <wr/macros.h>
#include <wr/weatherparams.h>
#include <wr/wrMath.h>
#include <wr/wrGroundTracks.h>
#include <wr/wrMain.h>

// Tire tracks that the jetskis leave on the ground (sand, grass...): a strip of quads per jetski, drawn
// as a textured, fading ribbon. Each frame a jetski that touches the ground adds a new pair of points
// to its ribbon and the older points shift back; points fade out over 127 frames.

#define MAX_PLAYERS 8
#define MAX_POINTS 150 // points per ribbon, 2 vertices each
#define NUM_UV_COLUMNS 11 // columns of the track texture coordinate table

extern s16 KeepCourseDataLoadedMaybe;
extern s16 CourseId;
extern s16 WeatherIndex;
extern s16 PlayerWindowToRender;
extern s32 NextGameState;
extern s32 NumCharactersInRace;
extern u32 GameStateFrameCounter;
extern GXRenderModeObj* pRenderMode;
extern WeatherParams* CurWeatherParams;
extern JetSki JetSkis[];
extern Camera Cameras[];
extern GXTexObj ProjectedOverlayTexObj;
extern Mtx WorldToCourseMapTexMtx;

extern AramFile TextureBinAramFiles[];

// Per surface type: the track texture on normal skies and on skies 1, 3, 8 and 9. 5 = no track.
const u8 lbl_8016DA20[17][2] = {
    {5, 5}, {5, 5}, {0, 0}, {5, 5}, {1, 1}, {5, 5}, {5, 5}, {5, 5}, {0, 0},
    {5, 5}, {5, 5}, {5, 5}, {2, 4}, {3, 3}, {5, 5}, {5, 5}, {5, 5},
};
// Texture coordinates of the track texture: per column, the (s, t) of the left and of the right vertex
const f32 lbl_8016DA44[NUM_UV_COLUMNS][2][2] = {
    {{0.0f, 0.0f}, {2.0f, 0.0f}}, {{0.0f, 0.1f}, {2.0f, 0.1f}}, {{0.0f, 0.2f}, {2.0f, 0.2f}},
    {{0.0f, 0.3f}, {2.0f, 0.3f}}, {{0.0f, 0.4f}, {2.0f, 0.4f}}, {{0.0f, 0.5f}, {2.0f, 0.5f}},
    {{0.0f, 0.6f}, {2.0f, 0.6f}}, {{0.0f, 0.7f}, {2.0f, 0.7f}}, {{0.0f, 0.8f}, {2.0f, 0.8f}},
    {{0.0f, 0.9f}, {2.0f, 0.9f}}, {{0.0f, 1.0f}, {2.0f, 1.0f}},
};

// Indices into JetSki.hullPoints of the points that sample the ground: left and right of the nose,
// the middle and the tail (not sure which is which)
u16 GroundTrackHullPointIdxMaybe[4] = {5, 7, 10, 2};
u16 GroundTrackHullPointIdxMaybe2[4] = {3, 6, 9, 0};

// Each ribbon is two Vec per point, newest point first. The vertex array is double buffered.
static GXTexObj JetSkiGroundTracksTexObj;
static Vec JetSkiGroundTracksVerts[2][MAX_PLAYERS][MAX_POINTS * 2];
static u8 JetSkiGroundTracksFade[MAX_PLAYERS][MAX_POINTS];     // 0x7F when added, counts down to 0
static u8 JetSkiGroundTracksUvColumn[MAX_PLAYERS][MAX_POINTS]; // random column of lbl_8016DA44
static GXColor JetSkiGroundTracksAlphaRamp[128];                // white, alpha = 2 * index
// The ribbon is split in runs of points that share one texture, stored in a ring buffer from RunHead
// on. Runs are numbered from the newest, which is the head.
static s16 JetSkiGroundTracksRunLen[MAX_PLAYERS][MAX_POINTS];
static s16 JetSkiGroundTracksRunTex[MAX_PLAYERS][MAX_POINTS];
static s16 JetSkiGroundTracksRunHead[MAX_PLAYERS];
static Vec JetSkiGroundTracksLastPos[MAX_PLAYERS];

TEXPalettePtr JetSkiGroundTracksTexPalette;
// Which pair of hull points the last point of this player's ribbon came from, or 0xFF if none
u8 JetSkiGroundTracksSource[MAX_PLAYERS];

void InitJetSkiGroundTracks(void) {
    s16 i;

    for (i = 0; i < 128; i++) {
        JetSkiGroundTracksAlphaRamp[i].b = 255;
        JetSkiGroundTracksAlphaRamp[i].g = 255;
        JetSkiGroundTracksAlphaRamp[i].r = 255;
        JetSkiGroundTracksAlphaRamp[i].a = i * 2;
    }
    if (KeepCourseDataLoadedMaybe != 1) {
        JetSkiGroundTracksTexPalette = CopyARAMToSRAM(TextureBinAramFiles[5].aramAddr, TextureBinAramFiles[5].length);
        UnpackTexPalette(JetSkiGroundTracksTexPalette);
        TEXGetGXTexObjFromPalette(JetSkiGroundTracksTexPalette, &JetSkiGroundTracksTexObj, 0);
        GXInitTexObjWrapMode(&JetSkiGroundTracksTexObj, GX_MIRROR, GX_CLAMP);
    }
}

void FreeJetSkiGroundTracks(void) {
    if (JetSkiGroundTracksTexPalette != NULL) {
        TEXReleasePalette(&JetSkiGroundTracksTexPalette);
    }
    JetSkiGroundTracksTexPalette = NULL;
}

// Can this hull point leave a track? It must touch ground that takes tracks.
static BOOL HullPointLeavesTrack(HullPoint* points, u16* idx) {
    BOOL touching;
    BOOL validType;
    BOOL result;

    result = FALSE;
    validType = FALSE;
    touching = FALSE;
    if ((points[*idx].flags & 4) && points[*idx].groundSurfaceType < 17) {
        touching = TRUE;
    }
    if (touching && points[*idx].groundSurfaceType >= 0) {
        validType = TRUE;
    }
    if (validType && lbl_8016DA20[points[*idx].groundSurfaceType][0] != 5) {
        result = TRUE;
    }
    return result;
}

// fabricated: UpdateJetSkiGroundTracks's frame has the result temp of an inline that returns an expression
static inline u8 FadeStep(u8 fade) {
    return fade == 0 ? 0 : fade - 1;
}

// Starts a new run of points: moves the ring buffer head back by one
static void StartTrackRun(s16 player) {
    if (--JetSkiGroundTracksRunHead[player] < 0) {
        JetSkiGroundTracksRunHead[player] = MAX_POINTS - 1;
    }
    JetSkiGroundTracksRunLen[player][JetSkiGroundTracksRunHead[player]] = 0;
}

// TODO: 25 lines, registers only but for 2 (frame and every r1 offset right), all around test 8: the original has b6's
// temp in r0, so test 8's three flags start with `li r5, 0; addi r6, r5, 0; addi r7, r5, 0` (addi can't copy r0), where
// ours colours test 8's flags first (same simplify sweep, higher virtual registers) and gives b6 r7. No type of b5-b7 or
// of mask, no if/ternary mix of the 8 tests (all 256 tried), b7 inside the `|` expression, and no declaration order
// fixes it. `mask = b0 | ... | b5; mask |= b6; mask |= b7;` gives 12 lines (1 masked) but swaps the operands of the
// last ORs and adds a clrlwi: the original is one `|` expression.
// The frame was 0x10 too big with every test a ternary: each inline call in an expression gets a result temp
// (CInline.c expand_inline_calls), unused after optimization, and every local with no register gets a slot (CodeGen.c).
// The original has 5 such slots above sqrtf's `y` and one below it. A call that is a whole `if` condition gets no
// temp, and b7 assigned in an `if`/`else` keeps its register, so 3 ternaries (with b7 one of them) or 4 (b7 in an
// `if`/`else`) give the 5, with jetSki: which tests are ternaries is a guess. The slot below `y` is an inline's
// expression result temp (stack-layout.md): FadeStep, or AbsF on one of the two dot products, gives it.
// HullPointLeavesTrack takes a pointer to the index because an inline's argument that reads memory gets a temp
// (CInline.c) and the original has none: `&points[GroundTrackHullPointIdxMaybe[1]]` as an argument kept the first
// test's hull point in a register, where the original reads its surface type as `points + (idx * 0x34 + 0x30)`.
// The eight `b` locals give the original's order of the tests and of the ORs (`mask |=` ORs as it goes, one `|`
// expression hoists the tests in another order), but they are a guess. `points` set again before the surface chain
// gives the original's `addi r3, r31, 0x90` there, also a guess. HullPointLeavesTrack's `result, validType, touching`
// init order is only from the score (the other orders and chained or initialized declarations are worse).
void UpdateJetSkiGroundTracks(void) {
    s16 i;
    s16 j;
    u8 added;
    u16 mask;
    s32 b0;
    s32 b1;
    s32 b2;
    s32 b3;
    s32 b4;
    s32 b5;
    s32 b6;
    s32 b7;
    JetSki* jetSki;
    HullPoint* points;
    u16 leftIdx;
    u16 rightIdx;
    u8 source;
    s16 type;
    s16 tex;
    HullPoint* left;
    HullPoint* right;
    f32 dz;
    f32 dx;
    f32 len;
    f32 dotA;
    f32 dotB;

    for (i = 0; i < NumCharactersInRace; i++) {
        jetSki = &JetSkis[i];
        points = jetSki->hullPoints;
        added = FALSE;

        if (HullPointLeavesTrack(points, &GroundTrackHullPointIdxMaybe[1])) {
            b1 = 2;
        } else {
            b1 = 0;
        }
        if (HullPointLeavesTrack(points, &GroundTrackHullPointIdxMaybe[0])) {
            b0 = 1;
        } else {
            b0 = 0;
        }
        if (HullPointLeavesTrack(points, &GroundTrackHullPointIdxMaybe[2])) {
            b2 = 4;
        } else {
            b2 = 0;
        }
        if (HullPointLeavesTrack(points, &GroundTrackHullPointIdxMaybe[3])) {
            b3 = 8;
        } else {
            b3 = 0;
        }
        if (HullPointLeavesTrack(points, &GroundTrackHullPointIdxMaybe2[0])) {
            b4 = 16;
        } else {
            b4 = 0;
        }
        b5 = HullPointLeavesTrack(points, &GroundTrackHullPointIdxMaybe2[1]) ? 32 : 0;
        b6 = HullPointLeavesTrack(points, &GroundTrackHullPointIdxMaybe2[2]) ? 64 : 0;
        b7 = HullPointLeavesTrack(points, &GroundTrackHullPointIdxMaybe2[3]) ? 128 : 0;
        mask = b0 | b1 | b2 | b3 | b4 | b5 | b6 | b7;

        if (mask != 0) {
            // Direction the jetski moved, normalized
            dz = jetSki->position.z - jetSki->prevFramePosition.z;
            dx = jetSki->position.x - jetSki->prevFramePosition.x;
            if (dx || dz) {
                len = 1.0f / sqrtf(dx * dx + dz * dz);
                dx *= len;
                dz *= len;
            }

            // Pick the pair of hull points that is more along the direction of movement
            dotA = dx * (jetSki->hullPoints[GroundTrackHullPointIdxMaybe[0]].pos.x -
                         jetSki->hullPoints[GroundTrackHullPointIdxMaybe2[3]].pos.x) +
                   dz * (jetSki->hullPoints[GroundTrackHullPointIdxMaybe[0]].pos.z -
                         jetSki->hullPoints[GroundTrackHullPointIdxMaybe2[3]].pos.z);
            dotA = ABS(dotA);
            dotB = dx * (jetSki->hullPoints[GroundTrackHullPointIdxMaybe[3]].pos.x -
                         jetSki->hullPoints[GroundTrackHullPointIdxMaybe2[0]].pos.x) +
                   dz * (jetSki->hullPoints[GroundTrackHullPointIdxMaybe[3]].pos.z -
                         jetSki->hullPoints[GroundTrackHullPointIdxMaybe2[0]].pos.z);
            dotB = ABS(dotB);
            if (dotA > dotB) {
                leftIdx = GroundTrackHullPointIdxMaybe[3];
                rightIdx = GroundTrackHullPointIdxMaybe2[0];
                source = 0;
            } else {
                leftIdx = GroundTrackHullPointIdxMaybe[0];
                rightIdx = GroundTrackHullPointIdxMaybe2[3];
                source = 1;
            }
            if (jetSki->hullPoints[leftIdx].groundNormalMaybe.y > 0.7f &&
                jetSki->hullPoints[rightIdx].groundNormalMaybe.y > 0.7f &&
                ((jetSki->hullPoints[leftIdx].flags & 4) || jetSki->hullPoints[leftIdx].groundDistMaybe <= 0.0f) &&
                ((jetSki->hullPoints[rightIdx].flags & 4) || jetSki->hullPoints[rightIdx].groundDistMaybe <= 0.0f)) {
                // The surface under the first hull point that leaves a track decides the texture
                points = jetSki->hullPoints;
                if (mask & 1) {
                    type = points[GroundTrackHullPointIdxMaybe[0]].groundSurfaceType;
                } else if (mask & 2) {
                    type = points[GroundTrackHullPointIdxMaybe[1]].groundSurfaceType;
                } else if (mask & 4) {
                    type = points[GroundTrackHullPointIdxMaybe[2]].groundSurfaceType;
                } else if (mask & 8) {
                    type = points[GroundTrackHullPointIdxMaybe[3]].groundSurfaceType;
                } else if (mask & 16) {
                    type = points[GroundTrackHullPointIdxMaybe2[0]].groundSurfaceType;
                } else if (mask & 32) {
                    type = points[GroundTrackHullPointIdxMaybe2[1]].groundSurfaceType;
                } else if (mask & 64) {
                    type = points[GroundTrackHullPointIdxMaybe2[2]].groundSurfaceType;
                } else {
                    type = points[GroundTrackHullPointIdxMaybe2[3]].groundSurfaceType;
                }

                if (CurWeatherParams->skyId != 1 && CurWeatherParams->skyId != 3 &&
                    CurWeatherParams->skyId != 8 && CurWeatherParams->skyId != 9) {
                    tex = lbl_8016DA20[type][0];
                } else {
                    tex = lbl_8016DA20[type][1];
                }

                if (tex != JetSkiGroundTracksRunTex[i][JetSkiGroundTracksRunHead[i]] &&
                    JetSkiGroundTracksRunLen[i][JetSkiGroundTracksRunHead[i]] > 0) {
                    StartTrackRun(i);
                }
                JetSkiGroundTracksRunTex[i][JetSkiGroundTracksRunHead[i]] = tex;
                JetSkiGroundTracksSource[i] = source;
                JetSkiGroundTracksLastPos[i].x = jetSki->position.x;
                JetSkiGroundTracksLastPos[i].y = jetSki->position.y;
                JetSkiGroundTracksLastPos[i].z = jetSki->position.z;
                JetSkiGroundTracksRunLen[i][JetSkiGroundTracksRunHead[i]]++;
                if (JetSkiGroundTracksRunLen[i][JetSkiGroundTracksRunHead[i]] > MAX_POINTS) {
                    JetSkiGroundTracksRunLen[i][JetSkiGroundTracksRunHead[i]] = MAX_POINTS;
                }

                // Shift the older points back and add the new one in front
                added = TRUE;
                memcpy(&JetSkiGroundTracksVerts[GameStateFrameCounter & 1][i][2],
                       &JetSkiGroundTracksVerts[(GameStateFrameCounter & 1) ^ 1][i][0],
                       (MAX_POINTS - 1) * 2 * sizeof(Vec));
                for (j = MAX_POINTS - 1; j > 0; j--) {
                    JetSkiGroundTracksFade[i][j] = JetSkiGroundTracksFade[i][j - 1];
                    JetSkiGroundTracksUvColumn[i][j] = JetSkiGroundTracksUvColumn[i][j - 1];
                }
                left = &jetSki->hullPoints[leftIdx];
                right = &jetSki->hullPoints[rightIdx];
                JetSkiGroundTracksVerts[GameStateFrameCounter & 1][i][0].x = left->pos.x;
                JetSkiGroundTracksVerts[GameStateFrameCounter & 1][i][0].y = left->pos.y;
                JetSkiGroundTracksVerts[GameStateFrameCounter & 1][i][0].z = left->pos.z;
                JetSkiGroundTracksVerts[GameStateFrameCounter & 1][i][0].x += left->groundNormalMaybe.x * left->groundDistMaybe;
                JetSkiGroundTracksVerts[GameStateFrameCounter & 1][i][0].y += left->groundNormalMaybe.y * left->groundDistMaybe;
                JetSkiGroundTracksVerts[GameStateFrameCounter & 1][i][0].z += left->groundNormalMaybe.z * left->groundDistMaybe;
                JetSkiGroundTracksVerts[GameStateFrameCounter & 1][i][1].x = right->pos.x;
                JetSkiGroundTracksVerts[GameStateFrameCounter & 1][i][1].y = right->pos.y;
                JetSkiGroundTracksVerts[GameStateFrameCounter & 1][i][1].z = right->pos.z;
                JetSkiGroundTracksVerts[GameStateFrameCounter & 1][i][1].x += right->groundNormalMaybe.x * right->groundDistMaybe;
                JetSkiGroundTracksVerts[GameStateFrameCounter & 1][i][1].y += right->groundNormalMaybe.y * right->groundDistMaybe;
                JetSkiGroundTracksVerts[GameStateFrameCounter & 1][i][1].z += right->groundNormalMaybe.z * right->groundDistMaybe;
                JetSkiGroundTracksFade[i][0] = 127;
                JetSkiGroundTracksUvColumn[i][0] = rand() % NUM_UV_COLUMNS;
            }
        } else {
            JetSkiGroundTracksSource[i] = 0xFF;
            if (JetSkiGroundTracksRunLen[i][JetSkiGroundTracksRunHead[i]] > 0) {
                StartTrackRun(i);
            }
        }

        if (!added) {
            memcpy(JetSkiGroundTracksVerts[GameStateFrameCounter & 1][i],
                   JetSkiGroundTracksVerts[(GameStateFrameCounter & 1) ^ 1][i],
                   MAX_POINTS * 2 * sizeof(Vec));
        }

        for (j = 0; j < MAX_POINTS; j++) {
            JetSkiGroundTracksFade[i][j] = FadeStep(JetSkiGroundTracksFade[i][j]);
        }
    }
}

void DrawJetSkiGroundTracks(void) {
    GXTexObj texObj;
    Mtx44 offsetProj;
    Mtx44 proj;
    s16 k;
    s16 player;
    s16 head;
    s16 firstVtx;
    s16 start;
    s16 stage;
    Camera* cam;

    PAD_STACK(4);
    DCStoreRangeNoSync(JetSkiGroundTracksVerts[GameStateFrameCounter & 1], NumCharactersInRace * MAX_POINTS * 2 * sizeof(Vec));

    memcpy(proj, Cameras[PlayerWindowToRender].projMtx, sizeof(Mtx44));
    cam = &Cameras[PlayerWindowToRender];
    Camera_MTXPerspectiveOffset(cam->currentFov, (f32)pRenderMode->fbWidth / (f32)pRenderMode->xfbHeight,
                                2.0f + cam->nearZ, cam->farZ, cam->field9_0x60, cam->tiltMaybe, offsetProj);
    proj[2][3] = offsetProj[2][3];
    proj[2][2] = offsetProj[2][2];
    GXSetProjection(proj, GX_PERSPECTIVE);

    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetCullMode(GX_CULL_NONE);
    GXSetZMode(GX_TRUE, GX_LEQUAL, GX_FALSE);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_INDEX16);
    GXSetVtxDesc(GX_VA_CLR0, GX_INDEX16);
    GXSetVtxDesc(GX_VA_TEX0, GX_INDEX16);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
    GXSetArray(GX_VA_POS, JetSkiGroundTracksVerts[GameStateFrameCounter & 1], sizeof(Vec));
    GXSetArray(GX_VA_CLR0, JetSkiGroundTracksAlphaRamp, sizeof(GXColor));
    GXSetArray(GX_VA_TEX0, lbl_8016DA44, 2 * sizeof(f32));
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0, GX_DISABLE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanCtrl(GX_ALPHA0, GX_DISABLE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetNumTexGens(2);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_TEXA, GX_CA_RASA, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    stage = 1;
    // The second stage multiplies in the projected overlay (shadows of the course) when it is lit
    if (CourseId == 2 || (NextGameState == 10 && (CourseId == 8 || CourseId == 3)) ||
        (CourseId == 6 && WeatherIndex == 0x10) || (CourseId == 3 && WeatherIndex == 0x13)) {
        GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR_NULL);
        GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_ZERO, GX_CC_HALF, GX_CC_CPREV, GX_CC_TEXC);
        GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_APREV);
        GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        stage = 2;
    } else if (CurWeatherParams->skyId != 1 && CurWeatherParams->skyId != 3 &&
               CurWeatherParams->skyId != 8 && CurWeatherParams->skyId != 9) {
        GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR_NULL);
        GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_ZERO, GX_CC_TEXC, GX_CC_CPREV, GX_CC_ZERO);
        GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_APREV);
        GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        stage = 2;
    }
    GXSetNumTevStages(stage);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    GXSetTexCoordGen2(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_POS, GX_TEXMTX0, GX_FALSE, GX_PTIDENTITY);
    GXLoadTexMtxImm(WorldToCourseMapTexMtx, GX_TEXMTX0, GX_MTX2x4);
    GXLoadTexObj(&JetSkiGroundTracksTexObj, GX_TEXMAP0);
    GXLoadTexObj(&ProjectedOverlayTexObj, GX_TEXMAP1);

    for (player = 0; player < NumCharactersInRace; player++) {
        firstVtx = player * MAX_POINTS * 2;
        head = JetSkiGroundTracksRunHead[player];
        start = 0;
        do {
            TEXGetGXTexObjFromPalette(JetSkiGroundTracksTexPalette, &texObj, JetSkiGroundTracksRunTex[player][head]);
            GXInitTexObjWrapMode(&texObj, GX_MIRROR, GX_CLAMP);
            GXLoadTexObj(&texObj, GX_TEXMAP0);
            k = start;
            start += JetSkiGroundTracksRunLen[player][head];
            start = start > MAX_POINTS ? MAX_POINTS : start;
            head = (head + 1) % MAX_POINTS;
            if (start - k >= 2) {
                GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, (start - k) * 2);
                GXPosition1x16(firstVtx + k * 2);
                GXColor1x16(head == (JetSkiGroundTracksRunHead[player] + 1) % MAX_POINTS
                                ? JetSkiGroundTracksFade[player][k]
                                : 0);
                GXTexCoord1x16(JetSkiGroundTracksUvColumn[player][k] * 2);
                GXPosition1x16(firstVtx + k * 2 + 1);
                GXColor1x16(head == (JetSkiGroundTracksRunHead[player] + 1) % MAX_POINTS
                                ? JetSkiGroundTracksFade[player][k]
                                : 0);
                GXTexCoord1x16(JetSkiGroundTracksUvColumn[player][k] * 2 + 1);
                for (k++; k < start - 1; k++) {
                    GXPosition1x16(firstVtx + k * 2);
                    GXColor1x16(JetSkiGroundTracksFade[player][k]);
                    GXTexCoord1x16(JetSkiGroundTracksUvColumn[player][k] * 2);
                    GXPosition1x16(firstVtx + k * 2 + 1);
                    GXColor1x16(JetSkiGroundTracksFade[player][k]);
                    GXTexCoord1x16(JetSkiGroundTracksUvColumn[player][k] * 2 + 1);
                }
                GXPosition1x16(firstVtx + k * 2);
                GXColor1x16(0);
                GXTexCoord1x16(JetSkiGroundTracksUvColumn[player][k] * 2);
                GXPosition1x16(firstVtx + k * 2 + 1);
                GXColor1x16(0);
                GXTexCoord1x16(JetSkiGroundTracksUvColumn[player][k] * 2 + 1);
            }
        } while (start < MAX_POINTS && JetSkiGroundTracksRunLen[player][head] > 0);
    }

    GXSetCullMode(GX_CULL_FRONT);
    GXSetBlendMode(GX_BM_NONE, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetProjection(Cameras[PlayerWindowToRender].projMtx, GX_PERSPECTIVE);
}
