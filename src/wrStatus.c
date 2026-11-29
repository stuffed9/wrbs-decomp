#include "types.h"
#include "placeholder.h"
#include <dolphin.h>
#include <libc/math.h>
#include <musyx.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <wr/buoy.h>
#include <wr/camera.h>
#include <wr/gamekind.h>
#include <wr/gamestate.h>
#include <wr/guitext.h>
#include <charPipeline/texPalette.h>
#include <wr/filecontents.h>
#include <wr/image.h>
#include <wr/jetski.h>
#include <wr/mathUnk_8009AA40.h>
#include <wr/quickview.h>
#include <wr/qvstruct.h>
#include <wr/racecontext.h>
#include <wr/sprite.h>
#include <wr/timerecord.h>
#include <wr/stuntscore.h>
#include <wr/wrMain.h>
#include <wr/wrRaceLogic.h>
#include <wr/wrRumble.h>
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

extern s16 lbl_80691988;
extern s16 LastSeenLapP1;
extern f32 LapBannerTimerP1;
extern f32 lbl_8069198C;
extern s16 LastSeenLapPerPlayer[MAX_HUMAN_PLAYERS];
extern s32 ShowLapSplitVsRival;
extern s32 LapSplitRivalPlayerId;
extern s32 LapSplitDiffVsRival;
extern s16 HudPulseFalling;
extern s16 HudPulseAlpha;
extern s16 HudSlowPulseFalling;
extern s16 HudSlowPulseAlpha;
extern s32 lbl_80691E40;
extern BOOL IsRaceEndLeaderboardCameraActive;
extern s16 lbl_806918C8;
extern s32 lbl_806918D0;
extern s16 ChampionshipSplitPopupPending;
extern s16 lbl_80691968;
extern f32 lbl_806919B0;
extern f32 GameStateTimer;
extern s16 lbl_80691930;
extern s16 lbl_8069194C;
extern s16 lbl_80691950[MAX_HUMAN_PLAYERS];
extern s16 RetireBannerDelayFrames[MAX_HUMAN_PLAYERS];
extern s16 EndBannerState[MAX_HUMAN_PLAYERS];
extern s16 EndBannerIntroFrames[MAX_HUMAN_PLAYERS];
extern s16 EndBannerHoldFrames[MAX_HUMAN_PLAYERS];
extern s16 EndBannerAlpha[MAX_HUMAN_PLAYERS];
extern s16 CourseOutLastShownSecond[MAX_HUMAN_PLAYERS];
extern s16 CourseOutDigitHoldFrames[MAX_HUMAN_PLAYERS];
extern s16 CourseOutDigitAnimActive[MAX_HUMAN_PLAYERS];
extern s16 CourseOutDigitAlpha[MAX_HUMAN_PLAYERS];
extern s16 StuntTimeDigitHoldFrames[MAX_HUMAN_PLAYERS];
extern s16 StuntTimeDigitAlpha[MAX_HUMAN_PLAYERS];
extern s8 ClassificationRowDelay[8];
extern s8 ClassificationIconPopFrame[8];
extern s16 lbl_806918CC;
extern s16 lbl_806918CA;
extern s16 TimeExtendBannerFrames;
extern u32 StartCountdownFramesPerStep;
extern s32 StartCountdownPhase;
extern s32 StartCountdownFramesLeftMaybe;
extern s32 lbl_806919DC;
extern s32 lbl_806919E0;
extern u8 lbl_806919C8[4];
extern s16 IsStuntMode;
extern s16 NumBuoys;
extern Buoy TrackBuoyArray[];
extern u32 GameStateFrameCounter;
extern s16 CourseDifficulty;
extern u32 OpeningStartSfx;
extern s32 NumCharactersInRace;
extern s32 RacePhaseMaybe;
extern s8 StartBoostHandledFlags[8];
extern u8 lbl_806908B2;
extern s16 lbl_80691460;
extern TimeRecord BestTimeRecordsNormal[10][3];
extern TimeRecord BestTimeRecordsHard[10][3];
extern TimeRecord BestTimeRecordsExpert[10][3];
extern s32 Menu2DYOffset;
extern GXRenderModeObj* pRenderMode;
extern s16 MaxBuoyMisses;
extern s32 MenuFadeAlpha;
extern u32 ScreenTransitionFlags;
extern f32 HudSlowPulseFactor;
extern Mtx44 lbl_803462F4; // orthographic projection for the HUD

// Defined later in this file.
void DrawLapSplitDiff(s32 timeMs, BOOL behind);
void DrawRetireHUD(s32 window);
void DrawChampionshipRaceHUD(s32 window);
void DrawTimeAttackRaceHUD(s32 window);
void DrawChampionshipRaceEndClassificationHUD(void);
void DrawStuntModeRaceHUD(s32 player);
void DrawSpeedometer(s32 player, BOOL multiplayer, s32 x, s32 y);
void DrawCourseOutCountdownHUD(s32 player);
void DrawStartLights(void);
void DrawWrongWayArrow(void);
void DrawHudTotalTime(s32 timeMs);
void DrawHudLapTime(s32 lap);
void DrawBuoyMissMarkersHUD(s32 player);
void DrawHeadIconGridHUD(void);
void DrawRacersBehindIndicatorsHUD(void);

extern s32 lbl_80691828; // wrPause.c: set on retiring
extern s16 lbl_80691860; // wrRace.c
extern s32 lbl_80691998;
extern s32 SplitDeltaMs; // wrRaceLogic.c
extern s16 SplitPopupRivalCharacter;
extern s16 lbl_80691988; // the rank shown by DrawChampionshipRaceHUD
extern f32 lbl_8069198C; // its scale

// The animation of one racer's head icon in the rank grid (UpdateHeadIconGridAnim).
typedef struct HeadIconGridAnim {
    s16 state; // 0x0
    s16 shownRank; // 0x2
    u16 x; // 0x4
    u16 y; // 0x6
    u16 targetX; // 0x8
    u16 targetY; // 0xA
    s16 delay; // 0xC
    s16 pulseActive; // 0xE
    s16 pulseGrowing; // 0x10
    f32 pulse; // 0x14
} HeadIconGridAnim;

typedef struct HudPos {
    u16 x;
    u16 y;
} HudPos;

// .rodata

// The slots of the rank grid, by rank.
const HudPos HeadIconGridSlotPositions[8] = {
    { 530, 111 }, { 565, 144 }, { 530, 177 }, { 565, 210 }, { 530, 243 }, { 565, 276 }, { 530, 309 }, { 565, 342 },
};
// The rows of the end of race classification, by rank (DrawChampionshipRaceEndClassificationHUD).
const HudPos ClassificationSlotPositions[8] = {
    { 530, 51 }, { 565, 96 }, { 530, 141 }, { 565, 186 }, { 530, 231 }, { 565, 276 }, { 530, 321 }, { 565, 366 },
};

// The "RETIRE" letters of MESSAGE.TPL that DrawCourseOutCountdownHUD draws, and their x positions.
const s16 RetireLetterDescriptors[6] = { 35, 33, 36, 34, 35, 33 };
const s16 RetireLetterX[6] = { 201, 248, 291, 333, 362, 409 };
// The color of the lap number's banner, by lap.
const u32 LapBannerColors[4] = { 0x4E5CFAFF, 0x4E5CFAFF, 0xFED73BFF, 0xCF0029FF };
// The scale added to a head icon as it pops into the classification, by frame.
const f32 ClassificationIconPopScale[8] = { 0.0f, 0.1f, 0.2f, 0.3f, 0.3f, 0.2f, 0.1f, 0.0f };

// .data

// TODO: placeholder types. The first 4 words look like the player colors (red, green, blue, yellow), the rest like
// the split screen window rectangles; every use is through the pool base (DrawRetireHUD, DrawMultiplayerHUDs).
static u32 lbl_802E36D0[4] = { 0xFF0000FF, 0x00FF00FF, 0x0000FFFF, 0xFFFF00FF };
// Where DrawMultiplayerHUDs draws each split screen HUD, by layout: 0-1 for 2 players, 2-4 for 3, 5-8 for 4.
static HudPos MultiplayerHudPos[9] = {
    { 0, 0 }, { 0, 240 }, { 0, 0 }, { 320, 0 }, { 160, 240 }, { 0, 0 }, { 320, 0 }, { 0, 240 }, { 320, 240 },
};
// TODO: placeholder types.
static u32 lbl_802E3704[36] = {
    0x1400078,  0,          0xA00078,   0,          0,          0xA00078,   0,          0,          0,          0,
    0x1400168,  0,          0x1E00078,  0,          0,          0x1E00078,  0,          0,          0,          0,
    0,          0,          0x1400168,  0,          0,          0xA00168,   0,          0,          0,          0,
    0,          0,          0,          0,          0,          0x1E00168,
};
// TODO: placeholder types and extents (dtk's objects), used by later functions.
u16 lbl_802E3794[20][2] = {
    256, 96, 276, 116, 296, 136, 316, 156, 306, 146, 296, 136, 286, 126, 276, 116, 266, 106, 261, 101,
    0,   150, 0,  135, 0,   120, 0,   110, 0,   100, 0,   90,  0,   80,  0,   90,  0,   100, 0,   110,
};
// The turbo meter's pips (DrawTurboHUD draws the first 4).
u16 TurboPipPositions[5][2] = { { 456, 423 }, { 485, 423 }, { 515, 423 }, { 544, 423 }, { 534, 422 } };
// The turbo pips of the split screen windows, right side (layouts 0 and 1) and left side.
u16 TurboPipPositionsMultiRight[5][2] = { { 493, 220 }, { 515, 220 }, { 537, 220 }, { 559, 220 }, { 551, 220 } };
u16 TurboPipPositionsMultiLeft[5][2] = { { 183, 220 }, { 205, 220 }, { 227, 220 }, { 249, 220 }, { 241, 220 } };
s16 lbl_802E3820[32] = {
    563, 559, 560, 559, 560, 559, 559, 560, 96, 137, 178,
    219, 260, 301, 342, 383, 22,  22,  23,  23,  23,  16,  23,  23,  -3,  0,   0,   2,   -1,  -3, -1, -1,
};

// .bss, one pool

// TODO: most names and types here are placeholders. The layout comes from InitRaceHudState; the gaps are objects
// that only the draw functions use.
static f32 BuoyMissMarkerScale[8][5]; // 0x0
static f32 EndBannerScale[MAX_HUMAN_PLAYERS]; // 0xA0
static f32 CourseOutDigitScale[MAX_HUMAN_PLAYERS]; // 0xB0
static f32 StuntTimeDigitScale[MAX_HUMAN_PLAYERS]; // 0xC0
static s16 MissMarkerPopFrame[MAX_HUMAN_PLAYERS][5]; // 0xD0, the frame of each buoy miss marker's pop
static s16 lbl_80633088[7]; // 0xF8, [4] is the speedometer's y offset
static s16 lbl_80633098[8]; // 0x108, the speed of each HUD part sliding off
static s16 lbl_806330A8[8]; // 0x118, the slide's acceleration, by player; TODO: the size is a guess
static s16 lbl_806330B8[7]; // 0x128
static s16 lbl_806330C8[7]; // 0x138
static s16 lbl_806330D8[6]; // 0x148
static s16 lbl_806330E4[6]; // 0x154
static f32 LapBannerTimerPerPlayer[MAX_HUMAN_PLAYERS]; // 0x160
static s16 lbl_80633100[8]; // 0x170
static s16 lbl_80633110[8]; // 0x180
static f32 lbl_80633120[8]; // 0x190
static s32 lbl_80633140[4]; // 0x1B0, TODO: placeholder
static s16 BuoyMissSlideTargetX[8]; // 0x1C0, TODO: the size is a guess
static f32 BuoyMissSlideProgress[8]; // 0x1D0, TODO: the size is a guess
static s16 lbl_80633180[8]; // 0x1F0
static s32 lbl_80633190[20]; // 0x200, TODO: placeholder
static s16 lbl_806331E0[MAX_HUMAN_PLAYERS][5]; // 0x250
static s32 lbl_80633208[10]; // 0x278, TODO: placeholder
static s32 BuoyMissSlideFrames[MAX_HUMAN_PLAYERS]; // 0x2A0
static s32 lbl_80633240[MAX_HUMAN_PLAYERS]; // 0x2B0
static s32 BuoyMissSlideState[MAX_HUMAN_PLAYERS]; // 0x2C0
static s32 HudDisplayedTurboMeter[8]; // 0x2D0
static s32 lbl_80633280[7]; // 0x2F0, TODO: placeholder
static f32 SmthStartBoostFloat[8]; // 0x30C
static HeadIconGridAnim HeadIconGridAnims[8]; // 0x32C
static QvStruct StartLightsQvStruct; // 0x3EC
static GXTexObj MultiPlayerBorderTexObjs[3]; // 0x410
static QvStruct ArrowQvStruct; // 0x470
static s32 BuoyMissMarkerState[8][5]; // 0x494
StuntScoreNotification StuntScoreNotifications[MAX_HUMAN_PLAYERS][4]; // 0x534
s16 RacersBehindFar[8]; // 0x6F4
s16 RacersBehindMid[8]; // 0x704
s16 RacersBehindNear[8]; // 0x714

s16 NumRacersBehindNear;
s16 NumRacersBehindMid;
s16 NumRacersBehindFar;
extern u8 RacerNearBehindFlags_Unused[8];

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

// Resets the HUD state at the start of a tutorial lesson: InitRaceHudState without the stunt score popups and the
// start countdown.
void InitRaceTutorialHudState(void) {
    s16 i;
    s16 j;

    lbl_80691988 = RaceContexts[0].rank;
    LastSeenLapP1 = RaceContexts[0].currentLap;
    LapBannerTimerP1 = 1.0f;
    lbl_8069198C = 1.0f;
    for (i = 0; i < MAX_HUMAN_PLAYERS; i++) {
        // TODO: the rank, not the lap
        LastSeenLapPerPlayer[i] = RaceContexts[i].rank;
        LapBannerTimerPerPlayer[i] = 1.0f;
    }
    ShowLapSplitVsRival = 0;
    IsRaceEndLeaderboardCameraActive = FALSE;
    lbl_806918C8 = 0;
    lbl_806918D0 = 0;
    ChampionshipSplitPopupPending = 0;
    for (i = 0; i < 8; i++) {
        lbl_80633180[i] = 0;
        for (j = 0; j < 5; j++) {
            BuoyMissMarkerState[i][j] = 0;
            BuoyMissMarkerScale[i][j] = 0.1f;
        }
        SmthStartBoostFloat[i] = 0.0f;
        HudDisplayedTurboMeter[i] = 0;
        // TODO: BuoyMissSlideState has 4 entries, so this also clears HudDisplayedTurboMeter[0..3] (see ../docs/maybe bugs.md)
        BuoyMissSlideState[i] = 0;
        HeadIconGridAnims[i].state = 1;
        HeadIconGridAnims[i].shownRank = RaceContexts[i].rank;
        HeadIconGridAnims[i].x = HeadIconGridAnims[i].targetX =
            HeadIconGridSlotPositions[HeadIconGridAnims[i].shownRank].x;
        // TODO: targetX instead of targetY, so targetY is not set (see ../docs/maybe bugs.md)
        HeadIconGridAnims[i].y = HeadIconGridAnims[i].targetX =
            HeadIconGridSlotPositions[HeadIconGridAnims[i].shownRank].y;
        HeadIconGridAnims[i].pulseActive = FALSE;
    }
    lbl_80691968 = 0;
    lbl_806919B0 = GameStateTimer;
    lbl_80691930 = 0;
    lbl_8069194C = 0;
    for (j = 0; j < 7; j++) {
        lbl_80633088[j] = 0;
        lbl_806330C8[j] = 0;
    }
    lbl_80691950[0] = lbl_80691950[1] = lbl_80691950[2] = lbl_80691950[3] = 0;
    RetireBannerDelayFrames[0] = RetireBannerDelayFrames[1] = RetireBannerDelayFrames[2] = RetireBannerDelayFrames[3] = 0;
    lbl_806330B8[0] = 8;
    lbl_806330B8[1] = 6;
    lbl_806330B8[2] = 7;
    lbl_806330B8[3] = 1;
    lbl_806330B8[4] = 0;
    lbl_806330B8[5] = 4;
    lbl_806330B8[6] = 45;
    for (i = 0; i < 6; i++) {
        lbl_806330D8[i] = 0;
        lbl_806330E4[i] = rand() % 15 + 8;
    }
    for (i = 0; i < MAX_HUMAN_PLAYERS; i++) {
        BuoyMissSlideFrames[i] = 0;
        lbl_80633240[i] = 0;
        EndBannerState[i] = 0;
        EndBannerIntroFrames[i] = 0;
        EndBannerHoldFrames[i] = 0;
        CourseOutLastShownSecond[i] = 0;
        StuntTimeLastShownSecond[i] = 0;
        EndBannerScale[i] = 0.1f;
        EndBannerAlpha[i] = 255;
        CourseOutDigitHoldFrames[i] = 0;
        CourseOutDigitAnimActive[i] = FALSE;
        CourseOutDigitScale[i] = 0.1f;
        CourseOutDigitAlpha[i] = 255;
        StuntTimeDigitHoldFrames[i] = 0;
        StuntTimeDigitAnimActive[i] = FALSE;
        StuntTimeDigitScale[i] = 0.1f;
        StuntTimeDigitAlpha[i] = 255;
        for (j = 0; j < 5; j++) {
            MissMarkerPopFrame[i][j] = 0;
        }
    }
    for (j = 0; j < 8; j++) {
        lbl_80633110[j] = 0;
        lbl_80633100[j] = 1;
        lbl_80633120[j] = 2.0f;
        ClassificationRowDelay[j] = 5;
        ClassificationIconPopFrame[j] = 0;
    }
    TutorialCourseOutFadeFrames = -1;
    CourseOutCountdownVisibleFrames = 179;
}

