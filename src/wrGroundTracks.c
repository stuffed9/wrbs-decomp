#include <dolphin.h>
#include <charPipeline/texPalette.h>
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include "placeholder.h"

// Tire tracks that the jetskis leave on the ground (sand, grass...): a strip of quads per jetski, drawn
// as a textured, fading ribbon. Each frame a jetski that touches the ground adds a new pair of points
// to its ribbon and the older points shift back; points fade out over 127 frames.

#define MAX_PLAYERS 8
#define MAX_POINTS 150 // points per ribbon, 2 vertices each
#define NUM_UV_COLUMNS 11 // columns of the track texture coordinate table

typedef struct HullPoint {
    Vec pos;
    u8 unkC[0x1C - 0xC];
    u32 flags; // 0x1C: bit 2 = touching the ground
    Vec groundNormalMaybe; // 0x20
    f32 groundDistMaybe;   // 0x2C
    s16 groundSurfaceType; // 0x30
    u8 unk32[0x34 - 0x32];
} HullPoint;

typedef struct JetSki {
    u8 unk0[0x44];
    Vec position; // 0x44
    u8 unk50[0x90 - 0x50];
    HullPoint hullPoints[12]; // 0x90
    u8 unk300[0xD60 - 0x300];
    Vec prevFramePosition; // 0xD60
    u8 unkD6C[0x119C - 0xD6C];
} JetSki;

typedef struct WeatherParams {
    u8 unk0[0x175];
    u8 skyId; // 0x175
} WeatherParams;

typedef struct Camera {
    u8 unk0[0x5C];
    f32 currentFov; // 0x5C
    f32 unk60;
    f32 unk64;
    f32 nearZ; // 0x68
    f32 farZ;  // 0x6C
    u8 unk70[0xC4 - 0x70];
    Mtx44 projMtx; // 0xC4
    u8 unk104[0x154 - 0x104];
} Camera;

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

typedef struct AramFile {
    u32 aramAddr;
    u32 length;
} AramFile;

extern AramFile lbl_803462B4[];

// Per surface type: the track texture on normal skies and on skies 1, 3, 8 and 9. 5 = no track.
extern u8 lbl_8016DA20[][2];
// Texture coordinates of the track texture, one (u, v) pair per column
extern f32 lbl_8016DA44[NUM_UV_COLUMNS][2];

void* CopyARAMToSRAM(u32 aramAddr, u32 length);
void UnpackTexPalette(TEXPalettePtr pal);
void Camera_MTXPerspectiveOffset(f32 fov, f32 aspect, f32 nearZ, f32 farZ, f32 offX, f32 offY, Mtx44 out);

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
        JetSkiGroundTracksTexPalette = CopyARAMToSRAM(lbl_803462B4[5].aramAddr, lbl_803462B4[5].length);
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
static BOOL HullPointLeavesTrack(HullPoint* hp) {
    BOOL touching = FALSE;
    BOOL validType = FALSE;
    BOOL result = FALSE;

    if ((hp->flags & 4) && hp->groundSurfaceType < 17) {
        touching = TRUE;
    }
    if (touching && hp->groundSurfaceType >= 0) {
        validType = TRUE;
    }
    if (validType && lbl_8016DA20[hp->groundSurfaceType][0] != 5) {
        result = TRUE;
    }
    return result;
}

// Starts a new run of points: moves the ring buffer head back by one
static void StartTrackRun(s16 player) {
    s16 head = JetSkiGroundTracksRunHead[player] - 1;

    JetSkiGroundTracksRunHead[player] = head;
    if (head < 0) {
        JetSkiGroundTracksRunHead[player] = MAX_POINTS - 1;
    }
    JetSkiGroundTracksRunLen[player][JetSkiGroundTracksRunHead[player]] = 0;
}

