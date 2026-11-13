#include "types.h"
#include "placeholder.h"
#include <dolphin.h>
#include <libc/math.h>
#include <stdio.h>
#include <string.h>
#include <wr/camera.h>
#include <wr/gamekind.h>
#include <wr/gamestate.h>
#include <wr/guitext.h>
#include <charPipeline/texPalette.h>
#include <wr/filecontents.h>
#include <wr/image.h>
#include <wr/jetski.h>
#include <wr/quickview.h>
#include <wr/qvstruct.h>
#include <wr/racecontext.h>
#include <wr/sprite.h>
#include <wr/stuntscore.h>
#include <wr/wrMain.h>
#include <wr/wrRaceLogic.h>
#include <wr/wrSetCourse.h>
#include <wr/wrSound.h>
#include <wr/wrSoundQueue.h>
#include <wr/wrTutorial.h>
#include <wr/wrStatus.h>

// The race HUD: lap and time displays, the turbo meter, the start lights, the stunt score popups, the course out
// and wrong way warnings, and the multiplayer split screen.

#define MAX_HUMAN_PLAYERS 4
#define M_PI 3.14159265358979323846

extern volatile OSHeapHandle __OSCurrHeap;

extern s32 NextGameState;
extern s16 PlayerWindowToRender;
extern f32 UI_fov_Y;
extern s16 TransitionStateMaybe;
extern f32 HudPulseFactor;
extern s32 CurrentLapRecordMs;
extern s16 RaceControlModeMaybe;
extern s16 NumHumanPlayers;
extern s16 GameKind_80690fe6;
extern u8 PitCrewVoiceEnabledMaybe;
extern s16 CourseOutCountdownVisibleFrames;
extern s16 TutorialCourseOutFadeFrames;
extern Camera Cameras[];
extern s16 StuntTimeLastShownSecond[MAX_HUMAN_PLAYERS];
extern s16 StuntTimeDigitAnimActive[MAX_HUMAN_PLAYERS];
extern JetSki JetSkis[];
extern RaceContext RaceContexts[];
extern s16 CourseId;
extern s16 KeepCourseDataLoadedMaybe;
extern FileContents courseEnvFileContents[];
extern DVDFileInfo courseEnvFileInfo[];

extern Sprite* ReplaySpritePtr;
extern Sprite* LapTimeSpritePtr;
extern Sprite* PlaceSpritePtr;
extern Sprite* HeadIconSpritePtr;
extern Sprite* MessageSpritePtr;
extern Sprite* PauseSpritePtr;
extern TEXPalettePtr MultiPlayerBorderTexPalette;

extern s16 StuntModeNumStuntsPlayer[MAX_HUMAN_PLAYERS];
extern s16 PassedRingsPlayer1[MAX_HUMAN_PLAYERS];
extern s32 StuntModeScorePlayer1[MAX_HUMAN_PLAYERS];
extern s32 StuntModeTimeScorePlayer1[MAX_HUMAN_PLAYERS];
extern s32 StuntModeStuntScorePlayer1[MAX_HUMAN_PLAYERS];
extern s32 StuntModeRingScorePlayer1[MAX_HUMAN_PLAYERS];

// .data

// TODO: placeholder types. The first 4 words look like the player colors (red, green, blue, yellow), the rest like
// the split screen window rectangles; every use is through the pool base (DrawRetireHUD, DrawMultiplayerHUDs).
static u32 lbl_802E36D0[49] = {
    0xFF0000FF, 0x00FF00FF, 0x0000FFFF, 0xFFFF00FF, 0,          0xF0,       0,          0x1400000,  0xA000F0,   0,
    0x1400000,  0xF0,       0x14000F0,  0x1400078,  0,          0xA00078,   0,          0,          0xA00078,   0,
    0,          0,          0,          0x1400168,  0,          0x1E00078,  0,          0,          0x1E00078,  0,
    0,          0,          0,          0,          0,          0x1400168,  0,          0,          0xA00168,   0,
    0,          0,          0,          0,          0,          0,          0,          0,          0x1E00168,
};
// TODO: placeholder types and extents (dtk's objects), used by later functions.
s16 lbl_802E3794[40] = {
    256, 96, 276, 116, 296, 136, 316, 156, 306, 146, 296, 136, 286, 126, 276, 116, 266, 106, 261, 101,
    0,   150, 0,  135, 0,   120, 0,   110, 0,   100, 0,   90,  0,   80,  0,   90,  0,   100, 0,   110,
};
s16 lbl_802E37E4[10] = { 456, 423, 485, 423, 515, 423, 544, 423, 534, 422 };
s16 lbl_802E37F8[10] = { 493, 220, 515, 220, 537, 220, 559, 220, 551, 220 };
s16 lbl_802E380C[42] = {
    183, 220, 205, 220, 227, 220, 249, 220, 241, 220, 563, 559, 560, 559, 560, 559, 559, 560, 96, 137, 178,
    219, 260, 301, 342, 383, 22,  22,  23,  23,  23,  16,  23,  23,  -3,  0,   0,   2,   -1,  -1, -3, -1,
};