// Resets the HUD state at the start of a race.
void InitRaceHudState(void) {
    s16 i;
    s16 j;

    lbl_80691988 = RaceContexts[0].rank;
    LastSeenLapP1 = RaceContexts[0].currentLap;
    LapBannerTimerP1 = 1.0f;
    lbl_8069198C = 1.0f;
    for (i = 0; i < MAX_HUMAN_PLAYERS; i++) {
        LastSeenLapPerPlayer[i] = RaceContexts[i].rank;
        LapBannerTimerPerPlayer[i] = 1.0f;
    }
    ShowLapSplitVsRival = 0;
    IsRaceEndLeaderboardCameraActive = FALSE;
    lbl_806918C8 = 0;
    lbl_806918D0 = 0;
    ChampionshipSplitPopupPending = 0;
    for (i = 0; i < 8; i++) {
        lbl_80633180[i] = 0;
        for (j = 0; j < 5; j++) {
            BuoyMissMarkerState[i][j] = 0;
            BuoyMissMarkerScale[i][j] = 0.1f;
        }
        SmthStartBoostFloat[i] = 0.0f;
        HudDisplayedTurboMeter[i] = 0;
        BuoyMissSlideState[i] = 0;
        HeadIconGridAnims[i].state = 1;
        HeadIconGridAnims[i].shownRank = RaceContexts[i].rank;
        HeadIconGridAnims[i].x = HeadIconGridAnims[i].targetX =
            HeadIconGridSlotPositions[HeadIconGridAnims[i].shownRank].x;
        HeadIconGridAnims[i].y = HeadIconGridAnims[i].targetX =
            HeadIconGridSlotPositions[HeadIconGridAnims[i].shownRank].y;
        HeadIconGridAnims[i].pulseActive = FALSE;
    }
    lbl_80691968 = 0;
    lbl_806919B0 = GameStateTimer;
    lbl_80691930 = 0;
    lbl_8069194C = 0;
    for (j = 0; j < 7; j++) {
        lbl_80633088[j] = 0;
        lbl_806330C8[j] = 0;
    }
    lbl_80691950[0] = lbl_80691950[1] = lbl_80691950[2] = lbl_80691950[3] = 0;
    RetireBannerDelayFrames[0] = RetireBannerDelayFrames[1] = RetireBannerDelayFrames[2] = RetireBannerDelayFrames[3] = 0;
    lbl_806330B8[0] = 8;
    lbl_806330B8[1] = 6;
    lbl_806330B8[2] = 7;
    lbl_806330B8[3] = 1;
    lbl_806330B8[4] = 0;
    lbl_806330B8[5] = 4;
    lbl_806330B8[6] = 45;
    for (i = 0; i < 6; i++) {
        lbl_806330D8[i] = 0;
        lbl_806330E4[i] = rand() % 15 + 8;
    }
    for (i = 0; i < MAX_HUMAN_PLAYERS; i++) {
        BuoyMissSlideFrames[i] = 0;
        lbl_80633240[i] = 0;
        EndBannerState[i] = 0;
        EndBannerIntroFrames[i] = 0;
        EndBannerHoldFrames[i] = 0;
        CourseOutLastShownSecond[i] = 0;
        StuntTimeLastShownSecond[i] = 0;
        EndBannerScale[i] = 0.1f;
        EndBannerAlpha[i] = 255;
        CourseOutDigitHoldFrames[i] = 0;
        CourseOutDigitAnimActive[i] = FALSE;
        CourseOutDigitScale[i] = 0.1f;
        CourseOutDigitAlpha[i] = 255;
        StuntTimeDigitHoldFrames[i] = 0;
        StuntTimeDigitAnimActive[i] = FALSE;
        StuntTimeDigitScale[i] = 0.1f;
        StuntTimeDigitAlpha[i] = 255;
        for (j = 0; j < 5; j++) {
            MissMarkerPopFrame[i][j] = 0;
        }
    }
    for (j = 0; j < 8; j++) {
        lbl_80633110[j] = 0;
        lbl_80633100[j] = 1;
        lbl_80633120[j] = 2.0f;
        ClassificationRowDelay[j] = 5;
        ClassificationIconPopFrame[j] = 0;
    }
    TutorialCourseOutFadeFrames = -1;
    lbl_806918CC = 0;
    lbl_806918CA = 0;
    for (j = 0; j < MAX_HUMAN_PLAYERS; j++) {
        for (i = 0; i < 4; i++) {
            StuntScoreNotifications[j][i].kind = 0;
        }
    }
    TimeExtendBannerFrames = 0;
    CourseOutCountdownVisibleFrames = 179;
    StartCountdownFramesPerStep = 20;
    StartCountdownPhase = 0;
    StartCountdownFramesLeftMaybe = 80;
    lbl_806919DC = NumHumanPlayers == 1 ? 100 : 50;
    if (GameKind_80690fe6 == 1 || IsStuntMode) {
        lbl_806919E0 = 0;
        StartCountdownFramesLeftMaybe += 30;
    } else {
        lbl_806919E0 = lbl_806919DC;
    }
    lbl_806919C8[0] = lbl_806919C8[1] = lbl_806919C8[2] = lbl_806919C8[3] = 0;
}

