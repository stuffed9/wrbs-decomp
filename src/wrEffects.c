#include <dolphin.h>
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <charPipeline/texPalette.h>
#include <wr/animal.h>
#include <wr/camera.h>
#include <wr/filecontents.h>
#include <wr/jetski.h>
#include <wr/weatherparams.h>
#include <wr/wrEffects.h>
#include <wr/wrMain.h>
#include <wr/wrRainDroplets.h>
#include <wr/wrSpatialSound.h>

// The water effects of the jetskis (wakes, spray and the jet of the nozzle), the splash of a retired
// jetski, and the fireworks at the end of a race. The vertex arrays are double buffered: the CPU
// writes one while the GPU draws the other.

#define MAX_JETSKIS 8
#define MAX_WAKE_LENGTH 60 // segments of a wake, fewer with more players
#define WAKE_WIDTH 9       // vertices across a wake segment
#define NUM_SPRAY_PARTICLES 135
#define NUM_NOZZLE_SEGMENTS 10
#define NUM_SPLASH_PARTICLES 60
#define NUM_FIREWORK_PARTICLES 2000

extern s16 CourseId;
extern s16 WeatherIndex;
extern s16 KeepCourseDataLoadedMaybe;
extern s16 ChampionshipLost;
extern s16 NumHumanPlayers;
extern s16 PlayerWindowToRender;
extern s16 TransitionStateMaybe;
extern s16 CurrentWaterLevel;
extern s32 NextGameState;
extern s32 NumCharactersInRace;
extern u32 GameStateFrameCounter;
extern WeatherParams* CurWeatherParams;
extern Camera Cameras[];
extern JetSki JetSkis[];
extern Mtx CurViewMtx;
extern Mtx sJetSkiViewPosMtx[][20];
extern s8 JetSkiLodPerWindow[4][8];
extern GXTexObj ProjectedOverlayTexObj;
extern Mtx WorldToCourseMapTexMtx;
extern Vec WeatherWind;
extern s32 (*GetWaveHeightAt)(s32 x, s32 z);
extern AramFile lbl_803462B4[];

// A particle of a retire splash or of the spray of a jetski, drawn as a quad.
typedef struct SplashParticle {
    Vec pos;      // 0x0
    Vec vel;      // 0xC
    f32 size;     // 0x18
    f32 sizeVel;  // 0x1C
    f32 alpha;    // 0x20, 0 to 1
    u8 life;      // 0x24, frames left, 0 = free
    u8 player;    // 0x25, window whose camera the quad faces
    u8 kind;      // 0x26
    u8 unk27;     // 0x27
} SplashParticle;

// Velocity and alpha of one vertex of a wake.
typedef struct WakeVtxState {
    Vec vel;  // 0x0
    u8 alpha; // 0xC
} WakeVtxState;

typedef struct FireworkParticle {
    Vec targetPos;  // 0x0, where the head eases toward
    s32 life;       // 0xC, frames left, 0 = free
    s32 kind;       // 0x10, 0 = rocket, else spark colour mode in the low 7 bits, 0x80 = falls
    GXColor color;  // 0x14
    GXColor color2; // 0x18, mode 3 sparks fade toward it
} FireworkParticle;

// The line of a firework particle: the head is drawn opaque and the tail transparent.
typedef struct FireworkVtx {
    Vec head; // 0x0
    Vec tail; // 0xC
} FireworkVtx;

static Vec JetSkiPrevSideDir[MAX_JETSKIS];     // 0x0, x axis of the jetski last frame
static f32 JetSkiTurnDot[MAX_JETSKIS];         // 0x60
static f32 JetSkiHorizSpeed[MAX_JETSKIS];      // 0x80
static s8 JetSkiLodLastFrame[4][MAX_JETSKIS];  // 0xA0, per window
static s16 JetSkiFramesInAir[MAX_JETSKIS];     // 0xC0
static SplashParticle RetireSplashParticles[NUM_SPLASH_PARTICLES]; // 0xD0
static Vec RetireSplashVerts[2][NUM_SPLASH_PARTICLES][4] ATTRIBUTE_ALIGN(32);           // 0xA40
static GXColor RetireSplashColors[2][NUM_SPLASH_PARTICLES] ATTRIBUTE_ALIGN(32);         // 0x20C0
static WakeVtxState WakeVtxStates[MAX_JETSKIS][MAX_WAKE_LENGTH][WAKE_WIDTH];   // 0x22A0
static s16 WakeStep[MAX_JETSKIS];                                             // 0x130A0, -1 = no wake
static Vec WakeVerts[2][MAX_JETSKIS][MAX_WAKE_LENGTH][WAKE_WIDTH] ATTRIBUTE_ALIGN(32);            // 0x130C0
static GXColor WakeColors[2][MAX_JETSKIS][MAX_WAKE_LENGTH][WAKE_WIDTH] ATTRIBUTE_ALIGN(32);       // 0x2C5C0
static f32 WakeTexCoords[2][MAX_JETSKIS][MAX_WAKE_LENGTH][WAKE_WIDTH][2] ATTRIBUTE_ALIGN(32);     // 0x34CC0
static SplashParticle SprayParticles[MAX_JETSKIS][NUM_SPRAY_PARTICLES];       // 0x45AC0
static Vec SprayVerts[2][4][MAX_JETSKIS][NUM_SPRAY_PARTICLES][4] ATTRIBUTE_ALIGN(32);             // 0x50380, per window
static GXColor SprayColors[2][MAX_JETSKIS][NUM_SPRAY_PARTICLES] ATTRIBUTE_ALIGN(32);              // 0xB5780
static Vec NozzleVels[MAX_JETSKIS][NUM_NOZZLE_SEGMENTS];                      // 0xB7940
static Vec NozzleVerts[2][MAX_JETSKIS][NUM_NOZZLE_SEGMENTS][3] ATTRIBUTE_ALIGN(32);               // 0xB7D00
static GXColor NozzleColors[2][MAX_JETSKIS][NUM_NOZZLE_SEGMENTS][3] ATTRIBUTE_ALIGN(32);          // 0xB9380
static f32 NozzleTexCoords[2][MAX_JETSKIS][NUM_NOZZLE_SEGMENTS][3][2] ATTRIBUTE_ALIGN(32);        // 0xB9B00
static s32 WakeStepLastFrame[MAX_JETSKIS];                                    // 0xBAA00

