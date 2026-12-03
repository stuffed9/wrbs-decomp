#include <dolphin.h>
#include <charPipeline/texPalette.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <placeholder.h>
#include <wr/coursefiles.h>
#include <wr/filecontents.h>
#include <wr/gamekind.h>
#include <wr/guitext.h>
#include <wr/jetski.h>
#include <wr/racecontext.h>
#include <wr/soundstack.h>
#include <wr/sprite.h>
#include <wr/timerecord.h>
#include <wr/waveBG.h>
#include <wr/wrGhost.h>
#include <wr/wrMain.h>
#include <wr/wrMemCard.h>
#include <wr/wrMusic.h>
#include <wr/wrReset.h>
#include <wr/wrSaveData.h>
#include <wr/wrSound.h>
#include <wr/wrSoundQueue.h>
#include <wr/wrTransition.h>
#include <wr/wrTutorial.h>

// The result screens after a race: race results, championship results and standings, stunt results,
// multiplayer results, new record, game over, and the screens of wrNameEntry and wrMemCard that they lead to.

// wrNameEntry.c
void NameEntryInit(void);
void NameEntryEnd(void);
void EndOfChallengeScreenUpdate(void);
void NameEntryUpdate(void);
void GenerateResultPasswordCode(void);
void PrepareEndOfChallengeStrings(void);
void NameEntryDraw(void);
void DrawEndOfChallengeScreen(void);

void TEXGetGXTexObjFromPalette(TEXPalettePtr pal, GXTexObj* to, u32 id);
void TEXReleasePalette(TEXPalettePtr* pal);
void UnpackTexPalette(TEXPalettePtr pal);
void WaveBGUpdate(void);
void WaveBGDraw(void);

void FormatAndDrawRaceTime(s16 x, s16 y, s32 timeMs, u32 rgba, s32 rightAligned);
void SortIntsDescending(s32* values, s32 count);
void SaveNewBestTimesToCard(void);
void SaveStuntRecordNameToCard(void);
void DrawLine2D(s16 x0, s16 y0, s16 x1, s16 y1, u8 width, GXColor color);
void RaceResultsScreenInit(void);
void RaceResultsScreenUpdate(void);
void DrawRaceResultsScreen(void);
void ChampionshipRaceResultsInit(void);
void ChampionshipStandingsInit(void);
void ChampionshipResultsUpdate(void);
void DrawChampionshipResultsScreen(void);
void DrawChampionshipResultsVariant(void);
void DrawChampionshipResultsAndQualifyingPoints(void);
void StuntResultsScreenInit(void);
void StuntResultsScreenUpdate(void);
void DrawStuntResultsScreen(void);
void SaveGhostScreenUpdate(void);
void MultiplayerResultsScreenInit(void);
void MultiplayerResultsScreenUpdate(void);
void DrawMultiplayerResultsScreen(void);
void NewRecordScreenInit(void);
void NewRecordScreenUpdate(void);
void DrawNewRecordScreen(void);
void GameOverScreenInit(void);
void GameOverScreenUpdate(void);
void DrawGameOverScreen(void);

extern s32 ButtonDownBitfield[4];
extern s16 CourseId;
extern s16 CourseDifficulty;
extern s16 WeatherIndex;
extern s16 WeatherOrRaceIndex;
extern s16 NumCoursesForMode;
extern s16 GameKind_80690fe6;
extern s16 TransitionStateMaybe;
extern u32 ScreenTransitionFlags;
extern s32 ScreenTransitionNextMenu;
extern s32 ScreenTransitionNextMenuUnusedArg;
extern s32 GameStateAfterTransition;
extern s32 NumCharactersInRace;
extern s16 NumHumanPlayers;
extern JetSki JetSkis[];
extern RaceContext RaceContexts[];
extern s16 NewStuntRecordRank;
extern s16 NewBestTimeFlag;
extern s16 NewBestLapFlag;
extern s16 NewBestTimeRank;
extern TimeRecord BestTimeRecordsNormal[10][3];
extern TimeRecord BestTimeRecordsHard[10][3];
extern TimeRecord BestTimeRecordsExpert[10][3];
extern TimeRecord BestLapRecordsNormal[10];
extern TimeRecord BestLapRecordsHard[10];
extern TimeRecord BestLapRecordsExpert[10];
extern TimeRecord StuntRecordsNormal[10][3];
extern TimeRecord StuntRecordsHard[10][3];
extern TimeRecord StuntRecordsExpert[10][3];
extern s16 MenuEnteredFromPause;
extern s32 LoadFileInProgress;
extern s32 ClearEFBOnCopy;
extern s32 CpuProfile0Character;
extern s16 ChampionshipWon;
extern s16 ChampionshipLost;
extern s16 NormalChampionshipCleared[4];
extern s32 ChampionshipScore[];
extern const s16 ChampionshipPointsPerRank[10];
extern const s16 ChampionshipQualifyingPoints[3][8];
extern s16 ChampionshipStandings[3][8]; // finishing rank by difficulty and character
extern s16 ChampionshipPodiumFinishes[3];
extern s32 ChampionshipCareerPoints[4];
extern s32 SavedChampionshipCareerPoints[4];
extern s32 PasswordBestLapTimeMs;
extern s32 PasswordBestLapIndex;
extern s32 PasswordScore;
extern s32 PasswordTotalTimeMs;
extern s16 PasswordAcceptedOrDolphinMode;
extern u8 CourseVariantUnlocked[10][21];
extern s8 BestChampionshipRank[3];
extern u8 NewBestChampRank;
extern s16 NumChampionshipRaces; // 5, 6 or 7 by difficulty
extern s32 LoadedGhostTotalTimeMs;
extern s32 DolphinParkCleared;
extern s16 MemCardScreenActive;
extern s16 NameEntryActive;
extern s16 PasswordScreenActive;
extern s32 GhostDataFinished;
extern u32 GameStateFrameCounter;
extern s32 lbl_80690FE8;
extern s16 ChampionshipCourseRank[10];
extern s16 ChampionshipRaceCourse[10];
extern CourseSelectDifficultyState CourseSelectStates[3];
extern CourseFiles CourseVariantFiles[10][21];
extern s32 TextUseCustomTevMaybe;
extern Mtx TutorialPosMtx;
extern s16 IsStuntMode;
extern s32 CharacterNameVoices[];
extern s16 SaveConfirmPopupAnswer[4];
extern s32 StuntModeScorePlayer1[];
extern s32 StuntModeRingScorePlayer1[];
extern s32 StuntModeStuntScorePlayer1[];
extern s32 StuntModeTimeScorePlayer1[];

// .sdata
char PlayerInitials[4] = "   "; // the initials of the player
static GXColor HighlightPulseDim = { 0x50, 0x50, 0x50, 0xFF };
static GXColor HighlightPulseBright = { 0xFF, 0xC8, 0x00, 0xFF };
static GXColor PlayerPulseDim = { 0x9A, 0x9A, 0x9A, 0xFF };
static GXColor PlayerPulseBright = { 0xFF, 0xFF, 0xFF, 0xFF };
static GXColor NewRecordNameColor = { 0xAD, 0xFF, 0x55, 0xFF };
static GXColor ResultTextColor = { 0xFF, 0xFF, 0xFF, 0xFF };
static GXColor QualifyingTextColor = { 0xFF, 0xE4, 0x00, 0xFF };
static GXColor StandingsDimTarget = { 0x9A, 0x9A, 0x9A, 0xFF };
static GXColor HighlightPulseColor = { 0xFF, 0xFF, 0xFF, 0xFF };

// .bss
static GXTexObj ResultTexObjs[121];
static s32 StandingsSortedScores[8];
static s32 DisplayedStuntScores[4][4];
static s32 ResultFadeAlpha[8];
static s32 ChampionshipPointsToAdd[8];
static s32 StandingsPlaceByRacer[8];
static s32 GameOverLetterFrames[8];
s32 CurChampionshipPlaceByRacer[8];

// .sbss
static TEXPalettePtr ResultTexPalette;
static SpriteDrawEntry* ResultSpriteTable;
static s32 ActiveResultScreenType;
static s32 ResultScreenType;
static s32 ResultRaceIndex;
static s8 ResultAnnouncerVoice;
static u8 ResultQualified; // qualified for the next race or won the championship; 1 in multiplayer
static s32 GhostSaveAccepted;
static GXColor PlayerPulseColor;
static f32 PulseT;
static f32 PulseStep;
static s32 PlayerStandingsPlace;
static s32 PointsCountDelay;
static s32 NewBestLapTimeMs;
static s32 GameOverFrameCounter;
static s32 ResultShownQualifyingPoints;
static s32 ResultAnimFrame;
static s32 NextResultScreenType;
static s32 ResultInputDelayFrames;
static s32 QualifyingPointsAlpha;
static GXColor StandingsDimColor;
static s16 ChampionshipOver; // after the save menu: game over or the ending, not the new record screen
static s32 ResultHeaderFades;
static s32 StuntWinnerAnnounced;
static GXColor ResultHeaderColor;
static s32 ResultTitleAlpha;
static s32 ResultTitleFadeStep;

// .data
typedef struct ScreenPos {
    s16 x;
    s16 y;
} ScreenPos;

// Where the two digits of a number are drawn, one glyph each
typedef struct DigitPos {
    s16 tensX;
    s16 unitsX;
    s16 y;
} DigitPos;

// One frame of the animation of a GAME OVER letter rising from the water
typedef struct GameOverLetterAnim {
    f32 alpha;
    f32 scale;
    f32 refraction;
} GameOverLetterAnim;

#include "wrResultData.h"

void DrawResultColorRect(s16 x0, s16 y0, s16 x1, s16 y1, GXColor color) {
    Setup2DUIRendering();
    if (ResultHeaderFades) {
        GXColor fade = { 0xFF, 0xFF, 0xFF, 0xFF };

        fade.a = ResultFadeAlpha[0];
        GXSetTevColor(GX_TEVREG0, fade);
        GXSetNumTevStages(2);
        GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_CPREV);
        GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_A0, GX_CA_APREV, GX_CA_ZERO);
        GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    }
    GXSetTevOp(GX_TEVSTAGE0, GX_PASSCLR);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2s16(x0, y0);
    GXColor4u8(color.r, color.g, color.b, color.a);
    GXTexCoord2u8(0, 0);
    GXPosition2s16(x0, y1);
    GXColor4u8(color.r, color.g, color.b, color.a);
    GXTexCoord2u8(0, 1);
    GXPosition2s16(x1, y1);
    GXColor4u8(color.r, color.g, color.b, color.a);
    GXTexCoord2u8(1, 1);
    GXPosition2s16(x1, y0);
    GXColor4u8(color.r, color.g, color.b, color.a);
    GXTexCoord2u8(1, 0);
    GXEnd();
    GXSetNumTevStages(1);
    GXSetCullMode(GX_CULL_FRONT);
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
}

