#include <dolphin.h>
#include <math.h>
#include <charPipeline/texPalette.h>
#include <placeholder.h>
#include <string.h>
#include <wr/waveBG.h>
#include <wr/wrMain.h>
#include <wr/wrMemCard.h>
#include <wr/wrMusic.h>
#include <wr/wrPad.h>
#include <wr/wrSound.h>

// The animated water behind menus and the title screen: a 128x96 grid of ripple cells that is
// simulated every frame and drawn as a warped full screen image.

#define M_PI 3.14159265358979323846

#define RIPPLE_GRID_W 128
#define RIPPLE_GRID_H 96

#define RNG_STEP() (RngState = RngState * 0x41C64E6D + 0x3039)
#define MAX_ZERO(x) ((x) & ~((x) >> 31))

typedef struct WaveCell {
    s16 height; // 0x0
    s16 velocity; // 0x2
} WaveCell;

// A line of ripples that moves from (x0, y0) to (x1, y1) while its timer runs down.
typedef struct RippleStreak {
    s16 x0; // 0x0
    s16 y0; // 0x2
    s16 x1; // 0x4
    s16 y1; // 0x6
    s16 height; // 0x8
    s16 timer; // 0xA, negative when free
    s16 duration; // 0xC
} RippleStreak;

// A splash drop: it lands at (x1, y1) when its timer reaches 4.
typedef struct SplashParticle {
    s16 x0; // 0x0
    s16 y0; // 0x2
    s16 x1; // 0x4
    s16 y1; // 0x6
    s16 size; // 0x8
    s16 peak; // 0xA
    s16 variant; // 0xC
    s16 timer; // 0xE, negative when free
    s16 duration; // 0x10
} SplashParticle;

#define WAVEBG_EMITTER_MAX 64

extern u32 RngState;
extern f32 SinTable[4096];

// This unit's .bss, in address order. The statics are reached from one pooled base register.
static Mtx44 lbl_80397A20;
static Mtx lbl_80397A60;
static GXTexObj lbl_80397A90[7];
static GXTexObj lbl_80397B70[2];
static s32 WaveBGCloudX[4];
static s32 WaveBGCloudY[4];
static s32 WaveBGCloudW[4];
static s32 WaveBGCloudH[4];
static s32 WaveBGBubbleX[25];
static s32 WaveBGBubbleY[25];
static s32 WaveBGBubbleSize[25];
static s32 WaveBGBubbleSpeed[25];
static RippleStreak WaveBGStreaks[32];
static SplashParticle WaveBGParticles[256];
static u8 lbl_80399140[0x2C];
static s32 WaveBGEmitterX[WAVEBG_EMITTER_MAX];
static s32 WaveBGEmitterY[WAVEBG_EMITTER_MAX];
static s32 WaveBGEmitterHeading[WAVEBG_EMITTER_MAX];
static s32 WaveBGEmitterPhase[WAVEBG_EMITTER_MAX];
static s32 WaveBGEmitterSpeed[WAVEBG_EMITTER_MAX];
static s32 WaveBGEmitterWobble[WAVEBG_EMITTER_MAX];
static u8 lbl_8039982C[0x14];

extern WaveCell* WaveBGRippleGrid;
extern TEXPalettePtr lbl_8069108C;
extern s32 lbl_80691090;
extern s32 lbl_80691094[2];
extern s32 lbl_8069109C[2];
extern s32 WaveBGTime[2];
extern s16 WaveBGFrameCounter;
extern s16 WaveBGFadeAlpha;
extern s16 lbl_806910B0;
extern s16 lbl_806910B2;
extern s16 WaveBGBrushXOrProgScanChoice;
extern s16 WaveBGBrushY;
extern s16 WaveBGBrushHalfWidth;
extern s16 WaveBGBrushHalfHeight;
extern s16 WaveBGBrushPulse;
extern s16 WaveBGImageFadeTimer;
extern s16 WaveBGImageFadeDuration;
extern s32 WaveBGSavedMusicIdx;
extern s16 WaveBGProgScanStickDelay;
extern u32 WaveBGStateFlags;
extern s16 lbl_80691100;
extern s16 lbl_80691102;
extern TEXPalettePtr lbl_806910C4;
extern s16 lbl_806910CC;
extern s16 lbl_806910CE;
// The widget screens' wave settings (set elsewhere).
extern s16 lbl_806910D0;
extern s16 lbl_806910D2;
extern s16 lbl_806910D4;
extern s16 lbl_806910D6;
extern s16 lbl_806910D8;
extern s16 lbl_806910DA;
extern s16 lbl_806910DC;
extern s32 lbl_806910F8;
extern s16 ProgressiveScanPrompt;

extern s32 NextGameState;
extern PADStatus PadStatus[PAD_MAX_CONTROLLERS];
extern GXRenderModeObj* pRenderMode;
extern GXRenderModeObj GXNtsc480IntDf;
extern GXRenderModeObj GXNtsc480Prog;
extern u8 MenuMusicTrackIdMaybe;

u32 OSGetProgressiveMode(void);
void OSSetProgressiveMode(u32 mode);

void WaveBGUpdate(void) {
    if (lbl_806910B2 != 4 && lbl_806910B2 != 6 && lbl_806910B2 != 11 && lbl_806910B2 != 12 && lbl_806910B2 != 13 &&
        lbl_806910B2 != 3 && lbl_806910B2 != 0) {
        PollPadsAndMapControllers();
    }
    lbl_80691094[0] = (lbl_80691094[0] + 0x10) & 0xFFF;
    lbl_80691094[1] = (lbl_80691094[1] + 0x18) & 0xFFF;
    lbl_8069109C[0] = (lbl_8069109C[0] + 4) & 0x3FFF;
    WaveBGTime[0] = (WaveBGTime[0] + 2) & 0x3FFF;
    lbl_8069109C[1] = (lbl_8069109C[1] - 2) & 0x3FFF;
    WaveBGTime[1] = (WaveBGTime[1] - 3) & 0x3FFF;
    WaveBGFrameCounter++;
    switch (lbl_806910B2) {
    case 2:
    case 5:
    case 7:
    case 8:
    case 9:
    case 10:
    case 14:
        WaveBGUpdateWidget();
        break;
    case 3:
    case 4:
    case 6:
    case 11:
    case 12:
    case 13:
        WaveBGUpdateWaves();
        break;
    default:
        if (ProgressiveScanPrompt & 1) {
            WaveBGUpdateProgressiveScanPrompt();
        } else {
            WaveBGUpdateTitleScreen();
        }
        break;
    }
    lbl_80691090 = 0;
}

// TODO: instruction order only (the jitter / 2 and the last index sum are scheduled differently).
void WaveBGSpawnSweepingWaveFront(s32 arg0) {
    s32 t;
    s32 pos;
    s32 i;
    s32 x;
    s32 y;
    s32 jitter;

    t = (WaveBGFrameCounter + arg0) * 10;
    pos = t % 0x1800;
    if (t / 0x1800 < 0) {
        lbl_806910B0 = 0;
    } else if (t / 0x1800 > 0) {
        lbl_806910B0 = 0x4000;
    } else {
        lbl_806910B0 = ((pos >> 4) << 12) / 96;
    }
    for (i = 0; i < 64; i++) {
        RNG_STEP();
        x = RngState % 126 + 1;
        jitter = (64 - i) / 6 + 1;
        RNG_STEP();
        y = (f32)((pos >> 4) + RngState % jitter - jitter / 2) + 8.0f * SinTable[((x << 12) / 128 + 0x800) & 0xFFF];
        if (y >= 1 && y < RIPPLE_GRID_H - 1) {
            RNG_STEP();
            WaveBGRippleGrid[y * RIPPLE_GRID_W + x].height = (RngState & 0x1F) << 6;
            WaveBGRippleGrid[y * RIPPLE_GRID_W + x].velocity = 0;
        }
    }
}

// Puts emitter i back on the circle, at its share of the full turn.
static void WaveBGResetEmitter(s32 i, s32 count) {
    RNG_STEP();
    WaveBGEmitterHeading[i] = i * 4096 / count;
    WaveBGEmitterX[i] = 0.75f * (2048.0f * SinTable[(WaveBGEmitterHeading[i] + 0x400) & 0xFFF]);
    WaveBGEmitterY[i] = 0.75f * (2048.0f * SinTable[WaveBGEmitterHeading[i] & 0xFFF]);
    RNG_STEP();
    WaveBGEmitterHeading[i] = WaveBGEmitterHeading[i] + (u8)RngState + 0x880;
    RNG_STEP();
    WaveBGEmitterSpeed[i] = (RngState & 7) + 8;
    RNG_STEP();
    WaveBGEmitterWobble[i] = RngState & 7;
    WaveBGEmitterPhase[i] = 0;
}

// TODO: registers and the order of the heading sum and the speed loads differ; the pooled bases match.
void WaveBGUpdateRippleEmitters(s32 count) {
    RippleStreak* streak;
    SplashParticle* particle;
    s32 i;
    s32 gx;
    s32 gy;
    s32 idx;
    f32 t;
    f32 sinPhase;

    if (count > WAVEBG_EMITTER_MAX) {
        count = WAVEBG_EMITTER_MAX;
    }
    if (lbl_80691090 != 0) {
        for (i = 0; i < count; i++) {
            WaveBGResetEmitter(i, count);
        }
    }
    for (i = 0; i < count; i++) {
        WaveBGEmitterPhase[i] += 0x40;
        WaveBGEmitterHeading[i] = WaveBGEmitterSpeed[i] / 2 + WaveBGEmitterHeading[i] - 6;
        WaveBGEmitterX[i] = (f32)WaveBGEmitterX[i] + (f32)WaveBGEmitterSpeed[i] * SinTable[(WaveBGEmitterHeading[i] + 0x400) & 0xFFF];
        WaveBGEmitterY[i] = (f32)WaveBGEmitterY[i] + (f32)WaveBGEmitterSpeed[i] * SinTable[WaveBGEmitterHeading[i] & 0xFFF];
        gx = WaveBGEmitterX[i] >> 4;
        gy = WaveBGEmitterY[i] >> 4;
        if (gx * gx + gy * gy > 0x6400) {
            WaveBGResetEmitter(i, count);
            gx = WaveBGEmitterX[i] >> 4;
            gy = WaveBGEmitterY[i] >> 4;
        }
        sinPhase = SinTable[WaveBGEmitterPhase[i] & 0xFFF];
        gx = (f32)(gx + 0x40) + (f32)WaveBGEmitterWobble[i] * (-sinPhase * SinTable[WaveBGEmitterHeading[i] & 0xFFF]);
        gy = (f32)(gy + 0x30) + (f32)WaveBGEmitterWobble[i] * (sinPhase * SinTable[(WaveBGEmitterHeading[i] + 0x400) & 0xFFF]);
        if (gx > 1 && gx < RIPPLE_GRID_W - 2 && gy > 1 && gy < RIPPLE_GRID_H - 2) {
            WaveBGRippleGrid[gy * RIPPLE_GRID_W + gx].height = 0x800;
            WaveBGRippleGrid[gy * RIPPLE_GRID_W + gx].velocity = 0;
        }
    }
    for (i = 0; i < 32; i++) {
        streak = &WaveBGStreaks[i];
        if (streak->timer >= 0) {
            t = (f32)(streak->duration - streak->timer) / (f32)streak->duration;
            streak->timer--;
            gx = (f32)streak->x0 * (1.0f - t) + (f32)streak->x1 * t;
            gy = (f32)streak->y0 * (1.0f - t) + (f32)streak->y1 * t;
            if (gx > 1 && gx < RIPPLE_GRID_W - 2 && gy > 1 && gy < RIPPLE_GRID_H - 2) {
                WaveBGRippleGrid[gy * RIPPLE_GRID_W + gx].height = streak->height;
                WaveBGRippleGrid[gy * RIPPLE_GRID_W + gx].velocity = 0;
            }
        }
    }
    for (i = 0; i < 256; i++) {
        particle = &WaveBGParticles[i];
        if (particle->timer >= 0) {
            particle->timer--;
            if (particle->timer == 4) {
                gx = 0.5f + (f32)(particle->x1 << 7) / 640.0f;
                gy = 0.5f + (f32)(particle->y1 * RIPPLE_GRID_H) / 480.0f;
                if (gx > 1 && gx < RIPPLE_GRID_W - 2 && gy > 1 && gy < RIPPLE_GRID_H - 2) {
                    idx = gy * RIPPLE_GRID_W + gx;
                    WaveBGRippleGrid[idx].height = particle->peak;
                    WaveBGRippleGrid[(gy + 1) * RIPPLE_GRID_W + gx].height = particle->peak;
                    WaveBGRippleGrid[(gy - 1) * RIPPLE_GRID_W + gx].height = particle->peak;
                    WaveBGRippleGrid[idx - 1].height = particle->peak;
                    WaveBGRippleGrid[idx + 1].height = particle->peak;
                    WaveBGRippleGrid[idx].velocity = 0;
                    WaveBGRippleGrid[(gy + 1) * RIPPLE_GRID_W + gx].velocity = 0;
                    WaveBGRippleGrid[(gy - 1) * RIPPLE_GRID_W + gx].velocity = 0;
                    WaveBGRippleGrid[idx - 1].velocity = 0;
                    WaveBGRippleGrid[idx + 1].velocity = 0;
                }
            }
        }
    }
}

