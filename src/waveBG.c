#include <dolphin.h>
#include <math.h>
#include <charPipeline/texPalette.h>
#include <placeholder.h>
#include <wr/gamestate.h>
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
#define MAX_ZERO(x) (~((x) >> 31) & (x))
#define ABS(x) (((x) ^ ((x) >> 31)) + (((x) >> 31) & 1))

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
static Mtx44 WaveBGProjMtx;
static Mtx WaveBGViewMtx;
static GXTexObj WaveBGTexObjs[7];
static GXTexObj WaveBGStartTexObjs[2]; // the title screen's START, drawn over the brush rectangle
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
static GXTexObj WaveBGDropTexObj;
static Vec WaveBGLightDir;
static s32 WaveBGEmitterX[WAVEBG_EMITTER_MAX];
static s32 WaveBGEmitterY[WAVEBG_EMITTER_MAX];
static s32 WaveBGEmitterHeading[WAVEBG_EMITTER_MAX];
static s32 WaveBGEmitterPhase[WAVEBG_EMITTER_MAX];
static s32 WaveBGEmitterSpeed[WAVEBG_EMITTER_MAX];
static s32 WaveBGEmitterWobble[WAVEBG_EMITTER_MAX];
static u8 lbl_8039976C[0x14];

extern WaveCell* WaveBGRippleGrid;
extern TEXPalettePtr WaveBGTexPalette;
extern s32 WaveBGFirstFrame; // set by WaveBGInit, cleared after the first WaveBGUpdate
extern s32 WaveBGWobblePhase[2]; // the sine phases of the texture coordinates' wobble
extern s32 WaveBGTexAngle[2]; // the angles of two texture matrices, 0x4000 a turn; also their x scroll
extern s32 WaveBGTime[2];
extern s16 WaveBGFrameCounter;
extern s16 WaveBGFadeAlpha;
extern s16 WaveBGSweepFrontPos; // 0 to 0x4000, how far the sweeping wave front has gone
extern s16 WaveBGGameState; // the game state that WaveBGInit set the background up for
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
extern s16 WaveBGFadingOut;
extern s16 WaveBGActive;
extern TEXPalettePtr WaveBGDropTexPalette;
extern s16 WaveBGTitleMaskFade; // -16 is the NST logo's mask, 0 no mask, 16 the Wave Race logo's mask
extern s16 lbl_806910CE;
// The loading screens' wave settings (set by WaveBGInit).
extern s16 WaveBGDropIntervalStart;
extern s16 WaveBGDropIntervalEnd;
extern s16 WaveBGDropAmplitude;
extern s16 WaveBGEmitterCount;
extern s16 WaveBGRippleStartFrame;
extern s16 WaveBGSweepOffset;
extern s16 WaveBGWhiteFadeAlpha; // counts up to -1 first, then 255 and down by 5
extern s32 WaveBGBrushRingPhase;
extern s16 ProgressiveScanPrompt;

extern s32 NextGameState;
extern PADStatus PadStatus[PAD_MAX_CONTROLLERS];
extern GXRenderModeObj* pRenderMode;
extern GXRenderModeObj GXNtsc480IntDf;
extern GXRenderModeObj GXNtsc480Prog;
extern u8 MenuMusicTrackIdMaybe;

u32 OSGetProgressiveMode(void);
void OSSetProgressiveMode(u32 mode);
u32 VIGetDTVStatus(void);

// The water of a race loading screen, per course and weather.
typedef struct WaveBGLoadScreenParams {
    s16 intervalStart; // 0x0, negated
    s16 intervalEnd; // 0x2, negated
    s16 amplitude; // 0x4
    s16 emitterCount; // 0x6
    s16 startFrame; // 0x8
    s16 sweepOffset; // 0xA
    s16 brightness; // 0xC
    s16 fadeTimer; // 0xE, negated
    s16 refraction; // 0x10
    s16 color0[4]; // 0x12
    s16 color1[4]; // 0x1A
    s16 lightDir[3]; // 0x22
} WaveBGLoadScreenParams;

extern WaveBGLoadScreenParams lbl_80251E78[10][21];
extern WaveBGLoadScreenParams lbl_80253F48[4];
extern char LoadingScreenTplPerCourse[10][21][0x18];
extern s16 CourseId;
extern s16 WeatherIndex;
extern s16 CourseDifficulty;
// The ripple grid reuses the race's wake buffer, with a row of margin before it.
extern u8 JetSkiWakeArray[];
extern s16 WaveBGBrightness;
extern f32 WaveBGRefraction;
extern GXColor WaveBGColor0;
extern GXColor WaveBGColor1;
// From intro.tpl: two 4-bit masks per ripple grid cell that calm the ripples over the logos and the copyright,
// the NST logo's in the low nibble and the Wave Race logo's in the high nibble.
extern u8* WaveBGTitleMasks;

void WaveBGInit(void) {
    Vec pos = { 4096.0f, 3072.0f, 3072.0f };
    Vec target = { 4096.0f, 0.0f, 3072.0f };
    Vec up = { 0.0f, 0.0f, -1.0f };
    char path[0x1C];
    GXTexObj texObj;
    DVDFileInfo info;
    WaveBGLoadScreenParams* params;
    char* file;
    s32 length;
    s32 i;
    PAD_STACK(8);

    WaveBGRippleGrid = (WaveCell*)JetSkiWakeArray + RIPPLE_GRID_W;
    memset(WaveBGRippleGrid - RIPPLE_GRID_W, 0, (RIPPLE_GRID_W + 1) * RIPPLE_GRID_H * sizeof(WaveCell));
    MTXPerspective(WaveBGProjMtx, 90.0f, 4.0f / 3, 1536.0f, 6144.0f);
    C_MTXLookAt(WaveBGViewMtx, &pos, &up, &target);
    WaveBGGameState = NextGameState;
    switch (WaveBGGameState) {
    case DEMO_STATE:
    case RACE_STATE:
    case REPLAY_STATE:
    case OPENING_STATE:
    case REWARD_STATE:
    case TUTORIAL_STATE_MAYBE:
        params = &lbl_80251E78[CourseId][WeatherIndex];
        if (WaveBGGameState == TUTORIAL_STATE_MAYBE) {
            sprintf(path, "LoadScr/Crs/Crs00_02.TPL");
            params = &lbl_80253F48[3];
        } else if (WaveBGGameState != REWARD_STATE) {
            sprintf(path, "LoadScr/Crs/%s", LoadingScreenTplPerCourse[CourseId][WeatherIndex]);
        } else {
            if (CourseDifficulty == 0) {
                sprintf(path, "LoadScr/Crs/CrsWin01.TPL");
                params = &lbl_80253F48[0];
            } else if (CourseDifficulty == 1) {
                sprintf(path, "LoadScr/Crs/CrsWin02.TPL");
                params = &lbl_80253F48[1];
            } else if (CourseDifficulty == 2) {
                sprintf(path, "LoadScr/Crs/CrsWin03.TPL");
                params = &lbl_80253F48[2];
            }
        }
        WaveLoadTPL(&WaveBGTexPalette, path);
        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[0], 0);
        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[1], 1);
        WaveBGDropIntervalStart = -params->intervalStart;
        WaveBGDropIntervalEnd = -params->intervalEnd;
        WaveBGDropAmplitude = params->amplitude;
        WaveBGEmitterCount = params->emitterCount;
        WaveBGRippleStartFrame = params->startFrame;
        WaveBGSweepOffset = params->sweepOffset;
        WaveBGBrightness = params->brightness;
        WaveBGWhiteFadeAlpha = -params->fadeTimer;
        WaveBGRefraction = (1.0f / 32768) * params->refraction / 255.0f;
        WaveBGColor0.r = params->color0[0];
        WaveBGColor0.g = params->color0[1];
        WaveBGColor0.b = params->color0[2];
        WaveBGColor0.a = params->color0[3];
        WaveBGColor1.r = params->color1[0];
        WaveBGColor1.g = params->color1[1];
        WaveBGColor1.b = params->color1[2];
        WaveBGColor1.a = params->color1[3];
        WaveBGLightDir.x = params->lightDir[0];
        WaveBGLightDir.y = params->lightDir[1];
        WaveBGLightDir.z = params->lightDir[2];
        VECNormalize(&WaveBGLightDir, &WaveBGLightDir);
        break;
    case MEMORY_CARD_STATE:
    case MENU_STATE:
    case RESULT_STATE:
    case CREDITS_STATE:
    case CREDITS2_STATE:
    case PASSWORD_STATE:
        if (WaveBGGameState == RESULT_STATE) {
            file = "LoadScr/resultBG.tpl";
        } else if (WaveBGGameState == CREDITS_STATE) {
            file = "LoadScr/creditBG.tpl";
        } else if (WaveBGGameState == CREDITS2_STATE) {
            file = "LoadScr/creditBG.tpl";
        } else if (WaveBGGameState == PASSWORD_STATE) {
            file = "LoadScr/resultBG.tpl";
        } else if (WaveBGGameState == MEMORY_CARD_STATE) {
            file = "LoadScr/mcardBG.tpl";
        } else {
            file = "LoadScr/menuBG.tpl";
        }
        WaveLoadTPL(&WaveBGTexPalette, file);
        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[0], 0);
        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[1], 1);
        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[2], 2);
        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[3], 3);
        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[4], 3);
        WaveBGImageFadeTimer = 0;
        WaveBGImageFadeDuration = 1;
        GXInitTexObj(&WaveBGTexObjs[1], GXGetTexObjData(&WaveBGTexObjs[1]), GXGetTexObjWidth(&WaveBGTexObjs[1]), GXGetTexObjHeight(&WaveBGTexObjs[1]),
                     GXGetTexObjFmt(&WaveBGTexObjs[1]), GX_CLAMP, GX_CLAMP, GXGetTexObjMipMap(&WaveBGTexObjs[1]));
        GXInitTexObj(&WaveBGTexObjs[2], GXGetTexObjData(&WaveBGTexObjs[2]), GXGetTexObjWidth(&WaveBGTexObjs[2]), GXGetTexObjHeight(&WaveBGTexObjs[2]),
                     GXGetTexObjFmt(&WaveBGTexObjs[2]), GX_CLAMP, GX_CLAMP, GXGetTexObjMipMap(&WaveBGTexObjs[2]));
        for (i = 0; i < 4; i++) {
            WaveBGCloudW[i] = (RngState % 10) * 11 + 100;
            WaveBGCloudH[i] = (WaveBGCloudW[i] * 3) / 4;
            RNG_STEP();
            WaveBGCloudX[i] = RngState % 640;
            RNG_STEP();
            WaveBGCloudY[i] = RngState % (460 - WaveBGCloudH[i]) + 20;
            RNG_STEP();
        }
        for (i = 0; i < 25; i++) {
            RNG_STEP();
            WaveBGBubbleX[i] = RngState % 640;
            WaveBGBubbleY[i] = (i * 400) / 24 + 40;
            RNG_STEP();
            WaveBGBubbleSize[i] = RngState % 21 + 30;
            RNG_STEP();
            WaveBGBubbleSpeed[i] = (RngState & 3) + 3;
        }
        WaveLoadTPL(&WaveBGDropTexPalette, "LoadScr/wDrop.tpl");
        TEXGetGXTexObjFromPalette(WaveBGDropTexPalette, &WaveBGDropTexObj, 0);
        if (NextGameState == CREDITS_STATE || NextGameState == CREDITS2_STATE || NextGameState == PASSWORD_STATE) {
            WaveBGFadeAlpha = 0;
        } else {
            WaveBGFadeAlpha = 0xFF;
        }
        break;
    case WAVE_STATE:
    case INTRO_MOVIE_STATE:
    case STATE_7:
    default:
        if (VIGetDTVStatus() != 0 && ProgressiveScanPrompt == 0) {
            char* filename = "LoadScr/intro.tpl";

            if (!DVDOpen(filename, &info)) {
                OSReport("WaveBGInit: error, cannot open %s\n", filename);
                OSPanic(__FILE__, 550, "");
            }
            length = info.length;
            if ((WaveBGTexPalette = OSAlloc(length)) == NULL) {
                OSReport("WaveBGInit: error, cannot allocate memory for %s\n", filename);
                OSPanic(__FILE__, 560, "");
            }
            if (!DVDReadAsyncPrio(&info, WaveBGTexPalette, length, 0, NULL, 2)) {
                OSReport("WaveBGInit: error, cannot read from %s\n", filename);
                OSPanic(__FILE__, 567, "");
            }
            // The player can hold B while the intro loads to ask for the progressive scan prompt.
            while (DVDGetCommandBlockStatus(&info.cb) != 0) {
                PollPadsAndMapControllers();
                HandleDiscError();
                BeginFrameGX();
                EndFrameAndPresent();
                if (PadStatus[0].button & PAD_BUTTON_B) {
                    ProgressiveScanPrompt = 1;
                }
            }
            DVDClose(&info);
            UnpackTexPalette(WaveBGTexPalette);
            ProgressiveScanPrompt |= OSGetProgressiveMode() == 1;
        } else {
            WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");
        }
        WaveBGTexPalette->descriptorArray[10].textureHeader->wrapS = GX_CLAMP;
        WaveBGTexPalette->descriptorArray[10].textureHeader->wrapT = GX_CLAMP;
        WaveBGTexPalette->descriptorArray[11].textureHeader->wrapS = GX_CLAMP;
        WaveBGTexPalette->descriptorArray[11].textureHeader->wrapT = GX_CLAMP;
        WaveBGTexPalette->descriptorArray[12].textureHeader->wrapS = GX_CLAMP;
        WaveBGTexPalette->descriptorArray[12].textureHeader->wrapT = GX_CLAMP;
        WaveBGTexPalette->descriptorArray[13].textureHeader->wrapS = GX_CLAMP;
        WaveBGTexPalette->descriptorArray[13].textureHeader->wrapT = GX_CLAMP;
        WaveBGTexPalette->descriptorArray[14].textureHeader->wrapS = GX_CLAMP;
        WaveBGTexPalette->descriptorArray[14].textureHeader->wrapT = GX_CLAMP;
        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[0], 0);
        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[1], 1);
        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[2], 2);
        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[3], 3);
        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[4], 4);
        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[5], 5);
        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[6], 6);
        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGStartTexObjs[0], 7);
        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGStartTexObjs[1], 8);
        GXInitTexObj(&WaveBGTexObjs[1], GXGetTexObjData(&WaveBGTexObjs[1]), GXGetTexObjWidth(&WaveBGTexObjs[1]), GXGetTexObjHeight(&WaveBGTexObjs[1]),
                     GXGetTexObjFmt(&WaveBGTexObjs[1]), GX_REPEAT, GX_CLAMP, GXGetTexObjMipMap(&WaveBGTexObjs[1]));
        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &texObj, 9);
        WaveLinearizeTexData(&texObj);
        WaveBGTitleMasks = OSPhysicalToCached(GXGetTexObjData(&texObj));
        break;
    }
    memset(WaveBGStreaks, -1, sizeof(WaveBGStreaks));
    memset(WaveBGParticles, -1, sizeof(WaveBGParticles));
    WaveBGWobblePhase[0] = 0;
    WaveBGWobblePhase[1] = 0x400;
    WaveBGTexAngle[0] = 0;
    WaveBGTexAngle[1] = 0;
    WaveBGTime[0] = 0;
    WaveBGTime[1] = 0;
    WaveBGFirstFrame = 1;
    WaveBGFrameCounter = 0;
    WaveBGFadingOut = 0;
    WaveBGActive = 1;
    WaveBGBrushXOrProgScanChoice = 0x40;
    WaveBGBrushY = 0x45;
    WaveBGBrushPulse = 0;
    WaveBGBrushHalfWidth = 12;
    WaveBGBrushHalfHeight = 4;
    WaveBGStateFlags = 0;
    if (WaveBGGameState == WAVE_STATE) {
        LoadSoundStateStack(2, 0);
    }
}