// Sets `near`, `mid` or `far` when racer `other` is behind racer `self` in the race and in that distance band, and
// outside the field of view.
void ClassifyRacerBehindDistance(s16 self, s16 other, s16* near, s16* mid, s16* far) {
    Vec forward;
    Vec toOther;
    f32 distSq;
    f32 angleToSelf;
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
    angleToSelf = acosf(PSVECDotProduct(&toOther, &forward));

    toOther.x = JetSkis[other].position.x - JetSkis[self].position.x;
    toOther.y = 0.0f;
    toOther.z = JetSkis[other].position.z - JetSkis[self].position.z;
    PSVECNormalize(&toOther, &toOther);
    angle = (f32)(180.0 / M_PI) * acosf(PSVECDotProduct(&toOther, &forward));

    *near = (600.0f * 600.0f > distSq && RaceContexts[self].rank < RaceContexts[other].rank) && angle > 30.0f;
    *mid = ((600.0f * 600.0f < distSq && 1000.0f * 1000.0f > distSq) && RaceContexts[self].rank < RaceContexts[other].rank) &&
           angle > 30.0f;
    *far = ((1000.0f * 1000.0f < distSq && 1300.0f * 1300.0f > distSq) && RaceContexts[self].rank < RaceContexts[other].rank) &&
           angle > 30.0f;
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

// Draws an arrow with the rank of each racer close behind the player, out of view, at the side of the screen where
// that racer is, sorted by rank in each distance band (far, mid, near); the near arrows pulse.
void DrawRacersBehindIndicatorsHUD(void) {
    Vec forward;
    Vec pos;
    Vec toOther;
    Vec cross;
    s32 i;
    s32 j;
    u32 tmp;
    char str[36]; // TODO: the size is a guess from the frame
    f32 mag;
    f32 dot;
    s32 x;
    s32 r;
    s32 g;
    s32 b;

    if (RaceControlModeMaybe == 3 && !RaceContexts[PlayerWindowToRender].raceFinished) {
        for (i = 0; i < 8; i++) {
            RacerNearBehindFlags_Unused[i] = 0;
        }
        CollectRacersBehindByDistance();
        if (NumRacersBehindFar > 1) {
            for (i = 0; i < NumRacersBehindFar - 1; i++) {
                for (j = i + 1; j < NumRacersBehindFar; j++) {
                    if (RaceContexts[RacersBehindFar[j]].rank > RaceContexts[RacersBehindFar[i]].rank) {
                        tmp = RacersBehindFar[j];
                        RacersBehindFar[j] = RacersBehindFar[i];
                        RacersBehindFar[i] = tmp;
                    }
                }
            }
        }
        if (NumRacersBehindMid > 1) {
            for (i = 0; i < NumRacersBehindMid - 1; i++) {
                for (j = i + 1; j < NumRacersBehindMid; j++) {
                    if (RaceContexts[RacersBehindMid[j]].rank > RaceContexts[RacersBehindMid[i]].rank) {
                        tmp = RacersBehindMid[j];
                        RacersBehindMid[j] = RacersBehindMid[i];
                        RacersBehindMid[i] = tmp;
                    }
                }
            }
        }
        if (NumRacersBehindNear > 1) {
            for (i = 0; i < NumRacersBehindNear - 1; i++) {
                for (j = i + 1; j < NumRacersBehindNear; j++) {
                    if (RaceContexts[RacersBehindNear[j]].rank > RaceContexts[RacersBehindNear[i]].rank) {
                        tmp = RacersBehindNear[j];
                        RacersBehindNear[j] = RacersBehindNear[i];
                        RacersBehindNear[i] = tmp;
                    }
                }
            }
        }
        forward.x = Cameras[PlayerWindowToRender].camForward.x;
        forward.y = Cameras[PlayerWindowToRender].camForward.y;
        forward.z = Cameras[PlayerWindowToRender].camForward.z;
        mag = VECMag(&forward);
        forward.x /= mag;
        forward.y /= mag;
        forward.z /= mag;
        pos.x = JetSkis[PlayerWindowToRender].position.x;
        pos.y = JetSkis[PlayerWindowToRender].position.y;
        pos.z = JetSkis[PlayerWindowToRender].position.z;
        SetFont(0);
        for (i = 0; i < NumRacersBehindFar; i++) {
            toOther.x = pos.x - JetSkis[RacersBehindFar[i]].position.x;
            toOther.y = pos.y - JetSkis[RacersBehindFar[i]].position.y;
            toOther.z = pos.z - JetSkis[RacersBehindFar[i]].position.z;
            mag = VECMag(&toOther);
            toOther.x /= mag;
            toOther.y /= mag;
            toOther.z /= mag;
            dot = PSVECDotProduct(&forward, &toOther);
            PSVECCrossProduct(&forward, &toOther, &cross);
            if (cross.y < 0.0f) {
                MessageSpritePtr->descriptor = 38;
                MessageSpritePtr->color1 = 0x02B15DFF;
                x = 160.0f * (1.0f - dot) + 320.0f * dot;
                DrawSpriteTinted(MessageSpritePtr, x, 345);
                sprintf(str, "%d", RaceContexts[RacersBehindFar[i]].rank + 1);
                DrawText(x + 7, 343, 0xFFFFFFFF, str);
            } else {
                MessageSpritePtr->descriptor = 38;
                MessageSpritePtr->color1 = 0x02B15DFF;
                x = 480.0f * (1.0f - dot) + 320.0f * dot;
                DrawSpriteTinted(MessageSpritePtr, x, 345);
                sprintf(str, "%d", RaceContexts[RacersBehindFar[i]].rank + 1);
                DrawText(x + 7, 343, 0xFFFFFFFF, str);
            }
        }
        for (i = 0; i < NumRacersBehindMid; i++) {
            toOther.x = pos.x - JetSkis[RacersBehindMid[i]].position.x;
            toOther.y = pos.y - JetSkis[RacersBehindMid[i]].position.y;
            toOther.z = pos.z - JetSkis[RacersBehindMid[i]].position.z;
            mag = VECMag(&toOther);
            toOther.x /= mag;
            toOther.y /= mag;
            toOther.z /= mag;
            dot = PSVECDotProduct(&forward, &toOther);
            PSVECCrossProduct(&forward, &toOther, &cross);
            if (cross.y < 0.0f) {
                MessageSpritePtr->descriptor = 21;
                MessageSpritePtr->color1 = 0xDFF01DFF;
                x = 160.0f * (1.0f - dot) + 320.0f * dot;
                DrawSpriteTinted(MessageSpritePtr, x, 333);
                sprintf(str, "%d", RaceContexts[RacersBehindMid[i]].rank + 1);
                DrawText(x + 9, 337, 0xFFFFFFFF, str);
            } else {
                MessageSpritePtr->descriptor = 21;
                MessageSpritePtr->color1 = 0xDFF01DFF;
                x = 480.0f * (1.0f - dot) + 320.0f * dot;
                DrawSpriteTinted(MessageSpritePtr, x, 333);
                sprintf(str, "%d", RaceContexts[RacersBehindMid[i]].rank + 1);
                DrawText(x + 9, 337, 0xFFFFFFFF, str);
            }
        }
        for (i = 0; i < NumRacersBehindNear; i++) {
            toOther.x = pos.x - JetSkis[RacersBehindNear[i]].position.x;
            toOther.y = pos.y - JetSkis[RacersBehindNear[i]].position.y;
            toOther.z = pos.z - JetSkis[RacersBehindNear[i]].position.z;
            mag = VECMag(&toOther);
            toOther.x /= mag;
            toOther.y /= mag;
            toOther.z /= mag;
            dot = PSVECDotProduct(&forward, &toOther);
            PSVECCrossProduct(&forward, &toOther, &cross);
            RacerNearBehindFlags_Unused[RacersBehindNear[i]] = 1;
            if (cross.y < 0.0f) {
                x = 160.0f * (1.0f - dot) + 320.0f * dot;
                r = 204.0f * HudPulseFactor;
                g = 102.0f * HudPulseFactor;
                b = 0.0f * HudPulseFactor;
                MessageSpritePtr->descriptor = 20;
                if (TransitionStateMaybe == -1) {
                    MessageSpritePtr->color1 = r << 24 | g << 16 | b << 8 | 0xFF;
                } else {
                    MessageSpritePtr->color1 = 0xCC6600FF;
                }
                DrawSpriteTinted(MessageSpritePtr, x, 318);
                sprintf(str, "%d", RaceContexts[RacersBehindNear[i]].rank + 1);
                DrawText(x + 14, 327, 0xFFFFFFFF, str);
            } else {
                x = 480.0f * (1.0f - dot) + 320.0f * dot;
                r = 204.0f * HudPulseFactor;
                g = 102.0f * HudPulseFactor;
                b = 0.0f * HudPulseFactor;
                MessageSpritePtr->descriptor = 20;
                if (TransitionStateMaybe == -1) {
                    MessageSpritePtr->color1 = r << 24 | g << 16 | b << 8 | 0xFF;
                } else {
                    MessageSpritePtr->color1 = 0xCC6600FF;
                }
                DrawSpriteTinted(MessageSpritePtr, x, 318);
                sprintf(str, "%d", RaceContexts[RacersBehindNear[i]].rank + 1);
                DrawText(x + 14, 327, 0xFFFFFFFF, str);
            }
        }
    }
}

#define FABS(x) ((x) >= 0.0f ? (x) : -(x))

// Draws the turbo meter of player `player`: the gauge, one pip per 15 points of meter that the shown value has
// (moving 7 points per frame toward the real one), and the "TURBO" sign, which blinks while the turbo is on.
// TODO: registers: the original loads the turbo meter straight into the register that it stores (ours copies it
// with `mr` in both snap branches), negates `diff` in place in the last FABS, and has `player` in r28 (r29 here).
// Starting `shown` from the displayed value (`shown += step`) fixed the load order and the `fadds` operands.
// Tried one `meter` local (alone and with this), stores in each branch, decl orders, `diff = FABS(diff);` before
// the second test, `FABS(step) > FABS(diff)`, `step + Hud...`, `shown` set to the meter first with the snap
// branches inverted or empty, a ternary, and a `StepToward(target, cur, speed)` inline (all worse or the same).
void DrawTurboHUD(s32 player) {
    static u16 signAlphaFalling = TRUE;
    static u16 signAlpha = 255;
    static u16 blinkFrames;
    s32 shown;
    f32 step;
    f32 diff;
    u32 i;

    MessageSpritePtr->descriptor = 39;
    MessageSpritePtr->alpha = 255;
    DrawSpriteUntinted(MessageSpritePtr, 445.0f, 383.0f);
    if (TransitionStateMaybe == -1) {
        shown = HudDisplayedTurboMeter[player];
        diff = JetSkis[player].turboMeter - shown;
        if (FABS(diff) < 1e-5f) {
            shown = JetSkis[player].turboMeter;
        } else {
            step = diff > 0.0f ? 7.0f : -7.0f;
            if (FABS(diff) < FABS(step)) {
                shown = JetSkis[player].turboMeter;
            } else {
                shown += step;
            }
        }
        HudDisplayedTurboMeter[player] = shown;
    }
    lbl_80633240[player] = HudDisplayedTurboMeter[player] / 15;
    if (lbl_80633240[player] > 5) {
        lbl_80633240[player] = 5;
    }
    MessageSpritePtr->descriptor = 41;
    for (i = 0; i < lbl_80633240[player] && i < 4; i++) {
        DrawSpriteUntinted(MessageSpritePtr, TurboPipPositions[i][0], TurboPipPositions[i][1]);
    }
    if (HudDisplayedTurboMeter[player] >= 75 || JetSkis[player].turboFramesLeft > 0) {
        if (TransitionStateMaybe == -1) {
            if (JetSkis[player].turboFramesLeft == 0) {
                if (signAlphaFalling) {
                    signAlpha -= 10;
                    if (signAlpha <= 50) {
                        signAlpha = 50;
                        signAlphaFalling = FALSE;
                    }
                } else {
                    signAlpha += 10;
                    if (signAlpha >= 255) {
                        signAlpha = 255;
                        signAlphaFalling = TRUE;
                    }
                }
                MessageSpritePtr->descriptor = 42;
                MessageSpritePtr->alpha = signAlpha;
                DrawSpriteUntinted(MessageSpritePtr, 568.0f, 386.0f);
                MessageSpritePtr->alpha = 255;
            } else {
                if (blinkFrames % 4 == 0) {
                    MessageSpritePtr->descriptor = 42;
                    DrawSpriteUntinted(MessageSpritePtr, 568.0f, 386.0f);
                }
                blinkFrames++;
            }
        } else {
            MessageSpritePtr->descriptor = 42;
            DrawSpriteUntinted(MessageSpritePtr, 568.0f, 386.0f);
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

// Steps the HUD animations once a frame: the two pulsing alphas, and for each human player the end banner (and
// with it, once lbl_80691968 is set, the HUD parts sliding off the bottom of the screen), the course out digit and
// the stunt time digit.
void UpdateRaceHudAnimations(void) {
    s32 i;
    s32 j;

    if (HudPulseFalling) {
        HudPulseAlpha -= 40;
        if (HudPulseAlpha <= 50) {
            HudPulseAlpha = 50;
            HudPulseFalling = FALSE;
        }
    } else {
        HudPulseAlpha += 40;
        if (HudPulseAlpha >= 255) {
            HudPulseAlpha = 255;
            HudPulseFalling = TRUE;
        }
    }
    if (HudSlowPulseFalling) {
        HudSlowPulseAlpha -= 20;
        if (HudSlowPulseAlpha <= 50) {
            HudSlowPulseAlpha = 50;
            HudSlowPulseFalling = FALSE;
        }
    } else {
        HudSlowPulseAlpha += 20;
        if (HudSlowPulseAlpha >= 255) {
            HudSlowPulseAlpha = 255;
            HudSlowPulseFalling = TRUE;
        }
    }
    HudPulseFactor = HudPulseAlpha / 255.0f;
    HudSlowPulseFactor = HudSlowPulseAlpha / 255.0f;
    for (i = 0; i < MAX_HUMAN_PLAYERS; i++) {
        if (EndBannerState[i] == 2) {
            EndBannerScale[i] += 0.1f;
            EndBannerScale[i] = EndBannerScale[i] > 1.0f ? 1.0f : EndBannerScale[i];
            if (EndBannerScale[i] == 1.0f) {
                EndBannerHoldFrames[i]--;
                if (EndBannerHoldFrames[i] <= 0) {
                    EndBannerAlpha[i] -= 20;
                    EndBannerAlpha[i] = EndBannerAlpha[i] < 0 ? 0 : EndBannerAlpha[i];
                }
            } else {
                EndBannerAlpha[i] = 255;
                EndBannerHoldFrames[i] = 50;
            }
            if (lbl_80691968) {
                for (j = 0; j < 7; j++) {
                    if (lbl_806330B8[j] > 0) {
                        lbl_806330B8[j]--;
                    } else if (lbl_80633088[j] < 550) {
                        lbl_806330C8[j]++;
                        if (lbl_806330C8[j] < 3) {
                            lbl_80633088[j] -= lbl_80633098[j];
                            lbl_80633098[j] -= lbl_806330A8[i];
                        } else {
                            lbl_80633088[j] += lbl_80633098[j];
                            lbl_80633098[j] += lbl_806330A8[i];
                        }
                        lbl_80633088[j] = lbl_80633088[j] >= 550 ? 550 : lbl_80633088[j];
                    }
                }
                lbl_80691E40 = lbl_80633088[0];
            }
        } else if (EndBannerState[i] == 1) {
            if (RaceContexts[i].retireStatus == 1) {
                RetireBannerDelayFrames[i]++;
                if (RetireBannerDelayFrames[i] > 15) {
                    EndBannerIntroFrames[i]++;
                    if (NumHumanPlayers == 1 &&
                        (GameKind_80690fe6 == 0 || GameKind_80690fe6 == 1 || GameKind_80690fe6 == 2) &&
                        EndBannerIntroFrames[i] == 15) {
                        PlaySfx(15, 127, 64);
                    }
                    if (EndBannerIntroFrames[i] >= 80) {
                        EndBannerIntroFrames[i] = 79;
                        EndBannerState[i] = 2;
                    }
                }
            } else {
                EndBannerIntroFrames[i]++;
                if (NumHumanPlayers == 1 &&
                    (GameKind_80690fe6 == 0 || GameKind_80690fe6 == 1 || GameKind_80690fe6 == 2) &&
                    EndBannerIntroFrames[i] == 15) {
                    PlaySfx(15, 127, 64);
                }
                if (EndBannerIntroFrames[i] >= 80) {
                    EndBannerIntroFrames[i] = 79;
                    EndBannerState[i] = 2;
                }
            }
        }
        if (CourseOutDigitAnimActive[i]) {
            CourseOutDigitScale[i] += 0.1f;
            CourseOutDigitScale[i] = CourseOutDigitScale[i] > 1.0f ? 1.0f : CourseOutDigitScale[i];
            if (CourseOutDigitScale[i] == 1.0f) {
                CourseOutDigitHoldFrames[i]--;
                if (CourseOutDigitHoldFrames[i] <= 0) {
                    CourseOutDigitAlpha[i] -= 20;
                    CourseOutDigitAlpha[i] = CourseOutDigitAlpha[i] < 0 ? 0 : CourseOutDigitAlpha[i];
                }
            } else {
                CourseOutDigitAlpha[i] = 255;
                CourseOutDigitHoldFrames[i] = 50;
            }
        }
        if (StuntTimeDigitAnimActive[i]) {
            StuntTimeDigitScale[i] += 0.1f;
            StuntTimeDigitScale[i] = StuntTimeDigitScale[i] > 1.0f ? 1.0f : StuntTimeDigitScale[i];
            if (StuntTimeDigitScale[i] == 1.0f) {
                StuntTimeDigitHoldFrames[i]--;
                if (StuntTimeDigitHoldFrames[i] <= 0) {
                    StuntTimeDigitAlpha[i] -= 20;
                    // The course out alpha, not the stunt time one: a copy-paste slip in the original.
                    StuntTimeDigitAlpha[i] = StuntTimeDigitAlpha[i] < 0 ? 0 : CourseOutDigitAlpha[i];
                }
            } else {
                StuntTimeDigitAlpha[i] = 255;
                StuntTimeDigitHoldFrames[i] = 50;
            }
        }
    }
}

// Starts the lap banner when player 0 starts a new lap, with the split against the racer one place ahead, then
// draws both while the banner timer runs.
void DrawLapBannerAndRivalSplit(s32 player) {
    RaceContext* race = &RaceContexts[player];
    s32 i;
    int lap;
    s32 mine;
    s32 rival;
    int ahead;
    PAD_STACK(8);

    if (player == 0) {
        if (LastSeenLapP1 != race->currentLap) {
            if (LastSeenLapP1 > 0) {
                ahead = RaceContexts[0].rank - 1;
                if (ahead >= 0) {
                    for (i = 1; i < 8; i++) {
                        if (RaceContexts[i].rank == ahead) {
                            mine = 0;
                            rival = 0;
                            for (lap = 0; lap < race->currentLap - 1; lap++) {
                                mine += RaceContexts[0].lapTimes[lap];
                                rival += RaceContexts[i].lapTimes[lap];
                            }
                            LapSplitRivalPlayerId = i;
                            LapSplitDiffVsRival = mine - rival;
                            ShowLapSplitVsRival = TRUE;
                            break;
                        }
                    }
                } else {
                    ShowLapSplitVsRival = FALSE;
                }
            } else {
                ShowLapSplitVsRival = FALSE;
            }
            LastSeenLapP1 = race->currentLap;
            LapBannerTimerP1 = 2.0f;
        }
        if (LapBannerTimerP1 > 1.0f) {
            if (TransitionStateMaybe == -1) {
                LapBannerTimerP1 -= 0.04f;
            }
            if (ShowLapSplitVsRival) {
                HeadIconSpritePtr->descriptor = JetSkis[LapSplitRivalPlayerId].character;
                DrawSpriteUntinted(HeadIconSpritePtr, 228.0f, 166.0f);
                DrawLapSplitDiff(LapSplitDiffVsRival, TRUE);
            }
            if (LastSeenLapP1 == 2) {
                MessageSpritePtr->descriptor = 19;
                DrawSpriteScaledCentered(MessageSpritePtr, 259.0f, 127.0f, 1.2f, 1.2f);
                MessageSpritePtr->descriptor = 18;
                MessageSpritePtr->alpha = HudPulseAlpha;
                DrawSpriteScaledCentered(MessageSpritePtr, 259.0f, 127.0f, 1.2f, 1.2f);
                MessageSpritePtr->alpha = 255;
            } else if (LastSeenLapP1 == 3) {
                MessageSpritePtr->descriptor = 14;
                DrawSpriteScaledCentered(MessageSpritePtr, 213.0f, 127.0f, 1.2f, 1.2f);
                MessageSpritePtr->descriptor = 13;
                MessageSpritePtr->alpha = HudPulseAlpha;
                DrawSpriteScaledCentered(MessageSpritePtr, 213.0f, 127.0f, 1.2f, 1.2f);
                MessageSpritePtr->alpha = 255;
            }
        } else {
            LapBannerTimerP1 = 1.0f;
            ShowLapSplitVsRival = FALSE;
        }
    }
}

// The lap banner of one split screen window: starts it when the player starts a new lap, with the split against the
// racer one place ahead (not drawn here), then draws it while its timer runs.
void DrawLapTextMultiplayerHUD(s32 player) {
    RaceContext* race = &RaceContexts[player];
    s32 i;
    int ahead;
    s32 lap;
    s32 mine;
    s32 rival;

    if (race->currentLap != LastSeenLapPerPlayer[player]) {
        if (LastSeenLapPerPlayer[player] > 0) {
            ahead = race->rank - 1;
            if (ahead >= 0) {
                for (i = 0; i < GameKind.numCharacters; i++) {
                    if (i != player && RaceContexts[i].rank == ahead) {
                        mine = 0;
                        rival = 0;
                        for (lap = 0; lap < race->currentLap; lap++) {
                            mine += RaceContexts[player].lapTimes[lap];
                            rival += RaceContexts[i].lapTimes[lap];
                        }
                        LapSplitDiffVsRival = mine - rival;
                        if (race->currentLap != RaceContexts[i].currentLap) {
                            for (lap = 0; lap < RaceContexts[i].currentLap; lap++) {
                                LapSplitDiffVsRival += RaceContexts[i].lapTimes[lap];
                            }
                        }
                        LapSplitRivalPlayerId = i;
                        ShowLapSplitVsRival = TRUE;
                        break;
                    }
                }
            } else {
                ShowLapSplitVsRival = FALSE;
            }
        } else {
            ShowLapSplitVsRival = FALSE;
        }
        LastSeenLapPerPlayer[player] = race->currentLap;
        LapBannerTimerPerPlayer[player] = 2.0f;
    }
    if (LapBannerTimerPerPlayer[player] > 1.0f) {
        LapBannerTimerPerPlayer[player] -= 0.04f;
        if (LastSeenLapPerPlayer[player] == 2) {
            MessageSpritePtr->descriptor = 19;
            DrawSpriteScaledCentered(MessageSpritePtr, 259.0f, 197.0f, 1.2f, 1.2f);
            MessageSpritePtr->descriptor = 18;
            MessageSpritePtr->alpha = HudPulseAlpha;
            DrawSpriteScaledCentered(MessageSpritePtr, 259.0f, 197.0f, 1.2f, 1.2f);
            MessageSpritePtr->alpha = 255;
        } else if (LastSeenLapPerPlayer[player] == 3) {
            MessageSpritePtr->descriptor = 14;
            DrawSpriteScaledCentered(MessageSpritePtr, 213.0f, 197.0f, 1.2f, 1.2f);
            MessageSpritePtr->descriptor = 13;
            MessageSpritePtr->alpha = HudPulseAlpha;
            DrawSpriteScaledCentered(MessageSpritePtr, 213.0f, 197.0f, 1.2f, 1.2f);
            MessageSpritePtr->alpha = 255;
        }
    } else {
        LapBannerTimerPerPlayer[player] = 1.0f;
        ShowLapSplitVsRival = FALSE;
    }
}

// Draws the split against the course record (a third of the record time per lap) at the start of laps 2 and 3,
// while the lap banner is up.
void DrawLapSplitVsRecord(void) {
    TimeRecord record;
    s32 split;
    s32 diff;
    s32 min;
    char str[10];
    s32 sec;
    s32 frac;
    u32 color;
    u8 g;
    u8 r;
    u8 b;

    if (LapBannerTimerP1 <= 1.0f || RaceContexts[0].currentLap == 1) {
        return;
    }
    if (CourseDifficulty == 0) {
        record = BestTimeRecordsNormal[CourseId][0];
    } else if (CourseDifficulty == 1) {
        record = BestTimeRecordsHard[CourseId][0];
    } else {
        record = BestTimeRecordsExpert[CourseId][0];
    }
    split = record.timeMs / 3;
    if (RaceContexts[0].currentLap == 3) {
        split += split;
    }
    if (RaceContexts[0].currentLap == 2) {
        diff = RaceContexts[0].lapTimes[0] - split;
    } else {
        diff = RaceContexts[0].lapTimes[0] + RaceContexts[0].lapTimes[1] - split;
    }
    if (diff > 0) {
        str[0] = '+';
    } else {
        str[0] = '-';
        diff = -diff;
    }
    min = diff / 1000 / 60;
    sec = diff / 1000 % 60;
    frac = diff % 1000;
    str[1] = min + '0';
    str[2] = '\'';
    str[3] = sec / 10 + '0';
    str[4] = sec % 10 + '0';
    str[5] = '"';
    str[6] = frac / 100 + '0';
    if (diff == 0) {
        str[7] = str[8] = '0';
    } else if (diff == 599999) {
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

// Draws the race HUD of split screen window `window`: the start lights, the wrong way arrow, the course out
// countdown, the HUD of the game mode and the retire text.
// TODO: the 0x18 unknown bytes below the float-to-int slot may be three inlined helpers with return values.
void DrawRaceHUD(s32 window) {
    PAD_STACK(0x18);

    if (NextGameState == 9 || NextGameState == 10) {
        return;
    }
    if (RaceControlModeMaybe == 0 && GameKind.kind != 7) {
        MenuFadeAlpha = 0;
        return;
    }
    if (window == 0 && TransitionStateMaybe == -1) {
        UpdateRaceHudAnimations();
    }
    MenuFadeAlpha += 20;
    MenuFadeAlpha = MenuFadeAlpha > 255 ? 255 : MenuFadeAlpha;
    if (NextGameState == 8 || NextGameState == 2) {
        DrawReplayHUD();
        return;
    }
    GXSetNumChans(1);
    if (((RaceControlModeMaybe != 3 && RaceControlModeMaybe != 0) || StartCountdownPhase == 2) &&
        !RaceContexts[0].retireStatus && (NumHumanPlayers != 2 || !RaceContexts[1].retireStatus) &&
        (NumHumanPlayers != 3 || !RaceContexts[2].retireStatus) &&
        (NumHumanPlayers != 4 || !RaceContexts[3].retireStatus)) {
        DrawStartLights();
    }
    if (NextGameState == 5 && TransitionStateMaybe == -1 && GameKind_80690fe6 != 2 && RaceControlModeMaybe == 3 &&
        (NumHumanPlayers < 2 || lbl_80691860 == 0) && GameKind_80690fe6 != 5) {
        DrawWrongWayArrow();
    }
    lbl_80691998 = 10.0f * GameStateTimer;
    Setup2DRenderState();
    DrawCourseOutCountdownHUD(window);
    switch (GameKind_80690fe6) {
    case 0:
        if (IsRaceEndLeaderboardCameraActive) {
            DrawChampionshipRaceEndClassificationHUD();
        } else {
            DrawSpeedometer(window, FALSE, 0, 0);
            DrawChampionshipRaceHUD(window);
        }
        break;
    case 1:
        DrawSpeedometer(window, FALSE, 0, 0);
        DrawTimeAttackRaceHUD(window);
        break;
    case 2:
        DrawSpeedometer(window, FALSE, 0, 0);
        DrawStuntModeRaceHUD(window);
        break;
    case 5:
    case 7:
        DrawSpeedometer(window, FALSE, 0, 0);
        DrawTurboHUD(window);
        break;
    case 4:
        DrawSpeedometer(window, FALSE, 0, 0);
        Menu2DYOffset = lbl_80633088[4];
        DrawTurboHUD(window);
        DrawFreeRoamMapMaybe(lbl_80633088[3]);
        DrawFreeRoamCompass(lbl_80633088[5]);
        Menu2DYOffset = 0;
        break;
    case 3:
        DrawLapTextMultiplayerHUD(window);
        DrawStuntScoreNotifications(window, pRenderMode->fbWidth >> 1, (pRenderMode->xfbHeight >> 1) - 10);
        break;
    }
    DrawRetireHUD(window);
    if (lbl_80691828) {
        lbl_80691828 = 0;
        lbl_80691968 = 1;
        EndBannerState[window] = 1;
    }
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
}

// The y offset of each "RETIRE" letter as it drops in, by letter and frame of EndBannerIntroFrames.
static s16 RetireLetterDropY[6][80] = {
    {
        -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -190,
        -170, -150, -130, -110, -90, -60, -30, -10, 0, 10, 20, 10, 0, -10, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    },
    {
        -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -200,
        -190, -170, -150, -130, -110, -90, -60, -30, -10, 0, 10, 20, 10, 0, -10, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    },
    {
        -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -200,
        -200, -190, -170, -150, -130, -110, -90, -60, -30, -10, 0, 10, 20, 10, 0, -10,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    },
    {
        -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -200,
        -200, -200, -190, -170, -150, -130, -110, -90, -60, -30, -10, 0, 10, 20, 10, 0,
        -10, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    },
    {
        -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -200,
        -200, -200, -200, -190, -170, -150, -130, -110, -90, -60, -30, -10, 0, 10, 20, 10,
        0, -10, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    },
    {
        -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -250, -200,
        -200, -200, -200, -200, -190, -170, -150, -130, -110, -90, -60, -30, -10, 0, 10, 20,
        10, 0, -10, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    },
};
// The scale of a buoy miss marker as it pops in, by frame.
static f32 MissMarkerPopScale[5] = { 0.1f, 0.5f, 0.9f, 1.4f, 1.0f };

// Draws the end of race banners of player `window`: in one player, the retire message (or the time up message of
// the stunt mode) and the buoy miss markers that caused it; the rank or "FINISH" when the race is over; and the
// "RETIRE" letters, which drop in and then fall off the screen.
void DrawRetireHUD(s32 window) {
    s32 i;

    MenuFadeAlpha = 255;
    Setup2DRenderState();
    if (window == 0 && GameKind.numPlayers == 1) {
        if (RaceContexts[window].stuntModeRemainingTimeMs > 0 && RaceContexts[window].retireStatus == 2) {
            lbl_8069194C += 10;
            lbl_8069194C = lbl_8069194C > 100 ? 100 : lbl_8069194C;
            MessageSpritePtr->descriptor = 11;
            DrawSpriteUntintedCenteredX(MessageSpritePtr, 320.0f, 117 + lbl_8069194C + lbl_80633088[6]);
        } else if (RaceContexts[window].retireStatus == 3) {
            if (EndBannerIntroFrames[window] > 15) {
                lbl_8069194C += 10;
                lbl_8069194C = lbl_8069194C > 100 ? 100 : lbl_8069194C;
            }
            MessageSpritePtr->descriptor = 40;
            DrawSpriteUntintedCenteredX(MessageSpritePtr, 320.0f, 117 + lbl_8069194C + lbl_80633088[6]);
        } else if (RaceContexts[window].retireStatus == 1) {
            if (EndBannerIntroFrames[window] >= 45) {
                if (EndBannerIntroFrames[window] == 45) {
                    lbl_80691950[window]++;
                    PlaySfx(126, 127, 64);
                }
                MissMarkerPopFrame[window][0]++;
                MissMarkerPopFrame[window][0] = MissMarkerPopFrame[window][0] >= 5 ? 4 : MissMarkerPopFrame[window][0];
            }
            if (EndBannerIntroFrames[window] >= 51) {
                if (EndBannerIntroFrames[window] == 51) {
                    lbl_80691950[window]++;
                    PlaySfx(126, 127, 64);
                }
                MissMarkerPopFrame[window][1]++;
                MissMarkerPopFrame[window][1] = MissMarkerPopFrame[window][1] >= 5 ? 4 : MissMarkerPopFrame[window][1];
            }
            if (EndBannerIntroFrames[window] >= 57) {
                if (EndBannerIntroFrames[window] == 57) {
                    lbl_80691950[window]++;
                    PlaySfx(126, 127, 64);
                }
                MissMarkerPopFrame[window][2]++;
                MissMarkerPopFrame[window][2] = MissMarkerPopFrame[window][2] >= 5 ? 4 : MissMarkerPopFrame[window][2];
            }
            if (EndBannerIntroFrames[window] >= 63) {
                if (EndBannerIntroFrames[window] == 63) {
                    lbl_80691950[window]++;
                    PlaySfx(126, 127, 64);
                }
                MissMarkerPopFrame[window][3]++;
                MissMarkerPopFrame[window][3] = MissMarkerPopFrame[window][3] >= 5 ? 4 : MissMarkerPopFrame[window][3];
            }
            if (EndBannerIntroFrames[window] >= 69) {
                if (EndBannerIntroFrames[window] == 69) {
                    lbl_80691950[window]++;
                    PlaySfx(126, 127, 64);
                }
                MissMarkerPopFrame[window][4]++;
                MissMarkerPopFrame[window][4] = MissMarkerPopFrame[window][4] >= 5 ? 4 : MissMarkerPopFrame[window][4];
            }
            if (lbl_80633088[6] > 0) {
                for (i = 0; i < lbl_80691950[window]; i++) {
                    MessageSpritePtr->descriptor = 10;
                    DrawSpriteScaledCentered(MessageSpritePtr, i * 45 + 210, 227 + lbl_80633088[6] + rand() % 4,
                                             MissMarkerPopScale[MissMarkerPopFrame[window][i]],
                                             MissMarkerPopScale[MissMarkerPopFrame[window][i]]);
                    MessageSpritePtr->descriptor = 9;
                    DrawSpriteScaledCentered(MessageSpritePtr, i * 45 + 210, 227 + lbl_80633088[6] + rand() % 4,
                                             MissMarkerPopScale[MissMarkerPopFrame[window][i]],
                                             MissMarkerPopScale[MissMarkerPopFrame[window][i]]);
                }
            } else {
                for (i = 0; i < lbl_80691950[window]; i++) {
                    MessageSpritePtr->descriptor = 10;
                    DrawSpriteScaledCentered(MessageSpritePtr, i * 45 + 210, 227.0f,
                                             MissMarkerPopScale[MissMarkerPopFrame[window][i]],
                                             MissMarkerPopScale[MissMarkerPopFrame[window][i]]);
                    MessageSpritePtr->descriptor = 9;
                    DrawSpriteScaledCentered(MessageSpritePtr, i * 45 + 210, 227.0f,
                                             MissMarkerPopScale[MissMarkerPopFrame[window][i]],
                                             MissMarkerPopScale[MissMarkerPopFrame[window][i]]);
                }
            }
            for (i = 0; i < MaxBuoyMisses; i++) {
                if (4 - MissMarkerPopFrame[window][4 - i] > 0) {
                    MessageSpritePtr->descriptor = 10;
                    DrawSpriteScaledCentered(MessageSpritePtr, i * 45 + 25, 400.0f,
                                             MissMarkerPopScale[4 - MissMarkerPopFrame[window][4 - i]],
                                             MissMarkerPopScale[4 - MissMarkerPopFrame[window][4 - i]]);
                    MessageSpritePtr->descriptor = 9;
                    DrawSpriteScaledCentered(MessageSpritePtr, i * 45 + 25, 400.0f,
                                             MissMarkerPopScale[4 - MissMarkerPopFrame[window][4 - i]],
                                             MissMarkerPopScale[4 - MissMarkerPopFrame[window][4 - i]]);
                }
            }
        }
    }
    MenuFadeAlpha = EndBannerAlpha[window];
    switch (GameKind_80690fe6) {
    case 0:
        if (RaceContexts[window].raceFinished) {
            if (lbl_80691930) {
                PlaceSpritePtr->descriptor = RaceContexts[window].rank;
                DrawSpriteScaledCenteredX(PlaceSpritePtr, 320, 180, EndBannerScale[window], EndBannerScale[window]);
                if (MenuFadeAlpha < 20) {
                    IsRaceEndLeaderboardCameraActive = TRUE;
                }
            } else {
                if (EndBannerState[window] == 2 && EndBannerScale[window] == 1.0f && EndBannerAlpha[window] == 0) {
                    lbl_80691930 = 1;
                    EndBannerScale[window] = 0.1f;
                }
                EndBannerState[window] = 2;
                MessageSpritePtr->descriptor = 15;
                DrawSpriteScaledCenteredX(MessageSpritePtr, 320, 180, EndBannerScale[window], EndBannerScale[window]);
            }
        }
        break;
    case 3:
        if (RaceContexts[window].retireStatus) {
            EndBannerState[window] = 2;
            if (TransitionStateMaybe == -1) {
                MenuFadeAlpha = 128.0f + 128.0f * HudSlowPulseFactor;
            } else {
                MenuFadeAlpha = 255;
            }
            MessageSpritePtr->descriptor = 37;
            if (GameKind.numPlayers > 2) {
                if (window >= 2) {
                    DrawSpriteScaledCenteredX(MessageSpritePtr, 320, 140, 2.0f * EndBannerScale[window], 2.0f * EndBannerScale[window]);
                } else {
                    DrawSpriteScaledCenteredX(MessageSpritePtr, 320, 180, 2.0f * EndBannerScale[window], 2.0f * EndBannerScale[window]);
                }
            } else {
                DrawSpriteScaledCenteredX(MessageSpritePtr, 320, 200, EndBannerScale[window], EndBannerScale[window]);
            }
            MenuFadeAlpha = EndBannerAlpha[window];
        } else if (RaceContexts[window].raceFinished && GameKind.unk10 == 0) {
            EndBannerState[window] = 2;
            if (TransitionStateMaybe == -1) {
                MenuFadeAlpha = 128.0f + 128.0f * HudSlowPulseFactor;
            } else {
                MenuFadeAlpha = 255;
            }
            PlaceSpritePtr->descriptor = RaceContexts[window].rank;
            if (GameKind.numPlayers > 2) {
                if (window >= 2) {
                    DrawSpriteScaledCenteredX(PlaceSpritePtr, 320, 140, 2.0f * EndBannerScale[window], 2.0f * EndBannerScale[window]);
                } else {
                    DrawSpriteScaledCenteredX(PlaceSpritePtr, 320, 180, 2.0f * EndBannerScale[window], 2.0f * EndBannerScale[window]);
                }
            } else {
                DrawSpriteScaledCenteredX(PlaceSpritePtr, 320, 200, EndBannerScale[window], EndBannerScale[window]);
            }
            MenuFadeAlpha = EndBannerAlpha[window];
        } else if (RaceContexts[window].raceFinished && GameKind.unk10 == 1) {
            EndBannerState[window] = 2;
            if (TransitionStateMaybe == -1) {
                MenuFadeAlpha = 128.0f + 128.0f * HudSlowPulseFactor;
            } else {
                MenuFadeAlpha = 255;
            }
            MessageSpritePtr->descriptor = 15;
            if (GameKind.numPlayers > 2) {
                if (window >= 2) {
                    DrawSpriteScaledCenteredX(MessageSpritePtr, 320, 140, 2.0f * EndBannerScale[window], 2.0f * EndBannerScale[window]);
                } else {
                    DrawSpriteScaledCenteredX(MessageSpritePtr, 320, 180, 2.0f * EndBannerScale[window], 2.0f * EndBannerScale[window]);
                }
            } else {
                DrawSpriteScaledCenteredX(MessageSpritePtr, 320, 200, EndBannerScale[window], EndBannerScale[window]);
            }
            MenuFadeAlpha = EndBannerAlpha[window];
        }
        break;
    case 1:
    case 2:
        if (RaceContexts[0].raceFinished) {
            EndBannerState[window] = 2;
            MessageSpritePtr->descriptor = 15;
            DrawSpriteScaledCenteredX(MessageSpritePtr, 320, 150, EndBannerScale[window], EndBannerScale[window]);
        }
        break;
    }
    if (lbl_80691968 && (EndBannerState[window] == 1 || EndBannerState[window] == 2)) {
        MenuFadeAlpha = 255;
        for (i = 0; i < 6; i++) {
            MessageSpritePtr->descriptor = RetireLetterDescriptors[i];
            DrawSpriteUntinted(MessageSpritePtr, RetireLetterX[i],
                               160 + RetireLetterDropY[i][EndBannerIntroFrames[window]] + lbl_806330D8[i]);
            if (EndBannerState[window] == 2 && lbl_806330B8[6] == 0) {
                if (lbl_806330C8[6] < 3 && lbl_806330C8[6] >= 0) {
                    if (lbl_806330C8[6] == 0) {
                        lbl_806330D8[i] = lbl_806330D8[i] - 1.5f * lbl_806330E4[i];
                    }
                    if (lbl_806330C8[6] == 1) {
                        lbl_806330D8[i] = lbl_806330D8[i] - 1.2f * lbl_806330E4[i];
                    }
                    if (lbl_806330C8[6] == 2) {
                        lbl_806330D8[i] -= lbl_806330E4[i];
                    }
                } else {
                    lbl_806330D8[i] += lbl_806330E4[i];
                    lbl_806330E4[i] = lbl_806330E4[i] + 0.2f * lbl_806330E4[i];
                }
                lbl_806330D8[i] = lbl_806330D8[i] > 500 ? 500 : lbl_806330D8[i];
            }
        }
    } else if (GameKind.numPlayers == 1 && window == 0) {
        MenuFadeAlpha = 255;
        if (RaceContexts[0].retireStatus && EndBannerState[window] == 0) {
            EndBannerScale[window] = 0.1f;
            for (i = 0; i < 7; i++) {
                lbl_80633098[i] = rand() % 9 + 10;
                lbl_806330A8[i] = rand() % 4 + 3;
            }
            EndBannerState[window] = 1;
            lbl_80691968 = 1;
        }
    }
    MenuFadeAlpha = 255;
}

// Draws the championship HUD of player `window`: the total time, the lap, the split popup, the buoy miss
// markers, the rank grid and the rank, the turbo meter and the racers behind.
// TODO: 3 lines, the same as DrawTimeAttackRaceHUD: the original indexes lbl_802E3794 with the
// BuoyMissSlideFrames it loads for the `!= 0` check, ours with `frames`. Tried: rewrite_search, indexing
// with `frames`, comparing the reload with 15, `(frames = ...) != 0`, `15 < frames`, `int` or `s16` `frames`,
// an `int` array, the permuter (3 minutes, nothing better).
void DrawChampionshipRaceHUD(s32 window) {
    RaceContext* ctx = &RaceContexts[window];
    s32 frames;
    f32 markerX;
    f32 markerY;
    f32 markerW;
    f32 markerH;
    char rankStr[2];
    f32 t;

    MessageSpritePtr->descriptor = 0;
    Menu2DYOffset = lbl_80633088[0];
    MessageSpritePtr->color1 = 0x5ACF47FF;
    DrawSpriteWithBlendMode(MessageSpritePtr, 525, 30, GX_BM_BLEND, GX_BL_DSTCLR, GX_BL_ZERO, GX_LO_NOOP);
    Menu2DYOffset = lbl_80633088[2];
    MessageSpritePtr->color1 = 0x0D1EBAFF;
    DrawSpriteWithBlendMode(MessageSpritePtr, 280, 30, GX_BM_BLEND, GX_BL_DSTCLR, GX_BL_ZERO, GX_LO_NOOP);
    Menu2DYOffset = lbl_80633088[0];
    MessageSpritePtr->descriptor = 7;
    DrawSpriteUntinted(MessageSpritePtr, 525.0f, 30.0f);
    Menu2DYOffset = lbl_80633088[2];
    MessageSpritePtr->descriptor = 5;
    DrawSpriteUntinted(MessageSpritePtr, 280.0f, 30.0f);
    Menu2DYOffset = lbl_80633088[1];
    MessageSpritePtr->descriptor = 0;
    MessageSpritePtr->color1 = LapBannerColors[RaceContexts[0].currentLap];
    DrawSpriteWithBlendMode(MessageSpritePtr, 30, 30, GX_BM_BLEND, GX_BL_DSTCLR, GX_BL_ZERO, GX_LO_NOOP);
    MessageSpritePtr->descriptor = RaceContexts[0].currentLap + 1;
    DrawSpriteUntinted(MessageSpritePtr, 30.0f, 30.0f);

    // The split against the rival, shown for 50 frames.
    if (ChampionshipSplitPopupPending && (SplitDeltaMs + 500) / 990 > 0) {
        lbl_806918D0 = ChampionshipSplitPopupPending;
        lbl_806918C8 = 50;
        ChampionshipSplitPopupPending = 0;
    }
    if (lbl_806918C8 != 0) {
        SetFont(8);
        if (lbl_806918D0 == 2) {
            HeadIconSpritePtr->descriptor = SplitPopupRivalCharacter;
            DrawSpriteUntinted(HeadIconSpritePtr, 228.0f, 166.0f);
            DrawLapSplitDiff(SplitDeltaMs, TRUE);
        } else {
            HeadIconSpritePtr->descriptor = SplitPopupRivalCharacter;
            DrawSpriteUntinted(HeadIconSpritePtr, 228.0f, 166.0f);
            DrawLapSplitDiff(SplitDeltaMs, FALSE);
        }
        if (TransitionStateMaybe == -1) {
            lbl_806918C8--;
        }
    }
    DrawLapBannerAndRivalSplit(window);
    Menu2DYOffset = lbl_80633088[0];
    DrawHudTotalTime(ctx->curTotalTimeMs);
    SetFont(1);
    Menu2DYOffset = lbl_80633088[3];
    DrawBuoyMissMarkersHUD(window);

    // The turbo meter's flash, as in DrawPlayerMultiplayerHUD.
    if (HudDisplayedTurboMeter[window] == 75 && JetSkis[window].turboMeter < 75 &&
        1.0f == SmthStartBoostFloat[window]) {
        SmthStartBoostFloat[window] = 0.9f;
    }
    if (SmthStartBoostFloat[window] > 0.0f && SmthStartBoostFloat[window] < 1.0f) {
        SmthStartBoostFloat[window] -= 0.1f;
        if (SmthStartBoostFloat[window] <= 0.0f) {
            SmthStartBoostFloat[window] = 0.0f;
        }
    } else if (SmthStartBoostFloat[window] < 0.0f) {
        SmthStartBoostFloat[window] += 0.1f;
        if (SmthStartBoostFloat[window] >= 0.0f) {
            SmthStartBoostFloat[window] = 1.0f;
        }
    }
    if (HudDisplayedTurboMeter[window] == 75 && 1.0f == SmthStartBoostFloat[window]) {
        SmthStartBoostFloat[window] = 1.0f;
    }

    if (ctx->buoyPassResult == 2) {
        // A missed buoy: its marker slides from the middle of the screen to its slot.
        BuoyMissSlideState[window] = 2;
        BuoyMissSlideFrames[window] = 25;
        BuoyMissSlideTargetX[window] = (4 - lbl_80633180[window]) * 45 + 5;
        BuoyMissSlideProgress[window] = 0.0f;
    } else if (ctx->buoyPassResult == 1 || ctx->smthBuoyMissed == 1) {
        ctx->smthBuoyMissed = 0;
        if (HudDisplayedTurboMeter[window] < 75 && JetSkis[window].turboMeter == 75 &&
            0.0f == SmthStartBoostFloat[window]) {
            SmthStartBoostFloat[window] = -1.0f;
        }
    }
    if (BuoyMissSlideFrames[window] != 0) {
        if (TransitionStateMaybe == -1) {
            BuoyMissSlideFrames[window]--;
        }
        frames = BuoyMissSlideFrames[window];
        if (frames == 0) {
            BuoyMissSlideState[window] = 0;
        }
        if (BuoyMissSlideState[window] == 2 && BuoyMissSlideFrames[window] != 0) {
            if (frames > 15) {
                markerX = 192.0f;
                markerY = 120.0f;
                markerW = lbl_802E3794[BuoyMissSlideFrames[window] - 15][0];
                markerH = lbl_802E3794[BuoyMissSlideFrames[window] - 15][1];
                MessageSpritePtr->descriptor = 8;
                DrawSpriteResizedCentered(MessageSpritePtr, markerX, markerY, markerW, markerH);
            } else {
                markerX = 192.0f * (1.0f - BuoyMissSlideProgress[window]) +
                          BuoyMissSlideTargetX[window] * BuoyMissSlideProgress[window];
                markerY = 464.0f * BuoyMissSlideProgress[window] + 120.0f * (1.0f - BuoyMissSlideProgress[window]);
                markerW = 32.0f * BuoyMissSlideProgress[window] + 256.0f * (1.0f - BuoyMissSlideProgress[window]);
                markerH = 12.0f * BuoyMissSlideProgress[window] + 96.0f * (1.0f - BuoyMissSlideProgress[window]);
                BuoyMissSlideProgress[window] =
                    0.1f + BuoyMissSlideProgress[window] + 0.2f * BuoyMissSlideProgress[window];
                MessageSpritePtr->descriptor = 8;
                DrawSpriteResized(MessageSpritePtr, markerX, markerY, markerW, markerH);
            }
            t = BuoyMissSlideProgress[window];
            if (t >= 0.95f && BuoyMissMarkerState[window][MaxBuoyMisses - ctx->totalMisses] == 0) {
                lbl_80633180[window] = ctx->totalMisses;
                BuoyMissMarkerScale[window][MaxBuoyMisses - ctx->totalMisses] = 0.1f;
                lbl_806331E0[window][MaxBuoyMisses - ctx->totalMisses] = 1;
                BuoyMissMarkerState[window][MaxBuoyMisses - ctx->totalMisses] = 1;
            }
            if (BuoyMissSlideProgress[window] >= 1.0f) {
                BuoyMissSlideProgress[window] = 1.0f;
            }
        }
    }
    Menu2DYOffset = lbl_80633088[5];
    DrawHeadIconGridHUD();
    SetFont(1);
    if (window == 0) {
        // The rank pops in at twice its size when it changes.
        if (lbl_80691988 != ctx->rank) {
            lbl_80691988 = ctx->rank;
            lbl_8069198C = 2.0f;
        }
        rankStr[0] = ctx->rank + '1';
        rankStr[1] = '\0';
        DrawTextScaledCentered(lbl_8069198C, 320, 82, 0xBFC4EEFF, rankStr);
        if (lbl_8069198C > 1.0f) {
            lbl_8069198C -= 0.05f;
        } else {
            lbl_8069198C = 1.0f;
        }
    } else {
        rankStr[0] = ctx->rank + '1';
        rankStr[1] = '\0';
        DrawText(320, 82, 0xBFC4EEFF, rankStr);
    }
    Menu2DYOffset = lbl_80633088[4];
    DrawTurboHUD(window);
    DrawRacersBehindIndicatorsHUD();
    Menu2DYOffset = 0;
}

// Draws the time attack HUD of player `window`: the lap and the total time, the lap times, the split, the buoy
// miss markers and the turbo meter.
// TODO: 3 lines: the original indexes lbl_802E3794 with the BuoyMissSlideFrames it loads for the `!= 0` check,
// where ours reuses `frames` (as an index or not; without the `frames` local everything moves).
void DrawTimeAttackRaceHUD(s32 window) {
    RaceContext* ctx;
    s32 i;
    s32 frames;
    s16 markerX;
    s16 markerY;
    s16 markerW;
    s16 markerH;
    f32 t;

    ctx = &RaceContexts[window];
    Menu2DYOffset = lbl_80633088[1];
    MessageSpritePtr->descriptor = 0;
    MessageSpritePtr->color1 = LapBannerColors[RaceContexts[0].currentLap];
    DrawSpriteWithBlendMode(MessageSpritePtr, 30, 30, GX_BM_BLEND, GX_BL_DSTCLR, GX_BL_ZERO, GX_LO_NOOP);
    MessageSpritePtr->descriptor = RaceContexts[0].currentLap + 1;
    DrawSpriteUntinted(MessageSpritePtr, 30.0f, 30.0f);
    Menu2DYOffset = lbl_80633088[0];
    MessageSpritePtr->descriptor = 0;
    MessageSpritePtr->color1 = 0x5ACF47FF;
    DrawSpriteWithBlendMode(MessageSpritePtr, 525, 30, GX_BM_BLEND, GX_BL_DSTCLR, GX_BL_ZERO, GX_LO_NOOP);
    MessageSpritePtr->descriptor = 7;
    DrawSpriteUntinted(MessageSpritePtr, 525.0f, 30.0f);
    DrawHudTotalTime(ctx->curTotalTimeMs);
    SetFont(1);
    for (i = 0; i < RaceContexts[0].currentLap; i++) {
        DrawHudLapTime(i);
    }
    DrawLapBannerAndRivalSplit(window);
    DrawLapSplitVsRecord();
    Menu2DYOffset = lbl_80633088[3];
    DrawBuoyMissMarkersHUD(window);
    Menu2DYOffset = lbl_80633088[4];

    // The turbo meter's flash, as in DrawPlayerMultiplayerHUD.
    if (HudDisplayedTurboMeter[window] == 75 && JetSkis[window].turboMeter < 75 &&
        1.0f == SmthStartBoostFloat[window]) {
        SmthStartBoostFloat[window] = 0.9f;
    }
    if (SmthStartBoostFloat[window] > 0.0f && SmthStartBoostFloat[window] < 1.0f) {
        SmthStartBoostFloat[window] -= 0.1f;
        if (SmthStartBoostFloat[window] <= 0.0f) {
            SmthStartBoostFloat[window] = 0.0f;
        }
    } else if (SmthStartBoostFloat[window] < 0.0f) {
        SmthStartBoostFloat[window] += 0.1f;
        if (SmthStartBoostFloat[window] >= 0.0f) {
            SmthStartBoostFloat[window] = 1.0f;
        }
    }
    if (HudDisplayedTurboMeter[window] == 75 && 1.0f == SmthStartBoostFloat[window]) {
        SmthStartBoostFloat[window] = 1.0f;
    }

    if (ctx->buoyPassResult == 2) {
        // A missed buoy: its marker slides from the middle of the screen to its slot.
        BuoyMissSlideState[window] = 2;
        BuoyMissSlideFrames[window] = 25;
        BuoyMissSlideTargetX[window] = (4 - lbl_80633180[window]) * 45 + 5;
        BuoyMissSlideProgress[window] = 0.0f;
    } else if (ctx->buoyPassResult == 1 || ctx->smthBuoyMissed == 1) {
        ctx->smthBuoyMissed = 0;
        if (HudDisplayedTurboMeter[window] < 75 && JetSkis[window].turboMeter == 75 &&
            0.0f == SmthStartBoostFloat[window]) {
            SmthStartBoostFloat[window] = -1.0f;
        }
    }
    if (BuoyMissSlideFrames[window] != 0) {
        if (TransitionStateMaybe == -1) {
            BuoyMissSlideFrames[window]--;
        }
        frames = BuoyMissSlideFrames[window];
        if (frames == 0) {
            BuoyMissSlideState[window] = 0;
        }
        if (BuoyMissSlideState[window] == 2 && BuoyMissSlideFrames[window] != 0) {
            if (frames > 15) {
                markerX = 192;
                markerY = 120;
                markerW = lbl_802E3794[BuoyMissSlideFrames[window] - 15][0];
                markerH = lbl_802E3794[BuoyMissSlideFrames[window] - 15][1];
                MessageSpritePtr->descriptor = 8;
                DrawSpriteResizedCentered(MessageSpritePtr, markerX, markerY, markerW, markerH);
            } else {
                markerX = 192.0f * (1.0f - BuoyMissSlideProgress[window]) +
                          BuoyMissSlideTargetX[window] * BuoyMissSlideProgress[window];
                markerY = 464.0f * BuoyMissSlideProgress[window] + 120.0f * (1.0f - BuoyMissSlideProgress[window]);
                markerW = 32.0f * BuoyMissSlideProgress[window] + 256.0f * (1.0f - BuoyMissSlideProgress[window]);
                markerH = 12.0f * BuoyMissSlideProgress[window] + 96.0f * (1.0f - BuoyMissSlideProgress[window]);
                BuoyMissSlideProgress[window] =
                    0.1f + BuoyMissSlideProgress[window] + 0.2f * BuoyMissSlideProgress[window];
                MessageSpritePtr->descriptor = 8;
                DrawSpriteResized(MessageSpritePtr, markerX, markerY, markerW, markerH);
            }
            t = BuoyMissSlideProgress[window];
            if (t >= 0.95f && BuoyMissMarkerState[window][MaxBuoyMisses - ctx->totalMisses] == 0) {
                lbl_80633180[window] = ctx->totalMisses;
                BuoyMissMarkerScale[window][MaxBuoyMisses - ctx->totalMisses] = 0.1f;
                lbl_806331E0[window][MaxBuoyMisses - ctx->totalMisses] = 1;
                BuoyMissMarkerState[window][MaxBuoyMisses - ctx->totalMisses] = 1;
            }
            if (BuoyMissSlideProgress[window] >= 1.0f) {
                BuoyMissSlideProgress[window] = 1.0f;
            }
        }
    }
    DrawTurboHUD(window);
    Menu2DYOffset = 0;
}

// Draws the stunt mode HUD of player `player`: the time left, the score, the score popups and the turbo meter.
void DrawStuntModeRaceHUD(s32 player) {
    RaceContext* ctx;
    char timeStr[6];
    char scoreStr[128];
    s8 glyphs[128];
    s16 sec;
    s16 frac;
    s16 width;

    Menu2DYOffset = lbl_80633088[0];
    MessageSpritePtr->descriptor = 0;
    MessageSpritePtr->color1 = 0x5ACF47FF;
    DrawSpriteWithBlendMode(MessageSpritePtr, 525, 30, GX_BM_BLEND, GX_BL_DSTCLR, GX_BL_ZERO, GX_LO_NOOP);
    Menu2DYOffset = lbl_80633088[1];
    MessageSpritePtr->color1 = 0x9D47CFFF;
    DrawSpriteWithBlendMode(MessageSpritePtr, 30, 30, GX_BM_BLEND, GX_BL_DSTCLR, GX_BL_ZERO, GX_LO_NOOP);
    Menu2DYOffset = lbl_80633088[0];
    MessageSpritePtr->descriptor = 7;
    DrawSpriteUntinted(MessageSpritePtr, 525.0f, 30.0f);
    Menu2DYOffset = lbl_80633088[1];
    MessageSpritePtr->descriptor = 6;
    DrawSpriteUntinted(MessageSpritePtr, 30.0f, 30.0f);
    ctx = &RaceContexts[player];
    sec = ctx->stuntModeRemainingTimeMs / 1000;
    frac = ctx->stuntModeRemainingTimeMs % 1000;
    timeStr[0] = sec / 10 + '0';
    timeStr[1] = sec % 10 + '0';
    timeStr[2] = '"';
    timeStr[3] = frac / 100 + '0';
    timeStr[4] = frac % 100 / 10 + '0';
    timeStr[5] = '\0';
    SetFont(2);
    DrawTextRightAligned(610, lbl_80633088[0] + 65, 0xADDEA5FF, timeStr);
    SetFont(1);
    sprintf(scoreStr, "%d", StuntModeScorePlayer1[player]);
    DrawText(30, lbl_80633088[2] + 60, 0xD3BFEEFF, scoreStr);
    ConvertStringToGlyphs(scoreStr, glyphs, 1);
    width = GetGlyphStringWidth(glyphs) + 5;
    MessageSpritePtr->descriptor = 32;
    DrawSpriteUntinted(MessageSpritePtr, width + 30, lbl_80633088[0] + 75);
    DrawStuntScoreNotifications(player, pRenderMode->fbWidth >> 1, (pRenderMode->xfbHeight >> 1) - 10);
    Menu2DYOffset = lbl_80633088[4];
    DrawTurboHUD(player);
    Menu2DYOffset = 0;
}

// Steps the head icon of racer `player` in the rank grid: it pulses when it arrives in a slot, and when the racer's
// rank changes it waits 4 frames, then slides one slot at a time towards the new rank.
// TODO: the slides have DrawTurboHUD's differences: `diff` negated in place in the last FABS, and the target
// copied with `mr` in both snap branches (the original loads it straight into the stored register). Tried
// `diff = FABS(diff);` before the test (computes it before FABS(step)), as an assignment in the condition, the
// test swapped, `shown` set to the target first with empty snap branches, `u16`/`s16` types and decl orders.
// The `return`s of states 4 and 5 give the original's jump table (MWCC needs 8 case ranges); what these states are
// is unknown.
void UpdateHeadIconGridAnim(s32 player) {
    f32 diff;
    f32 step;
    s32 shown;
    s32 cur;

    switch (HeadIconGridAnims[player].state) {
    case 0:
    case 1:
        if (HeadIconGridAnims[player].pulseActive) {
            if (HeadIconGridAnims[player].pulseGrowing == 1) {
                HeadIconGridAnims[player].pulse += 0.3f;
                HeadIconGridAnims[player].pulse =
                    HeadIconGridAnims[player].pulse > 1.0f ? 1.0f : HeadIconGridAnims[player].pulse;
                if (HeadIconGridAnims[player].pulse == 1.0f) {
                    HeadIconGridAnims[player].pulseGrowing = 0;
                }
            } else {
                HeadIconGridAnims[player].pulse -= 0.3f;
                HeadIconGridAnims[player].pulse =
                    HeadIconGridAnims[player].pulse < 0.0f ? 0.0f : HeadIconGridAnims[player].pulse;
                if (HeadIconGridAnims[player].pulse == 0.0f) {
                    HeadIconGridAnims[player].pulseActive = 0;
                }
            }
        }
        if (RaceContexts[player].rank > HeadIconGridAnims[player].shownRank) {
            HeadIconGridAnims[player].state = 7;
            HeadIconGridAnims[player].delay = 4;
            HeadIconGridAnims[player].pulseActive = 0;
        } else if (RaceContexts[player].rank < HeadIconGridAnims[player].shownRank) {
            HeadIconGridAnims[player].state = 6;
            HeadIconGridAnims[player].delay = 4;
            HeadIconGridAnims[player].pulseActive = 0;
        }
        break;
    case 7:
        HeadIconGridAnims[player].delay--;
        if (HeadIconGridAnims[player].delay == 0) {
            if (RaceContexts[player].rank > HeadIconGridAnims[player].shownRank) {
                HeadIconGridAnims[player].shownRank++;
                HeadIconGridAnims[player].state = 3;
                HeadIconGridAnims[player].pulseActive = 0;
                HeadIconGridAnims[player].targetX = HeadIconGridSlotPositions[HeadIconGridAnims[player].shownRank].x;
                HeadIconGridAnims[player].targetY = HeadIconGridSlotPositions[HeadIconGridAnims[player].shownRank].y;
            } else {
                HeadIconGridAnims[player].state = 1;
            }
        }
        break;
    case 6:
        HeadIconGridAnims[player].delay--;
        if (HeadIconGridAnims[player].delay == 0) {
            if (RaceContexts[player].rank < HeadIconGridAnims[player].shownRank) {
                HeadIconGridAnims[player].shownRank--;
                HeadIconGridAnims[player].state = 2;
                HeadIconGridAnims[player].targetX = HeadIconGridSlotPositions[HeadIconGridAnims[player].shownRank].x;
                HeadIconGridAnims[player].targetY = HeadIconGridSlotPositions[HeadIconGridAnims[player].shownRank].y;
            } else {
                HeadIconGridAnims[player].state = 1;
            }
        }
        break;
    case 2:
        cur = HeadIconGridAnims[player].x;
        diff = HeadIconGridAnims[player].targetX - cur;
        if (FABS(diff) < 1e-5f) {
            shown = HeadIconGridAnims[player].targetX;
        } else {
            step = diff > 0.0f ? 4.0f : -4.0f;
            if (FABS(diff) < FABS(step)) {
                shown = HeadIconGridAnims[player].targetX;
            } else {
                shown = cur + step;
            }
        }
        HeadIconGridAnims[player].x = shown;
        cur = HeadIconGridAnims[player].y;
        diff = HeadIconGridAnims[player].targetY - cur;
        if (FABS(diff) < 1e-5f) {
            shown = HeadIconGridAnims[player].targetY;
        } else {
            step = diff > 0.0f ? 4.0f : -4.0f;
            if (FABS(diff) < FABS(step)) {
                shown = HeadIconGridAnims[player].targetY;
            } else {
                shown = cur + step;
            }
        }
        HeadIconGridAnims[player].y = shown;
        if (HeadIconGridAnims[player].x == HeadIconGridAnims[player].targetX &&
            HeadIconGridAnims[player].y == HeadIconGridAnims[player].targetY) {
            HeadIconGridAnims[player].state = 1;
            HeadIconGridAnims[player].pulseActive = 1;
            HeadIconGridAnims[player].pulseGrowing = 1;
            HeadIconGridAnims[player].pulse = 0.0f;
        }
        break;
    case 3:
        cur = HeadIconGridAnims[player].x;
        diff = HeadIconGridAnims[player].targetX - cur;
        if (FABS(diff) < 1e-5f) {
            shown = HeadIconGridAnims[player].targetX;
        } else {
            step = diff > 0.0f ? 4.0f : -4.0f;
            if (FABS(diff) < FABS(step)) {
                shown = HeadIconGridAnims[player].targetX;
            } else {
                shown = cur + step;
            }
        }
        HeadIconGridAnims[player].x = shown;
        cur = HeadIconGridAnims[player].y;
        diff = HeadIconGridAnims[player].targetY - cur;
        if (FABS(diff) < 1e-5f) {
            shown = HeadIconGridAnims[player].targetY;
        } else {
            step = diff > 0.0f ? 4.0f : -4.0f;
            if (FABS(diff) < FABS(step)) {
                shown = HeadIconGridAnims[player].targetY;
            } else {
                shown = cur + step;
            }
        }
        HeadIconGridAnims[player].y = shown;
        if (HeadIconGridAnims[player].x == HeadIconGridAnims[player].targetX &&
            HeadIconGridAnims[player].y == HeadIconGridAnims[player].targetY) {
            HeadIconGridAnims[player].state = 1;
        }
        break;
    case 4:
        return;
    case 5:
        return;
    }
}

// Draws the rank grid: the head icon of each racer (sliding ones first, so the others are drawn over them), the
// numbered slots, with player 1's own slot pulsing, and a finish flag over the slots of the racers that finished.
// TODO: registers: the first loop's counter is in r22 in the original (r21 here, which the original gives to the
// last loop's color). Declaration orders, a do/while and another counter variable change nothing; nor do a
// while loop with i++ in the argument, and rewrite_search (105 rewrites).
void DrawHeadIconGridHUD(void) {
    char str[32]; // TODO: the size is a guess from the frame
    s32 i;
    s32 j;
    u32 color;
    s32 r;
    s32 g;
    s32 b;
    f32 scale;

    if (TransitionStateMaybe == -1) {
        for (i = 0; i < 8; i++) {
            UpdateHeadIconGridAnim(i);
        }
    }
    for (i = 0; i < 8; i++) {
        if (HeadIconGridAnims[i].state == 3) {
            HeadIconSpritePtr->descriptor = JetSkis[i].character;
            DrawSpriteUntinted(HeadIconSpritePtr, HeadIconGridAnims[i].x + 14, HeadIconGridAnims[i].y);
        }
    }
    for (i = 0; i < 8; i++) {
        if (HeadIconGridAnims[i].state != 3) {
            HeadIconSpritePtr->descriptor = JetSkis[i].character;
            if (HeadIconGridAnims[i].pulseActive == 1) {
                if (TransitionStateMaybe != -1) {
                    DrawSpriteScaledCentered(HeadIconSpritePtr, HeadIconGridAnims[i].x + 14, HeadIconGridAnims[i].y,
                                             1.8f, 1.8f);
                } else {
                    scale = 1.0f + 0.8f * HeadIconGridAnims[i].pulse;
                    DrawSpriteScaledCentered(HeadIconSpritePtr, HeadIconGridAnims[i].x + 14, HeadIconGridAnims[i].y,
                                             scale, scale);
                }
            } else {
                DrawSpriteUntinted(HeadIconSpritePtr, HeadIconGridAnims[i].x + 14, HeadIconGridAnims[i].y);
            }
        }
    }
    for (i = 0; i < 8; i++) {
        if (i == RaceContexts[0].rank && HeadIconGridAnims[0].state == 1) {
            HeadIconSpritePtr->descriptor = 10;
        } else {
            HeadIconSpritePtr->descriptor = 9;
        }
        DrawSpriteUntinted(HeadIconSpritePtr, HeadIconGridSlotPositions[i].x, HeadIconGridSlotPositions[i].y);
        SetFont(3);
        sprintf(str, "%d", i + 1);
        if (i == RaceContexts[0].rank && HeadIconGridAnims[0].state == 1) {
            r = 255.0f * HudPulseFactor;
            g = 248.0f * HudPulseFactor;
            b = 41.0f * HudPulseFactor;
            if (TransitionStateMaybe == -1) {
                color = r << 24 | g << 16 | b << 8 | 0xFF;
            } else {
                color = 0xFFF829FF;
            }
            DrawText(HeadIconGridSlotPositions[i].x + 3, HeadIconGridSlotPositions[i].y + 6, color, str);
        } else {
            DrawText(HeadIconGridSlotPositions[i].x + 3, HeadIconGridSlotPositions[i].y + 6, 0xFFFFFFFF, str);
        }
    }
    for (i = 0; i < 8; i++) {
        for (j = 0; j < 8; j++) {
            if (i == HeadIconGridAnims[j].shownRank && RaceContexts[j].raceFinished) {
                if (j == 0) {
                    HeadIconSpritePtr->descriptor = 8;
                    DrawSpriteUntinted(HeadIconSpritePtr, HeadIconGridSlotPositions[i].x,
                                       HeadIconGridSlotPositions[i].y);
                    r = 255.0f * HudPulseFactor;
                    g = 248.0f * HudPulseFactor;
                    b = 41.0f * HudPulseFactor;
                    if (TransitionStateMaybe == -1) {
                        color = r << 24 | g << 16 | b << 8 | 0xFF;
                    } else {
                        color = 0xFFF829FF;
                    }
                    sprintf(str, "%d", i + 1);
                    DrawText(HeadIconGridSlotPositions[i].x + 3, HeadIconGridSlotPositions[i].y + 6, color, str);
                } else {
                    HeadIconSpritePtr->descriptor = 8;
                    DrawSpriteUntinted(HeadIconSpritePtr, HeadIconGridSlotPositions[i].x,
                                       HeadIconGridSlotPositions[i].y);
                    SetFont(3);
                    sprintf(str, "%d", i + 1);
                    DrawText(HeadIconGridSlotPositions[i].x + 3, HeadIconGridSlotPositions[i].y + 6, 0xFF0000FF,
                             str);
                }
            }
        }
    }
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
// TODO: the 16 unknown bytes between `str` and the float-to-int slots are unexplained (`char* labels[4]` would fit).
void DrawClassificationRaceTime(s32 timeMs, s32 x, s32 y, BOOL highlight) {
    u8 _[16];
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

// The end of race classification of the championship: each racer's head icon pops into its row in finishing order,
// then its total time is shown.
// TODO: registers: `i` is in r24 here and r23 in the original, and the last loop swaps `i` and `x`; declaration orders,
// `x = i = 0` and the order of the steps don't fix it. Neither do a separate x local for either loop, `x = 0;`
// before the loop, or `j` as the first loop's counter; rewrite_search finds nothing (0 with registers masked).
void DrawChampionshipRaceEndClassificationHUD(void) {
    char str[32]; // TODO: the size is a guess from the frame
    s32 i;
    s32 j;
    u32 color;
    s32 r;
    s32 g;
    s32 b;
    s32 x;
    f32 scale;

    DrawTranslucentBlackBackground();
    lbl_806918CA += 50;
    lbl_806918CA = lbl_806918CA > 255 ? 255 : lbl_806918CA;
    MenuFadeAlpha = lbl_806918CA;
    for (i = 0; i < 8; i++) {
        if (RaceContexts[i].raceFinished && ClassificationIconPopFrame[RaceContexts[i].rank] > 0) {
            HeadIconSpritePtr->descriptor = JetSkis[i].character;
            scale = 1.3f + ClassificationIconPopScale[ClassificationIconPopFrame[RaceContexts[i].rank]];
            DrawSpriteScaledCentered(HeadIconSpritePtr, RaceContexts[i].rank * 25 + 154,
                                     ClassificationSlotPositions[RaceContexts[i].rank].y, scale, scale);
        }
    }
    for (i = x = 0; i < 8; i++, x += 25) {
        if (i == RaceContexts[0].rank) {
            HeadIconSpritePtr->descriptor = 10;
        } else {
            HeadIconSpritePtr->descriptor = 9;
        }
        DrawSpriteScaledCentered(HeadIconSpritePtr, x + 140, ClassificationSlotPositions[i].y, 1.3f, 1.3f);
        SetFont(8);
        sprintf(str, "%d", i + 1);
        if (i == RaceContexts[0].rank) {
            r = 255.0f * HudPulseFactor;
            g = 248.0f * HudPulseFactor;
            b = 41.0f * HudPulseFactor;
            if (TransitionStateMaybe == -1) {
                color = r << 24 | g << 16 | b << 8 | 0xFF;
            } else {
                color = 0xFFF829FF;
            }
            DrawText(x + 142, ClassificationSlotPositions[i].y - 8, color, str);
        } else {
            DrawText(x + 142, ClassificationSlotPositions[i].y - 8, 0xFFFFFFFF, str);
        }
    }
    for (i = x = 0; i < 8; i++, x += 25) {
        for (j = 0; j < 8; j++) {
            if (i == RaceContexts[j].rank && RaceContexts[j].raceFinished) {
                if (j == 0) {
                    HeadIconSpritePtr->descriptor = 8;
                    DrawSpriteScaledCentered(HeadIconSpritePtr, x + 140, ClassificationSlotPositions[i].y, 1.3f,
                                             1.3f);
                    r = 255.0f * (1.0f - HudPulseFactor) + 80.0f * HudPulseFactor;
                    g = 200.0f * (1.0f - HudPulseFactor) + 80.0f * HudPulseFactor;
                    b = 0.0f * (1.0f - HudPulseFactor) + 80.0f * HudPulseFactor;
                    if (TransitionStateMaybe == -1) {
                        color = r << 24 | g << 16 | b << 8 | 0xFF;
                    } else {
                        color = 0xFFF829FF;
                    }
                    SetFont(8);
                    sprintf(str, "%d", i + 1);
                    DrawText(x + 142, ClassificationSlotPositions[i].y - 8, color, str);
                    if (ClassificationRowDelay[i] > 0) {
                        if (i > 0) {
                            if (ClassificationRowDelay[i - 1] == 0) {
                                ClassificationRowDelay[i]--;
                                ClassificationRowDelay[i] = ClassificationRowDelay[i] < 0 ? 0 : ClassificationRowDelay[i];
                            }
                        } else {
                            ClassificationRowDelay[i]--;
                            ClassificationRowDelay[i] = ClassificationRowDelay[i] < 0 ? 0 : ClassificationRowDelay[i];
                        }
                    } else {
                        ClassificationIconPopFrame[i]++;
                        ClassificationIconPopFrame[i] = ClassificationIconPopFrame[i] >= 8 ? 7 : ClassificationIconPopFrame[i];
                        if (ClassificationIconPopFrame[i] == 7) {
                            DrawClassificationRaceTime(RaceContexts[j].curTotalTimeMs, x + 223,
                                                       ClassificationSlotPositions[i].y - 8, TRUE);
                        }
                    }
                } else {
                    HeadIconSpritePtr->descriptor = 8;
                    DrawSpriteScaledCentered(HeadIconSpritePtr, x + 140, ClassificationSlotPositions[i].y, 1.3f,
                                             1.3f);
                    SetFont(8);
                    sprintf(str, "%d", i + 1);
                    DrawText(x + 142, ClassificationSlotPositions[i].y - 8, 0xFF0000FF, str);
                    if (ClassificationRowDelay[i] > 0) {
                        if (i > 0) {
                            if (ClassificationRowDelay[i - 1] == 0) {
                                ClassificationRowDelay[i]--;
                                ClassificationRowDelay[i] = ClassificationRowDelay[i] < 0 ? 0 : ClassificationRowDelay[i];
                            }
                        } else {
                            ClassificationRowDelay[i]--;
                            ClassificationRowDelay[i] = ClassificationRowDelay[i] < 0 ? 0 : ClassificationRowDelay[i];
                        }
                    } else {
                        ClassificationIconPopFrame[i]++;
                        ClassificationIconPopFrame[i] = ClassificationIconPopFrame[i] >= 8 ? 7 : ClassificationIconPopFrame[i];
                        if (ClassificationIconPopFrame[i] == 7) {
                            DrawClassificationRaceTime(RaceContexts[j].curTotalTimeMs, x + 223,
                                                       ClassificationSlotPositions[i].y - 8, FALSE);
                        }
                    }
                }
                break;
            }
        }
    }
    MenuFadeAlpha = 255;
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
// TODO: the 24 unknown bytes between `str` and the float-to-int slots are unexplained.
void DrawLapSplitDiff(s32 timeMs, BOOL behind) {
    u8 _[24];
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

// Draws the buoy miss markers of the single player HUDs: one per allowed miss, crossed out for each miss, the
// newest cross growing in.
void DrawBuoyMissMarkersHUD(s32 player) {
    s32 i;
    BOOL growing = FALSE;

    if (player == 0 && GameKind.numPlayers == 1 && RaceContexts[player].retireStatus == 1) {
        return;
    }
    MessageSpritePtr->descriptor = 10;
    for (i = 0; i < MaxBuoyMisses; i++) {
        DrawSpriteUntinted(MessageSpritePtr, i * 45 + 25, 400.0f);
    }
    // TODO: player 0's misses, whatever `player` is
    if (RaceContexts[0].totalMisses >= MaxBuoyMisses) {
        for (i = 0; i < MaxBuoyMisses; i++) {
            MessageSpritePtr->descriptor = 9;
            DrawSpriteUntinted(MessageSpritePtr, i * 45 + 25, 400.0f);
        }
    } else if (TransitionStateMaybe != -1) {
        for (i = MaxBuoyMisses - lbl_80633180[player]; i < MaxBuoyMisses; i++) {
            MessageSpritePtr->descriptor = 9;
            DrawSpriteUntinted(MessageSpritePtr, i * 45 + 25, 400.0f);
        }
    } else {
        MessageSpritePtr->descriptor = 9;
        for (i = MaxBuoyMisses - lbl_80633180[player]; i < MaxBuoyMisses; i++) {
            if (growing) {
                BuoyMissMarkerState[player][i] = 2;
                DrawSpriteUntinted(MessageSpritePtr, i * 45 + 25, 400.0f);
            } else if (BuoyMissMarkerState[player][i] == 2) {
                DrawSpriteUntinted(MessageSpritePtr, i * 45 + 25, 400.0f);
                growing = TRUE;
            } else if (BuoyMissMarkerState[player][i] == 1) {
                growing = TRUE;
                BuoyMissMarkerScale[player][i] += 0.3f;
                BuoyMissMarkerScale[player][i] = BuoyMissMarkerScale[player][i] > 1.4f ? 1.4f : BuoyMissMarkerScale[player][i];
                DrawSpriteScaledCentered(MessageSpritePtr, i * 45 + 25, 400.0f, BuoyMissMarkerScale[player][i],
                                         BuoyMissMarkerScale[player][i]);
                if (BuoyMissMarkerScale[player][i] == 1.4f) {
                    BuoyMissMarkerState[player][i] = 2;
                }
                lbl_806331E0[player][i]++;
            }
        }
    }
}

// Draws the turbo meter of one split screen window at (x, y): the windows on the left (layouts 0 and 1) have it on
// the right side.
// TODO: the turbo smoothing has DrawTurboHUD's differences (the meter copied with `mr`, `diff` not negated in place
// in the last FABS); see the TODO there for what was tried.
void DrawTurboMultiplayerHUD(s32 player, s32 x, s32 y, s32 layout) {
    static u16 signAlphaFalling = TRUE;
    static u16 signAlpha = 255;
    static u16 blinkFrames;
    s32 shown;
    f32 step;
    f32 diff;
    s32 i;
    s32 yOffset;

    if (layout == 1 || layout == 4 || layout == 7 || layout == 8) {
        yOffset = -30;
    } else {
        yOffset = 0;
    }
    MessageSpritePtr->descriptor = 39;
    MessageSpritePtr->alpha = 255;
    if (layout == 0 || layout == 1) {
        DrawSpriteScaledCentered(MessageSpritePtr, x + 465, y + 185 + yOffset, 0.75f, 0.75f);
    } else {
        DrawSpriteScaledCentered(MessageSpritePtr, x + 155, y + 185 + yOffset, 0.75f, 0.75f);
    }
    if (TransitionStateMaybe == -1) {
        shown = HudDisplayedTurboMeter[player];
        diff = JetSkis[player].turboMeter - shown;
        if (FABS(diff) < 1e-5f) {
            shown = JetSkis[player].turboMeter;
        } else {
            step = diff > 0.0f ? 7.0f : -7.0f;
            if (FABS(diff) < FABS(step)) {
                shown = JetSkis[player].turboMeter;
            } else {
                shown += step;
            }
        }
        HudDisplayedTurboMeter[player] = shown;
    }
    lbl_80633240[player] = HudDisplayedTurboMeter[player] / 15;
    if (lbl_80633240[player] > 5) {
        lbl_80633240[player] = 5;
    }
    MessageSpritePtr->descriptor = 41;
    for (i = 0; i < lbl_80633240[player] && i < 4; i++) {
        if (layout == 0 || layout == 1) {
            DrawSpriteScaledCentered(MessageSpritePtr, x + TurboPipPositionsMultiRight[i][0],
                                     y + TurboPipPositionsMultiRight[i][1] + yOffset, 0.75f, 0.75f);
        } else {
            DrawSpriteScaledCentered(MessageSpritePtr, x + TurboPipPositionsMultiLeft[i][0],
                                     y + TurboPipPositionsMultiLeft[i][1] + yOffset, 0.75f, 0.75f);
        }
    }
    if (HudDisplayedTurboMeter[player] >= 75) {
        if (TransitionStateMaybe == -1) {
            if (JetSkis[player].turboFramesLeft == 0) {
                if (signAlphaFalling) {
                    signAlpha -= 10;
                    if (signAlpha <= 50) {
                        signAlpha = 50;
                        signAlphaFalling = FALSE;
                    }
                } else {
                    signAlpha += 10;
                    if (signAlpha >= 255) {
                        signAlpha = 255;
                        signAlphaFalling = TRUE;
                    }
                }
                MessageSpritePtr->descriptor = 42;
                MessageSpritePtr->alpha = signAlpha;
                if (layout == 0 || layout == 1) {
                    DrawSpriteScaledCentered(MessageSpritePtr, x + 575, y + 188 + yOffset, 0.75f, 0.75f);
                } else {
                    DrawSpriteScaledCentered(MessageSpritePtr, x + 265, y + 188 + yOffset, 0.75f, 0.75f);
                }
                MessageSpritePtr->alpha = 255;
            } else {
                if (blinkFrames % 4 == 0) {
                    MessageSpritePtr->descriptor = 42;
                    if (layout == 0 || layout == 1) {
                        DrawSpriteScaledCentered(MessageSpritePtr, x + 575, y + 188 + yOffset, 0.75f, 0.75f);
                    } else {
                        DrawSpriteScaledCentered(MessageSpritePtr, x + 265, y + 188 + yOffset, 0.75f, 0.75f);
                    }
                }
                blinkFrames++;
            }
        } else {
            MessageSpritePtr->descriptor = 42;
            if (layout == 0 || layout == 1) {
                DrawSpriteScaledCentered(MessageSpritePtr, x + 575, y + 188 + yOffset, 0.75f, 0.75f);
            } else {
                DrawSpriteScaledCentered(MessageSpritePtr, x + 265, y + 188 + yOffset, 0.75f, 0.75f);
            }
        }
    }
}

// Draws the buoy miss markers of one split screen window at (x, y), like DrawBuoyMissMarkersHUD at half size.
void DrawBuoyMissMarkersMultiplayerHUD(s32 player, s32 x, s32 y, s32 layout) {
    s32 i;
    s32 yOffset;
    BOOL growing = FALSE;

    if (layout == 1 || layout == 4 || layout == 7 || layout == 8) {
        yOffset = -30;
    } else {
        yOffset = 0;
    }
    MessageSpritePtr->descriptor = 10;
    for (i = 0; i < MaxBuoyMisses; i++) {
        DrawSpriteScaledCentered(MessageSpritePtr, x + (i * 20 + 5), y + 200 + yOffset, 0.5f, 0.5f);
    }
    if (RaceContexts[player].totalMisses >= MaxBuoyMisses) {
        for (i = 0; i < MaxBuoyMisses; i++) {
            MessageSpritePtr->descriptor = 9;
            DrawSpriteScaledCentered(MessageSpritePtr, x + (i * 20 + 5), y + 198 + yOffset, 0.5f, 0.5f);
        }
    } else if (TransitionStateMaybe != -1) {
        MessageSpritePtr->descriptor = 9;
        for (i = MaxBuoyMisses - lbl_80633180[player]; i < MaxBuoyMisses; i++) {
            DrawSpriteScaledCentered(MessageSpritePtr, x + (i * 20 + 5), y + 198 + yOffset, 0.5f, 0.5f);
        }
    } else {
        MessageSpritePtr->descriptor = 9;
        for (i = MaxBuoyMisses - lbl_80633180[player]; i < MaxBuoyMisses; i++) {
            if (growing) {
                BuoyMissMarkerState[player][i] = 2;
                DrawSpriteScaledCentered(MessageSpritePtr, x + (i * 20 + 5), y + 198 + yOffset, 0.5f, 0.5f);
            }
            if (BuoyMissMarkerState[player][i] == 2) {
                growing = TRUE;
                DrawSpriteScaledCentered(MessageSpritePtr, x + (i * 20 + 5), y + 198 + yOffset, 0.5f, 0.5f);
            } else if (BuoyMissMarkerState[player][i] == 1) {
                growing = TRUE;
                BuoyMissMarkerScale[player][i] += 0.3f;
                BuoyMissMarkerScale[player][i] = BuoyMissMarkerScale[player][i] > 1.4f ? 1.4f : BuoyMissMarkerScale[player][i];
                DrawSpriteScaledCentered(MessageSpritePtr, x + (i * 20 + 5), y + 198 + yOffset,
                                         0.5f * BuoyMissMarkerScale[player][i], 0.5f * BuoyMissMarkerScale[player][i]);
                if (BuoyMissMarkerScale[player][i] == 1.4f) {
                    BuoyMissMarkerState[player][i] = 2;
                }
                lbl_806331E0[player][i]++;
            }
        }
    }
}

// Draws the HUD of player `player` in its split screen window at (x, y): the lap banner (or the stunt mode's
// labels and score), the speed, the rank (or the stunt mode's time), the missed buoys, and the turbo meter, with
// the turbo's flash and the missed buoy marker that slides to its slot.
// TODO: the 164 unknown bytes between scoreStr and timeStr may be a larger timeStr (172 bytes) or an unused buffer.
void DrawPlayerMultiplayerHUD(s32 player, s32 x, s32 y, s32 layout) {
    char rankStr[8]; // TODO: the sizes of the three buffers are guesses
    char scoreStr[128];
    u8 _[164];
    char timeStr[8];
    RaceContext* ctx;
    s32 yOffset;
    s32 sec;
    s32 frac;
    s32 frames;
    s16 markerX;
    s16 markerY;
    s16 markerW;
    s16 markerH;
    f32 t;

    ctx = &RaceContexts[player];
    if (layout == 0 || layout == 2 || layout == 3 || layout == 5 || layout == 6) {
        yOffset = 15;
    } else {
        yOffset = -14;
    }
    SetFont(3);
    if (layout == 0 || layout == 1) {
        if (lbl_80691460 == 3) {
            MessageSpritePtr->descriptor = 23;
            MessageSpritePtr->color1 = 0x9D47CFFF;
            DrawSpriteWithBlendMode(MessageSpritePtr, x + 15, y + 19 + yOffset, GX_BM_BLEND, GX_BL_DSTCLR, GX_BL_ZERO,
                                    GX_LO_NOOP);
            MessageSpritePtr->descriptor = 29;
            DrawSpriteUntinted(MessageSpritePtr, x + 15, y + 19 + yOffset);
            MessageSpritePtr->descriptor = 23;
            MessageSpritePtr->color1 = 0x5ACF47FF;
            DrawSpriteWithBlendMode(MessageSpritePtr, x + 550, y + 19 + yOffset, GX_BM_BLEND, GX_BL_DSTCLR, GX_BL_ZERO,
                                    GX_LO_NOOP);
            MessageSpritePtr->descriptor = 30;
            DrawSpriteUntinted(MessageSpritePtr, x + 550, y + 19 + yOffset);
            SetFont(2);
            sprintf(scoreStr, "%d", StuntModeScorePlayer1[player]);
            DrawTextScaled(0.5f, x + 25, y + 44 + yOffset, 0xD3BFEEFF, scoreStr);
        } else {
            MessageSpritePtr->descriptor = 23;
            MessageSpritePtr->color1 = 0x0D1EBAFF;
            DrawSpriteWithBlendMode(MessageSpritePtr, x + 550, y + 19 + yOffset, GX_BM_BLEND, GX_BL_DSTCLR, GX_BL_ZERO,
                                    GX_LO_NOOP);
            MessageSpritePtr->descriptor = 28;
            DrawSpriteUntinted(MessageSpritePtr, x + 550, y + 19 + yOffset);
            MessageSpritePtr->descriptor = 23;
            MessageSpritePtr->color1 = LapBannerColors[ctx->currentLap];
            DrawSpriteWithBlendMode(MessageSpritePtr, x + 15, y + 19 + yOffset, GX_BM_BLEND, GX_BL_DSTCLR, GX_BL_ZERO,
                                    GX_LO_NOOP);
            MessageSpritePtr->descriptor = ctx->currentLap + 24;
            DrawSpriteUntinted(MessageSpritePtr, x + 15, y + 19 + yOffset);
        }
    } else if (lbl_80691460 == 3) {
        MessageSpritePtr->descriptor = 23;
        MessageSpritePtr->color1 = 0x5ACF47FF;
        DrawSpriteWithBlendMode(MessageSpritePtr, x + 245, y + 19 + yOffset, GX_BM_BLEND, GX_BL_DSTCLR, GX_BL_ZERO, GX_LO_NOOP);
        MessageSpritePtr->descriptor = 30;
        DrawSpriteUntinted(MessageSpritePtr, x + 245, y + 19 + yOffset);
        MessageSpritePtr->descriptor = 23;
        MessageSpritePtr->color1 = 0x9D47CFFF;
        DrawSpriteWithBlendMode(MessageSpritePtr, x + 15, y + 19 + yOffset, GX_BM_BLEND, GX_BL_DSTCLR, GX_BL_ZERO, GX_LO_NOOP);
        MessageSpritePtr->descriptor = 29;
        DrawSpriteUntinted(MessageSpritePtr, x + 15, y + 19 + yOffset);
        SetFont(2);
        sprintf(scoreStr, "%d", StuntModeScorePlayer1[player]);
        DrawTextScaled(0.5f, x + 25, y + 44 + yOffset, 0xD3BFEEFF, scoreStr);
    } else {
        MessageSpritePtr->descriptor = 23;
        MessageSpritePtr->color1 = 0x0D1EBAFF;
        DrawSpriteWithBlendMode(MessageSpritePtr, x + 240, y + 19 + yOffset, GX_BM_BLEND, GX_BL_DSTCLR, GX_BL_ZERO, GX_LO_NOOP);
        MessageSpritePtr->descriptor = 28;
        DrawSpriteUntinted(MessageSpritePtr, x + 240, y + 19 + yOffset);
        MessageSpritePtr->descriptor = 23;
        MessageSpritePtr->color1 = LapBannerColors[ctx->currentLap];
        DrawSpriteWithBlendMode(MessageSpritePtr, x + 15, y + 19 + yOffset, GX_BM_BLEND, GX_BL_DSTCLR, GX_BL_ZERO, GX_LO_NOOP);
        MessageSpritePtr->descriptor = ctx->currentLap + 24;
        DrawSpriteUntinted(MessageSpritePtr, x + 15, y + 19 + yOffset);
    }
    DrawSpeedometer(player, TRUE, x, y + yOffset);
    if (lbl_80691460 == 3) {
        sec = RaceContexts[player].stuntModeRemainingTimeMs / 1000;
        frac = RaceContexts[player].stuntModeRemainingTimeMs % 1000;
        timeStr[0] = sec / 10 + '0';
        timeStr[1] = sec % 10 + '0';
        timeStr[2] = '"';
        timeStr[3] = frac / 100 + '0';
        // TODO: the last digit is the milliseconds' one, where DrawStuntModeRaceHUD shows the hundredths
        timeStr[4] = frac % 10 + '0';
        timeStr[5] = '\0';
        SetFont(2);
        if (layout == 0 || layout == 1) {
            DrawTextScaledRightAligned(0.5f, 675, y + 44 + yOffset, 0xADDEA5FF, timeStr);
        } else {
            DrawTextScaledRightAligned(0.5f, x + 370, y + 44 + yOffset, 0xADDEA5FF, timeStr);
        }
    } else {
        rankStr[0] = ctx->rank + '1';
        rankStr[1] = '\0';
        SetFont(2);
        if (layout == 0 || layout == 1) {
            DrawTextScaledRightAligned(0.5f, 620, y + 43 + yOffset, 0xF3E6BAFF, rankStr);
        } else {
            DrawTextScaledRightAligned(0.5f, x + 310, y + 44 + yOffset, 0xF3E6BAFF, rankStr);
        }
        DrawBuoyMissMarkersMultiplayerHUD(player, x, y, layout);
    }

    // The turbo meter's flash: 0.9 down to 0 when a full meter is used, -1 up to 1 when it fills up.
    if (HudDisplayedTurboMeter[player] == 75 && JetSkis[player].turboMeter < 75 &&
        1.0f == SmthStartBoostFloat[player]) {
        SmthStartBoostFloat[player] = 0.9f;
    }
    if (SmthStartBoostFloat[player] > 0.0f && SmthStartBoostFloat[player] < 1.0f) {
        SmthStartBoostFloat[player] -= 0.1f;
        if (SmthStartBoostFloat[player] <= 0.0f) {
            SmthStartBoostFloat[player] = 0.0f;
        }
    } else if (SmthStartBoostFloat[player] < 0.0f) {
        SmthStartBoostFloat[player] += 0.1f;
        if (SmthStartBoostFloat[player] >= 0.0f) {
            SmthStartBoostFloat[player] = 1.0f;
        }
    }
    if (HudDisplayedTurboMeter[player] == 75 && 1.0f == SmthStartBoostFloat[player]) {
        SmthStartBoostFloat[player] = 1.0f;
    }

    if (ctx->buoyPassResult == 2) {
        // A missed buoy: its marker slides from the middle of the window to its slot.
        BuoyMissSlideState[player] = 2;
        BuoyMissSlideFrames[player] = 25;
        BuoyMissSlideTargetX[player] = 5.0f + 0.5f * ((4 - lbl_80633180[player]) * 20) - 50.0f;
        BuoyMissSlideProgress[player] = 0.0f;
    } else if ((ctx->buoyPassResult == 1 || ctx->smthBuoyMissed == 1) && HudDisplayedTurboMeter[player] < 75 &&
               JetSkis[player].turboMeter == 75 && 0.0f == SmthStartBoostFloat[player]) {
        SmthStartBoostFloat[player] = -1.0f;
    }
    if (BuoyMissSlideFrames[player] != 0) {
        if (TransitionStateMaybe == -1) {
            BuoyMissSlideFrames[player]--;
        }
        frames = BuoyMissSlideFrames[player];
        if (frames == 0) {
            BuoyMissSlideState[player] = 0;
        }
        if (BuoyMissSlideState[player] == 2 && BuoyMissSlideFrames[player] != 0) {
            if (frames > 15) {
                if (NumHumanPlayers == 2) {
                    markerX = 253;
                } else {
                    markerX = 96;
                }
                markerY = 60;
                markerW = 135;
                markerH = 50;
            } else {
                if (NumHumanPlayers == 2) {
                    markerX = 253.0f * (1.0f - BuoyMissSlideProgress[player]) +
                              BuoyMissSlideTargetX[player] * BuoyMissSlideProgress[player];
                } else {
                    markerX = 96.0f * (1.0f - BuoyMissSlideProgress[player]) +
                              BuoyMissSlideTargetX[player] * BuoyMissSlideProgress[player];
                }
                markerY = 240.0f * BuoyMissSlideProgress[player] + 60.0f * (1.0f - BuoyMissSlideProgress[player]);
                markerW = 16.0f * BuoyMissSlideProgress[player] + 135.0f * (1.0f - BuoyMissSlideProgress[player]);
                markerH = 8.0f * BuoyMissSlideProgress[player] + 50.0f * (1.0f - BuoyMissSlideProgress[player]);
                BuoyMissSlideProgress[player] =
                    0.1f + BuoyMissSlideProgress[player] + 0.2f * BuoyMissSlideProgress[player];
            }
            t = BuoyMissSlideProgress[player];
            if (t >= 0.95f && BuoyMissMarkerState[player][MaxBuoyMisses - ctx->totalMisses] == 0) {
                lbl_80633180[player] = ctx->totalMisses;
                BuoyMissMarkerScale[player][MaxBuoyMisses - ctx->totalMisses] = 0.1f;
                lbl_806331E0[player][MaxBuoyMisses - ctx->totalMisses] = 1;
                BuoyMissMarkerState[player][MaxBuoyMisses - ctx->totalMisses] = 1;
            }
            if (BuoyMissSlideProgress[player] >= 1.0f) {
                BuoyMissSlideProgress[player] = 1.0f;
            } else {
                MessageSpritePtr->descriptor = 22;
                DrawSpriteResizedCentered(MessageSpritePtr, markerX + x, markerY + y, markerW, markerH);
            }
        }
    }
    DrawTurboMultiplayerHUD(player, x, y, layout);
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
void DrawStuntTimeCountdownHUD(s32 player) {
    char str[8];
    RaceContext* ctx = &RaceContexts[player];
    s16 sec = ctx->stuntModeRemainingTimeMs / 1000;
    f32 timeLeft = ctx->stuntModeRemainingTimeMs / 1000.0f;

    if (timeLeft <= 5.0f && !ctx->raceFinished && !ctx->retireStatus &&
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

// Draws the stunt mode score popups of player `player` at (x, y), and the "TIME EXTEND" banner.
void DrawStuntScoreNotifications(s16 player, s16 x, s16 y) {
    char label[40]; // TODO: the frame only says 33 to 40 bytes
    char pointsStr[16];
    StuntScoreNotification* n;
    s32 i;
    s32 textX;
    s32 textY;
    u32 color;
    f32 scale;
    f32 pointsScale;

    if (TransitionStateMaybe != 12 && !(ScreenTransitionFlags & 0x80000000)) {
        DrawStuntTimeCountdownHUD(player);
    }
    SetFont(8);
    for (i = 0; i < 4; i++) {
        n = &StuntScoreNotifications[player][i];
        if (n->kind == 0) {
            continue;
        }
        if (n->ageFrames < 4) {
            MenuFadeAlpha = n->ageFrames * 255 / 4;
        } else if (n->ageFrames > 19) {
            MenuFadeAlpha = (23 - n->ageFrames) * 255 / 4;
        } else {
            MenuFadeAlpha = 255;
        }
        switch (n->kind) {
        case 1:
            sprintf(label, "TIME");
            color = 0xADDEA5FF;
            textX = x - n->xOffset;
            break;
        case 2:
            sprintf(label, "STUNT %d", StuntModeNumStuntsPlayer[player]);
            color = 0xD3BFEEFF;
            textX = x + n->xOffset;
            break;
        case 3:
            sprintf(label, "RING %d", PassedRingsPlayer1[player]);
            color = 0xD3BFEEFF;
            textX = x + n->xOffset;
            break;
        }
        textY = n->yBaseOffset + (y - 16.0f + n->yOffset);
        if (GameKind.numCharacters == 2) {
            if (n->ageFrames > 17) {
                scale = 1.2f - 0.2f * (n->ageFrames - 17);
                scale = scale < 0.1f ? 0.1f : scale;
                if (scale > 1.2f) {
                    scale = 1.19f;
                }
                DrawTextScaledCentered(scale, textX, textY, color, label);
            } else {
                DrawTextScaledCentered(1.2f, textX, textY, color, label);
            }
        } else {
            DrawTextScaledCentered(1.5f, textX, textY, color, label);
        }
        sprintf(pointsStr, "%d", n->points);
        if (GameKind.numCharacters == 2) {
            if (n->ageFrames > 17) {
                pointsScale = 1.2f - 0.2f * (n->ageFrames - 17);
                pointsScale = pointsScale < 0.1f ? 0.1f : pointsScale;
                if (pointsScale > 1.2f) {
                    pointsScale = 1.19f;
                }
                DrawTextScaledCentered(pointsScale, textX, textY + 35, color, pointsStr);
            } else {
                DrawTextScaledCentered(1.2f, textX, textY + 35, color, pointsStr);
            }
        } else {
            DrawTextScaledCentered(1.5f, textX, textY + 35, color, pointsStr);
        }
        MenuFadeAlpha = 255;
    }
    if (TimeExtendBannerFrames != 0 && GameKind_80690fe6 == 2) {
        if (TransitionStateMaybe == -1) {
            TimeExtendBannerFrames--;
            if (TimeExtendBannerFrames & 4) {
                color = 0x505050FF;
            } else {
                color = 0xFFC800FF;
            }
        } else {
            color = 0xFFC800FF;
        }
        sprintf(label, "TIME EXTEND");
        DrawTextScaledCentered(1.5f, 320, 100, color, label);
    }
}

// TODO: registers only: the original has `n` in r3, coloured before the four hoisted score pointers (r4 to r7);
// here it is r8 and they are r3 to r6. Tried: every switch case order, the total score update after the switch
// (both worse), `n` assigned in the `for` or as a statement, indexing `StuntScoreNotifications[player][i]`
// instead of `n`, `i++, n++`, and every declaration order.
void UpdateStuntScoreNotifications(s16 player) {
    s16 i;
    StuntScoreNotification* n = StuntScoreNotifications[player];

    for (i = 0; i < 4; n++, i++) {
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
            n->xOffset -= GameKind.numCharacters == 2 ? 60 : 20;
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

// Runs the start countdown: the beeps and the pit crew's "3, 2, 1, go", the start boost (a turbo for the racers that
// press A close to the go, the closer the bigger), and the drop of the start lights' board before and after.
void UpdateStartCountdown(void) {
    int i;
    s32 diff;

    if (RaceControlModeMaybe == 0) {
        return;
    }
    if (RaceControlModeMaybe == 2 && TransitionStateMaybe == -1) {
        RacePhaseMaybe = 3;
    }
    if (RaceControlModeMaybe == 1 || RaceControlModeMaybe == 2) {
        if (StartCountdownFramesLeftMaybe == StartCountdownFramesPerStep * 4 && GameKind_80690fe6 == 0) {
            if (OpeningStartSfx != 0xFFFFFFFF) {
                SndFXKeyOff(OpeningStartSfx);
            }
            OpeningStartSfx = 0xFFFFFFFF;
        }
        if (StartCountdownFramesLeftMaybe > StartCountdownFramesPerStep - 1 &&
            StartCountdownFramesLeftMaybe % StartCountdownFramesPerStep == StartCountdownFramesPerStep - 1 &&
            StartCountdownFramesLeftMaybe <= StartCountdownFramesPerStep * 4) {
            PlaySfx(3, 127, 255);
        }
        if (StartCountdownFramesLeftMaybe == StartCountdownFramesPerStep * 4 - 1) {
            QueueVoiceSfx(0x80000084, 0, 1, 0, 0, 5);
        } else if (StartCountdownFramesLeftMaybe == StartCountdownFramesPerStep * 3 - 1) {
            QueueVoiceSfx(0x80000083, 0, 1, 0, 0, 5);
        } else if (StartCountdownFramesLeftMaybe == StartCountdownFramesPerStep * 2 - 1) {
            QueueVoiceSfx(0x80000082, 0, 1, 0, 0, 5);
        } else if (StartCountdownFramesLeftMaybe == StartCountdownFramesPerStep) {
            PlaySfx(158, 127, 255);
            QueueVoiceSfx(0x80000085, 0, 1, 0, 0, 5);
            if (NumHumanPlayers == 1 && GameKind_80690fe6 == 0) {
                PlaySfx(193, 127, 255);
                SndFXAssignVolGroup2FXId(0, 4);
                PlaySfx(0, 127, 64);
                SndFXAssignVolGroup2FXId(0, 254);
            }
        }
        if (StartCountdownPhase == 0) {
            if ((lbl_806919E0 -= 3) <= 0) {
                lbl_806919E0 = 0;
                StartCountdownPhase = 1;
                for (i = 0; i < NumCharactersInRace; i++) {
                    StartBoostHandledFlags[i] = 0;
                }
            }
        } else {
            diff = StartCountdownFramesLeftMaybe - StartCountdownFramesPerStep;
            diff = diff >= 0 ? diff : -diff;
            if (diff < StartCountdownFramesPerStep) {
                for (i = 0; i < NumCharactersInRace; i++) {
                    if ((JetSkis[i].input.pressed & PAD_BUTTON_A) && !StartBoostHandledFlags[i]) {
                        if (diff <= 1) {
                            SetTurboMeter(i, 75);
                            CheckTurboMeterBecameFull(i);
                            HudDisplayedTurboMeter[i] = 75;
                            SmthStartBoostFloat[i] = 1.0f;
                        } else if (diff <= 2) {
                            SetTurboMeter(i, 60);
                            HudDisplayedTurboMeter[i] = 60;
                        } else if (diff <= 3) {
                            SetTurboMeter(i, 45);
                            HudDisplayedTurboMeter[i] = 45;
                        } else if (diff <= 4) {
                            SetTurboMeter(i, 30);
                            HudDisplayedTurboMeter[i] = 30;
                        } else if (diff <= 5) {
                            SetTurboMeter(i, 15);
                            HudDisplayedTurboMeter[i] = 15;
                        }
                        if (i < NumHumanPlayers && NextGameState == 5) {
                            AddRumble(i, (HudDisplayedTurboMeter[i] << 8) / 75,
                                      (HudDisplayedTurboMeter[i] << 8) / 75 / 45 + 1);
                        }
                        if (diff <= 5) {
                            RaceContexts[i].buoyPassResult = 1;
                        }
                        StartBoostHandledFlags[i] = 1;
                    }
                }
            }
            StartCountdownFramesLeftMaybe--;
            if (StartCountdownFramesLeftMaybe == StartCountdownFramesPerStep) {
                RaceControlModeMaybe = 2;
                lbl_806908B2 = 0;
                StartRaceMusic();
            } else if (StartCountdownFramesLeftMaybe <= 0) {
                RaceControlModeMaybe = 3;
                StartCountdownPhase = 2;
            }
        }
    } else if (StartCountdownPhase == 2 && TransitionStateMaybe == -1) {
        if ((lbl_806919E0 += 6) >= lbl_806919DC) {
            StartCountdownPhase = 0;
        }
    }
}

// Draws the start lights: three red lights that come on one by one during the countdown and the green light at the
// start, each fading out when it goes off, on a board that drops by lbl_806919E0 and swings.
// TODO: the 8 unknown bytes between the matrices and the int-to-float temps are unexplained (a fade inline for the
// four lights changed the code, not the frame).
void DrawStartLights(void) {
    u8 _[8];
    Mtx trans;
    Mtx mv;
    Mtx rot;
    Mtx proj; // TODO: MTXPerspective writes a Mtx44, the last row lands in `rot`
    Mtx view;
    GXColor color = { 255, 255, 255, 255 };
    s32 step;
    f32 angle;
    s32 i;

    step = (StartCountdownFramesLeftMaybe - 1) / StartCountdownFramesPerStep;
    if (step < 0) {
        step = 0;
    }
    if (StartCountdownPhase == 0) {
        step = 4;
    }
    if (step > 0 && step <= 3) {
        lbl_806919C8[0] = 255;
    } else if (lbl_806919C8[0] - 48 > 0) {
        lbl_806919C8[0] -= 48;
    } else {
        lbl_806919C8[0] = 0;
    }
    if (step > 0 && step <= 2) {
        lbl_806919C8[1] = 255;
    } else if (lbl_806919C8[1] - 48 > 0) {
        lbl_806919C8[1] -= 48;
    } else {
        lbl_806919C8[1] = 0;
    }
    if (step == 1) {
        lbl_806919C8[2] = 255;
    } else if (lbl_806919C8[2] - 48 > 0) {
        lbl_806919C8[2] -= 48;
    } else {
        lbl_806919C8[2] = 0;
    }
    if (step == 0) {
        lbl_806919C8[3] = 255;
    } else if (lbl_806919C8[3] - 48 > 0) {
        lbl_806919C8[3] -= 48;
    } else {
        lbl_806919C8[3] = 0;
    }
    MTXPerspective(proj, 60.0f, (f32)pRenderMode->fbWidth / (f32)pRenderMode->xfbHeight, 100.0f, 30024.0f);
    GXSetProjection(proj, GX_PERSPECTIVE);
    MTXLookAtFromFloats(view, 0.0f, 0.0f, 60.0f + 50.0f * (NumHumanPlayers == 2), 0.0f, 0.0f, 0.0f, 0.0f, 1.0f, 0.0f);
    MTXTrans(trans, 0.0f, lbl_806919E0 + 30, -100.0f);
    angle = 120.0f * (lbl_806919E0 / 100.0f);
    MTXRotRad(rot, 'y', (f32)(M_PI / 180.0) * (StartCountdownPhase == 2 ? -angle : angle));
    PSMTXConcat(view, trans, mv);
    PSMTXConcat(mv, rot, mv);
    GXLoadPosMtxImm(mv, GX_PNMTX0);
    GXSetZCompLoc(GX_TRUE);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    DrawQvObject(&StartLightsQvStruct, 0);
    DrawQvObject(&StartLightsQvStruct, 1);
    for (i = 0; i < 8; i++) {
        color.a = lbl_806919C8[i % 4];
        GXSetTevColor(GX_TEVREG2, color);
        DrawQvObject(&StartLightsQvStruct, i + 2);
    }
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
}

// Whether the jet ski has been beached for over 120 frames, on the courses where it can beach.
// fabricated
static s16 IsBeached(JetSki* jetSki) {
    BOOL canBeach;
    BOOL beached;

    canBeach = beached = FALSE;
    if (CourseId != 7 && CourseId != 8) {
        canBeach = TRUE;
    }
    if (canBeach && jetSki->framesBeached > 120) {
        beached = TRUE;
    }
    return beached;
}

// Starts the course out countdown of each human player who leaves the course or stays beached, and retires them
// when it runs out (in the tutorial, it fades out and ends the lesson instead).
// TODO: the original loads the position before the CourseId tests, and keeps the jet ski in r30 and the context
// in r29 (swapped here); 27 wrong lines. The IsBeached inline gave the frame and the beached copy (34 to 27).
// x/z locals (also as unused inline parameters), pointer locals, flag types and an out-pointer changed nothing.
void UpdateCourseOutCountdown(void) {
    s16 i;
    s16 beached;
    s16 outside;

    for (i = 0; i < NumHumanPlayers; i++) {
        if (RaceContexts[i].retireStatus || RaceContexts[i].raceFinished) {
            continue;
        }
        beached = IsBeached(&JetSkis[i]);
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

// Draws the course out countdown of player `player` (its window's message and the seconds left), and in the
// tutorial the "RETIRE" letters while the lesson fades out.
// TODO: registers: in the one player text call, the original loads the y offset into r4 and the scale's address
// into r3 (swapped here); the permuter only fixed it with an assignment inside the argument.
// 170 + messageYOffset, an (s16) cast on it and rewrite_search (144 rewrites) changed nothing.
void DrawCourseOutCountdownHUD(s32 player) {
    static s16 messageYOffset;
    char str[32]; // TODO: the frame only says 29 to 36 bytes
    RaceContext* ctx = &RaceContexts[player];
    s16 sec;
    s32 i;

    if (ctx->isOutOfCourse && ctx->courseOutCountdownFrames <= CourseOutCountdownVisibleFrames && !ctx->retireStatus &&
        !ctx->raceFinished) {
        sec = ctx->courseOutCountdownFrames / 30;
        if (sec != CourseOutLastShownSecond[player]) {
            CourseOutDigitAnimActive[player] = TRUE;
            CourseOutDigitScale[player] = 0.1f;
            CourseOutLastShownSecond[player] = sec;
        }
        if (!RaceContexts[player].raceFinished && !RaceContexts[player].retireStatus) {
            if (GameKind.numPlayers > 1) {
                switch (GameKind.numPlayers) {
                case 2:
                    if (player == 0) {
                        MessageSpritePtr->descriptor = 11;
                        DrawSpriteUntintedCenteredX(MessageSpritePtr, 320.0f, 187.0f);
                        sprintf(str, "%d\n", sec);
                        SetFont(7);
                        DrawTextScaledCentered(CourseOutDigitScale[player], 320, 240, 0xFFFFFFFF, str);
                    } else {
                        MessageSpritePtr->descriptor = 11;
                        DrawSpriteUntintedCenteredX(MessageSpritePtr, 320.0f, 167.0f);
                        sprintf(str, "%d\n", sec);
                        SetFont(7);
                        DrawTextScaledCentered(CourseOutDigitScale[player], 320, 222, 0xFFFFFFFF, str);
                    }
                    break;
                case 3:
                case 4:
                    if (player == 0 || player == 1) {
                        MessageSpritePtr->descriptor = 11;
                        DrawSpriteUntintedCenteredX(MessageSpritePtr, 320.0f, 187.0f);
                        sprintf(str, "%d\n", sec);
                        SetFont(7);
                        DrawTextScaledCentered(CourseOutDigitScale[player], 320, 240, 0xFFFFFFFF, str);
                    } else {
                        MessageSpritePtr->descriptor = 11;
                        DrawSpriteUntintedCenteredX(MessageSpritePtr, 320.0f, 167.0f);
                        sprintf(str, "%d\n", sec);
                        SetFont(7);
                        DrawTextScaledCentered(CourseOutDigitScale[player], 320, 220, 0xFFFFFFFF, str);
                    }
                    break;
                }
            } else if (GameKind_80690fe6 != 5 || (TutorialCourseOutFadeFrames <= 0 && ctx->courseOutCountdownFrames != 0)) {
                if (LapBannerTimerP1 > 1.0f) {
                    messageYOffset += 10;
                    messageYOffset = messageYOffset > 100 ? 100 : messageYOffset;
                } else if (messageYOffset > 0) {
                    messageYOffset -= 10;
                    messageYOffset = messageYOffset < 0 ? 0 : messageYOffset;
                }
                MessageSpritePtr->descriptor = 11;
                DrawSpriteUntintedCenteredX(MessageSpritePtr, 320.0f, messageYOffset + 117);
                sprintf(str, "%d", sec);
                SetFont(7);
                DrawTextScaledCentered(CourseOutDigitScale[player], 320, messageYOffset + 170, 0xFFFFFFFF, str);
            }
        }
    }
    if (GameKind_80690fe6 == 5 && TutorialCourseOutFadeFrames > 0) {
        if (TutorialCourseOutFadeFrames < 14) {
            MenuFadeAlpha = (TutorialCourseOutFadeFrames - 4) * 255 / 10;
            MenuFadeAlpha = MenuFadeAlpha < 0 ? 0 : MenuFadeAlpha;
        } else {
            MenuFadeAlpha = 128.0f + 128.0f * HudSlowPulseFactor;
        }
        for (i = 0; i < 6; i++) {
            MessageSpritePtr->descriptor = RetireLetterDescriptors[i];
            DrawSpriteUntinted(MessageSpritePtr, RetireLetterX[i], 160.0f);
        }
        MenuFadeAlpha = 255;
    }
}

// The borders between the split screen windows, by number of players minus 1: quads of MULTI.TPL's textures, each
// with 4 vertex positions (GX_S16 x, y), 4 texture coordinates (GX_S8) and a texture index.
static u8 MultiPlayerBorderQuadCounts[4] = { 0, 1, 4, 5 };
static s16 MultiPlayerBorderPos2P[4][2] = { { 0, 236 }, { 0, 244 }, { 640, 244 }, { 640, 236 } };
static s8 MultiPlayerBorderTexCoords2P[4][2] = { { 0, 0 }, { 0, 1 }, { 1, 1 }, { 1, 0 } };
static s16 MultiPlayerBorderPos3P[16][2] = {
    { 0, 0 },     { 0, 480 },   { 640, 480 }, { 640, 0 },   { 288, 208 }, { 288, 240 }, { 352, 240 }, { 352, 208 },
    { 159, 240 }, { 159, 272 }, { 191, 272 }, { 191, 240 }, { 448, 240 }, { 448, 272 }, { 480, 272 }, { 480, 240 },
};
static s8 MultiPlayerBorderTexCoords3P[16][2] = {
    { 0, 0 }, { 0, 1 },  { 1, 1 },  { 1, 0 },  { -1, -1 }, { -1, 0 }, { 1, 0 },  { 1, -1 },
    { 0, 0 }, { 0, 1 },  { 1, 1 },  { 1, 0 },  { -1, 0 },  { -1, 1 }, { 0, 1 },  { 0, 0 },
};
static s16 MultiPlayerBorderPos4P[20][2] = {
    { 288, 208 }, { 288, 272 }, { 352, 272 }, { 352, 208 }, { 352, 236 }, { 352, 244 }, { 640, 244 },
    { 640, 236 }, { 0, 236 },   { 0, 244 },   { 288, 244 }, { 288, 236 }, { 316, 0 },   { 316, 208 },
    { 324, 208 }, { 324, 0 },   { 316, 272 }, { 316, 480 }, { 324, 480 }, { 324, 272 },
};
static s8 MultiPlayerBorderTexCoords4P[20][2] = {
    { -1, -1 }, { -1, 1 }, { 1, 1 }, { 1, -1 }, { 0, 0 }, { 0, 1 }, { 1, 1 }, { 1, 0 }, { 0, 0 }, { 0, 1 },
    { 1, 1 },   { 1, 0 },  { 1, 0 }, { 0, 0 },  { 0, 1 }, { 1, 1 }, { 1, 0 }, { 0, 0 }, { 0, 1 }, { 1, 1 },
};
static u8 MultiPlayerBorderTex2P[1] = { 1 };
static u8 MultiPlayerBorderTex3P[4] = { 2, 0, 0, 0 };
static u8 MultiPlayerBorderTex4P[5] = { 0, 1, 1, 1, 1 };
static s16* MultiPlayerBorderPos[4] = {
    NULL, &MultiPlayerBorderPos2P[0][0], &MultiPlayerBorderPos3P[0][0], &MultiPlayerBorderPos4P[0][0]
};
static s8* MultiPlayerBorderTexCoords[4] = {
    NULL, &MultiPlayerBorderTexCoords2P[0][0], &MultiPlayerBorderTexCoords3P[0][0], &MultiPlayerBorderTexCoords4P[0][0]
};
static u8* MultiPlayerBorderTex[4] = { NULL, MultiPlayerBorderTex2P, MultiPlayerBorderTex3P, MultiPlayerBorderTex4P };

// Draws the borders between the split screen windows, then the HUD of each window.
// TODO: frame-only: `m` is at 0xc in the original, with 0x44 unused bytes between it and the conversion slots;
// the pad below puts them under `m` (0x4c). An Mtx44 declared first and only written (`_[0][0] = 0.0f;`, a dead
// store that leaves no code) matches, so the space looks like a local the code once used; `u8 _[0x44]` anywhere,
// or `m` in an inner block, does not.
void DrawMultiplayerHUDs(void) {
    Mtx m;
    s32 i;
    u8 numQuads;
    PAD_STACK(0x44);

    numQuads = MultiPlayerBorderQuadCounts[NumHumanPlayers - 1];
    GXSetProjection(lbl_803462F4, GX_ORTHOGRAPHIC);
    MTXTrans(m, 0.0f, 0.0f, -10.0f);
    GXLoadPosMtxImm(m, GX_PNMTX0);
    GXSetCurrentMtx(GX_PNMTX0);
    GXSetViewport(0.0f, 0.0f, pRenderMode->fbWidth, pRenderMode->xfbHeight, 0.0f, 1.0f);
    GXSetScissor(0, 0, pRenderMode->fbWidth, pRenderMode->xfbHeight);
    GXSetScissorBoxOffset(0, 0);
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetAlphaCompare(GX_GREATER, 0, GX_AOP_AND, GX_GREATER, 0);
    GXSetNumChans(0);
    GXSetNumTexGens(1);
    GXSetNumTevStages(1);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_TEXA);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_INDEX8);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
    GXSetArray(GX_VA_POS, MultiPlayerBorderPos[NumHumanPlayers - 1], 4);
    GXSetVtxDesc(GX_VA_TEX0, GX_INDEX8);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_S8, 0);
    GXSetArray(GX_VA_TEX0, MultiPlayerBorderTexCoords[NumHumanPlayers - 1], 2);
    for (i = 0; i < numQuads; i++) {
        GXLoadTexObj(&MultiPlayerBorderTexObjs[MultiPlayerBorderTex[NumHumanPlayers - 1][i]], GX_TEXMAP0);
        GXBegin(GX_QUADS, GX_VTXFMT0, 4);
        GXPosition1x8(i * 4);
        GXTexCoord1x8(i * 4);
        GXPosition1x8(i * 4 + 1);
        GXTexCoord1x8(i * 4 + 1);
        GXPosition1x8(i * 4 + 2);
        GXTexCoord1x8(i * 4 + 2);
        GXPosition1x8(i * 4 + 3);
        GXTexCoord1x8(i * 4 + 3);
        GXEnd();
    }
    switch (NumHumanPlayers) {
    case 2:
        DrawPlayerMultiplayerHUD(0, MultiplayerHudPos[0].x, MultiplayerHudPos[0].y, 0);
        DrawPlayerMultiplayerHUD(1, MultiplayerHudPos[1].x, MultiplayerHudPos[1].y, 1);
        break;
    case 3:
        DrawPlayerMultiplayerHUD(0, MultiplayerHudPos[2].x, MultiplayerHudPos[2].y, 2);
        DrawPlayerMultiplayerHUD(1, MultiplayerHudPos[3].x, MultiplayerHudPos[3].y, 3);
        DrawPlayerMultiplayerHUD(2, MultiplayerHudPos[4].x, MultiplayerHudPos[4].y, 4);
        break;
    case 4:
        DrawPlayerMultiplayerHUD(0, MultiplayerHudPos[5].x, MultiplayerHudPos[5].y, 5);
        DrawPlayerMultiplayerHUD(1, MultiplayerHudPos[6].x, MultiplayerHudPos[6].y, 6);
        DrawPlayerMultiplayerHUD(2, MultiplayerHudPos[7].x, MultiplayerHudPos[7].y, 7);
        DrawPlayerMultiplayerHUD(3, MultiplayerHudPos[8].x, MultiplayerHudPos[8].y, 8);
        break;
    }
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
}

// Checks whether each human player goes the wrong way (facing back along the course: red arrow) or misses a buoy
// (heading to a buoy that isn't one of the last two passed: green arrow), and places the 3D arrow that points to the
// next buoy in front of the player's camera.
// TODO: the original tests nextBuoy with `cmpwi`, not `extsh.`: `(s32)ctx->nextBuoy != 0` gives it, and then
// with `Buoy*`-free indexing `TrackBuoyArray[nearest]` in the plane test the GPRs match but f0-f3 rotate there;
// with `buoy` (as here) NumBuoys and the buoy pointer swap r3 and r4. An inline helper for the wraps breaks the frame.
// TODO: the three wraps written as `prev = ctx->nextBuoy - 1; prev = ctx->nextBuoy != 0 ? prev : NumBuoys - 1;`
// (the same for `prev2`) and `nearest = --nearest >= 0 ? nearest : NumBuoys - 1;` gave the original's `subi` before
// the branch and `subic.` on `nearest` (8 wrong lines, 18 with the if/else here), but `x = cond ? x : y` and a double
// modification are not plausible source: find a plainer spelling.
void UpdateWrongWayArrow(void) {
    s32 i;
    s32 j;
    s32 nearest;
    s32 wrong;
    s32 prev2;
    s32 prev;
    f32 dist;
    f32 best;
    f32 angle;
    RaceContext* ctx;
    JetSki* jetski;
    Buoy* buoy;
    Vec d;
    Vec fwd;
    Vec a;

    if (GameKind_80690fe6 == 7 || GameKind_80690fe6 == 4) {
        return;
    }
    d.y = 0.0f;
    fwd.y = 0.0f;
    for (i = 0; i < NumHumanPlayers; i++) {
        ctx = &RaceContexts[i];
        jetski = &JetSkis[i];
        wrong = 0;
        if (ctx->raceFinished || ctx->retireStatus) {
            continue;
        }
        if (ctx->nextBuoy != 0) {
            prev = ctx->nextBuoy - 1;
        } else {
            prev = NumBuoys - 1;
        }
        if (prev != 0) {
            prev2 = prev - 1;
        } else {
            prev2 = NumBuoys - 1;
        }
        buoy = &TrackBuoyArray[prev];
        d.x = buoy->position.x - jetski->position.x;
        d.y = 0.0f;
        d.z = buoy->position.z - jetski->position.z;
        best = d.x * d.x + d.z * d.z;
        nearest = prev;
        for (j = 0; j < NumBuoys; j++) {
            if (PointsShareAABB(TrackBuoyArray[j].position.x, TrackBuoyArray[j].position.z, jetski->position.x,
                                jetski->position.z)) {
                d.x = TrackBuoyArray[j].position.x - jetski->position.x;
                d.y = 0.0f;
                d.z = TrackBuoyArray[j].position.z - jetski->position.z;
                dist = d.x * d.x + d.z * d.z;
                if (dist < best) {
                    best = dist;
                    nearest = j;
                }
            }
        }
        buoy = &TrackBuoyArray[nearest];
        if (buoy->forwardDirXZ.x * jetski->position.x + buoy->forwardDirXZ.y * jetski->position.z +
                buoy->forwardPlaneD <
            0.0f) {
            nearest = nearest - 1 >= 0 ? nearest - 1 : NumBuoys - 1;
        }
        fwd.x = jetski->forwardDir.x;
        fwd.z = jetski->forwardDir.z;
        if (0.0f == fwd.x + fwd.z) {
            continue;
        }
        PSVECNormalize(&fwd, &fwd);
        d.x = TrackBuoyArray[nearest].dirToNextTrackBuoy.x;
        d.z = TrackBuoyArray[nearest].dirToNextTrackBuoy.z;
        if (PSVECDotProduct(&fwd, &d) < 0.0f) {
            wrong = 2;
        } else if (nearest != prev && nearest != prev2 && !IsStuntMode) {
            wrong = 1;
        }
        if (!wrong && ctx->currentLapForBuoys <= 0 &&
            TrackBuoyArray[0].forwardDirXZ.x * jetski->position.x +
                    TrackBuoyArray[0].forwardDirXZ.y * jetski->position.z + TrackBuoyArray[0].forwardPlaneD >
                0.0f) {
            wrong = 1;
        }
        if (!wrong && ctx->currentLapForBuoys != ctx->currentLap) {
            wrong = 1;
        }
        if (!wrong && ctx->arrowOpacity > 0) {
            ctx->arrowOpacity -= 32;
            wrong = 1;
        }
        if (ctx->arrowOpacity == 0 && wrong && SmthAABBCheck_800c232c(jetski->position.x, jetski->position.z)) {
            wrong = 0;
        }
        if (!wrong) {
            ctx->arrowNumFrames = 0;
            ctx->arrowOpacity = 0;
            ctx->numFramesWrongWay = 0;
            continue;
        }
        if (ctx->numFramesWrongWay > 75) {
            buoy = &TrackBuoyArray[(nearest + 1) % NumBuoys];
            d.x = buoy->position.x - jetski->position.x;
            d.y = 0.0f;
            d.z = buoy->position.z - jetski->position.z;
            PSVECNormalize(&d, &d);
            if (ctx->numFramesWrongWay - 1 > 75) {
                // Turn the arrow smoothly from where it pointed.
                a.x = ctx->someMatrix[0][2];
                a.y = 0.0f;
                a.z = ctx->someMatrix[2][2];
                angle = (f32)(180.0 / M_PI) * acosf(PSVECDotProduct(&a, &d));
                if (angle > 3.0f) {
                    if (180.0f == angle) {
                        d.x += 1e-6f;
                        d.z += 1e-6f;
                    }
                    d.x = 0.9f * a.x + 0.1f * d.x;
                    d.z = 0.9f * a.z + 0.1f * d.z;
                    PSVECNormalize(&d, &d);
                }
            }
            ctx->arrowNumFrames = wrong == 2 ? ctx->arrowNumFrames + 1 : 0;
            fwd.x = Cameras[i].camForward.x;
            fwd.z = Cameras[i].camForward.z;
            PSVECNormalize(&fwd, &fwd);
            ctx->someMatrix[0][0] = d.z;
            ctx->someMatrix[1][0] = 0.0f;
            ctx->someMatrix[2][0] = -d.x;
            ctx->someMatrix[0][1] = 0.0f;
            ctx->someMatrix[1][1] = 1.0f;
            ctx->someMatrix[2][1] = 0.0f;
            ctx->someMatrix[0][2] = d.x;
            ctx->someMatrix[1][2] = 0.0f;
            ctx->someMatrix[2][2] = d.z;
            ctx->someMatrix[0][3] = 100.0f * fwd.x + Cameras[i].camPos.x;
            ctx->someMatrix[1][3] = 100.0f * fwd.y + Cameras[i].camPos.y;
            ctx->someMatrix[2][3] = 100.0f * fwd.z + Cameras[i].camPos.z;
            ctx->someMatrix[1][3] += NumHumanPlayers == 2 ? 8 : 12;
            ctx->arrowOpacity += 16;
            if (ctx->arrowOpacity > 255) {
                ctx->arrowOpacity = 255;
            }
            if (ctx->arrowOpacity < 0) {
                ctx->arrowOpacity = 0;
            }
            ctx->arrowColorR = (wrong == 2) * 255;
            ctx->arrowColorG = (wrong == 1) * 255;
            ctx->arrowColorB = 0;
            ctx->numFramesWrongWay = 77;
            if (PitCrewVoiceEnabledMaybe && ctx->arrowNumFrames == 120) {
                QueueVoiceSfx(5, 0, 2, 0, 0, 0);
            }
        } else {
            ctx->numFramesWrongWay++;
        }
        // Flash white every half second.
        if (GameStateFrameCounter % 30 == 0 && ctx->arrowOpacity == 255 && wrong == 2) {
            ctx->arrowColorR = ctx->arrowColorG = ctx->arrowColorB = 255;
            if (ctx->arrowNumFrames) {
                PlaySfx(128, 127, 255);
            } else {
                PlaySfx(21, 127, 255);
            }
        }
    }
}

// Draws the 3D wrong way arrow in front of the camera of the window being rendered.
// TODO: the 8 unknown bytes above `view` are unexplained.
void DrawWrongWayArrow(void) {
    u8 _[8];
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
    MTXPerspective(proj, 30.0f, 4.0f / 3.0f, 16.0f, 4096.0f);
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
