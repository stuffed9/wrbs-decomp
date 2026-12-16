#include <dolphin.h>
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <charPipeline/texPalette.h>
#include <wr/animal.h>
#include <wr/camera.h>
#include <wr/filecontents.h>
#include <wr/jetski.h>
#include <wr/macros.h>
#include <wr/particle.h>
#include <wr/quickview.h>
#include <wr/racecontext.h>
#include <wr/wave.h>
#include <placeholder.h>
#include <wr/waveDraw.h>
#include <wr/weatherparams.h>
#include <wr/wrCamera.h>
#include <wr/wrEffects.h>
#include <wr/wrjetski.h>
#include <wr/wrjetskidraw.h>
#include <wr/wrMain.h>
#include <wr/wrMath.h>
#include <wr/wrRace.h>
#include <wr/wrRaceLogic.h>
#include <wr/wrRainDroplets.h>
#include <wr/wrReplay.h>
#include <wr/wrSpatialSound.h>
#include <wr/wrViewport.h>
#include <wr/wrWater.h>
#include <wr/wrWeather.h>

// The water effects of the jetskis (wakes, spray and the jet of the nozzle), the splash of a retired
// jetski, and the fireworks at the end of a race. The vertex arrays are double buffered: the CPU
// writes one while the GPU draws the other.

#define MAX_JETSKIS 8
#define MAX_WAKE_LENGTH 60 // segments of a wake, fewer with more players
#define WAKE_WIDTH 9       // vertices across a wake segment
#define NUM_SPRAY_PARTICLES 135
#define NUM_SPRAY_EMITTERS 9
#define NUM_NOZZLE_SEGMENTS 10
#define NUM_SPLASH_PARTICLES 60
#define NUM_FIREWORK_PARTICLES 2000
#define FIREWORK_LIFE 40 // frames

#define CLAMP(x, lo, hi) ((x) < (lo) ? (lo) : ((x) > (hi) ? (hi) : (x))) // fabricated

extern s8 UnusedRainFlagMaybe;

// A particle of a retire splash or of the spray of a jetski, drawn as a quad.
typedef struct SplashParticle {
    Vec pos;      // 0x0
    Vec vel;      // 0xC
    f32 size;     // 0x18
    f32 sizeVel;  // 0x1C
    f32 alpha;    // 0x20, 0 to 1
    u8 life;      // 0x24, frames left, 0 = free
    u8 player;    // 0x25, window whose camera the quad faces; for the spray, the emitter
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

extern TEXPalettePtr WaterEffectsTpl;
extern s8 JetSkiBestLod[MAX_JETSKIS]; // over the windows, -1 = not seen
extern s32 WakeNumRows;
extern s16 WakeHeadRow; // the wakes are ring buffers of rows
extern f32 WakeTexScroll;

// Distance behind the jetski of the retire splash, per character, -1 = none
static f32 RetireSplashDistBehind[8] = { 70.0f, 80.0f, 60.0f, 80.0f, -1.0f, 80.0f, 50.0f, -1.0f };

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

static GXColor FireworkColors[6] = {
    { 0x00, 0xFF, 0x00, 0xFF }, { 0x00, 0xFF, 0xFF, 0xFF }, { 0xFF, 0xFF, 0x00, 0xFF },
    { 0xFF, 0x80, 0x00, 0xFF }, { 0xFF, 0x80, 0xFF, 0xFF }, { 0xFF, 0xFF, 0xFF, 0xFF },
};
static FireworksSoundSource FireworksSound = { 719.932f, -16907.379f, 0.0f, 18000.0f, 13000.0f, 0.0f };
extern s32 FramesSinceFireworkLaunch;

// The .rodata of the TU, from 0x8016D678, in address order
static const f32 ParticleQuadTexCoords[4][2] = { { 0.0f, 0.0f }, { 0.0f, 1.0f }, { 1.0f, 1.0f }, { 1.0f, 0.0f } };
static const Vec WakeHeadOuterVerts[2] = { { 12.0f, -2.0f, -30.0f }, { -12.0f, -2.0f, -30.0f } }; // in jetski space
// unused
static const f32 lbl_8016D6B0[22] = { 0.0f, 4.0f, 13.0f, 4.0f, 4.0f, 4.0f, 0.0f, 3.0f, 2.0f, 2.0f, 3.0f,
                                      2.0f, 2.0f, 2.0f, 0.0f, 3.0f, 4.0f, 4.0f, 13.0f, 4.0f, 0.0f, 4.0f };
// The spray emitters along the hull of a jetski, in jetski space: four on the right from the bow, one at the stern,
// four on the left to the bow.
static const Vec SprayEmitterPos[NUM_SPRAY_EMITTERS] = {
    { 7.0f, -2.0f, 20.0f },   { 7.0f, -2.0f, 3.0f },   { 7.0f, -2.0f, -13.0f },
    { 7.0f, -2.0f, -30.0f },  { 0.0f, -5.0f, -40.0f }, { -7.0f, -2.0f, -30.0f },
    { -7.0f, -2.0f, -13.0f }, { -7.0f, -2.0f, 3.0f },  { -7.0f, -2.0f, 20.0f },
};
static const Vec SprayEmitterVel[NUM_SPRAY_EMITTERS] = {
    { 1.2f, 2.5f, -0.0f },   { 1.4f, 2.7f, -0.0f },   { 1.5f, 2.9f, -0.5f },
    { 2.5f, 3.0f, -0.5f },   { 0.0f, 2.0f, -3.5f },   { -2.5f, 3.0f, -0.5f },
    { -1.5f, 2.9f, -0.5f },  { -1.4f, 2.7f, -0.0f },  { -1.2f, 2.5f, -0.0f },
};
static const f32 SprayEmitterSize[NUM_SPRAY_EMITTERS][2] = { // size and how fast it grows
    { 15.0f, 3.5f }, { 16.0f, 3.5f }, { 17.0f, 3.5f }, { 20.0f, 2.5f }, { 20.0f, 1.5f },
    { 20.0f, 2.5f }, { 17.0f, 3.5f }, { 16.0f, 3.5f }, { 15.0f, 3.5f },
};
static const u8 SprayEmitterLife[NUM_SPRAY_EMITTERS] = { 8, 8, 21, 21, 15, 21, 21, 8, 8 };
// 1: the particles fall, 2: the particles stay above the water and react to the motion of the jetski
static const u8 SprayEmitterFlags[NUM_SPRAY_EMITTERS] = { 3, 3, 3, 3, 3, 3, 3, 3, 3 };
static const Vec NozzleJetTriangle[3] = { { 2.0f, -12.0f, -30.0f }, { 0.0f, -8.0f, -30.0f }, { -2.0f, -12.0f, -30.0f } }; // in jetski space
static const f32 NozzleJetWidenRates[NUM_NOZZLE_SEGMENTS] = { -0.05f, -0.1f, -0.18f, -0.12f, -0.03f, 0.03f, 0.04f, 0.04f, 0.04f, 0.04f }; // per segment
// unused
static const f32 lbl_8016D88C[5] = { 1.0f, 2.0f, 2.0f, 2.0f, 1.0f };

void InitJetSkiWaterEffects(void) {
    s16 i;
    s16 j;
    s16 k;

    if (NumHumanPlayers == 1) {
        WakeNumRows = 60;
    } else if (NumHumanPlayers == 2) {
        WakeNumRows = 40;
    } else if (NumHumanPlayers == 3) {
        WakeNumRows = 28;
    } else {
        WakeNumRows = 28;
    }
    WakeHeadRow = 0;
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
        WaterEffectsTpl = CopyARAMToSRAM(TextureBinAramFiles[4].aramAddr, TextureBinAramFiles[4].length);
        UnpackTexPalette(WaterEffectsTpl);
    }
}

void FreeJetSkiWaterEffectsTextures(void) {
    if (WaterEffectsTpl != NULL) {
        TEXReleasePalette(&WaterEffectsTpl);
    }
    WaterEffectsTpl = NULL;
}