void WaveBGUpdate(void) {
    if (WaveBGGameState != MENU_STATE && WaveBGGameState != RESULT_STATE && WaveBGGameState != CREDITS_STATE &&
        WaveBGGameState != CREDITS2_STATE && WaveBGGameState != PASSWORD_STATE && WaveBGGameState != MEMORY_CARD_STATE &&
        WaveBGGameState != WAVE_STATE) {
        PollPadsAndMapControllers();
    }
    WaveBGWobblePhase[0] = (WaveBGWobblePhase[0] + 0x10) & 0xFFF;
    WaveBGWobblePhase[1] = (WaveBGWobblePhase[1] + 0x18) & 0xFFF;
    WaveBGTexAngle[0] = (WaveBGTexAngle[0] + 4) & 0x3FFF;
    WaveBGTime[0] = (WaveBGTime[0] + 2) & 0x3FFF;
    WaveBGTexAngle[1] = (WaveBGTexAngle[1] - 2) & 0x3FFF;
    WaveBGTime[1] = (WaveBGTime[1] - 3) & 0x3FFF;
    WaveBGFrameCounter++;
    switch (WaveBGGameState) {
    case DEMO_STATE:
    case RACE_STATE:
    case STATE_7:
    case REPLAY_STATE:
    case OPENING_STATE:
    case REWARD_STATE:
    case TUTORIAL_STATE_MAYBE:
        WaveBGUpdateLoadingScreen();
        break;
    case MEMORY_CARD_STATE:
    case MENU_STATE:
    case RESULT_STATE:
    case CREDITS_STATE:
    case CREDITS2_STATE:
    case PASSWORD_STATE:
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
    WaveBGFirstFrame = 0;
}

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
        WaveBGSweepFrontPos = 0;
    } else if (t / 0x1800 > 0) {
        WaveBGSweepFrontPos = 0x4000;
    } else {
        WaveBGSweepFrontPos = ((pos >> 4) << 12) / 96;
    }
    for (i = 0; i < 64; i++) {
        RNG_STEP();
        x = RngState % 126 + 1;
        jitter = (64 - i) / 6 + 1;
        RNG_STEP();
        y = (pos >> 4) + RngState % jitter - jitter / 2;
        y += 8.0f * SinTable[((x << 12) / 128 + 0x800) & 0xFFF];
        if (y >= 1 && y < RIPPLE_GRID_H - 1) {
            RNG_STEP();
            WaveBGRippleGrid[(y << 7) + x].height = (RngState & 0x1F) << 6;
            WaveBGRippleGrid[(y << 7) + x].velocity = 0;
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
    WaveBGEmitterHeading[i] += (u8)RngState + 0x880;
    RNG_STEP();
    WaveBGEmitterSpeed[i] = (RngState & 7) + 8;
    RNG_STEP();
    WaveBGEmitterWobble[i] = RngState & 7;
    WaveBGEmitterPhase[i] = 0;
}

void WaveBGUpdateRippleEmitters(s32 count) {
    RippleStreak* streak;
    SplashParticle* particle;
    s32 i;
    int gx;
    int gy;
    f32 t;
    f32 sinPhase;

    if (count > WAVEBG_EMITTER_MAX) {
        count = WAVEBG_EMITTER_MAX;
    }
    if (WaveBGFirstFrame != 0) {
        for (i = 0; i < count; i++) {
            WaveBGResetEmitter(i, count);
        }
    }
    for (i = 0; i < count; i++) {
        WaveBGEmitterPhase[i] += 0x40;
        WaveBGEmitterHeading[i] += WaveBGEmitterSpeed[i] / 2 - 6;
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
        gx += 0x40;
        gy += 0x30;
        gx += (f32)WaveBGEmitterWobble[i] * (-sinPhase * SinTable[WaveBGEmitterHeading[i] & 0xFFF]);
        gy += (f32)WaveBGEmitterWobble[i] * (sinPhase * SinTable[(WaveBGEmitterHeading[i] + 0x400) & 0xFFF]);
        if (gx > 1 && gx < RIPPLE_GRID_W - 2 && gy > 1 && gy < RIPPLE_GRID_H - 2) {
            WaveBGRippleGrid[(gy << 7) + gx].height = 0x800;
            WaveBGRippleGrid[(gy << 7) + gx].velocity = 0;
        }
    }
    for (i = 0; i < 32; i++) {
        streak = &WaveBGStreaks[i];
        if (streak->timer >= 0) {
            t = (f32)(streak->duration - streak->timer) / (f32)streak->duration;
            gx = (f32)streak->x0 * (1.0f - t) + (f32)streak->x1 * t;
            gy = (f32)streak->y0 * (1.0f - t) + (f32)streak->y1 * t;
            streak->timer--;
            if (gx > 1 && gx < RIPPLE_GRID_W - 2 && gy > 1 && gy < RIPPLE_GRID_H - 2) {
                WaveBGRippleGrid[(gy << 7) + gx].height = streak->height;
                WaveBGRippleGrid[(gy << 7) + gx].velocity = 0;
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
                    WaveBGRippleGrid[(gy << 7) + (gx + 1)].height = WaveBGRippleGrid[(gy << 7) + (gx - 1)].height = WaveBGRippleGrid[((gy - 1) << 7) + gx].height = WaveBGRippleGrid[((gy + 1) << 7) + gx].height = WaveBGRippleGrid[(gy << 7) + gx].height = particle->peak;
                    WaveBGRippleGrid[(gy << 7) + (gx + 1)].velocity = WaveBGRippleGrid[(gy << 7) + (gx - 1)].velocity = WaveBGRippleGrid[((gy - 1) << 7) + gx].velocity = WaveBGRippleGrid[((gy + 1) << 7) + gx].velocity = WaveBGRippleGrid[(gy << 7) + gx].velocity = 0;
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

// TODO: 27 wrong lines, registers only, in the row pass: mwcc_explain says the original created the row offset's
// induction value (`i * RIPPLE_GRID_W`) and the inner counter later (its annealing search renumbers those two and one
// unrolled `spread`), so the row counters and one unrolled iteration's temporaries are coloured differently.
// One outer and one inner counter shared by all four nests (i/j) gives 27 where x/y named by axis gave 30: only
// the row pass reusing the column pass's outer counter matters.
// Tried: `WaveBGRippleGrid + i * RIPPLE_GRID_W`, `i << 7`, b from its own index, `b = a + 1` before a, other
// counters or names (worse), `b = &a[1]`, `b += 1`, `a++` for `a = b`, `i <= RIPPLE_GRID_H - 2`, declaration
// orders, spread/average declared once at the top (all worse or the same); rewrite_search and mwcc_whatif find nothing. The PAD_STACK bytes are unexplained: our two slots are the
// iteration counts of the two front-end unrolled passes; stepping `cell` in the body of the last loops makes the front
// end unroll them too, but with other code.
// A named local that propagation empties keeps a slot: `row = y * RIPPLE_GRID_W; a = &WaveBGRippleGrid[row];` and a
// `col = x;` in the column pass fill all 8 bytes with the same instructions, but the row local makes the registers
// worse (30 to 120 masked); width/height locals for the bounds aren't propagated into the loops and change the code;
// locals for the last passes' height and velocity change those loops (79 and more).
void WaveBGSimulateRippleGrid(void) {
    WaveCell* cell;
    s32 i;
    s32 j;
    WaveCell* a;
    WaveCell* b;
    PAD_STACK(8);

    // Neighbouring cells pull on each other's velocity, first down the columns...
    for (i = 1; i < RIPPLE_GRID_W - 1; i++) {
        a = &WaveBGRippleGrid[i];
        b = a + RIPPLE_GRID_W;
        for (j = 1; j < RIPPLE_GRID_H; j++) {
            s32 spread;
            s32 average;

            spread = (b->height - a->height) >> 5;
            average = (b->height + a->height) >> 9;
            a->velocity += spread - average;
            b->velocity -= spread + average;
            a = b;
            b += RIPPLE_GRID_W;
        }
    }
    // ...then along the rows.
    for (i = 1; i < RIPPLE_GRID_H - 1; i++) {
        a = &WaveBGRippleGrid[i * RIPPLE_GRID_W];
        b = a + 1;
        for (j = 1; j < RIPPLE_GRID_W; j++) {
            s32 spread;
            s32 average;

            spread = (b->height - a->height) >> 5;
            average = (b->height + a->height) >> 9;
            a->velocity += spread - average;
            b->velocity -= spread + average;
            a = b;
            b++;
        }
    }
    if (WaveBGGameState == RACE_STATE || WaveBGGameState == TUTORIAL_STATE_MAYBE || WaveBGGameState == DEMO_STATE ||
        (u16)(WaveBGGameState - STATE_7) <= REWARD_STATE - STATE_7) {
        cell = &WaveBGRippleGrid[RIPPLE_GRID_W + 1];
        for (i = 1; i < RIPPLE_GRID_H - 1; i++) {
            for (j = 0; j < RIPPLE_GRID_W - 2; j++, cell++) {
                cell->height += cell->velocity;
                cell->velocity -= cell->velocity >> 7;
            }
            cell += 2;
        }
        return;
    }
    cell = &WaveBGRippleGrid[RIPPLE_GRID_W + 1];
    for (i = 1; i < RIPPLE_GRID_H - 1; i++) {
        for (j = 0; j < RIPPLE_GRID_W - 2; j++, cell++) {
            cell->height += cell->velocity;
            cell->velocity -= cell->velocity >> 7;
            cell->height -= cell->height >> 6;
        }
        cell += 2;
    }
}

// Sets the four cells mirrored around the brush centre and stops them.
// fabricated
static inline void SetBrushCells(s32 x, s32 y, f32 height) {
    s32 row0;
    s32 row1;
    s32 cx;
    s32 cy;

    cx = WaveBGBrushXOrProgScanChoice;
    cy = WaveBGBrushY;
    row0 = cx + (cy - y) * RIPPLE_GRID_W;
    row1 = cx + (cy + y) * RIPPLE_GRID_W;
    WaveBGRippleGrid[x + row1].height = WaveBGRippleGrid[row1 - x].height = WaveBGRippleGrid[x + row0].height = WaveBGRippleGrid[row0 - x].height = height;
    WaveBGRippleGrid[row0 - x].velocity = 0;
    WaveBGRippleGrid[x + row0].velocity = 0;
    WaveBGRippleGrid[row1 - x].velocity = 0;
    WaveBGRippleGrid[x + row1].velocity = 0;
}

void WaveBGUpdateTitleScreen(void) {
    s32 blend;
    s32 step;
    s32 dy;
    s32 level;
    s32 depth;
    s32 amplitude;
    s32 x;
    s32 y;
    f32 fx;
    f32 fy;
    f32 dome;

    if (WaveBGGameState == WAVE_STATE && WaveBGFrameCounter > 480) {
        WaveBGStateFlags |= 1;
    }
    if ((PadStatus[0].button & (PAD_BUTTON_A | PAD_BUTTON_START)) && WaveBGFadingOut == 0 && WaveBGFrameCounter > 32 &&
        WaveBGFadeAlpha >= 0xFF && ((WaveBGStateFlags & 1) || WaveBGGameState == WAVE_STATE)) {
        PlaySfx(0xE0, 0x7F, 0x40);
        WaveBGFadingOut = 1;
        LoadCardMenuPopupTPL();
        WaveBGFadeAlpha = 0x1FF;
    }
    if (WaveBGFrameCounter <= 32) {
        WaveBGFadeAlpha = (WaveBGFrameCounter * 0xFF) >> 5;
        if (WaveBGFrameCounter == 32) {
            WaveBGFadeAlpha = 0x5460;
        }
    } else if (WaveBGFadingOut != 0) {
        WaveBGFadeAlpha -= 8;
        if (WaveBGFadeAlpha < -8) {
            NextGameState = MEMORY_CARD_STATE;
            WaveBGActive = 0;
        }
    } else {
        WaveBGFadeAlpha -= 8;
        if (WaveBGFadeAlpha < 0xFF) {
            FadeOutMusic(WaveBGFadeAlpha / 8 - 1);
        }
        if (WaveBGFadeAlpha < -8) {
            NextGameState = INTRO_MOVIE_STATE;
            lbl_806910CE ^= 1;
            WaveBGActive = 0;
        }
    }
    WaveBGSpawnSweepingWaveFront(-0x10E);
    if (WaveBGFirstFrame != 0 || WaveBGFrameCounter > 60) {
        WaveBGUpdateRippleEmitters(5);
    }
    WaveBGSpawnRandomDrops(4, 0x3F);
    WaveBGSimulateRippleGrid();
    if (WaveBGFrameCounter <= 180) {
        WaveBGTitleMaskFade = -0x10;
    } else if (WaveBGFrameCounter <= 240) {
        WaveBGTitleMaskFade = ((WaveBGFrameCounter - 180) * 0x10) / 60 - 0x10;
    } else if (WaveBGFrameCounter >= 480) {
        WaveBGTitleMaskFade = 0x10;
    } else if (WaveBGFrameCounter >= 390) {
        WaveBGTitleMaskFade = ((WaveBGFrameCounter - 390) * 0x10) / 90;
    } else {
        WaveBGTitleMaskFade = 0;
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
    step = (WaveBGStateFlags & 2) ? 0x20 : -0x20;
    level += step;
    level = 0xFF - MAX_ZERO(0xFF - MAX_ZERO(level));
    WaveBGStateFlags = (WaveBGStateFlags & 0xFFFF00FF) | (level << 8);
    if (level == 0 || level == 0xFF) {
        WaveBGStateFlags &= ~4;
    }
    WaveBGBrushHalfWidth = ((0xFF - level) * 12 + level * 7) / 255;
    WaveBGBrushHalfHeight = ((0xFF - level) * 4 + level * 7) / 255;

    step = PadStatus[0].stickX < 0 ? -1 : PadStatus[0].stickX > 0 ? 1 : 0;
    WaveBGBrushXOrProgScanChoice += step;
    dy = PadStatus[0].stickY < 0 ? -1 : PadStatus[0].stickY > 0 ? 1 : 0;
    WaveBGBrushY -= dy;
    WaveBGBrushXOrProgScanChoice = (WaveBGBrushHalfWidth + 1) + MAX_ZERO(WaveBGBrushXOrProgScanChoice - (WaveBGBrushHalfWidth + 1));
    WaveBGBrushXOrProgScanChoice = (RIPPLE_GRID_W - 2 - WaveBGBrushHalfWidth) - MAX_ZERO((RIPPLE_GRID_W - 2 - WaveBGBrushHalfWidth) - WaveBGBrushXOrProgScanChoice);
    WaveBGBrushY = (WaveBGBrushHalfHeight + 1) + MAX_ZERO(WaveBGBrushY - (WaveBGBrushHalfHeight + 1));
    WaveBGBrushY = (RIPPLE_GRID_H - 2 - WaveBGBrushHalfHeight) - MAX_ZERO((RIPPLE_GRID_H - 2 - WaveBGBrushHalfHeight) - WaveBGBrushY);

    depth = (WaveBGStateFlags >> 16) & 0xFF;
    step = PadStatus[0].substickX < 0 ? -8 : PadStatus[0].substickX > 0 ? 8 : 0;
    depth += step;
    depth = 0x20 + MAX_ZERO(depth - 0x20);
    depth = 0xE0 - MAX_ZERO(0xE0 - depth);
    WaveBGStateFlags = (WaveBGStateFlags & 0xFF00FFFF) | (depth << 16);

    blend = (WaveBGStateFlags >> 8) & 0xFF;
    amplitude = ((depth - 0x80) * blend + (0xFF - blend) * (20 - ABS(WaveBGBrushPulse))) / 255;
    // The step is assigned in its test, like WaveBGUpdateWaves' fade: as two statements MWCC stores the sum
    // and loads it back for the compare.
    if ((WaveBGBrushPulse = WaveBGBrushPulse + 1 + WaveBGFadingOut * 3) > 17) {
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
            if (WaveBGFadingOut != 0) {
                dome += (f32)(WaveBGBrushPulse << 7);
            }
            SetBrushCells(x, y, dome);
        }
    }
}

void WaveBGUpdateProgressiveScanPrompt(void) {
    s32 isProgressive;
    u32 flags;

    WaveBGSpawnSweepingWaveFront(-0x10E);
    if (WaveBGFirstFrame != 0 || WaveBGFrameCounter > 60) {
        WaveBGUpdateRippleEmitters(5);
    }
    WaveBGSpawnRandomDrops(4, 0x3F);
    WaveBGSimulateRippleGrid();
    if (WaveBGFrameCounter <= 180) {
        WaveBGTitleMaskFade = -0x10;
    } else if (WaveBGFrameCounter <= 240) {
        WaveBGTitleMaskFade = ((WaveBGFrameCounter - 180) * 0x10) / 60 - 0x10;
    } else if (WaveBGFrameCounter >= 480) {
        WaveBGTitleMaskFade = 0x10;
    } else if (WaveBGFrameCounter >= 390) {
        WaveBGTitleMaskFade = ((WaveBGFrameCounter - 390) * 0x10) / 90;
    } else {
        WaveBGTitleMaskFade = 0;
    }
    if (WaveBGFirstFrame != 0) {
        WaveBGProgScanStickDelay = 0;
        WaveBGBrushXOrProgScanChoice = 0;
        WaveBGFadeAlpha = 0;
    }
    if (WaveBGGameState == WAVE_STATE) {
        WaveBGStateFlags |= 1;
    }
    flags = WaveBGStateFlags;
    if (!(flags & 0xFF00) && WaveBGFadeAlpha < 0xFF) {
        WaveBGFadeAlpha += 8;
        if (WaveBGFadeAlpha >= 0xFF) {
            WaveBGFadeAlpha = 0x5460;
            WaveBGStateFlags = (WaveBGStateFlags & 0xFFFF00FF) | 0x100;
        }
    } else {
        WaveBGFadeAlpha -= 8;
        if (flags & 1) {
            switch (flags & 0xFF00) {
            case 0x100:
                if (WaveBGFadeAlpha < 0xFF) {
                    FadeOutMusic(WaveBGFadeAlpha / 8 - 1);
                    if (WaveBGFadeAlpha < -8) {
                        NextGameState = INTRO_MOVIE_STATE;
                        lbl_806910CE ^= 1;
                        WaveBGActive = 0;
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
                    NextGameState = MEMORY_CARD_STATE;
                    WaveBGActive = 0;
                }
                break;
            }
        }
    }
}

// TODO: 44 wrong lines, 0 with registers masked.
// The original keeps the ring's x in a saved register (r24, its conversion slot 0x38 above the height's 0x28),
// where ours folds x into the index without the ring loop's `(void)x;`, a dead read like the stripped debug code
// of CpuComputeAimPoint and wrRace (104 wrong lines, 22 masked, without it). `(void)(centerX + x);` works too;
// `x;`, `if (x) {}`, an `if (0)` OSReport, an empty inline stub taking x, `dx = x;` or a dead local don't, and
// neither does reading y or index too. Spelling the velocity store's index in another shape than `index` also
// keeps x, but no one writes the same cell two ways on adjacent lines. Tried without effect (all 104 or worse): a
// height local, a cell pointer, the dome loop's index shape in either store, dx/dy for the ring, index as the row
// only, `x += centerX`, the velocity store first.
// What is left are the registers of the clamps' temps and dy, from the first scheduling pass, whose
// order the second pass hides. mwcc_whatif --greedy stops at 32 (2 masked) after two scheduler picks; no CSE,
// propagation or declaration order helps, nor TitleScreen's ternaries for dx and dy, a ternary for dy alone, the
// other orders of the clamps, or the ring step split in two (30 but an extra store).
// The `index` local is read once, but its slot is in the frame.
// Also tried: the index's other groupings (104 or 127), block-scoped ring locals, x and y in the other order,
// angle written into the SinTable indices; rewrite_search finds nothing.
// mwcc_explain's annealing gives every register when the ring's angle and dy are numbered after the clamps'
// common subexpressions and the ring phase's three values just after the brush loads, as if angle and dy were
// temporaries; no statement order of the brush updates (MAX_ZERO taken as pure), `i * 4096` or `i * 8` for the
// angle, y before x, dy negated or stored later, a local or `%` for the phase does it (44 or worse).
void WaveBGUpdateLoadingScreen(void) {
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
    f32 fx;
    f32 fy;
    f32 dome;
    f32 amp;
    s16 height;
    WaveCell* cell;

    if (WaveBGFirstFrame != 0) {
        cell = &WaveBGRippleGrid[RIPPLE_GRID_W + 1];
        WaveBGBrushXOrProgScanChoice = 0x70;
        WaveBGBrushY = 0x50;
        WaveBGBrushHalfWidth = 6;
        WaveBGBrushHalfHeight = 6;
        for (y = 1; y < RIPPLE_GRID_H - 1; y++) {
            amp = SinTable[((y << 12) / RIPPLE_GRID_H * 4) & 0xFFF];
            for (x = 1; x < RIPPLE_GRID_W - 1; x++) {
                angle = (x * 0x3000) / RIPPLE_GRID_W +
                        (s32)(8192.0f * SinTable[((y << 12) / RIPPLE_GRID_H * 4) & 0xFFF]);
                height = 512.0f * (amp * SinTable[angle & 0xFFF]);
                cell->height = height;
                cell->velocity = 0;
                cell++;
            }
            cell += 2;
        }
    }
    if (WaveBGFrameCounter <= 32) {
        WaveBGFadeAlpha = (WaveBGFrameCounter * 0xFF) >> 5;
    } else if (WaveBGFadingOut != 0) {
        WaveBGFadeAlpha -= 8;
        if (WaveBGFadeAlpha < -8) {
            WaveBGActive = 0;
        }
        if (WaveBGFadeAlpha <= 0xFF) {
            FadeOutMusic(WaveBGFadeAlpha / 8 - 1);
        }
    }
    if (WaveBGFrameCounter > WaveBGRippleStartFrame) {
        interval = WaveBGDropIntervalStart + (WaveBGFrameCounter * (WaveBGDropIntervalEnd - WaveBGDropIntervalStart)) / 120;
        WaveBGUpdateRippleEmitters(WaveBGEmitterCount);
        WaveBGSpawnRandomDrops(interval, WaveBGDropAmplitude);
    }
    if (WaveBGWhiteFadeAlpha != 0) {
        if (WaveBGWhiteFadeAlpha < -1) {
            WaveBGWhiteFadeAlpha++;
        } else if (WaveBGWhiteFadeAlpha == -1) {
            WaveBGWhiteFadeAlpha = 0xFF;
        } else {
            WaveBGWhiteFadeAlpha -= 5;
            if (WaveBGWhiteFadeAlpha < 0) {
                WaveBGWhiteFadeAlpha = 0;
            }
        }
    }
    if (WaveBGSweepOffset > 0) {
        WaveBGSpawnSweepingWaveFront(-WaveBGSweepOffset);
    }
    WaveBGSimulateRippleGrid();
    if (WaveBGGameState == REWARD_STATE) {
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
    WaveBGBrushY -= dy;
    WaveBGBrushXOrProgScanChoice =
        (WaveBGBrushHalfWidth + 1) + MAX_ZERO(WaveBGBrushXOrProgScanChoice - (WaveBGBrushHalfWidth + 1));
    WaveBGBrushXOrProgScanChoice = (RIPPLE_GRID_W - 2 - WaveBGBrushHalfWidth) -
                                   MAX_ZERO((RIPPLE_GRID_W - 2 - WaveBGBrushHalfWidth) - WaveBGBrushXOrProgScanChoice);
    WaveBGBrushRingPhase = (WaveBGBrushRingPhase + 0x80) & 0xFFF;
    WaveBGBrushY = (WaveBGBrushHalfHeight + 1) + MAX_ZERO(WaveBGBrushY - (WaveBGBrushHalfHeight + 1));
    WaveBGBrushY = (RIPPLE_GRID_H - 2 - WaveBGBrushHalfHeight) -
                   MAX_ZERO((RIPPLE_GRID_H - 2 - WaveBGBrushHalfHeight) - WaveBGBrushY);

    // A spinning ring around the brush.
    centerX = WaveBGBrushXOrProgScanChoice;
    centerY = WaveBGBrushY;
    for (i = 0; i < 512; i++) {
        angle = (i << 12) / 512;
        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);
        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);
        index = centerX + ((centerY + y) << 7) + x;
        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];
        WaveBGRippleGrid[index].velocity = 0;
        (void)x; // TODO: a dead read, probably stripped debug code (see above)
    }

    // A dip inside it.
    for (y = 0; y < WaveBGBrushHalfHeight; y++) {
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
            WaveBGRippleGrid[centerX + ((centerY + y) << 7) + x].height =
                WaveBGRippleGrid[centerX + ((centerY + y) << 7) - x].height =
                    WaveBGRippleGrid[centerX + ((centerY - y) << 7) + x].height =
                        WaveBGRippleGrid[centerX + ((centerY - y) << 7) - x].height = height;
            WaveBGRippleGrid[centerX + ((centerY - y) << 7) - x].velocity = 0;
            WaveBGRippleGrid[centerX + ((centerY - y) << 7) + x].velocity = 0;
            WaveBGRippleGrid[centerX + ((centerY + y) << 7) - x].velocity = 0;
            WaveBGRippleGrid[centerX + ((centerY + y) << 7) + x].velocity = 0;
        }
    }
}

void WaveBGUpdateWaves(void) {
    s32 i;
    PAD_STACK(0x10);

    if (WaveBGGameState == RESULT_STATE || WaveBGGameState == PASSWORD_STATE) {
        WaveBGUpdateRippleEmitters(32);
        WaveBGSpawnRandomDrops(1, 0x10);
    } else {
        WaveBGUpdateRippleEmitters(16);
        WaveBGSpawnRandomDrops(2, 8);
    }
    WaveBGSimulateRippleGrid();
    if (WaveBGFadingOut != 0) {
        if ((WaveBGFadeAlpha -= 0x10) < -0x10) {
            WaveBGActive = 0;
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

    if (WaveBGActive != 0) {
        switch (WaveBGGameState) {
        case DEMO_STATE:
        case RACE_STATE:
        case REPLAY_STATE:
        case OPENING_STATE:
        case REWARD_STATE:
        case TUTORIAL_STATE_MAYBE:
            WaveBGDrawVariantB();
            break;
        case MEMORY_CARD_STATE:
        case MENU_STATE:
        case RESULT_STATE:
        case PASSWORD_STATE:
            WaveBGDrawVariantC();
            break;
        case CREDITS_STATE:
        case CREDITS2_STATE:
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

void DrawOceanWaterMeshStrip_800156f8(void) {
    s32 y;
    s32 left;
    s32 top;
    s32 right;
    s32 bottom;
    s32 x;
    s32 xs;
    s32 pulse;
    s32 sign;
    f32 v0;
    f32 v1;
    f32 u;
    GXColor color;

    left = WaveBGBrushXOrProgScanChoice - WaveBGBrushHalfWidth;
    top = WaveBGBrushY - WaveBGBrushHalfHeight;
    right = WaveBGBrushXOrProgScanChoice + WaveBGBrushHalfWidth + 1;
    bottom = WaveBGBrushY + WaveBGBrushHalfHeight + 1;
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
    GXLoadTexObj(&WaveBGStartTexObjs[0], GX_TEXMAP0);
    GXLoadTexObj(&WaveBGStartTexObjs[1], GX_TEXMAP1);
    GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_S16, 14);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    for (y = top; y < bottom; y++) {
        v0 = (f32)((y - top) << 14) / (f32)(bottom - top - 1);
        v1 = (f32)((y - top + 1) << 14) / (f32)(bottom - top - 1);
        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, (right - left) * 2);
        xs = left << 6;
        for (x = left; x < right; x++, xs += 0x40) {
            u = (f32)((x - left) << 14) / (f32)(right - left - 1);
            GXPosition3s16(xs, 0, y << 6);
            GXTexCoord2s16(u, v0);
            GXPosition3s16(xs, 0, (y << 6) + 0x40);
            GXTexCoord2s16(u, v1);
        }
    }
}

void DrawScreenSpaceWaterOverlay(GXTexObj* tex, s32 x, s32 y, s32 width, s32 height, s32 alpha, f32 refraction) {
    GXColor color;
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
    s32 a;
    f32 dxA;
    f32 dyA;
    f32 dxB;
    f32 dyB;
    f32 sRefract;
    f32 tRefract;
    f32 s;
    f32 tA;
    f32 tB;
    WaveCell* row;
    WaveCell* below;
    PAD_STACK(16);

    left = (x << 7) / 640;
    top = y * RIPPLE_GRID_H / 480;
    right = ((x + width) << 7) / 640 + 2;
    bottom = (y + height) * RIPPLE_GRID_H / 480 + 2;
    left = MAX_ZERO(left);
    top = MAX_ZERO(top);
    if (left >= RIPPLE_GRID_W - 1 || top >= RIPPLE_GRID_H - 1) {
        return;
    }
    right = left + MAX_ZERO(right - left);
    right = RIPPLE_GRID_W - MAX_ZERO(RIPPLE_GRID_W - right);
    bottom = top + MAX_ZERO(bottom - top);
    bottom = RIPPLE_GRID_H - MAX_ZERO(RIPPLE_GRID_H - bottom);
    if (right == left || bottom == top) {
        return;
    }
    sRefract = 320.0f * ((1.0f / 16384) * refraction) / width;
    tRefract = 240.0f * ((1.0f / 16384) * refraction) / height;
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
        GXTexCoord2s16(16384.0f * ((640.0f * (f32)left / 128 - (f32)x) / (f32)width), 16384.0f * ((480.0f * (f32)top / 96.0f - (f32)y) / (f32)height));
        GXPosition3s16(xs, 0, ys1);
        GXColor4u8(255, 255, 255, 0);
        GXTexCoord2s16(16384.0f * ((640.0f * (f32)left / 128 - (f32)x) / (f32)width), 16384.0f * ((480.0f * (f32)bottom / 96.0f - (f32)y) / (f32)height));
        GXPosition3s16(sx, 0, ys0);
        GXColor4u8(255, 255, 255, 0);
        GXTexCoord2s16(16384.0f * ((640.0f * (f32)right / 128 - (f32)x) / (f32)width), 16384.0f * ((480.0f * (f32)top / 96.0f - (f32)y) / (f32)height));
        GXPosition3s16(sx, 0, ys1);
        GXColor4u8(255, 255, 255, 0);
        GXTexCoord2s16(16384.0f * ((640.0f * (f32)right / 128 - (f32)x) / (f32)width), 16384.0f * ((480.0f * (f32)bottom / 96.0f - (f32)y) / (f32)height));
        return;
    }
    for (gy = top; gy < bottom; gy++) {
        row = &WaveBGRippleGrid[gy << 7];
        below = row + RIPPLE_GRID_W;
        ys0 = gy << 6;
        ys1 = ys0 + 0x40;
        tA = (f32)(gy * 5 - y) / (f32)height;
        tB = (f32)((gy + 1) * 5 - y) / (f32)height;
        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, (right - left) * 2);
        xs = left << 6;
        for (gx = left; gx < right; gx++, xs += 0x40) {
            s = (f32)(gx * 5 - x) / (f32)width;
            dxA = (row[gx - 1].height - row[gx + 1].height) >> 1;
            dyA = (row[gx - RIPPLE_GRID_W].height - row[gx + RIPPLE_GRID_W].height) >> 1;
            a = 255.0f * (dxA + dyA) / 1024 - 8.0f;
            a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
            a *= refraction;
            GXPosition3s16(xs, 0, ys0);
            GXColor4u8(255, 255, 255, a);
            GXTexCoord2s16(16384.0f * (s - dxA * sRefract), 16384.0f * (tA - dyA * tRefract));
            dxB = (below[gx - 1].height - below[gx + 1].height) >> 1;
            dyB = (below[gx - RIPPLE_GRID_W].height - below[gx + RIPPLE_GRID_W].height) >> 1;
            a = 255.0f * (dxB + dyB) / 1024 - 8.0f;
            a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
            a *= refraction;
            GXPosition3s16(xs, 0, ys1);
            GXColor4u8(255, 255, 255, a);
            GXTexCoord2s16(16384.0f * (s - dxB * sRefract), 16384.0f * (tB - dyB * tRefract));
        }
    }
}

void DrawTexQuadOnWater(GXTexObj* tex, s32 alpha, GXColor tint, f32 x, f32 y, f32 w, f32 h, f32 rippleStrength) {
    GXColor color;
    s32 left;
    s32 top;
    s32 right;
    s32 bottom;
    s32 gx;
    s32 gy;
    s32 ys0;
    s32 ys1;
    s32 xs;
    s32 sx;
    s32 a;
    f32 dxA;
    f32 dyA;
    f32 dxB;
    f32 dyB;
    f32 sRefract;
    f32 tRefract;
    f32 s;
    f32 tA;
    f32 tB;
    WaveCell* row;
    WaveCell* below;
    PAD_STACK(16);

    left = 128.0f * x / 640.0f - 1.0f;
    top = 96.0f * y / 480.0f - 1.0f;
    right = 1.0f + (2.0f + 128.0f * (x + w) / 640.0f);
    bottom = 1.0f + (2.0f + 96.0f * (y + h) / 480.0f);
    left = MAX_ZERO(left);
    top = MAX_ZERO(top);
    if (left >= RIPPLE_GRID_W - 1 || top >= RIPPLE_GRID_H - 1) {
        return;
    }
    right = left + MAX_ZERO(right - left);
    right = RIPPLE_GRID_W - MAX_ZERO(RIPPLE_GRID_W - right);
    bottom = top + MAX_ZERO(bottom - top);
    bottom = RIPPLE_GRID_H - MAX_ZERO(RIPPLE_GRID_H - bottom);
    if (right == left || bottom == top) {
        return;
    }
    sRefract = 320.0f * ((1.0f / 16384) * rippleStrength) / w;
    tRefract = 240.0f * ((1.0f / 16384) * rippleStrength) / h;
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
        GXTexCoord2s16(16384.0f * ((640.0f * (f32)left / 128 - x) / w), 16384.0f * ((480.0f * (f32)top / 96.0f - y) / h));
        GXPosition3s16(xs, 0, ys1);
        GXColor4u8(255, 255, 255, 0);
        GXTexCoord2s16(16384.0f * ((640.0f * (f32)left / 128 - x) / w), 16384.0f * ((480.0f * (f32)bottom / 96.0f - y) / h));
        GXPosition3s16(sx, 0, ys0);
        GXColor4u8(255, 255, 255, 0);
        GXTexCoord2s16(16384.0f * ((640.0f * (f32)right / 128 - x) / w), 16384.0f * ((480.0f * (f32)top / 96.0f - y) / h));
        GXPosition3s16(sx, 0, ys1);
        GXColor4u8(255, 255, 255, 0);
        GXTexCoord2s16(16384.0f * ((640.0f * (f32)right / 128 - x) / w), 16384.0f * ((480.0f * (f32)bottom / 96.0f - y) / h));
        return;
    }
    for (gy = top; gy < bottom; gy++) {
        row = &WaveBGRippleGrid[gy << 7];
        below = row + RIPPLE_GRID_W;
        ys0 = gy << 6;
        ys1 = ys0 + 0x40;
        tA = ((f32)(gy * 5) - y) / h;
        tB = ((f32)((gy + 1) * 5) - y) / h;
        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, (right - left) * 2);
        xs = left << 6;
        for (gx = left; gx < right; gx++, xs += 0x40) {
            s = ((f32)(gx * 5) - x) / w;
            dxA = (row[gx - 1].height - row[gx + 1].height) >> 1;
            dyA = (row[gx - RIPPLE_GRID_W].height - row[gx + RIPPLE_GRID_W].height) >> 1;
            a = 255.0f * (dxA + dyA) / 1024 - 8.0f;
            a = MAX_ZERO(a);
            a = 255 - MAX_ZERO(255 - a);
            a *= rippleStrength;
            GXPosition3s16(xs, 0, ys0);
            GXColor4u8(255, 255, 255, a);
            GXTexCoord2s16(16384.0f * (s - dxA * sRefract), 16384.0f * (tA - dyA * tRefract));
            dxB = (below[gx - 1].height - below[gx + 1].height) >> 1;
            dyB = (below[gx - RIPPLE_GRID_W].height - below[gx + RIPPLE_GRID_W].height) >> 1;
            a = 255.0f * (dxB + dyB) / 1024 - 8.0f;
            a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
            a *= rippleStrength;
            GXPosition3s16(xs, 0, ys1);
            GXColor4u8(255, 255, 255, a);
            GXTexCoord2s16(16384.0f * (s - dxB * sRefract), 16384.0f * (tB - dyB * tRefract));
        }
    }
}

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
    s32 a;
    f32 dxA;
    f32 dyA;
    f32 dxB;
    f32 dyB;
    f32 sRefract;
    f32 tRefract;
    f32 s;
    f32 tA;
    f32 tB;
    GXColor color;
    WaveCell* row;
    WaveCell* below;

    left = (x << 7) / 640 - 2;
    top = y * RIPPLE_GRID_H / 480 - 2;
    right = ((x + width) << 7) / 640 + 4;
    bottom = (y + height) * RIPPLE_GRID_H / 480 + 4;
    left = MAX_ZERO(left);
    top = MAX_ZERO(top);
    if (left >= RIPPLE_GRID_W - 1 || top >= RIPPLE_GRID_H - 1) {
        return;
    }
    right = left + MAX_ZERO(right - left);
    right = RIPPLE_GRID_W - MAX_ZERO(RIPPLE_GRID_W - right);
    bottom = top + MAX_ZERO(bottom - top);
    bottom = RIPPLE_GRID_H - MAX_ZERO(RIPPLE_GRID_H - bottom);
    if (right == left || bottom == top) {
        return;
    }
    sRefract = 320.0f * ((1.0f / 16384) * refraction) / width;
    tRefract = 240.0f * ((1.0f / 16384) * refraction) / height;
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
    for (gy = top; gy < bottom; gy++) {
        row = &WaveBGRippleGrid[gy << 7];
        below = row + RIPPLE_GRID_W;
        ys0 = gy << 6;
        ys1 = ys0 + 0x40;
        tA = (f32)(gy * 5 - y) / (f32)height;
        tB = (f32)((gy + 1) * 5 - y) / (f32)height;
        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, (right - left) * 2);
        xs = left << 6;
        for (gx = left; gx < right; gx++, xs += 0x40) {
            s = (f32)(gx * 5 - x) / (f32)width;
            dxA = (row[gx - 1].height - row[gx + 1].height) >> 1;
            dyA = (row[gx - RIPPLE_GRID_W].height - row[gx + RIPPLE_GRID_W].height) >> 1;
            a = 255.0f * (dxA + dyA) / 1024 - 8.0f;
            a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
            a *= refraction;
            GXPosition3s16(xs, 0, ys0);
            GXColor4u8(255, 255, 255, a);
            GXTexCoord2s16(16384.0f * (s - dxA * sRefract), 16384.0f * (tA - dyA * tRefract));
            dxB = (below[gx - 1].height - below[gx + 1].height) >> 1;
            dyB = (below[gx - RIPPLE_GRID_W].height - below[gx + RIPPLE_GRID_W].height) >> 1;
            a = 255.0f * (dxB + dyB) / 1024 - 8.0f;
            a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
            a *= refraction;
            GXPosition3s16(xs, 0, ys1);
            GXColor4u8(255, 255, 255, a);
            GXTexCoord2s16(16384.0f * (s - dxB * sRefract), 16384.0f * (tB - dyB * tRefract));
        }
    }
}