void WaveBGSpawnRandomDrops(s32 interval, s32 amplitude) {
    s32 i;
    s32 x;
    s32 y;
    s32 idx;
    s32 half;
    s16 height;

    if (amplitude < -0x80) {
        amplitude = -0x80;
    } else if (amplitude > 0x80) {
        amplitude = 0x80;
    }
    if (interval > 0) {
        if (WaveBGFrameCounter % interval == 0) {
            RNG_STEP();
            x = RngState % 125 + 1;
            RNG_STEP();
            y = RngState % 93 + 1;
            RNG_STEP();
            half = amplitude / 2;
            height = (half + RngState % half) << 6;
            idx = (y << 7) + x;
            WaveBGRippleGrid[idx].height = WaveBGRippleGrid[idx + 1].height = WaveBGRippleGrid[idx + RIPPLE_GRID_W].height = WaveBGRippleGrid[idx + RIPPLE_GRID_W + 1].height = height;
            WaveBGRippleGrid[idx].velocity = WaveBGRippleGrid[idx + 1].velocity = WaveBGRippleGrid[idx + RIPPLE_GRID_W].velocity = WaveBGRippleGrid[idx + RIPPLE_GRID_W + 1].velocity = 0;
        }
    } else {
        half = amplitude / 2;
        for (i = interval; i < 0; i++) {
            RNG_STEP();
            x = RngState % 125 + 1;
            RNG_STEP();
            y = RngState % 93 + 1;
            RNG_STEP();
            height = (half + RngState % half) << 6;
            idx = (y << 7) + x;
            WaveBGRippleGrid[idx].height = WaveBGRippleGrid[idx + 1].height = WaveBGRippleGrid[idx + RIPPLE_GRID_W].height = WaveBGRippleGrid[idx + RIPPLE_GRID_W + 1].height = height;
            WaveBGRippleGrid[idx].velocity = WaveBGRippleGrid[idx + 1].velocity = WaveBGRippleGrid[idx + RIPPLE_GRID_W].velocity = WaveBGRippleGrid[idx + RIPPLE_GRID_W + 1].velocity = 0;
        }
    }
}

// TODO: the damping loops are not unrolled by 9 and 7 as in the original (the trip count of 126 is not folded), which suggests another loop shape; the neighbour passes differ in registers.
void WaveBGSimulateRippleGrid(void) {
    WaveCell* cell;
    s32 x;
    s32 y;
    WaveCell* a;
    WaveCell* b;
    s32 spread;
    s32 average;

    // Neighbouring cells pull on each other's velocity, first down the columns...
    for (x = 1; x < RIPPLE_GRID_W - 1; x++) {
        a = &WaveBGRippleGrid[x];
        b = a + RIPPLE_GRID_W;
        for (y = 1; y < RIPPLE_GRID_H; y++) {
            spread = (b->height - a->height) >> 5;
            average = (b->height + a->height) >> 9;
            a->velocity += spread - average;
            b->velocity -= spread + average;
            a = b;
            b += RIPPLE_GRID_W;
        }
    }
    // ...then along the rows.
    for (y = 1; y < RIPPLE_GRID_H - 1; y++) {
        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];
        b = a + 1;
        for (x = 1; x < RIPPLE_GRID_W; x++) {
            spread = (b->height - a->height) >> 5;
            average = (b->height + a->height) >> 9;
            a->velocity += spread - average;
            b->velocity -= spread + average;
            a = b;
            b++;
        }
    }
    if (lbl_806910B2 == 5 || lbl_806910B2 == 14 || lbl_806910B2 == 2 || (u16)(lbl_806910B2 - 7) <= 3) {
        cell = &WaveBGRippleGrid[RIPPLE_GRID_W + 1];
        for (y = 1; y < RIPPLE_GRID_H - 1; y++) {
            for (x = 0; x < RIPPLE_GRID_W - 2; x++) {
                cell->height += cell->velocity;
                cell->velocity -= cell->velocity >> 7;
                cell++;
            }
            cell += 2;
        }
        return;
    }
    cell = &WaveBGRippleGrid[RIPPLE_GRID_W + 1];
    for (y = 1; y < RIPPLE_GRID_H - 1; y++) {
        for (x = 0; x < RIPPLE_GRID_W - 2; x++) {
            cell->height += cell->velocity;
            cell->velocity -= cell->velocity >> 7;
            cell->height -= cell->height >> 6;
            cell++;
        }
        cell += 2;
    }
}

// TODO: the brush clamps are scheduled in another order (the original stores the X lower bound before
// WaveBGBrushY -= dy), and the frame is 8 bytes too small.
void WaveBGUpdateTitleScreen(void) {
    s32 step;
    s32 dy;
    s32 level;
    s32 depth;
    s32 amplitude;
    s32 x;
    s32 y;
    s32 row0;
    s32 row1;
    f32 fx;
    f32 fy;
    f32 dome;
    s16 height;

    if (lbl_806910B2 == 0 && WaveBGFrameCounter > 480) {
        WaveBGStateFlags |= 1;
    }
    if ((PadStatus[0].button & (PAD_BUTTON_A | PAD_BUTTON_START)) && lbl_80691100 == 0 && WaveBGFrameCounter > 32 &&
        WaveBGFadeAlpha >= 0xFF && ((WaveBGStateFlags & 1) || lbl_806910B2 == 0)) {
        PlaySfx(0xE0, 0x7F, 0x40);
        lbl_80691100 = 1;
        LoadCardMenuPopupTPL();
        WaveBGFadeAlpha = 0x1FF;
    }
    if (WaveBGFrameCounter <= 32) {
        WaveBGFadeAlpha = (WaveBGFrameCounter * 0xFF) >> 5;
        if (WaveBGFrameCounter == 32) {
            WaveBGFadeAlpha = 0x5460;
        }
    } else if (lbl_80691100 != 0) {
        WaveBGFadeAlpha -= 8;
        if (WaveBGFadeAlpha < -8) {
            NextGameState = 3;
            lbl_80691102 = 0;
        }
    } else {
        WaveBGFadeAlpha -= 8;
        if (WaveBGFadeAlpha < 0xFF) {
            FadeOutMusic(WaveBGFadeAlpha / 8 - 1);
        }
        if (WaveBGFadeAlpha < -8) {
            NextGameState = 1;
            lbl_806910CE ^= 1;
            lbl_80691102 = 0;
        }
    }
    WaveBGSpawnSweepingWaveFront(-0x10E);
    if (lbl_80691090 != 0 || WaveBGFrameCounter > 60) {
        WaveBGUpdateRippleEmitters(5);
    }
    WaveBGSpawnRandomDrops(4, 0x3F);
    WaveBGSimulateRippleGrid();
    if (WaveBGFrameCounter <= 180) {
        lbl_806910CC = -0x10;
    } else if (WaveBGFrameCounter <= 240) {
        lbl_806910CC = ((WaveBGFrameCounter - 180) * 0x10) / 60 - 0x10;
    } else if (WaveBGFrameCounter >= 480) {
        lbl_806910CC = 0x10;
    } else if (WaveBGFrameCounter >= 390) {
        lbl_806910CC = ((WaveBGFrameCounter - 390) * 0x10) / 90;
    } else {
        lbl_806910CC = 0;
    }
    if (!(WaveBGStateFlags & 1)) {
        return;
    }

    // Z toggles the brush between a wide dome and a narrow one.
    if ((PadStatus[0].button & PAD_TRIGGER_Z) && !(WaveBGStateFlags & 4)) {
        WaveBGStateFlags ^= 2;
        WaveBGStateFlags |= 4;
    }
    level = (WaveBGStateFlags >> 8) & 0xFF;
    if (WaveBGStateFlags & 2) {
        step = 0x20;
    } else {
        step = -0x20;
    }
    level += step;
    level = 0xFF - MAX_ZERO(0xFF - MAX_ZERO(level));
    WaveBGStateFlags = (WaveBGStateFlags & 0xFFFF00FF) | (level << 8);
    if (level == 0 || level == 0xFF) {
        WaveBGStateFlags &= ~4;
    }
    WaveBGBrushHalfWidth = ((0xFF - level) * 12 + level * 7) / 255;
    WaveBGBrushHalfHeight = ((0xFF - level) * 4 + level * 7) / 255;

    if (PadStatus[0].stickX < 0) {
        step = -1;
    } else if (PadStatus[0].stickX > 0) {
        step = 1;
    } else {
        step = 0;
    }
    WaveBGBrushXOrProgScanChoice += step;
    if (PadStatus[0].stickY < 0) {
        dy = -1;
    } else if (PadStatus[0].stickY > 0) {
        dy = 1;
    } else {
        dy = 0;
    }
    WaveBGBrushXOrProgScanChoice =
        (WaveBGBrushHalfWidth + 1) + MAX_ZERO(WaveBGBrushXOrProgScanChoice - (WaveBGBrushHalfWidth + 1));
    WaveBGBrushY -= dy;
    WaveBGBrushY = (WaveBGBrushHalfHeight + 1) + MAX_ZERO(WaveBGBrushY - (WaveBGBrushHalfHeight + 1));
    WaveBGBrushXOrProgScanChoice = (RIPPLE_GRID_W - 2 - WaveBGBrushHalfWidth) -
                                   MAX_ZERO((RIPPLE_GRID_W - 2 - WaveBGBrushHalfWidth) - WaveBGBrushXOrProgScanChoice);
    WaveBGBrushY = (RIPPLE_GRID_H - 2 - WaveBGBrushHalfHeight) -
                   MAX_ZERO((RIPPLE_GRID_H - 2 - WaveBGBrushHalfHeight) - WaveBGBrushY);

    depth = (WaveBGStateFlags >> 16) & 0xFF;
    if (PadStatus[0].substickX < 0) {
        step = -8;
    } else if (PadStatus[0].substickX > 0) {
        step = 8;
    } else {
        step = 0;
    }
    depth += step;
    depth = 0x20 + MAX_ZERO(depth - 0x20);
    depth = 0xE0 - MAX_ZERO(0xE0 - depth);
    WaveBGStateFlags = (WaveBGStateFlags & 0xFF00FFFF) | (depth << 16);

    level = (WaveBGStateFlags >> 8) & 0xFF;
    amplitude = ((depth - 0x80) * level +
                 (0xFF - level) * (20 - ((WaveBGBrushPulse ^ (WaveBGBrushPulse >> 31)) + ((WaveBGBrushPulse >> 31) & 1)))) /
                255;
    if ((WaveBGBrushPulse += lbl_80691100 * 3 + 1) > 17) {
        WaveBGBrushPulse = -16;
    }
    for (y = 0; y <= WaveBGBrushHalfHeight + 1; y++) {
        for (x = 0; x <= WaveBGBrushHalfWidth + 1; x++) {
            fx = (f32)x / (WaveBGBrushHalfWidth + 1);
            fy = (f32)y / (WaveBGBrushHalfHeight + 1);
            fx *= fx;
            fy *= fy;
            if (fx + fy > 1.0f) {
                continue;
            }
            dome = sqrtf(1.0f - fx - fy);
            dome = 64.0f * ((f32)((0xFF - (u8)(WaveBGStateFlags >> 8)) / 16) + (f32)amplitude * dome);
            if (lbl_80691100 != 0) {
                dome += (f32)(WaveBGBrushPulse << 7);
            }
            height = dome;
            row0 = WaveBGBrushXOrProgScanChoice + ((WaveBGBrushY - y) << 7);
            row1 = WaveBGBrushXOrProgScanChoice + ((WaveBGBrushY + y) << 7);
            WaveBGRippleGrid[row0 - x].height = height;
            WaveBGRippleGrid[row0 + x].height = height;
            WaveBGRippleGrid[row1 - x].height = height;
            WaveBGRippleGrid[row1 + x].height = height;
            WaveBGRippleGrid[row0 - x].velocity = 0;
            WaveBGRippleGrid[row0 + x].velocity = 0;
            WaveBGRippleGrid[row1 - x].velocity = 0;
            WaveBGRippleGrid[row1 + x].velocity = 0;
        }
    }
}