void UpdateJetSkiWaterEffects(void) {
    s16 i;
    s16 j;
    s16 k;
    f32 dx;
    f32 dz;

    for (i = 0; i < NumCharactersInRace; i++) {
        JetSkiBestLod[i] = JetSkiLodPerWindow[0][i];
        for (j = 1; j < NumHumanPlayers; j++) {
            if (JetSkiLodPerWindow[j][i] != -1 &&
                (JetSkiLodPerWindow[j][i] < JetSkiBestLod[i] || JetSkiBestLod[i] == -1)) {
                JetSkiBestLod[i] = JetSkiLodPerWindow[j][i];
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
        JetSkiTurnDot[i] = sJetSkiViewPosMtx[i][BONE_JETSKI][0][2] * JetSkiPrevSideDir[i].x +
                           sJetSkiViewPosMtx[i][BONE_JETSKI][1][2] * JetSkiPrevSideDir[i].y +
                           sJetSkiViewPosMtx[i][BONE_JETSKI][2][2] * JetSkiPrevSideDir[i].z;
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
            JetSkiLodLastFrame[j][i] = JetSkiBestLod[i];
        }
        JetSkiPrevSideDir[i].x = sJetSkiViewPosMtx[i][BONE_JETSKI][0][0];
        JetSkiPrevSideDir[i].y = sJetSkiViewPosMtx[i][BONE_JETSKI][1][0];
        JetSkiPrevSideDir[i].z = sJetSkiViewPosMtx[i][BONE_JETSKI][2][0];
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

// `rise` stepped by 4 is the only spelling found that gives the original's one induction variable: `j * 4`
// written twice in the ternary gets two (98 wrong lines in try_variants.py), `WakeNumRows <= j * 4` one but
// with the compare reversed.
// A wake is a ring buffer of rows of WAKE_WIDTH vertices; the head row is at the jetski. Only the outer
// vertices of a row move, the inner ones are spread between them.
void UpdateJetSkiWakes(void) {
    s16 i;
    s16 j;
    s16 k;
    s16 row;
    s16 lod;
    Vec (*verts)[WAKE_WIDTH];
    GXColor (*colors)[WAKE_WIDTH];
    f32 (*texCoords)[WAKE_WIDTH][2];
    Vec* v;
    WakeVtxState* state;
    Vec* next;
    WakeVtxState* nextState;
    Vec* vtx;
    f32 speed;
    f32 spread;
    f32 len;
    f32 dist;
    f32 dx;
    f32 dz;
    f32 t;
    f32 h;
    f32 x0;
    f32 z0;
    f32 x1;
    f32 z1;
    f32 camY;
    s32 rise;
    PAD_STACK(0x10);

    WakeHeadRow -= 2;
    if (WakeHeadRow < 0) {
        WakeHeadRow += WakeNumRows;
    }
    memcpy(WakeVerts[GameStateFrameCounter & 1], WakeVerts[(GameStateFrameCounter & 1) ^ 1], NumCharactersInRace * (MAX_WAKE_LENGTH * WAKE_WIDTH) * sizeof(Vec));
    memcpy(WakeColors[GameStateFrameCounter & 1], WakeColors[(GameStateFrameCounter & 1) ^ 1], NumCharactersInRace * (MAX_WAKE_LENGTH * WAKE_WIDTH) * sizeof(GXColor));
    memcpy(WakeTexCoords[GameStateFrameCounter & 1], WakeTexCoords[(GameStateFrameCounter & 1) ^ 1], NumCharactersInRace * (MAX_WAKE_LENGTH * WAKE_WIDTH) * (2 * sizeof(f32)));
    for (i = 0; i < NumCharactersInRace; i++) {
        WakeStepLastFrame[i] = WakeStep[i];
        if (JetSkiBestLod[i] == -1) {
            // The jetski is not drawn: keep the wake if a camera can see two points of it.
            if (WakeStepLastFrame[i] == -1) {
                len = sqrtf(JetSkis[i].forwardDir.x * JetSkis[i].forwardDir.x + JetSkis[i].forwardDir.z * JetSkis[i].forwardDir.z);
                dist = WakeHeadOuterVerts[0].z + WakeNumRows * -JetSkis[i].curSpeed / 2 - 50.0f;
                dx = JetSkis[i].forwardDir.x / len;
                dz = JetSkis[i].forwardDir.z / len;
                x0 = JetSkis[i].position.x + dist * dx;
                z0 = JetSkis[i].position.z + dist * dz;
                x1 = JetSkis[i].position.x + dist * dx / 2;
                z1 = JetSkis[i].position.z + dist * dz / 2;
            } else {
                row = (WakeHeadRow + WakeNumRows / 2 / WakeStepLastFrame[i] * WakeStepLastFrame[i]) % WakeNumRows;
                verts = WakeVerts[(GameStateFrameCounter & 1) ^ 1][i];
                x0 = verts[row][4].x;
                z0 = verts[row][4].z;
                row = (WakeHeadRow + (WakeNumRows - 1) / WakeStepLastFrame[i] * WakeStepLastFrame[i]) % WakeNumRows;
                x1 = verts[row][4].x;
                z1 = verts[row][4].z;
            }
            for (k = 0; k < NumHumanPlayers; k++) {
                if (Cameras[k].camForward.x * (x0 - Cameras[k].camPos.x) + Cameras[k].camForward.y * (CurrentWaterLevel - Cameras[k].camPos.y) + Cameras[k].camForward.z * (z0 - Cameras[k].camPos.z) > 0.0f) {
                    break;
                }
                if (Cameras[k].camForward.x * (x1 - Cameras[k].camPos.x) + Cameras[k].camForward.y * (CurrentWaterLevel - Cameras[k].camPos.y) + Cameras[k].camForward.z * (z1 - Cameras[k].camPos.z) > 0.0f) {
                    break;
                }
            }
            if (k < NumHumanPlayers) {
                WakeStep[i] = 1;
            } else {
                WakeStep[i] = -1;
                continue;
            }
        } else {
            // fewer rows for the far LODs
            lod = JetSkiBestLod[i] - JetSkis[i].character * 4;
            if (lod == 0) {
                WakeStep[i] = 1;
            } else if (lod == 1) {
                WakeStep[i] = 2;
            } else {
                WakeStep[i] = 2;
            }
        }
        speed = JetSkiHorizSpeed[i];
        verts = WakeVerts[GameStateFrameCounter & 1][i];
        colors = WakeColors[GameStateFrameCounter & 1][i];
        texCoords = WakeTexCoords[GameStateFrameCounter & 1][i];
        // the rows behind the jetski spread out and fade
        for (j = 2, rise = 8; j < WakeNumRows; j++) {
            row = (j + WakeHeadRow) % WakeNumRows;
            v = verts[row];
            state = WakeVtxStates[i][row];
            v[0].x += state[0].vel.x;
            v[0].z += state[0].vel.z;
            v[8].x += state[8].vel.x;
            v[8].z += state[8].vel.z;
            state[0].vel.x *= 0.8f;
            state[0].vel.z *= 0.8f;
            state[8].vel.x *= 0.8f;
            state[8].vel.z *= 0.8f;
            if (j % WakeStep[i] == 0) {
                for (k = 0; k < WAKE_WIDTH; k++, state++, v++) {
                    if (k != 0 && k != 8) {
                        v->x = verts[row][0].x + k * (verts[row][8].x - verts[row][0].x) / 8;
                        v->z = verts[row][0].z + k * (verts[row][8].z - verts[row][0].z) / 8;
                    }
                    v->y = 5.0f + (CurrentWaterLevel + GetWaveHeightAt(v->x, v->z));
                    if (j < WakeNumRows - 1) {
                        v->y += (rise >= WakeNumRows ? WakeNumRows : rise) * 6 / WakeNumRows;
                    }
                    texCoords[row][k][1] = (f32)j / (f32)(WakeNumRows - 1);
                    colors[row][k].a = state->alpha * (255 - j * 255 / (WakeNumRows - 1)) / 255;
                    t = speed / 20.0f;
                    if (t > 1.0f) {
                        t = 1.0f;
                    }
                    colors[row][k].a *= t;
                }
            }
            rise += 4;
        }
        // the two rows at the jetski
        spread = 0.0029166667f * speed;
        row = (WakeHeadRow + 2) % WakeNumRows;
        next = verts[row];
        nextState = WakeVtxStates[i][row];
        for (j = 0; j < 2; j++) {
            row = (WakeHeadRow + j) % WakeNumRows;
            state = WakeVtxStates[i][row];
            v = verts[row];
            if (j > 0 && WakeStepLastFrame[i] != -1) {
                t = j / 2.0f;
                v[0].x = verts[WakeHeadRow][0].x + t * (next[0].x - verts[WakeHeadRow][0].x);
                v[0].y = verts[WakeHeadRow][0].y + t * (next[0].y - verts[WakeHeadRow][0].y);
                v[0].z = verts[WakeHeadRow][0].z + t * (next[0].z - verts[WakeHeadRow][0].z);
                state[0].vel.x = WakeVtxStates[i][WakeHeadRow][0].vel.x + t * (nextState[0].vel.x - WakeVtxStates[i][WakeHeadRow][0].vel.x);
                state[0].vel.z = WakeVtxStates[i][WakeHeadRow][0].vel.z + t * (nextState[0].vel.z - WakeVtxStates[i][WakeHeadRow][0].vel.z);
                v[8].x = verts[WakeHeadRow][8].x + t * (next[8].x - verts[WakeHeadRow][8].x);
                v[8].y = verts[WakeHeadRow][8].y + t * (next[8].y - verts[WakeHeadRow][8].y);
                v[8].z = verts[WakeHeadRow][8].z + t * (next[8].z - verts[WakeHeadRow][8].z);
                state[8].vel.x = WakeVtxStates[i][WakeHeadRow][8].vel.x + t * (nextState[8].vel.x - WakeVtxStates[i][WakeHeadRow][8].vel.x);
                state[8].vel.z = WakeVtxStates[i][WakeHeadRow][8].vel.z + t * (nextState[8].vel.z - WakeVtxStates[i][WakeHeadRow][8].vel.z);
            } else {
                PSMTXMultVec(sJetSkiViewPosMtx[i][BONE_JETSKI], &WakeHeadOuterVerts[0], &verts[row][0]);
                PSMTXMultVec(sJetSkiViewPosMtx[i][BONE_JETSKI], &WakeHeadOuterVerts[1], &verts[row][8]);
            }
            for (k = 1, vtx = &v[1]; k < 8; k++, vtx++) {
                if (k != 0 && k != 8) {
                    vtx->x = v[0].x + k / 8.0f * (v[8].x - v[0].x);
                    vtx->y = v[0].y + k / 8.0f * (v[8].y - v[0].y);
                    vtx->z = v[0].z + k / 8.0f * (v[8].z - v[0].z);
                }
            }
            for (k = 0, vtx = v; k < WAKE_WIDTH; k++, state++, vtx++) {
                h = CurrentWaterLevel + GetWaveHeightAt(vtx->x, vtx->z);
                if (WakeStepLastFrame[i] != -1) {
                    t = ABS(vtx->y - h) / 20.0f;
                    state->alpha = t > 1.0f ? 0.0f : 255.0f * (1.0f - t);
                }
                vtx->y = 5.0f + h;
                if (j > 0) {
                    state->alpha = WakeVtxStates[i][WakeHeadRow][k].alpha;
                }
                texCoords[row][k][0] = k / 8.0f;
                texCoords[row][k][1] = (f32)j / (f32)(WakeNumRows - 1);
                colors[row][k].r = colors[row][k].g = colors[row][k].b = 255;
                colors[row][k].a = 0;
            }
            if (j == 0 || WakeStepLastFrame[i] == -1) {
                dx = v[0].x - v[8].x;
                dz = v[0].z - v[8].z;
                dx *= spread;
                dz *= spread;
                WakeVtxStates[i][row][0].vel.x = 8.0f * dx;
                WakeVtxStates[i][row][0].vel.z = 8.0f * dz;
                WakeVtxStates[i][row][8].vel.x = -WakeVtxStates[i][row][0].vel.x;
                WakeVtxStates[i][row][8].vel.z = -WakeVtxStates[i][row][0].vel.z;
            }
        }
    }
}

void DrawJetSkiWakes(void) {
    GXTexObj texObj;
    Mtx mtx;
    s16 j;
    s16 i;
    s16 k;
    s32 base;
    s16 a;
    s16 b;
    s32 numStages;
    PAD_STACK(4);

    DCStoreRangeNoSync(WakeVerts[GameStateFrameCounter & 1],
                       NumCharactersInRace * WakeNumRows * WAKE_WIDTH * sizeof(Vec));
    DCStoreRangeNoSync(WakeColors[GameStateFrameCounter & 1],
                       NumCharactersInRace * WakeNumRows * WAKE_WIDTH * sizeof(GXColor));
    DCStoreRangeNoSync(WakeTexCoords[GameStateFrameCounter & 1],
                       NumCharactersInRace * WakeNumRows * WAKE_WIDTH * sizeof(f32[2]));
    TEXGetGXTexObjFromPalette(WaterEffectsTpl, &texObj, 0);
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
        WakeTexScroll -= 0.05f;
    }
    MTXTrans(mtx, 0.0f, WakeTexScroll, 0.0f);
    GXLoadTexMtxImm(mtx, GX_TEXMTX0, GX_MTX2x4);
    GXLoadTexMtxImm(WorldToCourseLightMapTexMtx, GX_TEXMTX1, GX_MTX2x4);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_TEXMTX0, GX_FALSE, GX_PTIDENTITY);
    GXSetTexCoordGen2(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_POS, GX_TEXMTX1, GX_FALSE, GX_PTIDENTITY);
    GXLoadTexObj(&texObj, GX_TEXMAP0);
    GXLoadTexObj(&CourseLightMapTexObj, GX_TEXMAP1);
    for (i = 0; i < NumCharactersInRace; i++) {
        if (WakeStep[i] != -1) {
            base = i * MAX_WAKE_LENGTH * WAKE_WIDTH;
            for (j = 0; j < WakeNumRows - WakeStep[i]; j += WakeStep[i]) {
                a = base + (j + WakeHeadRow) % WakeNumRows * WAKE_WIDTH;
                b = base + (j + WakeHeadRow + WakeStep[i]) % WakeNumRows * WAKE_WIDTH;
                GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, WAKE_WIDTH * 2);
                for (k = 0; k < WAKE_WIDTH; k++, a++, b++) {
                    GXPosition1x16(b);
                    GXColor1x16(b);
                    GXTexCoord1x16(b);
                    GXPosition1x16(a);
                    GXColor1x16(a);
                    GXTexCoord1x16(a);
                }
            }
        }
    }
}