void UpdateJetSkiGroundTracks(void) {
    s16 i;
    s16 j;
    u8 added;
    u16 mask;
    JetSki* jetSki;
    HullPoint* left;
    HullPoint* right;
    s16 type;
    s16 tex;
    Vec* verts;
    f32 dx;
    f32 dz;
    f32 len;
    f32 dotA;
    f32 dotB;

    for (i = 0; i < NumCharactersInRace; i++) {
        jetSki = &JetSkis[i];
        added = FALSE;

        mask = 0;
        mask |= HullPointLeavesTrack(&jetSki->hullPoints[GroundTrackHullPointIdxMaybe[1]]) ? 2 : 0;
        mask |= HullPointLeavesTrack(&jetSki->hullPoints[GroundTrackHullPointIdxMaybe[0]]) ? 1 : 0;
        mask |= HullPointLeavesTrack(&jetSki->hullPoints[GroundTrackHullPointIdxMaybe[2]]) ? 4 : 0;
        mask |= HullPointLeavesTrack(&jetSki->hullPoints[GroundTrackHullPointIdxMaybe[3]]) ? 8 : 0;
        mask |= HullPointLeavesTrack(&jetSki->hullPoints[GroundTrackHullPointIdxMaybe2[0]]) ? 16 : 0;
        mask |= HullPointLeavesTrack(&jetSki->hullPoints[GroundTrackHullPointIdxMaybe2[1]]) ? 32 : 0;
        mask |= HullPointLeavesTrack(&jetSki->hullPoints[GroundTrackHullPointIdxMaybe2[2]]) ? 64 : 0;
        mask |= HullPointLeavesTrack(&jetSki->hullPoints[GroundTrackHullPointIdxMaybe2[3]]) ? 128 : 0;

        if (mask == 0) {
            JetSkiGroundTracksSource[i] = 0xFF;
            if (JetSkiGroundTracksRunLen[i][JetSkiGroundTracksRunHead[i]] > 0) {
                StartTrackRun(i);
            }
        } else {
            // Direction the jetski moved, normalized
            dx = jetSki->position.x - jetSki->prevFramePosition.x;
            dz = jetSki->position.z - jetSki->prevFramePosition.z;
            if (dx != 0.0f || dz != 0.0f) {
                len = dx * dx + dz * dz;
                if (len > 0.0f) {
                    len = sqrtf(len);
                }
                len = 1.0f / len;
                dx *= len;
                dz *= len;
            }

            // Pick the pair of hull points that is more along the direction of movement
            dotA = dx * (jetSki->hullPoints[GroundTrackHullPointIdxMaybe[0]].pos.x -
                         jetSki->hullPoints[GroundTrackHullPointIdxMaybe2[3]].pos.x) +
                   dz * (jetSki->hullPoints[GroundTrackHullPointIdxMaybe[0]].pos.z -
                         jetSki->hullPoints[GroundTrackHullPointIdxMaybe2[3]].pos.z);
            dotA = (dotA >= 0.0f) ? dotA : -dotA;
            dotB = dx * (jetSki->hullPoints[GroundTrackHullPointIdxMaybe[3]].pos.x -
                         jetSki->hullPoints[GroundTrackHullPointIdxMaybe2[0]].pos.x) +
                   dz * (jetSki->hullPoints[GroundTrackHullPointIdxMaybe[3]].pos.z -
                         jetSki->hullPoints[GroundTrackHullPointIdxMaybe2[0]].pos.z);
            dotB = (dotB >= 0.0f) ? dotB : -dotB;
            if (dotA > dotB) {
                left = &jetSki->hullPoints[GroundTrackHullPointIdxMaybe[3]];
                right = &jetSki->hullPoints[GroundTrackHullPointIdxMaybe2[0]];
                JetSkiGroundTracksSource[i] = 0;
            } else {
                left = &jetSki->hullPoints[GroundTrackHullPointIdxMaybe[0]];
                right = &jetSki->hullPoints[GroundTrackHullPointIdxMaybe2[3]];
                JetSkiGroundTracksSource[i] = 1;
            }

            if (left->groundNormalMaybe.y > 0.7f && right->groundNormalMaybe.y > 0.7f &&
                ((left->flags & 4) || left->groundDistMaybe <= 0.0f) &&
                ((right->flags & 4) || right->groundDistMaybe <= 0.0f)) {
                // The surface under the first hull point that leaves a track decides the texture
                if (mask & 1) {
                    type = jetSki->hullPoints[GroundTrackHullPointIdxMaybe[0]].groundSurfaceType;
                } else if (mask & 2) {
                    type = jetSki->hullPoints[GroundTrackHullPointIdxMaybe[1]].groundSurfaceType;
                } else if (mask & 4) {
                    type = jetSki->hullPoints[GroundTrackHullPointIdxMaybe[2]].groundSurfaceType;
                } else if (mask & 8) {
                    type = jetSki->hullPoints[GroundTrackHullPointIdxMaybe[3]].groundSurfaceType;
                } else if (mask & 16) {
                    type = jetSki->hullPoints[GroundTrackHullPointIdxMaybe2[0]].groundSurfaceType;
                } else if (mask & 32) {
                    type = jetSki->hullPoints[GroundTrackHullPointIdxMaybe2[1]].groundSurfaceType;
                } else if (mask & 64) {
                    type = jetSki->hullPoints[GroundTrackHullPointIdxMaybe2[2]].groundSurfaceType;
                } else {
                    type = jetSki->hullPoints[GroundTrackHullPointIdxMaybe2[3]].groundSurfaceType;
                }

                if (CurWeatherParams->skyId == 1 || CurWeatherParams->skyId == 3 ||
                    CurWeatherParams->skyId == 8 || CurWeatherParams->skyId == 9) {
                    tex = lbl_8016DA20[type][1];
                } else {
                    tex = lbl_8016DA20[type][0];
                }

                if (tex != JetSkiGroundTracksRunTex[i][JetSkiGroundTracksRunHead[i]] &&
                    JetSkiGroundTracksRunLen[i][JetSkiGroundTracksRunHead[i]] > 0) {
                    StartTrackRun(i);
                }
                JetSkiGroundTracksRunTex[i][JetSkiGroundTracksRunHead[i]] = tex;
                JetSkiGroundTracksLastPos[i].x = jetSki->position.x;
                JetSkiGroundTracksLastPos[i].y = jetSki->position.y;
                JetSkiGroundTracksLastPos[i].z = jetSki->position.z;
                JetSkiGroundTracksRunLen[i][JetSkiGroundTracksRunHead[i]] =
                    JetSkiGroundTracksRunLen[i][JetSkiGroundTracksRunHead[i]] + 1;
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
                verts = JetSkiGroundTracksVerts[GameStateFrameCounter & 1][i];
                verts[0].x = left->pos.x;
                verts[0].y = left->pos.y;
                verts[0].z = left->pos.z;
                verts[0].x += left->groundNormalMaybe.x * left->groundDistMaybe;
                verts[0].y += left->groundNormalMaybe.y * left->groundDistMaybe;
                verts[0].z += left->groundNormalMaybe.z * left->groundDistMaybe;
                verts[1].x = right->pos.x;
                verts[1].y = right->pos.y;
                verts[1].z = right->pos.z;
                verts[1].x += right->groundNormalMaybe.x * right->groundDistMaybe;
                verts[1].y += right->groundNormalMaybe.y * right->groundDistMaybe;
                verts[1].z += right->groundNormalMaybe.z * right->groundDistMaybe;
                JetSkiGroundTracksFade[i][0] = 127;
                JetSkiGroundTracksUvColumn[i][0] = rand() % NUM_UV_COLUMNS;
            }
        }

        if (!added) {
            memcpy(JetSkiGroundTracksVerts[GameStateFrameCounter & 1][i],
                   JetSkiGroundTracksVerts[(GameStateFrameCounter & 1) ^ 1][i],
                   MAX_POINTS * 2 * sizeof(Vec));
        }

        for (j = 0; j < MAX_POINTS; j++) {
            if (JetSkiGroundTracksFade[i][j] == 0) {
                JetSkiGroundTracksFade[i][j] = 0;
            } else {
                JetSkiGroundTracksFade[i][j] = JetSkiGroundTracksFade[i][j] - 1;
            }
        }
    }
}