void ResultStateInit(void) {
    DVDFileInfo fileInfo;
    FileContents file;
    GXColor clearColor = { 0x00, 0x00, 0x00, 0x10 };
    s32 totals[8];
    s32 i;
    s32 j;
    s32 player;
    s32 anyFinished;
    s16 rank;
    s32 place;
    s16 count;
    s16 k;
    s32 points;
    s32 bonus;
    SpriteDrawEntry* sprite;

    PAD_STACK(12);
    MenuEnteredFromPause = 0;
    LoadFileInProgress = 0;
    LoadFileAsync("misc/result.tpl", &file, &fileInfo, LoadFileCallback);
    while (LoadFileInProgress > 0) {
        CheckResetRequest(1);
        HandleDiscError();
        UpdateMusicStream();
        BeginFrameGX();
        DrawResultColorRect(0, 0, 640, 480, clearColor);
        EndFrameAndPresent();
    }
    ClearEFBOnCopy = 1;
    GXSetCopyClear(clearColor, 0xFFFFFF);
    ResultTexPalette = file.addr;
    UnpackTexPalette(ResultTexPalette);
    if (ResultTexPalette == NULL) {
        OSPanic("wrResult.c", 326, "ERROR: unable to load result.tpl!\n");
    }
    if (ResultTexPalette->numDescriptors < 121) {
        OSPanic("wrResult.c", 329, "ERROR: result.tpl doesn't contain enough textures!\n");
    }
    for (i = 0; i < 121; i++) {
        TEXGetGXTexObjFromPalette(ResultTexPalette, &ResultTexObjs[i], i);
        GXInitTexObjLOD(&ResultTexObjs[i], GX_NEAR, GX_NEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
    }
    SetTutorialTexObjs(ResultTexObjs);
    WaveBGInit();
    ChampionshipOver = 0;
    ResultHeaderFades = 0;
    if (GameKind_80690fe6 == 0 && RaceContexts[0].retireStatus) {
        anyFinished = 0;
        for (i = 0; i < NumCharactersInRace; i++) {
            if (RaceContexts[i].raceFinished) {
                anyFinished = 1;
            }
        }
        if (!anyFinished) {
            player = CpuProfile0Character;
            for (i = 0; i < NumCharactersInRace; i++) {
                if (player == JetSkis[i].character) {
                    player = i;
                    break;
                }
            }
            if (RaceContexts[player].rank > 0 && (rand() & 1)) {
                rank = RaceContexts[player].rank;
                RaceContexts[player].rank = 0;
                for (i = 0; i < NumCharactersInRace; i++) {
                    if (i != player && RaceContexts[i].rank == 0) {
                        RaceContexts[i].rank = rank;
                    }
                }
            }
        }
        for (i = 0; i < NumCharactersInRace; i++) {
            if (RaceContexts[i].rank > RaceContexts[0].rank) {
                RaceContexts[i].rank--;
            }
        }
        RaceContexts[0].rank = 7;
    }
    ChampionshipWon = 0;
    ChampionshipLost = 1;
    if (GameKind_80690fe6 == 0 && WeatherOrRaceIndex + 1 >= NumCoursesForMode && CourseId != 0) {
        if (RaceContexts[0].raceFinished && !RaceContexts[0].retireStatus) {
            switch (GameKind.difficulty) {
            case 0:
                NormalChampionshipCleared[0] = 1;
                break;
            case 1:
                NormalChampionshipCleared[1] = 1;
                break;
            case 2:
                NormalChampionshipCleared[2] = 1;
                break;
            }
            setCardData(NormalChampionshipCleared, 0x3389, sizeof(NormalChampionshipCleared));
        }
        for (i = 0; i < 8; i++) {
            if (i == 0) {
                if (RaceContexts[i].raceFinished) {
                    points = ChampionshipPointsPerRank[RaceContexts[i].rank];
                } else {
                    points = 0;
                }
            } else {
                points = ChampionshipPointsPerRank[RaceContexts[i].rank];
            }
            totals[i] = ChampionshipScore[i] + points;
        }
        for (i = 0; i < 8; i++) {
            place = 0;
            for (j = 0; j < 8; j++) {
                if (i != j) {
                    if (totals[i] < totals[j]) {
                        place++;
                    } else if (totals[i] == totals[j] && RaceContexts[i].rank > RaceContexts[j].rank) {
                        place++;
                    }
                }
            }
            ChampionshipStandings[GameKind.difficulty][i] = place;
        }
        if (ChampionshipStandings[GameKind.difficulty][0] <= 2) {
            ChampionshipPodiumFinishes[GameKind.difficulty]++;
            bonus = (3 - ChampionshipStandings[GameKind.difficulty][0]) * 10;
            setCardData(ChampionshipPodiumFinishes, 0x20, sizeof(ChampionshipPodiumFinishes));
            ChampionshipCareerPoints[GameKind.difficulty] += bonus;
            ChampionshipCareerPoints[3] += bonus;
            SavedChampionshipCareerPoints[GameKind.difficulty] = ChampionshipCareerPoints[GameKind.difficulty];
            SavedChampionshipCareerPoints[3] = ChampionshipCareerPoints[3];
            setCardData(SavedChampionshipCareerPoints, 0x3376, sizeof(SavedChampionshipCareerPoints));
            PasswordBestLapTimeMs = 1;
            ChampionshipWon = 1;
            ChampionshipLost = 0;
            if (GameKind.difficulty == 2) {
                if (ChampionshipStandings[GameKind.difficulty][0] == 2) {
                    count = 5;
                } else if (ChampionshipStandings[GameKind.difficulty][0] == 1) {
                    count = 12;
                } else {
                    count = 20;
                }
                for (i = 0; i < 10; i++) {
                    for (k = 0; k < count; k++) {
                        CourseVariantUnlocked[i][k] = 1;
                    }
                }
                setCardData(CourseVariantUnlocked, 0x122E, sizeof(CourseVariantUnlocked));
            }
        }
        if (BestChampionshipRank[GameKind.difficulty] > ChampionshipStandings[GameKind.difficulty][0] ||
            BestChampionshipRank[GameKind.difficulty] == -1) {
            BestChampionshipRank[GameKind.difficulty] = ChampionshipStandings[GameKind.difficulty][0];
            NewBestChampRank = 1;
            setCardData(BestChampionshipRank, 0x3386, sizeof(BestChampionshipRank));
        } else {
            NewBestChampRank = 0;
        }
    }
    ResultQualified = 0;
    ResultRaceIndex = WeatherOrRaceIndex;
    if (GameKind_80690fe6 == 0 || GameKind_80690fe6 == 1) {
        ResultScreenType = 0;
        ActiveResultScreenType = 0;
        RaceResultsScreenInit();
    } else if (GameKind_80690fe6 == 2) {
        ResultScreenType = 3;
        ActiveResultScreenType = 3;
        StuntResultsScreenInit();
    } else if (GameKind_80690fe6 == 3) {
        ResultScreenType = 7;
        ActiveResultScreenType = 7;
        MultiplayerResultsScreenInit();
    }
    SetFont(8);
    ScreenTransitionFlags = 0x80000001;
    ResultAnnouncerVoice = -1;
    if (GameKind_80690fe6 == 0) {
        if (ResultRaceIndex < NumChampionshipRaces - 1) {
            if (ResultRaceIndex == NumChampionshipRaces - 2) {
                ResultAnnouncerVoice = 3;
            } else {
                ResultAnnouncerVoice = 0;
            }
        } else {
            switch (GameKind.difficulty) {
            case 0:
            default:
                ResultAnnouncerVoice = 5;
                break;
            case 1:
                ResultAnnouncerVoice = 7;
                break;
            case 2:
                ResultAnnouncerVoice = 9;
                break;
            }
        }
        if (ResultQualified == 0) {
            if (ResultAnnouncerVoice != 2) {
                ResultAnnouncerVoice++;
            } else {
                ResultAnnouncerVoice = 12;
            }
        }
        if (ResultAnnouncerVoice == 9 && ChampionshipStandings[GameKind.difficulty][0] <= 2) {
            ResultAnnouncerVoice += ChampionshipStandings[GameKind.difficulty][0];
        }
        if (ResultAnnouncerVoice == 0 && RaceContexts[0].rank >= 4) {
            ResultAnnouncerVoice = 2;
        }
    } else if (GameKind.kind == 1) {
        if (NewBestTimeFlag && RaceContexts[0].raceFinished) {
            ResultAnnouncerVoice = 28;
        }
    } else if (GameKind.kind == 2 && NewStuntRecordRank >= 0 && RaceContexts[0].raceFinished) {
        ResultAnnouncerVoice = 17;
    }
    LoadSoundStateStack(4, ((ResultQualified != 1) << 16) | RaceContexts[0].rank);
    ResetSoundQueue();
    if (GameKind_80690fe6 == 0) {
        if (ResultAnnouncerVoice > -1 && ResultQualified == 0) {
            QueueVoiceSfx(15, ResultAnnouncerVoice, 0xFFFF, 0, 0, 4);
            ResultAnnouncerVoice = -1;
        }
    } else if (ResultAnnouncerVoice != -1) {
        QueueVoiceSfx(ResultAnnouncerVoice, 0, 0xFFFF, 0, 0, 4);
    }
    for (sprite = ResultHeaderSprites; sprite->x != -1 && sprite->y != -1; sprite++) {
        sprite->flags = SPRITE_HIDDEN;
        sprite->color.a = 0xFF;
    }
    switch (GameKind_80690fe6) {
    case 0:
        ResultHeaderSprites[0].flags = 0;
        if (CourseDifficulty == 0 && CourseId == 0) {
            ResultHeaderSprites[7].flags = 0;
        } else {
            ResultHeaderSprites[4 + CourseDifficulty].flags = 0;
        }
        ResultHeaderColor = ResultHeaderColors[0];
        break;
    case 1:
        ResultHeaderSprites[1].flags = 0;
        ResultHeaderSprites[4 + CourseDifficulty].flags = 0;
        ResultHeaderColor = ResultHeaderColors[1];
        break;
    case 2:
        if (CourseId != 0) {
            ResultHeaderSprites[2].flags = 0;
            ResultHeaderSprites[4 + CourseDifficulty].flags = 0;
            ResultHeaderColor = ResultHeaderColors[2];
        } else {
            ResultHeaderColor = ResultHeaderColors[3];
        }
        break;
    case 3:
        ResultHeaderSprites[3].flags = 0;
        if (GameKind.multiplayerStunt == 1) {
            ResultHeaderSprites[9].flags = 0;
        } else {
            ResultHeaderSprites[4 + CourseDifficulty].flags = 0;
        }
        ResultHeaderColor = ResultHeaderColors[4];
        break;
    }
    GameStateAfterTransition = 15;
    SaveConfirmPopupInit();
    NameEntryInit();
}

void ResultStateEnd(void) {
    StopSoundQueueHeadEntry();
    ResetSoundQueue();
    NameEntryEnd();
    SaveConfirmPopupFree();
    LoadGameDataFromSaveSlot();
    WaveBGEnd();
    TEXReleasePalette(&ResultTexPalette);
    GXSetCullMode(GX_CULL_FRONT);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
}

void ResultStateUpdate(void) {
    WaveBGUpdate();
    if (TransitionStateMaybe != -1) {
        return;
    }
    if (ActiveResultScreenType != ResultScreenType) {
        ActiveResultScreenType = ResultScreenType;
        switch (ResultScreenType) {
        case 1:
            ChampionshipRaceResultsInit();
            break;
        case 2:
            if (ResultAnnouncerVoice > -1) {
                QueueVoiceSfx(15, ResultAnnouncerVoice, 0xFFFF, 45, 0, 4);
            }
            ChampionshipStandingsInit();
            break;
        case 5:
            SaveConfirmPopupInit_800d97e8(RaceContexts[0].curTotalTimeMs < LoadedGhostTotalTimeMs);
            break;
        case 8:
            NewRecordScreenInit();
            ResultHeaderSprites[8].flags = SPRITE_HIDDEN;
            break;
        case 6:
            PlaySfx(0xCD, 0x7F, 0x40);
            GameOverScreenInit();
            break;
        case 4:
            ResultHeaderSprites[8].flags = 0;
            ResultHeaderSprites[8].color.a = 0;
            ResultTitleAlpha = 0;
            ResultTitleFadeStep = 16;
            break;
        case 9:
            switch (GameKind_80690fe6) {
            case 0:
                if (CourseId == 0) {
                    DolphinParkCleared = 1;
                    setCardData(&DolphinParkCleared, 0x3310, sizeof(DolphinParkCleared));
                }
                SaveNewBestTimesToCard();
                break;
            case 1:
                SaveNewBestTimesToCard();
                break;
            case 2:
                SaveStuntRecordNameToCard();
                break;
            }
            break;
        case 10:
            ResultHeaderSprites[8].flags = SPRITE_HIDDEN;
            GenerateResultPasswordCode();
            PrepareEndOfChallengeStrings();
            ResultFadeAlpha[0] = 0;
            break;
        }
    }
    switch (ActiveResultScreenType) {
    case 0:
        RaceResultsScreenUpdate();
        break;
    case 1:
        ChampionshipResultsUpdate();
        break;
    case 2:
        ChampionshipResultsUpdate();
        break;
    case 3:
        StuntResultsScreenUpdate();
        break;
    case 4:
        if (ResultTitleFadeStep > 0) {
            if (ResultTitleAlpha + ResultTitleFadeStep < 255) {
                ResultTitleAlpha += ResultTitleFadeStep;
            } else {
                ResultTitleAlpha = 255;
            }
        } else if (ResultTitleAlpha + ResultTitleFadeStep > 0) {
            ResultTitleAlpha += ResultTitleFadeStep;
        } else {
            ResultTitleAlpha = 0;
            ResultScreenType = 9;
        }
        ResultHeaderSprites[8].color.a = ResultTitleAlpha;
        NameEntryUpdate();
        if (NameEntryActive == 0 && ResultTitleFadeStep >= 0) {
            ResultTitleFadeStep = -16;
        }
        break;
    case 5:
        SaveGhostScreenUpdate();
        break;
    case 6:
        GameOverScreenUpdate();
        break;
    case 7:
        MultiplayerResultsScreenUpdate();
        break;
    case 8:
        NewRecordScreenUpdate();
        break;
    case 9:
        UpdateMemCardSaveStateMachine();
        if (MemCardScreenActive) {
            break;
        }
        switch (GameKind_80690fe6) {
        case 0:
            if (PasswordAcceptedOrDolphinMode) {
                ResultScreenType = 10;
            } else if (CourseId == 0) {
                TransitionStateMaybe = 12;
                ScreenTransitionFlags = 0x40000000;
                GameStateAfterTransition = 4;
                FadeOutMusic(15);
            } else if (ChampionshipOver) {
                if (ResultRaceIndex + 1 >= NumCoursesForMode) {
                    FadeOutMusic(15);
                    GameStateAfterTransition = 10;
                    ScreenTransitionFlags = 0x40000000;
                    TransitionStateMaybe = 12;
                    WeatherOrRaceIndex = 0;
                } else {
                    ResultScreenType = 6;
                }
            } else {
                ResultScreenType = 8;
            }
            break;
        case 1:
            if (PasswordAcceptedOrDolphinMode) {
                ResultScreenType = 10;
            } else if (NewBestTimeFlag || NewBestLapFlag) {
                ResultScreenType = 8;
            } else {
                TransitionStateMaybe = 12;
                ScreenTransitionFlags = 0x60000000;
                GameStateAfterTransition = 4;
                ScreenTransitionNextMenu = 4;
                ScreenTransitionNextMenuUnusedArg = 1;
                FadeOutMusic(15);
            }
            break;
        case 2:
            ResultScreenType = PasswordAcceptedOrDolphinMode ? 10 : 8;
            break;
        }
        break;
    case 10:
        EndOfChallengeScreenUpdate();
        if (PasswordScreenActive) {
            break;
        }
        if (GameKind_80690fe6 == 0) {
            if (ResultRaceIndex + 1 >= NumCoursesForMode) {
                FadeOutMusic(15);
                GameStateAfterTransition = 10;
                ScreenTransitionFlags = 0x40000000;
                TransitionStateMaybe = 12;
                WeatherOrRaceIndex = 0;
            } else {
                if (NextResultScreenType != 6) {
                    NextResultScreenType = 6;
                    ResultFadeAlpha[0] = 255;
                    ResultHeaderFades = 1;
                }
                if (ResultFadeAlpha[0] > 0) {
                    if (ResultFadeAlpha[0] - 16 > 0) {
                        ResultFadeAlpha[0] -= 16;
                    } else {
                        ResultFadeAlpha[0] = 0;
                        ResultScreenType = NextResultScreenType;
                    }
                }
            }
        } else {
            TransitionStateMaybe = 12;
            ScreenTransitionFlags = 0x40000000;
            GameStateAfterTransition = 4;
        }
        FadeOutMusic(15);
        break;
    }
}

void ResultStateDraw(void) {
    s32 i;

    WaveBGDraw();
    if (ActiveResultScreenType != 6) {
        DrawResultColorRect(0, 0, 640, 87, ResultHeaderColor);
    } else if (CourseId != 0) {
        DrawResultColorRect(0, 370, 640, 480, ResultHeaderColor);
    }
    Setup2DUIRendering();
    if (ActiveResultScreenType != 6) {
        for (i = 0; ResultHeaderSprites[i].x != -1 && ResultHeaderSprites[i].y != -1; i++) {
            if (ResultHeaderFades) {
                ResultHeaderSprites[i].color.a = ResultFadeAlpha[0];
            }
            DrawTexturedQuad(&ResultHeaderSprites[i]);
        }
    }
    switch (ActiveResultScreenType) {
    case 0:
        DrawRaceResultsScreen();
        break;
    case 1:
        DrawChampionshipResultsScreen();
        break;
    case 2:
        DrawChampionshipResultsVariant();
        break;
    case 3:
        DrawStuntResultsScreen();
        break;
    case 4:
        NameEntryDraw();
        break;
    case 5:
        DrawRaceResultsScreen();
        break;
    case 6:
        DrawGameOverScreen();
        break;
    case 7:
        DrawMultiplayerResultsScreen();
        break;
    case 8:
        DrawNewRecordScreen();
        break;
    case 9:
        DrawSaveMenuScreen();
        break;
    case 10:
        DrawEndOfChallengeScreen();
        break;
    }
    if (TransitionStateMaybe == 12 || (ScreenTransitionFlags & 0x80000000)) {
        InvokeScreenTransitionFunction();
    }
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
}

// TODO: 26 wrong lines: the original keeps &ChampionshipCareerPoints in r28 and reloads [3]; ours caches &[3].
// ResultStateInit's same four lines compile like ours in the original too.
// mwcc_whatif: the original's IR doesn't CSE &[CourseDifficulty] and &[3] from the `+=` lines into the copies
// (26 to 13, 4 with registers masked); r28 also means &ChampionshipCareerPoints lived across a call, which no
// later code shows. totalTimeMs is r5 in the original (r3 here): something live beside it took r3 and r4.
// Tried: an `s32* career` local (set before the `if` or at the use), reusing `bestLap` or `i` for careerPoints
// and totalTimeMs, one variable for all three, `x = x + c` for the `+=` lines, the four lines in other orders,
// u32 or volatile arrays, an inline helper for the lines and the setCardData; rewrite_search finds nothing.
// `ChampionshipCareerPoints[3u]` in the copy line gives what undoing the CSE gives (16 wrong lines, 4 with
// registers masked): the IR CSE needs the two constants of one type, so the original's two [3] were not the same
// expression (the address reads no variable, so no store or call can stop the reuse, only another path); that
// still leaves &ChampionshipCareerPoints in r28.
// Ours reads [3] in the copy through `addi r9, r4, 0xc; lwz 0x0(r9)` because the call's `li r4, 0x3376` overwrites
// the base before it, so the peephole can't fold the addi there; with [3u] mwcc_whatif finds the original doesn't
// reuse &[CourseDifficulty] in the copy either (16 to 13, 4 with registers masked).
void RaceResultsScreenInit(void) {
    s32 i;
    s32 bestLap;
    s32 points;
    s32 careerPoints;
    s32 totalTimeMs;

    points = 0;
    ResultSpriteTable = RaceResultsSprites;
    for (i = 0; ResultSpriteTable[i].x != -1 && ResultSpriteTable[i].y != -1; i++) {
        ResultSpriteTable[i].flags = SPRITE_HIDDEN;
        ResultSpriteTable[i].color.a = 0xFF;
    }
    ResultSpriteTable[49].flags = 0;
    ResultSpriteTable[0].flags = 0;
    ResultSpriteTable[1 + JetSkis[0].character].flags = 0;
    ResultSpriteTable[17 + CourseId].flags = 0;
    ResultSpriteTable[39].flags = 0;
    ResultSpriteTable[33].flags = 0;
    ResultSpriteTable[34].flags = 0;
    ResultSpriteTable[35].flags = 0;
    ResultSpriteTable[36].flags = 0;
    if (CourseId != 0 || GameKind_80690fe6 != 0) {
        ResultSpriteTable[37].flags = 0;
        ResultSpriteTable[38].flags = 0;
    }
    if (GameKind_80690fe6 == 0) {
        if (RaceContexts[0].raceFinished) {
            ResultSpriteTable[9 + RaceContexts[0].rank].flags = 0;
        } else {
            ResultSpriteTable[56].flags = 0;
        }
        if (CourseId != 0) {
            if (WeatherOrRaceIndex + 1 < NumCoursesForMode) {
                ResultSpriteTable[26 + WeatherOrRaceIndex].flags = 0;
            } else {
                ResultSpriteTable[32].flags = 0;
            }
        }
    }
    ResultSpriteTable[44 + CourseVariantFiles[CourseId][WeatherIndex].weatherType].flags = 0;
    ResultSpriteTable[51 + CourseVariantFiles[CourseId][WeatherIndex].field4_0x3d].flags = 0;
    if (PasswordAcceptedOrDolphinMode == 0 && NewBestLapFlag && RaceContexts[0].raceFinished) {
        bestLap = 0;
        NewBestLapTimeMs = RaceContexts[0].lapTimes[0];
        if (NewBestLapTimeMs > RaceContexts[0].lapTimes[1]) {
            NewBestLapTimeMs = RaceContexts[0].lapTimes[1];
            bestLap = 1;
        }
        if (NewBestLapTimeMs > RaceContexts[0].lapTimes[2]) {
            NewBestLapTimeMs = RaceContexts[0].lapTimes[2];
            bestLap = 2;
        }
        ResultSpriteTable[40 + bestLap].flags ^= SPRITE_HIDDEN;
    }
    if (RaceContexts[0].raceFinished) {
        points = ChampionshipPointsPerRank[RaceContexts[0].rank];
    } else if (RaceContexts[0].retireStatus && GameKind_80690fe6 == 0) {
        if (RaceContexts[0].retireStatus == 4) {
            ChampionshipCourseRank[CourseId] = -3;
            CourseSelectStates[GameKind.difficulty].champCourseRaced[CourseId] = 1;
            ChampionshipRaceCourse[WeatherOrRaceIndex] = CourseId;
        } else {
            ChampionshipCourseRank[CourseId] = -2;
            CourseSelectStates[GameKind.difficulty].champCourseRaced[CourseId] = 1;
            ChampionshipRaceCourse[WeatherOrRaceIndex] = CourseId;
        }
    }
    if (RaceContexts[0].retireStatus) {
        RaceContexts[0].curTotalTimeMs = 0;
        ResultSpriteTable[57].flags = 0;
        if (RaceContexts[0].currentLap > 0) {
            ResultSpriteTable[57].x = RaceResultsTimePos[5 + RaceContexts[0].currentLap].x;
            ResultSpriteTable[57].y = RaceResultsTimePos[5 + RaceContexts[0].currentLap].y;
        } else {
            ResultSpriteTable[57].x = RaceResultsTimePos[6].x;
            ResultSpriteTable[57].y = RaceResultsTimePos[6].y;
        }
    }
    if (RaceContexts[0].raceFinished && GameKind_80690fe6 == 0) {
        careerPoints = points * (CourseDifficulty + 1);
        if (NewBestLapFlag) {
            careerPoints += 5;
        }
        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;
        ChampionshipCareerPoints[3] += careerPoints;
        SavedChampionshipCareerPoints[CourseDifficulty] = ChampionshipCareerPoints[CourseDifficulty];
        SavedChampionshipCareerPoints[3] = ChampionshipCareerPoints[3];
        setCardData(SavedChampionshipCareerPoints, 0x3376, sizeof(SavedChampionshipCareerPoints));
        CourseVariantUnlocked[CourseId][WeatherIndex] = 1;
        setCardData(CourseVariantUnlocked, 0x122E, sizeof(CourseVariantUnlocked));
    }
    if (GameKind_80690fe6 == 0) {
        PasswordScore += points;
        if (RaceContexts[0].retireStatus) {
            totalTimeMs = 300000;
        } else {
            totalTimeMs = RaceContexts[0].curTotalTimeMs;
        }
        PasswordTotalTimeMs += totalTimeMs;
    } else if (RaceContexts[0].retireStatus) {
        PasswordTotalTimeMs = 0;
        PasswordBestLapTimeMs = 0;
        PasswordBestLapIndex = 0;
    } else {
        PasswordTotalTimeMs = RaceContexts[0].curTotalTimeMs;
        PasswordBestLapTimeMs = RaceContexts[0].lapTimes[0];
        PasswordBestLapIndex = 0;
        for (i = 1; i < 3; i++) {
            if (PasswordBestLapTimeMs > RaceContexts[0].lapTimes[i]) {
                PasswordBestLapTimeMs = RaceContexts[0].lapTimes[i];
                PasswordBestLapIndex = i;
            }
        }
    }
    if (CourseId != 0 || RaceContexts[0].raceFinished) {
        if (ResultRaceIndex < NumChampionshipRaces - 1) {
            if (ChampionshipScore[0] + points >= ChampionshipQualifyingPoints[CourseDifficulty][ResultRaceIndex]) {
                ResultQualified = 1;
            }
        } else if (ChampionshipWon == 1) {
            ResultQualified = 1;
        }
    }
    if (NewBestTimeFlag && RaceContexts[0].raceFinished) {
        ResultSpriteTable[43].flags = 0;
    }
    HighlightPulseColor = HighlightPulseDim;
    PulseT = 0.0f;
    PulseStep = 1.0f / 16;
    ResultFadeAlpha[0] = -1;
    ResultInputDelayFrames = 60;
}

void RaceResultsScreenUpdate(void) {
    f32 t;

    PAD_STACK(8);
    if ((ButtonDownBitfield[0] & PAD_BUTTON_A) && ResultFadeAlpha[0] == -1 && ResultInputDelayFrames == 0) {
        if (RaceContexts[0].retireStatus) {
            if (CourseId != 0 && GameKind_80690fe6 == 0) {
                if (TransitionStateMaybe != 12) {
                    PlaySfx(0x18, 0x7F, 0x40);
                }
                NextResultScreenType = 1;
                ResultFadeAlpha[0] = 255;
            } else if (GameKind_80690fe6 == 0) {
                if (TransitionStateMaybe != 12) {
                    PlaySfx(0xD8, 0x7F, 0x40);
                }
                NextResultScreenType = 6;
                ResultFadeAlpha[0] = 255;
            } else if (PasswordAcceptedOrDolphinMode) {
                if (TransitionStateMaybe != 12) {
                    PlaySfx(0x18, 0x7F, 0x40);
                }
                ResultScreenType = 10;
            } else {
                FadeOutMusic(15);
                PlaySfx(0xD8, 0x7F, 0x40);
                ScreenTransitionFlags = 0x40000000;
                TransitionStateMaybe = 12;
                GameStateAfterTransition = 4;
                ScreenTransitionFlags |= 0x20000000;
                ScreenTransitionNextMenu = 4;
                ScreenTransitionNextMenuUnusedArg = 1;
            }
        } else if (GameKind_80690fe6 == 0) {
            PlaySfx(0x18, 0x7F, 0x40);
            if (CourseId == 0) {
                NextResultScreenType = 9;
                ResultFadeAlpha[0] = 255;
            } else if (PasswordAcceptedOrDolphinMode) {
                NextResultScreenType = 1;
                ResultFadeAlpha[0] = 255;
            } else if (NewBestLapFlag || NewBestTimeFlag) {
                NextResultScreenType = 4;
                ResultFadeAlpha[0] = 255;
            } else {
                NextResultScreenType = 1;
                ResultFadeAlpha[0] = 255;
            }
        } else {
            if (IsCardSavingEnabled() == 0 && GhostDataFinished) {
                KeepRecordedGhostAsLoadedGhost();
            }
            if (PasswordAcceptedOrDolphinMode) {
                PlaySfx(0x18, 0x7F, 0x40);
                NextResultScreenType = 4;
                ResultFadeAlpha[0] = 255;
            } else if (IsCardSavingEnabled() && GhostDataFinished) {
                PlaySfx(0x18, 0x7F, 0x40);
                ResultScreenType = 5;
            } else if (NewBestLapFlag || NewBestTimeFlag) {
                PlaySfx(0x18, 0x7F, 0x40);
                NextResultScreenType = 4;
                ResultFadeAlpha[0] = 255;
            } else {
                FadeOutMusic(15);
                PlaySfx(0xD8, 0x7F, 0x40);
                ScreenTransitionFlags = 0x40000000;
                TransitionStateMaybe = 12;
                GameStateAfterTransition = 4;
                ScreenTransitionFlags |= 0x20000000;
                ScreenTransitionNextMenu = 4;
                ScreenTransitionNextMenuUnusedArg = 1;
            }
        }
    }
    t = 1.0f - PulseT;
    HighlightPulseColor.r = HighlightPulseDim.r * t + HighlightPulseBright.r * PulseT;
    HighlightPulseColor.g = HighlightPulseDim.g * t + HighlightPulseBright.g * PulseT;
    HighlightPulseColor.b = HighlightPulseDim.b * t + HighlightPulseBright.b * PulseT;
    PulseT += PulseStep;
    if (PulseT >= 1.0f || PulseT <= 0.0f) {
        PulseStep = -PulseStep;
    }
    if (ResultFadeAlpha[0] >= 0) {
        if (ResultFadeAlpha[0] - 16 > 0) {
            ResultFadeAlpha[0] -= 16;
        } else {
            ResultFadeAlpha[0] = 0;
            ResultScreenType = NextResultScreenType;
        }
    }
    if (ResultInputDelayFrames > 0) {
        ResultInputDelayFrames--;
    }
    ResultSpriteTable[57].color = HighlightPulseColor;
}

void DrawRaceResultsScreen(void) {
    u8 _[0x110]; // TODO: unexplained frame space, like PAD_STACK
    TimeRecord bestTime;
    TimeRecord bestLap;
    u32 dimColor;
    u32 white;
    u32 highlightColor;
    u32 color;
    s32 i;

    if (ResultFadeAlpha[0] < 0) {
        white = 0xFFFFFFFF;
        dimColor = (ResultTextColor.r << 24) | (ResultTextColor.g << 16) | (ResultTextColor.b << 8) | ResultTextColor.a;
        highlightColor = (HighlightPulseColor.r << 24) | (HighlightPulseColor.g << 16) | (HighlightPulseColor.b << 8) | 0xFF;
    } else {
        dimColor = (ResultTextColor.r << 24) | (ResultTextColor.g << 16) | (ResultTextColor.b << 8) | ResultFadeAlpha[0];
        highlightColor = (HighlightPulseColor.r << 24) | (HighlightPulseColor.g << 16) | (HighlightPulseColor.b << 8) | ResultFadeAlpha[0];
        white = 0xFFFFFF00 | ResultFadeAlpha[0];
    }
    for (i = 0; ResultSpriteTable[i].x != -1 && ResultSpriteTable[i].y != -1; i++) {
        if (ResultFadeAlpha[0] >= 0) {
            ResultSpriteTable[i].color.a = ResultFadeAlpha[0];
        }
        DrawTexturedQuad(&ResultSpriteTable[i]);
    }
    SetFont(8);
    for (i = 0; i < 3; i++) {
        if (PasswordAcceptedOrDolphinMode == 0 && ResultSpriteTable[40 + i].flags == 0) {
            color = highlightColor;
        } else {
            color = dimColor;
        }
        if ((!RaceContexts[0].retireStatus || RaceContexts[0].currentLap != 0 || i != 0) &&
            (!RaceContexts[0].retireStatus || RaceContexts[0].currentLap - 1 != i)) {
            FormatAndDrawRaceTime(RaceResultsTimePos[i].x, RaceResultsTimePos[i].y, RaceContexts[0].lapTimes[i], color, 1);
        }
    }
    if (RaceContexts[0].raceFinished) {
        color = highlightColor;
    } else {
        color = dimColor;
    }
    FormatAndDrawRaceTime(RaceResultsTimePos[3].x, RaceResultsTimePos[3].y, RaceContexts[0].curTotalTimeMs, color, 1);
    if (CourseId != 0 || GameKind_80690fe6 != 0) {
        if (CourseDifficulty == 0) {
            bestTime = BestTimeRecordsNormal[CourseId][0];
        } else if (CourseDifficulty == 1) {
            bestTime = BestTimeRecordsHard[CourseId][0];
        } else {
            bestTime = BestTimeRecordsExpert[CourseId][0];
        }
        FormatAndDrawRaceTime(RaceResultsTimePos[5].x, RaceResultsTimePos[5].y, bestTime.timeMs, white, 0);
        if (CourseDifficulty == 0) {
            bestLap = BestLapRecordsNormal[CourseId];
        } else if (CourseDifficulty == 1) {
            bestLap = BestLapRecordsHard[CourseId];
        } else {
            bestLap = BestLapRecordsExpert[CourseId];
        }
        FormatAndDrawRaceTime(RaceResultsTimePos[4].x, RaceResultsTimePos[4].y, bestLap.timeMs, white, 0);
    }
    if (ActiveResultScreenType == 5) {
        SaveConfirmPopupDraw(2);
    }
}

void ChampionshipRaceResultsInit(void) {
    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK
    GXColor white = { 0xFF, 0xFF, 0xFF, 0xFF };
    s32 i;
    SpriteDrawEntry* sprite;

    HighlightPulseColor = HighlightPulseDim;
    PlayerPulseColor = PlayerPulseDim;
    PulseT = 0.0f;
    PulseStep = 1.0f / 16;
    ResultAnimFrame = -1;
    QualifyingPointsAlpha = 0;
    ResultTitleAlpha = 0;
    ResultTitleFadeStep = 16;
    PlaySfx(0x28, 0x7F, 0xFF);
    ResultSpriteTable = ChampionshipRaceResultsSprites;
    PointsCountDelay = 60;
    ResultInputDelayFrames = 90;
    for (i = 0; i < NumCharactersInRace; i++) {
        if (i == 0) {
            if (RaceContexts[0].raceFinished) {
                ChampionshipPointsToAdd[i] = ChampionshipPointsPerRank[RaceContexts[i].rank];
            } else {
                ChampionshipPointsToAdd[i] = 0;
            }
        } else {
            ChampionshipPointsToAdd[i] = ChampionshipPointsPerRank[RaceContexts[i].rank];
        }
    }
    for (i = 0; i < NumCharactersInRace; i++) {
        ResultSpriteTable[8 + i].color = white;
        ResultSpriteTable[16 + i].color = white;
        ResultSpriteTable[i].color = white;
    }
    for (i = 0; i < NumCharactersInRace; i++) {
        ResultSpriteTable[JetSkis[i].character].x = ChampionshipIconPosByPlace[RaceContexts[i].rank].x;
        ResultSpriteTable[JetSkis[i].character].y = ChampionshipIconPosByPlace[RaceContexts[i].rank].y;
    }
    for (i = 0; i < NumCharactersInRace; i++) {
        ResultFadeAlpha[i] = -1;
    }
    for (sprite = QualifyingPointsSprites; sprite->x != -1 && sprite->y != -1; sprite++) {
        sprite->flags = SPRITE_HIDDEN;
    }
    if (ChampionshipWon == 0) {
        QualifyingPointsSprites[0].flags = 0;
        QualifyingPointsSprites[1 + WeatherOrRaceIndex].flags = 0;
        QualifyingPointsSprites[1 + WeatherOrRaceIndex].color = QualifyingTextColor;
        QualifyingPointsSprites[8].flags = 0;
        ResultShownQualifyingPoints = ChampionshipQualifyingPoints[CourseDifficulty][WeatherOrRaceIndex];
    }
}

void ChampionshipStandingsInit(void) {
    GXColor white = { 0xFF, 0xFF, 0xFF, 0xFF };
    s32 i;
    s32 j;
    SpriteDrawEntry* sprite;

    PAD_STACK(0x24);
    HighlightPulseColor = HighlightPulseDim;
    PlayerPulseColor = PlayerPulseDim;
    PulseT = 0.0f;
    PulseStep = 1.0f / 16;
    ResultAnimFrame = -1;
    QualifyingPointsAlpha = 0;
    StandingsDimColor = white;
    ResultFadeAlpha[0] = -1;
    ResultTitleAlpha = 0;
    ResultTitleFadeStep = 16;
    PlaySfx(0xD7, 0x7F, 0xFF);
    ResultSpriteTable = ChampionshipStandingsSprites;
    ResultInputDelayFrames = 90;
    for (i = 0; i < NumCharactersInRace; i++) {
        ResultSpriteTable[8 + i].color = white;
        ResultSpriteTable[16 + i].color = white;
    }
    memcpy(StandingsSortedScores, ChampionshipScore, sizeof(StandingsSortedScores));
    SortIntsDescending(StandingsSortedScores, 8);
    for (i = 0; i < NumCharactersInRace; i++) {
        StandingsPlaceByRacer[i] = 0;
        for (j = 0; j < NumCharactersInRace; j++) {
            if (i != j) {
                if (ChampionshipScore[i] < ChampionshipScore[j]) {
                    StandingsPlaceByRacer[i]++;
                } else if (ChampionshipScore[i] == ChampionshipScore[j] && RaceContexts[i].rank > RaceContexts[j].rank) {
                    StandingsPlaceByRacer[i]++;
                }
            }
        }
    }
    for (i = 0; i < NumCharactersInRace; i++) {
        ResultSpriteTable[JetSkis[i].character].x = ChampionshipIconPosByPlace[StandingsPlaceByRacer[i]].x;
        ResultSpriteTable[JetSkis[i].character].y = ChampionshipIconPosByPlace[StandingsPlaceByRacer[i]].y;
        ResultSpriteTable[JetSkis[i].character].color = white;
        CurChampionshipPlaceByRacer[i] = StandingsPlaceByRacer[i];
    }
    PlayerStandingsPlace = StandingsPlaceByRacer[0];
    for (sprite = QualifyingPointsSprites; sprite->x != -1 && sprite->y != -1; sprite++) {
        sprite->flags = SPRITE_HIDDEN;
    }
    if (ChampionshipWon == 0) {
        QualifyingPointsSprites[0].flags = 0;
        QualifyingPointsSprites[8].flags = 0;
        if (WeatherOrRaceIndex + 1 < NumCoursesForMode) {
            QualifyingPointsSprites[2 + WeatherOrRaceIndex].flags = 0;
            QualifyingPointsSprites[2 + WeatherOrRaceIndex].color = QualifyingTextColor;
        } else {
            QualifyingPointsSprites[7].flags = 0;
            QualifyingPointsSprites[7].color = QualifyingTextColor;
        }
        ResultShownQualifyingPoints = ChampionshipQualifyingPoints[CourseDifficulty][WeatherOrRaceIndex + 1];
    }
}

void ChampionshipResultsUpdate(void) {
    s32 i;
    f32 t;

    PAD_STACK(8);
    if ((ButtonDownBitfield[0] & PAD_BUTTON_A) && ResultFadeAlpha[0] == -1 && ResultInputDelayFrames == 0) {
        if (ActiveResultScreenType == 1) {
            if (ResultQualified) {
                PlaySfx(0x29, 0x7F, 0xFF);
            } else {
                PlaySfx(0x2A, 0x7F, 0xFF);
            }
            for (i = 0; i < NumCharactersInRace; i++) {
                ResultFadeAlpha[i] = (7 - i) * 64 + 255;
            }
            for (i = 0; i < NumCharactersInRace; i++) {
                ChampionshipScore[i] += ChampionshipPointsToAdd[i];
                ChampionshipPointsToAdd[i] = 0;
            }
        } else if (ActiveResultScreenType == 2) {
            if (ChampionshipWon == 1 || WeatherOrRaceIndex + 1 >= NumCoursesForMode) {
                if (PasswordAcceptedOrDolphinMode) {
                    if (!(ScreenTransitionFlags & 0x40000000)) {
                        PlaySfx(0x18, 0x7F, 0x40);
                    }
                    if (ChampionshipWon) {
                        NextResultScreenType = 4;
                        ResultFadeAlpha[0] = 255;
                        ResultTitleFadeStep = -16;
                    } else {
                        NextResultScreenType = 10;
                        ResultFadeAlpha[0] = 255;
                        ResultTitleFadeStep = -16;
                    }
                } else {
                    if (!(ScreenTransitionFlags & 0x40000000)) {
                        if (IsCardSavingEnabled()) {
                            PlaySfx(0x18, 0x7F, 0x40);
                        } else {
                            PlaySfx(0xD8, 0x7F, 0x40);
                        }
                    }
                    ChampionshipOver = 1;
                    NextResultScreenType = 9;
                    ResultFadeAlpha[0] = 255;
                    ResultTitleFadeStep = -16;
                }
            } else {
                CourseSelectStates[GameKind.difficulty].champCourseRaced[CourseId] = 1;
                ChampionshipRaceCourse[WeatherOrRaceIndex] = CourseId;
                if (RaceContexts[0].raceFinished) {
                    ChampionshipCourseRank[CourseId] = RaceContexts[0].rank;
                }
                if (ChampionshipScore[0] >= ChampionshipQualifyingPoints[CourseDifficulty][WeatherOrRaceIndex]) {
                    if (!(ScreenTransitionFlags & 0x40000000)) {
                        PlaySfx(0xD8, 0x7F, 0x40);
                    }
                    TransitionStateMaybe = 12;
                    ScreenTransitionFlags = 0x60000000;
                    GameStateAfterTransition = 4;
                    ScreenTransitionNextMenuUnusedArg = 1;
                    lbl_80690FE8 = 6;
                    ScreenTransitionNextMenu = 4;
                    WeatherOrRaceIndex++;
                } else {
                    if (!(ScreenTransitionFlags & 0x40000000)) {
                        if (IsCardSavingEnabled()) {
                            PlaySfx(0x18, 0x7F, 0x40);
                        } else {
                            PlaySfx(0xD8, 0x7F, 0x40);
                        }
                    }
                    ChampionshipOver = 1;
                    NextResultScreenType = 9;
                    ResultFadeAlpha[0] = 255;
                    ResultTitleFadeStep = -16;
                    ResultHeaderFades = PasswordAcceptedOrDolphinMode ? 0 : 1;
                }
            }
        }
    }
    t = 1.0f - PulseT;
    HighlightPulseColor.r = HighlightPulseDim.r * t + HighlightPulseBright.r * PulseT;
    HighlightPulseColor.g = HighlightPulseDim.g * t + HighlightPulseBright.g * PulseT;
    HighlightPulseColor.b = HighlightPulseDim.b * t + HighlightPulseBright.b * PulseT;
    PlayerPulseColor.r = PlayerPulseDim.r * t + PlayerPulseBright.r * PulseT;
    PlayerPulseColor.g = PlayerPulseDim.g * t + PlayerPulseBright.g * PulseT;
    PlayerPulseColor.b = PlayerPulseDim.b * t + PlayerPulseBright.b * PulseT;
    PulseT += PulseStep;
    if (PulseT >= 1.0f || PulseT <= 0.0f) {
        PulseStep = -PulseStep;
    }
    if (ActiveResultScreenType == 1) {
        ResultSpriteTable[8 + RaceContexts[0].rank].color = HighlightPulseColor;
        ResultSpriteTable[16 + RaceContexts[0].rank].color = HighlightPulseColor;
        ResultSpriteTable[JetSkis[0].character].color = PlayerPulseColor;
        for (i = 0; i < NumCharactersInRace; i++) {
            if (ResultFadeAlpha[i] > 0) {
                if (ResultFadeAlpha[i] - 16 > 0) {
                    ResultFadeAlpha[i] -= 16;
                } else {
                    ResultFadeAlpha[i] = 0;
                    if (ResultFadeAlpha[0] == 0) {
                        ResultScreenType = 2;
                    }
                }
            }
        }
        if (PointsCountDelay == 0) {
            for (i = 0; i < NumCharactersInRace; i++) {
                if (ChampionshipPointsToAdd[i] > 0 && (GameStateFrameCounter & 1)) {
                    if (RaceContexts[i].rank == 0) {
                        PlaySfx(0xAE, 0x7F, 0x40);
                    }
                    ChampionshipScore[i]++;
                    ChampionshipPointsToAdd[i]--;
                }
            }
        } else {
            PointsCountDelay--;
        }
    } else {
        if (ResultFadeAlpha[0] > 0) {
            if (ResultFadeAlpha[0] - 16 > 0) {
                ResultFadeAlpha[0] -= 16;
            } else {
                ResultFadeAlpha[0] = 0;
                ResultScreenType = NextResultScreenType;
            }
        }
        if (ResultAnimFrame >= ResultRowStartFrame[7] + 18) {
            if (StandingsDimColor.r - 8 > StandingsDimTarget.r) {
                StandingsDimColor.r -= 8;
                StandingsDimColor.g -= 8;
                StandingsDimColor.b -= 8;
            } else {
                StandingsDimColor = StandingsDimTarget;
            }
        }
    }
    ResultAnimFrame++;
    if (ResultAnimFrame >= ResultRowStartFrame[3] + 18) {
        if (QualifyingPointsAlpha + 16 < 255) {
            QualifyingPointsAlpha += 16;
        } else {
            QualifyingPointsAlpha = 255;
        }
    }
    if (ResultTitleFadeStep > 0) {
        if (ResultTitleAlpha + ResultTitleFadeStep < 255) {
            ResultTitleAlpha += ResultTitleFadeStep;
        } else {
            ResultTitleAlpha = 255;
        }
    } else if (ResultTitleAlpha + ResultTitleFadeStep > 0) {
        ResultTitleAlpha += ResultTitleFadeStep;
    } else {
        ResultTitleAlpha = 0;
    }
    if (ResultInputDelayFrames > 0) {
        ResultInputDelayFrames--;
    }
}

// TODO: the frame is unexplained: u8 _[4] stands in for 4 bytes between digit and str (char digit[6] or [8]
// also gives them); PAD_STACK(4) for 4 bytes at the bottom of the frame.
// The TEV setup as an inline taking the GXColor by value gives those 4 bytes too (same score), but
// DrawNewRecordScreen's identical setup can't be that inline, so it was not kept.
void DrawChampionshipResultsScreen(void) {
    char str[260];
    u8 _[4]; // TODO: unexplained frame space, like PAD_STACK
    char digit[2];
    GXColor tevColor;
    Mtx trans;
    Mtx mtx;
    f32 refraction;
    s16 rank;
    s32 i;
    s32 alpha;
    s32 frame;
    s16 offset;
    SpriteDrawEntry* sprite;
    GXTexObj* texObj;
    u32 color;
    u32 highlightColor;
    PAD_STACK(4);

    digit[1] = '\0';
    highlightColor = (HighlightPulseColor.r << 24) | (HighlightPulseColor.g << 16) | (HighlightPulseColor.b << 8) | 0xFF;
    for (i = 0; i < NumCharactersInRace; i++) {
        Setup2DUIRendering();
        if (ResultFadeAlpha[RaceContexts[i].rank] >= 0) {
            TextUseCustomTevMaybe = 1;
            alpha = ResultFadeAlpha[RaceContexts[i].rank];
            if (alpha > 255) {
                alpha = 255;
            }
            tevColor.a = alpha;
            refraction = (255.0f - tevColor.a) / 255.0f;
        }
        frame = ResultAnimFrame - ResultRowStartFrame[RaceContexts[i].rank];
        if (frame < 0) {
            offset = ResultRowSlideX[0];
        } else if (frame >= 18) {
            offset = ResultRowSlideX[17];
        } else {
            offset = ResultRowSlideX[frame];
        }
        MTXTrans(trans, offset, 0.0f, 0.0f);
        PSMTXConcat(TutorialPosMtx, trans, mtx);
        GXLoadPosMtxImm(mtx, GX_PNMTX0);
        if (ResultFadeAlpha[RaceContexts[i].rank] < 0) {
            DrawTexturedQuad(&ResultSpriteTable[JetSkis[i].character]);
            DrawTexturedQuad(ResultSpriteTable + 8 + RaceContexts[i].rank);
            DrawTexturedQuad(ResultSpriteTable + 16 + RaceContexts[i].rank);
        } else {
            SetupWaveBGPerspective();
            sprite = &ResultSpriteTable[JetSkis[i].character];
            texObj = &ResultTexObjs[sprite->frame + sprite->texIdx];
            DrawScreenSpaceWaterOverlay(texObj, sprite->x, sprite->y, GXGetTexObjWidth(texObj), GXGetTexObjHeight(texObj),
                                        tevColor.a, refraction);
            if (refraction > 0.0f && refraction < 0.1f) {
                sprite = &ResultSpriteTable[JetSkis[i].character];
                WaveBG_AddRippleRect(sprite->x, sprite->y, GXGetTexObjWidth(texObj), GXGetTexObjHeight(texObj), 100);
            }
            Setup2DUIRendering();
            if (ResultFadeAlpha[RaceContexts[i].rank] >= 0) {
                GXSetTevColor(GX_TEVREG0, tevColor);
                GXSetNumTevStages(2);
                GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_CPREV);
                GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_APREV, GX_CA_A0, GX_CA_ZERO);
                GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
                GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            }
            DrawTexturedQuad(ResultSpriteTable + 8 + RaceContexts[i].rank);
            DrawTexturedQuad(ResultSpriteTable + 16 + RaceContexts[i].rank);
        }
        color = 0xFFFFFFFF;
        if (i == 0) {
            color = highlightColor;
        }
        SetFont(5);
        sprintf(str, "%.2d", ChampionshipScore[i]);
        rank = RaceContexts[i].rank;
        if (str[0] != '0') {
            digit[0] = str[0];
            DrawText(ChampionshipScoreDigitPos[rank].tensX, ChampionshipScoreDigitPos[rank].y, color, digit);
        }
        digit[0] = str[1];
        DrawText(ChampionshipScoreDigitPos[rank].unitsX, ChampionshipScoreDigitPos[rank].y, color, digit);
        SetFont(4);
        sprintf(str, "+");
        DrawText(ChampionshipPlusSignPos[rank].x, ChampionshipPlusSignPos[rank].y, color, str);
        sprintf(str, "%.2d", ChampionshipPointsToAdd[i]);
        if (str[0] != '0') {
            digit[0] = str[0];
            DrawText(ChampionshipPointsDigitPos[rank].tensX, ChampionshipPointsDigitPos[rank].y, color, digit);
        }
        digit[0] = str[1];
        DrawText(ChampionshipPointsDigitPos[rank].unitsX, ChampionshipPointsDigitPos[rank].y, color, digit);
    }
    Setup2DUIRendering();
    if (ResultFadeAlpha[0] >= 0 && ResultFadeAlpha[0] <= 255) {
        ResultSpriteTable[24].color.a = ResultFadeAlpha[0];
    } else {
        ResultSpriteTable[24].color.a = ResultTitleAlpha;
    }
    DrawTexturedQuad(&ResultSpriteTable[24]);
    if (WeatherOrRaceIndex + 1 < NumCoursesForMode) {
        DrawChampionshipResultsAndQualifyingPoints();
    }
    TextUseCustomTevMaybe = 0;
}