// TODO: 61 wrong lines (symbols masked), 24 with registers and r1 offsets masked too: registers and scheduling.
// The biggest cluster is the particle loop's preheader, where code motion puts the hoisted divisions of `speed`.
// The original has speed / 15, speed / 30, speed / 10, then the two divisions by 40; ours hoists /10, /30, /15.
// Code motion hoists in the order it visits the loop's blocks (see loops.md), and a block is visited before every
// block that post-dominates it, so the /10 of the `if` body always goes before the /15 and /30 of any statement
// after the `if`, and the /40s can't wait for a second pass (their 40.0f is loaded in their own block).
// `widen = speed / 15.0f; grow = speed / 30.0f;` right after `state = 0;`, with `t = CLAMP(widen, 1.0f, 1.5f);`,
// gives the original's preheader and every instruction: 20 wrong lines, 0 with registers masked, only the screen
// box registers left (ledger `w_state_g_state`; grow before widen gives 42). But it puts 15.0f before 10.0f in
// `.sdata2`, where the original has 10.0f first, so the original's first 15.0f literal comes after the climb `if`:
// not kept. What puts a /15 in a block visited before the `if` body, with the literal after it, is still unknown.
// 2026-12-08: the literals are pooled from the statements after the IR optimizer, before code motion (CodeGen.c,
// fn_0049d420), so 10.0f first means a statement reading 10.0f before the first /15; and code motion's block list
// (compute_loop_block_sets, LoopDetection.c) puts the `if` body right after its test, before every later block
// except the first blocks of arms of two or more blocks (the clamp's `else` side); the clamp's first test reads the
// /15 and is in neither, so no statement order of this source gives both. Not the IR CSE of the clamp's three /15
// either (reversed with mwcc_whatif: same hoists). In the 20/0 variant asm_equiv only flags dead values at calls,
// and --bands 2000 finds no renumbering for the screen box (10 of 10 left); `x`, `y` not reused (371, 716) are worse.
// A call after `climb *= speed / 10.0f;` makes the `if` body two blocks, visited before the `if`'s own block,
// whose 10.0f the division shares, so /10 waits for the second pass and lands after the /40s (29, 6).
// 2026-12-10: so the first hoisted /15 must sit in a block visited before the `if` body: above its test (then its
// 15.0f is pooled before 10.0f), in a branch of two or more blocks below it (then the clamp, which dominates that
// branch, reuses it by IR CSE or value numbering), or in a loop of one iteration, whose preheader leads the hoists:
// `for (k = 0; k < 1; k++)` around the clamp hoists /15 first, but a body the IR doesn't unroll stays a loop in the
// code (266 to 776), and one it unrolls changes nothing. Else /10 and both /40s must all wait for the second pass.
// Print_probe on the 20/0 spelling finds nothing, and neither do the screen box spellings in the ledger.
// 2026-12-11: the 20/0 spelling with a bare statement that reads 10.0f before `widen` (`speed * 10.0f;`, or with
// `-` or `+`, after `state = 0;`) gives both the preheader and the `.sdata2` order (20 wrong lines, 0 masked): such a
// statement survives the IR optimizer, is pooled where it stands and leaves no code. Not kept: a statement with no
// effect and no meaning is a fakematch. But it says what the original had above `widen`: something that read 10.0f
// and left no code. A dead store (`t = speed * 10.0f;`, `climb = 10.0f;`) or an empty `if` is removed before
// pooling; `(void)(...)` is hoisted before the loop by the IR (10.0f pooled before 2.0f); a comparison or a
// division leaves code (41, 53); an `s32` flag set to `speed < 10.0f`
// above `widen` and tested in the climb `if` gives 38. A variable set only in a branch can't be hoisted (its use is
// reached from the loop entry), so an `else` on the climb `if` doesn't help either. On the 20/0 spelling, no single
// reversed decision of mwcc_whatif (cse, vn, copy propagation, coalescing, scheduler picks) helps the screen box,
// and the view-space sums written in GXProject's order (`m[0][3] + (m[0][2] * z + ...)`) give the same code.
// 2026-12-16: earlier prints here were scored without wr/debugprint.h, as calls. With the header, the 20/0
// spelling with `DEBUG_PRINT("speed %f\n", speed * 10.0f);` (or `10.0f * speed`, `speed - 10.0f`) after
// `state = 0;` gives the preheader and the `.sdata2` order (20 wrong lines, 0 masked; the print is the bare
// statement above in a comma). Not kept: speed is in units per frame, and we know no meaning for it times 10 (the
// game's km/h is 2.7 times it); a print of the climb factor `speed / 10.0f` leaves code (53), `(f64)(speed * 10.0f)`
// pools 10.0f before the loop, and printing `10.0f` alone pools nothing. A print of a value read with 10.0f that
// means something would match all but the screen box.
// The screen box block has only registers left (`p->pos.z`, `halfH` and the projected `x`, swapped pairs); no
// declaration or statement order of `halfW`, `x`, `halfH`, `y`, `half`, `scaleX` and `scaleY` changes them.
// The three 4-byte slots under `corners`, `v` and `right` hold locals with no code: `scaleX` and `scaleY` (read
// once, so propagated) fill two, `PAD_STACK` the third. `div` set in the `if` saves a copy; written before it, 122.
// `.sdata2` puts 15.0f, 40.0f and 30.0f after the constants of the loop body, so the widening, `spread` and `grow`
// are computed in the spawn branch, and code motion hoists them; the damping's 4-byte slot above `speed`'s is such
// a hoisted expression, not a local.
// Each emitter of a jetski spawns one particle a frame at the nearest LOD, and every second or fourth frame at the
// far ones. With one player, the big particles in front of the camera splash rain droplets on the screen.
void UpdateJetSkiSprayParticles(void) {
    f32 speed;
    f32 spread;
    f32 alpha;
    f32 projXX;
    f32 projXZ;
    f32 projYY;
    f32 projYZ;
    s16 w;
    s16 k;
    s16 n; // emitters left to spawn from
    s16 lod;
    s8 state; // 1: spawned in the air, 2: spawned under the water
    s16 sx;
    s16 sy;
    s16 sx2;
    s16 sy2;
    Camera* cam;
    WindowViewport* vp;
    SplashParticle* p;
    Vec* verts;
    MtxPtr mtx;
    f32 grow;
    f32 turn;
    f32 climb;
    f32 t;
    f32 div;
    f32 waterY;
    f32 z;
    f32 dot;
    f32 halfW;
    f32 halfH;
    s16 j;
    s16 i;
    s16 radius;
    s16 minX; // screen box of the big particles
    s16 minY;
    s16 maxX;
    s16 maxY;
    // The corners of a quad, then turned to face the camera of each window
    Vec corners[4][4] = {
        { { 0.5f, 0.5f, 0.0f }, { 0.5f, -0.5f, 0.0f }, { -0.5f, -0.5f, 0.0f }, { -0.5f, 0.5f, 0.0f } },
        { { 0.5f, 0.5f, 0.0f }, { 0.5f, -0.5f, 0.0f }, { -0.5f, -0.5f, 0.0f }, { -0.5f, 0.5f, 0.0f } },
        { { 0.5f, 0.5f, 0.0f }, { 0.5f, -0.5f, 0.0f }, { -0.5f, -0.5f, 0.0f }, { -0.5f, 0.5f, 0.0f } },
        { { 0.5f, 0.5f, 0.0f }, { 0.5f, -0.5f, 0.0f }, { -0.5f, -0.5f, 0.0f }, { -0.5f, 0.5f, 0.0f } },
    };
    s32 half;
    f32 scaleX;
    Vec v;
    f32 x;
    f32 scaleY;
    Vec right;
    f32 y;
    PAD_STACK(4);

    cam = &Cameras[PlayerWindowToRender];
    minX = 640;
    minY = 480;
    maxX = 0;
    maxY = 0;
    projXX = cam->projMtx[0][0];
    projXZ = cam->projMtx[0][2];
    projYY = cam->projMtx[1][1];
    projYZ = cam->projMtx[1][2];
    v.x = cam->camForward.x;
    v.y = cam->camForward.y;
    v.z = cam->camForward.z;
    right.x = cam->camUp.x;
    right.y = cam->camUp.y;
    right.z = cam->camUp.z;
    PSVECCrossProduct(&v, &right, &right);
    PSVECNormalize(&right, &right);
    for (k = 0; k < NumHumanPlayers; k++) {
        for (j = 0; j < 4; j++) {
            v = corners[k][j];
            corners[k][j].x = v.x * Cameras[k].viewMtxMaybe[0][0] + v.y * Cameras[k].viewMtxMaybe[1][0];
            corners[k][j].y = v.x * Cameras[k].viewMtxMaybe[0][1] + v.y * Cameras[k].viewMtxMaybe[1][1];
            corners[k][j].z = v.x * Cameras[k].viewMtxMaybe[0][2] + v.y * Cameras[k].viewMtxMaybe[1][2];
        }
    }
    for (i = 0; i < NumCharactersInRace; i++) {
        if (JetSkiBestLod[i] == -1) {
            continue;
        }
        mtx = sJetSkiViewPosMtx[i][BONE_JETSKI];
        speed = JetSkiHorizSpeed[i];
        alpha = speed / 20.0f;
        if (alpha > 1.0f) {
            alpha = 1.0f;
        }
        lod = JetSkiBestLod[i] - JetSkis[i].character * 4;
        if (lod == 0) {
            n = NUM_SPRAY_EMITTERS;
        } else if (((GameStateFrameCounter + i) & (lod == 1 ? 1 : 3)) == 0) {
            n = NUM_SPRAY_EMITTERS;
        } else {
            n = 0;
        }
        p = SprayParticles[i];
        for (j = 0; j < NUM_SPRAY_PARTICLES; j++, p++) {
            if (p->life != 0) {
                p->pos.x += p->vel.x;
                p->pos.y += p->vel.y;
                p->pos.z += p->vel.z;
                if (p->kind == 2) {
                    p->vel.y += 2.0f;
                }
                p->vel.x += WeatherWind.x / 55.0f;
                p->vel.z += WeatherWind.z / 55.0f;
                if (SprayEmitterFlags[p->player] & 1) {
                    p->vel.y -= p->size / 25.0f;
                }
                p->size += p->sizeVel;
                if (p->size < 0.5f) {
                    p->size = 0.5f;
                }
                p->sizeVel -= 0.5f;
                p->life--;
                if (CurWeatherParams->skyId != 1 && CurWeatherParams->skyId != 3 && CurWeatherParams->skyId != 8 &&
                    CurWeatherParams->skyId != 9) {
                    SampleCourseLightMapRGBAt(p->pos.x, p->pos.z, &SprayColors[GameStateFrameCounter & 1][i][j].r);
                } else {
                    *(u32*)&SprayColors[GameStateFrameCounter & 1][i][j] = 0xFFFFFFFF;
                }
                SprayColors[GameStateFrameCounter & 1][i][j].a =
                    p->alpha * (p->life * 255 / SprayEmitterLife[p->player]);
                if (SprayColors[GameStateFrameCounter & 1][i][j].a < 64) {
                    p->life = 0;
                }
                // a big particle in front of the camera splashes the screen
                if (NumHumanPlayers == 1 && i == 0 && p->alpha > 0.5f && p->size > 30.0f) {
                    v.x = p->vel.x + (JetSkis[i].prevFramePosition.x - JetSkis[i].position.x);
                    v.y = p->vel.y + (JetSkis[i].prevFramePosition.y - JetSkis[i].position.y);
                    v.z = p->vel.z + (JetSkis[i].prevFramePosition.z - JetSkis[i].position.z);
                    cam = &Cameras[PlayerWindowToRender];
                    z = Cameras[0].viewMtxMaybe[2][0] * p->pos.x + Cameras[0].viewMtxMaybe[2][1] * p->pos.y +
                        Cameras[0].viewMtxMaybe[2][2] * p->pos.z + Cameras[0].viewMtxMaybe[2][3];
                    dot = v.x * cam->camForward.x + v.y * cam->camForward.y + v.z * cam->camForward.z;
                    if (z < -1.0f) {
                        radius = 20.0f * (p->size * Cameras[0].nearZ / -z);
                    }
                    if (z < -1.0f && z > -100.0f && dot <= 0.0f) {
                        halfW = CurWindowViewports[0].width / 2;
                        x = Cameras[0].viewMtxMaybe[0][0] * p->pos.x + Cameras[0].viewMtxMaybe[0][1] * p->pos.y +
                            Cameras[0].viewMtxMaybe[0][2] * p->pos.z + Cameras[0].viewMtxMaybe[0][3];
                        halfH = CurWindowViewports[0].height / 2;
                        y = Cameras[0].viewMtxMaybe[1][0] * p->pos.x + Cameras[0].viewMtxMaybe[1][1] * p->pos.y +
                            Cameras[0].viewMtxMaybe[1][2] * p->pos.z + Cameras[0].viewMtxMaybe[1][3];
                        half = radius / 2;
                        x = x * projXX + z * projXZ;
                        y = y * projYY + z * projYZ;
                        scaleX = halfW / -z;
                        sx = CurWindowViewports[0].left + (halfW + (x * scaleX - half));
                        scaleY = halfH / z;
                        sy = CurWindowViewports[0].top + (halfH + (y * scaleY - half));
                        sx2 = sx + radius;
                        sy2 = sy + radius;
                        vp = &CurWindowViewports[PlayerWindowToRender];
                        if (sx < vp->left + vp->width - 33.0f && sx2 > 33.0f + vp->left &&
                            sy < vp->top + vp->height - 63.0f && sy2 > 33.0f + vp->top && radius > 0) {
                            if (sx < minX) {
                                minX = sx;
                            }
                            if (sx2 > maxX) {
                                maxX = sx2;
                            }
                            if (sy < minY) {
                                minY = sy;
                            }
                            if (sy2 > maxY) {
                                maxY = sy2;
                            }
                        }
                    }
                }
            } else if (n > 0) {
                // spawn from the next emitter
                n--;
                state = 0;
                if (n < 4) {
                    turn = -JetSkiTurnDot[i];
                } else if (n == 4) {
                    turn = 0.0f;
                } else {
                    turn = JetSkiTurnDot[i];
                }
                climb = ABS(JetSkis[i].position.y - JetSkis[i].prevFramePosition.y);
                if (speed < 10.0f) {
                    climb *= speed / 10.0f;
                }
                grow = speed / 30.0f;
                p->player = n;
                t = CLAMP(speed / 15.0f, 1.0f, 1.5f);
                v.x = t * SprayEmitterPos[n].x;
                v.y = SprayEmitterPos[n].y;
                v.z = SprayEmitterPos[n].z + (rand() % 16 - 8.0f);
                PSMTXMultVec(mtx, &v, &p->pos);
                if (SprayEmitterFlags[p->player] & 2) {
                    waterY = CurrentWaterLevel + GetWaveHeightAt(p->pos.x, p->pos.z);
                    if (p->pos.y > 25.0f + waterY) {
                        state = 1;
                    } else if (p->pos.y > waterY) {
                        p->pos.y = waterY;
                    } else if (p->pos.y < waterY - 20.0f) {
                        state = 2;
                    }
                }
                if (state == 1) {
                    p->pos.x += rand() % 32 - 16;
                    p->pos.y += rand() % 32 - 16;
                    p->pos.z += rand() % 32 - 16;
                }
                spread = 0.5f * speed / 40.0f;
                v = SprayEmitterVel[n];
                v.x *= spread + rand() / 32767.0f;
                v.y *= spread + rand() / 32767.0f;
                v.z *= 0.5f + rand() / 32767.0f;
                if ((div = 1.0f + 40.0f * turn) < 1.0f) {
                    div = 1.0f;
                }
                v.x /= div;
                v.z /= div;
                v.x *= 2.0f * speed / 40.0f;
                p->vel.x = mtx[0][0] * v.x + mtx[0][1] * v.y +
                           mtx[0][2] * v.z;
                p->vel.y = mtx[1][0] * v.x + mtx[1][1] * v.y +
                           mtx[1][2] * v.z;
                p->vel.z = mtx[2][0] * v.x + mtx[2][1] * v.y +
                           mtx[2][2] * v.z;
                if (SprayEmitterFlags[n] & 2) {
                    p->vel.x += 0.03f * (p->vel.x * climb);
                    p->vel.z += 0.03f * (p->vel.z * climb);
                    p->vel.x += 0.5f * (JetSkis[i].position.x - JetSkis[i].prevFramePosition.x);
                    p->vel.y += 0.8f * climb;
                    p->vel.z += 0.5f * (JetSkis[i].position.z - JetSkis[i].prevFramePosition.z);
                    t = 0.15f * (climb * SprayEmitterVel[n].x);
                    p->vel.x += mtx[0][0] * t;
                    p->vel.z += mtx[2][0] * t;
                    if (t > 0.0f) {
                        t = -t;
                    }
                    p->vel.x += 1.5f * mtx[0][2] * t;
                    p->vel.z += 1.5f * mtx[2][2] * t;
                    t = CLAMP(800.0f * turn, 0.0f, 3.0f);
                    t *= 10.0f * (SprayEmitterVel[n].x / (1.0f + 0.5f * speed));
                    p->vel.x += mtx[0][0] * t;
                    p->vel.z += mtx[2][0] * t;
                    t = t > 0.0f ? 0.5f * -t : 0.5f * t;
                    p->vel.x += mtx[0][2] * t;
                    p->vel.z += mtx[2][2] * t;
                    t = 100.0f * turn;
                    t = t <= 4.0f ? t : 4.0f;
                    t = t >= -1.0f ? t : -1.0f;
                    p->vel.y += t;
                    p->vel.y += 0.65f * JetSkis[i].turboFramesLeft / 55.0f;
                    t = 0.25f * (SprayEmitterVel[n].x * JetSkis[i].turboFramesLeft) / 55.0f;
                    p->vel.x += mtx[0][0] * t;
                    p->vel.z += mtx[2][0] * t;
                    t = 0.25f * JetSkis[i].turboFramesLeft / 55.0f;
                    p->vel.x += mtx[0][2] * t;
                    p->vel.z += mtx[2][2] * t;
                    p->vel.y *= grow > 1.0f ? 1.0f : grow;
                } else {
                    p->vel.x += 0.9f * (JetSkis[i].position.x - JetSkis[i].prevFramePosition.x);
                    p->vel.y += 0.9f * (JetSkis[i].position.y - JetSkis[i].prevFramePosition.y);
                    p->vel.z += 0.9f * (JetSkis[i].position.z - JetSkis[i].prevFramePosition.z);
                }
                p->life = SprayEmitterLife[n];
                p->size = SprayEmitterSize[n][0];
                p->size += rand() % 8 - 5;
                p->size *= grow;
                if (JetSkis[i].throtte != 0) {
                    t = 300.0f * turn;
                    if (t < 0.0f) {
                        t = 0.0f;
                    }
                    p->size += t;
                }
                t = CLAMP(grow, 0.5f, 1.0f);
                p->sizeVel = t * SprayEmitterSize[n][1];
                if (SprayEmitterFlags[n] & 2) {
                    p->size += 3.0f * climb;
                    p->sizeVel += 0.5f * climb;
                    p->sizeVel += 0.7f * JetSkis[i].turboFramesLeft / 55.0f;
                }
                p->alpha = alpha + 0.05f * climb;
                if (JetSkis[i].throtte != 0) {
                    t = 15.0f * turn;
                    if (t < 0.0f) {
                        t = 0.0f;
                    } else if (t > 1.0f) {
                        t = 1.0f;
                    }
                    p->alpha += t;
                }
                p->alpha = p->alpha > 1.0f ? 1.0f : (p->alpha < 0.0f ? 0.0f : p->alpha);
                if (CurWeatherParams->skyId != 1 && CurWeatherParams->skyId != 3 && CurWeatherParams->skyId != 8 &&
                    CurWeatherParams->skyId != 9) {
                    SampleCourseLightMapRGBAt(p->pos.x, p->pos.z, &SprayColors[GameStateFrameCounter & 1][i][j].r);
                } else {
                    *(u32*)&SprayColors[GameStateFrameCounter & 1][i][j] = 0xFFFFFFFF;
                }
                SprayColors[GameStateFrameCounter & 1][i][j].a = 255.0f * p->alpha;
                if (state == 1) {
                    // drops falling from a jetski in the air
                    p->kind = state;
                    p->size = 1.0f;
                    p->sizeVel = 0.0f;
                    p->alpha = 1.0f - JetSkiFramesInAir[i] / 60.0f;
                    p->alpha = p->alpha < 0.0f ? 0.0f : p->alpha;
                    p->vel.y -= 1.0f;
                    p->vel.x *= 0.3f;
                    p->vel.y *= 0.3f;
                    p->vel.z *= 0.3f;
                } else if (state == 2) {
                    // foam under the water
                    p->kind = state;
                    p->size = 40.0f + rand() % 20 - 10.0f;
                    p->sizeVel = -2.0f;
                    p->alpha = 0.8f;
                    p->vel.x = 0.7f * (JetSkis[i].position.x - JetSkis[i].prevFramePosition.x);
                    p->vel.y = 2.0f;
                    p->vel.z = 0.7f * (JetSkis[i].position.z - JetSkis[i].prevFramePosition.z);
                    if (EndOfRacePhase == 3) {
                        v.x = sJetSkiViewPosMtx[i][BONE_HEAD][0][3] - p->pos.x;
                        v.y = sJetSkiViewPosMtx[i][BONE_HEAD][1][3] - p->pos.y;
                        v.z = sJetSkiViewPosMtx[i][BONE_HEAD][2][3] - p->pos.z;
                        p->pos.x += 0.8f * (v.x * ABS(n - 4) / 4);
                        p->pos.y += 0.8f * (v.y * ABS(n - 4) / 4);
                        p->pos.z += 0.8f * (v.z * ABS(n - 4) / 4);
                        p->pos.x -= 30.0f * JetSkis[i].forwardDir.x;
                        p->pos.y -= 30.0f * JetSkis[i].forwardDir.y;
                        p->pos.z -= 30.0f * JetSkis[i].forwardDir.z;
                    }
                    if (n != 4) {
                        if (EndOfRacePhase != 3) {
                            p->size *= 0.4f;
                            p->alpha *= 0.6f;
                        } else {
                            p->size *= 0.8f;
                            p->alpha *= 0.4f;
                        }
                    }
                } else {
                    p->kind = 0;
                }
                if (p->kind == 0 && p->size < 15.0f) {
                    p->life = 0;
                }
            } else {
                continue;
            }
            for (w = 0; w < NumHumanPlayers; w++) {
                verts = SprayVerts[GameStateFrameCounter & 1][w][i][j];
                if (p->kind == 2 && p->pos.y > CurrentWaterLevel + GetWaveHeightAt(p->pos.x, p->pos.z)) {
                    p->life = 0;
                }
                waterY = CurrentWaterLevel +
                         GetWaveHeightAt((s32)(verts[1].x + verts[2].x) / 2, (s32)(verts[1].z + verts[2].z) / 2);
                for (k = 0; k < 4; k++) {
                    verts[k].x = p->pos.x + p->size * corners[w][k].x;
                    verts[k].y = p->pos.y + p->size * corners[w][k].y;
                    verts[k].z = p->pos.z + p->size * corners[w][k].z;
                    if ((k == 1 || k == 2) && (SprayEmitterFlags[SprayParticles[i][j].player] & 2) &&
                        p->kind == 0) {
                        if (verts[k].y < waterY) {
                            verts[k].y = waterY;
                        }
                        if (verts[k].y > verts[0].y) {
                            p->life = 0;
                            verts[k].y = verts[0].y;
                        }
                    }
                }
            }
        }
    }
    if (NumHumanPlayers == 1 && minX < maxX && minY < maxY) {
        sx = minX < 33.0f + CurWindowViewports[PlayerWindowToRender].left
                 ? 33.0f + CurWindowViewports[PlayerWindowToRender].left
                 : minX;
        sy = minY < 33.0f + CurWindowViewports[PlayerWindowToRender].top
                 ? 33.0f + CurWindowViewports[PlayerWindowToRender].top
                 : minY;
        sx2 = maxX > CurWindowViewports[PlayerWindowToRender].left + CurWindowViewports[PlayerWindowToRender].width - 33.0f
                  ? CurWindowViewports[PlayerWindowToRender].left + CurWindowViewports[PlayerWindowToRender].width - 33.0f
                  : maxX;
        sy2 = maxY > CurWindowViewports[PlayerWindowToRender].top + CurWindowViewports[PlayerWindowToRender].height - 63.0f
                  ? CurWindowViewports[PlayerWindowToRender].top + CurWindowViewports[PlayerWindowToRender].height - 63.0f
                  : maxY;
        n = 30 * (sx2 - sx) * (sy2 - sy) / (640 * 480);
        if (UnusedRainFlagMaybe && CurWeatherParams->particleType == 1) {
            n = n * (0.1f + 0.9f * (1.0f - WeatherParticleSystem->drawFraction));
        }
        while (n--) {
            if (!SpawnRainDroplet(sx + rand() % (sx2 - sx), sy + rand() % (sy2 - sy), rand() % 40 + 20)) {
                break;
            }
        }
    }
}