extern TEXPalettePtr lbl_806911E0;  // textures of the water effects
extern s8 lbl_806911E4[MAX_JETSKIS]; // best LOD of each jetski over the windows, -1 = not seen
extern s32 lbl_806911EC;            // segments in a wake
extern s16 lbl_806911F0;            // ring buffer head of the wakes
extern f32 lbl_806911F4;            // scroll of the wake texture

// Distance behind the jetski of the retire splash, per character, -1 = none
extern f32 lbl_8025AEE0[];

extern s32 FireworksActive;
extern FireworkParticle* FireworkPool;
extern FireworkVtx (*FireworkVtxBuf)[NUM_FIREWORK_PARTICLES]; // double buffered
extern s32 FireworkLaunchAngleMinDeg;
extern s32 FireworkLaunchAngleMaxDeg;

// Where the fireworks sound comes from on course 2.
typedef struct FireworksSoundSource {
    f32 x;       // 0x0
    f32 z;       // 0x4
    f32 offset;  // 0x8
    f32 maxDist; // 0xC
    f32 minDist; // 0x10
    f32 unk14;   // 0x14
} FireworksSoundSource;

extern FireworksSoundSource lbl_8025AF18;

// TODO: the .rodata of the TU, from 0x8016D678; more objects follow
extern f32 lbl_8016D678[4][2]; // texture coordinates of a particle quad

void InitJetSkiWaterEffects(void) {
    s16 i;
    s16 j;
    s16 k;

    switch (NumHumanPlayers) {
    case 1:
        lbl_806911EC = 60;
        break;
    case 2:
        lbl_806911EC = 40;
        break;
    case 3:
        lbl_806911EC = 28;
        break;
    default:
        lbl_806911EC = 28;
        break;
    }
    lbl_806911F0 = 0;
    for (i = 0; i < MAX_JETSKIS; i++) {
        for (j = 0; j < MAX_WAKE_LENGTH; j++) {
            for (k = 0; k < WAKE_WIDTH; k++) {
                WakeVtxStates[i][j][k].alpha = 0;
                WakeColors[0][i][j][k].a = 0;
                WakeColors[1][i][j][k].a = 0;
                WakeVerts[0][i][j][k].x = WakeVerts[1][i][j][k].x = JetSkis[i].position.x;
                WakeVerts[0][i][j][k].y = WakeVerts[1][i][j][k].y = JetSkis[i].position.y;
                WakeVerts[0][i][j][k].z = WakeVerts[1][i][j][k].z = JetSkis[i].position.z;
            }
        }
    }
    for (i = 0; i < 2; i++) {
        for (j = 0; j < NumCharactersInRace; j++) {
            for (k = 0; k < NUM_SPRAY_PARTICLES; k++) {
                SprayColors[i][j][k].b = 255;
                SprayColors[i][j][k].g = 255;
                SprayColors[i][j][k].r = 255;
                SprayColors[i][j][k].a = 0;
            }
        }
    }
    for (i = 0; i < NumCharactersInRace; i++) {
        for (j = 0; j < NUM_SPRAY_PARTICLES; j++) {
            SprayParticles[i][j].life = 0;
        }
    }
    for (i = 0; i < NumCharactersInRace; i++) {
        for (j = 0; j < NUM_NOZZLE_SEGMENTS; j++) {
            for (k = 0; k < 3; k++) {
                NozzleColors[0][i][j][k].a = 0;
                NozzleColors[1][i][j][k].a = 0;
                NozzleVerts[0][i][j][k].x = NozzleVerts[1][i][j][k].x = JetSkis[i].position.x;
                NozzleVerts[0][i][j][k].y = NozzleVerts[1][i][j][k].y = JetSkis[i].position.y;
                NozzleVerts[0][i][j][k].z = NozzleVerts[1][i][j][k].z = JetSkis[i].position.z;
            }
        }
    }
    for (i = 0; i < NUM_SPLASH_PARTICLES; i++) {
        RetireSplashParticles[i].life = 0;
    }
    for (i = 0; i < NumHumanPlayers; i++) {
        for (j = 0; j < NumCharactersInRace; j++) {
            JetSkiLodLastFrame[i][j] = -1;
        }
    }
    if (KeepCourseDataLoadedMaybe != 1) {
        lbl_806911E0 = CopyARAMToSRAM(lbl_803462B4[4].aramAddr, lbl_803462B4[4].length);
        UnpackTexPalette(lbl_806911E0);
    }
}