// TODO: 20 wrong lines, registers only: in the first loop the original swaps the registers of the sprite's
// offset (index * 0x28) and its saved x, and in the second those of i and offset. mwcc_explain finds no declaration
// order; its annealing search numbers the offset's CSE after x's and offset's web after i's. Tried: `x` for
// offset in the second loop, the clamp as a ternary, `+= offset`, `offset + x`; rewrite_search found only `s16 x`
// as u8/s8. The sprite's x and y are read in WaveBG_AddRippleRect's arguments, with no SpriteDrawEntry* local:
// a read in a call's arguments keeps `i = 0` out of the start of the strength-reduced &JetSkis[i], which gives
// the original's `mulli` start (see "Start of the pointer" in loop-pointer-steps.md).
void DrawChampionshipResultsVariant(void) {
    char str[260];
    char digit[2];
    Mtx trans; // unused, needed for the stack frame size
    Mtx mtx; // unused, needed for the stack frame size
    GXColor white = { 0xFF, 0xFF, 0xFF, 0xFF };
    GXColor color;
    GXColor spriteColor;
    u32 whiteColor;
    u32 highlightColor;
    u32 grayColor;
    u32 textColor;
    s32 i;
    s32 frame;
    s32 offset;
    s16 x;
    s32 index;

    digit[1] = '\0';
    if (ResultFadeAlpha[0] < 0) {
        whiteColor = 0xFFFFFFFF;
        highlightColor = (HighlightPulseColor.r << 24) | (HighlightPulseColor.g << 16) | (HighlightPulseColor.b << 8) | 0xFF;
        grayColor = (StandingsDimColor.r << 24) | (StandingsDimColor.g << 16) | (StandingsDimColor.b << 8) | StandingsDimColor.a;
    } else {
        highlightColor = (HighlightPulseColor.r << 24) | (HighlightPulseColor.g << 16) | (HighlightPulseColor.b << 8) | ResultFadeAlpha[0];
        whiteColor = 0xFFFFFF00 | ResultFadeAlpha[0];
        grayColor = (StandingsDimColor.r << 24) | (StandingsDimColor.g << 16) | (StandingsDimColor.b << 8) | ResultFadeAlpha[0];
    }
    for (i = 0; i < NumCharactersInRace; i++) {
        if (ResultAnimFrame <= ResultRowStartFrame[StandingsPlaceByRacer[i]]) {
            offset = ResultRowSlideX[0];
        } else {
            frame = ResultAnimFrame - ResultRowStartFrame[StandingsPlaceByRacer[i]];
            if (frame >= 18) {
                frame = 17;
            }
            offset = ResultRowSlideX[frame];
            if (frame < 17) {
                SetupWaveBGPerspective();
                WaveBG_AddRippleRect(offset + ResultSpriteTable[JetSkis[i].character].x,
                                     ResultSpriteTable[JetSkis[i].character].y, ResultRowSlideX[frame - 1] - offset,
                                     38, 100);
                Setup2DUIRendering();
            }
        }
        if (i == 0) {
            color = PlayerPulseColor;
        } else if (CurChampionshipPlaceByRacer[i] < 3) {
            color = white;
        } else {
            color = StandingsDimColor;
        }
        index = JetSkis[i].character;
        x = ResultSpriteTable[index].x;
        ResultSpriteTable[index].x = x + offset;
        ResultSpriteTable[index].color = color;
        if (ResultFadeAlpha[0] >= 0) {
            ResultSpriteTable[index].color.a = ResultFadeAlpha[0];
        } else {
            ResultSpriteTable[index].color.a = 0xFF;
        }
        DrawTexturedQuad(&ResultSpriteTable[index]);
        ResultSpriteTable[index].x = x;
        index = CurChampionshipPlaceByRacer[i] + 8;
        if (i == 0) {
            ResultSpriteTable[index].color = HighlightPulseColor;
        } else {
            ResultSpriteTable[index].color = color;
        }
        ResultSpriteTable[index].x = offset + StandingsPlaceSpritePos[StandingsPlaceByRacer[i]].x;
        ResultSpriteTable[index].y = StandingsPlaceSpritePos[StandingsPlaceByRacer[i]].y;
        if (ResultFadeAlpha[0] >= 0) {
            ResultSpriteTable[index].color.a = ResultFadeAlpha[0];
        } else {
            ResultSpriteTable[index].color.a = 0xFF;
        }
        DrawTexturedQuad(&ResultSpriteTable[index]);
        index = StandingsPlaceByRacer[i] + 16;
        if (i == 0) {
            ResultSpriteTable[index].color = HighlightPulseColor;
        } else {
            ResultSpriteTable[index].color = color;
        }
        x = ResultSpriteTable[index].x;
        ResultSpriteTable[index].x = x + offset;
        if (ResultFadeAlpha[0] >= 0) {
            ResultSpriteTable[index].color.a = ResultFadeAlpha[0];
        } else {
            ResultSpriteTable[index].color.a = 0xFF;
        }
        DrawTexturedQuad(&ResultSpriteTable[index]);
        ResultSpriteTable[index].x = x;
    }
    ResultSpriteTable[24].color.a = ResultTitleAlpha;
    DrawTexturedQuad(&ResultSpriteTable[24]);
    SetFont(4);
    for (i = 0; i < NumCharactersInRace; i++) {
        if (ResultAnimFrame < ResultRowStartFrame[i]) {
            offset = ResultRowSlideX[0];
        } else {
            frame = ResultAnimFrame - ResultRowStartFrame[i];
            if (frame >= 18) {
                frame = 17;
            }
            offset = ResultRowSlideX[frame];
        }
        textColor = whiteColor;
        spriteColor = ResultSpriteTable[16 + i].color;
        if (spriteColor.r == StandingsDimColor.r && spriteColor.g == StandingsDimColor.g && spriteColor.b == StandingsDimColor.b) {
            textColor = grayColor;
        }
        if (i == PlayerStandingsPlace) {
            textColor = highlightColor;
        }
        sprintf(str, "%.2d", StandingsSortedScores[i]);
        if (str[0] != '0') {
            digit[0] = str[0];
            DrawText(offset + StandingsScoreDigitPos[i].tensX, StandingsScoreDigitPos[i].y, textColor, digit);
        }
        digit[0] = str[1];
        DrawText(offset + StandingsScoreDigitPos[i].unitsX, StandingsScoreDigitPos[i].y, textColor, digit);
    }
    if (ChampionshipScore[0] >= ChampionshipQualifyingPoints[CourseDifficulty][ResultRaceIndex] &&
        WeatherOrRaceIndex + 2 < NumCoursesForMode) {
        DrawChampionshipResultsAndQualifyingPoints();
    }
}