void DrawJetSkiSprayParticles(s8 opaque) {
    GXTexObj texObj;
    s16 j;
    s16 i;
    s16 n;
    SplashParticle* p;
    PAD_STACK(4);

    DCStoreRangeNoSync(SprayVerts[GameStateFrameCounter & 1][PlayerWindowToRender],
                       NumCharactersInRace * NUM_SPRAY_PARTICLES * 4 * sizeof(Vec));
    DCStoreRangeNoSync(SprayColors[GameStateFrameCounter & 1],
                       NumCharactersInRace * NUM_SPRAY_PARTICLES * sizeof(GXColor));
    TEXGetGXTexObjFromPalette(WaterEffectsTpl, &texObj, 1);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_INDEX16);
    GXSetVtxDesc(GX_VA_CLR0, GX_INDEX16);
    GXSetVtxDesc(GX_VA_TEX0, GX_INDEX8);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
    GXSetArray(GX_VA_POS, SprayVerts[GameStateFrameCounter & 1][PlayerWindowToRender], sizeof(Vec));
    GXSetArray(GX_VA_CLR0, SprayColors[GameStateFrameCounter & 1], sizeof(GXColor));
    GXSetArray(GX_VA_TEX0, ParticleQuadTexCoords, 2 * sizeof(f32));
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
        if (JetSkiBestLod[i] != -1) {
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

// TODO: 104 wrong lines, 2 with registers masked: the original loads p1.x before p0.x, and the float registers
// of the widening (spread in f8, the copies of the vertices in other registers) differ.
// With that load order (the scheduler's tie reversed by mwcc_whatif) every instruction matches and only the
// registers differ (104): the colouring says p0.x's copy was numbered after the other eight, but no order of
// the nine copies does it (4000 of them sampled, the best 82, orders no one writes); declaration order of
// p0..p2, copying only p0 and p1 (327), and spread kept in push or alpha change nothing or are worse.
// The three vertices copied into `Vec` locals field by field put 9 of the original's 14 dead words under texCoords
// (a struct local keeps its slot when its fields live in registers) and gave every callee-saved FPR (128 to 108);
// as nine f32 locals or with struct copies (`p0 = verts[0];`) they don't.
// The original loads p1.x before p0.x: mwcc_sched finds only orders no one would write (p0.x moved before p1.z, 95),
// and every order of the copies by vertex or by component is worse.
// The 5 words left are dead objects made after the declarations: `push` or the framesInAir clamp written as a
// ternary into the local each keeps one with no other change (a lowering temp that propagation empties), but
// nothing tells them from an if; the spread and alpha ternaries change the registers.
// Tried before: a `Widen(spread, p, a, b)` inline per coordinate (9 lowering temps, worse registers), a
// `WidenNozzleTriangle` inline (with `i` or a `JetSki*`).
// p1.x, p0.x, p2.x is the order MWCC loads `p2.x + (p1.x - p0.x) - p0.x` in (inner subtraction first), as if the
// first expression read verts itself; the nine widenings computed from verts into p0..p2 first, then added, are
// worse (196). `p1.x - p0.x + p2.x - p0.x` (the two edges) gives the same bytes; kept as is for the ledger.
// 2026-12-07: the copies with p0.x last (p0.y, p0.z, p1, p2, p0.x) load p1.x first and leave no instruction wrong
// (99/0), but no one writes that order, and it moves the constants' callee-saved registers; of the 72 copy orders
// by vertex or by component with the components in any order, the best is p0 as y, x, z (99/2).
// 2026-12-08: p0.x last is EQUIVALENT (asm_equiv), and --bands 2000 on it leaves 32 of 50 wrong at best: the hoisted
// 0.6f, 0.5f, 0.8f and speed are coloured in the third simplify pass, before the outer loop's ten constants, where
// the original colours them after, and no renumbering changes that ("a value has another kind").
// No change (104/2): `Vec p[3]`, `f32 p[3][3]`, `f32 x[3], y[3], z[3]`, block-scope p0..p2, `CopyVec` and
// `MoveVertex` inlines; worse: nine f32 locals (226), a `Widen(a, b, c)` inline (287), vertex 0's statement
// reading verts itself (139), a copy loop (323). rewrite_search and print_probe find nothing.
// mwcc_explain: no renumbering of the values alone gives the colouring (the best leaves 25 wrong).
// 2026-12-09: the original's registers are a valid colouring of our graph (no edge joins two values that it puts in one
// register), so the simplify order differs: spread must leave the simplifier in its first or second scan (it is in the
// third), and p0.x after the other copies. Nine f32 locals declared after speed, x0 x1 x2 y0 ... (98/2), put spread in
// the second scan (f8) but drop the 9 dead frame words; an annealing over their declaration order leaves 35 wrong.
// Computing the nine widenings from verts first (ledger delta_vecs) gives the original's load order (p1.x first) and
// most of the block's registers, but spills six of them and computes the last one above the block cut, unlike the original.
// The colours written as a loop over the 3 vertices give the same code and take 1 to 3 of the 5 dead words (v reused
// as its counter: 1, a new s16 k: 2, an s32 k: 3); the vertex update as a loop too changes the GPR spills (143/4).
// 2026-12-10: the block of the copies and widening is scheduled once (nothing in it is removed after scheduling),
// and the second run replayed with the original's registers on our order moves many of its instructions, so the
// original's order is a first-run one: its code generation emitted the p1.x load before the p0.x one (a full tie).
// Nine f32 copies with x0 declared and copied last: 97/0; tried and worse: the segment loop as an inline helper
// (187/9, its GPRs change), the widening as an inline taking the three `Vec`s by value (215/141), struct copies
// (216/143), spread as a ternary (233/86); no change: the four f32 locals in any order, the 0.6f term first.
// --bands on this source: 77 values wrong, the best renumbering within the bands leaves 49 (many codegen temps of
// the widening move), so the graph or the kinds differ, not just the declaration order.
// 2026-12-17: tried (ledger): spread and the copies in an inline helper taking (verts, i, j) (124/2, 160/0 with x0
// last), the copies alone in one taking spread (no change), spread from an inline returning it (233/86), spread
// declared first, last or in the segment loop (no change, or 138); the nine sums by component (235/99).
// Nine f32 copies: of 4 declaration orders x 5 places among speed/spread/push/alpha x 22 copy orders the best is
// 97/7; a hill climb over both orders reaches 71/0 (and 78/2 in the inline), with orders no one writes, and
// stalls there: no natural order of these kinds is near, so the original's code likely has another shape.
// The jet of a nozzle is a tube of NUM_NOZZLE_SEGMENTS triangles: each frame, every segment moves one step
// back along the tube with its velocity, and a new segment starts at the nozzle.
void UpdateJetSkiNozzleJet(void) {
    s16 i;
    s16 j;
    s16 head;
    s16 v;
    Vec* verts;
    f32 speed;
    f32 spread;
    f32 push;
    f32 alpha;
    s32 framesInAir;
    Vec* prevVerts;
    GXColor* colors;
    GXColor* prevColors;
    f32 (*texCoords)[2];
    Vec p0;
    Vec p1;
    Vec p2;
    PAD_STACK(0x14);

    head = 9 - GameStateFrameCounter % NUM_NOZZLE_SEGMENTS;
    for (i = 0; i < NumCharactersInRace; i++) {
        if (JetSkiBestLod[i] == -1) {
            continue;
        }
        speed = JetSkiHorizSpeed[i];
        if (JetSkiLodLastFrame[PlayerWindowToRender][i] != -1) {
            for (j = 1; j < NUM_NOZZLE_SEGMENTS; j++) {
                v = (head + j) % NUM_NOZZLE_SEGMENTS;
                memcpy(NozzleTexCoords[GameStateFrameCounter & 1][i][j], NozzleTexCoords[(GameStateFrameCounter & 1) ^ 1][i][j - 1], sizeof(NozzleTexCoords[0][0][0]));
                if (JetSkiFramesInAir[i] > 0) {
                    NozzleVels[i][v].y -= 0.8f;
                }
                verts = NozzleVerts[GameStateFrameCounter & 1][i][j];
                prevVerts = NozzleVerts[(GameStateFrameCounter & 1) ^ 1][i][j - 1];
                verts[0].x = prevVerts[0].x + NozzleVels[i][v].x;
                verts[0].y = prevVerts[0].y + NozzleVels[i][v].y;
                verts[0].z = prevVerts[0].z + NozzleVels[i][v].z;
                verts[1].x = prevVerts[1].x + NozzleVels[i][v].x;
                verts[1].y = prevVerts[1].y + NozzleVels[i][v].y;
                verts[1].z = prevVerts[1].z + NozzleVels[i][v].z;
                verts[2].x = prevVerts[2].x + NozzleVels[i][v].x;
                verts[2].y = prevVerts[2].y + NozzleVels[i][v].y;
                verts[2].z = prevVerts[2].z + NozzleVels[i][v].z;
                // the triangle widens
                if (JetSkiFramesInAir[i] == 0) {
                    spread = 0.5f * NozzleJetWidenRates[j];
                } else {
                    spread = NozzleJetWidenRates[j];
                }
                p0.x = verts[0].x;
                p0.y = verts[0].y;
                p0.z = verts[0].z;
                p1.x = verts[1].x;
                p1.y = verts[1].y;
                p1.z = verts[1].z;
                p2.x = verts[2].x;
                p2.y = verts[2].y;
                p2.z = verts[2].z;
                verts[0].x += spread * (p2.x + (p1.x - p0.x) - p0.x) + 0.6f * (JetSkis[i].position.x - JetSkis[i].prevFramePosition.x);
                verts[0].y += spread * (p2.y + (p1.y - p0.y) - p0.y) + JetSkis[i].position.y - JetSkis[i].prevFramePosition.y;
                verts[0].z += spread * (p2.z + (p1.z - p0.z) - p0.z) + 0.6f * (JetSkis[i].position.z - JetSkis[i].prevFramePosition.z);
                verts[1].x += spread * (p2.x + (p0.x - p1.x) - p1.x) + 0.6f * (JetSkis[i].position.x - JetSkis[i].prevFramePosition.x);
                verts[1].y += spread * (p2.y + (p0.y - p1.y) - p1.y) + JetSkis[i].position.y - JetSkis[i].prevFramePosition.y;
                verts[1].z += spread * (p2.z + (p0.z - p1.z) - p1.z) + 0.6f * (JetSkis[i].position.z - JetSkis[i].prevFramePosition.z);
                verts[2].x += spread * (p0.x + (p1.x - p2.x) - p2.x) + 0.6f * (JetSkis[i].position.x - JetSkis[i].prevFramePosition.x);
                verts[2].y += spread * (p0.y + (p1.y - p2.y) - p2.y) + JetSkis[i].position.y - JetSkis[i].prevFramePosition.y;
                verts[2].z += spread * (p0.z + (p1.z - p2.z) - p2.z) + 0.6f * (JetSkis[i].position.z - JetSkis[i].prevFramePosition.z);
                // and fades
                colors = NozzleColors[GameStateFrameCounter & 1][i][j];
                prevColors = NozzleColors[(GameStateFrameCounter & 1) ^ 1][i][j - 1];
                colors[0].r = colors[0].g = colors[0].b = 255;
                colors[0].a = prevColors[0].a - prevColors[0].a / (NUM_NOZZLE_SEGMENTS - j);
                colors[1].r = colors[1].g = colors[1].b = 255;
                colors[1].a = prevColors[1].a - prevColors[1].a / (NUM_NOZZLE_SEGMENTS - j);
                colors[2].r = colors[2].g = colors[2].b = 255;
                colors[2].a = prevColors[2].a - prevColors[2].a / (NUM_NOZZLE_SEGMENTS - j);
            }
        }
        // the new segment at the nozzle
        NozzleVels[i][head].x = 0.4f * (JetSkis[i].position.x - JetSkis[i].prevFramePosition.x);
        NozzleVels[i][head].y = 0.0f;
        NozzleVels[i][head].z = 0.4f * (JetSkis[i].position.z - JetSkis[i].prevFramePosition.z);
        if (JetSkiFramesInAir[i] == 0) {
            push = 4.0f;
        } else {
            push = 10.0f;
        }
        NozzleVels[i][head].x -= push * JetSkis[i].forwardDir.x;
        NozzleVels[i][head].y -= JetSkis[i].forwardDir.y < 0.0f ? 4.0f * JetSkis[i].forwardDir.y : JetSkis[i].forwardDir.y;
        NozzleVels[i][head].z -= push * JetSkis[i].forwardDir.z;
        verts = NozzleVerts[GameStateFrameCounter & 1][i][0];
        colors = NozzleColors[GameStateFrameCounter & 1][i][0];
        texCoords = NozzleTexCoords[GameStateFrameCounter & 1][i][0];
        for (j = 0; j < 3; j++, verts++, colors++) {
            PSMTXMultVec(sJetSkiViewPosMtx[i][BONE_JETSKI], &NozzleJetTriangle[j], verts);
            colors->r = colors->g = colors->b = 255;
            if (JetSkiLodLastFrame[PlayerWindowToRender][i] != -1) {
                if (JetSkis[i].throtte != 0) {
                    alpha = 255.0f;
                } else {
                    alpha = 255.0f * speed / 30.0f;
                }
                if (alpha > 255.0f) {
                    alpha = 255.0f;
                }
                framesInAir = JetSkiFramesInAir[i];
                if (framesInAir > 60) {
                    framesInAir = 60;
                }
                colors->a = alpha * ((60 - framesInAir) / 60.0f);
            } else {
                colors->a = 0;
            }
            texCoords[j][0] = j & 1;
            texCoords[j][1] = 1.0f - (GameStateFrameCounter & 0x3F) / 7.0f;
        }
    }
}

void DrawJetSkiNozzleJet(void) {
    GXTexObj texObj;
    s16 j;
    s16 i;
    s16 v;
    s32 numStages;

    DCStoreRangeNoSync(NozzleVerts[GameStateFrameCounter & 1],
                       NumCharactersInRace * NUM_NOZZLE_SEGMENTS * 3 * sizeof(Vec));
    DCStoreRangeNoSync(NozzleColors[GameStateFrameCounter & 1],
                       NumCharactersInRace * NUM_NOZZLE_SEGMENTS * 3 * sizeof(GXColor));
    DCStoreRangeNoSync(NozzleTexCoords[GameStateFrameCounter & 1],
                       NumCharactersInRace * NUM_NOZZLE_SEGMENTS * 3 * 2 * sizeof(f32));
    TEXGetGXTexObjFromPalette(WaterEffectsTpl, &texObj, 2);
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
    GXLoadTexMtxImm(WorldToCourseLightMapTexMtx, GX_TEXMTX0, GX_MTX2x4);
    GXLoadTexObj(&texObj, GX_TEXMAP0);
    GXLoadTexObj(&CourseLightMapTexObj, GX_TEXMAP1);
    for (i = 0; i < NumCharactersInRace; i++) {
        if (JetSkiBestLod[i] != -1) {
            for (j = 0, v = i * NUM_NOZZLE_SEGMENTS * 3; j < NUM_NOZZLE_SEGMENTS - 1; j++, v += 3) {
                GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 8);
                GXPosition1x16(v);
                GXColor1x16(v);
                GXTexCoord1x16(v);
                GXPosition1x16(v + 3);
                GXColor1x16(v + 3);
                GXTexCoord1x16(v + 3);
                GXPosition1x16(v + 1);
                GXColor1x16(v + 1);
                GXTexCoord1x16(v + 1);
                GXPosition1x16(v + 4);
                GXColor1x16(v + 4);
                GXTexCoord1x16(v + 4);
                GXPosition1x16(v + 2);
                GXColor1x16(v + 2);
                GXTexCoord1x16(v + 2);
                GXPosition1x16(v + 5);
                GXColor1x16(v + 5);
                GXTexCoord1x16(v + 5);
                GXPosition1x16(v);
                GXColor1x16(v);
                GXTexCoord1x16(v + 1);
                GXPosition1x16(v + 3);
                GXColor1x16(v + 3);
                GXTexCoord1x16(v + 4);
            }
        }
    }
}