void FreeJetSkiWaterEffectsTextures(void) {
    if (lbl_806911E0 != NULL) {
        TEXReleasePalette(&lbl_806911E0);
    }
    lbl_806911E0 = NULL;
}

void UpdateJetSkiWaterEffects(void) {
    s16 i;
    s16 j;
    s16 k;
    f32 dx;
    f32 dz;

    for (i = 0; i < NumCharactersInRace; i++) {
        lbl_806911E4[i] = JetSkiLodPerWindow[0][i];
        for (j = 1; j < NumHumanPlayers; j++) {
            if (JetSkiLodPerWindow[j][i] != -1 &&
                (JetSkiLodPerWindow[j][i] < lbl_806911E4[i] || lbl_806911E4[i] == -1)) {
                lbl_806911E4[i] = JetSkiLodPerWindow[j][i];
            }
        }
        if (JetSkiLodLastFrame[PlayerWindowToRender][i] == -1) {
            for (j = 0; j < NUM_SPRAY_PARTICLES; j++) {
                SprayParticles[i][j].life = 0;
            }
            for (j = 0; j < NUM_NOZZLE_SEGMENTS; j++) {
                for (k = 0; k < 3; k++) {
                    NozzleColors[0][i][j][k].a = 0;
                    NozzleColors[1][i][j][k].a = 0;
                    NozzleVerts[0][i][j][k].x = NozzleVerts[1][i][j][k].x = JetSkis[i].position.x;
                    NozzleVerts[0][i][j][k].y = NozzleVerts[1][i][j][k].y = JetSkis[i].position.y;
                    NozzleVerts[0][i][j][k].z = NozzleVerts[1][i][j][k].z = JetSkis[i].position.z;
                }
            }
        }
        if (WakeStep[i] == -1) {
            for (j = 0; j < MAX_WAKE_LENGTH; j++) {
                for (k = 0; k < WAKE_WIDTH; k++) {
                    WakeVtxStates[i][j][k].alpha = 0;
                    WakeColors[0][i][j][k].a = 0;
                    WakeColors[1][i][j][k].a = 0;
                    WakeVerts[0][i][j][k].x = WakeVerts[1][i][j][k].x = JetSkis[i].position.x;
                    WakeVerts[0][i][j][k].y = WakeVerts[1][i][j][k].y = JetSkis[i].position.y;
                    WakeVerts[0][i][j][k].z = WakeVerts[1][i][j][k].z = JetSkis[i].position.z;
                }
            }
        }
        dx = JetSkis[i].position.x - JetSkis[i].prevFramePosition.x;
        dz = JetSkis[i].position.z - JetSkis[i].prevFramePosition.z;
        JetSkiHorizSpeed[i] = sqrtf(dx * dx + dz * dz);
        JetSkiTurnDot[i] = sJetSkiViewPosMtx[i][19][0][2] * JetSkiPrevSideDir[i].x +
                           sJetSkiViewPosMtx[i][19][1][2] * JetSkiPrevSideDir[i].y +
                           sJetSkiViewPosMtx[i][19][2][2] * JetSkiPrevSideDir[i].z;
        if ((JetSkis[i].hullPoints[0].flags & 1) || (JetSkis[i].hullPoints[2].flags & 1)) {
            JetSkiFramesInAir[i] = 0;
        } else {
            JetSkiFramesInAir[i]++;
        }
    }
    UpdateJetSkiWakes();
    UpdateJetSkiSprayParticles();
    UpdateJetSkiNozzleJet();
    UpdateRetireSplashParticles();
    for (i = 0; i < NumCharactersInRace; i++) {
        for (j = 0; j < NumHumanPlayers; j++) {
            JetSkiLodLastFrame[j][i] = lbl_806911E4[i];
        }
        JetSkiPrevSideDir[i].x = sJetSkiViewPosMtx[i][19][0][0];
        JetSkiPrevSideDir[i].y = sJetSkiViewPosMtx[i][19][1][0];
        JetSkiPrevSideDir[i].z = sJetSkiViewPosMtx[i][19][2][0];
    }
}