// TODO: 4 wrong lines: the original computes WaveBGStateFlags & 0xFF00 again for the switch, where ours reuses it.
// A (s32) cast on the flags in either the `if` or the `switch` gives that (0 wrong lines), but nothing explains a cast.
void WaveBGUpdateProgressiveScanPrompt(void) {
    s32 isProgressive;

    WaveBGSpawnSweepingWaveFront(-0x10E);
    if (lbl_80691090 != 0 || WaveBGFrameCounter > 60) {
        WaveBGUpdateRippleEmitters(5);
    }
    WaveBGSpawnRandomDrops(4, 0x3F);
    WaveBGSimulateRippleGrid();
    if (WaveBGFrameCounter <= 180) {
        lbl_806910CC = -0x10;
    } else if (WaveBGFrameCounter <= 240) {
        lbl_806910CC = ((WaveBGFrameCounter - 180) * 0x10) / 60 - 0x10;
    } else if (WaveBGFrameCounter >= 480) {
        lbl_806910CC = 0x10;
    } else if (WaveBGFrameCounter >= 390) {
        lbl_806910CC = ((WaveBGFrameCounter - 390) * 0x10) / 90;
    } else {
        lbl_806910CC = 0;
    }
    if (lbl_80691090 != 0) {
        WaveBGProgScanStickDelay = 0;
        WaveBGBrushXOrProgScanChoice = 0;
        WaveBGFadeAlpha = 0;
    }
    if (lbl_806910B2 == 0) {
        WaveBGStateFlags |= 1;
    }
    if (!(WaveBGStateFlags & 0xFF00) && WaveBGFadeAlpha < 0xFF) {
        WaveBGFadeAlpha += 8;
        if (WaveBGFadeAlpha >= 0xFF) {
            WaveBGFadeAlpha = 0x5460;
            WaveBGStateFlags = (WaveBGStateFlags & 0xFFFF00FF) | 0x100;
        }
    } else {
        WaveBGFadeAlpha -= 8;
        if (WaveBGStateFlags & 1) {
            switch (WaveBGStateFlags & 0xFF00) {
            case 0x100:
                if (WaveBGFadeAlpha < 0xFF) {
                    FadeOutMusic(WaveBGFadeAlpha / 8 - 1);
                    if (WaveBGFadeAlpha < -8) {
                        NextGameState = 1;
                        lbl_806910CE ^= 1;
                        lbl_80691102 = 0;
                        return;
                    }
                } else {
                    if (WaveBGProgScanStickDelay != 0) {
                        if (PadStatus[0].stickX != 0) {
                            WaveBGProgScanStickDelay--;
                        } else {
                            WaveBGProgScanStickDelay = 0;
                        }
                    } else if ((WaveBGBrushXOrProgScanChoice == 0 && PadStatus[0].stickX > 0) ||
                               (WaveBGBrushXOrProgScanChoice == 1 && PadStatus[0].stickX < 0)) {
                        PlaySfx(0xE1, 0x7F, 0x40);
                        WaveBGBrushXOrProgScanChoice ^= 1;
                        WaveBGProgScanStickDelay = 15;
                    }
                    if (PadStatus[0].button & (PAD_BUTTON_A | PAD_BUTTON_START)) {
                        ProgressiveScanPrompt |= 2;
                        if (pRenderMode == &GXNtsc480IntDf) {
                            isProgressive = 0;
                        } else {
                            isProgressive = 1;
                        }
                        if (WaveBGBrushXOrProgScanChoice == 0) {
                            ProgressiveScanPrompt |= 4;
                        }
                        if (((ProgressiveScanPrompt & 4) == 4 && isProgressive == 0) ||
                            ((ProgressiveScanPrompt & 4) == 0 && isProgressive == 1)) {
                            WaveBGSavedMusicIdx = GetPlayingMusicFileIdx();
                            FadeOutMusic(30);
                        }
                        PlaySfx(0xE0, 0x7F, 0x40);
                        WaveBGStateFlags = (WaveBGStateFlags & 0xFFFF00FF) | 0x200;
                        WaveBGFadeAlpha = 0xFF;
                        return;
                    }
                }
                break;
            case 0x200:
                if (WaveBGFadeAlpha < -8) {
                    WaveBGStateFlags = (WaveBGStateFlags & 0xFFFF00FF) | 0x300;
                    NextGameState = 3;
                    lbl_80691102 = 0;
                }
                break;
            }
        }
    }
}

// TODO: the original leaves the first two loops to the back-end unroller (ctr loops unrolled by 3 and 2),
// where ours are unrolled by 8 in the front end. `#pragma opt_unroll_loops off` gives the original's
// loops (905 wrong lines to 200), but the original WaveBGSimulateRippleGrid has front-end unrolled loops,
// so it can't be file-wide. The clamps are scheduled as in WaveBGUpdateTitleScreen.
void WaveBGUpdateWidget(void) {
    s32 x;
    s32 y;
    s32 i;
    s32 dx;
    s32 dy;
    s32 interval;
    s32 angle;
    s32 index;
    s32 centerX;
    s32 centerY;
    s32 row0;
    s32 row1;
    f32 fx;
    f32 fy;
    f32 dome;
    f32 amp;
    s16 height;
    WaveCell* cell;

    if (lbl_80691090 != 0) {
        WaveBGBrushHalfWidth = 6;
        WaveBGBrushXOrProgScanChoice = 0x70;
        WaveBGBrushY = 0x50;
        WaveBGBrushHalfHeight = 6;
        cell = &WaveBGRippleGrid[RIPPLE_GRID_W + 1];
        for (y = 1; y < RIPPLE_GRID_H - 1; y++) {
            amp = SinTable[((y << 12) / RIPPLE_GRID_H * 4) & 0xFFF];
            for (x = 1; x < RIPPLE_GRID_W - 1; x++) {
                cell->height = 512.0f * (amp * SinTable[((x * 0x3000) / RIPPLE_GRID_W +
                                                   (s32)(8192.0f * SinTable[((y << 12) / RIPPLE_GRID_H * 4) & 0xFFF])) &
                                                  0xFFF]);
                cell->velocity = 0;
                cell++;
            }
            cell += 2;
        }
    }
    if (WaveBGFrameCounter <= 32) {
        WaveBGFadeAlpha = (WaveBGFrameCounter * 0xFF) >> 5;
    } else if (lbl_80691100 != 0) {
        WaveBGFadeAlpha -= 8;
        if (WaveBGFadeAlpha < -8) {
            lbl_80691102 = 0;
        }
        if (WaveBGFadeAlpha <= 0xFF) {
            FadeOutMusic(WaveBGFadeAlpha / 8 - 1);
        }
    }
    if (WaveBGFrameCounter > lbl_806910D8) {
        interval = lbl_806910D0 + (WaveBGFrameCounter * (lbl_806910D2 - lbl_806910D0)) / 120;
        WaveBGUpdateRippleEmitters(lbl_806910D6);
        WaveBGSpawnRandomDrops(interval, lbl_806910D4);
    }
    if (lbl_806910DC != 0) {
        if (lbl_806910DC < -1) {
            lbl_806910DC++;
        } else if (lbl_806910DC == -1) {
            lbl_806910DC = 0xFF;
        } else {
            lbl_806910DC -= 5;
            if (lbl_806910DC < 0) {
                lbl_806910DC = 0;
            }
        }
    }
    if (lbl_806910DA > 0) {
        WaveBGSpawnSweepingWaveFront(-lbl_806910DA);
    }
    WaveBGSimulateRippleGrid();
    if (lbl_806910B2 == 10) {
        return;
    }

    if (PadStatus[0].stickX < 0) {
        dx = -1;
    } else if (PadStatus[0].stickX > 0) {
        dx = 1;
    } else {
        dx = 0;
    }
    WaveBGBrushXOrProgScanChoice += dx;
    if (PadStatus[0].stickY < 0) {
        dy = -1;
    } else if (PadStatus[0].stickY > 0) {
        dy = 1;
    } else {
        dy = 0;
    }
    WaveBGBrushXOrProgScanChoice =
        (WaveBGBrushHalfWidth + 1) + MAX_ZERO(WaveBGBrushXOrProgScanChoice - (WaveBGBrushHalfWidth + 1));
    WaveBGBrushY -= dy;
    WaveBGBrushY = (WaveBGBrushHalfHeight + 1) + MAX_ZERO(WaveBGBrushY - (WaveBGBrushHalfHeight + 1));
    WaveBGBrushXOrProgScanChoice = (RIPPLE_GRID_W - 2 - WaveBGBrushHalfWidth) -
                                   MAX_ZERO((RIPPLE_GRID_W - 2 - WaveBGBrushHalfWidth) - WaveBGBrushXOrProgScanChoice);
    WaveBGBrushY = (RIPPLE_GRID_H - 2 - WaveBGBrushHalfHeight) -
                   MAX_ZERO((RIPPLE_GRID_H - 2 - WaveBGBrushHalfHeight) - WaveBGBrushY);

    // A spinning ring around the brush.
    lbl_806910F8 = (lbl_806910F8 + 0x80) & 0xFFF;
    centerX = WaveBGBrushXOrProgScanChoice;
    centerY = WaveBGBrushY;
    for (i = 0; i < 512; i++) {
        angle = (i << 12) / 512;
        index = centerX + ((centerY + (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF])) << 7) +
                (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);
        WaveBGRippleGrid[index].height = 2048.0f * SinTable[lbl_806910F8 & 0xFFF];
        WaveBGRippleGrid[index].velocity = 0;
    }

    // A dip inside it.
    for (y = 0; y < WaveBGBrushHalfHeight; y++) {
        row0 = centerX + ((centerY - y) << 7);
        row1 = centerX + ((centerY + y) << 7);
        for (x = 0; x < WaveBGBrushHalfWidth; x++) {
            fx = x / (0.75 * WaveBGBrushHalfWidth);
            fy = y / (0.75 * WaveBGBrushHalfHeight);
            fx *= fx;
            fy *= fy;
            if (fx + fy > 1.0f) {
                continue;
            }
            dome = sqrtf(1.0 - fx - fy);
            height = 64.0f * (-100.0f * dome);
            WaveBGRippleGrid[row0 - x].height = height;
            WaveBGRippleGrid[row0 + x].height = height;
            WaveBGRippleGrid[row1 - x].height = height;
            WaveBGRippleGrid[row1 + x].height = height;
            WaveBGRippleGrid[row0 - x].velocity = 0;
            WaveBGRippleGrid[row0 + x].velocity = 0;
            WaveBGRippleGrid[row1 - x].velocity = 0;
            WaveBGRippleGrid[row1 + x].velocity = 0;
        }
    }
}

