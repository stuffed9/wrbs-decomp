#include <dolphin.h>
#include <math.h>
#include <stdlib.h>
#include <musyx.h>
#include <charPipeline/texPalette.h>
#include <wr/camera.h>
#include <wr/filecontents.h>
#include <wr/jetski.h>
#include <wr/particle.h>
#include <wr/quickview.h>
#include <wr/weatherparams.h>
#include <wr/wrEffects.h>
#include <wr/wrMain.h>
#include <wr/wrRainDroplets.h>
#include <wr/wrSound.h>
#include <wr/wrViewport.h>

// Water droplets on the camera: each one copies a patch of the framebuffer and draws it back warped by
// an indirect texture. Rain spawns them, and so does the splash of a retired jetski.

#define NUM_RAIN_DROPLETS 60

extern s16 KeepCourseDataLoadedMaybe;
extern s16 NumHumanPlayers;
extern s16 PlayerWindowToRender;
extern WeatherParams* CurWeatherParams;
extern Camera Cameras[];
extern JetSki JetSkis[];
extern GXRenderModeObj* pRenderMode;
extern WindowViewport* CurWindowViewports;
extern AramFile lbl_803462B4[];
extern ParticleSystem* WeatherParticleSystem;

// A patch of the screen that a droplet on the camera distorts.
typedef struct RainDroplet {
    s8 active;             // 0x0
    u8 unk1;               // 0x1
    s16 x;                 // 0x2, center
    s16 y;                 // 0x4
    s16 framesLeft;        // 0x6
    s16 lifetime;          // 0x8
    s16 size;              // 0xA, in pixels: 32 or 64
    u8 warpTexIndex;       // 0xC, texture of RainDropletWarpTexPalette
    u8 unkD[0x20 - 0xD];   // 0xD
    u8 screenCopy[0x4000]; // 0x20, 64x64 RGBA8 copy of the EFB
    GXTexObj screenTex;    // 0x4020
} RainDroplet;

static RainDroplet RainDropletSlots[NUM_RAIN_DROPLETS];
static GXTexObj RainDropletWarpTexObj;
// The camera of the last frame, to move the droplets with the view
static Vec RainPrevCamPos;
static Vec RainPrevCamRight;
static Vec RainPrevCamUp;

extern TEXPalettePtr lbl_806911D0; // warp textures of the droplets
extern f32 RainSpawnRateMaybe;
extern f32 RainSpawnAccumulatorMaybe;
extern s8 UnusedRainFlagMaybe;

// Warp texture of a droplet that slides, by direction: down or up, left or right, then how steep
extern const u8 lbl_8016D668[];
// Indirect texture matrix, scaled down as a droplet dries
static f32 RainDropletIndTexMtx[2][3] = {
    { 0.5f, 0.0f, 0.0f },
    { 0.0f, 0.5f, 0.0f },
};
// Per character: whether their retire splash throws droplets on the camera
static s32 RetireSplashThrowsDroplets[14] = { 1, 1, 1, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0 };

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

