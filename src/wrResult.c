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
extern s16 lbl_806915F0;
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
extern s32 lbl_80690650;
extern s32 lbl_8069135C;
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
extern Mtx lbl_80658BD0;
extern s16 IsStuntMode;
extern s32 lbl_8016DD08[];
extern s16 SaveConfirmPopupAnswer[4];
extern s32 StuntModeScorePlayer1[];
extern s32 StuntModeRingScorePlayer1[];
extern s32 StuntModeStuntScorePlayer1[];
extern s32 StuntModeTimeScorePlayer1[];

// .sdata
char PlayerInitials[4] = "   "; // the initials of the player
static GXColor lbl_80690C4C = { 0x50, 0x50, 0x50, 0xFF };
static GXColor lbl_80690C50 = { 0xFF, 0xC8, 0x00, 0xFF };
static GXColor lbl_80690C54 = { 0x9A, 0x9A, 0x9A, 0xFF };
static GXColor lbl_80690C58 = { 0xFF, 0xFF, 0xFF, 0xFF };
static GXColor lbl_80690C5C = { 0xAD, 0xFF, 0x55, 0xFF };
static GXColor lbl_80690C60 = { 0xFF, 0xFF, 0xFF, 0xFF };
static GXColor lbl_80690C64 = { 0xFF, 0xE4, 0x00, 0xFF };
static GXColor lbl_80690C68 = { 0x9A, 0x9A, 0x9A, 0xFF };
static GXColor lbl_80690C6C = { 0xFF, 0xFF, 0xFF, 0xFF };

// .bss
static GXTexObj ResultTexObjs[121];
static s32 lbl_80659D58[8];
static s32 lbl_80659D78[4][4];
static s32 ResultFadeAlpha[8];
static s32 lbl_80659DD8[8];
static s32 lbl_80659DF8[8];
static s32 GameOverLetterFrames[8];
s32 CurChampionshipPlaceByRacer[8];