void DrawChampionshipResultsAndQualifyingPoints(void) {
    char str[260];
    char digit[2];
    SpriteDrawEntry* sprite;
    u32 color;

    digit[1] = '\0';
    Setup2DUIRendering();
    for (sprite = QualifyingPointsSprites; sprite->x != -1 && sprite->y != -1; sprite++) {
        if (ResultFadeAlpha[0] >= 0 && ResultFadeAlpha[0] <= 255) {
            sprite->color.a = ResultFadeAlpha[0];
        } else {
            sprite->color.a = QualifyingPointsAlpha;
        }
        DrawTexturedQuad(sprite);
    }
    if (ChampionshipWon == 0) {
        SetFont(4);
        if (ResultFadeAlpha[0] >= 0 && ResultFadeAlpha[0] <= 255) {
            color = (QualifyingTextColor.r << 24) | (QualifyingTextColor.g << 16) | (QualifyingTextColor.b << 8) | ResultFadeAlpha[0];
        } else {
            color = (QualifyingTextColor.r << 24) | (QualifyingTextColor.g << 16) | (QualifyingTextColor.b << 8) | QualifyingPointsAlpha;
        }
        sprintf(str, "%.2d", ResultShownQualifyingPoints);
        if (str[0] != '0') {
            digit[0] = str[0];
            DrawText(QualifyingPointsDigitPos[0].x, QualifyingPointsDigitPos[0].y, color, digit);
            digit[0] = str[1];
            DrawText(QualifyingPointsDigitPos[1].x, QualifyingPointsDigitPos[1].y, color, digit);
        } else {
            digit[0] = str[1];
            DrawText(QualifyingPointsDigitPos[2].x, QualifyingPointsDigitPos[2].y, color, digit);
        }
    }
}