// .bss, one pool

static u8 lbl_80632F90[0xB0]; // TODO: placeholder for the objects that the later functions use
static f32 CourseOutDigitScale[MAX_HUMAN_PLAYERS]; // 0xB0
static f32 StuntTimeDigitScale[MAX_HUMAN_PLAYERS]; // 0xC0
static u8 lbl_80633060[0x28]; // 0xD0, TODO: placeholder
static s16 lbl_80633088[0x2F4 / 2]; // 0xF8, TODO: placeholder; [4] is the speedometer's y offset
static QvStruct StartLightsQvStruct; // 0x3EC
static GXTexObj MultiPlayerBorderTexObjs[3]; // 0x410
static QvStruct ArrowQvStruct; // 0x470
static u8 lbl_80633424[0xA0]; // 0x494, TODO: placeholder
StuntScoreNotification StuntScoreNotifications[MAX_HUMAN_PLAYERS][4]; // 0x534
s16 RacersBehindFar[8]; // 0x6F4
s16 RacersBehindMid[8]; // 0x704
s16 RacersBehindNear[8]; // 0x714

s16 NumRacersBehindNear;
s16 NumRacersBehindMid;
s16 NumRacersBehindFar;

void LoadHudSprites(void) {
    LoadMenuSprite(&ReplaySpritePtr, "REPLAY.TPL", 1);
    LoadMenuSprite(&LapTimeSpritePtr, "LAPTIME.TPL", 2);
    LoadMenuSprite(&PlaceSpritePtr, "PLACE.TPL", 3);
    LoadMenuSprite(&HeadIconSpritePtr, "HEADICON.TPL", 5);
    LoadMenuSprite(&MessageSpritePtr, "MESSAGE.TPL", 6);
    LoadMenuSprite(&PauseSpritePtr, "PAUSE.TPL", 4);
}

// Indexed by CourseId. Course 5 has no start signal of its own.
char* StartSignalFilenames[] = {
    "Misc/signal00.bin", "Misc/signal01.bin", "Misc/signal02.bin", "Misc/signal03.bin", "Misc/signal04.bin",
    "Misc/signal04.bin", "Misc/signal06.bin", "Misc/signal07.bin", "Misc/signal08.bin",
};

void LoadStartSignalFile(void) {
    LoadFileAsync(StartSignalFilenames[CourseId], &courseEnvFileContents[10], &courseEnvFileInfo[10], LoadFileCallback);
}

void InitStartSignal(void) {
    FileContents* file;

    if (KeepCourseDataLoadedMaybe == 1) {
        return;
    }
    file = &courseEnvFileContents[10];
    StartLightsQvStruct.scenePtr = (Scene*)((u8*)file->addr + ((u32*)file->addr)[1]);
    StartLightsQvStruct.texPalette = (TEXPalettePtr)((u8*)file->addr + ((u32*)file->addr)[2]);
    StartLightsQvStruct.sceneSizeBytes = (u8*)StartLightsQvStruct.texPalette - (u8*)StartLightsQvStruct.scenePtr;
    UnpackTexPalette(StartLightsQvStruct.texPalette);
    if (QvInitDynamicNODVDLOAD(&StartLightsQvStruct) < 0) {
        OSPanic(__FILE__, 928, "InitStartSignal: error loading signal geo/tpl\n");
    }
}

void FreeStartSignal(void) {
    if (courseEnvFileContents[10].addr != NULL) {
        OSFreeToHeap(__OSCurrHeap, courseEnvFileContents[10].addr);
        courseEnvFileContents[10].addr = NULL;
    }
    if (StartLightsQvStruct.setupDLListP != NULL) {
        OSFreeToHeap(__OSCurrHeap, StartLightsQvStruct.setupDLListP);
    }
    memset(&StartLightsQvStruct, 0, sizeof(QvStruct));
}