void DrawScreenSpaceWaterTint(GXTexObj* tex, s32 x, s32 y, s32 width, s32 height, s32 alpha, f32 refraction) {
    GXColor color;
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
    s32 a;
    f32 dxA;
    f32 dyA;
    f32 dxB;
    f32 dyB;
    f32 sRefract;
    f32 tRefract;
    f32 s;
    f32 tA;
    f32 tB;
    WaveCell* row;
    WaveCell* below;
    PAD_STACK(16);

    left = (x << 7) / 640;
    top = y * RIPPLE_GRID_H / 480;
    right = ((x + width) << 7) / 640 + 2;
    bottom = (y + height) * RIPPLE_GRID_H / 480 + 2;
    left = MAX_ZERO(left);
    top = MAX_ZERO(top);
    if (left >= RIPPLE_GRID_W - 1 || top >= RIPPLE_GRID_H - 1) {
        return;
    }
    right = left + MAX_ZERO(right - left);
    right = RIPPLE_GRID_W - MAX_ZERO(RIPPLE_GRID_W - right);
    bottom = top + MAX_ZERO(bottom - top);
    bottom = RIPPLE_GRID_H - MAX_ZERO(RIPPLE_GRID_H - bottom);
    if (right == left || bottom == top) {
        return;
    }
    sRefract = 320.0f * ((1.0f / 16384) * refraction) / width;
    tRefract = 240.0f * ((1.0f / 16384) * refraction) / height;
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
        GXTexCoord2s16(16384.0f * ((640.0f * (f32)left / 128 - (f32)x) / (f32)width), 16384.0f * ((480.0f * (f32)top / 96.0f - (f32)y) / (f32)height));
        GXPosition3s16(xs, 0, ys1);
        GXColor4u8(255, 255, 255, 0);
        GXTexCoord2s16(16384.0f * ((640.0f * (f32)left / 128 - (f32)x) / (f32)width), 16384.0f * ((480.0f * (f32)bottom / 96.0f - (f32)y) / (f32)height));
        GXPosition3s16(sx, 0, ys0);
        GXColor4u8(255, 255, 255, 0);
        GXTexCoord2s16(16384.0f * ((640.0f * (f32)right / 128 - (f32)x) / (f32)width), 16384.0f * ((480.0f * (f32)top / 96.0f - (f32)y) / (f32)height));
        GXPosition3s16(sx, 0, ys1);
        GXColor4u8(255, 255, 255, 0);
        GXTexCoord2s16(16384.0f * ((640.0f * (f32)right / 128 - (f32)x) / (f32)width), 16384.0f * ((480.0f * (f32)bottom / 96.0f - (f32)y) / (f32)height));
        return;
    }
    for (gy = top; gy < bottom; gy++) {
        row = &WaveBGRippleGrid[gy << 7];
        below = row + RIPPLE_GRID_W;
        ys0 = gy << 6;
        ys1 = ys0 + 0x40;
        tA = (f32)(gy * 5 - y) / (f32)height;
        tB = (f32)((gy + 1) * 5 - y) / (f32)height;
        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, (right - left) * 2);
        xs = left << 6;
        for (gx = left; gx < right; gx++, xs += 0x40) {
            s = (f32)(gx * 5 - x) / (f32)width;
            dxA = (row[gx - 1].height - row[gx + 1].height) >> 1;
            dyA = (row[gx - RIPPLE_GRID_W].height - row[gx + RIPPLE_GRID_W].height) >> 1;
            a = 255.0f * (dxA + dyA) / 1024 - 8.0f;
            a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
            a *= refraction;
            GXPosition3s16(xs, 0, ys0);
            GXColor4u8(255, 255, 255, a);
            GXTexCoord2s16(16384.0f * (s - dxA * sRefract), 16384.0f * (tA - dyA * tRefract));
            dxB = (below[gx - 1].height - below[gx + 1].height) >> 1;
            dyB = (below[gx - RIPPLE_GRID_W].height - below[gx + RIPPLE_GRID_W].height) >> 1;
            a = 255.0f * (dxB + dyB) / 1024 - 8.0f;
            a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
            a *= refraction;
            GXPosition3s16(xs, 0, ys1);
            GXColor4u8(255, 255, 255, a);
            GXTexCoord2s16(16384.0f * (s - dxB * sRefract), 16384.0f * (tB - dyB * tRefract));
        }
    }
}