void StuntResultsScreenInit(void) {
    GXColor white = { 0xFF, 0xFF, 0xFF, 0xFF };
    s32 i;

    PAD_STACK(8);
    ResultSpriteTable = RaceResultsSprites;
    for (i = 0; ResultSpriteTable[i].x != -1 && ResultSpriteTable[i].y != -1; i++) {
        ResultSpriteTable[i].flags = SPRITE_HIDDEN;
        ResultSpriteTable[i].color.a = 0xFF;
    }
    if (RaceContexts[0].raceFinished) {
        ResultQualified = 1;
    }
    ResultSpriteTable[49].flags = 0;
    ResultSpriteTable[0].flags = 0;
    ResultSpriteTable[1 + JetSkis[0].character].flags = 0;
    ResultSpriteTable[17 + CourseId].flags = 0;
    ResultSpriteTable[50].flags = 0;
    ResultSpriteTable[39].flags = 0;
    ResultSpriteTable[61].color = white;
    DisplayedStuntScores[0][0] = 0;
    ResultSpriteTable[58].flags = 0;
    DisplayedStuntScores[0][1] = 0;
    ResultSpriteTable[59].flags = 0;
    DisplayedStuntScores[0][2] = 0;
    ResultSpriteTable[60].flags = 0;
    DisplayedStuntScores[0][3] = 0;
    ResultSpriteTable[61].flags = 0;
    ResultFadeAlpha[0] = -1;
    if (RaceContexts[0].retireStatus) {
        PasswordScore = 0;
    } else {
        PasswordScore = StuntModeScorePlayer1[0];
    }
    HighlightPulseColor = HighlightPulseDim;
    PulseT = 0.0f;
    PulseStep = 1.0f / 16;
    ResultFadeAlpha[0] = -1;
    if (RaceContexts[0].retireStatus) {
        StuntModeRingScorePlayer1[0] = 0;
        StuntModeStuntScorePlayer1[0] = 0;
        StuntModeTimeScorePlayer1[0] = 0;
        StuntModeScorePlayer1[0] = 0;
    }
}