void InitArrow(FileContents* file) {
    ArrowQvStruct.scenePtr = (Scene*)((u8*)file->addr + ((u32*)file->addr)[1]);
    ArrowQvStruct.texPalette = (TEXPalettePtr)((u8*)file->addr + ((u32*)file->addr)[2]);
    ArrowQvStruct.sceneSizeBytes = (u8*)ArrowQvStruct.texPalette - (u8*)ArrowQvStruct.scenePtr;
    UnpackTexPalette(ArrowQvStruct.texPalette);
    if (QvInitDynamicNODVDLOAD(&ArrowQvStruct) < 0) {
        OSPanic(__FILE__, 996, "InitArrow: error loading arrow geo/tpl\n");
    }
}

void InitMultiPlayerBorder(FileContents* file) {
    s32 i;

    MultiPlayerBorderTexPalette = file->addr;
    UnpackTexPalette(MultiPlayerBorderTexPalette);
    if (MultiPlayerBorderTexPalette->numDescriptors < 3) {
        OSPanic(__FILE__, 1029, "InitMultiPlayerBorder: MULTI.TPL DOESN'T CONTAIN ENOUGH TEXTURES!\n");
    }
    for (i = 0; i < 3; i++) {
        TEXGetGXTexObjFromPalette(MultiPlayerBorderTexPalette, &MultiPlayerBorderTexObjs[i], i);
        GXInitTexObjLOD(&MultiPlayerBorderTexObjs[i], GX_NEAR, GX_NEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE,
                        GX_ANISO_1);
    }
    GXInitTexObjWrapMode(&MultiPlayerBorderTexObjs[0], GX_MIRROR, GX_MIRROR);
}

void FreeMultiPlayerBorder(void) {
    if (MultiPlayerBorderTexPalette != NULL) {
        TEXReleasePalette(&MultiPlayerBorderTexPalette);
        MultiPlayerBorderTexPalette = NULL;
    }
}

// TODO: fabricated. It puts the .bss globals in their order of first use, until InitRaceTutorialHudState and
// InitRaceHudState are written.
static void PoolOrderPlaceholder(void) {
    StuntScoreNotifications[0][0].kind = 0;
}

// Sets `near`, `mid` or `far` when racer `other` is behind racer `self` in the race and in that distance band, and
// outside the field of view.
// TODO: frame-only: the original frame is 8 bytes bigger, with 4 more bytes below `toOther` and 4 between the
// vectors (maybe a missing inline helper for the three bands).
void ClassifyRacerBehindDistance(s16 self, s16 other, s16* near, s16* mid, s16* far) {
    Vec forward;
    Vec toOther;
    f32 distSq;
    f32 angle;

    forward.x = JetSkis[self].forwardDir.x;
    forward.y = 0.0f;
    forward.z = JetSkis[self].forwardDir.z;
    PSVECNormalize(&forward, &forward);

    toOther.x = JetSkis[self].position.x - JetSkis[other].position.x;
    toOther.y = 0.0f;
    toOther.z = JetSkis[self].position.z - JetSkis[other].position.z;
    distSq = toOther.x * toOther.x + toOther.z * toOther.z;
    PSVECNormalize(&toOther, &toOther);
    angle = acosf(PSVECDotProduct(&toOther, &forward));

    toOther.x = JetSkis[other].position.x - JetSkis[self].position.x;
    toOther.y = 0.0f;
    toOther.z = JetSkis[other].position.z - JetSkis[self].position.z;
    PSVECNormalize(&toOther, &toOther);
    angle = (f32)(180.0 / M_PI) * acosf(PSVECDotProduct(&toOther, &forward));

    *near = (600.0f * 600.0f > distSq && RaceContexts[self].rank < RaceContexts[other].rank) && angle > UI_fov_Y;
    *mid = ((600.0f * 600.0f < distSq && 1000.0f * 1000.0f > distSq) && RaceContexts[self].rank < RaceContexts[other].rank) &&
           angle > UI_fov_Y;
    *far = ((1000.0f * 1000.0f < distSq && 1300.0f * 1300.0f > distSq) && RaceContexts[self].rank < RaceContexts[other].rank) &&
           angle > UI_fov_Y;
}