void DrawJetSkiWaterEffects(void) {
    GXLoadPosMtxImm(CurViewMtx, GX_PNMTX0);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetCullMode(GX_CULL_BACK);
    GXSetZMode(GX_TRUE, GX_LESS, GX_FALSE);
    GXSetZCompLoc(GX_TRUE);
    GXSetAlphaCompare(GX_GREATER, 0, GX_AOP_AND, GX_GREATER, 0);
    DrawJetSkiWakes();
    DrawJetSkiSprayParticles(1);
    DrawJetSkiNozzleJet();
    DrawRetireSplashParticles();
    GXSetCullMode(GX_CULL_FRONT);
    GXSetBlendMode(GX_BM_NONE, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
}

void DrawJetSkiWakes(void) {
    GXTexObj texObj;
    Mtx mtx;
    s32 i;
    s32 j;
    s32 k;
    s32 base;
    s32 a;
    s32 b;
    u8 numStages;

    DCStoreRangeNoSync(WakeVerts[GameStateFrameCounter & 1],
                       NumCharactersInRace * lbl_806911EC * WAKE_WIDTH * sizeof(Vec));
    DCStoreRangeNoSync(WakeColors[GameStateFrameCounter & 1],
                       NumCharactersInRace * lbl_806911EC * WAKE_WIDTH * sizeof(GXColor));
    DCStoreRangeNoSync(WakeTexCoords[GameStateFrameCounter & 1],
                       NumCharactersInRace * lbl_806911EC * WAKE_WIDTH * 2 * sizeof(f32));
    TEXGetGXTexObjFromPalette(lbl_806911E0, &texObj, 0);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_INDEX16);
    GXSetVtxDesc(GX_VA_CLR0, GX_INDEX16);
    GXSetVtxDesc(GX_VA_TEX0, GX_INDEX16);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
    GXSetArray(GX_VA_POS, WakeVerts[GameStateFrameCounter & 1], sizeof(Vec));
    GXSetArray(GX_VA_CLR0, WakeColors[GameStateFrameCounter & 1], sizeof(GXColor));
    GXSetArray(GX_VA_TEX0, WakeTexCoords[GameStateFrameCounter & 1], 2 * sizeof(f32));
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0, GX_FALSE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanCtrl(GX_ALPHA0, GX_FALSE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetNumTexGens(2);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ONE);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_TEXA, GX_CA_RASA, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    numStages = 1;
    if (CourseId == 2 || (NextGameState == 10 && (CourseId == 8 || CourseId == 3)) ||
        (CourseId == 6 && WeatherIndex == 16) || (CourseId == 3 && WeatherIndex == 19)) {
        GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR_NULL);
        GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_HALF, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
        GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_APREV);
        GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        numStages = 2;
    } else if (CurWeatherParams->skyId != 1 && CurWeatherParams->skyId != 3 && CurWeatherParams->skyId != 8 &&
               CurWeatherParams->skyId != 9) {
        GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR_NULL);
        GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
        GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_APREV);
        GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        numStages = 2;
    }
    GXSetNumTevStages(numStages);
    if (TransitionStateMaybe == -1 && PlayerWindowToRender == 0) {
        lbl_806911F4 -= 0.05f;
    }
    MTXTrans(mtx, 0.0f, lbl_806911F4, 0.0f);
    GXLoadTexMtxImm(mtx, GX_TEXMTX0, GX_MTX2x4);
    GXLoadTexMtxImm(WorldToCourseMapTexMtx, GX_TEXMTX1, GX_MTX2x4);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_TEXMTX0, GX_FALSE, GX_PTIDENTITY);
    GXSetTexCoordGen2(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_POS, GX_TEXMTX1, GX_FALSE, GX_PTIDENTITY);
    GXLoadTexObj(&texObj, GX_TEXMAP0);
    GXLoadTexObj(&ProjectedOverlayTexObj, GX_TEXMAP1);
    for (i = 0, base = 0; i < NumCharactersInRace; i++, base += MAX_WAKE_LENGTH * WAKE_WIDTH) {
        if (WakeStep[i] != -1) {
            for (j = 0; j < lbl_806911EC - WakeStep[i]; j += WakeStep[i]) {
                a = base + (j + lbl_806911F0) % lbl_806911EC * WAKE_WIDTH;
                b = base + (j + lbl_806911F0 + WakeStep[i]) % lbl_806911EC * WAKE_WIDTH;
                GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, WAKE_WIDTH * 2);
                for (k = 0; k < WAKE_WIDTH; k++) {
                    GXPosition1x16(b + k);
                    GXColor1x16(b + k);
                    GXTexCoord1x16(b + k);
                    GXPosition1x16(a + k);
                    GXColor1x16(a + k);
                    GXTexCoord1x16(a + k);
                }
            }
        }
    }
}