void StuntResultsScreenUpdate(void) {
    f32 t;

    PAD_STACK(8);
    if ((ButtonDownBitfield[0] & PAD_BUTTON_A) && ResultFadeAlpha[0] == -1 && !(ScreenTransitionFlags & 0x80000000)) {
        if (DisplayedStuntScores[0][3] != StuntModeScorePlayer1[0]) {
            DisplayedStuntScores[0][0] = StuntModeRingScorePlayer1[0];
            DisplayedStuntScores[0][1] = StuntModeStuntScorePlayer1[0];
            DisplayedStuntScores[0][2] = StuntModeTimeScorePlayer1[0];
            DisplayedStuntScores[0][3] = StuntModeScorePlayer1[0];
            if (NewStuntRecordRank >= 0 && RaceContexts[0].raceFinished && CourseId != 0) {
                if (ResultSpriteTable[43].flags != 0) {
                    PlaySfx(0xD1, 0x7F, 0x40);
                }
                ResultSpriteTable[43].flags = 0;
            } else {
                PlaySfx(0x18, 0x7F, 0x40);
            }
        } else if (CourseId == 0) {
            PlaySfx(0x18, 0x7F, 0x40);
            if (PasswordAcceptedOrDolphinMode) {
                NextResultScreenType = PasswordScore != 0 ? 4 : 10;
                ResultFadeAlpha[0] = 255;
            } else {
                TransitionStateMaybe = 12;
                ScreenTransitionFlags = 0x40000000;
                GameStateAfterTransition = 14;
                lbl_80690FE8 = 6;
                GameKind.kind = 5;
            }
        } else if (PasswordAcceptedOrDolphinMode) {
            PlaySfx(0x18, 0x7F, 0x40);
            NextResultScreenType = PasswordScore != 0 ? 4 : 10;
            ResultFadeAlpha[0] = 255;
        } else if (NewStuntRecordRank >= 0 && RaceContexts[0].raceFinished) {
            PlaySfx(0x18, 0x7F, 0x40);
            NextResultScreenType = 4;
            ResultFadeAlpha[0] = 255;
        } else {
            FadeOutMusic(15);
            PlaySfx(0xD8, 0x7F, 0x40);
            ScreenTransitionFlags = 0x40000000;
            TransitionStateMaybe = 12;
            GameStateAfterTransition = 4;
            ScreenTransitionFlags |= 0x20000000;
            ScreenTransitionNextMenu = 4;
            ScreenTransitionNextMenuUnusedArg = 1;
        }
    }
    if (RaceContexts[0].raceFinished) {
        if (DisplayedStuntScores[0][0] != StuntModeRingScorePlayer1[0]) {
            DisplayedStuntScores[0][0] += 51;
            if (DisplayedStuntScores[0][0] > StuntModeRingScorePlayer1[0]) {
                DisplayedStuntScores[0][0] = StuntModeRingScorePlayer1[0];
            } else {
                PlaySfx(0xCA, 0x7F, 0x40);
            }
        } else if (DisplayedStuntScores[0][1] != StuntModeStuntScorePlayer1[0]) {
            DisplayedStuntScores[0][1] += 51;
            if (DisplayedStuntScores[0][1] > StuntModeStuntScorePlayer1[0]) {
                DisplayedStuntScores[0][1] = StuntModeStuntScorePlayer1[0];
            } else {
                PlaySfx(0xCA, 0x7F, 0x40);
            }
        } else if (DisplayedStuntScores[0][2] != StuntModeTimeScorePlayer1[0]) {
            DisplayedStuntScores[0][2] += 51;
            if (DisplayedStuntScores[0][2] > StuntModeTimeScorePlayer1[0]) {
                DisplayedStuntScores[0][2] = StuntModeTimeScorePlayer1[0];
            } else {
                PlaySfx(0xCA, 0x7F, 0x40);
            }
        }
        if (DisplayedStuntScores[0][3] != StuntModeScorePlayer1[0]) {
            DisplayedStuntScores[0][3] += 51;
            if (DisplayedStuntScores[0][3] >= StuntModeScorePlayer1[0]) {
                DisplayedStuntScores[0][3] = StuntModeScorePlayer1[0];
                if (NewStuntRecordRank >= 0 && RaceContexts[0].raceFinished) {
                    if (ResultSpriteTable[43].flags != 0) {
                        PlaySfx(0xD1, 0x7F, 0x40);
                    }
                    ResultSpriteTable[43].flags = 0;
                }
            } else {
                PlaySfx(0xCA, 0x7F, 0x40);
            }
        }
    }
    t = 1.0f - PulseT;
    HighlightPulseColor.r = HighlightPulseDim.r * t + HighlightPulseBright.r * PulseT;
    HighlightPulseColor.g = HighlightPulseDim.g * t + HighlightPulseBright.g * PulseT;
    HighlightPulseColor.b = HighlightPulseDim.b * t + HighlightPulseBright.b * PulseT;
    PulseT += PulseStep;
    if (PulseT >= 1.0f || PulseT <= 0.0f) {
        PulseStep = -PulseStep;
    }
    if (ResultFadeAlpha[0] >= 0) {
        if (ResultFadeAlpha[0] - 16 > 0) {
            ResultFadeAlpha[0] -= 16;
        } else {
            ResultFadeAlpha[0] = 0;
            ResultScreenType = NextResultScreenType;
        }
    }
    if (ResultSpriteTable[43].flags == 0) {
        ResultSpriteTable[61].color = HighlightPulseColor;
    }
}

void DrawStuntResultsScreen(void) {
    char str[260];
    u32 color;
    s32 i;

    for (i = 0; ResultSpriteTable[i].x != -1 && ResultSpriteTable[i].y != -1; i++) {
        if (ResultFadeAlpha[0] >= 0) {
            ResultSpriteTable[i].color.a = ResultFadeAlpha[0];
        }
        DrawTexturedQuad(&ResultSpriteTable[i]);
    }
    SetFont(8);
    if (ResultFadeAlpha[0] >= 0) {
        color = (ResultTextColor.r << 24) | (ResultTextColor.g << 16) | (ResultTextColor.b << 8) | ResultFadeAlpha[0];
    } else {
        color = (ResultTextColor.r << 24) | (ResultTextColor.g << 16) | (ResultTextColor.b << 8) | 0xFF;
    }
    if (RaceContexts[0].raceFinished) {
        sprintf(str, "%d", DisplayedStuntScores[0][0]);
    } else {
        sprintf(str, "0");
    }
    DrawTextRightAligned(StuntScoreTextPos[0].x, StuntScoreTextPos[0].y, color, str);
    if (RaceContexts[0].raceFinished) {
        sprintf(str, "%d", DisplayedStuntScores[0][1]);
    } else {
        sprintf(str, "0");
    }
    DrawTextRightAligned(StuntScoreTextPos[1].x, StuntScoreTextPos[1].y, color, str);
    if (RaceContexts[0].raceFinished) {
        sprintf(str, "%d", DisplayedStuntScores[0][2]);
    } else {
        sprintf(str, "0");
    }
    DrawTextRightAligned(StuntScoreTextPos[2].x, StuntScoreTextPos[2].y, color, str);
    if (ResultFadeAlpha[0] >= 0) {
        color = (HighlightPulseColor.r << 24) | (HighlightPulseColor.g << 16) | (HighlightPulseColor.b << 8) | ResultFadeAlpha[0];
    } else if (ResultSpriteTable[43].flags == 0) {
        color = (HighlightPulseColor.r << 24) | (HighlightPulseColor.g << 16) | (HighlightPulseColor.b << 8) | 0xFF;
    } else {
        color = (ResultTextColor.r << 24) | (ResultTextColor.g << 16) | (ResultTextColor.b << 8) | 0xFF;
    }
    if (RaceContexts[0].raceFinished) {
        sprintf(str, "%d", DisplayedStuntScores[0][3]);
    } else {
        sprintf(str, "0");
    }
    DrawTextRightAligned(StuntScoreTextPos[3].x, StuntScoreTextPos[3].y, color, str);
}

void SaveGhostScreenUpdate(void) {
    SaveConfirmPopupUpdate();
    if (SaveConfirmPopupAnswer[0] == -1) {
        return;
    }
    if (SaveConfirmPopupAnswer[0] == 0 || SaveConfirmPopupAnswer[0] == 1) {
        GhostSaveAccepted = SaveConfirmPopupAnswer[0] ? 1 : 0;
        SaveConfirmPopupAnswer[0] = 2;
        GhostDataFinished = GhostSaveAccepted == 1;
        KeepRecordedGhostAsLoadedGhost();
        if (GhostSaveAccepted == 1) {
            SaveGhostToCard();
        }
        if (NewBestTimeFlag || NewBestLapFlag) {
            NextResultScreenType = 4;
            ResultFadeAlpha[0] = 255;
        } else if (GhostSaveAccepted == 1) {
            NextResultScreenType = 9;
            ResultFadeAlpha[0] = 255;
        } else {
            FadeOutMusic(15);
            TransitionStateMaybe = 12;
            ScreenTransitionFlags = 0x60000000;
            GameStateAfterTransition = 4;
            ScreenTransitionNextMenu = 4;
            ScreenTransitionNextMenuUnusedArg = 1;
        }
    }
    if (ResultFadeAlpha[0] >= 0) {
        if (ResultFadeAlpha[0] - 16 > 0) {
            ResultFadeAlpha[0] -= 16;
        } else {
            ResultFadeAlpha[0] = 0;
            ResultScreenType = NextResultScreenType;
        }
    }
}

void MultiplayerResultsScreenInit(void) {
    s32 i;

    if (GameKind.multiplayerStunt != 1) {
        ResultSpriteTable = MultiplayerRaceResultsSprites;
    } else {
        ResultSpriteTable = MultiplayerStuntResultsSprites;
    }
    for (i = 0; ResultSpriteTable[i].x != -1 && ResultSpriteTable[i].y != -1; i++) {
        ResultSpriteTable[i].flags = SPRITE_HIDDEN;
    }
    ResultSpriteTable[21].flags = 0;
    ResultSpriteTable[CourseId].flags = 0;
    if (GameKind.multiplayerStunt == 1) {
        ResultFadeAlpha[0] = 255;
        ResultFadeAlpha[1] = -16;
        ResultSpriteTable[26].flags = 0;
        ResultSpriteTable[31].flags = 0;
        ResultSpriteTable[32].flags = 0;
        ResultSpriteTable[33].flags = 0;
        ResultSpriteTable[34].flags = 0;
        if (NumHumanPlayers >= 2) {
            ResultSpriteTable[35].flags = 0;
            ResultSpriteTable[36].flags = 0;
            ResultSpriteTable[37].flags = 0;
            ResultSpriteTable[38].flags = 0;
        }
        if (NumHumanPlayers >= 3) {
            ResultSpriteTable[39].flags = 0;
            ResultSpriteTable[40].flags = 0;
            ResultSpriteTable[41].flags = 0;
            ResultSpriteTable[42].flags = 0;
        }
        if (NumHumanPlayers >= 4) {
            ResultSpriteTable[43].flags = 0;
            ResultSpriteTable[44].flags = 0;
            ResultSpriteTable[45].flags = 0;
            ResultSpriteTable[46].flags = 0;
        }
    }
    for (i = 0; i < NumHumanPlayers; i++) {
        if (GameKind.multiplayerStunt == 1) {
            ResultSpriteTable[22 + i].flags = 0;
            ResultSpriteTable[27 + i].flags = 0;
            if (RaceContexts[i].raceFinished) {
                ResultSpriteTable[17 + RaceContexts[i].rank].flags = 0;
                ResultSpriteTable[17 + RaceContexts[i].rank].x = MultiplayerStuntRankSpritePos[i].x;
                ResultSpriteTable[17 + RaceContexts[i].rank].y = MultiplayerStuntRankSpritePos[i].y;
            }
        } else if (RaceContexts[i].raceFinished) {
            ResultSpriteTable[17 + RaceContexts[i].rank].flags = 0;
        } else {
            ResultSpriteTable[26 + RaceContexts[i].rank].flags = 0;
            ResultSpriteTable[22 + RaceContexts[i].rank].flags = 0;
        }
    }
    ResultQualified = 1;
    StuntWinnerAnnounced = 1;
    for (i = 0; i < NumHumanPlayers; i++) {
        DisplayedStuntScores[i][0] = 0;
        DisplayedStuntScores[i][1] = 0;
        DisplayedStuntScores[i][2] = 0;
        DisplayedStuntScores[i][3] = 0;
        if (RaceContexts[i].retireStatus) {
            StuntModeRingScorePlayer1[i] = 0;
            StuntModeStuntScorePlayer1[i] = 0;
            StuntModeTimeScorePlayer1[i] = 0;
            StuntModeScorePlayer1[i] = 0;
        }
        if (StuntModeScorePlayer1[i] != 0) {
            StuntWinnerAnnounced = 0;
        }
    }
}

void MultiplayerResultsScreenUpdate(void) {
    s32 i;
    s32 done;
    s32 playedSfx;

    done = 1;
    playedSfx = 0;
    if ((ButtonDownBitfield[0] & PAD_BUTTON_A) || (ButtonDownBitfield[1] & PAD_BUTTON_A) ||
        (ButtonDownBitfield[2] & PAD_BUTTON_A) || (ButtonDownBitfield[3] & PAD_BUTTON_A)) {
        for (i = 0; i < NumHumanPlayers; i++) {
            if (DisplayedStuntScores[i][3] != StuntModeScorePlayer1[i]) {
                done = 0;
            }
        }
        if (!done && IsStuntMode == 1) {
            for (i = 0; i < NumHumanPlayers; i++) {
                DisplayedStuntScores[i][0] = StuntModeRingScorePlayer1[i];
                DisplayedStuntScores[i][1] = StuntModeStuntScorePlayer1[i];
                DisplayedStuntScores[i][2] = StuntModeTimeScorePlayer1[i];
                DisplayedStuntScores[i][3] = StuntModeScorePlayer1[i];
            }
        } else {
            PlaySfx(0xD8, 0x7F, 0x40);
            FadeOutMusic(15);
            TransitionStateMaybe = 12;
            ScreenTransitionFlags = 0x60000000;
            GameStateAfterTransition = 4;
            ScreenTransitionNextMenu = 4;
            ScreenTransitionNextMenuUnusedArg = 1;
        }
    }
    if (GameKind.multiplayerStunt == 1) {
        for (i = 0; i < NumHumanPlayers; i++) {
            if (!RaceContexts[i].raceFinished) {
                continue;
            }
            if (DisplayedStuntScores[i][0] != StuntModeRingScorePlayer1[i]) {
                DisplayedStuntScores[i][0] += 51;
                if (DisplayedStuntScores[i][0] > StuntModeRingScorePlayer1[i]) {
                    DisplayedStuntScores[i][0] = StuntModeRingScorePlayer1[i];
                } else {
                    if (!playedSfx) {
                        PlaySfx(0xCA, 0x7F, 0x40);
                    }
                    playedSfx = 1;
                }
            } else if (DisplayedStuntScores[i][1] != StuntModeStuntScorePlayer1[i]) {
                DisplayedStuntScores[i][1] += 51;
                if (DisplayedStuntScores[i][1] > StuntModeStuntScorePlayer1[i]) {
                    DisplayedStuntScores[i][1] = StuntModeStuntScorePlayer1[i];
                } else {
                    if (!playedSfx) {
                        PlaySfx(0xCA, 0x7F, 0x40);
                    }
                    playedSfx = 1;
                }
            } else if (DisplayedStuntScores[i][2] != StuntModeTimeScorePlayer1[i]) {
                DisplayedStuntScores[i][2] += 51;
                if (DisplayedStuntScores[i][2] > StuntModeTimeScorePlayer1[i]) {
                    DisplayedStuntScores[i][2] = StuntModeTimeScorePlayer1[i];
                } else {
                    if (!playedSfx) {
                        PlaySfx(0xCA, 0x7F, 0x40);
                    }
                    playedSfx = 1;
                }
            }
            if (DisplayedStuntScores[i][3] != StuntModeScorePlayer1[i]) {
                DisplayedStuntScores[i][3] += 51;
                if (DisplayedStuntScores[i][3] >= StuntModeScorePlayer1[i]) {
                    DisplayedStuntScores[i][3] = StuntModeScorePlayer1[i];
                } else {
                    if (!playedSfx) {
                        PlaySfx(0xCA, 0x7F, 0x40);
                    }
                    playedSfx = 1;
                }
            } else if (RaceContexts[i].rank == 0) {
                if (ResultFadeAlpha[1] > 0) {
                    if (ResultFadeAlpha[0] + ResultFadeAlpha[1] < 255) {
                        ResultFadeAlpha[0] += ResultFadeAlpha[1];
                    } else {
                        ResultFadeAlpha[0] = 255;
                        ResultFadeAlpha[1] = -ResultFadeAlpha[1];
                    }
                } else if (ResultFadeAlpha[0] + ResultFadeAlpha[1] > 0) {
                    ResultFadeAlpha[0] += ResultFadeAlpha[1];
                } else {
                    ResultFadeAlpha[0] = 0;
                    ResultFadeAlpha[1] = -ResultFadeAlpha[1];
                }
            }
        }
    }
}