void WaveBGUpdateWaves(void) {
    s32 i;
    PAD_STACK(0x10);

    if (lbl_806910B2 == 6 || lbl_806910B2 == 13) {
        WaveBGUpdateRippleEmitters(32);
        WaveBGSpawnRandomDrops(1, 0x10);
    } else {
        WaveBGUpdateRippleEmitters(16);
        WaveBGSpawnRandomDrops(2, 8);
    }
    WaveBGSimulateRippleGrid();
    if (lbl_80691100 != 0) {
        if ((WaveBGFadeAlpha -= 0x10) < -0x10) {
            lbl_80691102 = 0;
        }
    } else if (WaveBGFadeAlpha < 0xFF) {
        WaveBGFadeAlpha += 0x10;
    }
    for (i = 0; i < 4; i++) {
        WaveBGCloudX[i] += 500 / WaveBGCloudW[i];
        if (WaveBGCloudX[i] > 640) {
            RNG_STEP();
            WaveBGCloudW[i] = (RngState % 10) * 11 + 100;
            RNG_STEP();
            WaveBGCloudH[i] = ((RngState % 13 + 4) * WaveBGCloudW[i]) >> 4;
            RNG_STEP();
            WaveBGCloudX[i] = -WaveBGCloudW[i] - RngState % 100;
            RNG_STEP();
            WaveBGCloudY[i] = RngState % (460 - WaveBGCloudH[i]) + 20;
        }
    }
    for (i = 0; i < 25; i++) {
        WaveBGBubbleX[i] += WaveBGBubbleSpeed[i];
        if (WaveBGBubbleX[i] > 640) {
            RNG_STEP();
            WaveBGBubbleSpeed[i] = (RngState & 3) + 3;
            RNG_STEP();
            WaveBGBubbleSize[i] = RngState % 21 + 30;
            WaveBGBubbleSize[i] += WaveBGBubbleSpeed[i] * 2;
            RNG_STEP();
            WaveBGBubbleX[i] = -WaveBGBubbleSize[i];
            WaveBGBubbleY[i] = (i * 400) / 24 + 40;
        }
    }
    if (WaveBGImageFadeTimer > 0) {
        WaveBGImageFadeTimer--;
    }
}

void WaveBGDraw(void) {
    s32 alpha;

    if (lbl_80691102 != 0) {
        switch (lbl_806910B2) {
        case 2:
        case 5:
        case 8:
        case 9:
        case 10:
        case 14:
            WaveBGDrawVariantB();
            break;
        case 3:
        case 4:
        case 6:
        case 13:
            WaveBGDrawVariantC();
            break;
        case 11:
        case 12:
            WaveBGDrawVariantD();
            break;
        default:
            WaveBGDrawVariantA();
            break;
        }
        if (WaveBGFadeAlpha < 0xFF) {
            alpha = 0xFF - MAX_ZERO(WaveBGFadeAlpha);
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
            GXSetTevOp(GX_TEVSTAGE0, GX_PASSCLR);
            GXSetNumTexGens(0);
            GXSetNumTevStages(1);
            GXSetNumChans(1);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
            GXClearVtxDesc();
            GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
            GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
            GXBegin(GX_QUADS, GX_VTXFMT0, 4);
            GXPosition3s16(0, 0, 0);
            GXColor4u8(0, 0, 0, alpha);
            GXPosition3s16(0, 0, 0x1800);
            GXColor4u8(0, 0, 0, alpha);
            GXPosition3s16(0x2000, 0, 0x1800);
            GXColor4u8(0, 0, 0, alpha);
            GXPosition3s16(0x2000, 0, 0);
            GXColor4u8(0, 0, 0, alpha);
        }
        GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
        GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR0A0);
        GXSetTevOrder(GX_TEVSTAGE2, GX_TEXCOORD2, GX_TEXMAP2, GX_COLOR0A0);
        GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
        GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
        GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
        GXSetZCompLoc(GX_TRUE);
    }
}

// TODO: registers only, and the s16 position steps are kept in other registers.
void DrawOceanWaterMeshStrip_800156f8(void) {
    s32 left = WaveBGBrushXOrProgScanChoice - WaveBGBrushHalfWidth;
    s32 right = WaveBGBrushXOrProgScanChoice + (WaveBGBrushHalfWidth + 1);
    s32 bottom = WaveBGBrushY + (WaveBGBrushHalfHeight + 1);
    s32 x;
    s32 y;
    s32 xs;
    s32 ys0;
    s32 top = WaveBGBrushY - WaveBGBrushHalfHeight;
    s32 ys1;
    s32 pulse;
    s32 sign;
    f32 v0;
    f32 v1;
    f32 u;
    GXColor color;

    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR_NULL);
    GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD0, GX_TEXMAP1, GX_COLOR_NULL);
    sign = WaveBGBrushPulse >> 31;
    pulse = (WaveBGBrushPulse ^ sign) + (sign & 1);
    color.r = color.g = color.b = pulse * 15;
    color.a = (255 - (u8)(WaveBGStateFlags >> 8)) * (pulse * 8 + 0x77) / 255;
    GXSetTevColor(GX_TEVREG0, color);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_TEXA);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_CPREV, GX_CC_TEXC, GX_CC_C0, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_TEXA, GX_CA_A0, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetNumTexGens(1);
    GXSetNumTevStages(2);
    GXSetNumChans(0);
    GXLoadTexObj(&lbl_80397B70[0], GX_TEXMAP0);
    GXLoadTexObj(&lbl_80397B70[1], GX_TEXMAP1);
    GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_S16, 14);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    ys0 = top << 6;
    ys1 = ys0 + 0x40;
    for (y = top; y < bottom; y++) {
        v0 = (f32)((y - top) << 14) / (f32)(bottom - top - 1);
        v1 = (f32)((y - top + 1) << 14) / (f32)(bottom - top - 1);
        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, (right - left) * 2);
        xs = left << 6;
        for (x = left; x < right; x++) {
            u = (f32)((x - left) << 14) / (f32)(right - left - 1);
            GXPosition3s16(xs, 0, ys0);
            GXTexCoord2s16(u, v0);
            GXPosition3s16(xs, 0, ys1);
            GXTexCoord2s16(u, v1);
            xs += 0x40;
        }
        ys0 += 0x40;
        ys1 += 0x40;
    }
}

// TODO: far from matching: the original keeps more values in FPRs (10 saved) and nests the clip tests, and the vertex expressions still differ in order.
// The TEV, vertex and mesh logic was read from the m2c draft and the asm, but not yet checked line by line.
void DrawScreenSpaceWaterOverlay(GXTexObj* tex, s32 x, s32 y, s32 width, s32 height, s32 alpha, f32 refraction) {
    s32 left;
    s32 right;
    s32 top;
    s32 bottom;
    s32 gx;
    s32 gy;
    s32 xs;
    s32 ys0;
    s32 ys1;
    s32 sx;
    s32 sy;
    s32 dxA;
    s32 dyA;
    s32 dxB;
    s32 dyB;
    s32 a;
    f32 scale;
    f32 sRefract;
    f32 tRefract;
    f32 s;
    f32 tA;
    f32 tB;
    GXColor color;
    WaveCell* cell;

    left = MAX_ZERO((x << 7) / 640);
    top = MAX_ZERO(y * RIPPLE_GRID_H / 480);
    if (left >= RIPPLE_GRID_W - 1) {
        return;
    }
    if (top >= RIPPLE_GRID_H - 1) {
        return;
    }
    right = left + MAX_ZERO(((x + width) << 7) / 640 + 2 - left);
    right = RIPPLE_GRID_W - MAX_ZERO(RIPPLE_GRID_W - right);
    bottom = top + MAX_ZERO((y + height) * RIPPLE_GRID_H / 480 + 2 - top);
    bottom = RIPPLE_GRID_H - MAX_ZERO(RIPPLE_GRID_H - bottom);
    if (right == left) {
        return;
    }
    if (bottom == top) {
        return;
    }
    scale = (1.0f / 16384) * refraction;
    sRefract = 320.0f * scale / width;
    tRefract = 240.0f * scale / height;
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    color.r = color.g = color.b = color.a = alpha;
    GXSetTevColor(GX_TEVREG0, color);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetTevKColorSel(GX_TEVSTAGE0, GX_TEV_KCSEL_1_4);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_KONST, GX_CC_RASA, GX_CC_TEXC);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_TEXA, GX_CA_A0, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetNumTexGens(1);
    GXSetNumTevStages(1);
    GXSetNumChans(1);
    GXLoadTexObj(tex, GX_TEXMAP0);
    GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_S16, 14);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    if (refraction == 0.0f) {
        ys0 = top << 6;
        ys1 = bottom << 6;
        xs = left << 6;
        sx = right << 6;
        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 4);
        GXPosition3s16(xs, 0, ys0);
        GXColor4u8(255, 255, 255, 0);
        s = 16384.0f * ((640.0f * (f32)left * (1.0f / 128) - (f32)x) / (f32)width);
        tA = 16384.0f * ((480.0f * (f32)top / 96.0f - (f32)y) / (f32)height);
        GXTexCoord2s16(s, tA);
        GXPosition3s16(xs, 0, ys1);
        GXColor4u8(255, 255, 255, 0);
        tB = 16384.0f * ((480.0f * (f32)bottom / 96.0f - (f32)y) / (f32)height);
        GXTexCoord2s16(s, tB);
        GXPosition3s16(sx, 0, ys0);
        s = 16384.0f * ((640.0f * (f32)right * (1.0f / 128) - (f32)x) / (f32)width);
        GXColor4u8(255, 255, 255, 0);
        GXTexCoord2s16(s, tA);
        GXPosition3s16(sx, 0, ys1);
        GXColor4u8(255, 255, 255, 0);
        GXTexCoord2s16(s, tB);
        return;
    }
    ys0 = top << 6;
    ys1 = ys0 + 0x40;
    for (gy = top; gy < bottom; gy++) {
        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, (right - left) * 2);
        cell = &WaveBGRippleGrid[gy * RIPPLE_GRID_W + left];
        xs = left << 6;
        for (gx = left; gx < right; gx++) {
            dxA = (cell[-1].height - cell[1].height) >> 1;
            dyA = (cell[-RIPPLE_GRID_W].height - cell[RIPPLE_GRID_W].height) >> 1;
            s = (f32)(gx * 5 - x) / (f32)width;
            a = 255.0f * ((f32)dxA + (f32)dyA) * (1.0f / 1024) - 8.0f;
            a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
            GXPosition3s16(xs, 0, ys0);
            GXColor4u8(255, 255, 255, (f32)a * refraction);
            GXTexCoord2s16(16384.0f * (s - (f32)dxA * sRefract), 16384.0f * ((f32)(gy * 5 - y) / (f32)height - (f32)dyA * tRefract));
            dxB = (cell[RIPPLE_GRID_W - 1].height - cell[RIPPLE_GRID_W + 1].height) >> 1;
            dyB = (cell[0].height - cell[RIPPLE_GRID_W * 2].height) >> 1;
            a = 255.0f * ((f32)dxB + (f32)dyB) * (1.0f / 1024) - 8.0f;
            a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
            GXPosition3s16(xs, 0, ys1);
            GXColor4u8(255, 255, 255, (f32)a * refraction);
            GXTexCoord2s16(16384.0f * (s - (f32)dxB * sRefract), 16384.0f * ((f32)((gy + 1) * 5 - y) / (f32)height - (f32)dyB * tRefract));
            cell++;
            xs += 0x40;
        }
        ys0 += 0x40;
        ys1 += 0x40;
    }
}