void DrawJetSkiSprayParticles(s8 opaque) {
    GXTexObj texObj;
    s32 i;
    s32 j;
    s32 n;
    SplashParticle* p;

    DCStoreRangeNoSync(SprayVerts[GameStateFrameCounter & 1][PlayerWindowToRender],
                       NumCharactersInRace * NUM_SPRAY_PARTICLES * 4 * sizeof(Vec));
    DCStoreRangeNoSync(SprayColors[GameStateFrameCounter & 1],
                       NumCharactersInRace * NUM_SPRAY_PARTICLES * sizeof(GXColor));
    TEXGetGXTexObjFromPalette(lbl_806911E0, &texObj, 1);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_INDEX16);
    GXSetVtxDesc(GX_VA_CLR0, GX_INDEX16);
    GXSetVtxDesc(GX_VA_TEX0, GX_INDEX8);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
    GXSetArray(GX_VA_POS, SprayVerts[GameStateFrameCounter & 1][PlayerWindowToRender], sizeof(Vec));
    GXSetArray(GX_VA_CLR0, SprayColors[GameStateFrameCounter & 1], sizeof(GXColor));
    GXSetArray(GX_VA_TEX0, lbl_8016D678, 2 * sizeof(f32));
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0, GX_FALSE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanCtrl(GX_ALPHA0, GX_FALSE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetNumTexGens(1);
    if (CourseId == 2 || (NextGameState == 10 && (CourseId == 8 || CourseId == 3)) ||
        (CourseId == 6 && WeatherIndex == 16) || (CourseId == 3 && WeatherIndex == 19)) {
        GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
        GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_HALF, GX_CC_ZERO, GX_CC_ZERO, GX_CC_RASC);
    } else if (CurWeatherParams->skyId != 1 && CurWeatherParams->skyId != 3 && CurWeatherParams->skyId != 8 &&
               CurWeatherParams->skyId != 9) {
        if (CourseId == 8) {
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
            GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_RASC, GX_CC_ONE, GX_CC_HALF, GX_CC_ZERO);
        } else {
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
            GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_RASC);
        }
    } else {
        GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
        GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ONE);
    }
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_TEXA, GX_CA_RASA, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetNumTevStages(1);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    GXLoadTexObj(&texObj, GX_TEXMAP0);
    n = 0;
    for (i = 0; i < NumCharactersInRace; i++) {
        if (lbl_806911E4[i] != -1) {
            p = SprayParticles[i];
            for (j = 0; j < NUM_SPRAY_PARTICLES; j++, p++, n++) {
                if (p->life != 0 && ((opaque && p->kind < 2) || (!opaque && p->kind == 2))) {
                    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
                    GXPosition1x16(n * 4);
                    GXColor1x16(n);
                    GXTexCoord1x8(0);
                    GXPosition1x16(n * 4 + 1);
                    GXColor1x16(n);
                    GXTexCoord1x8(1);
                    GXPosition1x16(n * 4 + 2);
                    GXColor1x16(n);
                    GXTexCoord1x8(2);
                    GXPosition1x16(n * 4 + 3);
                    GXColor1x16(n);
                    GXTexCoord1x8(3);
                }
            }
        } else {
            n += NUM_SPRAY_PARTICLES;
        }
    }
}

void DrawJetSkiNozzleJet(void) {
    GXTexObj texObj;
    s32 i;
    s32 j;
    s32 n;
    u8 numStages;

    DCStoreRangeNoSync(NozzleVerts[GameStateFrameCounter & 1],
                       NumCharactersInRace * NUM_NOZZLE_SEGMENTS * 3 * sizeof(Vec));
    DCStoreRangeNoSync(NozzleColors[GameStateFrameCounter & 1],
                       NumCharactersInRace * NUM_NOZZLE_SEGMENTS * 3 * sizeof(GXColor));
    DCStoreRangeNoSync(NozzleTexCoords[GameStateFrameCounter & 1],
                       NumCharactersInRace * NUM_NOZZLE_SEGMENTS * 3 * 2 * sizeof(f32));
    TEXGetGXTexObjFromPalette(lbl_806911E0, &texObj, 2);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_INDEX16);
    GXSetVtxDesc(GX_VA_CLR0, GX_INDEX16);
    GXSetVtxDesc(GX_VA_TEX0, GX_INDEX16);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
    GXSetArray(GX_VA_POS, NozzleVerts[GameStateFrameCounter & 1], sizeof(Vec));
    GXSetArray(GX_VA_CLR0, NozzleColors[GameStateFrameCounter & 1], sizeof(GXColor));
    GXSetArray(GX_VA_TEX0, NozzleTexCoords[GameStateFrameCounter & 1], 2 * sizeof(f32));
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0, GX_FALSE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanCtrl(GX_ALPHA0, GX_FALSE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetNumTexGens(2);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ONE);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_TEXA, GX_CA_RASA, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    numStages = 1;
    if (CourseId == 2 || (NextGameState == 10 && (CourseId == 8 || CourseId == 3)) ||
        (CourseId == 6 && WeatherIndex == 16) || (CourseId == 3 && WeatherIndex == 19)) {
        GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR_NULL);
        GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_HALF, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
        GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_APREV);
        GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        numStages = 2;
    } else if (CurWeatherParams->skyId != 1 && CurWeatherParams->skyId != 3 && CurWeatherParams->skyId != 8 &&
               CurWeatherParams->skyId != 9) {
        GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR_NULL);
        GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
        GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_APREV);
        GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        numStages = 2;
    }
    GXSetNumTevStages(numStages);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    GXSetTexCoordGen2(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_POS, GX_TEXMTX0, GX_FALSE, GX_PTIDENTITY);
    GXLoadTexMtxImm(WorldToCourseMapTexMtx, GX_TEXMTX0, GX_MTX2x4);
    GXLoadTexObj(&texObj, GX_TEXMAP0);
    GXLoadTexObj(&ProjectedOverlayTexObj, GX_TEXMAP1);
    for (i = 0, n = 0; i < NumCharactersInRace; i++, n += NUM_NOZZLE_SEGMENTS * 3) {
        if (lbl_806911E4[i] != -1) {
            for (j = 0; j < NUM_NOZZLE_SEGMENTS - 1; j++) {
                GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 8);
                GXPosition1x16(n + j * 3);
                GXColor1x16(n + j * 3);
                GXTexCoord1x16(n + j * 3);
                GXPosition1x16(n + j * 3 + 3);
                GXColor1x16(n + j * 3 + 3);
                GXTexCoord1x16(n + j * 3 + 3);
                GXPosition1x16(n + j * 3 + 1);
                GXColor1x16(n + j * 3 + 1);
                GXTexCoord1x16(n + j * 3 + 1);
                GXPosition1x16(n + j * 3 + 4);
                GXColor1x16(n + j * 3 + 4);
                GXTexCoord1x16(n + j * 3 + 4);
                GXPosition1x16(n + j * 3 + 2);
                GXColor1x16(n + j * 3 + 2);
                GXTexCoord1x16(n + j * 3 + 2);
                GXPosition1x16(n + j * 3 + 5);
                GXColor1x16(n + j * 3 + 5);
                GXTexCoord1x16(n + j * 3 + 5);
                GXPosition1x16(n + j * 3);
                GXColor1x16(n + j * 3);
                GXTexCoord1x16(n + j * 3 + 1);
                GXPosition1x16(n + j * 3 + 3);
                GXColor1x16(n + j * 3 + 3);
                GXTexCoord1x16(n + j * 3 + 4);
            }
        }
    }
}