// .sbss
static TEXPalettePtr ResultTexPalette;
static SpriteDrawEntry* ResultSpriteTable;
static s32 lbl_80691CC0;
static s32 ResultScreenType;
static s32 lbl_80691CC8;
static s8 lbl_80691CCC;
static u8 lbl_80691CCD;
static s32 lbl_80691CD0;
static GXColor lbl_80691CD4;
static f32 lbl_80691CD8;
static f32 lbl_80691CDC;
static s32 lbl_80691CE0;
static s32 lbl_80691CE4;
static s32 lbl_80691CE8;
static s32 GameOverFrameCounter;
static s32 ResultShownQualifyingPoints;
static s32 lbl_80691CF4;
static s32 NextResultScreenType;
static s32 ResultInputDelayFrames;
static s32 lbl_80691D00;
static GXColor lbl_80691D04;
static s16 lbl_80691D08;
static s32 lbl_80691D0C;
static s32 lbl_80691D10;
static GXColor lbl_80691D14;
static s32 lbl_80691D18;
static s32 lbl_80691D1C;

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
    if (lbl_80691D0C) {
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
    lbl_80690650 = 1;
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
    lbl_80691D08 = 0;
    lbl_80691D0C = 0;
    if (GameKind_80690fe6 == 0 && RaceContexts[0].retireStatus) {
        anyFinished = 0;
        for (i = 0; i < NumCharactersInRace; i++) {
            if (RaceContexts[i].raceFinished) {
                anyFinished = 1;
            }
        }
        if (!anyFinished) {
            player = lbl_8069135C;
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
    lbl_80691CCD = 0;
    lbl_80691CC8 = WeatherOrRaceIndex;
    if (GameKind_80690fe6 == 0 || GameKind_80690fe6 == 1) {
        ResultScreenType = 0;
        lbl_80691CC0 = 0;
        RaceResultsScreenInit();
    } else if (GameKind_80690fe6 == 2) {
        ResultScreenType = 3;
        lbl_80691CC0 = 3;
        StuntResultsScreenInit();
    } else if (GameKind_80690fe6 == 3) {
        ResultScreenType = 7;
        lbl_80691CC0 = 7;
        MultiplayerResultsScreenInit();
    }
    SetFont(8);
    ScreenTransitionFlags = 0x80000001;
    lbl_80691CCC = -1;
    if (GameKind_80690fe6 == 0) {
        if (lbl_80691CC8 < NumChampionshipRaces - 1) {
            if (lbl_80691CC8 == NumChampionshipRaces - 2) {
                lbl_80691CCC = 3;
            } else {
                lbl_80691CCC = 0;
            }
        } else {
            switch (GameKind.difficulty) {
            case 0:
            default:
                lbl_80691CCC = 5;
                break;
            case 1:
                lbl_80691CCC = 7;
                break;
            case 2:
                lbl_80691CCC = 9;
                break;
            }
        }
        if (lbl_80691CCD == 0) {
            if (lbl_80691CCC != 2) {
                lbl_80691CCC++;
            } else {
                lbl_80691CCC = 12;
            }
        }
        if (lbl_80691CCC == 9 && ChampionshipStandings[GameKind.difficulty][0] <= 2) {
            lbl_80691CCC += ChampionshipStandings[GameKind.difficulty][0];
        }
        if (lbl_80691CCC == 0 && RaceContexts[0].rank >= 4) {
            lbl_80691CCC = 2;
        }
    } else if (GameKind.kind == 1) {
        if (NewBestTimeFlag && RaceContexts[0].raceFinished) {
            lbl_80691CCC = 28;
        }
    } else if (GameKind.kind == 2 && lbl_806915F0 >= 0 && RaceContexts[0].raceFinished) {
        lbl_80691CCC = 17;
    }
    LoadSoundStateStack(4, ((lbl_80691CCD != 1) << 16) | RaceContexts[0].rank);
    ResetSoundQueue();
    if (GameKind_80690fe6 == 0) {
        if (lbl_80691CCC > -1 && lbl_80691CCD == 0) {
            QueueVoiceSfx(15, lbl_80691CCC, 0xFFFF, 0, 0, 4);
            lbl_80691CCC = -1;
        }
    } else if (lbl_80691CCC != -1) {
        QueueVoiceSfx(lbl_80691CCC, 0, 0xFFFF, 0, 0, 4);
    }
    for (sprite = lbl_803324BC; sprite->x != -1 && sprite->y != -1; sprite++) {
        sprite->flags = SPRITE_HIDDEN;
        sprite->color.a = 0xFF;
    }
    switch (GameKind_80690fe6) {
    case 0:
        lbl_803324BC[0].flags = 0;
        if (CourseDifficulty == 0 && CourseId == 0) {
            lbl_803324BC[7].flags = 0;
        } else {
            lbl_803324BC[4 + CourseDifficulty].flags = 0;
        }
        lbl_80691D14 = lbl_803324A8[0];
        break;
    case 1:
        lbl_803324BC[1].flags = 0;
        lbl_803324BC[4 + CourseDifficulty].flags = 0;
        lbl_80691D14 = lbl_803324A8[1];
        break;
    case 2:
        if (CourseId != 0) {
            lbl_803324BC[2].flags = 0;
            lbl_803324BC[4 + CourseDifficulty].flags = 0;
            lbl_80691D14 = lbl_803324A8[2];
        } else {
            lbl_80691D14 = lbl_803324A8[3];
        }
        break;
    case 3:
        lbl_803324BC[3].flags = 0;
        if (GameKind.unk10 == 1) {
            lbl_803324BC[9].flags = 0;
        } else {
            lbl_803324BC[4 + CourseDifficulty].flags = 0;
        }
        lbl_80691D14 = lbl_803324A8[4];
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
    if (lbl_80691CC0 != ResultScreenType) {
        lbl_80691CC0 = ResultScreenType;
        switch (ResultScreenType) {
        case 1:
            ChampionshipRaceResultsInit();
            break;
        case 2:
            if (lbl_80691CCC > -1) {
                QueueVoiceSfx(15, lbl_80691CCC, 0xFFFF, 45, 0, 4);
            }
            ChampionshipStandingsInit();
            break;
        case 5:
            SaveConfirmPopupInit_800d97e8(RaceContexts[0].curTotalTimeMs < LoadedGhostTotalTimeMs);
            break;
        case 8:
            NewRecordScreenInit();
            lbl_803324BC[8].flags = SPRITE_HIDDEN;
            break;
        case 6:
            PlaySfx(0xCD, 0x7F, 0x40);
            GameOverScreenInit();
            break;
        case 4:
            lbl_803324BC[8].flags = 0;
            lbl_803324BC[8].color.a = 0;
            lbl_80691D18 = 0;
            lbl_80691D1C = 16;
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
            lbl_803324BC[8].flags = SPRITE_HIDDEN;
            GenerateResultPasswordCode();
            PrepareEndOfChallengeStrings();
            ResultFadeAlpha[0] = 0;
            break;
        }
    }
    switch (lbl_80691CC0) {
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
        if (lbl_80691D1C > 0) {
            if (lbl_80691D18 + lbl_80691D1C < 255) {
                lbl_80691D18 += lbl_80691D1C;
            } else {
                lbl_80691D18 = 255;
            }
        } else if (lbl_80691D18 + lbl_80691D1C > 0) {
            lbl_80691D18 += lbl_80691D1C;
        } else {
            lbl_80691D18 = 0;
            ResultScreenType = 9;
        }
        lbl_803324BC[8].color.a = lbl_80691D18;
        NameEntryUpdate();
        if (NameEntryActive == 0 && lbl_80691D1C >= 0) {
            lbl_80691D1C = -16;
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
            } else if (lbl_80691D08) {
                if (lbl_80691CC8 + 1 >= NumCoursesForMode) {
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
            if (lbl_80691CC8 + 1 >= NumCoursesForMode) {
                FadeOutMusic(15);
                GameStateAfterTransition = 10;
                ScreenTransitionFlags = 0x40000000;
                TransitionStateMaybe = 12;
                WeatherOrRaceIndex = 0;
            } else {
                if (NextResultScreenType != 6) {
                    NextResultScreenType = 6;
                    ResultFadeAlpha[0] = 255;
                    lbl_80691D0C = 1;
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
    if (lbl_80691CC0 != 6) {
        DrawResultColorRect(0, 0, 640, 87, lbl_80691D14);
    } else if (CourseId != 0) {
        DrawResultColorRect(0, 370, 640, 480, lbl_80691D14);
    }
    Setup2DUIRendering();
    if (lbl_80691CC0 != 6) {
        for (i = 0; lbl_803324BC[i].x != -1 && lbl_803324BC[i].y != -1; i++) {
            if (lbl_80691D0C) {
                lbl_803324BC[i].color.a = ResultFadeAlpha[0];
            }
            DrawTexturedQuad(&lbl_803324BC[i]);
        }
    }
    switch (lbl_80691CC0) {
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
void RaceResultsScreenInit(void) {
    s32 i;
    s32 bestLap;
    s32 points;
    s32 careerPoints;
    s32 totalTimeMs;

    points = 0;
    ResultSpriteTable = lbl_80332804;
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
        lbl_80691CE8 = RaceContexts[0].lapTimes[0];
        if (lbl_80691CE8 > RaceContexts[0].lapTimes[1]) {
            lbl_80691CE8 = RaceContexts[0].lapTimes[1];
            bestLap = 1;
        }
        if (lbl_80691CE8 > RaceContexts[0].lapTimes[2]) {
            lbl_80691CE8 = RaceContexts[0].lapTimes[2];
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
            ResultSpriteTable[57].x = lbl_8033520C[5 + RaceContexts[0].currentLap].x;
            ResultSpriteTable[57].y = lbl_8033520C[5 + RaceContexts[0].currentLap].y;
        } else {
            ResultSpriteTable[57].x = lbl_8033520C[6].x;
            ResultSpriteTable[57].y = lbl_8033520C[6].y;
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
        if (lbl_80691CC8 < NumChampionshipRaces - 1) {
            if (ChampionshipScore[0] + points >= ChampionshipQualifyingPoints[CourseDifficulty][lbl_80691CC8]) {
                lbl_80691CCD = 1;
            }
        } else if (ChampionshipWon == 1) {
            lbl_80691CCD = 1;
        }
    }
    if (NewBestTimeFlag && RaceContexts[0].raceFinished) {
        ResultSpriteTable[43].flags = 0;
    }
    lbl_80690C6C = lbl_80690C4C;
    lbl_80691CD8 = 0.0f;
    lbl_80691CDC = 1.0f / 16;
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
    t = 1.0f - lbl_80691CD8;
    lbl_80690C6C.r = lbl_80690C4C.r * t + lbl_80690C50.r * lbl_80691CD8;
    lbl_80690C6C.g = lbl_80690C4C.g * t + lbl_80690C50.g * lbl_80691CD8;
    lbl_80690C6C.b = lbl_80690C4C.b * t + lbl_80690C50.b * lbl_80691CD8;
    lbl_80691CD8 += lbl_80691CDC;
    if (lbl_80691CD8 >= 1.0f || lbl_80691CD8 <= 0.0f) {
        lbl_80691CDC = -lbl_80691CDC;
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
    ResultSpriteTable[57].color = lbl_80690C6C;
}

void DrawRaceResultsScreen(void) {
    u8 _[0x110];
    TimeRecord bestTime;
    TimeRecord bestLap;
    u32 dimColor;
    u32 white;
    u32 highlightColor;
    u32 color;
    s32 i;

    if (ResultFadeAlpha[0] < 0) {
        white = 0xFFFFFFFF;
        dimColor = (lbl_80690C60.r << 24) | (lbl_80690C60.g << 16) | (lbl_80690C60.b << 8) | lbl_80690C60.a;
        highlightColor = (lbl_80690C6C.r << 24) | (lbl_80690C6C.g << 16) | (lbl_80690C6C.b << 8) | 0xFF;
    } else {
        dimColor = (lbl_80690C60.r << 24) | (lbl_80690C60.g << 16) | (lbl_80690C60.b << 8) | ResultFadeAlpha[0];
        highlightColor = (lbl_80690C6C.r << 24) | (lbl_80690C6C.g << 16) | (lbl_80690C6C.b << 8) | ResultFadeAlpha[0];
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
            FormatAndDrawRaceTime(lbl_8033520C[i].x, lbl_8033520C[i].y, RaceContexts[0].lapTimes[i], color, 1);
        }
    }
    if (RaceContexts[0].raceFinished) {
        color = highlightColor;
    } else {
        color = dimColor;
    }
    FormatAndDrawRaceTime(lbl_8033520C[3].x, lbl_8033520C[3].y, RaceContexts[0].curTotalTimeMs, color, 1);
    if (CourseId != 0 || GameKind_80690fe6 != 0) {
        if (CourseDifficulty == 0) {
            bestTime = BestTimeRecordsNormal[CourseId][0];
        } else if (CourseDifficulty == 1) {
            bestTime = BestTimeRecordsHard[CourseId][0];
        } else {
            bestTime = BestTimeRecordsExpert[CourseId][0];
        }
        FormatAndDrawRaceTime(lbl_8033520C[5].x, lbl_8033520C[5].y, bestTime.timeMs, white, 0);
        if (CourseDifficulty == 0) {
            bestLap = BestLapRecordsNormal[CourseId];
        } else if (CourseDifficulty == 1) {
            bestLap = BestLapRecordsHard[CourseId];
        } else {
            bestLap = BestLapRecordsExpert[CourseId];
        }
        FormatAndDrawRaceTime(lbl_8033520C[4].x, lbl_8033520C[4].y, bestLap.timeMs, white, 0);
    }
    if (lbl_80691CC0 == 5) {
        SaveConfirmPopupDraw(2);
    }
}

void ChampionshipRaceResultsInit(void) {
    u8 _[8];
    GXColor white = { 0xFF, 0xFF, 0xFF, 0xFF };
    s32 i;
    SpriteDrawEntry* sprite;

    lbl_80690C6C = lbl_80690C4C;
    lbl_80691CD4 = lbl_80690C54;
    lbl_80691CD8 = 0.0f;
    lbl_80691CDC = 1.0f / 16;
    lbl_80691CF4 = -1;
    lbl_80691D00 = 0;
    lbl_80691D18 = 0;
    lbl_80691D1C = 16;
    PlaySfx(0x28, 0x7F, 0xFF);
    ResultSpriteTable = lbl_80333204;
    lbl_80691CE4 = 60;
    ResultInputDelayFrames = 90;
    for (i = 0; i < NumCharactersInRace; i++) {
        if (i == 0) {
            if (RaceContexts[0].raceFinished) {
                lbl_80659DD8[i] = ChampionshipPointsPerRank[RaceContexts[i].rank];
            } else {
                lbl_80659DD8[i] = 0;
            }
        } else {
            lbl_80659DD8[i] = ChampionshipPointsPerRank[RaceContexts[i].rank];
        }
    }
    for (i = 0; i < NumCharactersInRace; i++) {
        ResultSpriteTable[8 + i].color = white;
        ResultSpriteTable[16 + i].color = white;
        ResultSpriteTable[i].color = white;
    }
    for (i = 0; i < NumCharactersInRace; i++) {
        ResultSpriteTable[JetSkis[i].character].x = lbl_8033511C[RaceContexts[i].rank].x;
        ResultSpriteTable[JetSkis[i].character].y = lbl_8033511C[RaceContexts[i].rank].y;
    }
    for (i = 0; i < NumCharactersInRace; i++) {
        ResultFadeAlpha[i] = -1;
    }
    for (sprite = lbl_80332674; sprite->x != -1 && sprite->y != -1; sprite++) {
        sprite->flags = SPRITE_HIDDEN;
    }
    if (ChampionshipWon == 0) {
        lbl_80332674[0].flags = 0;
        lbl_80332674[1 + WeatherOrRaceIndex].flags = 0;
        lbl_80332674[1 + WeatherOrRaceIndex].color = lbl_80690C64;
        lbl_80332674[8].flags = 0;
        ResultShownQualifyingPoints = ChampionshipQualifyingPoints[CourseDifficulty][WeatherOrRaceIndex];
    }
}

void ChampionshipStandingsInit(void) {
    GXColor white = { 0xFF, 0xFF, 0xFF, 0xFF };
    s32 i;
    s32 j;
    SpriteDrawEntry* sprite;

    PAD_STACK(0x24);
    lbl_80690C6C = lbl_80690C4C;
    lbl_80691CD4 = lbl_80690C54;
    lbl_80691CD8 = 0.0f;
    lbl_80691CDC = 1.0f / 16;
    lbl_80691CF4 = -1;
    lbl_80691D00 = 0;
    lbl_80691D04 = white;
    ResultFadeAlpha[0] = -1;
    lbl_80691D18 = 0;
    lbl_80691D1C = 16;
    PlaySfx(0xD7, 0x7F, 0xFF);
    ResultSpriteTable = lbl_80333614;
    ResultInputDelayFrames = 90;
    for (i = 0; i < NumCharactersInRace; i++) {
        ResultSpriteTable[8 + i].color = white;
        ResultSpriteTable[16 + i].color = white;
    }
    memcpy(lbl_80659D58, ChampionshipScore, sizeof(lbl_80659D58));
    SortIntsDescending(lbl_80659D58, 8);
    for (i = 0; i < NumCharactersInRace; i++) {
        lbl_80659DF8[i] = 0;
        for (j = 0; j < NumCharactersInRace; j++) {
            if (i != j) {
                if (ChampionshipScore[i] < ChampionshipScore[j]) {
                    lbl_80659DF8[i]++;
                } else if (ChampionshipScore[i] == ChampionshipScore[j] && RaceContexts[i].rank > RaceContexts[j].rank) {
                    lbl_80659DF8[i]++;
                }
            }
        }
    }
    for (i = 0; i < NumCharactersInRace; i++) {
        ResultSpriteTable[JetSkis[i].character].x = lbl_8033511C[lbl_80659DF8[i]].x;
        ResultSpriteTable[JetSkis[i].character].y = lbl_8033511C[lbl_80659DF8[i]].y;
        ResultSpriteTable[JetSkis[i].character].color = white;
        CurChampionshipPlaceByRacer[i] = lbl_80659DF8[i];
    }
    lbl_80691CE0 = lbl_80659DF8[0];
    for (sprite = lbl_80332674; sprite->x != -1 && sprite->y != -1; sprite++) {
        sprite->flags = SPRITE_HIDDEN;
    }
    if (ChampionshipWon == 0) {
        lbl_80332674[0].flags = 0;
        lbl_80332674[8].flags = 0;
        if (WeatherOrRaceIndex + 1 < NumCoursesForMode) {
            lbl_80332674[2 + WeatherOrRaceIndex].flags = 0;
            lbl_80332674[2 + WeatherOrRaceIndex].color = lbl_80690C64;
        } else {
            lbl_80332674[7].flags = 0;
            lbl_80332674[7].color = lbl_80690C64;
        }
        ResultShownQualifyingPoints = ChampionshipQualifyingPoints[CourseDifficulty][WeatherOrRaceIndex + 1];
    }
}

void ChampionshipResultsUpdate(void) {
    s32 i;
    f32 t;

    PAD_STACK(8);
    if ((ButtonDownBitfield[0] & PAD_BUTTON_A) && ResultFadeAlpha[0] == -1 && ResultInputDelayFrames == 0) {
        if (lbl_80691CC0 == 1) {
            if (lbl_80691CCD) {
                PlaySfx(0x29, 0x7F, 0xFF);
            } else {
                PlaySfx(0x2A, 0x7F, 0xFF);
            }
            for (i = 0; i < NumCharactersInRace; i++) {
                ResultFadeAlpha[i] = (7 - i) * 64 + 255;
            }
            for (i = 0; i < NumCharactersInRace; i++) {
                ChampionshipScore[i] += lbl_80659DD8[i];
                lbl_80659DD8[i] = 0;
            }
        } else if (lbl_80691CC0 == 2) {
            if (ChampionshipWon == 1 || WeatherOrRaceIndex + 1 >= NumCoursesForMode) {
                if (PasswordAcceptedOrDolphinMode) {
                    if (!(ScreenTransitionFlags & 0x40000000)) {
                        PlaySfx(0x18, 0x7F, 0x40);
                    }
                    if (ChampionshipWon) {
                        NextResultScreenType = 4;
                        ResultFadeAlpha[0] = 255;
                        lbl_80691D1C = -16;
                    } else {
                        NextResultScreenType = 10;
                        ResultFadeAlpha[0] = 255;
                        lbl_80691D1C = -16;
                    }
                } else {
                    if (!(ScreenTransitionFlags & 0x40000000)) {
                        if (IsCardSavingEnabled()) {
                            PlaySfx(0x18, 0x7F, 0x40);
                        } else {
                            PlaySfx(0xD8, 0x7F, 0x40);
                        }
                    }
                    lbl_80691D08 = 1;
                    NextResultScreenType = 9;
                    ResultFadeAlpha[0] = 255;
                    lbl_80691D1C = -16;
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
                    lbl_80691D08 = 1;
                    NextResultScreenType = 9;
                    ResultFadeAlpha[0] = 255;
                    lbl_80691D1C = -16;
                    lbl_80691D0C = PasswordAcceptedOrDolphinMode ? 0 : 1;
                }
            }
        }
    }
    t = 1.0f - lbl_80691CD8;
    lbl_80690C6C.r = lbl_80690C4C.r * t + lbl_80690C50.r * lbl_80691CD8;
    lbl_80690C6C.g = lbl_80690C4C.g * t + lbl_80690C50.g * lbl_80691CD8;
    lbl_80690C6C.b = lbl_80690C4C.b * t + lbl_80690C50.b * lbl_80691CD8;
    lbl_80691CD4.r = lbl_80690C54.r * t + lbl_80690C58.r * lbl_80691CD8;
    lbl_80691CD4.g = lbl_80690C54.g * t + lbl_80690C58.g * lbl_80691CD8;
    lbl_80691CD4.b = lbl_80690C54.b * t + lbl_80690C58.b * lbl_80691CD8;
    lbl_80691CD8 += lbl_80691CDC;
    if (lbl_80691CD8 >= 1.0f || lbl_80691CD8 <= 0.0f) {
        lbl_80691CDC = -lbl_80691CDC;
    }
    if (lbl_80691CC0 == 1) {
        ResultSpriteTable[8 + RaceContexts[0].rank].color = lbl_80690C6C;
        ResultSpriteTable[16 + RaceContexts[0].rank].color = lbl_80690C6C;
        ResultSpriteTable[JetSkis[0].character].color = lbl_80691CD4;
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
        if (lbl_80691CE4 == 0) {
            for (i = 0; i < NumCharactersInRace; i++) {
                if (lbl_80659DD8[i] > 0 && (GameStateFrameCounter & 1)) {
                    if (RaceContexts[i].rank == 0) {
                        PlaySfx(0xAE, 0x7F, 0x40);
                    }
                    ChampionshipScore[i]++;
                    lbl_80659DD8[i]--;
                }
            }
        } else {
            lbl_80691CE4--;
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
        if (lbl_80691CF4 >= lbl_80335254[7] + 18) {
            if (lbl_80691D04.r - 8 > lbl_80690C68.r) {
                lbl_80691D04.r -= 8;
                lbl_80691D04.g -= 8;
                lbl_80691D04.b -= 8;
            } else {
                lbl_80691D04 = lbl_80690C68;
            }
        }
    }
    lbl_80691CF4++;
    if (lbl_80691CF4 >= lbl_80335254[3] + 18) {
        if (lbl_80691D00 + 16 < 255) {
            lbl_80691D00 += 16;
        } else {
            lbl_80691D00 = 255;
        }
    }
    if (lbl_80691D1C > 0) {
        if (lbl_80691D18 + lbl_80691D1C < 255) {
            lbl_80691D18 += lbl_80691D1C;
        } else {
            lbl_80691D18 = 255;
        }
    } else if (lbl_80691D18 + lbl_80691D1C > 0) {
        lbl_80691D18 += lbl_80691D1C;
    } else {
        lbl_80691D18 = 0;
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
    u8 _[4];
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
    highlightColor = (lbl_80690C6C.r << 24) | (lbl_80690C6C.g << 16) | (lbl_80690C6C.b << 8) | 0xFF;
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
        frame = lbl_80691CF4 - lbl_80335254[RaceContexts[i].rank];
        if (frame < 0) {
            offset = lbl_80335230[0];
        } else if (frame >= 18) {
            offset = lbl_80335230[17];
        } else {
            offset = lbl_80335230[frame];
        }
        MTXTrans(trans, offset, 0.0f, 0.0f);
        PSMTXConcat(lbl_80658BD0, trans, mtx);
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
            DrawText(lbl_8033513C[rank].tensX, lbl_8033513C[rank].y, color, digit);
        }
        digit[0] = str[1];
        DrawText(lbl_8033513C[rank].unitsX, lbl_8033513C[rank].y, color, digit);
        SetFont(4);
        sprintf(str, "+");
        DrawText(lbl_8033519C[rank].x, lbl_8033519C[rank].y, color, str);
        sprintf(str, "%.2d", lbl_80659DD8[i]);
        if (str[0] != '0') {
            digit[0] = str[0];
            DrawText(lbl_8033516C[rank].tensX, lbl_8033516C[rank].y, color, digit);
        }
        digit[0] = str[1];
        DrawText(lbl_8033516C[rank].unitsX, lbl_8033516C[rank].y, color, digit);
    }
    Setup2DUIRendering();
    if (ResultFadeAlpha[0] >= 0 && ResultFadeAlpha[0] <= 255) {
        ResultSpriteTable[24].color.a = ResultFadeAlpha[0];
    } else {
        ResultSpriteTable[24].color.a = lbl_80691D18;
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
        highlightColor = (lbl_80690C6C.r << 24) | (lbl_80690C6C.g << 16) | (lbl_80690C6C.b << 8) | 0xFF;
        grayColor = (lbl_80691D04.r << 24) | (lbl_80691D04.g << 16) | (lbl_80691D04.b << 8) | lbl_80691D04.a;
    } else {
        highlightColor = (lbl_80690C6C.r << 24) | (lbl_80690C6C.g << 16) | (lbl_80690C6C.b << 8) | ResultFadeAlpha[0];
        whiteColor = 0xFFFFFF00 | ResultFadeAlpha[0];
        grayColor = (lbl_80691D04.r << 24) | (lbl_80691D04.g << 16) | (lbl_80691D04.b << 8) | ResultFadeAlpha[0];
    }
    for (i = 0; i < NumCharactersInRace; i++) {
        if (lbl_80691CF4 <= lbl_80335254[lbl_80659DF8[i]]) {
            offset = lbl_80335230[0];
        } else {
            frame = lbl_80691CF4 - lbl_80335254[lbl_80659DF8[i]];
            if (frame >= 18) {
                frame = 17;
            }
            offset = lbl_80335230[frame];
            if (frame < 17) {
                SetupWaveBGPerspective();
                WaveBG_AddRippleRect(offset + ResultSpriteTable[JetSkis[i].character].x,
                                     ResultSpriteTable[JetSkis[i].character].y, lbl_80335230[frame - 1] - offset,
                                     38, 100);
                Setup2DUIRendering();
            }
        }
        if (i == 0) {
            color = lbl_80691CD4;
        } else if (CurChampionshipPlaceByRacer[i] < 3) {
            color = white;
        } else {
            color = lbl_80691D04;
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
            ResultSpriteTable[index].color = lbl_80690C6C;
        } else {
            ResultSpriteTable[index].color = color;
        }
        ResultSpriteTable[index].x = offset + lbl_803351BC[lbl_80659DF8[i]].x;
        ResultSpriteTable[index].y = lbl_803351BC[lbl_80659DF8[i]].y;
        if (ResultFadeAlpha[0] >= 0) {
            ResultSpriteTable[index].color.a = ResultFadeAlpha[0];
        } else {
            ResultSpriteTable[index].color.a = 0xFF;
        }
        DrawTexturedQuad(&ResultSpriteTable[index]);
        index = lbl_80659DF8[i] + 16;
        if (i == 0) {
            ResultSpriteTable[index].color = lbl_80690C6C;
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
    ResultSpriteTable[24].color.a = lbl_80691D18;
    DrawTexturedQuad(&ResultSpriteTable[24]);
    SetFont(4);
    for (i = 0; i < NumCharactersInRace; i++) {
        if (lbl_80691CF4 < lbl_80335254[i]) {
            offset = lbl_80335230[0];
        } else {
            frame = lbl_80691CF4 - lbl_80335254[i];
            if (frame >= 18) {
                frame = 17;
            }
            offset = lbl_80335230[frame];
        }
        textColor = whiteColor;
        spriteColor = ResultSpriteTable[16 + i].color;
        if (spriteColor.r == lbl_80691D04.r && spriteColor.g == lbl_80691D04.g && spriteColor.b == lbl_80691D04.b) {
            textColor = grayColor;
        }
        if (i == lbl_80691CE0) {
            textColor = highlightColor;
        }
        sprintf(str, "%.2d", lbl_80659D58[i]);
        if (str[0] != '0') {
            digit[0] = str[0];
            DrawText(offset + lbl_803351DC[i].tensX, lbl_803351DC[i].y, textColor, digit);
        }
        digit[0] = str[1];
        DrawText(offset + lbl_803351DC[i].unitsX, lbl_803351DC[i].y, textColor, digit);
    }
    if (ChampionshipScore[0] >= ChampionshipQualifyingPoints[CourseDifficulty][lbl_80691CC8] &&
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
    for (sprite = lbl_80332674; sprite->x != -1 && sprite->y != -1; sprite++) {
        if (ResultFadeAlpha[0] >= 0 && ResultFadeAlpha[0] <= 255) {
            sprite->color.a = ResultFadeAlpha[0];
        } else {
            sprite->color.a = lbl_80691D00;
        }
        DrawTexturedQuad(sprite);
    }
    if (ChampionshipWon == 0) {
        SetFont(4);
        if (ResultFadeAlpha[0] >= 0 && ResultFadeAlpha[0] <= 255) {
            color = (lbl_80690C64.r << 24) | (lbl_80690C64.g << 16) | (lbl_80690C64.b << 8) | ResultFadeAlpha[0];
        } else {
            color = (lbl_80690C64.r << 24) | (lbl_80690C64.g << 16) | (lbl_80690C64.b << 8) | lbl_80691D00;
        }
        sprintf(str, "%.2d", ResultShownQualifyingPoints);
        if (str[0] != '0') {
            digit[0] = str[0];
            DrawText(lbl_803352E8[0].x, lbl_803352E8[0].y, color, digit);
            digit[0] = str[1];
            DrawText(lbl_803352E8[1].x, lbl_803352E8[1].y, color, digit);
        } else {
            digit[0] = str[1];
            DrawText(lbl_803352E8[2].x, lbl_803352E8[2].y, color, digit);
        }
    }
}

void StuntResultsScreenInit(void) {
    GXColor white = { 0xFF, 0xFF, 0xFF, 0xFF };
    s32 i;

    PAD_STACK(8);
    ResultSpriteTable = lbl_80332804;
    for (i = 0; ResultSpriteTable[i].x != -1 && ResultSpriteTable[i].y != -1; i++) {
        ResultSpriteTable[i].flags = SPRITE_HIDDEN;
        ResultSpriteTable[i].color.a = 0xFF;
    }
    if (RaceContexts[0].raceFinished) {
        lbl_80691CCD = 1;
    }
    ResultSpriteTable[49].flags = 0;
    ResultSpriteTable[0].flags = 0;
    ResultSpriteTable[1 + JetSkis[0].character].flags = 0;
    ResultSpriteTable[17 + CourseId].flags = 0;
    ResultSpriteTable[50].flags = 0;
    ResultSpriteTable[39].flags = 0;
    ResultSpriteTable[61].color = white;
    lbl_80659D78[0][0] = 0;
    ResultSpriteTable[58].flags = 0;
    lbl_80659D78[0][1] = 0;
    ResultSpriteTable[59].flags = 0;
    lbl_80659D78[0][2] = 0;
    ResultSpriteTable[60].flags = 0;
    lbl_80659D78[0][3] = 0;
    ResultSpriteTable[61].flags = 0;
    ResultFadeAlpha[0] = -1;
    if (RaceContexts[0].retireStatus) {
        PasswordScore = 0;
    } else {
        PasswordScore = StuntModeScorePlayer1[0];
    }
    lbl_80690C6C = lbl_80690C4C;
    lbl_80691CD8 = 0.0f;
    lbl_80691CDC = 1.0f / 16;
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
        if (lbl_80659D78[0][3] != StuntModeScorePlayer1[0]) {
            lbl_80659D78[0][0] = StuntModeRingScorePlayer1[0];
            lbl_80659D78[0][1] = StuntModeStuntScorePlayer1[0];
            lbl_80659D78[0][2] = StuntModeTimeScorePlayer1[0];
            lbl_80659D78[0][3] = StuntModeScorePlayer1[0];
            if (lbl_806915F0 >= 0 && RaceContexts[0].raceFinished && CourseId != 0) {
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
        } else if (lbl_806915F0 >= 0 && RaceContexts[0].raceFinished) {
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
        if (lbl_80659D78[0][0] != StuntModeRingScorePlayer1[0]) {
            lbl_80659D78[0][0] += 51;
            if (lbl_80659D78[0][0] > StuntModeRingScorePlayer1[0]) {
                lbl_80659D78[0][0] = StuntModeRingScorePlayer1[0];
            } else {
                PlaySfx(0xCA, 0x7F, 0x40);
            }
        } else if (lbl_80659D78[0][1] != StuntModeStuntScorePlayer1[0]) {
            lbl_80659D78[0][1] += 51;
            if (lbl_80659D78[0][1] > StuntModeStuntScorePlayer1[0]) {
                lbl_80659D78[0][1] = StuntModeStuntScorePlayer1[0];
            } else {
                PlaySfx(0xCA, 0x7F, 0x40);
            }
        } else if (lbl_80659D78[0][2] != StuntModeTimeScorePlayer1[0]) {
            lbl_80659D78[0][2] += 51;
            if (lbl_80659D78[0][2] > StuntModeTimeScorePlayer1[0]) {
                lbl_80659D78[0][2] = StuntModeTimeScorePlayer1[0];
            } else {
                PlaySfx(0xCA, 0x7F, 0x40);
            }
        }
        if (lbl_80659D78[0][3] != StuntModeScorePlayer1[0]) {
            lbl_80659D78[0][3] += 51;
            if (lbl_80659D78[0][3] >= StuntModeScorePlayer1[0]) {
                lbl_80659D78[0][3] = StuntModeScorePlayer1[0];
                if (lbl_806915F0 >= 0 && RaceContexts[0].raceFinished) {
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
    t = 1.0f - lbl_80691CD8;
    lbl_80690C6C.r = lbl_80690C4C.r * t + lbl_80690C50.r * lbl_80691CD8;
    lbl_80690C6C.g = lbl_80690C4C.g * t + lbl_80690C50.g * lbl_80691CD8;
    lbl_80690C6C.b = lbl_80690C4C.b * t + lbl_80690C50.b * lbl_80691CD8;
    lbl_80691CD8 += lbl_80691CDC;
    if (lbl_80691CD8 >= 1.0f || lbl_80691CD8 <= 0.0f) {
        lbl_80691CDC = -lbl_80691CDC;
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
        ResultSpriteTable[61].color = lbl_80690C6C;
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
        color = (lbl_80690C60.r << 24) | (lbl_80690C60.g << 16) | (lbl_80690C60.b << 8) | ResultFadeAlpha[0];
    } else {
        color = (lbl_80690C60.r << 24) | (lbl_80690C60.g << 16) | (lbl_80690C60.b << 8) | 0xFF;
    }
    if (RaceContexts[0].raceFinished) {
        sprintf(str, "%d", lbl_80659D78[0][0]);
    } else {
        sprintf(str, "0");
    }
    DrawTextRightAligned(lbl_80335420[0].x, lbl_80335420[0].y, color, str);
    if (RaceContexts[0].raceFinished) {
        sprintf(str, "%d", lbl_80659D78[0][1]);
    } else {
        sprintf(str, "0");
    }
    DrawTextRightAligned(lbl_80335420[1].x, lbl_80335420[1].y, color, str);
    if (RaceContexts[0].raceFinished) {
        sprintf(str, "%d", lbl_80659D78[0][2]);
    } else {
        sprintf(str, "0");
    }
    DrawTextRightAligned(lbl_80335420[2].x, lbl_80335420[2].y, color, str);
    if (ResultFadeAlpha[0] >= 0) {
        color = (lbl_80690C6C.r << 24) | (lbl_80690C6C.g << 16) | (lbl_80690C6C.b << 8) | ResultFadeAlpha[0];
    } else if (ResultSpriteTable[43].flags == 0) {
        color = (lbl_80690C6C.r << 24) | (lbl_80690C6C.g << 16) | (lbl_80690C6C.b << 8) | 0xFF;
    } else {
        color = (lbl_80690C60.r << 24) | (lbl_80690C60.g << 16) | (lbl_80690C60.b << 8) | 0xFF;
    }
    if (RaceContexts[0].raceFinished) {
        sprintf(str, "%d", lbl_80659D78[0][3]);
    } else {
        sprintf(str, "0");
    }
    DrawTextRightAligned(lbl_80335420[3].x, lbl_80335420[3].y, color, str);
}

void SaveGhostScreenUpdate(void) {
    SaveConfirmPopupUpdate();
    if (SaveConfirmPopupAnswer[0] == -1) {
        return;
    }
    if (SaveConfirmPopupAnswer[0] == 0 || SaveConfirmPopupAnswer[0] == 1) {
        lbl_80691CD0 = SaveConfirmPopupAnswer[0] ? 1 : 0;
        SaveConfirmPopupAnswer[0] = 2;
        GhostDataFinished = lbl_80691CD0 == 1;
        KeepRecordedGhostAsLoadedGhost();
        if (lbl_80691CD0 == 1) {
            SaveGhostToCard();
        }
        if (NewBestTimeFlag || NewBestLapFlag) {
            NextResultScreenType = 4;
            ResultFadeAlpha[0] = 255;
        } else if (lbl_80691CD0 == 1) {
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

    if (GameKind.unk10 != 1) {
        ResultSpriteTable = lbl_80333A24;
    } else {
        ResultSpriteTable = lbl_80333EFC;
    }
    for (i = 0; ResultSpriteTable[i].x != -1 && ResultSpriteTable[i].y != -1; i++) {
        ResultSpriteTable[i].flags = SPRITE_HIDDEN;
    }
    ResultSpriteTable[21].flags = 0;
    ResultSpriteTable[CourseId].flags = 0;
    if (GameKind.unk10 == 1) {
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
        if (GameKind.unk10 == 1) {
            ResultSpriteTable[22 + i].flags = 0;
            ResultSpriteTable[27 + i].flags = 0;
            if (RaceContexts[i].raceFinished) {
                ResultSpriteTable[17 + RaceContexts[i].rank].flags = 0;
                ResultSpriteTable[17 + RaceContexts[i].rank].x = lbl_80335460[i].x;
                ResultSpriteTable[17 + RaceContexts[i].rank].y = lbl_80335460[i].y;
            }
        } else if (RaceContexts[i].raceFinished) {
            ResultSpriteTable[17 + RaceContexts[i].rank].flags = 0;
        } else {
            ResultSpriteTable[26 + RaceContexts[i].rank].flags = 0;
            ResultSpriteTable[22 + RaceContexts[i].rank].flags = 0;
        }
    }
    lbl_80691CCD = 1;
    lbl_80691D10 = 1;
    for (i = 0; i < NumHumanPlayers; i++) {
        lbl_80659D78[i][0] = 0;
        lbl_80659D78[i][1] = 0;
        lbl_80659D78[i][2] = 0;
        lbl_80659D78[i][3] = 0;
        if (RaceContexts[i].retireStatus) {
            StuntModeRingScorePlayer1[i] = 0;
            StuntModeStuntScorePlayer1[i] = 0;
            StuntModeTimeScorePlayer1[i] = 0;
            StuntModeScorePlayer1[i] = 0;
        }
        if (StuntModeScorePlayer1[i] != 0) {
            lbl_80691D10 = 0;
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
            if (lbl_80659D78[i][3] != StuntModeScorePlayer1[i]) {
                done = 0;
            }
        }
        if (!done && IsStuntMode == 1) {
            for (i = 0; i < NumHumanPlayers; i++) {
                lbl_80659D78[i][0] = StuntModeRingScorePlayer1[i];
                lbl_80659D78[i][1] = StuntModeStuntScorePlayer1[i];
                lbl_80659D78[i][2] = StuntModeTimeScorePlayer1[i];
                lbl_80659D78[i][3] = StuntModeScorePlayer1[i];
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
    if (GameKind.unk10 == 1) {
        for (i = 0; i < NumHumanPlayers; i++) {
            if (!RaceContexts[i].raceFinished) {
                continue;
            }
            if (lbl_80659D78[i][0] != StuntModeRingScorePlayer1[i]) {
                lbl_80659D78[i][0] += 51;
                if (lbl_80659D78[i][0] > StuntModeRingScorePlayer1[i]) {
                    lbl_80659D78[i][0] = StuntModeRingScorePlayer1[i];
                } else {
                    if (!playedSfx) {
                        PlaySfx(0xCA, 0x7F, 0x40);
                    }
                    playedSfx = 1;
                }
            } else if (lbl_80659D78[i][1] != StuntModeStuntScorePlayer1[i]) {
                lbl_80659D78[i][1] += 51;
                if (lbl_80659D78[i][1] > StuntModeStuntScorePlayer1[i]) {
                    lbl_80659D78[i][1] = StuntModeStuntScorePlayer1[i];
                } else {
                    if (!playedSfx) {
                        PlaySfx(0xCA, 0x7F, 0x40);
                    }
                    playedSfx = 1;
                }
            } else if (lbl_80659D78[i][2] != StuntModeTimeScorePlayer1[i]) {
                lbl_80659D78[i][2] += 51;
                if (lbl_80659D78[i][2] > StuntModeTimeScorePlayer1[i]) {
                    lbl_80659D78[i][2] = StuntModeTimeScorePlayer1[i];
                } else {
                    if (!playedSfx) {
                        PlaySfx(0xCA, 0x7F, 0x40);
                    }
                    playedSfx = 1;
                }
            }
            if (lbl_80659D78[i][3] != StuntModeScorePlayer1[i]) {
                lbl_80659D78[i][3] += 51;
                if (lbl_80659D78[i][3] >= StuntModeScorePlayer1[i]) {
                    lbl_80659D78[i][3] = StuntModeScorePlayer1[i];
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
    if (GameKind.unk10 != 1) {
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
        if (GameKind.unk10 != 1) {
            ResultSpriteTable[9 + JetSkis[i].character].x = lbl_80335430[RaceContexts[i].rank].x;
            ResultSpriteTable[9 + JetSkis[i].character].y = lbl_80335430[RaceContexts[i].rank].y;
        } else {
            ResultSpriteTable[9 + JetSkis[i].character].x = lbl_80335470[i].x;
            ResultSpriteTable[9 + JetSkis[i].character].y = lbl_80335470[i].y;
        }
        DrawTexturedQuad(ResultSpriteTable + 9 + JetSkis[i].character);
        ResultSpriteTable[9 + JetSkis[i].character].flags = SPRITE_HIDDEN;
        if (GameKind.unk10 != 1) {
            sprintf(str, "%dP", i + 1);
            DrawText(lbl_80335440[RaceContexts[i].rank].x, lbl_80335440[RaceContexts[i].rank].y, 0xFFFFFFFF, str);
            if (RaceContexts[i].raceFinished) {
                FormatAndDrawRaceTime(lbl_80335450[RaceContexts[i].rank].x, lbl_80335450[RaceContexts[i].rank].y,
                                      RaceContexts[i].curTotalTimeMs, 0xFFFFFFFF, 0);
            }
        } else {
            sprintf(str, "%d", lbl_80659D78[i][0]);
            DrawTextRightAligned(lbl_80335480[i][0], lbl_80335480[i][1], 0xFFFFFFFF, str);
            sprintf(str, "%d", lbl_80659D78[i][1]);
            DrawTextRightAligned(lbl_80335480[i][0], lbl_80335480[i][2], 0xFFFFFFFF, str);
            sprintf(str, "%d", lbl_80659D78[i][2]);
            DrawTextRightAligned(lbl_80335480[i][0], lbl_80335480[i][3], 0xFFFFFFFF, str);
            sprintf(str, "%d", lbl_80659D78[i][3]);
            DrawTextRightAligned(lbl_80335480[i][0], lbl_80335480[i][4], 0xFFFFFFFF, str);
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
        if (winner != -1 && lbl_80659D78[winner][3] == StuntModeScorePlayer1[winner]) {
            if (lbl_80691D10 == 0) {
                lbl_80691D10 = 1;
                QueueVoiceSfx(0x28, 0, 0xFFFF, 0, 0, 0);
                QueueVoiceSfx(lbl_8016DD08[JetSkis[winner].character], 0, 0xFFFE, 0, 0, 0);
            }
            ResultSpriteTable[47 + winner].flags = 0;
            ResultSpriteTable[47 + winner].color.a = ResultFadeAlpha[0];
            DrawTexturedQuad(ResultSpriteTable + 47 + winner);
            ResultSpriteTable[47 + winner].flags = SPRITE_HIDDEN;
        }
        for (i = NumHumanPlayers; i < 4; i++) {
            DrawResultColorRect(lbl_803354D0[i][0], lbl_803354D0[i][1], lbl_803354D0[i][2], lbl_803354D0[i][3], shade);
        }
    }
}

void NewRecordScreenInit(void) {
    GXColor white = { 0xFF, 0xFF, 0xFF, 0xFF };
    s32 i;

    SetFont(8);
    if (GameKind_80690fe6 != 2) {
        ResultSpriteTable = lbl_8033471C;
    } else {
        ResultSpriteTable = lbl_80334BF4;
    }
    for (i = 0; i < 8; i++) {
        ResultSpriteTable[i].flags = SPRITE_HIDDEN;
    }
    for (i = 8; i <= 16; i++) {
        ResultSpriteTable[i].flags = SPRITE_HIDDEN;
    }
    ResultSpriteTable[8 + CourseId].flags = 0;
    for (i = 17; i < 20; i++) {
        ResultSpriteTable[i].color = lbl_80690C5C;
    }
    if (GameKind_80690fe6 == 2) {
        for (i = 23; i < 26; i++) {
            ResultSpriteTable[i].color = white;
        }
    }
    lbl_80690C6C = lbl_80690C4C;
    lbl_80691CD4 = lbl_80690C54;
    lbl_80691CD8 = 0.0f;
    lbl_80691CDC = 1.0f / 16;
    ResultFadeAlpha[0] = 0;
    lbl_80691CE4 = 0;
}

void NewRecordScreenUpdate(void) {
    f32 t;

    PAD_STACK(8);
    if (lbl_80691CE4 == 0 && (ButtonDownBitfield[0] & PAD_BUTTON_A)) {
        if (GameKind_80690fe6 == 0) {
            if (CourseId == 0) {
                TransitionStateMaybe = 12;
                ScreenTransitionFlags = 0x40000000;
                GameStateAfterTransition = 4;
                FadeOutMusic(15);
                PlaySfx(0xD8, 0x7F, 0x40);
            } else {
                PlaySfx(0x18, 0x7F, 0x40);
                lbl_80691CE4 = 1;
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
    t = 1.0f - lbl_80691CD8;
    lbl_80690C6C.r = lbl_80690C4C.r * t + lbl_80690C50.r * lbl_80691CD8;
    lbl_80690C6C.g = lbl_80690C4C.g * t + lbl_80690C50.g * lbl_80691CD8;
    lbl_80690C6C.b = lbl_80690C4C.b * t + lbl_80690C50.b * lbl_80691CD8;
    lbl_80691CD4.r = lbl_80690C54.r * t + lbl_80690C58.r * lbl_80691CD8;
    lbl_80691CD4.g = lbl_80690C54.g * t + lbl_80690C58.g * lbl_80691CD8;
    lbl_80691CD4.b = lbl_80690C54.b * t + lbl_80690C58.b * lbl_80691CD8;
    if (GameKind_80690fe6 != 2) {
        if (NewBestTimeRank >= 0) {
            ResultSpriteTable[17 + NewBestTimeRank].color = lbl_80690C6C;
        }
    } else {
        ResultSpriteTable[17 + lbl_806915F0].color = lbl_80690C6C;
        ResultSpriteTable[23 + lbl_806915F0].color = lbl_80690C6C;
    }
    lbl_80691CD8 += lbl_80691CDC;
    if (lbl_80691CD8 >= 1.0f || lbl_80691CD8 <= 0.0f) {
        lbl_80691CDC = -lbl_80691CDC;
    }
    if (lbl_80691CE4 == 0) {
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
    u32 nameColor = (lbl_80690C5C.r << 24) | (lbl_80690C5C.g << 16) | (lbl_80690C5C.b << 8) | 0xFF;
    char str[256];
    u8 _[4];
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
        namePos = lbl_803352A4;
        timePos = lbl_80335284;
        iconPos = lbl_80335294;
    } else {
        namePos = lbl_803352D0;
        timePos = lbl_803352DC;
        iconPos = lbl_803352C4;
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
            if (lbl_806915F0 == i) {
                record.character = JetSkis[0].character;
                record.timeMs = StuntModeScorePlayer1[0];
                record.name[0] = PlayerInitials[0];
                record.name[1] = PlayerInitials[1];
                record.name[2] = PlayerInitials[2];
                record.name[3] = '\0';
                record.weather = WeatherIndex;
                color = (lbl_80690C6C.r << 24) | (lbl_80690C6C.g << 16) | (lbl_80690C6C.b << 8) | 0xFF;
                iconColor = lbl_80691CD4;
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
            color = (lbl_80690C6C.r << 24) | (lbl_80690C6C.g << 16) | (lbl_80690C6C.b << 8) | 0xFF;
            iconColor = lbl_80691CD4;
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
            ResultSpriteTable[index].x = lbl_803352B4[i].x;
            ResultSpriteTable[index].y = lbl_803352B4[i].y;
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
            record.timeMs = lbl_80691CE8;
            record.name[0] = PlayerInitials[0];
            record.name[1] = PlayerInitials[1];
            record.name[2] = PlayerInitials[2];
            record.name[3] = '\0';
            record.weather = WeatherIndex;
            color = (lbl_80690C6C.r << 24) | (lbl_80690C6C.g << 16) | (lbl_80690C6C.b << 8) | 0xFF;
            iconColor = lbl_80691CD4;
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
        ResultSpriteTable[index].x = lbl_80335294[3].x;
        ResultSpriteTable[index].y = lbl_80335294[3].y;
        ResultSpriteTable[index].flags ^= SPRITE_HIDDEN;
        DrawTexturedQuad(&ResultSpriteTable[index]);
        ResultSpriteTable[index].flags = SPRITE_HIDDEN;
        sprintf(str, "%s", record.name);
        if (color != -1) {
            DrawText(lbl_803352A4[3].x, lbl_803352A4[3].y, color, str);
        } else {
            DrawText(lbl_803352A4[3].x, lbl_803352A4[3].y, nameColor, str);
        }
        FormatAndDrawRaceTime(lbl_80335284[3].x, lbl_80335284[3].y, record.timeMs, color, 0);
    }
    TextUseCustomTevMaybe = 0;
}

void GameOverScreenInit(void) {
    ResultSpriteTable = lbl_80335054;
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
    lbl_80691D0C = 1;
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
        if (GameOverFrameCounter == lbl_803353C0[i]) {
            GameOverLetterFrames[i] = 0;
        }
        GXInitTexObjWrapMode(&ResultTexObjs[lbl_80335400[i]], GX_CLAMP, GX_CLAMP);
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
        size = 0.5f + 64.0f * lbl_80335300[frame].scale;
        w = (s32)size;
        h = (s32)size;
        x = lbl_803353E0[i].x - (s32)size;
        y = lbl_803353E0[i].y - (s32)size;
        if (frame == 28) {
            ShakeWaveBGWater(lbl_803353E0[i].x, lbl_803353E0[i].y, 64, 100);
        }
        DrawScreenSpaceWaterOverlay(&ResultTexObjs[lbl_80335400[i]], x, y, w * 2, h * 2, lbl_80335300[frame].alpha,
                                    lbl_80335300[frame].refraction);
    }
    Setup2DUIRendering();
    if (WeatherOrRaceIndex + 1 < NumCoursesForMode) {
        digit[1] = '\0';
        SetFont(4);
        sprintf(str, "%.2d", ChampionshipQualifyingPoints[CourseDifficulty][WeatherOrRaceIndex]);
        if (str[0] != '0') {
            digit[0] = str[0];
            DrawText(lbl_803352F4[0].tensX, lbl_803352F4[0].y, 0xFFFFFFFF, digit);
        }
        digit[0] = str[1];
        DrawText(lbl_803352F4[0].unitsX, lbl_803352F4[0].y, 0xFFFFFFFF, digit);
        sprintf(str, "%.2d", ChampionshipScore[0]);
        if (str[0] != '0') {
            digit[0] = str[0];
            DrawText(lbl_803352F4[1].tensX, lbl_803352F4[1].y, 0xFFFFFFFF, digit);
        }
        digit[0] = str[1];
        DrawText(lbl_803352F4[1].unitsX, lbl_803352F4[1].y, 0xFFFFFFFF, digit);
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
    if (lbl_806915F0 >= 0) {
        switch (GameKind.difficulty) {
        case 0:
            getCardData(StuntRecordsNormal, 0x36, sizeof(StuntRecordsNormal));
            StuntRecordsNormal[CourseId][lbl_806915F0].name[0] = PlayerInitials[0];
            StuntRecordsNormal[CourseId][lbl_806915F0].name[1] = PlayerInitials[1];
            StuntRecordsNormal[CourseId][lbl_806915F0].name[2] = PlayerInitials[2];
            setCardData(StuntRecordsNormal, 0x36, sizeof(StuntRecordsNormal));
            break;
        case 1:
            getCardData(StuntRecordsHard, 0x216, sizeof(StuntRecordsHard));
            StuntRecordsHard[CourseId][lbl_806915F0].name[0] = PlayerInitials[0];
            StuntRecordsHard[CourseId][lbl_806915F0].name[1] = PlayerInitials[1];
            StuntRecordsHard[CourseId][lbl_806915F0].name[2] = PlayerInitials[2];
            setCardData(StuntRecordsHard, 0x216, sizeof(StuntRecordsHard));
            break;
        case 2:
            getCardData(StuntRecordsExpert, 0x3F6, sizeof(StuntRecordsExpert));
            StuntRecordsExpert[CourseId][lbl_806915F0].name[0] = PlayerInitials[0];
            StuntRecordsExpert[CourseId][lbl_806915F0].name[1] = PlayerInitials[1];
            StuntRecordsExpert[CourseId][lbl_806915F0].name[2] = PlayerInitials[2];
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