void CollectRacersBehindByDistance(void) {
    s16 mid;
    s16 far;
    s16 near;
    s16 i;
    s16 rank;

    NumRacersBehindNear = 0;
    NumRacersBehindMid = 0;
    NumRacersBehindFar = 0;
    rank = RaceContexts[PlayerWindowToRender].rank;
    for (i = 1; i < 8; i++) {
        if (rank > RaceContexts[i].rank) {
            continue;
        }
        // TODO: the window's rank, but player 0's position
        ClassifyRacerBehindDistance(0, i, &near, &mid, &far);
        if (far) {
            RacersBehindFar[NumRacersBehindFar] = i;
            NumRacersBehindFar++;
        } else if (mid) {
            RacersBehindMid[NumRacersBehindMid] = i;
            NumRacersBehindMid++;
        } else if (near) {
            RacersBehindNear[NumRacersBehindNear] = i;
            NumRacersBehindNear++;
        }
    }
}

void DrawReplayHUD(void) {
    static s16 alphaFalling = 1;
    static s16 alpha = 255;

    Setup2DRenderState();
    if (NextGameState == DEMO_STATE) {
        ReplaySpritePtr->descriptor = 0;
    } else {
        ReplaySpritePtr->descriptor = 2;
    }
    ReplaySpritePtr->alpha = 255;
    DrawSpriteUntinted(ReplaySpritePtr, 457.0f, 393.0f);
    if (alphaFalling) {
        alpha -= 10;
        if (alpha <= 50) {
            alpha = 50;
            alphaFalling = FALSE;
        }
    } else {
        alpha += 10;
        if (alpha >= 255) {
            alpha = 255;
            alphaFalling = TRUE;
        }
    }
    if (NextGameState == DEMO_STATE) {
        ReplaySpritePtr->descriptor = 1;
    } else {
        ReplaySpritePtr->descriptor = 3;
    }
    ReplaySpritePtr->alpha = alpha;
    DrawSpriteUntinted(ReplaySpritePtr, 457.0f, 393.0f);
}

void DrawTranslucentBlackBackground(void) {
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetNumTevStages(1);
    GXSetNumTexGens(0);
    GXSetTevOp(GX_TEVSTAGE0, GX_PASSCLR);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2s16(0, 0);
    GXColor1u32(0x15151580);
    GXPosition2s16(640, 0);
    GXColor1u32(0x15151580);
    GXPosition2s16(640, 500);
    GXColor1u32(0x15151580);
    GXPosition2s16(0, 500);
    GXColor1u32(0x15151580);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
}

// Draws a time as m'ss"cc, clamped to 9'59"99, pulsing between yellow and gray when `highlight` is set.
// TODO: frame-only: the original has 16 more bytes between `str` and the float-to-int slots; an unused 16-byte
// local declared first (like `char* labels[4]`) matches, but nothing says what it was.
void DrawClassificationRaceTime(s32 timeMs, s32 x, s32 y, BOOL highlight) {
    char str[9];
    u32 color;
    s32 min;
    s32 sec;
    s32 frac;
    s32 r;
    s32 g;
    s32 b;

    if (timeMs < 0) {
        timeMs = 0;
    }
    timeMs = timeMs > 599999 ? 599999 : timeMs;
    min = timeMs / 1000 / 60;
    sec = timeMs / 1000 % 60;
    frac = timeMs % 1000;
    str[0] = min + '0';
    str[1] = '\'';
    str[2] = sec / 10 + '0';
    str[3] = sec % 10 + '0';
    str[4] = '"';
    str[5] = frac / 100 + '0';
    if (timeMs == 0) {
        // TODO: str[8] instead of str[7], so str[7] is left uninitialized (see ../docs/maybe bugs.md)
        str[6] = str[8] = '0';
    } else if (timeMs == 599999) {
        str[6] = str[8] = '9';
    } else {
        str[6] = frac % 100 / 10 + '0';
        str[7] = frac % 10 + '0';
    }
    str[8] = '\0';
    SetFont(8);
    if (highlight) {
        r = 255.0f * (1.0f - HudPulseFactor) + 80.0f * HudPulseFactor;
        g = 200.0f * (1.0f - HudPulseFactor) + 80.0f * HudPulseFactor;
        b = 0.0f * (1.0f - HudPulseFactor) + 80.0f * HudPulseFactor;
        if (TransitionStateMaybe == -1) {
            color = r << 24 | g << 16 | b << 8 | 0xFF;
        } else {
            color = 0xFFF829FF;
        }
    } else {
        color = 0xFFFFFFFF;
    }
    DrawText(x, y, color, str);
}