void SpawnRetireSplashParticles(s16 player) {
    f32 back;
    f32 x;
    f32 z;
    s16 i;
    s32 k;
    JetSki* js;
    SplashParticle* p;

    back = lbl_8025AEE0[JetSkis[player].character];
    if (back == -1.0f) {
        if (NumHumanPlayers == 1) {
            return;
        }
        back = 60.0f;
    }
    js = &JetSkis[player];
    x = js->position.x - back * js->forwardDir.x;
    z = js->position.z - back * js->forwardDir.z;
    p = &RetireSplashParticles[player * NUM_SPLASH_PARTICLES / NumHumanPlayers];
    for (i = 0, k = 0; i < NUM_SPLASH_PARTICLES / NumHumanPlayers; i++, k += 50, p++) {
        p->pos.x = x + (f32)(k / (NUM_SPLASH_PARTICLES / NumHumanPlayers - 1) - 25) * js->leftDir.x;
        p->pos.y = CurrentWaterLevel;
        p->pos.z = z + (f32)(k / (NUM_SPLASH_PARTICLES / NumHumanPlayers - 1) - 25) * js->leftDir.z;
        p->vel.x = (p->pos.x - x) / 5.0f;
        p->vel.y = 3.0f + rand() % 8;
        p->vel.z = (p->pos.z - z) / 5.0f;
        p->size = 5.0f + rand() % 15;
        p->sizeVel = rand() % 8 + 3;
        p->alpha = 1.0f;
        p->life = 100;
        p->player = player;
    }
}

void SpawnAnimalSplashParticle(AnimalStruct* animal) {
    s16 i;
    SplashParticle* p;

    for (i = 0; i < NUM_SPLASH_PARTICLES; i++) {
        p = &RetireSplashParticles[i];
        if (p->life == 0) {
            p->pos.x = animal->position.x;
            p->pos.y = 20.0f + animal->position.y;
            p->pos.z = animal->position.z;
            p->vel.x = 0.5f * animal->velocity.x;
            p->vel.y = 3.0f;
            p->vel.z = 0.5f * animal->velocity.z;
            p->size = 12.0f;
            p->sizeVel = 6.0f;
            p->alpha = (animal->velocity.x * animal->velocity.x + animal->velocity.z * animal->velocity.z) / 400.0f;
            if (p->alpha > 1.0f) {
                p->alpha = 1.0f;
            }
            p->life = 10;
            p->player = 0;
            return;
        }
    }
}