void UpdateRainDroplets(void) {
    Vec right;
    Vec move;
    f32 moveSq;
    f32 halfW;
    f32 halfH;
    f32 scale;
    f32 slope;
    f32 v;
    s16 i;
    s16 n;
    s16 lifetime;
    s16 y;
    s16 dx;
    s16 dy;
    s32 distSq;
    Camera* cam;
    RainDroplet* droplet;

    cam = &Cameras[PlayerWindowToRender];
    right.x = cam->camUp.y * cam->camForward.z - cam->camForward.y * cam->camUp.z;
    right.y = cam->camForward.x * cam->camUp.z - cam->camUp.x * cam->camForward.z;
    right.z = cam->camUp.x * cam->camForward.y - cam->camForward.x * cam->camUp.y;
    move.x = cam->camPos.x - RainPrevCamPos.x;
    move.y = cam->camPos.y - RainPrevCamPos.y;
    move.z = cam->camPos.z - RainPrevCamPos.z;
    moveSq = move.x * move.x + move.y * move.y + move.z * move.z;
    if (UnusedRainFlagMaybe && CurWeatherParams->particleType == 1) {
        RainSpawnRateMaybe = (cam->camPosDelta.x * cam->camForward.x + cam->camPosDelta.y * cam->camForward.y +
                              cam->camPosDelta.z * cam->camForward.z) /
                             30.0f;
        if (RainSpawnRateMaybe < 0.2f) {
            RainSpawnRateMaybe = 0.2f;
        }
        // TODO: Cameras[0], not the camera of this window
        RainSpawnRateMaybe += 0.25f * Cameras[0].camForward.y;
        if (RainSpawnRateMaybe < 0.0f) {
            RainSpawnRateMaybe = 0.0f;
        }
        RainSpawnRateMaybe *= WeatherParticleSystem->drawFraction;
        RainSpawnRateMaybe *= 7.0f;
        RainSpawnAccumulatorMaybe += RainSpawnRateMaybe;
        RainSpawnAccumulatorMaybe =
            RainSpawnAccumulatorMaybe * Cameras[PlayerWindowToRender].overlayTexAlphaAtPos / 255.0f;
        if (RainSpawnAccumulatorMaybe >= 1.0f) {
            n = RainSpawnAccumulatorMaybe;
            RainSpawnAccumulatorMaybe -= (s16)RainSpawnAccumulatorMaybe;
            while (n--) {
                lifetime = rand() % 10 + 5;
                y = CurWindowViewports[PlayerWindowToRender].top + 33.0f +
                    rand() % (s32)((CurWindowViewports[PlayerWindowToRender].top +
                                    CurWindowViewports[PlayerWindowToRender].height - 63.0f) -
                                   (CurWindowViewports[PlayerWindowToRender].top + 33.0f));
                if (!SpawnRainDroplet(CurWindowViewports[PlayerWindowToRender].left + 33.0f +
                                          rand() % (s32)((CurWindowViewports[PlayerWindowToRender].left +
                                                          CurWindowViewports[PlayerWindowToRender].width - 33.0f) -
                                                         (CurWindowViewports[PlayerWindowToRender].left + 33.0f)),
                                      y, lifetime)) {
                    break;
                }
            }
        }
    }
    move.x = cam->camPos.x - RainPrevCamPos.x;
    move.y = cam->camPos.y - RainPrevCamPos.y;
    move.z = cam->camPos.z - RainPrevCamPos.z;
    halfW = CurWindowViewports->width * 0.5f;
    halfH = CurWindowViewports->height * 0.5f;
    scale = moveSq / 900.0f;
    for (i = 0; i < NUM_RAIN_DROPLETS; i++) {
        droplet = &RainDropletSlots[i];
        if (droplet->active) {
            dx = (s16)(3.0f * right.y) +
                 scale * ((droplet->x - (s16)((halfW + CurWindowViewports->left) -
                                               halfW *
                                                   (RainPrevCamRight.x * move.x + RainPrevCamRight.y * move.y +
                                                    RainPrevCamRight.z * move.z) /
                                                   30.0f)) /
                          40);
            droplet->x += dx;
            dy = (s16)(3.0f * Cameras[PlayerWindowToRender].camUp.y) +
                 scale * ((droplet->y - (s16)((halfH + CurWindowViewports->top) -
                                               halfH *
                                                   (RainPrevCamUp.x * move.x + RainPrevCamUp.y * move.y +
                                                    RainPrevCamUp.z * move.z) /
                                                   30.0f)) /
                          40);
            droplet->y += dy;
            if (droplet->x > CurWindowViewports[PlayerWindowToRender].left +
                                 CurWindowViewports[PlayerWindowToRender].width - 33.0f) {
                v = CurWindowViewports[PlayerWindowToRender].left + CurWindowViewports[PlayerWindowToRender].width -
                    33.0f;
            } else if (droplet->x < 33.0f + CurWindowViewports[PlayerWindowToRender].left) {
                v = 33.0f + CurWindowViewports[PlayerWindowToRender].left;
            } else {
                v = droplet->x;
            }
            droplet->x = v;
            if (droplet->y > CurWindowViewports[PlayerWindowToRender].top +
                                 CurWindowViewports[PlayerWindowToRender].height - 63.0f) {
                v = CurWindowViewports[PlayerWindowToRender].top + CurWindowViewports[PlayerWindowToRender].height -
                    63.0f;
            } else if (droplet->y < 33.0f + CurWindowViewports[PlayerWindowToRender].top) {
                v = 33.0f + CurWindowViewports[PlayerWindowToRender].top;
            } else {
                v = droplet->y;
            }
            droplet->y = v;
            distSq = dx * dx + dy * dy;
            if (distSq > 9) {
                if (dx == 0) {
                    slope = 4000.0f;
                } else {
                    slope = (f32)dy / (f32)dx;
                }
                if (slope < 0.0f) {
                    slope = -slope;
                }
                droplet->warpTexIndex =
                    lbl_8016D668[(dy > 0) * 6 + (dx < 0) * 3 + (slope > 0.4142f) + (slope > 4.511f)];
                droplet->warpTexIndex += (distSq > 121.0f) + (distSq > 25.0f) + (distSq > 64.0f);
            }
            if (--droplet->framesLeft == 0) {
                droplet->active = 0;
            }
        }
    }
    RainPrevCamPos.x = Cameras[PlayerWindowToRender].camPos.x;
    RainPrevCamPos.y = Cameras[PlayerWindowToRender].camPos.y;
    RainPrevCamPos.z = Cameras[PlayerWindowToRender].camPos.z;
    RainPrevCamRight = right;
    RainPrevCamUp.x = Cameras[PlayerWindowToRender].camUp.x;
    RainPrevCamUp.y = Cameras[PlayerWindowToRender].camUp.y;
    RainPrevCamUp.z = Cameras[PlayerWindowToRender].camUp.z;
}