// Draws the speed in km/h of player `player`: in the split screen windows at (x, y) when `multiplayer` is set,
// otherwise at the bottom right of the screen.
void DrawSpeedometer(s32 player, BOOL multiplayer, s32 x, s32 y) {
    char str[4];
    s16 speed;

    if (RaceControlModeMaybe != 0) {
        speed = 2.7f * JetSkis[player].curSpeed;
        str[0] = speed / 100 + '0';
        str[1] = speed % 100 / 10 + '0';
        str[2] = speed % 10 + '0';
        if (str[0] == '0') {
            str[0] = ' ';
            if (str[1] == '0') {
                str[1] = ' ';
            }
        }
        str[3] = '\0';
        if (multiplayer) {
            SetFont(2);
            if (NumHumanPlayers == 2) {
                DrawTextScaledRightAligned(0.5f, x + 578, y + 180, 0xAEFFE9FF, str);
                MessageSpritePtr->descriptor = 31;
                DrawSpriteUntinted(MessageSpritePtr, x + 543, y + 186);
            } else {
                DrawTextScaledRightAligned(0.5f, x + 268, y + 180, 0xAEFFE9FF, str);
                MessageSpritePtr->descriptor = 31;
                DrawSpriteUntinted(MessageSpritePtr, x + 233, y + 186);
            }
        } else {
            SetFont(2);
            DrawTextScaledRightAligned(0.75f, 535, y + 390 + lbl_80633088[4], 0xAEFFE9FF, str);
            MessageSpritePtr->descriptor = 17;
            DrawSpriteUntinted(MessageSpritePtr, 515.0f, lbl_80633088[4] + 397);
        }
    }
}

// Draws a time as m'ss"cc, clamped to 9'59"99.
// `str` has 8 bytes in the original too: the terminator is written past it, into the caller's back chain.
void DrawHudTotalTime(s32 timeMs) {
    char str[8];
    s32 min;
    s32 sec;
    s32 frac;

    if (timeMs < 0) {
        timeMs = 0;
    }
    if (timeMs > 599999) {
        timeMs = 599999;
    }
    min = timeMs / 1000 / 60;
    sec = timeMs / 1000 % 60;
    frac = timeMs % 1000;
    str[0] = min + '0';
    str[1] = '\'';
    str[2] = sec / 10 + '0';
    str[3] = sec % 10 + '0';
    str[4] = '"';
    str[5] = frac / 100 + '0';
    if (timeMs == 0) {
        str[6] = str[7] = '0';
    } else if (timeMs == 599999) {
        str[6] = str[7] = '9';
    } else {
        str[6] = frac % 100 / 10 + '0';
        str[7] = frac % 10 + '0';
    }
    str[8] = '\0';
    SetFont(2);
    DrawTextRightAligned(610, 65, 0xADDEA5FF, str);
}

// Draws the time of lap `lap` (0 to 2) in the lap list, with "NEW!" when it beats the lap record.
void DrawHudLapTime(s32 lap) {
    char str[9];
    char* labels[3] = { "L1", "L2", "L3" };
    s32 min;
    s32 sec;
    s32 frac;
    s32 timeMs;
    s32 y;
    u32 color;
    s32 r;
    s32 g;
    s32 b;

    timeMs = RaceContexts[PlayerWindowToRender].lapTimes[lap];
    if (timeMs > 0) {
        if (timeMs > 599999) {
            timeMs = 599999;
        }
        min = timeMs / 1000 / 60;
        sec = timeMs / 1000 % 60;
        frac = timeMs % 1000;
        str[0] = min + '0';
        str[1] = '\'';
        str[2] = sec / 10 + '0';
        str[3] = sec % 10 + '0';
        str[4] = '"';
        str[5] = frac / 100 + '0';
        if (timeMs == 0) {
            str[6] = str[7] = '0';
        } else if (timeMs == 599999) {
            str[6] = str[7] = '9';
        } else {
            str[6] = frac % 100 / 10 + '0';
            str[7] = frac % 10 + '0';
        }
        str[8] = '\0';
        SetFont(6);
        y = lap * 24 + 108;
        DrawText(490, y, 0xBEF7FEFF, str);
        DrawText(586, y, 0xBEF7FEFF, labels[lap]);
        if (GameKind.course != 0 && timeMs <= CurrentLapRecordMs) {
            r = 255.0f * (1.0f - HudPulseFactor) + 80.0f * HudPulseFactor;
            g = 200.0f * (1.0f - HudPulseFactor) + 80.0f * HudPulseFactor;
            b = 0.0f * (1.0f - HudPulseFactor) + 80.0f * HudPulseFactor;
            if (TransitionStateMaybe == -1) {
                color = r << 24 | g << 16 | b << 8 | 0xFF;
            } else {
                color = 0xFFC800FF;
            }
            DrawText(435, y, color, "NEW!");
        }
    }
}