// TODO: as DrawScreenSpaceWaterOverlay.
void DrawTexQuadOnWater(GXTexObj* tex, s32 alpha, GXColor tint, f32 x, f32 y, f32 w, f32 h, f32 rippleStrength) {
    s32 left;
    s32 right;
    s32 top;
    s32 bottom;
    s32 gx;
    s32 gy;
    s32 xs;
    s32 ys0;
    s32 ys1;
    s32 sx;
    s32 dxA;
    s32 dyA;
    s32 dxB;
    s32 dyB;
    s32 a;
    f32 scale;
    f32 sRefract;
    f32 tRefract;
    f32 s;
    f32 tA;
    f32 tB;
    GXColor color;
    WaveCell* cell;

    left = MAX_ZERO((s32)(128.0f * x / 640.0f - 1.0f));
    top = MAX_ZERO((s32)(96.0f * y / 480.0f - 1.0f));
    if (left >= RIPPLE_GRID_W - 1) {
        return;
    }
    if (top >= RIPPLE_GRID_H - 1) {
        return;
    }
    right = (s32)(1.0f + (2.0f + 128.0f * (x + w) / 640.0f)) - left;
    right = RIPPLE_GRID_W - (left + MAX_ZERO(right));
    right = RIPPLE_GRID_W - MAX_ZERO(right);
    bottom = (s32)(1.0f + (2.0f + 96.0f * (y + h) / 480.0f)) - top;
    bottom = RIPPLE_GRID_H - (top + MAX_ZERO(bottom));
    bottom = RIPPLE_GRID_H - MAX_ZERO(bottom);
    if (right == left) {
        return;
    }
    if (bottom == top) {
        return;
    }
    scale = (1.0f / 16384) * rippleStrength;
    sRefract = 320.0f * scale / w;
    tRefract = 240.0f * scale / h;
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    color.r = color.g = color.b = color.a = alpha;
    GXSetTevColor(GX_TEVREG0, color);
    GXSetTevColor(GX_TEVREG1, tint);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_TEXC, GX_CC_C1, GX_CC_A1, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevKColorSel(GX_TEVSTAGE1, GX_TEV_KCSEL_1_4);
    GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_ZERO, GX_CC_KONST, GX_CC_RASA, GX_CC_CPREV);
    GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_TEXA, GX_CA_A0, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetNumTexGens(1);
    GXSetNumTevStages(2);
    GXSetNumChans(1);
    GXLoadTexObj(tex, GX_TEXMAP0);
    GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_S16, 14);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    if (rippleStrength == 0.0f) {
        ys0 = top << 6;
        ys1 = bottom << 6;
        xs = left << 6;
        sx = right << 6;
        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 4);
        GXPosition3s16(xs, 0, ys0);
        GXColor4u8(255, 255, 255, 0);
        s = 16384.0f * ((640.0f * (f32)left * (1.0f / 128) - x) / w);
        tA = 16384.0f * ((480.0f * (f32)top / 96.0f - y) / h);
        GXTexCoord2s16(s, tA);
        GXPosition3s16(xs, 0, ys1);
        GXColor4u8(255, 255, 255, 0);
        tB = 16384.0f * ((480.0f * (f32)bottom / 96.0f - y) / h);
        GXTexCoord2s16(s, tB);
        GXPosition3s16(sx, 0, ys0);
        s = 16384.0f * ((640.0f * (f32)right * (1.0f / 128) - x) / w);
        GXColor4u8(255, 255, 255, 0);
        GXTexCoord2s16(s, tA);
        GXPosition3s16(sx, 0, ys1);
        GXColor4u8(255, 255, 255, 0);
        GXTexCoord2s16(s, tB);
        return;
    }
    ys0 = top << 6;
    ys1 = ys0 + 0x40;
    for (gy = top; gy < bottom; gy++) {
        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, (right - left) * 2);
        cell = &WaveBGRippleGrid[gy * RIPPLE_GRID_W + left];
        xs = left << 6;
        for (gx = left; gx < right; gx++) {
            dxA = (cell[-1].height - cell[1].height) >> 1;
            dyA = (cell[-RIPPLE_GRID_W].height - cell[RIPPLE_GRID_W].height) >> 1;
            s = ((f32)(gx * 5) - x) / w;
            a = 255.0f * ((f32)dxA + (f32)dyA) * (1.0f / 1024) - 8.0f;
            a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
            GXPosition3s16(xs, 0, ys0);
            GXColor4u8(255, 255, 255, (f32)a * rippleStrength);
            GXTexCoord2s16(16384.0f * (s - (f32)dxA * sRefract), 16384.0f * (((f32)(gy * 5) - y) / h - (f32)dyA * tRefract));
            dxB = (cell[RIPPLE_GRID_W - 1].height - cell[RIPPLE_GRID_W + 1].height) >> 1;
            dyB = (cell[0].height - cell[RIPPLE_GRID_W * 2].height) >> 1;
            a = 255.0f * ((f32)dxB + (f32)dyB) * (1.0f / 1024) - 8.0f;
            a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
            GXPosition3s16(xs, 0, ys1);
            GXColor4u8(255, 255, 255, (f32)a * rippleStrength);
            GXTexCoord2s16(16384.0f * (s - (f32)dxB * sRefract), 16384.0f * (((f32)((gy + 1) * 5) - y) / h - (f32)dyB * tRefract));
            cell++;
            xs += 0x40;
        }
        ys0 += 0x40;
        ys1 += 0x40;
    }
}

// TODO: as DrawScreenSpaceWaterOverlay.
void DrawTintedWaterEffectPanel_80016de8(GXTexObj* tex, s32 x, s32 y, s32 width, s32 height, s32 alpha, GXColor tint0, GXColor tint1, f32 refraction) {
    s32 left;
    s32 right;
    s32 top;
    s32 bottom;
    s32 gx;
    s32 gy;
    s32 xs;
    s32 ys0;
    s32 ys1;
    s32 dxA;
    s32 dyA;
    s32 dxB;
    s32 dyB;
    s32 a;
    f32 scale;
    f32 sRefract;
    f32 tRefract;
    f32 s;
    GXColor color;
    WaveCell* cell;

    left = MAX_ZERO((x << 7) / 640 - 2);
    top = MAX_ZERO(y * RIPPLE_GRID_H / 480 - 2);
    if (left >= RIPPLE_GRID_W - 1) {
        return;
    }
    if (top >= RIPPLE_GRID_H - 1) {
        return;
    }
    right = left + MAX_ZERO(((x + width) << 7) / 640 + 4 - left);
    right = RIPPLE_GRID_W - MAX_ZERO(RIPPLE_GRID_W - right);
    bottom = top + MAX_ZERO((y + height) * RIPPLE_GRID_H / 480 + 4 - top);
    bottom = RIPPLE_GRID_H - MAX_ZERO(RIPPLE_GRID_H - bottom);
    if (right == left) {
        return;
    }
    if (bottom == top) {
        return;
    }
    scale = (1.0f / 16384) * refraction;
    sRefract = 320.0f * scale / width;
    tRefract = 240.0f * scale / height;
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    color.r = color.g = color.b = color.a = alpha;
    GXSetTevColor(GX_TEVREG0, color);
    GXSetTevColor(GX_TEVREG1, tint0);
    GXSetTevColor(GX_TEVREG2, tint1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_C1, GX_CC_C2, GX_CC_TEXC, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_A1, GX_CA_A2, GX_CA_TEXA, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevKColorSel(GX_TEVSTAGE1, GX_TEV_KCSEL_1_4);
    GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_ZERO, GX_CC_KONST, GX_CC_RASA, GX_CC_CPREV);
    GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_APREV, GX_CA_A0, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetNumTexGens(1);
    GXSetNumTevStages(2);
    GXSetNumChans(1);
    GXLoadTexObj(tex, GX_TEXMAP0);
    GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_S16, 14);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    ys0 = top << 6;
    ys1 = ys0 + 0x40;
    for (gy = top; gy < bottom; gy++) {
        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, (right - left) * 2);
        cell = &WaveBGRippleGrid[gy * RIPPLE_GRID_W + left];
        xs = left << 6;
        for (gx = left; gx < right; gx++) {
            dxA = (cell[-1].height - cell[1].height) >> 1;
            dyA = (cell[-RIPPLE_GRID_W].height - cell[RIPPLE_GRID_W].height) >> 1;
            s = (f32)(gx * 5 - x) / (f32)width;
            a = 255.0f * ((f32)dxA + (f32)dyA) * (1.0f / 1024) - 8.0f;
            a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
            GXPosition3s16(xs, 0, ys0);
            GXColor4u8(255, 255, 255, (f32)a * refraction);
            GXTexCoord2s16(16384.0f * (s - (f32)dxA * sRefract), 16384.0f * ((f32)(gy * 5 - y) / (f32)height - (f32)dyA * tRefract));
            dxB = (cell[RIPPLE_GRID_W - 1].height - cell[RIPPLE_GRID_W + 1].height) >> 1;
            dyB = (cell[0].height - cell[RIPPLE_GRID_W * 2].height) >> 1;
            a = 255.0f * ((f32)dxB + (f32)dyB) * (1.0f / 1024) - 8.0f;
            a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
            GXPosition3s16(xs, 0, ys1);
            GXColor4u8(255, 255, 255, (f32)a * refraction);
            GXTexCoord2s16(16384.0f * (s - (f32)dxB * sRefract), 16384.0f * ((f32)((gy + 1) * 5 - y) / (f32)height - (f32)dyB * tRefract));
            cell++;
            xs += 0x40;
        }
        ys0 += 0x40;
        ys1 += 0x40;
    }
}

// TODO: as DrawScreenSpaceWaterOverlay.
void DrawScreenSpaceWaterTint(GXTexObj* tex, s32 x, s32 y, s32 width, s32 height, s32 alpha, f32 refraction) {
    s32 left;
    s32 right;
    s32 top;
    s32 bottom;
    s32 gx;
    s32 gy;
    s32 xs;
    s32 ys0;
    s32 ys1;
    s32 sx;
    s32 sy;
    s32 dxA;
    s32 dyA;
    s32 dxB;
    s32 dyB;
    s32 a;
    f32 scale;
    f32 sRefract;
    f32 tRefract;
    f32 s;
    f32 tA;
    f32 tB;
    GXColor color;
    WaveCell* cell;

    left = MAX_ZERO((x << 7) / 640);
    top = MAX_ZERO(y * RIPPLE_GRID_H / 480);
    if (left >= RIPPLE_GRID_W - 1) {
        return;
    }
    if (top >= RIPPLE_GRID_H - 1) {
        return;
    }
    right = left + MAX_ZERO(((x + width) << 7) / 640 + 2 - left);
    right = RIPPLE_GRID_W - MAX_ZERO(RIPPLE_GRID_W - right);
    bottom = top + MAX_ZERO((y + height) * RIPPLE_GRID_H / 480 + 2 - top);
    bottom = RIPPLE_GRID_H - MAX_ZERO(RIPPLE_GRID_H - bottom);
    if (right == left) {
        return;
    }
    if (bottom == top) {
        return;
    }
    scale = (1.0f / 16384) * refraction;
    sRefract = 320.0f * scale / width;
    tRefract = 240.0f * scale / height;
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    color.r = color.g = color.b = color.a = alpha;
    GXSetTevColor(GX_TEVREG0, color);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_TEXA, GX_CA_A0, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_ONE, GX_CC_TEXC, GX_CC_APREV, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetNumTexGens(1);
    GXSetNumTevStages(2);
    GXSetNumChans(1);
    GXLoadTexObj(tex, GX_TEXMAP0);
    GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_DSTCLR, GX_BL_ZERO, GX_LO_CLEAR);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_S16, 14);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    if (refraction == 0.0f) {
        ys0 = top << 6;
        ys1 = bottom << 6;
        xs = left << 6;
        sx = right << 6;
        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 4);
        GXPosition3s16(xs, 0, ys0);
        GXColor4u8(255, 255, 255, 0);
        s = 16384.0f * ((640.0f * (f32)left * (1.0f / 128) - (f32)x) / (f32)width);
        tA = 16384.0f * ((480.0f * (f32)top / 96.0f - (f32)y) / (f32)height);
        GXTexCoord2s16(s, tA);
        GXPosition3s16(xs, 0, ys1);
        GXColor4u8(255, 255, 255, 0);
        tB = 16384.0f * ((480.0f * (f32)bottom / 96.0f - (f32)y) / (f32)height);
        GXTexCoord2s16(s, tB);
        GXPosition3s16(sx, 0, ys0);
        s = 16384.0f * ((640.0f * (f32)right * (1.0f / 128) - (f32)x) / (f32)width);
        GXColor4u8(255, 255, 255, 0);
        GXTexCoord2s16(s, tA);
        GXPosition3s16(sx, 0, ys1);
        GXColor4u8(255, 255, 255, 0);
        GXTexCoord2s16(s, tB);
        return;
    }
    ys0 = top << 6;
    ys1 = ys0 + 0x40;
    for (gy = top; gy < bottom; gy++) {
        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, (right - left) * 2);
        cell = &WaveBGRippleGrid[gy * RIPPLE_GRID_W + left];
        xs = left << 6;
        for (gx = left; gx < right; gx++) {
            dxA = (cell[-1].height - cell[1].height) >> 1;
            dyA = (cell[-RIPPLE_GRID_W].height - cell[RIPPLE_GRID_W].height) >> 1;
            s = (f32)(gx * 5 - x) / (f32)width;
            a = 255.0f * ((f32)dxA + (f32)dyA) * (1.0f / 1024) - 8.0f;
            a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
            GXPosition3s16(xs, 0, ys0);
            GXColor4u8(255, 255, 255, (f32)a * refraction);
            GXTexCoord2s16(16384.0f * (s - (f32)dxA * sRefract), 16384.0f * ((f32)(gy * 5 - y) / (f32)height - (f32)dyA * tRefract));
            dxB = (cell[RIPPLE_GRID_W - 1].height - cell[RIPPLE_GRID_W + 1].height) >> 1;
            dyB = (cell[0].height - cell[RIPPLE_GRID_W * 2].height) >> 1;
            a = 255.0f * ((f32)dxB + (f32)dyB) * (1.0f / 1024) - 8.0f;
            a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
            GXPosition3s16(xs, 0, ys1);
            GXColor4u8(255, 255, 255, (f32)a * refraction);
            GXTexCoord2s16(16384.0f * (s - (f32)dxB * sRefract), 16384.0f * ((f32)((gy + 1) * 5 - y) / (f32)height - (f32)dyB * tRefract));
            cell++;
            xs += 0x40;
        }
        ys0 += 0x40;
        ys1 += 0x40;
    }
}