void DrawRippledTileOverlay(GXTexObj* glyphTex, s32 x, s32 y, s32 width, s32 height, s32 alpha, GXColor tintColor, GXTexObj* baseTex, f32 rippleStrength) {
    Mtx tmp;
    Mtx texMtx;
    GXColor color;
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
    s32 a;
    f32 dxA;
    f32 dyA;
    f32 dxB;
    f32 dyB;
    f32 sRefract;
    f32 tRefract;
    f32 s;
    f32 tA;
    f32 tB;
    WaveCell* row;
    WaveCell* below;
    PAD_STACK(16);

    left = (x << 7) / 640 - 1;
    top = y * RIPPLE_GRID_H / 480 - 1;
    right = ((x + width) << 7) / 640 + 3;
    bottom = (y + height) * RIPPLE_GRID_H / 480 + 3;
    left = MAX_ZERO(left);
    top = MAX_ZERO(top);
    if (left >= RIPPLE_GRID_W - 1 || top >= RIPPLE_GRID_H - 1) {
        return;
    }
    right = left + MAX_ZERO(right - left);
    right = RIPPLE_GRID_W - MAX_ZERO(RIPPLE_GRID_W - right);
    bottom = top + MAX_ZERO(bottom - top);
    bottom = RIPPLE_GRID_H - MAX_ZERO(RIPPLE_GRID_H - bottom);
    if (right == left || bottom == top) {
        return;
    }
    sRefract = 320.0f * ((1.0f / 16384) * rippleStrength) / width;
    tRefract = 240.0f * ((1.0f / 16384) * rippleStrength) / height;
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
        GXTexCoord2s16(16384.0f * ((640.0f * (f32)left / 128 - (f32)x) / (f32)width), 16384.0f * ((480.0f * (f32)top / 96.0f - (f32)y) / (f32)height));
        GXPosition3s16(xs, 0, ys1);
        GXColor4u8(255, 255, 255, 0);
        GXTexCoord2s16(16384.0f * ((640.0f * (f32)left / 128 - (f32)x) / (f32)width), 16384.0f * ((480.0f * (f32)bottom / 96.0f - (f32)y) / (f32)height));
        GXPosition3s16(sx, 0, ys0);
        GXColor4u8(255, 255, 255, 0);
        GXTexCoord2s16(16384.0f * ((640.0f * (f32)right / 128 - (f32)x) / (f32)width), 16384.0f * ((480.0f * (f32)top / 96.0f - (f32)y) / (f32)height));
        GXPosition3s16(sx, 0, ys1);
        GXColor4u8(255, 255, 255, 0);
        GXTexCoord2s16(16384.0f * ((640.0f * (f32)right / 128 - (f32)x) / (f32)width), 16384.0f * ((480.0f * (f32)bottom / 96.0f - (f32)y) / (f32)height));
        return;
    }
    for (gy = top; gy < bottom; gy++) {
        row = &WaveBGRippleGrid[gy << 7];
        below = row + RIPPLE_GRID_W;
        ys0 = gy << 6;
        ys1 = ys0 + 0x40;
        tA = (f32)(gy * 5 - y) / (f32)height;
        tB = (f32)((gy + 1) * 5 - y) / (f32)height;
        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, (right - left) * 2);
        xs = left << 6;
        for (gx = left; gx < right; gx++, xs += 0x40) {
            s = (f32)(gx * 5 - x) / (f32)width;
            dxA = (row[gx - 1].height - row[gx + 1].height) >> 1;
            dyA = (row[gx - RIPPLE_GRID_W].height - row[gx + RIPPLE_GRID_W].height) >> 1;
            a = 255.0f * (dxA + dyA) / 1024 - 8.0f;
            a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
            a *= rippleStrength;
            GXPosition3s16(xs, 0, ys0);
            GXColor4u8(255, 255, 255, a);
            GXTexCoord2s16(16384.0f * (s - dxA * sRefract), 16384.0f * (tA - dyA * tRefract));
            dxB = (below[gx - 1].height - below[gx + 1].height) >> 1;
            dyB = (below[gx - RIPPLE_GRID_W].height - below[gx + RIPPLE_GRID_W].height) >> 1;
            a = 255.0f * (dxB + dyB) / 1024 - 8.0f;
            a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
            a *= rippleStrength;
            GXPosition3s16(xs, 0, ys1);
            GXColor4u8(255, 255, 255, a);
            GXTexCoord2s16(16384.0f * (s - dxB * sRefract), 16384.0f * (tB - dyB * tRefract));
        }
    }
}