// Draws a lap split as +m'ss"cc or -m'ss"cc, clamped to 9'59"99.
// TODO: frame-only: the original has 24 more bytes between `str` and the float-to-int slots.
void DrawLapSplitDiff(s32 timeMs, BOOL behind) {
    char str[10];
    s32 min;
    s32 sec;
    s32 frac;
    u32 color;
    s32 r;
    s32 g;
    s32 b;

    if (timeMs < 0) {
        timeMs = 0;
    }
    timeMs = timeMs > 599999 ? 599999 : timeMs;
    min = timeMs / 1000 / 60;
    sec = timeMs / 1000 % 60;
    frac = timeMs % 1000;
    str[0] = behind ? '+' : '-';
    str[1] = min + '0';
    str[2] = '\'';
    str[3] = sec / 10 + '0';
    str[4] = sec % 10 + '0';
    str[5] = '"';
    str[6] = frac / 100 + '0';
    if (timeMs == 0) {
        str[7] = str[8] = '0';
    } else if (timeMs == 599999) {
        str[7] = str[8] = '9';
    } else {
        str[7] = frac % 100 / 10 + '0';
        str[8] = frac % 10 + '0';
    }
    str[9] = '\0';
    SetFont(8);
    r = 255.0f * (1.0f - HudPulseFactor) + 80.0f * HudPulseFactor;
    g = 200.0f * (1.0f - HudPulseFactor) + 80.0f * HudPulseFactor;
    b = 0.0f * (1.0f - HudPulseFactor) + 80.0f * HudPulseFactor;
    if (TransitionStateMaybe == -1) {
        color = r << 24 | g << 16 | b << 8 | 0xFF;
    } else {
        color = 0xFFF829FF;
    }
    DrawText(272, 160, color, str);
}

void AddStuntScoreNotification(s16 player, s32 kind, s32 points, s32 raised) {
    s16 i;
    StuntScoreNotification* n;

    if (kind == 2) {
        StuntModeNumStuntsPlayer[player]++;
    } else if (kind == 3) {
        PassedRingsPlayer1[player]++;
    }
    for (i = 0; i < 4; i++) {
        if (StuntScoreNotifications[player][i].kind == 0) {
            break;
        }
    }
    if (i >= 4) {
        i = 0;
    }
    n = &StuntScoreNotifications[player][i];
    n->kind = kind;
    n->points = points;
    n->yOffset = 0;
    n->xOffset = 0;
    n->ageFrames = 0;
    n->yVelocity = -8;
    if (raised == 0) {
        n->yBaseOffset = 0;
    } else {
        n->yBaseOffset = -32;
    }
}