// TODO: the 0x10 bytes of PAD_STACK are unknown. Two fabricated inlines with return values fill them as well,
// `RetireSplashDist(player)` with a named result for `back` and `SplashSpread(k)` returning the spread offset.
void SpawnRetireSplashParticles(s16 player) {
    f32 back;
    f32 x;
    f32 z;
    s32 k;
    SplashParticle* p;
    s16 i;
    PAD_STACK(0x10);

    back = RetireSplashDistBehind[JetSkis[player].character];
    if (back == -1.0f) {
        if (NumHumanPlayers == 1) {
            return;
        }
        back = 60.0f;
    }
    x = JetSkis[player].position.x - back * JetSkis[player].forwardDir.x;
    z = JetSkis[player].position.z - back * JetSkis[player].forwardDir.z;
    p = &RetireSplashParticles[player * NUM_SPLASH_PARTICLES / NumHumanPlayers];
    for (i = 0, k = 0; i < NUM_SPLASH_PARTICLES / NumHumanPlayers; k += 50, i++, p++) {
        p->pos.x = x + (f32)(k / (NUM_SPLASH_PARTICLES / NumHumanPlayers - 1) - 25) * JetSkis[player].leftDir.x;
        p->pos.y = CurrentWaterLevel;
        p->pos.z = z + (f32)(k / (NUM_SPLASH_PARTICLES / NumHumanPlayers - 1) - 25) * JetSkis[player].leftDir.z;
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
    SplashParticle* p;
    s16 i;

    p = RetireSplashParticles;
    for (i = 0; i < NUM_SPLASH_PARTICLES; i++, p++) {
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
    Vec* vtx;
    SplashParticle* p;
    Vec v;

    for (i = 0; i < NumHumanPlayers; i++) {
        for (j = 0; j < 4; j++) {
            v = corners[i][j];
            corners[i][j].x = v.x * Cameras[i].viewMtxMaybe[0][0] + v.y * Cameras[i].viewMtxMaybe[1][0];
            corners[i][j].y = v.x * Cameras[i].viewMtxMaybe[0][1] + v.y * Cameras[i].viewMtxMaybe[1][1];
            corners[i][j].z = v.x * Cameras[i].viewMtxMaybe[0][2] + v.y * Cameras[i].viewMtxMaybe[1][2];
        }
    }
    p = RetireSplashParticles;
    for (i = 0; i < NUM_SPLASH_PARTICLES; i++, p++) {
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
            vtx = RetireSplashVerts[GameStateFrameCounter & 1][i];
            for (j = 0; j < 4; j++) {
                vtx[j].x = p->pos.x + p->size * corners[p->player][j].x;
                vtx[j].y = p->pos.y + p->size * corners[p->player][j].y;
                vtx[j].z = p->pos.z + p->size * corners[p->player][j].z;
                if (j == 1 || j == 2) {
                    h = CurrentWaterLevel + GetWaveHeightAt(vtx[j].x, vtx[j].z);
                    if (!(vtx[j].y > h)) {
                        vtx[j].y = h;
                    }
                }
            }
        }
    }
}

void DrawRetireSplashParticles(void) {
    GXTexObj texObj;
    s16 i;
    s16 n;
    SplashParticle* p;
    s16 numStages;
    PAD_STACK(4);

    DCStoreRangeNoSync(RetireSplashVerts[GameStateFrameCounter & 1], sizeof(RetireSplashVerts[0]));
    DCStoreRangeNoSync(RetireSplashColors[GameStateFrameCounter & 1], sizeof(RetireSplashColors[0]));
    TEXGetGXTexObjFromPalette(WaterEffectsTpl, &texObj, 1);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_INDEX16);
    GXSetVtxDesc(GX_VA_CLR0, GX_INDEX16);
    GXSetVtxDesc(GX_VA_TEX0, GX_INDEX8);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
    GXSetArray(GX_VA_POS, RetireSplashVerts[GameStateFrameCounter & 1], sizeof(Vec));
    GXSetArray(GX_VA_CLR0, RetireSplashColors[GameStateFrameCounter & 1], sizeof(GXColor));
    GXSetArray(GX_VA_TEX0, ParticleQuadTexCoords, 2 * sizeof(f32));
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
    GXLoadTexMtxImm(WorldToCourseLightMapTexMtx, GX_TEXMTX0, GX_MTX2x4);
    GXLoadTexObj(&texObj, GX_TEXMAP0);
    GXLoadTexObj(&CourseLightMapTexObj, GX_TEXMAP1);
    p = RetireSplashParticles;
    n = 0;
    for (i = 0; i < NUM_SPLASH_PARTICLES; i++, p++, n++) {
        if (p->life != 0) {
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
            FireworksSoundSource* src = &FireworksSound;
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


// A rocket rises from the horizon for FIREWORK_LIFE frames, then bursts into up to 99 sparks.
void UpdateFireworks(void) {
    FireworkParticle* p;
    FireworkVtx* vtx;
    FireworkParticle* spark;
    FireworkVtx* sparkVtx;
    s32 buf;
    s32 launches;
    s32 i;
    s32 j;
    s32 n;
    s32 speed;
    s32 falls;
    s32 kind;
    s32 colorIndex;
    s32 dist;
    f32 angle;
    s32 yawDeg;
    s32 pitchDeg;

    if (FireworksActive && (NextGameState != 10 || CurrentShotIndex[0] != 0)) {
        buf = GameStateFrameCounter & 1;
        p = FireworkPool;
        vtx = FireworkVtxBuf[buf];
        memcpy(vtx, FireworkVtxBuf[buf ^ 1], sizeof(FireworkVtxBuf[0]));
        FramesSinceFireworkLaunch++;
        if (FramesSinceFireworkLaunch > (NextGameState == 10 ? 0 : (3 - RaceContexts[0].currentLap) * (rand() % 5 + 15))) {
            FramesSinceFireworkLaunch = 0;
            launches = 1;
        } else {
            launches = 0;
        }
        for (i = 0; i < NUM_FIREWORK_PARTICLES; i++, p++, vtx++) {
            if (p->life == 0) {
                if (launches != 0) {
                    p->kind = 0;
                    launches--;
                    p->life = FIREWORK_LIFE;
                    angle = FireworkLaunchAngleMinDeg + rand() % (FireworkLaunchAngleMaxDeg - FireworkLaunchAngleMinDeg);
                    vtx->head.x = vtx->tail.x = 15000.0f * SinTable[(s32)((4096 / 360.0f) * angle) & 0xFFF];
                    vtx->head.y = vtx->tail.y = CurrentWaterLevel;
                    vtx->head.z = vtx->tail.z = 15000.0f * SinTable[((s32)((4096 / 360.0f) * angle) + 0x400) & 0xFFF];
                    p->targetPos.x = vtx->head.x;
                    p->targetPos.y = 2000.0f + vtx->head.y + rand() % 1500;
                    p->targetPos.z = vtx->head.z;
                    p->color = FireworkColors[rand() % 6];
                }
            } else {
                p->life--;
                if (p->life > 0) {
                    vtx->tail.x += (FIREWORK_LIFE - p->life) * (vtx->head.x - vtx->tail.x) / 40.0f;
                    vtx->tail.y += (FIREWORK_LIFE - p->life) * (vtx->head.y - vtx->tail.y) / 40.0f;
                    vtx->tail.z += (FIREWORK_LIFE - p->life) * (vtx->head.z - vtx->tail.z) / 40.0f;
                    if (p->kind & 0x80) {
                        p->targetPos.y -= 20.0f;
                    }
                    vtx->head.x += 0.13f * (p->targetPos.x - vtx->head.x);
                    vtx->head.y += 0.13f * (p->targetPos.y - vtx->head.y);
                    vtx->head.z += 0.13f * (p->targetPos.z - vtx->head.z);
                    if (p->kind > 0 && p->life < 20) {
                        p->targetPos.y -= 20.0f;
                        if ((p->color.a != 0 || p->life >= 10) && (GameStateFrameCounter & 1)) {
                            p->color.a = (rand() & 1) * 255;
                        }
                    }
                    if ((p->kind & 0x7F) == 3) {
                        p->color.r += (p->color2.r - p->color.r) * 240 / 255;
                        p->color.g += (p->color2.g - p->color.g) * 240 / 255;
                        p->color.b += (p->color2.b - p->color.b) * 240 / 255;
                    }
                } else if (p->kind == 0) {
                    // the rocket bursts
                    n = 100;
                    speed = rand() % 1200 + 800;
                    falls = (rand() & 1) << 7;
                    kind = rand() % 3 + 1 + falls;
                    colorIndex = rand() % 6;
                    spark = FireworkPool;
                    sparkVtx = FireworkVtxBuf[GameStateFrameCounter & 1];
                    for (j = 0; j < NUM_FIREWORK_PARTICLES; j++, spark++, sparkVtx++) {
                        if (spark->life == 0 && spark != p) {
                            if (--n == 0) {
                                break;
                            }
                            spark->kind = kind;
                            spark->life = FIREWORK_LIFE;
                            sparkVtx->tail = vtx->head;
                            sparkVtx->head = sparkVtx->tail;
                            dist = speed + rand() % 600;
                            yawDeg = ((n / 10) * 360 / 10 + 15) % 360;
                            pitchDeg = ((n % 10) * 360 / 10 + rand() % 20 - 10) % 360;
                            spark->targetPos.x = vtx->head.x + dist * SinTable[((s32)((4096 / 360.0f) * yawDeg) + 0x400) & 0xFFF] * SinTable[((s32)((4096 / 360.0f) * pitchDeg) + 0x400) & 0xFFF];
                            spark->targetPos.y = vtx->head.y + dist * SinTable[(s32)((4096 / 360.0f) * pitchDeg) & 0xFFF];
                            spark->targetPos.z = vtx->head.z + dist * SinTable[(s32)((4096 / 360.0f) * yawDeg) & 0xFFF] * SinTable[((s32)((4096 / 360.0f) * pitchDeg) + 0x400) & 0xFFF];
                            switch (kind & 0x7F) {
                            case 1:
                                spark->color = p->color;
                                break;
                            case 2:
                                spark->color.r = rand() % 256;
                                spark->color.g = rand() % 256;
                                spark->color.b = rand() % 256;
                                spark->color.a = 255;
                                break;
                            case 3:
                                spark->color = p->color;
                                spark->color2 = FireworkColors[colorIndex];
                                break;
                            }
                        }
                    }
                }
            }
        }
        DCStoreRangeNoSync(FireworkVtxBuf[GameStateFrameCounter & 1], sizeof(FireworkVtxBuf[0]));
    }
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
