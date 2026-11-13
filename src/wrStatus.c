#include "types.h"
#include "placeholder.h"
#include <dolphin.h>
#include <libc/math.h>
#include <string.h>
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
#include <wr/wrStatus.h>

// The race HUD: lap and time displays, the turbo meter, the start lights, the stunt score popups, the course out
// and wrong way warnings, and the multiplayer split screen.

#define MAX_HUMAN_PLAYERS 4
#define M_PI 3.14159265358979323846

extern volatile OSHeapHandle __OSCurrHeap;

extern s32 NextGameState;
extern s16 PlayerWindowToRender;
extern f32 UI_fov_Y;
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

static u8 lbl_80632F90[0x3EC]; // TODO: placeholder for the objects that the later functions use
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

// Draws a time as m'ss"cc, clamped to 9'59"99.
// TODO: the frame matches, but the original schedules the divisions in another order (43 wrong lines).
// `str` has 8 bytes in the original too: the terminator is written past it, into the caller's back chain.
void DrawHudTotalTime(s32 timeMs) {
    char str[8];
    s32 sec;
    s32 frac;

    if (timeMs < 0) {
        timeMs = 0;
    }
    if (timeMs > 599999) {
        timeMs = 599999;
    }
    sec = timeMs / 1000 % 60;
    frac = timeMs % 1000;
    str[0] = timeMs / 1000 / 60 + '0';
    str[1] = '\'';
    str[2] = sec / 10 + '0';
    str[3] = sec % 10 + '0';
    str[4] = '"';
    str[5] = frac / 100 + '0';
    if (timeMs == 0) {
        str[7] = str[6] = '0';
    } else if (timeMs == 599999) {
        str[7] = str[6] = '9';
    } else {
        str[6] = frac % 100 / 10 + '0';
        str[7] = frac % 10 + '0';
    }
    str[8] = '\0';
    SetFont(2);
    DrawTextRightAligned(610, 65, 0xADDEA5FF, str);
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