// TODO: only the frame (0xC8 vs 0xD0) and the order of the int-to-float conversion slots are left: the original
// has 8 more bytes of locals below them; the dedicated float temps of the second viewport call also schedule differently.
void DrawRainDropletDistortion(void) {
    Mtx mtx;
    Mtx44 proj;
    s16 i;
    RainDroplet* droplet;

    for (i = 0; i < NUM_RAIN_DROPLETS; i++) {
        droplet = &RainDropletSlots[i];
        if (droplet->active) {
            GXSetTexCopySrc((droplet->x - (droplet->size >> 1)) & 0xFFFE, (droplet->y - (droplet->size >> 1)) & 0xFFFE,
                            droplet->size & 0xFFFE, droplet->size & 0xFFFE);
            GXSetTexCopyDst(droplet->size & 0xFFFE, droplet->size & 0xFFFE, GX_TF_RGBA8, GX_FALSE);
            GXCopyTex(droplet->screenCopy, GX_FALSE);
            GXPixModeSync();
        }
    }
    MTXOrtho(proj, 240.0f, -240.0f, -320.0f, 320.0f, 0.0f, 1.0f);
    GXSetProjection(proj, GX_ORTHOGRAPHIC);
    MTXIdentity(mtx);
    GXLoadPosMtxImm(mtx, GX_PNMTX0);
    GXSetCullMode(GX_CULL_NONE);
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    GXSetViewport(0.0f, 0.0f, pRenderMode->fbWidth, pRenderMode->xfbHeight, 0.0f, 1.0f);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
    GXSetNumChans(0);
    GXSetNumTexGens(1);
    GXSetNumTevStages(1);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR_NULL);
    GXSetTevOp(GX_TEVSTAGE0, GX_REPLACE);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    GXSetNumIndStages(1);
    GXSetIndTexOrder(GX_INDTEXSTAGE0, GX_TEXCOORD0, GX_TEXMAP1);
    GXSetTevIndWarp(GX_TEVSTAGE0, GX_INDTEXSTAGE0, GX_TRUE, GX_FALSE, GX_ITM_0);
    GXSetIndTexMtx(GX_ITM_0, RainDropletIndTexMtx, 0);
    GXSetIndTexCoordScale(GX_INDTEXSTAGE0, GX_ITS_1, GX_ITS_1);
    for (i = 0; i < NUM_RAIN_DROPLETS; i++) {
        droplet = &RainDropletSlots[i];
        if (droplet->active) {
            TEXGetGXTexObjFromPalette(lbl_806911D0, &RainDropletWarpTexObj, droplet->warpTexIndex);
            GXLoadTexObj(&droplet->screenTex, GX_TEXMAP0);
            GXLoadTexObj(&RainDropletWarpTexObj, GX_TEXMAP1);
            RainDropletIndTexMtx[0][0] = RainDropletIndTexMtx[1][1] = 0.5f * droplet->framesLeft / droplet->lifetime;
            GXSetIndTexMtx(GX_ITM_0, RainDropletIndTexMtx, 0);
            if (droplet->size == 64) {
                GXSetIndTexCoordScale(GX_INDTEXSTAGE0, GX_ITS_2, GX_ITS_2);
            } else {
                GXSetIndTexCoordScale(GX_INDTEXSTAGE0, GX_ITS_1, GX_ITS_1);
            }
            GXBegin(GX_QUADS, GX_VTXFMT0, 4);
            GXPosition2s16(droplet->x - (droplet->size >> 1) - 320, -(droplet->y - (droplet->size >> 1) - 240));
            GXTexCoord2f32(0.0f, 0.0f);
            GXPosition2s16(droplet->x - (droplet->size >> 1) - 320, -(droplet->y + (droplet->size >> 1) - 240));
            GXTexCoord2f32(0.0f, 1.0f);
            GXPosition2s16(droplet->x + (droplet->size >> 1) - 320, -(droplet->y + (droplet->size >> 1) - 240));
            GXTexCoord2f32(1.0f, 1.0f);
            GXPosition2s16(droplet->x + (droplet->size >> 1) - 320, -(droplet->y - (droplet->size >> 1) - 240));
            GXTexCoord2f32(1.0f, 0.0f);
        }
    }
    GXSetTevDirect(GX_TEVSTAGE0);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetCullMode(GX_CULL_FRONT);
    GXSetNumIndStages(0);
    GXSetViewport(CurWindowViewports[PlayerWindowToRender].left, CurWindowViewports[PlayerWindowToRender].top,
                  CurWindowViewports[PlayerWindowToRender].width, CurWindowViewports[PlayerWindowToRender].height,
                  CurWindowViewports[PlayerWindowToRender].nearZ, CurWindowViewports[PlayerWindowToRender].farZ);
}