void WaveBG_DrawWaterMeshMaybe(void) {
    WaveCell* row;
    WaveCell* below;
    s32 gx;
    s32 x;
    s32 y;
    s32 gy;
    s32 y1;
    s32 a;
    f32 dxA;
    f32 dyA;
    f32 dxB;
    f32 dyB;
    f32 tA;
    f32 tB;
    f32 fx;

    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_S16, 14);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX1, GX_TEX_ST, GX_S16, 14);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX1, GX_DIRECT);
    for (gy = 0; gy < RIPPLE_GRID_H - 1; gy++) {
        row = &WaveBGRippleGrid[gy * RIPPLE_GRID_W];
        y = gy << 6;
        y1 = y + 0x40;
        tA = (f32)y / 6144.0f;
        tB = (f32)y1 / 6144.0f;
        below = row + RIPPLE_GRID_W;
        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, (RIPPLE_GRID_W + 1) * 2);
        for (gx = 0, x = 0; gx < RIPPLE_GRID_W + 1; gx++, x += 0x40) {
            fx = (f32)x / 8192.0f;
            dxA = (row[gx - 1].height - row[gx + 1].height) >> 1;
            dyA = (row[gx - RIPPLE_GRID_W].height - row[gx + RIPPLE_GRID_W].height) >> 1;
            a = 255.0f * (dxA + dyA) / 1024 - 8.0f;
            a = MAX_ZERO(a);
            a = 255 - MAX_ZERO(255 - a);
            GXPosition3s16(x, 0, y);
            GXColor4u8(255, 255, 255, a);
            GXTexCoord2s16(16384.0f * (fx - (1.0f / 32768) * dxA), 16384.0f * (tA - (1.0f / 32768) * dyA));
            GXTexCoord2s16(16384.0f * (fx - (1.0f / 32768) * dxA + 0.04f * SinTable[(WaveBGWobblePhase[0] + y) & 0xFFF]), 16384.0f * (tA - (1.0f / 32768) * dyA + 0.025f * SinTable[(WaveBGWobblePhase[1] + x) & 0xFFF]));
            dxB = (below[gx - 1].height - below[gx + 1].height) >> 1;
            dyB = (below[gx - RIPPLE_GRID_W].height - below[gx + RIPPLE_GRID_W].height) >> 1;
            a = 255.0f * (dxB + dyB) / 1024 - 8.0f;
            a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
            GXPosition3s16(x, 0, y1);
            GXColor4u8(255, 255, 255, a);
            GXTexCoord2s16(16384.0f * (fx - (1.0f / 32768) * dxB), 16384.0f * (tB - (1.0f / 32768) * dyB));
            GXTexCoord2s16(16384.0f * (fx - (1.0f / 32768) * dxB + 0.04f * SinTable[(WaveBGWobblePhase[0] + y1) & 0xFFF]), 16384.0f * (tB - (1.0f / 32768) * dyB + 0.025f * SinTable[(WaveBGWobblePhase[1] + x) & 0xFFF]));
        }
    }
}