void UpdateRetireSplashParticles(void) {
    Vec v;
    // The corners of a quad, then turned to face the camera of each window
    Vec corners[4][4] = {
        { { 0.5f, 0.5f, 0.0f }, { 0.5f, -0.5f, 0.0f }, { -0.5f, -0.5f, 0.0f }, { -0.5f, 0.5f, 0.0f } },
        { { 0.5f, 0.5f, 0.0f }, { 0.5f, -0.5f, 0.0f }, { -0.5f, -0.5f, 0.0f }, { -0.5f, 0.5f, 0.0f } },
        { { 0.5f, 0.5f, 0.0f }, { 0.5f, -0.5f, 0.0f }, { -0.5f, -0.5f, 0.0f }, { -0.5f, 0.5f, 0.0f } },
        { { 0.5f, 0.5f, 0.0f }, { 0.5f, -0.5f, 0.0f }, { -0.5f, -0.5f, 0.0f }, { -0.5f, 0.5f, 0.0f } },
    };
    s16 i;
    s16 j;
    f32 h;
    SplashParticle* p;
    Vec* vtx;

    for (i = 0; i < NumHumanPlayers; i++) {
        for (j = 0; j < 4; j++) {
            v = corners[i][j];
            corners[i][j].x = v.x * Cameras[i].viewMtxMaybe[0][0] + v.y * Cameras[i].viewMtxMaybe[1][0];
            corners[i][j].y = v.x * Cameras[i].viewMtxMaybe[0][1] + v.y * Cameras[i].viewMtxMaybe[1][1];
            corners[i][j].z = v.x * Cameras[i].viewMtxMaybe[0][2] + v.y * Cameras[i].viewMtxMaybe[1][2];
        }
    }
    for (i = 0; i < NUM_SPLASH_PARTICLES; i++) {
        p = &RetireSplashParticles[i];
        if (p->life != 0) {
            p->pos.x += p->vel.x;
            p->pos.y += p->vel.y;
            p->pos.z += p->vel.z;
            p->vel.x += WeatherWind.x / 55.0f;
            p->vel.z += WeatherWind.z / 55.0f;
            p->vel.y -= 1.0f;
            p->size += p->sizeVel;
            if (p->size < 0.5f) {
                p->size = 0.5f;
            }
            p->sizeVel -= 0.5f;
            p->life--;
            RetireSplashColors[GameStateFrameCounter & 1][i].a = p->alpha * (p->life * 255 / 10);
            if (RetireSplashColors[GameStateFrameCounter & 1][i].a < 128 && p->alpha > 0.2f) {
                RetireSplashColors[GameStateFrameCounter & 1][i].a = 128;
            }
            if (RetireSplashColors[GameStateFrameCounter & 1][i].a < 64) {
                p->life = 0;
            }
            for (j = 0; j < 4; j++) {
                vtx = &RetireSplashVerts[GameStateFrameCounter & 1][i][j];
                vtx->x = p->pos.x + p->size * corners[p->player][j].x;
                vtx->y = p->pos.y + p->size * corners[p->player][j].y;
                vtx->z = p->pos.z + p->size * corners[p->player][j].z;
                if (j == 1 || j == 2) {
                    h = CurrentWaterLevel + GetWaveHeightAt(vtx->x, vtx->z);
                    if (vtx->y <= h) {
                        vtx->y = h;
                    }
                }
            }
        }
    }
}

void DrawRetireSplashParticles(void) {
    GXTexObj texObj;
    s32 i;
    u8 numStages;
    SplashParticle* p;

    DCStoreRangeNoSync(RetireSplashVerts[GameStateFrameCounter & 1], sizeof(RetireSplashVerts[0]));
    DCStoreRangeNoSync(RetireSplashColors[GameStateFrameCounter & 1], sizeof(RetireSplashColors[0]));
    TEXGetGXTexObjFromPalette(lbl_806911E0, &texObj, 1);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_INDEX16);
    GXSetVtxDesc(GX_VA_CLR0, GX_INDEX16);
    GXSetVtxDesc(GX_VA_TEX0, GX_INDEX8);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
    GXSetArray(GX_VA_POS, RetireSplashVerts[GameStateFrameCounter & 1], sizeof(Vec));
    GXSetArray(GX_VA_CLR0, RetireSplashColors[GameStateFrameCounter & 1], sizeof(GXColor));
    GXSetArray(GX_VA_TEX0, lbl_8016D678, 2 * sizeof(f32));
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0, GX_FALSE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanCtrl(GX_ALPHA0, GX_FALSE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetNumTexGens(2);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ONE);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_TEXA, GX_CA_RASA, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    numStages = 1;
    if (CourseId == 2 || (NextGameState == 10 && (CourseId == 8 || CourseId == 3)) ||
        (CourseId == 6 && WeatherIndex == 16) || (CourseId == 3 && WeatherIndex == 19)) {
        GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR_NULL);
        GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_HALF, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
        GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_APREV);
        GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        numStages = 2;
    } else if (CurWeatherParams->skyId != 1 && CurWeatherParams->skyId != 3 && CurWeatherParams->skyId != 8 &&
               CurWeatherParams->skyId != 9) {
        GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR_NULL);
        GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
        GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_APREV);
        GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        numStages = 2;
    }
    GXSetNumTevStages(numStages);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    GXSetTexCoordGen2(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_POS, GX_TEXMTX0, GX_FALSE, GX_PTIDENTITY);
    GXLoadTexMtxImm(WorldToCourseMapTexMtx, GX_TEXMTX0, GX_MTX2x4);
    GXLoadTexObj(&texObj, GX_TEXMAP0);
    GXLoadTexObj(&ProjectedOverlayTexObj, GX_TEXMAP1);
    p = RetireSplashParticles;
    for (i = 0; i < NUM_SPLASH_PARTICLES; i++, p++) {
        if (p->life != 0) {
            GXBegin(GX_QUADS, GX_VTXFMT0, 4);
            GXPosition1x16(i * 4);
            GXColor1x16(i);
            GXTexCoord1x8(0);
            GXPosition1x16(i * 4 + 1);
            GXColor1x16(i);
            GXTexCoord1x8(1);
            GXPosition1x16(i * 4 + 2);
            GXColor1x16(i);
            GXTexCoord1x8(2);
            GXPosition1x16(i * 4 + 3);
            GXColor1x16(i);
            GXTexCoord1x8(3);
        }
    }
}

