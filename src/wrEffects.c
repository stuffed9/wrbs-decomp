#include <dolphin.h>
#include <stdlib.h>
#include <string.h>
#include <charPipeline/texPalette.h>
#include <wr/camera.h>
#include <wr/filecontents.h>
#include <wr/jetski.h>
#include <wr/weatherparams.h>
#include <wr/wrEffects.h>
#include <wr/wrMain.h>
#include <wr/wrSpatialSound.h>

// Water and weather effects: the rain droplets that distort the screen, the wakes, spray and nozzle
// jet of the jetskis, the splash of a retired jetski, and the fireworks at the end of a race.

#define NUM_RAIN_DROPLETS 60
#define NUM_FIREWORK_PARTICLES 2000

extern s16 CourseId;
extern s16 KeepCourseDataLoadedMaybe;
extern s16 ChampionshipLost;
extern s16 PlayerWindowToRender;
extern s32 NextGameState;
extern u32 GameStateFrameCounter;
extern WeatherParams* CurWeatherParams;
extern Camera Cameras[];
extern Mtx CurViewMtx;
extern AramFile lbl_803462B4[];

// A patch of the screen that a rain droplet on the camera distorts.
typedef struct RainDroplet {
    s8 active;             // 0x0
    u8 unk1;               // 0x1
    s16 x;                 // 0x2, center
    s16 y;                 // 0x4
    s16 framesLeft;        // 0x6
    s16 lifetime;          // 0x8
    s16 size;              // 0xA, in pixels: 32 or 64
    u8 warpTexIndex;       // 0xC, texture of lbl_806911D0
    u8 unkD[0x20 - 0xD];   // 0xD
    u8 screenCopy[0x4000]; // 0x20, 64x64 RGBA8 copy of the EFB
    GXTexObj screenTex;    // 0x4020
} RainDroplet;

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

extern RainDroplet RainDropletSlots[NUM_RAIN_DROPLETS];
extern TEXPalettePtr lbl_806911D0; // warp textures of the rain droplets
extern TEXPalettePtr lbl_806911E0; // textures of the jetski water effects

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

void DrawJetSkiWakes(void);
void DrawRetireSplashParticles(void);

void InitRainDroplets(void) {
    s16 i;

    for (i = 0; i < NUM_RAIN_DROPLETS; i++) {
        RainDropletSlots[i].active = 0;
    }
    if (KeepCourseDataLoadedMaybe != 1) {
        lbl_806911D0 = CopyARAMToSRAM(lbl_803462B4[6].aramAddr, lbl_803462B4[6].length);
        UnpackTexPalette(lbl_806911D0);
    }
}

void FreeRainDroplets(void) {
    if (lbl_806911D0 != NULL) {
        TEXReleasePalette(&lbl_806911D0);
    }
    lbl_806911D0 = NULL;
}

void ClearRainDroplets(void) {
    s16 i;

    for (i = 0; i < NUM_RAIN_DROPLETS; i++) {
        RainDropletSlots[i].active = 0;
    }
}

s8 SpawnRainDroplet(s16 x, s16 y, s16 lifetime) {
    s16 i;
    RainDroplet* droplet;

    for (i = 0; i < NUM_RAIN_DROPLETS; i++) {
        if (!RainDropletSlots[i].active) {
            droplet = &RainDropletSlots[i];
            droplet->active = 1;
            droplet->x = x;
            droplet->y = y;
            droplet->framesLeft = droplet->lifetime = lifetime;
            droplet->size = (rand() & 1) ? 32 : 64;
            droplet->warpTexIndex = rand() % 2;
            GXInitTexObj(&droplet->screenTex, droplet->screenCopy, droplet->size, droplet->size, GX_TF_RGBA8,
                         GX_CLAMP, GX_CLAMP, GX_FALSE);
            GXInitTexObjLOD(&droplet->screenTex, GX_LINEAR, GX_LINEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE,
                            GX_ANISO_1);
            return 1;
        }
    }
    return 0;
}

void FreeJetSkiWaterEffectsTextures(void) {
    if (lbl_806911E0 != NULL) {
        TEXReleasePalette(&lbl_806911E0);
    }
    lbl_806911E0 = NULL;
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