// The title screen: the ripple grid drawn like WaveBG_DrawWaterMeshMaybe, with the ripples of each cell scaled
// by a 4-bit mask (two masks per byte) that fades in or out with WaveBGTitleMaskFade.
// TODO: every instruction matches with registers masked; 80 GPR values are in other registers than the original's
// (159 wrong lines, 4 left with registers masked, all in the inner loop's preheader, whose order follows the
// registers). The FPRs match. mwcc_explain: x's interference degree is one too high (one neighbour fewer fixes
// 57 of the 80), and no declaration order or single renumbering gives the rest. Tried, no better: dx before fx
// (64 wrong, but it swaps their conversion slots), int locals for the height differences, x = col << 6, fx from
// col, the outer loop's statements in every order, shift/offset assignments swapped, the mask index reordered.
// Lead (rewrite_search, not kept): dxA before fx with `offset, shift, y1` declared in that order gives 49 wrong
// lines, but 6 with registers masked: the original converts fx first (its slot at 0xF8) and schedules dxA's
// loads before it, and adds the mask's offset in the other operand order. The declaration order alone: 157.
void WaveBGDrawVariantA(void) {
    Mtx scale;
    Mtx rot;
    GXColor color;
    WaveCell* cell;
    WaveCell* below;
    s32 i;
    s32 row;
    s32 col;
    s32 x;
    s32 y;
    s32 y1;
    s32 shift;
    s32 offset;
    s32 m;
    s32 a;
    s32 u;
    s32 t;
    f32 fx;
    f32 k;
    f32 dxA;
    f32 dyA;
    f32 dxB;
    f32 dyB;
    f32 t0;
    f32 t1;

    GXSetProjection(WaveBGProjMtx, GX_PERSPECTIVE);
    GXLoadPosMtxImm(WaveBGViewMtx, GX_PNMTX0);
    GXSetCurrentMtx(GX_PNMTX0);
    GXSetCullMode(GX_CULL_FRONT);
    GXSetNumIndStages(0);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanCtrl(GX_COLOR1A1, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE2, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE3, GX_TEXCOORD4, GX_TEXMAP3, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE4, GX_TEXCOORD5, GX_TEXMAP4, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE5, GX_TEXCOORD4, GX_TEXMAP3, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE6, GX_TEXCOORD6, GX_TEXMAP5, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE7, GX_TEXCOORD7, GX_TEXMAP6, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE8, GX_TEXCOORD6, GX_TEXMAP5, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE9, GX_TEXCOORD2, GX_TEXMAP1, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE10, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE11, GX_TEXCOORD3, GX_TEXMAP2, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE12, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR_NULL);
    for (i = GX_TEVSTAGE0; i < GX_MAX_TEVSTAGE; i++) {
        GXSetTevDirect((GXTevStageID)i);
    }
    color.r = color.g = color.b = color.a = 128.0f + 127.0f * SinTable[WaveBGTime[0] & 0xFFF];
    GXSetTevColor(GX_TEVREG0, color);
    GXSetTevKAlphaSel(GX_TEVSTAGE0, GX_TEV_KASEL_1_2);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_RASA, GX_CA_ONE, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_TEXC, GX_CC_CPREV, GX_CC_A0, GX_CC_APREV);
    GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG0);
    GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE2, GX_CC_ZERO, GX_CC_C0, GX_CC_C0, GX_CC_RASA);
    GXSetTevAlphaIn(GX_TEVSTAGE2, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE2, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG2);
    GXSetTevAlphaOp(GX_TEVSTAGE2, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE3, GX_CC_ZERO, GX_CC_C2, GX_CC_TEXA, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE3, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE3, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG1);
    GXSetTevAlphaOp(GX_TEVSTAGE3, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE4, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
    GXSetTevAlphaIn(GX_TEVSTAGE4, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE4, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE4, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE5, GX_CC_TEXC, GX_CC_CPREV, GX_CC_C1, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE5, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_TEXA);
    GXSetTevColorOp(GX_TEVSTAGE5, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG1);
    GXSetTevAlphaOp(GX_TEVSTAGE5, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG1);
    GXSetTevColorIn(GX_TEVSTAGE6, GX_CC_ZERO, GX_CC_C2, GX_CC_TEXA, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE6, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE6, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG2);
    GXSetTevAlphaOp(GX_TEVSTAGE6, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE7, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
    GXSetTevAlphaIn(GX_TEVSTAGE7, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE7, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE7, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE8, GX_CC_TEXC, GX_CC_CPREV, GX_CC_C2, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE8, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_TEXA);
    GXSetTevColorOp(GX_TEVSTAGE8, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG2);
    GXSetTevAlphaOp(GX_TEVSTAGE8, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG2);
    GXSetTevKColorSel(GX_TEVSTAGE9, GX_TEV_KCSEL_1_4);
    GXSetTevColorIn(GX_TEVSTAGE9, GX_CC_ZERO, GX_CC_ONE, GX_CC_C0, GX_CC_QUARTER);
    GXSetTevAlphaIn(GX_TEVSTAGE9, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_TEXA);
    GXSetTevColorOp(GX_TEVSTAGE9, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG0);
    GXSetTevAlphaOp(GX_TEVSTAGE9, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE10, GX_CC_C1, GX_CC_C2, GX_CC_APREV, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE10, GX_CA_A1, GX_CA_A2, GX_CA_APREV, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE10, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG1);
    GXSetTevAlphaOp(GX_TEVSTAGE10, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG1);
    GXSetTevColorIn(GX_TEVSTAGE11, GX_CC_ZERO, GX_CC_TEXC, GX_CC_C0, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE11, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE11, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE11, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE12, GX_CC_CPREV, GX_CC_C1, GX_CC_A1, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE12, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE12, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE12, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetNumTexGens(8);
    GXSetNumTevStages(13);
    GXSetNumChans(1);

    MTXScale(scale, 2.0f, 1.0f, 1.0f);
    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * (360.0f * WaveBGTexAngle[0] / 16384.0f));
    MTXConcat(rot, scale, rot);
    rot[0][3] = WaveBGTexAngle[0] / 16384.0f;
    rot[1][3] = WaveBGTime[0] / 16384.0f;
    GXLoadTexMtxImm(rot, GX_TEXMTX0, GX_MTX2x4);
    MTXScale(scale, 8.0f / 3, 2.0f, 1.0f);
    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * (360.0f * WaveBGTexAngle[1] / 16384.0f));
    MTXConcat(rot, scale, rot);
    rot[0][3] = WaveBGTexAngle[1] / 16384.0f;
    rot[1][3] = WaveBGTime[1] / 16384.0f;
    GXLoadTexMtxImm(rot, GX_TEXMTX1, GX_MTX2x4);
    MTXTrans(rot, 0.0f, 0.55f - WaveBGSweepFrontPos / 4096.0f, 0.0f);
    GXLoadTexMtxImm(rot, GX_TEXMTX2, GX_MTX2x4);
    GXLoadTexObj(&WaveBGTexObjs[0], GX_TEXMAP0);
    GXLoadTexObj(&WaveBGTexObjs[1], GX_TEXMAP1);
    GXLoadTexObj(&WaveBGTexObjs[2], GX_TEXMAP2);
    GXLoadTexObj(&WaveBGTexObjs[3], GX_TEXMAP3);
    GXLoadTexObj(&WaveBGTexObjs[4], GX_TEXMAP4);
    GXLoadTexObj(&WaveBGTexObjs[5], GX_TEXMAP5);
    GXLoadTexObj(&WaveBGTexObjs[6], GX_TEXMAP6);
    GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX1, GX_TEXMTX0);
    GXSetTexCoordGen(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_TEX1, GX_TEXMTX1);
    GXSetTexCoordGen(GX_TEXCOORD2, GX_TG_MTX2x4, GX_TG_TEX0, GX_TEXMTX2);
    GXSetTexCoordGen(GX_TEXCOORD3, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
    GXSetTexCoordGen(GX_TEXCOORD4, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
    GXSetTexCoordGen(GX_TEXCOORD5, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
    GXSetTexCoordGen(GX_TEXCOORD6, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
    GXSetTexCoordGen(GX_TEXCOORD7, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetZCompLoc(GX_TRUE);
    GXSetViewport(0.0f, 0.0f, pRenderMode->fbWidth, pRenderMode->xfbHeight, 0.0f, 1.0f);
    GXSetScissor(0, 0, pRenderMode->fbWidth, pRenderMode->efbHeight);

    if (WaveBGFadeAlpha > 0) {
        if (WaveBGTitleMaskFade < 0) {
            offset = WaveBGTitleMaskFade + 16;
            shift = 0;
        } else {
            offset = 16 - WaveBGTitleMaskFade;
            shift = 4;
        }
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_S16, 14);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX1, GX_TEX_ST, GX_S16, 14);
        GXClearVtxDesc();
        GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
        GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
        GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
        GXSetVtxDesc(GX_VA_TEX1, GX_DIRECT);
        for (row = 0; row < RIPPLE_GRID_H - 1; row++) {
            cell = &WaveBGRippleGrid[row << 7];
            below = cell + RIPPLE_GRID_W;
            y = row << 6;
            y1 = y + 0x40;
            t0 = (f32)y / 6144.0f;
            t1 = (f32)y1 / 6144.0f;
            GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, RIPPLE_GRID_W * 2);
            for (col = 0, x = 0; col < RIPPLE_GRID_W; col++, x += 0x40) {
                fx = (f32)x / 8192.0f;
                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;
                dyA = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;
                m = 15 - (((WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF) + offset);
                k = (16 - MAX_ZERO(m)) / 16.0f;
                dxA *= k;
                dyA *= k;
                a = 255.0f * (dxA + dyA) / 1024 - 8.0f;
                a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
                GXPosition3s16(x, 0, y);
                GXColor4u8(255, 255, 255, a);
                GXTexCoord2s16(16384.0f * (fx - (1.0f / 32768) * dxA), 16384.0f * (t0 - (1.0f / 32768) * dyA));
                GXTexCoord2s16(16384.0f * (fx - (1.0f / 32768) * dxA + 0.04f * SinTable[(WaveBGWobblePhase[0] + y) & 0xFFF]), 16384.0f * (t0 - (1.0f / 32768) * dyA + 0.025f * SinTable[(WaveBGWobblePhase[1] + x) & 0xFFF]));
                dxB = (below[col - 1].height - below[col + 1].height) >> 1;
                dyB = (below[col - RIPPLE_GRID_W].height - below[col + RIPPLE_GRID_W].height) >> 1;
                m = 15 - (((WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF) + offset);
                k = (16 - MAX_ZERO(m)) / 16.0f;
                dxB *= k;
                dyB *= k;
                a = 255.0f * (dxB + dyB) / 1024 - 8.0f;
                a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
                GXPosition3s16(x, 0, y1);
                GXColor4u8(255, 255, 255, a);
                GXTexCoord2s16(16384.0f * (fx - (1.0f / 32768) * dxB), 16384.0f * (t1 - (1.0f / 32768) * dyB));
                GXTexCoord2s16(16384.0f * (fx - (1.0f / 32768) * dxB + 0.04f * SinTable[(WaveBGWobblePhase[0] + y1) & 0xFFF]), 16384.0f * (t1 - (1.0f / 32768) * dyB + 0.025f * SinTable[(WaveBGWobblePhase[1] + x) & 0xFFF]));
            }
        }
    }

    if ((WaveBGStateFlags & 1) && WaveBGFadeAlpha > 0) {
        if (ProgressiveScanPrompt & 1) {
            GXColor blink = { 0xFF, 0xDC, 0x00, 0xFF };
            GXColor grey = { 0x80, 0x80, 0x80, 0xFF };
            GXColor white = { 0xFF, 0xFF, 0xFF, 0xFF };
            GXColor black = { 0x00, 0x00, 0x00, 0x00 };
            GXTexObj tex;
            s32 width;
            s32 height;

            // The selected answer blinks between yellow and grey.
            t = ABS((WaveBGFrameCounter & 0x1F) - 16);
            u = 16 - t;
            blink.r = (u * blink.r + t * grey.r) / 16;
            blink.g = (u * blink.g + t * grey.g) / 16;
            blink.b = (u * blink.b + t * grey.b) / 16;
            TEXGetGXTexObjFromPalette(WaveBGTexPalette, &tex, 10);
            width = GXGetTexObjWidth(&tex);
            height = GXGetTexObjHeight(&tex);
            DrawTintedWaterEffectPanel_80016de8(&tex, 118, 315, width, height, 0xFF, black, white, 0.0f);
            TEXGetGXTexObjFromPalette(WaveBGTexPalette, &tex, 11);
            width = GXGetTexObjWidth(&tex);
            height = GXGetTexObjHeight(&tex);
            DrawTintedWaterEffectPanel_80016de8(&tex, 248, 365, width, height, 0xFF, black,
                                                WaveBGBrushXOrProgScanChoice != 0 ? grey : blink, 0.0f);
            TEXGetGXTexObjFromPalette(WaveBGTexPalette, &tex, 12);
            width = GXGetTexObjWidth(&tex);
            height = GXGetTexObjHeight(&tex);
            DrawTintedWaterEffectPanel_80016de8(&tex, 348, 365, width, height, 0xFF, black,
                                                WaveBGBrushXOrProgScanChoice != 0 ? blink : grey, 0.0f);
            return;
        }
        DrawOceanWaterMeshStrip_800156f8();
    }
}

// The race loading screens: the ripple grid lit by WaveBGLightDir, then faded in from white.
void WaveBGDrawVariantB(void) {
    Mtx scale;
    Mtx rot;
    GXColor color;
    WaveCell* cell;
    WaveCell* below;
    s32 i;
    s32 y;
    s32 row;
    s32 col;
    s32 x;
    s32 y1;
    s32 a;
    f32 dx;
    f32 dy;
    Vec normal;
    f32 light;
    f32 t0;
    f32 t1;
    f32 fx;

    GXSetProjection(WaveBGProjMtx, GX_PERSPECTIVE);
    GXLoadPosMtxImm(WaveBGViewMtx, GX_PNMTX0);
    GXSetCurrentMtx(GX_PNMTX0);
    GXSetCullMode(GX_CULL_FRONT);
    GXSetNumIndStages(0);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanCtrl(GX_COLOR1A1, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE2, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE3, GX_TEXCOORD2, GX_TEXMAP1, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE4, GX_TEXCOORD2, GX_TEXMAP1, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE5, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE6, GX_TEXCOORD_NULL, GX_TEXMAP_NULL, GX_COLOR0A0);
    for (i = GX_TEVSTAGE0; i < GX_MAX_TEVSTAGE; i++) {
        GXSetTevDirect((GXTevStageID)i);
    }
    color.r = color.g = color.b = WaveBGBrightness;
    color.a = 128.0f + 127.0f * SinTable[WaveBGTime[0] & 0xFFF];
    GXSetTevKColor(GX_KCOLOR0, color);
    GXSetTevKColor(GX_KCOLOR1, WaveBGColor0);
    GXSetTevKColor(GX_KCOLOR2, WaveBGColor1);
    GXSetTevKAlphaSel(GX_TEVSTAGE0, GX_TEV_KASEL_K0_A);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ONE);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_TEXC, GX_CC_CPREV, GX_CC_APREV, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_RASA, GX_CA_RASA, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE2, GX_CC_ZERO, GX_CC_CPREV, GX_CC_CPREV, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE2, GX_CA_ZERO, GX_CA_APREV, GX_CA_APREV, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE2, GX_TEV_ADD, GX_TB_ZERO, GX_CS_DIVIDE_2, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE2, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE3, GX_CC_ZERO, GX_CC_CPREV, GX_CC_CPREV, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE3, GX_CA_ZERO, GX_CA_APREV, GX_CA_RASA, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE3, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE3, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVREG0);
    GXSetTevKColorSel(GX_TEVSTAGE4, GX_TEV_KCSEL_K0);
    GXSetTevKAlphaSel(GX_TEVSTAGE4, GX_TEV_KASEL_K1_A);
    GXSetTevColorIn(GX_TEVSTAGE4, GX_CC_ZERO, GX_CC_CPREV, GX_CC_QUARTER, GX_CC_TEXC);
    GXSetTevAlphaIn(GX_TEVSTAGE4, GX_CA_ZERO, GX_CA_RASA, GX_CA_ONE, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE4, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE4, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevKColorSel(GX_TEVSTAGE5, GX_TEV_KCSEL_K1);
    GXSetTevKAlphaSel(GX_TEVSTAGE5, GX_TEV_KASEL_K2_A);
    GXSetTevColorIn(GX_TEVSTAGE5, GX_CC_CPREV, GX_CC_QUARTER, GX_CC_APREV, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE5, GX_CA_ZERO, GX_CA_ONE, GX_CA_A0, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE5, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE5, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevKColorSel(GX_TEVSTAGE6, GX_TEV_KCSEL_K2);
    GXSetTevColorIn(GX_TEVSTAGE6, GX_CC_CPREV, GX_CC_QUARTER, GX_CC_APREV, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE6, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE6, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE6, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetNumTexGens(3);
    GXSetNumTevStages(7);
    GXSetNumChans(1);

    MTXScale(scale, 2.0f, 1.0f, 1.0f);
    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * (360.0f * WaveBGTexAngle[0] / 16384.0f));
    MTXConcat(rot, scale, rot);
    rot[0][3] = WaveBGTexAngle[0] / 16384.0f;
    rot[1][3] = WaveBGTime[0] / 16384.0f;
    GXLoadTexMtxImm(rot, GX_TEXMTX0, GX_MTX2x4);
    MTXScale(scale, 8.0f / 3, 2.0f, 1.0f);
    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * (360.0f * WaveBGTexAngle[1] / 16384.0f));
    MTXConcat(rot, scale, rot);
    rot[0][3] = WaveBGTexAngle[1] / 16384.0f;
    rot[1][3] = WaveBGTime[1] / 16384.0f;
    GXLoadTexMtxImm(rot, GX_TEXMTX1, GX_MTX2x4);
    GXLoadTexObj(&WaveBGTexObjs[0], GX_TEXMAP0);
    GXLoadTexObj(&WaveBGTexObjs[1], GX_TEXMAP1);
    GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX1, GX_TEXMTX0);
    GXSetTexCoordGen(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_TEX1, GX_TEXMTX1);
    GXSetTexCoordGen(GX_TEXCOORD2, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetZCompLoc(GX_TRUE);
    GXSetViewport(0.0f, 0.0f, pRenderMode->fbWidth, pRenderMode->xfbHeight, 0.0f, 1.0f);
    GXSetScissor(0, 0, pRenderMode->fbWidth, pRenderMode->efbHeight);

    if (WaveBGFadeAlpha > 0) {
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_S16, 14);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX1, GX_TEX_ST, GX_S16, 14);
        GXClearVtxDesc();
        GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
        GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
        GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
        GXSetVtxDesc(GX_VA_TEX1, GX_DIRECT);
        for (row = 0; row < RIPPLE_GRID_H - 1; row++) {
            cell = &WaveBGRippleGrid[row << 7];
            below = cell + RIPPLE_GRID_W;
            y = row << 6;
            y1 = y + 0x40;
            t0 = (f32)y / 6144.0f;
            t1 = (f32)y1 / 6144.0f;
            GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, RIPPLE_GRID_W * 2);
            for (col = 0, x = 0; col < RIPPLE_GRID_W; col++, x += 0x40) {
                fx = (f32)x / 8192.0f;
                dx = (cell[col - 1].height - cell[col + 1].height) >> 1;
                dy = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;
                normal.x = 2.0f * dx / 4096.0f;
                normal.y = 1.0f;
                normal.z = 2.0f * dy / 4096.0f;
                VECNormalize(&normal, &normal);
                light = VECDotProduct(&normal, &WaveBGLightDir);
                a = light * (255.0f * light * light);
                a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
                GXPosition3s16(x, 0, y);
                GXColor4u8(255, 255, 255, a);
                GXTexCoord2s16(16384.0f * (fx - dx * WaveBGRefraction), 16384.0f * (t0 - dy * WaveBGRefraction));
                GXTexCoord2s16(16384.0f * ((fx - dx * WaveBGRefraction) + 0.04f * SinTable[(WaveBGWobblePhase[0] + y) & 0xFFF]),
                               16384.0f * ((t0 - dy * WaveBGRefraction) + 0.025f * SinTable[(WaveBGWobblePhase[1] + x) & 0xFFF]));
                dx = (below[col - 1].height - below[col + 1].height) >> 1;
                dy = (below[col - RIPPLE_GRID_W].height - below[col + RIPPLE_GRID_W].height) >> 1;
                normal.x = 2.0f * dx / 4096.0f;
                normal.y = 1.0f;
                normal.z = 2.0f * dy / 4096.0f;
                VECNormalize(&normal, &normal);
                light = VECDotProduct(&normal, &WaveBGLightDir);
                a = light * (255.0f * light * light);
                a = 255 - MAX_ZERO(255 - MAX_ZERO(a));
                GXPosition3s16(x, 0, y1);
                GXColor4u8(255, 255, 255, a);
                GXTexCoord2s16(16384.0f * (fx - dx * WaveBGRefraction), 16384.0f * (t1 - dy * WaveBGRefraction));
                GXTexCoord2s16(16384.0f * ((fx - dx * WaveBGRefraction) + 0.04f * SinTable[(WaveBGWobblePhase[0] + y1) & 0xFFF]),
                               16384.0f * ((t1 - dy * WaveBGRefraction) + 0.025f * SinTable[(WaveBGWobblePhase[1] + x) & 0xFFF]));
            }
        }

        // Fade in from white.
        if (WaveBGWhiteFadeAlpha > 0) {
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
            GXColor4u8(0xFF, 0xFF, 0xFF, WaveBGWhiteFadeAlpha);
            GXPosition3s16(0, 0, 0x1800);
            GXColor4u8(0xFF, 0xFF, 0xFF, WaveBGWhiteFadeAlpha);
            GXPosition3s16(0x2000, 0, 0x1800);
            GXColor4u8(0xFF, 0xFF, 0xFF, WaveBGWhiteFadeAlpha);
            GXPosition3s16(0x2000, 0, 0);
            GXColor4u8(0xFF, 0xFF, 0xFF, WaveBGWhiteFadeAlpha);
        }
    }
}