void DrawJetSkiGroundTracks(void) {
    GXTexObj texObj;
    Mtx44 offsetProj;
    Mtx44 proj;
    s16 player;
    s16 head;
    s16 start;
    s16 k;
    s16 stage;
    Camera* cam;

    PAD_STACK(4);
    DCStoreRangeNoSync(JetSkiGroundTracksVerts[GameStateFrameCounter & 1], NumCharactersInRace * MAX_POINTS * 2 * sizeof(Vec));

    memcpy(proj, Cameras[PlayerWindowToRender].projMtx, sizeof(Mtx44));
    cam = &Cameras[PlayerWindowToRender];
    Camera_MTXPerspectiveOffset(cam->currentFov, (f32)pRenderMode->fbWidth / (f32)pRenderMode->xfbHeight,
                                2.0f + cam->nearZ, cam->farZ, cam->unk60, cam->unk64, offsetProj);
    proj[2][2] = offsetProj[2][2];
    proj[2][3] = offsetProj[2][3];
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
        head = JetSkiGroundTracksRunHead[player];
        start = 0;
        do {
            TEXGetGXTexObjFromPalette(JetSkiGroundTracksTexPalette, &texObj, JetSkiGroundTracksRunTex[player][head]);
            GXInitTexObjWrapMode(&texObj, GX_MIRROR, GX_CLAMP);
            GXLoadTexObj(&texObj, GX_TEXMAP0);
            k = start;
            start += JetSkiGroundTracksRunLen[player][head];
            if (start > MAX_POINTS) {
                start = MAX_POINTS;
            }
            head = (head + 1) % MAX_POINTS;
            if (start - k >= 2) {
                GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, (start - k) * 2);
                GXPosition1x16(player * MAX_POINTS * 2 + k * 2);
                GXColor1x16(head == (JetSkiGroundTracksRunHead[player] + 1) % MAX_POINTS
                                ? JetSkiGroundTracksFade[player][k]
                                : 0);
                GXTexCoord1x16(JetSkiGroundTracksUvColumn[player][k] * 2);
                GXPosition1x16(player * MAX_POINTS * 2 + k * 2 + 1);
                GXColor1x16(head == (JetSkiGroundTracksRunHead[player] + 1) % MAX_POINTS
                                ? JetSkiGroundTracksFade[player][k]
                                : 0);
                GXTexCoord1x16(JetSkiGroundTracksUvColumn[player][k] * 2 + 1);
                for (k++; k < start - 1; k++) {
                    GXPosition1x16(player * MAX_POINTS * 2 + k * 2);
                    GXColor1x16(JetSkiGroundTracksFade[player][k]);
                    GXTexCoord1x16(JetSkiGroundTracksUvColumn[player][k] * 2);
                    GXPosition1x16(player * MAX_POINTS * 2 + k * 2 + 1);
                    GXColor1x16(JetSkiGroundTracksFade[player][k]);
                    GXTexCoord1x16(JetSkiGroundTracksUvColumn[player][k] * 2 + 1);
                }
                GXPosition1x16(player * MAX_POINTS * 2 + k * 2);
                GXColor1x16(0);
                GXTexCoord1x16(JetSkiGroundTracksUvColumn[player][k] * 2);
                GXPosition1x16(player * MAX_POINTS * 2 + k * 2 + 1);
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