void DrawMultiplayerResultsScreen(void) {
    char str[260];
    GXColor black = { 0x00, 0x00, 0x00, 0xFF };
    GXColor shade = { 0x00, 0x00, 0x00, 0x80 };
    s32 i;
    s32 winner;

    for (i = 0; ResultSpriteTable[i].x != -1 && ResultSpriteTable[i].y != -1; i++) {
        DrawTexturedQuad(&ResultSpriteTable[i]);
    }
    if (GameKind.multiplayerStunt != 1) {
        SetFont(8);
    } else {
        DrawLine2D(0, 294, 294, 294, 12, black);
        DrawLine2D(346, 294, 640, 294, 12, black);
        DrawLine2D(320, 138, 320, 268, 12, black);
        DrawLine2D(320, 320, 320, 480, 12, black);
        SetFont(0);
    }
    for (i = 0; i < NumHumanPlayers; i++) {
        Setup2DUIRendering();
        ResultSpriteTable[9 + JetSkis[i].character].flags = 0;
        if (GameKind.multiplayerStunt != 1) {
            ResultSpriteTable[9 + JetSkis[i].character].x = MultiplayerIconPosByRank[RaceContexts[i].rank].x;
            ResultSpriteTable[9 + JetSkis[i].character].y = MultiplayerIconPosByRank[RaceContexts[i].rank].y;
        } else {
            ResultSpriteTable[9 + JetSkis[i].character].x = MultiplayerStuntIconPos[i].x;
            ResultSpriteTable[9 + JetSkis[i].character].y = MultiplayerStuntIconPos[i].y;
        }
        DrawTexturedQuad(ResultSpriteTable + 9 + JetSkis[i].character);
        ResultSpriteTable[9 + JetSkis[i].character].flags = SPRITE_HIDDEN;
        if (GameKind.multiplayerStunt != 1) {
            sprintf(str, "%dP", i + 1);
            DrawText(MultiplayerLabelPosByRank[RaceContexts[i].rank].x, MultiplayerLabelPosByRank[RaceContexts[i].rank].y, 0xFFFFFFFF, str);
            if (RaceContexts[i].raceFinished) {
                FormatAndDrawRaceTime(MultiplayerTimePosByRank[RaceContexts[i].rank].x, MultiplayerTimePosByRank[RaceContexts[i].rank].y,
                                      RaceContexts[i].curTotalTimeMs, 0xFFFFFFFF, 0);
            }
        } else {
            sprintf(str, "%d", DisplayedStuntScores[i][0]);
            DrawTextRightAligned(MultiplayerStuntScoreTextPos[i][0], MultiplayerStuntScoreTextPos[i][1], 0xFFFFFFFF, str);
            sprintf(str, "%d", DisplayedStuntScores[i][1]);
            DrawTextRightAligned(MultiplayerStuntScoreTextPos[i][0], MultiplayerStuntScoreTextPos[i][2], 0xFFFFFFFF, str);
            sprintf(str, "%d", DisplayedStuntScores[i][2]);
            DrawTextRightAligned(MultiplayerStuntScoreTextPos[i][0], MultiplayerStuntScoreTextPos[i][3], 0xFFFFFFFF, str);
            sprintf(str, "%d", DisplayedStuntScores[i][3]);
            DrawTextRightAligned(MultiplayerStuntScoreTextPos[i][0], MultiplayerStuntScoreTextPos[i][4], 0xFFFFFFFF, str);
        }
    }
    if (IsStuntMode == 1) {
        Setup2DUIRendering();
        winner = -1;
        for (i = 0; i < NumHumanPlayers; i++) {
            if (!RaceContexts[i].retireStatus && RaceContexts[i].rank == 0) {
                winner = i;
            }
        }
        if (winner != -1 && DisplayedStuntScores[winner][3] == StuntModeScorePlayer1[winner]) {
            if (StuntWinnerAnnounced == 0) {
                StuntWinnerAnnounced = 1;
                QueueVoiceSfx(0x28, 0, 0xFFFF, 0, 0, 0);
                QueueVoiceSfx(CharacterNameVoices[JetSkis[winner].character], 0, 0xFFFE, 0, 0, 0);
            }
            ResultSpriteTable[47 + winner].flags = 0;
            ResultSpriteTable[47 + winner].color.a = ResultFadeAlpha[0];
            DrawTexturedQuad(ResultSpriteTable + 47 + winner);
            ResultSpriteTable[47 + winner].flags = SPRITE_HIDDEN;
        }
        for (i = NumHumanPlayers; i < 4; i++) {
            DrawResultColorRect(MultiplayerStuntEmptyPlayerRects[i][0], MultiplayerStuntEmptyPlayerRects[i][1], MultiplayerStuntEmptyPlayerRects[i][2], MultiplayerStuntEmptyPlayerRects[i][3], shade);
        }
    }
}

void NewRecordScreenInit(void) {
    GXColor white = { 0xFF, 0xFF, 0xFF, 0xFF };
    s32 i;

    SetFont(8);
    if (GameKind_80690fe6 != 2) {
        ResultSpriteTable = NewRecordSprites;
    } else {
        ResultSpriteTable = NewStuntRecordSprites;
    }
    for (i = 0; i < 8; i++) {
        ResultSpriteTable[i].flags = SPRITE_HIDDEN;
    }
    for (i = 8; i <= 16; i++) {
        ResultSpriteTable[i].flags = SPRITE_HIDDEN;
    }
    ResultSpriteTable[8 + CourseId].flags = 0;
    for (i = 17; i < 20; i++) {
        ResultSpriteTable[i].color = NewRecordNameColor;
    }
    if (GameKind_80690fe6 == 2) {
        for (i = 23; i < 26; i++) {
            ResultSpriteTable[i].color = white;
        }
    }
    HighlightPulseColor = HighlightPulseDim;
    PlayerPulseColor = PlayerPulseDim;
    PulseT = 0.0f;
    PulseStep = 1.0f / 16;
    ResultFadeAlpha[0] = 0;
    PointsCountDelay = 0;
}

void NewRecordScreenUpdate(void) {
    f32 t;

    PAD_STACK(8);
    if (PointsCountDelay == 0 && (ButtonDownBitfield[0] & PAD_BUTTON_A)) {
        if (GameKind_80690fe6 == 0) {
            if (CourseId == 0) {
                TransitionStateMaybe = 12;
                ScreenTransitionFlags = 0x40000000;
                GameStateAfterTransition = 4;
                FadeOutMusic(15);
                PlaySfx(0xD8, 0x7F, 0x40);
            } else {
                PlaySfx(0x18, 0x7F, 0x40);
                PointsCountDelay = 1;
            }
        } else if (PasswordAcceptedOrDolphinMode) {
            PlaySfx(0x18, 0x7F, 0x40);
            ResultScreenType = 10;
        } else {
            FadeOutMusic(15);
            PlaySfx(0xD8, 0x7F, 0x40);
            TransitionStateMaybe = 12;
            ScreenTransitionFlags = 0x60000000;
            GameStateAfterTransition = 4;
            ScreenTransitionNextMenu = 4;
            ScreenTransitionNextMenuUnusedArg = 1;
        }
    }
    t = 1.0f - PulseT;
    HighlightPulseColor.r = HighlightPulseDim.r * t + HighlightPulseBright.r * PulseT;
    HighlightPulseColor.g = HighlightPulseDim.g * t + HighlightPulseBright.g * PulseT;
    HighlightPulseColor.b = HighlightPulseDim.b * t + HighlightPulseBright.b * PulseT;
    PlayerPulseColor.r = PlayerPulseDim.r * t + PlayerPulseBright.r * PulseT;
    PlayerPulseColor.g = PlayerPulseDim.g * t + PlayerPulseBright.g * PulseT;
    PlayerPulseColor.b = PlayerPulseDim.b * t + PlayerPulseBright.b * PulseT;
    if (GameKind_80690fe6 != 2) {
        if (NewBestTimeRank >= 0) {
            ResultSpriteTable[17 + NewBestTimeRank].color = HighlightPulseColor;
        }
    } else {
        ResultSpriteTable[17 + NewStuntRecordRank].color = HighlightPulseColor;
        ResultSpriteTable[23 + NewStuntRecordRank].color = HighlightPulseColor;
    }
    PulseT += PulseStep;
    if (PulseT >= 1.0f || PulseT <= 0.0f) {
        PulseStep = -PulseStep;
    }
    if (PointsCountDelay == 0) {
        if (ResultFadeAlpha[0] + 16 < 255) {
            ResultFadeAlpha[0] += 16;
        } else {
            ResultFadeAlpha[0] = 255;
        }
    } else if (ResultFadeAlpha[0] - 16 > 0) {
        ResultFadeAlpha[0] -= 16;
    } else {
        ResultFadeAlpha[0] = 0;
        ResultScreenType = 1;
    }
}

// fabricated
static inline s16 GetRecordWeatherType(TimeRecord* record) {
    return CourseVariantFiles[CourseId][(s16)record->weather].weatherType;
}

void DrawNewRecordScreen(void) {
    u32 nameColor = (NewRecordNameColor.r << 24) | (NewRecordNameColor.g << 16) | (NewRecordNameColor.b << 8) | 0xFF;
    char str[256];
    u8 _[4]; // TODO: unexplained frame space, like PAD_STACK
    TimeRecord record;
    u8 _2[4];
    GXColor tevColor = { 0xFF, 0xFF, 0xFF, 0xFF };
    GXColor white = { 0xFF, 0xFF, 0xFF, 0xFF };
    GXColor iconColor;
    s32 color;
    ScreenPos* namePos;
    ScreenPos* timePos;
    ScreenPos* iconPos;
    s32 i;
    s32 index;

    if (GameKind_80690fe6 != 2) {
        namePos = NewRecordNamePos;
        timePos = NewRecordTimePos;
        iconPos = NewRecordIconPos;
    } else {
        namePos = NewStuntRecordNamePos;
        timePos = NewStuntRecordScorePos;
        iconPos = NewStuntRecordIconPos;
    }
    TextUseCustomTevMaybe = 1;
    tevColor.a = ResultFadeAlpha[0];
    GXSetTevColor(GX_TEVREG0, tevColor);
    GXSetNumTevStages(2);
    GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_CPREV);
    GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_APREV, GX_CA_A0, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    for (i = 0; ResultSpriteTable[i].x != -1 && ResultSpriteTable[i].y != -1; i++) {
        DrawTexturedQuad(&ResultSpriteTable[i]);
    }
    for (i = 0; i < 3; i++) {
        Setup2DUIRendering();
        GXSetTevColor(GX_TEVREG0, tevColor);
        GXSetNumTevStages(2);
        GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_CPREV);
        GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_APREV, GX_CA_A0, GX_CA_ZERO);
        GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        color = -1;
        iconColor = white;
        if (GameKind_80690fe6 == 2) {
            if (NewStuntRecordRank == i) {
                record.character = JetSkis[0].character;
                record.timeMs = StuntModeScorePlayer1[0];
                record.name[0] = PlayerInitials[0];
                record.name[1] = PlayerInitials[1];
                record.name[2] = PlayerInitials[2];
                record.name[3] = '\0';
                record.weather = WeatherIndex;
                color = (HighlightPulseColor.r << 24) | (HighlightPulseColor.g << 16) | (HighlightPulseColor.b << 8) | 0xFF;
                iconColor = PlayerPulseColor;
            } else if (CourseDifficulty == 0) {
                record = StuntRecordsNormal[CourseId][i];
            } else if (CourseDifficulty == 1) {
                record = StuntRecordsHard[CourseId][i];
            } else {
                record = StuntRecordsExpert[CourseId][i];
            }
        } else if (NewBestTimeRank == i) {
            record.character = JetSkis[0].character;
            record.timeMs = RaceContexts[0].curTotalTimeMs;
            record.name[0] = PlayerInitials[0];
            record.name[1] = PlayerInitials[1];
            record.name[2] = PlayerInitials[2];
            record.name[3] = '\0';
            record.weather = WeatherIndex;
            color = (HighlightPulseColor.r << 24) | (HighlightPulseColor.g << 16) | (HighlightPulseColor.b << 8) | 0xFF;
            iconColor = PlayerPulseColor;
        } else if (CourseDifficulty == 0) {
            record = BestTimeRecordsNormal[CourseId][i];
        } else if (CourseDifficulty == 1) {
            record = BestTimeRecordsHard[CourseId][i];
        } else {
            record = BestTimeRecordsExpert[CourseId][i];
        }
        if (record.character != -1) {
            index = record.character;
        }
        ResultSpriteTable[index].color = iconColor;
        ResultSpriteTable[index].x = iconPos[i].x;
        ResultSpriteTable[index].y = iconPos[i].y;
        ResultSpriteTable[index].flags ^= SPRITE_HIDDEN;
        DrawTexturedQuad(&ResultSpriteTable[index]);
        ResultSpriteTable[index].flags = SPRITE_HIDDEN;
        if (GameKind_80690fe6 != 2) {
            if (NewBestTimeRank == i) {
                index = CourseVariantFiles[CourseId][WeatherIndex].weatherType;
            } else {
                index = GetRecordWeatherType(&record);
            }
            index += 20;
            ResultSpriteTable[index].x = NewRecordWeatherIconPos[i].x;
            ResultSpriteTable[index].y = NewRecordWeatherIconPos[i].y;
            ResultSpriteTable[index].flags ^= SPRITE_HIDDEN;
            DrawTexturedQuad(&ResultSpriteTable[index]);
            ResultSpriteTable[index].flags = SPRITE_HIDDEN;
        }
        sprintf(str, "%s", record.name);
        if (color != -1) {
            DrawText(namePos[i].x, namePos[i].y, color, str);
        } else {
            DrawText(namePos[i].x, namePos[i].y, nameColor, str);
        }
        if (GameKind_80690fe6 == 2) {
            sprintf(str, "%d", record.timeMs);
            DrawTextRightAligned(timePos[i].x, timePos[i].y, color, str);
        } else {
            FormatAndDrawRaceTime(timePos[i].x, timePos[i].y, record.timeMs, color, 0);
        }
    }
    if (GameKind_80690fe6 != 2) {
        color = -1;
        iconColor = white;
        if (NewBestLapFlag) {
            record.character = JetSkis[0].character;
            record.timeMs = NewBestLapTimeMs;
            record.name[0] = PlayerInitials[0];
            record.name[1] = PlayerInitials[1];
            record.name[2] = PlayerInitials[2];
            record.name[3] = '\0';
            record.weather = WeatherIndex;
            color = (HighlightPulseColor.r << 24) | (HighlightPulseColor.g << 16) | (HighlightPulseColor.b << 8) | 0xFF;
            iconColor = PlayerPulseColor;
        } else if (CourseDifficulty == 0) {
            record = BestLapRecordsNormal[CourseId];
        } else if (CourseDifficulty == 1) {
            record = BestLapRecordsHard[CourseId];
        } else {
            record = BestLapRecordsExpert[CourseId];
        }
        Setup2DUIRendering();
        GXSetTevColor(GX_TEVREG0, tevColor);
        GXSetNumTevStages(2);
        GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_CPREV);
        GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_APREV, GX_CA_A0, GX_CA_ZERO);
        GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
        index = record.character;
        ResultSpriteTable[index].color = iconColor;
        ResultSpriteTable[index].x = NewRecordIconPos[3].x;
        ResultSpriteTable[index].y = NewRecordIconPos[3].y;
        ResultSpriteTable[index].flags ^= SPRITE_HIDDEN;
        DrawTexturedQuad(&ResultSpriteTable[index]);
        ResultSpriteTable[index].flags = SPRITE_HIDDEN;
        sprintf(str, "%s", record.name);
        if (color != -1) {
            DrawText(NewRecordNamePos[3].x, NewRecordNamePos[3].y, color, str);
        } else {
            DrawText(NewRecordNamePos[3].x, NewRecordNamePos[3].y, nameColor, str);
        }
        FormatAndDrawRaceTime(NewRecordTimePos[3].x, NewRecordTimePos[3].y, record.timeMs, color, 0);
    }
    TextUseCustomTevMaybe = 0;
}