// TODO: as DrawScreenSpaceWaterOverlay; the order of the four GXGetTexObj calls in the texture matrix also differs.
void DrawRippledTileOverlay(f32 rippleStrength, GXTexObj* glyphTex, s32 x, s32 y, s32 width, s32 height, u8 alpha, GXColor tintColor, GXTexObj* baseTex) {
    s32 left;
    s32 right;
    s32 top;
    s32 bottom;
    s32 gx;
    s32 gy;
    s32 xs;
    s32 ys0;
    s32 ys1;
    s32 sx;
    s32 sy;
    s32 dxA;
    s32 dyA;
    s32 dxB;
    s32 dyB;
    s32 a;
    f32 scale;
    f32 sRefract;
    f32 tRefract;
    f32 s;
    f32 tA;
    f32 tB;
    GXColor color;
    WaveCell* cell;
    Mtx texMtx;
    Mtx tmp;

    left = MAX_ZERO((x << 7) / 640 - 1);
    top = MAX_ZERO(y * RIPPLE_GRID_H / 480 - 1);
    if (left >= RIPPLE_GRID_W - 1) {
        return;
    }
    if (top >= RIPPLE_GRID_H - 1) {
        return;
    }
    right = left + MAX_ZERO(((x + width) << 7) / 640 + 3 - left);
    right = RIPPLE_GRID_W - MAX_ZERO(RIPPLE_GRID_W - right);
    bottom = top + MAX_ZERO((y + height) * RIPPLE_GRID_H / 480 + 3 - top);
    bottom = RIPPLE_GRID_H - MAX_ZERO(RIPPLE_GRID_H - bottom);
    if (right == left) {
        return;
    }
    if (bottom == top) {
        return;
    }
    scale = (1.0f / 16384) * rippleStrength;
    sRefract = 320.0f * scale / width;
    tRefract = 240.0f * scale / height;
    MTXScale(tmp, (f32)GXGetTexObjWidth(baseTex) / (f32)GXGetTexObjWidth(glyphTex), (f32)GXGetTexObjHeight(baseTex) / (f32)GXGetTexObjHeight(glyphTex), 1.0f);
    MTXTrans(texMtx, -0.5f, -0.5f, 0.0f);
    PSMTXConcat(tmp, texMtx, texMtx);
    MTXTrans(tmp, 0.5f, 0.5f, 0.0f);
    PSMTXConcat(tmp, texMtx, texMtx);
    GXLoadTexMtxImm(texMtx, GX_TEXMTX0, GX_MTX2x4);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    color.r = color.g = color.b = color.a = alpha;
    GXSetTevColor(GX_TEVREG0, color);
    GXSetTevColor(GX_TEVREG1, tintColor);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE2, GX_TEXCOORD0, GX_TEXMAP_NULL, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE3, GX_TEXCOORD0, GX_TEXMAP_NULL, GX_COLOR0A0);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_TEXA);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_CPREV, GX_CC_TEXC, GX_CC_TEXA, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_APREV);
    GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE2, GX_CC_CPREV, GX_CC_C1, GX_CC_A1, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE2, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_APREV);
    GXSetTevColorOp(GX_TEVSTAGE2, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE2, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevKColorSel(GX_TEVSTAGE3, GX_TEV_KCSEL_1_4);
    GXSetTevColorIn(GX_TEVSTAGE3, GX_CC_ZERO, GX_CC_KONST, GX_CC_RASA, GX_CC_CPREV);
    GXSetTevAlphaIn(GX_TEVSTAGE3, GX_CA_ZERO, GX_CA_APREV, GX_CA_A0, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE3, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE3, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetNumTexGens(2);
    GXSetNumTevStages(4);
    GXSetNumChans(1);
    GXLoadTexObj(baseTex, GX_TEXMAP0);
    GXLoadTexObj(glyphTex, GX_TEXMAP1);
    GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
    GXSetTexCoordGen(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_TEX0, GX_TEXMTX0);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_S16, 14);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    if (rippleStrength == 0.0f) {
        ys0 = top << 6;
        ys1 = bottom << 6;
        xs = left << 6;
        sx = right << 6;
        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 4);
        GXPosition3s16(xs, 0, ys0);
        GXColor4u8(255, 255, 255, 0);
        s = 16384.0f * ((640.0f * (f32)left * (1.0f / 128) - (f32)x) / (f32)width);
        tA = 16384.0f * ((480.0f * (f32)top / 96.0f - (f32)y) / (f32)height);
        GXTexCoord2s16(s, tA);
        GXPosition3s16(xs, 0, ys1);
        GXColor4u8(255, 255, 255, 0);
        tB = 16384.0f * ((480.0f * (f32)bottom / 96.0f - (f32)y) / (f32)height);
        GXTexCoord2s16(s, tB);
        GXPosition3s16(sx, 0, ys0);
        s = 16384.0f * ((640.0f * (f32)right * (1.0f / 128) - (f32)x) / (f32)width);
        GXColor4u8(255, 255, 255, 0);
        GXTexCoord2s16(s, tA);
        GXPosition3s16(sx, 0, ys1);
        GXColor4u8(255, 255, 255, 0);
        GXTexCoord2s16(s, tB);
        return;
    }
    ys0 = top << 6;
    ys1 = ys0 + 0x40;
    for (gy = top; gy < bottom; gy++) {
        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, (right - left) * 2);
        cell = &WaveBGRippleGrid[gy * RIPPLE_GRID_W + left];
        xs = left << 6;
        for (gx = left; gx < right; gx++) {
            dxA = (cell[-1].height - cell[1].height) >> 1;
            dyA = (cell[-RIPPLE_GRID_W].height - cell[RIPPLE_GRID_W].height) >> 1;
            s = (f32)(gx * 5 - x) / (f32)width;
            a = 255.0f * ((f32)dxA + (f32)dyA) * (1.0f / 1024) - 8.0f;
            a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
            GXPosition3s16(xs, 0, ys0);
            GXColor4u8(255, 255, 255, (f32)a * rippleStrength);
            GXTexCoord2s16(16384.0f * (s - (f32)dxA * sRefract), 16384.0f * ((f32)(gy * 5 - y) / (f32)height - (f32)dyA * tRefract));
            dxB = (cell[RIPPLE_GRID_W - 1].height - cell[RIPPLE_GRID_W + 1].height) >> 1;
            dyB = (cell[0].height - cell[RIPPLE_GRID_W * 2].height) >> 1;
            a = 255.0f * ((f32)dxB + (f32)dyB) * (1.0f / 1024) - 8.0f;
            a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
            GXPosition3s16(xs, 0, ys1);
            GXColor4u8(255, 255, 255, (f32)a * rippleStrength);
            GXTexCoord2s16(16384.0f * (s - (f32)dxB * sRefract), 16384.0f * ((f32)((gy + 1) * 5 - y) / (f32)height - (f32)dyB * tRefract));
            cell++;
            xs += 0x40;
        }
        ys0 += 0x40;
        ys1 += 0x40;
    }
}

// TODO: not matching yet: the order of the float math of the two vertices and the registers differ.
void WaveBG_DrawWaterMeshMaybe(void) {
    WaveCell* cell;
    s32 row;
    s32 col;
    s32 x;
    s32 y;
    s32 y1;
    s32 dxA;
    s32 dyA;
    s32 dxB;
    s32 dyB;
    s32 a;
    f32 fx;
    f32 s;
    f32 tA;
    f32 tB;
    f32 wobbleT;

    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_S16, 14);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX1, GX_TEX_ST, GX_S16, 14);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX1, GX_DIRECT);
    y = 0;
    for (row = 0; row < RIPPLE_GRID_H - 1; row++) {
        y1 = y + 0x40;
        cell = &WaveBGRippleGrid[row * RIPPLE_GRID_W];
        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, (RIPPLE_GRID_W + 1) * 2);
        x = 0;
        for (col = 0; col < RIPPLE_GRID_W + 1; col++) {
            fx = (f32)x / 8192.0f;
            dxA = (cell[-1].height - cell[1].height) >> 1;
            dyA = (cell[-RIPPLE_GRID_W].height - cell[RIPPLE_GRID_W].height) >> 1;
            s = fx - (1.0f / 32768) * (f32)dxA;
            tA = (f32)y / 6144.0f - (1.0f / 32768) * (f32)dyA;
            a = 255.0f * ((f32)dxA + (f32)dyA) * (1.0f / 1024) - 8.0f;
            a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
            GXPosition3s16(x, 0, y);
            GXColor4u8(255, 255, 255, a);
            GXTexCoord2s16(16384.0f * s, 16384.0f * tA);
            wobbleT = 0.025f * SinTable[(lbl_80691094[1] + x) & 0xFFF];
            GXTexCoord2s16(16384.0f * (s + 0.04f * SinTable[(lbl_80691094[0] + y) & 0xFFF]), 16384.0f * (tA + wobbleT));
            dxB = (cell[RIPPLE_GRID_W - 1].height - cell[RIPPLE_GRID_W + 1].height) >> 1;
            dyB = (cell[0].height - cell[RIPPLE_GRID_W * 2].height) >> 1;
            s = fx - (1.0f / 32768) * (f32)dxB;
            tB = (f32)y1 / 6144.0f - (1.0f / 32768) * (f32)dyB;
            a = 255.0f * ((f32)dxB + (f32)dyB) * (1.0f / 1024) - 8.0f;
            a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
            GXPosition3s16(x, 0, y1);
            GXColor4u8(255, 255, 255, a);
            GXTexCoord2s16(16384.0f * s, 16384.0f * tB);
            GXTexCoord2s16(16384.0f * (s + 0.04f * SinTable[(lbl_80691094[0] + y1) & 0xFFF]), 16384.0f * (tB + wobbleT));
            cell++;
            x += 0x40;
        }
        y += 0x40;
    }
}