// TODO: fakematch, kept to match. The particle loop is written to reproduce the original's code, not as NST
// would have: the plain loop is `if (timer >= 0 && timer <= duration) { ... }` with the alpha passed straight
// to GXColor4u8 and particle->size read in GXSetPointSize (24 masked wrong lines, 6 with registers masked).
// The original tests timer + 0 < 0 a third time (li r0, 0; add.), with a zero the IR could not fold: the one-trip
// k loop gives it (its counter has a second definition through the back edge until the loop is removed), and the
// first test as cmpwi. The rest only fixes registers: the tests through particle (set twice), the alpha in fade,
// and particle->size read into size before frame; each is needed (without them 9 to 38 masked).
// The progress written out with PAD_STACK(4) gives the original's frame; its division merges with t's (which the
// original computes twice) unless one reads WaveBGParticles[i] and the other particle->.
void WaveBGDrawVariantC(void) {
    Mtx scale;
    Mtx rot;
    GXColor color;
    s32 j;
    s32 i;
    s32 fade;
    s32 frame;
    f32 s;
    f32 t;
    f32 x;
    f32 y;
    f32 arc;
    SplashParticle* particle;
    s32 k;    // TODO: fakematch, see above
    s32 size; // TODO: fakematch, see above
    PAD_STACK(4);

    GXSetProjection(WaveBGProjMtx, GX_PERSPECTIVE);
    GXLoadPosMtxImm(WaveBGViewMtx, GX_PNMTX0);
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
    GXLoadTexObj(&WaveBGTexObjs[0], GX_TEXMAP0);
    GXLoadTexObj(&WaveBGTexObjs[1], GX_TEXMAP1);
    GXLoadTexObj(&WaveBGTexObjs[3], GX_TEXMAP2);
    GXLoadTexObj(&WaveBGTexObjs[4], GX_TEXMAP3);

    MTXScale(scale, 2.0f, 1.0f, 1.0f);
    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * (360.0f * WaveBGTexAngle[0] / 16384.0f));
    MTXConcat(rot, scale, rot);
    rot[0][3] = WaveBGTexAngle[0] / 16384.0f;
    rot[1][3] = WaveBGTime[0] / 16384.0f;
    GXLoadTexMtxImm(rot, GX_TEXMTX0, GX_MTX2x4);
    MTXScale(scale, 8.0f / 3, 2.0f, 1.0f);
    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * (360.0f * WaveBGTexAngle[1] / 16384.0f));
    MTXConcat(rot, scale, rot);
    rot[0][3] = WaveBGTexAngle[1] / 16384.0f;
    rot[1][3] = WaveBGTime[1] / 16384.0f;
    GXLoadTexMtxImm(rot, GX_TEXMTX1, GX_MTX2x4);

    // One texture matrix per cloud, mapping the screen onto it.
    for (j = 0; j < 4; j++) {
        s = 640.0f / WaveBGCloudW[j];
        MTXScale(rot, s, s, 1.0f);
        rot[0][3] = s * (-WaveBGCloudX[j] / 640.0f);
        rot[1][3] = s * (-WaveBGCloudY[j] / 480.0f);
        GXLoadTexMtxImm(rot, GX_TEXMTX2 + j * 3, GX_MTX2x4);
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
    if (WaveBGGameState != CREDITS_STATE && WaveBGGameState != CREDITS2_STATE) {
        for (i = 0; i < 25; i++) {
            DrawScreenSpaceWaterOverlay(&WaveBGTexObjs[2], WaveBGBubbleX[i], WaveBGBubbleY[i], WaveBGBubbleSize[i],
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
    GXLoadTexObj(&WaveBGDropTexObj, GX_TEXMAP0);
    GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
    GXEnableTexOffsets(GX_TEXCOORD0, GX_FALSE, GX_TRUE);
    for (i = 0; i < 256; i++) {
        particle = &WaveBGParticles[i];
        if (particle->timer >= 0) {
            for (k = 0; k < 1; k++) {
                if (particle->timer > particle->duration || particle->timer + k < 0) {
                    continue;
                }
                particle = &WaveBGParticles[i];
                t = 1.0f - (f32)particle->timer / particle->duration;
                x = 8192.0f * (particle->x0 * (1.0f - t) + particle->x1 * t) / 640.0f;
                y = 6144.0f * (particle->y0 * (1.0f - t) + particle->y1 * t) / 480.0f;
                if (particle->timer < 0) {
                    arc = 1.0f;
                } else {
                    arc = 1.0f - (f32)WaveBGParticles[i].timer / WaveBGParticles[i].duration;
                }
                arc = 2.0f * arc - 1.0f;
                arc = 1.0f - arc * arc;
                size = particle->size;
                frame = ((particle->duration - particle->timer) * 4) / particle->duration;
                GXSetPointSize((s32)(24.0f + arc * (size * 6)), GX_TO_HALF);
                GXBegin(GX_POINTS, GX_VTXFMT0, 1);
                GXPosition3s16(x, 0, y);
                fade = 128.0f + 127.0f * arc;
                GXColor4u8(0xFF, 0xFF, 0xFF, fade);
                GXTexCoord2u8(frame & 1, frame >> 1);
            }
        }
    }
    GXEnableTexOffsets(GX_TEXCOORD0, GX_FALSE, GX_FALSE);
}

void WaveBGDrawVariantD(void) {
    Mtx scale;
    Mtx rot;
    GXColor color;
    s32 i;
    s32 fade;
    s32 frame; // unused, needed for the stack frame size

    GXSetProjection(WaveBGProjMtx, GX_PERSPECTIVE);
    GXLoadPosMtxImm(WaveBGViewMtx, GX_PNMTX0);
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
    GXLoadTexObj(&WaveBGTexObjs[0], GX_TEXMAP0);
    GXLoadTexObj(&WaveBGTexObjs[3], GX_TEXMAP1);
    GXLoadTexObj(&WaveBGTexObjs[4], GX_TEXMAP2);

    // Two layers of the same texture, scrolled and turned at their own speeds.
    MTXScale(scale, 2.0f, 1.0f, 1.0f);
    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * (360.0f * WaveBGTexAngle[0] / 16384.0f));
    MTXConcat(rot, scale, rot);
    rot[0][3] = WaveBGTexAngle[0] / 16384.0f;
    rot[1][3] = WaveBGTime[0] / 16384.0f;
    GXLoadTexMtxImm(rot, GX_TEXMTX0, GX_MTX2x4);
    MTXScale(scale, 8.0f / 3, 2.0f, 1.0f);
    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * (360.0f * WaveBGTexAngle[1] / 16384.0f));
    MTXConcat(rot, scale, rot);
    rot[0][3] = WaveBGTexAngle[1] / 16384.0f;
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

void WaveBG_AddRippleCircle(s32 x, s32 y, s32 radius, s32 strength) {
    s32 gx;
    s32 gy;
    s32 left;
    s32 top;
    s32 right;
    s32 bottom;
    f32 dx;
    f32 dy;

    if (strength > 0x80) {
        strength = 0x80;
    } else if (strength < -0x80) {
        strength = -0x80;
    }
    left = ((x - radius) << 7) / 640;
    top = (y - radius) * RIPPLE_GRID_H / 480;
    right = ((x + radius) << 7) / 640 + 2;
    bottom = (y + radius) * RIPPLE_GRID_H / 480 + 2;
    left = 1 + MAX_ZERO(left - 1);
    left = 126 - MAX_ZERO(126 - left);
    top = 1 + MAX_ZERO(top - 1);
    top = 94 - MAX_ZERO(94 - top);
    right = left + MAX_ZERO(right - left);
    right = 127 - MAX_ZERO(127 - right);
    bottom = top + MAX_ZERO(bottom - top);
    bottom = 95 - MAX_ZERO(95 - bottom);
    for (gy = top; gy < bottom; gy++) {
        for (gx = left; gx < right; gx++) {
            dx = 640.0f * (f32)gx / 128.0f - (f32)x;
            dy = 480.0f * (f32)gy / 96.0f - (f32)y;
            if (dx * dx + dy * dy > (f32)(radius * radius)) {
                continue;
            }
            if (WaveBGRippleGrid[(gy << 7) + gx].height < (strength << 6)) {
                WaveBGRippleGrid[(gy << 7) + gx].height = strength << 6;
            }
            WaveBGRippleGrid[(gy << 7) + gx].velocity = 0;
        }
    }
}

void ShakeWaveBGWater(s32 x, s32 y, s32 radius, s32 strength) {
    WaveBG_AddRippleCircle(x, y, radius, strength);
    WaveBG_SpawnSplashParticlesMaybe(x, y, radius, radius * 2, 8, 0x1E, 0x28, strength * 2, 8);
}

void WaveBG_AddRippleRect(s32 x, s32 y, s32 w, s32 h, s32 strength) {
    s32 gx;
    s32 gy;
    s32 left;
    s32 top;
    s32 right;
    s32 bottom;

    if (strength > 0x80) {
        strength = 0x80;
    } else if (strength < -0x80) {
        strength = -0x80;
    }
    strength <<= 6;
    left = (x << 7) / 640;
    top = y * RIPPLE_GRID_H / 480;
    right = ((x + w) << 7) / 640 + 2;
    bottom = (y + h) * RIPPLE_GRID_H / 480 + 2;
    left = 1 + MAX_ZERO(left - 1);
    left = 126 - MAX_ZERO(126 - left);
    top = 1 + MAX_ZERO(top - 1);
    top = 94 - MAX_ZERO(94 - top);
    right = left + MAX_ZERO(right - left);
    right = 127 - MAX_ZERO(127 - right);
    bottom = top + MAX_ZERO(bottom - top);
    bottom = 95 - MAX_ZERO(95 - bottom);
    for (gy = top; gy < bottom; gy++) {
        for (gx = left; gx < right; gx++) {
            WaveBGRippleGrid[(gy << 7) + gx].height = strength;
            WaveBGRippleGrid[(gy << 7) + gx].velocity = 0;
        }
    }
}

// TODO: 8 wrong lines, registers only: gx and the row offset swap r10 and r11, and the original divides the
// row into a temp (r5) before the multiply into the row's register, where ours divides in place.
// The row computed in the outer loop gives the original's registers (27 to 8), and the address as integer
// arithmetic on a u32 texData keeps the original's (column, row) add in the inner loop; with a u8* texData,
// texData + row is hoisted out of the inner loop (8, 2 masked). No other evidence for the u32: check it.
// The row as one expression (`... / height * texWidth` or `texWidth * (...)`), or `texRow = texWidth * texRow`,
// multiply in the other operand order (29); the sum's other groupings hoist the row too. A `texY` local for the
// quotient, in either operand order or declaration place, is propagated into one expression (29); mwcc_whatif finds
// no decision. The original's quotient and row are two values (r5, r10), ours one variable's web.
// mwcc_explain: no declaration order gives gx and the row; rewrite_search finds nothing that keeps the structure. Before, with the row in the inner loop: every declaration order, the
// grid index spellings, a grid cell pointer, inline helpers, params for the coordinates.
void WaveBG_AddRippleFromTexture(s32 x, s32 y, s32 width, s32 height, s32 strength, GXTexObj* maskTex) {
    s32 texWidth;
    s32 gy;
    s32 leftRaw;
    s32 topRaw;
    u8 mask;
    s32 gx;
    s32 left;
    s32 bottom;
    u32 texData;
    s32 texHeight;
    s32 bottomRaw;
    s32 right;
    s32 rightRaw;
    s32 top;
    s32 texRow;
    s32 texX;

    if (strength > 0x80) {
        strength = 0x80;
    } else if (strength < -0x80) {
        strength = -0x80;
    }
    leftRaw = (x << 7) / 640;
    topRaw = y * RIPPLE_GRID_H / 480;
    rightRaw = ((x + width) << 7) / 640 + 2;
    bottomRaw = (y + height) * RIPPLE_GRID_H / 480 + 2;
    // TODO: the parameters are reused as the mask's grid spans only because it gives the original's saved
    // registers (41 to 27 wrong lines); a separate span local (maskSpanX) reads better but doesn't match.
    width = rightRaw - leftRaw - 1;
    height = bottomRaw - topRaw - 1;
    left = 1 + MAX_ZERO(leftRaw - 1);
    left = 126 - MAX_ZERO(126 - left);
    top = 1 + MAX_ZERO(topRaw - 1);
    top = 94 - MAX_ZERO(94 - top);
    right = left + MAX_ZERO(rightRaw - left);
    right = 127 - MAX_ZERO(127 - right);
    bottom = top + MAX_ZERO(bottomRaw - top);
    bottom = 95 - MAX_ZERO(95 - bottom);
    strength <<= 6;
    texData = (u32)OSPhysicalToCached((u32)GXGetTexObjData(maskTex));
    texWidth = GXGetTexObjWidth(maskTex);
    texHeight = GXGetTexObjHeight(maskTex);
    texWidth = (texWidth + 7) & ~7;
    for (gy = top; gy < bottom; gy++) {
        texRow = texHeight * (gy - topRaw) / height;
        texRow *= texWidth;
        for (gx = left; gx < right; gx++) {
            texX = texWidth * (gx - leftRaw) / width;
            mask = *(u8*)(texData + texX + texRow);
            if (mask != 0) {
                WaveBGRippleGrid[(gy << 7) + gx].height = strength * mask >> 8;
                WaveBGRippleGrid[(gy << 7) + gx].velocity = 0;
            }
        }
    }
}

void WaveBG_SpawnSplashParticlesMaybe(s32 x, s32 y, s32 innerRadius, s32 outerRadius, s32 count, s32 sizeMin, s32 sizeMax, s32 amplitude, s32 life) {
    s32 angle;
    SplashParticle* particle;
    s32 i;
    s32 spawned;
    s32 inner;
    s32 outer;
    f32 spread;
    u32 randA;
    u32 randB;

    RNG_STEP();
    count = count * ((RngState & 0x3F) + 0xC0) / 255;
    spread = 0.25f * (f32)(outerRadius - innerRadius);
    for (i = spawned = 0; i < 256 && spawned < count; i++) {
        particle = &WaveBGParticles[i];
        if (particle->timer < 0) {
            angle = spawned * 0x1000 / count;
            RNG_STEP();
            randA = RngState;
            RNG_STEP();
            randB = RngState;
            RNG_STEP();
            inner = (f32)innerRadius + (f32)(randA & 0xFF) * spread / 255.0f;
            outer = (f32)outerRadius - (f32)(randB & 0xFF) * spread / 255.0f;
            particle->variant = (angle + ((RngState & 0xFF) << 12) / 255 / count) * 8 / 0x1000;
            particle->variant &= 7;
            particle->x0 = (f32)x + (f32)inner * SinTable[(angle + ((RngState & 0xFF) << 12) / 255 / count + 0x400) & 0xFFF];
            particle->y0 = (f32)y + (f32)inner * SinTable[(angle + ((RngState & 0xFF) << 12) / 255 / count) & 0xFFF];
            particle->x1 = (f32)x + (f32)outer * SinTable[(angle + ((RngState & 0xFF) << 12) / 255 / count + 0x400) & 0xFFF];
            particle->y1 = (f32)y + (f32)outer * SinTable[(angle + ((RngState & 0xFF) << 12) / 255 / count) & 0xFFF];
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
    WaveBGTexObjs[4] = WaveBGTexObjs[3];
    if (tex != NULL) {
        WaveBGTexObjs[3] = *tex;
    } else {
        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[3], 3);
    }
}

void SetupWaveBGPerspective(void) {
    GXSetProjection(WaveBGProjMtx, GX_PERSPECTIVE);
    GXLoadPosMtxImm(WaveBGViewMtx, GX_PNMTX0);
}

void WaveBGEnd(void) {
    s32 width;
    s32 alpha;
    GXRenderModeObj* prevMode;
    s32 modeChanged;
    s32 i;
    s32 state;
    GXTexObj tex;

    if ((WaveBGGameState == WAVE_STATE || WaveBGGameState == -1) && (ProgressiveScanPrompt & 3) == 3) {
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
            alpha = 0xFF - MAX_ZERO(WaveBGFadeAlpha);
            alpha = 0xFF - MAX_ZERO(alpha);
            BeginFrameGX();
            GXSetProjection(WaveBGProjMtx, GX_PERSPECTIVE);
            GXLoadPosMtxImm(WaveBGViewMtx, GX_PNMTX0);
            UpdateMusicStream();
            TEXGetGXTexObjFromPalette(WaveBGTexPalette, &tex, 15);
            width = GXGetTexObjWidth(&tex);
            DrawScreenSpaceWaterOverlay(&tex, 210, 129, width, GXGetTexObjHeight(&tex), alpha, 0.0f);
            TEXGetGXTexObjFromPalette(WaveBGTexPalette, &tex, (ProgressiveScanPrompt & 4) ? 14 : 13);
            width = GXGetTexObjWidth(&tex);
            DrawScreenSpaceWaterOverlay(&tex, 207, 211, width, GXGetTexObjHeight(&tex), alpha, 0.0f);
            EndFrameAndPresent();
        }
        VIWaitForRetrace();
        VIWaitForRetrace();
    }
    if (WaveBGTexPalette != NULL) {
        TEXReleasePalette(&WaveBGTexPalette);
        WaveBGTexPalette = NULL;
    }
    if (WaveBGDropTexPalette != NULL) {
        TEXReleasePalette(&WaveBGDropTexPalette);
        WaveBGDropTexPalette = NULL;
    }
    WaveBGActive = 0;
}

u32 RngStateRand(void) {
    RngState = RngState * 0x41C64E6D + 0x3039;
    return RngState;
}