void GameOverScreenInit(void) {
    ResultSpriteTable = GameOverSprites;
    GameOverFrameCounter = 0;
    GameOverLetterFrames[0] = -1;
    GameOverLetterFrames[1] = -1;
    GameOverLetterFrames[2] = -1;
    GameOverLetterFrames[3] = -1;
    GameOverLetterFrames[4] = -1;
    GameOverLetterFrames[5] = -1;
    GameOverLetterFrames[6] = -1;
    GameOverLetterFrames[7] = -1;
    ResultInputDelayFrames = 60;
    ResultHeaderFades = 1;
    ResultFadeAlpha[0] = 0;
}

void GameOverScreenUpdate(void) {
    s32 i;

    if ((ButtonDownBitfield[0] & PAD_BUTTON_A) && ResultInputDelayFrames == 0) {
        TransitionStateMaybe = 12;
        ScreenTransitionFlags = 0x40000000;
        GameStateAfterTransition = 4;
        FadeOutMusic(15);
        PlaySfx(0x18, 0x7F, 0x40);
    }
    for (i = 0; i < 8; i++) {
        if (GameOverLetterFrames[i] >= 0 && GameOverLetterFrames[i] + 1 < 16) {
            GameOverLetterFrames[i]++;
        }
        if (GameOverFrameCounter == GameOverLetterStartFrames[i]) {
            GameOverLetterFrames[i] = 0;
        }
        GXInitTexObjWrapMode(&ResultTexObjs[GameOverLetterTexIdx[i]], GX_CLAMP, GX_CLAMP);
    }
    GameOverFrameCounter++;
    if (ResultInputDelayFrames > 0) {
        ResultInputDelayFrames--;
    }
    if (ResultFadeAlpha[0] + 16 < 255) {
        ResultFadeAlpha[0] += 16;
    } else {
        ResultFadeAlpha[0] = 255;
    }
}

void DrawGameOverScreen(void) {
    char str[260];
    char digit[2];
    s32 i;
    s32 frame;
    s32 x;
    s32 y;
    s32 w;
    s32 h;
    f32 size;

    if (WeatherOrRaceIndex + 1 < NumCoursesForMode) {
        for (i = 0; ResultSpriteTable[i].x != -1 && ResultSpriteTable[i].y != -1; i++) {
            ResultSpriteTable[i].color.a = ResultFadeAlpha[0];
            DrawTexturedQuad(&ResultSpriteTable[i]);
        }
    }
    SetupWaveBGPerspective();
    for (i = 0; i < 8; i++) {
        frame = (GameOverLetterFrames[i] == -1) ? 0 : GameOverLetterFrames[i];
        size = 0.5f + 64.0f * GameOverLetterAnimFrames[frame].scale;
        w = (s32)size;
        h = (s32)size;
        x = GameOverLetterPos[i].x - (s32)size;
        y = GameOverLetterPos[i].y - (s32)size;
        if (frame == 28) {
            ShakeWaveBGWater(GameOverLetterPos[i].x, GameOverLetterPos[i].y, 64, 100);
        }
        DrawScreenSpaceWaterOverlay(&ResultTexObjs[GameOverLetterTexIdx[i]], x, y, w * 2, h * 2, GameOverLetterAnimFrames[frame].alpha,
                                    GameOverLetterAnimFrames[frame].refraction);
    }
    Setup2DUIRendering();
    if (WeatherOrRaceIndex + 1 < NumCoursesForMode) {
        digit[1] = '\0';
        SetFont(4);
        sprintf(str, "%.2d", ChampionshipQualifyingPoints[CourseDifficulty][WeatherOrRaceIndex]);
        if (str[0] != '0') {
            digit[0] = str[0];
            DrawText(GameOverDigitPos[0].tensX, GameOverDigitPos[0].y, 0xFFFFFFFF, digit);
        }
        digit[0] = str[1];
        DrawText(GameOverDigitPos[0].unitsX, GameOverDigitPos[0].y, 0xFFFFFFFF, digit);
        sprintf(str, "%.2d", ChampionshipScore[0]);
        if (str[0] != '0') {
            digit[0] = str[0];
            DrawText(GameOverDigitPos[1].tensX, GameOverDigitPos[1].y, 0xFFFFFFFF, digit);
        }
        digit[0] = str[1];
        DrawText(GameOverDigitPos[1].unitsX, GameOverDigitPos[1].y, 0xFFFFFFFF, digit);
    }
}

void FormatAndDrawRaceTime(s16 x, s16 y, s32 timeMs, u32 rgba, s32 rightAligned) {
    s32 minutes;
    s32 seconds;
    s32 ms;
    char str[9];

    if (timeMs < 0) {
        timeMs = 0;
    }
    if (timeMs > 599999) {
        timeMs = 599999;
    }
    if (timeMs == 599999 || timeMs == 0) {
        str[0] = '-';
        str[1] = '\'';
        str[2] = '-';
        str[3] = '-';
        str[4] = '"';
        str[5] = '-';
        str[6] = '-';
        str[7] = '-';
        str[8] = '\0';
    } else {
        minutes = timeMs / 1000 / 60;
        seconds = timeMs / 1000 % 60;
        ms = timeMs % 1000;
        str[0] = minutes + '0';
        str[1] = '\'';
        str[2] = seconds / 10 + '0';
        str[3] = seconds % 10 + '0';
        str[4] = '"';
        str[5] = ms / 100 + '0';
        if (timeMs == 0) {
            str[6] = str[7] = '0';
        } else if (timeMs == 599999) {
            str[6] = str[7] = '9';
        } else {
            str[6] = ms % 100 / 10 + '0';
            str[7] = ms % 10 + '0';
        }
        str[8] = '\0';
    }
    if (rightAligned == 0) {
        DrawText(x, y, rgba, str);
    } else {
        DrawTextRightAligned(x, y, rgba, str);
    }
}

void SortIntsDescending(s32* values, s32 count) {
    s32 i;
    s32 j;
    s32 tmp;

    for (i = 0; i < count; i++) {
        for (j = i + 1; j < count; j++) {
            if (values[i] < values[j]) {
                tmp = values[i];
                values[i] = values[j];
                values[j] = tmp;
            }
        }
    }
}

void SaveNewBestTimesToCard(void) {
    if (NewBestTimeFlag) {
        switch (GameKind.difficulty) {
        case 0:
            getCardData(BestTimeRecordsNormal, 0x5D6, sizeof(BestTimeRecordsNormal));
            BestTimeRecordsNormal[CourseId][NewBestTimeRank].name[0] = PlayerInitials[0];
            BestTimeRecordsNormal[CourseId][NewBestTimeRank].name[1] = PlayerInitials[1];
            BestTimeRecordsNormal[CourseId][NewBestTimeRank].name[2] = PlayerInitials[2];
            setCardData(BestTimeRecordsNormal, 0x5D6, sizeof(BestTimeRecordsNormal));
            break;
        case 1:
            getCardData(BestTimeRecordsHard, 0x856, sizeof(BestTimeRecordsHard));
            BestTimeRecordsHard[CourseId][NewBestTimeRank].name[0] = PlayerInitials[0];
            BestTimeRecordsHard[CourseId][NewBestTimeRank].name[1] = PlayerInitials[1];
            BestTimeRecordsHard[CourseId][NewBestTimeRank].name[2] = PlayerInitials[2];
            setCardData(BestTimeRecordsHard, 0x856, sizeof(BestTimeRecordsHard));
            break;
        case 2:
            getCardData(BestTimeRecordsExpert, 0xAD6, sizeof(BestTimeRecordsExpert));
            BestTimeRecordsExpert[CourseId][NewBestTimeRank].name[0] = PlayerInitials[0];
            BestTimeRecordsExpert[CourseId][NewBestTimeRank].name[1] = PlayerInitials[1];
            BestTimeRecordsExpert[CourseId][NewBestTimeRank].name[2] = PlayerInitials[2];
            setCardData(BestTimeRecordsExpert, 0xAD6, sizeof(BestTimeRecordsExpert));
            break;
        }
    }
    if (NewBestLapFlag) {
        switch (GameKind.difficulty) {
        case 0:
            getCardData(BestLapRecordsNormal, 0x7B6, sizeof(BestLapRecordsNormal));
            BestLapRecordsNormal[CourseId].name[0] = PlayerInitials[0];
            BestLapRecordsNormal[CourseId].name[1] = PlayerInitials[1];
            BestLapRecordsNormal[CourseId].name[2] = PlayerInitials[2];
            setCardData(BestLapRecordsNormal, 0x7B6, sizeof(BestLapRecordsNormal));
            break;
        case 1:
            getCardData(BestLapRecordsHard, 0xA36, sizeof(BestLapRecordsHard));
            BestLapRecordsHard[CourseId].name[0] = PlayerInitials[0];
            BestLapRecordsHard[CourseId].name[1] = PlayerInitials[1];
            BestLapRecordsHard[CourseId].name[2] = PlayerInitials[2];
            setCardData(BestLapRecordsHard, 0xA36, sizeof(BestLapRecordsHard));
            break;
        case 2:
            getCardData(BestLapRecordsExpert, 0xCB6, sizeof(BestLapRecordsExpert));
            BestLapRecordsExpert[CourseId].name[0] = PlayerInitials[0];
            BestLapRecordsExpert[CourseId].name[1] = PlayerInitials[1];
            BestLapRecordsExpert[CourseId].name[2] = PlayerInitials[2];
            setCardData(BestLapRecordsExpert, 0xCB6, sizeof(BestLapRecordsExpert));
            break;
        }
    }
}

void SaveStuntRecordNameToCard(void) {
    if (NewStuntRecordRank >= 0) {
        switch (GameKind.difficulty) {
        case 0:
            getCardData(StuntRecordsNormal, 0x36, sizeof(StuntRecordsNormal));
            StuntRecordsNormal[CourseId][NewStuntRecordRank].name[0] = PlayerInitials[0];
            StuntRecordsNormal[CourseId][NewStuntRecordRank].name[1] = PlayerInitials[1];
            StuntRecordsNormal[CourseId][NewStuntRecordRank].name[2] = PlayerInitials[2];
            setCardData(StuntRecordsNormal, 0x36, sizeof(StuntRecordsNormal));
            break;
        case 1:
            getCardData(StuntRecordsHard, 0x216, sizeof(StuntRecordsHard));
            StuntRecordsHard[CourseId][NewStuntRecordRank].name[0] = PlayerInitials[0];
            StuntRecordsHard[CourseId][NewStuntRecordRank].name[1] = PlayerInitials[1];
            StuntRecordsHard[CourseId][NewStuntRecordRank].name[2] = PlayerInitials[2];
            setCardData(StuntRecordsHard, 0x216, sizeof(StuntRecordsHard));
            break;
        case 2:
            getCardData(StuntRecordsExpert, 0x3F6, sizeof(StuntRecordsExpert));
            StuntRecordsExpert[CourseId][NewStuntRecordRank].name[0] = PlayerInitials[0];
            StuntRecordsExpert[CourseId][NewStuntRecordRank].name[1] = PlayerInitials[1];
            StuntRecordsExpert[CourseId][NewStuntRecordRank].name[2] = PlayerInitials[2];
            setCardData(StuntRecordsExpert, 0x3F6, sizeof(StuntRecordsExpert));
            break;
        }
    }
}

void DrawLine2D(s16 x0, s16 y0, s16 x1, s16 y1, u8 width, GXColor color) {
    GXSetTevOp(GX_TEVSTAGE0, GX_PASSCLR);
    GXSetLineWidth(width, GX_TO_ONE);
    GXBegin(GX_LINES, GX_VTXFMT0, 2);
    GXPosition2s16(x0, y0);
    GXColor4u8(color.r, color.g, color.b, color.a);
    GXTexCoord2u8(0, 0);
    GXPosition2s16(x1, y1);
    GXColor4u8(color.r, color.g, color.b, color.a);
    GXTexCoord2u8(0, 0);
    GXEnd();
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
    GXSetLineWidth(6, GX_TO_ONE);
}