// TODO: the particle loop is shaped differently (see inside), and the int-to-float slots and the stack
// objects are laid out differently (the frame is 0x18 too big).
void WaveBGDrawVariantC(void) {
    Mtx scale;
    Mtx rot;
    GXColor color;
    s32 i;
    s32 fade;
    s32 frame;
    f32 s;
    f32 t;
    f32 x;
    f32 y;
    f32 arc;
    SplashParticle* particle;

    GXSetProjection(lbl_80397A20, GX_PERSPECTIVE);
    GXLoadPosMtxImm(lbl_80397A60, GX_PNMTX0);
    GXSetCurrentMtx(GX_PNMTX0);
    GXSetCullMode(GX_CULL_FRONT);
    GXSetNumIndStages(0);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanCtrl(GX_COLOR1A1, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE2, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE3, GX_TEXCOORD2, GX_TEXMAP1, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE4, GX_TEXCOORD3, GX_TEXMAP1, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE5, GX_TEXCOORD4, GX_TEXMAP1, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE6, GX_TEXCOORD5, GX_TEXMAP1, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE7, GX_TEXCOORD6, GX_TEXMAP2, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE8, GX_TEXCOORD6, GX_TEXMAP3, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE9, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE10, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR0A0);
    for (i = GX_TEVSTAGE0; i < GX_MAX_TEVSTAGE; i++) {
        GXSetTevDirect((GXTevStageID)i);
    }
    fade = (WaveBGImageFadeTimer * 0xFF) / WaveBGImageFadeDuration;
    color.r = color.g = color.b = fade;
    color.a = 128.0f + 127.0f * SinTable[(WaveBGTime[0] * 8) & 0xFFF];
    GXSetTevColor(GX_TEVREG0, color);
    color.r = 0;
    color.g = 0x30;
    color.b = 0x94;
    color.a = 0;
    GXSetTevColor(GX_TEVREG1, color);
    GXSetTevKAlphaSel(GX_TEVSTAGE0, GX_TEV_KASEL_1_4);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_RASA, GX_CA_ONE, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_TEXC, GX_CC_CPREV, GX_CC_A0, GX_CC_APREV);
    GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE2, GX_CC_ZERO, GX_CC_CPREV, GX_CC_CPREV, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE2, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE2, GX_TEV_ADD, GX_TB_ZERO, GX_CS_DIVIDE_2, GX_TRUE, GX_TEVREG2);
    GXSetTevAlphaOp(GX_TEVSTAGE2, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE3, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_C2);
    GXSetTevAlphaIn(GX_TEVSTAGE3, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_TEXA);
    GXSetTevColorOp(GX_TEVSTAGE3, GX_TEV_ADD, GX_TB_ZERO, GX_CS_DIVIDE_2, GX_TRUE, GX_TEVREG2);
    GXSetTevAlphaOp(GX_TEVSTAGE3, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE4, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_C2);
    GXSetTevAlphaIn(GX_TEVSTAGE4, GX_CA_TEXA, GX_CA_ZERO, GX_CA_ZERO, GX_CA_APREV);
    GXSetTevColorOp(GX_TEVSTAGE4, GX_TEV_ADD, GX_TB_ZERO, GX_CS_DIVIDE_2, GX_TRUE, GX_TEVREG2);
    GXSetTevAlphaOp(GX_TEVSTAGE4, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE5, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE5, GX_CA_TEXA, GX_CA_ZERO, GX_CA_ZERO, GX_CA_APREV);
    GXSetTevColorOp(GX_TEVSTAGE5, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE5, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE6, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE6, GX_CA_TEXA, GX_CA_ZERO, GX_CA_ZERO, GX_CA_APREV);
    GXSetTevColorOp(GX_TEVSTAGE6, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE6, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG1);
    GXSetTevKAlphaSel(GX_TEVSTAGE7, GX_TEV_KASEL_1_4);
    GXSetTevColorIn(GX_TEVSTAGE7, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
    GXSetTevAlphaIn(GX_TEVSTAGE7, GX_CA_ZERO, GX_CA_A1, GX_CA_ONE, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE7, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE7, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG1);
    GXSetTevColorIn(GX_TEVSTAGE8, GX_CC_CPREV, GX_CC_TEXC, GX_CC_C0, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE8, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE8, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE8, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE9, GX_CC_ZERO, GX_CC_CPREV, GX_CC_C2, GX_CC_CPREV);
    GXSetTevAlphaIn(GX_TEVSTAGE9, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE9, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE9, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE10, GX_CC_CPREV, GX_CC_C1, GX_CC_A1, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE10, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE10, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE10, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetNumTexGens(7);
    GXSetNumTevStages(11);
    GXSetNumChans(1);
    GXLoadTexObj(&lbl_80397A90[0], GX_TEXMAP0);
    GXLoadTexObj(&lbl_80397A90[1], GX_TEXMAP1);
    GXLoadTexObj(&lbl_80397A90[3], GX_TEXMAP2);
    GXLoadTexObj(&lbl_80397A90[4], GX_TEXMAP3);

    MTXScale(scale, 2.0f, 1.0f, 1.0f);
    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * (360.0f * lbl_8069109C[0] / 16384.0f));
    MTXConcat(rot, scale, rot);
    rot[0][3] = lbl_8069109C[0] / 16384.0f;
    rot[1][3] = WaveBGTime[0] / 16384.0f;
    GXLoadTexMtxImm(rot, GX_TEXMTX0, GX_MTX2x4);
    MTXScale(scale, 8.0f / 3, 2.0f, 1.0f);
    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * (360.0f * lbl_8069109C[1] / 16384.0f));
    MTXConcat(rot, scale, rot);
    rot[0][3] = lbl_8069109C[1] / 16384.0f;
    rot[1][3] = WaveBGTime[1] / 16384.0f;
    GXLoadTexMtxImm(rot, GX_TEXMTX1, GX_MTX2x4);

    // One texture matrix per cloud, mapping the screen onto it.
    for (i = 0; i < 4; i++) {
        s = 640.0f / WaveBGCloudW[i];
        MTXScale(rot, s, s, 1.0f);
        rot[0][3] = s * (-WaveBGCloudX[i] / 640.0f);
        rot[1][3] = s * (-WaveBGCloudY[i] / 480.0f);
        GXLoadTexMtxImm(rot, GX_TEXMTX2 + i * 3, GX_MTX2x4);
    }
    GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX1, GX_TEXMTX0);
    GXSetTexCoordGen(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_TEX1, GX_TEXMTX1);
    GXSetTexCoordGen(GX_TEXCOORD2, GX_TG_MTX2x4, GX_TG_TEX0, GX_TEXMTX2);
    GXSetTexCoordGen(GX_TEXCOORD3, GX_TG_MTX2x4, GX_TG_TEX0, GX_TEXMTX3);
    GXSetTexCoordGen(GX_TEXCOORD4, GX_TG_MTX2x4, GX_TG_TEX0, GX_TEXMTX4);
    GXSetTexCoordGen(GX_TEXCOORD5, GX_TG_MTX2x4, GX_TG_TEX0, GX_TEXMTX5);
    GXSetTexCoordGen(GX_TEXCOORD6, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetZCompLoc(GX_TRUE);
    if (WaveBGFadeAlpha <= 0) {
        return;
    }
    WaveBG_DrawWaterMeshMaybe();
    if (lbl_806910B2 != 11 && lbl_806910B2 != 12) {
        for (i = 0; i < 25; i++) {
            DrawScreenSpaceWaterOverlay(&lbl_80397A90[2], WaveBGBubbleX[i], WaveBGBubbleY[i], WaveBGBubbleSize[i],
                                        WaveBGBubbleSize[i] / 2, WaveBGBubbleSpeed[i] * 13 + 20,
                                        1.5f - WaveBGBubbleSpeed[i] / 6);
        }
    }

    // The splash drops, as point sprites from a 2x2 sheet.
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
    GXSetNumTexGens(1);
    GXSetNumTevStages(1);
    GXSetNumChans(1);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetZCompLoc(GX_TRUE);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_U8, 1);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXLoadTexObj((GXTexObj*)lbl_80399140, GX_TEXMAP0);
    GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
    GXEnableTexOffsets(GX_TEXCOORD0, GX_FALSE, GX_TRUE);
    for (i = 0; i < 256; i++) {
        particle = &WaveBGParticles[i];
        // TODO: the original tests timer >= 0 twice more, and computes t twice (the second time with a
        // timer < 0 case), which looks like an inline helper.
        if (particle->timer >= 0 && particle->timer <= particle->duration) {
            t = 1.0f - (f32)particle->timer / particle->duration;
            x = 8192.0f * (particle->x0 * (1.0f - t) + particle->x1 * t) / 640.0f;
            y = 6144.0f * (particle->y0 * (1.0f - t) + particle->y1 * t) / 480.0f;
            frame = ((particle->duration - particle->timer) * 4) / particle->duration;
            arc = 2.0f * t - 1.0f;
            arc = 1.0f - arc * arc;
            GXSetPointSize((u8)(24.0f + arc * (particle->size * 6)), GX_TO_HALF);
            GXBegin(GX_POINTS, GX_VTXFMT0, 1);
            GXPosition3s16(x, 0, y);
            GXColor4u8(0xFF, 0xFF, 0xFF, 128.0f + 127.0f * arc);
            GXTexCoord2u8(frame & 1, frame >> 1);
        }
    }
    GXEnableTexOffsets(GX_TEXCOORD0, GX_FALSE, GX_FALSE);
}