// TODO: frame 8 bytes too big (every conversion slot is 8 higher than the original's) and registers.
// rewrite_search fixes the frame with `u32 x`, which can't be right for a screen x compared with 320.
void PlayRetireSplashEffect(s16 player, f32 strength) {
    s16 n;
    s16 x;
    s16 r;
    s16 maxY;
    s16 h;
    s16 y;

    if (NumHumanPlayers == 1 && RetireSplashThrowsDroplets[JetSkis[player].character] == 1) {
        n = 50.0f * strength;
        h = 0.8f * (strength * ((CurWindowViewports[PlayerWindowToRender].top +
                                 CurWindowViewports[PlayerWindowToRender].height - 63.0f) -
                                (33.0f + CurWindowViewports[PlayerWindowToRender].top)));
        while (n--) {
            x = 33.0f + CurWindowViewports[PlayerWindowToRender].left +
                rand() % (s32)((CurWindowViewports[PlayerWindowToRender].left +
                                CurWindowViewports[PlayerWindowToRender].width - 33.0f) -
                               (33.0f + CurWindowViewports[PlayerWindowToRender].left));
            r = rand() % h;
            maxY = (320 - (x < 320 ? 320 - x : x - 320)) / 2 + 160;
            y = (CurWindowViewports[PlayerWindowToRender].top + CurWindowViewports[PlayerWindowToRender].height - 63.0f) -
                (s16)(r * maxY / 320);
            if (!SpawnRainDroplet(x, y, rand() % 50 + 35)) {
                break;
            }
        }
    }
    if (player == 2 || player == 6) {
        SndFXAssignVolGroup2FXId(0xA0, 0xFE);
        PlaySfx(0xA0, 0x7F, 0x40);
        SndFXAssignVolGroup2FXId(0xA0, 4);
    } else {
        SndFXAssignVolGroup2FXId(0x12, 0xFE);
        PlaySfx(0x12, 0x7F, 0x40);
        SndFXAssignVolGroup2FXId(0x12, 4);
    }
    SpawnRetireSplashParticles(player);
}