// Draws the last seconds of the stunt mode time limit in big digits, which pop up each second.
// TODO: frame-only: `str` is at 0x10 in the original and at 0xC here, in a frame of the same size.
void DrawStuntTimeCountdownHUD(s32 player) {
    char str[8];
    RaceContext* ctx = &RaceContexts[player];
    s16 sec = ctx->stuntModeRemainingTimeMs / 1000;

    if (ctx->stuntModeRemainingTimeMs / 1000.0f <= 5.0f && !ctx->raceFinished && !ctx->retireStatus &&
        !ctx->isOutOfCourse) {
        if (sec != StuntTimeLastShownSecond[player]) {
            StuntTimeDigitAnimActive[player] = TRUE;
            StuntTimeDigitScale[player] = 0.1f;
            StuntTimeLastShownSecond[player] = sec;
        }
        if (GameKind.numPlayers > 1) {
            switch (GameKind.numPlayers) {
            case 2:
                if (player == 0) {
                    sprintf(str, "%d\n", sec);
                    SetFont(7);
                    DrawTextScaledCentered(StuntTimeDigitScale[player], 320, 200, 0xFFFFFFFF, str);
                } else {
                    sprintf(str, "%d\n", sec);
                    SetFont(7);
                    DrawTextScaledCentered(StuntTimeDigitScale[player], 320, 182, 0xFFFFFFFF, str);
                }
                break;
            case 3:
            case 4:
                if (player == 0 || player == 1) {
                    sprintf(str, "%d\n", sec);
                    SetFont(7);
                    DrawTextScaledCentered(StuntTimeDigitScale[player], 320, 200, 0xFFFFFFFF, str);
                } else {
                    sprintf(str, "%d\n", sec);
                    SetFont(7);
                    DrawTextScaledCentered(StuntTimeDigitScale[player], 320, 180, 0xFFFFFFFF, str);
                }
                break;
            }
        } else {
            sprintf(str, "%d\n", sec);
            SetFont(7);
            DrawTextScaledCentered(StuntTimeDigitScale[player], 320, 170, 0xFFFFFFFF, str);
        }
    }
}

// TODO: registers and scheduling: the original computes `n` first and keeps it in r3, and builds the four score
// addresses in another order. The control flow matches.
void UpdateStuntScoreNotifications(s16 player) {
    StuntScoreNotification* n = StuntScoreNotifications[player];
    s16 i;
    s32 dx;

    for (i = 0; i < 4; i++, n++) {
        if (n->kind == 0) {
            continue;
        }
        n->yOffset += n->yVelocity;
        if (n->yVelocity >= -8) {
            n->yVelocity++;
        }
        if (n->yOffset >= 0) {
            n->yVelocity = -20;
            n->yOffset = 0;
        }
        if (n->yVelocity == -20) {
            if (GameKind.numCharacters == 2) {
                dx = 60;
            } else {
                dx = 20;
            }
            n->xOffset -= dx;
        }
        if (++n->ageFrames >= 23) {
            if ((StuntModeScorePlayer1[player] += n->points) > 99999) {
                StuntModeScorePlayer1[player] = 99999;
            }
            switch (n->kind) {
            case 1:
                if ((StuntModeTimeScorePlayer1[player] += n->points) > 99999) {
                    StuntModeTimeScorePlayer1[player] = 99999;
                }
                break;
            case 2:
                if ((StuntModeStuntScorePlayer1[player] += n->points) > 99999) {
                    StuntModeStuntScorePlayer1[player] = 99999;
                }
                break;
            case 3:
                if ((StuntModeRingScorePlayer1[player] += n->points) > 99999) {
                    StuntModeRingScorePlayer1[player] = 99999;
                }
                break;
            }
            n->kind = 0;
        }
    }
}