// TODO: frame-only: every stack object is 4 bytes below the original's (no declaration order fixes it).
void WaveBGDrawVariantD(void) {
    Mtx scale;
    Mtx rot;
    GXColor color;
    s32 i;
    s32 fade;

    GXSetProjection(lbl_80397A20, GX_PERSPECTIVE);
    GXLoadPosMtxImm(lbl_80397A60, GX_PNMTX0);
    GXSetCurrentMtx(GX_PNMTX0);
    GXSetCullMode(GX_CULL_FRONT);
    GXSetNumIndStages(0);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanCtrl(GX_COLOR1A1, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE2, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE3, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE4, GX_TEXCOORD2, GX_TEXMAP1, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE5, GX_TEXCOORD3, GX_TEXMAP2, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE6, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR0A0);
    for (i = GX_TEVSTAGE0; i < GX_MAX_TEVSTAGE; i++) {
        GXSetTevDirect((GXTevStageID)i);
    }
    fade = (WaveBGImageFadeTimer * 0xFF) / WaveBGImageFadeDuration;
    color.r = color.g = color.b = fade;
    color.a = 128.0f + 127.0f * SinTable[(WaveBGTime[0] * 8) & 0xFFF];
    GXSetTevColor(GX_TEVREG0, color);
    GXSetTevKAlphaSel(GX_TEVSTAGE0, GX_TEV_KASEL_1_4);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_RASA, GX_CA_ONE, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_TEXC, GX_CC_CPREV, GX_CC_A0, GX_CC_APREV);
    GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE2, GX_CC_ZERO, GX_CC_CPREV, GX_CC_CPREV, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE2, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE2, GX_TEV_ADD, GX_TB_ZERO, GX_CS_DIVIDE_2, GX_TRUE, GX_TEVREG2);
    GXSetTevAlphaOp(GX_TEVSTAGE2, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevKColorSel(GX_TEVSTAGE3, GX_TEV_KCSEL_1_4);
    GXSetTevColorIn(GX_TEVSTAGE3, GX_CC_ZERO, GX_CC_CPREV, GX_CC_QUARTER, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE3, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE3, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG2);
    GXSetTevAlphaOp(GX_TEVSTAGE3, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE4, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
    GXSetTevAlphaIn(GX_TEVSTAGE4, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE4, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE4, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG1);
    GXSetTevColorIn(GX_TEVSTAGE5, GX_CC_CPREV, GX_CC_TEXC, GX_CC_C0, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE5, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE5, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE5, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE6, GX_CC_ZERO, GX_CC_CPREV, GX_CC_C2, GX_CC_CPREV);
    GXSetTevAlphaIn(GX_TEVSTAGE6, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE6, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE6, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetNumTexGens(4);
    GXSetNumTevStages(7);
    GXSetNumChans(1);
    GXLoadTexObj(&lbl_80397A90[0], GX_TEXMAP0);
    GXLoadTexObj(&lbl_80397A90[3], GX_TEXMAP1);
    GXLoadTexObj(&lbl_80397A90[4], GX_TEXMAP2);

    // Two layers of the same texture, scrolled and turned at their own speeds.
    MTXScale(scale, 2.0f, 1.0f, 1.0f);
    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * (360.0f * lbl_8069109C[0] / 16384.0f));
    MTXConcat(rot, scale, rot);
    rot[0][3] = lbl_8069109C[0] / 16384.0f;
    rot[1][3] = WaveBGTime[0] / 16384.0f;
    GXLoadTexMtxImm(rot, GX_TEXMTX0, GX_MTX2x4);
    MTXScale(scale, 8.0f / 3, 2.0f, 1.0f);
    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * (360.0f * lbl_8069109C[1] / 16384.0f));
    MTXConcat(rot, scale, rot);
    rot[0][3] = lbl_8069109C[1] / 16384.0f;
    rot[1][3] = WaveBGTime[1] / 16384.0f;
    GXLoadTexMtxImm(rot, GX_TEXMTX1, GX_MTX2x4);
    GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX1, GX_TEXMTX0);
    GXSetTexCoordGen(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_TEX1, GX_TEXMTX1);
    GXSetTexCoordGen(GX_TEXCOORD2, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
    GXSetTexCoordGen(GX_TEXCOORD3, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetZCompLoc(GX_TRUE);
    if (WaveBGFadeAlpha > 0) {
        WaveBG_DrawWaterMeshMaybe();
    }
}

// TODO: the order of the raw clip values and the float constant loads differ.
void WaveBG_AddRippleCircle(s32 x, s32 y, s32 radius, s32 strength) {
    s32 left;
    s32 right;
    s32 top;
    s32 bottom;
    s32 gx;
    s32 gy;
    s32 peak;
    f32 dx;
    f32 dy;

    if (strength > 0x80) {
        strength = 0x80;
    } else if (strength < -0x80) {
        strength = -0x80;
    }
    top = (y - radius) * RIPPLE_GRID_H / 480 - 1;
    bottom = (y + radius) * RIPPLE_GRID_H / 480 + 2;
    left = ((x - radius) << 7) / 640 - 1;
    right = ((x + radius) << 7) / 640 + 2;
    left = MAX_ZERO(left) + 1;
    left = 126 - MAX_ZERO(126 - left);
    top = MAX_ZERO(top) + 1;
    top = 94 - MAX_ZERO(94 - top);
    right = left + MAX_ZERO(right - left);
    right = 127 - MAX_ZERO(127 - right);
    bottom = top + MAX_ZERO(bottom - top);
    bottom = 95 - MAX_ZERO(95 - bottom);
    peak = strength << 6;
    for (gy = top; gy < bottom; gy++) {
        for (gx = left; gx < right; gx++) {
            dx = 640.0f * (f32)gx * (1.0f / 128) - (f32)x;
            dy = 480.0f * (f32)gy / 96.0f - (f32)y;
            if (dx * dx + dy * dy > (f32)(radius * radius)) {
                continue;
            }
            if (WaveBGRippleGrid[gy * RIPPLE_GRID_W + gx].height < peak) {
                WaveBGRippleGrid[gy * RIPPLE_GRID_W + gx].height = peak;
            }
            WaveBGRippleGrid[gy * RIPPLE_GRID_W + gx].velocity = 0;
        }
    }
}

void ShakeWaveBGWater(s32 x, s32 y, s32 radius, s32 strength) {
    WaveBG_AddRippleCircle(x, y, radius, strength);
    WaveBG_SpawnSplashParticlesMaybe(x, y, radius, radius * 2, 8, 0x1E, 0x28, strength * 2, 8);
}

// TODO: the order of the raw clip values differs, and registers.
void WaveBG_AddRippleRect(s32 x, s32 y, s32 w, s32 h, s32 strength) {
    s32 left;
    s32 right;
    s32 top;
    s32 bottom;
    s32 gx;
    s32 gy;

    if (strength > 0x80) {
        strength = 0x80;
    } else if (strength < -0x80) {
        strength = -0x80;
    }
    strength <<= 6;
    top = y * RIPPLE_GRID_H / 480 - 1;
    bottom = (y + h) * RIPPLE_GRID_H / 480 + 2;
    left = (x << 7) / 640 - 1;
    right = ((x + w) << 7) / 640 + 2;
    left = MAX_ZERO(left) + 1;
    left = 126 - MAX_ZERO(126 - left);
    top = MAX_ZERO(top) + 1;
    top = 94 - MAX_ZERO(94 - top);
    right = left + MAX_ZERO(right - left);
    right = 127 - MAX_ZERO(127 - right);
    bottom = top + MAX_ZERO(bottom - top);
    bottom = 95 - MAX_ZERO(95 - bottom);
    for (gy = top; gy < bottom; gy++) {
        for (gx = left; gx < right; gx++) {
            WaveBGRippleGrid[gy * RIPPLE_GRID_W + gx].height = strength;
            WaveBGRippleGrid[gy * RIPPLE_GRID_W + gx].velocity = 0;
        }
    }
}

// TODO: registers only (strength, maskTex and texData sit in other callee-saved registers).
void WaveBG_AddRippleFromTexture(s32 x, s32 y, s32 width, s32 height, s32 strength, GXTexObj* maskTex) {
    s32 texWidth;
    s32 gy;
    s32 leftRaw;
    s32 topRaw;
    u8 mask;
    s32 gx;
    s32 left;
    s32 maskSpanX;
    s32 bottom;
    u8* texData;
    s32 texHeight;
    s32 bottomRaw;
    s32 right;
    s32 maskSpanY;
    s32 rightRaw;
    s32 top;

    if (strength > 0x80) {
        strength = 0x80;
    } else if (strength < -0x80) {
        strength = -0x80;
    }
    leftRaw = (x << 7) / 640;
    topRaw = y * RIPPLE_GRID_H / 480;
    rightRaw = ((x + width) << 7) / 640 + 2;
    bottomRaw = (y + height) * RIPPLE_GRID_H / 480 + 2;
    left = MAX_ZERO(leftRaw - 1) + 1;
    left = 126 - MAX_ZERO(126 - left);
    top = MAX_ZERO(topRaw - 1) + 1;
    top = 94 - MAX_ZERO(94 - top);
    right = left + MAX_ZERO(rightRaw - left);
    right = 127 - MAX_ZERO(127 - right);
    bottom = top + MAX_ZERO(bottomRaw - top);
    bottom = 95 - MAX_ZERO(95 - bottom);
    maskSpanX = rightRaw - leftRaw - 1;
    maskSpanY = bottomRaw - topRaw - 1;
    strength <<= 6;
    texData = OSPhysicalToCached((u32)GXGetTexObjData(maskTex));
    texWidth = GXGetTexObjWidth(maskTex);
    texHeight = GXGetTexObjHeight(maskTex);
    texWidth = (texWidth + 7) & ~7;
    for (gy = top; gy < bottom; gy++) {
        for (gx = left; gx < right; gx++) {
            mask = texData[texWidth * (gx - leftRaw) / maskSpanX + texHeight * (gy - topRaw) / maskSpanY * texWidth];
            if (mask != 0) {
                WaveBGRippleGrid[gy * RIPPLE_GRID_W + gx].height = strength * mask >> 8;
                WaveBGRippleGrid[gy * RIPPLE_GRID_W + gx].velocity = 0;
            }
        }
    }
}

// TODO: the frame is 8 bytes too small, and the original stores variant as extrwi 20 bits (a mask we don't know the source of).
void WaveBG_SpawnSplashParticlesMaybe(s32 x, s32 y, s32 innerRadius, s32 outerRadius, s32 count, s32 sizeMin, s32 sizeMax, s32 amplitude, s32 life) {
    SplashParticle* particle;
    s32 i = 0;
    s32 spawned = 0;
    s32 angleAccum = 0;
    s32 total;
    s32 angle;
    s32 inner;
    s32 outer;
    f32 spread;
    u32 randA;
    u32 randB;

    particle = &WaveBGParticles[i];
    RNG_STEP();
    spread = 0.25f * (f32)(outerRadius - innerRadius);
    total = count * ((RngState & 0x3F) + 0xC0) / 255;
    for (; i < 256 && spawned < total; i++, particle++) {
        if (particle->timer < 0) {
            angle = angleAccum / total;
            RNG_STEP();
            randA = RngState;
            RNG_STEP();
            randB = RngState;
            RNG_STEP();
            particle->variant = (angle + ((RngState & 0xFF) << 12) / 255 / total) >> 9;
            inner = (f32)innerRadius + (f32)(randA & 0xFF) * spread / 255.0f;
            particle->variant &= 7;
            outer = (f32)outerRadius - (f32)(randB & 0xFF) * spread / 255.0f;
            particle->x0 = (f32)x + (f32)inner * SinTable[(angle + (((RngState & 0xFF) << 12) / 255 / total + 0x400)) & 0xFFF];
            particle->y0 = (f32)y + (f32)inner * SinTable[(angle + ((RngState & 0xFF) << 12) / 255 / total) & 0xFFF];
            particle->x1 = (f32)x + (f32)outer * SinTable[(angle + (((RngState & 0xFF) << 12) / 255 / total + 0x400)) & 0xFFF];
            particle->y1 = (f32)y + (f32)outer * SinTable[(angle + ((RngState & 0xFF) << 12) / 255 / total) & 0xFFF];
            angleAccum += 0x1000;
            spawned++;
            RNG_STEP();
            particle->timer = particle->duration = life * ((RngState & 0x3F) + 0xC0) / 255;
            RNG_STEP();
            particle->size = sizeMin + (RngState & 0xFF) * (sizeMax - sizeMin) / 255;
            particle->peak = particle->size * (amplitude << 6) / sizeMax;
        }
    }
}

void WaveBGCrossfadeBGImage(GXTexObj* tex, s32 duration) {
    if (duration < 1) {
        duration = 1;
    }
    WaveBGImageFadeDuration = duration;
    WaveBGImageFadeTimer = duration;
    lbl_80397A90[4] = lbl_80397A90[3];
    if (tex != NULL) {
        lbl_80397A90[3] = *tex;
    } else {
        TEXGetGXTexObjFromPalette(lbl_8069108C, &lbl_80397A90[3], 3);
    }
}

void SetupWaveBGPerspective(void) {
    GXSetProjection(lbl_80397A20, GX_PERSPECTIVE);
    GXLoadPosMtxImm(lbl_80397A60, GX_PNMTX0);
}

// TODO: registers only: the alpha and the texture width are in each other's registers.
void WaveBGEnd(void) {
    s32 width;
    s32 alpha;
    GXRenderModeObj* prevMode;
    s32 modeChanged;
    s32 i;
    s32 fade;
    s32 state;
    GXTexObj tex;

    if ((lbl_806910B2 == 0 || lbl_806910B2 == -1) && (ProgressiveScanPrompt & 3) == 3) {
        prevMode = pRenderMode;
        ProgressiveScanPrompt &= ~1;
        modeChanged = 0;
        if (ProgressiveScanPrompt & 4) {
            if (OSGetProgressiveMode() != 1) {
                modeChanged = 1;
            }
            OSSetProgressiveMode(1);
            pRenderMode = &GXNtsc480Prog;
        } else {
            if (OSGetProgressiveMode() == 1) {
                modeChanged = 1;
            }
            OSSetProgressiveMode(0);
            pRenderMode = &GXNtsc480IntDf;
        }
        VIConfigure(pRenderMode);
        VISetBlack(TRUE);
        VIFlush();
        VIWaitForRetrace();
        VIWaitForRetrace();
        if (pRenderMode != prevMode) {
            for (i = 0; i < 120; i++) {
                VIWaitForRetrace();
            }
        }
        MenuMusicTrackIdMaybe = WaveBGSavedMusicIdx;
        PlayMusicStream(WaveBGSavedMusicIdx, -1, 0, 1);
        VISetBlack(FALSE);
        VIFlush();
        VIWaitForRetrace();
        VIWaitForRetrace();
        while (modeChanged != 0) {
            state = WaveBGStateFlags & 0xFF00;
            if (state == 0x300) {
                WaveBGFadeAlpha += 0x10;
                if (WaveBGFadeAlpha > 0x780) {
                    WaveBGStateFlags = (WaveBGStateFlags & 0xFFFF00FF) | 0x400;
                    WaveBGFadeAlpha = 0xFF;
                }
            } else if (state == 0x400) {
                WaveBGFadeAlpha -= 0x10;
                if (WaveBGFadeAlpha < -0x20) {
                    break;
                }
            }
            fade = 0xFF - MAX_ZERO(WaveBGFadeAlpha);
            alpha = 0xFF - MAX_ZERO(fade);
            BeginFrameGX();
            GXSetProjection(lbl_80397A20, GX_PERSPECTIVE);
            GXLoadPosMtxImm(lbl_80397A60, GX_PNMTX0);
            UpdateMusicStream();
            TEXGetGXTexObjFromPalette(lbl_8069108C, &tex, 15);
            width = GXGetTexObjWidth(&tex);
            DrawScreenSpaceWaterOverlay(&tex, 210, 129, width, GXGetTexObjHeight(&tex), alpha, 0.0f);
            TEXGetGXTexObjFromPalette(lbl_8069108C, &tex, (ProgressiveScanPrompt & 4) ? 14 : 13);
            width = GXGetTexObjWidth(&tex);
            DrawScreenSpaceWaterOverlay(&tex, 207, 211, width, GXGetTexObjHeight(&tex), alpha, 0.0f);
            EndFrameAndPresent();
        }
        VIWaitForRetrace();
        VIWaitForRetrace();
    }
    if (lbl_8069108C != NULL) {
        TEXReleasePalette(&lbl_8069108C);
        lbl_8069108C = NULL;
    }
    if (lbl_806910C4 != NULL) {
        TEXReleasePalette(&lbl_806910C4);
        lbl_806910C4 = NULL;
    }
    lbl_80691102 = 0;
}

u32 RngStateRand(void) {
    RngState = RngState * 0x41C64E6D + 0x3039;
    return RngState;
}