// fabricated
// TODO: a helper closes the frame of InitFireworks, but a helper for NextGameState == 10 && this matches too
static inline s32 IsFireworksCourse(void) {
    return CourseId == 8 || CourseId == 3;
}

void InitFireworks(void) {
    s32 active;

    active = CurWeatherParams->particleType == 6 ||
             (NextGameState == 10 && IsFireworksCourse() && !ChampionshipLost);
    FireworksActive = active;
    if (active) {
        if (CourseId == 2) {
            FireworkLaunchAngleMinDeg = 101;
            FireworkLaunchAngleMaxDeg = 265;
        } else if (CourseId == 8) {
            FireworkLaunchAngleMinDeg = 14;
            FireworkLaunchAngleMaxDeg = 156;
        } else {
            FireworkLaunchAngleMinDeg = 166;
            FireworkLaunchAngleMaxDeg = 269;
        }
        if (KeepCourseDataLoadedMaybe == 0) {
            if (FireworkPool == NULL) {
                FireworkPool = OSAllocFromHeap(__OSCurrHeap, NUM_FIREWORK_PARTICLES * sizeof(FireworkParticle));
            }
            if (FireworkVtxBuf == NULL) {
                FireworkVtxBuf = OSAllocFromHeap(__OSCurrHeap, 2 * NUM_FIREWORK_PARTICLES * sizeof(FireworkVtx));
            }
        }
        memset(FireworkPool, 0, NUM_FIREWORK_PARTICLES * sizeof(FireworkParticle));
        memset(FireworkVtxBuf, 0, 2 * NUM_FIREWORK_PARTICLES * sizeof(FireworkVtx));
        if (CourseId == 2) {
            FireworksSoundSource* src = &lbl_8025AF18;
            SoundStackPushAtPosition(src->maxDist, src->minDist, &src->x, &src->z, &src->offset, &src->offset, 0xBF, 0x81000060);
            SoundStackPushAtPosition(src->maxDist, src->minDist, &src->x, &src->z, &src->offset, &src->offset, 0xBF, 0x82000060);
            SoundStackPushAtPosition(src->maxDist, src->minDist, &src->x, &src->z, &src->offset, &src->offset, 0xCF, 0x83200060);
        }
    }
}

void FreeFireworks(void) {
    FireworksActive = 0;
    if (FireworkPool != NULL) {
        OSFreeToHeap(__OSCurrHeap, FireworkPool);
    }
    if (FireworkVtxBuf != NULL) {
        OSFreeToHeap(__OSCurrHeap, FireworkVtxBuf);
    }
    FireworkPool = NULL;
    FireworkVtxBuf = NULL;
}

void DrawFireworks(void) {
    Mtx mtx;
    s32 i;
    FireworkParticle* p;
    Camera* cam;

    if (FireworksActive) {
        cam = &Cameras[PlayerWindowToRender];
        MTXTrans(mtx, cam->camPos.x, cam->camPos.y, cam->camPos.z);
        MTXConcat(CurViewMtx, mtx, mtx);
        GXLoadPosMtxImm(mtx, GX_PNMTX0);
        GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
        GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
        GXSetLineWidth(6, GX_TO_ZERO);
        GXSetNumTexGens(0);
        GXSetNumChans(1);
        GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
        GXSetNumTevStages(1);
        GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR0A0);
        GXSetTevOp(GX_TEVSTAGE0, GX_PASSCLR);
        GXClearVtxDesc();
        GXSetVtxDesc(GX_VA_POS, GX_INDEX16);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
        GXSetArray(GX_VA_POS, FireworkVtxBuf[GameStateFrameCounter & 1], sizeof(Vec));
        GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
        p = FireworkPool;
        for (i = 0; i < NUM_FIREWORK_PARTICLES; i++, p++) {
            if (p->life != 0) {
                GXBegin(GX_LINES, GX_VTXFMT0, 2);
                GXPosition1x16(i * 2);
                GXColor4u8(p->color.r, p->color.g, p->color.b, p->color.a);
                GXPosition1x16(i * 2 + 1);
                GXColor4u8(p->color.r, p->color.g, p->color.b, 0);
            }
        }
        GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    }
}