// Starts the course out countdown of each human player who leaves the course or stays beached, and retires them
// when it runs out (in the tutorial, it fades out and ends the lesson instead).
// TODO: the original frame is 8 bytes bigger, loads the position before the CourseId tests, and keeps the jet ski
// in r30 and the context in r29 (swapped here); x/z locals, pointer locals and flag types changed nothing.
void UpdateCourseOutCountdown(void) {
    s16 i;
    s16 beached;
    BOOL canBeach;
    s16 outside;

    for (i = 0; i < NumHumanPlayers; i++) {
        if (RaceContexts[i].retireStatus || RaceContexts[i].raceFinished) {
            continue;
        }
        beached = FALSE;
        canBeach = FALSE;
        if (CourseId != 7 && CourseId != 8) {
            canBeach = TRUE;
        }
        if (canBeach && JetSkis[i].framesBeached > 120) {
            beached = TRUE;
        }
        outside = CheckPosIsOutOfCourse(JetSkis[i].position.x, JetSkis[i].position.z) || beached;
        if (RaceContexts[i].isOutOfCourse) {
            if (!outside) {
                RaceContexts[i].isOutOfCourse = FALSE;
            } else if (JetSkis[i].anim != ANIM_FALLEN && JetSkis[i].anim != ANIM_GET_UP_FAST &&
                       JetSkis[i].anim != ANIM_GET_UP_STRUGGLE) {
                if (RaceContexts[i].courseOutCountdownFrames > 0) {
                    if (RaceContexts[i].courseOutCountdownFrames <= CourseOutCountdownVisibleFrames) {
                        if (RaceContexts[i].courseOutCountdownFrames == CourseOutCountdownVisibleFrames) {
                            if (beached) {
                                if (PitCrewVoiceEnabledMaybe) {
                                    QueueVoiceSfx(3, 0, 2, 0, 2, 0);
                                }
                            } else if (PitCrewVoiceEnabledMaybe) {
                                QueueVoiceSfx(4, 0, 2, 0, 2, 0);
                            }
                        } else if (RaceContexts[i].courseOutCountdownFrames % 30 == 0) {
                            PlaySfx(21, 127, 255);
                        }
                    }
                    RaceContexts[i].courseOutCountdownFrames--;
                } else if (RaceContexts[i].courseOutCountdownFrames == 0) {
                    if (GameKind_80690fe6 != 5) {
                        RetirePlayer(&RaceContexts[i]);
                        CourseOutDigitScale[i] = 0.1f;
                    } else if (TutorialCourseOutFadeFrames == -1) {
                        TutorialCourseOutFadeFrames = 60;
                    }
                }
            }
        } else if (outside) {
            RaceContexts[i].isOutOfCourse = TRUE;
            RaceContexts[i].courseOutCountdownFrames = CourseOutCountdownVisibleFrames + 30;
            if (RaceContexts[i].courseOutCountdownFrames % 30 == 0) {
                PlaySfx(21, 127, 255);
            }
        }
    }
    if (GameKind.kind == 5) {
        if (TutorialCourseOutFadeFrames > 0) {
            TutorialCourseOutFadeFrames--;
        } else if (TutorialCourseOutFadeFrames == 0) {
            TutorialPhaseRequest = 0;
            MarkTutorialLessonCleared();
            TutorialCourseOutFadeFrames = -1;
        }
    }
}

// Draws the 3D wrong way arrow in front of the camera of the window being rendered.
// TODO: frame-only: the original frame is 8 bytes bigger, above `view` (all local offsets match).
void DrawWrongWayArrow(void) {
    Mtx view;
    Mtx mtx;
    Mtx rot;
    Mtx44 proj;
    Vec eye;
    Vec up = { 0.0f, 1.0f, 0.0f };
    Vec target;
    GXColor color = { 255, 0, 0, 255 };
    RaceContext* ctx;

    if (GameKind_80690fe6 == 7 || GameKind_80690fe6 == 4) {
        return;
    }
    ctx = &RaceContexts[PlayerWindowToRender];
    if (ctx->numFramesWrongWay == 0 || ctx->raceFinished || ctx->retireStatus) {
        return;
    }
    eye.x = Cameras[PlayerWindowToRender].camPos.x;
    eye.y = Cameras[PlayerWindowToRender].camPos.y;
    eye.z = Cameras[PlayerWindowToRender].camPos.z;
    target.x = Cameras[PlayerWindowToRender].camForward.x;
    target.y = 0.0f;
    target.z = Cameras[PlayerWindowToRender].camForward.z;
    PSVECAdd(&eye, &target, &target);
    C_MTXLookAt(view, &eye, &up, &target);
    MTXPerspective(proj, UI_fov_Y, 4.0f / 3.0f, 16.0f, 4096.0f);
    GXSetProjection(proj, GX_PERSPECTIVE);
    color.r = RaceContexts[PlayerWindowToRender].arrowColorR;
    color.g = RaceContexts[PlayerWindowToRender].arrowColorG;
    color.b = RaceContexts[PlayerWindowToRender].arrowColorB;
    color.a = RaceContexts[PlayerWindowToRender].arrowOpacity;
    GXSetChanMatColor(GX_COLOR0A0, color);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_REG, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetCullMode(GX_CULL_FRONT);
    MTXRotRad(rot, 'x', (f32)(20.0 * M_PI / 180.0));
    PSMTXConcat(ctx->someMatrix, rot, mtx);
    PSMTXConcat(view, mtx, mtx);
    GXLoadPosMtxImm(mtx, GX_PNMTX0);
    DrawQvObject(&ArrowQvStruct, 0);
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXSetProjection(Cameras[PlayerWindowToRender].projMtx, GX_PERSPECTIVE);
}
